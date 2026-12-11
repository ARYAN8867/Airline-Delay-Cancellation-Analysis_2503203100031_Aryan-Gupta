import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "airline.db"
OUTPUT = ROOT / "analytics" / "sql_results"

OUTPUT.mkdir(parents=True, exist_ok=True)

queries = {
    "01_total_flights": "SELECT COUNT(*) AS total_flights FROM flights",
    "02_airline_flights": """
        SELECT airline, COUNT(*) AS total_flights
        FROM flights GROUP BY airline
    """,
    "03_cancelled_flights": """
        SELECT COUNT(*) AS cancelled_flights
        FROM flights WHERE cancelled = 1
    """,
    "04_departure_delay": """
        SELECT ROUND(AVG(departure_delay),2) AS avg_departure_delay
        FROM flights
    """,
    "05_arrival_delay": """
        SELECT ROUND(AVG(arrival_delay),2) AS avg_arrival_delay
        FROM flights
    """,
    "06_cancellation_reasons": """
        SELECT cancellation_reason, COUNT(*) AS total
        FROM flights WHERE cancelled = 1
        GROUP BY cancellation_reason
    """,
    "07_airline_average_delay": """
        SELECT airline, ROUND(AVG(arrival_delay),2) AS avg_delay
        FROM flights GROUP BY airline
        ORDER BY avg_delay DESC
    """,
    "08_top_delayed_routes": """
        SELECT route, ROUND(AVG(arrival_delay),2) AS avg_delay
        FROM flights GROUP BY route
        ORDER BY avg_delay DESC LIMIT 5
    """,
    "09_airline_delay_summary": "SELECT * FROM airline_delay_summary",
    "10_cancellation_summary": "SELECT * FROM cancellation_summary"
}

conn = sqlite3.connect(DB)

report = []

for name, query in queries.items():
    cursor = conn.execute(query)
    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    output_file = OUTPUT / f"{name}.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    report.append(f"\n{name}\n")
    report.append(str(columns) + "\n")

    for row in rows:
        report.append(str(row) + "\n")

    print("Saved:", output_file.name)

with open(OUTPUT / "complete_sql_report.txt", "w", encoding="utf-8") as file:
    file.writelines(report)

conn.close()

print("\nALL SQL RESULTS SAVED SUCCESSFULLY!")
print("Location:", OUTPUT)
