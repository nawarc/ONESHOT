# Decision Framework

This document describes how OneShot decides whether to activate, how much orchestration a task needs, and what expertise to bring to it.

## A. Activation decision

Activate the full workflow when one or more of these are true:

- The user requests a substantial deliverable or implementation.
- Work spans multiple files, components, or dependent stages.
- Research must be structured and evidence-backed.
- Debugging requires tracing interactions across components.
- Files, datasets, or a codebase need meaningful analysis.
- The result requires a deliberate verification pass.

Use a lightweight response for greetings, simple facts, definitions, short translations, tiny edits, and straightforward calculations.

## B. Effort selection

Assess four dimensions: complexity, uncertainty, impact, and verification needs.

Choose the lightest mode that adequately handles the task:

- **Quick:** low complexity, low uncertainty, limited impact.
- **Balanced:** several steps, moderate uncertainty, or multiple deliverables.
- **Deep:** high complexity, high uncertainty, high impact, or explicit exhaustive requirements.
- **Auto:** evaluate the dimensions and choose without asking the user.

The level also sets the depth of intent interpretation and expertise mapping. Quick uses only obvious, high-value expertise; Balanced maps relevant domains and methods; Deep examines dependencies, competing approaches, risks, and edge cases. If signals conflict, prioritize impact and verification needs. If still uncertain, choose Balanced.

## C. Intent-to-expertise decision

For substantial work:

1. Identify the user's outcome, context, constraints, and success conditions.
2. Identify the relevant domain(s), including cross-domain dependencies.
3. Select techniques, standards, specialist knowledge, and quality criteria only when they materially help.
4. Check whether the host and available tools can apply the selected methods.
5. Translate them into concrete steps and acceptance checks.
6. Reassess when new evidence or failures change the best approach.

Do not use a fixed terminology checklist. A method is not useful merely because it sounds advanced. Preserve the user's intent and avoid unnecessary jargon.

## D. Clarification threshold

Ask a question only when the missing detail prevents a sound next step, creates a meaningful risk of incorrect work or major rework, or requires a user preference for a consequential trade-off.

Otherwise, make a reasonable assumption and disclose it where useful. Do not ask beginners to choose technical methods they cannot reasonably assess when a safe, conventional default exists.

## E. Specialist selection

Select specialists based on the expertise map and task needs, not by habit. Choose every useful skill that adds distinct value. Do not load a specialist merely because it exists, and do not claim a specialist was used unless the host confirms it was invoked.

Check the available skill list first and confirm that each chosen skill's required files exist. Report choices when they matter to the result. On Balanced and Deep tasks, search for a missing skill only when it would materially improve the result and the host supports discovery. Ask before installation; continue if the current capabilities suffice.

## F. Stop condition

Stop when the agreed deliverables exist, the result addresses the user's original intent, acceptance criteria are met or gaps are disclosed, important checks have been performed where possible, and further refinement has low expected value relative to its cost.
