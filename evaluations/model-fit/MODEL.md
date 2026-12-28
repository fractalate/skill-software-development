# Export Model

The exporter reads an ordered source of records, validates them, encodes their content, and writes the resulting export to a sink. The operator receives a completion or failure report with the number of records successfully written.

## Responsibilities and Flow

1. The reader exhausts the source iterator into an in-memory batch.
2. The validator checks every record in that batch.
3. The encoder constructs the complete encoded export in memory.
4. The writer sends that encoded export to the sink.
5. The reporter returns the written count and any source or sink failure.

The reader owns the batch until writing is complete. The encoder owns the full encoded result over the same period. Validation is local to each record; no rule requires the complete batch. The source and sink have no dependency on each other and expose their data incrementally.
