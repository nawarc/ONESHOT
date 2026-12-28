# OneShot Quick Start

OneShot is intended to lead substantial tasks from planning through verification. Once the host has loaded the skill, it should activate automatically for tasks that need multiple meaningful steps.

## 1. Install the skill

### Claude

1. Download this repository as a ZIP, or prepare a ZIP containing the skill package.
2. Open Claude's Skills area in Settings/Customize.
3. Choose the available option to add or upload a skill.
4. Upload the ZIP and enable OneShot.
5. Start a new conversation or task after enabling it.

Claude's interface labels can change. Follow the current controls shown in your account. Keep `SKILL.md` at the skill package root.

### Another agent platform

Use the platform's supported skill or instruction import mechanism to load `SKILL.md`. Include the supporting documentation when the platform supports packaged skill folders. Verify that the host actually loaded the skill; a repository link alone does not activate it.

## 2. Give it a substantial task

Examples include:

- Build a multi-page website with working interactions.
- Implement a feature across several files.
- Research a technical topic and prepare a sourced report.
- Diagnose a bug that crosses frontend and backend components.
- Analyze a dataset and validate the conclusions.

Simple definitions, short translations, tiny edits, and straightforward calculations should stay lightweight.

## 3. What a good run looks like

For a substantial task, OneShot should:

1. Activate before specialist work begins.
2. Select the lightest sufficient effort mode automatically.
3. Discover only relevant specialist skills that the host actually makes available.
4. If a missing skill would clearly help, name it with its source and ask whether to install it.
5. State a concise plan and observable acceptance criteria.
6. Execute in dependency order.
7. Check the result, fix failed checks, and report what was actually tested.
8. Deliver the result with important limitations clearly stated.

## 4. Understand the effort modes

| Mode | Use |
|---|---|
| Auto | Default; chooses the lightest sufficient level |
| Quick | Small, bounded work with low ambiguity |
| Balanced | Normal multi-step work |
| Deep | Complex, ambiguous, high-impact, or explicitly exhaustive work |

Auto is the default. A user can explicitly request Quick, Balanced, or Deep when they want a different depth.

## 5. Check whether it really worked

Do not judge activation only by a phrase saying "OneShot activated." Look for observable behavior:

- Did the task genuinely need multiple steps?
- Did the assistant select a proportionate effort level?
- Were specialist skills discovered from the host's actual available list?
- Were unavailable tools or skills disclosed instead of invented?
- Was there a practical plan and clear acceptance criteria?
- Was the output inspected or tested where possible?
- Did the final report distinguish completed work from untested assumptions?

Use [the behavioral test cases](../tests/test-cases.md) and [the evaluation rubric](evaluation-rubric.md) for a more systematic review.

## Important limitations

OneShot cannot force a host to load a skill, guarantee that automatic routing selects it, create unavailable agents, or override platform instructions. It also cannot guarantee a particular token reduction. Those capabilities and measurements depend on the host environment.

When the host does not load OneShot, it is not running. Use the host's supported routing or explicit activation mechanism and verify that the skill is loaded.
