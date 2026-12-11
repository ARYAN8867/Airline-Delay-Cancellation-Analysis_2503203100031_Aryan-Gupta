import csv
import random
import shutil
from datetime import date, timedelta
from pathlib import Path

# File locations
RAW_OUTPUT = Path("python/raw_data/airline_flights_raw.csv")
DATASET_OUTPUT = Path("dataset/airline_flights_raw.csv")

airlines = ["AA", "DL", "UA", "WN", "AS"]
airports = ["JFK", "LAX", "ORD", "ATL", "DFW", "DEN", "SEA", "SFO"]
cancellation_reasons = ["Weather", "Airline", "NAS", "Security"]

rows = []
start_date = date(2025, 1, 1)

for i in range(1, 1001):

    flight_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    airline = random.choice(airlines)

    origin = random.choice(airports)

    destination = random.choice(
        [a for a in airports if a != origin]
    )

    cancelled = 1 if random.random() < 0.08 else 0

    if cancelled:
        departure_delay = ""
        arrival_delay = ""
        reason = random.choice(cancellation_reasons)

    else:
        departure_delay = random.randint(-10, 180)
        arrival_delay = departure_delay + random.randint(-15, 45)
        reason = ""

    rows.append([
        flight_date.isoformat(),
        airline,
        origin,
        destination,
        departure_delay,
        arrival_delay,
        cancelled,
        reason,
        f"{origin}-{destination}"
    ])


headers = [
    "flight_date",
    "airline",
    "origin_airport",
    "destination_airport",
    "departure_delay",
    "arrival_delay",
    "cancelled",
    "cancellation_reason",
    "route"
]


# Create raw_data folder
RAW_OUTPUT.parent.mkdir(parents=True, exist_ok=True)

# Create dataset folder
DATASET_OUTPUT.parent.mkdir(parents=True, exist_ok=True)


# Write raw dataset
with RAW_OUTPUT.open("w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow(headers)
    writer.writerows(rows)


# Copy raw dataset to main dataset folder
shutil.copy2(
    RAW_OUTPUT,
    DATASET_OUTPUT
)


print("Airline dataset generated successfully.")
print("-------------------------------------")
print(f"Records created: {len(rows)}")
print(f"Raw working file: {RAW_OUTPUT}")
print(f"Dataset file: {DATASET_OUTPUT}")