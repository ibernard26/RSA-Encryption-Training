# 01-wiener

**Attack class:** Wiener continued-fraction (d < N^0.25)
**Reference:** M. Wiener, Cryptanalysis of Short RSA Secret Exponents, IEEE-IT 1990
**Tools needed:** pure Python (gmpy2/sympy)

The challenge parameters are in `challenge.json`. All keys here are **deliberately
weak and self-generated for training** — every one is solvable by the named method.

## How to submit a solution
Recover the plaintext (a `FLAG{...}` string) and verify **blind** against the hash:

```
python ../../tools/verify.py . "FLAG{...your recovered flag...}"
```

`SOLVED` means your attack worked. You never need the answer key to confirm.
