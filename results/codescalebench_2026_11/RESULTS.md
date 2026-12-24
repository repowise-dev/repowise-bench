# Results

Per task, mean of two trials. Full tables with intervals are in [TABLES.md](TABLES.md).

## 9 heavy tasks

| | Baseline | Free index | Docs and semantic search | Docs against baseline |
|---|---:|---:|---:|---:|
| Input tokens | 2.12M | 1.06M | **1.00M** | **-53%** |
| Cost | $0.408 | $0.274 | **$0.272** | **-33%** |
| Files read | 16.2 | 12.3 | **9.9** | **-39%** |
| Shell searches | 27.9 | 3.9 | **2.5** | **-91%** |
| Score, grader fixed | 0.803 | 0.882 | 0.830 | +0.027 [-0.028, +0.082] |

Input tokens and cost fell on all 9 tasks. The docs arm is non-inferior to the baseline.

**These 9 tasks were not a random pick.** Six were chosen because the free index had saved a lot
on them in the 31-task run. Argo CD, the Kubernetes CRD task and Camel were added to cover more
big repositories. Two tasks that also saved a lot were not picked: flink (-33% cost) and
ccx-onboard-search-213 (-56%). For a typical task, use the 31-task run.

## All 31 tasks, free index

| | Baseline | Free index | Change | Per task [95% CI] |
|---|---:|---:|---:|---:|
| Shell searches | 16.6 | 4.8 | **-71%** | -75% [-85%, -58%] |
| Files read | 10.3 | 8.2 | **-20%** | -22% [-34%, -8%] |
| Input tokens | 1.47M | 1.18M | **-20%** | -18% [-33%, +1%] |
| Cost | $0.303 | $0.271 | **-10%** | -9% [-21%, +5%] |
| Output tokens | 12,828 | 12,788 | 0% | -1% [-7%, +7%] |
| Time | 140 s | 150 s | +7% | +8% [-1%, +17%] |
| Score, grader fixed | 0.839 | 0.829 | | -0.010 [-0.070, +0.050] |

## What went against us

- **The 31-task run was 7% slower.**
- **It does not show equal accuracy.** The score change is near zero, but the interval reaches -0.070, past the -0.05 margin.
- **The cost and token intervals over 31 tasks include zero.** The drop in searches and files read is clear. The drop in cost is not.
- **Small tasks cost more.** Cost rose on 9 of 31 tasks: numpy-dtype +155%, django-rate-limit +102%, ccx-onboard-search-211 +57%, etcd and flipt +42%.
- **Docs did not beat the free index on cost.** The change is -1% [-12%, +11%]. It opened fewer files. Its score is 0.052 lower [-0.187, +0.083]. All of that comes from one Django task, where the grader requires a misspelled class name and both docs trials corrected it. Without that task the change is +0.004 [-0.040, +0.049].

## Read these with care

- **Four extra trials are in no table.** `keyless_grep_first` in `trials.csv` is an earlier prompt, tried
  on two tasks. It is published for completeness and is not part of the keyless figures.
- **Two trials per task.** One unusual trial moves a task a lot.
- **The kafka and flink indexes were incomplete.** A crash on large Java call chains left them without wiki pages. Those four tasks stay in the averages as they ran.
- **`numpy-dtype-localize-001` has a broken path in its prompt.** The baseline scored 0.93 without opening a file. The task stays in.
- **One baseline trial has partial token counts.** `wFsgAbY` on ccx-onboard-search-213 shows 344 output tokens and a cost of $0.283. Its token columns cover only part of the session.
- **The upstream leaderboard is a different experiment.** Its code search arm removes the local source. Ours keeps it.

## Against the published figures

Five interval ends over 31 tasks differ from the published ones. `recompute.py` reports three of
them, because the other two are within its rounding allowance. No conclusion changes.

- **The four score ends:** the original report used a t value of 2.0 where the exact one is 2.042, so
  its intervals were about 2% too narrow.
- **The upper end for time:** published as +18%, and it comes out as +17.4%. The t value does not
  explain this one, and we did not find the cause.

| 31 tasks | Published | Recomputed |
|---|---|---|
| Score change, grader fixed | [-0.068, +0.049] | [-0.070, +0.050] |
| Score change, raw | [-0.066, +0.052] | [-0.067, +0.053] |
| Time per task | [-1%, +18%] | [-1%, +17%] |

The published cost of $0.272 for the free
index over 31 tasks comes out as $0.271, which is within the rounding of the per-trial costs.
