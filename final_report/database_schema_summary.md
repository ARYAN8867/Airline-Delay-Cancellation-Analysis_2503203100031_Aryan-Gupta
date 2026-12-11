# Database Schema Summary

## Table: flights

|   cid | name                | type    |   notnull | dflt_value   |   pk |
|------:|:--------------------|:--------|----------:|:-------------|-----:|
|     0 | flight_date         | TEXT    |         0 |              |    0 |
|     1 | airline             | TEXT    |         0 |              |    0 |
|     2 | origin_airport      | TEXT    |         0 |              |    0 |
|     3 | destination_airport | TEXT    |         0 |              |    0 |
|     4 | departure_delay     | REAL    |         0 |              |    0 |
|     5 | arrival_delay       | REAL    |         0 |              |    0 |
|     6 | cancelled           | INTEGER |         0 |              |    0 |
|     7 | cancellation_reason | TEXT    |         0 |              |    0 |
|     8 | route               | TEXT    |         0 |              |    0 |

## Table: airlines

|   cid | name         | type    |   notnull | dflt_value   |   pk |
|------:|:-------------|:--------|----------:|:-------------|-----:|
|     0 | airline_id   | INTEGER |         0 |              |    1 |
|     1 | airline_code | TEXT    |         1 |              |    0 |

## Table: sqlite_sequence

|   cid | name   | type   |   notnull | dflt_value   |   pk |
|------:|:-------|:-------|----------:|:-------------|-----:|
|     0 | name   |        |         0 |              |    0 |
|     1 | seq    |        |         0 |              |    0 |

## Table: airports

|   cid | name         | type    |   notnull | dflt_value   |   pk |
|------:|:-------------|:--------|----------:|:-------------|-----:|
|     0 | airport_id   | INTEGER |         0 |              |    1 |
|     1 | airport_code | TEXT    |         1 |              |    0 |

## Table: cancellation_reasons

|   cid | name        | type    |   notnull | dflt_value   |   pk |
|------:|:------------|:--------|----------:|:-------------|-----:|
|     0 | reason_id   | INTEGER |         0 |              |    1 |
|     1 | reason_name | TEXT    |         1 |              |    0 |

## Table: fact_flights

|   cid | name                   | type    |   notnull | dflt_value   |   pk |
|------:|:-----------------------|:--------|----------:|:-------------|-----:|
|     0 | flight_id              | INTEGER |         0 |              |    1 |
|     1 | flight_date            | TEXT    |         1 |              |    0 |
|     2 | airline_id             | INTEGER |         1 |              |    0 |
|     3 | origin_airport_id      | INTEGER |         1 |              |    0 |
|     4 | destination_airport_id | INTEGER |         1 |              |    0 |
|     5 | departure_delay        | REAL    |         0 |              |    0 |
|     6 | arrival_delay          | REAL    |         0 |              |    0 |
|     7 | cancelled              | INTEGER |         1 |              |    0 |
|     8 | cancellation_reason_id | INTEGER |         0 |              |    0 |
|     9 | route                  | TEXT    |         0 |              |    0 |