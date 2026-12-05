# Contributing to ACFA

Thank you for your interest in ACFA.

Adaptive Cognitive Field Architecture (ACFA) is an open research specification for formal cognitive state transition systems.

## Principles

Contributions should preserve:

- Mathematical consistency
- Deterministic behavior where specified
- Benchmark reproducibility
- Documentation quality
- Test coverage

## Development Workflow

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add tests
5. Run all tests
6. Submit a Pull Request

## Coding Style

- Python 3.11+
- Type hints preferred
- Small modular functions
- Pure functions whenever possible

## Documentation

Every public function should contain:

- Description
- Mathematical interpretation
- Parameters
- Return value

## Benchmarks

Benchmark results should follow the schema defined in

docs/benchmark-specification.md

## License

By contributing you agree that your code will be released under Apache License 2.0.


## Python package development

The reference Python package requires Python 3.11 or newer.

Create a clean environment and install the package with development tools:

\`\`\`bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
\`\`\`

Run the test suite and build distributions:

\`\`\`bash
python -m pytest -q
python -m build
\`\`\`

Before proposing a change to the formal core:

1. Identify the relevant formal-specification section.
2. Explain any mathematical or behavioral consequence.
3. Add a deterministic regression test.
4. Update the specification and reference documentation if behavior changes.
5. Include benchmark evidence for performance- or behavior-related claims.

Do not introduce application-specific concepts, memory semantics, user identity,
web services, model training, emotional interpretation or consciousness claims
into the independent ACFA core.

Pull requests should state the specification sections affected, test results,
benchmark inputs and any compatibility impact.
