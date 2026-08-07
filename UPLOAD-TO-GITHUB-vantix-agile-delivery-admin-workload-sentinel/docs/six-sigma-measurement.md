# Six Sigma Measurement Discipline

## Process unit

One processed delivery-intake record.

## Defined defect opportunities

The measurement design currently defines four opportunities per unit:

- D1 — human rejection;
- D2 — completed work verified as mismatching approved acceptance criteria;
- D3 — modified approval with explicit rework flag;
- D4 — duplicate missed before review.

`OPPORTUNITIES_PER_UNIT = 4`.

## Measurement definitions

A published DPMO, Sigma level or capability value requires an explicit population, defect definition, observation window, numerator, denominator and validated data source. No production capability claim is made from the synthetic evidence in this repository.

## Control-chart eligibility

The rollup design requires at least 20 cycle-time observations before control-chart eligibility is declared.

## DMAIC framing

- **Define:** prevent low-quality or unauthorised work entering the backlog.
- **Measure:** readiness, defects, cycle-time and approved/rework outcomes using explicit denominators.
- **Analyze:** preserve defect reasons, duplicate evidence and RAID factors.
- **Improve:** route incomplete work earlier, constrain AI content and bind human approval.
- **Control:** scheduled rollup, regression catalogue, versioned controls and audit evidence.
