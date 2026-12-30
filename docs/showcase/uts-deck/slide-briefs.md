# Generated slide brief

Edit brief-content.json, then rebuild.

## 1. What should I eat tonight?

Layout: mp_cover

Reader question: What is this project, and why should a reader care?

Message: Introduce the app through the question everyone asks.

Exact face text:

- MANH TUAN (MIKE) NGUYEN | TD SCHOOL, UNIVERSITY OF TECHNOLOGY SYDNEY
- What should I
- eat tonight?
- One meal sized to your body and goal, each ingredient's source shown, and the / shopping list ready.
- 72 of 72
- plans meet calorie and macro / targets
- 76
- tested recipes; no LLM needed
- Live
- on Cloud Run, with Google sign-in
- December 2026
- Chicken breast, 100 g
- Estimated
- Cooked rice, 220 g
- Estimated
- Vegetables, 115 g
- Reference
- 694 kcal, target 691
- SHOPPING LIST
- CHICKEN BREAST
- $7.80
- COOKED RICE
- $3.20
- WHOLE EGG
- $3.50
- VEGETABLES
- $3.50
- SESAME OIL
- $3.50
- SOY SAUCE
- $3.00
- ESTIMATED
- $24.50

## 2. Agenda

Layout: mp_agenda

Reader question: Which sections are in this deck, and where do they begin?

Message: Locate each section by its page number.

Exact face text:

- Agenda
- 1
- Overview
- 3
- One-page summary
- 4
- Why it matters
- 2
- How it works
- 5
- The flow
- 6
- Four agents
- 7–8
- Target and meal choice
- 9
- Nutrition
- 3
- Evidence
- 10
- What good means
- 11
- Results
- 12
- Architecture
- 13
- Engineering
- 4
- Limits and next steps
- 14
- Limits
- 15
- Next steps
- AFTER THE MAIN SECTIONS
- Appendix: the app, step by step
- 17–20
- Appendix: workout days, how search works, USDA foods, the search test and photo credits
- 21–28
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 2

## 3. One craving, sized to four different people

Layout: mp_summary

Reader question: What does the planner do, and how well does it work?

Message: Plate area shows calories. All figures come from the project's own offline benchmark, not a user study.

Exact face text:

- 1
- 2
- 3
- 4
- OVERVIEW
- One-page summary
- One craving, sized to four different people
- Four agents and 76 curated recipes size the same chicken fried rice for each person, with no LLM key needed.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 3
- TAKEAWAY
- Plate area shows calories. All figures come from the project's own offline benchmark, not a user study.
- 363 kcal
- 26 g protein
- Older woman, losing / weight
- 694 kcal
- 48 g protein
- Active woman, / maintaining
- 809 kcal
- 60 g protein
- Average man, / maintaining
- 850 kcal
- 63 g protein
- Large athlete, gaining
- Sized to you
- 0.5%
- Median gap between each meal and its / target, worst 9.9%.
- worst
- median
- -10%
- target
- +10%
- On target
- 72 of 72
- Benchmark plans meet the calorie and / macro targets, up from 10.
- Fits your limits
- 5 of 5
- Guardrail cases hold: limits rule out / recipes or swap ingredients.
- Honest about gaps
- 68 of 72
- Plans include an estimated ingredient, / and the app labels each one.

## 4. Picking a meal is easy; sizing it to you is not

Layout: mp_problem

Reader question: Why is this worth solving?

Message: The Today lines are this project's framing of the problem, not survey results.

Exact face text:

- 1
- 2
- 3
- 4
- OVERVIEW
- Why it matters
- Picking a meal is easy; sizing it to you is not
- Three questions sit between a craving and a meal you can trust.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 4
- TAKEAWAY
- The Today lines are this project's framing of the problem, not survey results.
- I feel like pasta tonight.
- 1
- 2
- 3
- One request answers all three.
- 1
- How much?
- Daily budgets in the benchmark run from / 1,200 to 4,521 kcal.
- Today: Guess from "serves 4"
- Day budgets
- One meal
- Average man: 2,889
- His pasta: 809
- 0
- 1,200
- 4,521 kcal
- 2
- Is it right for me?
- The same request needs a different meal or a / swapped ingredient.
- Today: Read every label
- VEGAN
- Tuna pasta salad
- Lentil Bolognese Pasta
- COELIAC
- Wholemeal pasta
- Gluten-free pasta
- 3
- What do I buy?
- Five ingredients to find and price at the store.
- Today: Write a list, guess the cost
- TUNA
- $3.50
- PASTA
- $2.80
- CUCUMBER
- $3.50
- TOMATO
- $1.40
- OLIVE OIL
- $3.50
- ESTIMATED
- $14.70

## 5. One craving in, one meal and a shopping list out

Layout: mp_flow

Reader question: What does a person actually do?

Message: Details are asked once; after that, one search gives a sized meal, its charts and a shopping list.

Exact face text:

- 1
- 2
- 3
- 4
- HOW IT WORKS
- The flow
- One craving in, one meal and a shopping list out
- The React app, shown close up from a local run with no provider keys.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 5
- TAKEAWAY
- Details are asked once; after that, one search gives a sized meal, its charts and a shopping list.
- 1. You, once
- Goal, body, today's workout and limits.
- 34, male, 165 cm, 65 kg
- 2. Craving
- One search box, or a suggested dish.
- chicken fried rice
- 3. Your plan
- Tags, charts, a shopping list, save and rate.
- 694 kcal, target 691
- Details: First visit, page 17 · Home, page 18 · Plan page, page 19 · After the plan, page 20

## 6. Four agents work like one kitchen

Layout: mp_agents

Reader question: How does one request become one plan?

Message: Meals come from 76 curated recipes, not generation, so the core path needs no LLM key.

Exact face text:

- 1
- 2
- 3
- 4
- HOW IT WORKS
- Four agents
- Four agents work like one kitchen
- An order comes in, each station does one job, and a planning service runs them in order.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 6
- TAKEAWAY
- Meals come from 76 curated recipes, not generation, so the core path needs no LLM key.
- ORDER   chicken fried rice, active woman, maintaining
- THE PORTION PLANNER
- Calorie expenditure
- Estimates a day's burn and sets the / daily budget.
- ORDER TICKET
- Budget: 2,469 kcal
- THE CHEF
- Meal recommendation
- Sets the meal target, rules out / conflicts, picks a recipe and sizes it.
- ORDER TICKET
- Budget: 2,469 kcal
- Chicken Fried Rice, 691 kcal target
- THE TASTER
- Nutrition verification
- Looks up each ingredient and labels / estimates.
- ORDER TICKET
- Budget: 2,469 kcal
- Chicken Fried Rice, 691 kcal target
- Checked: 694 kcal, 3 of 6 estimated
- THE SHOPPER
- Supermarket
- Matches ingredients to store items or / category prices.
- ORDER TICKET
- Budget: 2,469 kcal
- Chicken Fried Rice, 691 kcal target
- Checked: 694 kcal, 3 of 6 estimated
- Shopping list: $24.50 estimated

## 7. From your body to a meal target

Layout: mp_calories

Reader question: How does it decide how much?

Message: The model's R² of 0.996 is for exercise calories only, which add just 3–10% of the day in these plans.

Exact face text:

- 1
- 2
- 3
- 4
- HOW IT WORKS
- Calorie target
- From your body to a meal target
- Worked example: an active woman keeping her weight. Her meal target is 28% of the daily budget.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 7
- TAKEAWAY
- The model's R² of 0.996 is for exercise calories only, which add just 3–10% of the day in these plans.
- Body and activity
- Size and activity give a daily estimate.
- 2,344 kcal
- Exercise
- A trained model adds exercise / calories.
- +125 kcal
- Goal
- Gain +250, lose −400, with a safety / floor.
- 2,469 kcal budget
- This meal
- 28% of the budget, within 350–850 / kcal.
- 691 kcal target
- 2,469
- kcal budget
- Exercise adds only 5%
- The trained model moves her budget by 125 kcal.
- 691
- kcal meal
- One meal, 28% of her day
- The rest of the budget stays for her other meals.
- Details: Workout days, page 21

## 8. Hard limits come first, then a relevant recipe

Layout: mp_choosing

Reader question: How does it choose the meal?

Message: Safety comes before relevance, and the profile only changes the order of safe, relevant recipes.

Exact face text:

- 1
- 2
- 3
- 4
- HOW IT WORKS
- Choosing the meal
- Hard limits come first, then a relevant recipe
- A vegan asks for chicken fried rice: the recipes narrow down to one.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 8
- TAKEAWAY
- Safety comes before relevance, and the profile only changes the order of safe, relevant recipes.
- Recipes left at each step
- All recipes
- 76
- Safe for a vegan
- 30
- Relevant to the craving
- 6
- Served
- 1: Tofu Fried Rice
- Close match
- "chicken fried rice" gets that recipe, / sized to you.
- 61 of 72 benchmark plans
- No close match
- "pizza" gets a standard meal and a note / saying so.
- 11 of 72 benchmark plans
- Nothing safe
- Too many limits: the plan is refused, not / guessed.
- 2 of 5 guardrail cases
- Or a safe swap
- A coeliac who asks for pasta keeps the / recipe with gluten-free pasta.
- Each swap checked against all / limits
- Details: How search works, page 22 · One request, page 23

## 9. Each ingredient is looked up, and estimates are labelled

Layout: mp_nutrition

Reader question: Can you trust the numbers?

Message: Only 3 of 6 ingredients are estimates, but they carry 66% of the calories; with no keys, nothing here is externally verified.

Exact face text:

- 1
- 2
- 3
- 4
- HOW IT WORKS
- Nutrition
- Each ingredient is looked up, and estimates are labelled
- Chicken fried rice from a local run with no USDA or FatSecret keys: 694 kcal against a 691 kcal target.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 9
- TAKEAWAY
- Only 3 of 6 ingredients are estimates, but they carry 66% of the calories; with no keys, nothing here is externally verified.
- Ingredient
- Amount
- kcal
- Source
- Chicken breast
- 100 g
- 165
- Estimated
- Cooked rice
- 220 g
- 286
- Estimated
- Whole egg
- 50 g
- 72
- Reference
- Mixed vegetables
- 115 g
- 75
- Reference
- Soy sauce
- 15 g
- 8
- Estimated
- Sesame oil
- 10 g
- 88
- Reference
- Where the 694 kcal come from
- 459 kcal estimated, 66%
- 235 reference
- Lookup order
- 1. Trusted local reference
- Checked local values come first.
- 2. USDA, then FatSecret
- Used only when provider keys are set.
- 3. Local or category estimate
- The last resort, always labelled.
- Details: USDA data, page 24

## 10. We defined a good meal before improving one

Layout: mp_good

Reader question: What counts as good?

Message: At the first run 68 of 72 plans hit calories, but only 10 cleared both tests.

Exact face text:

- 1
- 2
- 3
- 4
- EVIDENCE
- What good means
- We defined a good meal before improving one
- A plan passes only if it clears both tests, on a fixed set of 72 requests run offline.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 10
- TAKEAWAY
- At the first run 68 of 72 plans hit calories, but only 10 cleared both tests.
- Test 2: share of the meal's energy
- Protein
- Allowed 10–35%
- 28%
- Carbs
- Allowed 45–65%
- 46%
- Fat
- Allowed 20–35%
- 26%
- TEST 1
- Within 10%
- of the meal's calorie target
- -10%
- +10%
- 694 kcal vs 691 target
- 72 fixed requests
- 12 cravings × 4 body profiles
- 6 cravings × 4 diet or / health limits

## 11. Three fixes took the planner from 10 to 72 of 72

Layout: mp_results

Reader question: Did it get better, and why?

Message: The 41 to 47 step moved 11 off-menu requests to fallback meals; the fixes were tuned on these 72, so the wider check matters.

Exact face text:

- 1
- 2
- 3
- 4
- EVIDENCE
- Results
- Three fixes took the planner from 10 to 72 of 72
- Plans meeting both targets on the project's own offline benchmark of 72 requests.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 11
- TAKEAWAY
- The 41 to 47 step moved 11 off-menu requests to fallback meals; the fixes were tuned on these 72, so the wider check matters.
- Plans meeting both targets, out of 72
- 10
- First run
- Before any fix
- 41
- Portion balancing
- Ingredients resized
- 47
- Honest fallback
- Off-menu cravings moved
- 72
- Cooking fat, retry
- Oil added to 6 recipes
- +31
- +6
- +25
- 0.5%
- median calorie gap, worst 9.9%
- 5 of 5
- guardrail cases hold
- 152 of 152
- wider check, every recipe by name

## 12. One service, two clients, four agents

Layout: mp_arch_flow

Reader question: What is it made of?

Message: Both clients use the same planning service, and the one trained model is 0.64 MB, so the core path needs no GPU.

Exact face text:

- 1
- 2
- 3
- 4
- EVIDENCE
- Architecture
- One service, two clients, four agents
- One request through the system, in eight steps.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 12
- TAKEAWAY
- Both clients use the same planning service, and the one trained model is 0.64 MB, so the core path needs no GPU.
- Ask
- two clients
- API
- FastAPI
- Plan
- four agents
- Answer
- for the person
- 1
- ask
- profile and craving
- Streamlit
- Backup demo
- React
- Main kitchen app
- 2
- validate
- API key or sign-in
- rate limit
- typed JSON
- SQLite
- saved plans and ratings
- 3
- budget
- trained model estimates the day, then the meal target
- 4
- choose
- diet rules first, then search over 76 recipes
- 5
- verify
- local tables first; USDA with a key
- 6
- balance
- portions adjusted to keep macros in range
- 7
- shop
- store items, else category prices
- fallback
- a standard meal and a note
- refused
- no plan, not a guess
- 8
- show
- meal, calories and macros
- each number's source
- shopping list

## 13. Built like a product, not a notebook

Layout: mp_engineering

Reader question: Is the engineering real?

Message: Health data is kept out of traces by a test, and real traces now reach Cloud Trace.

Exact face text:

- 1
- 2
- 3
- 4
- EVIDENCE
- Engineering
- Built like a product, not a notebook
- Six production habits, in the order a change travels through them.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 13
- TAKEAWAY
- Health data is kept out of traces by a test, and real traces now reach Cloud Trace.
- From a change to production
- Contract
- CI fails on any drift
- docs/openapi.json
- Tests
- 780 Python tests
- backend/tests/
- Security
- API keys, rate limits
- api/auth.py
- Container
- One Docker image
- Dockerfile
- Cloud Run
- Live, one instance
- deploy.yml
- Tracing
- Health data kept out
- core/telemetry.py
- 780
- Python tests, all passing in CI: 688 backend, 92 Streamlit
- 97%
- coverage, and CI fails below an 89% floor
- 5
- CI checks on every pull request

## 14. What this project does not prove yet

Layout: mp_limits

Reader question: What is unproven?

Message: A planning aid, not medical advice: plans hit their targets, but nobody has used it yet.

Exact face text:

- 1
- 2
- 3
- 4
- LIMITS AND NEXT STEPS
- Limits
- What this project does not prove yet
- The numbers are measured on fixed requests; how people use it is untested.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 14
- TAKEAWAY
- A planning aid, not medical advice: plans hit their targets, but nobody has used it yet.
- Measured
- •  72 of 72 offline and on USDA data
- •  144 of 152 in the wider USDA check
- •  75% of 80 cravings find the right recipe
- •  But the checks guided the fixes
- CLOSES IT
- Check requests it was not tuned on
- Estimated
- •  AMDR is a daily range on one meal
- •  Workouts are modelled, not measured
- •  Body temperature is a fixed default
- CLOSES IT
- Ask a dietitian to review the rules
- Not tested
- •  No user testing
- •  No clinical review
- •  Taste and health outcomes unknown
- CLOSES IT
- Test with people
- Details: Search test, page 25 · Search results, page 26 · Search by kind, page 27

## 15. What comes next, in priority order

Layout: mp_next

Reader question: What comes next?

Message: Ratings and better inputs first, then people; each step answers a limit on the previous page.

Exact face text:

- 1
- 2
- 3
- 4
- LIMITS AND NEXT STEPS
- Next steps
- What comes next, in priority order
- How the project got here, and the work still ahead.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 15
- TAKEAWAY
- Ratings and better inputs first, then people; each step answers a limit on the previous page.
- 8 Oct
- Refactor on main
- 11 Oct
- API keys, deploy workflow, / tracing
- 18 Oct
- 72 of 72 plans on target
- 21 Oct
- React design approved
- 7 Nov
- 68 of 68, gluten fix
- 22 Nov
- 76 recipes, Cloud Run, / workout check
- 23 Nov
- USDA foods pinned, / accounts live
- 29 Dec
- Search test, 80 cravings
- NOW
- Use ratings in ranking
- Review the 28% meal target
- Fix the search word rule (page 26)
- NEXT
- Connect live store prices
- Ask a dietitian to review the rules
- LATER
- Test with people
- Run on two instances

## 16. Thank you

Layout: mp_close

Reader question: Where do I try it?

Message: Thank the audience and point to the demo and code.

Exact face text:

- Thank you
- Try the live demo, read the code, and send me your feedback.
- Manh Tuan (Mike) Nguyen
- TD School, University of Technology Sydney
- Demo tuannm3812-ai-meal-planner.streamlit.app
- Code github.com/tuannm3812/ai-meal-planner
- Scan for the live demo
- Two people, two cravings, two different plates.
- A study project, not medical advice.

## 17. First visit: your details, asked once

Layout: mp_walk

Reader question: What does the app ask for, and why?

Message: Appendix: a closer look at one screen of the React app.

Exact face text:

- APPENDIX
- The flow › First visit
- First visit: your details, asked once
- Kept on this device; the Profile page can change them or forget them.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 17
- 1
- 2
- 3
- 4
- 5
- 6
- 1
- Goal
- Lose, maintain or gain sets the meal's target; weight loss keeps a safe floor.
- 2
- Body
- Age, sex, height and weight give the daily energy estimate.
- 3
- Activity and today's workout
- The usual week; today's workout, from the trained model, replaces its exercise.
- 4
- Anything to avoid
- Diets and allergies become hard limits, checked against allergen tags.
- 5
- Your store
- Picks the store for the shopping list.
- 6
- Save and start planning
- Keeps the details on this device and opens the search.
- ← Back to page 5

## 18. Home: one search box

Layout: mp_walk

Reader question: Where does a person start?

Message: Appendix: a closer look at one screen of the React app.

Exact face text:

- APPENDIX
- The flow › Home
- Home: one search box
- After the first visit, every plan starts here; the rail on the left reaches every page.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 18
- 1
- 2
- 3
- 4
- 5
- 6
- 1
- Craving search
- Any words; the planner finds the closest of 76 recipes.
- 2
- Today's workout
- Not sure, a rest day or a workout, asked on the spot.
- 3
- Suggestions
- One tap plans a dish from the library.
- 4
- My meals
- Saved meals come back as cards with kcal and a macro bar.
- 5
- Latest plan
- The last plan, one tap back.
- 6
- Sized for you
- Who meals are sized for, with a link to change it.
- ← Back to page 5

## 19. The plan page: what it is and how it fits

Layout: mp_walk

Reader question: What does a plan show?

Message: Appendix: a closer look at one screen of the React app.

Exact face text:

- APPENDIX
- The flow › Plan page
- The plan page: what it is and how it fits
- Chicken Fried Rice for the same profile, after saving it and ticking three items.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 19
- 1
- 2
- 3
- 4
- 5
- 6
- 1
- Status tags
- Close menu match, portions rebalanced, some nutrition estimated, and the shopping price.
- 2
- Save meal
- Adds it to My meals on the home page.
- 3
- Estimates notice
- Says how many ingredients use estimated nutrition: here 3 of 6.
- 4
- Calorie ring
- This meal, 694 kcal, against its 691 kcal target.
- 5
- Balance
- Each macro's share and grams, with its recommended range shaded.
- 6
- Shopping list
- A receipt grouped by aisle, priced per item; ticks stay as you shop.
- ← Back to page 5

## 20. Ingredients, the receipt total and your rating

Layout: mp_walk

Reader question: What else is on the page?

Message: Appendix: a closer look at one screen of the React app.

Exact face text:

- APPENDIX
- The flow › After the plan
- Ingredients, the receipt total and your rating
- The Ingredients tab, the receipt's total and the rating, on the same page.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 20
- 1
- 2
- 3
- 4
- 5
- 6
- 1
- Three tabs
- Overview, Ingredients and How it was made; other close meals sit under Overview.
- 2
- Where the calories come from
- Each ingredient's share of the meal, with its served portion.
- 3
- Source tags
- Estimated or reference, ingredient by ingredient.
- 4
- Estimated total
- $24.50 from a local price list.
- 5
- Copy or print
- The list goes to your phone or onto paper.
- 6
- How was it?
- A 1 to 5 star rating and a note, saved with the plan.
- ← Back to page 5

## 21. Workout days: today's workout replaces the usual week

Layout: mp_bench

Reader question: What happens when people say what exercise they did today?

Message: Workout days counted the usual week's exercise twice; budgets now drop by it, and plans still meet their targets.

Exact face text:

- APPENDIX
- Calorie target › Workout days
- Workout days: today's workout replaces the usual week
- Workout check, 22 November 2026: 4 profiles × 6 workouts × 6 cravings, 144 plans, apart from the 72.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 21
- TAKEAWAY
- Workout days counted the usual week's exercise twice; budgets now drop by it, and plans still meet their targets.
- Average man, maintaining: daily budget, kcal
- Usual week's exercise, no longer added
- Today's workout
- Body (BMR × 1.2)
- was 2,774
- 2,148
- Rest day
- no workout
- was 2,838
- 2,211
- Walk
- 20 min, 95 bpm
- was 3,005
- 2,378
- Jog
- 30 min, 120 bpm
- was 3,251
- 2,625
- Run
- 60 min, 140 bpm
- was 3,490
- 2,863
- Ride
- 90 min, 135 bpm
- 143 of 144
- plans meet both targets: 6 workouts, 4 profiles
- 477 kcal
- for a 60-minute run, up from 238: past 30 minutes, / each minute now counts
- 1 miss
- Tuna Pasta Salad at a 378 kcal target: carbs 43%, / with the pasta already at its smallest portion
- ← Back to page 7

## 22. How the recipe search is built

Layout: mp_rag_arch

Reader question: What is inside the recipe search?

Message: Every meal comes from the 76 tested recipes: search only picks one, and a weak match gets a standard meal, not a made-up one.

Exact face text:

- APPENDIX
- Choosing the meal › How search works
- How the recipe search is built
- It retrieves a tested recipe; it never writes one. The index is built once, then each request runs four steps.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 22
- TAKEAWAY
- Every meal comes from the 76 tested recipes: search only picks one, and a weak match gets a standard meal, not a made-up one.
- Built once, when the service starts
- Nothing is trained here: the index is rebuilt from the recipe file at start-up.
- 76 tested recipes
- Name, description, tags, diet flags and / ingredients
- Search text
- Each recipe's fields joined into one / lower-case text
- Word index (TF-IDF)
- Words and word pairs; common English / words left out
- Embeddings, optional
- MiniLM vectors in FAISS; off in the live app
- For every request
- Request
- A craving, plus the / person's diet rules / and health / conditions
- 1
- Drop unsafe
- Recipes that break a / rule are dropped by / their allergen tags
- 2
- Score
- Similarity, +0.1 per / craving word (up to / 0.3), ×0.15 if none
- 3
- Rank
- A diet match adds a / bonus that orders / recipes
- 4
- Gate
- The top recipe must / score 0.16 on the / craving alone
- Passes: recipe served
- Sized to the meal target, then / checked
- Fails: standard meal
- A safe fallback, with a note
- ← Back to page 8

## 23. One request through the search

Layout: mp_rag_trace

Reader question: What happens to one real request?

Message: Craving words decide whether a recipe is served; the vegan match only orders recipes that already pass.

Exact face text:

- APPENDIX
- Choosing the meal › One request
- One request through the search
- A vegan asks for chicken fried rice: the real scores from the word index the live app runs.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 23
- TAKEAWAY
- Craving words decide whether a recipe is served; the vegan match only orders recipes that already pass.
- REQUEST
- chicken fried rice
- vegan
- 76
- recipes
- 30
- safe for a vegan
- 6
- pass the gate
- 1
- served
- How the top scores add up
- Similarity
- Craving words
- Vegan match, not counted at the gate
- Tofu Fried Rice
- "fried" and "rice"
- 0.60
- Vegan Burrito Bowl
- "rice" only
- 0.26
- Edamame Brown Rice Bowl
- "rice" only
- 0.25
- Vegan Oat Bowl
- no craving word: ×0.15
- 0.09
- gate 0.16
- SERVED, FOR AN AVERAGE MAN
- Tofu Fried Rice
- Portions ×1.28, from 633 kcal to an 809 kcal target
- 809 kcal after the nutrition check
- Rebalanced to protein 23%, carbs 46%, fat 31%
- 3 of 5 ingredients estimated, and labelled
- Shopping list $17.90
- ← Back to page 8

## 24. With pinned USDA foods, 72 of 72 plans meet both targets

Layout: mp_bench

Reader question: Do the plans still hold with independent nutrition data?

Message: The early drop measured the lookup, not the recipes: pinned to the right foods, every plan meets its targets.

Exact face text:

- APPENDIX
- Nutrition › USDA data
- With pinned USDA foods, 72 of 72 plans meet both targets
- The same 72 requests with ingredient nutrition from USDA FoodData Central, 23 November 2026.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 24
- TAKEAWAY
- The early drop measured the lookup, not the recipes: pinned to the right foods, every plan meets its targets.
- Benchmark plans, out of 72
- Both targets met
- Calories within 10%
- 72
- 72
- Offline
- local tables
- 64
- 47
- Name search
- energy read in kJ
- 72
- 50
- Name search
- kJ fixed
- 72
- 72
- Pinned foods
- one reviewed USDA ID each
- 16 of 22
- name-search misses came from one wrong match: / lean turkey mince found minced ham
- 0 of 72
- plans use an estimated ingredient, down from 68 / offline
- 144 of 152
- wider check; most of the 8 misses are Hass / avocado and store-bought hummus, kept on / purpose
- ← Back to page 9

## 25. The search test: 80 cravings with known right answers

Layout: mp_match

Reader question: How do we know whether search picked the right recipe?

Message: A case passes only if the right recipe comes first and is served; an off-menu case passes only if it falls back.

Exact face text:

- APPENDIX
- Limits › Search test
- The search test: 80 cravings with known right answers
- Each craving was labelled with the recipes that would satisfy it before any version of search was run.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 25
- TAKEAWAY
- A case passes only if the right recipe comes first and is served; an off-menu case passes only if it falls back.
- Why one case fails: a vegan asks for "tacos"
- CRAVING
- tacos
- Diet rule: vegan, so 30 of 76 recipes are safe.
- THE RIGHT RECIPE, SAFE FOR A VEGAN
- Tempeh Taco Bowl
- taco
- mexican
- rice bowl
- vegan
- "tacos" is not "taco": no recipe shares a craving word
- WHAT THE PLANNER SERVES
- A standard meal
- with a note that nothing on the menu matched
- Direct
- Uses the recipe's words: "chicken fried / rice", "turkey chili".
- 28 cravings
- Reworded
- Little word overlap: "poke bowl", "fish / and chips", or misspelt "samon".
- 28 cravings
- Diet rule
- A vegan's "fried rice" must find Tofu / Fried Rice, not the chicken one.
- 12 cravings
- Off-menu
- "pizza" or "ice cream" should get a / standard meal and a note.
- 12 cravings
- ← Back to page 14

## 26. Smarter search ranks better, but one rule still limits it

Layout: mp_bench

Reader question: Would a better search model pick better meals?

Message: One rule, not the search engine, now limits search: the same 10 cravings fall back in every version.

Exact face text:

- APPENDIX
- Limits › Search results
- Smarter search ranks better, but one rule still limits it
- 80 labelled cravings, three versions of recipe search on the same requests, 29 December 2026.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 26
- TAKEAWAY
- One rule, not the search engine, now limits search: the same 10 cravings fall back in every version.
- 68 cravings with a right recipe: what each version serves
- Standard meal (fell back)
- Wrong recipe
- Right recipe
- TF-IDF
- keywords, in the app
- 49
- 9
- 10
- Embeddings
- MiniLM sentence model
- 52
- 6
- 10
- Hybrid
- equal mix of both
- 52
- 6
- 10
- The same 10 cravings in every version
- 56 of 68
- ranked right first by embeddings, up from 50: better / ranking turns 3 wrong recipes into right ones
- 11 of 12
- off-menu cravings correctly fall back; lamb roast / gets a pork roast
- 75% to 79%
- of all 80 served right; the gain's 95% interval / includes zero
- ← Back to page 14

## 27. 16 cravings are wrong in every version, most of them reworded

Layout: mp_dotgrid

Reader question: Where does each version of search win or lose?

Message: Better models move a few dots; the shaded band of shared misses is what the next fix has to shrink.

Exact face text:

- APPENDIX
- Limits › Search by kind
- 16 cravings are wrong in every version, most of them reworded
- The same 80 cravings, one column each, grouped by kind and sorted so shared misses sit at the right.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 27
- TAKEAWAY
- Better models move a few dots; the shaded band of shared misses is what the next fix has to shrink.
- Every craving is a column: a filled dot when that version served it right
- TF-IDF
- 60
- Embeddings
- 63
- Hybrid
- 63
- Direct · 28
- Reworded · 28
- Diet rule · 12
- Off-menu · 12
- Shaded: wrong in all three versions (16 of 80), such as pho, poke bowl, porridge, prawns, dal, kebab, nachos and the misspelt samon. Scores at left are out of 80.
- Steak and potatoes
- keywords serve Steak Salad Bowl; embeddings find / Steak and Potato Wedges
- Low-sodium bowl
- for a chicken rice bowl with high blood pressure, / embeddings lose the low-sodium recipe; the hybrid / keeps it
- 2 of 10
- shared fallbacks are plurals: prawns against "prawn", / tacos against "taco"
- ← Back to page 14

## 28. Photo credits

Layout: references

Reader question: Where do the photos come from?

Message: Appendix: photo credits.

Exact face text:

- APPENDIX
- Photo credits
- Photo credits
- Every photo is CC0 1.0 from Wikimedia Commons, by Andy Li; none shows the app's own meals.
- AI Meal Planner · Manh Tuan (Mike) Nguyen
- 28
- Cover: Chicken fried rice, Stir Fry by CK (2023), Andy Li, CC0 1.0
- Why it matters: Spaghetti bolognese, Enzo's (2026), Andy Li, CC0 1.0
- Thank you: Miso aubergine and salmon poke bowls, Island Poké (2023), Andy Li, CC0 1.0
- Search test: Cajun cauliflower tacos, The Cow Shed (2026), Andy Li, CC0 1.0
