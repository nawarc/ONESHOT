# Evaluation Protocol

Use the [scenarios](../tests/test-cases.md) and [rubric](evaluation-rubric.md)
to compare results with and without OneShot. A written scenario alone is not
evidence of a successful run.

## Set up a comparison

1. Pick scenarios covering a simple request, a substantial task, a missing
   capability, and an ambiguous request. Run more cases as resources permit.
2. Keep the host, model, settings, tools, initial files, and user prompt the
   same for both conditions. Start a fresh session for each run.
3. Enable the same OneShot version in the treatment session. Disable it in
   the baseline session using the host's supported controls. Record how you
   confirmed loading or non-loading. If you paste the skill into a prompt
   instead, label the result as a prompt comparison and record that limitation.
4. Repeat runs where practical and alternate the order of the conditions.
   Do not treat one pair as a reliable estimate of overall improvement.

## Record evidence

For each run, record the case number, date, host and model, skill version,
condition, available tools, activation evidence, output or artifact location,
checks performed, and relevant limitations. Score the rubric dimensions using
observed behavior. Use 1 and 3 for outcomes between the adjacent anchors.
Record elapsed time and token usage only when the host provides them.

Compare task completion and important failures before looking at total scores.
Report the number of runs and any missing data. Keep prompts and artifacts free
of private information when sharing results.

For a small text-only smoke comparison, run
`python tests/compare-text.py --model gpt-6-luna` from the repository root.
This makes six Codex CLI requests and uses your account's allowance. It injects
the skill text for one condition and requests no optional skills for the other.
It does not verify automatic loading or test file changes. Review the JSON
outputs manually. See the [v1.10.0 sample](../tests/results-1.10.0.md).

For repeated file-generation checks, see the
[v1.10.2 benchmark](../tests/benchmarks-v1.10.2.md). The model returns file
contents and the harness writes and checks them. Automatic skill loading and
tool-driven editing need separate evaluation.

## Run record

| Case | Condition | Host/model | Result and evidence | Checks | Score | Time/usage |
|---|---|---|---|---|---|---|
| Example only | OneShot or baseline | Record actual values | Link or summarize | Passed, failed, or unverified | 0–36 | If available |
