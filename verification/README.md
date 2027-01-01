# Reproducing the examples

Use Python 3.10 or later with the standard library. Keep assertions enabled. From the repository root run

> `python3 verification/check.py`

Each line prints n, m, the maximum displacement norm squared and the uniform-string fidelity at g = 0.02. The squared norms must be 3, 12, 17 and 4. The script checks zero spectator projection into the target mode, computes all pairwise overlaps and tests Jensen's lower bound. A separate substitution checks the target error. Finite examples do not settle the arbitrary-receiver converse or any asymptotic assertion.

[Scientific arguments](../science/README.md) · [Source](check.py)
