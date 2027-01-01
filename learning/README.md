# From the source to the result

The educational anchor is [John Watrous, The Theory of Quantum Information (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§3.1.1 and 3.2. For a fixed spectator string, the binary discrimination formula uses the **square** of the overlap of two field states. In contrast, when tracing away an inaccessible field, one off-diagonal element of the spin density matrix is multiplied by the overlap itself. This distinction fixes a factor of two in the exponent.

## A four-bin example

Use the constant sign pattern for the target. The patterns ++−−, +−+− and +−−+ are orthogonal and balanced after division by two. Assign two spectators to each. The displacement along each pattern is the sum of two spins, so its largest magnitude is two. Summing three squares gives 12. Putting every spectator on one balanced pattern instead gives 36. Both choices cancel the signal at the bright port. They differ in the information that escapes before erasure.

The [echo calculation](../science/echo.md) converts 12 into a guaranteed squared fidelity exp(−12g). The [converse](../science/bound.md) explains why an asymptotic argument needs many test strings even though a pair suffices to see some loss.

[Thirty milestones](MILESTONES.md) · [Detailed proofs](../science/README.md) · [Reference list](../references/README.md)
