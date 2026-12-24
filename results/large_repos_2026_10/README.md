# Indexing large repositories, October 2026

One run each on one Windows laptop with 31 GB of memory. Every step is in [runs.csv](runs.csv), with
the commit and the command.

| Repository | Files | First index | Peak memory |
|---|---:|---:|---:|
| dotnet/aspnetcore v8.0.31 | 15,510 | 20 min | 4.0 GiB |
| elastic/elasticsearch v8.19.22 | 34,315 | 52 min | 7.8 GiB |
| dotnet/runtime v8.0.31 | 58,924 | 120 min | 11.7 GiB |

**Setup.** 8 CPUs, 2 parse workers, low process priority, `repowise init --no-prose`. No model ran:
`--embedder mock` fills the search vectors with placeholders, so the time to compute real embeddings is
not included.

**Three development builds.** Memory fixes landed between the runs. Do not read the three rows as one
curve. Elasticsearch took 54 minutes and 9.4 GiB before the first two fixes, and that run is in the file.

**Updates on aspnetcore**

- With nothing changed, an update took 4 seconds. The very first one took 27 minutes, because a bug
  made it rebuild everything. That bug has since been fixed.
- After a one-file edit, the update took 7.8 minutes on that build.

**Not here:** the ClickHouse run, the line counts and the index sizes on disk. They were noted by hand
and have no saved output.
