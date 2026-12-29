# Why the first click can be useful

The educational anchor is Malte C. Tichy, [*Interference of Identical Particles from Entanglement to Boson-Sampling*](https://arxiv.org/pdf/1312.4266v2), arXiv:1312.4266v2, 8 May 2014. Sections 2.1–2.2 introduce exchange amplitudes and unresolved wave packets. Sections 3.1–3.2 give the many-mode transformation and occupation normalizations. Together they furnish the two calculations used below.

[Thirty milestones](MILESTONES.md) · [Scientific statements](../science/README.md)

## Translate the optical notation

Tichy's Eq. (13) carries a temporal label $`t_k`$ unchanged while mixing spatial ports $`j`$. Use $`g`$ or a private tag $`b_i`$ for that label here. In Eqs. (14)–(16) the second packet has parallel and orthogonal components. Our source instead makes an independent classical draw for each photon. A faulty photon is completely orthogonal to every other packet.

In Section 3.2 the input and output occupation lists specify transition probabilities. Our occupied inputs all have one photon. Each input gets a **column** of spatial amplitudes, with outputs indexing rows. A detector record fixes only part of the output list, so the remaining object is a vector. The same normalization that gives a factor $`\sqrt{j!}`$ for $`j`$ identical photons in one mode will enter the [group protocol](../science/critical.md).

## Work through one herald

Take two independent raw photons with error $`p=0.4`$. The table gives the probability that arrives in either bunched arm after a balanced beam splitter.

| Input class | Prior | Bunched weight | Bunched weight times tagged fraction |
|---|---|---|---|
| Both good | 0.36 | 0.36 | 0 |
| One tag | 0.48 | 0.24 | 0.12 |
| Two distinct tags | 0.16 | 0.08 | 0.08 |
| Total | 1 | 0.68 | 0.20 |

Choose four tap stages with successive reflectivities one quarter, one third, one half and one. Given bunching, the first occupied tap contains both photons one quarter of the time. Otherwise a single count and vacuum in the opposite arm herald a photon. The probability of supply is $`0.68\times 0.75=0.51`$. The joint probability of supplying a tag is $`0.20\times 0.75=0.15`$. Thus the output error is $`0.15/0.51=5/17`$. Each accepted photon costs $`2/0.51`$ raw photons on average when failures are retried.

The [tree construction](../science/protocol.md) makes success progressively cheaper relative to the number of leaves. Repeatedly using just four taps would charge the same loss at every level. Increasing the number of taps makes these losses summable.

## From a pair to many ports

Imagine leaving two good photons in two ports. Removing either photon from $`|1,1\rangle`$ leaves a different missing port. Removing a photon along a normalized superposition of the ports therefore gives a vector of norm one. This is the simplest case of the one-body identity in the [converse](../science/converse.md).

Now suppose the second photon has a private tag. In the one-per-port sector the symmetric target has equal amplitudes for the two possible locations of that tag. The input with a definite tag location has only one half of its squared norm in the symmetric subspace. For many ports the relevant fraction is at most the reciprocal of the port count, even when each tagged photon travels in a spatial superposition. The key step is to keep any collision amplitudes in the denominator.

These two facts let the proof charge a common set of raw photons against all requested ports simultaneously. The [critical regime](../science/critical.md) uses the same missing-port argument for several removals. The adaptive resource law and the resulting bounds are developed here. [Research sources](../references/README.md) distinguish the other ingredients.

## Which six will be checked?

Read Tichy Section 3.7.1 for the ideal Fourier suppression law. In the lossy experiment an unobserved photon might complete an apparently forbidden record. The [six-port decision](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/random-blocks.md#what-to-flag) accounts for those completions.

Consider twelve occupied ports with two private tags in definite positions. Of the 924 choices of six tested ports, 210 miss both tags, 504 include exactly one and 210 include both. A sample with one tag has symmetric weight one sixth. With two distinct tags it has weight one thirtieth. The [sampling argument](../science/sampling.md) bounds both by one sixth and uses the chance of missing every tag to charge the source. The verifier has no access to these tag counts.
