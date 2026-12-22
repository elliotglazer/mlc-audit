> Edited historical extract from [the pinned note](https://github.com/elliotglazer/personal-research/blob/5afd3dbaa5273eba100a90c98eaa218a3d373ed0/projects/mandelbrot/opus/reports/jaswal-N-multiplier.md#L1-L106), lines 1–106. See the [provenance table](../../README.md).

> Status: one AI reading, from page images, of the Jaswal preprint on nearly neutral cycles (v2) and of section 2 and Appendix A of the satellite preprint (v2). The target theorems were rederived and no error found. Not peer review.

# Referee report: uniform univalent extension of the multiplier chart
Scope: M. Jaswal, "Nearly neutral cycles of unicritical polynomials" (N, all 32 pages), and "Local connectivity at unbounded denominators" (Sat), Section 2 and Appendix A only, plus Appendix B.1 and B.2 which Appendix A calls. All pages were read as page images.

## 1. Verdict
**I looked for an error and found none. For the target statements this is more than "no error found": I rederived every step of the proofs.** Theorem 1.3 of N (all d >= 2, all four parts), Theorem 1.1 of N, and Proposition A.3, Theorem A.1 and Theorem 2.1 of Sat are CONFIRMED, given standard textbook facts and the classical results listed in Section 5.

This is one reader's line-by-line check, not a formal verification. It says nothing about the rest of the satellite paper, nor about the claimed proof that the Mandelbrot set is locally connected. The radii come from compactness arguments, so no numerical value is available.

Numerics agree. Up to period 12 the smallest critical value found has modulus 3.47. In the family that attains the minimum it decreases to about 3.17 as the period grows, not to 1.

## 2. Why the usual ways to fail do not occur
* **Uniformity in the period.** The period enters only through (i) the bound on the summed cost of one new puncture, a Gauss-Bonnet area excess of exactly 2 pi (N Lemma 2.2), and (ii) the overlap number nu in the tree bound (N Lemma 6.3), which counts each point over all depths at once. Neither grows with p. The area comparison in N Prop. 4.1 uses p disjoint almost isometric copies in a surface of area at most 2 pi (2p-1), so p cancels.
* **Poles.** At the cycle the double poles are cut out by disks of radius t; the discrepancy between radii t and t/|P'(b_i)| gives exactly 2 pi log|mu| in total. At the critical value P_*Q has at most a simple pole, removed by the decay O(|z|^-3), which is where the vanishing of the derivative of the multiplier is used. Both rederived.
* **Collapse of the differential in the limit.** N Lemma 6.4 permits normalising factors tending to infinity. The limit is then a nonzero affine polynomial, and all later steps treat that case.
* **Small denominators, roots of unity.** The argument at 0 compares a constant k in [0,1] with a number of modulus 1, so it never needs a power of the limit multiplier to differ from 1. Only the limit multiplier being different from 1 is used, in N Prop. 3.5, Prop. 4.1 and Step 4 of Prop. 7.2.
* **Limits of cycles.** Loss of exact period in the limit is excluded because the multiplier stays off 1 (N Lemma 9.1). Collision of cycle points under rescaling is excluded by rescaling at a closest pair, or by the units l_i when the two smallest moduli are not comparable.
* **Univalence versus local injectivity.** Away from 1, global injectivity on the disk is a separate statement, the absence of twins (N Prop. 8.1). At 1 it is obtained by a different route: an omitted disk from the lower bound for other cycles at the centre (Sat Prop. A.8) and a normal family. The author notes explicitly that absence of critical points is not enough.
* **Behaviour at 1.** For primitive components and the main cardioid the statement at 1 is false, and is not claimed: the chart has a critical point there, so rho(delta) <= delta for the cardioid. For satellites, single-valuedness around 1 comes from the classical Prop. A.9.
* **Degree.** Constants depend on d through d log L and through the d-th roots of unity in N (4.5). d is fixed; no uniformity in d is claimed. Appendix A is for d = 2 only.

## 3. Statement by statement: N
| Statement | Page | Status |
|---|---|---|
| Lemma 2.1 (a),(b) | 6 | CONFIRMED |
| Lemma 2.1 (c) | 6 | CONDITIONAL on Hempel's bound (classical) |
| Lemma 2.2, 2.3 | 7 | CONFIRMED, constants recomputed |
| Lemma 2.4, 2.5 | 8-9 | CONFIRMED |
| Prop. 2.6 | 9-10 | CONFIRMED; the bound O(1/L) including the cost of the current step is right |
| Lemma 3.1, Prop. 3.2, Lemma 3.3, Prop. 3.4, 3.5 | 10-12 | CONFIRMED |
| Prop. 4.1 | 13-15 | CONFIRMED (uses 2.1(c)) |
| Cor. 4.2, Lemma 4.3, Prop. 4.4 | 15-17 | CONFIRMED |
| Prop. 5.1, 5.2 | 17-18 | CONFIRMED |
| Lemma 6.1, 6.2 (Levin, Epstein) | 19-20 | CONFIRMED, rederived rather than taken from the citations |
| Lemma 6.3, 6.4, 6.5 | 20-21 | CONFIRMED |
| Prop. 7.2, 7.1 | 21-24 | CONFIRMED |
| Lemma 8.2, Prop. 8.1, Theorem 1.1 | 24-25 | CONFIRMED |
| Lemma 9.1, Prop. 9.2 | 25-26 | CONFIRMED |
| **Theorem 1.3 (1)-(4)** | 2, 26-27 | **CONFIRMED**; the count of d-1 branches per component is cited (Eberlein-Mukherjee-Schleicher, Levin) |
| Theorem 1.4, Cor. 10.1 | 3, 28-29 | CONDITIONAL on Yoccoz's inequality, Milnor's and Haissinsky's facts on wakes and tuning; Cor. 10.1 also on a lemma of a third preprint I did not open. The deduction itself is correct |
| Remark 10.2 (comparison with the literature) | 29-30 | not checked |

## 4. Statement by statement: Sat
| Statement | Page | Status |
|---|---|---|
| Lemma A.2 (identity lemma) (a),(b),(c) | 135-142 | CONFIRMED |
| **Prop. A.3** (multiplier near 1 not stationary) | 143-150 | **CONFIRMED** |
| Corollary after A.3 (question of Belova-Gorbovickis) | 150 | CONFIRMED given N Theorem 1.3 and Milnor Lemma 5.2 |
| Lemma A.4 | 145 | CONFIRMED |
| Lemma A.5, Lemma A.6 (a) for cycles off the critical orbit, (c) | 151-153 | CONFIRMED |
| Lemma A.6 (a) for cycles in the critical orbit, (b) | 153-154 | read, no error found; not needed for Theorem A.1 |
| Cor. A.7, Prop. A.8 | 154-155 | CONFIRMED (A.8 uses only the parts confirmed above) |
| Prop. A.9 | 155-156 | CONFIRMED; classical |
| **Theorem A.1** | 133, 156-157 | **CONFIRMED** |
| **Theorem 2.1**, Lemma 2.2 | 9 | **CONFIRMED** |
| Lemma 2.3, 2.4 | 10-11 | CONDITIONAL on Lemma 5.3 of Sat (not checked) and Milnor Cor. 9.2 |
| Lemma 2.5 | 12 | CONFIRMED |
| Lemma 2.6, 2.7, 2.8 | 12-13 | CONDITIONAL on facts on wakes and tuning, Prop. 3.1 of Sat, and (for 2.7(b)) Lemma 2.3 |

Details for Prop. A.3, which carries the weight at multiplier 1. I rederived: the identity (A.12); the exclusion of incomparable smallest moduli with the renormalised differential (1-mu)Q; convergence of the return to the identity near 0; the variational identity (A.18) and both contradictions that give a displacement of order |mu-1|; the sign in (A.20); cancellation of the poles of 2v'Q+vQ'; the area inequality (A.22); its consequence v^2 Q = 1 for a finite set of marks and for the integers; the list of the two remaining models (A.24), (A.25); and the final argument-principle count. In that count the winding of Q along the inner polygon is -4 pi, which forces a pole where there is none; in the other case the polynomial f^p(z)-z would have negative winding. Both contradictions are correct, including the orientation and the vertex corrections.

Circularity: Theorem 2.1 uses only N and Appendix A. Appendix A uses from Section 2 only the elementary facts of Section 2.6. Lemmas 2.3-2.7 use the later Lemma 5.3; a text search of Sections 3-5 finds there only Theorem 2.1, Lemma 2.2 and Section 2.6 from Section 2, so I see no circle.

## 5. External facts used
Montel, Hurwitz, Koebe, Picard, Schwarz-Pick, Harnack, Gauss-Bonnet; Hempel's lower bound for the metric of the twice punctured plane; the degree and ramification of the multiplier on a component; Milnor's Lemma 5.2 on the curve of cycles; at most one non-repelling cycle.

## 6. The single weakest step
None is wrong. The step on which most depends and which has the least slack is **Sat Prop. A.3, p. 149-150**, from (A.27) to the polygon argument. It needs convergence in the coordinates of *every* point of the cycle, uniformly along the cycle, since the number of polygon edges tends to infinity. That uniformity rests on Lemma A.2(b),(c) and on the bounded overlap in Lemma A.4. I checked it and it holds; a second referee should start there. In N the corresponding place is Prop. 4.1, Steps 3-5 (p. 13-15).

## 7. Presentation points (no effect on the results)
* N p. 22, Step 2: that I maps the punctured disk off the limit set E uses that I is injective and fixes 0; worth a clause.
* Sat p. 142: "in the same way" for the index p-m hides a short distortion argument through the coordinate at b_{p-m}.
* Sat p. 149: after replacing j by p-j the pair is closest only up to a factor 1+o(1). Harmless.
* Both papers would benefit from saying that the radii are ineffective in the main theorem statements.

## 8. Numerical tests (own code, double precision, d = 2)
**Critical values of the continued multiplier.** From every component of period n the attracting cycle was continued radially to modulus 7 in 24 directions (16 for n = 11, 12), with a Newton search for zeros of the derivative of the multiplier from several points of each ray. Critical values of modulus at most 12 were then continued back to the two components whose charts meet there.

| n | components | satellites | critical points found | smallest modulus | distance to unit circle |
|---|---|---|---|---|---|
| 3 | 3 | 2 | 2 | 7.384 | 6.384 |
| 4 | 6 | 3 | 6 | 5.841 | 4.841 |
| 5 | 15 | 4 | 20 | 4.942 | 3.942 |
| 6 | 27 | 7 | 38 | 4.416 | 3.416 |
| 7 | 63 | 6 | 102 | 4.087 | 3.087 |
| 8 | 120 | 12 | 198 | 3.869 | 2.869 |
| 9 | 252 | 12 | 436 | 3.718 | 2.718 |
| 10 | 495 | 23 | 864 | 3.610 | 2.610 |
| 11 | 1023 | 10 | 1840 | 3.529 | 2.529 |
| 12 | 2010 | 50 | 3494 | 3.469 | 2.469 |

The values at n = 3 and n = 10 agree with the published ones quoted in N. In every period the minimum is reached both from a satellite and from a primitive component, since the critical value joins the two charts. The closest critical value to the point 1 is at distance 3.82 for n = 12. Some continuation paths failed (5180 in all at n = 12), so the lists of critical points are not proved complete.

**Trend.** There is a decrease with the period, so I followed it. For n = 5 to 11, in the odd periods where I compared them, the minimum is attained at the satellite 1/n of the main cardioid. Along that family: 3.421 (n = 13), 3.310 (17), 3.230 (25), 3.206 (31), 3.189 (41). Fitting a term in 1/n^2 gives a limit near 3.17. For the satellites with angle near 1/2 the values also decrease, to 3.442 at n = 41. Nothing approaches 1.

**Univalence.** For components in the closed upper half-plane, periods 2 to 9, the images of circles about 1 (satellites), -1 and i were tested for self-crossings with radii in steps of 0.1. No crossing was found up to radius 2.5 about 1 for satellites, 1.9 about -1 and 1.4 about i. These are limits of the test, set by the point 1 in the last two cases. Failed runs: 0 up to n = 5, then 1, 2, 15, 67 for n = 6 to 9.

**Other cycles of the same period** (tests Theorem 1.1 of N and Prop. A.8 of Sat). All periodic points were computed for up to about 57 components per period, n = 3 to 9. Smallest modulus of the multiplier of another n-cycle: at centres 1.96, 1.97, 1.98, 1.95, 1.95, 1.95, 1.95; at multiplier -1 between 2.80 and 2.90; at i from 2.20 down to 2.04; at exp(i pi/6) from 1.246 down to 1.207. The last figure should be small, since the bound must degenerate at 1; for the cardioid it is 1.239. No sign of decay to 1.

Numerics of this kind cannot prove uniformity. They show only that no counterexample occurs in this range.

## 9. Not checked
* Sections 3-22 of Sat, in particular Lemma 5.3 (which Lemmas 2.3 and 2.4 need) and Prop. 3.1; Appendix B.3-B.5; the other preprints of the series.
* The cited literature itself, and the historical and priority claims.
* Numerics for d >= 3; interval arithmetic; completeness of the lists of critical points.
