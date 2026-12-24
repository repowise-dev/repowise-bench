"""The committed tables must match the committed data they are built from."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_call_graph_table_matches_counts():
    folder = "graph/experiments/g9-language-oracles/results/066"
    render = _load(f"{folder}/render.py", "g066_render")
    assert render.render(render.load()) == (ROOT / folder / "TABLE.md").read_text(encoding="utf-8")


def test_codescalebench_tables_and_published_figures():
    folder = "results/codescalebench_2026_11"
    recompute = _load(f"{folder}/recompute.py", "csb_recompute")
    means, heavy, comps = recompute.all_comparisons()
    assert recompute.tables(means, heavy, comps) == (ROOT / folder / "TABLES.md").read_text(encoding="utf-8")

    ok, bad, gaps = recompute.check(comps)
    assert (len(ok), len(gaps)) == (125, 21)
    # Known and stated in RESULTS.md: the published time interval was a percent off at each end.
    assert len(bad) == 2
    assert all(b.startswith("31_keyless_vs_baseline agent_seconds geo_") for b in bad), bad
