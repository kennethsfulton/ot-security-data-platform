INSERT INTO services (
    asset_id,
    port,
    protocol,
    service_name
)
SELECT
    id,
    502,
    'tcp',
    'modbus'
FROM assets
WHERE asset_name = 'PLC-001';


INSERT INTO services (
    asset_id,
    port,
    protocol,
    service_name
)
SELECT
    id,
    44818,
    'tcp',
    'ethernet-ip'
FROM assets
WHERE asset_name = 'PLC-002';


INSERT INTO services (
    asset_id,
    port,
    protocol,
    service_name
)
SELECT
    id,
    443,
    'tcp',
    'https'
FROM assets
WHERE asset_name = 'SCADA-001';
