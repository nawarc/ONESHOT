# OneShot — AI Task Orchestration Skill

**Current skill version:** 1.10.3

**Type:** Agent-agnostic orchestration skill

OneShot is a lead orchestrator for substantial AI tasks. It turns a user's goal into a proportionate plan, identifies the specialist expertise and methods the task needs, coordinates available skills and tools, executes in dependency order, verifies important requirements, and delivers a usable result.

> **OneShot's principle:** the user describes the outcome; OneShot identifies the expertise needed to pursue it. Use the lightest workflow that can reliably complete the task, then be honest about what was and was not verified.

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#intent-to-expertise">Intent-to-Expertise</a> ·
  <a href="#effort-modes">Effort modes</a> ·
  <a href="#evaluation">Evaluation</a>
</p>

---

## Why OneShot?

Users often know what they want without knowing the specialist vocabulary, methods, or quality criteria that could help achieve it. A user may ask for a smooth 3D model without knowing the relevant modelling concepts, or request a polished website without knowing design-system terminology.

OneShot bridges that gap. It identifies relevant expertise and translates the user's intent into practical execution requirements—without making the user learn jargon or write an expert prompt.

## What it does

- **Activates proportionately** for meaningful multi-step tasks, not routine questions.
- **Selects effort automatically** and defaults to the lightest sufficient mode.
- **Translates intent into expertise** by identifying relevant domain concepts, methods, standards, and quality criteria.
- **Keeps jargon out of the way** by applying useful terminology internally and explaining practical benefits in plain language.
- **Discovers relevant specialists** from the host's actual available skills and uses those that add distinct value.
- **Looks for missing skills** when they would materially improve a Balanced or Deep task and discovery is available. It asks before installation and continues when current capabilities are sufficient.
- **Plans around outcomes** with constraints, dependencies, risks, and acceptance criteria.
- **Executes in dependency order** while reducing duplicate work.
- **Verifies deliverables** against the user's intent and distinguishes tested results from assumptions.
- **Reports limitations honestly** when the host lacks a required tool, skill, or capability.

## Quick start

See **[docs/QUICK-START.md](docs/QUICK-START.md)** for installation notes, example tasks, effort modes, and a practical checklist for confirming that OneShot is actually running.

### Install in Claude

1. Download this repository. Put its files in a folder named `oneshot` and ZIP that folder for upload. Keep `SKILL.md`, `docs/`, and `tests/` together.
2. In Claude, open the Skills area in Settings/Customize.
3. Choose the available option to add or upload a skill.
4. Upload the ZIP and enable OneShot.
5. Start a new task and check that the skill is loaded.

For an Agent Skills-compatible package, the skill directory must be named `oneshot` to match the `name` in `SKILL.md`. Keep `SKILL.md` at that folder's root.

Interface labels can change. Follow the current controls shown in your account.

### Use with another agent platform

Load `SKILL.md` through that platform's supported skill or instruction mechanism. Include supporting documentation when packaged skill folders are supported. Confirm that the host actually loaded the skill; publishing a repository or providing its URL does not activate it.

## How it works

For an eligible task, OneShot follows this sequence:

1. **Activate** as the lead orchestrator before specialist work begins.
2. **Select effort** using Auto by default.
3. **Understand intent** and identify the actual domain, desired outcome, constraints, and success conditions.
4. **Map expertise** to relevant techniques, specialist knowledge, standards, and quality criteria.
5. **Discover specialists** and available tools that can apply that expertise.
6. **Plan and execute** in dependency order using concrete, feasible actions.
7. **Verify** the result against the user's intent and acceptance criteria.
8. **Deliver** the result with plain-language benefits and honest limitations.

The workflow scales to the task. Greetings, simple facts, short translations, tiny edits, and straightforward calculations should receive a direct lightweight response.

## Intent-to-Expertise

The user should not need to know specialist terminology to get useful specialist-level help.

**Example request:** “Make a smooth, detailed 3D character.”

OneShot should infer that the task may require appropriate modelling and surface-quality considerations, then decide which methods are relevant to the chosen software, geometry, and intended result. Concepts such as subdivision, smoothing, topology, or normal handling are examples—not an automatic checklist. OneShot should only select methods that fit the actual task and available tools.

**Example request:** “Build a modern website for a gaming community.”

OneShot may identify needs such as information architecture, responsive layout, visual hierarchy, reusable components, interaction states, accessibility, and performance. It translates these into concrete implementation and review criteria rather than simply inserting jargon into a prompt.

### Default user experience

- Apply relevant technical concepts internally when they improve execution.
- Explain practical benefits in ordinary language.
- Surface terminology when it affects a meaningful user choice, trade-off, limitation, or learning goal.
- Do not add complexity just to sound professional.
- Do not claim a method was applied unless it was actually used and, where possible, checked.

See **[Intent-to-Expertise Engine](docs/intent-to-expertise.md)** for the detailed behavior and decision rules.

## Effort modes

| Mode | Intended use | Workflow depth |
|---|---|---|
| **Auto** | Default for most requests | Chooses the lightest sufficient mode |
| **Quick** | Bounded, low-ambiguity tasks | Short plan and focused check |
| **Balanced** | Normal substantial work | Steps, acceptance criteria, expertise mapping, relevant specialists, and requirement checks |
| **Deep** | Complex, ambiguous, high-impact, or exhaustive work | Dependencies, risks, deeper expertise discovery, edge cases, failure checks, and a second review pass |

Auto is the default. Users can explicitly request Quick, Balanced, or Deep when they want a different depth.

## Example

**Request:** “Build a responsive website for a gaming community with a homepage, games catalogue, search and filters, and a community page.”

A good OneShot run should identify deliverables and constraints, select a proportionate effort level, map the relevant design and engineering expertise, discover useful available skills, plan the implementation, build the site, check key interactions and responsive behavior, and explain anything that could not be tested.

The exact specialists, techniques, and tools depend on the task and host environment.

## What OneShot does not promise

OneShot improves orchestration instructions; it cannot override the host platform.

- It cannot force a host to load a skill or guarantee automatic routing.
- It cannot create agents or tools that the host does not provide.
- It cannot guarantee that a selected technique is supported by a particular environment.
- It cannot guarantee a fixed token reduction, response speed, or cost saving.
- It does not claim tests passed unless they were actually run.

If OneShot is not loaded by the host, it is not running. Use a supported routing rule or explicit activation mechanism and verify that the host has loaded it.

## Documentation

| Resource | What it covers |
|---|---|
| [Quick Start](docs/QUICK-START.md) | Installation, first task, and practical validation |
| [Intent-to-Expertise Engine](docs/intent-to-expertise.md) | Intent interpretation, expertise mapping, and plain-language transparency |
| [Decision Framework](docs/decision-framework.md) | Activation, effort selection, and clarification threshold |
| [Quality Gates](docs/quality-gates.md) | Scope, expertise, plan, execution, verification, and delivery checks |
| [Agent Adaptation](docs/agent-adaptation.md) | Working across different host capabilities |
| [Evaluation Rubric](docs/evaluation-rubric.md) | Scoring behavior based on observable evidence |
| [Behavioral Test Cases](tests/test-cases.md) | Twenty-one written scenarios for checking expected behavior |
| [Changelog](CHANGELOG.md) | Version history |

## Evaluation

The repository includes twenty-one written behavioral scenarios and a scoring rubric. They are evaluation materials—not proof that the scenarios have already been executed or that every host supports the same capabilities.

Use the test cases to inspect intent preservation, expertise relevance, jargon handling, activation, specialist honesty, planning, verification, and delivery. The [evaluation protocol](docs/evaluation-protocol.md) explains how to compare runs with and without OneShot and record evidence.

The [v1.10.0 scenario traces](tests/traces-v1.10.0.md) summarize all 20 scenarios
in a text-only comparison. They include limitations and links to run evidence.

The [v1.10.2 file benchmark](tests/benchmarks-v1.10.2.md) compares the baseline,
v1.10.1, and v1.10.2 across repeated file-generation tasks. The harness writes
the generated files and checks their contents.

Run `python tests/validate.py` from the repository root to check local document links, version consistency, and scenario structure. This checks repository structure, not agent behavior.

## Repository structure

```text
ONESHOT/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── docs/
│   ├── QUICK-START.md
│   ├── agent-adaptation.md
│   ├── decision-framework.md
│   ├── evaluation-rubric.md
│   ├── evaluation-protocol.md
│   ├── intent-to-expertise.md
│   └── quality-gates.md
└── tests/
    ├── compare-text.py
    ├── trace-scenarios.py
    ├── check-trace-examples.py
    ├── trace-runs-v1.10.0.jsonl
    ├── traces-v1.10.0.md
    ├── results-1.10.0.md
    ├── test-cases.md
    └── validate.py
```

## Contributing

Suggestions, issue reports, and improvements are welcome. Include the expected behavior, what happened instead, and the host capabilities relevant to the result. Avoid posting private prompts, credentials, personal data, or confidential project material.

## License

MIT. See [LICENSE](LICENSE).
