#!/usr/bin/env python3
"""Blind verifier. Usage: python tools/verify.py <challenge-dir> "<recovered plaintext>"
Exits 0 and prints SOLVED if sha256(plaintext) matches the challenge hash."""
import sys, hashlib, os
if len(sys.argv)!=3:
    print("usage: verify.py <challenge-dir> <plaintext>"); sys.exit(2)
d, guess = sys.argv[1], sys.argv[2]
want = open(os.path.join(d,".solution.sha256")).read().strip()
got = hashlib.sha256(guess.encode()).hexdigest()
if got==want:
    print("SOLVED", d); sys.exit(0)
print("WRONG  ", d); print(" expected:", want); print(" got     :", got); sys.exit(1)
