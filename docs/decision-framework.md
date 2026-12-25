# Decision Framework

This document describes how OneShot decides whether to activate and how much
orchestration a task needs.

## A. Activation decision

Activate the full workflow when one or more of these are true:

- The user requests a substantial deliverable or implementation.
- Work spans multiple files, components, or dependent stages.
- Research must be structured and evidence-backed.
- Debugging requires tracing interactions across components.
- Files, datasets, or a codebase need meaningful analysis.
- The result requires a deliberate verification pass.

Use a lightweight response for greetings, simple facts, definitions, short
translations, tiny edits, and straightforward calculations.

## B. Effort selection

Assess four dimensions:

| Dimension | Lower effort signal | Higher effort signal |
|---|---|---|
| Complexity | One bounded operation | Many dependent components |
| Uncertainty | Requirements are clear | Important unknowns remain |
| Impact | Easy to reverse | High consequence or costly failure |
| Verification | Obvious correctness check | Multiple tests or evidence sources |

Choose the lightest mode that adequately handles the task:

- **Quick:** low complexity, low uncertainty, limited impact.
- **Balanced:** several steps, moderate uncertainty, or multiple deliverables.
- **Deep:** high complexity, high uncertainty, high impact, or explicit exhaustive
  requirements.
- **Auto:** evaluate the dimensions and choose without asking the user.

The level sets the depth of planning, the number of specialists and the amount of
verification; see the table in `SKILL.md`.

If signals conflict, prioritize impact and verification needs. If still uncertain,
choose Balanced.

## C. Clarification threshold

Ask a question only when the missing detail:
1. prevents a sound next step, or
2. creates a meaningful risk of incorrect work or significant rework.

Otherwise, make a reasonable assumption and disclose it where useful.

## D. Specialist selection

Select specialists based on task needs, not by habit. Choose the smallest useful
set. Do not load a specialist merely because it exists, and do not claim a
specialist was used unless the host confirms it was invoked.

Check the available skill list first, say which skills were chosen and which
relevant ones were skipped, and confirm that each chosen skill's files exist.

## E. Stop condition

Stop when:
- The agreed deliverables exist.
- Acceptance criteria are met or remaining gaps are disclosed.
- Important checks have been performed where possible.
- Further refinement has low expected value relative to its cost.
