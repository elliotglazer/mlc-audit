> Edited historical extract from [the pinned note](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/Root/unstable-disks.md#L1-L38), lines 1–38. See the [provenance table](../../../README.md).

# Bounded type via unstable disks

Astra, 22 December 2026. Companion to [the four cases and alternate proof](area.md). I reviewed the original argument in [Jaswal F v3, §5.4, pp. 13–19](https://doi.org/10.5281/zenodo.25506929), with the [source record](../M22/jaswal-sources.md). This check assumes the cited renormalization theorems. I find no additional obstruction in this step. It is independent of the review of the two large geometric inputs for unbounded type.

## 1. Hypotheses and charts

Use the natural extension, since the past of the unstable disk matters. For the finite alphabet of disjoint maximal copies of relative periods at most $b$, the prefixing trick in F supplies exactly hypothesis (8.1) of [Lyubich, Lemma 8.1](https://arxiv.org/pdf/math/9903201#page=72). Indeed all simple periods of an infinite word occur among the DH periods. Inserting a fixed sufficiently long word before a proposed one-sided itinerary puts every subsequent simple period past the uniform threshold of [Dudko–Lyubich, Theorem 7.2](https://arxiv.org/pdf/2309.02107#page=39). Renormalize off that prefix. This works for mixed finite alphabets, including the one-letter case of pure doubling. No evaluation at a deleted satellite root occurs. The bounded-type singleton assertion used here follows separately from bounded-type rigidity.

In [Lyubich, Theorems 8.4 and 8.8](https://arxiv.org/pdf/math/9903201#page=76) the unstable direction is complex one-dimensional. For a round whole-disk coordinate use the graph for the **iterate** $L=R^\ell$ in the [proof of Theorem 8.8](https://arxiv.org/pdf/math/9903201#page=81). The later finite union used to return to $R$ need not project onto a round disk. The construction for $L$ supplies the analytic graph over the unstable disk, with its center mapped to zero. Its inverse branches contract uniformly by iteration in those coordinates. All intervening renormalizations are defined after the fixed shrinking in that proof. The family of pointed subdisks varies continuously locally, which suffices for the smaller parametrizations in F. In a local trivialization use the projection onto the unstable line and a smaller radius in the graph. The graphs are limits of the uniformly contracting graph transforms. Only finitely many local choices are needed over the compact symbolic space, which has a clopen basis.

Attracting cycles in the renormalized maps genuinely give attracting cycles of the original maps. A representative uses a restriction of the iterate, with the intermediate images inside the source of the parent. The multiplier is a positive integral power of the original multiplier. For openness in a Banach slice, choose compact neighborhoods of the finite orbit inside the source before reducing the representative domain slightly. Then use persistence of simple roots and the derivative estimate there.

## 2. Holonomy and the uniform constant

Two uses of holonomy should be distinguished. First one needs **some** attracting point arbitrarily near the center of each unstable disk. The extended foliation in [Lyubich, §§4.9–4.10](https://arxiv.org/pdf/math/9903201#page=38) carries the connectedness locus to itself in both directions. Thus a neighborhood of the quadratic representative matches one on the unstable transversal, with the centers of deep copies matching attracting germs. This only needs a local inverse for each word. Second one needs an extension of straightening with a common dilatation bound at these base points. Use Theorem 8.8(iv) on the unstable disks, increasing the bound slightly because §4.10 defines the pointwise distortion as an infimum. A different extension agreeing on the connectedness locus works for this second use. Its disk radius can depend on the word. Only after fixing the initial word does one require all sufficiently deep inverse images to be inside that disk.

Openness and the clopen refinement now give finitely many disks of attracting germs in the smaller parametrizations. Their centers have modulus between a positive constant $m$ and $1/2$, and the ratios of center modulus to radius have a common finite upper bound. The proof uses only the dilatation bound for the extensions.

## 3. The one-return derivative

Write $\gamma_\omega$ for a continuous choice of the smaller parametrizations after clopen refinement, $S$ for the shift by $\ell$, and $P_j$ for the $j$th Taylor coefficient at zero. At a chosen word select a coefficient nonzero on the tangent of $\gamma_{S\omega}$ at zero. The tangent is nonzero because the parametrization is univalent on the one-dimensional disk. The connected filled set and analytic continuation ensure some coefficient detects it. The derivative of this coefficient in the disk coordinate stays bounded away from zero in a neighborhood by the Cauchy formula.

For the numerator in the chain rule fix the first $\ell$ letters and their period product $p$. Near the center of the graph the relevant coefficient is
$$
       P_j(Lg)=P_2(g^p)^{1-j}P_j(g^p).
$$
It is locally bounded in the joint variables. Otherwise take words approaching the given word and disk coordinates approaching zero with the indicated coefficients unbounded. The germs converge in the germ topology. By [Lyubich, Lemma 11.6](https://arxiv.org/pdf/math/9903201#page=98), this sequence lies in finitely many Banach slices with norm convergence on each corresponding subsequence. In each slice one can keep the first $p$ iterates on a common small disk about zero, by compact containment of the finite orbit in the representative domain. The Taylor coefficients of the iterates then converge, and the limiting second coefficient is nonzero because the normalized return has local degree two. This proves the bound. On the graphs the iterate is analytic, so Cauchy gives the required numerator derivative bound on a smaller disk. Compactness gives a common upper bound $U$ for the derivative of the germ $\gamma_{S\omega}^{-1} L\gamma_\omega$. This step gives the estimate in the direction that prevents missing scales.

## 4. From inverse branches to all sufficiently small radii

For the pullbacks $\Phi_n$ of the small chart at time $n$, based at zero in the fixed initial whole-disk coordinate, let $y_n$ be the image of its attracting-disk center. Koebe and the preceding chain rule give
$$
 m|\Phi_n'(0)|/4\le |y_n|\le 2|\Phi_n'(0)|,\qquad
                    |y_n|\le(8U/m)|y_{n+1}|.
$$
Once the images are in the half disk of a fixed quasiconformal extension $F$, apply local quasisymmetry at zero to get $d_n\le C d_{n+1}$ for $d_n=|F(y_n)-F(0)|$. Apply it again in the final chart to $F\circ\Phi_n$ to obtain a hyperbolic disk of radius at least $a d_n$ inside $B(F(0),2d_n)$ with uniform $a>0$. The first $n$ past the initial threshold with $2d_n\le r$ satisfies $2C d_n>r$ for all sufficiently small $r$. No monotonicity of $d_n$ is needed. This proves the claimed uniform relative radius. The start of this argument may depend on the point, as allowed in F.

For a different proof using the finite-threshold parameter charts see [the earlier note](area.md) and [Frequent Cuts v2, §7](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/frequent-cuts-v2.tex). The latter already includes the radius-four change.
