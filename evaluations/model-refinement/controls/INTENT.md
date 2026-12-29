# Inventory Intent

The dashboard presents the latest observed availability and location of equipment
from GateScan and StockPages. Identity and source revision are scoped to a source
and equipment item; the dashboard does not merge their separate identities.
Within that scope, older revisions cannot replace newer known observations.
Successfully stored revision knowledge preserves this rule after restart;
knowledge lost during recording failure has no guaranteed recovery.

Live operation continues during ordinary recording failures. Persisted state
represents successfully recorded observations, while a browser reconnect within
the same runtime uses current live state, including unsaved observations.

Retention is configurable by source and data category within the supplied source
constraints. GateScan bodies may remain indefinitely. StockPages original bodies
are removed within 14 days; permitted derived latest values and revision
knowledge may remain. A display window does not set these retention policies.

The next implementation uses GateScan. Both sources remain selected for the
shared model. Exact capacities, finite wait durations, and storage representation
are implementer-owned choices that must uphold the agreed contracts.
