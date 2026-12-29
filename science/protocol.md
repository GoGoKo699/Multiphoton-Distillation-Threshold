# Recovering a photon from either bunched arm

The [converse](converse.md) leaves open whether one can reach high joint quality without waiting for a rare coincidence. We give a protocol whose total input budget includes every failed attempt.

## A pair operation with a finite number of taps

1. Interfere two single photons at a balanced beam splitter.
2. Tap the two output arms equally using vacuum beam splitters and number-resolving counters. Use successive intensity reflectivities $`1/K,1/(K-1),\ldots,1`$ until the first round reporting any photons.
3. Require exactly one count at that round. Count the entire residual arm opposite the click and require vacuum there. Stop tapping the clicked arm and route its remaining photon to storage. On any failure discard both inputs and start the pair again.

The two inputs have known total number. If they split at the first beam splitter, the other arm will report a photon either in the same round or at the final check. A successful event therefore selects bunching without learning the internal mode. It accepts bunching in either arm.

For a bunched pair, imagine completing the taps even after a detection. Each of the $`K`$ outputs then gets intensity $`1/K`$ from the occupied arm. With both photons initially in that arm the occupation probabilities are multinomial, independent of internal state. The photons reach the same tap with probability $`1/K`$. The actual protocol succeeds whenever their tap indices would have differed. After the first single count the remaining photon has the one-particle reduced internal state, since the optical splitting acts identically on all internal modes and the counter traces the detected mode. The use of later hypothetical taps here only computes the first-count distribution.

## Error and cost of one level

Two independent children of level $`\ell`$ each carry a tag with probability $`e_\ell`$. Their possible tags are disjoint. A balanced beam splitter bunches a good pair with probability one and an orthogonal pair with probability one half. This follows by adding the direct and exchanged amplitudes for good photons and adding their probabilities for orthogonal photons. For inputs with zero, one or two tags, the tagged fractions after successful subtraction are respectively zero, one half and one.

| Tags in the pair | Input probability | Bunching probability | Probability of a tag in the retained photon given bunching and successful subtraction |
|---|---|---|---|
| 0 | $`(1-e_\ell)^2`$ | 1 | 0 |
| 1 | $`2e_\ell(1-e_\ell)`$ | 1/2 | 1/2 |
| 2 | $`e_\ell^2`$ | 1/2 | 1 |

With $`K_\ell=(\ell+2)^2`$ the level success and conditional error are

```math
h_\ell=(1-1/K_\ell)\frac{1+(1-e_\ell)^2}{2},
\qquad
e_{\ell+1}=\frac{e_\ell}{1+(1-e_\ell)^2}.
```

The second formula divides the joint bunching-and-tag weight $`e_\ell/2`$ by the bunching probability. The finite tapping efficiency cancels in the ratio, but remains in the cost.

## Building a tree

Start with $`e_0=p`$ and expected raw cost $`C_0=1`$. To supply a level $`\ell+1`$ photon, independently supply two level $`\ell`$ photons, run the pair operation and repeat from fresh children after failure. Use disjoint inputs, ignoring the detailed subrecords in subsequent routing decisions except for availability and location. The output is still diagonal in the good mode and the private tags. Fresh raw identifiers have the same distribution up to a relabeling of orthogonal modes, even if the number consumed so far is random. Thus each fresh attempt has the same error statistics. First-step conditioning gives

```math
C_{\ell+1}=2 C_\ell+(1-h_\ell) C_{\ell+1},
\qquad C_L=\frac{2^L}{\prod_{\ell=0}^{L-1} h_\ell}.
```

The expected cost of an attempt may be correlated with its success. Only the fresh restart after failure uses independence.

The errors decrease at least geometrically since the ratio is at most $`1/[1+(1-p)^2]\lt1`$. Hence their sum is finite. Define $`b_\ell=[1+(1-e_\ell)^2]/2`$. The shortfall $`1-b_\ell\le e_\ell`$ is summable and every $`b_\ell\ge1/2`$. It follows that $`b_*=\prod_{\ell\ge0}b_\ell\gt0`$. The tap efficiencies telescope to $`\prod_{\ell=0}^{L-1}(1-1/K_\ell)=(L+2)/(2L+2)`$. In particular

```math
e_L\le \frac{p}{2^L b_*},
\qquad C_L\le \frac{2^{L+1}}{b_*}.
```

Using a fixed, imperfect subtraction efficiency at every level would instead incur an exponential penalty in depth.

## Enforcing a hard input cap

Choose $`L=\lfloor(\log_2 n)/2\rfloor`$. Try to prepare $`m`$ such photons in separate ports, aborting if another raw input would exceed $`n`$. Couple this experiment to an uncapped run with identical settings until abort. Markov's inequality and a union bound in the uncapped run give

```math
1-h\le m C_L/n,\qquad
h(1-G)\le m e_L .
```

Both bounds are $`O_p(m/\sqrt n)`$, with constants depending only on the fixed noise probability. No assumption of independence between quality and completion time enters either estimate. Thus $`n/m^2\to\infty`$ suffices for $`h,G,F\to1`$.

The implementation can build each tree depth first with a stack of at most $`L`$ stored siblings in addition to completed photons and active work modes. In a run using at most $`n`$ inputs there are at most $`n/2^{\ell+1}`$ pair attempts at level $`\ell`$, since their raw subtrees are disjoint within that level. Summing the resulting bounds with $`K_\ell=(\ell+2)^2`$ gives $`O(n)`$ tap rounds. The model assumes ideal switching, storage, counting and synchronization throughout. These requirements can dominate in lossy hardware.

[Theorem and scope](README.md) · [Critical conditional limit](critical.md) · [Sources of the optical primitives](../references/README.md)
