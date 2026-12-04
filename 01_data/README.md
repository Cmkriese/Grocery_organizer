# Data

Use this folder for source data, sample inputs, and notes about data formats,
units, or origins. Avoid storing private household information unless the
project requirements explicitly call for it.

`foods.csv` is the user-provided 200-food nutrition reference from [Nutrola's
macro cheat sheet](https://nutrola.app/en/blog/macro-cheat-sheet-200-common-foods-protein-carbs-fat-reference-2026).
Food values are preserved as supplied per 100 g; beverages are per 100 ml.
The list is general reference data, not independently verified USDA data or
medical advice. `import_foods.py` validates the CSV and embeds an exact offline
copy in the single-page app. It imports the supplied CSV rather than fetching
the source website. Run `python 01_data/import_foods.py --source <file.csv>` to
import another supplied CSV, or `python 01_data/import_foods.py --check` to
verify the app copy matches the canonical CSV.
