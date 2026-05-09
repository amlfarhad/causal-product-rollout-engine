"""Configuration objects for experiment simulation and policy thresholds."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ExperimentConfig:
    """Simulation setup that mirrors the preregistered experiment design."""

    n_users: int = 20_000
    n_days: int = 14
    treatment_ratio: float = 0.5
    random_seed: int = 42


@dataclass(frozen=True)
class DecisionThresholds:
    """Pre-registered rollout policy thresholds."""

    primary_mde_relative: float = 0.01
    iterate_lower_relative: float = 0.003
    retention_floor_pp: float = -0.2
    accidental_tap_ceiling_pp: float = 0.3
    alpha: float = 0.05
