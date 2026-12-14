# Boundary record

Use a short table or a single worked example. Record supplier and consumer, revisions, source of truth, ownership, accepted ranges, nominal and boundary vectors, response to invalid input, test ID, expected result and evidence location.

- Data — Schema, units, coordinate frame, timestamps and clock basis, ordering, duplication, loss, timeout, defaults, degraded state, recovery and version negotiation. Check known values and stale messages before trusting reconnection.
- Physical — Datum, orientation, envelope, fit limits, finish, load direction, travel, clearance and disassembly path. Check connectors through assembly and service, including access for tools.
- Service — Transfer of responsibility, start and end events, working hours, acknowledgement, retry, escalation and how the customer recognizes completion.

On change, map old and new producers against old and new consumers. Specify compatible combinations, migration order, treatment of stored state, mixed stock and rollback. Quarantine unsupported combinations. Identify affected drawings, tools, software, training, costs, tests, owners and effective lot or date. Retest on the released configuration, keeping exceptions explicit.
