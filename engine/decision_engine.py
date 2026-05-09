"""Decision policy implementation for Ship / Iterate / No-Ship outcomes."""

from __future__ import annotations

from .config import DecisionThresholds
from .models import DecisionResult, ExperimentEffects, SignificanceResult


def decide_rollout(
    effects: ExperimentEffects,
    significance: SignificanceResult,
    thresholds: DecisionThresholds,
) -> DecisionResult:
    reasons: list[str] = []
    guardrail_retention_ok = effects.retention_delta_pp >= thresholds.retention_floor_pp
    guardrail_accidental_ok = effects.accidental_tap_delta_pp <= thresholds.accidental_tap_ceiling_pp
    primary_significant = significance.significant

    if (
        primary_significant
        and effects.primary_relative_lift >= thresholds.primary_mde_relative
        and guardrail_retention_ok
        and guardrail_accidental_ok
    ):
        reasons.append("Primary lift clears MDE and is statistically significant.")
        reasons.append("Retention and accidental-tap guardrails pass.")
        return DecisionResult(decision="SHIP", reasons=reasons)

    if (
        primary_significant
        and thresholds.iterate_lower_relative < effects.primary_relative_lift < thresholds.primary_mde_relative
        and guardrail_retention_ok
        and guardrail_accidental_ok
    ):
        reasons.append("Primary lift is positive/significant but below practical ship threshold.")
        reasons.append("Guardrails pass, so optimization path is justified.")
        return DecisionResult(decision="ITERATE", reasons=reasons)

    if not primary_significant:
        reasons.append("Primary effect is not statistically significant.")
    if effects.primary_relative_lift <= thresholds.iterate_lower_relative:
        reasons.append("Primary lift is too small for practical value.")
    if not guardrail_retention_ok:
        reasons.append("Retention guardrail failed.")
    if not guardrail_accidental_ok:
        reasons.append("Accidental tap guardrail failed.")

    return DecisionResult(decision="NO_SHIP", reasons=reasons)
