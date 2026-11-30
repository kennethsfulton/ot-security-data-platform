-- Rollback requires explicit operator approval.
--
-- Stop all telemetry writers before execution.
--
-- WARNING:
-- Only perform this rollback directly if no new
-- writes have occurred since migration cutover.
--
-- Otherwise, reconcile post-migration records
-- before restoring the legacy table.

EXCHANGE TABLES
    ot_security.network_connections
AND
    ot_security.network_connections_legacy;
