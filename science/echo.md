# Echo schedule and quantum erasure

## Separate the readable mode

Use E = E₀ and equal pulse weights. Normalize the columns of an order-m Hadamard matrix by √m. Assign the first column to a. If needed flip mode signs so this column is positive. Assign the remaining columns to spectator groups as evenly as possible. For powers of two, start at the matrix [1] and double the order by taking two copies across the top and a positive and a negative copy across the bottom.

An orthogonal change of optical modes separates the received target into a single mode in one of the pure states with amplitudes ±√(η E₀). The optimal binary measurement has equal conditional errors by the reflection symmetry, using random symmetrization if needed. This attains ε and makes the target record independent of the spectator input.

For each remaining mode measure momentum, conjugate to its real displacement. In momentum representation translating the vacuum wave packet by position d multiplies it by exp(−i d p), with d = √2 times the real amplitude in units where the vacuum variance is 1/2. Thus the density of each report is independent of z. Its phase is known and linear in z. Apply the opposite single-spin Z rotations, controlled by the reports. The collected spectator field then leaves no record of z. This step needs no target value. Only lost light suppresses coherences. The resulting multiplier on entry (z,y) is exactly

> `exp(−g ‖A(z−y)‖²/2).`

This describes the ideal continuous-outcome receiver. It assumes a lossless mode mixer and exact phase correction after collection.

## Fidelity for the whole register

Write an arbitrary joint input as a sum over z of basis strings times unnormalized reference vectors, and let p_z be their squared norms. Its squared fidelity after correction equals the mean of that multiplier on two independent strings drawn from p, since contractions with matching spin labels pick out the squared norms. Orthogonality of the reference vectors is unnecessary.

For D = max_z ‖Az‖, the mean squared distance is twice the variance of Az and at most 2D². Jensen therefore gives fidelity at least exp(−g D²). The factor of two from the variance cancels the one half in the coherent-state overlap.

The group sizes bⱼ satisfy D² = Σ bⱼ², since each group coefficient is a sum of its member signs and all can align at once. This equals n if n ≤ m−1 and n²/(m−1) when m−1 divides n. Otherwise its excess over n²/(m−1) is at most (m−1)/4, by the variance of rounding. Thus D² = (1+o(1)) n²/r in the stated families.

The schedule has m bins with at most O(nm) sign choices, m−1 quadrature measurements and one binary target measurement. A finite optical network with O(m²) pairwise mixers implements the mode rotation, or a Walsh network uses O(m log m) for powers of two. Precision and bandwidth costs are outside the model.

[Receiver-independent bound](bound.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
