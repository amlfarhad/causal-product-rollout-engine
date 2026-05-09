"""Causal Product Rollout Engine package."""

from .config import DecisionThresholds, ExperimentConfig
from .pipeline import run_simulated_rollout

__all__ = ["DecisionThresholds", "ExperimentConfig", "run_simulated_rollout"]
