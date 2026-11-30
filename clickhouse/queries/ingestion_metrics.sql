-- 1. Physical storage metrics
SELECT
    count() AS physical_rows,
    uniqExact(uid) AS unique_uids
FROM ot_security.network_connections;


-- 2. Logical telemetry metrics
SELECT
    count() AS logical_events,
    uniqExact(uid) AS unique_uids,
    min(event_time) AS first_event,
    max(event_time) AS last_event,
    min(ingestion_time) AS earliest_retained_ingestion,
    max(ingestion_time) AS latest_retained_ingestion,
    round(avg(duration), 4) AS avg_connection_duration,
    sum(source_bytes + destination_bytes) AS total_bytes
FROM ot_security.network_connections FINAL;


-- 3. Pending physical duplicates
SELECT
    p.physical_rows,
    l.logical_rows,
    toInt64(p.physical_rows) -
        toInt64(l.logical_rows) AS pending_duplicates,
    round(
        100.0 * pending_duplicates
        / nullIf(p.physical_rows, 0),
        2
    ) AS duplicate_percentage
FROM
(
    SELECT count() AS physical_rows
    FROM ot_security.network_connections
) AS p
CROSS JOIN
(
    SELECT count() AS logical_rows
    FROM ot_security.network_connections FINAL
) AS l;


-- 4. Events by protocol
SELECT
    protocol,
    count() AS event_count,
    round(
        100.0 * count() / sum(count()) OVER (),
        2
    ) AS percentage
FROM ot_security.network_connections FINAL
GROUP BY protocol
ORDER BY event_count DESC;


-- 5. Events by event minute
SELECT
    toStartOfMinute(event_time) AS event_minute,
    count() AS event_count
FROM ot_security.network_connections FINAL
GROUP BY event_minute
ORDER BY event_minute DESC
LIMIT 15;


-- 6. Top communicating source IPs
SELECT
    toString(source_ip) AS source_ip,
    count() AS connection_count,
    sum(source_bytes) AS bytes_sent
FROM ot_security.network_connections FINAL
GROUP BY source_ip
ORDER BY connection_count DESC
LIMIT 10;
