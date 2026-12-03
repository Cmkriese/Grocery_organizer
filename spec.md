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
they move between them. Sources for store prices and nutrition information
remain to be defined.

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
  matching ingredients where possible.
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
  store price is unavailable still need to be defined.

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

1. **Finalize requirements and foundation:** Define the remaining data-source,
   ingredient-matching, unit-conversion, persistence, privacy, and missing-data
   decisions. Add expected results for validation cases before implementing
   the corresponding behavior, then establish the single-page layout and
   navigation.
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

To be defined. Document any data sources, formats, units, and privacy
expectations before using real grocery or household data.

## Validation

Add test cases and expected results here as requirements are agreed.

Make sure users can select, create, and save recipes. Make sure different serving sizes updates required ingredient quantities. Make sure all the ingredients from each selected recipe is combined into one grocery list. Make it so that users can add and remove items from the list. Make sure prices are updated in the grocery list when the list changes. Allow users to set a budget. Allow users to organize meals throughout the week. Save the information when the user moves between different sections. Clearly identify missing prices and nutrition information.
