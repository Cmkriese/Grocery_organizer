# Grocery Organizer

## Purpose

Let users enter the meals they want to eat during the week, then generate a
combined list of the ingredients and other items they need to buy.

## Users

People who already have recipes in mind and need to buy groceries while
staying within a budget.

## Screens

The user moves through these screens:

- **Welcome:** Introduce the grocery-planning process and provide a clear
  button to begin, highlighting meal planning, store price comparison, and
  nutrition tracking. Do not repeat the top-ribbon tagline below the welcome
  heading.
- **Set Your Budget:** Let the user enter a grocery budget and save a spending
  preference. Report budget fit when complete cost data is available; do not
  claim to optimize or change the grocery list.
- **Choose Recipes and Meals:** Show built-in recipe cards with a food image
  and name, including pizza, tacos, spaghetti, chicken, rice, breakfast
  burritos, and lunch sandwiches. Selecting a recipe adds its ingredient list
  to the plan. Let users save recipes and mark personal favorites for later;
  favorites are user-selected, not generic defaults. Let users set servings
  for each meal, defaulting to two servings. Adjusting servings updates recipe
  and grocery-list quantities.
- **Weekly Meal Plan:** Organize selected recipes into a plan for the week.
  Show calories per serving beside each scheduled recipe when its complete
  ingredient list has exact matches and compatible quantity conversions in the
  bundled food catalog. Calculate from every recipe ingredient, regardless of
  grocery-list checkboxes, and label the values as user-provided catalog data,
  not USDA-verified. If data is incomplete, show calories as unavailable and
  identify the ingredients; do not show partial totals.
- **Grocery List:** Show the combined ingredients as an editable checklist so
  users can choose which items they need. The list updates when recipe serving
  sizes change.
- **Store Comparison and Nutrition:** Compare the selected grocery list using
  current retailer prices when exact market data is available. Show a separate
  U.S.-wide grocery benchmark when nationally representative data is available;
  never present that benchmark as a retailer's price. Show calories and macro
  information for selected meals when exact ingredient data is available, and
  provide a separate searchable food database and daily macro tracker. This is
  for comparison and tracking only; the app does not place grocery orders.

Provide clear navigation between screens and preserve the user's work when
they move between them. Source and data-handling decisions are defined in the
Data section.

## Platform and Structure

This is a web-based grocery shopping application hosted on GitHub Pages. The
application is implemented in a single `index.html` file.
Support the current and previous major stable releases of Chrome, Edge,
Firefox, and Safari.

The main sections are:

- **Recipes:** Browse or enter recipes, save recipes, and mark personal
  favorites. Users can access their saved recipes and favorites when choosing
  meals; favorites are selected by each user, not generic defaults.
- **Grocery List:** Show recipe ingredients as an editable checklist. Users
  decide which suggested items they need, leaving out items they already have
  or do not want. Users can set how many servings they want for each recipe;
  the recipe quantities and grocery list update to match.
- **Budget:** Enter a grocery budget and save a spending preference. The app
  reports fit only when a complete retailer total or national benchmark is
  available; it does not change grocery choices or optimize spending.
- **Weekly Meal Plan (optional):** Organize selected recipes into a plan for
  the week.
- **Store Comparison (optional):** Instead of purchasing groceries in the app,
  compare the generated grocery list across Smith's, Walmart, Costco, Sam's
  Club, Kroger, and Trader Joe's. Retailer-specific totals and the separate
  U.S.-wide benchmark follow the Price Data rules below.
- **Nutrition (optional):** Track calories and macros for selected recipes and
  planned meals when exact ingredient data is available. Also search the
  separate food reference database and log consumed portions by date and meal,
  with optional daily goals and historical review.

Users choose recipes, set a Budget and serving amounts, then review the updated
Grocery List. They can independently use the optional Weekly Meal Plan, Store
Comparison, and Nutrition features, or skip any of them without interrupting
the recipe and grocery-list flow. Users can navigate between sections at any
time; their recipes, optional plan, budget, serving amounts, and grocery list
edits remain saved when they leave a section and return, so they can resume
where they left off.

The Phase 1 foundation presents one section at a time in the single-page app.
The navigation includes Welcome, Budget, Recipes, Weekly Meal Plan, Grocery
List, and Store Comparison and Nutrition. Navigation links update the URL
fragment so users can open a section directly and use browser back and forward.

## Requirements

Each feature must define its inputs, behavior, outputs, and error handling before
implementation.

### Recipes and Favorites

- Provide the built-in recipe options listed in Screens with names, ingredient
  lists, and locally bundled images or illustrations. The starter ingredient
  sets below are simple, editable
  examples for two servings, not fixed or medically tailored recipes:
  - **Pizza:** 1 each 12-inch pizza dough; 1/2 cup pizza sauce; 1 cup
    mozzarella cheese; 12 pepperoni slices.
  - **Tacos:** 1/2 pound ground beef; 4 tortillas; 1/2 cup cheddar cheese;
    1 cup lettuce; 1/4 cup salsa.
  - **Spaghetti:** 8 ounces spaghetti; 1 cup marinara sauce; 1/2 pound ground
    beef; 1/4 cup parmesan cheese.
  - **Chicken:** 1 pound chicken breast; 1 cup rice; 2 cups broccoli;
    1 tablespoon olive oil.
  - **Rice:** 1 cup rice; 1 tablespoon butter; 1/4 teaspoon salt.
  - **Breakfast burritos:** 2 tortillas; 4 eggs; 1/2 cup cheddar cheese;
    1 potato; 1/4 cup salsa.
  - **Lunch sandwiches:** 4 bread slices; 4 ounces deli turkey; 2 cheddar
    cheese slices; 2 lettuce leaves; 1 tablespoon mayonnaise.
- Let users create and save recipes for future plans. Require a recipe name,
  positive whole-number base servings, and at least one ingredient with a name,
  finite positive quantity, and unit. Recipe names are limited to 80
  characters; ingredient names to 100; units to 60; and package descriptions
  to 60. Package-size description is optional and is used when deciding
  whether ingredients match. Reject whitespace-only names and values that
  cannot be safely used in quantity calculations.
- Let users edit built-in or saved recipe definitions. Changes to built-in
  recipes are personal overrides stored only in the current browser profile;
  they do not change the shared starter catalog for other visitors.
- Let users mark any built-in or saved recipe as a personal favorite and
  filter the recipe catalog to favorites. Favorites are not preassigned and
  are stored only in the current browser profile.

### Serving Sizes and Weekly Meal Plan

- Each selected meal starts at two servings and lets the user adjust the
  serving size using a positive safe whole number.
- Scale ingredient quantities by selected servings divided by the recipe's
  base servings. Update the grocery list when servings change. Nutrition totals
  are part of Phase 3.
- Let users optionally assign each selected meal to one weekday, Monday through
  Sunday. Multiple meals may be assigned to the same day. New meals start
  unscheduled; users can change or clear a day assignment at any time.
- Show assigned meals grouped by weekday. Meal assignments are planning
  metadata only and do not change the grocery list. Removing a meal also
  removes its day assignment. Users can skip weekly scheduling and continue
  with recipe selection and the grocery list.

### Grocery List

- Generate the list from selected recipes and their serving sizes, combining
  matching ingredients according to the matching and unit-conversion rules in
  the Data section.
- Initially mark generated ingredients as needed. Let users uncheck items they
  already have, add non-recipe items, and remove items from the list. Preserve
  these choices when recipe servings change.
- A manually added item requires a nonempty name, positive quantity, and unit;
  quantity must be finite and at least 0.001. Item names are limited to 100
  characters, units to 30, and package descriptions to 60. Package-size
  description is optional. Reject incomplete, whitespace-only, or unsafe
  entries with a visible error; do not persist rejected values.
- Show quantities with labeled US customary units. Ingredient matching and
  unit conversion follow the rules in the Data section.
- Recompute generated grocery quantities when selected meals or servings
  change. Preserve check states for items that still match; remove generated
  items no longer needed, but never remove manually added items unless the user
  removes them.

### Budget and Store Comparison

- Offer saved spending preferences to minimize spending or spend up to the
  budget. They do not change item selection or optimize spending.
- Store a nonnegative budget in US dollars and the selected spending strategy.
  The amount may be left blank; when provided, accept zero or a positive
  finite amount with no more than two decimal places, represented safely in
  integer cents.
  The strategy is a saved preference only: it does not change item selection
  or claim to optimize spending. When a complete retailer total is available,
  report whether it is over or within budget. When only a complete national
  benchmark is available, label the comparison approximate and national, not
  retailer-specific. Do not report budget fit from an incomplete total.
- Compare the selected grocery list across Smith's, Walmart, Costco, Sam's
  Club, Kroger, and Trader Joe's. Update results when selected items change.
  Keep current retailer comparisons separate from the U.S.-wide benchmark;
  never copy a national benchmark into a retailer card or count it as a
  retailer match.
- Show a local Smith's price catalog organized into Dairy, Meat, Produce,
  Grains, Pantry, and Beverages. For each listed price, show product name,
  brand (or "Not specified"), quantity/package, retailer, USD price, and last
  updated date. Do not add entries without a listed price.
- The grocery-list "needed" checkboxes determine which items are compared.
  Show each store's current matched-item count and retailer total. A retailer
  total is available only when every needed item has a current, eligible price
  record for that store, market, generic product type, purchase basis, and
  compatible package size. Otherwise show the missing or stale items and do
  not imply a complete total.
- If no grocery items are marked as needed, show an empty-selection message
  instead of a price total or budget-fit result.
- When available, show one separate U.S.-wide benchmark for the needed items.
  Identify it as an approximate national estimate, show its source and data
  period, and never describe it as a Smith's or other retailer quote. If any
  needed item lacks a national benchmark, identify it and do not show a
  complete basket total.
- Retailer totals and the national benchmark are pre-tax estimates. Exclude
  delivery, service, and other fees, and say so beside displayed totals.
- Price sources, price freshness, product/package matching, and behavior when a
  store price is unavailable are defined in the Data section.

### Nutrition Tracking

- Track energy (Calories), protein (g), total carbohydrate (g), and total fat
  (g). Show per-serving and selected-meal totals for each selected recipe.
- A selected meal's total uses its selected serving count. Assigning a meal to
  a weekday organizes it but does not duplicate or aggregate its recipe
  nutrition. Daily consumed-food totals are handled separately by the food log
  below.
- Calculate each value from locally bundled USDA FoodData Central ingredient
  records or explicitly labeled user-provided records, and explicit compatible
  quantity-to-gram conversions. Identify the source type for every value;
  user-provided data must never be labeled as USDA-verified. Update totals when
  servings change. If any ingredient lacks a complete source record or a
  compatible conversion, mark the entire meal's nutrition unavailable and
  identify the missing ingredient; do not show partial totals or treat missing
  nutrients as zero. Round Calories to the nearest whole number and nutrient
  grams to at most two decimal places.
- If no meals are selected, show an empty state rather than a zero-valued
  nutrition total.
- The nutrition source and missing-data behavior are defined in the Data
  section.
- Provide a separate food reference database and daily food log. Store the
  original 200 foods and additional complete user-provided records in
  `01_data/foods.csv` with the columns `id`, `name`, `category`,
  `serving_size`, `serving_unit`, `calories`, `protein`, `carbs`, and `fat`.
  Preserve the original foods' names, categories, food-form distinctions,
  and numeric values. Additional records may be normalized to the catalog
  basis from a complete, explicitly weighted source serving. Use 100 g for
  foods and 100 ml for beverages.
- Make the bundled database available offline in the single-page app. A
  reusable local import/sync script validates the CSV and embeds its contents
  in `index.html`; the app makes no runtime request for nutrition data. Keep
  the CSV and embedded copy in sync.
- Search foods by name as the user types, filter by category, and show each
  match's category, reference serving, Calories, protein, carbohydrates, and
  fat. Let users choose a food and enter a positive amount in its reference
  unit. Calculate each nutrient as `food value * amount / serving_size`;
  preserve full numeric precision internally and round only for display.
- Let users create, edit, and save custom foods with a name, category,
  positive reference serving size, serving unit (g or ml), and finite
  nonnegative nutrient values. Let users favorite or unfavorite reference and
  custom foods. Keep custom foods and favorites local to the browser profile.
- Let users add selected foods to breakfast, lunch, dinner, or snacks for a
  chosen calendar date. Show date-specific entries grouped by meal and daily
  totals for Calories, protein, carbohydrates, and fat. Support changing the
  viewed date so earlier logs can be reviewed.
- Let users set optional positive daily goals for Calories, protein,
  carbohydrates, and fat. Show progress against each configured goal; do not
  display a zero-goal percentage.
- Store food logs, custom foods, favorites, and goals in a dedicated
  browser-local storage key separate from the bundled reference CSV. Keep a
  food-name and nutrient snapshot in each log entry so editing a custom food
  does not alter historical logs. Do not send this data to a service.
- Treat user-provided nutrition data as reference data, not as USDA-verified
  values or medical guidance. Keep the original 200-food values unchanged;
  document the source, serving basis, any conversion to the catalog basis, and
  update date for each additional batch in the data-folder documentation.

### Saved Progress and Errors

- Keep recipe choices, favorites, serving sizes, budget, weekly plan, and
  grocery-list edits when users navigate between sections.
- Save user-created recipes and favorites for future plans. Whether other
  data persists across devices is out of scope; save planning data in the
  current browser profile as defined in the Data section.
- Clearly identify incomplete recipe information and unavailable price or
  nutrition data; do not treat unavailable values as zero.
- If saved data is unreadable or browser storage fails, explain the problem and
  that changes will not persist. Keep the current session usable without
  overwriting unreadable saved data.
- Version saved browser data and migrate it without losing valid user recipes,
  favorites, plans, budgets, or grocery-list edits. If migration fails, preserve
  the original saved value and explain the problem.

## Build Phases

1. **Foundation (complete):** Define the data-source, ingredient-matching,
   unit-conversion, persistence, privacy, and missing-data decisions. Add
   expected validation results before implementing corresponding behavior,
   and establish the single-page layout and navigation.
2. **Build the core planning flow (complete):** Implement recipe browsing and
   saving, personal favorites, serving adjustments, the budget, and the
   combined editable grocery list. Preserve the user's work when navigating
   between sections.
3. **Add optional planning and tracking (UI complete):** Implement the optional
   weekday meal plan, store comparison, and nutrition tracking. Keep each
   feature skippable and update its displayed quantities or totals when
   relevant selections change. Price-source coverage and complete nutrition
   records remain separate data-completion work; missing data must be shown as
   unavailable rather than fabricated.
4. **Validate and release:** Run the agreed validation cases, including
   exact retailer totals, national benchmark isolation, package purchase math,
   incomplete recipe data, and unavailable price or nutrition information.
   Check accessibility, navigation, and presentation across supported screen
   sizes and browsers, then publish the completed single-page app to GitHub
   Pages.

## Look and Feel

Use the exact top-ribbon tagline: "Choose recipes, set your budget, and build
a grocery list you can adjust to fit what you already have." Give the ribbon a
garden-green, food-market feel with white-outline food icons on the right,
integrated into the ribbon without separate colorful food badges or a phase
label. Keep the text readable and the decorative icons visible at narrow
widths. Use a friendly, food-focused style with a clean layout, readable text,
and consistent navigation between sections. Show recipes as locally bundled
image-or-illustration-and-name cards,
with selection and personal-favorite states easy to recognize. Make the grocery
list a scannable checklist with clear checked and unchecked states, quantities,
and costs. Present the budget and any store-comparison or nutrition details
clearly, and label displayed amounts with US customary units or US dollars as
appropriate. Keep optional features visibly separate and mark them as
optional, so users can focus on the core recipe and grocery-list flow. Meet
WCAG 2.2 AA for keyboard operation, accessible names, focus visibility,
announced status and error messages, and color contrast. Support current stable
Chrome, Edge, Firefox, and Safari; test responsive layouts from 320 px through
1280 px and at wider desktop widths.

## Data

### Shared and Saved Data

- Bundle the built-in recipe options in the app so every visitor sees the same
  starter catalog.
- Store personal edits to built-in recipe definitions alongside user-created
  recipes in the current browser profile. Other visitors continue to see the
  original bundled definitions.
- Keep personal favorite selections separate for each browser profile. A
  visitor's saved recipes and favorites are not published to other visitors.
- Save user-created recipes, favorites, and planning progress in browser
  `localStorage` on that device and browser profile. These personal recipes and
  plans are not shared with other visitors; accounts and cloud synchronization
  are out of scope.
- Keep user recipes and plans in the browser. Do not send them to retailer,
  nutrition, analytics, or other third-party services. If local storage is
  unavailable, explain that changes will not persist after the page is closed.
- Keep recipe images and illustrations local or inline. Do not load remote
  images, fonts, analytics, or other third-party resources.

### Price Data

- Keep retailer snapshots and U.S.-wide estimates as separate data types and
  display modes. Never use a national estimate to fill a missing retailer
  price, count it as a retailer match, or label it with a retailer's name.
- Put Smith's first in the retailer catalog, followed by Walmart, Costco,
  Sam's Club, Kroger, and Trader Joe's. A retailer snapshot is a dated
  observation, not a live quote. Store its retailer, market/store identifier,
  canonical generic item, observed product and brand, package size, purchase
  basis, package yield or sale unit, price in US dollars, source URL or source
  evidence, date checked, and any sale, loyalty, membership, or coupon
  conditions. Mark whether it came from a retailer listing, user-submitted
  evidence, or another approved source; do not claim independent verification
  when it was not performed.
- A retailer market must identify the store or service area used to observe
  the price. Do not treat an unspecified market or one local market as
  U.S.-wide. The user selects only from markets represented by eligible
  snapshots. Do not enable a retailer total until that retailer has an
  approved source and market data.
- Keep all price data bundled locally in the single-page app. Do not make live
  retailer requests, transmit a grocery list, or embed API credentials. Future
  live integration requires an approved secure service and a separate privacy
  decision. Walmart's developer documentation describes localized pricing
  and token-based API access
  ([Walmart pricing documentation](https://www.walmart.io/docs/opd/product-snapshot-category/catalog-pricing-and-availability-realtime)).
- Store retailer prices on a sellable basis: either the price of one whole
  package with its usable package yield, or a price per explicitly supported
  loose unit such as a pound. Compare only the same canonical generic item
  type and a compatible purchase basis. Do not infer substitutions or
  conversions from names alone.
- Estimate shopping cost, not the consumed fraction's theoretical cost. For a
  packaged item, calculate packages required as the ceiling of needed amount
  divided by the recorded usable yield; charge for every whole package and do
  not credit leftovers. For an item sold by weight or another loose unit,
  multiply the required amount by the price per that unit. Use ingredient-
  specific conversions only when source-backed. If purchase basis or required
  conversion is unknown, mark that item unavailable and do not claim a complete
  total. Taxes and fees are excluded and must be disclosed.
- A retailer price is current only when its valid check date is today or no
  more than seven calendar days before today. Show the check date, mark older
  prices stale, and exclude them from current retailer totals. Do not use future
  or invalid dates. Sale prices may be used only when their eligibility
  conditions are known and satisfied; an unverified coupon or membership
  condition excludes that price from totals.
- A U.S.-wide benchmark is a generic, non-retailer-specific estimate. It must
  cite a named source and URL, the source's data period and U.S. coverage,
  generic item and package/unit basis, any conversion assumptions, and the
  date the local record was updated. Do not derive a national value from one
  retailer, one store, or one market. Prefer a source-published average or
  range; if no source-backed value exists for an item, show it as unavailable
  rather than inventing a value. Show the benchmark's source period and label
  every amount as approximate, not a current quote.
- Calculate a complete benchmark only when every needed item has a
  source-backed value and compatible purchase basis. If coverage is partial,
  identify missing items and label any subtotal as partial; never show it as
  the full basket total. When a source provides a price range, preserve the
  range through the basket calculation; otherwise display the source's
  estimate without implying greater precision.
- The first 19-item Smith's batch is user-provided and dated 2026-12-03. Its
  market was not supplied, so show it as reference-only and exclude it from
  retailer totals. Keep unsupplied brands as "Not specified". The generic
  $3.99 Soda entry remains conditional on product/package and coupon
  eligibility verification and is excluded from all totals until resolved.
- When a selected generic grocery item has clearly related variants in this
  reference-only catalog, show those prices as reference-only candidates.
  State that they are not current exact matches and do not affect retailer
  matched counts or totals.
- Organize the catalog in this order: Dairy, Meat, Produce, Grains, Pantry,
  Beverages. Pantry may be empty; show an empty-state message instead of
  inventing products.
- Price sources for retailers other than Smith's are not yet selected. Do not
  invent prices for them; show unavailable until a source and matching market
  data are approved.

### Nutrition Data

- Use USDA FoodData Central as the reference source for individual food
  ingredients. User-provided nutrient data may also be bundled when it has a
  documented source and serving basis; label it as user-provided, not
  independently verified or USDA data. Store the source type, source
  description or evidence, and update date with each local nutrient value.
  ([USDA FoodData Central API guide](https://fdc.nal.usda.gov/api-guide/)).
- Bundle exact ingredient matches with Calories per 100 g, protein per 100 g,
  total carbohydrate per 100 g, total fat per 100 g, and the ingredient's
  known compatible gram conversions for units used by recipes. Identify
  relevant food form, such as raw or cooked, and match only the same form.
  Each USDA record contains an exact ingredient name, FoodData Central ID,
  source description, source URL, nutrient values, and ingredient-specific
  grams per unit for non-weight units. User-provided records must include
  complete values and an explicit per-100-g or convertible serving basis.
- Do not make live nutrition requests or transmit user recipes. Only calculate
  nutrition when every included ingredient has a matched source record and a
  known compatible quantity conversion. Otherwise, label the result
  unavailable; do not treat missing values as zero. Nutrition information is
  for general tracking, not medical advice.
- No market-matched Smith's retailer snapshots, U.S.-wide benchmark records,
  or complete recipe-ingredient nutrition records are currently bundled. The
  weekly-plan calorie line may use exact matches from the user-provided food
  catalog, but catalog entries do not by themselves establish recipe ingredient
  forms or household-unit conversions. Only calculate when every recipe
  ingredient has an exact normalized catalog-name match and compatible
  conversion. Convert recipe weights to grams for foods; for beverages, accept
  milliliters only. Volume and count measures require an explicit
  ingredient-specific conversion and are otherwise unavailable. Do not infer
  food forms, synonyms, or household measures. If any ingredient is missing a
  match or conversion, show the weekly-plan calories as unavailable and identify
  the ingredient.
  The separate macro nutrition view continues to require complete ingredient
  records as defined above.

### Ingredient Matching and Units

- Match ingredient names after trimming leading/trailing whitespace, converting
  to lowercase, and collapsing repeated spaces. Do not infer synonyms,
  substitutions, or singular/plural matches; keep uncertain ingredients
  separate.
- Convert only known units within the same measurement dimension. For US
  customary volume, use 3 teaspoons = 1 tablespoon, 16 tablespoons = 1 cup,
  8 fluid ounces = 1 cup, 2 cups = 1 pint, 2 pints = 1 quart, and 4 quarts =
  1 gallon. For weight, use 16 ounces = 1 pound. Normalize common singular,
  plural, and abbreviated forms of these units.
- Never convert volume to weight, weight to volume, or one count/package unit
  to another. Combine count or package quantities only when the normalized
  unit and package-size description match.
- Package-yield conversions for cost calculations must be recorded for the
  specific ingredient and product form; do not infer them from generic volume
  or weight conversions.
- Display quantities with labeled US customary units. If a name, unit, or
  package size cannot be safely matched, keep it separate in the grocery list.

## Validation

1. **Section navigation:** Opening the app without a URL fragment shows Welcome.
   Selecting a navigation link shows only its matching section and updates the
   fragment. Direct links and browser back/forward return to the expected
   section.
2. **Shared recipe catalog:** Two separate browser profiles see the same
   built-in recipe options. A user-created recipe or favorite in one profile
   does not appear in the other.
3. **Recipe creation and favorites:** Saving a valid named recipe with a base
   serving count and ingredient rows makes it available in the catalog and
   after reload. Missing names, nonpositive quantities, or no ingredient rows
   are rejected with a clear message. Editing a built-in recipe changes only
   the current browser profile. Favorite state is personal, changes when
   toggled, and filters the catalog.
4. **Ingredient matching:** `All-purpose flour` and ` all-purpose  FLOUR `
   match. `green onion` and `scallion` remain separate. Matching quantities
   combine only when their normalized names, compatible units, and any package
   size descriptions match.
5. **Volume conversion:** 3 teaspoons plus 1 tablespoon displays as 2
   tablespoons. 8 fluid ounces plus 1 cup displays as 2 cups.
6. **Weight conversion:** 8 ounces plus 1 pound displays as 1 pound 8 ounces
   (or the equivalent normalized weight).
7. **Incompatible units:** 1 cup and 8 ounces by weight remain separate; 1
   can and 1 package remain separate; different can sizes remain separate.
8. **Serving and grocery updates:** Adding a built-in recipe creates a meal at
   two servings. Changing it to four servings doubles its ingredient
   quantities. Matching ingredients from selected recipes combine; changing a
   checkbox updates the included items, and adding or removing a grocery item
   remains reflected after navigation and reload.
9. **Budget entry:** A nonnegative budget and either spending preference
   persist after reload. Invalid negative or malformed input is rejected.
   Saving either preference does not alter grocery selections. Report budget
   fit only for a complete retailer total or a complete national benchmark,
   and clearly distinguish the approximate benchmark result.
10. **Price availability:** A matching retailer snapshot checked within seven
   days displays its USD price, market, source, and check date. An older
   snapshot is labeled stale and excluded from current totals. Invalid/future
   dates and missing or mismatched snapshots display unavailable, never `$0`.
11. **Nutrition availability:** A recipe with complete matched ingredient
   records displays a calculated value with its USDA or user-provided source
   label. If any ingredient lacks a complete source match or compatible
   quantity conversion, the result is labeled unavailable, never zero.
12. **Persistence and privacy:** Saved recipes, favorites, and planning progress
    remain after reloading in the same browser profile and are absent from a
    separate profile. No user recipe or plan is sent in a network request; no
    remote images, fonts, or analytics are requested. If local storage is
    blocked, the app clearly warns that changes are temporary.
13. **Storage errors:** If stored JSON is unreadable or migration fails, show a
    clear warning, keep the app usable for the current session, and do not
    overwrite the original saved value.
14. **Weekly meal plan:** A new meal is unscheduled. Assigning meals to
    weekdays groups them in the weekly plan, supports multiple meals per day,
    and persists after reload. Clearing or removing a meal removes its
    assignment without changing other meals.
15. **Store comparison:** Only grocery items marked as needed are considered.
    Changing an item's checkbox updates the selected-item count. With no
    matching current price snapshot, the retailer total is unavailable and no
    price is shown as `$0`. With complete current fixtures, verify the expected
    pre-tax package-purchase total and that national estimates do not affect
    retailer match counts. With no items marked as needed, show an empty state
    and no total or budget-fit claim.
16. **Nutrition tracking:** Show Calories, protein, total carbohydrate, and
    total fat per serving and for each selected meal only when every ingredient
    has a matched USDA or labeled user-provided record and compatible
    conversion. If any ingredient is missing a record or conversion, show the
    meal as unavailable and identify the ingredient; do not show partial or
    zero-filled nutrition values. Scheduling the meal does not duplicate its
    nutrition. With no selected meals, show no zero-valued nutrition total.
17. **Phase 3 persistence and privacy:** Weekday assignments remain after
    reload in the same browser profile. Weekly planning, price comparison, and
    nutrition tracking make no third-party requests and send no user data.
18. **Categorized price catalog:** Show the Smith's price records in the six
    specified categories, with product, brand, quantity/package, retailer,
    price, and last-updated date. Show all 19 entries with listed prices.
    Pantry remains empty; records with no price are omitted. Market-unspecified
    records and the conditional generic soda deal remain visible as reference
    entries but are excluded from store totals.
19. **Reference-only comparison hints:** For generic Ground beef and Lettuce,
    show the corresponding listed Smith's variants, prices, quantities, and
    update dates beside their unavailable comparison entries. Label them as
    reference-only, not exact current matches; do not increase matched-item
    counts or totals. Do not show unrelated catalog prices for other items.
20. **National benchmark isolation:** Show source-backed U.S.-wide averages or
    ranges in a separate benchmark panel with source and data period. Do not
    label them with a retailer or add them to retailer matched counts. Missing
    benchmark items are identified, and an incomplete basket is never
    presented as a complete total.
21. **Package-purchase calculation:** Using synthetic test fixtures, a
    packaged item priced at $4.00 for 8 ounces and needed in a quantity of
    10 ounces requires two packages and costs $8.00 before tax. A loose item
    priced at $2.00 per pound and needed in a quantity of 1.5 pounds costs
    $3.00. Missing package-yield conversions make that item unavailable.
22. **Price provenance and conditions:** Display source, market, check date,
    and price conditions for retailer snapshots. A price requiring an
    ineligible or unknown coupon/membership is excluded. National estimates
    display their source period and are not marked stale using the retailer
    seven-day rule.
23. **Budget result semantics:** The spending preference persists but never
    changes the grocery list or claims optimization. A complete retailer total
    is compared as a retailer result; a complete national benchmark is
    compared only as an approximate national result. Incomplete totals produce
    no budget-fit claim.
24. **Accessibility and supported browsers:** All controls work by keyboard,
    focus is visible, accessible names and status/error announcements are
    present, and contrast meets WCAG 2.2 AA. Verify supported browsers and
    responsive widths from 320 px through 1280 px, with no horizontal
    overflow.
25. **Input bounds and numeric safety:** Reject whitespace-only names,
    non-finite or non-positive quantities, invalid serving counts, and values
    that overflow calculations. Enforce documented text-length and budget
    precision limits; rejected input is not persisted.
26. **Saved-data migration:** Load a prior-version saved-data fixture and
    verify that valid recipes, favorites, plans, budgets, and grocery-list edits
    survive migration and reload under the new version. A failed migration
    preserves the original value as specified in case 13.
27. **Food database integrity:** Verify `01_data/foods.csv` has at least 200
    data rows, the specified columns, unique contiguous IDs 1 through N, complete
    finite nonnegative nutrient values, 100 g reference servings for foods,
    and 100 ml for beverages. Confirm the app's embedded offline copy exactly
    matches the CSV and preserves the supplied names, forms, categories, and
    values.
28. **Food search and categories:** Search updates matching foods while
    typing; category filtering narrows results correctly. Each result shows
    the reference serving and all four requested nutrient values.
29. **Food portion calculation:** For a 150 g portion of ID 1, display
    247.5 Calories, 46.5 g protein, 0 g carbohydrates, and 5.4 g fat. For a
    beverage, calculate using milliliters and its 100 ml reference serving.
    Keep calculation precision internally and round only in displayed values.
30. **Daily food logging:** Add foods to breakfast, lunch, dinner, and snacks
    on a selected date; verify each entry and daily totals use
    `amount_consumed / reference_serving_size`. Removing an entry updates its
    meal and daily totals.
31. **Daily goals:** Valid positive goals persist and show progress for each
    nutrient. Blank goals show no configured target; zero, negative, malformed,
    or non-finite goals are rejected without persistence.
32. **Custom foods and favorites:** Create and edit a custom food, favorite
    reference and custom foods, and verify search/category filters and state
    persist after reload. Existing log snapshots remain unchanged after a
    custom food edit.
33. **Food-log history and privacy:** Logs are grouped by meal and remain
    isolated by date after reload. Switching dates retrieves the correct
    history. Food logs, custom foods, favorites, and goals use a separate
    local-storage key from the application plan and make no network requests.
34. **Food import validation:** The reusable local importer rejects missing
    columns, duplicate IDs or normalized food names, noncontiguous or invalid
    IDs, malformed or missing nutrient values, incorrect serving bases, and
    fewer than 200 rows. Its check mode succeeds only when the embedded app
    data matches the CSV.
35. **Weekly-plan calories:** Schedule a custom recipe with two base servings
    and 100 g of the exact catalog food `Apple (with skin)` (52 Calories per
    100 g). Show 26 Calories per serving and identify the user-provided catalog
    as the source, not USDA. Unchecking the recipe's grocery item does not
    change the value; changing planned servings does not change calories per
    serving. Adding an unmatched ingredient or using an unsupported quantity
    conversion makes the entire value unavailable and identifies that
    ingredient, without showing a partial total.
36. **Screenshot catalog additions:** Verify the catalog contains 231 rows:
    the original 200 are unchanged and 31 complete, nonduplicate screenshot
    records are normalized to 100 g and retain user-provided provenance.
    Incomplete screenshot entries and existing duplicate foods are not added;
    the embedded app copy matches the CSV.
