"""Finite checks for the v0.3 note. Python 3.10+ with no external packages.

Run with --pdf for the additional pypdf inspection of the built artifact.
These checks cannot establish analytic continuation or any zero hypothesis.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, floor, log, prod
from pathlib import Path
import argparse
import re


def check_orders():
    # Common signed order and a contribution on only one side of a pair.
    for a, b, swap in product(range(-5, 6), range(7), [False, True]):
        u, v = (a, a+b) if swap else (a+b, a)
        assert min(u, v) == a
        assert max(0, u-v) == (0 if swap else b)
    # g(z) has contributions from all shifts mu = -z - 2k.
    shifts = Counter([0, 0, 1, 2, 4, 4, 4, 11])
    def g(z):
        return sum(v for u, v in shifts.items() if u <= -z and (z+u) % 2 == 0)
    for z in range(-40, 15):
        assert g(z)-g(z+2) == shifts[-z]
    # A reciprocal Gamma and |S| local factors can hide a pole of zeta_K.
    for r1, r2, deleted, copies in product(range(4), range(4), range(4), range(1, 5)):
        if r1 + r2:
            h0 = (r1+r2+deleted-1)*copies
            h1 = -copies
            assert min(h0, h1) == -copies and h0-h1 == copies*(r1+r2+deleted)
    print("PASS  signed reflection, gamma tails and hidden poles")


def check_samples():
    cases = 0
    for B, L in product(range(5), range(3)):
        size = B+2*L+1
        target = 3
        for bumps in range(B+1):
            values = [target+2]*bumps + [target]*(size-bumps)
            for bad in combinations(range(size), L):
                for changes in product([0, 3, 5, 9], repeat=L):
                    observed = values.copy()
                    for i, new in zip(bad, changes):
                        observed[i] = new
                    assert sorted(observed)[L] == target
                    cases += 1
        zero = [1]*B + [0]*(2*L)
        one = [1]*(size-1)
        common = [1]*(B+L) + [0]*L
        assert all(sum(a != b for a, b in zip(s, common)) == L for s in (zero, one))
    print(f"PASS  {cases} samples with errors and all 15 shorter-list ambiguities")


def check_rational_correction():
    # The model H=1 gives finite signed products with both signs of k.
    for zeros, poles in [([1, 1, -2], [3]), ([0, 0], [-2, -2]), ([], [1, 1, 2])]:
        d = Counter(zeros)
        d.subtract(poles)
        def rat(x):
            return prod((F(x)-a)**v for a, v in d.items())
        s = F(5, 7)
        k = sum(d.values())
        for x in [8, 100, 10**6]:
            u = prod((1-((s-x)/(a-x))**2)**v for a, v in d.items())
            assert u == rat(s)*rat(2*x-s)/rat(x)**2
        assert abs((F(x, 2)**k)*u/rat(s)-1) < F(1, 10000)
    print("PASS  centred Hadamard product for rational corrections of positive, zero and negative degree")


def check_cosets():
    # Enumerate subspaces of F_q^r independently of the echelon count.
    count = 0
    for q, r in [(2, n) for n in range(1, 6)] + [(3, 3)]:
        vectors = list(product(range(q), repeat=r))
        spaces = {frozenset([vectors[0]])}
        for codim in range(r, -1, -1):
            counts = Counter()
            larger = set()
            for space in spaces:
                # A row appears as a last pivot iff some vector ends there.
                pivots = {max(i for i, x in enumerate(v) if x) for v in space if any(v)}
                I = tuple(i for i in range(r) if i not in pivots)
                assert len(I) == codim
                counts[I] += 1
                for a in vectors:
                    if a not in space:
                        larger.add(frozenset(tuple((x+k*y) % q for x, y in zip(v, a))
                                             for k in range(q) for v in space))
            for I in combinations(range(r), codim):
                b = sum(i < j for i in I for j in range(r) if j not in I)
                assert counts[I] == q**b
                # Twice the exponent in the normalized Borel modulus.
                delta = sum(int(j in I)-int(i in I) for i, j in combinations(range(r), 2))
                assert 2*b + delta == codim*(r-codim)
            count += len(spaces)
            spaces = larger
    print(f"PASS  {count} finite subspaces, pivot counts and normalized Satake exponents")


def check_twists():
    T = [0, 1, 1, -2]
    def polar(u, points):
        return prod((u-t*1j)*(u-1-t*1j) for t in points)
    for s, x in product([0j, 0.25+0.5j, -2+1j, 1+1j], [-1, -0.5, 0, 0.5, 1]):
        assert polar(s+x, T) == polar(1-s-x, [-t for t in T])
        assert polar(s, []) == 1
        for t in T:
            assert polar(-x+t*1j+x, T) == polar(1-x+t*1j+x, T) == 0
            assert abs(5**(1j*t)*5**(0.5-s-x) - 5**(0.5-(s+x-1j*t))) < 1e-10
    for p, tau, beta, a in product([2, 5, 11], [-1, 0, 2], [0.1, 0.375], [-1, 0.7]):
        t = 1-beta+tau*1j
        root = p**(1-t)
        assert abs(root*p**(1j*tau)-p**beta) < 1e-12
        assert abs(root*p**(-1j*a)-p**(1-(t+1j*a))) < 1e-12
    assert (2+1j)**4 == -7+24j and (2-1j)**4 == -7-24j
    assert F(7*2, 25) == -F(int(((2+1j)**4+(2-1j)**4).real), 25)
    assert F(7**2+24**2, 25**2) == 1
    print("PASS  dual polynomial, conductor phase, real and imaginary shifts, split-prime example")


def check_exterior():
    for size in range(2, 11):
        A = F(2)
        roots = [A, 1/A] + [F(j+1, j) for j in range(1, size-1)]
        value = [Counter(), Counter()]
        for j in range(size+1):
            for sub in combinations(roots, j):
                value[j % 2][prod(sub)/A**j] += 1
        assert value[0] == value[1]
        for j in range(size+1):
            left = Counter(prod(sub) for sub in combinations(roots, size-j))
            right = Counter(prod(roots)/prod(sub) for sub in combinations(roots, j))
            assert left == right
    print("PASS  exterior powers, multiplicities and dual complements in ranks 2 through 10")


def check_symmetric():
    # Include exact cancellation and repeated roots, also after taking powers.
    def h2(roots):
        return sum(x*y for i, x in enumerate(roots) for y in roots[i:])
    count = 0
    for size in range(1, 8):
        A = [F(2+i % 3) for i in range(size)]
        for B in (F(0), -sum(A), F(5), F(-2)):
            C = [1/x for x in A] + ([1/B] if B else []) + [F(1), F(-1)]
            for power in range(1, 6):
                X, y, Z = [x**power for x in A], B**power, [x**power for x in C]
                D = sum(X)+y
                assert h2(X+[y]+Z)-h2(X) == y*D + D*sum(Z) + h2(Z)
                count += 1
    print(f"PASS  {count} symmetric-square decompositions, including cancellation")


def check_prime_powers():
    # Recover products of P_v(X^f_v), including repetitions and f_v > 1.
    # From P'/P = -(sum c_j X^j)' one obtains a triangular recursion.
    cases = 0
    for size in range(5):
        for roots in product([(1, F(2)), (2, F(-3)), (3, F(1, 2))], repeat=size):
            p = [F(1)]
            for f, alpha in roots:
                p = [a-b for a, b in zip(p+[F(0)]*f, [F(0)]*f+[alpha*x for x in p])]
            c = [F(0)]
            recovered = [F(1)]
            for j in range(1, len(p)+5):
                c.append(sum((alpha**(j//f))/(j//f) for f, alpha in roots if j % f == 0))
                recovered.append(-sum(l*c[l]*recovered[j-l] for l in range(1, j+1))/j)
            assert recovered == p+[0]*5
            cases += 1
    print(f"PASS  {cases} formal logarithms and grouped Euler polynomials")


def check_bandwidth():
    # I_k/(pi/8) via inclusion-exclusion for the density at the centre
    # of a sum of uniforms, compared with an Eulerian-number recursion.
    row = [1]
    for n in range(1, 81):
        row = [(j+1)*a+(n-j)*b for j, (a, b) in enumerate(zip(row+[0], [0]+row))]
        if n % 2 == 0:
            continue
        k = (n+1)//2
        part = sum((-1)**j*comb(2*k, j)*(k-j)**n for j in range(k))
        assert part == row[k-1]
        assert F(1, n+1) <= F(part, factorial(n)) <= 1
    for T in [2**j for j in range(8, 52)]:
        k = floor(3*log(2*T))
        bound = 3*T//(64*k)
        for m in (2, 3, 4, 11, bound):
            if 2 <= m <= bound:
                # log(1+x) > x - x^2/2.
                x = F(1, m)
                assert T*(x-x*x/2) >= 3*T*x/4 >= 16*k
        assert T/(64*log(2*T)) <= 3*T/(64*k)
    assert 1-3*log(9) < -5
    print("PASS  40 exact sinc integrals and 44 bandwidth/rounding checks")


def check_pdf(path):
    from pypdf import PdfReader
    import logging
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    doc = PdfReader(path, strict=True)
    fonts = set()
    links = set()
    anchors = doc.named_destinations
    internal = 0
    for page in doc.pages:
        text = page.extract_text()
        assert len(text) > 900 and "??" not in text and "\ufffd" not in text
        for ref in page["/Resources"]["/Font"].values():
            font = ref.get_object()
            leaves = font.get("/DescendantFonts", [font])
            for item in leaves:
                f = item.get_object()
                desc = f["/FontDescriptor"]
                assert any(key in desc for key in ("/FontFile", "/FontFile2", "/FontFile3"))
                fonts.add(f["/BaseFont"])
        for annref in page.get("/Annots", []):
            ann = annref.get_object()
            if ann.get("/Subtype") != "/Link":
                continue
            action = ann["/A"] if "/A" in ann else {}
            if "/URI" in action:
                uri = str(action["/URI"])
                assert uri.startswith("https://") and "\\" not in uri and " " not in uri
                links.add(uri)
            dest = ann.get("/Dest", action.get("/D"))
            if isinstance(dest, str):
                assert dest in anchors, dest
                internal += 1
    assert internal > 40 and len(links) >= 17 and len(fonts) >= 4
    source = (Path(__file__).parent/"sources.tex").read_text(encoding="utf-8")
    cited = set(re.findall(r"\\href\{([^}]+)\}", source.replace(r"\#", "#")))
    assert cited == links, (cited-links, links-cited)
    assert all(0 <= doc.get_destination_page_number(a) < len(doc.pages) for a in anchors.values())
    print(f"PASS  {len(doc.pages)} pages, {len(fonts)} embedded fonts, "
          f"{internal} internal links, {len(links)} distinct source URLs, {len(anchors)} destinations")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    check_orders()
    check_samples()
    check_rational_correction()
    check_cosets()
    check_twists()
    check_exterior()
    check_symmetric()
    check_prime_powers()
    check_bandwidth()
    if args.pdf:
        check_pdf(args.pdf)
