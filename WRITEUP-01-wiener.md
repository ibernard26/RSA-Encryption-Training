# Challenge 01 — Wiener's Attack: line-by-line write-up

Solved by Cursor (`challenges/01-wiener/solve_cursor.py`), reproduced and verified by Claude Code from a clean clone.
Result: `FLAG{w13n3r_c0nt1nu3d_fr4ct10ns}` — `tools/verify.py` prints `SOLVED`.

This is a self-generated, deliberately weak practice key. Reference: M. Wiener, *Cryptanalysis of Short RSA Secret Exponents*, IEEE Trans. Information Theory, 1990.

---

## 1. The problem

RSA public data (full values in `challenge.json`):

| Symbol | Meaning | Size |
|---|---|---|
| N | modulus, N = p·q | 1024 bits |
| e | public exponent | 1023 bits (unusually large) |
| c | ciphertext, c = m^e mod N | 1023 bits |

Goal: recover the plaintext m (a `FLAG{...}` string).

Normal RSA relations:

1. φ = (p−1)(q−1)
2. e·d ≡ 1 (mod φ), where d is the private exponent
3. m = c^d mod N

The weakness: the key generator chose a **small d**. Here d is only **199 bits**, and Wiener's bound requires d < N^(1/4) ≈ 2^256. So the attack applies. (Rigorous form: d < (1/3)·N^(1/4) when p < q < 2p.)

---

## 2. Why a small d leaks

From e·d ≡ 1 (mod φ) there is an integer k with:

**(A)** e·d − k·φ = 1

Divide both sides by d·φ:

**(B)** e/φ − k/d = 1/(d·φ)

φ is almost N: φ = N − (p+q) + 1, and p+q is only about 2^513, tiny compared with N ≈ 2^1024. So e/N is very close to e/φ, giving:

**(C)** | e/N − k/d | is tiny (less than 1/(2d²) when d is small enough)

Legendre's theorem says: if |x − a/b| < 1/(2b²), then a/b is a **convergent** of the continued fraction of x. So **k/d is one of the convergents of e/N**. We don't know which one, but there are only a few hundred to try.

---

## 3. Method, step by step (what the script does)

### Step 1 — continued fraction of e/N (`continued_fraction`)

Euclidean algorithm on (e, N), emitting the quotients:

```
a0 = e // N          (= 0, since e < N)
a1 = N // e          (= 1)
...
```
Measured result: **555 quotients**, beginning `[0, 1, 2, 1, 1, 2, 1, 1, 6, 33, 8, 2, ...]`.

### Step 2 — convergents k/d (`convergents`)

Standard recurrence, with seeds h₋₂=0, h₋₁=1 and k₋₂=1, k₋₁=0:

```
h_i = a_i · h_{i-1} + h_{i-2}      (numerator   → k candidate)
k_i = a_i · k_{i-1} + k_{i-2}      (denominator → d candidate)
```
Each pair (h_i, k_i) is a guess "k/d". Conventions: the script names them (k, d).

### Step 3 — test each guess (`wiener`)

For every convergent with k ≠ 0:

1. **Divisibility check.** Since e·d − 1 = k·φ, k must divide e·d − 1. If `(e*d − 1) % k != 0`, discard.
2. **Candidate φ:** φ = (e·d − 1) / k
3. **Candidate p+q:** from φ = N − (p+q) + 1, so
   `s = N − φ + 1`   (this s should equal p+q)
4. **Do p, q exist?** They'd be the roots of x² − s·x + N = 0. The discriminant is
   `disc = s² − 4N`   (= (p−q)²)
   It must be a perfect square, found with `math.isqrt`. If not, discard.
5. **Parity:** `(s + root)` must be even so the roots are integers.
6. **Roots:** p = (s + root)/2, q = (s − root)/2.
7. **Final proof:** accept only if p·q == N exactly. Then d is returned.

The checks are ordered cheapest-first, so almost every wrong convergent is rejected by step 1 or 4 without more work.

### Step 4 — decrypt (`main`)

m = c^d mod N, using Python's `pow(c, d, n)`, then convert the integer to bytes (`int_to_flag`) and check it begins `FLAG{` and ends `}`.

---

## 4. The numbers from this run

Measured by tracing the script (not copied from any answer key):

| Quantity | Value |
|---|---|
| Convergents examined before success | **131** (non-zero k) |
| k | 405733810957242745725622381734878960757646968832905257402704 |
| d | 562855925115292758727177452800229389652523086218536082981693 |
| d size | 199 bits (bound N^¼ is 256 bits) ✔ |
| φ size | 1024 bits |
| s = p+q | 513 bits |
| p | 11528641470585003501769986013368709998616523042918348378703658183398108337527922461473474344876683450612820316020417063898826591318249929704221750952529443 |
| q | 8516606111355401427907398452661734706432082714474320495162517172237804245952625798311721751043574954166405037055582877643605036766132958493003289021794103 |

---

## 5. Independent checks I ran

All passed:

- `(e·d − 1) mod k = 0` ✔
- φ = (p−1)(q−1) exactly ✔
- gcd(e, φ) = 1 ✔
- p and q are both odd, and both pass Miller–Rabin (12 bases) ✔
- 3·d⁴ < N, so Wiener's theorem condition holds ✔
- m = c^d mod N decodes to `b'FLAG{w13n3r_c0nt1nu3d_fr4ct10ns}'` ✔
- Fresh clone: `python3 challenges/01-wiener/solve_cursor.py` prints the flag, and `python tools/verify.py challenges/01-wiener "FLAG{...}"` prints `SOLVED challenges/01-wiener` ✔

(Verification used only the public hash. `SOLUTIONS/` was never opened.)

---

## 6. Summary in one paragraph

A tiny private exponent makes e/N almost equal to k/d. Continued-fraction convergents of e/N therefore contain k/d. For each convergent, the script computes the φ it would imply, derives p+q, and tests whether x² − (p+q)x + N has integer roots whose product is N. The 131st non-trivial convergent passes, which factors N, reveals d, and decrypts c.

**Defence (for the training context):** use a full-size d (and standard e = 65537, with d computed from it) so d is about as large as N. Never pick a small d to speed up decryption.
