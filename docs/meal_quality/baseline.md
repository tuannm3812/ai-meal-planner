## Measured

- calorie_model_version: `hist_gradient_boosting_deep_v0.1.0`
- calorie_model_sha256: `33a154b3d5807af1e2dd53ee69dc250e3f9a4429bfed90260e27671eac168c95`
- meal_corpus_sha256: `cebde36f88214e2bb08e21243f64c99046e13c131ea038931209dc2d4423b33c`
- meal_count: `76`
- retriever: `tfidf_vector_retriever_v0.1`
- nutrition_source: `local_tables`

## Summary

- Plans: 72 (fallback 11, matched 61).
- **Meeting the targets** (calories within 10%, all macros in AMDR): 72 of 72.
- Within the 10% calorie target: 72 of 72 scaled plans.
- Within the service's 15% retry tolerance: 72 of 72 scaled plans.
- Calorie deviation: median 0.6%, 90th percentile 3.8%, max 9.9%.
- Rescaled by reconciliation: 0. First-pass scaling clamped: 27.
- Meal target as a share of the daily budget: 18.6% to 29.2%.
- Daily budget across profiles: 1200.0 to 4566.9 kcal.
- Macro share inside AMDR: protein 72, carbs 72, fat 72; all three 72 of 72.
- Plans with at least one estimated ingredient: 68 of 72.
- Plans with at least one USDA-verified ingredient: 0 of 72.
- Corpus matches scoring below 0.25: 0.

## Plans

| Scenario | Status | Meal | Target | Verified | Dev. | Scale | P/C/F % | Score |
|---|---|---|---:|---:|---:|---:|---|---:|
| chicken fried rice / older sedentary woman, losing | matched | Chicken Fried Rice | 350 | 363.4 | 3.8% | 0.65 | 29/46/26 | 0.999 |
| high-protein burger / older sedentary woman, losing | matched | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing | matched | Tuna Pasta Salad | 350 | 351.0 | 0.3% | 0.65 | 24/46/30 | 0.612 |
| salmon dinner / older sedentary woman, losing | matched | Salmon Noodle Bowl | 350 | 345.9 | 1.2% | 0.65 | 18/48/34 | 0.566 |
| steak and rice / older sedentary woman, losing | matched | Lean Steak Rice Plate | 350 | 349.0 | 0.3% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing | matched | Chickpea Curry Bowl | 350 | 348.9 | 0.3% | 0.65 | 16/62/23 | 0.435 |
| breakfast oats / older sedentary woman, losing | matched | Banana Oat Protein Bowl | 350 | 384.5 | 9.9% | 0.82 | 16/64/21 | 0.594 |
| taco bowl / older sedentary woman, losing | matched | Shrimp Taco Bowl | 350 | 347.7 | 0.7% | 0.86 | 30/46/24 | 0.664 |
| light soup / older sedentary woman, losing | matched | Chicken Vegetable Soup Bowl | 350 | 349.1 | 0.3% | 0.65 | 33/46/22 | 0.742 |
| sushi / older sedentary woman, losing | matched | Tuna Sushi Bowl | 350 | 346.7 | 0.9% | 0.73 | 33/47/21 | 0.594 |
| pizza / older sedentary woman, losing | fallback | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 |  |
| chocolate dessert / older sedentary woman, losing | fallback | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 |  |
| chicken fried rice / average man, maintaining | matched | Chicken Fried Rice | 820 | 815.3 | 0.6% | 1.13 | 30/46/24 | 0.999 |
| high-protein burger / average man, maintaining | matched | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining | matched | Tuna Pasta Salad | 820 | 825.5 | 0.7% | 1.42 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining | matched | Salmon Noodle Bowl | 820 | 798.4 | 2.6% | 1.28 | 22/46/32 | 0.566 |
| steak and rice / average man, maintaining | matched | Lean Steak Rice Plate | 820 | 825.2 | 0.6% | 1.39 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining | matched | Chickpea Curry Bowl | 820 | 816.9 | 0.4% | 1.48 | 15/59/26 | 0.435 |
| breakfast oats / average man, maintaining | matched | Banana Oat Protein Bowl | 820 | 771.1 | 6.0% | 1.6 | 16/63/22 | 0.594 |
| taco bowl / average man, maintaining | matched | Shrimp Taco Bowl | 820 | 824.4 | 0.5% | 1.6 | 31/48/21 | 0.664 |
| light soup / average man, maintaining | matched | Chicken Vegetable Soup Bowl | 820 | 821.0 | 0.1% | 1.48 | 29/46/26 | 0.742 |
| sushi / average man, maintaining | matched | Tuna Sushi Bowl | 820 | 822.1 | 0.3% | 1.6 | 33/46/21 | 0.594 |
| pizza / average man, maintaining | fallback | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 |  |
| chocolate dessert / average man, maintaining | fallback | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 |  |
| chicken fried rice / active woman, maintaining | matched | Chicken Fried Rice | 703 | 708.3 | 0.8% | 0.97 | 29/46/25 | 0.999 |
| high-protein burger / active woman, maintaining | matched | High-Protein Turkey Burger Bowl | 703 | 695.9 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining | matched | Tuna Pasta Salad | 703 | 690.9 | 1.7% | 1.22 | 30/45/25 | 0.612 |
| salmon dinner / active woman, maintaining | matched | Salmon Noodle Bowl | 703 | 683.6 | 2.8% | 1.09 | 21/45/33 | 0.566 |
| steak and rice / active woman, maintaining | matched | Lean Steak Rice Plate | 703 | 704.1 | 0.2% | 1.19 | 26/46/28 | 0.864 |
| spicy curry / active woman, maintaining | matched | Chickpea Curry Bowl | 703 | 719.7 | 2.4% | 1.27 | 15/58/28 | 0.435 |
| breakfast oats / active woman, maintaining | matched | Banana Oat Protein Bowl | 703 | 771.1 | 9.7% | 1.6 | 16/63/22 | 0.594 |
| taco bowl / active woman, maintaining | matched | Shrimp Taco Bowl | 703 | 704.7 | 0.2% | 1.6 | 32/46/22 | 0.664 |
| light soup / active woman, maintaining | matched | Chicken Vegetable Soup Bowl | 703 | 705.5 | 0.4% | 1.26 | 27/46/28 | 0.742 |
| sushi / active woman, maintaining | matched | Tuna Sushi Bowl | 703 | 706.4 | 0.5% | 1.46 | 33/46/21 | 0.594 |
| pizza / active woman, maintaining | fallback | High-Protein Turkey Burger Bowl | 703 | 695.9 | 1.0% | 1.6 | 31/46/23 |  |
| chocolate dessert / active woman, maintaining | fallback | High-Protein Turkey Burger Bowl | 703 | 695.9 | 1.0% | 1.6 | 31/46/23 |  |
| chicken fried rice / large athlete, gaining | matched | Chicken Fried Rice | 850 | 849.6 | 0.0% | 1.17 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining | matched | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining | matched | Tuna Pasta Salad | 850 | 844.5 | 0.6% | 1.47 | 28/46/26 | 0.612 |
| salmon dinner / large athlete, gaining | matched | Salmon Noodle Bowl | 850 | 828.8 | 2.5% | 1.32 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining | matched | Lean Steak Rice Plate | 850 | 848.7 | 0.2% | 1.44 | 24/46/30 | 0.864 |
| spicy curry / large athlete, gaining | matched | Chickpea Curry Bowl | 850 | 848.7 | 0.2% | 1.53 | 15/59/25 | 0.435 |
| breakfast oats / large athlete, gaining | matched | Banana Oat Protein Bowl | 850 | 771.1 | 9.3% | 1.6 | 16/63/22 | 0.594 |
| taco bowl / large athlete, gaining | matched | Shrimp Taco Bowl | 850 | 849.0 | 0.1% | 1.6 | 30/49/21 | 0.664 |
| light soup / large athlete, gaining | matched | Chicken Vegetable Soup Bowl | 850 | 849.4 | 0.1% | 1.53 | 29/46/25 | 0.742 |
| sushi / large athlete, gaining | matched | Tuna Sushi Bowl | 850 | 848.9 | 0.1% | 1.6 | 33/46/21 | 0.594 |
| pizza / large athlete, gaining | fallback | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 |  |
| chocolate dessert / large athlete, gaining | fallback | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 |  |
| chicken fried rice / average man, maintaining [vegan] | matched | Tofu Fried Rice | 820 | 823.2 | 0.4% | 1.3 | 23/46/31 | 0.637 |
| high-protein burger / average man, maintaining [vegan] | fallback | High-Protein Asian Tofu Noodle Bowl | 820 | 817.2 | 0.3% | 1.28 | 24/52/23 |  |
| creamy pasta / average man, maintaining [vegan] | matched | Lentil Bolognese Pasta | 820 | 793.0 | 3.3% | 1.16 | 18/61/21 | 0.37 |
| salmon dinner / average man, maintaining [vegan] | fallback | High-Protein Asian Tofu Noodle Bowl | 820 | 817.2 | 0.3% | 1.28 | 24/52/23 |  |
| steak and rice / average man, maintaining [vegan] | matched | Tempeh Quinoa Power Bowl | 820 | 827.0 | 0.9% | 1.43 | 21/46/33 | 0.52 |
| spicy curry / average man, maintaining [vegan] | matched | Chickpea Curry Bowl | 820 | 816.9 | 0.4% | 1.48 | 15/59/26 | 0.484 |
| chicken fried rice / average man, maintaining [hypertension] | matched | Chicken Fried Rice | 820 | 818.2 | 0.2% | 1.13 | 30/46/24 | 0.999 |
| high-protein burger / average man, maintaining [hypertension] | matched | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining [hypertension] | matched | Tuna Pasta Salad | 820 | 825.5 | 0.7% | 1.42 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining [hypertension] | matched | Salmon Noodle Bowl | 820 | 798.4 | 2.6% | 1.28 | 22/46/32 | 0.566 |
| steak and rice / average man, maintaining [hypertension] | matched | Lean Steak Rice Plate | 820 | 825.2 | 0.6% | 1.39 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining [hypertension] | matched | Chickpea Curry Bowl | 820 | 816.9 | 0.4% | 1.48 | 15/59/26 | 0.435 |
| chicken fried rice / average man, maintaining [kidney disease] | matched | Low-Sodium Chicken Rice Bowl | 820 | 821.2 | 0.1% | 1.46 | 32/46/22 | 0.511 |
| high-protein burger / average man, maintaining [kidney disease] | matched | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining [kidney disease] | matched | Tuna Pasta Salad | 820 | 825.5 | 0.7% | 1.42 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining [kidney disease] | matched | Salmon Noodle Bowl | 820 | 798.4 | 2.6% | 1.28 | 22/46/32 | 0.566 |
| steak and rice / average man, maintaining [kidney disease] | matched | Lean Steak Rice Plate | 820 | 825.2 | 0.6% | 1.39 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining [kidney disease] | fallback | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 |  |
| chicken fried rice / average man, maintaining [celiac] | matched | Chicken Fried Rice | 820 | 818.2 | 0.2% | 1.13 | 30/46/24 | 0.999 |
| high-protein burger / average man, maintaining [celiac] | matched | High-Protein Turkey Burger Bowl | 820 | 817.4 | 0.3% | 1.6 | 28/46/26 | 0.656 |
| creamy pasta / average man, maintaining [celiac] | matched | Tuna Pasta Salad | 820 | 822.1 | 0.3% | 1.41 | 26/49/26 | 0.612 |
| salmon dinner / average man, maintaining [celiac] | matched | Salmon Noodle Bowl | 820 | 798.4 | 2.6% | 1.28 | 22/46/32 | 0.566 |
| steak and rice / average man, maintaining [celiac] | matched | Lean Steak Rice Plate | 820 | 825.2 | 0.6% | 1.39 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining [celiac] | matched | Chickpea Curry Bowl | 820 | 816.9 | 0.4% | 1.48 | 15/59/26 | 0.435 |

## Guardrails

Run against a controlled corpus with no plant-based meal (`guardrail_meals.json`, sha256 `9e4f5300321f`). As expected: 5 of 5.

| Scenario | Expected | Got | Meal | As expected |
|---|---|---|---|---|
| steak and rice / average man, maintaining | matched | matched | Lean Steak Rice Plate | yes |
| tofu bowl / average man, maintaining [vegan] | fallback | fallback | Tofu Rice Bowl | yes |
| pasta / average man, maintaining [vegan] | fallback | fallback | High-Protein Asian Tofu Noodle Bowl | yes |
| tofu bowl / average man, maintaining [vegan, soy allergy, kidney disease] | infeasible | infeasible |  | yes |
| pasta / average man, maintaining [vegan, soy allergy, kidney disease] | infeasible | infeasible |  | yes |
