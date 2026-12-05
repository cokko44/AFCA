import pytest

from acfa.metrics import numeric_distance, state_delta, transition_metrics
from acfa.state import State
from acfa.transition import Transition


def test_transition_metrics_detect_changes():
    transition = Transition(
        State({"energy": 1.0, "focus": 0.5}),
        State({"energy": 0.8, "focus": 0.7}),
    )
    metrics = transition_metrics(transition)
    assert metrics.changed_count == 2
    assert metrics.source_size == 2
    assert metrics.target_size == 2
    assert metrics.change_ratio == 1.0


def test_transition_metrics_identity():
    state = State({"energy": 1.0})
    metrics = transition_metrics(Transition(state, state))
    assert metrics.changed_count == 0
    assert metrics.change_ratio == 0.0


def test_transition_metrics_detects_added_none():
    metrics = transition_metrics(Transition(State({}), State({"optional": None})))
    assert metrics.changed_count == 1
    assert metrics.change_ratio == 1.0


def test_numeric_distance():
    source = State({"x": 0.0, "y": 0.0})
    target = State({"x": 3.0, "y": 4.0})
    assert numeric_distance(source, target) == 5.0


def test_numeric_distance_ignores_non_numeric_values():
    source = State({"x": 1.0, "label": "a"})
    target = State({"x": 4.0, "label": "b"})
    assert numeric_distance(source, target) == 3.0


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_numeric_distance_rejects_non_finite_values(value):
    with pytest.raises(ValueError, match="Non-finite"):
        numeric_distance(State({"x": value}), State({"x": 1.0}))


def test_state_delta():
    source = State({"energy": 1.0, "focus": 0.5})
    target = State({"energy": 0.8, "focus": 0.5})
    assert state_delta(source, target) == {"energy": (1.0, 0.8)}


def test_state_delta_includes_added_none():
    assert state_delta(State({}), State({"optional": None})) == {
        "optional": (None, None)
    }
