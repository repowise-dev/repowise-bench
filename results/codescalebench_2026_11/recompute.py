"""Recompute the CodeScaleBench tables from data/trials.csv.

    python results/codescalebench_2026_11/recompute.py           # print the tables and the check
    python results/codescalebench_2026_11/recompute.py --write   # also rewrite TABLES.md

Every arm is averaged over its trials of a task first, then tasks are compared in pairs.
Pooled change is the change in the sum of those task means. The per-task figure is the
geometric mean of the task ratios with a 95% t-interval on the logs, and it leaves out a
task where either side averages zero. Standard library only.
"""
import csv
import json
import math
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARGIN = -0.05
# Two-sided 95% t values by degrees of freedom. The original report used 2.0 for 30.
T95 = {3: 3.18, 4: 2.78, 6: 2.45, 7: 2.36, 8: 2.31, 24: 2.06, 29: 2.045, 30: 2.042}
METRICS = [
    ("shell_searches", "Shell searches (grep, find, ls)"),
    ("read_calls", "Read calls"),
    ("files_read", "Distinct files read"),
    ("input_tokens", "Input tokens incl. cache"),
    ("output_tokens", "Output tokens"),
    ("total_cost", "Cost, API-equivalent $"),
    ("tool_calls", "Tool calls, repowise included"),
    ("turns", "Turns"),
    ("agent_seconds", "Agent wall time, s"),
]


def load(name):
    with open(HERE / "data" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(value):
    return float(value) if value not in ("", None) else None


def task_means(trials):
    """{(task, arm): {metric: mean or None}} over valid trials. A metric with a gap is None."""
    groups = {}
    for t in trials:
        if t["valid"] != "yes":
            continue
        row = {k: num(t[k]) for k, _ in METRICS if k != "total_cost"}
        row["total_cost"] = num(t["cost_usd"]) + (num(t["openai_cost_usd"]) or 0.0)
        row["reward"], row["reward_fixed"] = num(t["reward"]), num(t["reward_fixed"])
        groups.setdefault((t["task"], t["arm"]), []).append(row)
    return {
        key: {m: None if any(r[m] is None for r in rows) else st.mean(r[m] for r in rows) for m in rows[0]}
        | {"_cost": sum(r["total_cost"] for r in rows), "_points": sum(r["reward_fixed"] for r in rows)}
        for key, rows in groups.items()
    }


def interval(values):
    m = st.mean(values)
    half = T95[len(values) - 1] * st.stdev(values) / math.sqrt(len(values))
    return m, m - half, m + half


def compare(means, base, arm, tasks):
    """Paired comparison of two arms over `tasks`."""
    out = {"n": len(tasks)}
    for metric, _ in METRICS:
        pairs = [(means[t, base][metric], means[t, arm][metric]) for t in tasks]
        if any(b is None or a is None for b, a in pairs):
            out[metric] = None
            continue
        b, a = st.mean(p[0] for p in pairs), st.mean(p[1] for p in pairs)
        logs = [math.log(y / x) for x, y in pairs if x and y]
        geo = [100 * (math.exp(v) - 1) for v in interval(logs)]
        out[metric] = {
            "base": b, "arm": a, "pooled_pct": 100 * (a / b - 1),
            "geo_pct": geo[0], "geo_low": geo[1], "geo_high": geo[2], "geo_tasks": len(logs),
            "median_pct": st.median(100 * (y / x - 1) for x, y in pairs if x),
            "lower": sum(y < x for x, y in pairs),
        }
    for metric in ("reward", "reward_fixed"):
        delta, low, high = interval([means[t, arm][metric] - means[t, base][metric] for t in tasks])
        out[metric] = {
            "base": st.mean(means[t, base][metric] for t in tasks),
            "arm": st.mean(means[t, arm][metric] for t in tasks),
            "delta": delta, "low": low, "high": high, "non_inferior": low > MARGIN,
        }
    per_point = {
        a: sum(means[t, a]["_cost"] for t in tasks) / sum(means[t, a]["_points"] for t in tasks) for a in (base, arm)
    }
    out["cost_per_point"] = {
        "base": per_point[base], "arm": per_point[arm], "pooled_pct": 100 * (per_point[arm] / per_point[base] - 1),
        "lower": sum(
            means[t, arm]["_cost"] / means[t, arm]["_points"] < means[t, base]["_cost"] / means[t, base]["_points"]
            for t in tasks
            if means[t, arm]["_points"] and means[t, base]["_points"]
        ),
    }
    return out


def all_comparisons():
    means = task_means(load("trials.csv"))
    tasks = load("tasks.csv")
    wide = [t["task"] for t in tasks if t["in_31_task_run"] == "yes"]
    heavy = [t["task"] for t in tasks if t["in_9_task_run"] == "yes"]
    typo = "django-composite-field-recover-001"
    return means, heavy, {
        "31_keyless_vs_baseline": compare(means, "baseline", "keyless", wide),
        "9_keyless_vs_baseline": compare(means, "baseline", "keyless", heavy),
        "9_docs_vs_baseline": compare(means, "baseline", "docs", heavy),
        "9_docs_vs_keyless": compare(means, "keyless", "docs", heavy),
        "8_docs_vs_keyless": compare(means, "keyless", "docs", [t for t in heavy if t != typo]),
    }


def fmt(metric, value):
    if metric in ("total_cost", "cost_per_point"):
        return f"${value:.3f}"
    return f"{value:,.0f}" if value >= 100 else f"{value:.1f}"


def pct(value):
    return f"{value:+.0f}%".replace("+0%", "0%").replace("-0%", "0%")


def table(title, c):
    lines = [f"## {title}", "", "| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |",
             "|---|---:|---:|---:|---:|---:|"]
    for metric, label in METRICS:
        m = c[metric]
        if m is None:
            lines.append(f"| {label} | not kept per trial | | | | |")
            continue
        used = "" if m["geo_tasks"] == c["n"] else f", {m['geo_tasks']} tasks"
        lines.append(
            f"| {label} | {fmt(metric, m['base'])} | {fmt(metric, m['arm'])} | {pct(m['pooled_pct'])} | "
            f"{pct(m['geo_pct'])} [{pct(m['geo_low'])}, {pct(m['geo_high'])}]{used} | {m['lower']} of {c['n']} |"
        )
    p = c["cost_per_point"]
    lines.append(f"| Cost per correct point | ${p['base']:.3f} | ${p['arm']:.3f} | {pct(p['pooled_pct'])} | | {p['lower']} of {c['n']} |")
    lines.append("")
    for metric, label in (("reward_fixed", "Score, grader fixed"), ("reward", "Score, raw")):
        r = c[metric]
        verdict = "shown" if r["non_inferior"] else "not shown"
        lines.append(f"- {label}: {r['base']:.3f} to {r['arm']:.3f}, paired change {r['delta']:+.3f} "
                     f"[{r['low']:+.3f}, {r['high']:+.3f}]. Non-inferior at {MARGIN}: {verdict}.")
    return lines + [""]


def tables(means, heavy, comps):
    lines = ["# CodeScaleBench tables", "", "Written by `recompute.py --write` from `data/trials.csv`. Do not edit by hand.", ""]
    for key, title in (
        ("31_keyless_vs_baseline", "31 tasks: baseline, then keyless index"),
        ("9_keyless_vs_baseline", "9 heavy tasks: baseline, then keyless index"),
        ("9_docs_vs_baseline", "9 heavy tasks: baseline, then docs and semantic search"),
        ("9_docs_vs_keyless", "9 heavy tasks: keyless index, then docs and semantic search"),
        ("8_docs_vs_keyless", "The same without django-composite-field-recover-001"),
    ):
        lines += table(title, comps[key])
    lines += ["## Every task", "", "Mean over the valid trials of each arm: baseline / keyless / docs. A dash means the arm did not run.", "",
              "| Task | Score, grader fixed | Cost | Input tokens | Read calls | Shell searches | Seconds |", "|---|---|---|---|---|---|---|"]
    for task in sorted({t for t, _ in means}):
        arms = [means.get((task, a)) for a in ("baseline", "keyless", "docs")]

        def join(metric, spec):
            return " / ".join(format(a[metric], spec) if a else "-" for a in arms)

        lines.append(f"| {task} | {join('reward_fixed', '.3f')} | {join('total_cost', '.3f')} | {join('input_tokens', ',.0f')} | "
                     f"{join('read_calls', '.1f')} | {join('shell_searches', '.1f')} | {join('agent_seconds', '.0f')} |")
    return "\n".join(lines) + "\n"


def check(comps):
    """Compare with the published figures. Returns (matches, mismatches, not_recomputable)."""
    published = json.loads((HERE / "data" / "published.json").read_text(encoding="utf-8"))
    ok, bad, gaps = [], [], []
    for item in published:
        block = comps[item["comparison"]][item["metric"]]
        name = f"{item['comparison']} {item['metric']} {item['stat']}"
        if block is None:
            gaps.append(f"{name}: published {item['value']}")
            continue
        got = block[item["stat"]]
        # Half a unit in the last published digit, plus the rounding already in the inputs.
        close = abs(got - item["value"]) <= 0.5 * 10 ** -item["digits"] + item.get("input_rounding", 0) + 1e-9
        (ok if close else bad).append(f"{name}: published {item['value']}, recomputed {got:.4f}")
    return ok, bad, gaps


def main():
    means, heavy, comps = all_comparisons()
    text = tables(means, heavy, comps)
    if "--write" in sys.argv:
        (HERE / "TABLES.md").write_text(text, encoding="utf-8", newline="\n")
    else:
        print(text)
    ok, bad, gaps = check(comps)
    print(f"published figures: {len(ok)} match, {len(bad)} differ, {len(gaps)} cannot be recomputed")
    for line in bad:
        print("  DIFFERS", line)
    for line in gaps:
        print("  NO PER-TRIAL DATA", line)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
