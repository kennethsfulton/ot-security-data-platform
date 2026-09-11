CREATE EXTENSION IF NOT EXISTS "uuid-ossp";


CREATE TABLE assets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    asset_name VARCHAR(255),
    asset_type VARCHAR(100) NOT NULL,

    vendor VARCHAR(255),
    model VARCHAR(255),

    criticality VARCHAR(50),

    description TEXT,

    first_seen TIMESTAMPTZ,
    last_seen TIMESTAMPTZ,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE network_interfaces (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    asset_id UUID NOT NULL
        REFERENCES assets(id)
        ON DELETE CASCADE,

    ip_address INET,
    mac_address MACADDR,

    hostname VARCHAR(255),

    interface_name VARCHAR(255),

    first_seen TIMESTAMPTZ,
    last_seen TIMESTAMPTZ,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE services (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    asset_id UUID NOT NULL
        REFERENCES assets(id)
        ON DELETE CASCADE,

    port INTEGER NOT NULL,

    protocol VARCHAR(20) NOT NULL,

    service_name VARCHAR(255),

    product VARCHAR(255),

    version VARCHAR(255),

    first_seen TIMESTAMPTZ,
    last_seen TIMESTAMPTZ,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT valid_port
        CHECK (port >= 0 AND port <= 65535)
);


CREATE TABLE asset_observations (
    id BIGSERIAL PRIMARY KEY,

    asset_id UUID NOT NULL
        REFERENCES assets(id)
        ON DELETE CASCADE,

    observed_at TIMESTAMPTZ NOT NULL,

    observation_type VARCHAR(100) NOT NULL,

    source VARCHAR(100) NOT NULL,

    metadata JSONB,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE INDEX idx_network_interfaces_asset
    ON network_interfaces(asset_id);

CREATE INDEX idx_network_interfaces_ip
    ON network_interfaces(ip_address);

CREATE INDEX idx_services_asset
    ON services(asset_id);

CREATE INDEX idx_services_port
    ON services(port);

CREATE INDEX idx_asset_observations_asset
    ON asset_observations(asset_id);

CREATE INDEX idx_asset_observations_time
    ON asset_observations(observed_at);
