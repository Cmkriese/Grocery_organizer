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
  nutrition tracking.
- **Set Your Budget:** Let the user enter a grocery budget and choose whether
  to minimize spending or spend up to that budget.
- **Choose Recipes and Meals:** Show built-in recipe cards with a food image
  and name, including pizza, tacos, spaghetti, chicken, rice, breakfast
  burritos, and lunch sandwiches. Selecting a recipe adds its ingredient list
  to the plan. Let users save recipes and mark personal favorites for later;
  favorites are user-selected, not generic defaults. Let users set servings
  for each meal, defaulting to two servings. Adjusting servings updates recipe
  and grocery-list quantities.
- **Weekly Meal Plan:** Organize selected recipes into a plan for the week.
- **Grocery List:** Show the combined ingredients as an editable checklist so
  users can choose which items they need. The list updates when recipe serving
  sizes change.
- **Store Comparison and Macro Tracker:** Compare the selected grocery list's
  estimated costs at Smith's, Walmart, Costco, Sam's Club, Kroger, and Trader
  Joe's. Let users adjust which items to compare and update store totals when
  selections change. Show calories and macro information for selected recipes
  and planned meals. This is for comparison and tracking only; the app does not
  place grocery orders.

Provide clear navigation between screens and preserve the user's work when
they move between them. Source and data-handling decisions are defined in the
Data section.

## Platform and Structure

This is a web-based grocery shopping application hosted on GitHub Pages. The
application is implemented in a single `index.html` file.

The main sections are:

- **Recipes:** Browse or enter recipes, save recipes, and mark personal
  favorites. Users can access their saved recipes and favorites when choosing
  meals; favorites are selected by each user, not generic defaults.
- **Grocery List:** Show recipe ingredients as an editable checklist. Users
  decide which suggested items they need, leaving out items they already have
  or do not want. Users can set how many servings they want for each recipe;
  the recipe quantities and grocery list update to match.
- **Budget:** Enter a grocery budget and choose whether the app should
  prioritize spending as little as possible or allow spending up to the chosen
  budget.
- **Weekly Meal Plan (optional):** Organize selected recipes into a plan for
  the week.
- **Store Comparison (optional):** Instead of purchasing groceries in the app,
  compare the generated grocery list's estimated costs across stores such as
  Walmart, Smith's, Kroger, and Trader Joe's.
- **Nutrition (optional):** Track calories and macros for selected recipes and
  planned meals.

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

- Provide the built-in recipe options listed in Screens with names, images, and
  ingredient lists. The starter ingredient sets below are simple, editable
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
  positive quantity, and unit. Package-size description is optional and is
  used when deciding whether ingredients match.
- Let users edit built-in or saved recipe definitions. Changes to built-in
  recipes are personal overrides stored only in the current browser profile;
  they do not change the shared starter catalog for other visitors.
- Let users mark any built-in or saved recipe as a personal favorite and
  filter the recipe catalog to favorites. Favorites are not preassigned and
  are stored only in the current browser profile.

### Serving Sizes and Weekly Meal Plan

- Each selected meal starts at two servings and lets the user adjust the
  serving size.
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
  package-size description is optional. Reject incomplete or invalid entries
  with a visible error.
- Show quantities with labeled US customary units. Ingredient matching and
  unit conversion follow the rules in the Data section.

### Budget and Store Comparison

- Let users enter a grocery budget and choose whether to minimize spending or
  spend up to the budget.
- Store a nonnegative budget in US dollars and the selected spending strategy.
  The amount may be left blank; when provided, accept zero or a positive
  amount with no more than two decimal places.
  Until current, exact market-matched price records are available, clearly
  report that costs and budget fit are unavailable; do not claim to optimize
  or validate spending.
- Compare the selected grocery list across Smith's, Walmart, Costco, Sam's
  Club, Kroger, and Trader Joe's. Update estimated store totals when selected
  items change. The app does not place orders.
- Show a local Smith's price catalog organized into Dairy, Meat, Produce,
  Grains, Pantry, and Beverages. For each listed price, show product name,
  brand (or "Not specified"), quantity/package, retailer, USD price, and last
  updated date. Do not add entries without a listed price.
- The grocery-list "needed" checkboxes determine which items are compared.
  Show each store's current matched-item count and total. A total is available
  only when every needed item has an exact current price record for its store,
  market, product, unit, and package size. Otherwise show unavailable and
  identify missing or stale prices; never estimate a total.
- Price sources, price freshness, product/package matching, and behavior when a
  store price is unavailable are defined in the Data section.

### Nutrition Tracking

- Track energy (Calories), protein (g), total carbohydrate (g), and total fat
  (g). Show per-serving and selected-meal totals for each selected recipe.
- Calculate each value from locally bundled USDA FoodData Central ingredient
  records and explicit compatible quantity-to-gram conversions. Update totals
  when servings change. If any ingredient lacks a complete source record or a
  compatible conversion, mark the entire meal's nutrition unavailable and
  identify the missing ingredient; do not show partial totals or treat missing
  nutrients as zero.
- The nutrition source and missing-data behavior are defined in the Data
  section.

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

## Build Phases

1. **Foundation (complete):** Define the data-source, ingredient-matching,
   unit-conversion, persistence, privacy, and missing-data decisions. Add
   expected validation results before implementing corresponding behavior,
   and establish the single-page layout and navigation.
2. **Build the core planning flow (complete):** Implement recipe browsing and
   saving, personal favorites, serving adjustments, the budget, and the
   combined editable grocery list. Preserve the user's work when navigating
   between sections.
3. **Add optional planning and tracking (complete):** Implement the optional
   weekday meal plan, store comparison, and nutrition tracking. Keep each
   feature skippable and update its displayed quantities or totals when
   relevant selections change. Until market-matched price and complete
   nutrition records are bundled, show explicit unavailable states rather than
   fabricated values.
4. **Validate and release:** Run the agreed validation cases, including
   incomplete recipe data and unavailable price or nutrition information.
   Check navigation and presentation across supported screen sizes and
   browsers, then publish the completed single-page app to GitHub Pages.

## Look and Feel

Use a friendly, food-focused style with a clean layout, readable text, and
consistent navigation between sections. Show recipes as image-and-name cards,
with selection and personal-favorite states easy to recognize. Make the grocery
list a scannable checklist with clear checked and unchecked states, quantities,
and costs. Present the budget and any store-comparison or nutrition details
clearly, and label displayed amounts with US customary units or US dollars as
appropriate. Keep optional features visibly separate and mark them as
optional, so users can focus on the core recipe and grocery-list flow.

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

### Price Data

- Put Smith's first in the local retailer catalog. Price records are curated
  snapshots, not live quotes. Each record identifies the category, product,
  brand (or "Not specified"), quantity/package, retailer, market, price in US
  dollars, and date checked/last updated. Exclude products without a listed
  price.
- Keep price snapshots bundled locally in the single-page app. A snapshot must
  include the store, market, grocery-item name, compatible unit, package-size
  description, USD price for one matching item unit, and date checked. Match
  names, units, and package sizes conservatively; the user selects a market
  from markets present in the bundled snapshots. Do not treat an unmatched
  item as covered by a store total. A total is calculated as the listed
  quantity multiplied by the snapshot price per exact item unit.
- Treat a price as current for comparison only when it was checked within the
  last seven days. Show older records as stale with their check date and do not
  include them in current totals. If the market or product/package does not
  match, show the price as unavailable rather than estimating or using zero.
- The first Smith's price batch is user-provided and dated 2026-12-03. Its
  market was not supplied, so display it as reference-only and exclude it from
  store totals until an exact market is identified. Keep brands not supplied
  by the user as "Not specified". Display the $3.99 generic soda entry as a
  weekly digital sale requiring coupon-eligibility verification; because its
  product/package and coupon eligibility are unknown, exclude it from totals.
- When a selected generic grocery item has clearly related variants in this
  reference-only catalog, show those listed prices beside its unavailable
  comparison result as reference-only candidates. State that they are not
  exact current matches and remain excluded from matched counts and totals.
- Organize the catalog in this order: Dairy, Meat, Produce, Grains, Pantry,
  Beverages. Pantry may be empty; show an empty-state message instead of
  inventing products.
- Do not make live retailer requests from the single-page app or embed API
  credentials. Walmart's developer documentation describes localized pricing
  by store or ZIP code and token-based API access; any future live integration
  needs an approved, secure service and a separate privacy decision
  ([Walmart pricing documentation](https://www.walmart.io/docs/opd/product-snapshot-category/catalog-pricing-and-availability-realtime)).
- Price sources for other listed stores are not yet selected. Do not invent
  prices for them; show unavailable until a verified source and matching data
  are defined.

### Nutrition Data

- Use USDA FoodData Central as the reference source for individual food
  ingredients. Store the FoodData Central identifier and source record with
  each locally bundled nutrient value
  ([USDA FoodData Central API guide](https://fdc.nal.usda.gov/api-guide/)).
- Bundle exact ingredient matches with Calories per 100 g, protein per 100 g,
  total carbohydrate per 100 g, total fat per 100 g, and the ingredient's
  known compatible gram conversions for units used by recipes. Each record
  contains an exact ingredient name, FoodData Central ID, source description,
  source URL, nutrient values, and ingredient-specific grams per unit for
  non-weight units. Retain the FoodData Central ID, description, and source
  URL with each record.
- Do not make live nutrition requests or transmit user recipes. Only calculate
  nutrition when every included ingredient has a matched source record and a
  known compatible quantity conversion. Otherwise, label the result
  unavailable; do not treat missing values as zero.
- No market-matched Smith's price snapshots or complete nutrition ingredient
  records are currently bundled. Until exact market and product/package
  matches are available, store totals and meal nutrition values remain
  unavailable; the app must show the exact affected items or ingredients.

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
9. **Budget entry:** A nonnegative budget and either spending strategy persist
   after reload. Invalid negative or malformed input is rejected. Until
   matching current price records exist, budget cost and fit are reported as
   unavailable.
10. **Price availability:** A matching retailer snapshot checked within seven
   days displays its USD price, market, and check date. An older snapshot is
   labeled stale and excluded from current totals. A missing or mismatched
   snapshot displays unavailable, never `$0`.
11. **Nutrition availability:** A recipe with complete matched ingredient
   records displays a calculated value with its USDA source. If any ingredient
   lacks a source match or compatible quantity conversion, the result is
   labeled unavailable, never zero.
12. **Persistence and privacy:** Saved recipes, favorites, and planning progress
   remain after reloading in the same browser profile and are absent from a
   separate profile. No user recipe or plan is sent in a network request. If
   local storage is blocked, the app clearly warns that changes are temporary.
13. **Storage errors:** If stored JSON is unreadable, show a clear warning,
    keep the app usable for the current session, and do not overwrite the saved
    value.
14. **Weekly meal plan:** A new meal is unscheduled. Assigning meals to
    weekdays groups them in the weekly plan, supports multiple meals per day,
    and persists after reload. Clearing or removing a meal removes its
    assignment without changing other meals.
15. **Store comparison:** Only grocery items marked as needed are considered.
    Changing an item's checkbox updates the selected-item count. With no
    matching current price snapshot, each store total is unavailable and no
    price is shown as `$0`.
16. **Nutrition tracking:** Show Calories, protein, total carbohydrate, and
    total fat for selected meals only when every ingredient has a matched
    USDA record and compatible conversion. If any ingredient is missing a
    record or conversion, show the meal as unavailable and identify the
    ingredient; do not show partial or zero-filled nutrition values.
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
