# From one beam splitter to joint delivery

The first ten milestones build the optical language and the operational question. The next twenty connect three arguments that need different tools, from a single marked input through a practical choice of herald to a bound on every fixed number of tags. Each entry names its prerequisites, the inference to understand and its scientific source. Section numbers for Tichy refer to the [selected tutorial](README.md).

## Background and preliminaries

- **M01. What can a beam splitter touch?** Start with Tichy Section 2.2.1. Separate the port label from the wave packet that follows it unchanged. This identifies the access restriction in the [model](../science/README.md).
- **M02. Why can photons bunch?** From M01 and Tichy Section 2.1, add the two amplitudes for a split outcome. Their cancellation for a matched pair explains the first step of [pair recovery](../science/protocol.md).
- **M03. What happens to an orthogonal packet?** From M02 and Tichy Section 2.2.1, distinguish adding probabilities for disjoint final modes from adding interfering amplitudes. Obtain the one-half bunching rule used by the [pair table](../science/protocol.md).
- **M04. Why give every fault a different label?** From M03, trace the overlap of two faulty inputs. Even two faults are distinguishable from one another. This fixes the [source law](../science/README.md) and the role of independent draws.
- **M05. How do many inputs propagate?** From M01 and Tichy Sections 3.1–3.2, translate a single-particle transformation into a product of transformed creation operators. Recognize one spatial column per input in the [record calculation](../science/converse.md).
- **M06. Where do bunching factorials enter?** From M05 and Tichy Section 3.2.2, normalize repeated occupation in one mode. Compare the factorial for identical photons to the unit factor for each tag in [group bunching](../science/critical.md).
- **M07. What remains after an unresolved count?** From M03–M06, separate orthogonal hidden counts when tracing the detectors and retain coherence among indistinguishable paths. This prepares the [sector weights](../science/converse.md).
- **M08. What makes the entire set useful?** From M04 and M07, connect exchange overlap to the symmetric projector on internal slots. Distinguish the good-mode weight from the [joint symmetry score](../science/README.md).
- **M09. When does a photon count as supplied?** From M07–M08, separate a successful record leaving photons available from one obtained by destroying the requested outputs. Explain why [occupancy enters the score](../science/README.md).
- **M10. Which costs and limits matter?** From M04–M09, state the task using a hard input cap, positive herald probability and conditional quality. Explain why optimizing one output at vanishing input error leaves the [fixed-noise problem](../references/README.md) open.

## Narrative and innovation

- **M11. How can a feedback circuit be analyzed with fixed columns?** From M05, M07 and M10, freeze a full trajectory and postpone the removed modes' projections. Explain why this preserves the weight of [that particular path](../science/converse.md).
- **M12. Which hidden alternatives can share a denominator?** From M04 and M11, fix the detected tags and their destinations. Relate the remaining count requirements to one common [good detector bra](../science/converse.md).
- **M13. How does removing a column encode a surviving tag?** From M05 and M12, factor its retained vector into a norm and a direction. Account for the odds of a private tag in the [normalization](../science/converse.md).
- **M14. Can a surviving tag count as symmetric?** From M08 and M13, cut the symmetric target across the private tag and all remaining photons. Use the missing port to identify its [equal Schmidt weights](../science/converse.md).
- **M15. How many ways can a survivor be marked?** From M11–M13, count the retained factors of each term with the same detector record. Restore one deleted input to derive the [one-tag identity](../science/converse.md).
- **M16. Why does the number of outputs enter twice?** From M08 and M15, use the unit one-body occupation in every direction. Squaring the coherent count before applying Cauchy–Schwarz gives the [quadratic cost](../science/converse.md).
- **M17. Can selective acceptance evade that cost?** From M14–M16, average the uniform inequality with posterior record weights. A bounded input-to-square ratio leaves a [joint deficit](../science/README.md) even at tiny success probability.
- **M18. How can either bunched arm supply a photon?** From M02–M03 and M09, follow a first single tap and an empty opposite arm. Check the rejection of split inputs in the [adaptive circuit](../science/protocol.md).
- **M19. What does finite resolution cost?** From M06 and M18, complete the taps hypothetically to a uniform spread. Count tied slices and explain how [subtraction efficiency](../science/protocol.md) can approach one.
- **M20. Which errors survive the pair operation?** From M04 and M19, weight the cases of zero, one and two faults by their bunching probabilities. Normalize the [retained fraction](../science/protocol.md) by the full herald.
- **M21. How should failed subtrees be charged?** From M10 and M20, condition the expected consumption on the first attempt. Distinguish independence of a fresh restart from the dependence of cost on [past success](../science/protocol.md).
- **M22. Why does each extra level eventually cost only a factor of two?** From M19–M21, prove summability of error and tap losses. Use it to control the [product of success factors](../science/protocol.md).
- **M23. How does expected cost imply reliable delivery?** From M17 and M22, couple to the unrestricted tree until the cap binds. Bound abort and tag events separately and recover the [if-and-only-if condition](../science/README.md).
- **M24. Why count more than one tag?** From M13 and M17, identify the positive sectors omitted by the finite bound. Their combined weight can change the [critical limit](../science/critical.md).
- **M25. Why remove spatial directions in a proof?** From M05 and M24, bound the number of large eigenvalues of the normalized column sum. Relate the cutoff to the [one-body density of the target](../science/critical.md).
- **M26. How does a generating variable mark subsets?** From M15 and M25, expand a one-particle deformation in powers of its strength. Identify the binomial of the [projected number operator](../science/critical.md).
- **M27. Why are distinct holes useful?** From M06 and M26, relate each set of missing ports to one normalized symmetric tensor. Track the factorial when passing to the [ordered sum](../science/critical.md).
- **M28. Which permutations survive asymptotically?** From M25–M27, bound each nontrivial cycle by the restricted spectral norm. Sum finitely many tag orders before taking the order to infinity in the [exponential ceiling](../science/critical.md).
- **M29. Can the ceiling be attained?** From M06, M20 and M28, condition on complete bunching in each group, derive the truncated Poisson weights and keep one photon per group. Quantify the [price of this herald](../science/critical.md).
- **M30. What can a growing apparatus promise?** From M10, M23 and M29, distinguish impossible, conditionally optimal and reliably achievable regimes. Identify which hypotheses of the [theorem](../science/README.md) would change with common error modes, lossy storage or destructive postselection. With M15 and M23, [cost a hidden verification sample](../science/sampling.md). Mark an extra tag, average over the tested positions and explain when passing alone costs less than delivering a symmetric set.
