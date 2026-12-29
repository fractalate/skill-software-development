# Inventory Intent

The dashboard helps warehouse operators find the latest observed location and
availability of equipment. It supports both GateScan and StockPages. The first
implementation may use one source while preserving a workable model for both.

Within each source, an observation with a lower equipment revision must not
replace knowledge established by a higher revision. Successfully stored revision
knowledge must preserve that rule after restart; unsaved knowledge can be lost.
Equal visible values do not imply equal source revisions. The dashboard reports
what this installation observed; it cannot guarantee a source's current state
during a connection gap.

An operator wants the complete original source observations retained indefinitely
for later investigation. Dashboard operation continues during ordinary recording
failure, with the resulting recovery limits reported. Expected source outages do
not invalidate unrelated equipment state.

Exact resource capacities, startup waits, and delivery mechanisms are open
implementation choices. They must support the intended behavior under sustained
load and when an optional effect stops making progress.
