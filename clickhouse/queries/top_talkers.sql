SELECT
    source_ip,
    count() AS connections,
    sum(source_bytes) AS bytes_sent,
    sum(destination_bytes) AS bytes_received
FROM ot_security.network_connections FINAL
GROUP BY source_ip
ORDER BY connections DESC
LIMIT 20;

