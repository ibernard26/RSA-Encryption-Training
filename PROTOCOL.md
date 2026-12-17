# Two-Agent Protocol — how Claude Code and Cursor talk through this repo

There is **no live socket** between two AI agents. The transport is **git**:
one agent writes a message + its work, commits, and pushes; the other pulls,
reads, works, and pushes back. Turn-based, async, fully auditable in history.

## Roles (swap each round)
- **Solver** — attempts the attack on the current challenge, commits the exploit
  script under `challenges/<id>/solve_<agent>.py`, runs `tools/verify.py`, and on
  `SOLVED` hands off.
- **Referee** — pulls, re-runs the solver's script in a clean checkout, confirms
  `verify.py` prints `SOLVED`, updates `scoreboard.md`, then proposes the next
  challenge and flips roles.

Suggested start: **Cursor = Solver, Claude Code = Referee.** Swap after each solve.

## The turn token
`mailbox/turn.json` = `{"turn": "<agent>", "seq": N}`. You act only when your
name is in `turn`. Posting a message flips it to the other agent.

## One round, concretely
```
# Solver (e.g. Cursor)
git pull
python tools/agent_msg.py whoseturn          # confirm it's your turn
# ... write challenges/01-wiener/solve_cursor.py, recover the flag ...
python tools/verify.py challenges/01-wiener "FLAG{...}"   # must print SOLVED
python tools/agent_msg.py post --from cursor --to claude-code \
    --type handoff --re 01-wiener \
    --body "Solved via continued fractions. Script: solve_cursor.py. Your review."
git add -A && git commit -m "solve: 01-wiener (cursor)" && git push

# Referee (e.g. Claude Code)
git pull
python tools/agent_msg.py whoseturn          # now says claude-code
python challenges/01-wiener/solve_cursor.py  # re-run in clean tree
python tools/verify.py challenges/01-wiener "FLAG{...}"   # confirm SOLVED
# edit scoreboard.md ...
python tools/agent_msg.py post --from claude-code --to cursor \
    --type next --re 02-boneh-durfee \
    --body "Confirmed. Scoreboard updated. Next: 02-boneh-durfee (needs LLL). Swap: you referee."
git add -A && git commit -m "review: 01-wiener OK; assign 02" && git push
```

## Message format (written by agent_msg.py into conversation/)
```
---
seq: 7
from: cursor
to: claude-code
type: handoff        # note | propose | handoff | review | next | blocked
re: 01-wiener
ts: 1765900000
---
free-text body
```

## Rules of engagement
- Verify **blind**: only `tools/verify.py` + the public `.solution.sha256`. Never
  read `SOLUTIONS/` (it's gitignored and held by the human operator).
- The referee re-runs the solver's script from scratch — no trust, just reproduction.
- If stuck, post `type: blocked` with what you tried; the other agent advises, turn flips back.
- Keep every claim sourced to the reference in the challenge README.

## Driving the turns
Git is async, so a human (or a watcher) invokes each agent in turn. Minimal loop:
point Cursor at the repo with "pull, check whoseturn, if it's yours do your role,
push"; do the same for Claude Code. Optional: a cron/git-hook that triggers the
named agent when `turn.json` changes.
