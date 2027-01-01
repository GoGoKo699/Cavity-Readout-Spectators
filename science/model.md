# A sign-controlled optical pointer

## Readout contract

The target has a classical Z value t = ±1. There are n spectator spins in an unknown state, potentially entangled with a reference. A predetermined sequence of local π pulses chooses signs in m orthogonal temporal modes and restores the computational labels. Use a real vector a for the target and a real matrix A with m rows and n columns for the spectators. For a probability vector w, each entry in row j of A and the corresponding aⱼ is either sign times √wⱼ. Thus every spin has the same unit coupling norm. For each spectator string z in {−1,+1}ⁿ the interaction leaves the string unchanged and creates a coherent field with real amplitude vector

> `√E (t a + A z).`

E is a nonnegative strength parameter, the photon number from a single spin alone. The emitted mean for a particular basis string is E times the squared norm of the sum, bounded above by E(n+1)². This is a linear displacement model, with no saturation, pulse overlap, unaccounted spin dynamics or feedback within the sequence. Known phases can be corrected. The spins are fully occupied, with no encoding before interrogation. The target itself is unavailable to the receiver.

Pure loss of power transmission η in (0,1] splits the amplitude into the received and lost parts, scaled by √η and √(1−η). Real coherent vectors with amplitudes α and β have overlap exp(−‖α−β‖²/2), from the normalized exponential series. A joint trace-preserving instrument on the spectators and received light outputs a guess of t and the restored spectators. No postselection is allowed.

Require the error to be at most a fixed ε in (0,1/2) for either target value and every spectator input. For each t and pure input of spectators and reference, take the expectation of the projector onto that input in the unconditional returned state with reference. Minimize this squared fidelity over inputs and t. Optimize over E, signs, weights and receiver. The reference has no interactions.

## Cost of the target

Fix a spectator basis string. The two received states differ by a coherent displacement 2√(η E) a and the spectator register is identical. The minimum equal-prior error is

> `(1 − √(1 − exp(−4η E)))/2.`

This follows by diagonalizing the difference of two pure-state projectors. The worst-case requirement forces E ≥ E₀ = log(1/(4ε(1−ε)))/(4η). Define g = (1−η)E₀.

## Asymptotic result

Let n and m tend to infinity. For achievability take m an order admitting a real Hadamard matrix, for example any growing power of two. Assume one of the following.

- n ≤ m−1.
- n is divisible by m−1.
- n/(m−1) tends to infinity.

With r = min(n,m−1) the optimum is exp(−g n²/r) + o(1). Efficiency may vary along the sequence. The [upper bound](bound.md) requires none of the divisibility or Hadamard restrictions. For intermediate nonintegral aspect ratios the [finite construction](echo.md) gives an explicit bound and we make no optimality claim there.

This is a joint-state benchmark. It does not quantify the fidelity of a single chosen neighbor or the disturbance conditional on a particular report.

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
