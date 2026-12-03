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
  to the plan. Let users save recipes and mark their own favorites for later;
  favorites are user-selected, not generic defaults. Let users set servings
  for each meal, defaulting to two servings. Adjusting servings updates recipe
  quantities and nutrition totals.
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
  ingredient lists.
- Let users add and save their own recipes, then reuse them in future plans.
- Let users mark their own recipes as favorites and access them while choosing
  recipes. Favorites are user-selected, not preassigned.

### Serving Sizes and Weekly Meal Plan

- Each selected meal starts at two servings and lets the user adjust the
  serving size.
- Update recipe ingredient quantities, grocery-list quantities, and nutrition
  totals when serving sizes change.
- Let users arrange selected recipes in an optional weekly meal plan. Users can
  skip this feature and continue with recipe selection and the grocery list.

### Grocery List

- Generate the list from selected recipes and their serving sizes, combining
  matching ingredients according to the matching and unit-conversion rules in
  the Data section.
- Let users mark which items they need; only included items count toward store
  comparison totals.
- Show quantities with labeled US customary units. Ingredient-matching and
  unit-conversion rules still need to be defined.

### Budget and Store Comparison

- Let users enter a grocery budget and choose whether to minimize spending or
  spend up to the budget.
- Compare the selected grocery list across Smith's, Walmart, Costco, Sam's
  Club, Kroger, and Trader Joe's. Update estimated store totals when selected
  items change. The app does not place orders.
- Price sources, price freshness, product/package matching, and behavior when a
  non-Walmart store price is unavailable are defined in the Data section.

### Nutrition Tracking

- Show calorie and macro information for selected recipes and planned meals.
- Update nutrition totals when serving sizes change.
- The nutrition data source, tracked nutrient fields, and behavior when
  nutrition information is unavailable still need to be defined.

### Saved Progress and Errors

- Keep recipe choices, favorites, serving sizes, budget, weekly plan, and
  grocery-list edits when users navigate between sections.
- Save user-created recipes and favorites for future plans. Whether other
  planning data persists across separate visits or devices still needs to be
  defined.
- Clearly identify incomplete recipe information and unavailable price or
  nutrition data; do not treat unavailable values as zero.

## Build Phases

1. **Foundation (complete):** Define the data-source, ingredient-matching,
   unit-conversion, persistence, privacy, and missing-data decisions. Add
   expected validation results before implementing corresponding behavior,
   and establish the single-page layout and navigation.
2. **Build the core planning flow:** Implement recipe browsing and saving,
   personal favorites, serving adjustments, the budget, and the combined
   editable grocery list. Preserve the user's work when navigating between
   sections.
3. **Add optional planning and tracking:** Implement the optional weekly meal
   plan, store comparison, and nutrition tracking. Keep each feature skippable
   and update its displayed quantities or totals when relevant selections
   change.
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
- Save user-created recipes, favorites, and planning progress in browser
  `localStorage` on that device and browser profile. These personal recipes and
  plans are not shared with other visitors; accounts and cloud synchronization
  are out of scope.
- Keep user recipes and plans in the browser. Do not send them to retailer,
  nutrition, analytics, or other third-party services. If local storage is
  unavailable, explain that changes will not persist after the page is closed.

### Price Data

- Use Walmart as the first planned price source. Price records are curated
  snapshots of public product listings, not live quotes. Each record must
  identify the product and package size, market/store, price in US dollars, and
  date checked.
- Treat a price as current for comparison only when it was checked within the
  last seven days. Show older records as stale with their check date and do not
  include them in current totals. If the market or product/package does not
  match, show the price as unavailable rather than estimating or using zero.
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
- Do not make live nutrition requests or transmit user recipes. Only calculate
  nutrition when every included ingredient has a matched source record and a
  known compatible quantity conversion. Otherwise, label the result
  unavailable; do not treat missing values as zero.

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
3. **Ingredient matching:** `All-purpose flour` and ` all-purpose  FLOUR `
   match. `green onion` and `scallion` remain separate. Matching quantities
   combine only when their normalized names, compatible units, and any package
   size descriptions match.
4. **Volume conversion:** 3 teaspoons plus 1 tablespoon displays as 2
   tablespoons. 8 fluid ounces plus 1 cup displays as 2 cups.
5. **Weight conversion:** 8 ounces plus 1 pound displays as 1 pound 8 ounces
   (or the equivalent normalized weight).
6. **Incompatible units:** 1 cup and 8 ounces by weight remain separate; 1
   can and 1 package remain separate; different can sizes remain separate.
7. **Price availability:** A matching Walmart snapshot checked within seven
   days displays its USD price, market, and check date. An older snapshot is
   labeled stale and excluded from current totals. A missing or mismatched
   snapshot displays unavailable, never `$0`.
8. **Nutrition availability:** A recipe with complete matched ingredient
   records displays a calculated value with its USDA source. If any ingredient
   lacks a source match or compatible quantity conversion, the result is
   labeled unavailable, never zero.
9. **Persistence and privacy:** Saved recipes, favorites, and planning progress
   remain after reloading in the same browser profile and are absent from a
   separate profile. No user recipe or plan is sent in a network request. If
   local storage is blocked, the app clearly warns that changes are temporary.
10. **Core planning flow:** Selecting recipes, changing servings, editing
    grocery items, setting a budget, and arranging the optional weekly plan
    produce the corresponding quantities and list updates described above;
    navigation between sections preserves the work.
