# Causal Product Rollout Engine: Mock Results Readout

## 1) Scenario Table

| Case | Primary Lift (Search initiation / user-day) | Primary p-value | Retention Delta | Accidental Tap Delta | Decision |
|---|---:|---:|---:|---:|---|
| A | +1.3% | 0.01 | -0.06 pp | +0.10 pp | Ship |
| B | +0.7% | 0.02 | +0.03 pp | +0.04 pp | Iterate |
| C | +1.4% | 0.01 | -0.31 pp | +0.05 pp | No Ship |

## 2) Decision Rationale
- **Case A -> Ship**: Clears practical lift threshold, is statistically significant, and both guardrails pass.
- **Case B -> Iterate**: Positive and significant, but below practical-value threshold (+1.0%); continue optimization.
- **Case C -> No Ship**: Primary win is invalidated by retention guardrail breach.

## 3) Segment Heterogeneity Example
If overall effect is positive but:
- Power-search users: strong lift, guardrails pass.
- Casual users: low lift and retention guardrail fails.

Then decision is **targeted rollout**, not full rollout.

## 4) Interview-Grade Takeaway
Model or experiment success is not defined by one metric. Launch decisions must satisfy:
- Causal validity.
- Practical effect size.
- Product-health guardrails.
- Segment-level harm checks.
