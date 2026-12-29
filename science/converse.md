# The cost of a surviving tag

The [joint score](README.md) tests a whole set of ports. Bounding the error of each marginal separately would allow all errors to occur together. Instead we compare amplitudes that contribute to the same herald.

## Freeze a complete record

Fix the classical randomness and the path through a measurement tree. Each detector removes its modes. Along this path later networks act on other modes, so projecting the earlier counts at the end gives exactly the same unnormalized output. All settings are now fixed. The composed passive transformation maps the occupied inputs into the retained ports and the detector modes, with earlier detector ports left untouched. Each use of a fresh input is a separate column. Unused inputs can be routed directly to counters. Count any discarded modes as well and sum over those counts afterwards. This argument concerns the probability and state on one path, and requires no implementation that anticipates future counts.

If the total retained number differs from $`m`$, both scores are zero. Otherwise refine the environment trace mathematically by specifying which tags $`D`$ were detected and the detector port of each. This fixes all remaining detector counts as counts of $`g`$. The alternatives are orthogonal in the discarded field. The input mixture is diagonal in tag assignments. We may therefore add the resulting weights without interference. No receiver has access to this refinement.

## Sector weights

For each input $`i\notin D`$, write its good-mode creation operator after transformation as

```math
a^\dagger(t_i)+c^\dagger(w_i).
```

Here $`a^\dagger`$ acts on the retained spatial modes and $`c^\dagger`$ on the detector modes. We use $`a^\dagger(t)=\sum_j t_j a_j^\dagger`$ and $`a(t)`$ for its adjoint. An input tagged $`b_i`$ uses the same columns in a separate internal species. Write $`v_i=t_i/\|t_i\|`$ for nonzero retained columns. Zero columns stay in the optical calculation but cannot contribute surviving tags.

For $`S`$ a subset of the nonzero columns outside $`D`$, remove those inputs and let

```math
B_S=\left(\prod_{i\in S}\|t_i\|\right)
\langle d|\prod_{j\notin D\cup S}
\left[a^\dagger(t_j)+c^\dagger(w_j)\right]|0\rangle .
```

The bra denotes the **normalized** Fock state of the fixed good detector counts, with the retained modes left open. This vector contains $`m-|S|`$ good photons and includes all their collision amplitudes. The definitions above use no inverse powers of small transition amplitudes.

On the refined record with surviving tags precisely $`S`$, the state vector is proportional to $`B_S\otimes\bigotimes_{i\in S}v_i`$. Each tag occurs once, so its spatial state factors from the others. The factor for detected tags is identical for every $`S`$. Relative to taking every input outside $`D`$ to be good, the source weight is multiplied by $`r^{|S|}`$ with $`r=p/(1-p)`$. In particular there is no multiplicity factor for a tag coincident at a detector with a good photon. They occupy different full modes.

Drop common factors and write $`\chi=|1,\ldots,1\rangle`$ in the retained good field. With $`B=B_\varnothing`$, the probability normalization and the good score on this record are

```math
H=\sum_S r^{|S|}\|B_S\|^2,\qquad
G=\frac{|\langle\chi|B\rangle|^2}{H}.
```

Only positive-weight records need be considered.

## How much symmetric weight can a tag carry?

For a fixed nonempty $`S`$, the target is one-dimensional. It is the normalized uniform superposition of injections of the distinct tags into different ports, with every other port filled by a good photon. Isolate a single tag. The target is an equal sum of $`m`$ terms indexed by its location. The other photons occupy all ports except that location, so their corresponding vectors are orthogonal. The squared Schmidt coefficients across this cut are all $`1/m`$.

The actual sector state factors across the same cut **before** testing occupancy. Its overlap squared with that target is at most $`1/m`$, by Cauchy–Schwarz in the Schmidt expansion. Consequently

```math
G\le F\le G+\frac{1-G}{m}.
```

For two untouched raw inputs at $`p=0.1`$ one gets $`G=0.81`$ and $`F=0.905`$. Counting every tag as a complete failure would overstate the obstruction for $`F`$.

## Mark one survivor

In the expansion producing $`B`$, each term has exactly $`m`$ factors from retained columns. Selecting one of them and summing over its possible origins gives the vector identity

```math
mB=\sum_i a^\dagger(v_i)B_{\{i\}} .
```

The sum runs over eligible inputs. Since the one-body density matrix of $`\chi`$ is the identity, $`\|a(v_i)\chi\|^2=1`$. Taking the inner product with $`\chi`$ and applying Cauchy–Schwarz to at most $`n`$ summands gives

```math
m^2|\langle\chi|B\rangle|^2
\le n\sum_i\|B_{\{i\}}\|^2 .
```

Keeping the zero- and one-tag terms of $`H`$ now yields the finite bounds

```math
G\le \frac{1}{1+r m^2/n},
\qquad F\le\frac1m+\frac{1-1/m}{1+r m^2/n}.
```

They survive averaging over detector refinements, paths and any acceptance rule. In particular a bounded subsequence of $`n/m^2`$ precludes fidelity tending to one. [The adaptive protocol](protocol.md) proves the matching condition. The [sharp crossover](critical.md) uses all surviving-tag sectors.
