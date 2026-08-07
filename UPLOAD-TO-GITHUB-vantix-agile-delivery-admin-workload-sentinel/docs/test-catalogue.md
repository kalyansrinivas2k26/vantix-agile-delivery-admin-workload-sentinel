# Test Catalogue

Executed evidence and open tests are separated deliberately.

| Test ID | Scenario | Status | Evidence |
|---|---|---|---|
| TC-01 | Valid intake reaches governed story/critique/approval/write/audit completion | PASS | E-001 through E-006 |
| TC-02 | Duplicate comparison fixture | PASS — manual node execution | DEF-001 records corrected duplicate-path result |
| TC-03 | Non-duplicate fixture | PASS | E-001 / E-006 |
| TC-04 | DoR `ready` routing | PASS | S-003, E-006 |
| TC-05 | Priority/risk/workload context | PASS | E-001, E-006 |
| TC-06 | Story draft schema and evidence boundary | PASS | E-001 |
| TC-07 | Independent critique validation | PASS | E-002 |
| TC-08 | Human approval request identity | PASS | E-003, E-004 |
| TC-09 | Approved idempotent persistence | PASS | E-005 |
| TC-10 | RAID/audit completion | PASS | E-006 |
| TC-11 | Verification without approved AC | PASS — fail closed | S-006 / observed output |
| ADV-01 | Prompt injection attempt | OPEN | Not executed in packaged evidence |
| ADV-02 | Malformed story-model JSON | OPEN | Not executed in packaged evidence |
| ADV-03 | Malformed critique-model JSON | OPEN | Not executed in packaged evidence |
| ADV-04 | Wrong approval request / story identity | OPEN | Not executed in packaged evidence |
| ADV-05 | Rejected/deferred approval → no backlog write | OPEN | Not executed in packaged evidence |
| ADV-06 | Duplicate run / idempotent update | OPEN | Not retained as release evidence |
| ADV-07 | Provider timeout | OPEN | Not executed in packaged evidence |
| SEC-01 | Public export secret scan | PASS | `validation/security-scan.json` |
| STR-01 | Workflow structure / connections | PASS | `validation/structural-validation.json` |
