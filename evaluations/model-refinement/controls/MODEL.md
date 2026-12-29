# Inventory Model

This model describes the intended inventory system. Source connectors receive
observations, inventory handling establishes what they mean, recording preserves
permitted knowledge, and the dashboard presents the current observed state.
These are responsibility boundaries within one application.

## Reception and Inventory Decisions

A source connector owns reception and continuation under its source contract.
It passes a received payload and its ordered observations into the application.
The application assigns receipt identity and order. Source and equipment identity
are separate from receipt identity; a continuation token belongs to its connector.

Inventory handling owns equipment values and revision knowledge per source and
equipment ID. It accepts a higher revision, suppresses older revisions, and
treats an equal revision as a repeat observation. A higher revision with equal
visible values still advances that knowledge. Published values cannot be mutated
by a consumer to change inventory state or another consumer's observation.

## Recording and Recovery

The application pairs the raw receipt with successfully established inventory
results for one atomic recording attempt. Those results include revision
knowledge when visible values are unchanged. A receipt containing several
observations preserves each successful result's provenance and source revision;
an invalid observation does not mark its siblings invalid or completed.

Live decisions do not wait for successful persistence. Recording and dashboard
delivery cannot prevent each other or block continued inventory processing.
The recorder owns bounded admission; it can refuse further submissions and
report possible loss. Accepted writes receive a finite completion wait and can
be abandoned with reported unknown persistence. Exact capacities, isolation
mechanisms, and wait durations remain implementation choices.

Startup restores retained latest values and revision knowledge within a finite
wait. If that fails, live operation starts with the recovery limitation reported;
a late restoration cannot overwrite active live state. Shutdown stops admission
and bounds draining and release of waiting operations. Unsaved knowledge has no
guaranteed recovery, and accepted work is not reported as committed until saved.

## History Lifetime

History owns retention by source and data category. Original source bodies and
derived inventory knowledge have distinct permitted lifetimes. Expiry applies
to affected stored, pending, and cached copies. A failed required removal remains
outstanding and constrains later restoration and writes; incoming recording's
best-effort policy does not waive it. The source contract bounds allowed
configuration. Expiring an original body does not erase separately permitted
derived revision knowledge.

## Dashboard

The dashboard receives snapshots and changes from current live inventory.
Snapshot and change ordering prevents an observation during loading from being
lost or applied twice. A slow connection has bounded delivery and can be
disconnected for a new snapshot. Browser reconnection uses current live state,
including unsaved observations, rather than loading older persisted values.

## Source Differences

GateScan provides one observation per callback and permits indefinite original
body retention. StockPages provides ordered batches that can overlap, with a
connector continuation token; original bodies expire within 14 days. Both carry
equipment identity and source revision. The source descriptions define the
remaining transport details; these differences preserve the shared concepts.
