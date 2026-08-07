# Architecture

## Decision owned

**Should this Salesforce delivery request become governed backlog work, and under what human-approved conditions?**

## MECE issue tree

```text
Should the request become backlog work?
├── Intake integrity
│   ├── Required fields valid?
│   ├── Source/identity/timestamp valid?
│   └── Evidence fields structurally valid?
├── Work quality
│   ├── Duplicate or related work?
│   ├── Definition of Ready met?
│   └── Priority/risk/workload deterministically scored?
├── AI governance
│   ├── Draft schema-valid and evidence-bound?
│   ├── Independent critique schema-valid?
│   └── Unsupported content preserved for review?
└── Authority and side effects
    ├── Human approval identity-bound?
    ├── Persistence idempotent?
    └── RAID/audit evidence recorded?
```

## Three lifecycle paths

### Path A — intake to backlog

Manual/demo intake → normalization → schema gate → duplicate/related-work detection → DoR → priority/risk/workload → bounded story draft → deterministic draft validation → independent critique → deterministic critique validation → human approval → idempotent backlog write → RAID/audit completion.

### Path B — post-delivery verification

`06: Verify Completed Work Against Acceptance Criteria` is intentionally decoupled. Completion evidence exists after delivery, not during intake. A test with no valid approved acceptance criteria correctly failed closed rather than claiming successful verification.

### Path C — scheduled measurement

`07: Six Sigma Measurement Rollup` is scheduled because measurement operates over a population/window rather than one synchronous transaction.

## Decision authority

| Layer | Authority |
|---|---|
| Deterministic code | Validation, routing facts, scores, idempotency |
| Story AI | Draft language only |
| Critique AI | Evidence challenge/recommendation only |
| Human reviewer | Approve / modify / reject / defer |
| Persistence control | Side effect only after valid approval |
| Audit/RAID | Traceability; no approval authority |

## Fail-closed principle

Malformed, unsupported, low-confidence or identity-mismatched outputs must stop or route to human resolution rather than silently advancing.
