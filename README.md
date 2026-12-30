# OneShot — AI Task Orchestration Skill

**Current skill version:** 1.8.0  
**Type:** Agent-agnostic orchestration skill

OneShot is a lead orchestrator for substantial AI tasks. It turns a goal into a proportionate plan, coordinates relevant specialist skills when the host makes them available, carries out the work in dependency order, verifies important requirements, and delivers a usable result.

> **OneShot's principle:** use the lightest workflow that can reliably complete the task—then be honest about what was and was not verified.

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#effort-modes">Effort modes</a> ·
  <a href="#evaluation">Evaluation</a>
</p>

---

> **Tip:** OneShot works better with the Impeccable skill for user interface work.

## Why OneShot?

Substantial AI work often involves more than generating an answer. It can require understanding constraints, selecting tools, coordinating specialist knowledge, managing dependencies, checking results, and explaining limitations.

OneShot provides a consistent workflow for that work without forcing every request through a heavyweight process.

## What it does

- **Activates proportionately** for meaningful multi-step tasks, not routine questions.
- **Selects effort automatically** and defaults to the lightest sufficient level.
- **Discovers relevant specialists** from the host's actual available skills and uses every installed one that adds something.
- **Suggests missing skills** in any field (reports, websites, games, Unity and more) when one would clearly help. It searches by itself on Balanced and Deep tasks, and asks before installing, and gives short steps if it cannot install.
- **Checks skill completeness** instead of assuming referenced scripts or supporting files exist.
- **Plans around outcomes** with constraints, dependencies, risks, and acceptance criteria.
- **Executes in dependency order** while reducing duplicate work.
- **Verifies deliverables** and distinguishes tested results from assumptions.
- **Reports limitations honestly** when the host lacks a required tool, agent, or capability.

## Quick start

See **[docs/QUICK-START.md](docs/QUICK-START.md)** for installation notes, example tasks, effort modes, and a practical checklist for confirming that OneShot is actually running.

### Install in Claude

1. Download this repository as a ZIP, or prepare a ZIP containing the skill package.
2. In Claude, open the Skills area in Settings/Customize.
3. Choose the available option to add or upload a skill.
4. Upload the ZIP and enable OneShot.
5. Start a new task and check that the skill is loaded.

Interface labels can change. Follow the current controls shown in your Claude account. Keep `SKILL.md` at the root of the uploaded skill package.

### Use with another agent platform

Load `SKILL.md` through that platform's supported skill or instruction mechanism. Include supporting documentation when packaged skill folders are supported. Confirm that the host actually loaded the skill; publishing a repository or providing its URL does not activate it.

## How it works

For an eligible task, OneShot follows this sequence:

1. **Activate** as the lead orchestrator before specialist work begins.
2. **Select effort** using Auto by default.
3. **Discover specialists** and load only relevant skills that are actually available.
4. **Plan** the outcome, constraints, deliverables, dependencies, and checks.
5. **Execute** the work in dependency order.
6. **Verify** important requirements and report what was genuinely checked.
7. **Deliver** the result, usage instructions, and relevant limitations.

The workflow scales to the task. Greetings, simple facts, short translations, tiny edits, and straightforward calculations should receive a direct lightweight response.

## Effort modes

| Mode | Intended use | Workflow depth |
|---|---|---|
| **Auto** | Default for most requests | Chooses the lightest sufficient mode |
| **Quick** | Bounded, low-ambiguity tasks | Short plan and focused check |
| **Balanced** | Normal substantial work | Steps, acceptance criteria, relevant specialists, and requirement checks |
| **Deep** | Complex, ambiguous, high-impact, or exhaustive work | Dependencies, risks, edge cases, failure checks, and a second review pass |

Auto is the default. Users can explicitly request Quick, Balanced, or Deep when they want a different depth.

## Example

**Request:** “Build a responsive website for a gaming community with a homepage, games catalogue, search and filters, and a community page.”

A good OneShot run should identify the deliverables, choose a proportionate effort level, discover relevant design or development skills if they are available, plan the implementation, build the site, check key interactions and responsive behavior, and explain anything that could not be tested.

The exact specialists and tools depend on the host environment.

## What OneShot does not promise

OneShot improves orchestration instructions; it cannot override the host platform.

- It cannot force a host to load a skill or guarantee automatic routing.
- It cannot create agents or tools that the host does not provide.
- It cannot bypass higher-priority platform or system instructions.
- It cannot guarantee a fixed token reduction, response speed, or cost saving.
- It does not claim tests passed unless they were actually run.

If OneShot is not loaded by the host, it is not running. Use a supported routing rule or explicit activation mechanism and verify that the host has loaded it.

## Documentation

| Resource | What it covers |
|---|---|
| [Quick Start](docs/QUICK-START.md) | Installation, first task, and practical validation |
| [Decision Framework](docs/decision-framework.md) | Activation, effort selection, and clarification threshold |
| [Quality Gates](docs/quality-gates.md) | Scope, plan, execution, verification, and delivery checks |
| [Agent Adaptation](docs/agent-adaptation.md) | Working across different host capabilities |
| [Evaluation Rubric](docs/evaluation-rubric.md) | Scoring behavior based on observable evidence |
| [Behavioral Test Cases](tests/test-cases.md) | Thirteen scenarios for checking expected behavior |
| [Changelog](CHANGELOG.md) | Version history |

## Evaluation

The repository includes thirteen written behavioral scenarios and a scoring rubric. They are evaluation materials—not proof that the scenarios have already been executed or that every host supports the same capabilities.

Use the test cases to inspect activation, effort selection, specialist honesty, planning, verification, and delivery. Record the host and available capabilities when comparing results.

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
│   └── quality-gates.md
└── tests/
    └── test-cases.md
```

## Contributing

Suggestions, issue reports, and improvements are welcome. Include the expected behavior, what happened instead, and the host capabilities relevant to the result. Avoid posting private prompts, credentials, personal data, or confidential project material.

## License

MIT. See [LICENSE](LICENSE).
