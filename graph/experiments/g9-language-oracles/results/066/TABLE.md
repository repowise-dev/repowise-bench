# Call graph on main, 23 December 2026

Written by `render.py` from `counts.csv`. Do not edit by hand.

## By language, fixed repositories

| Language | Answer key | Repositories | Median precision | Median recall | Pooled precision | Pooled recall |
|---|---|---:|---:|---:|---:|---:|
| Go | Go compiler (scip-go) | 4 | 0.9986 | 0.9752 | 0.9981 | 0.9573 |
| PHP | PHPStan | 1 | 0.9997 | 0.9995 | 0.9997 | 0.9995 |
| C# | Roslyn | 5 | 0.9987 | 0.9894 | 0.9961 | 0.9920 |
| TypeScript, JavaScript | tsc | 7 | 0.9975 | 0.9476 | 0.9946 | 0.9606 |
| Python | jedi | 10 | 0.9981 | 0.9826 | 0.9960 | 0.9775 |
| Kotlin | Kotlin K2 compiler | 4 | 0.9928 | 0.9630 | 0.9834 | 0.9494 |
| Dart | Dart analyzer | 3 | 0.9939 | 0.8681 | 0.9947 | 0.8296 |
| C | clang | 3 | 0.9856 | 0.9506 | 0.9891 | 0.9626 |
| Rust | rust-analyzer | 3 | 0.9876 | 0.9758 | 0.9914 | 0.9688 |
| Java | javac (scip-java) | 7 | 0.9789 | 0.9243 | 0.9795 | 0.9083 |
| C++ | clang | 8 (9 builds) | 0.9663 | 0.8290 | 0.9556 | 0.7900 |

## Fixed repositories

| Language | Repository | Precision | Recall | Correct | Wrong | Calls in the key | Repowise build |
|---|---|---:|---:|---:|---:|---:|---|
| Go | gitleaks/gitleaks | 1.000 | 0.994 | 1,582 | 0 | 1,592 | `95e407ee81` |
| Go | yuin/goldmark | 0.993 | 0.836 | 1,420 | 10 | 1,699 | `95e407ee81` |
| Go | usememos/memos | 0.998 | 0.987 | 4,087 | 8 | 4,142 | `95e407ee81` |
| Go | miniflux/v2 | 0.999 | 0.964 | 3,934 | 3 | 4,082 | `95e407ee81` |
| PHP | BookStackApp/BookStack | 1.000 | 0.999 | 3,842 | 1 | 3,844 | `95e407ee81` |
| C# | FluentValidation/FluentValidation | 0.999 | 0.995 | 758 | 1 | 762 | `95e407ee81` |
| C# | App-vNext/Polly | 0.998 | 0.985 | 1,115 | 2 | 1,132 | `95e407ee81` |
| C# | dotnet-architecture/eShopOnWeb | 1.000 | 0.945 | 206 | 0 | 218 | `95e407ee81` |
| C# | AutoMapper/AutoMapper | 0.995 | 0.995 | 6,598 | 34 | 6,633 | `95e407ee81` |
| C# | dotnet-state-machine/stateless | 1.000 | 0.989 | 745 | 0 | 753 | `95e407ee81` |
| TypeScript, JavaScript | colinhacks/zod | 1.000 | 0.928 | 1,177 | 0 | 1,269 | `d13410db38` |
| TypeScript, JavaScript | honojs/hono | 1.000 | 0.916 | 647 | 0 | 706 | `d13410db38` |
| TypeScript, JavaScript | immich-app/immich | 0.996 | 0.987 | 4,486 | 16 | 4,547 | `d13410db38` |
| TypeScript, JavaScript | ghostfolio/ghostfolio | 0.994 | 0.992 | 1,814 | 11 | 1,829 | `d13410db38` |
| TypeScript, JavaScript | umami-software/umami | 0.990 | 0.953 | 6,081 | 59 | 6,382 | `d13410db38` |
| TypeScript, JavaScript | TypeStrong/typedoc | 0.997 | 0.948 | 2,750 | 7 | 2,902 | `d13410db38` |
| TypeScript, JavaScript | tj/commander.js | 1.000 | 0.915 | 279 | 0 | 305 | `d13410db38` |
| Python | encode/httpx | 1.000 | 0.995 | 1,744 | 0 | 1,752 | `95e407ee81` |
| Python | pallets/click | 0.998 | 0.994 | 2,236 | 5 | 2,249 | `95e407ee81` |
| Python | python-attrs/attrs | 0.994 | 0.982 | 1,442 | 8 | 1,469 | `95e407ee81` |
| Python | fastapi/typer | 0.979 | 0.967 | 2,029 | 43 | 2,099 | `95e407ee81` |
| Python | sqlalchemy/alembic | 0.994 | 0.976 | 1,287 | 8 | 1,319 | `95e407ee81` |
| Python | python-attrs/cattrs | 0.996 | 0.979 | 1,567 | 7 | 1,601 | `95e407ee81` |
| Python | pallets/jinja | 0.999 | 0.984 | 1,973 | 2 | 2,006 | `95e407ee81` |
| Python | pallets/werkzeug | 0.998 | 0.985 | 2,555 | 4 | 2,594 | `95e407ee81` |
| Python | mealie-recipes/mealie | 1.000 | 0.945 | 3,003 | 0 | 3,177 | `95e407ee81` |
| Python | paperless-ngx/paperless-ngx | 0.999 | 0.987 | 2,034 | 2 | 2,061 | `95e407ee81` |
| Kotlin | android/nowinandroid | 0.992 | 0.913 | 587 | 5 | 643 | `95e407ee81` |
| Kotlin | ktorio/ktor-samples | 0.994 | 0.965 | 335 | 2 | 347 | `95e407ee81` |
| Kotlin | square/okio | 0.977 | 0.960 | 1,410 | 33 | 1,468 | `95e407ee81` |
| Kotlin | spring-petclinic/spring-petclinic-kotlin | 1.000 | 1.000 | 31 | 0 | 31 | `95e407ee81` |
| Dart | btwld/fvm | 0.986 | 0.643 | 721 | 10 | 1,121 | `95e407ee81` |
| Dart | dart-lang/pub | 0.994 | 0.879 | 1,960 | 12 | 2,230 | `95e407ee81` |
| Dart | dart-lang/dart_style | 0.998 | 0.868 | 2,232 | 4 | 2,571 | `95e407ee81` |
| C | redis/redis | 0.986 | 0.951 | 31,535 | 460 | 33,174 | `95e407ee81` |
| C | git/git | 0.993 | 0.984 | 46,434 | 341 | 47,212 | `95e407ee81` |
| C | jqlang/jq | 0.962 | 0.752 | 2,100 | 82 | 2,791 | `95e407ee81` |
| Rust | sharkdp/fd | 0.976 | 0.983 | 285 | 7 | 290 | `95e407ee81` |
| Rust | BurntSushi/ripgrep | 0.994 | 0.976 | 4,875 | 31 | 4,996 | `95e407ee81` |
| Rust | casey/just | 0.988 | 0.949 | 1,834 | 23 | 1,933 | `95e407ee81` |
| Java | jhy/jsoup | 0.985 | 0.918 | 4,155 | 62 | 4,528 | `95e407ee81` |
| Java | google/gson | 0.972 | 0.920 | 1,677 | 48 | 1,822 | `95e407ee81` |
| Java | eclipse-hawkbit/hawkbit | 0.979 | 0.846 | 5,348 | 115 | 6,322 | `95e407ee81` |
| Java | spring-petclinic/spring-petclinic-rest | 1.000 | 0.977 | 345 | 0 | 353 | `95e407ee81` |
| Java | square/javapoet | 0.962 | 0.927 | 661 | 26 | 713 | `95e407ee81` |
| Java | FasterXML/jackson-core | 0.988 | 0.940 | 4,666 | 58 | 4,964 | `95e407ee81` |
| Java | JodaOrg/joda-time | 0.974 | 0.924 | 7,885 | 210 | 8,531 | `95e407ee81` |
| C++ | fmtlib/fmt | 0.936 | 0.830 | 1,326 | 91 | 1,597 | `95e407ee81` |
| C++ | ninja-build/ninja | 0.988 | 0.884 | 1,044 | 13 | 1,181 | `95e407ee81` |
| C++ | google/leveldb | 0.972 | 0.829 | 1,779 | 51 | 2,146 | `95e407ee81` |
| C++ | recastnavigation/recastnavigation | 0.986 | 0.942 | 1,751 | 25 | 1,859 | `95e407ee81` |
| C++ | jrouwe/JoltPhysics | 0.929 | 0.719 | 9,977 | 765 | 13,881 | `95e407ee81` |
| C++ | jrouwe/JoltPhysics (second build setup) | 0.966 | 0.787 | 10,928 | 381 | 13,881 | `95e407ee81` |
| C++ | jbeder/yaml-cpp | 0.947 | 0.769 | 1,100 | 61 | 1,431 | `95e407ee81` |
| C++ | open-source-parsers/jsoncpp | 0.962 | 0.771 | 1,055 | 42 | 1,368 | `95e407ee81` |
| C++ | SFML/SFML | 0.967 | 0.863 | 6,430 | 216 | 7,454 | `95e407ee81` |

## Held-out repositories

| Language | Repository | Precision | Recall | Correct | Wrong | Calls in the key | Repowise build |
|---|---|---:|---:|---:|---:|---:|---|
| PHP | monicahq/monica | 1.000 | 0.997 | 13,879 | 2 | 13,920 | `584a8bbf1a` |
| PHP | wallabag/wallabag | 1.000 | 0.980 | 1,366 | 0 | 1,394 | `584a8bbf1a` |
| TypeScript, JavaScript | Infisical/infisical | 1.000 | 0.849 | 31,989 | 8 | 37,657 | `858f99e0f8` |
| TypeScript, JavaScript | linkwarden/linkwarden | 1.000 | 0.920 | 1,106 | 0 | 1,202 | `858f99e0f8` |
| TypeScript, JavaScript | outline/outline | 0.997 | 0.881 | 9,901 | 25 | 11,233 | `858f99e0f8` |
| TypeScript, JavaScript | louislam/uptime-kuma | 1.000 | 0.721 | 777 | 0 | 1,077 | `858f99e0f8` |
| Python | healthchecks/healthchecks | 1.000 | 0.928 | 818 | 0 | 881 | `cd8ec5b4e7` |
| Python | open-webui/open-webui | 1.000 | 0.987 | 11,423 | 0 | 11,568 | `cd8ec5b4e7` |
| Python | getredash/redash | 1.000 | 0.965 | 1,374 | 0 | 1,424 | `cd8ec5b4e7` |
| Python | wger-project/wger | 1.000 | 0.978 | 1,017 | 0 | 1,040 | `cd8ec5b4e7` |
| Kotlin | pinterest/ktlint | 0.957 | 0.939 | 2,558 | 114 | 2,725 | `093835e839` |
| C | tmux/tmux | 0.959 | 0.959 | 11,209 | 482 | 11,687 | `d2734a2c83` |
| Rust | lldap/lldap | 0.994 | 0.947 | 2,222 | 13 | 2,347 | `9a82dbcad7` |
| Rust | starship/starship | 0.973 | 0.979 | 3,733 | 103 | 3,815 | `9a82dbcad7` |
| C++ | official-stockfish/Stockfish | 0.893 | 0.817 | 1,255 | 151 | 1,536 | `d2734a2c83` |
| C++ | aristocratos/btop | 0.826 | 0.809 | 1,358 | 287 | 1,678 | `d2734a2c83` |
