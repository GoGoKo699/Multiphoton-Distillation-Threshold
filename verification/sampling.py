"""Exact finite checks of hidden sampling and two private-tag preparations.

Enumerate every test set for each possible tag count. The preparation examples
check the weighted inequalities on particular heralds, not arbitrary networks.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def sample(M, t):
    sets = list(combinations(range(M), t))
    h, symmetry = [], []
    for j in range(M + 1):
        # Place tags at 0,...,j-1. Count them in each sorted test set.
        counts = Counter(bisect_left(slots, j) for slots in sets)
        h.append(Q(counts[0], len(sets)))
        check(h[j] == Q(comb(M-j, t), comb(M, t)), "no tags")
        check(h[j] <= Q(M-j, M)**2, "quadratic bound")
        if j:
            one = Q(counts[1], len(sets))
            check(j*h[j-1] == Q(M-j+1, t)*one <= Q(M, t), "one tag")
        # Only permutations of the t-k common photons fix a word with k tags.
        fixed = sum(a * factorial(t-k) for k, a in counts.items())
        symmetry.append(Q(fixed, len(sets) * factorial(t)))
        check(symmetry[j] <= h[j] + (1-h[j])/t, "symmetric weight")
    return h, symmetry


def preparation(M, t, p, paired, h, symmetry):
    n = (2 if paired else 1)*M
    r = p/(1-p)
    error = p
    if paired:
        # One fresh pair per port, conditioned on all extractions succeeding.
        # The common tap efficiency cancels. A bunched pair leaves either
        # member with equal probability after blind subtraction.
        mass = [Q(0), Q(0)]
        for a, b in product(range(2), repeat=2):
            prior = p**(a+b) * (1-p)**(2-a-b)
            bunch = Q(1, 2) if a or b else Q(1)
            for survivor in (a, b):
                mass[survivor] += prior*bunch/2
        error = mass[1]/sum(mass)

    W = [comb(M, j)*error**j*(1-error)**(M-j) for j in range(M+1)]
    check(sum(W) == 1, "normalization")
    for j in range(M):
        check((M-j)**2*W[j] <= n/r*(j+1)*W[j+1], "marked recurrence")
    clean = sum(w*x for w, x in zip(W, h))
    score = sum(w*x for w, x in zip(W, symmetry))
    weighted = sum((M-j)**2*w*h[j] for j, w in enumerate(W))
    check(clean == (1-error)**t, "sampled clean weight")
    check(clean <= score <= clean+(1-clean)/t, "sampled symmetry")
    check(M**2*clean**2 <= weighted <= n*M/(r*t), "weighted recurrence")


if __name__ == "__main__":
    for M, t in [(8, 6), (12, 6), (16, 12)]:
        h, symmetry = sample(M, t)
        for p, paired in product([Q(1, 5), Q(2, 3)], [False, True]):
            preparation(M, t, p, paired, h, symmetry)
        print(f"M={M}, t={t}: {comb(M, t)} test sets per tag count, 4 preparations passed")
