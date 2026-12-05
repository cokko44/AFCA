"""Executable guardrails for the ACFA v1.0 core boundary."""

import ast
from pathlib import Path
import sys

import acfa


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "python" / "acfa"

# Reviewed public API snapshot; update only through explicit API review.
EXPECTED_PUBLIC_API = {
    "State", "Transition", "Constraint", "TransitionConstraint",
    "ConstraintResult", "evaluate_constraints", "evaluate_transition_constraints",
    "Utility", "TransitionUtility", "UtilityResult", "evaluate_utilities",
    "evaluate_transition_utilities", "TransitionMetrics", "transition_metrics",
    "numeric_distance", "state_delta", "BenchmarkResult", "run_benchmark",
    "benchmark_single", "__version__",
}

FORBIDDEN_TOP_LEVEL_IMPORTS = {
    "nunaye", "fastapi", "flask", "django", "requests", "httpx",
    "aiohttp", "sqlalchemy", "supabase", "openai",
}


def test_public_api_matches_reviewed_v1_snapshot():
    assert set(acfa.__all__) == EXPECTED_PUBLIC_API


def test_core_modules_have_no_integration_or_network_imports():
    for path in sorted(PACKAGE.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [alias.name.split(".", 1)[0] for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module.split(".", 1)[0]]
            else:
                continue
            forbidden = set(names) & FORBIDDEN_TOP_LEVEL_IMPORTS
            assert not forbidden, f"{path.name} imports forbidden integration(s): {sorted(forbidden)}"


def test_state_snapshots_are_immutable_and_copy_on_write():
    source_payload = {"profile": {"score": 7}, "labels": ["a", "b"]}
    state = acfa.State(source_payload)
    source_payload["profile"]["score"] = 99
    source_payload["labels"].append("c")

    assert state.get("profile")["score"] == 7
    assert state.get("labels") == ("a", "b")

    updated = state.with_value("profile", {"score": 8})
    assert state.get("profile")["score"] == 7
    assert updated.get("profile")["score"] == 8

    exported = state.to_dict()
    exported["profile"]["score"] = 100
    assert state.get("profile")["score"] == 7


def test_transition_evaluation_is_repeatable_and_does_not_mutate_inputs():
    source = acfa.State({"x": 1, "stable": None})
    target = acfa.State({"x": 2, "stable": None, "added": None})
    transition = acfa.Transition(source, target)
    first = (transition.changed_keys(), acfa.transition_metrics(transition), acfa.state_delta(source, target))
    second = (transition.changed_keys(), acfa.transition_metrics(transition), acfa.state_delta(source, target))
    assert first == second
    assert source.to_dict() == {"x": 1, "stable": None}
    assert target.to_dict() == {"x": 2, "stable": None, "added": None}


def test_utility_aggregation_remains_additive_and_deterministic():
    state = acfa.State({"x": 2})
    utilities = (
        acfa.Utility("double", lambda value: value.get("x") * 2),
        acfa.Utility("offset", lambda value: value.get("x") - 1),
    )
    first = acfa.evaluate_utilities(state, utilities)
    second = acfa.evaluate_utilities(state, utilities)
    assert first == second
    assert first.values == (("double", 4.0), ("offset", 1.0))
    assert first.total == 5.0


def test_core_package_imports_without_consumer_runtime():
    assert "nunaye" not in sys.modules
    assert acfa.State({"ok": True}).get("ok") is True