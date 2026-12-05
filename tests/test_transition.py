from acfa.state import State
from acfa.transition import Transition


def test_transition_creation():
    source = State({"energy": 1.0})
    target = State({"energy": 0.8})
    transition = Transition(source, target)
    assert transition.source == source
    assert transition.target == target


def test_transition_apply():
    source = State({"energy": 1.0})
    target = State({"energy": 0.8})
    assert Transition(source, target).apply() == target


def test_changed_keys():
    source = State({"energy": 1.0, "focus": 0.5})
    target = State({"energy": 0.8, "focus": 0.5})
    assert Transition(source, target).changed_keys() == frozenset({"energy"})


def test_changed_keys_detects_added_value():
    source = State({"energy": 1.0})
    target = State({"energy": 1.0, "focus": 0.5})
    assert Transition(source, target).changed_keys() == frozenset({"focus"})


def test_changed_keys_detects_removed_value():
    source = State({"energy": 1.0, "focus": 0.5})
    target = State({"energy": 1.0})
    assert Transition(source, target).changed_keys() == frozenset({"focus"})


def test_added_none_is_a_change():
    transition = Transition(State({}), State({"optional": None}))
    assert transition.changed_keys() == frozenset({"optional"})
    assert transition.has_changed("optional")


def test_removed_none_is_a_change():
    transition = Transition(State({"optional": None}), State({}))
    assert transition.changed_keys() == frozenset({"optional"})
    assert transition.has_changed("optional")


def test_existing_none_to_value_is_a_change():
    transition = Transition(State({"optional": None}), State({"optional": 1}))
    assert transition.changed_keys() == frozenset({"optional"})
    assert transition.has_changed("optional")


def test_identity_transition():
    state = State({"energy": 1.0})
    assert Transition(state, state).is_identity()


def test_non_identity_transition():
    assert not Transition(State({"energy": 1.0}), State({"energy": 0.5})).is_identity()


def test_has_changed():
    transition = Transition(
        State({"energy": 1.0, "focus": 0.5}),
        State({"energy": 0.8, "focus": 0.5}),
    )
    assert transition.has_changed("energy")
    assert not transition.has_changed("focus")


def test_from_transform():
    source = State({"energy": 1.0})
    transition = Transition.from_transform(
        source,
        lambda state: state.with_value("energy", 0.5),
    )
    assert transition.source == source
    assert transition.target.get("energy") == 0.5


def test_from_transform_requires_state():
    source = State({"energy": 1.0})
    try:
        Transition.from_transform(source, lambda state: {"energy": 0.5})
    except TypeError:
        return
    raise AssertionError("Expected TypeError when transform does not return State.")
