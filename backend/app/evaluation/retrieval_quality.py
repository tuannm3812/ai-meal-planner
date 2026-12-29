"""Measure how well recipe search ranks the right recipe for a craving.

The meal-quality baseline (``meal_quality.py``) checks the plan a request
produces: its calories and its macro split. It never asks whether search picked
the recipe a person meant. This module does, on a labelled set of cravings in
``retrieval_cravings.json``, so two versions of search can be compared on the
same requests (an offline A/B test).

Each case lists the recipes that would satisfy the craving. Four kinds:

- ``direct``: the craving uses words the right recipes use;
- ``paraphrase``: little or no word overlap, such as "poke bowl" for a tuna
  sushi bowl, or a misspelling;
- ``constrained``: a diet rule or health condition narrows the allowed recipes;
- ``off_menu``: nothing fits, so the planner should fall back to a template.

For the first three, a case is a *hit at k* when a labelled recipe is in the
top k, and its reciprocal rank is ``1 / rank`` of the first labelled recipe
(0 when none is allowed and ranked). A matched case *wrongly falls back* when
the top result's relevance is under the retriever's threshold, which is the
planner's own test (``meal_recommendation_agent.py``). An off-menu case is
*correct* when it does fall back.
"""

import json
import math
import random
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from ..rag.retriever import MealVectorRetriever

CASES_PATH = Path(__file__).with_name("retrieval_cravings.json")
KINDS = ("direct", "paraphrase", "constrained", "off_menu")


@dataclass(frozen=True)
class RetrievalCase:
    craving: str
    kind: str
    relevant: tuple[str, ...]
    dietary_restrictions: tuple[str, ...] = ()
    health_conditions: tuple[str, ...] = ()
    dietary_preferences: tuple[str, ...] = ()

    @property
    def label(self) -> str:
        limits = [*self.dietary_restrictions, *self.health_conditions, *self.dietary_preferences]
        return f"{self.craving} ({', '.join(limits)})" if limits else self.craving


@dataclass
class CaseResult:
    case: RetrievalCase
    ranked_ids: list[str]
    top_relevance: float | None
    falls_back: bool
    first_relevant_rank: int | None = None

    @property
    def off_menu(self) -> bool:
        return self.case.kind == "off_menu"

    def hit_at(self, k: int) -> bool:
        return self.first_relevant_rank is not None and self.first_relevant_rank <= k

    @property
    def reciprocal_rank(self) -> float:
        return 1.0 / self.first_relevant_rank if self.first_relevant_rank else 0.0

    @property
    def correct(self) -> bool:
        """Off-menu: it fell back. Otherwise: top-1 is labelled and it did not fall back."""
        if self.off_menu:
            return self.falls_back
        return self.hit_at(1) and not self.falls_back


@dataclass
class Summary:
    backend: str
    cases: int
    matched_cases: int
    hit_at_1: float
    hit_at_3: float
    mrr: float
    wrong_fallbacks: int
    off_menu_cases: int
    off_menu_fallbacks: int
    correct: float
    by_kind: dict[str, dict[str, float]] = field(default_factory=dict)


def load_cases(path: Path = CASES_PATH) -> list[RetrievalCase]:
    """Read the labelled cravings."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    cases = []
    for item in payload["cases"]:
        if item["kind"] not in KINDS:
            raise ValueError(f"Unknown case kind {item['kind']!r} for {item['craving']!r}.")
        cases.append(
            RetrievalCase(
                craving=item["craving"],
                kind=item["kind"],
                relevant=tuple(item["relevant"]),
                dietary_restrictions=tuple(item.get("dietary_restrictions", [])),
                health_conditions=tuple(item.get("health_conditions", [])),
                dietary_preferences=tuple(item.get("dietary_preferences", [])),
            )
        )
    return cases


def label_problems(retriever: MealVectorRetriever, cases: Sequence[RetrievalCase]) -> list[str]:
    """Return labelling mistakes: unknown recipe IDs, or a labelled recipe the diet rules refuse.

    A refused recipe can never be served for that case, so labelling it would
    count search as wrong for obeying the rules.
    """
    known = {meal.meal_id for meal in retriever.meals}
    problems = []
    for case in cases:
        for meal_id in case.relevant:
            if meal_id not in known:
                problems.append(f"{case.label}: unknown recipe {meal_id!r}")
        if case.kind == "off_menu" and case.relevant:
            problems.append(f"{case.label}: an off-menu case lists recipes")
        if case.kind != "off_menu" and not case.relevant:
            problems.append(f"{case.label}: no recipes labelled")
        allowed = set(_rank(retriever, case)[0])
        for meal_id in case.relevant:
            if meal_id in known and meal_id not in allowed:
                problems.append(f"{case.label}: {meal_id!r} is refused by the diet rules")
    return problems


def _rank(retriever: MealVectorRetriever, case: RetrievalCase) -> tuple[list[str], float | None]:
    results = retriever.retrieve(
        query=case.craving,
        dietary_restrictions=list(case.dietary_restrictions),
        health_conditions=list(case.health_conditions),
        dietary_preferences=list(case.dietary_preferences),
        top_k=len(retriever.meals),
    )
    top_relevance = results[0].relevance if results else None
    return [result.meal.meal_id for result in results], top_relevance


def evaluate(retriever: MealVectorRetriever, cases: Sequence[RetrievalCase]) -> list[CaseResult]:
    """Rank every allowed recipe for each case and record where the labelled ones land."""
    rows = []
    for case in cases:
        ranked_ids, top_relevance = _rank(retriever, case)
        falls_back = top_relevance is None or top_relevance < retriever.min_score
        relevant = set(case.relevant)
        first = next(
            (rank for rank, meal_id in enumerate(ranked_ids, start=1) if meal_id in relevant),
            None,
        )
        rows.append(CaseResult(case, ranked_ids, top_relevance, falls_back, first))
    return rows


def summarise(backend: str, rows: Sequence[CaseResult]) -> Summary:
    """Aggregate hit rates, MRR and fallback behaviour, overall and per kind."""
    matched = [row for row in rows if not row.off_menu]
    off_menu = [row for row in rows if row.off_menu]
    by_kind = {}
    for kind in KINDS:
        kind_rows = [row for row in rows if row.case.kind == kind]
        if not kind_rows:
            continue
        entry = {"cases": len(kind_rows), "correct": _mean(row.correct for row in kind_rows)}
        if kind != "off_menu":
            entry["hit_at_1"] = _mean(row.hit_at(1) for row in kind_rows)
            entry["hit_at_3"] = _mean(row.hit_at(3) for row in kind_rows)
            entry["mrr"] = _mean(row.reciprocal_rank for row in kind_rows)
        by_kind[kind] = entry
    return Summary(
        backend=backend,
        cases=len(rows),
        matched_cases=len(matched),
        hit_at_1=_mean(row.hit_at(1) for row in matched),
        hit_at_3=_mean(row.hit_at(3) for row in matched),
        mrr=_mean(row.reciprocal_rank for row in matched),
        wrong_fallbacks=sum(row.falls_back for row in matched),
        off_menu_cases=len(off_menu),
        off_menu_fallbacks=sum(row.falls_back for row in off_menu),
        correct=_mean(row.correct for row in rows),
        by_kind=by_kind,
    )


def paired_difference(
    baseline: Sequence[CaseResult],
    candidate: Sequence[CaseResult],
    samples: int = 10_000,
    seed: int = 0,
) -> dict[str, float]:
    """Compare two backends on the same cases: the gain in share correct, with a 95% interval.

    The interval is a paired bootstrap over cases, so it reflects how much the
    answer depends on which cravings happen to be in the set.
    """
    if [row.case for row in baseline] != [row.case for row in candidate]:
        raise ValueError("Both runs must cover the same cases in the same order.")
    diffs = [int(b.correct) - int(a.correct) for a, b in zip(baseline, candidate, strict=True)]
    rng = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(rng.choice(diffs) for _ in range(n)) / n for _ in range(samples))
    return {
        "gain": sum(diffs) / n,
        "low": means[math.floor(0.025 * samples)],
        "high": means[math.ceil(0.975 * samples) - 1],
        "candidate_only": sum(d > 0 for d in diffs),
        "baseline_only": sum(d < 0 for d in diffs),
    }


def _mean(values) -> float:
    values = list(values)
    return round(sum(values) / len(values), 4) if values else 0.0
