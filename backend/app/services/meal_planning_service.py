"""Orchestrates the multi-agent meal planning workflow."""

import logging
from collections.abc import Iterator
from typing import Any, Literal

from pydantic import BaseModel

from ..agents.calorie_expenditure_agent import (
    CalorieExpenditureAgent,
    CalorieExpenditureRequest,
    CalorieExpenditureResponse,
)
from ..agents.meal_recommendation_agent import MealPlanPayload, MealRecommendationAgent
from ..agents.nutrition_verification_agent import MealNutrition, NutritionVerificationAgent
from ..agents.supermarket_agent import SupermarketAgent, SupermarketPayload
from ..core import telemetry
from ..core.exceptions import NoFeasibleMeal
from ..core.macro_balance import (
    CALORIE_TARGET,
    RETRY_SHARE_MARGIN,
    SHARE_MARGIN,
    IngredientEnergy,
    balance_factors,
    balance_steps,
    in_amdr,
    macro_percentages,
)
from ..core.portions import clamp_scale, scale_grams, scale_ingredients
from ..repositories.base import UserProfileStore
from ..schemas.requests import Ingredient, MealRequest

logger = logging.getLogger(__name__)

DEFAULT_TOLERANCE = 0.15
"""Fractional deviation between the portion estimate and verified nutrition that
is accepted without rescaling."""

PlanStatus = Literal["matched", "fallback", "infeasible"]


class ReconciliationMetadata(BaseModel):
    """Records how the portion estimate compared with verified nutrition."""

    target_meal_calories: int
    verified_calories_before: float
    deviation_before: float
    rescaled: bool
    verified_calories_after: float | None = None
    deviation_after: float | None = None
    within_tolerance: bool
    tolerance: float


class MacroBalanceMetadata(BaseModel):
    """Records whether portions were rebalanced toward the AMDR macro split (DEC-26).

    ``outcome`` is ``in_range`` when the verified meal already met the targets,
    ``rebalanced`` when per-ingredient portions were changed, and
    ``no_feasible_balance`` when no portions within the bounds could meet them,
    and ``reverted`` when the solver found portions but their re-verified
    nutrition missed the targets. In the last two cases the meal ships as it
    was; ``macro_percent_after`` is set only when portions were re-verified.
    Percentages are each macro's share of energy, rounded for display.
    """

    outcome: Literal["in_range", "rebalanced", "no_feasible_balance", "reverted"]
    target_meal_calories: int
    macro_percent_before: dict[str, float]
    macro_percent_after: dict[str, float] | None = None
    macros_in_range_after: bool | None = None


class MealPlanResult(BaseModel):
    """Everything the meal-plan endpoint needs, assembled by the orchestrator.

    ``plan_status`` says how the meal was produced: ``matched`` for a corpus
    meal, ``fallback`` for a deterministic template, and ``infeasible`` when no
    meal satisfies the hard constraints. An infeasible result is an answer, not
    an error, so it still carries the calorie budget; every meal-dependent
    section is None and ``infeasible_reason`` holds a client-safe explanation.
    """

    plan_status: PlanStatus
    calorie_budget: CalorieExpenditureResponse
    meal_plan: MealPlanPayload | None = None
    nutrition: MealNutrition | None = None
    shopping_list: SupermarketPayload | None = None
    reconciliation: ReconciliationMetadata | None = None
    macro_balance: MacroBalanceMetadata | None = None
    infeasible_reason: str | None = None


class MealPlanningService:
    """Coordinates the calorie, meal, nutrition and supermarket agents.

    The orchestrator owns the workflow so no agent needs to know about another.
    """

    def __init__(
        self,
        meal_agent: MealRecommendationAgent,
        nutrition_agent: NutritionVerificationAgent,
        supermarket_agent: SupermarketAgent,
        calorie_agent: CalorieExpenditureAgent,
        profile_repo: UserProfileStore,
        tolerance: float = DEFAULT_TOLERANCE,
    ) -> None:
        """Store the collaborating agents.

        Args:
            meal_agent: Retrieves and adapts a meal template.
            nutrition_agent: Verifies ingredient macros.
            supermarket_agent: Maps ingredients to a shopping list.
            calorie_agent: Predicts expenditure and the calorie budget.
            profile_repo: Supplies stored biometrics when the request omits them.
            tolerance: Accepted fractional deviation before portions are rescaled.
        """
        self.meal_agent = meal_agent
        self.nutrition_agent = nutrition_agent
        self.supermarket_agent = supermarket_agent
        self.calorie_agent = calorie_agent
        self.profile_repo = profile_repo
        self.tolerance = tolerance

    def generate(self, request: MealRequest) -> MealPlanResult:
        """Run the full meal planning workflow.

        Args:
            request: The validated meal-plan request.

        Returns:
            A MealPlanResult carrying every agent payload.
        """
        profile = self.profile_repo.fetch_user_profile(request.user_id.strip())
        # One span per stage (G10b). Attributes are allowlisted metadata only:
        # never the request's content or values derived from its biometrics.
        with telemetry.stage("calorie.predict") as span:
            calorie_budget = self.calorie_agent.predict(self._calorie_request(request, profile))
            telemetry.annotate({"calorie.model_version": calorie_budget.model_version}, span)

        with telemetry.stage("meal.retrieve") as span:
            try:
                meal_plan = self.meal_agent.generate_meal_payload(
                    craving=request.craving.strip(),
                    user_id=request.user_id.strip(),
                    daily_calorie_target=int(round(calorie_budget.meal_calorie_budget_kcal)),
                    health_conditions=request.health_conditions,
                    dietary_preferences=request.dietary_preferences,
                    profile=profile,
                )
            except NoFeasibleMeal as exc:
                # The internal detail names the user's constraints and craving, so it is
                # neither returned nor logged (G10b); the plan_status records the outcome.
                logger.info("Meal request infeasible: no safe corpus meal or fallback template")
                telemetry.annotate({"plan_status": "infeasible"}, span)
                return MealPlanResult(
                    plan_status="infeasible",
                    calorie_budget=calorie_budget,
                    infeasible_reason=exc.client_message,
                )
            telemetry.annotate(
                {
                    "meal.source": meal_plan.metadata.source,
                    "meal.ingredient_count": len(meal_plan.meal_definition.ingredients),
                },
                span,
            )

        with telemetry.stage("nutrition.verify") as span:
            nutrition = self.nutrition_agent.calculate_meal_macros(
                ingredients=meal_plan.meal_definition.ingredients
            )
            telemetry.annotate(_nutrition_attributes(nutrition), span)

        with telemetry.stage("plan.reconcile") as span:
            meal_plan, nutrition, macro_balance = self._balance(meal_plan, nutrition)
            meal_plan, nutrition, reconciliation = self._reconcile(meal_plan, nutrition)
            telemetry.annotate(
                {
                    "reconciliation.rescaled": reconciliation.rescaled,
                    "reconciliation.within_tolerance": reconciliation.within_tolerance,
                },
                span,
            )

        with telemetry.stage("supermarket.list"):
            shopping_list = self.supermarket_agent.generate_shopping_list(
                ingredients=meal_plan.meal_definition.ingredients,
                user_location=request.location.strip(),
            )
        return MealPlanResult(
            plan_status=(
                "fallback" if meal_plan.metadata.source == "deterministic_fallback" else "matched"
            ),
            calorie_budget=calorie_budget,
            meal_plan=meal_plan,
            nutrition=nutrition,
            shopping_list=shopping_list,
            reconciliation=reconciliation,
            macro_balance=macro_balance,
        )

    def _balance(
        self,
        meal_plan: MealPlanPayload,
        nutrition: MealNutrition,
    ) -> tuple[MealPlanPayload, MealNutrition, MacroBalanceMetadata | None]:
        """Rebalance portions per ingredient when the verified meal misses the targets.

        Runs before reconciliation. A meal within the calorie target with every
        macro inside AMDR is left alone; otherwise each ingredient gets its own
        factor from ``balance_factors``, and the result is verified once more.

        Args:
            meal_plan: The plan whose portions were scaled to the meal target.
            nutrition: Verified macros for those portions.

        Returns:
            The plan, the nutrition and the balance record; the record is None
            when portion scaling did not run, as there is no target to meet.
        """
        scaling = meal_plan.portion_scaling
        if scaling is None or nutrition.total_calories <= 0:
            return meal_plan, nutrition, None

        target = scaling.target_meal_calories
        before = macro_percentages(
            nutrition.total_protein, nutrition.total_carbs, nutrition.total_fat
        )
        record = MacroBalanceMetadata(
            outcome="in_range",
            target_meal_calories=target,
            macro_percent_before={macro: round(share, 1) for macro, share in before.items()},
        )
        deviation = abs(nutrition.total_calories - target) / target
        if deviation <= CALORIE_TARGET and all(in_amdr(before).values()):
            return meal_plan, nutrition, record

        if len(nutrition.ingredients_macros) != len(meal_plan.meal_definition.ingredients):
            record.outcome = "no_feasible_balance"
            return meal_plan, nutrition, record
        energies = [
            IngredientEnergy(
                calories=item.calories_kcal,
                protein_g=item.protein_g,
                carbs_g=item.carbs_g,
                fat_g=item.fat_g,
            )
            for item in nutrition.ingredients_macros
        ]
        # The solver works on unrounded portions; what ships is re-verified at 5 g
        # steps, possibly by a live provider. Keep a result only if it meets the
        # targets as verified (Codex, 2026-10-18). A miss is retried once with a
        # wider margin, never required up front (Codex, 2026-10-19).
        # If both margins still miss, the programme is solved in whole 5 g steps
        # (``balance_steps``, DEC-46). A plan that met the targets before never
        # reaches it, so its portions do not change.
        grams = [i.base_quantity_grams for i in meal_plan.meal_definition.ingredients]
        tried = False
        for portions in self._balance_candidates(grams, energies, target):
            tried = True
            balanced = [
                Ingredient(item_name=ingredient.item_name, base_quantity_grams=portion)
                for ingredient, portion in zip(
                    meal_plan.meal_definition.ingredients, portions, strict=True
                )
            ]
            balanced_nutrition = self.nutrition_agent.calculate_meal_macros(ingredients=balanced)
            after = macro_percentages(
                balanced_nutrition.total_protein,
                balanced_nutrition.total_carbs,
                balanced_nutrition.total_fat,
            )
            record.macro_percent_after = {macro: round(share, 1) for macro, share in after.items()}
            record.macros_in_range_after = all(in_amdr(after).values())
            deviation_after = abs(balanced_nutrition.total_calories - target) / target
            if record.macros_in_range_after and deviation_after <= CALORIE_TARGET:
                break
        else:
            # No solution at all is infeasible; solutions that all missed once
            # verified are a revert.
            record.outcome = "reverted" if tried else "no_feasible_balance"
            return meal_plan, nutrition, record

        record.outcome = "rebalanced"
        meal_plan.meal_definition.ingredients = balanced
        meal_plan.metadata.warnings.append(
            "Rebalanced ingredient portions toward the recommended protein, carbohydrate "
            "and fat split."
        )
        return meal_plan, balanced_nutrition, record

    @staticmethod
    def _balance_candidates(
        grams: list[int], energies: list[IngredientEnergy], target: float
    ) -> Iterator[list[int]]:
        """Portions to verify, in order, until one meets the targets.

        First each margin's solution rounded to the nearest 5 g (DEC-26, DEC-28);
        then, only if a solution exists, the programme solved in whole 5 g steps
        (DEC-46). A margin with no solution ends the solving.
        """
        solved = []
        for margin in (SHARE_MARGIN, RETRY_SHARE_MARGIN):
            factors = balance_factors(energies, target, margin)
            if factors is None:
                break
            solved.append(factors)
            yield [scale_grams(g, f) for g, f in zip(grams, factors, strict=True)]
        if solved:
            portions = balance_steps(grams, energies, target)
            if portions is not None:
                yield portions

    def _reconcile(
        self,
        meal_plan: MealPlanPayload,
        nutrition: MealNutrition,
    ) -> tuple[MealPlanPayload, MealNutrition, ReconciliationMetadata | None]:
        """Compare verified nutrition against the portion target, rescaling once if needed.

        Args:
            meal_plan: The plan whose portions were scaled from an estimate.
            nutrition: Verified macros for those portions.

        Returns:
            The plan, the nutrition and the reconciliation record. When portion
            scaling did not run there is nothing to reconcile against, so the
            record is None and the inputs are returned unchanged.
        """
        scaling = meal_plan.portion_scaling
        if scaling is None or nutrition.total_calories <= 0:
            return meal_plan, nutrition, None

        target = scaling.target_meal_calories
        before = nutrition.total_calories
        deviation_before = abs(before - target) / target

        if deviation_before <= self.tolerance:
            return (
                meal_plan,
                nutrition,
                ReconciliationMetadata(
                    target_meal_calories=target,
                    verified_calories_before=round(before, 1),
                    deviation_before=round(deviation_before, 4),
                    rescaled=False,
                    within_tolerance=True,
                    tolerance=self.tolerance,
                ),
            )

        factor = clamp_scale(target / before)
        rescaled_ingredients = scale_ingredients(meal_plan.meal_definition.ingredients, factor)
        meal_plan.meal_definition.ingredients = rescaled_ingredients
        meal_plan.portion_scaling.scale_factor = round(scaling.scale_factor * factor, 2)

        # Exactly one retry. Whatever this produces is what ships.
        nutrition = self.nutrition_agent.calculate_meal_macros(ingredients=rescaled_ingredients)
        after = nutrition.total_calories
        # No fallback: a retry that verifies to 0 kcal missed the target entirely
        # (deviation 1.0), and reporting deviation_before would understate it.
        deviation_after = abs(after - target) / target

        meal_plan.metadata.warnings.append(
            f"Rescaled portions by {factor:.2f} after verified nutrition deviated "
            f"{deviation_before:.0%} from the {target} kcal target."
        )
        return (
            meal_plan,
            nutrition,
            ReconciliationMetadata(
                target_meal_calories=target,
                verified_calories_before=round(before, 1),
                deviation_before=round(deviation_before, 4),
                rescaled=True,
                verified_calories_after=round(after, 1),
                deviation_after=round(deviation_after, 4),
                within_tolerance=deviation_after <= self.tolerance,
                tolerance=self.tolerance,
            ),
        )

    def _calorie_request(
        self, request: MealRequest, profile: dict[str, Any]
    ) -> CalorieExpenditureRequest:
        """Build a calorie request, preferring explicit biometrics over the profile.

        Args:
            request: The meal-plan request, whose biometric fields are optional.
            profile: The pre-fetched profile, used to fill any field the request omits.

        Returns:
            A CalorieExpenditureRequest populated from the request or the profile.
        """
        return CalorieExpenditureRequest(
            age=request.age if request.age is not None else profile["age"],
            sex=request.sex if request.sex is not None else profile["gender"],
            height_cm=(request.height_cm if request.height_cm is not None else profile["height"]),
            weight_kg=(request.weight_kg if request.weight_kg is not None else profile["weight"]),
            activity_multiplier=(
                request.activity_multiplier
                if request.activity_multiplier is not None
                else profile["workout_level"]
            ),
            duration_minutes=request.duration_minutes,
            heart_rate_bpm=request.heart_rate_bpm,
            body_temp_c=request.body_temp_c,
            goal=request.goal,
            health_conditions=request.health_conditions,
        )


def _nutrition_attributes(nutrition: MealNutrition) -> dict[str, object]:
    """How the meal's nutrition was sourced: a status and per-level counts."""
    levels = [ingredient.verification for ingredient in nutrition.ingredients_macros]
    return {
        "nutrition.status": nutrition.nutrition_status,
        "nutrition.verified_external_count": levels.count("verified_external"),
        "nutrition.trusted_local_count": levels.count("trusted_local"),
        "nutrition.estimated_count": levels.count("estimated"),
    }
