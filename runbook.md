# Operational Runbook

This runbook maps the executable pipeline to the pre-registered experiment policy.

## Components
- `engine/data_simulation.py`: synthetic user-level experiment data.
- `engine/metrics.py`: primary + guardrail metrics.
- `engine/stats_tests.py`: primary significance test.
- `engine/decision_engine.py`: policy-based Ship/Iterate/No-Ship logic.
- `engine/segment_analysis.py`: pre-treatment segment outcomes and targeted rollout logic.
- `engine/pipeline.py`: orchestration.
- `main.py`: JSON output entrypoint.

## Review Sequence
1. Read `engine/config.py` and map each threshold to `decision_policy.md`.
2. Read `engine/data_simulation.py` and explain where:
   - treatment effect is injected.
   - retention risk for casual users is injected.
3. Read `engine/metrics.py` and verify formula definitions.
4. Read `engine/stats_tests.py` and explain p-value + confidence interval logic.
5. Read `engine/decision_engine.py` and map each branch to pre-registered rules.
6. Read `engine/segment_analysis.py` to understand targeted rollout conditions.

## Execution

```bash
python3 main.py
```
