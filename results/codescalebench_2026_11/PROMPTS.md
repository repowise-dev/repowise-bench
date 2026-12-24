# Prompt text added in the repowise arms

Copied from the harness as it ran. The baseline arm got none of it. `{repo_scope}` is one or two
lines naming the repository and saying the full source is in the working directory.

## `keyless` and `docs`

Placed before the task text. `__CLAUDE_MD__` is the `.claude/CLAUDE.md` that `repowise init` writes for that repository.

````markdown
# IMPORTANT: Code Discovery

Your workspace contains the full source code. You **MUST** use repowise MCP tools (`mcp__repowise__*`) first to discover and understand code before reading or searching files yourself.

{repo_scope}

## Required Workflow

1. **Search first** — Use `mcp__repowise__get_answer`, `mcp__repowise__search_codebase` or `mcp__repowise__get_context` to find the relevant files, symbols and patterns
2. **Then read** — Use Read on the files they cite
3. **Grep/Bash only for gaps** — Use Grep, Glob or Bash only for what repowise did not cover

## Tool Selection

| Goal | Tool |
|------|------|
| How / where / why question | `mcp__repowise__get_answer` (one question per call) |
| Identifier or literal | `mcp__repowise__search_codebase` |
| Callers, references, a file's context | `mcp__repowise__get_context` |
| A symbol's definition | `mcp__repowise__get_symbol` |
| Full file content | Read |

## Repository instructions (`.claude/CLAUDE.md`, as written by `repowise init`)

__CLAUDE_MD__

---
````

Added to the system prompt:

````markdown
IMPORTANT: You MUST use repowise MCP tools (`mcp__repowise__*`) first to discover and understand code before reading or searching files yourself. The full local source is present: read the files repowise cites with Read, and use Grep/Glob/Bash only for what repowise did not cover.

Available MCP tools include:
- `mcp__repowise__get_answer` — evidence-grounded answer to one how/where/why question
- `mcp__repowise__search_codebase` — search by identifier, literal, path or concept
- `mcp__repowise__get_context` — a file or symbol with callers, references and related files
- `mcp__repowise__get_symbol` — one symbol's definition
````

## `keyless_grep_first`

````markdown
# repowise (supplementary MCP tool)

Your workspace contains the full source code. You have all standard local tools
(Read, Edit, Write, Grep, Glob, Bash). In addition, you have access to repowise
MCP tools (`mcp__repowise__*`), which index your local workspace: code graph,
symbols, git history, and hybrid code search.

{repo_scope}

## When to Use repowise

| Situation | Tool |
|-----------|------|
| Know the exact symbol or filename | Grep, Glob, or Read |
| Need all occurrences of an identifier | Grep or `mcp__repowise__search_codebase` |
| Exploring unfamiliar code — "how does X work?" | `mcp__repowise__get_answer` |
| Finding related code across files/modules | `mcp__repowise__get_context` |
| Understanding architecture or data flow | `mcp__repowise__get_answer` |
| Quick file pattern match (`*.test.ts`) | Glob |

**Decision logic:**
1. Exact identifier lookup → Grep/Glob (faster, precise)
2. Conceptual / architectural question → `get_answer` (one question per call)
3. Cross-file relationships, callers, "where is this used?" → `get_context` / `search_codebase`
4. Verification of a specific file → Read

## Query Best Practices

- **Be specific**: Include exact identifiers, symbol names, error text, file paths
- **Start narrow**, broaden only if results are sparse
- repowise returns cited files and symbols — treat them as **navigation context**,
  then use Read to see the full file

---
````

Added to the system prompt:

````markdown
You have full local source code plus repowise MCP tools that index your local workspace.

Available MCP tools include:
- `mcp__repowise__get_answer` — evidence-grounded answer to one how/where/why question
- `mcp__repowise__search_codebase` — hybrid search by identifier, literal, path or concept
- `mcp__repowise__get_context` — a file or symbol with callers, references and related files

Use repowise for architectural questions, cross-file relationships, and exploring unfamiliar areas.
Use Grep/Glob/Read for exact identifier lookups and quick file access.
Combine both: repowise for discovery, local tools for precision.
````
