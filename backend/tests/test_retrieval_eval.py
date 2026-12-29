from pathlib import Path

import pytest

from backend.app.evaluation.retrieval_quality import (
    CaseResult,
    RetrievalCase,
    evaluate,
    label_problems,
    load_cases,
    paired_difference,
    summarise,
)
from backend.app.rag.retriever import MealVectorRetriever

CORPUS_PATH = Path("data/meal_corpus/meals.json")


@pytest.fixture(scope="module")
def tfidf() -> MealVectorRetriever:
    return MealVectorRetriever(CORPUS_PATH, backend="tfidf")


def test_labels_name_known_recipes_the_rules_allow(tfidf: MealVectorRetriever) -> None:
    cases = load_cases()

    assert len(cases) == 80
    assert label_problems(tfidf, cases) == []


def test_tfidf_baseline_holds(tfidf: MealVectorRetriever) -> None:
    summary = summarise("tfidf", evaluate(tfidf, load_cases()))

    # The committed baseline (docs/10_retrieval_quality.md): a drop means search got worse.
    assert summary.correct >= 0.75
    assert summary.hit_at_1 >= 0.73
    assert summary.off_menu_fallbacks >= 11


def test_label_problems_flags_a_refused_recipe(tfidf: MealVectorRetriever) -> None:
    case = RetrievalCase(
        "fried rice", "constrained", ("chicken_fried_rice",), dietary_preferences=("vegan",)
    )

    assert label_problems(tfidf, [case]) == [
        "fried rice (vegan): 'chicken_fried_rice' is refused by the diet rules"
    ]


def test_off_menu_case_is_correct_only_when_it_falls_back() -> None:
    case = RetrievalCase("pizza", "off_menu", ())

    assert CaseResult(case, ["x"], 0.05, falls_back=True).correct
    assert not CaseResult(case, ["x"], 0.40, falls_back=False).correct


def test_paired_difference_counts_wins_and_losses() -> None:
    case_a = RetrievalCase("a", "direct", ("m1",))
    case_b = RetrievalCase("b", "direct", ("m1",))
    baseline = [
        CaseResult(case_a, ["m1"], 0.5, False, 1),
        CaseResult(case_b, ["m2"], 0.5, False, None),
    ]
    candidate = [
        CaseResult(case_a, ["m1"], 0.5, False, 1),
        CaseResult(case_b, ["m1"], 0.5, False, 1),
    ]

    result = paired_difference(baseline, candidate, samples=200)

    assert result["gain"] == 0.5
    assert result["candidate_only"] == 1
    assert result["baseline_only"] == 0
    assert 0.0 <= result["low"] <= result["high"] <= 1.0


def test_hybrid_without_the_embedding_extra_stays_on_tfidf() -> None:
    retriever = MealVectorRetriever(CORPUS_PATH, backend="hybrid")

    if retriever.embedding_index is None:
        assert retriever.active_backend == "tfidf_vector_retriever_v0.1"
    else:
        assert retriever.active_backend.startswith("hybrid_tfidf_")
