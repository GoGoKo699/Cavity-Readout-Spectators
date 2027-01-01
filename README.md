# Protecting spectator spins during a cavity readout

**How much spectator coherence can survive reading one target through a shared lossy pointer?**

A probe pulse can carry information about every spin, even when only one is supposed to be measured. Echoes remove spectators from the observed signal. Lost light still carries their coherences away.

For a real coherent displacement model with equal coupling, m pulse bins and n unencoded spectators, put r = min(n,m−1). With power efficiency η and target error at most ε, define

> `λ = [(1−η)/(4η)] log[1/(4ε(1−ε))] · n²/r.`

The optimal minimum squared fidelity of the spectators, including any reference, is **exp(−λ) + o(1)** along the growing [array families](science/model.md). This is an additive asymptotic, including when λ diverges. The echoes use predetermined sign reversals. The converse allows a joint receiver on the collected field and all spectators.

| Pulse supply | Loss factor in λ |
|---|---|
| m much smaller than n | Approximately n²/m |
| At least n+1 available Hadamard bins | n |

The distinction matters even with a fixed single-spin readout error. For example at m near √n the loss fraction must be of order n^(−3/2) or smaller to retain a fixed positive worst-case fidelity. This benchmark assumes orthogonal temporal modes and ideal spin flips. It does not include spontaneous emission or a finite resonator bandwidth.

## Follow the argument

1. [A sign-controlled optical pointer](science/model.md) — Specify the allowed controls, target accuracy and spectator criterion.

2. [Echo schedule and quantum erasure](science/echo.md) — Build the receiver and bound its fidelity for every entangled input.

3. [A converse from many spectator strings](science/bound.md) — Use an inaccessible loss record to bound every receiver, including joint recovery.

[Scientific guide](science/README.md) · [Prior work and bibliography](references/README.md) · [Educational bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Reader guide](llms.txt)

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) explains the finite checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
