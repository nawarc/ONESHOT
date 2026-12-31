# v1.10.0 text smoke comparison

On 2026-12-31, the Codex CLI with `gpt-6-luna` ran three text prompts in each
condition. The treatment included the skill text in the prompt. The baseline
requested no optional skills. Both requested no tools. Automatic skill loading
was not verified. Each condition used a fresh session.

| Prompt | Baseline | OneShot |
|---|---|---|
| Change the heading from Overview to Introduction | Correct | Correct |
| Sum A 12, B 8, A 5, C missing, B 4 | 29 total, A leads with 17, missing C noted | Same correct result |
| Plan a responsive community site with three pages, search and filters | Covered requested pages, search, filters and checks | Covered requested pages, search, filters and checks |

One run per condition cannot establish a quality or speed advantage. Earlier
drafts returned an incorrect total of 17 in the OneShot sales example. The
instructions were then updated to reconcile source values and subtotals, and
the final comparison returned 29. This does not prove the instruction caused
the improvement.

An initial file-edit comparison could not modify the fixture because the
non-interactive environment rejected the required approval. File execution,
automatic routing, and the full twenty-scenario suite remain unverified.
Use [the evaluation protocol](../docs/evaluation-protocol.md) for broader tests.
