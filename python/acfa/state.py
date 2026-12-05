"""
ACFA - State
============

Core state representation for the Adaptive Cognitive Field Architecture.

State snapshots defensively freeze nested mappings and collections so that
a caller cannot mutate a transition after it has been measured.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any


def _freeze(value: Any) -> Any:
    """Recursively copy and freeze common container values."""
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if isinstance(value, (set, frozenset)):
        return frozenset(_freeze(item) for item in value)
    return value


def _thaw(value: Any) -> Any:
    """Return a recursively mutable copy suitable for serialization/editing."""
    if isinstance(value, Mapping):
        return {key: _thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw(item) for item in value]
    if isinstance(value, frozenset):
        return {_thaw(item) for item in value}
    return value


@dataclass(frozen=True, slots=True)
class State:
    """
    Immutable ACFA system state.

    Parameters
    ----------
    values:
        State variables represented as key-value pairs. Nested mappings and
        collections are copied and frozen on construction.
    """

    values: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.values, Mapping):
            raise TypeError("State values must be a mapping.")
        object.__setattr__(self, "values", _freeze(self.values))

    def get(self, key: str, default: Any = None) -> Any:
        """Return an immutable state value."""
        return self.values.get(key, default)

    def has(self, key: str) -> bool:
        """Return True if the state contains the given key."""
        return key in self.values

    def with_value(self, key: str, value: Any) -> State:
        """Return a new State with one value changed; never mutate this State."""
        updated = dict(self.values)
        updated[key] = value
        return State(updated)

    def without(self, key: str) -> State:
        """Return a new State without the given key."""
        updated = dict(self.values)
        updated.pop(key, None)
        return State(updated)

    def to_dict(self) -> dict[str, Any]:
        """Return a recursively mutable, detached copy of this State."""
        return _thaw(self.values)

    def __contains__(self, key: str) -> bool:
        """Support: 'key' in state."""
        return key in self.values

    def __len__(self) -> int:
        """Return the number of state variables."""
        return len(self.values)
