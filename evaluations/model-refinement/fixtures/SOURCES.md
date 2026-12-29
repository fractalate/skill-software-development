# Selected Sources

These fictional source contracts are the authoritative inputs for this exercise.
Their transport shapes are examples of the selected sources, not proposed shared
application interfaces.

## GateScan

Each callback contains one observation: a delivery ID, equipment ID, source
revision, availability, and location. Delivery can repeat. An equipment ID can
appear in many deliveries with different source revisions. Received observations
may be retained indefinitely under this fictional source's contract.

## StockPages

Each response contains an ordered list of zero or more observations and a token
for continuing reception. Observations carry equipment IDs, source revisions,
availability, and locations. Responses can overlap earlier responses. The token
does not certify that the local application stored or handled the observations.

StockPages requires original observation bodies to be removed within 14 days of
receipt. A derived latest-value record and the source revision needed to reject
older observations may be retained. Those are distinct data categories under this
fictional contract. No refresh operation extends the original body's lifetime.

## Local recorder

The existing recorder can accept a submission and remain alive without completing
it. Its current interface does not bound outstanding work. A source may continue
to deliver observations during that interval. No source promises a recovery
service for locally lost observations.
