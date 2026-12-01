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
  button to begin.
- **Set Your Budget:** Let the user enter a budget for the grocery plan and
  continue to recipe selection.
- **Choose Recipes and Meals:** Show built-in recipe cards with a food image
  and name, including pizza, tacos, spaghetti, chicken, rice, breakfast
  burritos, and lunch sandwiches. Selecting a recipe adds its ingredient list
  to the plan. Let users add recipes and save them in a personal recipe
  collection so they remain available for future plans. Let users set the
  serving size for each meal, defaulting to two servings. Adjusting the serving
  size updates the ingredient quantities used for the grocery list.
- **Grocery Order:** Show the combined ingredients as an editable checklist.
  Each item displays its estimated cost; selecting or deselecting an item
  updates the estimated grocery total.

Provide clear navigation between screens and preserve the user's work when
they move between them. The source of ingredient cost estimates remains to be
defined.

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

Record agreed requirements here before implementing app behavior. For each
feature, specify expected inputs, behavior, outputs, and error handling.

## Look and Feel

To be defined.

## Data

To be defined. Document any data sources, formats, units, and privacy
expectations before using real grocery or household data.

## Validation

Add test cases and expected results here as requirements are agreed.
