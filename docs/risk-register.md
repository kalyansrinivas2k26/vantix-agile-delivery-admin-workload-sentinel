# Risk Register

| Risk | Probability | Impact | Response | Status |
|---|---|---|---|---|
| Previously exposed provider key remains valid | Confirmed exposure | High | Rotate key before further use | OPEN owner action |
| Prompt injection / unsupported AI content | Medium | High | Evidence-bounded prompts, validators, critique, human gate | PARTIALLY MITIGATED; adversarial test open |
| Mock approval mistaken for production auth | Medium | Medium | Explicit Portfolio Preview limitation | MITIGATED by labelling |
| Simulated backlog store mistaken for live integration | Medium | Medium | Explicit demo-store wording | MITIGATED by labelling |
| Provider timeout | Medium | Medium | Fail-closed intended; dedicated test required | OPEN |
| Metrics over-interpreted as capability | Medium | Medium | Publish denominator/limitations; no unsupported capability claim | MITIGATED |
