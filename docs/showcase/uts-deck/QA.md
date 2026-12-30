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

## 30 December 2026: kit 0.12.0

The owner asked for one style for notes, superscripts, links and footers in every deck. `kit-pin.json` records kit 0.12.0 (bfcb2ee) and engine 80208d7, and the brief sets `"reference_style": "linked"`. Page numbers in the text and agenda rows open their page. The footer is now the project name and the author. No slide text changes. `output/deck.pdf` and its small records are rebuilt. `output/deck.html` (15 MB) is still the earlier build, without the new links and footer.

Checked: built and exported on a copy, and compared page by page with a build of the old brief. Only pages with links or reset notes change, apart from the footer. `check_deck` reports 0 problems, `check_references` 0 and `check_markers` 0 findings, and `audit_layout` 10 findings (10 before). Not checked: every changed page by eye; no external review.

## 30 December 2026: new closing slide, kit 0.14.0

The owner approved the closing text after seeing before and after pages. Slide 16 now uses the kit's `closing_summary` layout: the headline, one result, its limit, the next step, two links and the author. Its picture is a 400 × 540 crop, `closing-slide`, of a picture the deck already had. `kit-pin.json` records kit 0.14.0 (806a8f6) and engine c12f070; the kit's other changes since 0.12.0 are opt-in and not used here. `output/deck.html` (15 MB) is still the earlier build.

Checked: built and exported in place. Only page 16 of the PDF differs from the last commit. `check_deck` reports 0 problems; `check_markers`, `check_references` and `check_text_overlap` 0 findings. The closing slide was viewed. Not checked: browser navigation; no external review.
