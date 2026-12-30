# Agent Adaptation Guide

OneShot is designed to be agent-agnostic. Its workflow must adapt to the host's
actual capabilities rather than assuming a particular tool ecosystem.

## Capability discovery

Before delegating, determine whether the host supports:
- Discovering installed or marketplace skills.
- Loading specialist instructions.
- Calling tools or connected services.
- Delegating to independent agents.
- Running code or tests.
- Inspecting generated files and outputs.

Use only capabilities that are actually available in the current environment.

## Adaptation patterns

### Host supports specialist skills
Discover every skill that adds something, load them after OneShot activation, and assign
clear bounded responsibilities. Reconcile conflicting recommendations before
delivery.

### Host supports tools but not agents
Use tools directly and retain orchestration responsibility. Do not describe tool
calls as independent-agent delegation.

### Host supports neither discovery nor delegation
Proceed using the model's available capabilities. State material limitations
rather than pretending that specialists were loaded.

### Host has automatic skill routing
Use the skill description and activation rules to improve discoverability. Do
not claim this guarantees routing; host selection remains outside the skill's
control.

## Truthfulness rules

- Do not fabricate tool availability or successful tool execution.
- Do not claim tests passed unless they were run.
- Do not claim a skill was loaded unless there is evidence it was loaded.
- Distinguish a plan from completed work.
- Distinguish a proposed test from an executed test.
