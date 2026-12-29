"""Compare versions of recipe search on the labelled craving set (an offline A/B test).

    uv run python scripts/retrieval_eval.py
    uv run --extra semantic-rag python scripts/retrieval_eval.py --backends tfidf embeddings hybrid
    uv run python scripts/retrieval_eval.py --json docs/retrieval/baseline.json

The cases are in ``backend/app/evaluation/retrieval_cravings.json``; the
metrics are explained in ``backend/app/evaluation/retrieval_quality.py``. The
first backend listed is the baseline each other one is compared against.

``embeddings`` and ``hybrid`` need the ``semantic-rag`` extra and download
``all-MiniLM-L6-v2`` from Hugging Face on first use. The script exits 1 when a
label is wrong (an unknown recipe, or one the diet rules refuse), and 2 when a
requested backend could not load, rather than report TF-IDF under its name.
"""

import argparse
import dataclasses
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from backend.app.core.config import AppSettings  # noqa: E402
from backend.app.evaluation.retrieval_quality import (  # noqa: E402
    KINDS,
    evaluate,
    label_problems,
    load_cases,
    paired_difference,
    summarise,
)
from backend.app.rag.retriever import MealVectorRetriever  # noqa: E402

BACKENDS = {"tfidf": "tfidf", "embeddings": "sentence-transformers", "hybrid": "hybrid"}


def build(name: str, settings: AppSettings, hybrid_weight: float) -> MealVectorRetriever:
    retriever = MealVectorRetriever(
        corpus_path=settings.meal_corpus_path,
        backend=BACKENDS[name],
        embedding_cache_dir=settings.rag_embedding_cache_dir,
        hybrid_weight=hybrid_weight,
    )
    if name != "tfidf" and retriever.embedding_index is None:
        raise RuntimeError(
            f"{name}: the embedding model did not load; install the semantic-rag extra."
        )
    return retriever


def render(summaries, comparisons, rows_by_backend) -> str:
    lines = [
        "| Search | Correct | Hit@1 | Hit@3 | MRR | Wrong fallbacks | Off-menu fall back |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in summaries:
        lines.append(
            f"| {s.backend} | {s.correct:.0%} | {s.hit_at_1:.0%} | {s.hit_at_3:.0%} "
            f"| {s.mrr:.2f} | {s.wrong_fallbacks} of {s.matched_cases} "
            f"| {s.off_menu_fallbacks} of {s.off_menu_cases} |"
        )
    lines += ["", "Share correct by kind of craving:", ""]
    lines.append("| Search | " + " | ".join(KINDS) + " |")
    lines.append("|---|" + "---|" * len(KINDS))
    for s in summaries:
        cells = [f"{s.by_kind[k]['correct']:.0%}" if k in s.by_kind else "" for k in KINDS]
        lines.append(f"| {s.backend} | " + " | ".join(cells) + " |")
    if comparisons:
        lines += [
            "",
            "Paired against the first backend (share correct, 95% bootstrap interval):",
            "",
        ]
        for name, c in comparisons.items():
            lines.append(
                f"- {name}: {c['gain']:+.1%} ({c['low']:+.1%} to {c['high']:+.1%}); "
                f"right only here {c['candidate_only']}, right only in the baseline "
                f"{c['baseline_only']}"
            )
    lines += ["", "Cases any backend got wrong:", ""]
    names = list(rows_by_backend)
    lines.append("| Craving | Kind | " + " | ".join(names) + " |")
    lines.append("|---|---|" + "---|" * len(names))
    first = rows_by_backend[names[0]]
    for i, row in enumerate(first):
        cells = [rows_by_backend[n][i] for n in names]
        if all(cell.correct for cell in cells):
            continue
        shown = []
        for cell in cells:
            top = (
                "fallback" if cell.falls_back else (cell.ranked_ids[0] if cell.ranked_ids else "-")
            )
            shown.append(("✓ " if cell.correct else "✗ ") + top)
        lines.append(f"| {row.case.label} | {row.case.kind} | " + " | ".join(shown) + " |")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--backends", nargs="+", choices=list(BACKENDS), default=["tfidf"])
    parser.add_argument("--hybrid-weight", type=float, default=0.5)
    parser.add_argument("--json", type=Path, help="Also write the summaries here.")
    args = parser.parse_args(argv)

    settings = AppSettings()
    cases = load_cases()
    summaries, rows_by_backend = [], {}
    for name in args.backends:
        try:
            retriever = build(name, settings, args.hybrid_weight)
        except RuntimeError as exc:
            print(exc, file=sys.stderr)
            return 2
        problems = label_problems(retriever, cases)
        if problems:
            print("Label problems:\n- " + "\n- ".join(problems), file=sys.stderr)
            return 1
        rows = evaluate(retriever, cases)
        rows_by_backend[name] = rows
        summaries.append(summarise(name, rows))

    baseline = rows_by_backend[args.backends[0]]
    comparisons = {
        name: paired_difference(baseline, rows)
        for name, rows in rows_by_backend.items()
        if name != args.backends[0]
    }
    print(render(summaries, comparisons, rows_by_backend))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(
                {
                    "cases": len(cases),
                    "hybrid_weight": args.hybrid_weight,
                    "summaries": [dataclasses.asdict(s) for s in summaries],
                    "comparisons": comparisons,
                    "results": [
                        {
                            "craving": row.case.label,
                            "kind": row.case.kind,
                            "correct": {n: rows_by_backend[n][i].correct for n in rows_by_backend},
                            "falls_back": {
                                n: rows_by_backend[n][i].falls_back for n in rows_by_backend
                            },
                        }
                        for i, row in enumerate(baseline)
                    ],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
