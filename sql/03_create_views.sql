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
