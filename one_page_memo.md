# One-Page Memo: Search Icon Repositioning Rollout Recommendation

## Decision
**Recommend targeted rollout, not full rollout.**

## Business Question
Should repositioning the Search icon be shipped broadly, and if not, where should it be deployed?

## Experiment Setup
- User-level randomized experiment, 50/50 split, 14-day runtime.
- Intent-to-Treat analysis on active users (>=1 session in prior 7 days).
- Primary metric: Search initiation rate per user-day.
- Guardrails: 7-day retention and accidental search-tap rate.

## Pre-Registered Success Criteria
- Primary lift >= +1.0% relative and statistically significant.
- Retention not worse than -0.2 pp.
- Accidental search taps not worse than +0.3 pp.

## Readout Summary
- Overall outcomes can appear positive while masking segment harm.
- Segment analysis (defined pre-treatment) indicates:
  - Power-search users: meaningful lift, guardrails acceptable.
  - Casual-search users: weak lift and retention risk.

## Recommendation
1. Ship to power-search users only.
2. Do not ship to casual-search users.
3. Redesign for casual segment and rerun experiment.

## Risk Management
- Keep holdout in shipped segment to verify effect durability.
- Monitor retention and accidental taps weekly.
- Pre-commit rollback criteria if guardrails degrade.

## Why This Decision Is Defensible
This recommendation balances causal lift with product safety, avoids one-metric optimization, and limits exposure to segment-specific harm.
