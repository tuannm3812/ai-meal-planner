# AI Meal Planner claims register

Every substantive number on the slides, with its source. Benchmark figures come from the project's own
offline benchmark (no USDA or FatSecret keys), rerun on `main` after PRs #43 and #45, 7 November 2026.
They measure plans against fixed targets, not users. AMDR is a daily reference applied to one meal.

| Claim | Value | Source | Limits |
| --- | --- | --- | --- |
| Curated recipes | 76 | data/meal_corpus/meals.json on main after PR #49, 22 November 2026 | Was 34 before PR #49 |
| Agents | 4 (four) | backend/app/agents/ | |
| Chicken fried rice by profile | 363, 694, 809, 850 kcal | docs/meal_quality/baseline.json | Older woman losing; active woman, average man maintaining; large athlete gaining |
| Plans meeting targets | 72 of 72, up from 10 | docs/meal_quality/baseline.md; docs/7_meal_quality.md §2 | Offline benchmark; 11 of 72 are fallback meals |
| Median calorie gap | 0.5% (worst 9.9%) | scripts/meal_quality_baseline.py on main, 22 November 2026 | 72 of 72 still meet targets; 61 matched, 11 fallback |
| Guardrail cases | 5 of 5 | docs/meal_quality/baseline.json | Controlled recipe set |
| Plans with an estimated ingredient | 68 of 72 | docs/meal_quality/baseline.json | No provider keys |
| Fallback meals | 11 of 72 | docs/meal_quality/baseline.json | |
| Daily budgets | 1,200 to 4,521 kcal | docs/meal_quality/baseline.json | 1,200 is the weight-loss floor |
| Pasta ingredients | five (5) | Offline run of "pasta", average man, on main, 22 November 2026 | Tuna Pasta Salad |
| Example meal | chicken fried rice, 694 kcal against a 691 kcal target | docs/showcase/slides/captures/2026-11-06-plan.json | Local run, no provider keys |
| Daily budget example | 2,469 kcal: 2,344 body and activity + 125 exercise; meal 691 kcal (28%); rest of the day 1,778 kcal; exercise is 5% of the budget (125 of 2,469) | Local run, 7 November 2026 | Active woman maintaining |
| Exercise share | 3–10% of the day | Local run, 7 November 2026 | Default exercise inputs: 30 minutes, 100 bpm |
| Model score | R² 0.996 | models/calorie_expenditure/metrics.json | Exercise calories only |
| Recipe funnel | 76, 30, 6, 1 | Retriever on main, 22 November 2026 | Vegan asks for chicken fried rice; Tofu Fried Rice served |
| Matched and fallback | 61 of 72, 11 of 72 | docs/meal_quality/baseline.json | |
| Ingredients | 3 of 6 estimated; 165, 286, 72, 75, 8, 88 kcal; 100, 220, 50, 115, 15, 10 g; 66% | Local run, 7 November 2026 | 459 kcal estimated |
| Targets | 10%; protein 10–35%, carbs 45–65%, fat 20–35% | docs/7_meal_quality.md §1, DEC-25 | AMDR daily reference |
| Benchmark design | 12 × 4 profiles, 6 × 4 limits, 72 requests | docs/7_meal_quality.md §1 | |
| Results | 10, 41, 47, 72 (gains +31, +6, +25); 49 of 68 then 68 of 68; with 76 recipes, 152 of 152 | docs/7_meal_quality.md §2 | Fixes tuned on the same set |
| Model size | 0.64 MB | models/calorie_expenditure/metrics.json | |
| Tests | 780 (688 backend, 92 Streamlit), 97%, 89% floor, 5 CI checks | CI run 52451319361 on PR #72 (backend 3.12 job: 780 passed, 96.91%), 29 December 2026; ci.yml | Locally 42 Firestore-emulator tests skip |
| Plan cost | $24.50 | Local run, 7 November 2026 | Category prices for 4 of 6 items |
| Next steps | 75–100 recipes | docs/4_next_steps.md §7.9 | |
| Weight-loss floor | 1,200 and 1,500 kcal | DEC-24 | |
| Exercise defaults | 30 minutes, 100 bpm | calorie_expenditure_agent.py | |
| Calorie split | 459 and 235 kcal; 66% and 34% | Local run, 7 November 2026 | |
| Chart axis | 2,500 kcal maximum on the calorie chart | Layout scale | Not a claim |
| Plate proteins | 26, 48, 60, 63 g | docs/meal_quality/baseline.json | |
| Capture profile | 34, male, 165 cm, 65 kg | slides/captures/2026-11-06-plan.json | |
| Goal adjustments | +250, −400 kcal; meal 350–850 kcal | calorie_expenditure_agent.py; meal_recommendation_agent.py | |
| Benchmark counts | 2 of 5 guardrail refusals; 6 recipes given oil | baseline.json; DEC-28 | |
| Test split | 688 backend, 92 Streamlit | CI run 52451319361 on PR #72, 29 December 2026; pytest --collect-only per test folder | |
| Milestones | 8 Oct, 11 Oct, 18 Oct, 21 Oct, 7 Nov, 22 Nov, 23 Nov, 29 Dec 2026 | AGENTS.md, Current state | 29 Dec is the search test, PR #72 |
| Recipe example | Tofu Fried Rice from 76 → 30 → 6 → 1 | Retriever on main, 22 November 2026 | |
| Cover receipt | $7.80, $3.20, $3.50, $3.50, $3.50, $3.00; total $24.50 | slides/captures/2026-11-06-plan.json | Category prices for 4 of 6 |
| Cover tags | Chicken breast 100 g, cooked rice 220 g, vegetables 115 g | Local run, 6 November 2026 | |
| Pasta for the average man | 2,889 kcal a day; 809 kcal meal target | Offline run of "pasta", average man, on main, 22 November 2026 (scripts/meal_quality_baseline.py service) | Same as docs/meal_quality/baseline.json "creamy pasta / average man" |
| Pasta swaps | Vegan: Lentil Bolognese Pasta instead of Tuna Pasta Salad; coeliac: gluten-free pasta | Same run | Coeliac swap is DEC-31 |
| Pasta shopping list | $3.50, $2.80, $3.50, $1.40, $3.50; $14.70 estimated | Same run, Coles Earlwood local reference | Tuna, cucumber and olive oil are category price estimates |
| Latest milestone | 22 Nov: 76 recipes, kitchen app, Cloud Run | PRs #47 to #52 merged 22 November 2026; deploy run 45010039893 | |
| Wider check | 152 of 152 | scripts/meal_quality_baseline.py --wider on main, 22 November 2026 | Every recipe by name, two profiles |
| Cloud Run live | API live in australia-southeast1, max 1 instance, live check passed | deploy.yml run 45010039893 on main (e6ef769), 22 November 2026 | Free tier, scales to zero; hosted mode stores nothing |
| First real trace | One POST /generate-meal-plan with five stage spans in Cloud Trace | Cloud Trace API read, project ai-meal-planner-515508, 22 November 2026 | Only sampled requests are traced; batches can be lost when Cloud Run throttles CPU |
| Workout check | 143 of 144 plans; 4 profiles × 6 workouts × 6 cravings; 1 miss: Tuna Pasta Salad at a 378 kcal target, carbs 43% | docs/meal_quality/workouts.md; docs/7_meal_quality.md §5 (Workout days), PR #57 | Modelled workouts, not measured ones; 37 °C default |
| Average man's budget by workout (BMR × 1.2 = 2,148; activity exercise 626) | rest 2,148 (was 2,774); 20 min walk at 95 bpm 2,211 (was 2,838, +63); 30 min jog at 120 bpm 2,378 (was 3,005, +230); 60 min run at 140 bpm 2,625 (was 3,251, +477); 90 min ride at 135 bpm 2,863 (was 3,490, +715) | docs/meal_quality/workouts.md, Workout days table | "Was" is the budget before DEC-40 |
| Long workouts | 60 minutes adds 477 kcal, was 238 (capped at 30 minutes) | docs/7_meal_quality.md §5 finding 2, DEC-39 | Average man; model trained on 1–30 minutes |
| USDA benchmark | 72, 64, 72 within 10% of calories; 72, 47, 50 meeting both targets (offline, first run, kJ fixed); wider check 152, 108, 113 of 152; guardrails 5 of 5 | docs/7_meal_quality.md §6 (With USDA data), DEC-41, PR #59; docs/meal_quality/usda_baseline.md, usda_wider.md | Live USDA search, not repeatable; run on the owner's Mac, 23 November 2026 |
| USDA lookup findings | shrimp read 356 kcal per 100 g, really 85; turkey-as-ham match causes 16 of 22 misses | docs/meal_quality/usda_lookup_diagnosis.md; docs/7_meal_quality.md §6 | 19 ingredients with trusted local values never sent |
| USDA pinned foods | 72 of 72 meeting both targets; wider 144 of 152 (151 within 10%); 0 of 72 with an estimated ingredient, 68 offline; 41 ingredients pinned; median gap 0.4% | docs/7_meal_quality.md §7, DEC-42, PR #61; docs/meal_quality/usda_pinned_baseline.md, usda_pinned_wider.md | Live USDA by ID; misses mostly Hass avocado and store-bought hummus, kept by the owner |
| People plan | A dietitian checklist of every diet rule, then a usability test with 5 to 8 people; neither has run, ethics to be checked with the supervisor | docs/9_dietitian_review_and_user_tests.md, PR #56 | A plan, not a result |
| Recipe search test | 80 labelled cravings (28 direct, 28 reworded, 12 with a diet rule, 12 off-menu); right recipe first 50, 56, 56 of 68 and served 49, 52, 52 of 68 (TF-IDF, embeddings, hybrid); 10 of 68 fall back in all three; 11 of 12 off-menu fall back; 75% to 79% of 80 served right, 95% interval -1.2 to +10.0 points | docs/10_retrieval_quality.md, docs/retrieval/comparison.json, DEC-46, PR #72 | Labels written by the developer; small set; embeddings not deployed |
| Search test date | 29 December 2026 | docs/10_retrieval_quality.md §2 | Run on `main` at 3cd2aed plus PR #72 |
| Search test by kind | served right: direct 96%, 100%, 100%; reworded 46%, 54%, 50%; diet rule 75%, 75%, 83%; off-menu 92% each (TF-IDF, embeddings, hybrid) | docs/retrieval/comparison.json (by_kind), docs/10_retrieval_quality.md §2 | 28, 28, 12 and 12 cravings |
| Search test failure example | a vegan's "tacos": 76 recipes, 30 safe, 0 contain "tacos" (Tempeh Taco Bowl is tagged "taco"), so a standard meal is served; 2 of the 10 shared fallbacks are plurals (prawns, tacos) | backend/app/rag/retriever.py on PR #72; retrieval_eval.py output | TF-IDF; the other 8 have no shared word at all |
| Search test, per craving | served right 60, 63, 63 of 80 (TF-IDF, embeddings, hybrid); 16 of 80 wrong in all three (13 reworded, 2 diet rule, 1 off-menu); of 68 matchable: right 49, 52, 52, wrong recipe 9, 6, 6, standard meal 10 each; 3 wrong recipes become right | docs/retrieval/comparison.json (results), PR #72 | Same 80 labelled cravings |
| Search on the limits slide | 75% of 80 cravings served the right recipe (TF-IDF, the live version) | scripts/retrieval_eval.py; docs/10_retrieval_quality.md; DEC-46 | Labels written by the developer |
| Deck date | December 2026 | Cover, rebuilt 29 December 2026 | |
| Search scoring rules | +0.1 per craving word, up to 0.3; ×0.15 with no craving word; gate 0.16 on the craving alone; diet bonus orders only | backend/app/rag/retriever.py (`retrieve`, `min_score=0.16`); meal_recommendation_agent.py; DEC-27 | Read from the code on main, 30 December 2026 |
| One request through search | vegan "chicken fried rice": 76 → 30 safe → 6 pass the gate → 1; Tofu Fried Rice 0.315 + 0.2 + 0.08 = 0.60; Vegan Burrito Bowl 0.26; Edamame Brown Rice Bowl 0.25; Vegan Oat Bowl 0.0427 × 0.15 + 0.08 = 0.09 | MealVectorRetriever(backend="tfidf").retrieve on main, restriction vegan, 30 December 2026 | Same request as the choosing slide |
| Served for that request | portions ×1.28, 633 → 809 kcal target; 809 kcal verified; protein 23%, carbs 46%, fat 31% after rebalancing; 3 of 5 ingredients estimated; shopping list $17.90 | scripts/meal_quality_baseline.py `build_service`, average man, preference vegan, offline, 30 December 2026 | That run's default profile also lists dairy-free and high-protein; the same recipe is served at the same target |
| Photo credits | four photos, CC0 1.0, by Andy Li, taken 2023 (two) and 2026 (two) | assets/photos/*.provenance.json; Wikimedia Commons file pages | Credits page added for kit 0.15.0, 30 December 2026 |
