# CodeScaleBench understand tasks, November 2026

Claude Code with Haiku 4.5 answered questions about large codebases, with and without
repowise. The questions and graders come from
[CodeScaleBench](https://github.com/sourcegraph/CodeScaleBench), which we did not write.

**[RESULTS.md](RESULTS.md)** has the findings and what went against us.
**[TABLES.md](TABLES.md)** has every table and every task.

## Check a number

```bash
python results/codescalebench_2026_11/recompute.py
```

It needs Python 3.10 or later and nothing else. It rebuilds the tables from
[data/trials.csv](data/trials.csv), then compares them with the published figures in
[data/published.json](data/published.json) and lists any that differ.

| File | What it holds |
|---|---|
| [data/trials.csv](data/trials.csv) | One row per trial, 146 trials, all four arms |
| [data/tasks.csv](data/tasks.csv) | All 44 understand tasks: which ran, which were picked for the 9-task run and why, which were skipped and why |
| [data/index_cost_keyless.csv](data/index_cost_keyless.csv) | Build time and compute cost of the 24 keyless indexes |
| [data/index_cost_docs.csv](data/index_cost_docs.csv) | Cost of the 9 indexes with written docs and embeddings |
| [data/published.json](data/published.json) | The figures on the benchmark page |
| [PROMPTS.md](PROMPTS.md) | The exact text added to the prompt in the repowise arms |

## What is not here

- **Transcripts and raw harness output.** The working copy was removed before this folder was
  made. The per-trial rows come from the report tables written on the day of each run.
- **Turns and total tool calls for every trial.** They survive for 46 of 146 trials. Output tokens
  survive for all but 8 docs trials and the one timed-out trial. An empty cell means the value was
  not kept.
- **Task prompts and graders.** Read them
  [upstream](https://github.com/sourcegraph/CodeScaleBench/tree/21f6e82f0c7f53a1998662248ee5a117505e9b3f/benchmarks/csb/understand).

So 21 published figures cannot be recomputed here: turns and total tool calls for all three arms, and
output tokens for the docs arm. `recompute.py` lists them.

## Setup

| | |
|---|---|
| Benchmark | CodeScaleBench at `21f6e82`, Harbor 0.1.45 |
| Agent | Claude Code 2.1.330, headless, `claude-haiku-4-5-20251001`, no tool restrictions |
| repowise | commit `4575e7a`, `repowise init --no-prose --commit-limit 1000` |
| Docs arm | documentation by `gpt-6-luna` (`repowise generate`), OpenAI embeddings, written `get_answer` replies |
| Trials | 2 per task and arm, compared in pairs by task |
| Dates | 22 November 2026, both runs |

| Arm in `trials.csv` | Meaning |
|---|---|
| `baseline` | The benchmark's own baseline config, no MCP server |
| `keyless` | A free index, the `CLAUDE.md` that `repowise init` writes, and a prompt that says to call repowise first. The full source stays in place |
| `docs` | The same, plus written docs and semantic search. 9 tasks |
| `keyless_grep_first` | The keyless index with an earlier prompt that prefers grep for exact names. 4 trials on 2 tasks, left out of every table |

The docs run reused the baseline and keyless trials of the 31-task run.

## How things are counted

- **Input tokens** include cache reads and writes.
- **Cost** is Claude Code's own API-equivalent figure. The docs arm adds what OpenAI charged at query time.
- **Shell searches** are Bash commands that run `grep`, `rg`, `find`, `ls` or similar, plus the Grep and Glob tools.
- **Pooled change** compares the sum of task means. **Per-task change** is the geometric mean of
  the task ratios with a 95% t-interval. It leaves out a task where either side averages zero.
- **Accuracy** passes when the 95% interval of the paired score change stays above -0.05. That
  margin was fixed before the run.
- **Excluded trials.** 80 sessions failed at the first turn on an expired login and were run again. One keyless trial of
  `django-template-inherit-recall-001` hit the 600 second limit. It is in the file, marked not valid.

## Grader fixes

`reward` is the benchmark's score. `reward_fixed` corrects the graders below, in every arm. Every
hit was read by hand.

| Task | Problem | Fix |
|---|---|---|
| ccx-domain-155, 156, 157 | The expected file list no longer matches the task's own ground truth, so correct answers score near zero | File F1 against the task's `tests/ground_truth.json` |
| envoy-request-routing-qa-001 | A check for wrong claims also matches correct text such as `newStream(response_decoder, ...)` | 0.05 returned when the text was correct |
| cilium-ebpf-fault-qa-001 | Two checks for wrong claims ignore the word "no" | 0.05 returned per check when the text was correct |
| kafka-contributor-workflow-001 | A check for wrong claims matches any mention of Maven | 0.05 returned when the text was correct |

Left as they are: fuzzy name matching in ccx-onboard-search-210 and 213, and a flink trial
(`Uzshmse`) that scored zero on recall because the grader could not read its answer format.
