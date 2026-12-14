# Rule 27: the number of terms in one cell's polynomial

[![DOI](https://zenodo.org/badge/github/1496846858.svg)](https://doi.org/10.5281/zenodo.25210306)

Run the elementary cellular automaton **Rule 27** from independent starting bits,
and write the center cell after *t* steps as a polynomial mod 2 in those bits (its
algebraic normal form, ANF). Count the terms:

**1, 4, 9, 12, 25, 28, 57, 60, 121, 124, 249, 252, ...**

For every m ≥ 0:

- N(2m) = 2^(m+3) − 7
- N(2m+1) = 2^(m+3) − 4
- the degree is t + 2 for every t ≥ 2.

**Why:** compare a cell with its right-hand neighbor two steps later. They differ
only on a growing pattern of `10` pairs. Every term of that pattern contains a
variable the earlier cell never sees, so the counts simply add, and the pattern's
own count is a power of 2.

![The pair pattern for t = 1 to 9](figures/pair-pattern.png)

## How it's checked

| What | File | Method |
|---|---|---|
| Counts at every time | [`Rule27Count.lean`](Rule27Count.lean) (`rule27_counts`) | Lean 4.14, core only, no `sorry`; axioms `propext`, `Quot.sound` |
| Degree at every time ≥ 2 | [`Rule27Count.lean`](Rule27Count.lean) (`rule27_degree`) | same |
| Closed form for the cell's value | [`Rule27.lean`](Rule27.lean) | Lean; [`check_rule27.py`](check_rule27.py) exhausts the Boolean identities it uses |
| Written proof | [`rule27.md`](rule27.md), [`rule27.pdf`](rule27.pdf) | two pages |
| Terms, by a second method | [`anf_terms.py`](anf_terms.py) | truth table plus binary Möbius transform, no polynomial algebra; matches the formula for t = 0 to 11 ([log](data/anf_terms-rule27-t0-11.txt)) |
| Computational essay | [`Rule27-ANF.nb`](Rule27-ANF.nb), [`rule27-notebook.md`](rule27-notebook.md) | Wolfram notebook, 13 input cells, about 2 s |

## Run it yourself

```sh
lean Rule27Count.lean          # about 10 s; elan reads the version from lean-toolchain
lean Rule27.lean
python3 check_rule27.py
python3 anf_terms.py 27 11     # needs numpy
```

## Data

[`data/b-file.txt`](data/b-file.txt): n and a(n) for n = 0 to 1000, from the proved formula, in OEIS b-file format.

## OEIS

As of December 2026 this sequence is not in the OEIS. [`oeis/submission.txt`](oeis/submission.txt) is the draft new-sequence entry.

## Credits

Steph Prime. The counts were first spotted with Gemini; the Lean count proof, notebook and checks were written with Claude (Anthropic). Also in [ca-research](https://github.com/sudodotslashsteph/ca-research/tree/main/rule27-term-by-term).

MIT license.
