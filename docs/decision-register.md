# Decision Register

| ID | Decision | Rationale | Trade-off |
|---|---|---|---|
| ADR-01 | Deterministic controls precede AI | Core delivery facts and scores must be reproducible | More explicit rule code |
| ADR-02 | Separate story drafting and critique roles | Avoid direct generation-to-approval pattern | Additional model call |
| ADR-03 | Human approval before persistence | Preserve accountable authority | Adds review latency |
| ADR-04 | Idempotent backlog write | Prevent duplicate side effects on re-run | Stable identity required |
| ADR-05 | Mock approval in Portfolio Preview | Reproducible demo without webhook wait dependency | Not production reviewer authentication |
| ADR-06 | Post-delivery verification remains separate | Delivery evidence exists later than intake | Separate trigger/input needed |
| ADR-07 | Six Sigma rollup remains scheduled | Measurement operates over a population/window | Separate aggregation lifecycle |
| ADR-08 | Public workflow uses environment-backed provider key | Prevent embedded secret publication | Environment setup needed before execution |
