# Thirty milestones

The first 10 steps build the tools for understanding a coherent measurement and tracing out loss. The remaining 20 connect them to the result. Each row builds on the indicated earlier steps. The [source bridge](README.md) identifies the background sections and translates their notation.

## Background

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M01 | What is the target data type? | Distinguish a binary classical eigenvalue from a protected quantum payload. | — | [model](../science/model.md) |
| M02 | What changes with a sign reversal? | Translate π pulses into the entries of a displacement vector. | M01 | [model](../science/model.md) |
| M03 | Which photon number is E? | Separate a single-spin strength from the collective emitted intensity. | M02 | [model](../science/model.md) |
| M04 | What does efficiency attenuate? | Split amplitude by square roots of power fractions. | M03 | [model](../science/model.md) |
| M05 | How do coherent states overlap? | Relate squared separation to the amplitude of a matrix element. | M04 | [Bridge](README.md) |
| M06 | What sets the best binary error? | Use the trace distance of two pure states. | M05 | [Bridge](README.md) |
| M07 | Can spectators assist a fixed-string test? | Use identical spectator inputs to obtain an energy lower bound. | M01, M06 | [model](../science/model.md) |
| M08 | Why include a reference? | Test every unknown superposition through the joint projector. | M01, M05 | [Bridge](README.md) |
| M09 | Which information can be erased? | Separate observed phase reports from inaccessible lost light. | M04, M08 | [echo](../science/echo.md) |
| M10 | What is optimized? | Combine worst-case binary accuracy and unconditional joint fidelity. | M07, M08, M09 | [model](../science/model.md) |

## Investigation

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M11 | What does a balanced column remove? | Make the target displacement independent of spectators. | M02 | [echo](../science/echo.md) |
| M12 | How can one build many columns? | Generate an orthogonal sign family recursively. | M11 | [echo](../science/echo.md) |
| M13 | Why repeat a column? | Group more spectators than there are available axes. | M12 | [echo](../science/echo.md) |
| M14 | How is the target read? | Rotate modes and apply a symmetric binary test. | M11, M13 | [echo](../science/echo.md) |
| M15 | What is special about momentum? | Real translations modify its phase but leave the outcome density unchanged. | M09, M14 | [echo](../science/echo.md) |
| M16 | How is the phase removed? | Factor the displacement phase into single-spin rotations. | M15 | [echo](../science/echo.md) |
| M17 | What channel remains? | Derive the lost-mode kernel from the amplitude overlap. | M05, M16 | [echo](../science/echo.md) |
| M18 | What determines entangled-input fidelity? | Contract the reference vectors into spin probabilities. | M08, M17 | [echo](../science/echo.md) |
| M19 | Why use a variance bound? | Convert mean squared distance into a Jensen guarantee. | M18 | [echo](../science/echo.md) |
| M20 | What group sizes help? | Minimize the sum of group squares by balancing occupancies. | M13, M19 | [echo](../science/echo.md) |
| M21 | How does a small schedule behave? | Compare maximal and average separations on enumerated strings. | M20 | [Check](../verification/README.md) |
| M22 | Can a joint decoder do better? | Tag each test string by an orthogonal reference and bound all cross terms. | M08, M17 | [bound](../science/bound.md) |
| M23 | What if the largest displacement is excessive? | Pack separated projections along a sequence of single-spin flips. | M22 | [bound](../science/bound.md) |
| M24 | Why try independent signs? | Relate squared distance to the trace of a Gram matrix. | M22 | [bound](../science/bound.md) |
| M25 | What controls fluctuations? | Use the diameter to bound the operator norm and second moment. | M24 | [bound](../science/bound.md) |
| M26 | What if modes are scarce? | Probe the sign strings of physical pulse rows. | M22 | [bound](../science/bound.md) |
| M27 | Can all large weights be avoided? | Use the diameter bound to retain many moderately weighted rows. | M26 | [bound](../science/bound.md) |
| M28 | How can two coordinates suffice? | Near-zero row correlation forces two large displacement differences. | M27 | [bound](../science/bound.md) |
| M29 | Which limit controls the answer? | Handle vanishing, finite and divergent optical costs separately. | M23, M25, M28 | [bound](../science/bound.md) |
| M30 | What does adding pulses buy? | Locate the change from a quadratic over pulse-count law to a linear law. | M20, M29 | [model](../science/model.md) |
