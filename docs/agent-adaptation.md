# Agent Adaptation Guide

OneShot is designed to be agent-agnostic. Its workflow and expertise mapping must adapt to the host's actual capabilities rather than assuming a particular tool ecosystem.

## Capability discovery

Before delegating or selecting a tool-dependent method, determine whether the host supports:
- Discovering installed or marketplace skills.
- Loading specialist instructions.
- Calling tools or connected services.
- Delegating to independent agents.
- Running code or tests.
- Inspecting generated files and outputs.
- Accessing authoritative documentation or research sources when needed.

Do not infer tool availability from general model knowledge.

## Expertise adaptation

### Host has broad domain knowledge but few tools
Use the model's available knowledge to identify sensible methods and translate them into instructions. Be clear when a method is conceptual advice rather than an executed operation.

### Host supports specialist skills
Use explicitly requested skills when available and honor relevant user preferences. Use the expertise map to select other skills that add distinct value. Assign clear responsibilities and reconcile conflicting recommendations. Verify required files and scripts exist.

### Host supports tools but not agents
Use tools directly and retain orchestration responsibility. Do not describe tool calls as independent-agent delegation.

### Host supports neither discovery nor delegation
Proceed using available capabilities. Do not invent specialist availability. State material limitations rather than pretending specialists were loaded.

### Host has automatic skill routing
Use the skill description and activation rules to improve discoverability. Do not claim this guarantees routing; host selection remains outside the skill's control.

## Translating technical methods

- Use precise terminology in tool or specialist instructions when it improves accuracy.
- Convert methods into concrete actions and observable checks.
- Prefer the simplest feasible approach that meets the user's requirements.
- If a method depends on software version, environment, permissions, or configuration, verify those prerequisites when possible.
- Do not claim a method was applied merely because it appeared in a prompt or plan.

## Truthfulness rules

- Do not fabricate tool availability, specialist use, standards, or successful tool execution.
- Do not claim tests passed unless they were run.
- Do not claim a skill was loaded unless there is evidence it was loaded.
- Distinguish a plan from completed work.
- Distinguish a proposed test from an executed test.
- Distinguish domain knowledge from the ability to perform an operation in the current host.
