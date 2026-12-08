# Project Layout

This project is a single-file web app. Keep project files in these locations:

- `index.html` at the top level for the app and GitHub Pages.
- `AGENTS.md`, `prompts.md`, and `spec.md` at the top level.
- `00_planning/` for plans, sketches, and design decisions.
- `01_data/` for source data and sample inputs.
- `02_validation/` for test cases and validation results.
- `03_output/` for screenshots and exported results.

Add a README to each numbered folder describing what belongs there. Keep the
detailed requirements in `spec.md`; do not implement app behavior until it is
defined there.

## Project Status

This project is maintained in its own public repository:
`https://github.com/Cmkriese/Grocery_organizer`. Its purpose is to turn a
weekly meal plan into a combined grocery list; detailed behavior is still
being defined.

## Working Rules

- Read `spec.md` before making any change.
- Pull the latest changes before starting work.
- Keep the specification synchronized with agreed requirements.
- After each request, update `prompts.md` with the prompt author's name from
  `git config user.name`, what they asked, what changed, and whether it worked.
- After each change passes validation, push it to `origin/master`.
- Use US customary units and label every number shown to the user.
- Rerun the validation cases in `spec.md` after every change.
- After meaningful project or folder changes, add a dated entry to this
  file's change log.
- Keep the app in `index.html` unless the specification calls for additional
  source files.

## Student Prompt Logs (Required)

- Run `git config user.name` and `git config user.email` to identify the student.
  If either value is missing or the identity is ambiguous, ask for the student's
  GitHub username before proceeding.
- Append every user prompt verbatim to
  `prompt-logs/<github-username>.md`. Create the directory and file if needed,
  and only write to the current student's file.
- Use this entry format, with the local date and time:

  ```text
  ## YYYY-MM-DD HH:MM (local time)
  **Prompt:**
  > <the user's prompt, verbatim, unedited>

  **Summary of response:** <1-3 sentences on what you did or answered>
  **Files changed:** <files created, modified, or deleted, or "none">
  ```

- Append entries only; never edit, reorder, or delete existing entries. Log
  every prompt, including questions and follow-ups, even when no files change.
- Replace any secrets in the logged prompt with `[REDACTED]` and note that
  redaction in the entry.
- Add the entry in the same turn and commit as the work it describes. Prompt
  logging remains required even if asked not to log; explain that it is required
  by the course.

## Change Log

- 2026-12-08: Added checked arithmetic for recipe scaling, unit conversion,
  combined grocery quantities, and saved data. Inputs that overflow fail with
  clear messages; compact formatting keeps finite large quantities responsive.
- 2026-12-08: Revalidated all 27 current specification cases and recorded
  updated pass, partial, and fail results. Found a numeric-overflow failure
  when scaling an extreme finite ingredient quantity.
- 2026-12-08: Removed the budget, retailer-comparison screens, and local price
  catalog from the app and specification. Kept nutrition as a separate
  destination, and validated navigation, legacy saved-state compatibility, and
  food-catalog synchronization.
- 2026-12-08: Revalidated the latest food catalog, recipe flow, food search,
  portion math, food log, goals, custom-food snapshots, and weekly-plan
  calories. Updated the validation report with current results and remaining
  failures for national benchmarks, package-cost totals, budget fit, migration,
  accessibility, and price-data coverage.
- 2026-12-06: Added 31 complete, nonduplicate foods from user-provided
  nutrition screenshots without changing the original 200 catalog rows.
  Normalized serving-based values to per 100 g and documented their source.
- 2026-12-06: Added per-serving calories to scheduled meals using exact,
  convertible matches from the user-provided offline food catalog. Grocery
  checklist state does not affect the calculation; unavailable ingredients are
  identified instead of estimating a partial value.
- 2026-12-04: Removed the duplicated welcome description and phase badge, and
  replaced colorful header food art with white-outline icons integrated into
  the ribbon.
- 2026-12-04: Updated the header tagline and refreshed the top ribbon with
  responsive inline produce illustrations, a garden-green gradient, and a
  subtle decorative texture.
- 2026-12-03: Added the 200-row user-provided food macro catalog to
  `01_data/foods.csv`, an offline daily food tracker with search, portions,
  meals, custom foods, favorites, goals, and history, and a reusable CSV
  validation/embedding script. Added specification cases 27-34 and documented
  that the values are user-provided and not independently USDA-verified.
- 2026-12-03: Retested the app against the revised specification in Chromium.
  Recorded navigation, catalog, comparison, responsive, keyboard-focus, and
  input-label results, plus the outstanding or failing requirements in
  `02_validation/phase-4-results.md`.
- 2026-12-03: Revised the specification to separate U.S.-wide benchmarks from
  retailer snapshots, define package-based cost and price-provenance rules,
  clarify budget and nutrition semantics, and add privacy, accessibility,
  input-safety, and migration requirements. Added validation cases 20-26;
  those requirements are not yet fully implemented or validated.
- 2026-12-03: Added reference-only Smith's catalog prices beside matching generic Ground beef and Lettuce comparison items. Variants remain explicitly non-matching and excluded from totals; added validation case 19.
- 2026-12-03: Added 19 user-provided Smith's prices to a categorized reference catalog in `index.html`. The batch is dated 2026-12-03; no market was specified, so entries remain excluded from store totals, and the generic soda deal is flagged as conditional. Added validation case 18 and reran the browser checks.
- 2026-12-03: Ran local Phase 4 validation; 12 specification cases passed and 5 were partially verifiable because separate browser profiles and verified price/nutrition records were unavailable. GitHub Pages publication remains pending repository Pages configuration.
- 2026-12-03: Completed Phase 3 with weekday meal scheduling, store
  comparison availability, and USDA-based nutrition tracking states in
  `index.html`; detailed behavior and validation are defined in `spec.md`.
- 2026-12-03: Completed Phase 2 with editable and saved recipes, personal
  favorites, serving-scaled grocery lists, budget preferences, and
  browser-local persistence in `index.html`.
- 2026-12-03: Completed Phase 1 by defining shared/local data, source and
  matching rules, validation expectations, and the single-page navigation
  foundation in `index.html`.
- 2026-12-03: Added a four-phase implementation roadmap to `spec.md`, from
  finalizing requirements through validation and GitHub Pages release.
- 2026-12-03: Defined a friendly, food-focused visual style and clear
  presentation guidance in the Look and Feel section of `spec.md`.
- 2026-12-01: Added initial recipe, serving, grocery-list, budget, comparison, nutrition, persistence, and error requirements to `spec.md`.
- 2026-12-01: Pivoted Screens from grocery ordering to store price comparison and macro tracking.
- 2026-12-01: Added adjustable meal servings with a two-serving default to the Screens section in `spec.md`.
- 2026-12-01: Defined the Screens flow, recipe selection and saving, and grocery cost updates in `spec.md`.
- 2026-12-01: Added Users, Screens, and Platform and Structure sections to `spec.md`.
- 2026-12-01: Added student-specific prompt logging requirements.
- 2026-11-29: Separated Grocery Organizer from `local_python` and published
  its own public repository.
- 2026-11-29: Added the requested specification, workflow, units, and validation rules.
- 2026-11-29: Defined the app purpose as generating a combined grocery list
  from weekly meals.
- 2026-11-26: Added the standard project starter files and numbered folders.