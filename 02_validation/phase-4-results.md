# Phase 4 Validation Results

Original validation date: 2026-12-03

> **Scope note:** Results in the historical sections below predate removal of
> budget and retailer price-comparison features. The current specification and
> the latest scope revalidation at the end of this report supersede those
> feature-specific results.

## Test environment

- Tested the local `index.html` in Chromium.
- Checked responsive layout at 320 px, 768 px, and 1280 px; no horizontal
  overflow was found.
- No uncaught page errors or third-party HTTP(S) requests were observed.
- Retested on 2026-12-04 at 15:41 local time after the header update. The
  requested tagline and three decorative inline food illustrations appeared
  without overlap or horizontal overflow at 320 px, 768 px, and 1280 px. No
  page errors or external HTTP(S) requests were observed.
- Retested on 2026-12-04 at 15:46 local time after the ribbon revision. The
  repeated welcome description and phase badge were absent; one white-outline
  illustration appeared on the ribbon's right side without overlapping the
  text. No horizontal overflow occurred at 320 px, 768 px, 1280 px, or 1600 px;
  no page errors or external requests were observed.
- Rechecked case 19 in Chromium with the nine selected items shown in the
  comparison. Only Ground beef and Lettuce displayed related reference prices;
  the count remained 0 of 9 and the total remained unavailable. Verified
  responsive widths at 320 px, 768 px, and 1280 px after this UI change.
- Retested on 2026-12-03 at 16:26 local time. No-fragment startup showed
  Welcome; navigation to Comparison and browser Back returned the expected
  sections. The catalog contained 19 products in six categories, and all six
  store cards showed 0 of 9 matches with unavailable totals. No horizontal
  overflow appeared at 320 px, 768 px, or 1280 px; reload produced no page
  errors or external HTTP(S) requests. The first Tab focused the skip link,
  and all 25 inputs had labels or accessible names. No saved selections were
  changed during this read-only retest.
- Results for cases 1-18 are from the prior catalog validation run. Cases
  requiring an isolated profile, market-specific price records, or complete
  USDA records remain partial.
- New or expanded requirements remain incomplete. Cases 20, 21, 23, and 26
  fail because required functionality is missing. Cases 22 and 25 are partial;
  case 24 still lacks contrast and cross-browser checks.

## Specification cases

| Case | Result | Notes |
| --- | --- | --- |
| 1. Section navigation | Pass | Default screen, fragment navigation, direct links, and browser back/forward. |
| 2. Shared recipe catalog | Partial | Seven built-in recipes and browser-local saved recipe data verified. The browser test environment did not permit a separate isolated profile. |
| 3. Recipe creation and favorites | Pass | Valid save, invalid name/quantity/empty rows, favorite filter, built-in edit, and reload. |
| 4. Ingredient matching | Pass | Normalized names match; `green onion` and `scallion` stay separate. |
| 5. Volume conversion | Pass | 3 tsp plus 1 tbsp displays as 2 tbsp. |
| 6. Weight conversion | Pass | 8 oz plus 1 lb displays as 1.5 lb. |
| 7. Incompatible units | Pass | Volume/weight, can/package, and differing package sizes stay separate. |
| 8. Serving and grocery updates | Pass | Default servings, scaling, checklist edits, custom items, removal, and persistence. |
| 9. Budget entry | Partial | Valid, zero, and blank budgets; spending preference persistence; invalid negative and over-precision values. New budget-fit semantics and ensuring preferences do not change selections remain unverified. |
| 10. Price availability | Partial | Smith's prices are displayed as reference-only because the market is unspecified; totals remain unavailable and never `$0`. Current/stale market-specific snapshot branches cannot be exercised. |
| 11. Nutrition availability | Partial | No USDA records are bundled. Missing ingredients produce an unavailable result without partial totals; complete calculations cannot be exercised. The app supports USDA records only, not the specification's labeled user-provided records. |
| 12. Persistence and privacy | Partial | Local persistence, blocked-storage warning, and no third-party requests verified. Separate-profile isolation could not be tested in this browser environment. |
| 13. Storage errors | Partial | Corrupt JSON triggers a warning, remains untouched, and does not prevent session use. Migration-failure preservation is unverified. |
| 14. Weekly meal plan | Pass | New meals are unscheduled; multiple meals group by weekday; assignments persist and are removed with their meal. |
| 15. Store comparison | Partial | Needed-item counts update; all six stores show unavailable totals without zero prices. Complete package-cost fixtures and national-benchmark isolation are unverified. The empty-selection state was not exercised to preserve the shared saved plan. |
| 16. Nutrition tracking | Partial | Missing-record behavior and affected ingredients verified; complete source-record calculations are unavailable, and the empty-selection state was not exercised to preserve the shared saved plan. The current implementation is USDA-only. |
| 17. Phase 3 persistence and privacy | Pass | Weekday assignments remain local after reload; no third-party requests observed. |
| 18. Categorized price catalog | Pass | All 19 listed prices appear under the six categories; Pantry is empty, the date and required product fields display, and the conditional Soda entry is excluded from totals. |
| 19. Reference-only comparison hints | Pass | Smith's shows the 85/15 and 80/20 ground beef prices and iceberg and romaine lettuce prices beside generic items; both remain excluded from current match counts and totals. No unrelated catalog prices are shown. |
| 20. National benchmark isolation | Fail | The current app has no national benchmark panel or benchmark data path; missing benchmark items cannot be displayed. |
| 21. Package-purchase calculation | Fail | Retail totals multiply required quantity by listed price; whole-package rounding and package-yield conversions are absent. |
| 22. Price provenance and conditions | Partial | The reference catalog labels its user-provided source, unspecified market, date, and conditional sale. No market-matched snapshots are available to test current/stale selection or coupon eligibility. |
| 23. Budget result semantics | Fail | The app saves the budget and preference but has no budget-fit calculation for retailer or national totals. |
| 24. Accessibility and supported browsers | Partial | Chromium spot checks passed for first keyboard focus, input names, and responsive widths. WCAG 2.2 AA contrast and other supported browsers were not tested. |
| 25. Input bounds and numeric safety | Partial | Input limits and basic HTML constraints are present, but invalid-boundary submission and overflow behavior were not exercised. |
| 26. Saved-data migration | Fail | Saved-state loading accepts only version 1; no migration path for an earlier schema is implemented. |

## Release status

The public GitHub Pages URL,
<https://cmkriese.github.io/Grocery_organizer/>, returns 404. The repository
has no GitHub Actions workflows, and Pages settings could not be accessed in
this environment. Phase 4 release is therefore not complete. To publish the
top-level `index.html`, configure repository **Settings > Pages** to deploy
from branch `master` and folder `/ (root)`, then verify the site URL.

## Food database and daily tracker validation

Retested locally on 2026-12-03 at 17:11 local time. Automated browser actions
used the local `file:` page; temporary test data was removed afterward.

| Case | Result | Notes |
| --- | --- | --- |
| 27. Food database integrity | Pass | `python 01_data/import_foods.py --check` confirmed 200 rows and an exact embedded copy. IDs, columns, reference units, nutrient values, and preserved forms were checked. |
| 28. Food search and categories | Pass | Live search and category filtering returned expected foods, including beverage matches; results showed reference servings and all four nutrients. |
| 29. Food portion calculation | Pass | ID 1 at 150 g displayed 247.5 Calories, 46.5 g protein, 0 g carbohydrates, and 5.4 g fat. A 250 ml coffee portion displayed 5 Calories. |
| 30. Daily food logging | Pass | Added entries to breakfast, lunch, dinner, and snacks; verified daily totals, date isolation, and removal updating totals. |
| 31. Daily goals | Pass | Positive Calories and protein goals persisted across reload and showed progress. A zero goal was rejected and did not create saved data. |
| 32. Custom foods and favorites | Pass | Created and edited a custom food, favorited it, and verified the favorite and custom category after reload. A previously logged portion retained its original nutrient snapshot. |
| 33. Food-log history and privacy | Pass | Logs persisted after reload and remained isolated when switching dates. Tracker data used `grocery-organizer.food-tracker.v1`, separate from the plan key; no runtime data request is used. |
| 34. Food import validation | Pass | `--check` passed; eight invalid inputs were rejected, covering missing columns, wrong row count, malformed or missing nutrients, wrong serving base or unit, duplicate IDs, and invalid IDs. |

Regression smoke checks also confirmed recipe selection, grocery-list generation,
the existing six-category price catalog, and responsive layouts at 320 px,
768 px, and 1280 px. At each width the document did not exceed the viewport.
The supplied nutrition values remain user-provided and were not independently
verified against the linked article. Existing Phase 4 limitations in cases
1-26 remain as recorded above; the separate full-macro nutrition panel still
requires exact source records, ingredient-level matches, and compatible
conversions.

## Expanded food catalog validation

Retested locally on 2026-12-06 after adding the screenshot-derived records.

| Case | Result | Notes |
| --- | --- | --- |
| 27. Food database integrity | Pass | The catalog contains 231 rows with unique contiguous IDs, complete nutrients, expected reference units, and an exact embedded copy. The original 200 rows are unchanged. |
| 28. Food search and categories | Pass | Browser search for `Nectarine` returned the new `Nectarine (raw)` entry with its 100 g reference serving and all four nutrients. |
| 34. Food import validation | Pass | The importer accepted 231 rows and rejected fewer than 200 rows, a missing ID, a duplicate ID, a normalized duplicate name, and a missing nutrient. `--check` confirmed the embedded CSV. |
| 36. Screenshot catalog additions | Pass | All 31 supported entries were present; serving-based values matched per-100-g calculations from the displayed portion weights. The original rows and incomplete/duplicate exclusions were checked. |

The supplied screenshot values remain user-provided and are not independently
verified. Recipe household measures still require their own explicit,
ingredient-specific conversions before they can be used in weekly-plan totals.

## Weekly-plan calorie validation

Retested locally on 2026-12-06 using the local `file:` page.

| Case | Result | Notes |
| --- | --- | --- |
| 35. Weekly-plan calories | Pass | A two-serving custom recipe with 100 g of `Apple (with skin)` showed 26 Calories per serving and identified the user-provided catalog as its source. The same value appeared for 3.5274 oz; unchecking the grocery item and changing planned servings to four did not change it. Adding an unmatched ingredient or changing the apple quantity to cups made the entire calorie value unavailable and identified the missing ingredient. |

Responsive checks at 320 px, 768 px, and 1280 px showed no horizontal overflow.
The offline food-data check passed, editor diagnostics reported no errors, and
the browser recorded no external HTTP requests. Temporary test recipe and plan
data were removed. Recipes with unmatched catalog names or unsupported units
continue to show unavailable rather than an estimate.

## Latest revalidation

Retested on 2026-12-08 at 08:35 local time against the current `master` checkout.
The test page used temporary test entries; both plan and tracker local-storage
values were restored after the run. `python 01_data/import_foods.py --check`
validated 231 records and confirmed the embedded CSV is an exact match.

| Case | Latest result | Notes |
| --- | --- | --- |
| 1. Section navigation | Pass | No-fragment startup showed Welcome; navigation, browser Back, and Forward showed the expected screens. |
| 3. Recipe creation and favorites | Pass | Created a valid custom recipe and found it in the saved-recipe filter. Earlier checks cover invalid entries and favorite toggling. |
| 27. Food database integrity | Pass | The importer check confirmed all 231 records and exact CSV-to-app synchronization. |
| 28. Food search and categories | Pass | Search returned `Nectarine (raw)`; Fruit filtering retained the match and its nutrient values. |
| 29. Food portion calculation | Pass | 150 g of ID 1 displayed 247.5 Calories, 46.5 g protein, 0 g carbohydrates, and 5.4 g fat. |
| 30. Daily food logging | Pass | Logged across all four meal groups, verified a 250 ml coffee entry, date isolation, and total recalculation after removal. |
| 31. Daily goals | Pass | Positive goals saved and appeared as progress (`2,000 Calories`, `100 g` protein); a zero goal was rejected. |
| 32. Custom foods and favorites | Pass | Created, favorited, and edited a custom food; its prior log retained the original nutrient snapshot. |
| 33. Food-log history and privacy | Pass | Plan and tracker use distinct storage keys; no external HTTP(S) requests occurred. |
| 34. Food import validation | Pass | Canonical `--check` passed now; malformed-input rejection cases passed in the 2026-12-06 importer run. |
| 35. Weekly-plan calories | Pass | `Apple (with skin)` showed 26 Calories per serving with user-provided provenance; grocery unchecking and changing planned servings did not alter it. |
| 36. Screenshot catalog additions | Pass | The 2026-12-06 run verified all 31 additions, unchanged original rows, and correct normalization; no data files changed since that check. |

Cases 2, 4-26 retain the results in the first table above. In particular,
retailer totals cannot be fully exercised without market-specific price
snapshots; national benchmarks have no UI/data implementation; package-based
purchase math, budget-fit calculation, and schema migration are missing.
Contrast/WCAG 2.2 AA and non-Chromium browser coverage remain unverified.

## Current-scope revalidation

Retested on 2026-12-08 after removing the budget and retailer price-comparison
features. The temporary legacy-state test data was restored after the run.

| Check | Result | Notes |
| --- | --- | --- |
| Navigation and screen separation | Pass | Welcome is the no-fragment default. Recipe, weekly-plan, grocery-list, and Nutrition destinations work; browser Back/Forward returned to the expected sections. |
| Removed UI | Pass | The budget form, comparison controls, Smith's price catalog, store-result panel, and old navigation links are absent. |
| Nutrition preservation | Pass | `#nutrition` opens a dedicated Nutrition screen with the food tracker still present. |
| Legacy saved plan | Pass | A valid version-1 plan containing old budget/comparison fields loaded without a persistence warning. After a meal save, the plan and meal remained while obsolete fields were omitted. The original browser storage values were restored. |
| Responsive layout | Pass | Welcome, Recipes, Weekly Meal Plan, Grocery List, and Nutrition had no horizontal overflow at 320 px, 768 px, and 1280 px. |
| Food catalog synchronization | Pass | `01_data/import_foods.py --check` validated 231 records and confirmed the embedded app data exactly matches the CSV. |
| Diff whitespace check | Pass | `git diff --check` reported no whitespace errors. |

No page errors occurred during the Chromium checks. The full 27-case suite,
WCAG 2.2 AA contrast, and the other supported browsers were not rerun. Saved
data from a version older than the current version-1 schema still has no
general migration path; that remains a separate limitation.

## Latest results against the current 27-case specification

Retested on 2026-12-08 at 09:04 local time. Checks used the local Chromium
`file:` page, isolated temporary browser-storage fixtures, and the food-data
importer. Plan and food-tracker storage values were restored after browser
tests. Case 16 was subsequently revalidated at 09:18 after the numeric-safety
fix. This table is the authoritative current-scope case mapping; older
sections retain their historical case numbering and feature scope.

| Case | Result | Notes |
| --- | --- | --- |
| 1. Section navigation | Pass | Welcome default, section links, direct fragments, and Back/Forward returned to the expected screens. |
| 2. Shared recipe catalog | Partial | Built-in recipes were available and saved user data remained profile-local; a separate browser profile was not available for isolation testing. |
| 3. Recipe creation and favorites | Pass | A valid custom recipe survived reload and favorite toggling. Whitespace-only names, zero ingredient quantities, and zero base servings were rejected with alerts and not saved. |
| 4. Ingredient matching | Pass | Case/spacing-normalized flour names combined; green onion and scallion remained separate. |
| 5. Volume conversion | Pass | 3 tsp plus 1 tbsp displayed as 2 tbsp. |
| 6. Weight conversion | Pass | 8 oz plus 1 lb displayed as 1.5 lb. |
| 7. Incompatible units | Pass | Rice volume and weight, beans measured as cans versus packages, and different can sizes remained separate. |
| 8. Serving and grocery updates | Pass | Default servings, scaling, matching ingredients, checklist changes, custom item add/remove, navigation, and persistence were covered by the current and preceding Chromium checks. |
| 9. Nutrition availability | Partial | The exact user-provided Apple catalog calculation and unavailable handling for unmatched ingredients passed. A complete USDA-backed recipe-data path was not available for verification. |
| 10. Persistence and privacy | Partial | Same-profile reload persistence, separate plan/tracker keys, blocked-storage warning, and no third-party requests were verified. Separate-profile isolation was not. |
| 11. Storage errors | Pass | Corrupt JSON and an unsupported schema produced warnings without overwriting the original values; the corrupt-data session remained usable. |
| 12. Weekly meal plan | Pass | Two meals grouped on Tuesday, survived reload, and removing one preserved the other meal's assignment. |
| 13. Nutrition tracking | Partial | Food logging and date isolation passed; an empty meal plan showed a prompt rather than a zero-valued total. Full per-meal macro completeness and all missing-conversion branches were not rerun. |
| 14. Planning privacy | Pass | Weekday assignments persisted locally; the browser checks recorded no third-party requests. |
| 15. Accessibility and supported browsers | Partial | Keyboard focus was visible, inspected controls had accessible names, and responsive widths from 320 px through 1280 px had no horizontal overflow. WCAG 2.2 AA contrast and other browsers remain unverified. |
| 16. Input bounds and numeric safety | Pass | Whitespace-only names, zero quantities, and zero servings are rejected. Extreme unit conversions, default-serving scale, within-recipe and cross-recipe sums, serving changes, and custom grocery items now reject overflow without persisting invalid changes. Large finite values use compact notation and do not overflow responsive layouts. |
| 17. Saved-data migration | Partial | A valid version-1 plan with legacy fields loaded and retained its valid planning data; removed fields disappeared on save. An unsupported version-0 fixture was preserved with a warning, but there is no general older-schema migration. |
| 18. Food database integrity | Pass | The importer validated 231 records and the exact embedded copy. The original 200 CSV records match the parent of the catalog-expansion commit field-for-field. |
| 19. Food search and categories | Pass | Search and category filtering returned expected catalog results with reference servings and nutrient values. |
| 20. Food portion calculation | Pass | ID 1 at 150 g displayed 247.5 Calories, 46.5 g protein, 0 g carbohydrates, and 5.4 g fat; the 250 ml coffee calculation was also checked. |
| 21. Daily food logging | Pass | Entries across all four meal groups, date isolation, and total updates after removal passed. |
| 22. Daily goals | Partial | Positive goals persisted and a zero goal was rejected. Negative, malformed, and non-finite goal boundaries were not all rerun. |
| 23. Custom foods and favorites | Pass | Custom-food creation, editing, favorites, persistence, and unchanged historical log snapshots passed. |
| 24. Food-log history and privacy | Pass | Date-isolated history persisted; food tracking used a separate local-storage key from the meal plan, with no third-party requests observed. |
| 25. Food import validation | Pass | The importer check passed, and nine invalid-input fixtures were rejected for schema, duplicate, ID, nutrient, serving-basis, and row-count errors. |
| 26. Weekly-plan calories | Pass | `Apple (with skin)` showed 26 Calories per serving with user-provided provenance; grocery checkbox and serving changes did not affect it. Unmatched or unsupported ingredients made the result unavailable. |
| 27. Screenshot catalog additions | Pass | The 31 complete additions were present; all original 200 rows were unchanged, and the embedded copy matched the 231-row CSV. |

`python3 01_data/import_foods.py --check` passed, and `git diff --check`
reported no whitespace errors. The current case results are 20 pass, 7
partial, and no known failures. Separate-profile testing, full WCAG/browser
coverage, older-schema migration, and remaining numeric-boundary cases remain
outstanding.

### Numeric-safety fix revalidation

Retested on 2026-12-08 at 09:18 local time in Chromium. The app now checks
converted ingredient quantities and serving-scaled amounts before saving a
recipe or adding/changing a planned meal. It also checks sums before combining
grocery items, rejects unsafe custom grocery quantities, and refuses unsafe
saved plan data without overwriting it. The confirmed `1e308` overflow,
same-recipe and cross-recipe aggregation overflow, and an overflowing serving
change were rejected with visible errors. The previous servings remained
selected, and invalid recipes/items were not persisted. A finite `1e307`
quantity displayed in compact scientific notation without horizontal overflow
at 320 px, 768 px, or 1280 px. Normal volume, weight, and incompatible-unit
conversion checks continued to pass.
