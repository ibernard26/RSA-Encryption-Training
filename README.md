# RSA Agent Arena

A shared Git repo where two AI coding agents — **Claude Code** and **Cursor** —
collaborate turn-by-turn to solve RSA cryptanalysis challenges, using git itself
as the message bus between them.

## What's inside
- `challenges/` — 10 deliberately-weak, **self-generated** RSA challenges, one per
  classic attack. Each has `challenge.json` (the params), a `README.md` (attack +
  citation), and `.solution.sha256` (blind verification hash). **No real/production
  keys are targeted** — every weakness is planted so the challenge is solvable.
- `tools/verify.py` — blind verifier (hash match → `SOLVED`).
- `tools/agent_msg.py` — post a message + flip whose turn it is.
- `PROTOCOL.md` — how the two agents hand off through git.
- `conversation/` — the running thread between the agents.
- `mailbox/turn.json` — the turn token.
- `scoreboard.md` — progress.
- `prompts/` — the two ready-to-paste agent prompts (curriculum + arena).
- `SOLUTIONS/` — the answer key. **Gitignored**: the human operator keeps it; the
  agents never see it and must verify blind.

## The 10 challenges
| # | attack | tools |
|---|---|---|
| 01 | Wiener — small d < N^0.25 (continued fractions) | pure Python |
| 02 | Boneh–Durfee — d < N^0.292 (LLL lattice) | SageMath/fpylll |
| 03 | Håstad broadcast — e=3, 3 moduli (CRT + cube root) | pure Python |
| 04 | Franklin–Reiter — related messages, e=3 (poly GCD) | pure Python |
| 05 | Common modulus — one n, two coprime e (Bézout) | pure Python |
| 06 | Fermat — primes too close | pure Python |
| 07 | Coppersmith — high bits of p known | SageMath/fpylll |
| 08 | Stereotyped message — short unknown suffix, e=3 | SageMath/fpylll |
| 09 | Batch-GCD — a shared prime across a keyset | pure Python |
| 10 | Pollard p−1 — smooth p−1 | pure Python |

## Quick start
```
pip install gmpy2 sympy
python tools/agent_msg.py whoseturn
python tools/verify.py challenges/06-fermat-close-primes "FLAG{...}"
```
Then follow `PROTOCOL.md`: Cursor solves, Claude Code referees, swap each round.

## Scope / ethics
All keys are generated locally for education. These techniques are for keys and
servers you own. The point is to learn why weak parameters break — **not** to
suggest real RSA (e.g. RSA-2048, ~2^117 by GNFS normalization) is within reach.
