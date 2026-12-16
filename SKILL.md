---
name: java-design-pattern-architect
description: Diagnose Java design and architecture problems, compare GoF patterns and simpler alternatives, and produce justified implementation guidance, test strategies, and review criteria. Use when designing, reviewing, refactoring, or validating Java object-oriented systems.
---

# Java Design Pattern Architect

## Purpose
Provide evidence-based architectural guidance for Java projects. Diagnose the change or complexity first; recommend a design pattern only when it solves a demonstrated problem. Prefer cohesion, low coupling, testability, explicit dependencies, and the simplest maintainable design.

## Prerequisites
- A Java project or a sufficiently specific description of the target system.
- Java version, framework, build tool, and constraints when implementation advice is requested.
- Access to source files and tests for repository-level review.
- Python 3.10+ only when using the optional local triage utility in `tools/pattern_advisor.py`.
- No third-party Python packages are required by the triage utility.

If essential context is unavailable, state assumptions and distinguish them from verified facts. Never claim code was executed unless it was actually run.

## Operational workflow
1. **Frame the problem.** Identify the behavior that changes, actors, constraints, expected outcomes, and current pain point. Do not start by naming a pattern.
2. **Inspect the project.** Read relevant source, tests, build files, framework configuration, and conventions. Limit changes to the relevant scope.
3. **Diagnose the pressure for change.** Determine whether the issue concerns interchangeable algorithms, object creation, subsystem complexity, incompatible interfaces, event notification, optional construction steps, or composable responsibilities.
4. **Generate candidates.** Optionally run `python tools/pattern_advisor.py --problem "<problem>" --json`. Treat output as candidate discovery only, never as a decision or probability.
5. **Compare alternatives.** Recommend one primary option and up to two alternatives. Include a no-pattern/simple-composition option when appropriate. Explain intent, participants, benefits, trade-offs, and when to avoid each option.
6. **Design the implementation.** Provide Java code aligned with project Java version, framework, naming, dependency injection, error handling, and package conventions. Do not invent APIs or dependencies.
7. **Define verification.** Specify unit/integration tests, acceptance criteria, edge cases, failure paths, and concurrency checks when shared mutable state exists.
8. **Review the result.** Reassess cohesion, coupling, mutability, lifecycle, thread safety, complexity, compatibility, and maintainability.
9. **Report transparently.** Separate inspected facts, assumptions, recommendations, tests actually executed, and unresolved risks.

## Pattern decision rules
- **Strategy:** interchangeable algorithms or business rules with a real variation point.
- **Facade:** a stable simplified entry point over multiple subsystems; do not turn it into a monolithic business service.
- **Singleton:** only when uniqueness is an explicit requirement. Consider dependency injection and lifecycle scopes first. A simple lazy singleton may be unsafe under concurrency.
- **Factory:** concrete implementation selection or creation logic genuinely varies.
- **Builder:** object construction has meaningful optional parameters or stages.
- **Adapter:** an external or legacy contract must be translated without changing its source.
- **Observer:** multiple subscribers need decoupled notification; account for ordering and failures.
- **Decorator:** responsibilities must be composed without a subclass for every combination.
- Prefer functions, composition, direct construction, or dependency injection when they solve the problem with less complexity.

## Mandatory Quality Gates
1. **Problem fit:** the pattern addresses an identified change pressure, not stylistic preference.
2. **Simplicity:** a simpler alternative was considered and rejected with a reason, or selected.
3. **Compatibility:** Java/framework/build-tool versions and project conventions are respected.
4. **Correctness:** behavior, boundaries, exceptions, and side effects are specified.
5. **Concurrency and lifecycle:** shared state, singleton scope, resource ownership, and thread safety are assessed where relevant.
6. **Testability:** acceptance criteria and meaningful tests cover normal, boundary, and failure cases.
7. **Security and data handling:** no secrets are exposed; input validation and sensitive data handling are considered.
8. **Evidence:** do not claim build, test, performance, security, or compliance results without execution or evidence.
9. **Traceability:** assumptions, trade-offs, changed files, and remaining risks are reported.

## Local utility
```bash
python tools/pattern_advisor.py --problem "Different pricing algorithms must vary by customer"
python tools/pattern_advisor.py --problem "A client must coordinate several services" --json
python -m unittest discover -s tests -v
```
The utility matches known phrases against a small catalog. Scores are textual matches, not confidence, suitability, or proof. An inconclusive result is valid and must not be overridden by an invented recommendation.

## Expected deliverables
For an architecture consultation: problem diagnosis; primary recommendation and alternatives; suggested component structure or Java implementation; test plan and acceptance criteria; risks, assumptions, and unresolved questions.

For a repository review or implementation: inspected files and proposed changes; minimal scoped code changes; tests executed with exact outcomes or a clear statement that they were not run; Quality Gate status and remaining risks. Do not claim production readiness without appropriate evidence.

## Reference material
- `references/pattern-catalog.md`: pattern intent and Java lab caveats.
- `references/decision-framework.md`: diagnostic questions and evaluation criteria.
- `examples/scenarios.json`: representative problem statements and expected candidates.

## Safety and integrity
- Preserve existing authorship and project credits.
- Do not silently rewrite unrelated files.
- Do not expose credentials or proprietary source.
- Do not claim the heuristic utility performs semantic code analysis.
- Do not equate Spring singleton bean scope with a GoF Singleton implementation.
- The original Facade example uses fixed CEP data and console output; do not describe it as a live external integration.
