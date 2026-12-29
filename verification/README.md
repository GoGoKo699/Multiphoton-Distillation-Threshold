# Reproducing the finite checks

From the repository root, use Python 3.10 or later with NumPy. A tested combination is Python 3.12.16 and NumPy 2.3.5.

```bash
python3 -m pip install numpy
python3 verification/verify.py
```

[The script](verify.py) exits with an exception on a discrepancy above the absolute tolerance of 1e-11. Expect the first line to report 24 networks and a residual near machine precision. The final lines are

```text
9 tap cases and 21 bunching cases passed
m=  10, all-good weight 0.77632962, limit 0.77880078
m= 100, all-good weight 0.77855704, limit 0.77880078
m=1000, all-good weight 0.77877644, limit 0.77880078
```

## What the checks measure

- For 24 complex networks of sizes 4–7, propagate normalized bosonic occupations to one detector record. Form the number operator in a subspace with one spatial direction removed. Compare its falling factorial on the full vector against propagation with every subset of input columns removed in turn. This tests the [marked identity](../science/critical.md), including the factorial for unordered subsets. A separate generating-function calculation checks the symmetric moment inequality. The rank is chosen to make the projection nontrivial even at small size.
- For each of three tag rates and three tap counts, propagate through a balanced splitter and uniform spreads. Distinct occupied slices in the same arm leave the later photon available. This tests [finite subtraction](../science/protocol.md), including failed ties.
- For group sizes 2–8 and three tag rates, enumerate label assignments and propagate the common-mode photons to one flat row. Compare the conditional tagged fraction to the truncated-exponential expression. The printed large-size examples evaluate the expression directly for noise 0.2 and equally many inputs per group as groups.

The small calculations test normalization and particular finite cases. The general reduction of adaptive protocols, the uniform bound over records, convergence of the infinite product and the limiting order all require the [analytical arguments](../science/README.md).

## Hidden sampling

Run `python3 verification/sampling.py` from the repository root. This [standard-library check](sampling.py) enumerates all test sets for every possible tag count at eight, twelve and sixteen ports with six, six and twelve tested respectively. It verifies the no-tag and one-tag identities and computes the symmetric weights exactly. It checks the marked recurrence and its weighted sum on raw inputs and on successful pair extractions at two source error rates. These finite examples complement the [arbitrary-network argument](../science/sampling.md).
