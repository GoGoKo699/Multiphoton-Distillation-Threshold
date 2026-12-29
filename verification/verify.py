"""Finite tests of the photon threshold proofs. Run from the repository root."""
from collections import defaultdict
from itertools import combinations, product
from math import factorial, sqrt, exp
import numpy as np

TOL = 1e-11
rng = np.random.default_rng(782132)


def require(flag, label):
    if not flag:
        raise AssertionError(label)


def apply(v, state, create=True):
    """Normalized Fock basis. Each key lists the occupation of every port."""
    result = defaultdict(complex)
    for occupied, amp in state.items():
        for j, coeff in enumerate(v):
            if not create and not occupied[j]:
                continue
            key = list(occupied)
            key[j] += 1 if create else -1
            scale = coeff * sqrt(key[j]) if create else coeff.conjugate() * sqrt(occupied[j])
            result[tuple(key)] += amp * scale
    return result


def propagate(U, indices):
    state = {(0,) * len(U): 1}
    for i in indices:
        state = apply(U[:, i], state)
    return state


def inner(a, b):
    return sum(c.conjugate() * b.get(k, 0) for k, c in a.items())


def norm2(a):
    return sum(abs(c) ** 2 for c in a.values())


def number(P, state):
    """Sum a*(P e_i) a(e_i) on an arbitrary vector."""
    out = defaultdict(complex)
    for i, x in enumerate(np.eye(len(P))):
        for k, c in apply(P[:, i], apply(x, state, False)).items():
            out[k] += c
    return out


def moment_test(n, m):
    # A detector with repeated counts and a projection removing a spatial direction.
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    U = np.linalg.qr(z)[0]
    d = np.linalg.norm(U[:m], axis=0)
    v = U[:m] / d
    R = v @ v.conj().T
    V = np.linalg.eigh(R)[1][:, :-1]
    P = V @ V.conj().T
    target = {(1,) * m: 1}

    def residual(S):
        state = propagate(U, [i for i in range(n) if i not in S])
        counts = (n-m,) + (0,) * (n-m-1)
        return {k[:m]: c * np.prod([d[i] for i in S])
                for k, c in state.items() if k[m:] == counts}

    base = residual(())
    falling = base
    worst = 0.
    for s in range(1, m+1):
        following = number(P, falling)
        for k, c in falling.items():
            following[k] -= (s-1) * c
        falling = following
        # Form a full vector via removed columns, not just the target amplitude.
        assembled = defaultdict(complex)
        D = 0.
        total = 0.
        for S in combinations(range(n), s):
            test = target
            sub = residual(S)
            total += norm2(sub)
            for i in S:
                x = P @ v[:, i]
                test = apply(x, test, False)
                sub = apply(x, sub)
            D += norm2(test)
            for k, c in sub.items():
                assembled[k] += c
        for k in set(falling) | set(assembled):
            worst = max(worst, abs(falling.get(k, 0) / factorial(s) - assembled.get(k, 0)))
        require(abs(inner(target, assembled))**2 <= D * total + TOL, "contraction")
        h = [1.] + [0.] * s
        for val in np.linalg.eigvalsh(P @ R @ P):
            for i in range(1, s+1):
                h[i] += val * h[i-1]
        require(D <= h[s] + TOL, "symmetric moment")
    require(worst < TOL, "factorial operator identity")
    return worst


def tap_test(K, p):
    # The two columns form a balanced splitter followed by two uniform K-way spreads.
    U = np.ones((2*K, 2)) / sqrt(2*K)
    U[K:, 1] *= -1
    success = bad = 0.
    for a, b in product([0, 1], repeat=2):
        prior = (p if a else 1-p) * (p if b else 1-p)
        if not (a or b):
            for key, amp in propagate(U, [0, 1]).items():
                ports = [i for i, z in enumerate(key) if z]
                if len(ports) == 2 and ports[0] // K == ports[1] // K:
                    success += prior * abs(amp)**2
        else:
            for i, j in product(range(2*K), repeat=2):
                if i != j and i // K == j // K:
                    weight = prior * abs(U[i, 0]*U[j, 1])**2
                    success += weight
                    bad += weight * (a if i > j else b)
    require(abs(success - (1 - 1/K) * (1 + (1-p)**2) / 2) < TOL, "tap success")
    require(abs(bad / success - p / (1 + (1-p)**2)) < TOL, "tap error")


def bunch_test(k, p):
    # Sum over tag subsets. Propagate the common photons directly to the flat row.
    success = bad = 0.
    flat = np.ones((1, k)) / sqrt(k)
    for flags in product([0, 1], repeat=k):
        j = sum(flags)
        common = propagate(flat, [i for i, f in enumerate(flags) if not f])
        weight = norm2(common) * (p/k)**j * (1-p)**(k-j)
        success += weight
        bad += weight * j / k
    odds = p/(1-p)
    coeff = [odds**j/factorial(j) for j in range(k+1)]
    formula = odds * sum(coeff[:-1]) / (k * sum(coeff))
    require(abs(bad/success - formula) < TOL, "bunched tag probability")


def main():
    residuals = [moment_test(n, m) for n, m in [(4, 2), (5, 3), (6, 4), (7, 4)]
                 for _ in range(6)]
    print(f"24 networks, largest coefficient residual {max(residuals):.3g}")
    for K, p in product([2, 4, 9], [.03, .4, .7]):
        tap_test(K, p)
    for k, p in product(range(2, 9), [.03, .4, .7]):
        bunch_test(k, p)
    print("9 tap cases and 21 bunching cases passed")
    # Independent groups at n=m². Use stable forward summation of the tag series.
    for m in (10, 100, 1000):
        odds = 0.25
        term = total = 1.
        for j in range(1, m+1):
            term *= odds/j
            total += term
        prob = (1 - odds * (total-term)/(m*total))**m
        print(f"m={m:4d}, all-good weight {prob:.8f}, limit {exp(-odds):.8f}")


if __name__ == "__main__":
    main()
