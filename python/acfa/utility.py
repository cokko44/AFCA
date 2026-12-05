"""
ACFA - Utility
==============

Utility evaluation for the Adaptive Cognitive Field Architecture.

Utility provides a scalar evaluation supplied explicitly by the caller. It
does not decide what is universally good or assign domain-specific meaning.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Callable, Iterable

from .state import State
from .transition import Transition


StateUtility = Callable[[State], float]
TransitionUtilityFunction = Callable[[Transition], float]


def _evaluate_finite(function: Callable[..., float], argument: object, name: str) -> float:
    value = float(function(argument))
    if not isfinite(value):
        raise ValueError(f"Utility '{name}' returned a non-finite value.")
    return value


def _finite_total(values: tuple[tuple[str, float], ...]) -> float:
    total = sum(value for _, value in values)
    if not isfinite(total):
        raise ValueError("Aggregated utility total is not finite.")
    return total


@dataclass(frozen=True, slots=True)
class Utility:
    """Utility function evaluated against a State."""

    name: str
    function: StateUtility

    def evaluate(self, state: State) -> float:
        """Evaluate utility for a State and reject NaN/infinity."""
        return _evaluate_finite(self.function, state, self.name)


@dataclass(frozen=True, slots=True)
class TransitionUtility:
    """Utility function evaluated against a Transition."""

    name: str
    function: TransitionUtilityFunction

    def evaluate(self, transition: Transition) -> float:
        """Evaluate utility for a Transition and reject NaN/infinity."""
        return _evaluate_finite(self.function, transition, self.name)


@dataclass(frozen=True, slots=True)
class UtilityResult:
    """Result of evaluating multiple utility functions."""

    total: float
    values: tuple[tuple[str, float], ...]

    def get(self, name: str, default: float = 0.0) -> float:
        """Return a utility value by name."""
        for utility_name, value in self.values:
            if utility_name == name:
                return value
        return default


def evaluate_utilities(
    state: State,
    utilities: Iterable[Utility],
) -> UtilityResult:
    """Evaluate multiple utilities against a State."""
    values = tuple(
        (utility.name, utility.evaluate(state))
        for utility in utilities
    )
    return UtilityResult(total=_finite_total(values), values=values)


def evaluate_transition_utilities(
    transition: Transition,
    utilities: Iterable[TransitionUtility],
) -> UtilityResult:
    """Evaluate multiple utilities against a Transition."""
    values = tuple(
        (utility.name, utility.evaluate(transition))
        for utility in utilities
    )
    return UtilityResult(total=_finite_total(values), values=values)
