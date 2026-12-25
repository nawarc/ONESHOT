# OneShot

**Version:** 1.4.0  
**Type:** Agent-agnostic task orchestration skill

OneShot is a lead orchestrator for substantial AI tasks. It selects an appropriate
effort level, coordinates relevant specialist skills when available, plans and
executes the work, verifies important requirements, and delivers the result.

## What it does

- Automatically activates for substantial multi-step work.
- Selects the lightest sufficient effort: Auto, Quick, Balanced, or Deep.
- Discovers and coordinates relevant specialist skills when the host supports it,
  names the ones it picks or skips, and checks that their files exist.
- Plans around outcomes, constraints, dependencies, and acceptance criteria.
- Executes in dependency order while avoiding duplicate work.
- Verifies deliverables and reports what was actually tested.

## What it does not promise

OneShot cannot force a host platform to load a skill, create unavailable agents,
override higher-priority instructions, or guarantee exact token savings. Automatic
skill selection is controlled by the host. If the skill is not loaded, it is not
running.

## Repository structure

```text
OneShot/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── docs/
│   ├── decision-framework.md
│   ├── quality-gates.md
│   ├── agent-adaptation.md
│   └── evaluation-rubric.md
└── tests/
    └── test-cases.md
```

## Install in Claude

1. Download the ZIP package or use the skill folder.
2. In Claude, open the Skills area in Settings/Customize.
3. Choose the option to add or upload a skill.
4. Upload the ZIP and enable OneShot.
5. Start a new substantial task to test activation.

The exact labels in Claude's interface may change. The installable skill's core
instructions are in `SKILL.md`; the other files document its design and evaluation.

## Use in other agent platforms

Add `SKILL.md` using the platform's supported skill or instruction mechanism.
Check that the platform actually loads the skill. If automatic routing is not
supported, use an explicit activation phrase or a platform-level routing rule.

## Example

Request: "Build a website for a gaming community."

OneShot picks an effort level, names the skills it will use, plans the steps,
builds the site, tests it, and reports what was and was not checked.

## Effort modes

| Mode | Intended use |
|---|---|
| Auto | Default; chooses the lightest sufficient effort |
| Quick | Bounded, low-ambiguity tasks |
| Balanced | Normal substantial work |
| Deep | Complex, ambiguous, high-impact, or exhaustive work |

## Evaluation

See `tests/test-cases.md` for twelve written behavioral scenarios and
`docs/evaluation-rubric.md` for a scoring rubric. These are evaluation materials,
not evidence that the cases have already been executed.

## Versioning

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
