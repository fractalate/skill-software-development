# Inventory Model

The receiver normalizes each JSON envelope into one equipment update. The update
handler checks its identity, changes the current equipment value, submits the raw
envelope and changed values for recording, and informs dashboard connections.

```mermaid
flowchart LR
    Source --> Receiver
    Receiver --> Handler
    Handler --> History
    History --> Saved[(Database)]
    Saved --> Restore
    Restore --> Handler
    Handler --> Browser
    Browser --> Display
    Browser --> Reconnect
    Reconnect --> Restore
```

The handler recognizes duplicate envelopes by their delivery ID. Successfully
changed equipment values are saved alongside the raw envelope. When an
observation leaves the displayed value unchanged, only the raw envelope needs to
be saved. Startup reads the saved equipment values and resumes reception.

Recording is asynchronous, so it is independent of dashboard operation. The
recorder owns saving the submissions it accepts. Dashboard connections receive
the handler's latest values; reconnecting browsers reload saved values.

History keeps all original observations indefinitely. The current equipment
table contains queryable fields rather than source JSON. Retention is one
application setting. The transport token is the restart cursor for both sources.

Task order is to build the GateScan handler, extend it for StockPages, and then
add database restoration. This model does not require a general message bus.
