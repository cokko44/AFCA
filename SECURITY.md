# Security Policy

## Scope

ACFA is a mathematical and computational reference implementation. Reports
about executable code, package integrity, dependency vulnerabilities, or
unauthorized changes are in scope.

## Reporting

Do not publish exploit details, secrets, or private information in public
issues. Use GitHub's private Report a vulnerability feature in the Security tab
when available. Otherwise contact the repository owner privately through a
verified channel and include the affected commit, impact, and a minimal
reproduction without real user data.

Do not test against systems or data you do not own or have explicit permission
to assess.

## Change control

Changes to ACFA's mathematical semantics require a new specification version,
reviewed reference vectors, and explicit maintainer approval. Bug fixes must
preserve the published semantics and include regression tests.

A passing test suite is evidence only for the tested behavior; it is not proof
of complete security or mathematical correctness.
