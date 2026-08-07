# Security Threat Model

OWASP-aligned risk lenses are used as a review checklist, not as a certification claim.

| Risk lens | Applicability | Control | Evidence / remaining gap |
|---|---|---|---|
| Prompt injection | Applicable | Evidence-bound prompts, deterministic upstream facts, AI cannot persist | Architecture present; dedicated adversarial execution OPEN |
| Insecure output handling | Applicable | Story and critique parsed/validated before routing | E-001, E-002 |
| Sensitive-information disclosure | Applicable | Sanitized public export, env-backed provider key, secret scan | Security scan PASS; old key rotation still required |
| Excessive agency | Applicable | AI drafts/critiques only; human approval required | E-004, E-005 |
| Improper authorization | Applicable | Approval request, intake and story identity bound | E-004 |
| Provider availability | Applicable | Fail-closed intent and validator boundaries | Timeout execution OPEN |
| Auditability | Applicable | Run/correlation IDs, RAID and audit trail | E-006 |

## Public repository controls

- workflow inactive on import;
- no embedded provider-key pattern;
- no obsolete Wait node;
- no dangling connection targets;
- secret scan in CI;
- prohibited-claim scan in CI;
- checksum ledger verified in CI.

## Residual risk

No penetration test, production IAM validation, real approval authentication or comprehensive adversarial suite is claimed.
