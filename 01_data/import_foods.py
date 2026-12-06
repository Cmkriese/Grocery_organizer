import argparse
import csv
import io
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FOODS_PATH = ROOT / "01_data" / "foods.csv"
INDEX_PATH = ROOT / "index.html"
FIELDS = [
    "id",
    "name",
    "category",
    "serving_size",
    "serving_unit",
    "calories",
    "protein",
    "carbs",
    "fat",
]
OPEN_MARKER = '<script id="food-database-csv" type="text/plain">\n'
CLOSE_MARKER = "</script>"


def parse_and_validate(text):
    reader = csv.DictReader(io.StringIO(text.lstrip("\r\n")))
    if reader.fieldnames != FIELDS:
        raise ValueError("CSV header must contain the specified nine columns in order.")

    rows = list(reader)
    if len(rows) < 200:
        raise ValueError("Food database must contain at least 200 data rows.")

    seen_ids = set()
    seen_names = set()
    for row_number, row in enumerate(rows, start=2):
        if None in row or any(row[field] is None or row[field].strip() == "" for field in FIELDS):
            raise ValueError("Row {} has a missing or extra field.".format(row_number))
        try:
            food_id = int(row["id"])
        except ValueError as error:
            raise ValueError("Row {} has an invalid ID.".format(row_number)) from error
        if food_id < 1:
            raise ValueError("Row {} has an invalid ID.".format(row_number))
        if food_id in seen_ids:
            raise ValueError("Duplicate food ID {}.".format(food_id))
        seen_ids.add(food_id)
        if not row["name"].strip() or not row["category"].strip():
            raise ValueError("Row {} needs a name and category.".format(row_number))
        normalized_name = " ".join(row["name"].casefold().split())
        if normalized_name in seen_names:
            raise ValueError("Row {} duplicates a normalized food name.".format(row_number))
        seen_names.add(normalized_name)

        try:
            serving_size = Decimal(row["serving_size"])
            nutrients = [Decimal(row[field]) for field in ("calories", "protein", "carbs", "fat")]
        except InvalidOperation as error:
            raise ValueError("Row {} has a malformed numeric value.".format(row_number)) from error
        if not serving_size.is_finite() or serving_size != 100:
            raise ValueError("Row {} must use a 100-unit reference serving.".format(row_number))
        if any(not value.is_finite() or value < 0 for value in nutrients):
            raise ValueError("Row {} has a negative or non-finite nutrient value.".format(row_number))

        expected_unit = "ml" if row["category"].strip().casefold() == "beverages" else "g"
        if row["serving_unit"].strip().casefold() != expected_unit:
            raise ValueError("Row {} must use {} for its serving unit.".format(row_number, expected_unit))

    if seen_ids != set(range(1, len(rows) + 1)):
        raise ValueError("Food IDs must be unique integers from 1 through the number of records.")
    return rows


def serialize(rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def synchronize_index(csv_text):
    html = INDEX_PATH.read_text(encoding="utf-8")
    start = html.find(OPEN_MARKER)
    if start < 0:
        raise ValueError("The embedded food database marker is missing from index.html.")
    content_start = start + len(OPEN_MARKER)
    content_end = html.find(CLOSE_MARKER, content_start)
    if content_end < 0:
        raise ValueError("The embedded food database closing marker is missing.")
    updated = html[:content_start] + csv_text + html[content_end:]
    INDEX_PATH.write_text(updated, encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(
        description="Validate the supplied foods CSV and sync it into the offline app."
    )
    parser.add_argument(
        "--source",
        type=Path,
        help="CSV file to import; defaults to 01_data/foods.csv.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the CSV and confirm index.html contains an exact embedded copy.",
    )
    args = parser.parse_args()
    if args.check and args.source:
        parser.error("--check cannot be combined with --source.")

    source_path = args.source or FOODS_PATH
    try:
        source_text = source_path.read_text(encoding="utf-8-sig")
        rows = parse_and_validate(source_text)
        csv_text = serialize(rows)
        if args.check:
            html = INDEX_PATH.read_text(encoding="utf-8")
            start = html.find(OPEN_MARKER)
            if start < 0:
                raise ValueError("The embedded food database marker is missing from index.html.")
            content_start = start + len(OPEN_MARKER)
            content_end = html.find(CLOSE_MARKER, content_start)
            if content_end < 0 or html[content_start:content_end] != csv_text:
                raise ValueError("The embedded app data does not exactly match foods.csv.")
        else:
            FOODS_PATH.parent.mkdir(parents=True, exist_ok=True)
            FOODS_PATH.write_text(csv_text, encoding="utf-8", newline="\n")
            synchronize_index(csv_text)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print("Validated {} food records.".format(len(rows)))
    if args.check:
        print("The offline app data exactly matches 01_data/foods.csv.")
    else:
        print("Updated 01_data/foods.csv and embedded the data in index.html.")


if __name__ == "__main__":
    main()
