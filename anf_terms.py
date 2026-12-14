#!/usr/bin/env python3
"""Count the terms of one cell's algebraic normal form (ANF) for an elementary CA.

Start from 2t+1 free bits x_{-t}..x_t on the line, run elementary rule R for t
steps, and write the center cell as a polynomial mod 2 in those bits. This
prints the number of monomials and the degree for t = 0..T.

Method (independent of ca-research's gf2_checks.py and of the Lean proofs):
build the center cell's truth table over all 2^(2t+1) inputs with numpy, then
apply the binary Moebius transform, which turns a truth table into ANF
coefficients. No polynomial algebra is used.

Usage:  python3 anf_terms.py RULE [TMAX]      e.g.  python3 anf_terms.py 27 10
Memory is about 2^(2t+1) bytes per row of cells, so t = 11 needs a few GB.
"""
import sys
import numpy as np


def center_truth_table(rule, t):
    n = 2 * t + 1
    idx = np.arange(1 << n, dtype=np.uint32)
    cells = [((idx >> j) & 1).astype(np.uint8) for j in range(n)]
    table = np.array([(rule >> k) & 1 for k in range(8)], dtype=np.uint8)
    for _ in range(t):
        cells = [table[4 * cells[j - 1] + 2 * cells[j] + cells[j + 1]]
                 for j in range(1, len(cells) - 1)]
    assert len(cells) == 1
    return cells[0], n


def anf(truth, n):
    a = truth.copy()
    for i in range(n):
        a = a.reshape(-1, 2, 1 << i)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    return a


def popcount(x):
    x = x.astype(np.uint32)
    c = np.zeros_like(x)
    while x.any():
        c += x & 1
        x >>= 1
    return c


def main():
    rule = int(sys.argv[1])
    tmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    for t in range(tmax + 1):
        truth, n = center_truth_table(rule, t)
        coeffs = anf(truth, n)
        support = np.nonzero(coeffs)[0]
        degree = int(popcount(support).max()) if len(support) else -1
        print(f"rule {rule} t={t} terms={len(support)} degree={degree}", flush=True)


if __name__ == "__main__":
    main()
