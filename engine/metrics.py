"""Metric computation utilities for overall and segment-level readouts."""

from __future__ import annotations

from .models import ArmMetrics, ExperimentEffects, UserRecord


def _safe_div(numerator: float, denominator: float) -> float:
    if denominator == 0:
        return 0.0
    return numerator / denominator


def compute_arm_metrics(records: list[UserRecord]) -> dict[str, ArmMetrics]:
    by_arm: dict[str, list[UserRecord]] = {"control": [], "treatment": []}
    for record in records:
        by_arm[record.assigned_arm].append(record)

    output: dict[str, ArmMetrics] = {}
    for arm, arm_records in by_arm.items():
        users = len(arm_records)
        total_active_user_days = sum(r.active_user_days for r in arm_records)
        total_search_starts = sum(r.search_starts for r in arm_records)
        total_search_taps = sum(r.search_taps for r in arm_records)
        total_accidental_search_taps = sum(r.accidental_search_taps for r in arm_records)
        retained_users = sum(r.retained_day_7 for r in arm_records)

        output[arm] = ArmMetrics(
            arm=arm,  # type: ignore[arg-type]
            users=users,
            total_active_user_days=total_active_user_days,
            total_search_starts=total_search_starts,
            total_search_taps=total_search_taps,
            total_accidental_search_taps=total_accidental_search_taps,
            retained_users=retained_users,
            search_initiation_rate=_safe_div(total_search_starts, total_active_user_days),
            retention_rate=_safe_div(retained_users, users),
            accidental_tap_rate=_safe_div(total_accidental_search_taps, total_search_taps),
        )

    return output


def compute_effects(arm_metrics: dict[str, ArmMetrics]) -> ExperimentEffects:
    control = arm_metrics["control"]
    treatment = arm_metrics["treatment"]

    primary_relative_lift = _safe_div(
        treatment.search_initiation_rate - control.search_initiation_rate,
        control.search_initiation_rate,
    )
    retention_delta_pp = (treatment.retention_rate - control.retention_rate) * 100.0
    accidental_tap_delta_pp = (treatment.accidental_tap_rate - control.accidental_tap_rate) * 100.0

    return ExperimentEffects(
        primary_relative_lift=primary_relative_lift,
        retention_delta_pp=retention_delta_pp,
        accidental_tap_delta_pp=accidental_tap_delta_pp,
    )


def per_user_primary_rates(records: list[UserRecord], arm: str) -> list[float]:
    output: list[float] = []
    for record in records:
        if record.assigned_arm != arm:
            continue
        if record.active_user_days == 0:
            output.append(0.0)
            continue
        output.append(record.search_starts / record.active_user_days)
    return output
