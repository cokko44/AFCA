"""
ACFA - Metrics
==============

Metrics for measuring state and transition behavior in ACFA.

Metrics describe observable properties of the system. They do not interpret
those properties as intelligence, consciousness, emotion, or other concepts.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import hypot, isfinite
from typing import Any

from .state import State
from .transition import Transition


@dataclass(frozen=True, slots=True)
class TransitionMetrics:
    """Measurable properties of a State transition."""

    changed_count: int
    source_size: int
    target_size: int
    change_ratio: float


def transition_metrics(transition: Transition) -> TransitionMetrics:
    """Calculate basic metrics for a transition."""
    changed_count = len(transition.changed_keys())
    total_keys = len(set(transition.source.values) | set(transition.target.values))
    change_ratio = changed_count / total_keys if total_keys else 0.0

    return TransitionMetrics(
        changed_count=changed_count,
        source_size=len(transition.source),
        target_size=len(transition.target),
        change_ratio=change_ratio,
    )


def numeric_distance(source: State, target: State) -> float:
    """
    Calculate Euclidean distance between shared finite numeric state values.

    Non-numeric values are ignored. Non-finite numeric inputs or an
    unrepresentable distance raise ValueError instead of returning NaN/inf.
    """
    distance = 0.0
    shared_keys = set(source.values) & set(target.values)

    for key in shared_keys:
        source_value = source.values[key]
        target_value = target.values[key]

        if (
            isinstance(source_value, (int, float))
            and isinstance(target_value, (int, float))
            and not isinstance(source_value, bool)
            and not isinstance(target_value, bool)
        ):
            source_number = float(source_value)
            target_number = float(target_value)
            if not isfinite(source_number) or not isfinite(target_number):
                raise ValueError(f"Non-finite numeric state value for key '{key}'.")

            distance = hypot(distance, target_number - source_number)
            if not isfinite(distance):
                raise ValueError("Numeric distance is not finite.")

    return distance


def state_delta(source: State, target: State) -> dict[str, Any]:
    """
    Return added, removed, or changed values between two states.

    A missing key is represented by None in the returned value pair; the
    presence of the key in the delta indicates that an addition/removal
    occurred even when the actual value is also None.
    """
    keys = set(source.values) | set(target.values)

    return {
        key: (source.values.get(key), target.values.get(key))
        for key in keys
        if (
            key not in source.values
            or key not in target.values
            or source.values[key] != target.values[key]
        )
    }
