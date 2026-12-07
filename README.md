# Grocery Organizer

[Open Grocery Organizer on GitHub Pages](https://cmkriese.github.io/Grocery_organizer/)

## What the app does

Grocery Organizer helps people who already have meals in mind plan recipes and create a combined, editable grocery list. Users can adjust servings then optionally schedule meals, and track nutrition.

The app also lets users save recipes, set a budget preference, and compare available grocery-price information. The weekly meal plan, store comparison, and nutrition tools are optional.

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

- The budget and spending preference are saved, but the app does not currently calculate whether a basket fits the budget.
- Store totals require exact, current retailer, market, product, and package matches. The listed Smith's prices are reference-only because their market was not provided; complete store totals are unavailable.
- The bundled food catalog contains user-provided values, including additions from supplied screenshots. These values are not independently USDA-verified. Recipe nutrition is available only when every ingredient has an exact match and supported unit conversion.
- Recipes, plans, and food logs are saved in the current browser profile. The app does not use accounts, cloud sync, or third-party requests.

## Team contributions

- **Carter Kriese:** Defined the app's purpose, audience, and core recipe-to-grocery workflow, including editable recipes, serving sizes, budget preferences, local saving, and checklist behavior. Provided the nutrition catalog data and guided development of the offline tracker and weekly-plan calories, including exact-match and unavailable-data rules.
- **Braden Thurgood:** Specified and guided the optional weekday meal plan, retailer comparison, and nutrition features. Also shaped the visual presentation through the green ribbon, tagline, food illustrations, and simplified welcome area, and requested responsive checks for updated layouts and comparison views.
- **William Taylor:** Contributed retailer-pricing requirements and Smith's price data, including rules for uncertain market and coupon details. Requested Phase 4 browser validation and a full specification review, helping document gaps, outcomes, and revisions to price, budget, and data-provenance requirements.

## External resources and data sources

- [Nutrola macro cheat sheet](https://nutrola.app/en/blog/macro-cheat-sheet-200-common-foods-protein-carbs-fat-reference-2026): source cited for the original 200-food nutrition reference. The supplied values and forms were preserved. Additional catalog entries came from team-provided screenshots and are user-provided, not independently verified.
- [USDA FoodData Central API guide](https://fdc.nal.usda.gov/api-guide/): nutrition reference documented in the specification. The currently bundled food catalog is user-provided data, not a USDA-verified dataset.
- [Walmart product pricing documentation](https://www.walmart.io/docs/opd/product-snapshot-category/catalog-pricing-and-availability-realtime): technical reference for localized pricing. The app does not make live retailer requests or use this API.
