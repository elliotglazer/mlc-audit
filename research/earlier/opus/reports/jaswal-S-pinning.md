> Status: one AI reading of sections 14 to 22 of the Jaswal satellite preprint (v2), from page images, granting sections 3 to 13. No error found; CONDITIONAL. Not peer review.

# Referee report: Sections 14-22 (Theorem 1.3, pinning)

## Verdict

**I found no error in Sections 14-22.** I looked for one line by line. The points I was asked to suspect (accumulation of errors, choice of branches, the power of m, the separation argument, the strip bound) are each handled by an argument that I could follow and in most cases rederive.

This is not a verification of Theorem 1.3. The proof is **conditional** on material outside Sections 14-22:

- Theorem 2.1, the extension of the multiplier chart by an absolute amount. Its proof is in Appendix A and in a companion preprint [Jas26b]. All uniformity in the earlier levels depends on it.
- Corollary 4.2, Lemma 5.3, Lemmas 6.2-6.9, 10.2, 11.1 and Proposition 11.3, which were granted to me.
- Appendix B.5, which I did not read.

Numerically, the ray of the 1/q sibling behaves as claimed, and better: |T - q| stays below 1.5 for all computed depths >= nq, with no visible growth in q up to 96, against the claimed q^(1/4). This supports the statement for small q. It does not test the proof, whose cutoffs are far larger.

Two warnings:

1. The limits in Section 15 converge very slowly, in the experiments roughly like 1/log(1/|mu-1|). They may only be used qualitatively. I rechecked the places where they are used and found only qualitative use.
2. All thresholds ("for large p") are ineffective. They come from compactness and normal families.

**Meaning of the marks.** CONFIRMED: I rederived the statement, taking its cited inputs as true. CONDITIONAL: the argument given is correct as far as I can see, but it needs a named result I did not check. No item is marked WRONG or REPAIRABLE.

## Statements

### Section 2 (used by the target sections)

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Thm 2.1 | 9 | CONDITIONAL | Appendix A, and [Jas26b, Thm 1.3] away from 1. Not checked. |
| Lemma 2.2 | 9 | CONDITIONAL | (a) follows from Thm 2.1 and distortion. The formula (2.1) in (b) is Prop. A.9; agrees with my numerics as a predictor of centres. |
| Lemma 2.3 | 10-11 | CONFIRMED given Lemma 5.3 | Includes 0 <= Im T <= C0 at points outside H and its parent with \|T\| > R_T. |
| Lemma 2.4 | 11 | CONFIRMED given Lemma 5.3 | T_N - N = (eta - 1)/(2 pi i) + O(\|eta - 1\|^2). |
| Lemma 2.5 | 12 | CONFIRMED | Boundary bumping. |
| Lemma 2.6 | 12 | CONDITIONAL | Milnor, Haissinsky (standard). |
| Lemma 2.7 | 12-13 | CONFIRMED given 2.1-2.6 | See the note on the strip below. |
| Lemma 2.8 | 13 | CONFIRMED given the tuning homeomorphism | Covers nests that start in a primitive copy, since the tuning map is uniformly continuous on M. |

### Section 14: angles

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Prop. 14.1 | 66-68 | CONFIRMED | Formulas (14.1), (14.2) and part (d) checked. |
| Lemma 14.2 | 68-69 | CONDITIONAL | (a), (b) on App. B.5, not read. (c) on Douady. |

### Section 15: the return as k -> infinity

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Lemma 15.1 | 70-72 | CONFIRMED | The limit polynomial P_k and the regular k-gon at the root rederived. |
| Lemma 15.2 | 72-73 | CONDITIONAL | Lemmas 6.2, 6.8, 6.9. |
| Prop. 15.3 | 73 | CONFIRMED given 15.2 | Schottky and the maximum principle. |
| Lemma 15.4, Prop. 15.5, Prop. 15.6 | 74-78 | CONFIRMED given Thm 2.1, Cor. 4.2, 15.3 | See below. |

*Convergence and uniformity.* The ratio r of consecutive edges is bounded on a disk of radius about log(1/|mu-1|), so its limit is constant. At a shortest edge it has modulus 1. It equals 1, because the sums 1 + ... + r^(a-1) stay away from 0. The critical orbit leaves every fixed chart by Montel, Picard and the monodromy g -> g - 1. The partial returns are compared through one shortest edge, so nothing accumulates over the n phases. Uniformity in the earlier levels is genuine *provided* the constants of Thm 2.1, Cor. 4.2 and Prop. 15.3 are absolute.

### Section 16: turns and transit

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Lemma 16.1 | 79 | CONFIRMED | |
| Lemma 16.2 | 80-81 | CONFIRMED | Including the argument that the constant is 1. |
| Prop. 16.3 | 81 | CONFIRMED given Cor. 4.2 | |
| Lemma 16.4, Prop. 16.5 | 82-84 | CONFIRMED given Cor. 4.2 | Maximum principle through the root. |
| Lemmas 16.6-16.8 | 84-86 | CONFIRMED | |
| Prop. 16.9 | 86-89 | CONFIRMED | Transit formula and its inverse. |

*Are o(1) errors used log^2 p times?* No. One turn changes the integral of the turn form by 1 + O(1/j^2), with an absolute constant. This needs only that the displacement in the chart is O(1/j); the slow o(1) of Section 15 does not enter. The sum over a passage is O(1/l). The o(1) terms serve only to locate points in fixed disks.

### Section 17: portrait rays

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Props. and Lemmas 17.1-17.3 | 90-94 | CONFIRMED | |
| 17.4-17.7 | 94-97 | CONDITIONAL | Prop. 11.3(b) (entry after O(log^2 p) turns), Lemma 6.5. Hypotheses match: denominators at most p, k < p. |
| 17.8-17.9 | 97-99 | CONFIRMED given 17.4-17.7 | |
| 17.10-17.14 | 99-103 | CONFIRMED given 17.7, 2.2, 2.3 | T = d(1 + o(1)) on one wake ray, -d(1 + o(1)) on the other. |

### Section 18: the horn map at the root

| Statement | Page | Mark | Remark |
|---|---|---|---|
| 18.1-18.4 | 104-107 | CONDITIONAL | 18.2(a) on Lemma 10.2(b). The rest CONFIRMED. |
| 18.5 | 107-108 | CONFIRMED given 2.4 | |
| 18.6-18.8 | 108-111 | CONFIRMED | |

*Critical values and univalence.* They do not obstruct. Inverse branches are taken off the closure of the postcritical set, and the branching steps in the linear diameter bound are counted separately. I checked the numerical constants there.

### Sections 19-20: successive returns

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Lemma 19.1 | 112-113 | CONDITIONAL | Lemmas 11.1, 6.7(a), 14.2, 17.6. |
| 19.2-19.4 | 113-115 | CONFIRMED given 19.1 | |
| Lemma 20.1 | 116-117 | CONFIRMED given Slodkowski's theorem | |
| Lemma 20.2 | 117-118 | CONFIRMED | |
| Lemma 20.3 | 118-120 | CONFIRMED | |
| Lemma 20.4 | 120-121 | CONFIRMED | |
| Lemma 20.5 | 122-123 | CONFIRMED given 19.4, 20.4 | |
| Lemma 20.6 | 123-124 | CONFIRMED | |

*Do the errors add up?* No. Every return i is compared directly with the root map by a holomorphic motion. The error for that return is at most an absolute constant, independent of i and m, and beta_i is always the true coordinate of the true orbit. No approximate orbit is iterated.

*Continuous positions and branches.* The position x_i is the unique solution in a disk of radius comparable to J, so continuity is automatic. In Lemma 20.3 the branch is fixed at one endpoint and carried along by an open-and-closed argument.

*Growth over log(2q) intervals (20.5).* The factor per interval is 1 + C*delta, with C and the number of intervals fixed before delta. The total is at most C(2q)^(1/100), and 1/100 + 3/50 < 1/10. The order of quantifiers is right.

### Section 21: area estimate and recursion

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Lemma 21.1, 21.2 | 124-127 | CONFIRMED | Minimum principle, area at most 2Y, length bound. |
| Prop. 21.3 | 127-128 | CONFIRMED | Induction with E_i = (3i^2 - 2i)R rechecked. |
| Prop. 21.5 | 128-130 | CONFIRMED given 17.11, 20.2-20.6 | |

*Is C absolute, and is the power of m harmless?* Yes to both. C_9 depends only on the absolute constants of 20.4 and 20.6. After m* = O(log^2 p) blocks the radius is at most q^(1/5) (m* + 1)^(C_9). Since p <= (q + 1)^(2/theta), this is q^(1/5) times a power of log q, hence below q^(1/4) for p large depending on theta. The additive error (m* + 1)^2 q^(1/6) is o(q^(1/5)).

*Terminal region.* The induction reaches depth (m* + 1)q, beyond C_8 U q. From there Section 17, applied to the sibling itself, gives |T - q| <= C. The two ranges overlap.

### Section 22: separation and Theorem 1.1

| Statement | Page | Mark | Remark |
|---|---|---|---|
| Prop. 22.1 | 130-132 | CONFIRMED given 2.3-2.7, 17.13, 17.14, 21.5 | |
| Theorem 1.3 | 132 | CONDITIONAL | On everything above. |
| Theorem 1.1 | 132-133 | CONDITIONAL | Also Thm 1.2, bounded and primitive cases by citation. |

*The strip.* The bound 0 <= Im T <= C0 is **not** proved on all of the copy. It is proved on the component Q, through the root, of the part of the copy where |mu - 1| <= 20/q. That is all the argument needs: if the copy left this region, a connected piece of Q would join the two vertical sides of the rectangle.

*The path.* It runs from the lower side inside H to the root of the sibling, along the sibling ray, along an equipotential to the wake ray, and then up outside the wake. Each part misses the copy. The other wake ray is excluded because it has Re T < 0 there. The Jordan argument is correct.

*Nests.* At each large record exactly one of the two hypotheses holds, so nests with infinitely many records in only one case are covered. Primitive starting copies are covered by Lemma 2.8.

## Single weakest step

**Within Sections 14-22: Lemmas 20.4-20.5 (pp. 120-123).** They control the outgoing coordinate between two returns over about log q intervals. The multiplicative loss must be below a small power of q, and the direction statement, proved by contradiction, must hold uniformly. I found it correct, but it has the least room and is where a wrong constant in an earlier lemma would do damage. Its starting point is the O(log^2 p) entry estimate imported from Lemma 11.1.

**For the theorem as a whole: Theorem 2.1 near mu = 1, with Corollary 4.2.** If either constant depended on the level, Section 15 would lose its uniformity and the proof would collapse. A further referee should go there first.

## Numerical tests (own code, double precision)

Ray of angle A^(q-1)B followed by Newton's method, 16 steps per halving of the potential; mu from continuation of the period-n cycle. d is depth divided by n.

| Prefix | q | T at d = q | T at d = q + 4 | T at d = 2q |
|---|---|---|---|---|
| 1/8 | 10 | 9.674 + 1.299i | 10.103 + 0.685i | 10.294 + 0.437i |
| 1/8 | 32 | 31.579 + 1.342i | 32.025 + 0.762i | 32.302 + 0.439i |
| 1/8 | 48 | 47.563 + 1.346i | 48.012 + 0.772i | not tabulated |
| 1/8, 1/9 | 10 | 9.763 + 1.071i | 10.110 + 0.677i | 10.279 + 0.407i |
| 1/8, 1/9 | 24 | 23.682 + 1.103i | 24.047 + 0.749i | not tabulated |
| 1/32 | 32 | 31.631 + 1.200i | 32.015 + 0.753i | 32.293 + 0.426i |
| 1/2, 1/3, 1/4 | 20 | 19.675 + 1.215i | 20.074 + 0.756i | 20.296 + 0.421i |

- For 2 <= d <= q - 4 the same ray shadows the wake ray, and |T - d| was at most 1.50. This fits T = d + O(U), with U apparently not needed.
- For d >= q - 4 the largest |T - q| was 4.66. It occurs at d = q - 4, where T is about d + O(1). It exceeds q^(1/4) for these small q; that is no contradiction, as the claim is for large p.
- Im T stayed between 0.29 and 1.95, as the strip bound requires.
- With prefixes 1/8 and 1/8,1/9 the values nearly agree, in line with uniformity in the earlier levels.
- The runs reach depth 2nq to 2.5nq. They do not test the later blocks, up to about log^2 p, where the recursion of Section 21 matters.
- Precision: at the deepest points the Newton residual in log f^N(c) was up to 3e-5. T varied smoothly, but I give no rigorous error bound.

Limits of Section 15, worst case over all indices, at mu = 1 - eps:

| Chain | eps = 1e-1 | 1e-3 | 1e-5 | 1e-9 |
|---|---|---|---|---|
| 1/256: max of \|ratio of edges - 1\| | 1.05 | 0.76 | 0.60 | 0.42 |
| 1/256: max error of the limit field V on \|x - 1/2\| = 1/2 | 2.92 | 2.08 | 1.67 | 1.24 |
| 1/8, 1/64: max of \|ratio of edges - 1\| | 1.10 | 0.72 | 0.53 | 0.36 |
| 1/8, 1/64: max error of V | 2.76 | 1.87 | 1.49 | 1.09 |

The errors decrease, but only logarithmically. V itself has size up to about 3.8 on this circle, so the asymptotic regime is not reached. This is consistent with Props. 15.5 and 15.6; it does not confirm the limits.

## What I did not check

- Appendix A (Theorem A.1, Lemma A.6, Corollary A.7, Prop. A.9) and the companion preprint [Jas26b].
- Appendix B, in particular B.5, used for Lemma 14.2.
- Sections 3-13 and Theorem 1.2, granted. I compared the statements of Cor. 4.2, Lemmas 6.5 and 11.1 and Prop. 11.3 with their use and found the hypotheses matched. For Lemmas 5.3, 6.2, 6.7-6.9 and 10.2 I relied on the way they are quoted in the target sections.
- The cited classical theorems (Slodkowski, Milnor, Douady, Haissinsky) and the cited results for the bounded and primitive cases of Theorem 1.1.
- No computation reaches the range in which the proof operates, and none tests the outgoing coordinate of Lemma 20.5 directly.
- The checking of Sections 14-22 was by hand by one reader. "Confirmed" is not a formal proof.
