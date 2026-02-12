# Causal Product Rollout Engine: Decision Policy (Pre-Registered)

## 1) Policy Purpose
This policy defines **Ship / Iterate / No Ship** outcomes before observing experiment results to avoid hindsight bias.

## 2) Inputs
- Primary metric effect size and significance.
- Guardrail deltas for:
  - 7-day retention.
  - Accidental search-tap rate.

## 3) Policy Rules
### Ship
Ship if all conditions hold:
- Primary metric lift >= **+1.0% relative**.
- Primary effect is statistically significant at pre-registered alpha.
- 7-day retention delta >= **-0.2 percentage points**.
- Accidental search-tap delta <= **+0.3 percentage points**.

### Iterate
Iterate if all conditions hold:
- Primary metric lift is between **+0.3% and < +1.0% relative**.
- Primary effect is statistically significant.
- Both guardrails remain within limits.

### No Ship
No ship if any condition holds:
- Primary metric lift <= **+0.3% relative**.
- Primary effect is not statistically significant.
- Any guardrail breaches threshold.

## 4) Priority of Rules
- Guardrail failures are hard stops.
- A strong primary metric does not override a guardrail breach.

## 5) Segment Rollout Clause
If overall result is positive but a pre-registered segment fails guardrails:
- Do not full-ship.
- Consider targeted rollout only to passing segments.
- Maintain holdout within shipped segment for durability checks.
