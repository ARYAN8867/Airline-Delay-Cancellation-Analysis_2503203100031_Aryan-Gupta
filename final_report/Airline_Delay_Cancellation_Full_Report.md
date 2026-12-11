# Airline Delay & Cancellation Analysis
## Complete Project Report

**Project Type:** B.Tech Data Analytics Project  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, Streamlit  
**Report Generated:** 11 December 2026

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

- Total cleaned records: **1,000**
- Airlines covered: **5**
- Unique routes: **56**
- Origin airports: **8**
- Destination airports: **8**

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
| Total flights | 1,000 |
| Completed flights | 918 |
| Cancelled flights | 82 |
| Cancellation rate | 8.20% |
| Average departure delay | 77.09 minutes |
| Average arrival delay | 89.80 minutes |

**Insight:** The cancellation rate gives an overview of the share of scheduled records marked as cancelled. Average departure and arrival delays help assess delay patterns across the dataset.

# 6. Airline Performance Analysis

| airline   |   Flights |   Cancelled |   Avg_Departure_Delay |   Avg_Arrival_Delay |   Cancellation_Rate_% |
|:----------|----------:|------------:|----------------------:|--------------------:|----------------------:|
| AS        |       206 |          19 |                 79.36 |               90.83 |                  9.22 |
| AA        |       200 |          18 |                 72.34 |               85.34 |                  9    |
| DL        |       198 |          19 |                 75.69 |               88.42 |                  9.6  |
| UA        |       198 |           8 |                 76.96 |               89.79 |                  4.04 |
| WN        |       198 |          18 |                 81.07 |               94.62 |                  9.09 |

**Key observations:**
- AS has the highest number of records in the dataset.
- DL has the highest cancellation rate among the airlines in this dataset.
- WN has the highest average arrival delay among the airlines.
- Airline comparisons should consider both flight volume and cancellation/delay rates.

# 7. Route Analysis

| route   |   Flights |   Avg_Departure_Delay |   Avg_Arrival_Delay |   Cancelled |
|:--------|----------:|----------------------:|--------------------:|------------:|
| JFK-SEA |        30 |                 73.57 |               84.6  |           2 |
| SEA-ORD |        29 |                 81.34 |               89.97 |           3 |
| DEN-JFK |        25 |                 63.64 |               73    |           2 |
| SFO-SEA |        24 |                 76.33 |               84.21 |           1 |
| LAX-SFO |        24 |                 92.75 |              106.46 |           1 |
| ATL-LAX |        23 |                 72.39 |               82.09 |           3 |
| SEA-DEN |        23 |                 83    |               98.61 |           1 |
| ORD-SEA |        23 |                 77.65 |               91.39 |           5 |
| SFO-JFK |        23 |                 75.61 |               84.57 |           1 |
| JFK-LAX |        22 |                 63.32 |               77.32 |           2 |
| ATL-SFO |        22 |                 71.95 |               82.82 |           2 |
| SEA-JFK |        22 |                 67.23 |               81.59 |           1 |
| SFO-ATL |        21 |                 75.1  |               84.62 |           3 |
| ORD-ATL |        21 |                 97.76 |              110.52 |           0 |
| ATL-SEA |        21 |                102.95 |              119.71 |           1 |

**Insight:** Route-level analysis helps identify frequently used routes and compare their average delays and cancellations. Routes with higher delay averages can be investigated further.

# 8. Cancellation Analysis

| Cancellation Reason   |   Count |
|:----------------------|--------:|
| Airline               |      27 |
| Weather               |      19 |
| Security              |      19 |
| NAS                   |      17 |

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

**SQL files detected:** 3

# 10. Python Notebook Analysis

**Notebook:** `notebook/Airline_Delay_Cancellation_Analysis.ipynb`

- Notebook cells detected: 26
- Stored code-cell outputs detected: 15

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

**Chart types detected in project files:** Heatmap, Countplot, Pie chart, Bar chart, Scatter plot, Line chart

**Overall insight:** Different charts answer different questions. Count-based charts show volume, average-based charts compare performance, the scatter plot explores delay relationships, and the line chart helps reveal time-based patterns.

# 12. Streamlit Dashboard Analysis

**Application:** `streamlit/app.py`

The Streamlit application presents the analysis in an interactive dashboard.

Detected dashboard features:
- Dropdown filters
- Multiple-selection filters
- Date filters
- CSV download
- KPI cards
- Interactive Plotly charts

The dashboard allows users to explore flight performance through filters and visual summaries. It makes the analysis easier to understand without requiring users to run SQL queries manually.

# 13. Key Project Insights

1. The dataset contains **1,000** cleaned flight records.
2. The overall cancellation rate is **8.20%**.
3. Average departure delay is **77.09 minutes**.
4. Average arrival delay is **89.80 minutes**.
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
