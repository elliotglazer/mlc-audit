# Claims, conventions and proof dependencies

[Assessment and proof order](manuscript/assessment.md) · [Manuscript](manuscript/README.md) · [Applications](verification/APPLICATIONS.md) · [Conventions](CONVENTIONS.md) · [Research record](RESEARCH.md) · [Release](RELEASE.md)

## The question

Do the arguments in Manvir Jaswal’s four preprints of 21 December 2026 and the associated constants supplement support the claims below, allowing the clarifications and additional proofs identified here? The [five input digests](register/FILES.md) fix the versions, 314 PDF pages in all. In this guide F is the assembly, P the primitive paper, S its supplement, N the paper on nearly neutral cycles and T the unbounded satellite paper. The corresponding file codes are M, P, S, N and U. A statement in one of the five is available to another through the audited proof.

This is a mathematical audit. The [fifteen-section reading](manuscript/reading.md) distinguishes the original arguments from work supplied here. The [proof notes](verification/README.md) record the published inputs, direct proofs and restricted replacements. In particular no general theorem from an unavailable book, version of the theory of mapping schemata, or unreviewed manuscript is an extra hypothesis for the audited route. Questions of priority, whether the literature has settled every question mentioned in a survey section, and unrestricted statements beyond these applications are excluded. The scope does not encompass an audit of every proof in the cited literature. A concrete concern about a published proof is tracked in the [findings](FINDINGS.md).

Use $f_c(z)=z^2+c$ for $c\in\mathbb C$ and $M=\{c:\sup_{j\ge0}|f_c^j(0)|<\infty\}$. Write $D(a,r)$ for an open Euclidean disk and take all plane areas in Lebesgue measure. The level through a parameter is a whole copy containing it. List all proper levels by increasing period $p_j$, with $p_0=1$. The relative periods are $p_j/p_{j-1}$. Type refers to the last letter. An infinite list is the meaning of infinitely renormalizable here. Keep the [central and value phases](CONVENTIONS.md) distinct. Modulus is $\log(R/r)/(2\pi)$ for a round annulus, width its reciprocal, hyperbolic curvature $-1$ and angle in turns.

## F 1.1 and F 4.3

Every point of $M$ has arbitrarily small relatively open connected neighborhoods. The [assembly](manuscript/assessment.md) first constructs individual copies and verifies their order. It proves the global assertion case by case.

| Levels | Inference | Proofs and critical qualifications |
| --- | --- | --- |
| Finite | The finite-level parameter result of Yoccoz as stated by Hubbard | [R5–R6](verification/e/returns.md) and [B1](verification/e/bounded.md) handle the different tower conventions and crossed returns. |
| Infinitely many primitive | P 1.1–1.2 give shrinking and local connectivity. | [Amplification](verification/f/width.md) and [recovery](verification/f/recovery.md) allow arbitrary preceding satellites. |
| Eventually satellite with bounded ratios | Apply Dudko–Lyubich Theorem B to the original polynomial. | [B2](verification/e/bounded.md) includes the finite initial word in the bound. |
| Eventually satellite with unbounded ratios | Apply T 1.1 after one fixed prefix. | [The two record estimates](verification/h/h-first.md) and [the crossing](verification/h/h-chain.md) give shrinking. [The prefix](verification/c/composition.md) needs only uniform continuity here. |

At any proper component of period $p$ with center $a$, a simple tuning $\tau$ as in P B.1 is a homeomorphism onto its image fixing the prescribed center and root marks. For $y\ne1/4$ its central connected return at $\tau(y)$ straightens to $f_y$. Different phases are disjoint or touch only at the same marked $\beta$ point. With $\lambda$ denoting the equivalence relation of co-landing rational rays, [B.11](verification/b/Membership.md) tests $b\in\tau(M)$ by $\lambda(a)\subseteq\lambda(b)$ for $b\in M$ having infinite critical orbit and all finite cycles repelling. [B.15–16](verification/a/FIBERS.md) give $\mathcal F(\tau(c))=\tau(\mathcal F(c))$ for every $c\in M$ and the ambient neighborhood criterion for any family of such images with singleton intersection. The shorter [classical construction](verification/a/neighborhoods.md) also suffices for the towers in F. **After** F 1.1, [the converse](verification/final/d.md) proves global triviality of fibers and the singleton intersection for arbitrary infinite nests in F 4.3.

## F 1.2–1.3 and later consequences

* The boundary $\partial M$ has planar area zero. At every infinitely renormalizable $c$ there are $\kappa(c)>0$ and $R_i\to0$ with a disk of radius $\kappa(c)R_i$ in one hyperbolic component inside each $D(c,R_i)$. With all relative periods bounded by $b\ge2$ there is a single $\kappa_b>0$ for **all** $0<r<r_0(c)$ and all such $c$, with $R_i$ replaced by $r$. See [the fixed-prefix transfer and compact family](verification/e/bounded.md), [the depth index](verification/e/dl.md), [the final covering annulus](verification/final/h.md) and [the two uses of holonomy](verification/d/cross.md). The finite-level exception uses [Avila–Lyubich–Shen and the puzzle test](verification/d/d-area.md), [the first-copy comparison](verification/final/b.md) and [countably many charts](verification/f/finite-area.md).
* Each interior component is hyperbolic. Hyperbolicity is dense in $\mathbb C$ and holds for planar almost every $c$. For $c,c'\in M$, if every finite cycle of $f_c$ repels and $\lambda(c')=\lambda(c)$ then $c'=c$. See [the parabolic comparison](verification/final/d.md). For invariant line fields, the circle quotient and the ambient homeomorphism with Thurston’s model see [local dynamics](verification/i/dynamics.md), [the fiber proof](verification/a/FIBERS.md) and [the disk model](verification/d/d-model.md).
* For every $\epsilon>0$ only finitely many decorations of diameter at least $\epsilon$ occur across all proper copies $N=\tau(M)$ once the component containing the main cardioid and the components attached at $\tau(-2)$ are excluded. See [both cuts](verification/final/a.md). The [computability statements](verification/d/d-consequences.md) distinguish approximation of signed distance (negative in the interior) from exact arithmetic real-machine membership. The former is computable and the latter undecidable. For almost every $c$ the coefficient-oracle Julia pixel test is polynomial time per pixel with a bound depending on $c$. Its dyadic grid, two distance thresholds and input convention are given in that note and [H7](notes/H7.md).

## P 1.1–1.6 and S1.1–S1.2

For every primitive copy $N$ of period $p\ge2$, main component $H$, center $a$ and conformal radius $r$ at $a$, require
$$
D(a,r/4)\subset H\subset N\subset D(a,Cr),\qquad
\operatorname{diam}N\le4C\operatorname{diam}H .
$$
The squared diameters sum finitely over all primitive copies. On each strictly decreasing primitive chain $d_{j+l}\le8C\lambda^l d_j$ for diameters $d_i$ and $j,l\ge0$. For every $c\in N$ there is a central quadratic-like restriction $f_c^p:U'\to U$ with connected filled set and modulus at least one absolute $\mu>0$. The images $f_c^i(U')$ for $1\le i<p$ are disjoint from one another and from $U$.

At every parameter with infinitely many primitive levels the entire nest shrinks. The set of such parameters has area zero. Both $M$ at the parameter and the corresponding Julia set are locally connected. The closure of the critical orbit is a Cantor set of area zero on which the map is conjugate to addition by one on $\varprojlim \mathbb Z/p_j\mathbb Z$ over all levels. See [the collars and inverse limit](verification/i/phase-collars.md) and [Julia neighborhoods](verification/f/finite-boundary.md). No Julia local connectivity conclusion is drawn here for a general satellite tail.

For every primitively renormalizable $\psi$-quadratic-like $F$ at period $p\ge2$, $W(F)\ge c_0pW(RF)-p$. In the marked version P 3.1 the map is of this category or a planar pair holomorphic near the primitive cycle, with a marking and composite dilatation at most $21/20$ through time $8p$ as in P §2.4. Every annulus separating the whole cycle from the outer boundary has width at least $c_0pw-p$ for the local peripheral width $w$. See [the marked estimate](verification/f/width.md) and [its second calculation](verification/d/primitive.md).

The [explicit upper bounds](verification/f/constants.md) use
$$
c_0=2^{-2^{262144}},\quad T_0=10^8,\quad T_{i+1}=2^{T_i},
\quad C=T_{32},\quad \lambda=\sqrt{1-1/(64C^2)} .
$$
The tower is represented by its recursion. The qualitative argument needs only the existence of suitable constants. Separately, [the finite certificates](verification/i/certificates.md) and Reading §15 imply that any universal $C$ in the radius inequality exceeds $4.41361689757910$. The maximum in each of two certified examples exceeds the radius to the tuned tip.

## N 1.1, 1.3–1.4 and T Appendix A

For $z^d+c$ on the monic centered slice with fixed integer $d\ge2$ and $\delta>0$, put $A_\delta=\{\xi:|\xi|=1,\ |\xi-1|\ge\delta\}$. At any one parameter two distinct cycles of the same exact period cannot both have multipliers within a common $\eta(d,\delta)>0$ of $A_\delta$. The two closest points may differ. For every $\xi\in A_\delta$ the same $0<\rho(d,\delta)<1/2$ works for all exact periods. Each of the $d-1$ branches from a component extends from the attracting lens to an injective map on $D(\xi,\rho)$. Images of distinct branches at a common exact period are disjoint. The half-disk image diameters tend to zero uniformly with increasing period. No multiplier has a critical value in the disk. See [the off-one calculation](verification/g/G1.md).

For $d=2$ and $0<\epsilon\le1/2$, if the reduced attachment has distance at least $\epsilon$ from the integers and denominator $q>C(\epsilon)p$ with $p$ the component period, the limb lies in the inverse image chart on the quarter disk at the attachment multiplier, using $\rho(2,4\epsilon)$. Such limbs shrink uniformly with $p$. Infinitely many such steps give local connectivity. See [N §10](verification/g/G3.md). At multiplier 1 require a satellite component for a univalent continuation. The [near-one proof](verification/g/G2.md) and [first variation](verification/final/f.md) give T A.1. The chart of each satellite extends to $D(0,1+\kappa)$ with an absolute $\kappa>0$, univalent separately on each $D(\xi,\kappa)$ for $|\xi|=1$.

## T 1.1–1.3

From $N_0=M$ take successive satellite attachments at reduced angles $t_i\in(-1/2,1/2]$ of denominators $q_i\ge2$. At a strict record $p=q_j>\max_{i<j}q_i$, $j\ge2$, let $H$ be the main component of $N_{j-1}$, $s_H$ its conformal radius at the center, $\mu$ its continued multiplier and $k=q_{j-1}$.

* For the fixed $0<\theta<1$ of T 1.2 and $p$ sufficiently large, if $k<p^\theta$ or $|t_j|>p^{-\theta}$, the entire $N_j$ lies in the closed disk of radius $p^{-1/5}s_H$ at its root. See [the loop argument](verification/h/h-first.md) and [the uniform prefix check](verification/final/e.md).
* For any fixed $0<\theta<1$, if $k\ge p^\theta$ and $|t_j|\le p^{-\theta}$ with $p\ge p_0(\theta)$, put $q=\lfloor p^{\theta/2}\rfloor$. Uniformly on $N_j$,
$$
|\mu-1|<20\pi/q,\qquad 0\le\log|\mu|\le C/q^2,\qquad
\operatorname{diam}N_j\le Cs_H/q
$$
with an absolute constant local to T. See [passage](verification/h/h-passage.md), [root coordinates](verification/h/h-root.md) and [the continuous chain and separation](verification/h/h-chain.md). Simultaneous equality in the two tests belongs here.

For any initial copy, unbounded successive denominators imply shrinking to a single parameter and local connectivity there. Restore the fixed prefix after applying the record arguments. Uniform quantitative control over all prefixes is not part of this last transfer.

## Artifacts and limits

The [three volumes and their TeX sources](manuscript/README.md), [computations and tests](COMPUTATIONS.md), [application record](verification/APPLICATIONS.md), [findings](FINDINGS.md) and [cumulative research handoff](RESEARCH.md) belong together in the private repository. The release covers these five fixed files only. No change of visibility or external distribution is part of the audit. Earlier final-edition comparisons that remain open are explicitly recorded. The [historical W list](register/OPEN.md) shows which applications needed replacements. No judgment about the unrestricted original attributions follows from these replacements.
