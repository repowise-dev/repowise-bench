"""Measure `repowise distill` on five commands in one repository.

Run it from a microdot checkout prepared as README.md describes:

    python <path to this file>

Tokens are characters / 4. The script stops if a FAILED line is lost.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

COMMANDS = [
    ("pytest -q (11 failures)", "python -m pytest -q"),
    ("git log -50", "git log -50"),
    ("git log --oneline -30", "git log --oneline -30"),
    ("git status", "git status"),
    # 30 commits of real upstream development history, a typical
    # "what changed recently" flood (no bench artifacts in the range).
    ("git diff (30 upstream commits)", "git diff 16c8650~30..16c8650"),
]


def run(cmd: str) -> str:
    proc = subprocess.run(
        cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    out = proc.stdout
    if proc.stderr:
        out += ("\n" if out and not out.endswith("\n") else "") + proc.stderr
    return out


def tokens(text: str) -> int:
    return len(text) // 4


def main() -> None:
    rows = []
    for label, cmd in COMMANDS:
        raw = run(cmd)
        distilled = run(f"repowise distill {cmd}")
        rows.append(
            {
                "label": label,
                "command": cmd,
                "raw_tokens": tokens(raw),
                "distilled_tokens": tokens(distilled),
                "savings_pct": round(100 * (1 - tokens(distilled) / max(1, tokens(raw))), 1),
            }
        )
        if cmd.endswith("pytest -q"):
            raw_failed = [ln for ln in raw.splitlines() if ln.startswith("FAILED")]
            kept_failed = [ln for ln in distilled.splitlines() if ln.startswith("FAILED")]
            assert raw_failed and raw_failed == kept_failed, "error-line loss!"
            rows[-1]["failed_lines_preserved"] = f"{len(kept_failed)}/{len(raw_failed)}"

    print(json.dumps(rows, indent=2))
    out_path = Path(__file__).parent / "results.json"
    out_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"\nwritten: {out_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
