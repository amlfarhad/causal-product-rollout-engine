# Causal Product Rollout Engine: Heterogeneity Plan

## 1) Why Heterogeneity Matters
Average treatment effect can hide winners and losers. A safe rollout requires checking who benefits and who is harmed.

## 2) Pre-Treatment Segment Definitions
Segments are defined **before experiment start** using historical behavior:
- **Power-search users**: Top quantile of pre-period search usage.
- **Casual-search users**: Lower quantiles of pre-period search usage.

No post-treatment segmentation is allowed for decision-making.

## 3) Segment Evaluation Plan
For each segment, evaluate:
- Primary metric lift.
- 7-day retention delta.
- Accidental search-tap delta.
- Statistical confidence for segment effect.

## 4) Segment Decision Rules
- **Segment Ship**: Segment meets primary threshold and all guardrails.
- **Segment Iterate**: Segment has positive but sub-threshold primary effect, guardrails pass.
- **Segment No Ship**: Segment fails any guardrail or lacks meaningful primary effect.

## 5) Targeted Rollout Protocol
When one segment passes and another fails:
- Roll out only to passing segment(s).
- Keep a holdout (for example 5-10%) within shipped segment.
- Monitor durability and guardrails for at least two additional weeks.

## 6) Example Applied to This Use Case
- Power-search users: +4.0% primary, retention flat -> eligible for targeted ship.
- Casual-search users: +0.1% primary, retention -0.25 pp -> do not ship.

Final decision: **Targeted ship to power-search users only; redesign and retest for casual users**.
