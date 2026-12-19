"""Rebalance one meal's portions so its macro split sits inside the adult AMDR.

Portion scaling multiplies every ingredient by one factor, which hits a calorie
target but leaves the macro split exactly as the template has it. Here each
ingredient gets its own factor. Both the calorie total and each macro's share
of energy are linear in those factors, so finding factors that satisfy them is
a small linear programme:

- each factor stays within ``[MIN_FACTOR, MAX_FACTOR]`` of the current portion;
- calories land within ``CALORIE_BAND`` of the meal target;
- protein, carbohydrate and fat each sit inside AMDR, ``SHARE_MARGIN`` in from
  each bound so rounding to 5 g does not push a share back out;
- the total change, the sum of ``|factor - 1|``, plus ``CALORIE_WEIGHT`` times
  the calorie deviation, is as small as possible. So a meal changes as little
  as it must, and lands as close to its calorie target as the bounds allow.

The per-gram figures come from verified nutrition, so the balance uses whatever
source verification used. The owner set AMDR as the target on 2026-10-17 (DEC-25).
"""

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp

from .portions import GRAM_STEP

AMDR_PERCENT = {"protein": (10.0, 35.0), "carbs": (45.0, 65.0), "fat": (20.0, 35.0)}
"""Adult AMDR, as a percentage of energy: macro -> (low, high)."""

KCAL_PER_GRAM = {"protein": 4.0, "carbs": 4.0, "fat": 9.0}

CALORIE_TARGET = 0.10
"""The owner's acceptance target (DEC-25): shipped calories within 10% of the meal
target. A meal inside it, with every macro inside AMDR, is not rebalanced."""

MIN_FACTOR = 0.5
MAX_FACTOR = 2.0
CALORIE_BAND = 0.05
SHARE_MARGIN = 1.0
RETRY_SHARE_MARGIN = 2.0
"""A wider margin, tried only when portions solved at ``SHARE_MARGIN`` miss the
targets once rounded and re-verified. A 350 kcal Chicken Fried Rice with 10 g of
oil rounded to 44.7% carbohydrate at 1 point (DEC-28); requiring 2 points of
every meal instead left Turkey Chili Bowl, Beef Taco Salad and Turkey Sweet
Potato Hash with no solution (Codex, 2026-10-19)."""
CALORIE_WEIGHT = 10.0
"""A 10% calorie miss costs as much as changing one portion by its whole size."""


@dataclass(frozen=True)
class IngredientEnergy:
    """One ingredient's calories and macro grams at its current portion."""

    calories: float
    protein_g: float
    carbs_g: float
    fat_g: float


def macro_percentages(protein_g: float, carbs_g: float, fat_g: float) -> dict[str, float]:
    """Each macro's share of the calories the three macros supply.

    Args:
        protein_g: Grams of protein.
        carbs_g: Grams of carbohydrate.
        fat_g: Grams of fat.

    Returns:
        Percentages keyed by macro, at full precision so a share just outside
        a range is not rounded into it; all zero when the macros supply no
        energy.
    """
    energy = {
        "protein": protein_g * KCAL_PER_GRAM["protein"],
        "carbs": carbs_g * KCAL_PER_GRAM["carbs"],
        "fat": fat_g * KCAL_PER_GRAM["fat"],
    }
    total = sum(energy.values())
    if total <= 0:
        return {macro: 0.0 for macro in energy}
    return {macro: 100 * kcal / total for macro, kcal in energy.items()}


def in_amdr(percentages: dict[str, float]) -> dict[str, bool]:
    """Whether each macro's share falls inside its AMDR range, inclusive."""
    return {
        macro: AMDR_PERCENT[macro][0] <= percentages[macro] <= AMDR_PERCENT[macro][1]
        for macro in AMDR_PERCENT
    }


def balance_factors(
    ingredients: Sequence[IngredientEnergy],
    target_calories: float,
    share_margin: float | None = None,
) -> list[float] | None:
    """Find per-ingredient factors that put the meal on target and inside AMDR.

    Args:
        ingredients: Each ingredient's energy at its current portion.
        target_calories: The meal's calorie target.
        share_margin: Points inside each AMDR bound to aim for; ``SHARE_MARGIN``
            when omitted.

    Returns:
        One factor per ingredient, in order, or None when no factors within
        the bounds satisfy every constraint.
    """
    margin = SHARE_MARGIN if share_margin is None else share_margin
    count = len(ingredients)
    if count == 0 or target_calories <= 0:
        return None
    cost, rows, upper = _programme(ingredients, target_calories, margin)
    result = linprog(
        c=cost,
        A_ub=rows,
        b_ub=upper,
        bounds=[(MIN_FACTOR, MAX_FACTOR)] * count + [(0, None)] * (count + 1),
        method="highs",
    )
    if not result.success:
        return None
    return [float(factor) for factor in result.x[:count]]


def balance_steps(
    grams: Sequence[int],
    ingredients: Sequence[IngredientEnergy],
    target_calories: float,
    share_margin: float | None = None,
) -> list[int] | None:
    """Solve the same programme in whole 5 g steps, so nothing is rounded afterwards.

    ``balance_factors`` answers in exact factors that ship rounded to 5 g. On a
    small meal one step is a large share: at a 356 to 386 kcal target, Tuna
    Pasta Salad's solved 7 g of oil ships as 5 g or 10 g, and either misses AMDR
    (2026-11-22 workout check). Here each portion is a whole number of steps
    within the same factor bounds, and the solver may move a different
    ingredient instead, such as less tuna with the 10 g of oil.

    Args:
        grams: Each ingredient's current portion in grams, all above zero.
        ingredients: Each ingredient's energy at its current portion.
        target_calories: The meal's calorie target.
        share_margin: Points inside each AMDR bound; ``SHARE_MARGIN`` when omitted.

    Returns:
        Portions in grams, each a multiple of 5 g and at least 5 g, or None when
        no such portions satisfy every constraint.
    """
    margin = SHARE_MARGIN if share_margin is None else share_margin
    count = len(ingredients)
    if count == 0 or target_calories <= 0 or len(grams) != count or min(grams) <= 0:
        return None
    cost, rows, upper = _programme(ingredients, target_calories, margin)
    # Substitute factor_i = GRAM_STEP * steps_i / grams_i.
    per_step = np.array([GRAM_STEP / portion for portion in grams])
    rows = rows.copy()
    rows[:, :count] *= per_step
    low = [max(1, int(np.ceil(MIN_FACTOR * g / GRAM_STEP - 1e-9))) for g in grams]
    high = [int(np.floor(MAX_FACTOR * g / GRAM_STEP + 1e-9)) for g in grams]
    if any(lo > hi for lo, hi in zip(low, high, strict=True)):
        return None
    result = milp(
        c=cost,
        constraints=LinearConstraint(rows, -np.inf, upper),
        integrality=np.concatenate([np.ones(count), np.zeros(count + 1)]),
        bounds=Bounds(
            np.concatenate([low, np.zeros(count + 1)]),
            np.concatenate([high, np.full(count + 1, np.inf)]),
        ),
    )
    if not result.success:
        return None
    return [int(round(steps)) * GRAM_STEP for steps in result.x[:count]]


def _programme(
    ingredients: Sequence[IngredientEnergy], target_calories: float, margin: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The balance as ``cost @ x`` minimised subject to ``rows @ x <= upper``.

    Variables: the factors f, slacks d_i >= |f_i - 1|, and u >= the calorie
    deviation as a fraction of the target. Calories are scaled by the target.
    """
    count = len(ingredients)
    calories = np.array([item.calories for item in ingredients]) / target_calories
    macro_kcal = {
        "protein": np.array([item.protein_g for item in ingredients]) * KCAL_PER_GRAM["protein"],
        "carbs": np.array([item.carbs_g for item in ingredients]) * KCAL_PER_GRAM["carbs"],
        "fat": np.array([item.fat_g for item in ingredients]) * KCAL_PER_GRAM["fat"],
    }
    energy = sum(macro_kcal.values())
    rows: list[np.ndarray] = []
    upper: list[float] = []

    def add(row_f: np.ndarray, bound: float, row_d: np.ndarray | None = None, u: float = 0.0):
        row_d = np.zeros(count) if row_d is None else row_d
        rows.append(np.concatenate([row_f, row_d, [u]]))
        upper.append(bound)

    add(calories, 1 + CALORIE_BAND)
    add(-calories, -(1 - CALORIE_BAND))
    add(calories, 1.0, u=-1.0)  # deviation above the target <= u
    add(-calories, -1.0, u=-1.0)  # deviation below the target <= u
    for macro, (low, high) in AMDR_PERCENT.items():
        low_share = (low + margin) / 100
        high_share = (high - margin) / 100
        add(macro_kcal[macro] - high_share * energy, 0.0)  # share <= high
        add(low_share * energy - macro_kcal[macro], 0.0)  # share >= low
    identity = np.eye(count)
    for index in range(count):
        add(identity[index], 1.0, -identity[index])  # f - d <= 1
        add(-identity[index], -1.0, -identity[index])  # -f - d <= -1
    cost = np.concatenate([np.zeros(count), np.ones(count), [CALORIE_WEIGHT]])
    return cost, np.vstack(rows), np.array(upper)
