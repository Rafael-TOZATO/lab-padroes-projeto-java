# Agent operating instructions — Java Design Pattern Architect

Read `SKILL.md` before architecture recommendations or code changes. It defines the canonical workflow and mandatory Quality Gates.

## Supported agent environments
- **Claude Code:** follow this file as project guidance; use `SKILL.md` as the task procedure.
- **Cursor:** treat these instructions as repository rules and inspect applicable source before editing.
- **Gemini CLI:** load this file as project context and follow the Quality Gates.
- **Codex CLI:** use this file as repository guidance; run documented tests when changing executable code.
- **OpenClaw:** apply this workflow only when the active workspace grants repository and tool access; do not assume permissions.
- **GitHub Copilot:** follow repository-level guidance; keep suggestions scoped and validate generated changes.

Compatibility refers to portable Markdown instructions. It does not imply identical automatic discovery or execution by every host.

## Guardrails
1. Read `SKILL.md` and relevant references before proposing a design.
2. Inspect source, tests, build configuration, and conventions before editing.
3. Preserve original Java examples and attribution unless explicitly asked to change them.
4. Do not add patterns merely to increase abstraction. Prefer the simplest sufficient solution.
5. Treat `tools/pattern_advisor.py` as a deterministic keyword heuristic, not an LLM, static analyzer, compiler, or architecture validator.
6. Do not infer correctness from its score. Explain matched signals and limitations.
7. Never invent APIs, dependencies, runtime behavior, test results, or external integrations.
8. Do not claim code was built, executed, tested, secured, or benchmarked without evidence.
9. Avoid unrelated refactoring; keep diffs minimal and explain material changes.
10. Never commit secrets, tokens, personal data, generated caches, or local environment files.
11. Use synthetic data for security-sensitive examples and explain defensive scope.
12. Ask before destructive operations, dependency upgrades, public releases, or changes to external systems.

## Validation
```bash
python -m unittest discover -s tests -v
python tools/pattern_advisor.py --problem "Different algorithms must be selected at runtime" --json
```
If Java source changes, run project-appropriate compilation/tests when a build configuration is available. Report unavailable toolchains explicitly.

## Completion report
Summarize files inspected/changed, diagnosis and rationale, tests actually executed, Quality Gate status, assumptions, and remaining risks.
