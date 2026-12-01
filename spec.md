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

- **Recipes:** Browse or enter the recipes the user plans to prepare.
- **Grocery List:** Show recipe ingredients as an editable checklist. Users
  decide which suggested items they need to buy, such as by leaving out items
  they already have or do not need. Do not assume every suggested item must be
  purchased; include only items the user marks as needed.
- **Budget:** Enter a grocery budget and choose whether the app should
  prioritize spending as little as possible or allow spending up to the chosen
  budget.
- **Purchase:** Use the grocery list to purchase the needed items through a
  connected grocery service or an exported shopping list.

Users select or enter Recipes and set a Budget, then generate a Grocery List.
They can review quantities and totals, adjust the list, and continue to
Purchase to obtain the groceries. Users can navigate between sections at any
time; recipes, budget choices, and grocery list edits remain saved when they
leave a section and return, so they can resume where they left off.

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
