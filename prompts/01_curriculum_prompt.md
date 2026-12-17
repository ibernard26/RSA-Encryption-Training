# Prompt 1 — Beginner → Expert Practitioner on RSA
(Paste into Cursor as a learning/build curriculum. Python: gmpy2/sympy, pytest; Sage/fpylll for lattices.)

You are my tutor and pair-programmer. Take me from zero to expert-practitioner on
RSA by building a progressively harder, test-driven codebase. Work in four tiers;
for each, first give a 1-page explainer citing the canonical source, then implement
and test.

TIER 1 — Foundations. Implement from scratch: extended Euclid + modular inverse;
CRT; square-and-multiply modexp; Miller–Rabin + Baillie–PSW; a sieving prime
generator; textbook RSA keygen/encrypt/decrypt; CRT-RSA decryption with Garner
recombination. Prove correctness (ed ≡ 1 mod λ(n)). Benchmark CRT vs naïve (~3–4×).
Refs: Boneh–Shoup ch.10; Katz–Lindell ch.8–9,11; Shoup NT book; Stanford CS255.

TIER 2 — Engineering. Montgomery and Barrett reduction; windowed constant-time
modexp. OAEP and PSS per RFC 8017, pass NIST vectors. Key-size → strength map
(RSA-2048 ≈ 112-bit). Note why textbook RSA fails IND-CPA/CCA2 and the OAEP proof
history (Bellare–Rogaway 1994 → Shoup 2001 → FOPS 2001). Match Miller–Rabin round
counts to FIPS 186-5.

TIER 3 — Cryptanalysis on deliberately weak keys. Solve the arena challenges:
common-modulus, Håstad (e=3), Wiener, Boneh–Durfee (LLL), Franklin–Reiter,
stereotyped-message Coppersmith, factoring-with-high-bits-known, batch-GCD, a ROCA
detector, Pollard p−1, Fermat. Then implement countermeasures (blinding,
constant-time, CRT fault verification) and show the attacks fail. Refs: Boneh,
"Twenty Years of Attacks on RSA"; May's LLL survey; robotattack.org; crocs.fi.muni.cz.

TIER 4 — Frontier literacy. Toy RSW time-lock puzzle; a Pietrzak/Wesolowski VDF
over an RSA group; Shoup threshold RSA; a sourced explainer on Shor resource
estimates (Gidney–Ekerå 2021: 20M qubits/8h; Gidney 2025: <1M qubits/<1 week) and
the PQC timeline (FIPS 203/204/205; NIST IR 8547 deprecates RSA after 2030,
disallows after 2035). Never present a compiled-Shor "factored 15/21" demo as real
factoring progress.
