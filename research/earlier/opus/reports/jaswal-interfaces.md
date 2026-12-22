> Status: check of how the parts of the outside preprints fit together, made ONLY from the notes in this repository. The preprints themselves were not opened. No verdict on their claims.

# Do the pieces fit? Interfaces in four public preprints of M. Jaswal, read from the audit notes only

22 December 2026. The preprints were not opened. Everything about them is taken from fourteen notes, cited as Mxx:line. "Checked" means "a note says it checked this, given its inputs". Nothing here says that a theorem is proved or refuted. Statements marked **[own]** are my deductions, or facts that are not in the notes.

| Short name | Paper | Version | Notes |
|---|---|---|---|
| **P** | The size of primitive copies of the Mandelbrot set and local connectivity | v3 | M22, M09, M03, M26 |
| **C** | Constants supplement to P | v3 | M22 |
| **N** | Nearly neutral cycles of unicritical polynomials | v2 | M30 |
| **T** | Local connectivity at satellite parameters with unbounded denominators | v2 | M04, M07, M01, M27, M05, M06, M08, M28, M30 |
| **F** | The Mandelbrot set is locally connected | v3 | **none**: only title, size and checksum (M22 sources:29-34) |

## 0. Result

1. **No note has read F.** The full claim, its case division and its use of the other papers are therefore unexamined.
2. If P and T say what the notes report, the combination needs no analysis of mixed nests. Three separate cases suffice (§1.5). The third case, satellite tails with bounded denominators, is in no note.
3. I found no contradictory pair of statements among the noted sections. The two cases of T are exhaustive with the constants given. One used form is stronger than the form recorded (Lemma 20.2, §2.4), and one large link has no reader (P §§7-8).
4. The noted estimates respect the known test cases, including 1/2, 1/3, 1/2, 1/4, .... Those cases do not test the hardest parts of T.
5. I found no circle in the noted sections. Three places must be read before a circle can be excluded (§4).

## 1. Main statements, as far as the notes give them

No note quotes a main theorem in full. These are reconstructions.

### 1.1 P

* **Amplification (P 3.1).** Take a primitive cycle of period p with the marking, dilatation at most 21/20 for each composite up to time 8p, and an annulus of width W_out separating the whole cycle from the outer end. Then W_out >= c_0 p w - p with c_0 absolute, where w is the central peripheral length divided by pi (M22:11-15).
* **Moduli (P 5.3).** For an actual quadratic polynomial, W_out = 2 pi. So w <= (1+2pi/p)/c_0 at **every** cut whose composite word ends in a primitive letter, whatever precedes it. This gives a genuine return with a uniform modulus and pairwise disjoint intermediate images (M22:15, M09:26). It says nothing about runs of satellites.
* **Size (P §10).** diam N <= C r_N for every primitive copy N, where r_N is the conformal radius of its main component at the center (M26:154-164). Hence the sum of (diam N)^2 is finite, and nested primitive copies shrink geometrically in the sum of squares (M26:166-171).
* **Local connectivity** then uses the fiber inclusion of P, Appendix B (M26:171-173).

### 1.2 N

N Theorem 1.3 is a uniform statement on exact-cycle multipliers near the unit circle. With T Theorem A.1 (the neighborhood of multiplier 1) it gives T Theorem 2.1: uniform local univalent extension of the component charts, with non-effective constants (M04:9, M30:5, M30:9).

### 1.3 T

Take a chain of immediate satellites starting at the main cardioid, with denominators q_1, q_2, ... unbounded. Let p = q_j be a strict record, k = q_{j-1}, H the component before the letter t_j, and s_H <= 2 its conformal radius.

* **Case I:** k < p^theta or |t_j| >= p^{-b}. The copy lies in a disk of radius O(s_H p^{-1/5}) about its root. The note obtains p^{-9/10} (M27:69-76).
* **Case II:** k >= p^theta and |t_j| < p^{-b}. With q = floor(p^{theta/2}), diam <= C s_H/q (M28, "Closing the sibling ray" and "Crossing and final implications").
* **Constants:** b = 1/(10 C_*), theta = 1/(30 C_*^2), C_* >= 1 from Proposition 12.1 (M27:62).

Infinitely many records then force shrinking. One **fixed** outer tuning is allowed by uniform continuity (Lemma 2.8, M04:9). There is no uniformity over varying outer tunings (M27:5).

### 1.4 F

Unknown. The title states the full theorem. Its PDF is larger than that of T, so it may contain substantial material of its own.

### 1.5 What the combined claim needs [own]

| Point c of M | What suffices |
|---|---|
| Finitely renormalizable, or on the boundary of a hyperbolic component | Yoccoz; not in the notes |
| Infinitely many letters primitive, any satellites between them | P alone |
| Finitely many primitive letters, tail satellite, unbounded denominators | T after the fixed prefix ending at the last primitive letter |
| Finitely many primitive letters, tail satellite, bounded denominators | A bounded-type satellite theorem (Dudko-Lyubich is the natural source) after the same fixed prefix |

A fixed prefix that ends in a primitive letter has no deleted root, so Lemma 2.8 meets no root problem. Satellites before the last primitive letter belong to the prefix. In this division a mixed nest needs no loss estimate across letters.

**The price is that P must hold with absolute constants for composite words of any structure**, for example a primitive letter after satellites 1/q with q arbitrary. That is the form reported in M22:15 and M09:26 for the moduli. For the size theorem it rests on P §§7-8.

## 2. Dependencies

### 2.1 Graph

```
P2, App A (marking, trees) -> P3 (count) -> P4 (alignment) -> P 3.1
P 3.1 + Lemma 5.1 -> P5-6 (moduli; restored map, Prop 6.1)
P 6.1 -> [P7 surgery] -> [P8 recovery, Prop 8.5] -> P9 (quotients) -> P10 (size)
P10 + [P App B, fibers] -> local connectivity, infinitely many primitive letters

N -> T A.1-A.3 -> T2 (charts) -> all of T
T A.5-A.7 -> T4 (no early critical return)
T3 (deviation of the multiplier from the length)
T5 -> T6 -> T7 (moved disks) ----------+
T8 -> T9 -> T10 (pairs at centers) ----+-> T11 -> T12 (Prop 12.1) -> T13 = Case I
T5, T6 -> T14-T16 -> T17, T18 -> T19 -> T20 -> T21 -> T22 = Case II
T13 + T22 + T 2.8 + [fibers] -> satellite tails with unbounded denominators

[F] <- P, T, [bounded satellite tails], [Yoccoz], [fibers]
```

Square brackets: no note covers it, or a note covers only its use.

### 2.2 P

| Section | Statement and inputs | Form used later | Uniformity | Agreement |
|---|---|---|---|---|
| §3 | Mass of rejected walks at most eta p w plus errors, eta = 1/200; at most 2de sheets. Inputs: marking, arc diagrams (M22:33-78, M09:31-39) | Every retained walk has mass >= c w, c absolute, although there may be O(p) walks (M09:7) | No dependence on p or on the covering degree e | Agrees; two readers |
| §4 | Contradiction if w tends to infinity and W_out = o(pw) (M09:7-17) | The linear inequality of 3.1 | At least 32 pieces after 5p steps; cost per flag | Agrees; one reader |
| 5.1 | A word is primitive exactly if its last letter is (M03:8) | At composite cuts, also after satellites that touch | Combinatorial | Agrees |
| 5.3, 6.1-6.4 | Uniform modulus; restored return for maps close to conformal (M03:12-28) | Uniform modulus for polynomials | kappa_nu depends on the height bound only | Agrees for polynomials |
| 6.1 -> §7 | 6.1 does **not** say that K_0 is the filled set of the restored map, or that this set is connected (M03:28) | A family of changed maps with marking through time 8p | At most eight visits, so an eighth power of the dilatation | **Not covered:** construction of E_j and its marking |
| §8 -> §9 | Five inputs, the essential one Proposition 8.5 (M26:30-56) | All small-equation limits, **also from disconnected returns**, are actual pairs in X_y; membership in the **open** chart sets (M26:46-52, 255-259) | Finitely many charts for fixed y, independent of N | **Not covered:** stated as input only |
| §9 | Quotient bound with one constant M_* (M26:83-132) | Displacement tends to 0 uniformly over copies, locally in y | Constant depends on y, then compactness of Y | Agrees |
| §10 | diam N <= C r_N | Shrinking and summability | Absolute | Agrees |
| C §§S2-S9 | Explicit constants | Not needed for the theorem without explicit constants (M22:7) | - | M22 says they were checked; its text shows S2.1 and the count, no details for S3-S9 |

A second route from the moduli to the size theorem avoids P §§7-9 (M26:175-219). It is conditional on a separate project manuscript on uniform parameter disks. It is a useful test of the conclusion, not a check of P §§7-8.

### 2.3 T

| Section | Statement | Form used later | Uniformity | Agreement |
|---|---|---|---|---|
| App A, B.1-2; N | Uniform charts; quantitative exclusion; separation in the metric of the **whole** punctured plane (M30:15, 31, 52) | Theorem 2.1, §4, Lemma 6.5 | Over all periods, non-effective | Agrees. A lower bound in a smaller domain would not follow (M30:15) |
| §2 | Local charts, contact law, component-wise identification (M04:9) | Identification only on the component containing the root | s_H factored out | Agrees. 2.7(b) is for satellite H only |
| §3 | Deviation at most exp(2m log(e^L+e^{L/2})/p)-1, L the cyclic length (M04:33-43) | m = 1 at H, m = k at the parent (M27:18) | No prefix; L not bounded here | Agrees |
| §4 | No early return; escape bounds order 1/N^2, distances order 1/N (M04:12, M05:12) | §§7, 12, 15-17 | Absolute | Agrees; M05 states which of the two rates is needed |
| §§5-6 | Center geometry, universal for large k (M07:33-79) | Same, at large k; bounded k treated separately in 5.3 | Independent of n | Agrees |
| §7 | Moved disks with loss of scale a -> (B_delta a)^{C_E} (M07:113-117) | The same loss (M27:52) | B = exp sqrt(log 10P), B_delta = B + 1/delta | Agrees; empty when the new scale exceeds k |
| §§8-10 | Delay O(log L), L = log(10P); paths of length O(L) at depths of C L^2 turns (M01:7-22, 38, 54) | §11 with K = D_* L (M27:22) | Halving at each letter gives geometric sums, not a product over the chain | Agrees |
| §§11-12 | Cyclic length <= B_delta^{C_*} near a multiplier at distance >= delta from 1 (M27:46-58) | §13 | P only; polynomial in N | Agrees; the case of small k is short in the note |
| §§14-16 | Limit field, passage count with error O(1/l) (M05:39, 74) | §§17-20 | k >= absolute k_*; **no rate as k -> infinity**, none needed (M05:5) | Agrees |
| §§17-18 | T = d + O(U) on the correct ray, U = 1+log^2(2p); inverse diameter O(m+1) for every depth (M06:9-13, 47) | §§19-21; M28 needs exactly the linear bound | 18.6 has thresholds depending on the arc, 18.8 has none | Agrees |
| §§19-20 | Ray position; error q^{-1/5} for each passage (M08:39-44) | §21 needs a **continuous chain on parameter paths** (M28, Verdict) | Power scales q^{1/25} up to q^{2/5} | See 2.4 |
| §§21-22 | Oscillation, blocks, crossing, diameter | T 1.3 | Constants independent of theta, thresholds not (M28, "Crossing") | Agrees |

### 2.4 Points at the joints

1. **Pointwise or continuous (20.2 to 21.3).** M08 records an estimate for each passage at each parameter. M28 says that a pointwise existence statement is not enough. *Likely bridge* **[own]**: the solution is unique in a disk of radius comparable to J, by Rouché, so it is continuous while that disk is available. The induction must also show that x_i and beta_i cannot change branch when block m begins. No note writes this out.
2. **The cases of T are exhaustive [own].** Case II needs |t_j| < 1/(q+2q^{1/4}), of order p^{-theta/2}. Since b = 1/(10C_*) > theta/2 = 1/(60C_*^2), the condition |t_j| < p^{-b} implies it for large p. Also k >= p^theta exceeds the absolute cutoff k_* for large p.
3. **Exponents of Case I [own].** With length <= C p^{b C_*} = C p^{1/10} the deviation is O(p^{-9/10}). At the parent, with m = k <= p^theta and delta = 1/k, it is O(p^{-1+(C_*+1)theta}), at most O(p^{-14/15}) as C_* >= 1. Both agree with M27:69-74.
4. **Large and small k in §12 [own].** The moved disks need the new scale below k. The other method costs a polynomial in k. If the dividing line is k of order B_delta^C, both costs are polynomial in B_delta. The note says "large" and "small" without fixing this line.
5. **Range of theta.** M27 fixes theta = 1/(30C_*^2). M28's estimate (B) uses T 1.3 with theta = delta/2 for every delta in (0,1), and with an artificial record. That is an extra use, not needed for the main claim. It requires T 1.3 for every fixed theta below 1/2.
6. **Proposed improvements do not propagate.** M01's shorter threshold C L and M28's relaxation to powers of log p do not weaken the hypotheses of §§17-20. Both notes say so.
7. **Different widths in P.** Theorem 1.4 uses the reciprocal modulus around the whole filled set, 3.1 the local width around K_0 (M03:9). The outer width at the Green level is 2pi. They must not be interchanged.

## 3. What no note covers

**Whole texts or sections**

* All of **F**, including the assembly.
* **P §7** (surgery, the sets E_j, marking of changed maps) and **P §8** (class equations, compactness, 8.1-8.5). M03:3 and M26:10-11 exclude them.
* **P Appendix B** (fibers; B.15 is the strong statement). M28 checks only that B.16 follows from B.15.
* **C §§S3-S9**: declared checked, without shown argument.
* The introductions with the exact theorems (P §1, T §1, N §1).

**Covered in part**

* P §2 and Appendix A.6 (canonical arc diagrams, measurability): used as inputs.
* N: M30 reads "especially" §§2-9 and gives details for selected steps.
* T Appendix B: B.1-B.5 appear; whether more exists is not stated.

**External theorems**

* Bounded-type satellite tails: absent. One note cites a Dudko-Lyubich paper, but only for the test for touching copies (M03:8).
* Yoccoz's theorem for finitely renormalizable parameters: absent.
* Fiber of a point in nested copies: Schleicher's Theorem 3.1, whose proof is omitted there according to M28, or P Appendix B.
* Used and cited: Kahn and Kahn-Lyubich (arc diagrams, covers), McMullen (small Julia sets), Lyubich (transversality, factorization), Haïssinsky and Milnor (satellite continuation, portraits), Douady (angles), extension of holomorphic motions, Levin's differential.

**The step that combines the three kinds of letters** is in no note. By §1.5 it can be short. If F does something else, for example estimates of the loss at each letter, that is new and unread.

## 4. Possible circles

| Place | Risk | State |
|---|---|---|
| T 2.5-2.8 | Paths in a copy before local connectivity | Avoided: connected components and boundary bumping (M04:9, M27:74, M28 "Crossing") |
| T 3.4, 12.1 | Landing on the whole boundary of K | Avoided: logarithms and crosscuts (M04:48, M27:58) |
| T 5.2 and B.4 | Vertex identification used to prove itself | M07:13 gives an order that avoids it |
| P 5.1 and Appendix A | Marking uses 5.1 | 5.1 is independent of the marking (M03:9) |
| P 5.4 | Dynamical local connectivity read as parameter local connectivity | Kept separate (M03:34) |
| P §10 | Uses connectedness of M without a disk | Only connectedness of M (M26:136-143) |
| T A.1 and N 1.3 | Each covers what the other excludes | N 3.4 and 2.6 include multiplier 1; no black box there (M30:22) |
| **P §8** | Limits at every label y, including a label with nontrivial fiber or in a possible non-hyperbolic interior component; is rigidity of the limit used? | **Open.** Continuity of straightening in degree two should suffice; density of hyperbolicity or trivial fibers must not enter |
| **P App B, T §22** | T cites P for fibers. Does P, Appendix B, use a result of T or F? | **Open** |
| **F** | Is triviality of fibers or shrinking assumed for a letter still being treated? | **Open** |

## 5. Known test cases

### 5.1 Moduli after satellites with denominators tending to infinity

After a satellite letter 1/q the collar of a quadratic-like return that avoids the other small filled sets has modulus O(1/q) **[own; from earlier work]**. A uniform modulus there would be false.

* P makes no claim at satellite cuts (M22:15). **Respected.**
* T bounds a different quantity: the length of a loop around K avoiding finitely many **points**, not the other small sets. At a center this length should still be at least of order log k, because the loop passes between points at relative distance 1/k (heuristic, **[own]**). T allows exp(C sqrt(log 10P))/delta^C, far more. **Respected.** The constant degenerates as delta tends to 0, as it must at the root.
* The deviation estimate 2mL/p is weaker than the true size of the limb in the multiplier, of order 1/p^2. No conflict; not sharp.

### 5.2 Primitive cuts after or near satellites

The claim that needs testing is diam N <= C r_N with absolute C. I computed |tip - center|/(4 r_N), where the tip is the parameter with label -2. The ratio is 1 for M itself. Floating point, Newton's method; the words were not certified combinatorially.

| Family | Range | Ratio | Size of r |
|---|---|---|---|
| Periods q+1, q+2 near the limb 1/q of the main cardioid | q = 4..28, three centers each | 0.950 to 1.073 | largest r near 0.30 q^{-3} for q = 18..28 |
| Period 3q beside the satellite 1/q; cycle stays separated at multiplier near 1, so of primitive type | q = 12..64 | 0.941 to 0.943 | r/r_H tends to about 0.0225 |
| Period 2(m+1) near the root -3/4, angle 1/m on the period-2 component | m = 4..20 | 0.947 to 1.046 | largest r near 0.018 m^{-2} for m = 12..20 |

No sign of growth. The tip distance is a lower test only: it does not bound the diameter, and no long prefixes were tested. The powers q^{-3} at the cusp 1/4 and m^{-2} at the satellite root agree with the derivative of the component chart, which vanishes at a cusp and not at a satellite root.

### 5.3 Limbs near 1/4 and near satellite roots

* At 1/4 the attachment of the limb of angle t is at distance of order t^2; at a satellite root of H, of order s_H |t|. T uses satellite H, and Case II places the copy in a disk of radius C s_H/q about the root. The linear form is right for satellites. For M28's (B), a limb with |t| >= k^{-1/2} lies in a disk of radius C s_H |t| about the root: the **location** is sharp in order, the diameter is not.
* The bound log|mu| = O(1/q^2) (M28, (A)) has the true order for the limb 1/q.
* The contact law psi_child'(1) = -xi psi_parent'(xi)/q^2 (M30:12) contains the correct factor for both cases.

### 5.4 The nest 1/2, 1/3, 1/2, 1/4, ...

Every new 1/m is a strict record with k = 2, so **Case I** applies. As |t| = 1/m < m^{-b}, the parent estimate is the one used. It is applied to the component H^- **before** the letter 1/2. The last denominator of H^- is m-1, almost the record, the multiplier is near -1, and delta = 1/2.

* The copy is placed within O(s_H p^{-9/10}) of the root of H. Its attachment is at distance of order s_H/p. **Consistent.**
* Section 12 must therefore hold when the last denominator of the component is comparable to P. The sibling argument is not used.
* If a block of letters 1/2 stands before each record, the same estimate is needed for last denominator 2 and arbitrarily long prefixes. This is the small-k part of 12.2, uniformly in the prefix.

### 5.5 Which nests test which part [own]

| Nest | Part tested |
|---|---|
| 1/2, 1/3, 1/2, 1/4, ... | Case I, large k at the parent |
| (1/2)^{N_m}, 1/m with N_m -> infinity | Case I, small k, uniformity over the prefix |
| 1/2, 1/3, 1/4, 1/5, ... | Case II alone (M27:76 says that the loop argument does not cover it) |
| Airplane, 1/q_1, airplane, 1/q_2, ... | P alone, uniformity over composite words |
| 1/2, 1/2, 1/2, ... | **Nothing** in P or T; the bounded theorem |

### 5.6 A numerical caution in the notes

In M05's finite examples (k <= 48, q <= 1600) the exit position is 0.35 to 0.54 from its limiting value; the asserted closeness is 1/200. The quantity l|b-tau| stays between 0.46 and 0.65, consistent with O(1/l). This does not contradict an asymptotic statement, but the thresholds are far away and the examples do not support the small-chart regime.

## 6. The five places where an error is most likely

The order combines weight in the whole claim with lack of independent reading.

1. **P §§7-8, from a restored map to an actual limiting pair.** *Question:* let c_j lie in the closure of a chart set for copies N_j whose periods tend to infinity and whose words are arbitrary, and let the class equation at y tend to 0. Prove, with constants independent of the words, that a subsequence of the returns has a limit agreeing with an element of X_y on a neighborhood of its **whole** filled set, also when the returns at c_j are disconnected. Where is the marking through time 8p proved for the changed maps, and does the proof use rigidity at y?

2. **P 3.1, the absolute constant c_0.** All mixed nests rest on it. *Question:* for words (satellite 1/q) followed by a fixed primitive letter, with p = 3q and q tending to infinity, and for words with many such pairs, verify each constant of Lemmas 3.5-3.10 and §4: the degree d = 256, the bound 2de on sheets, the retained mass c w and the 3p surviving arcs. Does any of them use a lower bound on the separation of the parent small sets, which touch here?

3. **T §§15-21, one limiting field for q turns and a continuous chain.** The convergence as k tends to infinity has no rate, but the passage takes about q turns and the argument about log^2 p blocks. *Question:* is the constant in the O(1/l) of (16.5) independent of H, of k >= k_* and of the prefix? Are the solutions x_i, beta_i of Lemma 20.2 continuous on every parameter path used in 21.3, including the start of a new block, with one branch throughout?

4. **T §§9-12, crossing each satellite root and moving the loop.** *Question:* state Proposition 12.1 with all quantifiers and prove it in two extreme cases: (a) last denominator m-1, record P = m, multiplier near -1; (b) last denominator 2 after N letters 1/2, with N tending to infinity and P fixed. In (b), which step prevents a loss of a fixed factor at each letter, in the length and also in the depth threshold? Where exactly is the line between large and small k?

5. **F, the assembly and the bounded satellite tails.** *Question:* which theorem treats a tail of satellites with bounded denominators after a fixed primitive prefix, with which hypotheses, and is it quoted or reproved? Does F use the three-case division of §1.5? If not, which estimate passes from one kind of letter to another, and with which constant? Which proof of the fiber statement is used?

Next in order: uniformity over all periods in N 1.3 and T A.3, on which every chart in T depends. One note has checked it. Its constants come from compactness, so a missing limit would not show in any explicit number.

## 7. Limits of this report

* I read only the fourteen notes and the small outputs of their two scripts, and opened no link. Statements of P, C, N, T and F are second-hand.
* "Agrees" compares two notes. It does not confirm a proof.
* Most sections have one reader; P §3 has two.
* My numerical checks concern small examples of the size claim. They say nothing about proofs.
