# Additional objections at the assembled argument

The baseline here is the original [report and programs](https://github.com/elliotglazer/mlc-audit/tree/0ab63ff7f52304140afa48532ba7ef207bab1b3c/audit), read with the [intake register](https://github.com/elliotglazer/mlc-audit/tree/d09a04a42482067bd596852522dd6057c765a248/register). References to later arguments are to the retained versions in this collection. Findings RA through RH include the parallel readings and their earlier review hashes. These further entries record mathematical objections raised or revisited in the coordinating review.

## RI01

**A collar on the wrong phase.** P 1.3 and 1.5, MC-UNBR. A lower bound for an annulus at zero would not by itself give separated annuli at every forward image. [J1](phase-collars.md) uses that the *target* misses every other phase. Critical values of the required shorter iterates miss this target too. Lift the target by one conformal branch per phase. The central source has half the target modulus. The proof needs no disjointness of the lifted domains.

## RI02

**A cofinal sequence could miss some of the postcritical claims.** P 1.3–1.6, MC-TIME and MC-POST. [J1](phase-collars.md) proves uniform shrinkage over all phases, every compatible sequence of phases has a unique point, and this point is in the closure of the positive critical orbit. The inverse limit has no periodic element. Thus a first landing in the mixed nest cannot visit a periodic contact. The area proof uses holes at shrinking phase scales. Its conclusion concerns the postcritical set.

## RI03

**Julia points away from the critical orbit.** P pp. 29–31 and 52–54, P-JLC. Merely proving shrinkage at zero would leave both the other first landings and accumulation off the postcritical set open. [J1](phase-collars.md) and [J2](dynamics.md) give the required recurrence and empty-interior argument. [The finite-boundary proof](../f/finite-boundary.md) handles both cases, including approximants near old puzzle boundaries. See also [RA23](../a/findings.md#ra23).

## RI04

**Counting and indexing in the reference texts.** MC-ORDER and MC-POST. The two available author texts of McMullen differ in pagination. [J4](comparisons.md) gives a concordance and explains the quantifiers. Verification of a bound volume against either author file is still open. For current proofs use [the return argument](../e/returns.md), [the comparison of copies](../e/copies.md), [composition](../c/composition.md), J1 and J2.

## RI05

**The angular width normalization.** P 2.2 and 3.1, T 3.2. In a hyperbolic coordinate with curvature $-1$ one real translation period is $\ell$ and the logarithmic strip has height $\pi$. The reciprocal modulus is $\ell/\pi$. [J2](dynamics.md) compares the correct marked surfaces. [J5c](background.md) records the $2\pi$ period of a logarithm, which corrects the indexing of strips in Beardon–Minda Example 10.1 on p. 41. This does not give the same length on every postcritical complement.

## RI06

**A degree-two family need not have parameter degree one.** Report §15. [J3](certificates.md) verifies a disk bundle with proper total map, a compact parameter locus and two distinct labels. The center equation is univalent on the tested disk by the derivative estimate along chords. Its winding on a slightly smaller circle enclosing the locus gives parameter degree one. These are the separate hypotheses in Douady–Hubbard II and IV.

## RI07

**Bounding the whole copy instead of the branch in a disk.** Report §15. [J3](certificates.md) works on the classical punctured copy. The finite strict phase conditions are relatively open there by upper semicontinuity, once the two central restrictions are identified. The parameter locus is closed, so connectedness and the center give inclusion. Continue to the root and use parameter injectivity for equality. Disjoint phases at every point exclude a satellite root. The occurrence of the single-copy part of Milnor 8.2 here can be discharged by [B §§2–5](../b/boundary.md) without composition.

## RI08

**A sampled tip need not be extremal.** Report §15. The two exact certificates give strict lower bounds even without any assertion of extremality. In fact the local coordinate in the last argument has a simple zero, by the two nonvanishing factors in [J3](certificates.md). The model directions on successive scales give points farther out than the marked tip. The conclusion is a strict lower bound for an admissible universal constant. No claim of optimality is made.

## RI09

**Unchecked factors in a height calculation.** Report §4. The original routine propagates input bounds. The [sensitivity study](../f/constants.md) exhibits three reductions that passed that propagation. [Additional product comparisons](../../checks/majorants.py) now reject all three, with [three more negative controls](../../checks/majorants.txt). [The analytic check](../d/primitive.md) and the arithmetic comparison both use the original larger allowances. This affects the quantitative audit of S, independently of the qualitative assembly of F.

## RI10

**A density obstruction has a side.** F §1 and F 1.2. [J4](comparisons.md) checks the planar density ratio at a strictly preperiodic parameter. A disk of radius comparable to the scale *inside* an attracting component in $M$ would force a positive lower area ratio. Exterior disks do not. A Cremer example of positive Julia area is a statement about a different plane. See [the boundary proof](../d/d-area.md) for the order of the area argument.

## RI11

**A factor two in real scaling.** P p. 2, HGG-WINDOW. At the superstable parameter, Hunt et al. use $q=f''/2$ on p. 45. A heuristic term on p. 46 has an additional half. [J4](comparisons.md) expands directly, removes the critical factor from the derivative product and obtains $2r$ per unit of the scaled parameter. No real window distortion bound enters P 1.1.

## RI12

**Lifting at a local branch point.** B §5, [RB22](../b/findings.md#rb22). A component cut out by straightening need not be a disk. Count winding of every loop in larger punctured coordinate disks before taking the root. [The corrected local argument](../b/boundary.md) and [the target-side count](../g/tuning.md) give two checks at this step. Both precede multiplication of words.

## RI13

**Using the answer to define the order.** F pp. 7–11, P B.11–16 and T §2. A statement of associativity alone would leave the order of factors, individual embedding and exceptional roots to check. Use [strip geometry](../c/strip.md) before identifying survivors, [individual straightening](../b/boundary.md), [finite tests and composition](../c/composition.md) and [the check of marks](../h/words.md) in that order. The deletion proof at beta-type parameters uses rational landing before any global extension. The converse for arbitrary intersections in F 4.3 is subsequent to F 1.1.

## RI14

**A direction of an inverse map in the bounded case.** F pp. 15–18. [B4–B7](../e/bounded.md) and [X1–X5](../d/cross.md) use genuine local holonomy to find an attracting germ. The uniformly bounded extension agrees on the relevant connected locus and can have a radius depending on the initial word. Only after fixing that radius does the first-crossing argument start. [D1–D4](../e/dl.md) keep the direct and grouped renormalizations distinct. No common lower bound for the starting radii is inferred.
