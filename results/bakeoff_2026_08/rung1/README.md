# Loading one commit's context

The 30 most recent non-merge commits of `pallets/flask`, counted with `tiktoken` (`cl100k_base`).

| Tokens per commit | October 2026 |
|---|---:|
| Full contents of the changed files | 13,984 |
| **`get_context` on the changed files** | **2,586** |
| `git diff` | 1,412 |

`get_context` costs **5.4x less** than reading the files, and **1.8x more** than the diff. The figures are in
[token_efficiency_flask30_2026-10-03.summary.json](token_efficiency_flask30_2026-10-03.summary.json), measured on repowise `4fccb31ec`.

## The August figure is withdrawn

The August run reported 393 tokens per commit and 35.6x. **That number is wrong.** The server had
opened a different workspace, so its replies said "Target not found" and were short for that reason.
The files from that run stay here, dated 2026-08-01, so the mistake can be checked. Do not quote them.
