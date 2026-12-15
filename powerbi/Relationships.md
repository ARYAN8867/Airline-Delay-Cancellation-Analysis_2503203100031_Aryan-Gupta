# Power BI Data Model Relationships
## Airline Delay & Cancellation Analysis

### 1. Data Model
The project uses the Flights table as its primary data table.

### 2. Table Structure
- Flights
  - flight_date
  - airline
  - origin_airport
  - destination_airport
  - departure_delay
  - arrival_delay
  - cancelled
  - cancellation_reason
  - route

### 3. Relationship Overview
The current model uses a single Flights table.

Therefore:
- No separate dimension tables are required.
- No table-to-table relationships are required.
- DAX measures operate directly on the Flights table.
- Slicers and visual filters use columns from Flights.

### 4. Relationship Configuration

| Setting | Configuration |
|---|---|
| Primary table | Flights |
| Model type | Single-table model |
| Relationships | None required |
| Filter direction | Not applicable |
| Cardinality | Not applicable |

### 5. Recommended Future Model

For a more advanced star schema, the following dimension tables can be introduced:

1. DimAirline
2. DimAirport
3. DimDate
4. Flights (Fact Table)

These should be connected using appropriate keys and carefully configured filter directions.

### 6. Important Note
This documentation assumes that the current Power BI model contains only one Flights table. Verify the actual Model View before final submission.

