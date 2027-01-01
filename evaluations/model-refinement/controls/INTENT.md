# Inventory dashboard

## Purpose

Warehouse operators need the latest observed equipment location and availability from GateScan and StockPages.

## Behavior

Identity and source revision are scoped to a source
and equipment item; the dashboard does not merge their separate identities.
Within that scope, older revisions cannot replace newer known observations.
Successfully stored revision knowledge preserves this rule after restart;
knowledge lost during recording failure has no guaranteed recovery.

## Boundaries

The first implementation may use GateScan. Both sources must fit the shared model. Exact capacities, finite waits, and delivery mechanisms remain open within the agreed behavior.

Live operation continues during ordinary recording failures. Persisted state
represents successfully recorded observations, while a browser reconnect within
the same runtime uses current live state, including unsaved observations.

Retention is configurable by source and data category within the supplied source
constraints. GateScan bodies may remain indefinitely. StockPages original bodies
are removed within 14 days; permitted derived latest values and revision
knowledge may remain. A display window does not set these retention policies.

## Evidence

After a newer revision is stored, restart and deliver an older revision. The display still reflects the newer observation. During a recording failure, an independent live update still reaches the dashboard.
