# Audience Guide

| Reviewer | Open first | Verify | Close-the-tab condition |
|---|---|---|---|
| Recruiter — 15 sec | `README.md` | Business outcome, three results, failure found/fixed, limitation | Cannot tell what problem is solved or what actually ran |
| Hiring manager — 60 sec | README → architecture | Deterministic → AI → critique → human approval chain | AI appears to approve or persist work autonomously |
| Salesforce architect | workflow JSON + architecture docs | Salesforce-oriented intake controls are platform-aware but do not invent deployment authority | Workflow claims unsupported Salesforce writes |
| n8n engineer | public workflow JSON | Fail-closed branches, validators, approval gate and persistence path are node-traceable | README diagram does not match the workflow |
| Scrum Master / Agile lead | `AGILE_TRACEABILITY.md` | Ready/refine/approve/backlog boundaries preserve human delivery authority | AI assigns authoritative story points or sprint commitment |
| PMP reviewer | `PMP_AI_GOVERNANCE_MAPPING.md` | decision authority, risk, stakeholders, benefits and change control are explicit | PMI language is used as endorsement rather than mapping |
| Six Sigma reviewer | existing methodology + scorecard | defect/opportunity model is separated from unexecuted measurement maturity | DPMO/control-chart language implies process capability without evidence |
| AI-governance reviewer | `SECURITY_EVIDENCE_BOUNDARY.md` | documented vs executed controls are separate | prompt/security controls are described as tested when they are not |
| Security reviewer | root `SECURITY.md` + existing threat model | credential history, fail-closed output controls, least-data principle | credential rotation is asserted without evidence |
| Engineering reviewer | evidence index + defect register | defect→fix→regression evidence is traceable | evidence links are dead or self-referential |
| Executive | `PLAIN_LANGUAGE_SUMMARY.md` | outcome and limitation are understandable without n8n knowledge | claims rely on architecture jargon rather than decision evidence |

If only one minute is available, read the README and evidence index. If deciding whether to trust the project, read the defect register and scorecard before the executive presentation.
