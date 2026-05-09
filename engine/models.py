"""Typed data models used across the rollout engine."""

from dataclasses import dataclass
from typing import Literal


ArmName = Literal["control", "treatment"]
DecisionName = Literal["SHIP", "ITERATE", "NO_SHIP"]
RolloutMode = Literal["FULL_SHIP", "TARGETED_SHIP", "NO_SHIP"]


@dataclass(frozen=True)
class UserRecord:
    """One user's aggregated behavior during the experiment window."""

    user_id: int
    assigned_arm: ArmName
    segment: str
    active_user_days: int
    search_starts: int
    search_taps: int
    accidental_search_taps: int
    retained_day_7: int


@dataclass(frozen=True)
class ArmMetrics:
    """Arm-level aggregate metrics."""

    arm: ArmName
    users: int
    total_active_user_days: int
    total_search_starts: int
    total_search_taps: int
    total_accidental_search_taps: int
    retained_users: int
    search_initiation_rate: float
    retention_rate: float
    accidental_tap_rate: float


@dataclass(frozen=True)
class ExperimentEffects:
    """Treatment effect deltas relative to control."""

    primary_relative_lift: float
    retention_delta_pp: float
    accidental_tap_delta_pp: float


@dataclass(frozen=True)
class SignificanceResult:
    """Primary-metric significance result using per-user rates."""

    difference: float
    p_value: float
    z_score: float
    ci_low: float
    ci_high: float
    significant: bool


@dataclass(frozen=True)
class DecisionResult:
    """Policy decision with explicit audit reasons."""

    decision: DecisionName
    reasons: list[str]


@dataclass(frozen=True)
class SegmentOutcome:
    """Outcome for a single pre-treatment segment."""

    segment: str
    effects: ExperimentEffects
    significance: SignificanceResult
    decision: DecisionResult


@dataclass(frozen=True)
class SegmentRolloutRecommendation:
    """Final rollout mode after considering segment-level harm."""

    mode: RolloutMode
    rationale: str
    outcomes: list[SegmentOutcome]


@dataclass(frozen=True)
class PipelineOutput:
    """Top-level output object for reporting and downstream serialization."""

    overall_effects: ExperimentEffects
    overall_significance: SignificanceResult
    overall_decision: DecisionResult
    segment_recommendation: SegmentRolloutRecommendation
