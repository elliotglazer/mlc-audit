> Status: one AI reading of the deduction of Theorems 1.1 and 1.3, Corollary 1.2 and the appendices of the Jaswal primitive-copies preprint (v3), granting its Theorems 1.4 and 3.1. No error found; CONDITIONAL. Not peer review.

# Referee report: from linear amplification to the size of primitive copies

Preprint: M. Jaswal, "The size of primitive copies of the Mandelbrot set and local connectivity" (dated December 21, 2026).
Scope: everything deduced from Theorem 1.4, i.e. Sections 5-10 and Appendices A and B. Pages were read as images, not from the text extraction.

## 1. Verdict

**I looked for an error in the deduction and found none.** The passage from amplification to Theorem 1.1 is a real argument, and I rederived most of it line by line.

This does not verify Theorem 1.1. Three things stand between the two:

1. **Granting Theorem 1.4 is not enough.** Theorem 1.1 uses **Theorem 3.1** (p. 16), the version for planar pairs that are only nearly holomorphic (dilatation at most 1.05 up to time 8p). It is stronger than 1.4 and does not follow from it. Theorem 1.3 needs only 1.4. I followed the dilatation constant through Sections 2-4 and found no loss, but I did not referee the walk/Galois argument those sections share with 1.4. **The referee of 1.4 should be told that 3.1 is the statement to certify.**
2. Lyubich's lamination of the space of quadratic-like maps by hybrid classes [Lyu99] is used in an essential way (Section 8.2).
3. Appendix B rests on Inou-Kiwi [IK12] and Schleicher [Sch04].

I did not open the cited sources, so I have not checked that the quoted numbers say what is claimed.

"CONFIRMED" below means I rederived the step, given the statements before it. "CONDITIONAL" names what is taken on trust. Nothing is marked WRONG or UNRESOLVED.

## 2. Status of each statement

| Statement | Page | Status |
|---|---|---|
| Formula (1.1), Lemma 10.2 | 2, 47-48 | CONFIRMED, by hand and numerically |
| Lemma 2.2 (local widths along the cycle) | 10 | CONFIRMED |
| Theorem 3.1 (nearly holomorphic amplification) | 16-27 | CONDITIONAL on the common proof with 1.4; dilatation bookkeeping checked |
| Lemma 5.1, Remark 5.2 (disjoint small Julia sets) | 28 | CONDITIONAL on standard tuning theory; logic CONFIRMED, root included |
| Proposition 5.3, **Theorem 1.3** | 29 | CONDITIONAL on 1.4 only; deduction CONFIRMED |
| Corollaries 1.5, 1.6 | 30-31 | CONDITIONAL on [McM94, 9.4, 10.7] and [Lyu, 45.19]; Lemma 5.4 CONFIRMED |
| Lemmas 6.2, 6.4, 6.5 | 32-34 | CONFIRMED |
| Lemma 6.3, Proposition 6.1 | 32-35 | CONDITIONAL on 3.1; deduction CONFIRMED |
| Lemmas 7.1, 7.3 (path classes, contraction) | 35-37 | CONFIRMED |
| Lemma 7.2 | 35-36 | CONFIRMED, given A.4 |
| Proposition 7.4, Lemma 7.5 (changed map, marking) | 37-40 | CONFIRMED, given 6.1 |
| (8.1), (8.2) | 41 | CONFIRMED |
| Lemma 8.1 (compactness) | 41 | CONDITIONAL on continuity of straightening in degree two; the rest CONFIRMED |
| Section 8.2 (the equation of a class) | 42 | CONDITIONAL on [Lyu99, Lemma 4.17] |
| Lemma 8.2 | 42 | CONFIRMED, given 8.2's equation |
| Lemma 8.3 | 43 | CONFIRMED |
| Lemma 8.4: the zero is tau(y) | 44 | CONFIRMED, given standard tuning theory |
| Lemma 8.4: the zero is simple | 44 | Cited there; I give a second proof in 3.5, given the lamination |
| Proposition 8.5, (8.3), finite cover | 44-45 | CONFIRMED, given the above |
| Proposition 9.1, Corollary 9.2 | 45-47 | CONFIRMED, given Section 8 |
| Lemma 10.1, **Theorem 1.1** | 47-48 | CONDITIONAL on 3.1 and [Lyu99]; deduction CONFIRMED |
| Area sum and decay | 48 | CONFIRMED, given the inclusion |
| **Corollary 1.2** | 48-49 | CONDITIONAL on 1.1 and Lemma B.16; area part needs only 1.1 |
| Appendix A.1-A.4 (Lemmas A.2-A.4, Prop. A.1) | 49-54 | Read closely, no error found; A.3, A.4 and the homotopy in A.1 CONFIRMED |
| Appendix A.5 | 54-56 | Lemmas 2.8, 2.9 CONFIRMED; (2.2) CONDITIONAL on [Kah06, Lemma 4.8] |
| Appendix A.6 | 56-57 | Length-area part CONFIRMED; Borel details read, not rederived |
| Lemmas B.2, B.3 | 59 | CONDITIONAL on [Sch04]; deduction CONFIRMED |
| Lemma B.4 | 60 | CONDITIONAL on [IK12]; no error found |
| Lemmas B.6, B.7, Prop. B.8, Lemmas B.10, B.12 | 61-64 | CONFIRMED, given the cited landing theorems |
| Lemmas B.5, B.13, Proposition B.11 | 60-66 | CONDITIONAL on [IK12, Cor. 4.11, Lemma 5.13, Theorem B] |
| Proposition B.15, Lemma B.16 | 66 | CONDITIONAL on B.11 and [Sch04, Prop. 3.5]; deduction CONFIRMED |

## 3. The points where an error was expected

**3.1 Leaving the copy (Sections 6-8).** Outside N the small Julia set may be disconnected, so 1.4 says nothing about f_c. The paper does not extend the bound by continuity. It argues only where the equation Psi_i(R_c) is small:

- There the return is close to a germ g of class y with connected Julia set.
- f_c is precomposed with a diffeomorphism phi supported within a small multiple of diam K_0 of K_0, making the return exactly conjugate to g.
- Theorem 3.1 is applied to the new map F, and the disks are handed back to f_c.

The hand-back is sound. V' contains the support of phi, so phi(V') = V'. The sets F^i(V'), 0 < i < p, miss V and hence the support. So f_c^i(V') = F^i(V'), and the return of f_c itself is proper of degree two on V'.

**3.2 "Nearly holomorphic".** The danger is dilatation accumulating over 8p iterates. It does not: after a visit to E_j an orbit misses E_j for the next p-1 steps, so at most eight of the first 8p points meet the support. The dilatation is at most K(phi)^8, which tends to 1. The final numerical margin (p. 27) is 0.197 < 0.218 at dilatation 1.05, which I recomputed.

**3.3 Which copy?** A zero of Psi_i could belong to a different copy of period p. This is excluded by the homotopy class of a path from 0 to f_c^p(0) avoiding the other critical orbit points, and by a Thurston contraction showing that distinct centers lie in distinct components. I rederived the push-forward formula, the equality case and the homotopy between a path of tuples and its lift. All correct, including p = 3.

**3.4 Compactness.** The space is pairs of Riemann maps (psi, phi) in the coordinate where the second coefficient is 1, with locally uniform convergence.

- *No degeneration of scale.* The bound b/D^2 <= diam(AK_0) <= D/b^2 follows from (8.1). The source stays in phi(D_theta) with theta < 1 absolute.
- *No escape from a chart.* The bound at a chart's edge does not come from the maximum principle alone. A large value at the edge is beaten in another chart by the weights, and an interior maximum is excluded by strict subharmonicity. I checked the inequality u_l - u_i > 2 beta - log M_* > 0 and the order of choices (charts, then M_*, then beta).
- *Is the limit a nonconstant family?* No limiting one-parameter family is taken, so the question does not arise. What is needed is a zero of exact order one at each fixed copy, plus Lemma 8.2 at the limit.
- *y = 0 is excluded* because the normalisation by the critical value fails there. The disk |y| < 1/8 is recovered at the end from its boundary circle. Correct.

**3.5 Queer components and simplicity of the zero.** Density of hyperbolicity is not assumed, openly or tacitly, as far as I can see. Simplicity is cited from [Lyu99, Theorem 4.11, Lemma 5.3]. It can be had another way, given the lamination and that tau is a homeomorphism:

- Let k(y) be the order of the zero of c -> Psi_y(R_c) at tau(y).
- Leaves of nearby classes y' converge to the leaf of y, so by Hurwitz the equation of y' has k(y) zeros near tau(y), counted with multiplicity.
- Each such zero is a parameter of class y' in N, so it is tau(y'). Hence k(y') = k(y), and k is locally constant on M.
- M is connected, and at y = 0 the equation is B(c) = 0, which is simple because B'(a) = rho'(a)/2 is nonzero. So k = 1 everywhere, queer components included.

**3.6 Multiplier versus critical value.** rho'(a) = 2B'(a) is an identity at the center only, and it is used only there, in Schwarz's lemma for B/L on Omega. No comparison away from the center is made or needed.

**3.7 Dependence on the period or on satellite levels.** None found. The estimate is applied once to f_c on a fixed disk with the full period p, not level by level. L, theta, b, D_* come from 6.1; the finite cover of M minus a disk comes from Corollary 9.2; none sees p or the word of N. The numerics in Section 4 agree.

**3.8 Area and decay.** Distinct copies have disjoint main components, so the disks D(a, r/4) are disjoint. The sum of r^2 is at most 64, and the geometric decay follows as written. Borel-Cantelli gives zero area without any fiber theory.

**3.9 Circularity in Appendix B.** None found. The fiber of a parameter with all cycles repelling is identified with its connected component in the set of such parameters. The rational lamination is constant on it, and membership in a copy is read from the lamination. Local connectivity is used only for Julia sets of centers and Misiurewicz maps, where it is classical. Roots (tau(1/4)) and points where a ray hits the critical point are removed as a finite set that does not disconnect M (Lemma B.10). The satellite case is covered, since Definition B.1 allows touching at beta-points.

## 4. Numerical check of (1.1)

Own code, double precision. The multiplier derivative was found by solving f^p(z) = z, (f^p)'(z) = rho for c at rho = +-0.001 and +-0.001i, without using (1.1).

| Center | Period | 1/r from (1.1) | Relative difference | Distance from a to tau(-2), in units of r |
|---|---|---|---|---|
| -1.75487767 | 3 | 105.067 | 3e-14 | 3.725 |
| -0.15652017 + 1.03224711i | 4 | 235.77 | 1e-12 | 3.786 |
| -1.94079981 | 4 | 2016.89 | 3e-11 | 3.958 |

- The preprint's numbers 105.07, -1.79033 and 3.72 are reproduced (tip at -1.7903275).
- Over the centers found for periods 3 to 9 (all of them, except one missed in period 9) the formula agrees to 1.3e-5 or better. The worst cases are the smallest components, where rounding dominates.
- At primitive centers of periods 3 to 9 the tip ratio lies between 3.71 and 4.17. This scan followed the tip less carefully than the test below, so treat it as indicative.

**Stress test for dependence on satellite levels:** the period-three real copy tuned into the 1/q satellite of the main cardioid, followed by continuation.

| q | 2 | 3 | 5 | 8 | 16 | 32 | 48 |
|---|---|---|---|---|---|---|---|
| period | 6 | 9 | 15 | 24 | 48 | 96 | 144 |
| tip ratio | 3.708 | 3.712 | 3.730 | 3.753 | 3.769 | 3.772 | 3.772 |

The ratio levels off, as Theorem 1.1 predicts. This supports the theorem but tests only one point of each copy.

A first attempt at this table found wrong centers, because the linear prediction is poor in satellite copies. Those values were discarded.

## 5. The single weakest step

**Theorem 3.1 as applied in Lemma 6.3, reached through Propositions 7.4 and 8.5.** All control outside the copy goes through it. If the amplification proof used exact holomorphy anywhere unnoticed, 1.3 would survive and 1.1 and 1.2 would fall. Within the deduction proper, the next most exposed point is Section 8.2: that near any g of class y the class is one analytic graph in a Banach slice, uniformly enough that no other leaf of class y comes near.

## 6. Suggestions (none affects correctness)

- State in the introduction that Theorem 1.1 depends on 3.1 and not on 1.4.
- Include a proof that the zero in Lemma 8.4 is simple, for example the one in 3.5, instead of relying on two citations.
- State the exact form of [Lyu99, Lemma 4.17] that is used; the text cites the lemma "and its proof".

## 7. Not checked

- The proof of 1.4/3.1 in Sections 3-4, beyond following the dilatation constant.
- Any cited source, including whether theorem numbers match: [Lyu99], [Kah06], [KL09b], [KKL26], [KL26], [IK12], [Sch99], [Sch04], [DL26], [McM94], [GM93], [Lyu].
- The supplement on explicit constants, the companion papers, and the claims about them in the introduction.
- The history and priority claims.
- Theorem 1.1 numerically beyond the tip tau(-2): the full diameter of a copy was not computed.
