> Status: second AI reading of sections 3 and 4 of the Jaswal primitive-copies preprint (v3): Lemmas 3.9 and 4.4 rederived, Theorem 3.1 included. No error found; CONDITIONAL on three imported statements. Not peer review.

# Second referee report on the counting in "The size of primitive copies of the Mandelbrot set and local connectivity" (M. Jaswal, preprint)

Scope: Sections 2 to 4 (Theorems 1.4 and 3.1), Appendix A as far as they use it, and the hypotheses of Theorem 3.1 where it is applied (Lemma 6.3, Propositions 7.4 and 8.5).

## Verdict

I looked for an error in Lemma 3.9 and Lemma 4.4 and did not find one. I rederived both. Lemma 3.9 rests on elementary rectangle lemmas of Kahn-Lyubich, "The quasi-additivity law" (KL09b), whose statements I compared with an HTML version. Lemma 4.4 is topological and I give the full argument below.

- **The constants do not depend on p.** Every constant depends only on d = 2^8, m, eta and the cutoffs. The period enters only as a factor p in counts and additive errors.
- **Theorem 3.1 also holds up for dilatation at most 1.05.** I found no step in Sections 3 and 4 that uses holomorphy of the inclusion. The loss is one factor kappa per comparison, not one per iterate. The final inequality would survive up to about kappa = 1.10.
- **The pairs built in Proposition 7.4 meet the hypotheses of Theorem 3.1**, and Proposition 8.5 supplies what Proposition 7.4 needs.
- **No counterexample.** Stars, near-1/q copies, nested satellites and long real itineraries all respect the bounds.

This is a verification of the counting and alignment, conditional on the imported statements listed under "Conditional on". It is not a verification of the whole paper.

## Constants, in order of choice

| Constant | Value or choice | Depends on |
|---|---|---|
| N, d | 8p, 2^8 | d absolute |
| eta | 1/200 | absolute |
| m | at least 5d/eta | d, eta |
| a_1 >= ... >= a_m | 7 d M_s a_s <= eta/m, with M_s = sum over k<s of (2d/a_{s-1})^k | d, eta, m |
| d_* | (d!)^((d!)^8) | d |
| C(m,d,a_m) | number of bundles from one island | m, d, a_m |
| C_1, r, C', c = eta/C' | long walks and light walks | d, m, a_m, eta |
| epsilon (smoothing) | after the map is fixed | the map; enters no final constant |
| e = deg(varpi) | may be astronomically large in p | cancels exactly |

m is chosen before the cutoffs and the cutoffs do not feed back into m. There is no circularity.

## Section 2 and Appendix A

- **Lemma 2.1, Lemma 2.2 (pp. 9-10): CONFIRMED.** w/(2 kappa) <= w_j <= kappa w. Only one factor kappa appears, because the dilatation is that of the whole iterate.
- **2.3(a), (b) (p. 11): CONFIRMED** from the universal cover. Pairwise disjointness of the canonical rectangles: **CONDITIONAL** on Kahn I, Lemma 2.3.
- **2.3(c) (p. 11): CONFIRMED.** In the holomorphic case harmonic measure gives nested half-planes, hence shorter distance and larger width. In the quasiregular case max(a,2) <= kappa max(a'',2).
- **2.3(d) (p. 11): CONDITIONAL** on Kahn-Lyubich IV, Theorem 3.9. As described in the HTML version, the error there is an absolute constant times |chi|, which is what is needed. This is the only source of the O(p) in Lemma 2.4.
- **Lemma 2.3 (pp. 11, 56), Lemma 2.4 (p. 11): CONFIRMED**, the second given 2.3(d).
- **Theorem 2.5, Lemma 2.6 (pp. 12-14, 49-54):** the derivation from Proposition A.1 and the lifting argument are CONFIRMED. Lemma A.3 and the ray graph (A.3, A.4) I read and found no error, but did not rederive in full.
- **Lemma 2.8, (2.2) (pp. 14-15, 54-56): CONFIRMED**, and tested by computer (below).

## Section 3

**Lemma 3.2 (p. 16): CONFIRMED.** A path from E lifts to the strip and ends at an interval J. Different oriented classes give disjoint intervals on a circle of length a. The density 1 over the 1-neighbourhood of the complement gives a - sum u_j + 2r.

**Lemma 3.3 (p. 17): CONFIRMED.** Times at which a component is primary form a final segment, so the critical component is met at most 8 times.

**Lemma 3.5 (p. 19): CONFIRMED.** This is the first place where uniformity in p could fail.
- Fix B_i and count backwards. At each B_j at most 2/a_{s-1} oriented arcs of weight at least a_{s-1} w end, because the weights there sum to at most kappa w.
- Over the initial end there is exactly one primary disk, and each arc has at most d lifts. So at most M_s disks Y lie over B_i, summed over all p starts.
- Rejected mass at level s is at most kappa d M_s (O(p) + W_out + 6 p a_s w).
- Dispersed weight does no harm: there are at most 3p horizontal arcs in all, so arcs below a_s w carry at most 3 p a_s w together, whatever the valence.

**Lemma 3.6 (p. 20): CONFIRMED.** Exactly eight indices k < 8p give a critical value in a given B_i. The local monodromy group acts on orbits of length at most d, so it embeds in a product of at most (d!)^8 symmetric groups. In the regular action the degree of an island is the order of that group.

**Lemma 3.7 (pp. 21-22): CONFIRMED.** The ball of radius m has bounded size because the degree is at most 2 d_*/a_m. The bound 6g + 4b + 3n_0 - 6 follows from Euler's formula. Classes different in the full surface stay different in the subsurface, which is the direction needed.

**Lemma 3.8 (p. 22): CONFIRMED.** Expected crossings are at most 10 kappa for a pair of buffers of mass 10, so each of four pairs meets with probability at most kappa/10, and 4 kappa/10 < 1.

**Lemma 3.9 (pp. 23-24): CONFIRMED**, given KL09b Lemmas 2.1, 2.9 and 2.11. Statement: for every k <= m and every y in Z, at most 2de points of G^{-1}(y) lie on k-th terminal segments of flanked paths. Steps:

1. *Flanking.* A flanked path is vertical in the big rectangle P_k of any two opposite buffer leaves. Its last segment ends on the common roof of P_k and Q_k, cannot cross the sides, and can stop only at the base of Q_k. So it lies in Q_k. This needs the shared roof (condition (d), p. 20), which the forbidden points secure.
2. *Overlap.* Move all points over y to one x by deck maps. Choose four disjoint buffer paths (Lemma 3.8). Two little rectangles through x overlap, their vertical sides are disjoint and their horizontal sides lie on the boundary of Sigma°. So a side of one lies in the other and crosses it from base to roof. Hence the unoriented classes agree. No deck map reverses an arc, so equal oriented projection gives equal oriented class.
3. *Same start.* Trace the found path C' back from its k-th hit. It can leave P_k only through the base on the boundary of R.
   - If it never does, its start is one of I_1,...,I_{k-1}, and only k-1 islands remain for k hits.
   - If it does, then after its last visit to R it meets I_1,...,I_{k-1} before I_k. If its start were not R, either it returns to its start, which the trimming excludes, or it has already met k islands before I_k.
   - So its start is R.
4. *Count.* For each of two directions there is one translated start R_x. A deck map sigma with sigma^{-1}(R_x) a starting island is determined by sigma^{-1}(t). That point lies in islands of total degree d·e over B_i. So there are at most de maps per direction.

Period p does not enter: over each B_i there is exactly one primary disk.

**Proposition 3.10 (p. 24): CONFIRMED.** Base metric of area at most 2pw; upstairs area at most m·2de·2pw; length at least m. This gives 4 kappa d e p w/m, then division by e. Buffers cost 20 C e p upstairs, that is O(p).

**Proposition 3.11 (p. 24): CONFIRMED.** Four losses of eta p w each.

## Section 4

**4.1, Lemma 4.1 (p. 25): CONFIRMED.** All time-t arcs lie in the same diagram S. The weight of a time-t class is at least cw/(1.1 kappa) - 2, which exceeds cw/(2 kappa) for large w.

**Lemma 4.2 (p. 26): CONFIRMED.** A decreasing sequence of subsets of a set with at most 3p elements stabilizes within 3p rounds.

**Lemma 4.3 (p. 26): CONFIRMED.** Embeddedness is not needed. Geodesics realize the minimal intersection number even among non-embedded representatives.

**Lemma 4.4 (p. 26): CONFIRMED.** The text argues by reference. The full argument:

1. S_{k0} is a set of disjoint arcs. The unbounded complementary region touches D, which gives a vertical arc gamma_0 disjoint from all of S_{k0}.
2. If gamma is disjoint from S_{k0}, a lift gamma' landing on D is disjoint from all lifts of S_{k0}, hence from S_{k0} by Lemmas 4.2 and 4.3. So all iterated lifts are disjoint from S_{k0}.
3. Lifts shrink by a factor lambda < 1 that depends on P and on the size of gamma_0. **This factor may depend on p, and that does no harm.** The number of lifts used here is unlimited and is not charged to the 8p iterates.
4. Small size forces the arc off T. So the lifts end in sectors of T at the disks. D_1 is an endpoint of T and has one sector. Its two lifts fill the sectors at D_0. Lifting along D_{p-1},...,D_1 reaches every sector at every D_j, because each T-sector is a union of sectors of P^{-1}(T).
5. Cut the plane minus D along one arc per sector. Each region meets each D_j in at most one interval and contains exactly one component of T \ D. A nontrivial horizontal arc in such a region is therefore aligned.

Disjointness of the closed disks D_j (primitivity) is used in the expansion. High valence and nested satellites play no role.

**4.4, end of the proof (pp. 26-27): CONFIRMED.** At most 4/c classes are used in a flag. Metric area per flag is at most 1.1(kappa^2 w + 9/c) + 1 <= 2w. Mass per arc is at most 2 kappa w/q <= kappa w/16. Then 3 kappa/16 = 0.197 < 1/(4 kappa) - 1/50 = 0.218 at kappa = 1.05. The inequality fails only at kappa of about 1.103.

## Theorem 3.1 for non-holomorphic pairs

| Step | Survives? | Reason |
|---|---|---|
| Structure on U_n | yes | sigma_n is pulled back by f^n, so f^t and g are holomorphic by definition; only the immersion iota_n is quasiregular |
| Local widths (2.2) | yes, one factor kappa | f^t is a covering for sigma_t |
| Canonical weights, 2.3(d), 2.4 | yes | applied only to U \ K with its ordinary structure |
| Lifting of diagrams | yes, no loss | f^t is a holomorphic covering for sigma |
| Pushing by iota_{N-t} (4.1) | yes, one factor kappa | dilatation is controlled for all n <= 8p |
| Galois closure, deck group | yes, no loss | G is holomorphic to U with ordinary structure; deck maps are conformal for G^*; iota composed with varpi is kappa-quasiregular |
| Lemma 3.8 | yes | probability kappa/10 per pair; would survive kappa < 2.5 |
| Lemma 3.9 | yes, no loss | purely topological after 3.8 |
| Alignment (4.3, 4.4) | yes, no loss | takes place in the model P |
| Return only quasiregular near the central set | allowed | what counts is the dilatation of f^n for n <= 8p, not of each step |

The hypothesis "holomorphic near K" is stated, but I found no step of Sections 3 and 4 that uses it. It is harmless.

**Lemma 6.3 (p. 33): CONFIRMED.** The annulus between radii 5 and 8 separates the cycle from the boundary, by (a). The rest of the hypotheses are (a) and (b).

**Proposition 7.4 (pp. 37-38): CONFIRMED** as to hypotheses.
- *Dilatation up to 8p:* the support of phi_j lies in E_j, and f^i(E_j) misses E_j for 0 < i < p. Two visits are at least p apart, so at most 8 of 8p orbit points lie in the support. The dilatation is at most K(phi_j)^8, which tends to 1 uniformly in p.
- *Cycle:* K_0 is symmetric, so F^{-1}(K_1) = K_0 with degree two. The K_i lie in disjoint sets, and F is holomorphic near them.
- *Compact containment and position:* |z|^2 < 12 up to o(1), so the preimage of the 8-disk and the cycle lie in the 5-disk.
- *Order of constants:* b is absolute and fixed before j tends to infinity. No circularity.
- *Marking:* Lemma 7.5 (pp. 39-40) CONFIRMED. The Alexander trick applies because 0 is the only marked point in E.

**Proposition 8.5 (p. 44): CONFIRMED** as to feeding 7.4. Lemma 8.3 gives |c| < 4 and the admissible pair in the right component. The limit has g(0) not 0, so z_p is not 0. The neighbourhood lies in the source.

## Comparison with the originals

- **Kahn I.** His gain is already linear in p with an absolute factor, but only above a threshold M(p). The threshold comes from the recursion q_{n+1} = 3p(q_n + 2) over 8p levels and from a covering lemma with global degree 2^{8p}. *Departures:* (i) one pullback by g instead of 8p successive ones; (ii) no covering lemma, but a direct contradiction with the horizontal weight; (iii) concatenations that need not be embedded; (iv) 3p arcs instead of his 2p in the final count, which costs a little and is allowed for. All justified.
- **Kahn-Kapiamba-Lyubich 2026.** Their Proposition 5.33 also splits walks at the first bad arc, with at most (6b)^k backward walks, where b is a combinatorial bound on the type. *Departure:* the preprint replaces b by successive weight cutoffs, so the valence bound 2/a comes from the weights alone. Justified by Lemma 3.5.
- **Wanderers Theorem (their Theorem D.1).** I could not read its statement or proof: the HTML text available to me stops before that appendix. The preprint reproves what it needs, so nothing above depends on it.
- **KL09b.** There all paths start on one fixed boundary; Proposition 2.12 compares routes in one surface. Here two bundles start at different islands R and R'. *Departure:* step 3 of Lemma 3.9 above is the replacement, and it is justified. Islands need not be disks in either paper.

## Why the molecule condition was needed before

Partly explained; this part is my inference, not a statement in the sources.
- Kahn-Lyubich II and III work with a puzzle and a bounded number of pullbacks. Their degree and topology bounds depend on combinatorial data that stay bounded only away from the molecule. Kahn I needs a threshold M(p).
- The preprint avoids both. Local degrees along 8p iterates are at most 2^8 for every type, the global degree cancels, and the valence is bounded by the weights.
- The ingredients (Galois closure and route counting) were in print by 2009. I see no mathematical reason why this combination was not found then, so I cannot fully explain it. It is a reason for further independent reading, not evidence of an error.

## Attempts at a counterexample

I wrote code that builds every Hubbard tree from its external angles and computes distances in the lifted graphs exactly.

**All periods 3 to 10** (912 primitive, 69 satellite centres):

| p | primitive centres | min distance after p steps (need 2) | min distance after 5p steps (need 32) | most pruning rounds seen (allowed 3p) |
|---|---|---|---|---|
| 3 | 1 | 3 | 987 | 1 of 9 |
| 4 | 3 | 3 | 547 | 3 of 12 |
| 5 | 11 | 3 | 387 | 6 of 15 |
| 6 | 20 | 3 | 275 | 6 of 18 |
| 7 | 57 | 3 | 243 | 11 of 21 |
| 8 | 108 | 3 | 243 | 11 of 24 |
| 9 | 240 | 3 | 243 | not run |
| 10 | 472 | 3 | 243 | not run |

- The distance equals the number of disjoint flags, so 32 is safe.
- As a control, all 69 satellite centres fail the growth test, as they should.
- Pruning was tested on aligned arcs only: all subsets when there are at most 12 edges, 3000 random subsets otherwise. The general bound 3p is the elementary one in Lemma 4.2.

**Special families:**

| Family | Periods | Largest valence | Min distance after 5p steps |
|---|---|---|---|
| copy near the 1/(p-1) root | 12, 16, 20, 28 | 27 | 243 |
| real, angle just below 1/2 | 12 to 28 | 2 | above 10^15 |
| airplane inside 1/2, 1/3, 1/5, 1/8 | 6 to 24 | 8 | 987 |
| airplane inside two or three satellite levels | 12, 18, 24 | 3 | 987 |

**Small islands and concentrated weight.** I counted the components of the 8p-fold preimage reached by lifted heavy arcs, with at most 3 heavy arcs per vertex, on stars with p = 4, 6, 8, 12, 16, 24. After one step the maximum over one D_i is exactly 1 + 3·256 = 769 for every p. So the bound M_2 is sharp and does not grow. After two steps with at most 2 heavy arcs (p = 4 to 10) the maximum was 1921, against a bound of 262657.

**Returns to one island.** Repeated visits do not affect Lemma 3.9, which counts first hits. They are handled by the long-walk estimate on p. 24, whose metric tests only C_1 p classes.

I did not simulate Lemma 3.9 on an actual Galois cover. It is confirmed by the argument, not by computation.

## Conditional on

1. Kahn-Lyubich IV, Theorem 3.9 (error O(|chi|) with an absolute constant).
2. KL09b, Lemma 2.1 and Lemmas 2.9, 2.11.
3. Kahn I, Lemma 2.3 (canonical rectangles are disjoint), and his section 7 for psi-quadratic-like maps, including W(RF) = w (2.1).

## Remarks for the author (REPAIRABLE, exposition only)

- Lemma 4.4 should say that the contraction factor may depend on p and why this is harmless, and should write out the last step.
- Lemma 3.9 should state that the disjointness from Lemma 3.8 holds for whole paths, including their parts inside islands. The tracing argument uses this.
- "Holomorphic near K" in Theorem 3.1 should be dropped or its use indicated.

## Not checked

- Sections 9 and 10, Appendix B, Lemmas 8.1, 8.2 and 8.4, and the Multibrot case.
- Lemmas 6.4 and 7.3 and Proposition 6.1 were read but not refereed line by line.
- Kahn's section 7 and Theorem 8.2, and the Wanderers Theorem in its original form.
- The sources were read through a tool that paraphrases HTML pages, not word by word.
