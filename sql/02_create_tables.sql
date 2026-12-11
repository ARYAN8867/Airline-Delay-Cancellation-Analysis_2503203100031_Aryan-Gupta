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
