---
name: handoff
description: Save the current task state to HANDOFF.md so work can resume after /clear or in a new session without re-exploring. Use when the user says handoff, before /clear on unfinished work, or when context is getting large.
---

Write (or overwrite) `HANDOFF.md` at the project root (or the current directory if there is no project), max ~40 lines:

```
# Handoff — <date>
## Goal
## Done (files touched, with paths)
## Current state (what works, what fails — exact error if any)
## Next steps (ordered, concrete)
## Key facts / decisions (commands to build/test, gotchas)
```

Rules: facts only, no narrative; reference `path:line` instead of pasting code; never include secrets. If the project is a git repo, do not commit the file unless asked and suggest adding it to `.gitignore`.

Then tell the user: "État sauvegardé dans HANDOFF.md — tu peux faire /clear puis me dire « reprends depuis HANDOFF.md »."

When resuming: read `HANDOFF.md` first, continue from "Next steps", and delete or update it once the task is finished.
