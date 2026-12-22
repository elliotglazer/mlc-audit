"""Exact disk certificate for the last section of jaswal-audit.md.

Python 3.8+ with standard library only. No downloads or floating-point
arithmetic. All coordinates and radii are integers in units 1/Q.
Run python check_primitive.py to verify both examples, including the
period 3009 and 96144 centers farther from the main center than the tip.
The second boundary test may take a couple of minutes. The proof relating
these finite tests to membership of a specified primitive copy is in the
audit. The code does not assume a ray lands at a proposed parameter.
"""
from math import isqrt
from fractions import Fraction

Q = 10**80
ZERO = (0, 0, 0)
ONE = (Q, 0, 0)
ROOT_RAD = Q // 10**60


def check(test, reason):
    if not test:
        raise ArithmeticError(reason)


def decimal(s):
    x = Q * Fraction(s)
    check(x.denominator == 1, "decimal input")
    return x.numerator


def mid(a):
    return a[0], a[1], 0


def neg(a):
    return -a[0], -a[1], a[2]


def add(a, b):
    return a[0]+b[0], a[1]+b[1], a[2]+b[2]


def twice(a):
    return add(a, a)


def norm(a):
    """Floor of the center norm in grid units."""
    return isqrt(a[0]**2 + a[1]**2)


def lower(a):
    return max(0, norm(a) - a[2])


def upper(a):
    return norm(a) + 1 + a[2]


def mul(a, b):
    x, y, r = a
    u, v, s = b
    # Disk error r*|center_b| + s*|center_a| + r*s. The two
    # coordinate roundings of the product cost less than two units.
    if a is b:
        err = 2*r*(norm(a)+1) + r*r
    else:
        err = r*(norm(b)+1) + s*(norm(a)+1) + r*s
    return (x*u-y*v)//Q, (x*v+y*u)//Q, (err+Q-1)//Q + 2


def orbit(c, n):
    """Each entry encloses z_j(c), its parameter derivative and
    product_{1 <= i < j} (2 z_i(c)). Entry zero has dummy product 1.
    """
    z, d, lam = ZERO, ZERO, ONE
    out = [(z,d,lam)]
    for j in range(1, n+1):
        if j > 1:
            lam = twice(mul(z, lam))
        d = add(twice(mul(z, d)), ONE)
        z = add(mul(z, z), c)
        out.append((z,d,lam))
    return out


def isolate(coords, p, tip):
    # Rouché against a linear function on a disk of radius 10^(-60).
    center = decimal(coords[0]), decimal(coords[1]), 0
    disk = center[0], center[1], ROOT_RAD
    n = 2*p if tip else p
    approx, enclosed = orbit(center,n), orbit(disk,n)
    value, deriv = approx[p][0], enclosed[p][1]
    if tip:
        value = add(value, approx[2*p][0])
        deriv = add(deriv, enclosed[2*p][1])
    # |value| + radius * sup |derivative - center_derivative|
    # is less than half of radius * |center_derivative|, where
    # center_derivative is the midpoint of the derivative enclosure.
    check(2*(upper(value)*Q + ROOT_RAD*deriv[2]) < ROOT_RAD*norm(deriv),
          ("root", p, tip))
    return disk, enclosed, approx


def certify_boundary(p, param, disks):
    """Exclude every point of the parameter circle by a finite iterate.

    A node (sector, k, m) covers i^sector * (1-u^2+2iu)/(1+u^2)
    for all u in [k/m,(k+1)/m], scaled by rho and translated by A.
    The speed before scaling is at most 2. Enclose at the midpoint
    with error rho/m plus two grid units for coordinate rounding.
    """
    a, b, rho = param

    def arc(sector, k, m):
        u, v = 2*k+1, 2*m
        x, y, den = v*v-u*u, 2*u*v, v*v+u*u
        for _ in range(sector):
            x, y = -y, x
        c = a+rho*x//den, b+rho*y//den, (rho+m-1)//m+2
        z = ZERO
        for j in range(1,32*p+1):
            z = add(mul(z,z),c)
            w = disks[j % p]
            if (z[0]-w[0])**2+(z[1]-w[1])**2 > (z[2]+w[2])**2:
                return 1, j, m
            if z[2] > Q:
                break
        # Failure to exclude implies subdivision, never acceptance.
        check(m < 2**35, ("unresolved arc", p, sector, k, m))
        l = arc(sector, 2*k, 2*m)
        r = arc(sector, 2*k+1, 2*m)
        return l[0]+r[0], max(l[1],r[1]), max(l[2],r[2])

    pieces = [arc(s,k,16) for s in range(4) for k in range(16)]
    sizes, steps, levels = zip(*pieces)
    return sum(sizes), max(steps), max(levels)


def farther_center(p, k, coords, param, disks, A, inv, ratio):
    """Certify an exact-period kp center in Y with greater radial distance.

    Stream the orbit (including the derivative over the isolating disk).
    This avoids storing almost a hundred thousand high-precision triples.
    """
    u = decimal(coords[0]), decimal(coords[1]), 0
    U = u[0], u[1], ROOT_RAD
    check(upper(add(U, neg(mid(param)))) < param[2], ("witness in B", p))
    pt, z, d = ZERO, ZERO, ZERO
    for j in range(1, k*p+1):
        pt = add(mul(pt,pt),u)
        d = add(twice(mul(z,d)),ONE)
        z = add(mul(z,z),U)
        w = disks[j % p]
        check(upper(add(z,neg(mid(w)))) < w[2], ("witness phase", p, j))
        if j < k*p:
            check(lower(z) > 0, ("early return", p, j))
    check(2*(upper(pt)*Q + ROOT_RAD*d[2]) < ROOT_RAD*norm(d),
          ("witness root", p))
    dist = mul(inv,add(U,neg(A)))
    lo, hi = lower(dist)-upper(ratio), upper(dist)-lower(ratio)
    check(lo > 0, ("farther than tip", p))
    return lo,hi


def certificate(p, a_coords, t_coords, param_radius, cap, k, witness_coords):
    A, at_a, at_mid = isolate(a_coords,p,False)
    T, at_t, _ = isolate(t_coords,p,True)
    rho = decimal(param_radius)
    C = A[0], A[1], rho
    check(ROOT_RAD < rho and upper(add(T,neg(mid(A)))) < rho, "parameters")
    z = orbit(C,p)
    # z_p' stays in a disk of radius < half the modulus of its center.
    # Hence z_p is injective on the convex parameter disk.
    check(2*z[p][1][2] < norm(z[p][1]), "one zero")

    # D_0 = D_p is the central target. Others are fixed, disjoint disks.
    V = 0,0,decimal("0.095")
    disks = [V] * (p+1)
    for j in range(p-1,0,-1):
        w = mid(at_mid[j][0])
        nxt = disks[j+1]
        b = add(add(mul(w,w),C),neg(nxt))
        B = upper(b)
        m = norm(w)
        check(m*m > Q*(B+1), ("inverse discriminant", p, j))
        r = m - isqrt(m*m - Q*(B+1))
        check(0 < r < m and r*(2*m-r) > Q*B, ("Rouche disk", p, j))
        disks[j] = w[0],w[1],r

    # Each pair has center distance > 3/2 times the sum of the radii.
    # Sort by x-r' and track overlapping horizontal projections using
    # r'=3r/2, all endpoints doubled. Check such pairs by squared distance.
    active = []
    for x,y,r in sorted(disks[:-1], key=lambda d: 2*d[0]-3*d[2]):
        active = [(u,v,s) for u,v,s in active if 2*u+3*s >= 2*x-3*r]
        for u,v,s in active:
            check(4*((x-u)**2+(y-v)**2) > 9*(r+s)**2, ("disjoint", p))
        active.append((x,y,r))

    # f_c^(-1) of the first inverse disk stays well inside V.
    check(10*Q*upper(add(disks[1],neg(C))) < 6*V[2]**2, "source margin")
    # The critical orbit follows these inverse branches throughout the
    # parameter disk. At T it traverses them also on the second turn.
    for j in range(1,p+1):
        w = disks[j]
        check(100*upper(add(z[j][0],neg(mid(w)))) < 96*w[2], ("turn", p, j))
        check(upper(add(at_t[p+j][0],neg(mid(w)))) < w[2], ("tip", p, j))
    check(lower(at_t[p][0]) > 0, "nonzero return at tip")

    # At the exact tip z_{2p} = -z_p, so z_{2p+j} = z_{p+j}
    # for j>=1. Compute the multiplier of g=f^p at z_{2p}.
    lam = twice(at_t[2*p][0])
    for j in range(1,p):
        lam = twice(mul(lam, at_t[p+j][0]))
    check(4*Q < lam[0]-lam[2] and lam[0]+lam[2] < 5*Q, "repelling")
    check(-decimal("0.18") < lam[1]-lam[2] and
          lam[1]+lam[2] < -decimal("0.16"), "nonreal")

    # P (1.1) gives 1/radius = 2 |Lambda * z_p'(a)|.
    inv = twice(mul(at_a[p][1],at_a[p][2]))
    difference = add(A,neg(T))
    ratio = mul(inv, difference)
    check(lower(inv) > 0 and lower(difference) > 0, "nondegenerate")
    # For every point of this copy the distance from a is < rho + 10^-60.
    check((rho+ROOT_RAD)*upper(inv) < Q*decimal(cap), "whole copy bound")
    gain = farther_center(p,k,witness_coords,C,disks,A,inv,ratio)
    arcs, latest, finest = certify_boundary(p,C,disks)
    return (lower(ratio), upper(ratio), lower(inv), upper(inv),
            arcs, latest, finest, lam, gain)


# Each row contains the base period, A, T, the enclosing parameter radius,
# the claimed upper bound on R, the return period k and a witness of
# exact period k*p. Each pair is (real part, imaginary part).
EXAMPLES = [
    (59,
     ("0.261716492881016984134206018354692280007504282678062548951331684006086885236",
      "0.002337453071345481634613128922159214873192812831046067890103754004663928140"),
     ("0.261710109652777022990181216337828973145564777266436686376973772461290145455",
      "0.002342396949031143234381601516953494626772155497515879713019986540369452051"),
     "0.0000080738797508936876", "4.403736", 51,
     ("0.261710109652777022990181216337828973145853758921748114290012269470254164199",
      "0.002342396949031143234381601516953494627154552607475215923826593775525034820")),
    (2003,
     ("0.250009855301084921775872689661020194183843913574147207872681684627813348990",
      "0.000000055613966940517620020888974730241126838725895284400135401108919228530"),
     ("0.250009855187970172251720938031458832632290172666908224625592773628345364504",
      "0.000000055774425274974285814662725070780265167675778512437587833040866857234"),
     "0.00000000019632072087161167", "4.413617", 48,
     ("0.250009855187970172251720938031458832632291060536013671304313578625134496189",
      "0.000000055774425274974285814662725070780265831622080046614026576501152789769")),
]


def bounds(lo, hi, digits):
    scale = 10**digits
    def show(value):
        x,y = divmod(abs(value),scale)
        return ("-" if value < 0 else "")+str(x)+"."+str(y).zfill(digits)
    return "[" + show(lo*scale//Q) + ", " + show((hi*scale+Q-1)//Q) + "]"


if __name__ == "__main__":
    for example in EXAMPLES:
        p = example[0]
        lo,hi,l,h,arcs,latest,finest,lam,gain = certificate(*example)
        # Enclosures in the report.
        cutoff = {59: "4.40373583446920", 2003: "4.41361689757910"}[p]
        check(decimal(cutoff) < lo <= hi < decimal(cutoff)+Q//10**14, "ratio")
        exponent = 36 if p == 59 else 34
        n = 3 if p == 59 else 6
        check(n*Q//10**exponent < gain[0] <= gain[1] < (n+1)*Q//10**exponent,
              ("gain over tip",p))
        print("Period", p, "passed.", arcs, "arcs. Last exit detected by step", latest)
        print("  Largest subdivision denominator", finest)
        print("  Reciprocal conformal radius in", bounds(l,h,9))
        print("  Distance / conformal radius in", bounds(lo,hi,18))
        print("  Whole normalized radius <", example[4])
        print("  Multiplier real part in", bounds(lam[0]-lam[2],lam[0]+lam[2],9))
        print("  Multiplier imaginary part in", bounds(lam[1]-lam[2],lam[1]+lam[2],9))
        print("  Center of period",p*example[5],"exceeds tip ratio by",
              bounds(gain[0]*10**exponent,gain[1]*10**exponent,8),
              "times 10^(-"+str(exponent)+")")
