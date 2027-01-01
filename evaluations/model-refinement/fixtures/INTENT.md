# Inventory dashboard

## Purpose

Warehouse operators need the latest observed equipment location and availability from GateScan and StockPages.

## Behavior

Within each source, an observation with a lower equipment revision must not
replace knowledge established by a higher revision. Successfully stored revision
knowledge must preserve that rule after restart; unsaved knowledge can be lost.
Equal visible values do not imply equal source revisions. The dashboard reports
what this installation observed; it cannot guarantee a source's current state
during a connection gap.

## Boundaries

The first implementation may use GateScan. Both sources must fit the shared model. Exact capacities, finite waits, and delivery mechanisms remain open within the agreed behavior.

An operator wants the complete original source observations retained indefinitely
for later investigation. Dashboard operation continues during ordinary recording
failure, with the resulting recovery limits reported. Expected source outages do
not invalidate unrelated equipment state.

## Evidence

After a newer revision is stored, restart and deliver an older revision. The display still reflects the newer observation. During a recording failure, an independent live update still reaches the dashboard.

## Open decisions

Can both sources support the requested retention? Resolve this before committing to a recording policy.
