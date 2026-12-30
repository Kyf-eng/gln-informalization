"""Independent floating-point tests of (16). Requires Python 3.10+ and NumPy.

Compute sign changes of Hardy's Z by Euler--Maclaurin, without downloading
a zero table. This is neither a certified zero count nor a proof of RH.
The pole and gamma terms of (18) and the tails are deliberately omitted,
as in the observable (16).
"""
from math import comb, factorial, floor, log, pi
from functools import lru_cache

import numpy as np

BERNOULLI = (1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6,
             -3617/510, 43867/798, -174611/330)


def hardy(t, n=1024):
    """Hardy Z using a finite Euler--Maclaurin sum and Stirling's phase."""
    res = []
    logs = np.log(np.arange(1, n, dtype=float))
    for start in range(0, len(t), 256):
        u = t[start:start+256]
        s = 0.5+1j*u
        z = s/2
        phase = (z-0.5)*np.log(z)-z
        for j, B in enumerate(BERNOULLI[:5], 1):
            phase += B/(2*j*(2*j-1))/z**(2*j-1)
        theta = phase.imag - u*log(pi)/2
        first = np.exp(-s[:, None]*logs).sum(axis=1)
        tail = n/(s-1) + 0.5
        rising = s/n
        for j, B in enumerate(BERNOULLI, 1):
            tail += (B/factorial(2*j))*rising
            rising *= ((s+2*j-1)/n)*((s+2*j)/n)
        res.append((first + np.exp(-s*log(n))*tail)*np.exp(1j*theta))
    return np.concatenate(res)


def sign_changes():
    grid = np.arange(120, 1201, 1/32)
    probe = hardy(grid)
    assert max(abs(probe.imag)) < 1e-9
    signs = probe.real < 0
    hits = signs[:-1] != signs[1:]
    lo, hi = grid[:-1][hits], grid[1:][hits]
    below = signs[:-1][hits]
    for _ in range(40):
        mid = (lo+hi)/2
        same = (hardy(mid).real < 0) == below
        lo = np.where(same, mid, lo)
        hi = np.where(same, hi, mid)
    roots = (lo+hi)/2
    residual = max(abs(hardy(roots, 1373)))
    assert len(roots) > 650 and residual < 1e-9
    print(f"PASS  {len(roots)} computed sign changes, residual at a second cutoff {residual:.2e}")
    return roots


@lru_cache(None)
def normalization(k):
    # Fourier inversion and inclusion-exclusion for the density of the
    # sum of 2k independent uniforms at its centre. Integer sum first.
    parts = sum((-1)**j * comb(2*k, j)*(k-j)**(2*k-1) for j in range(k))
    return pi/8 * (parts/factorial(2*k-1))


@lru_cache(None)
def quadrature(degree):
    nodes, weights = np.polynomial.legendre.leggauss(degree)
    return (9+nodes)/16, weights/2


def window(z, k, degree=40):
    abscissas, weights = quadrature(degree)
    q = 8*(z[:, None]-abscissas)
    values = np.sinc(q/pi)**(2*k)
    return (values*weights).sum(axis=1)/normalization(k)


def recover(gamma, x, multiplicity, V, T, k, m, degree=40):
    assert 2 <= m <= 3*T/(64*k)
    b = log(m)
    inside = gamma[(gamma >= V+T/8) & (gamma <= V+T)]
    avg = sum(m**d * window((inside-V-1j*d)/T, k, degree) for d in [x, -x])/2
    return -2*pi*m**0.5/(T*b)*multiplicity*(np.exp(1j*b*inside)*avg).sum()


def test_zeta(roots):
    # exp(log zeta) uses c_(p^j) = 1/j. Also test imaginary translates
    # and two copies. None of these tests assumes the zero list is complete.
    T = 1024
    k_full = floor(3*log(2*T))
    coefficients = {2: 1, 3: 1, 4: 0.5, 5: 1, 6: 0}
    errors = []
    for V in (0, 160):
        for k in (8, k_full):
            for tau, copies in ((0, 1), (0.375, 1), (-0.6, 2)):
                for m, c in coefficients.items():
                    if m > 3*T/(64*k):
                        continue
                    args = (roots+tau, 0, copies, V, T, k, m)
                    estimate = recover(*args)
                    assert abs(estimate-recover(*args, degree=64)) < 1e-11
                    exact = c*m**(1j*tau)*copies
                    errors.append(abs(estimate-exact))
    assert max(errors) < 1e-8, max(errors)
    print(f"PASS  {len(errors)} zeta coefficients in shifted intervals, "
          f"max absolute error {max(errors):.2e}")


def test_progressions():
    # The exponential polynomial in section 5, including frequencies
    # outside the support of its logarithmic Dirichlet series.
    errors = []
    for p in (2, 3, 5):
        h = 2*pi/log(p)
        for x in (0, 0.125, 0.49):
            for tau in (-0.31, 0.5):
                T, V, k = 2048, 317, 8
                gamma = tau + h*np.arange(-1, 1000)
                for m in (2, 3, 4, 5, 6, 8, 9):
                    j = next((j for j in (1, 2, 3) if p**j == m), 0)
                    exact = -sum(m**(0.5+d+1j*tau) for d in [x, -x])/j if j else 0
                    estimate = recover(gamma, x, 2, V, T, k, m)
                    errors.append(abs(estimate-exact))
    assert max(errors) < 1e-8, max(errors)
    print(f"PASS  {len(errors)} reflected progressions, max absolute error {max(errors):.2e}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test_progressions()
    test_zeta(sign_changes())
