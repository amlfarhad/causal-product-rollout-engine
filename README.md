# Causal Product Rollout Engine

Experiment analysis and rollout decisioning for product changes where a headline metric is not enough. The engine simulates a user-level A/B test, estimates primary and guardrail effects, applies pre-registered decision thresholds, and produces segment-level rollout recommendations.

## Capabilities

- User-level treatment/control simulation with pre-treatment segments
- Primary metric analysis for search initiation rate per active user-day
- Guardrail tracking for retention and accidental search taps
- Two-sample significance testing with confidence intervals
- Pre-registered Ship / Iterate / No-Ship decision policy
- Segment heterogeneity analysis for full, targeted, or blocked rollout recommendations
- JSON output for downstream reporting, dashboards, or experiment review memos

## Workflow

1. Define the experiment design in `experiment_charter.md`.
2. Register launch thresholds in `decision_policy.md`.
3. Simulate or ingest user-level experiment records.
4. Compute arm-level metrics, treatment effects, p-values, and confidence intervals.
5. Apply rollout policy and segment-level guardrail checks.
6. Summarize the recommendation for product and engineering stakeholders.

## Quick Start

```bash
python3 main.py
```

The command prints a structured JSON readout containing overall effects, statistical significance, decision rationale, and segment recommendations.

## Architecture

```text
causal-product-rollout-engine/
├── engine/
│   ├── config.py             # Experiment settings and decision thresholds
│   ├── data_simulation.py    # Synthetic user-level A/B data generator
│   ├── metrics.py            # Primary and guardrail metric calculations
│   ├── stats_tests.py        # Significance tests and confidence intervals
│   ├── decision_engine.py    # Ship / Iterate / No-Ship policy logic
│   ├── segment_analysis.py   # Segment-level rollout recommendation logic
│   └── pipeline.py           # End-to-end orchestration
├── decision_policy.md        # Pre-registered rollout policy
├── experiment_charter.md     # Experiment design and estimand definition
├── heterogeneity_plan.md     # Segment analysis plan
├── mock_results.md           # Example readout scenarios
├── one_page_memo.md          # Stakeholder-facing decision memo
└── main.py                   # Local JSON entrypoint
```

## Design Choices

- **Pre-registered policy first**: rollout rules are defined before observing results to reduce hindsight bias.
- **Guardrails as hard stops**: retention and accidental-tap risk can block launch even when the primary metric improves.
- **Segment decisions are explicit**: a strong average effect does not hide segment-level harm.
- **Typed data models**: pipeline outputs are structured for reproducible reporting and downstream integration.

