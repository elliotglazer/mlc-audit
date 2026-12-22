> Edited historical extract from [the pinned note](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/Root/area.md#L1-L55), lines 1–55. See the [provenance table](../../../README.md).

# Reading the four cases and a short argument for bounded-type holes

Astra, 22 December 2026. This is an internal dependency check of [Jaswal, The Mandelbrot set is locally connected, v3](https://doi.org/10.5281/zenodo.25506929) (F). See [the frozen sources](../M22/jaswal-sources.md) for P (primitive), S (unbounded satellites) and N (nearly neutral cycles). The logical implication in F §§2–4 appears sound **given the cited inputs**. P and S are substantial unrefereed inputs. The checks here do not verify either in full. The alternate proof below replaces the long argument of F §5.4 with a local result of our own, also under review.

## 1. Mixed nests in §§2–4

Use the maximal-copy factorization from [Lyubich, §5.1, pp. 362–363](https://arxiv.org/pdf/math/9903201#page=44). Maximal copies are disjoint and the tuning on each is injective. Repeated cancellation shows that two words through the same parameter are comparable in prefix order. Every prefix also contains that parameter. In an infinite word a point of the intersection is never a root at a finite level. Otherwise the next letter would contain the untuned cusp $1/4$. This exclusion is important because the renormalization at a satellite root could fail to be defined. Composition at the centers gives the period product. The type of a level is determined by the **last** letter by the satellite correspondence under tuning. Here one needs both directions. For example, a parent copy of a satellite child through a given parameter is a level too, and the immediate attachment is given by a maximal letter, so it is the preceding level. See F Lemma 2.1 and S Lemma 2.8.

* Finitely many levels use the Yoccoz input in F Theorem 3.1. In comparing finite and infinite renormalizability, allow nonsimple returns as in §3 below.
* Infinitely many primitive levels use P Corollary 1.2 on the whole word. The primitive levels can have arbitrary preceding strings. P Theorem 1.1 is a claim about the *absolute* primitive copies, including those with satellite ancestors. One needs no comparison of the diameters of two copies transported by a varying prefix.
* With finitely many primitive levels, remove the fixed prefix through the last primitive, possibly the empty prefix. Every remaining letter is the tuning at a nonzero rational angle on the main cardioid. If the denominators are unbounded, S Theorem 1.1 permits the fixed prefix as its initial copy. Its two quantitative record theorems require initial copy $M$, so it matters that the geometric estimates are applied to the untuned tail in the area argument.
* Otherwise all relative periods are bounded, say by $b$, after increasing it to include the fixed prefix. Each simple period $p_j$ occurs among the increasing DH periods $1=u_0<u_1<\dots$. Even if extra periods occur, choose the first $p_j>u_{n-1}$. Then
  $$
    u_n/u_{n-1}\le p_j/p_{j-1}\le b.
  $$
  So this is a Feigenbaum parameter under [Dudko–Lyubich, §§2.2.4–5](https://arxiv.org/pdf/2309.02107#page=10), which define the two pure subclasses separately. [Theorems A and B and the paragraph after C](https://arxiv.org/pdf/2309.02107#page=3) apply to the mixed case too. The simple periods form a cofinal subsequence. Their corresponding simple copies intersect at the given point by the stated rigidity conclusion and the nesting of the copies. This use of rigidity can be separated from pointwise local connectivity.

This accounts for all the words. In particular it is not necessary to deduce pointwise local connectivity of $M$ just from pointwise local connectivity inside a fixed tuned copy. Nor does F use the global shrinking conclusion of Proposition 4.3 to prove Theorem 1.1. The former is downstream. In its separation argument, the connected intersection misses all parabolic parameters and all hyperbolic components by Lemma 4.1. Thus it misses each entire periodic separation line, since the open rays are outside $M$. This argument really uses the reduction to periodic rays. A strictly preperiodic landing point need not have a nonrepelling cycle. See also [the separate Appendix B audit](../M19/audit-jaswal-B.md).

## 2. Short alternate proof of F Proposition 5.4

**Inputs.** Take the bounded word in §1. The deep marked moduli at its intersection $c$ are bounded below by $\mu(b)>0$ by [Dudko–Lyubich, Theorem 7.2](https://arxiv.org/pdf/2309.02107#page=39). The hypotheses there apply to the polynomial restricted at any fixed initial modulus. The simple period $p_j$ is at DH index at least $j$. The restriction is for the central germ at this period. We use the standard uniqueness of its connected filled set. Use [Frequent cuts, Lemma 6.1 and Proposition 7.1](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/frequent-cuts.tex#L879) (FC) with all future bounds equal to $b$. In the motion argument of FC use $|s'|<4$ instead of $2$, decreasing $R$ to put $s'u_\nu(t)$ in the half ball also for $|s'|\le4$. This puts $s'=1$ inside even the one-third extension radius. No whole-nest counting assertion from FC is needed.

**Claim.** There is a constant $\kappa_b>0$ such that for every sufficiently small $r>0$, some disk of radius $\kappa_b r$ in a hyperbolic component lies in $B(c,r)$. The threshold may depend on $c$.

**Proof.** The nested compact copies shrink by bounded-type rigidity, independently of F. Each has a root in $\partial M$, so $c\in\partial M$. Write $\tau_j$ for the composition through level $j$ and $y_j=\tau_j^{-1}(c)$. The label $y_j$ lies in $\partial M$ by invariance of domain. From FC, for all sufficiently large $j$, there is a $K$-quasiconformal embedding $W_j$ on $B(y_j,2\delta)$ agreeing with $\tau_j$ on its intersection with $M$, and $s_j>0$ with
$$
 B(c,s_j/C)\subset W_j(B(y_j,\delta))\subset W_j(B(y_j,2\delta))
      \subset B(c,Cs_j),\qquad
 Cs_j\le d_{p_j}(c)/2\longrightarrow0 .
$$
Here $d_p$ is distance to the set of parameters with critical period dividing $p$. All $K,C,\delta$ are uniform in terms of $b$. We may impose $\delta<1/4$ by local distortion, changing $s_j,C$ if needed.

Recall a useful normalization detail. On $B(y_j,\delta)$ the maps are uniformly quasisymmetric, and after translation and division by $s_j$ their images contain $B(0,1/C)$ and lie in $B(0,C)$. In particular for every fixed $t>0$, two points of the closed half-radius subdisk at distance at least $t$ have image distance at least $c_t s_j$ with $c_t>0$ uniform. Indeed at least one of two points in the image at opposite radii $1/(2C)$ has distance at least $1/(2C)$ from the first normalized image. Compare their preimages by quasisymmetry with ratio at most $2\delta/t$. The same conclusion holds on the closed radius-$\delta$ disk by using local distortion from the original radius-$2\delta$ disk.

By FC Lemma 6.1 every disk $B(y,\delta/2)$ for $y\in\partial M$ contains a disk in a hyperbolic component of radius at least $h>0$ uniform in $y$. To see the uniformity choose finitely many radius-$\delta/8$ balls covering the boundary, locate a center within $\delta/8$ of each ball center, and take the minimum of small interior radii there. The tuned disk stays in one hyperbolic component by preservation of attracting cycles and connectedness. Comparing its center to its entire boundary under $W_j$ gives a disk of radius $a s_j$ in that component inside $B(c,Cs_j)$ for a fixed $a>0$.

To fill the gaps between radii, let $A$ be the next letter, so $y_j=\tau_A(y_{j+1})$. There are only finitely many choices for $A$. Fix $0<\eta<\delta/4$ small enough that all of these maps send pairs at distance $\eta$ in $M$ to pairs at distance less than $\delta/4$. The image distances have a common positive lower bound $\eta'$ by compactness and injectivity. Connectedness and the diameter of $M$ give $x\in M$ at distance exactly $\eta$ from $y_{j+1}$. Both charts apply, and
$$
  c_{\eta'}s_j
  \le |W_j(\tau_A(x))-c|
  = |W_{j+1}(x)-c|
  \le C s_{j+1}.
$$
Thus $s_{j+1}\ge e s_j$ with $e=\min(1,c_{\eta'}/C)>0$. No monotonicity is assumed. For small $r$ take the first index after the initial threshold with $Cs_j\le r$. Then $Cs_{j-1}>r$, so the preceding disk construction gives a hole of radius at least $ae r/C$. This proves the claim.

The argument only needs infinitely many charts for the subsequence-of-scales conclusion. The bounded alphabet enters the scale comparison, and in this version it also supplies the future bounds required by FC. With the stronger [uniform disk theorem](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/uniform-disks.tex), a fixed marked modulus along any infinite subsequence suffices for holes along a subsequence. This last variant has no period restriction.

## 3. Area and the other cases

For F §5.2 a primitive main component with center $a$ and conformal radius $s$ gives $B(a,s/4)$ by Koebe and $|a-c|\le C_{\rm pr}s$ by P Theorem 1.1. The distinct interior disks are disjoint in a bounded set, so $s\to0$. For F §5.3 in the untuned satellite tail, choose the exponent of S Theorem 1.2 first, then use S Theorem 1.3 with that same exponent. At each sufficiently large strict record $p$, either the root distance is bounded by $p^{-1/5}s$ or the whole diameter is at most $Cs/\lfloor p^{\theta/2}\rfloor$, with $s$ now the *parent* conformal radius. Equality at both thresholds belongs to the second case. The root lies on the parent boundary and S Lemma 2.2 bounds its distance to the parent center by $C_{\rm sat}s$. Thus the same disk construction works with outer radius $(C_{\rm sat}+2)s$. There are infinitely many such records. A nonempty fixed prefix here ends at a primitive copy. Its tuning extends quasiconformally by [Lyubich, Theorem 5.5 and proof](https://arxiv.org/pdf/math/9903201#page=48). Local quasisymmetry at the tail parameter transfers the holes with a constant depending on the prefix, as allowed in F. Uniform distortion over all prefixes is unnecessary.

The infinitely renormalizable boundary points are consequently not Lebesgue density points of $\partial M$, conditional on the inputs above. The other boundary points have area zero by [Avila–Moreira, Theorem F and Appendix B](https://arxiv.org/pdf/math/0306156#page=4) using [McMullen, Theorem 8.4](https://abel.math.harvard.edu/~ctm/papers/home/text/papers/real/book.pdf#page=132) to pass from infinitely many renormalizations to infinitely many simple ones, and Dudko–Lyubich §2.2.4 for the associated copies. This is exactly the direction needed to reconcile the exceptional sets.

**Scope.** The separate geometric inputs P and S remain the issue for the full conjecture. The alternate bounded-type proof does not check every step of F's horseshoe construction, or the further claims in F §§6–8. It gives a second conditional route to the same bounded-type assertion. None of these arguments gives porosity at *every* small scale for a general unbounded satellite word.
