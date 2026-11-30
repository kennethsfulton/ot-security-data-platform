SELECT
    service,
    count() AS connections,
    uniq(source_ip) AS source_assets,
    uniq(destination_ip) AS destination_assets
FROM ot_security.network_connections FINAL
WHERE
    service IN (
        'modbus',
        'dnp3',
        'bacnet',
        's7comm'
    )
GROUP BY service
ORDER BY connections DESC;
