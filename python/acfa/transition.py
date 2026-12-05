"""
ACFA - Transition
=================

Core transition representation for the Adaptive Cognitive Field Architecture.

A Transition describes how one State is transformed into another State.

Design principles:
- Explicit state transition
- Immutable transition records
- Deterministic transformation
- No memory, LLM, resonance, UI or web dependencies
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .state import State


StateTransformer = Callable[[State], State]


@dataclass(frozen=True, slots=True)
class Transition:
    """Represents a transition between two immutable State snapshots."""

    source: State
    target: State

    def apply(self) -> State:
        """Return the target state produced by this transition."""
        return self.target

    def changed_keys(self) -> frozenset[str]:
        """Return keys added, removed, or changed between the states."""
        source_values = self.source.values
        target_values = self.target.values
        keys = set(source_values) | set(target_values)

        return frozenset(
            key
            for key in keys
            if (
                key not in source_values
                or key not in target_values
                or source_values[key] != target_values[key]
            )
        )

    def is_identity(self) -> bool:
        """Return True if source and target states are equal."""
        return self.source == self.target

    def has_changed(self, key: str) -> bool:
        """Return True if a key was added, removed, or changed."""
        source_values = self.source.values
        target_values = self.target.values
        source_has_key = key in source_values
        target_has_key = key in target_values

        return (
            source_has_key != target_has_key
            or (
                source_has_key
                and source_values[key] != target_values[key]
            )
        )

    @classmethod
    def from_transform(
        cls,
        source: State,
        transform: StateTransformer,
    ) -> Transition:
        """Create a transition by applying a transformation to a State."""
        target = transform(source)

        if not isinstance(target, State):
            raise TypeError("Transition transform must return a State instance.")

        return cls(source=source, target=target)
