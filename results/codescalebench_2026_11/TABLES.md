# CodeScaleBench tables

Written by `recompute.py --write` from `data/trials.csv`. Do not edit by hand.

## 31 tasks: baseline, then keyless index

| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |
|---|---:|---:|---:|---:|---:|
| Shell searches (grep, find, ls) | 16.6 | 4.8 | -71% | -75% [-85%, -58%], 25 tasks | 29 of 31 |
| Read calls | 14.3 | 11.3 | -21% | -26% [-39%, -12%], 30 tasks | 22 of 31 |
| Distinct files read | 10.3 | 8.2 | -20% | -22% [-34%, -8%], 30 tasks | 21 of 31 |
| Input tokens incl. cache | 1,468,271 | 1,175,945 | -20% | -18% [-33%, +1%] | 22 of 31 |
| Output tokens | 12,828 | 12,788 | 0% | -1% [-7%, +7%] | 16 of 31 |
| Cost, API-equivalent $ | $0.303 | $0.271 | -10% | -9% [-21%, +5%] | 22 of 31 |
| Tool calls, repowise included | not kept per trial | | | | |
| Turns | not kept per trial | | | | |
| Agent wall time, s | 140 | 150 | +7% | +8% [-1%, +17%] | 11 of 31 |
| Cost per correct point | $0.361 | $0.318 | -12% | | 20 of 31 |

- Score, grader fixed: 0.839 to 0.829, paired change -0.010 [-0.070, +0.050]. Non-inferior at -0.05: not shown.
- Score, raw: 0.778 to 0.771, paired change -0.007 [-0.067, +0.053]. Non-inferior at -0.05: not shown.

## 9 heavy tasks: baseline, then keyless index

| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |
|---|---:|---:|---:|---:|---:|
| Shell searches (grep, find, ls) | 27.9 | 3.9 | -86% | -87% [-97%, -51%], 7 tasks | 9 of 9 |
| Read calls | 20.7 | 15.5 | -25% | -26% [-37%, -13%] | 9 of 9 |
| Distinct files read | 16.2 | 12.3 | -24% | -27% [-37%, -15%] | 9 of 9 |
| Input tokens incl. cache | 2,122,230 | 1,063,245 | -50% | -52% [-62%, -41%] | 9 of 9 |
| Output tokens | 15,410 | 12,281 | -20% | -19% [-25%, -11%] | 8 of 9 |
| Cost, API-equivalent $ | $0.408 | $0.274 | -33% | -32% [-41%, -23%] | 9 of 9 |
| Tool calls, repowise included | not kept per trial | | | | |
| Turns | not kept per trial | | | | |
| Agent wall time, s | 171 | 160 | -7% | -7% [-23%, +12%] | 7 of 9 |
| Cost per correct point | $0.508 | $0.311 | -39% | | 9 of 9 |

- Score, grader fixed: 0.803 to 0.882, paired change +0.078 [-0.060, +0.217]. Non-inferior at -0.05: not shown.
- Score, raw: 0.798 to 0.868, paired change +0.070 [-0.074, +0.214]. Non-inferior at -0.05: not shown.

## 9 heavy tasks: baseline, then docs and semantic search

| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |
|---|---:|---:|---:|---:|---:|
| Shell searches (grep, find, ls) | 27.9 | 2.5 | -91% | -90% [-99%, -15%], 5 tasks | 9 of 9 |
| Read calls | 20.7 | 12.0 | -42% | -46% [-63%, -21%] | 8 of 9 |
| Distinct files read | 16.2 | 9.9 | -39% | -42% [-57%, -21%] | 8 of 9 |
| Input tokens incl. cache | 2,122,230 | 997,334 | -53% | -57% [-67%, -43%] | 9 of 9 |
| Output tokens | not kept per trial | | | | |
| Cost, API-equivalent $ | $0.408 | $0.272 | -33% | -33% [-43%, -22%] | 9 of 9 |
| Tool calls, repowise included | not kept per trial | | | | |
| Turns | not kept per trial | | | | |
| Agent wall time, s | 171 | 160 | -7% | -6% [-19%, +10%] | 6 of 9 |
| Cost per correct point | $0.508 | $0.328 | -35% | | 9 of 9 |

- Score, grader fixed: 0.803 to 0.830, paired change +0.027 [-0.028, +0.082]. Non-inferior at -0.05: shown.
- Score, raw: 0.798 to 0.822, paired change +0.024 [-0.035, +0.083]. Non-inferior at -0.05: shown.

## 9 heavy tasks: keyless index, then docs and semantic search

| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |
|---|---:|---:|---:|---:|---:|
| Shell searches (grep, find, ls) | 3.9 | 2.5 | -36% | -9% [-78%, +280%], 5 tasks | 5 of 9 |
| Read calls | 15.5 | 12.0 | -23% | -27% [-46%, -2%] | 6 of 9 |
| Distinct files read | 12.3 | 9.9 | -20% | -20% [-41%, +7%] | 5 of 9 |
| Input tokens incl. cache | 1,063,245 | 997,334 | -6% | -10% [-27%, +12%] | 6 of 9 |
| Output tokens | not kept per trial | | | | |
| Cost, API-equivalent $ | $0.274 | $0.272 | -1% | -1% [-12%, +11%] | 5 of 9 |
| Tool calls, repowise included | not kept per trial | | | | |
| Turns | not kept per trial | | | | |
| Agent wall time, s | 160 | 160 | 0% | +2% [-6%, +10%] | 2 of 9 |
| Cost per correct point | $0.311 | $0.328 | +5% | | 5 of 9 |

- Score, grader fixed: 0.882 to 0.830, paired change -0.052 [-0.187, +0.083]. Non-inferior at -0.05: not shown.
- Score, raw: 0.868 to 0.822, paired change -0.046 [-0.185, +0.093]. Non-inferior at -0.05: not shown.

## The same without django-composite-field-recover-001

| Metric | First arm | Second arm | Pooled change | Per-task geometric mean [95% CI] | Tasks lower |
|---|---:|---:|---:|---:|---:|
| Shell searches (grep, find, ls) | 3.4 | 2.0 | -42% | -7% [-89%, +659%], 4 tasks | 4 of 8 |
| Read calls | 15.2 | 11.3 | -26% | -30% [-50%, -2%] | 6 of 8 |
| Distinct files read | 13.1 | 10.3 | -21% | -23% [-45%, +6%] | 5 of 8 |
| Input tokens incl. cache | 873,338 | 787,292 | -10% | -11% [-31%, +14%] | 6 of 8 |
| Output tokens | not kept per trial | | | | |
| Cost, API-equivalent $ | $0.252 | $0.247 | -2% | -2% [-14%, +12%] | 5 of 8 |
| Tool calls, repowise included | not kept per trial | | | | |
| Turns | not kept per trial | | | | |
| Agent wall time, s | 153 | 152 | -1% | +1% [-8%, +12%] | 2 of 8 |
| Cost per correct point | $0.286 | $0.280 | -2% | | 5 of 8 |

- Score, grader fixed: 0.879 to 0.884, paired change +0.004 [-0.040, +0.048]. Non-inferior at -0.05: shown.
- Score, raw: 0.864 to 0.874, paired change +0.011 [-0.042, +0.064]. Non-inferior at -0.05: shown.

## Every task

Mean over the valid trials of each arm: baseline / keyless / docs. A dash means the arm did not run.

| Task | Score, grader fixed | Cost | Input tokens | Read calls | Shell searches | Seconds |
|---|---|---|---|---|---|---|
| argocd-arch-orient-001 | 0.770 / 0.810 / 0.810 | 0.327 / 0.271 / 0.258 | 1,618,314 / 1,026,744 / 956,994 | 15.5 / 12.5 / 14.0 | 33.0 / 5.0 / 1.0 | 151 / 131 / 146 |
| camel-routing-arch-001 | 0.655 / 0.885 / 0.805 | 0.364 / 0.290 / 0.231 | 1,839,104 / 1,181,696 / 627,720 | 21.0 / 15.0 / 10.5 | 14.0 / 0.0 / 0.0 | 156 / 259 / 216 |
| ccx-domain-073 | 0.645 / 0.673 / - | 0.166 / 0.183 / - | 803,183 / 647,268 / - | 9.5 / 13.5 / - | 10.5 / 2.0 / - | 71 / 99 / - |
| ccx-domain-155 | 0.633 / 0.619 / - | 0.268 / 0.236 / - | 1,190,036 / 958,808 / - | 16.5 / 6.5 / - | 9.0 / 0.5 / - | 96 / 120 / - |
| ccx-domain-156 | 0.774 / 0.771 / - | 0.366 / 0.287 / - | 1,895,462 / 1,317,020 / - | 20.5 / 4.5 / - | 14.0 / 4.5 / - | 130 / 146 / - |
| ccx-domain-157 | 0.565 / 0.439 / - | 0.286 / 0.280 / - | 1,408,302 / 1,164,950 / - | 14.5 / 11.5 / - | 12.5 / 6.5 / - | 98 / 115 / - |
| ccx-onboard-search-209 | 0.800 / 1.000 / - | 0.071 / 0.087 / - | 242,880 / 362,260 / - | 3.5 / 3.0 / - | 1.5 / 0.0 / - | 38 / 53 / - |
| ccx-onboard-search-210 | 1.000 / 0.650 / - | 0.094 / 0.083 / - | 372,684 / 315,132 / - | 4.0 / 2.5 / - | 4.5 / 0.5 / - | 48 / 45 / - |
| ccx-onboard-search-211 | 1.000 / 1.000 / - | 0.068 / 0.106 / - | 199,202 / 367,380 / - | 2.0 / 4.0 / - | 1.0 / 0.5 / - | 36 / 53 / - |
| ccx-onboard-search-212 | 1.000 / 1.000 / - | 0.084 / 0.069 / - | 285,190 / 272,682 / - | 1.5 / 1.5 / - | 4.5 / 1.5 / - | 34 / 36 / - |
| ccx-onboard-search-213 | 1.000 / 0.600 / - | 0.194 / 0.085 / - | 220,340 / 292,760 / - | 8.0 / 2.5 / - | 8.0 / 0.0 / - | 71 / 46 / - |
| ccx-onboard-search-214 | 1.000 / 1.000 / - | 0.074 / 0.073 / - | 263,136 / 254,432 / - | 2.0 / 1.0 / - | 3.5 / 0.0 / - | 39 / 42 / - |
| cilium-ebpf-fault-qa-001 | 0.950 / 0.900 / 0.970 | 0.336 / 0.218 / 0.296 | 1,728,688 / 864,910 / 1,213,681 | 21.0 / 19.0 / 21.0 | 18.5 / 9.5 / 7.0 | 126 / 111 / 120 |
| cilium-project-orient-001 | 0.965 / 0.945 / 0.975 | 0.360 / 0.238 / 0.205 | 1,891,692 / 837,109 / 561,759 | 22.0 / 19.5 / 6.5 | 28.5 / 6.5 / 0.0 | 149 / 123 / 135 |
| django-composite-field-recover-001 | 0.400 / 0.900 / 0.400 | 0.641 / 0.456 / 0.472 | 3,755,260 / 2,582,500 / 2,677,666 | 20.0 / 17.5 / 17.5 | 18.5 / 7.5 / 6.5 | 293 / 211 / 218 |
| django-orm-query-arch-001 | 0.690 / 0.835 / - | 0.341 / 0.281 / - | 1,676,208 / 977,440 / - | 26.0 / 16.0 / - | 18.5 / 0.5 / - | 146 / 151 / - |
| django-pre-validate-signal-design-001 | 0.900 / 0.900 / - | 0.232 / 0.311 / - | 1,404,486 / 1,911,508 / - | 12.0 / 12.0 / - | 16.5 / 8.0 / - | 109 / 148 / - |
| django-rate-limit-design-001 | 0.900 / 0.900 / - | 0.090 / 0.182 / - | 361,522 / 1,012,783 / - | 4.5 / 5.5 / - | 3.0 / 4.5 / - | 63 / 89 / - |
| django-template-inherit-recall-001 | 0.800 / 0.650 / - | 0.769 / 0.697 / - | 3,725,616 / 2,051,884 / - | 16.0 / 7.0 / - | 15.0 / 0.0 / - | 510 / 564 / - |
| elasticsearch-shard-alloc-design-001 | 1.000 / 1.000 / - | 0.254 / 0.221 / - | 767,422 / 542,060 / - | 9.5 / 3.5 / - | 4.5 / 0.5 / - | 188 / 206 / - |
| envoy-request-routing-qa-001 | 0.960 / 0.935 / 0.865 | 0.435 / 0.270 / 0.285 | 2,317,024 / 874,487 / 831,026 | 19.0 / 13.0 / 11.0 | 23.0 / 4.5 / 0.0 | 164 / 135 / 148 |
| etcd-grpc-api-upgrade-001 | 0.771 / 0.771 / - | 0.561 / 0.799 / - | 3,350,796 / 4,959,731 / - | 28.5 / 39.0 / - | 15.5 / 14.5 / - | 267 / 314 / - |
| flink-checkpoint-arch-001 | 0.710 / 0.580 / - | 0.417 / 0.278 / - | 1,600,503 / 985,650 / - | 23.5 / 15.0 / - | 34.5 / 10.0 / - | 168 / 156 / - |
| flipt-protobuf-metadata-design-001 | 1.000 / 1.000 / - | 0.495 / 0.702 / - | 2,868,468 / 4,554,504 / - | 12.0 / 16.0 / - | 22.5 / 21.0 / - | 201 / 273 / - |
| grafana-platform-orient-001 | 0.985 / 0.950 / 0.970 | 0.337 / 0.221 / 0.228 | 1,871,136 / 696,204 / 796,466 | 24.0 / 17.5 / 12.5 | 28.0 / 1.5 / 7.5 | 130 / 134 / 136 |
| k8s-crd-lifecycle-arch-001 | 0.670 / 0.745 / 0.785 | 0.331 / 0.256 / 0.239 | 1,565,892 / 755,197 / 638,250 | 21.0 / 15.0 / 9.5 | 24.5 / 0.0 / 0.0 | 163 / 159 / 167 |
| kafka-build-orient-001 | 0.870 / 0.805 / - | 0.328 / 0.242 / - | 1,626,344 / 805,624 / - | 13.0 / 12.5 / - | 20.5 / 10.0 / - | 140 / 134 / - |
| kafka-contributor-workflow-001 | 0.815 / 0.925 / - | 0.202 / 0.167 / - | 631,732 / 481,912 / - | 11.5 / 8.0 / - | 25.0 / 8.0 / - | 109 / 132 / - |
| kafka-flink-streaming-arch-001 | 0.965 / 0.965 / - | 0.264 / 0.313 / - | 1,061,870 / 1,322,077 / - | 18.5 / 18.5 / - | 11.5 / 14.0 / - | 152 / 168 / - |
| numpy-dtype-localize-001 | 0.933 / 0.675 / - | 0.104 / 0.264 / - | 460,947 / 1,327,226 / - | 0.0 / 6.5 / - | 8.5 / 6.0 / - | 81 / 116 / - |
| postgres-query-exec-arch-001 | 0.875 / 0.865 / 0.890 | 0.540 / 0.248 / 0.235 | 2,512,964 / 750,355 / 672,443 | 23.0 / 10.5 / 5.5 | 63.0 / 0.5 / 0.5 | 210 / 173 / 149 |
