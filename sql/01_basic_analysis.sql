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
