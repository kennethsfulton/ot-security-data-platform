-- Compare the source and staged tables.
-- Review results before approving cutover.

SELECT
    'source' AS table_name,
    count() AS physical_rows,
    uniqExact(uid) AS unique_uids
FROM ot_security.network_connections

UNION ALL

SELECT
    'staging' AS table_name,
    count() AS physical_rows,
    uniqExact(uid) AS unique_uids
FROM ot_security.network_connections_v2;


-- Expected logical records based on the new sorting key.

SELECT
    uniqExact(tuple(
        toDate(event_time),
        source_ip,
        destination_ip,
        event_time,
        uid
    )) AS expected_logical_rows
FROM ot_security.network_connections;


-- Actual logical records after deduplication.

SELECT
    count() AS actual_logical_rows,
    uniqExact(uid) AS unique_uids
FROM ot_security.network_connections_v2 FINAL;


-- Detect conflicting payloads sharing the same sorting key.
-- Investigate conflicts before approving cutover.

SELECT
    event_time,
    source_ip,
    destination_ip,
    uid,
    count() AS copies,
    uniqExact(tuple(
        source_port,
        destination_port,
        protocol,
        service,
        duration,
        source_bytes,
        destination_bytes,
        source_packets,
        destination_packets,
        connection_state,
        source_asset_id,
        destination_asset_id
    )) AS distinct_payloads
FROM ot_security.network_connections
GROUP BY
    event_time,
    source_ip,
    destination_ip,
    uid
HAVING distinct_payloads > 1;
