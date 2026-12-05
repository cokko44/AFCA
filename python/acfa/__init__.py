"""Public Python API for the Adaptive Cognitive Field Architecture."""

from .benchmark import BenchmarkResult, benchmark_single, run_benchmark
from .constraints import (
    Constraint,
    ConstraintResult,
    TransitionConstraint,
    evaluate_constraints,
    evaluate_transition_constraints,
)
from .metrics import (
    TransitionMetrics,
    numeric_distance,
    state_delta,
    transition_metrics,
)
from .state import State
from .transition import Transition
from .utility import (
    TransitionUtility,
    Utility,
    UtilityResult,
    evaluate_transition_utilities,
    evaluate_utilities,
)

__version__ = "1.0.0"

__all__ = [
    "State",
    "Transition",
    "Constraint",
    "TransitionConstraint",
    "ConstraintResult",
    "evaluate_constraints",
    "evaluate_transition_constraints",
    "Utility",
    "TransitionUtility",
    "UtilityResult",
    "evaluate_utilities",
    "evaluate_transition_utilities",
    "TransitionMetrics",
    "transition_metrics",
    "numeric_distance",
    "state_delta",
    "BenchmarkResult",
    "run_benchmark",
    "benchmark_single",
    "__version__",
]
