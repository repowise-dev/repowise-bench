# Check or rerun a number

Start here if you want to check one claim from the repowise
[`docs/BENCHMARKS.md`](https://github.com/repowise-dev/repowise/blob/main/docs/BENCHMARKS.md).
Find the claim in the table, open its folder, and see whether you can rerun it
yourself. Some runs need a paid account that we cannot hand over. A few figures
have [no data here](#figures-with-no-data-here), and those are listed too.

Raw output is kept in git, including runs we later threw out. Two things are left
out: 49 MB of agent stdout logs that nothing is graded against, and the
CodeScaleBench transcripts, which were not kept (the per-trial metrics are here).

## Where each claim's data is

| Claim | Data | Can you rerun it? | Cost | Time |
|---|---|---|---|---|
| Explaining large codebases, CodeScaleBench | [`results/codescalebench_2026_11/`](../results/codescalebench_2026_11/RESULTS.md) | **The tables, yes**: one script, no account. New trials need the upstream tasks and a Claude account | $0 for the tables | seconds |
| Agent loop, Codex, 48 questions | [`results/bakeoff_2026_08/rung9/`](../results/bakeoff_2026_08/rung9/) | **Yes**, with a Codex subscription | ~$18 | ~5 h |
| Agent loop, Claude Code, 15 questions | [`results/bakeoff_2026_08/rung6/`](../results/bakeoff_2026_08/rung6/) | **Yes**, with a Claude subscription | ~$19 | ~3 h |
| Agent loop, local `qwen3:8b` | [`results/bakeoff_2026_08/rung6/`](../results/bakeoff_2026_08/rung6/) | **Yes**, no account at all | $0, Ollama on your own GPU | ~2 h |
| Agent loop, five models | [Pull request 42](https://github.com/repowise-dev/repowise-bench/pull/42), not merged yet | **Yes**, with accounts for the models | see its RESULTS.md | see its RESULTS.md |
| Finding the right files | [`results/bakeoff_2026_08/rung8/`](../results/bakeoff_2026_08/rung8/) | **Yes**, with an OpenAI key | a few dollars of embeddings | ~12 h serial, ~1.5 h at 8 workers |
| Call graph by language, 0.66 | [`g9-language-oracles/results/066/`](../graph/experiments/g9-language-oracles/results/066/README.md) | **Partly.** Counts, repository pins and the table script are here. The answer keys are not | $0 | seconds for the table |
| Call graph by language, 0.65 | [`g9-language-oracles/`](../graph/experiments/g9-language-oracles/README.md) | **Partly**, same reason | $0 | seconds for the table |
| Call graph against three other tools | [`g4-oracle-anchored/`](../graph/experiments/g4-oracle-anchored/README.md) | **Yes**, no account | $0 | see its README |
| Graph build time, memory and size | [`g6-build-cost/`](../graph/experiments/g6-build-cost/) | **Yes**, no account | $0 | see its README |
| Indexing Django, five tools | [`results/bakeoff_2026_08/rung4/`](../results/bakeoff_2026_08/rung4/) | **Yes**, no account for the other tools. Ours needs an OpenAI key | $0 to a few dollars | ~1 h |
| Indexing very large repositories | [`results/large_repos_2026_10/`](../results/large_repos_2026_10/README.md) | **Yes**, no account | $0 | 20 min to 2 h each |
| Loading one commit's context | [`results/bakeoff_2026_08/rung1/`](../results/bakeoff_2026_08/rung1/README.md) | **Yes**, no account | $0 | minutes |
| Shorter command output, distill | [`results/distill_2026_06/`](../results/distill_2026_06/README.md) | **Yes**, no account | $0 | minutes |
| Code health and later bugs | [`health-defect/`](../health-defect/) | **Yes** for the cross-project and PROMISE sets | $0 | ~1 h |
| Code health against CodeScene | [`health-defect/COMPARISON_REPORT.md`](../health-defect/COMPARISON_REPORT.md) | **Partly.** Needs a CodeScene account | licence cost | ~1 h |
| Performance bugs across functions | [`perf-detection/`](../perf-detection/) | **Partly.** The clippy arm was never run end to end | $0 | ~2 h |

If you have no accounts, start with the local `qwen3:8b` run, the commit context
run, the call graph comparison or the defect study.

## Figures with no data here

| Figure | What is missing |
|---|---|
| Test selection: 97.7%, 95.7% and 97.5% | The per-repository runs. The method is in the repowise docs |
| Routes, profiles and SQL matched to code | The runs. They include private code |
| Distill on `npm ci` (99.5%) and `terraform plan` (80.2%) | The captured output. Each is one capture |
| ClickHouse graph size, and lines of code and disk size for the large repositories | The saved output |
| Dart `pub` and Apex in the 0.65 call graph table | The saved counts |
| CodeScaleBench turns and total tool calls for every arm, and output tokens for the written-docs arm | The counts for most trials: they were in the transcripts. `recompute.py` lists the 21 figures this affects |

Until a run is published here, treat these as our word.

## Before any run

Two rules that produced wrong numbers here before we caught them, both of which
will produce wrong numbers for you too:

1. **No timed build runs while another process pool is alive.** Contention
   inflated one of our own index timings by 65%. `scripts/` has the preflight
   check that enforces this.
2. **Prove the arm was alive before recording a zero.** A dead server, a wrong
   tool name, or a broken output extractor all score exactly like a bad tool. The
   harness records `isError`, the served tool list, and response size per call so
   that a zero is always distinguishable from a failure. Do not remove those
   fields.

## Finding the right files

ContextBench, 112 instances, split into a 70-instance dev half and a 42-instance
sealed half. The split is pinned by instance id in
[`results/bakeoff_2026_08/dev_test_split.json`](../results/bakeoff_2026_08/dev_test_split.json)
and generated by
[`make_split.py`](../results/bakeoff_2026_08/make_split.py). **It was committed
before any tuning work started**, which is the property that makes the sealed
half worth anything. Check the commit date yourself rather than taking our word.

Arms and their tool allowlists are in [`configs/arms.yaml`](../configs/arms.yaml).
Every arm is given its **full advertised tool surface**. This rule exists because
we found we had handicapped Graphify to 1 of the 10 tools it serves, Serena to 3
of 29, and code-review-graph to 1 of 30, while our own arm ran a surface we had
picked. An arm you handicapped is not an arm you measured, and the rule applies
to us too.

Grading is deterministic against ContextBench gold spans. No LLM judge is
involved anywhere in this number.

## Agent loop, cost and adoption

Pre-registration:
[`configs/layerb_stratified_django.PREREGISTRATION.md`](../configs/layerb_stratified_django.PREREGISTRATION.md),
committed `83d970b` **before the run**. A pre-registration nobody can date is
worth nothing, so the commit hash and its timestamp are part of the artifact.

Config: [`configs/layerb_stratified_django.yaml`](../configs/layerb_stratified_django.yaml).
Runner: `harness/run_experiment.py`. Adoption is computed by
`harness/served_surface.py` and `harness/check_tool_calling.py`; per-slice
reporting by `harness/report_by_shape.py`.

Every arm receives a **byte-identical prompt**. The bare-agent control is
verified free of the operator's own hooks by `harness/env_isolation_probe.py`,
which carries a positive control, because a flag whose name says it isolates the
environment is not evidence that it did.

Judge agreement is measured, not assumed, by `harness/judge_agreement.py`. The
noise floor on django, measured 2026-08-05, is **0.69 points** of disagreement
between graders on the same answers, which is larger than every per-arm quality
effect in the run. That is why we publish the work-saved result and not a quality
result. **An earlier 0.46 was quoted here and in several result files for months
and is superseded**; anything still citing 0.46, or Go's 1.235, predates that
measurement. `results/bakeoff_2026_08/rung6/` carries the repeats it came from.

One consequence binds every future quality run and is worth stating here, because
it is the thing most likely to waste someone's money: a paired test is governed by
the **paired-delta standard deviation**, measured at **2.23** on one arm, not by
the judge's repeat noise. Sizing a run off 0.69 understates the required n by
roughly 10x. A 0.50-point effect needs about **156 pairs, not 15**.

## Indexing Django

[`results/bakeoff_2026_08/rung4/`](../results/bakeoff_2026_08/rung4/) holds the
install and index matrix, with the self-reported index statistics for every arm
in its own vocabulary.

Node and edge counts are **not comparable across arms** and no ratio should be
computed from them: each tool defines a node differently. The column is there for
completeness, not for scoring. The comparable figure is wall clock, and the
column that belongs beside it is what each tool built in that time.

Index repowise for a benchmark with all of these flags, every time:

```
--no-prose --embedder openai --max-file-pages 0 --no-workspace \
  --no-editor-setup --yes
```

plus `REPOWISE_SKIP_EDITOR_SETUP=1` and `DO_NOT_TRACK=1` in the environment.
There is one global `repowise` MCP key, and an unguarded `init` will repoint the
editor config of whoever runs it.

## What we will not claim

- Retrieval results are **retrieval**, not task success. Finding the right files
  is not writing better code, and we do not have a number for the second one.
- The answer quality column in the agent loop sits inside the judge's own noise. Failing to find a
  difference is not parity, and an equivalence claim needs a TOST, which has not
  been run.
- The August agent loop runs are on `django/django` or `pallets/flask` at one
  commit. Both are in every model's training data. CodeScaleBench covers more
  repositories, but it compares repowise with no tool, not with other tools.
- The published agent loop and retrieval results are Python and Go. Only the call graph scores
  cover TypeScript, Java, C#, Rust and the other languages.
- Codex was asked 48 questions. A pair counts only when both sides finished, so
  the results are on 44 questions, or 43 for some tools.
