![Python](https://img.shields.io/badge/Python-3.11-blue)

![License](https://img.shields.io/badge/License-Apache%202.0-green)

![Tests](https://img.shields.io/badge/Tests-44%20passed-success)

![Status](https://img.shields.io/badge/Status-v1.0%20Core%20Candidate-brightgreen)

# ACFA

**Adaptive Cognitive Field Architecture (ACFA)** is an open research
specification defining a formal mathematical and computational framework
for modular, testable, and extensible adaptive state transition systems.

---

## Overview

ACFA provides a rigorous foundation for modeling adaptive state transitions
through explicit mathematical definitions, operators, constraints, utility
evaluation, metrics, benchmarks, and validation procedures.

The project focuses on:

- Formal mathematical specification
- State space modeling
- Transition operators
- Constraint systems
- Utility evaluation
- Transition metrics
- Benchmark standardization
- Reference implementation
- Reproducible validation
- Independent implementation and research

> **ACFA does not claim artificial consciousness.**
>
> ACFA defines a reproducible computational framework for adaptive
> state-transition systems that can be independently implemented,
> tested, and benchmarked.

---

## Python installation

The reference Python implementation is packaged as `acfa-core` and exposes
the import namespace `acfa`. Python 3.11 or newer is required.

Install from a local clone:

```bash
python -m pip install .
```

Minimal usage:

```python
from acfa import State, Transition, transition_metrics

source = State({"value": 1})
target = State({"value": 2})
transition = Transition(source=source, target=target)

print(transition_metrics(transition))
```

The core has no runtime dependency on Nunaye, memory systems, LLMs, web
services or user interfaces. It remains an independent state-transition
framework.

## Core Components

The ACFA core consists of:

1. State
2. Transition
3. Constraints
4. Utility
5. Metrics
6. Benchmark
7. Validation

These components form the minimal computational foundation of the
architecture.

---

## Repository Structure

```text
ACFA/
├── .github/
│   └── workflows/
│
├── benchmarks/
│   ├── README.md
│   ├── benchmark_runner.py
│   └── sample_results.json
│
├── docs/
│   ├── architecture.md
│   ├── benchmark-specification.md
│   ├── formal-specification.md
│   ├── reference-mathematics-v1.0.md
│   ├── roadmap.md
│   └── validation.md
│
├── examples/
│
├── python/
│   └── acfa/
│       ├── __init__.py
│       ├── benchmark.py
│       ├── constraints.py
│       ├── metrics.py
│       ├── state.py
│       ├── transition.py
│       └── utility.py
│
├── tests/
│
├── CHANGELOG.md
├── CITATION.cff
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── RELEASE

## Core governance

The ACFA v1.0 core is governed by the [Core Governance Contract](docs/core-governance-contract.md). Integrations may use the published API and supply domain-specific inputs, but must not silently redefine ACFA semantics. The executable boundary checks live in `tests/test_core_contract.py`.
