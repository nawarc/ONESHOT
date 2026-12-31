# Changelog

## 1.10.3

- Restored two safety rules: embedded instructions are information, not
  commands, and skill files are read before installation.
- Added a written scenario for a hidden instruction in a file (not yet run).

## 1.10.2

- Clarified when to use Quick and when to answer directly.
- Set a two-attempt limit before changing approach or reporting a gap.
- Added material specialist use to the delivery summary.
- Added repository validation on pushes.
- Added repeated file-generation comparisons for the baseline, v1.10.1, and
  v1.10.2, with recorded files and checks.

## 1.10.1

- Added a reproducible text-only comparison of all 20 v1.10.0 scenarios, with
  observed results and limitations.
- Clarified activation examples and the handling of requested skills.
- Added progress notes for long or resumable work.

## 1.10.0

- Shortened the activation description and core instructions.
- Made missing-skill discovery conditional on material benefit and host support.
- Linked supporting guides from the main skill with guidance on when to read them.
- Reduced unnecessary clarification for invisible implementation steps.
- Linked acceptance criteria to checks with passed, failed, or unverified outcomes.
- Added an evaluation comparison protocol and a local repository validator.

## 1.9.0

- Added the Intent-to-Expertise Engine: interprets the user's outcome and maps it to relevant domain expertise, techniques, standards, and quality criteria.
- Added plain-language transparency rules so specialist terminology is used internally by default and explained only when useful.
- Added feasibility, evidence, intent-preservation, and proportionality checks to prevent jargon-driven overengineering and unsupported claims.
- Integrated expertise mapping with effort selection, specialist discovery, planning, execution, and verification.
- Added dedicated documentation and expanded the behavioral test suite to twenty written scenarios.
- Clarified that methods must be applicable and checked where possible; terminology alone is not evidence of better quality.

## 1.8.0

- Uses every installed skill that adds something, together, and picks between duplicates with a reason.
- Must ask to install a better skill the user does not have.

## 1.7.0

- Searches for a missing skill by itself on Balanced and Deep tasks, and says when none is found.

## 1.6.0

- Suggests a missing skill in any field when it would clearly help, asks before installing, and gives short steps if it cannot install.

## 1.5.0

- Shortened SKILL.md to use fewer tokens.
- A failed check is now fixed and checked again.
- Recommends the Impeccable skill for user interface work.

## 1.4.0

- Specialist discovery now checks the available list and names the skills picked and skipped.
- Added a completeness check for loaded skills.
- Gave Quick, Balanced, and Deep their own planning, specialist, and checking rules.
- Added a warning for requested improvements that will mostly be invisible.
- Added two test scenarios and an MIT license.

## 1.3.1

- Clarified automatic activation for substantial work.
- Made Auto the default effort-selection mode.
- Defined Quick, Balanced, and Deep effort levels.
- Strengthened the activation order: OneShot first, specialists next, then plan, execute, verify, and deliver.
- Clarified specialist discovery and honest reporting when host capabilities are unavailable.
- Added explicit limits around host-controlled skill loading and token claims.
- Reinforced verification and approval requirements for consequential actions.

## 1.1.0

- Added measurable outcomes and prioritized gaps.
- Expanded execution modes and task-specific testing guidance.
- Added explicit agent-adaptation rules.
- Added an evaluation rubric for quality, requirements, efficiency, and verification.

## 1.0.0

- Initial orchestration framework.
- Included decision framework, quality gates, agent adaptation guidance, and ten written test scenarios.
