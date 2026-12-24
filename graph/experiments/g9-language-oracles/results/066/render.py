"""Rebuild TABLE.md from counts.csv.

    python graph/experiments/g9-language-oracles/results/066/render.py

Precision is correct / (correct + wrong). Recall is correct / expected.
"""
import csv
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
NAMES = {
    "go": "Go", "php": "PHP", "csharp": "C#", "typescript": "TypeScript, JavaScript", "python": "Python",
    "kotlin": "Kotlin", "dart": "Dart", "c": "C", "rust": "Rust", "java": "Java", "cpp": "C++",
}


def load():
    with open(HERE / "counts.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("correct", "wrong", "expected"):
            r[k] = int(r[k])
        r["precision"] = r["correct"] / (r["correct"] + r["wrong"])
        r["recall"] = r["correct"] / r["expected"]
    return rows


def summary(rows):
    correct, wrong, expected = (sum(r[k] for r in rows) for k in ("correct", "wrong", "expected"))
    return (
        median(r["precision"] for r in rows), median(r["recall"] for r in rows),
        correct / (correct + wrong), correct / expected,
    )


def render(rows):
    out = ["# Call graph on main, 23 December 2026", "", "Written by `render.py` from `counts.csv`. Do not edit by hand.", "",
           "## By language, fixed repositories", "",
           "| Language | Answer key | Repositories | Median precision | Median recall | Pooled precision | Pooled recall |",
           "|---|---|---:|---:|---:|---:|---:|"]
    fixed = {lang: [r for r in rows if r["language"] == lang and r["set"] == "fixed"] for lang in NAMES}
    for lang, group in fixed.items():
        repos = len({r["repository"] for r in group})
        # One repository can be scored under two build setups. Each is a row in the figures, as published.
        if len(group) != repos:
            repos = f"{repos} ({len(group)} builds)"
        out.append(f"| {NAMES[lang]} | {group[0]['answer_key']} | {repos} | " + " | ".join(f"{v:.4f}" for v in summary(group)) + " |")
    for kind, title in (("fixed", "Fixed repositories"), ("held out", "Held-out repositories")):
        out += ["", f"## {title}", "",
                "| Language | Repository | Precision | Recall | Correct | Wrong | Calls in the key | Repowise build |",
                "|---|---|---:|---:|---:|---:|---:|---|"]
        for lang in NAMES:
            for r in rows:
                if r["language"] == lang and r["set"] == kind:
                    label = r["repository"] + (" (second build setup)" if r["cell"] == "jolt-cc" else "")
                    out.append(f"| {NAMES[lang]} | {label} | {r['precision']:.3f} | {r['recall']:.3f} | {r['correct']:,} | "
                               f"{r['wrong']:,} | {r['expected']:,} | `{r['repowise_commit']}` |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (HERE / "TABLE.md").write_text(render(load()), encoding="utf-8", newline="\n")
