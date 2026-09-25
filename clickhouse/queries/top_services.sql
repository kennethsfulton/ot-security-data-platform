SELECT
    service,
    destination_port,
    count() AS connections
FROM ot_security.network_connections
GROUP BY
    service,
    destination_port
ORDER BY connections DESC
LIMIT 20;
