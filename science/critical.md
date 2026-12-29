# Optimal conditional fidelity at quadratic input size

Suppose $`n/m^2\to\tau\in(0,\infty)`$. The [single-tag bound](converse.md) already excludes perfect performance, but it includes only the first two terms of a series. We derive the remaining terms without assuming that outputs are independent.

## Many possible origins for one spatial direction

Use the refined record, vectors $`B_S`$, normalization $`H`$, odds $`r`$ and normalized columns $`v_i`$ of the [converse](converse.md). The positive matrix $`R=\sum_i |v_i\rangle\langle v_i|`$ on the retained one-particle space has trace at most $`n`$. Many columns may point nearly the same way, even if the full network is unitary.

Let $`P`$ project onto the eigenspaces of $`R`$ with eigenvalues at most $`n/\sqrt m`$. Put $`T=PRP`$. Then

```math
\mathrm{rank}(I-P)\le\sqrt m,\qquad
\|T\|\le n/\sqrt m,\qquad
\mathrm{Tr}(T)\le n.
```

This projection is used only in the proof. Its purpose is to control repeated use of one direction in a moment bound while retaining almost every photon of the ideal state.

## Mark several survivors

Fix a positive integer $`s\le m`$. Let $`N_P`$ be the total number operator in the range of $`P`$, and use ordinary binomial coefficients on its spectrum. Replacing each retained column $`t_i`$ by $`(I+zP)t_i`$ multiplies the component with $`j`$ photons in the range by $`(1+z)^j`$. Equating coefficients of $`z^s`$ with the direct product expansion gives

```math
\binom{N_P}{s} B
=\sum_{|S|=s}\left(\prod_{i\in S} a^\dagger(Pv_i)\right)B_S .
```

The unordered subsets appear exactly once. Put $`Q_s=\binom{N_P}{s}/\binom{m}{s}`$. At eigenvalue $`j`$, its complement is the chance that a uniform sample of $`s`$ out of $`m`$ locations hits at least one of the $`m-j`$ excluded locations. The union bound gives $`1-Q_s\le s(m-N_P)/m`$. The identity one-body density of $`\chi`$ therefore implies

```math
\|(I-Q_s)\chi\|^2\le
\frac{s}{m}\mathrm{Tr}(I-P)\le s/\sqrt m.
```

Contract the marked identity against $`\chi`$. Define $`D_s=\sum_{|S|=s}\|(\prod_{i\in S}a(Pv_i))\chi\|^2`$. Cauchy–Schwarz and $`\|B\|\le\sqrt H`$ give

```math
\binom{m}{s}^{2} H
\left(\sqrt G-\sqrt s\,m^{-1/4}\right)_+^2
\le D_s \sum_{|S|=s}\|B_S\|^2 ,
```

where the subscript takes the positive part.

## A moment bound with the correct factorial

For vectors $`x_1,\ldots,x_s`$, the squared norm of $`a(x_1)\cdots a(x_s)\chi`$ equals

```math
s!\left\|\Pi_{\rm distinct}
(x_1\otimes\cdots\otimes x_s)\right\|^2 .
```

Here $`\Pi_{\rm distinct}`$ projects onto the span of normalized symmetric tensors of **distinct port basis vectors**. Indeed, every nonzero term removes photons from distinct ports. For each set of holes, all orders add coherently, giving the permanent of the restricted coefficients up to conjugation. The corresponding normalized symmetric tensor has the same overlap divided by $`\sqrt{s!}`$. Different hole sets are orthogonal.

Replace the subset sum by the sum over ordered tuples divided by $`s!`$ and then admit repeated indices. All terms are nonnegative. Using $`x_i=Pv_i`$ and enlarging the projection to the whole symmetric space gives

```math
D_s\le\mathrm{Tr}(\Pi_{\rm sym}^{(s)}T^{\otimes s})
=\frac{1}{s!}\sum_{\pi\in S_s}
\prod_{C\text{ cycle of }\pi}\mathrm{Tr}(T^{|C|}).
```

For the last equality, diagonalize $`T`$. A permutation contributes to a diagonal entry only if its basis indices are constant around each cycle. For a length $`j`$ cycle the trace is at most $`n(n/\sqrt m)^{j-1}`$. The identity permutation contributes at most $`n^s`$. Every other permutation loses at least a factor $`1/\sqrt m`$. Hence

```math
D_s\le \frac{n^s}{s!}\left(1+\frac{s!-1}{\sqrt m}\right).
```

Without the spectral cutoff a rank-one matrix could make every permutation contribute as much as the identity.

## Sum first, then increase the order

For any fixed $`J\le m`$, use the preceding bounds for $`1\le s\le J`$ and the zero-tag contribution for $`s=0`$. Since all these sectors occur in $`H`$,

```math
1\ge G+
\sum_{s=1}^J
\frac{r^s s!\binom{m}{s}^{2}}{n^s(1+(s!-1)/\sqrt m)}
\left(\sqrt G-\sqrt s\,m^{-1/4}\right)_+^2 .
```

The right side uses only $`G,m,n,r`$ and is increasing in $`G`$. This gives a uniform upper bound on every refined record, hence on the supremum of their averages. Along a subsequence realizing the upper limit, take $`m\to\infty`$ with $`J`$ fixed. The resulting inequality is

```math
1\ge\left(\limsup G^*\right)\sum_{s=0}^J\frac{(r/\tau)^s}{s!}.
```

Now take $`J\to\infty`$. The bound $`F\le G+1/m`$ transfers the conclusion to $`F^*`$. No uniform estimate in growing moment order is used.

## Attainment by rare bunching

Divide the inputs as evenly as possible into $`m`$ disjoint groups. In each group of size $`k`$, use a multiport with a uniform first row and require vacuum in every other output. Given $`j`$ tags, the probability of this event is $`(k-j)!/k^k`$. Each input supplies the same modulus $`1/\sqrt k`$, and creating $`k-j`$ good photons in one mode gives the factorial in the squared norm.

Multiplying by the binomial prior leaves a distribution proportional to $`r^j/j!`$ for $`0\le j\le k`$. Split the occupied port with single-photon retention probability $`1/k`$, and detect exactly $`k-1`$ photons in the other arm. This leaves one undetected photon. The split succeeds with probability $`(1-1/k)^{k-1}`$ for $`k\ge2`$, independent of the labels. A retained photon is tagged with probability $`j/k`$ conditional on $`j`$. Thus its error is

```math
e_k=\frac{r}{k}\frac{\sum_{j=0}^{k-1}r^j/j!}{\sum_{j=0}^{k}r^j/j!}
=\frac{r}{k}(1+o(1)).
```

The groups are independent after acceptance. Their sizes equal $`n/m+O(1)`$, so $`\sum e_k\to r/\tau`$ and $`\sum e_k^2\to0`$, summing over groups. The product of their good probabilities tends to $`\exp(-r/\tau)`$. This proves matching limits for both scores.

The first herald alone has probability at most $`k!/k^k`$ per group. The construction can be exponentially expensive to repeat. It establishes the conditional ceiling. [High-probability delivery](protocol.md) uses a different network above the threshold.

[Theorem and scope](README.md) · [Finite checks](../verification/README.md)
