"""Statistical tests used by the rollout decision policy."""

from __future__ import annotations

import math
import statistics
from statistics import NormalDist

from .models import SignificanceResult


def _sample_variance(values: list[float], mean: float) -> float:
    if len(values) < 2:
        return 0.0
    return sum((x - mean) ** 2 for x in values) / (len(values) - 1)


def two_sample_primary_test(
    control_values: list[float],
    treatment_values: list[float],
    alpha: float,
) -> SignificanceResult:
    """
    Approximate two-sample z-style test on per-user primary rates.

    Uses:
    - difference of means
    - normal approximation for p-value and confidence interval
    """
    n_control = len(control_values)
    n_treatment = len(treatment_values)
    if n_control == 0 or n_treatment == 0:
        return SignificanceResult(
            difference=0.0,
            p_value=1.0,
            z_score=0.0,
            ci_low=0.0,
            ci_high=0.0,
            significant=False,
        )

    mean_control = statistics.mean(control_values)
    mean_treatment = statistics.mean(treatment_values)
    var_control = _sample_variance(control_values, mean_control)
    var_treatment = _sample_variance(treatment_values, mean_treatment)

    standard_error = math.sqrt((var_control / n_control) + (var_treatment / n_treatment))
    difference = mean_treatment - mean_control
    if standard_error == 0:
        z_score = 0.0
        p_value = 1.0
    else:
        z_score = difference / standard_error
        p_value = math.erfc(abs(z_score) / math.sqrt(2.0))

    z_critical = NormalDist().inv_cdf(1 - alpha / 2)
    ci_low = difference - (z_critical * standard_error)
    ci_high = difference + (z_critical * standard_error)

    return SignificanceResult(
        difference=difference,
        p_value=p_value,
        z_score=z_score,
        ci_low=ci_low,
        ci_high=ci_high,
        significant=p_value < alpha,
    )
