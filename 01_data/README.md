# Data

Use this folder for source data, sample inputs, and notes about data formats,
units, or origins. Avoid storing private household information unless the
project requirements explicitly call for it.

`foods.csv` contains the original user-provided 200-food nutrition reference
from [Nutrola's macro cheat sheet](https://nutrola.app/en/blog/macro-cheat-sheet-200-common-foods-protein-carbs-fat-reference-2026),
plus later user-provided additions. The original names, food forms, and values
remain unchanged. Foods use a 100 g reference serving; beverages use 100 ml.

On 2026-12-06, 31 complete, nonduplicate records (IDs 201-231) were added
from six user-provided nutrition screenshots. For entries whose screenshots
gave nutrients per portion, values were converted to a per-100-g basis using
the displayed portion weight; the mozzarella entry was already shown per 100 g.
The source of these values is the supplied screenshots, not independent USDA
verification. Rows with incomplete nutrients or an unusable serving basis,
and entries duplicating existing foods, were not imported. This is general
reference data, not medical advice.

`import_foods.py` validates at least 200 records, unique normalized names,
contiguous IDs starting at 1, complete nutrients, and reference units, then
embeds an exact offline copy in the single-page app. It imports a supplied CSV
rather than fetching a source website. Run
`python 01_data/import_foods.py --source <file.csv>` to import another
supplied CSV, or `python 01_data/import_foods.py --check` to verify the app
copy matches the canonical CSV.
