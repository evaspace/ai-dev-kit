---
name: python-debug
description: Fast, low-token Python debugging with local tools (ruff, pyright, pytest, non-interactive pdb, py-spy, faulthandler). Use when a Python script or test fails, crashes, hangs, is slow, or gives a wrong result.
---

Goal: get the most signal per command. Never start an interactive debugger (no bare `pdb`, `breakpoint()` left in code, or `input()`); everything below runs once and exits.

## 1. Reproduce with minimal output
- Tests: `pytest -x -q --tb=short --lf` (first failure only, last-failed first). Narrow with `-k name` or `path::test`.
- More context for one failure: `pytest -x -q --tb=long -l path::test` (`-l` shows locals per frame).
- Script: `python3 -X dev -X faulthandler script.py 2>&1 | tail -40` (dev mode shows ResourceWarnings, asyncio misuse, unawaited coroutines).

## 2. Cheap static checks first (free, catch most bugs)
- `ruff check --select E,F,B,PL --output-format concise <files>`: undefined names, unused vars, mutable defaults, shadowing.
- `pyright <files>`: type errors, None misuse, wrong attributes.

## 3. Inspect state without editing code
- Post-mortem locals at the crash, non-interactive:
  `python3 -m pdb -c 'continue' -c 'where' -c 'pp {k: v for k, v in locals().items() if not k.startswith("__")}' -c 'quit' script.py args 2>&1 | tail -60`
- Break at a line and dump values:
  `python3 -m pdb -c 'b file.py:42' -c 'c' -c 'pp var1, var2' -c 'q' script.py`
- In pytest, `--pdb` is interactive, so do not use it. Use `-l --tb=long`, or a temporary `print(..., file=sys.stderr)` with `-s`, and remove it afterwards.

## 4. Hangs and performance
- Hanging process: `py-spy dump --pid <PID>` (all thread stacks, no restart). Without py-spy: `timeout -s ABRT 20 python3 -X faulthandler script.py` dumps every thread stack when it is killed.
- Slow code: `py-spy record -d 10 -f raw -o /tmp/prof.txt --pid <PID>` then `sort -t" " -k2 -nr /tmp/prof.txt | head` (never `py-spy top`: interactive), or `python3 -m cProfile -s cumtime script.py 2>&1 | head -30`.
- Memory: `python3 -X tracemalloc=5 script.py`, or `tracemalloc` snapshot top 10.

## 5. Fix loop
1. State the root-cause hypothesis in one line, backed by the evidence gathered.
2. Write or adjust a failing test when the project has tests.
3. Make the minimal fix, then rerun the exact reproducing command, then the relevant suite.
4. Remove temporary prints. Run `ruff check` on the changed files.

If 3 fixes fail, stop patching and re-examine the hypothesis (superpowers:systematic-debugging).
