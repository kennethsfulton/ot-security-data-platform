
-- 1. Overall ingestion metrics
SELECT
    count() AS total_events,
    uniqExact(uid) AS unique_connections,
    min(event_time) AS first_event,
    max(event_time) AS last_event,
    min(ingestion_time) AS first_ingested,
    max(ingestion_time) AS last_ingested,
    round(avg(duration), 4) AS avg_connection_duration,
    sum(source_bytes + destination_bytes) AS total_bytes
FROM ot_security.network_connections;


-- 2. Events by protocol
SELECT
    protocol,
    count() AS event_count,
    round(100.0 * count() / sum(count()) OVER (), 2) AS percentage
FROM ot_security.network_connections
GROUP BY protocol
ORDER BY event_count DESC;


-- 3. Events by ingestion minute
SELECT
    toStartOfMinute(ingestion_time) AS ingestion_minute,
    count() AS events_ingested
FROM ot_security.network_connections
GROUP BY ingestion_minute
ORDER BY ingestion_minute DESC
LIMIT 15;


-- 4. Top communicating source IPs
SELECT
    toString(source_ip) AS source_ip,
    count() AS connection_count,
    sum(source_bytes) AS bytes_sent
FROM ot_security.network_connections
GROUP BY source_ip
ORDER BY connection_count DESC
LIMIT 10;
