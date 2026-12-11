import sqlite3
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUTPUT = BASE / "analytics" / "analysis"

# Find SQLite database
preferred = BASE / "database" / "airline.db"

if preferred.exists():
    DB = preferred
else:
    candidates = list(BASE.rglob("*.db")) + list(BASE.rglob("*.sqlite"))
    if not candidates:
        raise FileNotFoundError("SQLite database not found in project.")
    DB = candidates[0]

print("Database:", DB)

conn = sqlite3.connect(DB)
tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'", conn
)["name"].tolist()

# Load flight records
if "flights" in tables:
    df = pd.read_sql_query("SELECT * FROM flights", conn)

elif "fact_flights" in tables:
    query = """
    SELECT
        f.flight_date,
        a.airline_code AS airline,
        ao.airport_code AS origin_airport,
        ad.airport_code AS destination_airport,
        f.departure_delay,
        f.arrival_delay,
        f.cancelled,
        cr.reason_name AS cancellation_reason,
        ao.airport_code || ' → ' || ad.airport_code AS route
    FROM fact_flights f
    LEFT JOIN airlines a ON f.airline_id = a.airline_id
    LEFT JOIN airports ao ON f.origin_airport_id = ao.airport_id
    LEFT JOIN airports ad ON f.destination_airport_id = ad.airport_id
    LEFT JOIN cancellation_reasons cr
        ON f.cancellation_reason_id = cr.reason_id
    """
    df = pd.read_sql_query(query, conn)

else:
    conn.close()
    raise ValueError(f"No flights table found. Available tables: {tables}")

conn.close()

if df.empty:
    raise ValueError("No flight records found.")

# Prepare data
for col in ["departure_delay", "arrival_delay", "cancelled"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

if "cancelled" not in df.columns:
    df["cancelled"] = 0

df["cancelled"] = df["cancelled"].fillna(0)

total = len(df)
cancelled = int(df["cancelled"].sum())
completed = total - cancelled
cancel_rate = cancelled / total * 100

avg_dep = df["departure_delay"].mean()
avg_arr = df["arrival_delay"].mean()

def fmt(value):
    return "N/A" if pd.isna(value) else f"{value:.2f}"

# Airline analysis
if "airline" in df.columns:
    airline_stats = df.groupby("airline").agg(
        total_flights=("airline", "count"),
        avg_departure_delay=("departure_delay", "mean"),
        avg_arrival_delay=("arrival_delay", "mean"),
        cancelled_flights=("cancelled", "sum")
    ).round(2).sort_values("total_flights", ascending=False)
else:
    airline_stats = pd.DataFrame()

# Route analysis
if "route" in df.columns:
    route_stats = df.groupby("route").agg(
        total_flights=("route", "count"),
        avg_arrival_delay=("arrival_delay", "mean"),
        cancelled_flights=("cancelled", "sum")
    ).round(2).sort_values("avg_arrival_delay", ascending=False)
else:
    route_stats = pd.DataFrame()

# Cancellation reasons
if "cancellation_reason" in df.columns:
    reasons = df.loc[
        df["cancelled"] == 1, "cancellation_reason"
    ].dropna().astype(str)
    reasons = reasons[reasons.str.strip() != ""]
    reason_stats = reasons.value_counts()
else:
    reason_stats = pd.Series(dtype=int)

# Date range
date_info = "Not available"
if "flight_date" in df.columns:
    dates = pd.to_datetime(df["flight_date"], errors="coerce").dropna()
    if not dates.empty:
        date_info = f"{dates.min().date()} to {dates.max().date()}"

# Data quality
missing = df.isnull().sum()
missing_text = "\n".join(
    f"- {col}: {count}" for col, count in missing.items()
)

# Generate report
report = f"""# Airline Delay & Cancellation Analysis
## Data Analytics Project — Analysis Report

### 1. Project Overview

This project analyzes airline flight operations using Python, Pandas,
SQLite, Matplotlib, Seaborn and Streamlit.

The objective is to understand flight delays, cancellations,
airline performance and route-level patterns.

### 2. Dataset Overview

| Metric | Result |
|---|---:|
| Total flight records | {total} |
| Completed flights | {completed} |
| Cancelled flights | {cancelled} |
| Cancellation rate | {cancel_rate:.2f}% |
| Number of airlines | {df["airline"].nunique() if "airline" in df.columns else "N/A"} |
| Date range | {date_info} |
| Duplicate records | {df.duplicated().sum()} |

### 3. Delay Analysis

| Metric | Average Delay |
|---|---:|
| Departure delay | {fmt(avg_dep)} minutes |
| Arrival delay | {fmt(avg_arr)} minutes |

These values represent the averages in the analyzed dataset.

### 4. Airline Performance

{airline_stats.to_markdown() if not airline_stats.empty else "Airline information unavailable."}

### 5. Route Analysis

Top 10 routes by average arrival delay:

{route_stats.head(10).to_markdown() if not route_stats.empty else "Route information unavailable."}

### 6. Cancellation Analysis

Cancellation reasons:

{reason_stats.to_frame("Cancelled Flights").to_markdown() if not reason_stats.empty else "Cancellation reason information unavailable."}

### 7. Data Quality

Missing values by column:

{missing_text}

Total duplicate records: {df.duplicated().sum()}

### 8. Key Findings

"""

findings = []

if not airline_stats.empty:
    top_flights = airline_stats["total_flights"].idxmax()
    findings.append(f"- {top_flights} has the highest number of flights in this dataset.")

    if airline_stats["avg_departure_delay"].notna().any():
        top_delay = airline_stats["avg_departure_delay"].idxmax()
        findings.append(f"- {top_delay} has the highest average departure delay.")

    if airline_stats["cancelled_flights"].notna().any():
        top_cancel = airline_stats["cancelled_flights"].idxmax()
        findings.append(f"- {top_cancel} has the highest number of cancellations.")

if not route_stats.empty and route_stats["avg_arrival_delay"].notna().any():
    route = route_stats["avg_arrival_delay"].idxmax()
    findings.append(f"- Route {route} has the highest average arrival delay.")

if not reason_stats.empty:
    findings.append(f"- The most common cancellation reason is {reason_stats.idxmax()}.")

if not findings:
    findings.append("- More complete data is required to identify detailed patterns.")

report += "\n".join(findings)

report += f"""

### 9. Business Recommendations

1. Monitor airlines with higher average departure delays.
2. Investigate routes with consistently higher arrival delays.
3. Study the major reasons behind flight cancellations.
4. Improve operational planning using historical flight patterns.
5. Monitor cancellation rates and delay trends regularly.

### 10. Conclusion

The project uses data analytics to evaluate flight operations,
identify delay patterns and understand cancellation trends.

The findings are based on {total} flight records in the available database.
They should not automatically be generalized to all airline operations.

---
**Tools Used:** Python, Pandas, SQLite, Matplotlib, Seaborn, Streamlit.
"""

# Save report and supporting tables
report_path = OUTPUT / "airline_analysis_report.md"
report_path.write_text(report, encoding="utf-8")

if not airline_stats.empty:
    airline_stats.to_csv(OUTPUT / "airline_performance.csv")

if not route_stats.empty:
    route_stats.to_csv(OUTPUT / "route_analysis.csv")

reason_stats.to_csv(OUTPUT / "cancellation_analysis.csv")

print("\nAnalysis completed successfully!")
print("Report:", report_path)
print("Total flights analyzed:", total)
print("Cancellation rate:", round(cancel_rate, 2), "%")
print("Output folder:", OUTPUT)
