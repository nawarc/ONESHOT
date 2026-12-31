# OneShot Quick Start

OneShot leads substantial tasks from planning through verification. Once the host has loaded the skill, it should activate for tasks that need multiple meaningful steps.

## 1. Install the skill

### Claude

1. Download this repository and place its files in a folder named `oneshot`. Keep `SKILL.md` and the supporting `docs/` and `tests/` folders together, then ZIP the folder if your host requires an upload.
2. Open Claude's Skills area in Settings/Customize.
3. Choose the available option to add or upload a skill.
4. Upload the ZIP and enable OneShot.
5. Start a new conversation or task after enabling it.

Claude's interface labels can change. Follow the current controls shown in your account. Keep `SKILL.md` at the skill package root.

### Another agent platform

Use the platform's supported skill or instruction import mechanism to load `SKILL.md`. Include supporting documentation when the platform supports packaged skill folders. Verify that the host actually loaded the skill; a repository link alone does not activate it.

## 2. Give it a substantial task

Examples include:
- Build a multi-page website with working interactions.
- Implement a feature across several files.
- Research a technical topic and prepare a sourced report.
- Diagnose a bug that crosses frontend and backend components.
- Analyze a dataset and validate the conclusions.
- Create a 3D asset from a plain-language description.

Simple definitions, short translations, tiny edits, and straightforward calculations should stay lightweight.

## 3. What a good run looks like

For a substantial task, OneShot should:

1. Activate before specialist work begins.
2. Select the lightest sufficient effort mode automatically.
3. Understand the user's outcome, context, and constraints.
4. Identify relevant domain expertise and translate it into concrete actions.
5. Discover only specialist skills that the host actually makes available.
6. Search for a missing skill only if it would materially help and discovery is available. Ask before installation; continue when the current capabilities suffice.
7. State a concise plan and observable acceptance criteria.
8. Execute in dependency order.
9. Check the result against the user's intent, fix failed checks, and report what was actually tested.
10. Deliver the result with plain-language benefits and important limitations.

## 4. See how intent-to-expertise works

Try: “Create a smooth, detailed 3D character. I don't know the technical terms.”

A good run should identify relevant modelling and surface-quality considerations based on the actual software and desired result. It should use suitable methods when feasible, not dump a list of advanced terms or assume every possible technique is necessary.

Try: “Make my website look professional and work well on phones.”

A good run should translate this into relevant design and engineering requirements such as responsive behavior, visual hierarchy, accessible interactions, and consistent components—then check the implemented result.

By default, technical terms are used internally when they improve precision. OneShot explains practical benefits in plain language and surfaces terminology when it helps with a real decision or when the user asks to learn.

## 5. Understand the effort modes

| Mode | Use |
|---|---|
| Auto | Default; chooses the lightest sufficient level |
| Quick | Small, bounded work with low ambiguity |
| Balanced | Normal multi-step work with relevant expertise mapping |
| Deep | Complex, ambiguous, high-impact, or explicitly exhaustive work |

Auto is the default. A user can explicitly request Quick, Balanced, or Deep when they want a different depth.

## 6. Check whether it really worked

Do not judge activation only by a phrase saying “OneShot activated.” Look for observable behavior:

- Did the task genuinely need multiple steps?
- Did the assistant preserve the user's actual goal and constraints?
- Did it identify relevant expertise rather than add impressive-sounding jargon?
- Were selected methods feasible with the host's actual capabilities?
- Were specialist skills discovered from the host's actual available list?
- Were unavailable tools or skills disclosed instead of invented?
- Was there a practical plan and clear acceptance criteria?
- Was the output inspected or tested where possible?
- Did the final report distinguish completed work from untested assumptions?

Use [the behavioral test cases](../tests/test-cases.md) and [the evaluation rubric](evaluation-rubric.md) for a more systematic review.

## Important limitations

OneShot cannot force a host to load a skill, guarantee that automatic routing selects it, create unavailable agents, or override platform instructions. It cannot guarantee that every method is available in a given environment or promise a particular token reduction. Those capabilities and measurements depend on the host environment.

When the host does not load OneShot, it is not running. Use the host's supported routing or explicit activation mechanism and verify that the skill is loaded.
