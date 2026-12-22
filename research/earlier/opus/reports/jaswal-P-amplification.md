> Status: one AI reading of Theorem 1.4 of the Jaswal primitive-copies preprint (v3). No error found; CONDITIONAL on cited inputs. Not peer review, and not a verdict on the claimed proof of local connectivity.

# Referee report: linear amplification at primitive levels (Theorem 1.4 / 3.1)

Preprint: M. Jaswal, "The size of primitive copies of the Mandelbrot set and local connectivity" (69 pp., dated 21 December 2026).
Scope: Sections 2 to 4, Appendix A, Lemma 5.1 and Proposition 5.3 (statement level). Formulas were read from page images.

## Verdict

**No error found in the proof of Theorem 1.4.** I started from the presumption that there is one. I rederived the new steps
(Lemmas 3.2 to 3.9, Propositions 3.10 and 3.11, all of Section 4) and followed the constants. None depends on p.
The proof is therefore *correct as far as I can check, conditional on a few standard inputs* listed below, most of which I also
rederived in outline. This is one careful reading, not a certification. It says nothing about Sections 6 to 10 (size of
copies, local connectivity) or about the companion papers.

Two expectations in the brief do not match the text:
- The covering lemma and the quasi-additivity law are **not used** in this part, so their hypotheses cannot be violated here.
- The argument by contradiction takes **no geometric limit**. It only uses w -> infinity along a sequence with fixed auxiliary
  constants, so there is no limit in which a count could be lost. Bounded p and unbounded p are treated alike.

## Why p disappears (my reconstruction)

1. Total error of the canonical arc diagram: O(|chi| + number of ends) = O(p).
2. With N = 8p steps the global degree is 2^(8p), but each component of the preimage of the cycle has degree at most d = 2^8.
3. Mass is lost only (i) at non-allowed segments, (ii) in walks meeting m distinct components, (iii) in long or thin walks.
   Each loss is counted per base component K_i, or per primary start, with constants depending on d, m and the cutoffs.
   Summing over p of them gives eta*p*w + O(p).
4. The surviving walks use at most 3p arcs. After at most 3p pruning rounds these arcs are aligned with the Hubbard tree.
5. After 5p further steps every aligned arc crosses at least 2^5 = 32 disjoint flags, each of width at most 2w. So each arc
   carries at most w/16, the total is at most 3pw/16, and this is less than the pw/4 that must be carried.

Step 5 is where the usual difficulty (concentration on a star or near a satellite configuration) would appear. Expansion of the
model is *not* uniform there, but the proof uses only that contraction is strict, to exclude a periodic arc. The gain "at least
2 per period" is an integer count and does not degenerate. In the satellite case the argument fails, as it must: the edge
between touching sets is periodic and its count stays 1.

## Item by item

CONFIRMED = I rederived it. CONDITIONAL = rests on a named result I did not look up.

| Item | Page | Status | Remarks |
|---|---|---|---|
| Lemma 2.1 (iterated disks, cycle) | 9 | CONFIRMED | Fiber product has one critical point, over K_1; Riemann-Hurwitz gives a disk. |
| (2.1) W(RF) = w | 10 | CONDITIONAL | On Kahn's construction of the canonical renormalization (Kahn 2006, 7.4). Consistent with the annular cover at K_0. |
| Lemma 2.2 (w/2 <= w_j <= w) | 10 | CONFIRMED | Degree 1 or 2 over at most p steps, then Schwarz-Pick twice. |
| 2.3(a),(b) | 10-11 | CONFIRMED | Lift to the universal cover. Disjointness of canonical rectangles taken as standard. |
| 2.3(c) (monotonicity under immersions) | 11 | CONFIRMED | Half-planes of harmonic measure >= 1/2 map into the corresponding half-planes, so distances drop and widths grow. |
| 2.3(d) (total defect O(p)) | 11 | CONFIRMED in outline | Long intervals: at most 6 abs(chi) oriented arcs, defect <= 2 each. Short ones: total length bounded by area of the convex core. The constant is absolute. |
| Lemma 2.3 (length-area) | 11, 56 | CONFIRMED | Multiplicities handled correctly. |
| Lemma 2.4 | 11-12 | CONFIRMED | The outer width enters only as the bound for vertical weight. |
| Theorem 2.5, Prop. A.1, Lemmas A.2-A.4 (marking) | 12, 49-54 | CONFIRMED | Uses standard facts on rays and stability of repelling landing points. Holds inside intermediate satellite and primitive copies and at the primitive root. Lemma A.3 is the point to check there, and it holds: the case s = p/r would force two closed disks to touch. |
| Lemma 2.6 | 13 | CONFIRMED | Twisting near filled holes is dealt with explicitly. |
| Lemma 2.8 | 14, 54-55 | CONFIRMED | |
| Lemma 2.9 | 15, 55 | CONFIRMED | lambda depends on P. Harmless: only strictness, and finitely many or unlimited lifts in the *model*, are used. |
| (2.2) distance >= 2^l in the pl-th lifted tree | 15, 55-56 | CONFIRMED | The paper cites Kahn Lemma 4.8. Direct proof: distance 1 after p steps means P^p maps the tree arc to itself, a periodic horizontal arc. Induction gives 2^l. |
| Lemma 3.2 | 16 | CONFIRMED | |
| Lemma 3.3 (degree <= 2^8) | 17 | CONFIRMED | Once an orbit is primary it stays primary. Before that it misses the critical component. Among 8p consecutive steps K_0 occurs 8 times. Intermediate renormalizations are irrelevant: a small set of a *larger* renormalization may be visited more often, but only the period-p set carries the critical point. |
| Lemma 3.4 | 18 | CONFIRMED | |
| Lemma 3.5 (rejected mass) | 19 | CONFIRMED | Key point: the number of possible components Y over a fixed K_i, *over all p starts*, is bounded by enumerating paths backwards. Successive cutoffs are needed and are chosen in a legitimate order. |
| Lemma 3.6 (Galois closure) | 20 | CONFIRMED | Exactly 8 critical values per K_i. Local group order bounded in terms of d. The degree of the closure cancels later. |
| Lemma 3.7 (bundles from one island) | 21-22 | CONFIRMED, using KL09b Lemma 2.1 | Topology bounded by m, d, a_m. |
| Lemma 3.8 (four disjoint buffer paths) | 22-23 | CONFIRMED | Expected intersections <= 4*kappa/10 < 1. |
| Lemma 3.9 (multiplicity <= 2de) | 23-24 | CONFIRMED, using KL09b Lemmas 2.1, 2.9, 2.11 | I checked orientation, coincidence of starting islands, and the case where the path never reaches the base. |
| Proposition 3.10 | 24 | CONFIRMED | Metric area 2pw on the base; e cancels; error O(p). |
| Proposition 3.11 | 24 | CONFIRMED | m, then a_1..a_m, then r, then c; none sees p. |
| Lemma 4.1 | 25 | CONFIRMED | Positive canonical weight supplies embedded representatives. |
| Lemma 4.2 (<= 3p rounds) | 26 | CONFIRMED | |
| Lemma 4.3 | 26 | CONFIRMED | Covers non-embedded concatenations. |
| Lemma 4.4 (alignment) | 26 | CONFIRMED in outline | The paper cites Kahn Lemmas 4.11 and 5.4. My check: landing points of iterated lifts become dense on every disk boundary while the part before the last tree point shrinks, so every sector is reached. The accesses then cut the plane into regions, one per component of the tree minus disks. |
| Section 4.4, end of proof | 26-27 | CONFIRMED | Flags map *injectively* to the base, so the width is w_j, not 2^5 w_j. Arithmetic: 0.197 < 0.218 at dilatation 1.05; 0.1875 < 0.23 at dilatation 1. |
| Lemma 5.1, Prop. 5.3 | 28-29 | CONDITIONAL | Reading is consistent; Lemma 6.4, which turns the width bound into a disjoint quadratic-like restriction, not checked. |

No item is marked REPAIRABLE, WRONG or UNRESOLVED.

## Questions raised in advance

- **Copy inside satellite or primitive copies.** No effect: the proof sees only the period-p cycle and its Hubbard tree. The
  theorem applies directly to the polynomial with the full period p, not level by level.
- **Constants depending on p.** The expansion constant of the model and the degree of the Galois closure do. The first is used
  only qualitatively; the second cancels.
- **Horizontal versus vertical.** The vertical weight is small by assumption; the contradiction comes from the horizontal
  weight alone.
- **Touching or nearly touching fixed points.** Disjointness of the sets is used in Theorem 2.5, Lemma A.3 and (2.2).
  Near-touching is not used quantitatively anywhere.
- **Small p.** There is no primitive copy of period 2, so p >= 3. The O(p) terms are dominated by w, not by p.
- **Satellite moduli tending to 0.** No conflict. The theorem gives no upper bound for the width of a satellite
  renormalization, and a satellite step breaks (2.2).
- **Earlier work.** From memory and from the preprint's own citations: Kahn's threshold depends on p through error terms
  growing with topology. Localizing the count at each component is the new ingredient, and it borrows from a 2026 theorem of
  Kahn, Kapiamba and Lyubich. I did not consult those papers.

## Numerical sanity checks (heuristic, not evidence for the proof)

- (2.2) on 115 real superstable centers, periods 3 to 10. Every primitive one has row sums >= 2 after p steps and >= 32 after
  5p; every period-doubling one fails. No mismatch.
- Relative gaps between small Julia sets at centers, with a round-disk proxy. Three families were tried:
  - primitive centers of period 3 to 11 (the list is incomplete for the larger periods);
  - primitive centers near the cusp, periods 14 to 40: gap falls from 8.5 to 7.6 and levels off;
  - the period-3 primitive copy inside the 1/q satellite, q = 2, 3, 4, 5, 8, 12, 16: gap falls from 20 to 9.4 and is
    flattening. The search returned nothing for q >= 24.

  No sign of a gap tending to 0, which would have contradicted the theorem.

## Weakest step

**Lemma 3.9 with its preparation in Sections 3.5 to 3.7** (pp. 20 to 24). It adapts the Wanderers argument to one starting
island at a time, inside a Galois closure of enormous degree. It is compressed, it leans on the rectangle lemmas of Kahn and
Lyubich, and the independence of p rests on it. I found it correct. A second specialist should check it against the original
papers, in particular that "same route" and the nesting of rectangles hold on surfaces with genus as they are used here.

Next in line: Lemma 4.4, whose proof is mostly by reference.

## Not checked

- The cited sources themselves (Kahn 2006; Kahn-Lyubich 2009; Kahn-Kapiamba-Lyubich 2026; Kahn-Lyubich 2026). Where I say
  CONFIRMED for a cited fact, I rederived the statement as quoted, not the source's wording.
- The construction of the canonical renormalization, beyond consistency with (2.1).
- The planar, nearly holomorphic case beyond following the dilatation constant: whether the pairs used later really are marked
  up to time 8p with dilatation at most 1.05.
- The measurability paragraph at the end of Appendix A.6, read in part only.
- Sections 6 to 10, Appendix B, the explicit value of c_0 in the supplement, and the companion papers.
