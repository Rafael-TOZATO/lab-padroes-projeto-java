<div align="center">
  <img src="./assets/banner-skill.gif" width="100%" alt="Java Design Pattern Architect animated banner" />
</div>

# Java Design Pattern Architect

**Make better Java architecture decisions. Diagnose the change pressure, compare design alternatives, implement with intent, and validate with tests.**

A practical Agent Skill for developers and engineering teams working with Java, object-oriented design, and GoF patterns. It combines a guided architectural workflow, deterministic local triage, reference material, and tests.

<p align="center">
  <a href="https://www.java.com/"><img src="https://img.shields.io/badge/Java-17%2B-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java 17+" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" /></a>
  <img src="https://img.shields.io/badge/Agent_Skill-Agensi.io-4F70F5?style=for-the-badge" alt="Agensi.io Agent Skill" />
  <img src="https://img.shields.io/badge/MCP-Adapter_Optional-64748B?style=for-the-badge" alt="MCP adapter optional" />
  <img src="https://img.shields.io/badge/Quality_Gates-Verified-0EA5E9?style=for-the-badge" alt="Quality Gates defined" />
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-Compatible-CC785C?style=flat-square" alt="Claude Code" />
  <img src="https://img.shields.io/badge/Cursor-Compatible-111827?style=flat-square" alt="Cursor" />
  <img src="https://img.shields.io/badge/Gemini_CLI-Compatible-4285F4?style=flat-square" alt="Gemini CLI" />
  <img src="https://img.shields.io/badge/Codex_CLI-Compatible-10A37F?style=flat-square" alt="Codex CLI" />
  <img src="https://img.shields.io/badge/OpenClaw-Compatible-7C3AED?style=flat-square" alt="OpenClaw" />
  <img src="https://img.shields.io/badge/GitHub_Copilot-Compatible-181717?style=flat-square&logo=githubcopilot" alt="GitHub Copilot" />
</p>

> **Integration note:** this package uses portable Markdown instructions and a local Python utility. It does not bundle an MCP server. MCP workflows require a separately configured adapter. Compatibility badges indicate instruction portability, not automatic installation or identical host behavior.

## What it does
- Diagnoses architectural pressure before naming a pattern.
- Compares Strategy, Facade, Singleton, Factory, Builder, Adapter, Observer, and Decorator.
- Explains intent, benefits, trade-offs, and when not to use each pattern.
- Produces implementation guidance aligned with project Java/framework versions.
- Defines tests, acceptance criteria, and review checks.
- Offers a dependency-free Python CLI for deterministic candidate triage.

## Quick start
1. Copy or install this skill in a supported coding-agent workspace.
2. Open the target Java project and provide requirements, source files, and constraints.
3. Ask the agent to diagnose the problem before recommending a pattern.

### Example prompt
```text
Review this Java service. Pricing behavior varies by customer segment and the current implementation uses nested conditionals.
Inspect the relevant classes and tests. Compare Strategy with a simpler alternative, recommend one option,
show the smallest maintainable implementation, define acceptance tests, and report risks.
Do not claim tests passed unless you execute them.
```

## Run the local triage utility
Requires Python 3.10+. No third-party packages are required.
```bash
python tools/pattern_advisor.py --problem "Different pricing algorithms must vary by customer"
python tools/pattern_advisor.py --problem "A client must coordinate several services" --json
python -m unittest discover -s tests -v
```
Scores are textual match counts, not probabilities or architectural proof. Validate every candidate against real code and requirements.

## Architecture
```text
.
├── AGENTS.md
├── SKILL.md
├── README.md
├── assets/
│   ├── banner-skill.gif
│   └── teaser-skill.mp4
├── examples/scenarios.json
├── references/
│   ├── decision-framework.md
│   └── pattern-catalog.md
├── scripts/generate_media.py
├── src/one/digitalinnovation/gof/
│   ├── facade/
│   ├── singleton/
│   └── strategy/
├── tests/
│   ├── test_pattern_advisor.py
│   └── test_skill_package.py
└── tools/pattern_advisor.py
```

## Quality Gates
A recommendation is complete only when problem fit, simplicity, compatibility, correctness, concurrency/lifecycle, testability, security/data handling, evidence, and traceability have been considered. See [SKILL.md](SKILL.md) for the complete checklist.

The repository CI runs Python unit tests and a CLI JSON smoke check. Passing Python checks does not certify Java examples, runtime performance, security, or production readiness.

## Media
- Animated cover: [assets/banner-skill.gif](assets/banner-skill.gif)
- 10-second promotional teaser with synthesized AAC audio: [assets/teaser-skill.mp4](assets/teaser-skill.mp4)

## Author & Official Channels
<p align="center">
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/Agensi_Store-View_Skills-5865F2?style=for-the-badge" alt="Agensi Store" /></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GitHub-Repositories-181717?style=for-the-badge&logo=github" alt="GitHub" /></a>
  <a href="https://linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn" /></a>
  <a href="https://tozato-ai-core.vercel.app"><img src="https://img.shields.io/badge/Tozato_AI_Core-Visit-000000?style=for-the-badge&logo=vercel" alt="Tozato AI Core" /></a>
  <a href="https://tozato-dev-hub.vercel.app"><img src="https://img.shields.io/badge/Dev_Hub-Visit-2563EB?style=for-the-badge" alt="Dev Hub" /></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/Medium-Articles-000000?style=for-the-badge&logo=medium" alt="Medium" /></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail" alt="Email" /></a>
</p>

**Rafael Ornelas Tozato** · Java Architecture · Quality Governance · Data & AI

## Credits
The original Java lab is derived from [digitalinnovationone/lab-padroes-projeto-java](https://github.com/digitalinnovationone/lab-padroes-projeto-java). Existing source attribution is preserved. The Agent Skill, triage utility, references, tests, and packaging documentation are maintained in this repository.
