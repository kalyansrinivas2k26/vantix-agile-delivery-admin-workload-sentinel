# VANTIX Agile Delivery & Admin Workload Sentinel

> **Business outcome:** Prevent weak, duplicate, unsupported or unapproved Salesforce work from entering the delivery backlog while preserving an evidence-traceable human decision trail.

> **Portfolio Preview v0.1.1 — synthetic/demo evidence.** This repository does not claim production-scale validation, live backlog integration, external certification, external practitioner review or production readiness.

> ⚠️ **[Credential rotation/revocation is not evidenced; the security gate remains OPEN.](CREDENTIAL_ROTATION_REQUIRED.md)** The current public package is sanitized, but repository cleanliness is not proof of provider-side revocation.

[Audience Guide](docs/AUDIENCE_GUIDE.md) · [Plain-Language Summary](docs/PLAIN_LANGUAGE_SUMMARY.md) · [Evidence Boundaries](docs/EVIDENCE_PROVENANCE.md) · [Quality Scorecard — 94/100 internal](docs/QUALITY_SCORECARD.md)

## Recruiter-simple front door

### What it does

A governed n8n control chain converts Salesforce delivery intake into evidence-screened, backlog-ready work. Deterministic controls own validation, duplicate/related detection, Definition of Ready, priority/risk/workload calculations, AI-output validation, approval binding and idempotent persistence. AI is bounded to story drafting and critique. Human approval remains authoritative before backlog persistence.

### Architecture

```mermaid
flowchart LR
    I[Intake] --> V[Deterministic validation]
    V --> D[Duplicate / related detection]
    D --> R[Definition of Ready]
    R --> P[Priority / risk / workload]
    P --> A[Bounded AI story draft]
    A --> S[Deterministic story validator]
    S --> C[Independent AI critique]
    C --> G[Deterministic critique validator]
    G --> H[Human approval]
    H --> B[Idempotent backlog write]
    B --> Q[RAID + audit trail]
```

Post-delivery acceptance-criteria verification and scheduled Six Sigma measurement remain separate lifecycle branches rather than being forced into the synchronous intake path.

### Three validated results

1. The controlled positive path produced a governed story, safe critique, a required-identity-field approval (captured via a labelled demo reviewer identity, not an authenticated production user — see [Decision Rights](#decision-rights)), idempotent backlog write and completed audit trail.
2. The exact-duplicate scenario produced `isDuplicate=true`, `similarityScore=1` and `recordsEvaluated=1`, preventing the item from proceeding as new work.
3. Structural validation of the sanitized public workflow records **37 nodes and 34 connection edges**, with no dangling targets in the previously published validation evidence.

### One real failure found and fixed

During duplicate testing, `existingOpenItems` was initially dropped by normalization. The duplicate detector therefore evaluated zero comparison records and returned a false non-duplicate. The data contract was corrected so comparison data survives normalization and the duplicate/non-duplicate paths were re-exercised.

This is evidence of a defect discovered by testing, not a hypothetical risk.

### One honest limitation

Outcome-verification and Six Sigma lifecycle branches are present in the workflow, but their stronger evidence states must remain bounded to the tests actually published. The project does not claim production throughput, production backlog integration, production human-approval infrastructure, production-scale measurement maturity or real-customer business impact.

### Demo

A 60–90 second demo recording remains pending. The absence of the recording is disclosed rather than replaced with a simulated artifact.

## Decision rights

| Decision | Authority |
|---|---|
| Intake validity | Deterministic code |
| Duplicate / related classification | Deterministic similarity thresholds |
| Definition of Ready | Deterministic weighted checks |
| Priority / delivery risk / workload | Deterministic code |
| Story wording / clarification questions | Bounded AI |
| Story-output contract validity | Deterministic validator |
| Independent critique | Separate bounded AI call |
| Critique validity / routing safety | Deterministic validator |
| Approval | Human, or explicitly labelled demo simulation |
| Backlog persistence | Deterministic idempotent control |

## Evidence-safe positioning

This project is not positioned as a replacement for Jira, Salesforce DevOps Center, Copado or other delivery platforms. Its portfolio contribution is the explicit **governance control chain before persistence**: deterministic readiness and duplicate controls, bounded AI drafting, separate critique, deterministic response validation, an identity-field-bound approval gate and auditable persistence.

See [Competitive Positioning](docs/COMPETITIVE_POSITIONING.md).

## Security and responsible-AI boundary

- Public workflow export is sanitized.
- AI cannot approve work.
- AI cannot override deterministic priority/risk/readiness controls.
- AI critique receives bounded evidence rather than unrestricted operational authority.
- Invalid or adverse critique states fail closed before approval.
- A previously exposed development credential remains an open security gate until provider-side revocation/rotation evidence is supplied.
- Documented controls are not represented as executed adversarial-security proof.

See [Security Evidence Boundary](docs/SECURITY_EVIDENCE_BOUNDARY.md).

## Six Sigma boundary

The workflow contains a scheduled measurement branch with four declared defect opportunities per unit and a minimum-observation control-chart threshold. This repository must distinguish **measurement design** from **executed multi-record process evidence**. No Cpk or production capability claim is made here.

## Portfolio evidence status

**Already substantiated**
- governed intake-to-backlog positive path;
- duplicate regression and real defect correction;
- deterministic/AI/human decision separation;
- idempotent simulated persistence;
- correlation-linked RAID/audit evidence;
- sanitized public workflow;
- public release and CI activity.

**Not claimed as complete**
- real Jira/Azure DevOps/Salesforce backlog persistence;
- production human-approval infrastructure;
- full adversarial/security execution;
- production-scale Six Sigma history;
- real-customer outcome;
- external practitioner validation;
- final demo recording.


## Additional executed offline evidence

A new offline harness executes the **exact JavaScript stored in the public workflow JSON**. It currently passes **9/9** controlled tests covering:

- approval identity-field mismatch and missing-decider fail-closed behavior;
- rejection preventing backlog write;
- malformed story JSON;
- malformed critique JSON;
- valid and missing completion evidence;
- a 20-record Six Sigma measurement fixture.

This is deliberately labelled **offline exact-node-code execution**, not an n8n runtime run.

See [Offline Test Evidence](docs/OFFLINE_TEST_EVIDENCE.md) and the machine-readable [test results](evidence/offline-exact-node-test-results.json).

## Review path

1. [Plain-Language Summary](docs/PLAIN_LANGUAGE_SUMMARY.md)
2. [Audience Guide](docs/AUDIENCE_GUIDE.md)
3. [Evidence Provenance](docs/EVIDENCE_PROVENANCE.md)
4. [Architecture Verification](docs/ARCHITECTURE_VERIFICATION.md)
5. [Security Evidence Boundary](docs/SECURITY_EVIDENCE_BOUNDARY.md)
6. [PMP / PMI AI Governance Mapping](docs/PMP_AI_GOVERNANCE_MAPPING.md)
7. [Agile Traceability](docs/AGILE_TRACEABILITY.md)
8. [Competitive Positioning](docs/COMPETITIVE_POSITIONING.md)
9. [Quality Scorecard — 94/100 internal](docs/QUALITY_SCORECARD.md)
10. [GitHub About / Topics Action](GITHUB_ABOUT_ACTION.md)
11. Existing repository test catalogue, evidence index, defect register, threat model, release gates and evidence artifacts.

## Release position

**Portfolio Preview v0.1.1.** Architecture is not reopened by this documentation hardening. Freeze remains evidence-gated: public CI must remain green after merge, checksums must reconcile, and the live repository must be re-reviewed before final freeze.
