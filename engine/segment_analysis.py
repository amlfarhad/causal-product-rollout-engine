"""Segment-level analysis and targeted rollout recommendation logic."""

from __future__ import annotations

from .config import DecisionThresholds
from .decision_engine import decide_rollout
from .metrics import compute_arm_metrics, compute_effects, per_user_primary_rates
from .models import SegmentOutcome, SegmentRolloutRecommendation, UserRecord
from .stats_tests import two_sample_primary_test


def _outcome_for_segment(segment: str, records: list[UserRecord], thresholds: DecisionThresholds) -> SegmentOutcome:
    segment_records = [r for r in records if r.segment == segment]

    arm_metrics = compute_arm_metrics(segment_records)
    effects = compute_effects(arm_metrics)
    significance = two_sample_primary_test(
        control_values=per_user_primary_rates(segment_records, "control"),
        treatment_values=per_user_primary_rates(segment_records, "treatment"),
        alpha=thresholds.alpha,
    )
    decision = decide_rollout(effects, significance, thresholds)

    return SegmentOutcome(
        segment=segment,
        effects=effects,
        significance=significance,
        decision=decision,
    )


def analyze_segments(records: list[UserRecord], thresholds: DecisionThresholds) -> SegmentRolloutRecommendation:
    segments = sorted({r.segment for r in records})
    outcomes = [_outcome_for_segment(segment, records, thresholds) for segment in segments]

    shipped = [o for o in outcomes if o.decision.decision == "SHIP"]
    blocked = [o for o in outcomes if o.decision.decision == "NO_SHIP"]

    if len(shipped) == len(outcomes) and outcomes:
        return SegmentRolloutRecommendation(
            mode="FULL_SHIP",
            rationale="All pre-treatment segments pass policy thresholds.",
            outcomes=outcomes,
        )

    if shipped and blocked:
        return SegmentRolloutRecommendation(
            mode="TARGETED_SHIP",
            rationale="At least one segment passes and at least one segment fails guardrails/thresholds.",
            outcomes=outcomes,
        )

    return SegmentRolloutRecommendation(
        mode="NO_SHIP",
        rationale="No segment satisfies ship criteria.",
        outcomes=outcomes,
    )
