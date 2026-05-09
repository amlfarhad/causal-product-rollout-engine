"""Local entrypoint for the causal product rollout engine."""

from __future__ import annotations

import json
from dataclasses import asdict

from engine import DecisionThresholds, ExperimentConfig, run_simulated_rollout


def main() -> None:
    output = run_simulated_rollout(
        config=ExperimentConfig(),
        thresholds=DecisionThresholds(),
    )
    print(json.dumps(asdict(output), indent=2))


if __name__ == "__main__":
    main()
