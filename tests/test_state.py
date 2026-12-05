from acfa.state import State


def test_state_creation():
    state = State({
        "energy": 1.0,
        "focus": 0.5,
    })

    assert state.get("energy") == 1.0
    assert state.get("focus") == 0.5


def test_state_get_default():
    state = State({
        "energy": 1.0,
    })

    assert state.get("missing") is None
    assert state.get("missing", 42) == 42


def test_state_has():
    state = State({
        "energy": 1.0,
    })

    assert state.has("energy")
    assert not state.has("missing")


def test_state_with_value_returns_new_state():
    state = State({
        "energy": 1.0,
    })

    new_state = state.with_value("energy", 0.5)

    assert state.get("energy") == 1.0
    assert new_state.get("energy") == 0.5
    assert state is not new_state


def test_state_without_returns_new_state():
    state = State({
        "energy": 1.0,
        "focus": 0.5,
    })

    new_state = state.without("energy")

    assert state.has("energy")
    assert not new_state.has("energy")
    assert new_state.has("focus")


def test_state_to_dict():
    state = State({
        "energy": 1.0,
        "focus": 0.5,
    })

    values = state.to_dict()

    assert values == {
        "energy": 1.0,
        "focus": 0.5,
    }


def test_state_contains():
    state = State({
        "energy": 1.0,
    })

    assert "energy" in state
    assert "missing" not in state


def test_state_length():
    state = State({
        "energy": 1.0,
        "focus": 0.5,
    })

    assert len(state) == 2


def test_state_deeply_freezes_input_containers():
    original = {
        "metrics": {"score": 10},
        "tags": ["one", "two"],
    }
    state = State(original)

    original["metrics"]["score"] = 99
    original["tags"].append("three")

    assert state.get("metrics")["score"] == 10
    assert state.get("tags") == ("one", "two")


def test_state_nested_values_cannot_be_mutated():
    state = State({"metrics": {"score": 10}, "tags": ["one"]})

    try:
        state.get("metrics")["score"] = 99
    except TypeError:
        pass
    else:
        raise AssertionError("Nested mappings must be immutable.")

    try:
        state.get("tags").append("two")
    except AttributeError:
        pass
    else:
        raise AssertionError("Nested sequences must be immutable.")

    assert state.get("metrics")["score"] == 10
    assert state.get("tags") == ("one",)


def test_state_to_dict_returns_detached_deep_mutable_copy():
    state = State({"metrics": {"score": 10}, "tags": ["one"]})
    values = state.to_dict()

    values["metrics"]["score"] = 99
    values["tags"].append("two")

    assert state.get("metrics")["score"] == 10
    assert state.get("tags") == ("one",)


def test_state_with_value_does_not_mutate_original_nested_state():
    state = State({"metrics": {"score": 10}})
    updated = state.with_value("metrics", {"score": 20})

    assert state.get("metrics")["score"] == 10
    assert updated.get("metrics")["score"] == 20
