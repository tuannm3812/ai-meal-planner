# Presentation delivery checklist

Deck and review date __________

Requested outputs and delivery location __________

Kit and engine revisions used __________

Final PDF SHA-256 from output/qa-report.json __________

Tick a step after recording evidence. For a partial delivery or an inapplicable check, record the reason and what the recipient can rely on. Keep prior reviews when revising a deck.

- [ ] **Scope.** Record the audience, objective, duration or reading context, and deliverables in slide-brief.md.
- [ ] **Project.** Confirm the intended pins and local overrides. Identify the baseline for an existing deck.
- [ ] **Evidence.** Record source locators, cutoff, substantive numeric claims, units and limitations. Check asset credits and affiliation where applicable.
- [ ] **Authoring.** Review the reader question, supported message, layout, exact copy, source and presenter notes for each slide. Check that overview point count follows the message, optional next/takeaway blocks add distinct value, and sources/notes/legends have separate roles. Verify bold Source:/Note: labels and matching figure/chart superscripts placed after Note:, equal 20 pt overview gaps, appropriate 40/52 pt horizontal takeaways and actual encoding keys above figures/charts. For an actual project, replace cover/deck-title placeholders and copied sample labels; confirm subject/work label, title and subtitle have distinct roles. In worked examples, verify the input, rule, result, source-note mapping and evidence scope.
- [ ] **Build and export.** Run build, export and final PDF check in order. Record the page count, report locations and PDF hash.
- [ ] **Visual and content review.** List reviewed pages and any corrections. Check palette A section/theme mappings and the independent Viridis data scales. Verify each agenda row against the actual section and its first and last pages in the exported PDF. Check the whole story and inspect all new or changed pages at presentation size.
- [ ] **HTML and sources.** Exercise navigation, notes, source links and PDF download from the delivery copy. Record which files or links were checked.
- [ ] **Handoff.** Open the requested deliverables. Record paths, companion files, outstanding checks and their impact.

See the [agent workflow](https://github.com/tuannm3812/uts-deck-kit/blob/main/AGENT-WORKFLOW.md) in the private kit for the decision paths and commands.

## Review, 23 November 2026: appendix A5 and A6

- **Scope.** Mike asked for the important results of the latest runs in the appendix. Added A5 (workout check, PR #57) and A6 (USDA benchmark, PR #59, DEC-41, §6 of docs/7_meal_quality.md). The dietitian and user-test plan (PR #56) is a plan, not a result, so it is not on a slide.
- **Project.** Kit `uts-deck-kit` 9a6654f (0.6.0 plus the merged HTML counter fix; kit-pin.json updated for `uts_kit/render.py`). Engine: the Mac's `deck-kit` files copied unchanged; every file matches the hashes in kit-pin.json, so the engine commit reads null in build-manifest.json only because the copy had no git history. Built in a cloud session with Chrome and Poppler.
- **Evidence.** New rows in claims-register.md and sources.md (`workouts`, `usda-run`). USDA numbers are from branch `claude/project-thread-u7ncjg` (PR #59, 55f12c5), not yet on main.
- **Authoring.** New layout `mp_bench`: chart left with its key above it, three numbers right, takeaway band. Viridis only: body #3B528B, workout #21918C, removed exercise #440154 outline. Stale lines updated: slide 14 (USDA result, migrations done, body-temperature default), slide 15 (columns, milestones, takeaway), A1 (a stated workout replaces the usual week's exercise).
- **Build and export.** build, export_pdf, check_deck, audit_layout and check_markers: 0 problems, 0 findings, 0 marker findings. 22 pages. PDF SHA-256 `13cd61bab05a87713623efc07130a4ae9597b3fa2a742fc024a38c05360bdd57`.
- **Visual review.** Pages 14, 15, 17, 21 and 22 inspected at 110 dpi. Agenda unchanged (the appendix is not on it).
- **HTML.** Arrow-key navigation reaches 22 / 22 in output/deck.html.
- **Update, 23 November 2026.** A6 now ends on pinned USDA foods (PR #61, DEC-42, §7): 72 of 72, wider 144 of 152, no estimated ingredient. Slide 14 and 15 follow it (USDA foods pinned; "Review the 28% meal target" from pending-tasks.md replaces the done pin task; Measured closes with "Check requests it was not tuned on"). Checks clean; pages 14, 15 and 22 inspected.

## 28 December 2026: kit 0.11.0

The owner asked for the 0.11.0 release to be applied to the decks. `kit-pin.json` records kit 0.11.0 (69d6e9f) and engine baebfb1. No slide changes. `output/` is left as it was, because the rebuilt PDF looks the same.

Checked: built and exported on a copy, every page compared as an image with a 0.10.0 build. `check_deck` reports 0 problems, `check_markers` 0 findings and `audit_layout` 10 findings, the same as on 0.10.0. No line runs through a word. Not checked: browser navigation; no external review. Photos, category colours and the slide structure were not added, because finished charts and stories stay as they are.

## Review, 29 December 2026: appendix A7, recipe search

- **Scope.** Mike asked for the search test's output in the appendix. Added A7 (`search`, mp_bench) from PR #72 (docs/10_retrieval_quality.md, DEC-46). No main-deck slide changed.
- **Evidence.** New rows in claims-register.md (search test, its date) and sources.md (`search-test`). Numbers from docs/retrieval/comparison.json.
- **Build.** Kit 0.11.0 at 69d6e9f, engine files matching kit-pin.json (copied from the owner's Mac). 23 pages; check_deck reports no problems; check_markers 0 findings; audit_layout's 10 findings are all on page 1 and were there before this change. PDF SHA-256 starts e37b0c691b4bf138.
- **Visual.** Pages 22 and 23 inspected at 1600 x 900. The first title overflowed its frame; shortened to "A7. Smarter search ranks better, but one rule still limits it".
- **Update, 29 December 2026.** Mike asked for more detail. Added A7 (`search_how`, mp_choosing: the four kinds of craving and the vegan "tacos" failure, 76 to 30 to 0) and A9 (`search_kinds`, mp_bench: share served right by kind for each version, three examples); the results slide is now A8. 25 pages; check_deck no problems, check_markers 0, audit_layout unchanged (page 1 only). Pages 23 to 25 inspected. PDF SHA-256 starts 2cd18846bf85e4bf.
- **Update, 29 December 2026, visuals.** Mike approved three redraws. A7 is `mp_match` (craving chip, the Tempeh Taco Bowl's tags with "taco" in coral, the standard meal served); A8's chart is `units` (one square per craving: right recipe, wrong recipe, standard meal, with the same 10 framed across all three versions); A9 is `mp_dotgrid` (one column per craving, one row per version, shared misses shaded). New layouts live in project_layouts.py; per-craving data is in docs/retrieval/comparison.json `results`. 25 pages; check_deck no problems, check_markers 0, audit_layout unchanged. Pages 23 to 25 inspected. PDF SHA-256 starts 66aade2612378a80.
- **Update, 29 December 2026, whole-deck review.** Mike said "do all" to four review items and the photo. (1) Stale facts: slide 13 now shows 780 Python tests (688 backend, 92 Streamlit) at 97%, from CI run 52451319361 on PR #72; slide 15's timeline gains 29 Dec (search test); the cover reads December 2026. (2) Slide 14 adds "75% of 80 cravings find the right recipe" under Measured; slide 15 adds "Fix the search word rule (A8)" under Now. (3) Slide 12 is simpler: the guarantees row moved to the presenter notes, each step's text is one short line under its name, Streamlit is the backup demo and React the main app (DEC-37), and the Gemini logo is gone. (4) The agenda lists the appendix under "After the main sections" (17–20, 21–25); "Calorie target" and "Choosing the meal" became one entry (7–8) to make room. A7's craving card shows a CC0 photo of tacos (assets/photos/a7-cauliflower-tacos.provenance.json; not the app's recipe). 25 pages; check_deck no problems, check_markers 0, audit_layout 10 findings on page 1 only, as before. Compared as images with a build of the previous commit: only pages 1, 2, 12, 13, 14, 15 and 23 changed. PDF SHA-256 starts 77dd00380fe19318.
- **Update, 30 December 2026, how search works.** Mike asked for more walkthrough and a detailed architecture of the recipe search. Added A10 (`rag_arch`, mp_rag_arch: what is built once at start-up, and the four steps each request runs, with the gate's two outcomes) and A11 (`rag_trace`, mp_rag_trace: the vegan "chicken fried rice" request from the choosing slide, the recipes left at each step, how four scores add up against the 0.16 gate, and what is served). Numbers come from a TF-IDF retriever run and an offline service run on 30 December 2026 (claims-register.md). The agenda's second appendix entry now runs to page 27. 27 pages; check_deck no problems, check_markers 0, audit_layout 10 findings on page 1 only, as before. Pages 1 to 25 compared as images with the previous build: only the agenda line changed. Pages 26 and 27 inspected. PDF SHA-256 starts 3e1d04e3c21c9fae.
