"""Recheck the scalar calculations in the v0.2 review note and Chapter 5.

Python 3.9+ standard library, no network or input files. These tests cannot
establish the geometric hypotheses or verify a Lean proof.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil


def check(test, label):
    if not test:  # stays active under python -O
        raise AssertionError(label)


def budget(w, a, jumps, shift=0):
    """Record (inner exponent, cost exponent) before factoring the mixed term."""
    rows = {k: [] for k in ("U1", "U2", "W", "L1", "L2")}
    t = 0
    for d in jumps:
        for b, key in [(shift, "U1"), (shift + w, "U2")]:
            # alpha * eps^(-a) * eps^(t+d) = eps^(t+b)
            e = t + b + a - (t + d)
            check(e - a + t + d == t + b, "U product")
            rows[key].append((e, 2 * e - a))
        # alpha * eps^(t+d) = eps^(t+shift+w)
        e = t + shift + w - (t + d)
        check(e + t + d == t + shift + w, "W product")
        rows["W"].append((e, 2 * e + t + d))
        t += d
    rows["L1"].append((shift, 2 * shift + t - a))
    rows["L2"].append((shift + w, 2 * (shift + w) + t - a))
    return rows


def check_rows():
    for w, a, ds, target in [(3, 6, [1] * 12, (4, 5, 6)),
                             (5, 14, [4] * 5, (6, 6, 6)),
                             (5, 22, [4, 8, 8, 8], (6, 6, 6))]:
        r = budget(w, a, ds)
        minima = tuple(min(cost for k in keys for _, cost in r[k])
                       for keys in [("U1", "U2"), ("W",), ("L1", "L2")])
        check(minima == target and min(minima) > w, "comparison table")
        print(f"{len(ds):2d} steps   U/W/last = {minima}   mixed = {w}")
    check(r["W"] == [(1, 6), (-3, 6), (-3, 14), (-3, 22)], "unscaled W")
    scaled = budget(5, 22, [4, 8, 8, 8], 3)
    check(scaled == {
        "U1": [(21, 20), (17, 12), (17, 12), (17, 12)],
        "U2": [(26, 30), (22, 22), (22, 22), (22, 22)],
        "W": [(4, 12), (0, 12), (0, 20), (0, 28)],
        "L1": [(3, 12)], "L2": [(8, 22)]
    }, "scaled table")
    for key in r:
        check([(u + 3, v + 6) for u, v in r[key]] == scaled[key], "scaling")
    check(min(u for row in scaled.values() for u, _ in row) == 0, "cap")
    check(min(v for row in scaled.values() for _, v in row) == 12, "loss")
    check(3+8 == 11 and 2*8 == 16, "mixed and square")
    print("scaled     min cost = 12   mixed = 11   square = 16   unit cap OK")


def check_slacks():
    # Identities of homogeneous linear forms can be proved on a basis.
    # Variables are w, delta, a, m and four successive increments.
    for i in range(8):
        w, delta, a, m, d0, d1, d2, d3 = (int(i == j) for j in range(8))
        ds = (d0, d1, d2, d3)
        A = a - w - delta - 2*m
        C = sum(ds) - a - w - delta
        P0 = w - delta - d0
        P1 = w - delta + d0 - d1
        _, U1, U2, U3 = (m - d for d in ds)
        check(A + C + 2*P0 + P1 + U2 + U3 == w - 5*delta, "margin identity")
        check(A + C + P0 + U1 + U2 + U3 == m - w - 3*delta, "jump identity")
        # For at most 3 steps pad shorter lists with zero jumps.
        C3 = C - d3
        check(A + C3 + P0 + U1 + U2 == -w - 3*delta, "three-step obstruction")
    for j in range(31, 66):
        m = Q(j, 4)
        ds = [4, 8, m, m]
        rows = budget(5, 6+2*m, ds, m-5)
        feasible = all(u >= 0 and v >= 6 + 2*(m-5)
                       for row in rows.values() for u, v in row)
        check(feasible == (8 <= m <= 16), "equality-family boundary")
    print("three exact linear identities OK   equality-family samples OK")


def check_r03():
    # Basis (D*xi, B*xi, rho*B*xi) in the formal expansion.
    # Q*xi = B*xi, HR = (D-B)*xi, BR = rho*B*xi, DR = 0.
    for qxi, dxi, hr, br, dr, target in [
        (0, 1, 1, 0, 0, 0), (1, 0, -1, 0, 0, 2), (0, 0, 0, 1, 0, -1)
    ]:
        check(qxi + dxi - hr - br - dr == target, "ratio identity")
    print("R03        coefficient identity OK, conditional on the ring equalities")


def compositions(n, s):
    if s == 1:
        yield (n,)
        return
    for m in range(1, n-s+2):
        for rest in compositions(n-m, s-1):
            yield (m,) + rest


def loss(w, m):
    return (sum(m)+1) * sum(Q(x*x, y) for x, y in zip(w, m))


def check_r04():
    allocations = cases = 0
    for s in range(1, 5):
        for T in range(s, s+7):
            choices = list(compositions(T, s))
            c = T-s+1
            for weights in product(range(4), repeat=s):
                W = sum(weights)
                best = min(loss(weights, m) for m in choices)
                lower = Q(T+1, T)*W*W
                upper = Q(T+1, c)*W*W
                check(lower <= best <= upper, "replication interval")
                if sum(x > 0 for x in weights) <= 1:
                    check(best == upper, "sharpness")
                if W:
                    m = [max(1, ceil(Q(c*x, W))) for x in weights]
                    check(sum(m) <= T, "ceiling budget")
                    m[0] += T-sum(m)
                    check(best <= loss(weights, m) <= upper, "construction")
                cases += 1
                allocations += len(choices)
    check(loss((), ()) == 0, "empty family")
    for t in range(1, 101):
        check(loss((0, 1, 2), (1, t+1, 2*t+1)) ==
              9+Q(12*t+11, (t+1)*(2*t+1)), "worked example")
    print(f"R04        {cases} weight/budget cases, {allocations} allocations OK")
    print("R04        empty family and 100 worked-example values OK")


if __name__ == "__main__":
    check_rows()
    check_slacks()
    check_r03()
    check_r04()
