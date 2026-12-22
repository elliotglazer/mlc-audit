# Objection index for multipliers, limbs and the tuning cross-check

22 December 2026. N and T are the 21 December v2 files identified in [G1](G1.md). [G4](G4.md) lists editions, links and comparison limits. The following are review dispositions. A supplied repair does not imply an issued erratum.

## RG01

**Milnor 2000, Astérisque 261, Lemma 5.2 p. 304.** The enumeration of the closure misses exact-period $n$ parabolic cycles with multiplier of order $r>1$. At $c=-3/4$ the fixed point $-1/2$ belongs at exact period one and at formal period two. [G2](G2.md) counts the roots of every iterate near the lower-period cycle, then applies Möbius inversion. Keep the exact orbit at $n$ and add the satellite collision at $nr$. This repairs the input to Milnor 6.3–6.5, P p. 59 B.2, N 9.1 and T A.8–9. There can still be ramification upstairs when points are marked.

## RG02

**N 1.1, 1.3 and §§6–9.** A fixed-period critical-value exclusion does not imply a uniform enlargement or injectivity after projection to the parameter plane. The multiplier-zero row of a transversality theorem also has a simplicity restriction. [G1](G1.md) proves the fixed-differential, mass and two-cycle obstructions before passing to covering sheets. A center is simple in the critical orbit relation by squarefreeness, with multiplier order $d-1$. The chart at a unit point stays a fixed positive distance from 1 in this argument. T 2.1 requires the independent quadratic satellite extension there. No conclusion compares arbitrary unequal periods.

## RG03

**N 2.1(c), p. 14, T (2.8), pp. 43, 117.** Confusing the reciprocal metric constant, area density and path density changes the estimates. Motion marks in a bounded Euclidean disk can approach a puncture. [G1](G1.md) verifies $\rho(-1)=4\pi^2/\Gamma(1/4)^4$ at curvature $-1$ and the area argument. [G3](G3.md) uses a last crossing of a fixed outer radius to control both forward and inverse displacements uniformly in T 20.1. The sharp constant is independently derived. Full Hempel and Kraus–Roth–Sugawa journal comparisons remain open.

## RG04

**T Appendix A.2 pp. 137–138.** The compact cusp-radius constants need the argument $a=1-\varepsilon'$. A nearest old mark might be $b_m$ itself. Use $\min(h_1,c(a)\varepsilon)s_m$ for the lower bound and $2\max(1,C(a))s_m$ for the upper spacing estimate. Start the continuation off both limiting discrete sets. [G2](G2.md) rechecks (A.5), the switched sibling contradiction and identity continuation using [G1](G1.md). These are local repairs to the stated choices.

## RG05

**N 6.3–7.2 and T A.3 pp. 143–150.** Counting all inverse nodes without identifying repetitions would give an invalid sum. A zeroth-order identity limit alone would allow a degenerate first variation. [G1](G1.md) counts distinct branches at each depth. [G2](G2.md) proves the overlap bound by the phase action, extracts the first variation on an annulus, and tests the transported differential only on the chosen disk in (A.27). The final winding test excludes both orientations after the nearest-edge reversal. The estimates are on compact sets with fixed margins.

## RG06

**T A.5–8 pp. 151–157 and E13.** At an interior center the inverse lifts must give disjoint area tests. At a terminal cusp the stabilizer must be counted just once. [G2](G2.md) treats the trivial deck case directly and the nontrivial case by displacement, with integer translations exactly the cusp stabilizer. Properness over multiplier space and continuation by bounded simple roots over parameter space are separate. This supplies the Harnack estimate on p. 156 and the embedded disk used in T 2.1. The absolute extension through 1 concerns satellite components.

## RG07

**Levin 2009, Definition 5.1 and Theorem 5.** The preprint p. 13 uses periods at most $n$. The journal pp. 294, 297–299 use exact period $n$ and explicitly apply $\psi_W$ to the multiplier set. [G4](G4.md) records this change. [G3](G3.md) proves the parameter containment of N 1.4 and §10 directly. The logarithmic univalence domain of Levin Theorem 4 is smaller than the holomorphic extension domain.

## RG08

**E10 and Levin 2009 pp. 286, 298–299.** A signed numerator can give a negative diameter bound. Conjugate the angle and component to use $|a|$. The auxiliary sine inequality following (23) fails near $\pi$ and the needed estimate is $|\sin(\theta/2)|\ge|\theta|/\pi$ for $|\theta|\le\pi$. Use local logarithm determinations across a seam. [G4](G4.md) compares the 2011 Theorem 5 with this reading. N Remark 10.2 has the independent large- and bounded-period estimates in [G3](G3.md). The historical proof across logarithmic seams has not been certified here.

## RG09

**Levin 2011 Theorems 1, 2, 7 and 2014 addendum Theorem 1 pp. 1171–1172.** The strengthened convergence test uses bounded $|t_m|Q_m$. MLC adds positive $\limsup q_m/Q_m^2$. The further summability conditions concern Julia sets. [G4](G4.md) separates the earlier log-infimum and exponential tests, the selected nonprimitive levels in Theorem 1 and the full limit $q_m\to\infty$ in Theorem 2. These criteria do not prove the arbitrary unbounded-denominator claim of T.

## RG10

**Hubbard, Theorems I.A–B p. 470 and Proposition 3.5 p. 476.** Universal transitivity before I.B fails for the second iterate of the basilica at its separating fixed point. The logarithmic strip has imaginary width $\pi$, the union must include index zero, and the lifted shift is $i+p+lq$. [The direct proof](tuning.md) §§1–2 uses one cycle, a chosen simple generator and the flat torus area. It gives the exact $1/q$ factor needed in N §10 and the limit at the deleted root. It does not require the stronger count of all cycles.

## RG11

**Milnor 9.1–9.3 pp. 322–325 and the optional global embedding.** A branch chosen in one satellite wake needs identification on arbitrary continuation. [The direct proof](tuning.md) §§3–5 counts one interior fixed point throughout the open wake using high equipotentials, including escaping parameters. The Jordan wake gives a single cluster at the root. Fixed nonzero ray rotation cannot accumulate there by RG10, so the clopen separation test gives connectedness after root deletion, including the zero portrait at $1/4$. This rechecks N §10, T 2.3 and the continued mark of [the global proof](../b/boundary.md). It assumes the separately checked moving ray pairs in [the strip proof](../c/strip.md).

## RG12

**Milnor 8.2 p. 321, DH85 IV and E01.** A hybrid conjugacy near a filled set need not extend a boundary parametrization, and independently chosen local straightenings need not agree outside their loci. [The direct proof](tuning.md) §§4–6 verifies rotation by nontangential limits and first equipotential hits, the $1/4$ limit even when the actual period drops, the auxiliary source for short lifts and the intrinsic positive degree by taking a continuous root on a punctured disk. This supports the individual marked embedding and P B.11. It leaves composition and uniqueness for other possible embeddings to separate checks.

## RG13

**T 15.5–16.9 pp. 76–89 and 17.6 pp. 96–97.** Omissions at varying time require $(M+3)|\mu-1|\to0$. The larger derivative domain of 16.8 uses only the input inverse and the step integrals. The output inverse is taken on the reduced domain. Keeping the factor $(F'+1)/2$ cancels the first-order term and gives $\tau-\beta+O(1/l)$ in 16.9. [The cross-check](cross.md) verifies the directed sign and the compact-scale motion with cutoff $J_0$ fixed before the deficit and final denominator. No uniform quasiconformal bound as $J_0$ diverges is needed.

## RG14

**T §§18–22 pp. 104–133.** A new inverse choice at each return, doubling diameter at every branch or treating a last auxiliary point as a genuine visit could lose the estimate. [The cross-check](cross.md) verifies a common $d_J$, component membership with $|y_i|\le c_\Omega J/20$, a linear inverse diameter bound, both signs at the two ends, the $q^{-1/30}$ margin up to logarithms and overlap in sibling turns. No additional failure was found. F 3.4, 5.3 and P B.16 require the stated radius versus diameter distinction, one fixed prefix for uniform continuity and its separate quasiconformal extension to restore round disks.

## RG15

**Historical scope.** [G4](G4.md) identifies nine full final-edition comparisons still open, a separate unavailable preliminary Epstein manuscript and the scope of the comparison data. E11 and E12 remain applicable to crossed returns and signed continued fractions. The finite BG22 table and limiting distributions of critical parameters do not imply any extreme multiplier-value bound. The new N and T checks use the direct arguments above. The separate multibrot preprint is checked only for the statements reported by F.
