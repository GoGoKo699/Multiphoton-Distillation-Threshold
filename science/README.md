# How many photons can a source supply together?

A successful run leaves a photon in each of several requested ports. A later interferometer should be able to use the whole set. Good agreement in an interference test on any particular pair can coexist with a large probability of at least one error somewhere in the set.

## Source, operations and resource

Supply at most $`n`$ raw single photons, one per spatial input. Photon $`i`$ has internal state

```math
\rho_i=(1-p)|g\rangle\langle g|+p|b_i\rangle\langle b_i|,
\qquad 0\lt p\lt 1.
```

The source state is a product. The good wave packet $`g`$ and all private tags $`b_i`$ are mutually orthogonal. This is the [orthogonal bad bits model](../references/README.md). The noise probability stays fixed as the number of requested outputs grows. No tag ever occurs twice.

Use passive spatial networks identical on all internal modes, vacuum inputs, ideal destructive photon number measurements blind to internal modes, classical randomness, feedforward and lossless storage. In particular both the network and the ports to keep can depend on earlier counts. At fixed budget all procedures can use arbitrarily many finite stages. The bounds also survive mixtures and limits with well-defined positive herald probability. Every raw photon counts, including those used in failed subroutines. There are no other nonvacuum inputs. A herald announces success and designates $`m`$ undetected ports.

## Joint score

Let $`h`$ be the probability of a herald. Relabel the designated ports in order on each successful record. Conditional on a herald, let $`F`$ be the weight of the following subspace.

1. Each port holds exactly one photon. A vacancy or a collision earns zero.
2. On that occupation sector the internal state is in the totally symmetric subspace of the $`m`$ port slots. Its projector is $`\Pi_{\rm sym}=(1/m!)\sum_{\pi\in S_m}U_\pi`$, with $`U_\pi`$ permuting slots.

This is a squared fidelity to a subspace, evaluated on the actual output state. It requires no destructive check by the provider. Symmetric internal states give ideal interference because all relative permutations of the paths have internal overlap one. A more restrictive score $`G`$ counts exactly one photon per port with every photon in $`g`$. Always $`G\le F`$. Both scores are conditional on the same herald.

Counting occupancy in the score matters. If a separate experiment first bunches all photons into one spatial mode, spreads them over many modes and retains only **destructive coincidences**, the internal state selected by those coincidences is symmetric. Each assignment to the occupied ports carries the same spatial amplitude. Such a coincidence record cannot supply the detected photons for further use.

## Theorem

Take $`m\to\infty`$ with $`n\ge m`$. Write $`r=p/(1-p)`$. Let $`F^*`$ be the supremum of $`F`$ over all protocols with $`h\gt0`$, allowing arbitrarily rare heralds. Define $`G^*`$ likewise.

| Limit of $`n/m^2`$ | Limit of both optimal conditional scores | Meaning |
|---|---|---|
| Zero | Zero | Even a rare herald loses joint quality. |
| $`\tau\in(0,\infty)`$ | $`\exp(-r/\tau)`$ | The conditional optimum can be realized in the limit by rare bunching. |
| Infinity | One | A single sequence of protocols also has $`h\to1`$. |

Consequently, $`h\to1`$ and $`F\to1`$ are achievable together **if and only if** $`n/m^2\to\infty`$. The same statement holds with $`G`$. The theorem places no success-rate guarantee on the optimal critical curve.

## If a random subset is tested

The [hidden verification sample](sampling.md) asks for exact occupation on a herald. The number offered now includes the tested photons. The proof gives the cost of an honest pass and of a pass with a symmetric remainder, including the regime where those costs separate.

## Proof route and interpretation

- [A surviving tag](converse.md) gives a finite bound valid for every adaptive record. Marking one of the photons that could have survived counts the resource shared across ports.
- [Purifying pairs](protocol.md) gives a finite adaptive procedure. Accepting either bunched arm and recovering one photon efficiently at each level keeps the total retry cost under control.
- [The critical regime](critical.md) counts all fixed numbers of surviving tags. Removing a small number of directions in the proof controls networks that funnel many inputs into one spatial direction. Bunching in separate groups attains the resulting exponential.

For example, at $`p=1/5`$ and $`n=m^2`$ the best conditional score tends to $`e^{-1/4}\simeq0.779`$. Arbitrarily selective acceptance cannot push it to one. The unbounded supply of orthogonal tags is a model assumption. A common bad mode, correlated source noise, extra matched photons, nondestructive number measurements, and losses in the adaptive switches change the experiment.

[Research context](../references/README.md) · [Independent finite checks](../verification/README.md) · [Learning route](../learning/README.md)
