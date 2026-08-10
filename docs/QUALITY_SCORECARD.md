# Internal Quality Scorecard — Project 2

This is an internal documented rubric, not an external certification or percentage-complete claim.

| Dimension | Weight | Score | Evidence-based rationale |
|---|---:|---:|---|
| Business problem & value | 12 | 11 | Clear operational defect-prevention problem and decision outcome; real customer/adoption impact is not yet evidenced |
| Unique decision & portfolio separation | 8 | 8 | Dated comparison set plus clear separation from Flow Integrity and downstream outcome-assurance projects |
| Architecture & control design | 12 | 12 | 37-node / 34-edge public workflow plus executable graph invariants demonstrate layered deterministic, AI, critique, human and persistence controls |
| Genuine bounded agency | 10 | 10 | AI drafts/critiques only; it cannot own deterministic scores, approval or persistence. Demo identity assurance is a security limitation, not evidence of extra AI agency |
| Security / privacy / responsible AI | 12 | 10 | Malformed story/critique and approval identity-field failures are now executed offline against exact node code; provider-side rotation/revocation of the previously exposed Gemini credential is not evidenced — see `../CREDENTIAL_ROTATION_REQUIRED.md` — and provider/n8n adversarial security evidence remains open |
| Six Sigma / measurement | 10 | 9 | Exact Node 07 code passed a controlled 20-record fixture: 20 units, 80 opportunities, 3 defects, DPMO 37,500 and threshold eligibility; n8n scheduled execution and real process-history stability remain unproven |
| PMP alignment | 8 | 8 | Risk, authority, traceability, change control, accountability and benefits mapping are explicit |
| Agile evidence | 6 | 6 | DoR/refinement/backlog authority separation plus a real duplicate defect correction are demonstrated |
| Testing / failure resilience | 12 | 11 | Existing positive/duplicate/regression evidence is supplemented by 9/9 exact-node offline tests; provider/network/n8n runtime adversarial coverage remains incomplete |
| Documentation / traceability / GitHub reproducibility | 6 | 6 | Link checking, checksums, graph invariants, machine-readable test evidence, source workflow and reviewer routing are executable and reproducible |
| Executive communication / demo clarity | 4 | 3 | Strong front door and evidence routing; real 60–90 second demo remains pending |
| **Total** | **100** | **94** | **Evidence-backed Portfolio Preview score. The remaining six points require evidence that documentation alone cannot create.** |

## Score history

- **92:** initial remediation estimate.
- **90:** independent review correctly reduced the score after approval wording was found stronger than the demo identity evidence and credential rotation remained unconfirmed.
- **94:** this round corrects the category logic and adds new executed evidence:
  - bounded agency returns to 10/10 because identity assurance does not change AI authority;
  - security rises to 10/12 after exact-node malformed-output and identity-field fail-closed tests;
  - Six Sigma rises to 9/10 after exact Node 07 execution over a controlled 20-record measurement fixture;
  - testing rises to 11/12 after 9/9 exact-node offline tests.

No point is awarded for an n8n run that did not occur, credential rotation/revocation that is not evidenced, a demo that is not recorded, or business impact that is not evidenced.

## Remaining six points

- **1 — Business value:** genuine substantiated adoption/outcome evidence.
- **2 — Security/responsible AI:** close the unresolved Gemini rotation/revocation gate with provider-side evidence (see `../CREDENTIAL_ROTATION_REQUIRED.md`) plus stronger provider/n8n adversarial-security execution.
- **1 — Six Sigma:** governed n8n/process-history evidence beyond an offline fixture; statistical stability/capability must still not be assumed.
- **1 — Testing/resilience:** provider/network/n8n runtime failure-path execution.
- **1 — Executive communication:** real 60–90 second demo.

## Gate rule

A score never overrides a release/freeze gate. After merge, the exact live commit must pass GitHub Actions and checksum/link/graph/test validation before freeze.
