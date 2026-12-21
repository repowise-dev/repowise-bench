"""Call sites per file, as one repowise build's parser reads them.

Writes {file: [[line, callee_name], ...]} for `score.py --graded-sites`. Run it
with the repowise build the answer key's call sites were taken from on the
path (for example `PYTHONPATH=<that checkout>/packages/core/src`), so the file
lists the sites the key examined.

Usage:
    python sites.py <repo> <out.json>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from repowise.core.ingestion.parser import ASTParser
from repowise.core.ingestion.traverser import FileTraverser


def main() -> int:
    repo, out_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    parser = ASTParser()
    out: dict[str, list[tuple[int, str]]] = {}
    for info in FileTraverser(repo).traverse():
        try:
            source = Path(info.abs_path).read_bytes()
        except OSError:
            continue
        parsed = parser.parse_file(info, source)
        out[info.path.replace("\\", "/")] = sorted({(c.line, c.target_name) for c in parsed.calls})
    out_path.write_text(json.dumps(out), encoding="utf-8")
    print(f"{len(out)} files, {sum(len(v) for v in out.values())} call sites")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
