## Measured

- calorie_model_version: `hist_gradient_boosting_deep_v0.1.0`
- calorie_model_sha256: `33a154b3d5807af1e2dd53ee69dc250e3f9a4429bfed90260e27671eac168c95`
- meal_corpus_sha256: `cebde36f88214e2bb08e21243f64c99046e13c131ea038931209dc2d4423b33c`
- meal_count: `76`
- retriever: `tfidf_vector_retriever_v0.1`
- nutrition_source: `local_tables`

## Summary

- Plans: 144 (matched 144).
- **Meeting the targets** (calories within 10%, all macros in AMDR): 144 of 144.
- Within the 10% calorie target: 144 of 144 scaled plans.
- Within the service's 15% retry tolerance: 144 of 144 scaled plans.
- Calorie deviation: median 0.5%, 90th percentile 2.6%, max 4.5%.
- Rescaled by reconciliation: 0. First-pass scaling clamped: 36.
- Meal target as a share of the daily budget: 18.6% to 29.2%.
- Daily budget across profiles: 1200.0 to 4566.9 kcal.
- Macro share inside AMDR: protein 144, carbs 144, fat 144; all three 144 of 144.
- Plans with at least one estimated ingredient: 144 of 144.
- Plans with at least one USDA-verified ingredient: 0 of 144.
- Corpus matches scoring below 0.25: 0.

## Plans

| Scenario | Status | Meal | Target | Verified | Dev. | Scale | P/C/F % | Score |
|---|---|---|---:|---:|---:|---:|---|---:|
| chicken fried rice / older sedentary woman, losing / workout not given | matched | Chicken Fried Rice | 350 | 363.4 | 3.8% | 0.65 | 29/46/26 | 0.999 |
| high-protein burger / older sedentary woman, losing / workout not given | matched | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / workout not given | matched | Tuna Pasta Salad | 350 | 351.0 | 0.3% | 0.65 | 24/46/30 | 0.612 |
| salmon dinner / older sedentary woman, losing / workout not given | matched | Salmon Noodle Bowl | 350 | 345.9 | 1.2% | 0.65 | 18/48/34 | 0.566 |
| steak and rice / older sedentary woman, losing / workout not given | matched | Lean Steak Rice Plate | 350 | 349.0 | 0.3% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing / workout not given | matched | Chickpea Curry Bowl | 350 | 348.9 | 0.3% | 0.65 | 16/62/23 | 0.435 |
| chicken fried rice / older sedentary woman, losing / rest day | matched | Chicken Fried Rice | 350 | 363.4 | 3.8% | 0.65 | 29/46/26 | 0.999 |
| high-protein burger / older sedentary woman, losing / rest day | matched | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / rest day | matched | Tuna Pasta Salad | 350 | 351.0 | 0.3% | 0.65 | 24/46/30 | 0.612 |
| salmon dinner / older sedentary woman, losing / rest day | matched | Salmon Noodle Bowl | 350 | 345.9 | 1.2% | 0.65 | 18/48/34 | 0.566 |
| steak and rice / older sedentary woman, losing / rest day | matched | Lean Steak Rice Plate | 350 | 349.0 | 0.3% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing / rest day | matched | Chickpea Curry Bowl | 350 | 348.9 | 0.3% | 0.65 | 16/62/23 | 0.435 |
| chicken fried rice / older sedentary woman, losing / 20 min walk at 95 bpm | matched | Chicken Fried Rice | 350 | 363.4 | 3.8% | 0.65 | 29/46/26 | 0.999 |
| high-protein burger / older sedentary woman, losing / 20 min walk at 95 bpm | matched | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / 20 min walk at 95 bpm | matched | Tuna Pasta Salad | 350 | 351.0 | 0.3% | 0.65 | 24/46/30 | 0.612 |
| salmon dinner / older sedentary woman, losing / 20 min walk at 95 bpm | matched | Salmon Noodle Bowl | 350 | 345.9 | 1.2% | 0.65 | 18/48/34 | 0.566 |
| steak and rice / older sedentary woman, losing / 20 min walk at 95 bpm | matched | Lean Steak Rice Plate | 350 | 349.0 | 0.3% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing / 20 min walk at 95 bpm | matched | Chickpea Curry Bowl | 350 | 348.9 | 0.3% | 0.65 | 16/62/23 | 0.435 |
| chicken fried rice / older sedentary woman, losing / 30 min jog at 120 bpm | matched | Chicken Fried Rice | 350 | 363.4 | 3.8% | 0.65 | 29/46/26 | 0.999 |
| high-protein burger / older sedentary woman, losing / 30 min jog at 120 bpm | matched | High-Protein Turkey Burger Bowl | 350 | 351.7 | 0.5% | 0.82 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / 30 min jog at 120 bpm | matched | Tuna Pasta Salad | 350 | 351.0 | 0.3% | 0.65 | 24/46/30 | 0.612 |
| salmon dinner / older sedentary woman, losing / 30 min jog at 120 bpm | matched | Salmon Noodle Bowl | 350 | 345.9 | 1.2% | 0.65 | 18/48/34 | 0.566 |
| steak and rice / older sedentary woman, losing / 30 min jog at 120 bpm | matched | Lean Steak Rice Plate | 350 | 349.0 | 0.3% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing / 30 min jog at 120 bpm | matched | Chickpea Curry Bowl | 350 | 348.9 | 0.3% | 0.65 | 16/62/23 | 0.435 |
| chicken fried rice / older sedentary woman, losing / 60 min run at 140 bpm | matched | Chicken Fried Rice | 374 | 369.9 | 1.1% | 0.65 | 28/46/25 | 0.999 |
| high-protein burger / older sedentary woman, losing / 60 min run at 140 bpm | matched | High-Protein Turkey Burger Bowl | 374 | 374.6 | 0.2% | 0.88 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / 60 min run at 140 bpm | matched | Tuna Pasta Salad | 374 | 374.2 | 0.1% | 0.65 | 24/47/28 | 0.612 |
| salmon dinner / older sedentary woman, losing / 60 min run at 140 bpm | matched | Salmon Noodle Bowl | 374 | 374.5 | 0.1% | 0.65 | 18/49/33 | 0.566 |
| steak and rice / older sedentary woman, losing / 60 min run at 140 bpm | matched | Lean Steak Rice Plate | 374 | 375.9 | 0.5% | 0.65 | 26/46/28 | 0.864 |
| spicy curry / older sedentary woman, losing / 60 min run at 140 bpm | matched | Chickpea Curry Bowl | 374 | 358.3 | 4.2% | 0.67 | 16/62/22 | 0.435 |
| chicken fried rice / older sedentary woman, losing / 90 min ride at 135 bpm | matched | Chicken Fried Rice | 443 | 441.9 | 0.2% | 0.65 | 30/47/23 | 0.999 |
| high-protein burger / older sedentary woman, losing / 90 min ride at 135 bpm | matched | High-Protein Turkey Burger Bowl | 443 | 441.1 | 0.4% | 1.04 | 31/46/23 | 0.656 |
| creamy pasta / older sedentary woman, losing / 90 min ride at 135 bpm | matched | Tuna Pasta Salad | 443 | 445.5 | 0.6% | 0.77 | 29/46/25 | 0.612 |
| salmon dinner / older sedentary woman, losing / 90 min ride at 135 bpm | matched | Salmon Noodle Bowl | 443 | 436.0 | 1.6% | 0.69 | 20/46/34 | 0.566 |
| steak and rice / older sedentary woman, losing / 90 min ride at 135 bpm | matched | Lean Steak Rice Plate | 443 | 449.4 | 1.4% | 0.75 | 21/46/33 | 0.864 |
| spicy curry / older sedentary woman, losing / 90 min ride at 135 bpm | matched | Chickpea Curry Bowl | 443 | 458.7 | 3.5% | 0.8 | 15/57/28 | 0.435 |
| chicken fried rice / average man, maintaining / workout not given | matched | Chicken Fried Rice | 820 | 815.3 | 0.6% | 1.13 | 30/46/24 | 0.999 |
| high-protein burger / average man, maintaining / workout not given | matched | High-Protein Turkey Burger Bowl | 820 | 811.4 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / workout not given | matched | Tuna Pasta Salad | 820 | 825.5 | 0.7% | 1.42 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining / workout not given | matched | Salmon Noodle Bowl | 820 | 798.4 | 2.6% | 1.28 | 22/46/32 | 0.566 |
| steak and rice / average man, maintaining / workout not given | matched | Lean Steak Rice Plate | 820 | 825.2 | 0.6% | 1.39 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining / workout not given | matched | Chickpea Curry Bowl | 820 | 816.9 | 0.4% | 1.48 | 15/59/26 | 0.435 |
| chicken fried rice / average man, maintaining / rest day | matched | Chicken Fried Rice | 601 | 603.1 | 0.3% | 0.83 | 27/46/27 | 0.999 |
| high-protein burger / average man, maintaining / rest day | matched | High-Protein Turkey Burger Bowl | 601 | 595.2 | 1.0% | 1.41 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / rest day | matched | Tuna Pasta Salad | 601 | 604.8 | 0.6% | 1.04 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining / rest day | matched | Salmon Noodle Bowl | 601 | 602.0 | 0.2% | 0.93 | 21/46/33 | 0.566 |
| steak and rice / average man, maintaining / rest day | matched | Lean Steak Rice Plate | 601 | 602.7 | 0.3% | 1.02 | 24/46/30 | 0.864 |
| spicy curry / average man, maintaining / rest day | matched | Chickpea Curry Bowl | 601 | 594.7 | 1.0% | 1.08 | 15/60/24 | 0.435 |
| chicken fried rice / average man, maintaining / 20 min walk at 95 bpm | matched | Chicken Fried Rice | 626 | 629.1 | 0.5% | 0.86 | 27/46/27 | 0.999 |
| high-protein burger / average man, maintaining / 20 min walk at 95 bpm | matched | High-Protein Turkey Burger Bowl | 626 | 630.4 | 0.7% | 1.47 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / 20 min walk at 95 bpm | matched | Tuna Pasta Salad | 626 | 618.1 | 1.3% | 1.08 | 28/46/27 | 0.612 |
| salmon dinner / average man, maintaining / 20 min walk at 95 bpm | matched | Salmon Noodle Bowl | 626 | 632.4 | 1.0% | 0.97 | 21/46/33 | 0.566 |
| steak and rice / average man, maintaining / 20 min walk at 95 bpm | matched | Lean Steak Rice Plate | 626 | 626.1 | 0.0% | 1.06 | 25/46/29 | 0.864 |
| spicy curry / average man, maintaining / 20 min walk at 95 bpm | matched | Chickpea Curry Bowl | 626 | 611.1 | 2.4% | 1.13 | 15/60/24 | 0.435 |
| chicken fried rice / average man, maintaining / 30 min jog at 120 bpm | matched | Chicken Fried Rice | 666 | 662.0 | 0.6% | 0.92 | 28/46/26 | 0.999 |
| high-protein burger / average man, maintaining / 30 min jog at 120 bpm | matched | High-Protein Turkey Burger Bowl | 666 | 660.7 | 0.8% | 1.57 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / 30 min jog at 120 bpm | matched | Tuna Pasta Salad | 666 | 671.9 | 0.9% | 1.15 | 29/46/25 | 0.612 |
| salmon dinner / average man, maintaining / 30 min jog at 120 bpm | matched | Salmon Noodle Bowl | 666 | 673.2 | 1.1% | 1.04 | 21/46/33 | 0.566 |
| steak and rice / average man, maintaining / 30 min jog at 120 bpm | matched | Lean Steak Rice Plate | 666 | 666.0 | 0.0% | 1.13 | 25/46/29 | 0.864 |
| spicy curry / average man, maintaining / 30 min jog at 120 bpm | matched | Chickpea Curry Bowl | 666 | 650.8 | 2.3% | 1.2 | 16/61/23 | 0.435 |
| chicken fried rice / average man, maintaining / 60 min run at 140 bpm | matched | Chicken Fried Rice | 735 | 732.8 | 0.3% | 1.01 | 29/46/25 | 0.999 |
| high-protein burger / average man, maintaining / 60 min run at 140 bpm | matched | High-Protein Turkey Burger Bowl | 735 | 736.9 | 0.3% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / 60 min run at 140 bpm | matched | Tuna Pasta Salad | 735 | 731.5 | 0.5% | 1.27 | 30/46/24 | 0.612 |
| salmon dinner / average man, maintaining / 60 min run at 140 bpm | matched | Salmon Noodle Bowl | 735 | 724.3 | 1.5% | 1.14 | 22/45/33 | 0.566 |
| steak and rice / average man, maintaining / 60 min run at 140 bpm | matched | Lean Steak Rice Plate | 735 | 737.7 | 0.4% | 1.25 | 26/46/28 | 0.864 |
| spicy curry / average man, maintaining / 60 min run at 140 bpm | matched | Chickpea Curry Bowl | 735 | 751.4 | 2.2% | 1.32 | 15/58/27 | 0.435 |
| chicken fried rice / average man, maintaining / 90 min ride at 135 bpm | matched | Chicken Fried Rice | 802 | 800.5 | 0.2% | 1.1 | 30/46/24 | 0.999 |
| high-protein burger / average man, maintaining / 90 min ride at 135 bpm | matched | High-Protein Turkey Burger Bowl | 802 | 798.4 | 0.4% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / average man, maintaining / 90 min ride at 135 bpm | matched | Tuna Pasta Salad | 802 | 802.3 | 0.0% | 1.39 | 27/46/27 | 0.612 |
| salmon dinner / average man, maintaining / 90 min ride at 135 bpm | matched | Salmon Noodle Bowl | 802 | 788.0 | 1.7% | 1.25 | 21/47/32 | 0.566 |
| steak and rice / average man, maintaining / 90 min ride at 135 bpm | matched | Lean Steak Rice Plate | 802 | 802.8 | 0.1% | 1.36 | 23/46/31 | 0.864 |
| spicy curry / average man, maintaining / 90 min ride at 135 bpm | matched | Chickpea Curry Bowl | 802 | 807.5 | 0.7% | 1.45 | 15/59/26 | 0.435 |
| chicken fried rice / active woman, maintaining / workout not given | matched | Chicken Fried Rice | 703 | 708.3 | 0.8% | 0.97 | 29/46/25 | 0.999 |
| high-protein burger / active woman, maintaining / workout not given | matched | High-Protein Turkey Burger Bowl | 703 | 695.9 | 1.0% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / workout not given | matched | Tuna Pasta Salad | 703 | 690.9 | 1.7% | 1.22 | 30/45/25 | 0.612 |
| salmon dinner / active woman, maintaining / workout not given | matched | Salmon Noodle Bowl | 703 | 683.6 | 2.8% | 1.09 | 21/45/33 | 0.566 |
| steak and rice / active woman, maintaining / workout not given | matched | Lean Steak Rice Plate | 703 | 704.1 | 0.2% | 1.19 | 26/46/28 | 0.864 |
| spicy curry / active woman, maintaining / workout not given | matched | Chickpea Curry Bowl | 703 | 719.7 | 2.4% | 1.27 | 15/58/28 | 0.435 |
| chicken fried rice / active woman, maintaining / rest day | matched | Chicken Fried Rice | 457 | 456.7 | 0.1% | 0.65 | 31/47/23 | 0.999 |
| high-protein burger / active woman, maintaining / rest day | matched | High-Protein Turkey Burger Bowl | 457 | 454.1 | 0.6% | 1.07 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / rest day | matched | Tuna Pasta Salad | 457 | 451.3 | 1.2% | 0.79 | 29/46/25 | 0.612 |
| salmon dinner / active woman, maintaining / rest day | matched | Salmon Noodle Bowl | 457 | 464.6 | 1.7% | 0.71 | 20/47/34 | 0.566 |
| steak and rice / active woman, maintaining / rest day | matched | Lean Steak Rice Plate | 457 | 457.3 | 0.1% | 0.78 | 21/46/32 | 0.864 |
| spicy curry / active woman, maintaining / rest day | matched | Chickpea Curry Bowl | 457 | 474.0 | 3.7% | 0.82 | 15/57/28 | 0.435 |
| chicken fried rice / active woman, maintaining / 20 min walk at 95 bpm | matched | Chicken Fried Rice | 484 | 485.0 | 0.2% | 0.67 | 31/46/23 | 0.999 |
| high-protein burger / active woman, maintaining / 20 min walk at 95 bpm | matched | High-Protein Turkey Burger Bowl | 484 | 484.4 | 0.1% | 1.14 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / 20 min walk at 95 bpm | matched | Tuna Pasta Salad | 484 | 481.9 | 0.4% | 0.84 | 30/46/24 | 0.612 |
| salmon dinner / active woman, maintaining / 20 min walk at 95 bpm | matched | Salmon Noodle Bowl | 484 | 476.8 | 1.5% | 0.75 | 20/46/34 | 0.566 |
| steak and rice / active woman, maintaining / 20 min walk at 95 bpm | matched | Lean Steak Rice Plate | 484 | 489.2 | 1.1% | 0.82 | 22/46/32 | 0.864 |
| spicy curry / active woman, maintaining / 20 min walk at 95 bpm | matched | Chickpea Curry Bowl | 484 | 498.6 | 3.0% | 0.87 | 15/58/27 | 0.435 |
| chicken fried rice / active woman, maintaining / 30 min jog at 120 bpm | matched | Chicken Fried Rice | 520 | 517.7 | 0.4% | 0.72 | 32/46/22 | 0.999 |
| high-protein burger / active woman, maintaining / 30 min jog at 120 bpm | matched | High-Protein Turkey Burger Bowl | 520 | 520.5 | 0.1% | 1.22 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / 30 min jog at 120 bpm | matched | Tuna Pasta Salad | 520 | 512.5 | 1.4% | 0.9 | 31/46/23 | 0.612 |
| salmon dinner / active woman, maintaining / 30 min jog at 120 bpm | matched | Salmon Noodle Bowl | 520 | 517.6 | 0.5% | 0.81 | 20/46/34 | 0.566 |
| steak and rice / active woman, maintaining / 30 min jog at 120 bpm | matched | Lean Steak Rice Plate | 520 | 514.5 | 1.1% | 0.88 | 23/46/31 | 0.864 |
| spicy curry / active woman, maintaining / 30 min jog at 120 bpm | matched | Chickpea Curry Bowl | 520 | 523.1 | 0.6% | 0.94 | 15/59/26 | 0.435 |
| chicken fried rice / active woman, maintaining / 60 min run at 140 bpm | matched | Chicken Fried Rice | 587 | 591.7 | 0.8% | 0.81 | 27/46/27 | 0.999 |
| high-protein burger / active woman, maintaining / 60 min run at 140 bpm | matched | High-Protein Turkey Burger Bowl | 587 | 586.8 | 0.0% | 1.38 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / 60 min run at 140 bpm | matched | Tuna Pasta Salad | 587 | 578.0 | 1.5% | 1.01 | 31/48/21 | 0.612 |
| salmon dinner / active woman, maintaining / 60 min run at 140 bpm | matched | Salmon Noodle Bowl | 587 | 602.0 | 2.6% | 0.91 | 21/46/33 | 0.566 |
| steak and rice / active woman, maintaining / 60 min run at 140 bpm | matched | Lean Steak Rice Plate | 587 | 586.2 | 0.1% | 1.0 | 24/46/30 | 0.864 |
| spicy curry / active woman, maintaining / 60 min run at 140 bpm | matched | Chickpea Curry Bowl | 587 | 579.5 | 1.3% | 1.06 | 15/60/25 | 0.435 |
| chicken fried rice / active woman, maintaining / 90 min ride at 135 bpm | matched | Chicken Fried Rice | 651 | 647.2 | 0.6% | 0.9 | 28/46/26 | 0.999 |
| high-protein burger / active woman, maintaining / 90 min ride at 135 bpm | matched | High-Protein Turkey Burger Bowl | 651 | 652.3 | 0.2% | 1.53 | 31/46/23 | 0.656 |
| creamy pasta / active woman, maintaining / 90 min ride at 135 bpm | matched | Tuna Pasta Salad | 651 | 648.7 | 0.4% | 1.13 | 29/46/26 | 0.612 |
| salmon dinner / active woman, maintaining / 90 min ride at 135 bpm | matched | Salmon Noodle Bowl | 651 | 642.8 | 1.3% | 1.01 | 21/46/33 | 0.566 |
| steak and rice / active woman, maintaining / 90 min ride at 135 bpm | matched | Lean Steak Rice Plate | 651 | 649.5 | 0.2% | 1.11 | 25/46/29 | 0.864 |
| spicy curry / active woman, maintaining / 90 min ride at 135 bpm | matched | Chickpea Curry Bowl | 651 | 635.6 | 2.4% | 1.17 | 16/61/24 | 0.435 |
| chicken fried rice / large athlete, gaining / workout not given | matched | Chicken Fried Rice | 850 | 849.6 | 0.0% | 1.17 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / workout not given | matched | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / workout not given | matched | Tuna Pasta Salad | 850 | 844.5 | 0.6% | 1.47 | 28/46/26 | 0.612 |
| salmon dinner / large athlete, gaining / workout not given | matched | Salmon Noodle Bowl | 850 | 828.8 | 2.5% | 1.32 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / workout not given | matched | Lean Steak Rice Plate | 850 | 848.7 | 0.2% | 1.44 | 24/46/30 | 0.864 |
| spicy curry / large athlete, gaining / workout not given | matched | Chickpea Curry Bowl | 850 | 848.7 | 0.2% | 1.53 | 15/59/25 | 0.435 |
| chicken fried rice / large athlete, gaining / rest day | matched | Chicken Fried Rice | 806 | 808.8 | 0.3% | 1.11 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / rest day | matched | High-Protein Turkey Burger Bowl | 806 | 811.4 | 0.7% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / rest day | matched | Tuna Pasta Salad | 806 | 802.3 | 0.5% | 1.39 | 27/46/27 | 0.612 |
| salmon dinner / large athlete, gaining / rest day | matched | Salmon Noodle Bowl | 806 | 798.4 | 0.9% | 1.25 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / rest day | matched | Lean Steak Rice Plate | 806 | 808.9 | 0.4% | 1.37 | 23/46/31 | 0.864 |
| spicy curry / large athlete, gaining / rest day | matched | Chickpea Curry Bowl | 806 | 807.5 | 0.2% | 1.45 | 15/59/26 | 0.435 |
| chicken fried rice / large athlete, gaining / 20 min walk at 95 bpm | matched | Chicken Fried Rice | 831 | 830.1 | 0.1% | 1.14 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / 20 min walk at 95 bpm | matched | High-Protein Turkey Burger Bowl | 831 | 811.4 | 2.4% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / 20 min walk at 95 bpm | matched | Tuna Pasta Salad | 831 | 831.3 | 0.0% | 1.44 | 27/46/26 | 0.612 |
| salmon dinner / large athlete, gaining / 20 min walk at 95 bpm | matched | Salmon Noodle Bowl | 831 | 828.8 | 0.3% | 1.29 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / 20 min walk at 95 bpm | matched | Lean Steak Rice Plate | 831 | 827.9 | 0.4% | 1.41 | 23/46/31 | 0.864 |
| spicy curry / large athlete, gaining / 20 min walk at 95 bpm | matched | Chickpea Curry Bowl | 831 | 832.2 | 0.1% | 1.5 | 15/59/25 | 0.435 |
| chicken fried rice / large athlete, gaining / 30 min jog at 120 bpm | matched | Chicken Fried Rice | 850 | 849.6 | 0.0% | 1.17 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / 30 min jog at 120 bpm | matched | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / 30 min jog at 120 bpm | matched | Tuna Pasta Salad | 850 | 844.5 | 0.6% | 1.47 | 28/46/26 | 0.612 |
| salmon dinner / large athlete, gaining / 30 min jog at 120 bpm | matched | Salmon Noodle Bowl | 850 | 828.8 | 2.5% | 1.32 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / 30 min jog at 120 bpm | matched | Lean Steak Rice Plate | 850 | 848.7 | 0.2% | 1.44 | 24/46/30 | 0.864 |
| spicy curry / large athlete, gaining / 30 min jog at 120 bpm | matched | Chickpea Curry Bowl | 850 | 848.7 | 0.2% | 1.53 | 15/59/25 | 0.435 |
| chicken fried rice / large athlete, gaining / 60 min run at 140 bpm | matched | Chicken Fried Rice | 850 | 849.6 | 0.0% | 1.17 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / 60 min run at 140 bpm | matched | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / 60 min run at 140 bpm | matched | Tuna Pasta Salad | 850 | 844.5 | 0.6% | 1.47 | 28/46/26 | 0.612 |
| salmon dinner / large athlete, gaining / 60 min run at 140 bpm | matched | Salmon Noodle Bowl | 850 | 828.8 | 2.5% | 1.32 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / 60 min run at 140 bpm | matched | Lean Steak Rice Plate | 850 | 848.7 | 0.2% | 1.44 | 24/46/30 | 0.864 |
| spicy curry / large athlete, gaining / 60 min run at 140 bpm | matched | Chickpea Curry Bowl | 850 | 848.7 | 0.2% | 1.53 | 15/59/25 | 0.435 |
| chicken fried rice / large athlete, gaining / 90 min ride at 135 bpm | matched | Chicken Fried Rice | 850 | 849.6 | 0.0% | 1.17 | 30/46/24 | 0.999 |
| high-protein burger / large athlete, gaining / 90 min ride at 135 bpm | matched | High-Protein Turkey Burger Bowl | 850 | 811.4 | 4.5% | 1.6 | 31/46/23 | 0.656 |
| creamy pasta / large athlete, gaining / 90 min ride at 135 bpm | matched | Tuna Pasta Salad | 850 | 844.5 | 0.6% | 1.47 | 28/46/26 | 0.612 |
| salmon dinner / large athlete, gaining / 90 min ride at 135 bpm | matched | Salmon Noodle Bowl | 850 | 828.8 | 2.5% | 1.32 | 22/46/32 | 0.566 |
| steak and rice / large athlete, gaining / 90 min ride at 135 bpm | matched | Lean Steak Rice Plate | 850 | 848.7 | 0.2% | 1.44 | 24/46/30 | 0.864 |
| spicy curry / large athlete, gaining / 90 min ride at 135 bpm | matched | Chickpea Curry Bowl | 850 | 848.7 | 0.2% | 1.53 | 15/59/25 | 0.435 |

## Workout days

6 workouts for each of the 4 profiles, on 6 matched cravings each. **Meeting the targets: 144 of 144.**

"Activity level counts" is BMR times (multiplier - 1.2): the exercise the activity level holds for an average day. A stated workout replaces it (DEC-40). "Added on top" is the budget the day had before DEC-40, when the workout was always added to the activity level.

Days that still count exercise twice: 3 of 24, all with the workout not given, where the model's default is added to the activity level.

| Profile | Workout | Workout kcal | Activity level counts | Budget | Added on top | Meets targets |
|---|---|---:|---:|---:|---:|---:|
| older sedentary woman, losing (x1.2) | workout not given | 189 | 0 | 1200 | 1200 | 6 of 6 |
| older sedentary woman, losing (x1.2) | rest day | 0 | 0 | 1200 | 1200 | 6 of 6 |
| older sedentary woman, losing (x1.2) | 20 min walk at 95 bpm | 114 | 0 | 1200 | 1200 | 6 of 6 |
| older sedentary woman, losing (x1.2) | 30 min jog at 120 bpm | 240 | 0 | 1200 | 1200 | 6 of 6 |
| older sedentary woman, losing (x1.2) | 60 min run at 140 bpm | 493 | 0 | 1337 | 1337 | 6 of 6 |
| older sedentary woman, losing (x1.2) | 90 min ride at 135 bpm | 740 | 0 | 1583 | 1583 | 6 of 6 |
| average man, maintaining (x1.55) | workout not given | 152 | 626 | 2927 | 2927 | 6 of 6 |
| average man, maintaining (x1.55) | rest day | 0 | 626 | 2148 | 2774 | 6 of 6 |
| average man, maintaining (x1.55) | 20 min walk at 95 bpm | 87 | 626 | 2235 | 2862 | 6 of 6 |
| average man, maintaining (x1.55) | 30 min jog at 120 bpm | 230 | 626 | 2378 | 3005 | 6 of 6 |
| average man, maintaining (x1.55) | 60 min run at 140 bpm | 477 | 626 | 2625 | 3251 | 6 of 6 |
| average man, maintaining (x1.55) | 90 min ride at 135 bpm | 715 | 626 | 2863 | 3490 | 6 of 6 |
| active woman, maintaining (x1.725) | workout not given | 165 | 714 | 2510 | 2510 | 6 of 6 |
| active woman, maintaining (x1.725) | rest day | 0 | 714 | 1631 | 2344 | 6 of 6 |
| active woman, maintaining (x1.725) | 20 min walk at 95 bpm | 98 | 714 | 1729 | 2443 | 6 of 6 |
| active woman, maintaining (x1.725) | 30 min jog at 120 bpm | 225 | 714 | 1856 | 2569 | 6 of 6 |
| active woman, maintaining (x1.725) | 60 min run at 140 bpm | 464 | 714 | 2095 | 2808 | 6 of 6 |
| active woman, maintaining (x1.725) | 90 min ride at 135 bpm | 696 | 714 | 2326 | 3040 | 6 of 6 |
| large athlete, gaining (x1.9) | workout not given | 154 | 1534 | 4567 | 4567 | 6 of 6 |
| large athlete, gaining (x1.9) | rest day | 0 | 1534 | 2880 | 4413 | 6 of 6 |
| large athlete, gaining (x1.9) | 20 min walk at 95 bpm | 88 | 1534 | 2968 | 4501 | 6 of 6 |
| large athlete, gaining (x1.9) | 30 min jog at 120 bpm | 238 | 1534 | 3117 | 4651 | 6 of 6 |
| large athlete, gaining (x1.9) | 60 min run at 140 bpm | 482 | 1534 | 3362 | 4896 | 6 of 6 |
| large athlete, gaining (x1.9) | 90 min ride at 135 bpm | 723 | 1534 | 3603 | 5137 | 6 of 6 |

Model-range warnings these days raised:

- Heart rates above 128 bpm are estimated as 128 bpm, so a harder workout may be undercounted.
- Workouts over 30 minutes are estimated at the 30-minute rate per minute, beyond the model's training range.
