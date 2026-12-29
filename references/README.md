# What changes when several photons must survive?

[Structured sources](sources.json) · [Definitions and claims](../science/README.md)

## Optical distillation

[Marshall](https://arxiv.org/abs/2203.15197) develops small heralded circuits for improving indistinguishability. [Saied and colleagues](https://arxiv.org/html/2404.14217v4) give the independent private error model in Eq. (II.11), and analyze Fourier protocols that retain one output. Theorems III.2, III.4, III.5 and III.9 relate the first-order error reduction to success probability and photon cost. [Somhorst and colleagues](https://arxiv.org/html/2601.05947v1) bound the optimal first-order coefficient for one survivor by the inverse number of inputs in Appendix B.

[Photon Distillation Yield Limits](https://github.com/GoGoKo699/Photon-Distillation-Yield-Limits/tree/fe017c578b3f9451195a5acf9d18090539e9a2ae) proves a quarter ceiling on ideal yield as the first-order coefficient vanishes for fixed networks with one preselected survivor. Its finite-error calculation treats a specific Fourier rule. Here the source error stays fixed, the number of requested ports grows and the retained arms can depend on detections. The quarter ceiling has different hypotheses. A bound applied to each output in isolation would neither charge shared inputs correctly nor rule out concentrating all defects in the same runs.

## Operations and score

The adaptive taps use the photon-subtraction idea in [Bartolucci and colleagues, Section V](https://arxiv.org/pdf/2106.13825), developed for entangled-state production. The pair tree follows the recursive symmetric projection of [Childs and colleagues](https://arxiv.org/abs/2309.16387v4). [Grier and colleagues, Section 2](https://arxiv.org/html/2503.22644v1) give the quantum-register operation, including the unequal-input formula. The [optical implementation](../science/protocol.md) handles children whose possible bad modes are disjoint and obtains the required near-unit level efficiency from a finite tap schedule. It accounts for discards and truncates the entire tree construction at a fixed input budget.

[Photon Indistinguishability Certification](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/d0095607af4265fb59e0c7d7795cf6cf082370be/science/model.md) defines the symmetric weight when port occupancy is guaranteed. Here we also score the occupancy produced by the herald. The separation of a private mode from the other photons is related to the [one-tag analysis of remote Bell fidelity](https://github.com/GoGoKo699/Photonic-Swapping-Fidelity/blob/00301839711a66e2706bb481cc0851f1a6752331/science/ancillary-photons.md), where matched auxiliary photons are available.

## Joint conclusion

The [single-tag identity](../science/converse.md) counts all possible surviving origins in a common herald. The [higher-order identity](../science/critical.md) and its spectral cutoff convert that accounting to an exponential ceiling even for arbitrarily rare heralds. Together with efficient pair recovery they separate a conditional optimum at quadratic input size from a reliable supply above that size. These comparisons concern the stated models and versions. They do not establish a priority claim over every optical purification protocol.

The [Tichy tutorial and bridge](../learning/README.md) introduce the underlying interference rules.

## From destructive testing to delivery

[Photon Indistinguishability Certification](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/holdout.md) proves the joint risk on the untouched photons using the full six-port count rule. The [block flag guarantee](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/random-blocks.md) separately controls the tested marginal. The [raw-input proof](../science/sampling.md) uses both. The additional ingredient for small test samples is a marked-survivor inequality at each tag count under exact occupation. It charges the cost of preparing a large candidate before the test locations become known. Neither the general candidate nor its reference is required to follow the honest source law.
