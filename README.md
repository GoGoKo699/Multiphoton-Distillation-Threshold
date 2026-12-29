# Multiphoton distillation threshold

**How many imperfect single photons does it take to supply a whole set that can interfere together?** With fixed independent errors into distinct orthogonal modes, adaptive passive optics can deliver $`m`$ indistinguishable photons in separate ports with vanishing failure and vanishing joint error exactly when the raw input count $`n`$ grows faster than $`m^2`$.

Each source photon has the same good wave packet with probability $`1-p`$. Otherwise it carries a private orthogonal tag. The optics and detectors cannot read these tags. A herald designates undetected ports. The joint score $`F`$ counts one photon in each port with a totally symmetric internal state. Vacancies and collisions count against it.

## How selective can a herald be?

Even allowing success to become arbitrarily rare, the best conditional score has a sharp limit. Write $`r=p/(1-p)`$ and keep $`0\lt p\lt1`$ fixed.

| Inputs as the number of ports grows | Best limiting score | What can be delivered |
|---|---|---|
| $`n/m^2\to0`$ | 0 | High joint quality is impossible even after selection. |
| $`n/m^2\to\tau\in(0,\infty)`$ | $`e^{-r/\tau}`$ | Rare bunching attains this conditional limit. |
| $`n/m^2\to\infty`$ | 1 | The probability of delivery also approaches one. |

The same limits hold for the stricter requirement that every photon be in the good wave packet. For example, at 20% error and one hundred inputs per requested photon for one hundred outputs, the rare bunching construction gives an all-good probability of about 0.779 conditional on success.

## How to supply the photons

Interfere pairs on balanced beam splitters. Tap both arms until the first count. A single click with the opposite arm empty leaves one photon from a bunched pair. Store the survivors and repeat on fresh pairs of equally purified photons. Increasing the number of tap stages with each level makes the accumulated extraction losses finite. Count every failed attempt and abort at the input cap.

The [adaptive procedure](science/protocol.md) requires ideal counting, lossless storage, switching and vacuum auxiliary ports. The [lower bound](science/converse.md) allows the whole network to depend on earlier counts. It tracks how many input photons could have contributed to any one successful record. No independence of output errors is assumed.

## How many photons should we set aside for testing?

Offer $`M`$ singly occupied ports before a hidden random split. Keep $`m\ge2`$ untouched and test the rest in sixes. With ideal preparation, 90% test transmission and no dark counts, [Photon Indistinguishability Certification](https://github.com/GoGoKo699/Photon-Indistinguishability-Certification/blob/022f0b401b1394378e542fb47c4c864d37a47354/science/holdout.md) bounds the joint probability of passing with a nonsymmetric remainder for **any correlated candidate**. At six kept and six tested the exact worst case is $`5/11`$.

For $`0\lt\delta\le1/2`$ it takes order $`(m/\delta)^2`$ raw photons to deliver with 90% probability while keeping that joint risk at most $`\delta`$. The [resource proof](science/sampling.md) explains when passing alone becomes cheaper than delivering a symmetric remainder.

## Reading and checks

- [Theorem, assumptions and scores](science/README.md) and [proof of the critical limit](science/critical.md)
- [Worked two-photon example and Tichy tutorial](learning/README.md) and [30 milestones](learning/MILESTONES.md)
- [Related work](references/README.md) and [structured bibliography](references/sources.json)
- [Verification guide](verification/README.md) and [reading guide for language models](llms.txt)

With Python 3.10 or later and NumPy, run from the repository root

```bash
python3 verification/verify.py
python3 verification/sampling.py
```

The checks compare optical propagation with the pair and bunching formulas and test the marked vector identity on small networks. They do not establish the asymptotic theorem by themselves.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

[MIT license](LICENSE)
