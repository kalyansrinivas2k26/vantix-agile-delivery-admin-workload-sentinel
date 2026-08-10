# Portfolio Flagship Linking Gap — Action Required in a Different Repository

This file documents a finding from independent review that **cannot be fixed inside this package**, because the file that needs to change lives in a different repository: `kalyansrinivas2k26/viridian-agentic-process-excellence-suite`.

## Finding

As of this review, `viridian-agentic-process-excellence-suite/README.md`'s portfolio project table still lists:

```
| 02 — PMP Risk Radar | Salesforce release notes contain noise... | ... | Planned |
```

This is stale on two counts:
1. **The name is wrong.** This project's actual current identity is "VANTIX Agile Delivery & Admin Workload Sentinel," not "PMP Risk Radar."
2. **The status is wrong.** This repository (`vantix-agile-delivery-admin-workload-sentinel`) is live, has a published Portfolio Preview v0.1.1 and prior successful public Actions evidence; after this remediation the final merged commit must be re-verified green before freeze.

## Why this matters

A recruiter or hiring manager starting from the flagship portfolio repo (the most likely entry point) has no way to discover this project. The "recruiter-simple front door" principle this whole portfolio is built on breaks at the one place it matters most — the top-level table that's supposed to route people to each project.

## Exact correction needed (in the other repository)

In `viridian-agentic-process-excellence-suite/README.md`, change:

```
| 02 — PMP Risk Radar | Salesforce release notes contain noise that is difficult to map to an org's actual customizations | Judges whether a release change creates a real org-specific risk and drafts a RAID response | Planned |
```

to something like:

```
| [02 — Agile Delivery & Admin Workload Sentinel](https://github.com/kalyansrinivas2k26/vantix-agile-delivery-admin-workload-sentinel) | Weak, duplicate, unsupported or unapproved Salesforce work enters the delivery backlog without a governed decision trail | Deterministic readiness/duplicate/risk controls, bounded AI story drafting and critique, human approval before persistence | **Validated Portfolio Preview v0.1.1** |
```

(Match the exact phrasing/status label already used for Project 1 in that same table for consistency.)

## Who should make this change

Whichever LLM or process maintains `viridian-agentic-process-excellence-suite` — this note exists so that context isn't lost between repositories. If you (the LLM reading this) don't have access to that repository in this session, flag this back to the owner explicitly rather than letting it silently drop.
