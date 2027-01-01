# A converse from many spectator strings

## A test distribution defeats an arbitrary decoder

Fix t. For any distribution p on strings, feed the coherent superposition of z with amplitudes √p_z and attach an orthogonal reference copy of each label. Trace out lost light. Before recovery, each off-diagonal term between z and y has coefficient multiplied by exp(−(1−η)E ‖A(z−y)‖²/2). The target displacement cancels in the difference.

Dilate the receiver including all reports to an isometry. Project each normalized received branch onto the correct returned spin label. The remaining vectors have norm at most one, so their pairwise inner products have modulus at most one. Overlap with the reference-tagged input therefore bounds the fidelity above by

> `E_(z,y drawn independently from p) exp(−g ‖A(z−y)‖²/2),`

using E ≥ E₀. This input is available for any choice of p. The remaining task is geometric.

## A large diameter

Put R² = n²/r and D = max_z ‖Az‖. Suppose D/R tends to infinity. Take the unit direction of a maximizing vector. The projections of that string and its opposite are D and −D. Flipping one spin at a time gives a path with projection increments at most two in magnitude because each column is unit length. It therefore comes within two of every intermediate level. Choose a growing number L of equally spaced levels, with L = o(D/R), and put equal probability on one string near each. Distinct projections differ by much more than R and identical draws occur with probability 1/L. If gR² has a strictly positive or infinite limit, the upper bound tends to zero.

## A controlled diameter, with enough modes

Suppose D ≤ C R for a fixed C. First let n ≤ m−1, so R² = n. Take p uniform on independent signs. Let H = AᵀA. It has trace n, diagonal one and operator norm at most D. Indeed for a unit direction v the sum of absolute inner products of v with the columns is at most D by choosing their signs. Each term is at most one, so the squared sum in the sense of the sum of squares is also at most D.

For independent strings z,y, the coordinates of z−y are independent, centered, with second moment two and fourth moment eight. Thus ‖A(z−y)‖² has mean 2n and variance at most 8 tr(H²), by expanding pairs of indices. This is O(nD) = o(n²). Distances squared divided by 2R² tend to one in probability.

## A controlled diameter, with fewer modes

If n > m−1, write sⱼ for row j of the sign matrix before multiplying by √wⱼ, and let ρⱼₗ = sⱼ·sₗ/n. Choosing z equal to sⱼ yields

> `Σ_l w_l ρⱼₗ² ≤ D²/n² ≤ C²/(m−1).`

Consequently every weight is at most C²/(m−1). Set δ = m^(−1/4) and retain rows with weight at least (1−δ)/m. Discarded rows have total weight at most 1−δ, so at least δ(m−1)/C² rows remain. For each j the sum of ρⱼₗ² over retained l is bounded by a constant, by the same inequality. Choose p by drawing a uniform retained row and taking its sign string. Two independent rows have correlation tending to zero in probability, including the vanishing chance of coincident indices.

For distinct rows j,l, use just output coordinates j and l. Their squared distance is at least

> `n² (wⱼ+wₗ) (1−ρⱼₗ)² ≥ 2n² (1−δ)(1−ρⱼₗ)²/m.`

This is at least (1−o(1)) 2R² in probability. The argument uses many possible test strings. A single two-branch cat would keep a diagonal fidelity contribution of one half, too large to settle the full curve.

## Taking the limit

Along any subsequence pass to one on which gR² has a limit in the extended nonnegative reals and D/R is bounded or tends to infinity, separating the two mode regimes if necessary. For zero limit use fidelity at most one. Otherwise the distance estimates and boundedness of the kernel give limsup fidelity at most exp(−lim gR²), including zero for an infinite exponent. The argument applies to arbitrary sequences of designs and therefore to approximate optimizers. The [echo receiver](echo.md) attains the same additive limit on the stated array families.

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
