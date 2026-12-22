> Status: second AI reading, from page images, of Lemmas 5.3, 6.9(c), 10.1 and 12.4 of the Jaswal satellite preprint (v2). All four rederived, no error; CONDITIONAL on named lemmas and on Theorem 2.1, which another reader rederived. Not peer review.

# Second reading of the satellite preprint, Sections 3-13: Lemmas 5.3, 6.9(c), 10.1, 12.4

## Verdict

I assumed one of the four lemmas was wrong and rederived all four from the page images. I did not find an error.

- **The four lemmas:** the proofs of 10.1, 5.3, 6.9(c) and 12.4 are correct **given their named inputs**. The inputs that carry weight and that I did not verify are Theorem 2.1 (which rests on Appendix A.1-A.3 and on the author's paper on nearly neutral cycles) and Lemma 7.3.
- **Section 10's induction:** it applies Lemma 10.1 inside its hypotheses, and its constants are chosen in a non-circular order.
- **Misprints:** I found none that affects the argument in Sections 3, 9, 11 or 13.
- **Scope:** this is not a verification of Sections 3-13, nor of the theorem. See "Not checked".

Marks: CONFIRMED = I rederived the step. CONDITIONAL = correct given a named result I did not verify. READ = read with no error found, not rederived.

## Lemma 10.1 (pp. 45-50): CONDITIONAL on Lemma 4.1 (from Corollary A.7), Theorem 2.1 and Lemmas 5.1, 6.1

What it says: C15 is absolute, but the bound is C15 (2+k+d/n_-)^C15 e^(C15 K). It depends on the new denominator k, on the depth in turns of the parent, and exponentially on the parent's length K. It does not depend on earlier denominators or on the level except through K.

| Step | Page | Status |
|---|---|---|
| Reduction to the basin of 0: j = n-i steps before the degree-two step keep the internal angle; paths lift isometrically and X_j lies in X | 45 | CONFIRMED |
| The landing point never collides or changes period. It has exact period ln with l >= 2, while rays landing on the parabolic cycle at the root are fixed by f^n. So the ray lands on a repelling point at the root too, and continues simply | 45-46 | CONFIRMED |
| Normal form: Q_r becomes (v-1/v)/(1+s^2), critical point at v = i | 46 | CONFIRMED |
| Limit s -> 0, both signs: g_s -> v-1/v off 0. For s<0 the error is O_k(abs(s)), not uniform in k, and uniformity is not used | 46 | CONFIRMED |
| Parabolic basin: zero hyperbolic step forces a=1, beta=0. The limit of Phi_s is unique because it fixes i and 2i | 46 | CONFIRMED |
| Lemma 10.3: same limit v_* from both sides, landing at x_s; the Jordan-curve argument excludes a point fixed by f^n | 47 | CONFIRMED |
| Side of the basin: the parent's fixed point on the circle tends to v=0 and its other preimage (the cut) to v=infinity for s<0; for s>0 the cut is the fixed point b=-1, also v=infinity. The cut formulas are right, and the same half circle around the critical point is used on both sides | 47-48 | CONFIRMED |
| Lemma 10.4(a): all constants | 48 | CONFIRMED, also numerically |
| Lemma 10.4(b): for s<0 the other k-1 marks in the critical basin tend to chi=1 and leave every compact part of it; the replaced path stays in a simply connected sector without marks | 48 | CONFIRMED |
| Lemma 10.5: dilatation 3 on half disks, cost l -> C(1+l) | 48-49 | CONFIRMED (Slodkowski, Bers-Royden cited) |
| Lemma 10.6: the change of internal radius costs O(1) | 49 | CONFIRMED |
| X-length K gives W_- -length C e^K, by injectivity radius and Koebe | 49 | CONFIRMED given 6.1(d) |
| Center of the parent to s=-s_0: O(log 2k) steps, factor k^C | 49 | CONFIRMED |
| Change of puncture set from n_- to n = k n_- points at s=-s_0: retraction to modulus 1-s_0/2, factor C s_0^(-C) = k^C | 49-50 | CONFIRMED |
| Through the root: O(log N_*) steps, N_* = k + ceil(d/n_-) + 3 | 50 | CONFIRMED given Lemma 4.1 and Theorem 2.1 |
| Multiplier 1/2 to the center of H, then retraction to admissible paths | 50 | CONFIRMED |

**Order of limits.** Only the homotopy class is taken to the limit s -> 0, for a fixed pair. The size s_2 of that neighbourhood depends on the period of the angle, so it is not uniform. This does no harm: the length is carried by holomorphic motion over disks of radius of order 1/N_*^2 about the root, and the number of steps does not involve s_2.

**Change of punctures.** The surface changes once, at s=-s_0, a definite distance from the root. From there on the n marks are z_0,...,z_(n-1), which stay distinct through the root by Lemma 4.1. No length is compared across a degeneration.

**Small internal angles.** They enter only through abs(xi^j-1) >= 4/k. No bound on nu/k is needed.

## Proposition 10.7 (pp. 50-51): CONDITIONAL on Proposition 9.5

- At depth nx' with x' >= 1+L^2/k, the depth used for the parent exceeds n(x'-1) >= n_- L^2. This is exactly the induction hypothesis. CONFIRMED.
- d >= n holds, and Lemma 10.1(c) covers a cardioid parent. CONFIRMED.
- Order of constants: C14, then D_star, then E_1, then p_star. Not circular. CONFIRMED.
- The logarithms of the bounds fall by the factor 3/4, so the total discard is C(L+log(2+x)); with 1+L^2/2 this is less than x for x >= L^2 and p large. The factor e^(C15 K) does not accumulate over levels. CONFIRMED.

## Lemma 5.3 (pp. 25-27): CONDITIONAL on Theorem 2.1, Lemma 4.1, Proposition A.9

**Where Theorem 2.1 is used:**
1. psi_H is defined and has bounded distortion on D(0,1+kappa/2) (Lemma 2.2).
2. The parent's chart is univalent on D(xi,2 kappa/k).
3. The same for satellites of H, in the lower bound for Re Z.

For a cardioid parent the explicit formula replaces it; injectivity on D(xi,2 kappa/k) holds because abs(1-xi) >= 4/k.

| Step | Status |
|---|---|
| Z = 1-mu+O(abs(1-mu)^2) near 1; for large k on all of abs(mu) <= 1+kappa/2 | CONFIRMED |
| abs(Z)^2 <= 2 log(beta) Re Z, with the right branch of the logarithm | CONFIRMED (B.3 read and checked) |
| Every cycle of exact period n_- has multiplier of modulus >= eps_V near the unit circle | CONFIRMED given Lemma 4.1 with j=2 |
| Identity for (u-1)^2 u'; maximum over cycles is upper semicontinuous; Ahlfors bound | CONFIRMED |
| Continuation across the circle by (mu_- - 1)^3; abs(Z) <= C | CONFIRMED |
| Lower bound Re Z >= c_V (1-Re mu) | CONFIRMED |
| (c) | CONFIRMED |

**The compact family** is the set of all functions Z_H on D(0,1+c_V), over all chain components H, all k and all levels. It is normal because abs(Z) <= C with C absolute; that bound comes from the previous steps, not from compactness. A limit cannot be constant because Z'(1) = -1 for every member. Re Z cannot vanish at a unit point other than 1: Hopf's lemma would make it negative just outside, where parameters of attached satellites have Re Z >= 0. Dirichlet approximation treats irrational points. At 1 the second-order coefficient is positive by the same argument with eta = e(1/r). The limit over components is taken first with r and x fixed, then r -> infinity; that order is right.

## Lemma 6.9(c) (pp. 32-33): CONDITIONAL on Lemmas 6.4, 6.7 and 6.9(a)

- Start: a part in D_a of hyperbolic length <= log 2 and deficit O(1/k), so Euclidean length O(1/k). CONFIRMED.
- E(I(u))/E(u) = I'(u)+O((kd)^-2), with abs(E) between multiples of 1/k until the modulus is below 1/2. CONFIRMED.
- kd >= a+j/C at step j, so the errors are summable and abs((I^j)') <= C. CONFIRMED.
- Sum over at most Ck steps of k/(a+j/C) is O(k log k); times O(1/k) this is O(log k). CONFIRMED.
- Inside abs(u) <= 1/2 the identity (1-r)(1-g)/(1+rg) for the deficit is exact, and the geometric sum gives O(1). CONFIRMED.
- Bounded k: the same inequality on a fixed disk. CONFIRMED.

The constant is absolute. I also checked the proofs of 6.4, 6.7 and 6.8 in outline and found no error.

## Lemma 12.4 (pp. 60-61): CONDITIONAL on Lemmas 7.3, 12.2, 4.1 and Proposition 11.3

- Number of steps: 1-abs(mu) falls by a fixed factor down to eps/16, eps = eps_F/(16 N^2), so C(1+log N). CONFIRMED.
- Large k: recapture from D_a to D_a' costs C delta^-2 a' turns, for a' < k/2. a, a', a'' are powers of T = B_delta+1+log N whose exponents do not involve N. CONFIRMED.
- The last domain misses all (l+1)n marks, by Lemma 12.2 at mu_* and the inverse inclusion in (7.4). CONFIRMED.
- Small k: contraction factor 1-c_8 delta^2/(2k) for x = c_8 delta^2/(8k); x' = c_10 x^3 suffices, since a step divides the logarithm by at most 3. CONFIRMED.
- Total: 2L^2+C sqrt(L), plus C(1+log N) steps each at most a power of T; with L^2 <= B this is T^C21. CONFIRMED.
- C21 is fixed before N. With C22 = 2 C21+10 and T <= 2B_delta, the hypothesis T^C21 <= N holds, so there is no circularity. CONFIRMED.
- All arcs used have depth at most (N+2)n and lie above the critical point, by Lemma 4.1 with j=4N. CONFIRMED.

## Main formulas compared with their later use

- **Section 3** (3.1, 3.2, Lemmas 3.4 and 3.6, Propositions 3.7 and 3.8): rederived. They are used correctly in Section 13, with m=1 for H and m=k for the parent.
- **Section 9** (9.1-9.5): the uses in Sections 10 and 11 match, including the omitted last term of (9.4) in D_1 and the loss of 2 tau+1 turns.
- **Section 11** (11.1, 11.2, Propositions 11.3 and 11.6): the uses in Section 12 match; l-h >= 2L^2 for large p.
- **Section 13**: every exponent recomputed (C_star b = 1/10; (C_star+1) theta <= 1/15; radii p^(-1/4) and p^(-1/5)). The two cases cover the hypothesis of Theorem 1.2. CONDITIONAL on Proposition 12.1.
- Cosmetic only: Lemma 11.5 states a strict bound on the angular width of the caps and its proof gives "at most" (pp. 53-54). Nothing uses strictness.

## Numerical tests (own code, folder jaswal_second_code)

These are consistency checks in ordinary arithmetic, not proofs.

1. **Lemma 10.4(a)**, 60-digit arithmetic, k from 2 to 23 plus 40 and 61: actual/claimed at most 0.32 for each inequality. A first run in double precision gave false violations from rounding at s near 1e-9; it is discarded.
2. **Lemma 5.3**, levels 1 and 2, ten angles with k from 2 to 30, circle abs(mu) = 0.99: min Re Z/(1-Re mu) between 0.74 and 0.98, max abs(Z) at most 2.22, Z(0.99)/0.01 within 0.002 of 1.
3. **Pair paths** at the centers after 1/3,1/4 (n=12), 1/2,1/30 (n=60) and 1/3,1/16 (n=48), seven internal angles each, in the metric abs(dz)/dist(z,W) (hyperbolic length is at most twice this): 2.3-4.5 at one turn, 0.5-1.2 at seven turns. No visible growth with n. In all 21 cases the internal and external halves meet at the landing point.
4. **Full arm of D_1**, same metric, k from 4 to 128, levels 1 and 2: 1.43 to 4.60, adding 0.53-0.86 per doubling of k. This agrees with C log(10k). An earlier version that cut off the tail near the vertex is superseded.

Limits: only two levels; the class was not followed numerically through the root; the depth n L^2 and the range p >= p_star were not reached; the constants are not explicit, so the tests cannot refute them.

## Not checked

- Theorem 2.1: Appendix A.1-A.3 and the cited theorem on nearly neutral cycles. Everything above depends on it.
- Lemmas 7.1-7.3, 8.1-8.3, 9.4, 12.2, Proposition 11.6, Sections 12.3-12.4 and Appendix A.4-A.7: READ, no error found, not fully rederived.
- Section 2 and Lemmas 5.1, 5.2, 6.1-6.3: READ only.
- Sections 14-22 and the primitive-copy paper: not read for this report.
- Classical citations (tuning, orbit portraits, landing of rays, holomorphic motions, Hempel's bound) were taken as stated.
