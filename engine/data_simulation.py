"""Synthetic data generation for a user-level A/B rollout experiment."""

from __future__ import annotations

import math
import random

from .config import ExperimentConfig
from .models import UserRecord


def _bernoulli(rng: random.Random, probability: float) -> int:
    return 1 if rng.random() < probability else 0


def _poisson(rng: random.Random, lam: float) -> int:
    """Knuth algorithm for Poisson draws without external dependencies."""
    if lam <= 0:
        return 0

    l = math.exp(-lam)
    k = 0
    p = 1.0
    while p > l:
        k += 1
        p *= rng.random()
    return k - 1


def _segment_from_preperiod(preperiod_search_score: float) -> str:
    return "power_search" if preperiod_search_score >= 0.60 else "casual_search"


def simulate_experiment(config: ExperimentConfig) -> list[UserRecord]:
    """
    Simulate user-level experiment data with pre-treatment segments.

    Simulation intentionally mirrors the narrative in the markdown artifacts:
    - Power search users respond more positively.
    - Casual users may show weaker lift and guardrail risk.
    """
    rng = random.Random(config.random_seed)
    records: list[UserRecord] = []

    for user_id in range(1, config.n_users + 1):
        preperiod_score = rng.betavariate(2.5, 4.5)
        segment = _segment_from_preperiod(preperiod_score)
        assigned_arm = "treatment" if rng.random() < config.treatment_ratio else "control"

        active_prob = 0.72 if segment == "power_search" else 0.48
        base_search_lambda = 2.40 if segment == "power_search" else 0.42
        treatment_multiplier = 1.04 if segment == "power_search" else 1.001

        if assigned_arm == "treatment":
            search_lambda = base_search_lambda * treatment_multiplier
        else:
            search_lambda = base_search_lambda

        base_accidental_rate = 0.018 if segment == "power_search" else 0.028
        accidental_delta = 0.001 if assigned_arm == "treatment" else 0.0
        accidental_rate = min(base_accidental_rate + accidental_delta, 0.99)

        retention_prob = 0.74 if segment == "power_search" else 0.54
        if assigned_arm == "treatment" and segment == "casual_search":
            retention_prob -= 0.0025  # -0.25 pp in expectation

        active_user_days = 0
        search_starts = 0
        search_taps = 0
        accidental_search_taps = 0

        for _ in range(config.n_days):
            active_today = _bernoulli(rng, active_prob)
            if not active_today:
                continue

            active_user_days += 1
            daily_search_starts = _poisson(rng, search_lambda)
            search_starts += daily_search_starts

            # Taps include direct starts plus occasional exploratory tap behavior.
            daily_search_taps = daily_search_starts + _bernoulli(rng, 0.35)
            search_taps += daily_search_taps

            for _ in range(daily_search_taps):
                accidental_search_taps += _bernoulli(rng, accidental_rate)

        retained_day_7 = _bernoulli(rng, retention_prob)
        records.append(
            UserRecord(
                user_id=user_id,
                assigned_arm=assigned_arm,
                segment=segment,
                active_user_days=active_user_days,
                search_starts=search_starts,
                search_taps=search_taps,
                accidental_search_taps=accidental_search_taps,
                retained_day_7=retained_day_7,
            )
        )

    return records
