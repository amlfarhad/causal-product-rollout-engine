"""Orchestration for simulated data, effect measurement, and rollout decisioning."""

from __future__ import annotations

from .config import DecisionThresholds, ExperimentConfig
from .data_simulation import simulate_experiment
from .decision_engine import decide_rollout
from .metrics import compute_arm_metrics, compute_effects, per_user_primary_rates
from .models import PipelineOutput
from .segment_analysis import analyze_segments
from .stats_tests import two_sample_primary_test


def run_simulated_rollout(
    config: ExperimentConfig | None = None,
    thresholds: DecisionThresholds | None = None,
) -> PipelineOutput:
    config = config or ExperimentConfig()
    thresholds = thresholds or DecisionThresholds()

    records = simulate_experiment(config)

    overall_arm_metrics = compute_arm_metrics(records)
    overall_effects = compute_effects(overall_arm_metrics)
    overall_significance = two_sample_primary_test(
        control_values=per_user_primary_rates(records, "control"),
        treatment_values=per_user_primary_rates(records, "treatment"),
        alpha=thresholds.alpha,
    )
    overall_decision = decide_rollout(overall_effects, overall_significance, thresholds)
    segment_recommendation = analyze_segments(records, thresholds)

    return PipelineOutput(
        overall_effects=overall_effects,
        overall_significance=overall_significance,
        overall_decision=overall_decision,
        segment_recommendation=segment_recommendation,
    )
