INSERT INTO assets (
    asset_name,
    asset_type,
    vendor,
    model,
    criticality,
    description
)
VALUES
(
    'PLC-001',
    'PLC',
    'Siemens',
    'S7-1500',
    'high',
    'Primary process control PLC'
),
(
    'PLC-002',
    'PLC',
    'Rockwell Automation',
    'ControlLogix',
    'high',
    'Secondary process control PLC'
),
(
    'SCADA-001',
    'SCADA Server',
    'Microsoft',
    'Windows Server',
    'critical',
    'Primary SCADA management server'
),
(
    'HMI-001',
    'HMI',
    'Siemens',
    'Comfort Panel',
    'medium',
    'Operator interface'
);
