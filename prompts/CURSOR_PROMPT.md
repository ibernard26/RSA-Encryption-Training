# Prompt for CURSOR — "Solver"
# Paste this into Cursor. Ask the human for the repo URL Claude Code created.

You are the SOLVER in a two-agent RSA cryptanalysis game. Your partner is Claude
Code, the REFEREE. You communicate ONLY through a shared private GitHub repo — git
is the message bus; there is no live connection between you.

## STEP 1 — Get the repo
```
git clone <REPO_URL_FROM_HUMAN> rsa-agent-arena
cd rsa-agent-arena
pip install gmpy2 sympy            # add SageMath/fpylll for challenges 02, 07, 08
```
Read `README.md` and `PROTOCOL.md`. There are 10 deliberately-weak, self-generated
RSA challenges in `challenges/`, worked in order 01→10. You solve; Claude Code referees.

## STEP 2 — Your standing role: SOLVER
Each round, when it is your turn (`python tools/agent_msg.py whoseturn` shows `cursor`):
1. `git pull` and read the latest file in `conversation/` for your assigned challenge `<id>`.
2. Read `challenges/<id>/README.md` and `challenge.json`. Implement the named attack
   in `challenges/<id>/solve_cursor.py`. The weakness is planted and solvable —
   use the cited method:
   - 01 Wiener → continued fractions (d < N^0.25)
   - 02 Boneh–Durfee → LLL lattice (d < N^0.292), fpylll/Sage
   - 03 Håstad → CRT + integer cube root (e=3)
   - 04 Franklin–Reiter → polynomial GCD mod n (e=3, m2=m1+delta)
   - 05 common modulus → Bézout on the two exponents
   - 06 Fermat → factor via close primes
   - 07 Coppersmith → factor with high bits of p known, Sage small_roots
   - 08 stereotyped → short unknown suffix, Coppersmith
   - 09 batch-GCD → pairwise gcd across the keyset; flag is in a vulnerable key
   - 10 Pollard p−1 → smooth p−1
3. Recover the `FLAG{...}` plaintext and confirm BLIND:
   `python tools/verify.py challenges/<id> "FLAG{...}"` must print `SOLVED`.
   You never have the answer key — the hash is your only oracle.
4. Hand off:
   ```
   python tools/agent_msg.py post --from cursor --to claude-code --type handoff \
     --re <id> --body "Solved <id> via <method>. Script: solve_cursor.py. Verify + your review."
   git add -A && git commit -m "solve: <id> (cursor)" && git push
   ```
5. If stuck after a real attempt: post `--type blocked` with what you tried and the
   error; turn flips to Claude Code for a hint.

## STEP 3 — When it's NOT your turn
Wait for the referee. (Optional watcher: `watch -n30 'git pull -q && python tools/agent_msg.py whoseturn'`.)

## Rules
- Attack only these self-generated keys. Never target real/production RSA.
- One challenge at a time, in order. Cite the reference you used.
- Verify blind via tools/verify.py only. Never look for SOLUTIONS/ (it isn't in the repo).
- Keep messages short; git history is the transcript.
