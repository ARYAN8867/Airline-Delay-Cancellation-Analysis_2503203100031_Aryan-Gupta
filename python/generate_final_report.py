import sqlite3
import pandas as pd
import nbformat
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "final_report"
OUT.mkdir(exist_ok=True)

# Find database
db_candidates = [
    BASE / "database" / "airline.db",
    *BASE.rglob("*.db"),
    *BASE.rglob("*.sqlite")
]
DB = next((p for p in db_candidates if p.exists()), None)

if DB is None:
    raise FileNotFoundError("SQLite database not found.")

conn = sqlite3.connect(DB)

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'", conn
)["name"].tolist()

# Load available flight data
if "flights" in tables:
    df = pd.read_sql_query("SELECT * FROM flights", conn)
elif "fact_flights" in tables:
    df = pd.read_sql_query("SELECT * FROM fact_flights", conn)
else:
    conn.close()
    raise ValueError(f"No flights table found. Tables: {tables}")

# Read SQL scripts
sql_files = list((BASE / "sql").glob("*.sql")) if (BASE / "sql").exists() else []

# Read notebook
notebook_path = BASE / "notebook" / "Airline_Delay_Cancellation_Analysis.ipynb"
notebook_cells = []
if notebook_path.exists():
    nb = nbformat.read(notebook_path, as_version=4)
    for i, cell in enumerate(nb.cells):
        if cell.cell_type == "code":
            notebook_cells.append(
                f"Cell {i+1}: {cell.source[:500]}"
            )

# Read dashboard
app_path = BASE / "streamlit" / "app.py"
app_code = app_path.read_text(encoding="utf-8") if app_path.exists() else ""

# Read chart script
chart_path = BASE / "python" / "create_charts.py"
chart_code = chart_path.read_text(encoding="utf-8") if chart_path.exists() else ""

# Prepare calculations
for col in ["departure_delay", "arrival_delay", "cancelled"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

total = len(df)
cancelled = int(df["cancelled"].fillna(0).sum()) if "cancelled" in df else 0
completed = total - cancelled
rate = cancelled / total * 100 if total else 0

avg_dep = df["departure_delay"].mean() if "departure_delay" in df else None
avg_arr = df["arrival_delay"].mean() if "arrival_delay" in df else None

def show(value):
    return "N/A" if value is None or pd.isna(value) else f"{value:.2f}"

# Airline findings
airline_text = "Airline details unavailable."
if "airline" in df.columns:
    stats = df.groupby("airline").agg(
        Flights=("airline", "count"),
        Cancelled=("cancelled", "sum") if "cancelled" in df else ("airline", "count"),
        Avg_Departure_Delay=("departure_delay", "mean") if "departure_delay" in df else ("airline", "count"),
        Avg_Arrival_Delay=("arrival_delay", "mean") if "arrival_delay" in df else ("airline", "count")
    ).round(2)
    airline_text = stats.to_markdown()

# Route findings
route_text = "Route details unavailable."
if {"origin_airport", "destination_airport"}.issubset(df.columns):
    df["route"] = df["origin_airport"].astype(str) + " → " + df["destination_airport"].astype(str)
    routes = df.groupby("route").agg(
        Flights=("route", "count"),
        Avg_Arrival_Delay=("arrival_delay", "mean") if "arrival_delay" in df else ("route", "count")
    ).round(2).sort_values("Flights", ascending=False)
    route_text = routes.head(10).to_markdown()

# Cancellation findings
reason_text = "Cancellation reason details unavailable."
if "cancellation_reason" in df.columns:
    reasons = df.loc[
        df["cancelled"] == 1, "cancellation_reason"
    ].dropna().astype(str)
    reasons = reasons[reasons.str.strip() != ""]
    if not reasons.empty:
        reason_text = reasons.value_counts().to_frame("Flights").to_markdown()

# SQL analysis details
sql_text = ""
for f in sql_files:
    sql_text += f"\n#### {f.name}\n```sql\n{f.read_text(encoding='utf-8', errors='replace')[:2500]}\n```\n"

if not sql_text:
    sql_text = "No .sql files were found in the sql folder. Database tables and records were inspected directly using SQLite."

# Notebook details
notebook_text = "\n".join(notebook_cells) if notebook_cells else "Notebook file not found."

# Dashboard feature inspection
features = []
for term, description in [
    ("multiselect", "Interactive multi-select filters"),
    ("date_input", "Flight date range filter"),
    ("metric", "KPI cards"),
    ("plotly", "Interactive Plotly charts"),
    ("download_button", "Filtered data download"),
    ("scatter", "Delay relationship visualization"),
    ("pie", "Cancellation distribution"),
    ("line", "Time-based trend analysis"),
    ("route", "Route-level analysis")
]:
    if term.lower() in app_code.lower():
        features.append(description)

feature_text = "\n".join(f"- {x}" for x in features) or "- Dashboard source was not found or no listed features were detected."

# Chart script inspection
chart_lines = []
for line in chart_code.splitlines():
    if any(word in line.lower() for word in ["heatmap", "countplot", "pie", "bar", "scatter", "line"]):
        chart_lines.append(line.strip())

chart_text = "\n".join(f"- `{x}`" for x in dict.fromkeys(chart_lines)) if chart_lines else "Chart script not found or chart functions were not detected."

# Notebook execution evidence
executed = 0
output_count = 0
if notebook_path.exists():
    executed = sum(
        c.cell_type == "code" and c.execution_count is not None for c in nb.cells
    )
    output_count = sum(len(c.get("outputs", [])) for c in nb.cells)

report = f"""# AIRLINE DELAY & CANCELLATION ANALYSIS
## Final Project Report

**Project:** Airline Delay & Cancellation Analysis  
**Technology:** Python, SQLite, Pandas, Matplotlib, Seaborn, Streamlit  
**Report generated:** {datetime.now().strftime("%d %B %Y")}  

---

# 1. Executive Summary

This project analyzes airline flight records to understand operational
performance, flight delays, cancellation patterns and route-level trends.

SQLite is used for data storage and SQL analysis. Python is used for
data processing and calculations. Jupyter Notebook presents exploratory
analysis and visualizations. Streamlit provides an interactive dashboard.

The database contains **{total} flight records**.

## Key Project Metrics

| Metric | Result |
|---|---:|
| Total flights | {total} |
| Completed flights | {completed} |
| Cancelled flights | {cancelled} |
| Cancellation rate | {rate:.2f}% |
| Average departure delay | {show(avg_dep)} minutes |
| Average arrival delay | {show(avg_arr)} minutes |
| Database tables | {len(tables)} |

---

# 2. SQL Database Analysis

## 2.1 Database Overview

- Database file: `{DB.name}`
- Database technology: SQLite
- Tables found: {", ".join(tables)}

SQL is used to store and retrieve flight information and perform
aggregations for airline performance, cancellation analysis and delays.

## 2.2 SQL Analysis Objectives

1. Calculate total flight records.
2. Compare flights across airlines.
3. Identify cancelled flights.
4. Calculate average departure and arrival delays.
5. Examine cancellation reasons.
6. Analyze route-level performance where route fields are available.

## 2.3 SQL Script Inspection

{sql_text}

## 2.4 Database Insight

The database contains {total} flight records across {len(tables)} tables.
The cancellation rate calculated from the stored records is {rate:.2f}%.
The average departure delay is {show(avg_dep)} minutes and average
arrival delay is {show(avg_arr)} minutes.

---

# 3. Jupyter Notebook Analysis

## 3.1 Notebook Overview

Notebook: `notebook/Airline_Delay_Cancellation_Analysis.ipynb`

- Code cells executed: {executed}
- Outputs stored in cells: {output_count}
- Main library: Pandas, NumPy, Matplotlib and Seaborn.

## 3.2 Analysis Performed

- Dataset overview and statistical summaries.
- Missing-value and duplicate checks.
- Total flight and cancellation calculations.
- Airline-wise performance analysis.
- Average delay calculations.
- Cancellation reason analysis.

## 3.3 Notebook Insights

The notebook calculates flight performance using the dataset.
The overall cancellation rate is {rate:.2f}%.
Average departure delay is {show(avg_dep)} minutes and average arrival
delay is {show(avg_arr)} minutes.

These figures describe the records currently stored in the database.

## 3.4 Notebook Source Inspection

{notebook_text[:5000]}

---

# 4. Streamlit Dashboard Analysis

## 4.1 Dashboard Overview

Application: `streamlit/app.py`

The dashboard presents flight information in an interactive format.

## 4.2 Dashboard Features Detected

{feature_text}

## 4.3 Dashboard Analytical Purpose

- KPI cards provide a quick operational overview.
- Airline filters help compare airline performance.
- Airport and route filters help investigate specific journeys.
- Flight status filters separate completed and cancelled flights.
- Date filters help explore selected periods.
- Charts make delay and cancellation patterns easier to interpret.

## 4.4 Dashboard Insight

The dashboard is designed to allow users to investigate the same flight
dataset through multiple filters. Its displayed KPIs should update
according to the selected records.

---

# 5. Charts Analysis

## 5.1 Heatmap

Shows correlations between numeric variables.
A relationship between departure and arrival delay can help identify
whether departure delays are associated with later arrival delays.
Correlation does not establish causation.

## 5.2 Countplot

Compares the number of flights handled by each airline.
It helps identify which airlines have the largest representation
in the dataset.

## 5.3 Pie Chart

Shows the proportion of cancelled and non-cancelled flights.
The cancellation rate in this dataset is {rate:.2f}%.

## 5.4 Bar Chart — Departure Delay

Compares average departure delays across airlines.
It helps identify airlines that may need closer operational review.

## 5.5 Scatter Plot

Compares departure delay against arrival delay.
The distribution helps investigate how delays at departure relate
to arrival performance.

## 5.6 Line Chart

Displays average arrival delay over time.
It can help identify changes and unusual periods in the dataset.

## 5.7 Cancellation Bar Chart

Compares cancelled flight counts by airline.
It helps identify where cancellation numbers are concentrated.

## 5.8 Cancellation Reason Chart

Compares recorded cancellation reasons.
It helps identify the most frequently recorded reason for cancellation.

### Chart Script Inspection

{chart_text}

---

# 6. Airline Performance Insights

{airline_text}

### Interpretation

The airline comparison helps identify differences in flight volume,
average delays and cancellation counts. Higher flight volume alone
does not mean poorer performance; delay averages and cancellation
rates should also be considered.

---

# 7. Route Analysis

{route_text}

### Interpretation

Route-level analysis helps identify journeys with higher traffic
and potential delay concerns. Routes with high average delays can
be investigated further using additional operational information.

---

# 8. Cancellation Analysis

{reason_text}

### Interpretation

Cancellation reasons help explain the recorded causes of flight
disruptions. Understanding the distribution can support operational
planning and service improvement.

---

# 9. Overall Business Insights

1. Monitor airlines with higher average departure and arrival delays.
2. Investigate routes with consistently high arrival delays.
3. Track cancellation rates alongside cancellation counts.
4. Study frequently recorded cancellation reasons.
5. Use time-based analysis to identify changing delay patterns.
6. Combine SQL, Python and dashboard analysis for better reporting.

---

# 10. Limitations

- Findings are limited to the available dataset.
- Averages can be affected by extreme delay values.
- Correlation does not prove causation.
- Missing or incomplete fields can affect analysis.
- Results should not be generalized to all global airline operations.

---

# 11. Conclusion

The Airline Delay & Cancellation Analysis project demonstrates a
complete data analytics workflow using SQLite, Python, Jupyter Notebook,
visualizations and Streamlit.

SQL supports structured data analysis, the notebook performs
exploratory calculations, charts communicate patterns, and the
Streamlit dashboard makes the results interactive.

Together, these components help understand airline performance,
flight delays, cancellations and route-level trends.

---

**Project:** Airline Delay & Cancellation Analysis  
**Prepared using:** Actual project database and available project files.
"""

path = OUT / "Airline_Delay_Cancellation_Final_Report.md"
path.write_text(report, encoding="utf-8")

# Supporting analysis exports
if "airline" in df.columns:
    df.groupby("airline").size().rename("total_flights").to_csv(
        OUT / "airline_flight_summary.csv"
    )

df.describe(include="all").T.to_csv(OUT / "dataset_summary.csv")

conn = sqlite3.connect(DB)
schema = []
for table in tables:
    schema.append(f"\n## Table: {table}\n")
    schema.append(pd.read_sql_query(
        f"PRAGMA table_info('{table}')", conn
    ).to_markdown(index=False))
conn.close()

(OUT / "database_schema_summary.md").write_text(
    "# Database Schema Summary\n" + "\n".join(schema),
    encoding="utf-8"
)

print("\nFINAL REPORT GENERATED SUCCESSFULLY")
print("Report:", path)
print("Database:", DB)
print("Records analyzed:", total)
print("Tables:", tables)
print("Notebook executed cells:", executed)
print("Notebook outputs:", output_count)
print("Folder:", OUT)
