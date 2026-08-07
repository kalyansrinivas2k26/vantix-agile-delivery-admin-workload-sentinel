# Interview Guide

## Why deterministic controls before AI?

Duplicate detection, readiness, risk, priority and workload should be reproducible. AI contributes language and critique but cannot silently redefine operational facts.

## Why a separate critique model call?

Generation and evidence challenge are separated. The critique cannot persist work, and its output is independently validated before human review.

## Why Mock Human Approval?

The earlier Wait/webhook design added portfolio-demo dependency. Mock Human Approval demonstrates the approval contract while keeping deterministic validation. A production implementation would use authenticated reviewer identity and real approval infrastructure.

## What real defect was found?

Normalization originally discarded duplicate-comparison fixture data, causing a false non-duplicate. The data contract was corrected and duplicate/non-duplicate paths were re-exercised.

## Biggest current gap?

The focused adversarial/provider-failure matrix remains incomplete, and the previously exposed provider credential must be rotated. These limitations are published rather than hidden.
