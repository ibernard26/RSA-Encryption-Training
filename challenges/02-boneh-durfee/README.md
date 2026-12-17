# 02-boneh-durfee

**Attack class:** Boneh-Durfee lattice (d < N^0.292)
**Reference:** Boneh & Durfee, EUROCRYPT 1999 / IEEE-IT 2000
**Tools needed:** SageMath/fpylll (LLL)

The challenge parameters are in `challenge.json`. All keys here are **deliberately
weak and self-generated for training** — every one is solvable by the named method.

## How to submit a solution
Recover the plaintext (a `FLAG{...}` string) and verify **blind** against the hash:

```
python ../../tools/verify.py . "FLAG{...your recovered flag...}"
```

`SOLVED` means your attack worked. You never need the answer key to confirm.
