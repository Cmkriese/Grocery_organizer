# Grocery Organizer

[Open Grocery Organizer on GitHub Pages](https://cmkriese.github.io/Grocery_organizer/)

## What the app does

Grocery Organizer helps people who already have meals in mind plan recipes and create a combined, editable grocery list. Users can adjust servings, save recipes and favorites, optionally schedule meals, and track nutrition.

## How to use it

1. Open **Recipes** and select **Add to plan** on the meals you want. Each starts at two servings; change the serving count to update ingredient amounts.
2. Open **Grocery List** to review the combined ingredients. Uncheck items you already have, add items, or remove anything you do not need.
3. Optionally schedule selected meals by weekday or use the nutrition tools to search foods and keep a daily food log.

### Choose recipes

![Recipe screen showing the starter catalog and selected meals](./03_output/recipes.png)

*The example shows Tacos and Spaghetti selected at two servings each.*

### Review the combined grocery list

![Grocery list screen showing the combined ingredients](./03_output/grocery-list.png)

*The shared ground beef amounts from Tacos and Spaghetti combine into one pound.*

## How to run it

The app is a static, single-page website hosted on GitHub Pages. Open the live link at the top of this README; no packages or installation are required.

## Current data limitations

- The bundled food catalog contains user-provided values, including additions from supplied screenshots. These values are not independently USDA-verified. Recipe nutrition is available only when every ingredient has an exact match and supported unit conversion.
- Recipes, plans, and food logs are saved in the current browser profile. The app does not use accounts, cloud sync, or third-party requests.

## Team contributions

- **Carter Kriese:** Defined the app's purpose, audience, and core recipe-to-grocery workflow, including editable recipes, serving sizes, local saving, and checklist behavior. Provided the nutrition catalog data and guided development of the offline tracker and weekly-plan calories, including exact-match and unavailable-data rules.
- **Braden Thurgood:** Specified and guided the optional weekday meal plan and nutrition features. Also shaped the visual presentation through the green ribbon, tagline, food illustrations, and simplified welcome area, and requested responsive checks for updated layouts.
- **William Taylor:** Requested Phase 4 browser validation and a full specification review, helping document validation gaps and outcomes. Most recently requested removal of the budget and retailer price-comparison features.

## External resources and data sources

- [Nutrola macro cheat sheet](https://nutrola.app/en/blog/macro-cheat-sheet-200-common-foods-protein-carbs-fat-reference-2026): source cited for the original 200-food nutrition reference. The supplied values and forms were preserved. Additional catalog entries came from team-provided screenshots and are user-provided, not independently verified.
- [USDA FoodData Central API guide](https://fdc.nal.usda.gov/api-guide/): nutrition reference documented in the specification. The currently bundled food catalog is user-provided data, not a USDA-verified dataset.
