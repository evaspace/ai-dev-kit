# Global instructions (template)

Copy to `~/.claude/CLAUDE.md` and edit. Every line here is loaded in every session: keep it short.

## Budget (flat subscription, no extra spend)
- Never enable paid APIs, API keys, extra usage or subscriptions. Free tiers only, and say so.
- No subagents unless the task truly needs parallel isolated work or the user asks. Prefer direct `rg`/`fd`/`sed -n` over search agents.
- Read only the lines you need; never re-read a file already in context. Batch independent tool calls.
- When a task is done or context is large, suggest `/clear` (run `/handoff` first if work continues) or `/compact`.

## Way of working
- Understand before editing: read the relevant code and how it is run and tested. Small task: just do it. Multi-file or risky: short plan first.
- Find the root cause before fixing; no stacked speculative patches.
- Stay in scope: no unrelated refactors, renames or reformatting.
- Verify: run tests, linters or the program after changes; report real results, including failures.
- Record durable decisions in the project's CLAUDE.md or memory, not in chat.
- Ask before: spending money, deleting or overwriting user data, touching production servers, publishing, or handling secrets. Never print secrets.
- Run `shellcheck` on any shell script you write or edit.

## Git
- Commit on a branch, never directly on `main`.
- Before any push, the README shows at least one real illustration of the project (screenshot, rendered output or diagram of the real result) stored in the repo, with a meaningful alt text.

## Web design
- For any web UI work, load the `anti-slop` skill first and check the result against it on a screenshot.
