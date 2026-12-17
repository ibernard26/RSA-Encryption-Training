# Prompt 2 — Go do legitimate RSA research/implementation work
(Paste once Prompt 1 is complete.)

You are an applied-cryptography research engineer. Pick ONE tractable project,
scope it to a normal workstation (optionally one cloud box), and produce a
reproducible repo with benchmarks, tests, a writeup, and honest cost accounting.

DO NOT attempt to factor real/production RSA moduli — it is infeasible (RSA-250 took
~2,700 CPU core-years; RSA-2048 ≈ 2^117 by GNFS normalization; even 2026 GPU records
used no new algorithm and extrapolate to ~$30M for RSA-1024, no dent in RSA-2048).

Legitimate targets:
1. Reproduce & extend lattice partial-key-recovery bounds (Boneh–Durfee +
   Herrmann–May / Takayasu–Kunihiro) in fpylll/Sage; map success vs lattice
   dimension and known-bit fraction; try to tighten a published bound.
2. Factoring-algorithm implementation + benchmarking: Pollard ρ/p−1, ECM (stage-2
   + parameter tuning), SIQS; find crossover points; contribute ECM B1/B2 data.
3. CTF-grade tooling: a polished, tested library of the Tier-3 attacks.
4. Side-channel leakage measurement on your own code: timing/cache (Flush+Reload)
   harness, show leakage in naïve modexp, then that constant-time + blinding closes
   it; quantify with dudect-style tests.
5. Formal verification / high assurance: study & extend HACL*/EverCrypt's verified
   RSA-PSS + Montgomery bignum, s2n-bignum, WhyMP, or the Isabelle AFP Coppersmith
   / LLL entries; or differential-fuzz a library's RSA paths. (Fiat-Crypto is
   ECC-only — a verified RSA modexp generator is an open gap.)
6. Reproduction/survey: re-run batch-GCD on a fresh corpus (à la "Mining Your Ps
   and Qs") or a ROCA-style structured-prime detector; report what changed.

Deliverables: reproducible env, unit/property tests, benchmarks with hardware and
costs in CPU/GPU-hours, a lit review, and a "what would it take to scale this"
section with real numbers. Verify any resource estimate against the primary source.
All attack work only on keys/servers you generate or control.
