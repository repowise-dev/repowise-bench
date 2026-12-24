# Command output, before and after `repowise distill`

One run of five commands on [microdot](https://github.com/miguelgrinberg/microdot) at `16c8650`, June 2026.
Tokens are characters divided by four.

| Command | Before | After | Saved |
|---|---:|---:|---:|
| `git log -50` | 3,064 | 331 | **89.2%** |
| `git diff` over 30 commits | 62,833 | 8,635 | **86.3%** |
| `pytest -q`, 11 tests failing | 3,374 | 1,317 | **61.0%**, all 11 `FAILED` lines kept |
| `git log --oneline -30` | 321 | 321 | 0% |
| `git status`, clean tree | 83 | 83 | 0% |

The last two are short already, so distill leaves them alone.

**Not here:** the `npm ci` (99.5%) and `terraform plan` (80.2%) figures. They come from one capture
each, and those captures were not kept.

## Run it again

1. Clone microdot and check out `16c8650`.
2. In `Response.complete()`, change the content length to `len(self.body) - 1`. That makes 11 tests fail.
3. Let pytest find the test files, which are `unittest` classes, with a `pytest.ini`.
4. From that folder, run [`command_bench.py`](command_bench.py). It rewrites [`results.json`](results.json).

A newer repowise will give slightly different numbers.
