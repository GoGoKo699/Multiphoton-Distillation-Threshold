# The raw cost of a hidden verification sample

A source must finish preparing the candidate before it learns which photons will be used. This makes even the photons sent to detectors part of the preparation budget.

## Experiment and result

Use the [independent private tags and adaptive optics](README.md) at fixed $`0\lt p\lt1`$. Charge at most $`n`$ raw photons, including every retry. On a herald, require **exactly one photon in each of $`M`$ designated ports**. There is no destructive occupation postselection. Preparation, routing and storage remain ideal.

Choose a fresh uniform permutation in private. Keep $`m\ge2`$ ports untouched and test $`t=M-m`$ in randomly ordered blocks of six, with $`t`$ a positive multiple of six. The test alone has independent 90% transmission, number resolution and no dark counts. Pass when no block shows a [forbidden record](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/random-blocks.md#what-to-flag), including the four- and five-count exclusions.

For **every** candidate state with this occupation, arbitrary correlations allowed, require

```math
\Pr(\mathrm{pass\ and\ nonsymmetric\ remainder})\le\delta,\qquad 0\lt\delta\lt1 .
```

The bad event is evaluated by the complement of the kept symmetrizer on the unnormalized accepted state. No physical test on kept ports or division by a possibly small pass probability is involved. This requirement applies to each offered batch. Only the honest source has the private-tag model.

The cost depends on what counts as honest delivery. Each row requires the stated event with unconditional probability at least 90%. The last column optimizes the batch size subject to soundness. Constants depend only on $`p`$.

| Honest event | Cost at fixed feasible split | Minimum raw cost |
| --- | --- | --- |
| Herald, pass and symmetric remainder | $`\Theta_p(M^2)`$ | $`\Theta_p((m/\delta)^2)`$ |
| Herald and pass | $`\Theta_p(Mt)`$ | $`\Theta_p((m/\delta)(1+m(1-\delta)/\delta))`$ |

For $`0\lt\delta\le1/2`$ both orders are **quadratic in $`m/\delta`$**. Allowing $`\delta`$ to approach one separates them. For example, keep $`m\ge6`$ and test six at $`\delta=(m-1)/(m+5)`$. Passing alone costs order $`m`$. Requiring a symmetric delivery still costs order $`m^2`$.

## How many photons must be offered?

The [sharp hidden-split theorem](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/holdout.md) gives worst joint risk $`(m-1)/(M-1)`$ for $`m\ge6`$ or $`t\ge12`$. This is always a lower bound. In the sum-zero space of one-tag positions, there are $`M-1`$ contrasts. The $`m-1`$ contrasts internal to the retained slots give a bad remainder and a perfectly symmetric test. Twirling makes their dimension ratio the risk on this sector. The upper bound requires the actual Fourier response and control of every other sector.

Consequently $`t\ge(m-1)(1-\delta)/\delta`$. Rounding up to a multiple of six and taking at least twelve always suffices. This changes only constants, even in the four small one-block exceptions. The smallest scales are therefore

```math
t\asymp 1+m(1-\delta)/\delta,\qquad M\asymp m/\delta .
```

For example, keeping six of twelve gives worst risk $`5/11`$ on (11,1). The (10,2) value is $`62447/144000`$.

## A quick converse for small error

Write $`F_t`$ for the average symmetric weight on the tested ports **before testing**, conditional on heralding. Given the chosen subset, the wiring within it is still uniform. The [random-block guarantee](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/random-blocks.md) gives

```math
0.1\ge\Pr(\mathrm{flag}\mid\mathrm{herald})\ge s(1-F_t),
\qquad s=0.5194125 .
```

The first inequality follows because even the unconditional herald-and-pass probability is at least 0.9. Thus $`F_t\ge1-0.1/s`$. This argument gives no corresponding estimate for all $`M`$ slots.

Designate the tested ports as outputs and discard the rest before testing. This is a legitimate distillation herald. Applying the [finite bound](converse.md) with $`r=p/(1-p)`$ yields

```math
n\ge r t^2\left[(1-1/t)s/0.1-1\right].
```

For $`\delta\le1/2`$, already $`t\ge m/(4\delta)`$. This proves necessity in the usual small-error regime without assuming independent output errors.

## When only a small part is tested

A stronger estimate explains the factor $`Mt`$. On each [refined herald record](converse.md#sector-weights) use the vectors $`B_S`$ and normalized columns $`v_i`$ there, with $`M`$ retained slots. Write

```math
W_j=r^j\sum_{|S|=j}\|B_S\|^2 .
```

Exact occupation holds in every positive sector by positivity. There the state factors into the good field and one spatial vector for each surviving tag. The total occupation at each port has zero variance. Its variance is a sum of nonnegative variances over these species. Each tag must therefore have a definite port, different tags have distinct ports, and the good field fills the remaining ports once each. No detector reads this refinement.

Mark one more good survivor in the expansion of $`B_S`$. As in the [single-tag argument](converse.md#mark-one-survivor),

```math
(M-j)B_S=\sum_{i\notin D\cup S}a^\dagger(v_i)B_{S\cup\{i\}},
```

where zero columns are omitted and $`D`$ is the set of detected tags. Contract with the normalized good occupation vector of this sector whenever $`B_S\ne0`$. Annihilation along a unit vector has norm at most one on that vector, since no mode is occupied twice. Cauchy–Schwarz costs at most $`n`$ terms. Sum over $`S`$ and count each successor $`j+1`$ times to get

```math
(M-j)^2 W_j\le(n/r)(j+1)W_{j+1}.
```

Dividing by total weight and mixing records preserves this inequality for the conditional law of the number $`J`$ of tags. The same argument covers limits at fixed budget. Normalize the tuple of all $`B_S`$ by the square root of the record weight $`\sum_j W_j`$. For fixed $`n,M,p`$ these finitely many vectors are bounded, each exactly zero column can be assigned a unit direction because its successors vanish before taking limits, and the marking identities are closed. Take the compact closure of the tuples and the convex hull of their output states, compact in finite dimension. Records with total number different from $`M`$ have zero limiting weight. Exact occupation in the limit forces each positive component into the same occupation sector, so the contraction still applies.

For a uniform sample of size $`t`$ define the probability of missing all $`j`$ tags by

```math
h_j=\binom{M-j}{t}\big/\binom Mt\le(1-j/M)^2 .
```

Here $`t\ge2`$. A sample with any tag has symmetric weight at most $`1/t`$ by the distinct labels. Thus $`F_t\le1/t+(1-1/t)\mathbb E h_J`$, forcing

```math
\mathbb E h_J\ge1-\frac{0.1}{s(1-1/t)}\gt0.76 .
```

For $`j\ge1`$, the chance of sampling exactly one of $`j`$ tags is $`jt h_{j-1}/(M-j+1)`$. Hence $`j h_{j-1}\le M/t`$. Multiply the recurrence by $`h_j`$ and sum. Jensen's inequality gives

```math
M^2(\mathbb E h_J)^2
\le M^2\mathbb E h_J^2
\le\mathbb E[(M-J)^2h_J]
\le\frac{nM}{rt}.
```

This proves $`n\ge rMt(\mathbb E h_J)^2`$. Even if very few positions will be tested, their identities are hidden during preparation.

## Symmetric delivery and a matching construction

If heralding, passing and a symmetric remainder occur together with probability at least 0.9, the average pre-test kept weight conditional on a herald is at least 0.9 too. Dropping the disjoint pass effect only increases that probability. Designating these $`m`$ positions as outputs in the finite bound forces $`n\ge r m^2(0.9-1/m)/0.1`$. Together with the tested bound this costs order at least $`M^2`$.

Use the [adaptive pair trees](protocol.md#building-a-tree) with the positive product $`b_*`$ defined there. Set $`k=M`$ for symmetric delivery or $`k=t`$ for passing alone. Choose the least nonnegative depth $`L`$ with $`2^L\ge20pk/b_*`$. Prepare $`M`$ separate photons and abort before exceeding

```math
n=\left\lceil20 M\,2^{L+1}/b_*\right\rceil .
```

Couple to the uncapped run. Its expected cost is at most $`M2^{L+1}/b_*`$, so the abort probability is at most 0.05. Each completed photon in that run has tag probability at most $`p/(2^L b_*)`$. A union bound over all $`M`$ positions or over the independently sampled $`t`$ gives at most 0.05 probability of a relevant tag. On the remaining event the test passes with certainty, and for $`k=M`$ every kept photon is good. The two error bounds require no independence between quality and cost. This achieves both rows of the table.

The result assumes a single offered candidate and hidden split. It does not cover probing the candidate for occupancy, retrying after a failed verification on the same guarantee, or placing the test loss inside the preparation network. At $`m=1`$ symmetry is automatic. The fixed interior error assumption excludes both a perfect source and a source with no good mode.

[Science guide](README.md) · [Exact finite examples](../verification/sampling.py) · [Related work](../references/README.md)
