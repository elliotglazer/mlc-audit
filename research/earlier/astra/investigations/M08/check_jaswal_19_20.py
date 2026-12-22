"""Exact combinatorial checks for the conditional deductions in Jaswal §§19–20.

These are synthetic binary words with the arithmetic preconditions of 14.1,
not a numerical construction of the corresponding dynamical rays.
"""
from fractions import Fraction as Q


def check():
    words = steps = 0
    for n in range(2, 8):
        D = 2**n
        for A in range(1, D - 2, max(1, D // 8)):
            for B in range(A + 1, D - 1, 2 * max(1, D // 8)):
                theta = Q(A, D - 1)
                angle = (2**(n - 1) * theta) % 1
                for q in range(2, 16):
                    words += 1
                    gamma = theta + Q(B - A, D**q - 1)
                    assert (D**q * gamma) % 1 == gamma
                    assert (2**(q*n-1)*gamma - angle - Q(1, 2)) % 1 == (gamma-theta) / 2
                    for d in range(1, q + 1):
                        steps += 1
                        gd = D**(q-d) * gamma % 1
                        gap = gd - theta
                        assert gap == Q(D**(q-d) * (B-A), D**q - 1)
                        assert 0 < gap < Q(1, D**(d-1))
                        if d < q:
                            assert (2**((q-d)*n-1)*gamma - angle) % 1 == gap/2
                            assert D**(q-d-1)*gamma % 1 == (A + gd) / D
                        j = d - 1
                        assert 2**(n-1) * gd % 1 == 2**((q-j)*n-1)*gamma % 1
                        m = 3
                        assert 2**((m*q+d)*n-1)*gamma % 1 == 2**(d*n-1)*gamma % 1
                        for s in (Q(-4), Q(0), Q(7, 3)):
                            assert n*(d+s)-1-(n-1) == n*(j+s)
                            assert n*((m+1)*q+s)-n*(m*q+d) == n*(q-d+s)
    print(words, "binary arithmetic inputs and", steps, "angle/depth steps passed.")


if __name__ == "__main__":
    check()
