INSERT INTO network_interfaces (
    asset_id,
    ip_address,
    mac_address,
    hostname,
    interface_name
)
SELECT
    id,
    '10.10.20.10',
    '00:11:22:33:44:10',
    'plc-001',
    'eth0'
FROM assets
WHERE asset_name = 'PLC-001';


INSERT INTO network_interfaces (
    asset_id,
    ip_address,
    mac_address,
    hostname,
    interface_name
)
SELECT
    id,
    '10.10.20.11',
    '00:11:22:33:44:11',
    'plc-002',
    'eth0'
FROM assets
WHERE asset_name = 'PLC-002';


INSERT INTO network_interfaces (
    asset_id,
    ip_address,
    mac_address,
    hostname,
    interface_name
)
SELECT
    id,
    '10.10.20.20',
    '00:11:22:33:44:20',
    'scada-001',
    'eth0'
FROM assets
WHERE asset_name = 'SCADA-001';


INSERT INTO network_interfaces (
    asset_id,
    ip_address,
    mac_address,
    hostname,
    interface_name
)
SELECT
    id,
    '10.10.20.30',
    '00:11:22:33:44:30',
    'hmi-001',
    'eth0'
FROM assets
WHERE asset_name = 'HMI-001';
