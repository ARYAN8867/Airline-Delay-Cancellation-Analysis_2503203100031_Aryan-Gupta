from pathlib import Path
import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "final_report"
OUT.mkdir(exist_ok=True)

csv_path = ROOT / "dataset" / "airline_flights_clean.csv"
df = pd.read_csv(csv_path)

# Standardize column names
df.columns = [c.strip().lower() for c in df.columns]

required = ["airline", "departure_delay", "arrival_delay", "cancelled"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

df["departure_delay"] = pd.to_numeric(df["departure_delay"], errors="coerce").fillna(0)
df["arrival_delay"] = pd.to_numeric(df["arrival_delay"], errors="coerce").fillna(0)
df["cancelled"] = pd.to_numeric(df["cancelled"], errors="coerce").fillna(0)

total = len(df)
cancelled = int(df["cancelled"].sum())
completed = total - cancelled
cancel_rate = cancelled / total * 100 if total else 0
avg_dep = df["departure_delay"].mean()
avg_arr = df["arrival_delay"].mean()

airline = df.groupby("airline").agg(
    Flights=("airline", "size"),
    Cancelled=("cancelled", "sum"),
    Avg_Departure_Delay=("departure_delay", "mean"),
    Avg_Arrival_Delay=("arrival_delay", "mean")
).reset_index()
airline["Cancellation_Rate_%"] = airline["Cancelled"] / airline["Flights"] * 100
airline = airline.sort_values("Flights", ascending=False)

route_table = pd.DataFrame()
if "route" in df.columns:
    route_table = df.groupby("route").agg(
        Flights=("route", "size"),
        Avg_Departure_Delay=("departure_delay", "mean"),
        Avg_Arrival_Delay=("arrival_delay", "mean"),
        Cancelled=("cancelled", "sum")
    ).reset_index().sort_values("Flights", ascending=False)

reason_table = pd.DataFrame()
if "cancellation_reason" in df.columns:
    reason_table = (
        df[df["cancelled"] == 1]["cancellation_reason"]
        .fillna("Not specified").value_counts()
        .rename_axis("Cancellation Reason").reset_index(name="Count")
    )

def md_table(data):
    return data.round(2).to_markdown(index=False) if not data.empty else "No data available."

def read_file(path):
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""

# Inspect project components
notebook_path = ROOT / "notebook" / "Airline_Delay_Cancellation_Analysis.ipynb"
app_path = ROOT / "streamlit" / "app.py"
chart_path = ROOT / "python" / "create_charts.py"
sql_files = list((ROOT / "sql").glob("*.sql")) if (ROOT / "sql").exists() else []

notebook_cells = 0
notebook_outputs = 0
if notebook_path.exists():
    try:
        import nbformat
        nb = nbformat.read(notebook_path, as_version=4)
        notebook_cells = len(nb.cells)
        notebook_outputs = sum(
            len(c.get("outputs", [])) for c in nb.cells if c.cell_type == "code"
        )
    except Exception:
        pass

app_text = read_file(app_path).lower()
chart_text = read_file(chart_path).lower()

features = []
for word, label in [
    ("selectbox", "Dropdown filters"),
    ("multiselect", "Multiple-selection filters"),
    ("date_input", "Date filters"),
    ("download_button", "CSV download"),
    ("metric(", "KPI cards"),
    ("plotly", "Interactive Plotly charts"),
    ("seaborn", "Seaborn visualizations"),
    ("matplotlib", "Matplotlib visualizations")
]:
    if word in app_text:
        features.append(label)

chart_types = []
for word, label in [
    ("heatmap", "Heatmap"),
    ("countplot", "Countplot"),
    ("pie", "Pie chart"),
    ("bar", "Bar chart"),
    ("scatter", "Scatter plot"),
    ("line", "Line chart")
]:
    if word in chart_text or word in read_file(notebook_path).lower():
        chart_types.append(label)

top_airline = airline.iloc[0]["airline"] if not airline.empty else "N/A"
highest_cancel = airline.sort_values("Cancellation_Rate_%", ascending=False).iloc[0]["airline"] if not airline.empty else "N/A"
highest_delay = airline.sort_values("Avg_Arrival_Delay", ascending=False).iloc[0]["airline"] if not airline.empty else "N/A"

report = f"""# Airline Delay & Cancellation Analysis
## Complete Project Report

**Project Type:** B.Tech Data Analytics Project  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, Streamlit  
**Report Generated:** {pd.Timestamp.now().strftime("%d %B %Y")}

---

# 1. Executive Summary

This project analyzes airline flight records to understand flight delays, cancellations, airline performance and route-level patterns. Python is used for data cleaning and analysis, SQLite is used for structured data storage and SQL queries, and Streamlit is used to present the results through an interactive dashboard.

The analysis focuses on identifying operational patterns and presenting useful information through charts, tables and dashboard filters.

# 2. Project Objectives

1. Analyze total flight operations.
2. Compare airline performance.
3. Study departure and arrival delays.
4. Identify cancellation patterns and reasons.
5. Analyze routes and airport combinations.
6. Store and query flight information using SQLite.
7. Present insights through visualizations and an interactive dashboard.

# 3. Dataset Description

**Dataset file:** `dataset/airline_flights_clean.csv`

- Total cleaned records: **{total:,}**
- Airlines covered: **{df['airline'].nunique()}**
- Unique routes: **{df['route'].nunique() if 'route' in df.columns else 'Not available'}**
- Origin airports: **{df['origin_airport'].nunique() if 'origin_airport' in df.columns else 'Not available'}**
- Destination airports: **{df['destination_airport'].nunique() if 'destination_airport' in df.columns else 'Not available'}**

Important columns include flight date, airline, origin airport, destination airport, departure delay, arrival delay, cancellation status, cancellation reason and route.

# 4. Data Cleaning and Preprocessing

The cleaning stage prepares the raw flight records for reliable analysis.

Main activities:
- Checking missing and invalid values.
- Converting delay fields into numeric values.
- Checking duplicate records.
- Standardizing the dataset structure.
- Checking cancellation information.
- Saving the cleaned dataset for further analysis.

The cleaned CSV is used by the notebook and analytical workflow.

# 5. Overall Flight Analysis

| Metric | Result |
|---|---:|
| Total flights | {total:,} |
| Completed flights | {completed:,} |
| Cancelled flights | {cancelled:,} |
| Cancellation rate | {cancel_rate:.2f}% |
| Average departure delay | {avg_dep:.2f} minutes |
| Average arrival delay | {avg_arr:.2f} minutes |

**Insight:** The cancellation rate gives an overview of the share of scheduled records marked as cancelled. Average departure and arrival delays help assess delay patterns across the dataset.

# 6. Airline Performance Analysis

{md_table(airline)}

**Key observations:**
- {top_airline} has the highest number of records in the dataset.
- {highest_cancel} has the highest cancellation rate among the airlines in this dataset.
- {highest_delay} has the highest average arrival delay among the airlines.
- Airline comparisons should consider both flight volume and cancellation/delay rates.

# 7. Route Analysis

{md_table(route_table.head(15))}

**Insight:** Route-level analysis helps identify frequently used routes and compare their average delays and cancellations. Routes with higher delay averages can be investigated further.

# 8. Cancellation Analysis

{md_table(reason_table)}

**Insight:** Cancellation reasons help identify the recorded categories associated with cancelled flights. A missing or unspecified reason should not be treated as a confirmed cause.

# 9. SQL / SQLite Analysis

SQLite is used to store flight records in a structured database. SQL queries support:
- Total flight count.
- Airline-wise flight count.
- Cancelled flight records.
- Average departure delay.
- Average arrival delay.
- Route-level summaries.
- Cancellation-reason summaries.

The database makes it possible to retrieve summarized information without repeatedly processing the entire CSV file.

SQL analysis supports the Python analysis by providing an additional way to query and validate aggregated results.

**SQL files detected:** {len(sql_files)}

# 10. Python Notebook Analysis

**Notebook:** `notebook/Airline_Delay_Cancellation_Analysis.ipynb`

- Notebook cells detected: {notebook_cells}
- Stored code-cell outputs detected: {notebook_outputs}

The notebook combines data loading, analysis, aggregation and visualization. It provides a reproducible workflow in which the dataset can be examined step by step.

# 11. Visualization and Chart Analysis

The project includes eight visualizations:

1. **Heatmap:** Displays relationships between selected numeric variables. Stronger correlation can indicate variables that move together, but does not prove causation.
2. **Countplot:** Compares the number of records across categories such as airlines.
3. **Pie chart:** Shows the proportion of cancelled and non-cancelled records.
4. **Bar chart – Departure delay:** Compares average departure delays across airlines.
5. **Scatter plot:** Shows the relationship between departure delay and arrival delay.
6. **Line chart:** Displays changes in average arrival delay over time.
7. **Bar chart – Airline cancellations:** Compares cancellation counts among airlines.
8. **Bar chart – Cancellation reasons:** Compares the recorded cancellation categories.

**Chart types detected in project files:** {', '.join(chart_types) if chart_types else 'Review chart files to confirm.'}

**Overall insight:** Different charts answer different questions. Count-based charts show volume, average-based charts compare performance, the scatter plot explores delay relationships, and the line chart helps reveal time-based patterns.

# 12. Streamlit Dashboard Analysis

**Application:** `streamlit/app.py`

The Streamlit application presents the analysis in an interactive dashboard.

Detected dashboard features:
{chr(10).join('- ' + f for f in features) if features else '- Review the application source to confirm available features.'}

The dashboard allows users to explore flight performance through filters and visual summaries. It makes the analysis easier to understand without requiring users to run SQL queries manually.

# 13. Key Project Insights

1. The dataset contains **{total:,}** cleaned flight records.
2. The overall cancellation rate is **{cancel_rate:.2f}%**.
3. Average departure delay is **{avg_dep:.2f} minutes**.
4. Average arrival delay is **{avg_arr:.2f} minutes**.
5. Airline-wise analysis highlights differences in flight volume, delay and cancellation rates.
6. Route-level analysis helps locate routes that may need further operational investigation.
7. Cancellation-reason analysis summarizes the reasons recorded in the dataset.
8. The dashboard combines multiple analytical views into one interface.

# 14. Limitations

- The analysis depends on the quality and size of the supplied dataset.
- The dataset represents a limited sample and should not be treated as a complete picture of the airline industry.
- Results describe the records available; they do not establish the causes of delays.
- Missing cancellation reasons may limit cancellation analysis.
- Average values can be affected by unusually large delay values.
- The dashboard is an analytical tool, not a live flight-tracking system.
- The project does not predict future delays.

# 15. Recommendations

- Collect a larger dataset covering a longer time period.
- Investigate routes with consistently high average delays.
- Monitor cancellation rates along with total flight volume.
- Improve completeness of cancellation-reason records.
- Add time-of-day and day-of-week analysis when those fields are available.
- Consider predictive analysis in a future version after collecting sufficient reliable data.

# 16. Conclusion

The Airline Delay & Cancellation Analysis project demonstrates how data analytics can be used to study flight operations. Data cleaning prepares the records, SQLite supports structured querying, Python provides statistical analysis and visualizations, and Streamlit presents the results through an interactive dashboard.

The project brings these technologies together in a single workflow and provides a clear overview of airline performance, delays, cancellations and routes. The findings can help identify areas that deserve further investigation and demonstrate the value of data-driven analysis.

---

## Project Files

- Cleaned dataset: `dataset/airline_flights_clean.csv`
- Python scripts: `python/`
- SQLite database: `database/`
- SQL resources: `sql/`
- Notebook: `notebook/Airline_Delay_Cancellation_Analysis.ipynb`
- Dashboard: `streamlit/app.py`
- Analysis outputs: `analytics/analysis/`

**Note:** This report describes the supplied project dataset. Its results should not be interpreted as official or live airline performance statistics.
"""

report_path = OUT / "Airline_Delay_Cancellation_Full_Report.md"
report_path.write_text(report, encoding="utf-8")

airline.to_csv(OUT / "full_report_airline_summary.csv", index=False)
if not route_table.empty:
    route_table.to_csv(OUT / "full_report_route_summary.csv", index=False)
if not reason_table.empty:
    reason_table.to_csv(OUT / "full_report_cancellation_reasons.csv", index=False)

print("Full report created:", report_path)
print("Airline summary and supporting CSV files saved in final_report.")
