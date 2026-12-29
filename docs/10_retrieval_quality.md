# 10. Recipe search quality

How well search ranks the right recipe for a craving, measured on a labelled
set, so versions of search can be compared on the same requests (an offline
A/B test). The meal-quality baseline (`7_meal_quality.md`) checks the plan a
request produces; this checks the step before it. Decision: DEC-46.

```bash
uv run python scripts/retrieval_eval.py                       # TF-IDF, the deployed search
uv run --extra semantic-rag python scripts/retrieval_eval.py \
  --backends tfidf embeddings hybrid --json docs/retrieval/comparison.json
```

## 1. The set

80 cravings in `backend/app/evaluation/retrieval_cravings.json`, each with the
recipes that would satisfy it, labelled before any version was run:

- **direct** (28): the craving uses the recipe's words ("chicken fried rice");
- **paraphrase** (28): little word overlap ("poke bowl", "fish and chips",
  "porridge") or a misspelling ("samon");
- **constrained** (12): vegan, vegetarian, gluten-free, peanut or hypertension
  limits narrow the allowed recipes;
- **off_menu** (12): nothing fits ("pizza", "lamb roast"), so the planner should
  fall back to a template.

A case is **correct** when the top recipe is labelled and the planner would serve
it (its relevance clears the 0.16 threshold), or, off-menu, when it falls back.
Hit@k and MRR rank every allowed recipe. The script refuses a label that names an
unknown recipe or one the diet rules forbid. `test_retrieval_eval.py` holds the
TF-IDF numbers as a floor.

## 2. Results, 2026-12-29 (`main` at `3cd2aed`, 76 recipes)

| Search | Correct | Hit@1 | Hit@3 | MRR | Wrong fallbacks | Off-menu fall back |
|---|---|---|---|---|---|---|
| tfidf | 75% | 74% | 82% | 0.79 | 10 of 68 | 11 of 12 |
| embeddings | 79% | 82% | 88% | 0.86 | 10 of 68 | 11 of 12 |
| hybrid | 79% | 82% | 87% | 0.86 | 10 of 68 | 11 of 12 |

Share correct by kind of craving:

| Search | direct | paraphrase | constrained | off_menu |
|---|---|---|---|---|
| tfidf | 96% | 46% | 75% | 92% |
| embeddings | 100% | 54% | 75% | 92% |
| hybrid | 100% | 50% | 83% | 92% |

Paired against the first backend (share correct, 95% bootstrap interval):

- embeddings: +3.8% (-1.2% to +10.0%); right only here 4, right only in the baseline 1
- hybrid: +3.8% (+0.0% to +8.8%); right only here 3, right only in the baseline 0

The embedding model is `all-MiniLM-L6-v2`; hybrid is an equal mix of its cosine
similarity and TF-IDF's. Every other part of scoring (craving-word overlap, the
preference bonus, the threshold) is unchanged.

## 3. What it shows

1. **Embeddings rank better.** Hit@1 rises from 74% to 82% and MRR from 0.79 to
   0.86, mostly on paraphrases: "steak and potatoes", "post workout meal with lots
   of protein", "soup" under hypertension.
2. **But the request outcome barely moves.** Share correct goes from 75% to 79%,
   and the paired interval for embeddings includes zero. The reason is the
   fallback gate, not ranking: every version wrongly falls back on the same 10 of
   68 matchable cravings ("something like pho", "porridge", "prawns", "dal",
   "kebab", "nachos", both misspellings, "chinese takeaway", vegan "tacos").
   Relevance is multiplied by 0.15 when no craving word appears in the recipe
   (DEC-27), which is what keeps "pizza" off the menu, and it also discards what
   embeddings understand about "pho".
3. **A plain threshold on embedding similarity does not separate them.** Off-menu
   cravings reach 0.44 ("french fries") and 0.39 ("lamb roast") while correct
   paraphrases sit as low as 0.34 ("porridge", "prawns"). Dropping the word gate
   and trying thresholds from 0.35 to 0.50 scored 60% to 70% correct, all worse
   than TF-IDF. Those trials were tuned on this set, so they are exploratory.
4. **Installing the extra changes the default.** With `semantic-rag` installed,
   `RAG_BACKEND=auto` switches to embeddings at 50+ recipes. The meal-quality
   baseline still meets the targets for 72 of 72 that way, but four retrieval
   regression tests written for TF-IDF fail. CI and the image don't install it, so
   production is unaffected; anyone installing it locally should know.

## 4. Next

- Fix the gate before switching search: for example a small synonym list for
  the paraphrases (prawn, porridge, pho), or a learned "is this on the menu"
  check, measured on a held-out set of new cravings so it isn't tuned on these.
- Grow the set with cravings from real users (with consent, P9) before trusting
  differences of a few cases.
- Only then choose a backend for production, and measure the image size and
  cold start of the embedding model on Cloud Run.
