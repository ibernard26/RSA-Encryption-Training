#!/usr/bin/env python3
"""Recover the 01-wiener FLAG by Wiener's continued-fraction attack.

Reference: M. Wiener, Cryptanalysis of Short RSA Secret Exponents, IEEE-IT 1990.
The private exponent is small enough (d < N^0.25) that d appears as the
denominator of a convergent of e/N.
"""

import json
import math
import os


def continued_fraction(numer, denom):
    while denom:
        quot = numer // denom
        yield quot
        numer, denom = denom, numer - quot * denom


def convergents(cf):
    h_prev2, h_prev1 = 0, 1
    k_prev2, k_prev1 = 1, 0
    for a in cf:
        h = a * h_prev1 + h_prev2
        k = a * k_prev1 + k_prev2
        yield h, k
        h_prev2, h_prev1 = h_prev1, h
        k_prev2, k_prev1 = k_prev1, k


def integer_sqrt(n):
    if n < 0:
        return None
    root = math.isqrt(n)
    return root if root * root == n else None


def wiener(n, e):
    for k, d in convergents(continued_fraction(e, n)):
        if k == 0:
            continue
        if (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        # (x - p)(x - q) = x^2 - (n - phi + 1)x + n
        s = n - phi + 1
        disc = s * s - 4 * n
        root = integer_sqrt(disc)
        if root is None:
            continue
        if (s + root) % 2 != 0:
            continue
        p = (s + root) // 2
        q = (s - root) // 2
        if p > 1 and q > 1 and p * q == n:
            return d
    return None


def int_to_flag(m):
    if m <= 0:
        return None
    length = (m.bit_length() + 7) // 8
    raw = m.to_bytes(length, "big")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    if text.startswith("FLAG{") and text.endswith("}"):
        return text
    # A leading zero byte can appear when the integer encoding dropped it.
    padded = b"\x00" + raw
    try:
        text = padded.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if "FLAG{" in text and text.endswith("}"):
        return text[text.index("FLAG{") :]
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "challenge.json"), encoding="utf-8") as fh:
        params = json.load(fh)
    n = int(params["n"])
    e = int(params["e"])
    c = int(params["c"])
    d = wiener(n, e)
    if d is None:
        raise SystemExit("Wiener attack did not recover d")
    flag = int_to_flag(pow(c, d, n))
    if flag is None:
        raise SystemExit("decrypted plaintext is not a FLAG")
    print(flag)


if __name__ == "__main__":
    main()
