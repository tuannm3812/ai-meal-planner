import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .embedding_index import LocalEmbeddingIndex
from .meal_corpus import MealCorpusItem, load_meal_corpus
from .rules import (
    PlannedSubstitution,
    constraint_groups,
    meal_is_allowed,
    substitution_plan_for_meal,
)


@dataclass(frozen=True)
class MealRetrievalResult:
    meal: MealCorpusItem
    score: float
    matched_terms: list[str]
    warnings: list[str]
    substitutions: list[PlannedSubstitution]
    rank: int = 0
    relevance: float = 0.0
    """How well the meal matches the craving itself: the score without the bonus
    for matching the user's restrictions or preferences. Only this decides
    whether the corpus has a match at all, so a profile cannot carry an
    unrelated meal over the threshold."""


class MealVectorRetriever:
    def __init__(
        self,
        corpus_path: Path,
        min_score: float = 0.16,
        backend: str = "auto",
        embedding_cache_dir: Path | None = None,
        embedding_activation_size: int = 50,
        hybrid_weight: float = 0.5,
    ):
        self.corpus_path = corpus_path
        self.min_score = min_score
        self.requested_backend = backend
        self.hybrid_weight = hybrid_weight
        self.active_backend = "tfidf_vector_retriever_v0.1"
        self.meals = load_meal_corpus(corpus_path)
        self.documents = [meal.retrieval_text() for meal in self.meals]
        self.embedding_index = self._build_embedding_index(
            backend=backend,
            embedding_cache_dir=embedding_cache_dir,
            embedding_activation_size=embedding_activation_size,
        )
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            stop_words="english",
            sublinear_tf=True,
        )
        self.document_matrix = self.vectorizer.fit_transform(self.documents)

    def retrieve(
        self,
        query: str,
        dietary_restrictions: list[str] | None = None,
        health_conditions: list[str] | None = None,
        dietary_preferences: list[str] | None = None,
        top_k: int = 3,
    ) -> list[MealRetrievalResult]:
        dietary_restrictions = self._normalize_items(dietary_restrictions or [])
        dietary_preferences = self._normalize_items(dietary_preferences or [])
        health_conditions = self._normalize_items(health_conditions or [])
        hard_constraint_groups = constraint_groups(
            [*dietary_restrictions, *dietary_preferences, *health_conditions]
        )

        query_terms = self._content_terms(query)
        expanded_query = " ".join(
            [
                query,
                " ".join(dietary_restrictions),
                " ".join(dietary_preferences),
            ]
        )
        similarities = self._similarities(expanded_query)

        scored_results = []
        for index, meal in enumerate(self.meals):
            if not meal_is_allowed(meal, hard_constraint_groups, health_conditions):
                continue

            craving_overlap = self._craving_overlap(meal, query_terms)
            score = float(similarities[index])
            if query_terms and craving_overlap == 0:
                score *= 0.15
            score += min(craving_overlap * 0.1, 0.3)
            score -= self._condition_penalty(meal, health_conditions)
            # A craving with no content terms ("healthy meal") says nothing the
            # profile does not, so the profile's match is its relevance.
            relevance = score if query_terms else None
            score += self._preference_bonus(meal, dietary_preferences)
            score += self._preference_bonus(meal, dietary_restrictions)
            relevance = score if relevance is None else relevance
            warnings = self._warnings_for(meal, health_conditions)
            scored_results.append(
                MealRetrievalResult(
                    meal=meal,
                    score=round(max(score, 0.0), 4),
                    matched_terms=self._matched_terms(meal, expanded_query),
                    warnings=warnings,
                    substitutions=substitution_plan_for_meal(meal, hard_constraint_groups),
                    relevance=round(max(relevance, 0.0), 4),
                )
            )

        # Meals relevant to the craving rank ahead of the rest, by score within
        # each group, so a profile-boosted unrelated meal cannot push a match
        # out of the top_k cut (Codex, 2026-10-18).
        ranked_results = []
        for rank, result in enumerate(
            sorted(
                scored_results,
                key=lambda result: (result.relevance >= self.min_score, result.score),
                reverse=True,
            ),
            start=1,
        ):
            ranked_results.append(
                MealRetrievalResult(
                    meal=result.meal,
                    score=result.score,
                    matched_terms=result.matched_terms,
                    warnings=result.warnings,
                    substitutions=result.substitutions,
                    rank=rank,
                    relevance=result.relevance,
                )
            )
        return ranked_results[:top_k]

    def _build_embedding_index(
        self,
        backend: str,
        embedding_cache_dir: Path | None,
        embedding_activation_size: int,
    ) -> LocalEmbeddingIndex | None:
        requested_backend = backend.strip().lower()
        if requested_backend not in {
            "auto",
            "sentence-transformers",
            "sentence_transformers",
            "hybrid",
        }:
            return None
        if requested_backend == "auto" and len(self.meals) < embedding_activation_size:
            return None

        index = LocalEmbeddingIndex(
            documents=self.documents,
            cache_dir=embedding_cache_dir or self.corpus_path.parent / ".vector_cache",
        )
        if not index.available:
            return None
        self.active_backend = index.backend_name
        if requested_backend == "hybrid":
            self.active_backend = f"hybrid_tfidf_{index.backend_name}"
        return index

    def _similarities(self, expanded_query: str) -> np.ndarray:
        query_vector = self.vectorizer.transform([expanded_query.lower()])
        tfidf = cosine_similarity(query_vector, self.document_matrix).ravel()
        if not self.embedding_index:
            return tfidf

        embedding_results = self.embedding_index.search(expanded_query.lower(), len(self.meals))
        similarities = np.zeros(len(self.meals), dtype="float32")
        for result in embedding_results:
            similarities[result.corpus_index] = result.score
        if self.active_backend.startswith("hybrid"):
            # A weighted mix: embeddings carry meaning ("poke bowl" near a
            # tuna rice bowl) and TF-IDF keeps exact words decisive.
            return self.hybrid_weight * similarities + (1 - self.hybrid_weight) * tfidf
        return similarities

    def best_match(
        self,
        query: str,
        dietary_restrictions: list[str] | None = None,
        health_conditions: list[str] | None = None,
        dietary_preferences: list[str] | None = None,
    ) -> MealRetrievalResult | None:
        results = self.retrieve(
            query=query,
            dietary_restrictions=dietary_restrictions,
            health_conditions=health_conditions,
            dietary_preferences=dietary_preferences,
            top_k=1,
        )
        if not results:
            return None
        if results[0].score < self.min_score:
            return None
        return results[0]

    @staticmethod
    def _normalize_items(items: list[str]) -> list[str]:
        return [
            item.strip().lower().replace("_", " ").replace("-", " ")
            for item in items
            if item.strip()
        ]

    @staticmethod
    def _preference_bonus(meal: MealCorpusItem, preferences: list[str]) -> float:
        if not preferences:
            return 0.0
        meal_flags = {flag.lower().replace("-", " ") for flag in meal.dietary_flags}
        meal_tags = {tag.lower().replace("-", " ") for tag in meal.tags}
        matches = sum(
            1 for preference in preferences if preference in meal_flags or preference in meal_tags
        )
        return min(matches * 0.08, 0.24)

    @staticmethod
    def _condition_penalty(meal: MealCorpusItem, health_conditions: list[str]) -> float:
        avoid_conditions = {
            condition.lower().replace("-", " ") for condition in meal.avoid_conditions
        }
        matches = sum(1 for condition in health_conditions if condition in avoid_conditions)
        return min(matches * 0.2, 0.5)

    @staticmethod
    def _warnings_for(meal: MealCorpusItem, health_conditions: list[str]) -> list[str]:
        avoid_conditions = {
            condition.lower().replace("-", " ") for condition in meal.avoid_conditions
        }
        return [
            f"{meal.name} may need review for {condition}."
            for condition in health_conditions
            if condition in avoid_conditions
        ]

    @staticmethod
    def _matched_terms(meal: MealCorpusItem, query: str) -> list[str]:
        query_terms = MealVectorRetriever._content_terms(query)
        meal_terms = set(meal.retrieval_text().split())
        return sorted(query_terms & meal_terms)[:12]

    @staticmethod
    def _content_terms(text: str) -> set[str]:
        stop_terms = {
            "high",
            "low",
            "free",
            "protein",
            "dairy",
            "gluten",
            "meal",
            "food",
            "healthy",
            "quick",
        }
        terms = {
            term
            for term in re.findall(r"[a-zA-Z]+", text.lower())
            if len(term) > 2 and term not in stop_terms
        }
        return terms

    @staticmethod
    def _craving_overlap(meal: MealCorpusItem, query_terms: set[str]) -> int:
        if not query_terms:
            return 0
        meal_terms = MealVectorRetriever._content_terms(meal.retrieval_text())
        return len(query_terms & meal_terms)
