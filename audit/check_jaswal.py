"""Reproduce the arithmetic in the Jaswal audit. Python 3, standard library only.

Run python check_jaswal.py. Optionally supply a directory of the five original
PDFs, with the names on Zenodo or the one-letter aliases used below.
Checks arithmetic and version identity only. No floating point estimates.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import sys


def require(condition, claim):
    if not condition:
        raise ArithmeticError(claim)


def widths():
    d = 256
    m = 1000 * d
    a = F(1, 1400 * d * m)
    eta = F(1, 200)
    kappa = F(21, 20)
    require(7 * d * a == eta / m and 2 * d * m * a == F(1, 700), "cutoffs")
    require(6 * kappa < 7 and 4 * kappa * d / m < eta, "two discards")
    require(4 * kappa < 10, "four buffer pairs")
    require(3 / (F(11, 10) * kappa**2) > 2, "positive projected width")
    # Write B = n(Delta+1) >= 2 and w >= 10 B.
    require(F(11, 10) * (kappa**2 + 6*kappa/10) + F(1, 20) < 2,
            "area of flag metric")
    # sinh(1)>1 and pi>3 suffice for the end deficits.
    require(2 + 6*(2+F(4, 3)) < 32, "deficit")
    for paper, losses in (("P", 4), ("S", 2)):
        margin = 1/(4*kappa) - losses*eta - 3*kappa/16
        require(margin > F(1, 100), "mass contradiction")
        print(paper, "mass margin", margin)
    # x_s = 1+2d/a_s, x_{s+1}=x_s^2-x_s+1 <= x_s^2.
    require(1 + 2*d/a < 2**46, "initial degree")
    require(factorial(d) < 2**2048, "island permutations")
    # log2(d*) <= 2048*2^(8*2048).  All later variables here
    # are *upper bounds on binary logarithms*, not on the counts.
    log_degree = 2048 << (8*2048)
    log_valence = (46 << (m-1)) + log_degree
    require(log_valence < 1 << 256005, "valence")
    log_ball = m * log_valence
    log_theta = 8 + log_ball + log_valence
    require(log_theta < 1 << (256005+18), "route classes")
    log_bundles = m * (log_ball + 2*log_theta)
    # Ctot <= (17+64+20+9)*Cgr.
    require(100*(17+64+20+9) < 2**14, "sum")
    require(14 + log_bundles < 1 << 256043 < 1 << 262144, "S2.4")
    print("S2 log2(100*Ctot) < 2^256043 < 2^262144")


def towers():
    # If x <= Ti and u <= 100*x^10^7, then u < T(i+1) for i>=1.
    # At v=log2(T1)=10^8 this follows from 7+10^7*v < 2^v.
    # The ratio (7+10^7*v)/2^v decreases thereafter.
    require(7 + 10**7 * 10**8 < 2**51 and 51 < 10**8, "S9.1")
    require(262144 < 10**8, "initial tower")
    level = {"1/c0": 2}

    def bound(name, depth, coeff, powers):
        # Bound after 'depth' logs base two by coeff*product(input^power).
        # Large fixed factors are absorbed into an extra power of T1.
        require(0 < coeff < 2**100, name)
        require(sum(powers.values()) + 1 <= 10**7, name)
        level[name] = max(level[x] for x in powers) + 1 + depth

    # log(8/5) >= 3/8, pi < 4, log2(e)<2, log2(3)<2.
    bound("1/nu", 0, 32, {"1/c0": 1})
    bound("Theta1", 1, 36, {"1/nu": 1})
    bound("1/s", 0, 16, {"1/nu": 1, "Theta1": 1})
    bound("Theta2", 1, 68, {"1/s": 1})
    bound("1/b", 1, 65, {"1/s": 1})
    bound("D*", 1, 50, {"1/s": 1})
    bound("1/t*", 0, 128, {"Theta2": 1, "1/s": 1})
    bound("1/m0", 0, 32, {"Theta2": 1, "1/s": 1})
    bound("1/eps", 0, 1000, {"1/t*": 2})
    bound("R*", 0, 100**10, {"D*": 10, "1/b": 10, "1/eps": 10, "1/m0": 10})
    bound("Lambda", 0, 1, {"R*": 100})
    bound("1/t1", 1, 2, {"Lambda": 100})
    bound("Theta3", 1, 204, {"1/t1": 1})
    bound("1/t2", 0, 100, {"1/t1": 1, "Theta3": 1})
    bound("Theta4", 1, 204, {"1/t2": 1})
    bound("Q", 1, 2, {"Lambda": 100, "Theta4": 100, "1/t2": 100})
    bound("Z", 2, 3, {"Q": 100})
    bound("S", 1, 2, {"Z": 100})
    bound("Gamma*", 1, 2, {"S": 10})
    bound("k", 1, 3, {"Gamma*": 20})
    bound("Craw", 1, 20, {"k": 1, "Lambda": 1})
    require(list(level.values()) == [2,3,5,6,8,8,8,9,9,10,11,12,14,16,17,19,21,24,26,28,30,32],
            "tower ledger")
    print("S9 upper tower indices", level)


def interval_orbit(left, right):
    # Enclose z_j=f_c^j(0) and its parameter derivative on [left,right].
    def mul(x, y):
        products = [s*t for s in x for t in y]
        return min(products), max(products)

    z, dz = [(F(0), F(0))], [(F(0), F(0))]
    for _ in range(6):
        u, v = mul(z[-1], dz[-1])
        dz.append((2*u + 1, 2*v + 1))
        u, v = mul(z[-1], z[-1])
        z.append((u + left, v + right))
    return z, dz, mul


def period_three():
    # The order and uniqueness proof is in section 3 of jaswal-audit.md.
    # Here verify orbit signs, simple roots and bounds with rational endpoints.
    def isolate(l, r, tip):
        l, r = F(l), F(r)
        def val(c):
            z, _, _ = interval_orbit(c, c)
            return z[3][0] + (z[6][0] if tip else 0)
        _, dz, _ = interval_orbit(l, r)
        lo, hi = dz[3]
        if tip:
            lo, hi = lo + dz[6][0], hi + dz[6][1]
        require(l < r and val(l)*val(r) < 0 and lo*hi > 0, "simple real root")
        return l, r
    a = isolate("-1.75487766624670", "-1.75487766624669", False)
    t = isolate("-1.79032749199935", "-1.79032749199934", True)
    w, _, _ = interval_orbit(*t)
    require(-2 < t[0] < t[1] < a[0] < a[1] < F(-7, 4), "parameter interval")
    require(w[3][0] > 0 > w[4][1] and w[5][0] > 0, "branch at the tip")
    require(F(100,77)-F(154,290)-F(100,392) > 0, "log derivative")
    z, dz, mul = interval_orbit(*a)
    require(z[2][0] > 0, "exact period three")
    low, high = mul(mul(z[1], z[2]), dz[3])
    invrad = 8*low, 8*high
    dist = mul((a[0]-t[1], a[1]-t[0]), invrad)
    require(F("105.06676094") < invrad[0] <= invrad[1] < F("105.06676096"), "1/r")
    require(F("3.72459836") < dist[0] <= dist[1] < F("3.72459838"), "distance/r")
    print("P p. 2: 105.06676094 < 1/r < 105.06676096")
    print("P p. 2: 3.72459836 < (center-tip)/r < 3.72459838")


def satellite_angles():
    """Integer tests of T 14.1(c,d) and of the independent gap calculation.

    Treat 2**(n*q)-1 as the common denominator for external angles.
    The gap check includes all odd D in the indicated range, even ones not
    arising from a quadratic portrait. The q=2 gap test is separate.
    """
    words = gaps = 0
    for n in range(2, 9):
        X = 2**n
        for q in range(2, 13):
            modulus = X**q - 1
            W = modulus // (X-1)
            for D in range(1, X//2, 2):
                # Vary the initial word as well as the odd difference.
                for A in sorted({1, X-2-D, (X-1-D)//2}):
                    B = A+D
                    require(0 < A < B < X-1, "word range")
                    theta = A*W
                    gamma = A*(W-1)+B
                    g2 = A*(W-X)+B*X
                    require(theta < gamma < g2 < B*W, "wake order")
                    base = (X//2)*theta
                    for j in range(1, q):
                        e = (q-j)*n
                        gj = (gamma << e) % modulus
                        require(gj-theta == X**(q-j)*D, "angle formula")
                        require(((gamma << (e-1))-base-(gj-theta)//2) % modulus == 0,
                                "ordinary shift")
                        # The difference is even as j < q.
                        require(X*((gamma << (e-n)) % modulus) == A*modulus + gj,
                                "inverse digit")
                    require((2*((gamma << (n*q-1))-base)-(modulus+gamma-theta))
                            % (2*modulus) == 0, "last half-turn")
                    words += 1
                if q < 3:
                    continue
                # Actual cyclic gaps at all n phases, in units of 1/W.
                least = W
                for r in range(n):
                    angles = sorted((D * X**a * (1 << r)) % modulus
                                    for a in range(q))
                    for i, y in enumerate(angles):
                        width = (y - angles[i-1]) % modulus
                        require(width % (X-1) == 0, "integral gap in units 1/W")
                        least = min(least, width // (X-1))
                    gaps += q
                require(least == D, "characteristic gap")
    print("T 14:", words, "word tests and", gaps, "circular gaps checked")


def denominator_two():
    """Test both oriented gaps at every phase, using parent minimality only.

    For each odd gap D, the *forward* parent gap at a nonzero phase
    must exceed D. The gap in the reverse direction can equal D.
    No test of realizability, or of any analytically estimated constant.
    """
    parents = gaps = 0
    for n in range(2, 21):
        X = 2**n
        for D in range(1, X//2, 2):
            if not all(D < (D << r) % (X-1) <= X-1-D for r in range(1, n)):
                continue
            parents += 1
            for r in range(n):
                forward = (D << r) % (X+1)
                reverse = X+1-forward
                require((forward == D if r == 0 else forward > D) and reverse > D,
                        ("period two gap", n, D, r))
                gaps += 2
    # Negative control. X=16, D=5 has a tied forward parent gap, and
    # a strictly smaller child gap. Oddness alone would be insufficient.
    require(4*5 % 15 == 5 and 4*5 % 17 < 5, "excluded parent tie")
    print("T 14, q=2:", parents, "parent candidates and", gaps, "gaps checked")


PDFS = [
    ("P", "jaswal-mandelbrot-primitive-copies.pdf", "bd0e4e19d6e090c20fd3b9c3c45fadbc60858caa55b6a278464444f721a61805"),
    ("S", "jaswal-mandelbrot-primitive-copies-constants.pdf", "2b2a40b1e7e9834dd9997f8b304b1baf9a8b7f45b68e773bf0a49dbaf244d41d"),
    ("N", "jaswal-nearly-neutral-cycles.pdf", "d80c08f5ba1cc8e94706097a4b2f2e6f2f335d9d211502fcf41127d84e6b3bc0"),
    ("U", "jaswal-unbounded-denominators.pdf", "972244c47e4bc2a0ff60d0c53d8823016ce5ac875d9b1c671456da36c5ece6c5"),
    ("M", "jaswal-mandelbrot-locally-connected.pdf", "96e28e9171933ce47965346e875ab0ab43d496b01b063132baa0a7338bdc078e"),
]


def versions(directory):
    for alias, name, expected in PDFS:
        path = directory / name
        if not path.is_file():
            path = directory / (alias + ".pdf")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == expected, name)
        print({"U": "T", "M": "F"}.get(alias, alias), name, "SHA-256 matches")


if __name__ == "__main__":
    widths()
    towers()
    period_three()
    satellite_angles()
    denominator_two()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]))
