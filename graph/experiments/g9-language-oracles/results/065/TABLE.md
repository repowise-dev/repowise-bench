# Repowise 0.65 call graph, per repository

One row per file in this folder. Precision = matched / (matched + contradicted), recall = matched / answer-key edges. "Raw precision" is the same build scored with neither grading rule.

| Language | Repository | Set | Answer key | Graded with | Precision | Recall | Key edges | Raw precision |
|---|---|---|---|---|---:|---:|---:|---:|
| Go | gitleaks | dev | scip-go | strict | 1.000 | 0.991 | 1,596 | 1.000 |
| Go | goldmark | held out | scip-go | strict | 0.996 | 0.824 | 1,712 | 0.996 |
| TypeScript | zod | dev | tsc | strict (G4 `compare.py`) | 0.997 | 0.797 | 1,269 | 0.997 |
| TypeScript | hono | dev | tsc | strict (G4 `compare.py`) | 0.981 | 0.823 | 706 | 0.981 |
| Dart | dart_style | held out | Dart analyzer | `--ctor-at-class` | 0.998 | 0.868 | 2,571 | 0.909 |
| Python | httpx | dev | jedi | strict | 0.995 | 0.844 | 1,752 | 0.995 |
| Python | click | dev | jedi | strict | 0.959 | 0.748 | 2,246 | 0.959 |
| Python | attrs | dev | jedi | strict | 0.966 | 0.759 | 1,472 | 0.966 |
| Python | typer | held out | jedi | strict | 0.965 | 0.850 | 2,099 | 0.965 |
| Python | alembic | held out | jedi | strict | 0.991 | 0.704 | 1,319 | 0.991 |
| C | redis | dev | scip-clang | strict | 0.942 | 0.835 | 32,787 | 0.942 |
| C | git | held out | scip-clang | strict | 0.975 | 0.921 | 27,797 | 0.975 |
| C++ | fmt | dev | scip-clang | strict | 0.907 | 0.813 | 1,348 | 0.907 |
| C++ | ninja | dev | scip-clang | strict | 0.978 | 0.964 | 1,059 | 0.978 |
| C++ | leveldb | dev | scip-clang | strict | 0.963 | 0.910 | 1,861 | 0.963 |
| C++ | recast | dev | scip-clang | strict | 0.962 | 0.961 | 1,765 | 0.962 |
| C++ | jolt | dev | scip-clang | strict | 0.915 | 0.802 | 12,637 | 0.915 |
| C++ | yaml-cpp | held out | scip-clang | strict | 0.887 | 0.736 | 1,360 | 0.887 |
| C++ | jsoncpp | held out | scip-clang | strict | 0.942 | 0.797 | 1,136 | 0.942 |
| C++ | sfml | held out | scip-clang | strict | 0.913 | 0.860 | 6,856 | 0.913 |
| Java | jsoup | dev | scip-java | strict | 0.981 | 0.954 | 4,332 | 0.981 |
| Java | gson | dev | scip-java | strict | 0.966 | 0.951 | 1,760 | 0.966 |
| Java | hawkbit | dev | scip-java | strict | 0.944 | 0.860 | 5,977 | 0.944 |
| Java | spring-petclinic-rest | dev | scip-java | strict | 1.000 | 0.972 | 355 | 1.000 |
| Java | javapoet | held out | scip-java | strict | 0.953 | 0.930 | 698 | 0.953 |
| Java | jackson-core | held out | scip-java | strict | 0.963 | 0.936 | 4,832 | 0.963 |
| Java | joda-time | held out | scip-java | strict | 0.901 | 0.884 | 8,164 | 0.901 |
| Kotlin | nowinandroid | dev | Kotlin K2 | `--ctor-at-class` | 0.976 | 0.816 | 643 | 0.966 |
| Kotlin | ktor-samples | dev | Kotlin K2 | `--ctor-at-class` | 0.977 | 0.844 | 347 | 0.973 |
| Kotlin | okio | dev | Kotlin K2 | `--ctor-at-class` | 0.910 | 0.699 | 1,468 | 0.850 |
| C# | FluentValidation | dev | scip-dotnet (Roslyn) | `--graded-sites` | 0.978 | 0.851 | 572 | 0.978 |
| C# | Polly | dev | scip-dotnet (Roslyn) | `--graded-sites` | 0.919 | 0.810 | 895 | 0.915 |
| C# | eShopOnWeb | dev | scip-dotnet (Roslyn) | `--graded-sites` | 0.965 | 0.892 | 185 | 0.902 |
| C# | AutoMapper | held out | scip-dotnet (Roslyn) | `--graded-sites` | 0.887 | 0.429 | 3,057 | 0.794 |
| C# | Stateless | held out | scip-dotnet (Roslyn) | `--graded-sites` | 0.962 | 0.674 | 595 | 0.933 |
| Rust | fd | dev | rust-analyzer | `--graded-sites` | 0.942 | 0.691 | 233 | 0.676 |
| Rust | ripgrep | dev | rust-analyzer | `--graded-sites` | 0.908 | 0.628 | 4,567 | 0.825 |
| Rust | just | held out | rust-analyzer | `--graded-sites` | 0.908 | 0.527 | 1,695 | 0.827 |
