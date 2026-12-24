# Repowise's call graph on main, 23 December 2026

These counts are behind the by-language table for the build that ships as 0.66. Every repository is
in **[TABLE.md](TABLE.md)**.

```bash
python graph/experiments/g9-language-oracles/results/066/render.py
```

[counts.csv](counts.csv) has one row per repository: its commit, the repowise build, and how many
links were correct, wrong and expected.

- **Precision** is correct / (correct + wrong).
- **Recall** is correct / expected.
- **`not_judged`** counts links the answer key cannot decide. They are in neither number.

## Fixed and held out

**Fixed** repositories were scored again and again while the rules were written. Some of them were
held out for 0.65 and are not any more. **Held-out** repositories were not used to pick a rule.

## What to know before you quote these

- **Four published rows use a pooled figure, not a median.** C and C++ are pooled in both columns. Python's 0.996 is its pooled precision, and its median is 0.998. PHP is one repository.
- **Two published rows are from a slightly earlier build or key.** Go was published as 1.000 / 0.973 and is 0.999 / 0.975 here. C# recall was published as 0.985 and is 0.989 here.
- **Dart is not in the published table.** It is 0.994 / 0.868, with fvm at 0.643 recall.
- **Jolt counts twice in the C++ pool**, once for each way its build was set up. The published row is 0.956 / 0.790. Counted once it is 0.967 / 0.822 or 0.951 / 0.791, depending on the setup.
- **Builds differ.** The fixed rows are from `95e407ee81`, except TypeScript, which is from `d13410db38`. The first differs from merged main (`c3c2df029c`) by seven lines in one parser file, the second by none. Held-out rows were scored once on the build that finished that language. The build is in the last column.

## What went against us

- **C++ held out is the weakest result:** Stockfish 0.893 / 0.817 and btop 0.826 / 0.809. These two used an older answer key that gives no credit for calls written `f<T>(x)`, so some of the links counted wrong are right.
- **TypeScript held out finds less:** recall runs from 0.721 (uptime-kuma) to 0.920 (linkwarden). It was scored before the last fixes and not again.
- **Kotlin held out is 0.957 on ktlint.** The key leaves out safe calls (`x?.f()`), which then count as wrong.

## Not here

- **The answer keys.** They are kept private. The method and the scripts for building such a key are in
  [the experiment folder](../../README.md).
- **The two C# held-out rows** (0.999 / 0.991 and 0.998 / 0.958, on modular-monolith-with-ddd and Kavita). Only the scores were kept, not the counts.
