# Scope and dependencies

[Read the audit](audit/jaswal-audit.md) · [Theorems](register/README.md) · [Research guide](RESEARCH.md) · [Conventions](CONVENTIONS.md)

**Snapshot of 22 December 2026.** The object under review is the argument for $M=\{c\in\mathbb C:\text{the orbit of }0\text{ under }z^2+c\text{ is bounded}\}$ in four specified preprints by Manvir Jaswal. P has a separate constants supplement S. Their 314 PDF pages define the version boundary. The [file inventory](register/FILES.md) gives individual hashes under M, P, S, N and U. Here M and U as file identifiers mean F and T respectively.

The question is whether the arguments in those versions support their stated conclusions. The review takes the cited theorems subject to the [application checks](register/APPLICATIONS.md) and their stated limits. A favorable reading of the argument remains conditional wherever a required outside input is unresolved. The manuscript claims below describe the targets being audited.

## F 1.1 and the logical order

Every point of $M$ should have arbitrarily small connected relative neighborhoods. List levels with [LY-WORD](register/topics/12.md#ly-word) and classify their final letters by [LY-LAST](register/topics/12.md#ly-last). The four cases of F §4.2 have the following dependencies.

| Levels | Input in the manuscript | Checks used in the audit |
| --- | --- | --- |
| Finite | F 3.1, the parameter theorem of Yoccoz | [YC-FIN](register/topics/01.md#yc-fin), [MC-TOWER](register/topics/08.md#mc-tower), [DL-COPY](register/topics/01.md#dl-copy) |
| Infinitely many primitive | P 1.1–1.2, §§2–10 and Appendix B | [P-WIDTH](register/topics/25.md#p-width), [P-DISK](register/topics/25.md#p-disk), [P-LC](register/topics/25.md#p-lc) |
| Eventually satellite, bounded relative periods | F 4.1–4.2 and DL26 B on the original map | [P-NO-ROOT](register/topics/25.md#p-no-root), [P-REPEL](register/topics/25.md#p-repel), [DL-TYPE](register/topics/01.md#dl-type), [DL-MLC](register/topics/01.md#dl-mlc) |
| Eventually satellite, unbounded relative periods | T 1.1–1.3 and §22, after one fixed prefix | [T-TAIL](register/topics/25.md#t-tail), [T-RECORD](register/topics/25.md#t-record), [T-SHRINK](register/topics/25.md#t-shrink), [P-LC](register/topics/25.md#p-lc) |

F 4.3 deduces singleton intersection after global local connectivity via [FIB-PER](register/topics/07.md#fib-per) and [FIB-GLOB](register/topics/07.md#fib-glob). P B.16 and T §22 require the other direction earlier. For the printed route track [FIB-EXC](register/topics/07.md#fib-exc), [FIB-TUNE](register/topics/07.md#fib-tune), [IK-EXIST](register/topics/11.md#ik-exist), [IK-UNIQ](register/topics/11.md#ik-uniq) and [FIB-LC](register/topics/07.md#fib-lc). The alternative for classical copies in audit §1 proves an inclusion. The identity for arbitrary simple tunings in B.15 has a wider scope.

## F 1.2 and later consequences

The boundary of $M$ should have planar area zero. At every infinitely renormalizable $c$, there should be $\kappa(c)>0$ and radii $R_i\to0$ with a disk of radius $\kappa(c)R_i$ inside a hyperbolic component in each $D(c,R_i)$. Under the relative-period bound $b$, a single $\kappa_b>0$ should work for every sufficiently small radius, with threshold allowed to depend on $c$.

The finite-level part uses [SHI-BOUND](register/topics/19.md#shi-bound) and the alternative [AM-NULL](register/topics/19.md#am-null). Disk estimates use [P-DISK](register/topics/25.md#p-disk), [T-DISK](register/topics/25.md#t-disk), [LY-EXT](register/topics/12.md#ly-ext) and, for all sufficiently small radii, [DL-BEAU](register/topics/01.md#dl-beau), [LY-DISK](register/topics/13.md#ly-disk), [LY-HOL](register/topics/13.md#ly-hol), [LY-SEQ](register/topics/13.md#ly-seq) and [LY-RADII](register/topics/13.md#ly-radii). Audit §§2 and 14 explain which holonomy supplies a connected germ and which extension has a uniform distortion bound.

F §6 has extra dependencies. See [MC-LINE](register/topics/09.md#mc-line) for invariant line fields, [FIB-CLASS](register/topics/07.md#fib-class) for combinatorial rigidity, [LB-MINOR](register/topics/19.md#lb-minor) for the proposed quotient, and [H6](notes/H6.md) and [H7](notes/H7.md) for decorations and computation. These consequences are not inputs to F 1.1.

## Estimates used in the assembly

**P.** For every primitive copy $N$ with main component $H$, center $a$ and conformal radius $r$, P 1.1 asserts $D(a,r/4)\subset H\subset N\subset D(a,Cr)$ with absolute $C$. It also asserts square summability and uniform exponential decay along primitive subnests. P 1.4 gives $W(F)\ge c_0 pW(RF)-p$ at each primitive period $p\ge2$. The analytic recovery of a copy still needs P §§6–10. The argument allows disconnected nearby returns. See audit §§3, 12–14 and [H3](notes/H3.md). The dynamical conclusions of P 1.3, 1.5 and 1.6 use the postcritical set and first landings. See [P-JLC](register/topics/25.md#p-jlc), [H5](notes/H5.md).

**S.** The additional targets are $c_0=2^{-2^{262144}}$ and $C=T_{32}$ with $T_0=10^8$, $T_{i+1}=2^{T_i}$ and $\lambda=\sqrt{1-1/(64C^2)}$. Audit §4 gives the estimates and records the precise role of the integer checks. The qualitative proof in F needs existence of constants. Neither their expansion in decimal nor a useful numerical upper estimate is asserted here.

**N.** Fix $d\ge2$ and $\delta>0$. The charts in N 1.3 have a common radius $\rho(d,\delta)>0$ for all periods and all unit $\xi$ at least $\delta$ away from 1. One controls all $d-1$ inverse branches, disjointness at a common exact period, uniform half-disk shrinkage as the period grows and exclusion of critical values. See audit §5, [N-CHART](register/topics/26.md#n-chart), [N-DICHOTOMY](register/topics/26.md#n-dichotomy) and [H8](notes/H8.md). T Appendix A supplies the additional quadratic result near 1.

**T.** Start at $M$ for the quantitative record statements. Let $j\ge2$, $p=q_j>\max_{i<j}q_i$ be sufficiently large and $H$ the parent. For the fixed exponent $\theta$ in T 1.2, if $q_{j-1}<p^\theta$ or $|t_j|>p^{-\theta}$, the entire copy lies within $p^{-1/5}s_H$ of its root. Otherwise T 1.3 bounds its diameter by $Cs_H/\lfloor p^{\theta/2}\rfloor$. Equality in both tests belongs to the latter case. The proof depends on the multiplier extension, uniform loop control, and the sibling-ray and root arguments in audit §§5–11. Return to arbitrary starting copies by [T-TAIL](register/topics/25.md#t-tail).

## Limits of this snapshot

The original report, evidence tables and supporting mathematical notes constitute an informal review. They have no formal proof assistant certificate. In particular, the [28 applications marked W](register/OPEN.md) include the printed fiber and lamination route, moving return domains and area or quotient attributions. Several have alternative inputs at a narrower scope. The [source entries](register/SOURCES.md) also record unresolved final-edition comparisons for context and for results replaced by direct arguments. A statement check in a published exposition does not reconstruct a proof omitted there. The coverage count certifies a match to bibliography labels. It gives no completeness claim for uncited background facts, correction history, earlier notes or the underlying mathematical proof.

This is a private working repository with no release tag. The documentation follows the [16 December amendment to Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) as a guide. It does not claim tracked author verification.
