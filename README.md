# VANTIX Agile Delivery & Admin Workload Sentinel

Prevents weak, duplicate, unsupported, or unapproved Salesforce work from entering the delivery backlog while preserving an evidence-traceable human decision trail.

> **Portfolio Preview v0.1.1 — synthetic/demo evidence.** This repository does not claim production-scale validation, live backlog integration, external certification, or production readiness.

## Architecture at a glance

```mermaid
flowchart LR
    I[Intake] --> V[Deterministic validation]
    V --> D[Duplicate / related-work detection]
    D --> R[Definition of Ready]
    R --> P[Priority / risk / workload scoring]
    P --> A[Bounded AI story draft]
    A --> S[Schema validation]
    S --> C[Independent AI critique]
    C --> G[Critique validation]
    G --> H[Human approval]
    H --> B[Idempotent backlog write]
    B --> Q[RAID + audit trail]
```

Post-delivery acceptance-criteria verification and scheduled Six Sigma measurement are intentionally separate lifecycle branches rather than being forced into the synchronous intake path.

## Validated results

| Result | Evidence |
|---|---|
| Story draft passed the governed validator in the controlled positive-path scenario. | [`E-001`](evidence/json/E-001-story-draft-validation.json) |
| Independent critique passed deterministic validation and was safe to route to human review. | [`E-002`](evidence/json/E-002-independent-critique-validation.json) |
| Human approval was identity-bound to the approval request, intake and story before persistence. | [`E-004`](evidence/json/E-004-human-approval-gate.json) |
| Idempotent demo backlog persistence created the governed backlog record. | [`E-005`](evidence/json/E-005-idempotent-backlog-write.json) |
| RAID entries, run/correlation IDs, audit events and final completion status were generated. | [`E-006`](evidence/json/E-006-raid-audit-completion.json) |
| Public workflow validation: 37 nodes, 34 connection edges, zero dangling targets, no embedded secret pattern, Mock Human Approval present and obsolete Wait node absent. | [`validation/structural-validation.json`](validation/structural-validation.json) |

## Failure found and fixed

During duplicate testing, `existingOpenItems` was initially dropped by the normalization stage, causing the duplicate detector to evaluate zero comparison records and return a false non-duplicate. The data contract was corrected so comparison data survives normalization, and duplicate and non-duplicate paths were then exercised. See [`docs/defect-register.md`](docs/defect-register.md).

## Governance design

- Deterministic controls own validation, duplicate detection, readiness, priority/risk/workload calculations and persistence rules.
- AI is bounded to story drafting and independent critique.
- AI output is parsed and validated before it can advance.
- Human approval is required before backlog persistence.
- Backlog writes are idempotent in the portfolio store.
- RAID and audit evidence preserve the decision trail.
- The public workflow is sanitized and inactive on import.

## What this does not prove

The packaged evidence does not prove production-scale throughput, real Jira/Azure DevOps/Salesforce backlog persistence, authenticated production human-approval infrastructure, comprehensive adversarial coverage, real-customer business impact, or external practitioner validation. The previously exposed Gemini credential from an archived development export must be rotated before any further use.

## Evidence and reviewer journey

- **15 seconds:** this README
- **5 minutes:** [`docs/executive-brief.md`](docs/executive-brief.md), [`reports/executive-dashboard.html`](reports/executive-dashboard.html)
- **30 minutes:** [`docs/test-catalogue.md`](docs/test-catalogue.md), [`docs/security-threat-model.md`](docs/security-threat-model.md), [`docs/requirements-traceability.md`](docs/requirements-traceability.md), workflow and evidence folders
- **Demo:** recording pending; script in [`docs/demo-script.md`](docs/demo-script.md)

## Repository map

- `workflows/` — sanitized inactive n8n export
- `prompts/` — bounded AI prompt references
- `evidence/` — synthetic execution outputs and screenshots
- `docs/` — architecture, governance, measurement, security and traceability
- `reports/` — executive HTML dashboard
- `validation/` — structural, documentation, wording and secret-scan results
- `standards/` — governing documentation standard

## Release position

**Portfolio Preview v0.1.1.** Tier advancement is evidence-gated. See [`docs/final-signoff-gates.md`](docs/final-signoff-gates.md).
