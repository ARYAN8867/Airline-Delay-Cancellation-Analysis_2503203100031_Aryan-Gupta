# AIRLINE DELAY & CANCELLATION ANALYSIS
## Final Project Report

**Project:** Airline Delay & Cancellation Analysis  
**Technology:** Python, SQLite, Pandas, Matplotlib, Seaborn, Streamlit  
**Report generated:** 11 December 2026  

---

# 1. Executive Summary

This project analyzes airline flight records to understand operational
performance, flight delays, cancellation patterns and route-level trends.

SQLite is used for data storage and SQL analysis. Python is used for
data processing and calculations. Jupyter Notebook presents exploratory
analysis and visualizations. Streamlit provides an interactive dashboard.

The database contains **1000 flight records**.

## Key Project Metrics

| Metric | Result |
|---|---:|
| Total flights | 1000 |
| Completed flights | 918 |
| Cancelled flights | 82 |
| Cancellation rate | 8.20% |
| Average departure delay | 83.98 minutes |
| Average arrival delay | 97.82 minutes |
| Database tables | 6 |

---

# 2. SQL Database Analysis

## 2.1 Database Overview

- Database file: `airline.db`
- Database technology: SQLite
- Tables found: flights, airlines, sqlite_sequence, airports, cancellation_reasons, fact_flights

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


#### 01_basic_analysis.sql
```sql
-- 1. Total Flights
SELECT COUNT(*) AS total_flights FROM flights;

-- 2. Airline-wise Flights
SELECT airline, COUNT(*) AS total_flights
FROM flights GROUP BY airline;

-- 3. Cancelled Flights
SELECT COUNT(*) AS cancelled_flights
FROM flights WHERE cancelled = 1;

-- 4. Average Departure Delay
SELECT ROUND(AVG(departure_delay),2)
FROM flights;

-- 5. Average Arrival Delay
SELECT ROUND(AVG(arrival_delay),2)
FROM flights;

-- 6. Cancellation Reasons
SELECT cancellation_reason, COUNT(*)
FROM flights WHERE cancelled = 1
GROUP BY cancellation_reason;

-- 7. Airline-wise Average Delay
SELECT airline, ROUND(AVG(arrival_delay),2)
FROM flights GROUP BY airline
ORDER BY AVG(arrival_delay) DESC;

-- 8. Top 5 Delayed Routes
SELECT route, ROUND(AVG(arrival_delay),2)
FROM flights GROUP BY route
ORDER BY AVG(arrival_delay) DESC LIMIT 5;

```

#### 02_create_tables.sql
```sql
CREATE TABLE IF NOT EXISTS airlines (
    airline_id INTEGER PRIMARY KEY AUTOINCREMENT,
    airline_code TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS airports (
    airport_id INTEGER PRIMARY KEY AUTOINCREMENT,
    airport_code TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS cancellation_reasons (
    reason_id INTEGER PRIMARY KEY AUTOINCREMENT,
    reason_name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_flights (
    flight_id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_date TEXT NOT NULL,
    airline_id INTEGER NOT NULL,
    origin_airport_id INTEGER NOT NULL,
    destination_airport_id INTEGER NOT NULL,
    departure_delay REAL,
    arrival_delay REAL,
    cancelled INTEGER NOT NULL CHECK(cancelled IN (0,1)),
    cancellation_reason_id INTEGER,
    route TEXT,

    FOREIGN KEY (airline_id) REFERENCES airlines(airline_id),
    FOREIGN KEY (origin_airport_id) REFERENCES airports(airport_id),
    FOREIGN KEY (destination_airport_id) REFERENCES airports(airport_id),
    FOREIGN KEY (cancellation_reason_id) REFERENCES cancellation_reasons(reason_id)
);

-- Populate airline table
INSERT OR IGNORE INTO airlines (airline_code)
SELECT DISTINCT airline FROM flights;

-- Populate airport table
INSERT OR IGNORE INTO airports (airport_code)
SELECT origin_airport FROM flights
UNION
SELECT destination_airport FROM flights;

-- Populate cancellation reasons
INSERT OR IGNORE INTO cancellation_reasons (reason_name)
SELECT DISTINCT cancellation_reason
FROM flights
WHERE cancellation_reason IS NOT NULL
AND cancellation_reason != '';

-- Refresh fact table
DELETE FROM fact_flights;

INSERT INTO fact_flights (
    flight_date, airline_id, origin_airport_id,
    destination_airport_id, departure_delay,
    arrival_delay, cancelled, cancellation_reason_id, route
)
SELECT
    f.flight_date,
    a.airline_id,
    o.airport_id,
    d.airport_id,
    f.departure_delay,
    f.arrival_delay,
    f.cancelled,
    cr.reason_id,
    f.route
FROM flights f
JOIN airlines a ON f.airline = a.airline_code
JOIN airports o ON f.origin_airport = o.airport_code
JOIN airports d ON f.destination_airport = d.airport_code
LEFT JOIN cancellation_reasons cr
ON f.cancellation_reason = cr.reason_name;

```

#### 03_create_views.sql
```sql
CREATE VIEW IF NOT EXISTS airline_delay_summary AS
SELECT a.airline_code,
       COUNT(*) AS total_flights,
       ROUND(AVG(f.arrival_delay),2) AS avg_arrival_delay,
       SUM(f.cancelled) AS cancelled_flights
FROM fact_flights f
JOIN airlines a ON f.airline_id = a.airline_id
GROUP BY a.airline_code;

CREATE VIEW IF NOT EXISTS cancellation_summary AS
SELECT cr.reason_name,
       COUNT(*) AS total_cancellations
FROM fact_flights f
JOIN cancellation_reasons cr
ON f.cancellation_reason_id = cr.reason_id
WHERE f.cancelled = 1
GROUP BY cr.reason_name;

```


## 2.4 Database Insight

The database contains 1000 flight records across 6 tables.
The cancellation rate calculated from the stored records is 8.20%.
The average departure delay is 83.98 minutes and average
arrival delay is 97.82 minutes.

---

# 3. Jupyter Notebook Analysis

## 3.1 Notebook Overview

Notebook: `notebook/Airline_Delay_Cancellation_Analysis.ipynb`

- Code cells executed: 13
- Outputs stored in cells: 15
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
The overall cancellation rate is 8.20%.
Average departure delay is 83.98 minutes and average arrival
delay is 97.82 minutes.

These figures describe the records currently stored in the database.

## 3.4 Notebook Source Inspection

Cell 2: import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

print("Libraries imported successfully")

Cell 3: # Load dataset
df = pd.read_csv(str(Path("../dataset/airline_flights_clean.csv")))

if "flight_date" in df.columns:
    df["flight_date"] = pd.to_datetime(df["flight_date"], errors="coerce")

for col in ["departure_delay", "arrival_delay", "cancelled"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.head()

Cell 5: print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Duplicate Rows:", df.duplicated().sum())
display(df.describe(include="all").T)
display(df.isnull().sum().to_frame("Missing Values"))

Cell 7: total_flights = len(df)
cancelled = df["cancelled"].fillna(0).sum()
completed = total_flights - cancelled

print("Total Flights:", total_flights)
print("Completed Flights:", int(completed))
print("Cancelled Flights:", int(cancelled))
print("Cancellation Rate:", round(cancelled / total_flights * 100, 2), "%")
print("Average Departure Delay:", round(df["departure_delay"].mean(), 2), "minutes")
print("Average Arrival Delay:", round(df["arrival_delay"].mean(), 2), "minutes")

Cell 9: airline_analysis = df.groupby("airline").agg(
    total_flights=("airline", "count"),
    avg_departure_delay=("departure_delay", "mean"),
    avg_arrival_delay=("arrival_delay", "mean"),
    cancelled_flights=("cancelled", "sum")
).round(2)

display(airline_analysis)

Cell 11: sns.heatmap(df.select_dtypes(include="number").corr(),
            annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Flight Data Correlation Heatmap")
plt.tight_layout()
plt.show()

Cell 13: sns.countplot(data=df, x="airline",
              order=df["airline"].value_counts().index)
plt.title("Number of Flights by Airline")
plt.xticks(rotation=30)
plt.show()

Cell 15: df["cancelled"].fillna(0).map(
    {0: "Not Cancelled", 1: "Cancelled"}
).value_counts().plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Flight Cancellation Distribution")
plt.ylabel("")
plt.show()

Cell 17: df.groupby("airline")["departure_delay"].mean().sort_values(
    ascending=False
).plot(kind="bar")
plt.title("Average Departure Delay by Airline")
plt.ylabel("Delay in Minutes")
plt.show()

Cell 19: sns.scatterplot(data=df, x="departure_delay",
                y="arrival_delay", hue="airline")
plt.title("Departure Delay vs Arrival Delay")
plt.show()

Cell 21: daily = df.dropna(subset=["flight_date"]).groupby(
    "flight_date"
)["arrival_delay"].mean()

daily.plot(kind="line", marker="o")
plt.title("Average Arrival Delay Over Time")
plt.ylabel("Delay in Minutes")
plt.show()

Cell 23: df.groupby("airline")["cancelled"].sum().sort_values(
    ascending=False
).plot(kind="bar")
plt.title("Cancelled Flights by Airline")
plt.ylabel("Cancelled Flights")
plt.show()

Cell 25: reasons = df.loc[
    df["cancelled"] == 1, "cancellation_reason"
].dropna()

reasons = reasons[reasons.astype(str).str.strip() != ""]

if not reasons.empty:
    reasons.value_counts().plot(kind="bar")
    plt.title("Cancellation Reasons")
    plt.ylabel("Number of Flights")
    plt.show()
else:
    print("No cancellation reason data available.")


---

# 4. Streamlit Dashboard Analysis

## 4.1 Dashboard Overview

Application: `streamlit/app.py`

The dashboard presents flight information in an interactive format.

## 4.2 Dashboard Features Detected

- Interactive multi-select filters
- Flight date range filter
- KPI cards
- Interactive Plotly charts
- Filtered data download
- Delay relationship visualization
- Cancellation distribution
- Time-based trend analysis
- Route-level analysis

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
The cancellation rate in this dataset is 8.20%.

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

- `DATA = ROOT / "dataset" / "airline_flights_clean.csv"`
- `# 1. Countplot - Flights by Airline`
- `sns.countplot(data=df, x="airline", hue="airline", legend=False)`
- `plt.title("Flight Count by Airline")`
- `plt.xlabel("Airline")`
- `plt.savefig(OUTPUT / "01_flights_by_airline.png", dpi=150)`
- `# 2. Pie Chart - Cancellation Status`
- `kind="pie",`
- `plt.savefig(OUTPUT / "02_cancellation_pie.png", dpi=150)`
- `# 3. Bar Chart - Average Arrival Delay by Airline`
- `avg_delay = df.groupby("airline")["arrival_delay"].mean().sort_values(ascending=False)`
- `sns.barplot(x=avg_delay.index, y=avg_delay.values)`
- `plt.title("Average Arrival Delay by Airline")`
- `plt.savefig(OUTPUT / "03_average_delay_airline.png", dpi=150)`
- `# 4. Heatmap - Airline vs Origin Airport`
- `heatmap_data = df.pivot_table(`
- `index="airline",`
- `sns.heatmap(heatmap_data, annot=True, fmt=".1f", cmap="YlOrRd")`
- `plt.title("Average Arrival Delay: Airline vs Origin Airport")`
- `plt.savefig(OUTPUT / "04_delay_heatmap.png", dpi=150)`
- `# 5. Scatter Plot - Departure vs Arrival Delay`
- `sns.scatterplot(`
- `plt.savefig(OUTPUT / "05_delay_scatter.png", dpi=150)`
- `# 6. Line Chart - Daily Average Arrival Delay`
- `sns.lineplot(x=daily_delay.index, y=daily_delay.values, marker="o")`
- `plt.savefig(OUTPUT / "06_daily_delay_line.png", dpi=150)`
- `# 7. Countplot - Cancellation Reasons`
- `sns.countplot(data=cancelled_df, x="cancellation_reason",`
- `# 8. Bar Chart - Top 10 Delayed Routes`
- `sns.barplot(x=route_delay.values, y=route_delay.index)`

---

# 6. Airline Performance Insights

| airline   |   Flights |   Cancelled |   Avg_Departure_Delay |   Avg_Arrival_Delay |
|:----------|----------:|------------:|----------------------:|--------------------:|
| AA        |       200 |          18 |                 79.5  |               93.77 |
| AS        |       206 |          19 |                 87.43 |              100.06 |
| DL        |       198 |          19 |                 83.73 |               97.8  |
| UA        |       198 |           8 |                 80.2  |               93.57 |
| WN        |       198 |          18 |                 89.18 |              104.08 |

### Interpretation

The airline comparison helps identify differences in flight volume,
average delays and cancellation counts. Higher flight volume alone
does not mean poorer performance; delay averages and cancellation
rates should also be considered.

---

# 7. Route Analysis

| route     |   Flights |   Avg_Arrival_Delay |
|:----------|----------:|--------------------:|
| JFK → SEA |        30 |               90.64 |
| SEA → ORD |        29 |              100.35 |
| DEN → JFK |        25 |               79.35 |
| SFO → SEA |        24 |               87.87 |
| LAX → SFO |        24 |              111.09 |
| ATL → LAX |        23 |               94.4  |
| SEA → DEN |        23 |              103.09 |
| ORD → SEA |        23 |              116.78 |
| SFO → JFK |        23 |               88.41 |
| JFK → LAX |        22 |               85.05 |

### Interpretation

Route-level analysis helps identify journeys with higher traffic
and potential delay concerns. Routes with high average delays can
be investigated further using additional operational information.

---

# 8. Cancellation Analysis

| cancellation_reason   |   Flights |
|:----------------------|----------:|
| Airline               |        27 |
| Weather               |        19 |
| Security              |        19 |
| NAS                   |        17 |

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
