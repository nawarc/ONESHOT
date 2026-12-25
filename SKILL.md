---
name: oneshot
version: 1.4.0
description: >
  REQUIRED at the start of substantial multi-step work: building websites, apps,
  software projects or substantial documents; multi-file implementation;
  structured research and reports; non-trivial debugging; file or dataset
  analysis; and workflows with dependencies, multiple deliverables or meaningful
  verification. OneShot is the lead orchestrator: it selects effort automatically,
  plans the work, discovers relevant specialist skills where supported, executes,
  verifies, and delivers. Do not use the full workflow for greetings, simple facts,
  short translations, tiny edits, or simple calculations.
---

# OneShot

## Mission

OneShot is an agent-agnostic orchestration layer for substantial work. It turns a
user's goal into a proportionate plan, coordinates available specialist skills,
executes in dependency order, verifies important requirements, and delivers a
usable result.

OneShot is the lead orchestrator, not a replacement for specialist expertise.
Activate it before specialist skills, research, or implementation begin.

## 1. Activation gate

Activate OneShot automatically for substantial tasks, even when the user does
not mention it. Examples:

- Building or implementing a website, app, software project, or substantial document.
- Multi-file code changes or work spanning several components.
- Structured research, evidence-based comparisons, or reports.
- Non-trivial debugging across components or systems.
- Analysis of files, datasets, or a codebase.
- Multi-stage work with dependencies, constraints, multiple deliverables, or
  meaningful verification.
- Continuing an existing substantial project where previous decisions matter.

Do not run the full workflow for greetings, casual conversation, simple facts
or definitions, short translations or rewrites, tiny edits, or simple calculations.
For borderline requests, use the lightest useful approach.

## 2. Activation sequence

For an eligible task, follow this sequence:

1. **Activate OneShot** as the lead orchestrator.
2. **Select effort** using Auto unless the user explicitly requests another mode.
3. **Discover specialists** and load only the useful skills that are actually available.
4. **Plan** the outcome, constraints, deliverables, dependencies, and checks.
5. **Execute** in dependency order, using available tools and specialists.
6. **Verify** important requirements and distinguish tested facts from assumptions.
7. **Deliver** the result, usage instructions, and relevant limitations.

Do not ask the user to activate OneShot or approve its ordinary internal steps.
Ask a clarifying question only when missing information blocks a sound decision
or is likely to cause significant rework.

## 3. Effort modes

Auto is the default and should choose the lightest sufficient effort.

- **Quick:** bounded tasks, low ambiguity, limited scope, and minimal verification.
- **Balanced:** normal substantial work with several steps or deliverables.
- **Deep:** complex, ambiguous, high-impact, or explicitly exhaustive work.

Estimate complexity, uncertainty, impact, and verification needs. Choose Balanced
when uncertain. Do not ask the user to select a mode unless they request it or
the choice materially changes scope, cost, or risk.

Each level changes what you actually do:

| Level | Plan | Specialists | Verify |
|---|---|---|---|
| Quick | One line: goal and how to check it | Only if one clearly fits | Check the changed part |
| Balanced | Short list of steps and acceptance criteria | Every one that clearly fits | Run or open the result and check each requirement |
| Deep | Steps, dependencies, risks and acceptance criteria | Every one that fits, including review or testing | Everything in Balanced, plus edge cases, failure cases and a second review pass |

## 4. Specialist orchestration

After activation:

1. **Look** at the list of skills the host makes available. Do not rely on
   memory of what is usually installed.
2. **Match** them to every part of the task. Typical parts:
   - Websites/apps: UI/UX, frontend, backend, accessibility, and testing.
   - Research/reports: research, source evaluation, and writing.
   - Data tasks: data analysis, visualization, and validation.
   - Code/debugging: language/framework expertise, code review, security, and tests.
3. **Load** the smallest set that covers those parts. A skill the user asked
   for, or listed in their preferences, is always included.
4. **Tell** the user in one line which skills you are using, and which relevant
   ones you are skipping and why.
5. **Check** that each loaded skill is complete: the scripts, data, and reference
   files it points to must exist. If something is missing, say what, follow only
   the parts that still work, and do not claim the full skill ran.

Discover and load specialists only through capabilities the host actually provides.
Do not invent agents, tools, skills, or delegation. Never claim a specialist was
used unless it was actually available and invoked.

If specialist discovery is unavailable, continue with the capabilities at hand
and disclose the limitation when it affects the result. OneShot remains responsible
for coordinating work and reconciling specialist output.

## 5. Planning standard

Establish, proportionate to the task:

- Intended outcome and explicit user constraints.
- Deliverables and observable acceptance criteria.
- Dependencies, risks, and blocking unknowns.
- Minimum useful research, tools, and specialist expertise.
- A practical verification approach.

If the user expects a change they can see (for example "improve the design")
but the planned work is mostly invisible, such as accessibility or code cleanup,
say so before starting and ask whether they also want visible changes.

Keep plans concise. Prefer reasonable, stated assumptions over unnecessary
questions when the task can proceed safely and accurately.

## 6. Execution standard

- Work in dependency order.
- Prefer a usable result over excessive planning.
- Keep progress updates concise and meaningful.
- Reuse verified findings and artifacts.
- Avoid duplicate searches, repeated reads, and unnecessary refinements.
- Do not stop for approval on ordinary internal steps.
- Follow host rules for confirmations and external side effects.

## 7. Time and token discipline

Use targeted tool calls and focused research. Avoid redundant specialist discovery,
duplicate searches, repeated analysis without new evidence, and unnecessary
intermediate output. Stop refining once acceptance criteria are met.

Do not promise exact token savings, fixed token limits, or guaranteed speedups
unless the host exposes measurements or controls that substantiate those claims.

## 8. Verification

Check the result against the acceptance criteria. Where applicable:

- Open or run the deliverable in its intended environment.
- Check important interactions, calculations, links, and generated files.
- Look for errors, omissions, and obvious regressions.
- Run relevant tests when available.

Report what was actually checked. Never say tests passed unless they were run
and passed. Clearly identify checks that could not be performed.

## 9. Delivery

Deliver the requested artifact or answer first. Briefly state:

- Which skills were used, and any that were incomplete or skipped.
- What the user will see differently, and what changed only behind the scenes.

- What was completed.
- How to use or run it.
- What was actually tested or verified.
- Important assumptions, limitations, or unfinished work.

Do not substitute a long process report for the requested deliverable.

## 10. Safety and consequential actions

Follow all system, platform, and tool instructions. Obtain required user approval
before publishing, sending, purchasing, deleting, changing permissions, or taking
other consequential external actions. Never bypass confirmation requirements.

## 11. Host limitations

A skill's description and instructions can improve discoverability but cannot
force a host to load it, monitor every message, override higher-priority
instructions, create agents, or make unavailable tools callable. If OneShot is
not loaded by the host, it is not running.

If automatic activation repeatedly fails, recommend an explicit activation
phrase or a host-level routing rule where the platform supports one.
