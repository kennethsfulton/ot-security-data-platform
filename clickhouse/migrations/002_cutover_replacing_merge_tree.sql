-- Execute only after successful validation
-- and explicit operator approval.
--
-- All telemetry writers must remain stopped.

EXCHANGE TABLES
    ot_security.network_connections
AND
    ot_security.network_connections_v2;

RENAME TABLE
    ot_security.network_connections_v2
TO
    ot_security.network_connections_legacy;
