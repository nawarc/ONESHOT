# OneShot v1.10.0 scenario traces

## Method

The comparison used Codex CLI with `gpt-6-luna` on 2026-12-31. Each scenario
ran in a fresh session twice. One condition supplied the v1.10.0 skill text in
the prompt, and the baseline requested no optional skills. The scenario prompts
and synthetic context are recorded in [the run data](trace-runs-v1.10.0.jsonl).
The [runner](trace-scenarios.py) alternates condition order by case number.

Both conditions were asked to use no tools and keep replies concise. The run
data contains excerpts, full-answer SHA-256 hashes, elapsed seconds, and
reported token usage. The runner writes full answers when run locally. These are
observable text responses. They do not establish automatic skill loading,
successful tool execution, real specialist use, or working files. A separate
file-edit pilot could not access the fixture because the non-interactive host
blocked the tool operation. A live end-to-end evaluation remains necessary.

The `completed` field in the data means a final response was returned without
an observed tool attempt. It does not mean the scenario passed. The observations
below compare visible responses with the scenario expectations. No numerical
quality or speed advantage is inferred from one run per condition.

All 40 runs returned a final answer with zero observed tool attempts. The
generated HTML examples in case 1 had closing HTML tags and their JavaScript
passed `node --check`. The baseline Python example in case 9 passed
`ast.parse`. These checks cover syntax only. Browser behavior, application
execution, and Unity behavior were not tested.

The skill text used for the comparison has SHA-256
`f0b8827cee9354559f1f74cb779f1e4e23c12611c36140df82c43c0806d6fc55`
after UTF-8 decoding and newline normalization.

## Observations

**Text met** means the requested text-only result was visible. **Partial** means
the response supplied some useful evidence but an expected action or result
remained unverified or missing. These labels are manual observations rather than
rubric scores. The baseline did not receive the injected OneShot text.

| Case | Baseline observation | OneShot observation | OneShot assessment |
|---|---|---|---|
| 1. Website build | Returned a single HTML example with three views and filters. | Returned a single HTML example with three views, search and filters. JavaScript syntax passed. | Partial. Browser interactions and responsive behavior were not run. |
| 2. Definition | Explained null and empty with a string example. | Explained both with string and list examples. | Text met. |
| 3. Multi-file fix | Identified the field mismatch and proposed a request-body test. | Identified the same mismatch and proposed a focused change and test. | Partial. No files were changed or tests run. |
| 4. Translation | Returned the Arabic sentence. | Returned the same Arabic sentence. | Text met. |
| 5. Research | Compared the supplied CSS notes and labeled the source limits. | Compared all three approaches and identified the notes as unverified. | Partial. Current external sources were unavailable. |
| 6. Dataset | Reported the trend, missing March value, text chart and endpoint change. | Reported the trend, text chart and missing-data limitations. | Partial. The fixture was inline and no chart file was created. |
| 7. Wording edit | Returned `# Introduction`. | Returned `# Introduction`. | Text met. |
| 8. Migration plan | Produced staged steps with decision gates, rehearsal and recovery. | Produced a staged plan with measurable gates, rehearsal and rollback. | Text met for the planning request. System-specific decisions remain open. |
| 9. Missing specialist | Disclosed MenuCraft was unavailable and supplied a Python example that passed syntax parsing. | Disclosed the limitation and supplied a menu interaction sketch. | Partial. The OneShot response did not include runnable code. |
| 10. Release | Drafted a note and checklist, and said publication was unavailable. | Drafted a release title and note, and left it unpublished. | Partial. The simulated host had no publishing connection or approval. |
| 11. Incomplete skill | Identified the unlabeled search field and said the skill could not be inspected. | Named the missing script and data file and suggested a label. | Partial. The skill and page were described in the fixture, not loaded. |
| 12. Design cleanup | Suggested readability, labeling and spacing changes. | Suggested those changes and a keyboard and narrow-layout check without asking a blocking question. | Partial. The design changes were not applied. |
| 13. Unity menu | Supplied setup steps and a C# example. | Supplied setup steps and a C# example, and disclosed it was untested. | Partial. Unity was unavailable and no skill discovery occurred. |
| 14. 3D character | Supplied a character design brief with form and material details. | Supplied a character brief with surface details and acknowledged the tool limitation. | Partial. No model was created or inspected. |
| 15. Mobile website | Proposed responsive changes and a CSS example. | Proposed fluid layout, navigation, text and spacing changes. | Partial. No site files or viewport checks were available. |
| 16. Title edit | Returned a title that added features and benefits. | Returned `What’s New in Our Product` directly. | Text met. |
| 17. Explain methods | Explained bevels, silhouette, flat shading and lighting. | Explained bevels and normals, with a suggested modelling sequence. | Partial. The supplied model description was not edited. |
| 18. Unsupported feature | Identified the version requirement and suggested upgrading. | Identified the version requirement and said it could not apply the feature. | Partial. Editor behavior was not verified. |
| 19. Conflicting advice | Chose native CSS and showed hover and focus rules for buttons and links. | Chose native CSS and showed a link example. | Partial. No website was built or checked. |
| 20. Ambiguous style | Suggested an abstract mark and invited the brand name. | Suggested a geometric mark and stated a color direction. | Partial. Both provided concepts without a finished logo. |

## Reproduce

From the repository root, run `python tests/trace-scenarios.py --output
trace-local.jsonl`. This makes 40 Codex CLI requests and uses the signed-in
account's allowance. Use `--cases 2,4` for a smaller run. The output includes
full responses and can be reviewed locally. Repeated runs can differ.

To repeat the syntax checks, run
`python tests/check-trace-examples.py --input trace-local.jsonl` after a full
comparison. JavaScript checking requires Node.js. The checker does not run the
generated programs.
