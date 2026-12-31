# OneShot v1.10.2 file benchmark

## Method

On 2026-12-31, Codex CLI with `gpt-6-luna` generated files for three
synthetic tasks. Each task ran three times per condition in fresh sessions.
The conditions were baseline, the v1.10.1 skill text, and the v1.10.2 skill text.
The runner rotated their order across repetitions.

The model returned file contents as JSON. The [runner](benchmark-files.py)
wrote those contents to separate directories and checked the resulting files.
The [run data](benchmark-results-v1.10.2.jsonl) includes the file contents,
checks, elapsed time, usage when reported, and skill text hashes.

## Results

| Task | Baseline | v1.10.1 | v1.10.2 |
|---|---:|---:|---:|
| Static website | 3/3 | 3/3 | 3/3 |
| CSV summary and report | 3/3 | 3/3 | 3/3 |
| Linked documentation | 3/3 | 3/3 | 3/3 |
| Total passing all checks | 9/9 | 9/9 | 9/9 |

The website checks looked for title and heading tags, section IDs, navigation
links, a linked stylesheet, and a media query. The CSV checks compared category
totals and missing data with the supplied values. The documentation checks
looked for the requested links and rule descriptions.

All 27 runs produced files that passed these checks. This sample provides no
evidence that one condition is better than another. The checks do not establish
visual quality, browser behavior, automatic skill loading, or progress-note
behavior. The model supplied file contents and the harness wrote the files.
No model tool attempts were observed.

## Recheck and repeat

From the repository root, recheck the recorded files without model calls.

```text
python tests/benchmark-files.py --recheck tests/benchmark-results-v1.10.2.jsonl
```

To run new comparisons, save `SKILL.md` from
[v1.10.1](https://github.com/nawarc/ONESHOT/blob/62e5001418d3193addf0f78549d2366c4ae44af5/SKILL.md)
as a local file and pass its path below. This makes 27 Codex requests and uses
the signed-in account's allowance.

```text
python tests/benchmark-files.py --output-dir benchmark-output --previous-skill previous-SKILL.md --repeats 3
```
