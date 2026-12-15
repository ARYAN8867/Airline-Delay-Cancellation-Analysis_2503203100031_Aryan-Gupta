**AIRLINE DELAY &\
CANCELLATION ANALYSIS**

**POWER BI DASHBOARD REPORT**

*B.Tech Data Analytics Project*

Submitted by: Aryan Gupta

Programme: B.Tech -- Electronics and Communication Engineering (AI)

Institution: ABES Engineering College, Ghaziabad

Academic Year: 2026--2027

# Executive Summary

This report documents the Power BI dashboard developed for the Airline
Delay & Cancellation Analysis project. The dashboard explores flight
volume, cancellation patterns, airline performance, airport activity,
route-level delays, and changes over time. It converts flight records
into interactive visual summaries for comparison and exploratory
analysis. Screenshot spaces are provided for the three completed Power
BI pages.

# 1. Introduction

Flight delays and cancellations affect passengers, airline operations,
airport planning, and schedule reliability. Analysing flight records can
reveal patterns in airline performance, route delays, airport activity,
and cancellation reasons. This project uses an interactive Power BI
dashboard to explore these patterns.

# 2. Project Objectives

- Measure total flight activity and distinguish completed and cancelled
  flights.

- Compare departure and arrival delays across airlines.

- Identify routes with comparatively high average departure delays.

- Examine cancellation patterns by reason, airline, and origin airport.

- Study monthly flight and cancellation trends.

- Allow interactive exploration using airline, airport, and date
  slicers.

# 3. Dataset Overview

The analysis uses flight-level records with the following fields:

  -----------------------------------------------------------------------
  **Field**                           **Description**
  ----------------------------------- -----------------------------------
  flight_date                         Date on which the flight was
                                      recorded.

  airline                             Airline operating the flight.

  origin_airport                      Airport from which the flight
                                      departs.

  destination_airport                 Airport at which the flight
                                      arrives.

  departure_delay                     Departure delay value, represented
                                      in minutes.

  arrival_delay                       Arrival delay value, represented in
                                      minutes.

  cancelled                           Cancellation indicator: 1 =
                                      cancelled; 0 = not cancelled.

  cancellation_reason                 Recorded reason for cancellation,
                                      where available.

  route                               Flight route represented using
                                      origin and destination airports.
  -----------------------------------------------------------------------

Enter the final row count and date range from the exact cleaned CSV
loaded into Power BI. Final KPI values should be copied from the
refreshed report.

# 4. Tools and Technologies

  -----------------------------------------------------------------------
  **Tool**                            **Role**
  ----------------------------------- -----------------------------------
  Python                              Dataset generation, cleaning, and
                                      preparation.

  CSV                                 Storage and exchange format for
                                      flight records.

  SQLite                              Relational storage and SQL-based
                                      analysis in the project workflow.

  Power BI Desktop                    Data modelling, DAX calculations,
                                      visuals, slicers, and report
                                      export.

  Microsoft Word                      Project documentation.
  -----------------------------------------------------------------------

# 5. Data Preparation and Methodology

1.  Load the cleaned flight CSV into Power BI.

2.  Check column names and data types, especially flight_date,
    departure_delay, arrival_delay, and cancelled.

3.  Create a Flight Status calculated column to label records as
    Cancelled or Completed.

4.  Create or reuse DAX measures for flight totals, cancelled flights,
    completed flights, cancellation rate, and average delays.

5.  Build visuals using airline, route, airport, date, and cancellation
    fields.

6.  Add slicers and test their interactions with the visuals.

7.  Review titles, labels, units, number formats, and filters before
    exporting.

# 6. Power BI Dashboard Structure

The report is organised into three pages, each with a separate
analytical purpose.

## 6.1 Page 1 -- Executive Overview

This page provides a high-level summary of flight activity, flight
status, and airline delay performance.

  -----------------------------------------------------------------------
  **Visual**                          **Purpose**
  ----------------------------------- -----------------------------------
  KPI cards                           Summarise the main flight and
                                      cancellation indicators.

  Total Flights by Airline            Compare flight volume across
                                      airlines.

  Count of Flight Status              Show completed and cancelled flight
                                      distribution.

  Average Departure Delay by Airline  Compare average departure delay
                                      across airlines.

  Average Arrival Delay by Airline    Compare average arrival delay
                                      across airlines.

  Cancelled Flights by Airline        Compare cancellation counts across
                                      airlines.
  -----------------------------------------------------------------------

+----------------------------------------------------------------------+
| ![](media/image1.png){width="6.9in" height="4.791666666666667in"}    |
+:====================================================================:+

![](media/image2.png){width="6.9in" height="1.7083333333333333in"}

## 6.2 Page 2 -- Route & Delay Analysis

This page focuses on route-level and airport-level activity, monthly
flight patterns, cancellation reasons, and delay relationships.

  -----------------------------------------------------------------------
  **Visual**                          **Purpose**
  ----------------------------------- -----------------------------------
  Top 10 Most Delayed Routes          Highlights routes with the highest
                                      average departure delay in the
                                      current filter context.

  Monthly Flight Trends               Shows how flight counts change over
                                      time.

  Flights Cancelled by Reason         Displays the distribution of
                                      recorded cancellation reasons.

  Departure Delay vs Arrival Delay    Uses a scatter chart to examine the
                                      relationship between the two delay
                                      measures.

  Total Flights by Origin Airport     Compares flight volume by departure
                                      airport.

  Slicers                             Airline, origin airport, and
                                      destination airport filters.
  -----------------------------------------------------------------------

+----------------------------------------------------------------------+
| ![](media/image3.png){width="6.9in" height="5.372916666666667in"}    |
+:====================================================================:+

![](media/image4.png){width="6.9in" height="3.4166666666666665in"}

## 6.3 Page 3 -- Advanced Analysis & Insights

This page contains four KPI cards, four graphs, and four slicers, as
selected for the project.

  -----------------------------------------------------------------------
  **Component**                       **Content / Purpose**
  ----------------------------------- -----------------------------------
  KPI Card 1                          Cancellation Rate.

  KPI Card 2                          Average Departure Delay.

  KPI Card 3                          Average Arrival Delay.

  KPI Card 4                          Total Completed Flights.

  Graph 1                             Cancellation Rate by Airline.

  Graph 2                             Monthly Cancellation Trends.

  Graph 3                             Top 10 Routes by Average Departure
                                      Delay.

  Graph 4                             Cancelled Flights by Origin
                                      Airport.

  Slicers                             Airline, Origin Airport,
                                      Destination Airport, and Flight
                                      Date.
  -----------------------------------------------------------------------

+----------------------------------------------------------------------+
| ![](media/image5.png){width="6.9in" height="5.3694444444444445in"}   |
+:====================================================================:+

![](media/image6.png){width="6.9in" height="2.9375in"}

# 7. DAX Logic and Calculations

The dashboard uses DAX calculated columns and measures. The examples
below describe the logic; use the exact final measure names from the
Power BI model.

## 7.1 Flight Status Calculated Column

Flight Status =\
IF(\
\'airline_flights_clean\'\[cancelled\] = 1,\
\"Cancelled\",\
\"Completed\"\
)

This calculated column labels each record as Cancelled when cancelled
equals 1; otherwise, it labels the record as Completed.

## 7.2 Cancellation Rate

Cancellation Rate =\
DIVIDE(\
SUM(\'airline_flights_clean\'\[cancelled\]),\
COUNTROWS(\'airline_flights_clean\'),\
0\
)

Format the result as a percentage in Power BI. If the existing measure
multiplies the result by 100, display it as a numeric percentage instead
of applying percentage formatting again.

## 7.3 Average Delay Measures

Average Departure Delay =\
AVERAGE(\'airline_flights_clean\'\[departure_delay\])\
\
Average Arrival Delay =\
AVERAGE(\'airline_flights_clean\'\[arrival_delay\])

These measures calculate average delay values within the current filter
context.

# 8. Dashboard Interactivity

Slicers allow users to filter the report by airline, origin airport,
destination airport, and flight date. Their interactions should be
tested to ensure that the intended KPI cards and charts respond
correctly.

- Confirm that each slicer filters the intended visuals.

- Use Edit interactions to review cross-filtering behaviour.

- Use minutes consistently for delay values.

- Use percentage formatting for cancellation rate and count formatting
  for flight totals.

- Exclude blank cancellation reasons when analysing the distribution of
  known cancellation reasons.

# 9. Key Analytical Questions

- Which airline has the highest and lowest flight volume?

- Which airline has the highest average departure or arrival delay?

- Which routes have the highest average departure delays?

- Which cancellation reason accounts for the largest share of recorded
  cancellations?

- How do cancellation counts change month to month?

- Which origin airport has the largest number of cancelled flights?

- Does a higher departure delay generally correspond to a higher arrival
  delay?

# 10. Findings and Insights

Complete this section after checking the final Power BI values. Do not
enter assumed values.

  -----------------------------------------------------------------------
  **Area**                            **Finding to enter from the
                                      dashboard**
  ----------------------------------- -----------------------------------
  Airline performance                 Name the airline with the highest
                                      average departure and arrival
                                      delay.

  Route analysis                      Record the top delayed route(s) and
                                      average delay values.

  Cancellation reasons                Identify the most common recorded
                                      cancellation reason and its share.

  Monthly trend                       Describe months with relatively
                                      higher and lower cancellation
                                      counts.

  Airport analysis                    Identify the origin airport with
                                      the highest cancellation count.

  Delay relationship                  Describe the pattern visible in the
                                      scatter chart.
  -----------------------------------------------------------------------

# 11. Limitations

- The analysis is limited to the fields and records available in the
  project dataset.

- Results depend on the accuracy and completeness of the recorded delay
  and cancellation fields.

- A missing cancellation reason should not be interpreted as a specific
  cause.

- Average delay values can be influenced by unusually high or low
  records.

- The dashboard describes patterns in the data and does not establish
  the causes of delays or cancellations.

# 12. Conclusion

The Power BI dashboard combines flight volume, airline performance,
route delays, airport activity, and cancellation patterns in an
interactive report. Its three-page structure separates executive
monitoring from route and delay exploration and advanced cancellation
analysis. KPI cards, charts, DAX calculations, and slicers make the
dataset easier to explore. Final conclusions should be based on the
values visible in the refreshed dashboard.

# 13. Future Scope

- Add larger and more recent flight datasets for broader comparisons.

- Include scheduled and actual timestamps if available.

- Add weather, aircraft, and airport congestion information for deeper
  analysis.

- Develop forecasting models for delay and cancellation risk.

- Publish the report through Power BI Service with suitable access
  controls.

# Appendix -- Final Values to Verify

  -----------------------------------------------------------------------
  **Metric**                          **Final Power BI value**
  ----------------------------------- -----------------------------------
  Total Flights                       \[Enter value\]

  Cancelled Flights                   \[Enter value\]

  Completed Flights                   \[Enter value\]

  Cancellation Rate                   \[Enter value\]

  Average Departure Delay             \[Enter value\]

  Average Arrival Delay               \[Enter value\]

  Cleaned dataset row count           \[Enter value\]

  Dataset date range                  \[Enter start and end dates\]
  -----------------------------------------------------------------------
