# Requirements Traceability Matrix

| Requirement | Implementation | Evidence |
|---|---|---|
| Validate intake | Node 01 + `IF: Schema Valid?` | E-006 |
| Detect duplicate/related work | Node 02 + `IF: Is Duplicate?` | DEF-001 regression |
| Score readiness | Node 03 + DoR switch | S-003, E-006 |
| Score priority/risk/workload | Node 04 | E-001, E-006 |
| Bound story generation | Story AI + deterministic validator | E-001 |
| Independently critique story | Prepare Critique + AI Critique + validator | E-002, S-004, S-005 |
| Require human approval | Prepare Approval + Mock Approval + Gate + IF | E-003, E-004 |
| Persist idempotently | Backlog Write | E-005 |
| Preserve RAID/audit evidence | Node 08 | E-006 |
| Separate delivery verification | Node 06 lifecycle branch | S-006, architecture |
| Separate scheduled measurement | Node 07 scheduled branch | architecture, Six Sigma doc |
| Sanitize public export | Environment-backed key + validation | structural/security validation |
