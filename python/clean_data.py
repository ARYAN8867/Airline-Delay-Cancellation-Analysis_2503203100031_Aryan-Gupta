import csv
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent

input_file = ROOT / "dataset" / "airline_flights_raw.csv"
clean_file = ROOT / "dataset" / "airline_flights_clean.csv"
quality_file = ROOT / "data_dictionary" / "data_quality_log.csv"

required_columns = [
    "flight_date", "airline", "origin_airport",
    "destination_airport", "departure_delay",
    "arrival_delay", "cancelled",
    "cancellation_reason", "route"
]

rows = []
quality_log = []

with open(input_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row_number, row in enumerate(reader, start=2):
        errors = []

        for key in row:
            if row[key]:
                row[key] = row[key].strip()

        try:
            datetime.strptime(row["flight_date"], "%Y-%m-%d")
        except (ValueError, TypeError):
            errors.append("Invalid flight_date")

        for field in ["airline", "origin_airport", "destination_airport"]:
            if not row[field]:
                errors.append(f"Missing {field}")

        if row["cancelled"] not in ["0", "1"]:
            errors.append("Invalid cancelled value")

        if row["cancelled"] == "0":
            for field in ["departure_delay", "arrival_delay"]:
                try:
                    row[field] = str(float(row[field]))
                except (ValueError, TypeError):
                    errors.append(f"Invalid {field}")
        else:
            # Missing delays are valid for cancelled flights
            for field in ["departure_delay", "arrival_delay"]:
                try:
                    row[field] = str(float(row[field]))
                except (ValueError, TypeError):
                    row[field] = ""

            if not row["cancellation_reason"]:
                errors.append("Missing cancellation_reason")

        expected_route = (
            row["origin_airport"] + "-" +
            row["destination_airport"]
        )

        if row["route"] != expected_route:
            errors.append("Invalid route")

        if errors:
            quality_log.append([
                row_number, row["flight_date"],
                row["airline"], "; ".join(errors)
            ])
        else:
            rows.append(row)

clean_file.parent.mkdir(parents=True, exist_ok=True)
quality_file.parent.mkdir(parents=True, exist_ok=True)

with open(clean_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=required_columns)
    writer.writeheader()
    writer.writerows(rows)

with open(quality_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["row_number", "flight_date", "airline", "issue"])
    writer.writerows(quality_log)

print("Data cleaning completed!")
print("Raw records:", len(rows) + len(quality_log))
print("Clean records:", len(rows))
print("Records with issues:", len(quality_log))
print("Clean dataset:", clean_file)
