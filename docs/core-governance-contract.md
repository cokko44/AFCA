# ACFA Core Governance Contract

**Applies to:** ACFA reference implementation and compatible implementations  
**Baseline:** ACFA v1.0 mathematical semantics  
**Status:** Normative governance policy for changes after adoption

## 1. Core immutability

The ACFA v1.0 mathematical definitions and observable behavior are a frozen baseline. A consumer such as Nunaye may create states, transitions, constraints, utility functions and metrics through the published API. It MUST NOT redefine, monkey-patch, replace or silently override ACFA's mathematical operators or evaluation semantics.

This is a semantic boundary, not a claim that source files can never be edited. Defects may be corrected, but a correction MUST preserve the v1.0 contract or be handled as an explicitly versioned specification change.

## 2. What is protected

The protected core comprises:
- State representation and state comparison semantics
- Transition source/target semantics and changed-key behavior
- Constraint evaluation semantics
- Utility and transition-utility evaluation and additive aggregation
- Metric definitions and numeric validity rules
- Benchmark aggregation semantics
- The documented public Python API

The reference implementation's immutable State snapshots protect built-in nested mappings and collection containers. Integrations MUST treat state snapshots and transition inputs as read-only. They MUST NOT mutate ACFA internals or depend on private implementation details.

## 3. Allowed extension boundary

Higher-level systems MAY:
- Construct ACFA State and Transition values
- Supply their own domain-specific constraint and utility callables
- Read metrics and benchmark results
- Translate external events into ACFA inputs through a separate adapter
- Store ACFA inputs and outputs outside the core

Higher-level systems MUST keep adapters, persistence, networking, authentication, user interfaces, memory, perception and orchestration outside the acfa package. An adapter may validate or reject an input before calling ACFA; it may not change ACFA's calculation rules.

## 4. Prohibited silent changes

A change MUST NOT silently:
- Change a formula, comparison rule, default, aggregation rule or numeric domain
- Convert invalid or non-finite values into plausible-looking values
- Mutate a previously created State or Transition
- Add a runtime dependency on Nunaye, a web framework, a database, a network client or an LLM
- Change or remove a documented public API symbol
- Make ACFA behavior depend on call order, global mutable state, external services or hidden runtime configuration

## 5. Change classification and versioning

| Change type | Rule |
|---|---|
| Documentation, comments, formatting | Allowed if meaning is unchanged |
| Internal refactor | Allowed only if contract tests and reference vectors remain identical |
| Bug fix preserving specified behavior | Allowed with regression tests and a recorded rationale |
| Public API addition | Requires explicit API review and compatibility tests |
| Public API removal/renaming | Requires a major-version change |
| Formula, operator, comparison, default or semantic change | Requires a new specification version, new reference vectors and explicit maintainer approval |

A semantic change MUST NOT be merged as a routine patch release. The v1.0 reference mathematics document is not edited to disguise a semantic change; a new versioned specification is created instead.

## 6. Required acceptance gates

A core change is not accepted until:
1. The full test suite passes.
2. The core contract tests pass.
3. Reference benchmark outputs remain unchanged, unless a new specification version explicitly supersedes them.
4. Public API changes are documented and reviewed.
5. Dependency-boundary checks confirm that the core remains independent of integrations.
6. The pull request states whether the change is semantic or non-semantic.

Passing tests is evidence for the tested behaviors, not a proof of every possible execution.

## 7. Integration rule

Nunaye and other consumers depend on ACFA through its published API and a separately versioned adapter. They do not own ACFA's mathematics. If an integration needs behavior ACFA does not provide, it must adapt its input/output or propose a separately reviewed ACFA specification revision; it must not patch the core at runtime.

## 8. Authority

When implementation behavior conflicts with the versioned mathematical specification, the discrepancy is a defect to resolve explicitly. Source code does not silently become the new specification merely because it was changed.

**Governing principle:** Consumers may use and extend around ACFA. They may not silently redefine ACFA.