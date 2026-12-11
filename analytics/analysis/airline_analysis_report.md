# Airline Delay & Cancellation Analysis
## Data Analytics Project — Analysis Report

### 1. Project Overview

This project analyzes airline flight operations using Python, Pandas,
SQLite, Matplotlib, Seaborn and Streamlit.

The objective is to understand flight delays, cancellations,
airline performance and route-level patterns.

### 2. Dataset Overview

| Metric | Result |
|---|---:|
| Total flight records | 1000 |
| Completed flights | 918 |
| Cancelled flights | 82 |
| Cancellation rate | 8.20% |
| Number of airlines | 5 |
| Date range | 2025-01-01 to 2025-12-31 |
| Duplicate records | 0 |

### 3. Delay Analysis

| Metric | Average Delay |
|---|---:|
| Departure delay | 83.98 minutes |
| Arrival delay | 97.82 minutes |

These values represent the averages in the analyzed dataset.

### 4. Airline Performance

| airline   |   total_flights |   avg_departure_delay |   avg_arrival_delay |   cancelled_flights |
|:----------|----------------:|----------------------:|--------------------:|--------------------:|
| AS        |             206 |                 87.43 |              100.06 |                  19 |
| AA        |             200 |                 79.5  |               93.77 |                  18 |
| DL        |             198 |                 83.73 |               97.8  |                  19 |
| UA        |             198 |                 80.2  |               93.57 |                   8 |
| WN        |             198 |                 89.18 |              104.08 |                  18 |

### 5. Route Analysis

Top 10 routes by average arrival delay:

| route   |   total_flights |   avg_arrival_delay |   cancelled_flights |
|:--------|----------------:|--------------------:|--------------------:|
| ORD-SFO |               6 |              149.67 |                   0 |
| DEN-DFW |              17 |              133.47 |                   2 |
| ATL-SEA |              21 |              125.7  |                   1 |
| SEA-LAX |              18 |              124.56 |                   2 |
| LAX-JFK |              17 |              124.27 |                   2 |
| DFW-DEN |              15 |              120.27 |                   0 |
| ORD-JFK |              16 |              118.69 |                   3 |
| ORD-SEA |              23 |              116.78 |                   5 |
| DFW-ORD |              18 |              116.31 |                   2 |
| SFO-DEN |              13 |              112.62 |                   0 |

### 6. Cancellation Analysis

Cancellation reasons:

| cancellation_reason   |   Cancelled Flights |
|:----------------------|--------------------:|
| Airline               |                  27 |
| Weather               |                  19 |
| Security              |                  19 |
| NAS                   |                  17 |

### 7. Data Quality

Missing values by column:

- flight_date: 0
- airline: 0
- origin_airport: 0
- destination_airport: 0
- departure_delay: 82
- arrival_delay: 82
- cancelled: 0
- cancellation_reason: 918
- route: 0

Total duplicate records: 0

### 8. Key Findings

- AS has the highest number of flights in this dataset.
- WN has the highest average departure delay.
- AS has the highest number of cancellations.
- Route ORD-SFO has the highest average arrival delay.
- The most common cancellation reason is Airline.

### 9. Business Recommendations

1. Monitor airlines with higher average departure delays.
2. Investigate routes with consistently higher arrival delays.
3. Study the major reasons behind flight cancellations.
4. Improve operational planning using historical flight patterns.
5. Monitor cancellation rates and delay trends regularly.

### 10. Conclusion

The project uses data analytics to evaluate flight operations,
identify delay patterns and understand cancellation trends.

The findings are based on 1000 flight records in the available database.
They should not automatically be generalized to all airline operations.

---
**Tools Used:** Python, Pandas, SQLite, Matplotlib, Seaborn, Streamlit.
