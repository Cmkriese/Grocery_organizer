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
- **Weekly Meal Plan:** Organize selected recipes into a plan for the week.
- **Store Comparison and Nutrition:** Instead of purchasing groceries in the
  app, compare the generated grocery list's estimated costs across stores such
  as Walmart, Smith's, Kroger, and Trader Joe's. Track calories and macros for
  selected recipes and planned meals.

Users choose recipes, optionally arrange them in a Weekly Meal Plan, set a
Budget and serving amounts, then review the updated Grocery List and compare
its cost across stores. They can also review nutrition information. Users can
navigate between sections at any time; their recipes, plan, budget, serving
amounts, and grocery list edits remain saved when they leave a section and
return, so they can resume where they left off.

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
