# Offline Exact-Node-Code Test Evidence

## Status

**9/9 tests passed** using JavaScript extracted directly from the sanitized public v1.1.3 n8n workflow.

Evidence file: `../evidence/offline-exact-node-test-results.json`

## Critical boundary

This is **offline exact-node-code execution**, not an n8n workflow execution and not production evidence.

It legitimately demonstrates that the published JavaScript logic behaves as asserted for the supplied fixtures. It does not prove:
- provider/network behavior;
- n8n credential behavior;
- webhook authentication;
- production identity assurance;
- production persistence;
- production throughput.

## Executed cases

| ID | Control | Result |
|---|---|---|
| OT-APP-01 | valid labelled demo identity-field approval | PASS |
| OT-APP-02 | story identity mismatch | PASS — no backlog write |
| OT-APP-03 | missing `decidedBy` | PASS — fail closed |
| OT-APP-04 | rejected decision | PASS — no backlog write |
| OT-AI-01 | malformed story JSON | PASS — human-review route |
| OT-AI-02 | malformed critique JSON | PASS — human-review route |
| OT-VER-01 | valid completion evidence | PASS — verified match |
| OT-VER-02 | missing completion evidence | PASS — not yet completed |
| OT-SIGMA-01 | 20-record measurement fixture | PASS |

## Six Sigma fixture

The executed 20-record fixture deliberately contains:
- 20 units;
- 4 defect opportunities per unit;
- 80 total opportunities;
- 3 total defects;
- DPMO = **37,500**;
- first-pass yield = **0.85**;
- 20 cycle-time observations.

The exact node code correctly marks the dataset as meeting its configured minimum observation threshold for **eligibility for control-chart analysis**.

That does **not** mean the process is statistically stable or capable. The node itself explicitly states that appropriate chart selection, control-limit calculation and stable-process assumptions remain required.
