"""Exact finite checks of lifted-pair bookkeeping in audit-jaswal-B.md."""
from fractions import Fraction as Q
from math import gcd


def lift_parity():
    # In the Chebyshev plane z=w+1/w, rays at q and -q co-land.
    # For 0<q<1/2 the angular interval (q,1-q) is the left side.
    # Critical 0 lies there exactly when 2*cos(2 pi q) > 0.
    checks = 0
    lines = 0
    for den in range(3, 20, 2):
        for num in range(1, (den + 1)//2):
            if gcd(num, den) != 1:
                continue
            for m in range(1, 10):
                n = 1 << m
                # Angles expressed in units of 1/(den*n).
                d = den*n
                pre = [min(num+den*k, d-num-den*k) for k in range(n)]
                assert len(set(pre)) == n
                assert all(0 < t < d//2 and 4*t != d for t in pre)
                lines += n
                for phi in [0, 7, 16, 51, 79, 99]:
                    # Auxiliary test angle phi/101, away from all endpoints.
                    x = phi*d
                    sep = sum((4*t < d) != (101*t < x < 101*(d-t))
                              for t in pre) % 2
                    y = (n*phi % 101)*den
                    marked_left = (101*num < y < 101*(den-num)) ^ bool(sep)
                    # P_{-2}^m(0) is -2 for m=1, and +2 for m>=2.
                    assert marked_left == (m == 1)
                    checks += 1
    print(f"Chebyshev parity checks {checks}, distinct lifted lines counted by case {lines}")


def periodic_word(u, d, A, B, p):
    w = 0
    for j in reversed(range(d)):
        w = (w << p) | (B if (u >> j) & 1 else A)
    return Q(w, (1 << (p*d))-1)


def satellite_rotation():
    # Periodic points of the rotation orbit with rational rotation a/q.
    # Replace each binary digit by a chosen outer block of length h.
    cases = 0
    for h, A, B in [(1,0,1),(2,1,2),(3,1,2),(3,3,4),(4,3,4)]:
        for q in range(2, 16):
            for a in range(1, q):
                if gcd(q, a) != 1:
                    continue
                words = [sum(((((j+1)*a+i)//q - (j*a+i)//q) << (q-1-j))
                             for j in range(q)) for i in range(q)]
                circle = sorted(periodic_word(w,q,A,B,h) for w in words)
                assert len(set(circle)) == q
                assert all(((1 << h)*x) % 1 == circle[(i+a)%q]
                           for i,x in enumerate(circle))
                p = h*q
                s = pow(a, -1, q)
                assert gcd(h*s, p) == h
                for i in range(q):
                    assert ((1 << (h*s))*circle[i]) % 1 == circle[(i+1)%q]
                # The inner strip pair maps to the outer with reversed order.
                lo, hi = min(zip(circle, circle[1:]),key=lambda xy: xy[1]-xy[0])
                D = 1 << p
                assert ((lo+(hi-lo)/D)*D)%1 == hi
                assert ((hi-(hi-lo)/D)*D)%1 == lo
                cases += 1
    print(f"Satellite angular classes and strip lift checks {cases}")


if __name__ == "__main__":
    lift_parity()
    satellite_rotation()
