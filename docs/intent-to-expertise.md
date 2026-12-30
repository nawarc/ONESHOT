# Intent-to-Expertise Engine

## Purpose

The Intent-to-Expertise Engine bridges the gap between ordinary user language and the specialist knowledge needed to complete a substantial task. Users should be able to describe the outcome they want without knowing professional terminology or how to write an expert prompt.

OneShot identifies relevant expertise and translates it into practical execution requirements. The engine is a reasoning and orchestration process, not a claim that every host has a separate knowledge database, expert agent, or automatic prompt-rewriting tool.

## Operating sequence

### 1. Interpret the user's intent

Identify the desired outcome and deliverables, domain and subdomains, audience and context, environment, explicit constraints and exclusions, observable success conditions, and unknowns that could materially affect the result.

Keep explicit requirements separate from assumptions. Do not silently add features or change the user's goal.

### 2. Map the domain

Determine which disciplines are involved. A website may involve product thinking, information architecture, visual design, frontend engineering, accessibility, and performance. A 3D task may involve modelling, geometry, materials, lighting, and rendering. These are examples, not mandatory checklists.

For cross-domain tasks, map only the parts that affect the requested outcome.

### 3. Select expertise

Consider specialist concepts, techniques, standards, workflows, and review criteria. Select a method only when it is relevant, appropriate to context, feasible with available tools, likely to improve a meaningful quality attribute or reduce a real risk, and possible to explain or evaluate without inventing evidence.

Prefer authoritative documentation and established practice when external research is needed. Do not turn every task into research.

### 4. Translate expertise into actions

Convert selected knowledge into concrete instructions, such as implementation constraints, a suitable algorithm or architecture, a sequence of operations, tool or specialist responsibilities, quality checks, acceptance criteria, or a meaningful question when a user decision is required.

Technical terms may be used internally or in specialist-facing instructions when they improve precision. They are not a substitute for explaining the actual action.

### 5. Apply and reassess

During execution, check whether the selected method remains appropriate. New information, tool limitations, failed checks, or changed requirements may require a different approach. Reuse relevant discoveries and avoid repeating the same analysis.

### 6. Verify against intent

Check both whether the selected technical method was actually applied, where observable, and whether the resulting deliverable meets the user's original outcome and acceptance criteria.

A technically sophisticated implementation can still be wrong if it does not satisfy the user's request.

## User-facing transparency

Default to plain language. Describe the benefit, not a list of jargon.

For example:
- Less useful: “Applied anisotropic filtering and normal-map refinement.”
- Better: “Adjusted texture sampling and surface details so materials remain clearer at oblique viewing angles.”

Mention the technical term when the user asks to learn, the term is needed to compare options, a decision or trade-off depends on it, or it helps explain a real limitation or compatibility issue.

Do not hide consequential decisions. If the method affects cost, performance, maintainability, compatibility, safety, or the user's requested style, explain the trade-off and ask when their preference is needed.

## Anti-patterns

Avoid adding jargon to a prompt without changing execution; applying a technique because it sounds advanced; treating examples as universal checklists; assuming a tool supports a method without checking; claiming a method was applied when it was only proposed; overengineering simple requests; changing the user's goal to fit a preferred workflow; or asking users to choose technical options they cannot reasonably evaluate when a safe, conventional default exists.

## Relationship to OneShot workflow

The engine informs existing stages; it does not replace them:
- **Effort:** depth of expertise discovery scales with Quick, Balanced, or Deep.
- **Specialists:** expertise mapping informs which available skills are useful.
- **Planning:** selected methods become concrete steps and acceptance criteria.
- **Execution:** tools and specialists apply feasible methods.
- **Verification:** checks validate both method application and user outcome.
- **Delivery:** explain results and meaningful trade-offs in accessible language.

## Capability limits

The engine cannot guarantee expert-level results, create unavailable expertise, or force a host to load skills. It must adapt to the model's knowledge, available tools, and evidence. If a domain is unfamiliar or a method cannot be validated, disclose uncertainty and use a conservative approach.
