# Objections and revision history for rational laminations and the copy criterion

Scope is the [d09a04a baseline](https://github.com/elliotglazer/mlc-audit/tree/d09a04a42482067bd596852522dd6057c765a248), especially [topic 11](../../register/topics/11.md), KW-CLOSED in [topic 10](../../register/topics/10.md) and P Appendix B, checked through 22 December 2026. [Applications §§2–6](Applications.md) fixes manuscript and source hashes, pages, URLs, identifiers and downstream uses. All references to Inou–Kiwi are to arXiv v2, and to Kiwi alone are to the 1997 preprint unless specified. The corrections concern those versions. They do not assert an error in an uninspected edition. D denotes a direct replacement at the consumed scope. Initial audit findings are retained in [E01–E13](../../FINDINGS.md).

## RB01

**Source identity and degree two.** The Adv. Math. 2012 printing and Contemp. Math. 2001 successor were unavailable for full comparison. Neither metadata nor a common title certifies identity. The Inou–Kiwi abstract emphasizes $d\ge3$, but pp. 5, 16, 24 include $2$. The finite critical orbit hypothesis applies to the **reference** center, whereas B.11 uses comparison parameters with infinite critical orbits. [Applications §§2–4](Applications.md) records D for all eleven formerly W applications, C for IK-LOCUS and V for GM-REG with the location fixed in RB04. Rechecked P235–271 at these scopes. The edition comparisons remain open independently of the mathematical replacements.

## RB02

**Unlinked classes and degree.** P B.4, IK-CLASS and IK-DEG, Definitions 3.5–3.10 and Proposition 3.7. One cannot silently identify all boundary angles with the closure of the irrational ones. Nor does one-sheetedness prove that every auxiliary infinite class has a quotient circle. [Generator §§1–2](Generator.md) uses the retraction and rational gap ends on the actual closure. The [second reader's A1 test](../a/cross.md) gives a uniform gap bound below a half turn. Any infinite class must eventually meet the central one, so the single-sheet maps give homeomorphic quotient circles by backward induction. Rechecked degree two exactly at the central class and every subsequent use in B.5 and B.13. This is a quadratic-center result.

## RB03

**First return and the internal coordinate.** P B.13 and B.11, IK-RETURN and IK-MARK. [E03](../../FINDINGS.md#e03) covers Definition 3.11 p. 21. Definition 3.14(ii) p. 22 also writes $d\theta$ where the return on a class requires $d^{\ell_v}\theta$. In the period-two example the former can be outside the domain by landing in the next class. Use the first positive time $p$ and §1.9 with Remark 3.16. [Applications §4](Applications.md) and [Membership §4](Membership.md) check the resulting quadratic return and induced access at both compared parameters. No general correction of the schema theory is inferred.

## RB04

**Basic-region locator.** GM-REG at P251 cites the region separation used to produce a generator. Goldberg–Milnor 1993 Theorem 3.3 is on printed p. **65**, PDF 16. Page 66 starts the proof. [Generator §3](Generator.md) checks the monic iterate, the $p$ distinct interior fixed marks and the separating stars. The locator correction leaves the choice at P §B.6 valid. No assertion about arbitrary boundary fixed points is needed.

## RB05

**Finite support and one common depth.** P B.5, IK-SUPPORT and IK-GEN, Definitions 4.1 and 4.8. [E04](../../FINDINGS.md#e04) gives the obstruction at $1/6$ to adjoining all singleton classes before pushforward. [Generator §3](Generator.md) works on the actual permuted supports and their complete pullbacks, then restores the diagonal in the equivalence hull. Choosing one depth above every required separation checks degree on every forward critical class, including endpoints of the angular traces. Rechecked B.12 for every finite depth. No infinite graph or uniform parameter neighborhood is used.

## RB06

**Reconstruction from limits.** IK-CLOSE, Corollary 4.11 proof p. 29 and P B.5. The uniterated $L'$ need not contain a critical element when its first critical image is $m_d^n(L')$. For the basilica take $L'=v_1$, $n=1$. [Applications §4](Applications.md) records the counterexample. [Generator §4](Generator.md) reconstructs each pair by finite chains of limits of actual graph pairs, lifting approximants at preperiodic vertices. The arbitrary relatively closed relation need not lift, and closure alone need not be transitive. Rechecked the necessity implication in B.11 for every allowed initial separating set. The general Corollary 4.11 is outside the replacement.

## RB07

**Rational closedness.** P256 and the primitive exterior use a limit of rational pairs without assuming local connectivity. Kiwi Proposition 11.4 and Lemma 13.1 were not carried over by edition identity. [KW-CLOSED §§1–3](KW-CLOSED.md) uses a graph of rotating stars, compact pullback inclusion, eventual degree stabilization and a fixed-label count in a straightening. It proves continuity at rational angles in the rational subspace. Rechecked both B.11 after all finite-depth tests and [P4a](../a/PERIODIC.md) at one fixed nonparabolic polynomial. Irrational limiting angles and varying polynomial limits are outside the claim.

## RB08

**Phase transport and repulsion.** P B.6–B.8. A hybrid conjugacy need not preserve a repelling multiplier, and a phase union need not be connected. [Membership §1](Membership.md) proves properness factor by factor, pastes real arguments on the marked contacts to prove fullness, uses strict hyperbolic expansion outside the union, and transfers repulsion by contracting local inverses. Rechecked preservation of the all-repelling infinite-orbit locus in B.11 and B.15, including separate treatment of the cusp. Arbitrary crossed contacts are handled separately in [R1–R4](../e/returns.md).

## RB09

**Deletion and actual critical hits.** P B.9–B.10 and B.12. The polynomial equation for a hit has other possible roots. Delete only sources of actual hits for each fixed depth. An invariant tail identifies the eventual image with $\beta$ in the straightening. [Membership §1](Membership.md) checks the single dyadic access, Tan Lei 1992 Lemmas 2.3 and 2.15 and Theorem 2.18 for $k=1$, the cusp separately, and the finite deletion argument. Rechecked the common regular inverse branches on the connected remainder in B.12 and the analogous finite tests of [composition §2](../c/composition.md). No simultaneous infinite deletion is asserted.

## RB10

**Nonprimitive admissibility.** IK-LOCUS, IK-EXIST, P B.11–B.13. A compactness remark cannot identify an arbitrary simple copy. A shared Fatou boundary point is also different from a critical rational class in Proposition 5.10(ii). [Applications §4](Applications.md) checks all orbit classes and both tests of Lemma 5.13 at every finite depth. The center has no Julia critical element and the target has no critical rational landing. [Membership §§2–3](Membership.md) independently constructs the required return including for satellites. No primitive-only equality, global locus identity or family part of Lemma 5.13 is used.

## RB11

**Paired lifts and side tests.** P B.11 sufficiency. Inclusion of rational equivalences need not prevent unrelated vertices from merging. For each of the two individual boundary pairs, all preimages are regular and two lifts of the same ray cannot land together there. [Membership §2](Membership.md) therefore recovers the exact pairing. Negation puts zero on the long side and crossing parity determines the side of each positive iterate. Rechecked both characteristic and inner lines, also for a satellite, with exponents $pj+1$ starting at $j=0$ as in [E01](../../FINDINGS.md#e01). This does not require equality of whole new and reference graphs.

## RB12

**Exact central filled set.** IK-SECTOR, Definition 3.4 p. 17 and P B.13 p. 64. Open sides could lose vertices and forward containment would not give the stated equality. [Membership §3](Membership.md) proves full central preimage using both lifts of each line, then equality in the value phase using the $2^n$ inverse labels over the outer fixed access and density by Montel. The empty-interior step is [J2](../i/dynamics.md). Rechecked centrality, connectedness and the conformal change of phase for B.14 and both inputs of B.11. General schemata and arbitrary parameters outside the specified locus are not covered.

## RB13

**Marking and uniqueness.** IK-MARK and IK-UNIQ, Theorem B p. 10, P B.11 and B.14. Affine uniqueness alone does not construct an access or give parameter injectivity. [Membership §4](Membership.md) transports each allowed invariant tail by a lifted logarithm, then interpolates at fixed height with endpoint control. The common restriction has degree two, with both old filled sets recovered by inverse saturation and Montel. The normalized label is the inverse coordinate of a single embedding by [boundary](boundary.md). Rechecked the comparison with the arbitrary simple tuning using B.8 and the already established necessity direction. Only injectivity on the required all-repelling locus is asserted here.

## RB14

**Closed disks and parabolic direction.** P B.2–B.3. Milnor 5.2 p. 304 incompletely enumerates the exact-period case with nontrivial root-of-unity multiplier. [Cross §1](cross.md) avoids the enumeration by a resultant and openness of the multiplier, treating multiplier one separately. See also [G2](../g/G2.md). In the class comparison a satellite parabolic has the rational relation of its rooted component, not its parent, by Schleicher 2000 Corollary 5.3 and the remark on p. 438. [Periodic §3](periodic.md) rechecks the direction for FIB-CLASS. This does not require density of hyperbolicity.

## RB15

**Periodic versus preperiodic walls.** FIB-EXC and P B.3. Tan Lei 1992 p. 715 counts $k$ accesses at the eventual periodic image, while the auxiliary periodic tree vertex has two. [Periodic §1](periodic.md) checks the terminal-edge construction, a direct first-critical-encounter proof and $m=-2$. Varying the initial neighborhood gives periodic pairs distinguishing marked parameters by limiting extrema. Increasing the pullback depth in one fixed construction instead gives strictly preperiodic walls for $n\ge1$. Connectedness and the first distinction confine the periodic-side intersection. Rechecked [P1–P2](../a/PERIODIC.md) and the uses at B.3, B.9. This avoids inferring pair separation merely from local connectivity at a point.

## RB16

**Primitive exterior.** FIB-EXC, [FIBERS §2](../a/FIBERS.md). A simultaneous dynamic separator, absence of critical values on the pulled-back face, and persistence at other parabolics all require checks. [Cross §2](cross.md) checks the primitive pullback. [Periodic §2](periodic.md) checks P4a, where a satellite closed side inside the auxiliary open wake keeps the target portrait repelling throughout the connected intersection. P2 excludes critical encounters. Continue one pair at a time, then apply RB07 at a fixed nonparabolic member. Rechecked B.3 without the 2017 recital or the 2004 chapter. This argument uses the primitive return period and does not cover the satellite root by the same pullback.

## RB17

**Outside points and open neighborhoods.** P B.15–B.16. The component equality in [Membership §5](Membership.md) gives whole-fiber membership, also excluding an entire fiber through an outside point. It does not promise a single line separating that point from the entire copy. Closed connected sides alone would not give relatively open connected neighborhoods. [Cross §3](cross.md) checks replacement by satellite pairs, finite open intersections, and cuts through one or two multiplier disks. Rechecked [Applications §6](Applications.md) for P pp. 48–49, T §22, N070 and F029–030. N uses the singleton intersection. These implications do not prove the geometric estimates.

## RB18

**Global converse and Orsay numbering.** F §§4, 6. The typeset 2007 Orsay XXII pp. 174–176 points to Proposition 1 where the finite-address condition is in Proposition 2, and to Proposition 3 where the triple-angle inequality is in Proposition 4. [Cross §4](cross.md) checks the two dyadic arguments and the tripod cuts. [Periodic §3](periodic.md) checks that three boundary points exist even if a nondegenerate fiber meets a nonhyperbolic interior component, avoiding a prior hyperbolicity assertion. The converse uses global MLC as a premise. It concerns actual landings and gives no preassigned abstract quotient identification.

## RB19

**Existence of an individual copy.** Milnor 8.2 p. 321 states the embedding without a proof there. Membership §§2–4 originally invoked that published statement. [Boundary §§1–2](boundary.md) instead starts with the survivor set of [strip §§2–4](../c/strip.md), using (3) as a definition. The immediate value basin places the center in the strip, and Milnor 9.2–9.3 continue the other fixed point on the connected open limb. Rechecked the two distinct fixed points, exclusion of the model cusp and multiplier coordinates on the component. The direct proof uses the published orbit and limb results of §9 separately from §8. Composition is treated in [composition §§1–3](../c/composition.md).

## RB20

**Stability of the connectedness locus of the thickening.** A pointwise return need not by itself furnish the local families needed for DH85 II. [Boundary §3](boundary.md) continues the smooth preimage boundary over a parameter disk, verifies properness, and uses an auxiliary thicker source for short inverse lifts. Two-sheet exhaustion and uniform expansion at the contact force exact equality of the local filled set and the closed-strip set. Rechecked both vertex hits, parameters outside $M$, and exclusion of a constant local chart before applying DH85 IV Theorem 4. No common tubing near the deleted root is required.

## RB21

**Root limit and cyclic labels.** The multiplier of a repelling point need not transfer by hybrid conjugacy. Distinct curves could a priori have the same exterior label. [Boundary §4](boundary.md) proves distinctness for a rotating cycle by first equipotential hits and cyclic adjacency. Hubbard I.B p. 470 is applied separately to the two polynomials. The transitivity wording on that page cannot be universal, but both rotations here are nonzero exact quadratic returns, so Milnor 2.7 supplies transitivity. I also checked the [direct one-cycle proof](../g/tuning.md) §§1–2 at SHA-256 `ec361f26791e04cfff129f29042115777fd65458eef28014ba214d9634313b65`. The lifted translation index and the cylinder area inequality give the precise denominator independently of the index wording in Hubbard Proposition 3.5 p. 476. Rechecked the convergence of the model parameter to the cusp including a period drop, hence properness away from the root. There is no asserted uniform control of hybrid dilatations.

## RB22

**Lifting on a possibly multiply connected source.** DH85 IV Proposition 17(b), pp. 322–323. The smaller source component $V$ need not be a disk. In [boundary §5](boundary.md) compute every loop's winding in larger punctured coordinate disks with just one source preimage of the mark. This gives the required divisibility by the local degree, then the lift extends across the mark with degree one. The resulting sheet count near a nonisolated target is intrinsic across charts. Rechecked global degree one at the center, the compact extension, and the use as inverse in B.11 and as individual input to composition. The charts need not agree outside the connectedness locus.

## RB23

**Revision record.** The following are SHA-256 identifiers. [Cross §5](cross.md) preserves the two reads of the fiber argument and the exact hashes before and after the resultant and Orsay changes. The [reciprocal check](../a/cross.md) records the review of the original generator and the quotient-circle refinement. Edition checks and the two remaining source comparisons are as in RB01.

| Evidence | Revision and recheck |
| --- | --- |
| [Generator](Generator.md) | `e2d4ca5b295702215c15bdac1f92cef7ae5cb50d34f3c9344a32122781871ccf` before A1. `d21d65e66b3d56cd0cccbfe8b23f374014b1abbb3304b82bba57d8867842f1df` adds RB02. Rechecked the first positive return, common depth and reconstruction. |
| [KW-CLOSED](KW-CLOSED.md), [Membership](Membership.md) | `7486ef423a976a59bee31ae2387b0102077f224df0b42687d85c6698c8fefdd1` and `512fd98847beed911b15cf727e7e5bca0501ee973cb0404df46ccf962e6a7693`. The independent embedding argument supplements the original published-statement route. |
| [Periodic proof check](periodic.md) | `e86b9d9a2adb5f6f557a1a7d8b37a65d769e8078f7ddfce79e3e4acf69339f60`. Read P1–P5 at `f1bf0145642aabafee6bff4bed708d9af822cd96d87e6c827685dc6a2a4b6f02` and rechecked the P4a display correction at `963fc037b6253fbd5e4a2ef99921b7fd7c0f53328163217163453890bb922da7`. |
| [Boundary](boundary.md) | `ed32a803a193dbb1b0529c7eb1eeddf9a183ca1a2d9bd89e4e8698863b60a26c` contained the embedding proof. The final `b1ef6481f404d443ddf3d61ffcc7adb94417b96d6bc658032fbb548655e4c4de` adds the RB21 qualification and RB22 winding argument. I rechecked these and the tuning reviewer also checked the revised lift. |
| [Strip](../c/strip.md) and [composition](../c/composition.md) | Rechecked the finite-circle smooth approximation in strip `5e08017aa3cfe1e12706b191e451b5a42d462837a5f4a146625be1f2d7926fbd` after `0879827cd2f858a97aa8a0094fba738fccb39d942e812f9a015259cf4b84adc0`. Checked composition §§1–3 at `2de74ac85d6a803414fc76d3a9cc1fdbca5f150bc82ce5f53680ea003345be59` for this interface, taking [R1–R4](../e/returns.md) at their indicated scope. No independent certification of all later factorization steps is made here. |

The [application record](Applications.md) `956633e41f329db39a111f3bfc5101c3ff0c4de67b7312157d65766ae79ee4cd` and the [fiber cross-check](cross.md) `92b1e883c4484af70dfaa56a67a8ada85959104bdd3bd760ebfa90d5d908d2bf` retain the earlier assessments. The new arguments are audit evidence and leave the original five manuscripts unchanged.
