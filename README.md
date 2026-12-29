# ai-dev-kit

The rules, hooks and skills I give Claude Code: an anti-slop web design rulebook, 12 hooks that stop wasted tokens, 5 skills and a `CLAUDE.md` template. Free, no API key, runs on a Claude Pro subscription.

Site: **[ia.pierref.eu](https://ia.pierref.eu)**. Turn on the slop switch to see the banned tells applied to the page itself.

![ia.pierref.eu as built with the anti-slop rules: a dark split hero with the headline "Rules I give my AI agent" and a working slop switch panel](docs/clean.webp)

![The same page with the slop switch fully on: violet-to-pink gradient, gradient text, pill button, glow and the stock headline "Supercharge your AI workflow."](docs/slop.webp)

## What is inside

| Path | What it does |
| --- | --- |
| [`skills/anti-slop`](skills/anti-slop/SKILL.md) | The 20 visual tells of AI-made websites, banned by default, each with its one exception. Plus the colour rule. |
| [`skills/design-taste-frontend`](skills/design-taste-frontend) | Deals an art direction from a study of 247 award sites, then lints and inspects the page in a real browser. |
| [`skills/python-debug`](skills/python-debug/SKILL.md) | Low-token Python debugging with local tools (ruff, pyright, pytest, non-interactive pdb, py-spy). |
| [`skills/handoff`](skills/handoff/SKILL.md) | Saves the task state to `HANDOFF.md` before `/clear`, so the next session resumes without re-exploring. |
| [`skills/mobile-app-ui-design`](skills/mobile-app-ui-design/SKILL.md) | Mobile screens, flows and components. |
| [`hooks/`](hooks) | 12 Bash hooks: block `find /`, lock files and minified files; refuse a turn that names files that do not exist; log token cost of writes; inject the last session snapshot. |
| [`settings.example.json`](settings.example.json) | Wires every hook to its event. |
| [`CLAUDE.template.md`](CLAUDE.template.md) | Global instructions: budget, way of working, git rules. |
| [`site/`](site) | The source of ia.pierref.eu, one HTML file. |

## Install

Everything, hooks included, as a Claude Code plugin. Type in Claude Code:

```
/plugin marketplace add evaspace/ai-dev-kit
/plugin install ai-dev-kit@evaspace
```

Only the skills, for Codex, Cursor, Gemini CLI and other agents too (needs Node):

```bash
npx skills add evaspace/ai-dev-kit
npx skills add evaspace/ai-dev-kit --skill anti-slop
```

By hand:

```bash
git clone https://github.com/evaspace/ai-dev-kit
cd ai-dev-kit
mkdir -p ~/.claude/skills ~/.claude/hooks
cp -r skills/* ~/.claude/skills/
cp hooks/*.sh ~/.claude/hooks/
```

Then merge the `hooks` block of `settings.example.json` into `~/.claude/settings.json`, and copy what you want from `CLAUDE.template.md` into `~/.claude/CLAUDE.md`.

Only want the rulebook? Copy `skills/anti-slop/SKILL.md`. It is plain Markdown: it also works as Cursor rules, `AGENTS.md` or `GEMINI.md`.

## Hooks, one line each

| Hook | Event | Effect |
| --- | --- | --- |
| `pre-tool-bash-guard.sh` | PreToolUse (Bash) | Blocks `find /`, `cat node_modules/...`, bare `grep -r`; warns on broad `find .` |
| `pre-tool-read-guard.sh` | PreToolUse (Read) | Blocks lock files, minified JS, binaries, oversized files. `CTO_READ_GUARD_DISABLE=1` to bypass |
| `pre-tool-token-guard.sh` | PreToolUse | Warns or blocks when auto-loaded files pass token thresholds |
| `post-write-token-diff.sh` | PostToolUse (Write, Edit) | Logs each write's token cost to `.claude/sessions/write-log.md` |
| `session-end-token-report.sh` | PostToolUse | Appends a session token estimate to `.claude/sessions/token-log.md` |
| `stop-path-guard.sh` | Stop | Exit 2 when the last answer names file paths that do not exist |
| `stop-session-snapshot.sh` | Stop | Writes `.claude/sessions/snapshot.md` after each turn |
| `user-prompt-inject-snapshot.sh` | UserPromptSubmit | Injects the previous snapshot on the first prompt |
| `user-prompt-inject-context.sh` | UserPromptSubmit | Injects matching `docs/learnings/` files by keyword |
| `user-prompt-validate-claude-md.sh` | UserPromptSubmit | Checks `CLAUDE.md` structure once per session |
| `user-prompt-ghost-scanner.sh` | UserPromptSubmit | Lists `CLAUDE.md` sections never used recently, to prune |
| `notification-token-display.sh` | Notification | Shows the auto-loaded token estimate once per session |

All hooks pass `shellcheck` and need only Bash and Python 3.

## Related

- [conclave](https://github.com/evaspace/conclave): a weighted council of Claude experts on a subscription, no API key
- [AgentVisitor](https://github.com/evaspace/AgentVisitor): get your sites indexed by AI crawlers
- [copy-for-llm](https://github.com/evaspace/copy-for-llm): a "copy for AI" button for any page

## Licence

MIT. Author: [Morgan Pierrefeu](https://morgan.pierref.eu).
