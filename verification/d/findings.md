# Objections on area, the model, consequences and cross-checks

Review of 22 December 2026 at audit baseline `d09a04a`. F and P are v3, T is v2 and S is the v3 supplement to P. The [edition record](d-sources.md) and [primitive check](primitive.md) identify the inputs, page conventions and exceptions to byte-level collation. These entries distinguish literal errors from challenges to inferences that survived comparison or were proved another way. The detailed proofs linked here were prepared for this audit.

## RD01

**What Shi95 establishes.** In the Zürich ICM printing, Theorem 4 p. 889 with [S2] p. 895, the displayed boundary parameter switches letters and the detailed proof was still in preparation. Conjecture 3 concerns area, distinct from dimension. [The return comparison](d-area.md#shi-question-and-shi-bound) bounds the domains, then passes from unbounded periods to unbounded simple levels using [R1–R6](../e/returns.md). This rechecks F pp. 7, 19 and P p. 4 without asserting simplicity at every period. [E09](../../FINDINGS.md#e09) still applies to proof provenance. RD04–07 give another route.

## RD02

**Incorrect conditioning set.** AM v1 and AMau §B.3(2) p. 37 and AM04 p. 38 use the exceptional set $B$ in the final factor. With $B=D(0,1/3)$ and $Z=A$ its complementary open annulus in the unit disk, at dilatation one this would bound at least $8/9$ by $1/9$. [Splitting image area](d-area.md#status-of-the-actual-am-attribution) gives the corrected factor $c_\gamma(Z\mid A)$ and the same objection for fixed $\gamma>1$ with smaller $B$. Rechecked Lemma B.5's recursion. No assertion about this line in the unavailable AMS printing follows.

## RD03

**Scope of the AM reductions.** AM v1 Theorem F p. 4, Theorem B.1 and Remark B.1 pp. 36–39. Recurrence and exclusion of all indifferent cycles in B.1 cannot be silently dropped. The last selected symbol must be noncentral. [The late cutoff and neutral-locus proof](d-area.md#status-of-the-actual-am-attribution) use countable exhaustion and analytic branch continuation to $c=0$. [The first-step substitute](d-area.md#a-published-replacement-for-the-finite-level-part) handles nonrecurrent parameters in the complex plane. Rechecked AM-NULL and AM-TRANSFER at F p. 19 and P p. 4. The AM attribution remains limited to the accessible texts.

## RD04

**First child and classical copy.** ALS11 pp. 35–36, 41, 48, 51–53 and Lyu97 pp. 197–201. A puzzle child mapping with degree two can touch its parent boundary. After discarding neutral and postcritically finite exceptions, [two fixed distinct points persist in deep critical pieces](d-area.md#a-published-replacement-for-the-finite-level-part). Contraposition of Lyu97 Theorem 2.6 supplies DH renormalizability. The satellite alternative uses the actual ray count at the dividing fixed point. Rechecked zero area of boundary parameters in no proper copy. The copy period need not be the child time. This uses published preparatory puzzle results.

## RD05

**Misiurewicz rays and the starred piece.** ALS11 pp. 34–35 overstates the general ray count, since $-2$ has only angle $1/2$. One ray suffices there. In §6.2 p. 52 a continued return component selected at $c_0$ need not contain the moving return value on the whole parent. [Use its fixed label on the starred parameter piece](d-area.md#capacity-estimates-and-objections-to-the-source-proofs). [The depth and motion check](../f/finite-area.md#the-starred-domains-and-almost-everywhere-inference) verifies nesting and the almost-everywhere inference for these possibly thin pieces. Rechecked (6.1) after omitting null boundaries at each fixed base.

## RD06

**Strict initial capacity and a false equality.** ALS11 pp. 52–53. Pointwise missing area need not bound the supremum over all quasiconformal embeddings. [The gap proof](d-area.md#capacity-estimates-and-objections-to-the-source-proofs) supplies a disjoint inverse gap per return word and a uniform comparison on each branch by Blaschke products of degree at most two. The first p. 53 equality must intersect $E^{n+1}$ with $D_{n+1}$ or be an upper bound. Rechecked $\alpha_n<1$ at a late start, the recursive inequality and positive tail product using (6.4). The bound can depend on that start and $c_0$. See also [RF29](../f/findings.md#rf29).

## RD07

**Untuning a null set.** AM Remark B.1 and Lyubich 1999 p. 366, [E09](../../FINDINGS.md#e09). A satellite straightening cannot be assumed globally quasiconformal through the root. [The minimal-copy argument](d-area.md#a-published-replacement-for-the-finite-level-part) uses invariance of domain, composition of tunings, local inverse charts off that point, a square-mesh null-set proof and countable unions, including the identity tuning. [Isolated tangencies](../f/finite-area.md#untuning-and-a-direct-check-on-tangencies) suffice if one avoids Lyubich Lemma 5.3. Rechecked F p. 19 and P p. 4 for finite levels, with no bound common to different copies.

## RD08

**Boundary points of the two comparison disks.** F p. 11 (5.1) and Lemma 5.1. The open radius-two disk misses $-2$. Use the closed disk for $M$, the open one for its open components. A tested disk tangent to the half-circle requires continuity up to that circle or quasisymmetry on a slightly larger fraction. [Both checks](d-area.md#rechecking-the-assembly-at-f-pp-1119-and-p-p-4) retain $\sum s_H^2\le64$ and the transferred radius $d/L_K(A)$. Rechecked F 5.2–4. No finite-scale lower bound on the center radii results.

## RD09

**Which record and which tuning.** F 5.2–3 pp. 12–13. For a pure satellite tail the first level may have the wrong parent and a small record can fail the integer cutoff in T. [Choose late strict records](cross.md#x1-which-uniform-statements-enter) and use the second estimate at equality in the split. Untune the entire prefix through the last primitive level and transfer by one fixed local inverse. Rechecked fractions at a sequence of scales in F 1.2. These estimates alone do not give every-scale control.

## RD10

**Direct widths and bounded periods.** DL 2026 Theorems A–B pp. 99–100, (2.7) p. 107, pp. 118, 121–123 and (6.2) p. 134. The two period enumerations need only an inclusion, and a chosen $Y_j$ may leave the fixed target $V$. [X1](cross.md#x1-which-uniform-statements-enter) checks the quotient direction and the minimum of conductor potentials on the component of $Y_j\cap V$, adding only bounded energy. Rechecked [D1–D4](../e/dl.md), including the factor for rescaled adjacent direct widths. The geometric estimate (7.2) remains a published input.

## RD11

**Initial bound and complex histories.** Lyubich 1999 (8.1), Lemma 8.1 pp. 389–391 and F pp. 13–15. Eventual bounds for individual polynomials cannot be substituted at time zero. [Prepending the common cutoff](cross.md#x1-which-uniform-statements-enter) gives a realizing germ with the same bound at all future times, also for mixed bounded alphabets. Rechecked LY-REALIZE and LY-SHIFT with the full two-sided history. No injectivity of the projected complex horseshoe is assumed.

## RD12

**Germ convergence and derivatives.** F pp. 15–17, Lyubich 1999 pp. 333, 342–343, 364–365, 416–417. An injective curve in a higher-dimensional space can have zero derivative. Use its scalar chart on the embedded unstable manifold. [X2](cross.md#x2-local-unstable-charts-and-one-step-maps) obtains continuous representatives near a connected base by finite Banach slices, checks compatibility using a surviving preimage of zero and solves one Taylor coefficient by Rouché. Rechecked LY-SEQ and the analytic return on a fixed itinerary. No global identification by Taylor data on disconnected markings is used.

## RD13

**A common inverse disk.** F p. 15, Lyubich 1999 pp. 393–399. Expansion of the unstable line and individual graph domains do not by themselves bound nonlinear changes of charts on a common round disk. [X4](cross.md#x4-periodic-words-give-scalar-expansion-and-full-inverse-domains) repeats an arbitrary long word periodically. The same scalar chart at both ends of a circuit identifies the multiplier. Only $2L$ comparisons use the crude norm bound. Rechecked a fixed iterate with $4<|H'(0)|\le U$ and inverse defined on the whole rescaled disk. The proof uses the full shift and the published continuous local family.

## RD14

**Inverse holonomy and attraction.** F 5.5–6 pp. 15–17 and Lyubich 1999 pp. 350–355, 357, 398–399. Agreement of an arbitrary straightening extension on connected germs does not imply nearby labels come from connected germs. [X3](cross.md#x3-attracting-disks-and-inverse-coverage) supplies them by product structure and Rouché. Attraction forces critical retention by the bounded inverse-derivative test and pulls back by the finite itinerary. Rechecked LY-OPEN, LY-HOL and the common marked disks. Enlarge the infimum dilatation bound by one before selecting a representative. Its domain radius may depend on the word.

## RD15

**First crossing and density.** F pp. 17–19. Distances to transferred centers can oscillate. [The first late crossing](cross.md#transfer-with-the-input-actually-used-in-f) uses only $d_n\le L_{K_b}(Q)d_{n+1}$ and convergence to zero. The fraction is uniform for fixed period bound, the cutoff is pointwise. [X5](cross.md#x5-independent-terminal-transfer-by-a-derivative-on-the-connected-locus) is an optional argument using the sketch-based Lemma 9.3. [The density check](d-area.md#rechecking-the-assembly-at-f-pp-1119-and-p-p-4) proves outer area zero even with point-dependent fractions along subsequences. Rechecked F 1.2–3, including the affine coordinate change. There is no restriction theorem for a specified real line.


## RD16

**Many-ray equivalence.** F p. 20, Thu09 II.6.8–14 pp. 97, 103–109 and the separately signed Schleicher appendix A.3(a), A.4 pp. 118–121. A polygon diagonal need not be a leaf. [Use the relation generated by boundary edges](d-model.md#lb-model-and-lb-minor), its closedness by Hausdorff quotient, rational-leaf density and Dou93 IV Theorem 3 p. 456 under MLC. Rechecked LB-MINOR for one, two and all higher ray counts, and the equivalence with periodic characteristic closure. The printed pages were indexed text identified by edition, ISBN and DOI, with no local book hash. Douady labels his proof a sketch.

## RD17

**The ambient disk and the cusp.** Thu09 appendix pp. 114, 123, 128–130. Angle zero at $1/4$ has one geometric access, and a closed H-gap with a nondegenerate edge cannot map injectively after edge collapse. [Fill whole P-polygons and keep open H-gaps](d-model.md#lb-model-and-lb-minor). Dou93 I Theorem 1 p. 433 supplies the ambient pair including the boundary quotient. Rechecked LB-MODEL at F pp. 3, 20 after F 1.1, without A.6 or the general partner wording. The chapter DOI range ends at 130 while F gives 137. All passages used here are on or before p. 130.

## RD18

**Tuned words and carries.** Dou86 §7 Theorem 2 pp. 160 and 162, Dou93 p. 451 and T pp. 13, 67. A single dyadic expansion can miss an access. [Use both substitutions](d-model.md#dou-code-and-dou-word), preserving leading zeros. At internal angle $1/q$ the ordered gaps double except at the critical gap. The characteristic endpoints are $1/(2^q-1)$ and twice that number. Rechecked T 2.8 and 14.1(d), the shifted words and last-digit distinction. The needed rational rule is restated in Dou93. The 1986 sketch invokes a lemma left unproved there.

## RD19

**Which inverse branch.** Dou86 Proposition 1 pp. 162–163 refers to $M$ for a dynamical boundary point. T 14.2 pp. 68–69 and B.5 pp. 159–160 also need the order of the two branches without circular appeal to 14.2(c). [Lift one ray at internal angle $1/2$](d-model.md#dou-internal), identify the limiting integer labels and use cyclic order at $0,1/4,3/4$ to distinguish them. Iterating the two contractions proves the nonconstant word rule. Rechecked T 19.1 p. 112 using dynamical landing continuity at the center. The proof retains T 5.1–2 and the characteristic portrait input.

## RD20

**Simultaneous decoration cutoff.** F pp. 20–21, Dudko thesis §5.7 pp. 49–50 and [H6](../../notes/H6.md). Finiteness for each fixed copy would be too weak. [The untuned dyadic point is the one with a single access](d-consequences.md#dec-strong). The tuned landing can have several. Remove all its angles, retain finitely many components per gap and use the original loop's common modulus of continuity with gap size $\le2^{-n|w|}$. Rechecked the main-cardioid and tuned-tip exceptions. The empty word must be excluded to bound both indices.

## RD21

**Signed distance versus exact membership.** F p. 20, Hertling March 2003 report pp. 2, 13 and [H7](../../notes/H7.md). Attraction tests cover the interior only after ORS-HG, and exact equality cannot be recovered from approximate distance. [The two-sided brackets and path proof](d-consequences.md#her-signed-and-her-bss) verify both distance algorithms, Hausdorff nets and the countable dimension-one obstruction to exact arithmetic BSS decisions. Rechecked HER-SIGNED and HER-BSS. No running-time estimate for signed distance or collation of the 2005 MLQ issue follows.

## RD22

**Oracle cost and escaping Julia sets.** F p. 20, Braverman CCA pp. 3–4, 12, thesis p. 78 and DY18 v2 pp. 2–4. The real theorem alone does not imply planar almost-everywhere complexity. [The H7 recheck](d-consequences.md#bra-pixel-and-dy-question) proves expansion on possibly disconnected trap complements, termination of net and expansion searches, the $1.05$ decision margin and polynomial bit precision for one pixel. Rechecked BRA-PIXEL and DY-QUESTION under F 1.3 with a parameter-dependent bound. Neither full journal text was collated. No uniform polynomial over parameters or sharper multiplication cost is asserted.

## RD23

**Hyperbolic Julia area.** F p. 22, MC-NULL. Expansion alone does not count missing area. [The same trap proof](d-consequences.md#bra-pixel-and-dy-question) supplies an inverse disk of fixed target radius free of critical values and a uniform missing disk by compactness of the Julia set. Koebe gives a fixed missing fraction at radii tending to zero. Rechecked the hyperbolic application including escape. The argument makes no claim about general nonhyperbolic Julia sets.

## RD24

**Diameter versus shape.** F pp. 21–22, P p. 3, Dud26 v1 pp. 2, 8 and published SIAM chapter §§1.2, 3. [The comparison](d-consequences.md#dud-geom-and-dud-mol) gives $s_H/2\le\operatorname{diam}H\le\operatorname{diam}N\le2C_{\rm pr}s_H$ only at primitive levels. Rechecked DUD-GEOM and DUD-MOL against the official HTML. Uniform component shape, satellite comparison and every-scale control on the whole molecule remain outside this implication.

## RD25

**Dimension and residual nonporosity.** F pp. 3, 21, Shi98 Theorem A p. 225. Global dimension two would not exclude a relatively open porous patch. [The direct dyadic estimate](d-consequences.md#shi-dim) uses the local theorem, closed conditions at each radius separately and a missing descendant at fixed depth. Rechecked the residual conclusion by Baire. This allows positive fractions along subsequences of scales.

## RD26

**The width deficit and cutoff losses.** P §§2–3 pp. 9–11, 16–20, S pp. 3–7. The two-unit trimming issue is [E08](../../FINDINGS.md#e08). [Count first ties and backtrack first arrivals](primitive.md#1-end-tests-collars-and-arrival-cutoffs) to obtain the $32p$ bound, degree 256 per component, and at most $M_s=b_s/b_1$ per final phase even after revisits. Rechecked $51p$ and the rejection budget in P-WIDTH. A global $2^{8p}$ degree or common cutoff would fail. The model transport and collar assumptions remain necessary.

## RD27

**Overlap and the auxiliary degree.** P 3.6–10 pp. 20–24 and S2.2–5. An intersection can occur inside an earlier island and a positive-genus sample can wind at an endpoint. [The regular-cover calculation](primitive.md#2-the-regular-cover-bundle-topology-and-terminal-overlap) uses marked endpoints, full-path buffers and distinct terminal and prefix rectangles. At a fixed arrival there are at most two translated starts and $de$ inverse choices per start. Rechecked the division by $e$ and $4\kappa d/m$ cost. The bound is per arrival, with no common choice of buffers required across all bundles.

## RD28

**All times and mandatory flags.** P §4 pp. 24–27, A.5 pp. 55–56, S2.4–5 and [E06](../../FINDINGS.md#e06). Counting time slices separately or using vertex-injectivity inside triangles loses the estimate. [Count nested visited subsets](primitive.md#3-small-walks-pruning-and-the-net-width), testing one piece per supporting leaf before simultaneous deletions. Shortening applies after stabilization. The incidence tree and five doublings give $q\ge32$. Rechecked the $1049/33600$ margin and $c_0=2^{-2^{262144}}$ for P-WIDTH. Keep the additive $-p$ below the large-width threshold.

## RD29

**Composition and the supported change.** P 6.1–5, 7.4–5 pp. 31–40, S3–4, S7.3. Strict shrinkage fails in degree one and repeated distortion at every step would destroy uniformity. [Use the harmonic deficit only in degree two](primitive.md#4-distortion-at-every-partial-time-and-recovery), and count at most eight paying times in each string of length at most $8p$. Rechecked the unchanged source and target, phase fullness and $F^{-1}K_1=K_0$ without assuming an odd lift. The recovered unmodified map can have disconnected filled set.

## RD30

**Holomorphic correction and gluing.** S5.1–2 pp. 13–16 and [E05](../../FINDINGS.md#e05). Inversion does not preserve pointwise holomorphic dependence, and a disconnected input need not carry an exterior identification down to its filled set. [Moving contour integrals and equal-degree enlargement](primitive.md#5-connectedness-and-the-quantitative-defect-equation) compare connected outputs only. Rechecked the identities used in (S6.4) and recentering in S7–8. Equality requires the same hybrid label and a common larger restriction.

## RD31

**Connected zero graph.** S6.1–2 pp. 16–18. A small ball could cut a graph into disconnected pieces, and a transverse variation initially on $U_2$ need not already belong to the input space on $U$. [The collar equation extends that variation](primitive.md#5-connectedness-and-the-quantitative-defect-equation). Three circles detects a coefficient-scale value. One Rouché root over every point of the convex base gives a connected graph in the larger product. Rechecked continuation of both identities and the bounds $|\Psi|\le2d\le2Z^{10}|\Psi|$. No connectedness of the parameter test is claimed.

## RD32

**Simple zeros at boundary tests.** P 8.2–4 pp. 42–44, S7.1–2 pp. 18–19. Injectivity on the given copy alone would leave other nearby connected returns uncontrolled. [The analytic projection and deep restriction](primitive.md#6-the-class-submersion-and-a-simple-zero-at-each-closed-test) give a class submersion and identify the marked center for every nearby connected return. Distinct nearby labels give disjoint plaques. The logarithmic derivative estimate from [the finite-area recheck](../f/finite-area.md#untuning-and-a-direct-check-on-tangencies) and Rouché force order one. Rechecked the removable quotient at S8.3 even at cusp labels. Uses the published foliation and the separate copy correspondence.

## RD33

**Uniformity of the ratio.** S7.4–8.4 pp. 21–23. Neither equal defects across labels nor openness of record sets follows. [Only same-label representatives preserve defect](primitive.md#7-uniform-ratio-diameter-and-applications). Across labels use $Z/\Gamma_*$. Closure of the selected component restores strict geometry, leaving a penalty loss $S$ on its boundary. Rechecked the uniform $e^{S^5}$ estimate and $2k$ diameter using actual open balls. Preliminary finiteness may depend on the label and copy.

## RD34

**Tower and consumers.** S9 pp. 23–24 and P 1.1–2. [The 22 hand bounds](primitive.md#7-uniform-ratio-diameter-and-applications) start at $T_2$ and end at $T_{32}$ after logarithms are restored. See [RF19](../f/findings.md#rf19) for the separate checker limitations. Rechecked the square root in the diameter rate and the disk fraction at F 5.2. For P-LOCAL shrinking alone gives no area estimate. Both the [summable cover](../f/findings.md#rf21) and the [missing-disk proof](d-area.md#rechecking-the-assembly-at-f-pp-1119-and-p-p-4) work. The separate fiber input is retained for ambient local connectivity.
