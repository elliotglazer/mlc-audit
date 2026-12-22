# What is imported from the comparison literature

**J4.** This note completes the edition check for J1–J3 and separates the three statement checks in [topic 24](../../register/topics/24.md) from the two direct answers to earlier questions. The intake register retains the bibliography, consumer coordinates and prior verdicts. References here to journal PDFs use printed page numbers except where PDF pages are stated.

## What the two McMullen files can establish

The [author’s publication list](https://legacy-www.math.harvard.edu/~ctm/papers/pup.html) identifies the book. [Princeton front matter](https://www.degruyterbrill.com/document/doi/10.1515/9781400882557-fm/html) identifies the supplied typesetting. The [Mc](../../register/FILES.md#mc) and [McEd](../../register/FILES.md#mced) hashes were rechecked. They do not identify the same file. Here are the PDF pages on which to start comparing statements.

| Number in *Complex Dynamics and Renormalization* | Mc, 219 pages | McEd, 213 pages |
| --- | --- | --- |
| 5.11 | 80 | 80 |
| 6.6–6.7 and 6.8–6.9 | 90, 93 | 90, 93 |
| 7.1, 7.2, 7.3 | 103, 104, 105 | 103, 104, 105 |
| 8.1–8.2, 8.3, 8.4 | 127, 130, 132 | 123, 125, 127 |
| 9.3 and 9.4 | 142, 143 | 136, 137 |
| 10.3 and 10.7 | 149, 152 | 143, 146 |

In particular, the robust hypothesis in 9.4 uses a finite liminf of the designated lengths, and 10.7 uses infinitely many unbranched simple returns with a common strictly positive lower modulus bound. The order of quantifiers matters. One can use any $0<m<\mu$ for the strict lower bound. The group in 9.4 is taken over simple periods. A description just on a selected sequence needs the cofinality argument in [J1](phase-collars.md). The postcritical set in the plane excludes the point at infinity. The lengths in 9.3 use the full postcritical complement. [J2](dynamics.md) proves the comparison in the actual surfaces of P 2.2. These distinctions also explain why 10.3 alone would not give P 1.3. Neither author file is certified here as identical to the bound volume. The direct arguments and published substitutes for topics 08 and 09 remove that collation from the proof.

For J2 the added rational-map input is Sullivan, Theorem 1, with the journal hash and page there. For J3 the input is the published degree-two analytic-family theorem and its proper-family test. A discontinuity assertion for straightening in another degree or another parameter space would not contradict this application. Specifically the base is a disk with a single free critical point in each fiber, the connectedness locus is compact in the base, and the degree used is **parameter** degree one, despite fiber degree two. See [J3](certificates.md).

## Three comparisons at the stated normalizations

**RL-DENS, F021.** [Rivera-Letelier, Fund. Math. 170 (2001)](https://www.impan.pl/shop/publication/transaction/download/product/88635), pp. 287–288 and second corollary p. 290, rechecked in [RL01](../../register/FILES.md#rl01). Strict preperiodicity of the unique finite critical point in $z^d+c_0$ places the map in the nonhyperbolic semihyperbolic case described on p. 288, on $\partial M_d$. In particular a periodic critical point is excluded. The corollary and its immediate conclusion give, with $D=\dim_H J_{c_0}<2$,
$$
 \frac{|M_d\cap B(c_0,r)|}{\pi r^2}
 \le \frac{C(c_0)}{\pi}r^{(2-D)/d}\longrightarrow0 .
$$
The density conclusion itself is explicit in the paper. Here $d=2$. A disk of radius $\kappa r$ in a finite attracting component in that ball would force the ratio to be at least $\kappa^2$. This excludes even a fixed positive proportion on a subsequence. One must specify a component **inside** $M$, as in the disk assertion. An exterior escape disk raises no such obstruction.

**BC-AREA, F180.** [Buff–Chéritat, Annals 176 (2012)](https://annals.math.princeton.edu/wp-content/uploads/annals-v176-n2-p01-p.pdf), Theorem 1, p. 674, rechecked in [BCp](../../register/FILES.md#bcp). Take the quadratic example with a Cremer fixed point and positive Julia area. Affine normalization preserves positivity of area. The fixed point is $\eta/2$, where $|\eta|=1$ is the multiplier. Its parameter is $\eta/2-\eta^2/4$ on the cardioid boundary, an irrational neutral parameter. It is on $\partial M$ by the usual boundary result for the main component. For a direct check, the nontrivial rational turns approach $\eta$, their attachment points are parameter-ray landings by the satellite rule and rational landing theorem, and $\partial M$ is closed. This uses no part of Theorem 3 in that paper. Positive area of one Julia set says nothing about positive area of its set of parameters.

**HGG-WINDOW, P003.** [Hunt et al., Physica D 129 (1999)](https://inaesp.org/PublicJG/hunt_gallas_grebogi_yorke_kocak_bifurc_rigidity_with_colors_PHYSD1999.pdf), pp. 45–46, argument for Principle 1 and Lemma 1, rechecked in [HG2](../../register/FILES.md#hg2). Denote their return period by $n$ and their parameter by $\lambda$. Their $p$ is a derivative ratio. In the real quadratic family at the superstable orbit take $D=\partial_\lambda f_\lambda^n(0)$, $S=\Lambda=(f_\lambda^{n-1})'(\lambda)$, $q=f''/2=1$ and $p=D/S$. The critical factor is absent from $S$, and exact period makes $S\ne0$. The derivative of the multiplier at the center is $2\Lambda D$ by differentiation as in [J3](certificates.md), nonzero since the multiplier is a chart. Changing variables by $y=qS(x-x_0)$, $u=-pqS^2(\lambda-\lambda_0)$ gives $y^2-u$ to leading order. One unit in $u$ has scale $1/|\Lambda D|=2r$. This calculation is independent of how large the distortion is on a proposed window.

With $|S|\ge1$, Lemma 1 uses the $C^2$ norm on the square of half-side $2.5$ and the orbit- and family-dependent bound $(10/3)(n+7)^3\rho^2\sigma M^3/|S|$. No such error estimate is imported for complex copies. In the heuristic paragraph **after** Lemma 1 on p. 46, the isolated term $\tfrac12q(x-x_0)^2$ has an extra half with the definition on p. 45. Taylor expansion gives $q(x-x_0)^2$. The definitions on p. 45 and the rescaling calculation above fix the interpretation and do not use that paragraph. In particular no error bound or typicality condition from this source is needed for P (1.1).

## Two implications and the remaining context

**SMA-POLY, F018.** The complex quadratic assertion follows from F 1.3 in the full coefficient space of degree exactly two. For $P(z)=Az^2+Bz+C$ with $A\ne0$ use $L(z)=Az+B/2$ and compute
$$
 (L\circ P\circ L^{-1})(w)=w^2+AC+B/2-B^2/4 .
$$
Approximate this parameter by hyperbolic parameters and change the constant coefficient by the parameter change divided by $A$. Infinity is included as a superattracting point when the finite critical orbit escapes. There is no assertion about smooth interval maps. Smale's problem supplies the question only.

**DR-QUESTION, P059.** For the formulation on p. 14 of the recorded Dezotti–Roesch text, every designated primitive step is in the relative parameter plane of the preceding level. Composition preserves the type of the last letter. The sequence is strictly increasing in period. Hence there are infinitely many primitive levels, even if other levels have been skipped. Apply P 1.5 to exclude the proposed connected Julia set without local connectivity. This uses the stated quantifiers of the question and no theorem from that chapter.

The other fourteen entries are context. L00-BOUND and L00-FINE concern common shape bounds under more restrictive word hypotheses. LIM-BOUND and LIM-CORE give earlier observations and motivations. The reconstruction uses the actual disjoint disks, quantitative sizes, and phase unions. L00-QUOTE, IMPL-HIST and IS-METHOD give method attribution. JIA-DENSE, REAL-DENS, REAL-MOD and REAL-JLC describe other classes. L00-DIM, AL-PARAM and AL-JULIA concern open questions or examples in F §8. For the last, the [Annals publication abstract](https://annals.math.princeton.edu/2022/195-1/p01) confirms existence of positive-area Feigenbaum Julia sets. The affirmative answer needed for the existence question already follows from BC-AREA. No imported dimension assertion is used to prove an area conclusion, and no claim here decides the omitted higher-degree or dimension questions.

On 22 December 2026 searches by author and title for corrections to the Sullivan, Douady–Hubbard, McMullen, Rivera-Letelier, Hunt et al., Buff–Chéritat and Ahlfors–Bers statements did not identify a correction changing the applications above. The local normalization issue on p. 46 was found by comparing the definitions directly. Neither this search nor a match of the author files amounts to complete bibliographic coverage of other editions.
