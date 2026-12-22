# Audit of Jaswal, satellite preprint, §§2–4

22 December. Source is the team's [December 21 copy](https://zenodo.org/api/records/25506943/files/jaswal-unbounded-denominators.pdf/content) of Manvir Jaswal, [Local connectivity of the Mandelbrot set at satellite parameters with unbounded denominators](https://doi.org/10.5281/zenodo.25506943). I used the [text extraction](https://zenodo.org/api/records/25506943/files/jaswal-unbounded-denominators.pdf/content), lines 376–1009, and the statements of the Appendix A inputs.

**Assessment.** The replacement of the period by $1+L$ in Proposition 3.8 is valid given the usual marked satellite renormalization and orbit portrait facts in Proposition 3.1. I see no fatal step in §§2–4. The loop estimate by itself neither bounds $L$ nor settles shrinkage. The hypotheses of Theorem 2.1, Lemma 5.3 and the Appendix A estimates used by §4 require separate audits. The proof below gives explicit constants for the central gain.

## Map of dependencies and checks

* **§2, pp. 8–14.** Theorem 2.1 glues local univalent charts from Theorem A.1 and [Jas26b, Theorem 1.3](https://doi.org/10.5281/zenodo.25506946). Overlap meets the unit disk by taking the midpoint of two nearby distinct unit centers. There is no claim of global injectivity on the larger disk. Lemma 2.2 uses Koebe on overlapping fixed smaller disks and A.9 for the derivative at birth. Lemmas 2.3–2.4 depend on the estimate for the parent cycle in Lemma 5.3. In (2.4) the identity initially follows at the attachment by the identity theorem on the parent multiplier branch and then throughout the chosen child disk by (2.2). In (2.5) the sign is positive on $(\eta-1)/(2\pi i)$ since $Z_N=1-\eta+O(|\eta-1|^2)$. Lemmas 2.5–2.7 use a connected component, so there is no local-connectivity assumption. In particular 2.7(b) uses the standing **satellite** hypothesis on $H$ on p. 10. The main-cardioid option in 2.6 should not be imported into 2.7(b). Lemma 2.8 transfers shrinkage through one fixed tuning only, using composition and uniform continuity. There is no uniform estimate on the fixed tuning in this reduction.
* **§3.1, pp. 14–15.** The moving restrictions away from the deleted satellite root agree with [Haïssinsky, Theorem 6(b), Proposition 10.1.7 and §10.3](https://www.numdam.org/item/BJHTUP11_1998__0511__P0_0.pdf#page=130). Compare [Milnor §8, pp. 36–38](https://arxiv.org/pdf/math/9905169#page=36) for the choice of the critical-value phase. The continuation and portrait used in (b) and (c) are those of [Milnor Corollary 9.2, pp. 39–40](https://arxiv.org/pdf/math/9905169#page=39). The radial segment here is in the parent chart and misses the deleted root, since the attachment multiplier is not 1. A limiting orbit with all the tested iterates in the closed source cannot hit its boundary, since the next iterate would be on the target boundary. This verifies the open-closed incidence test, also for the $k$ steps of the parent return.
* **§§3.2–3.4, pp. 15–20.** Definition 3.2 uses only $z_2,\ldots,z_n$ outside the small filled set $K$ at the critical value $z_1$. Equations (3.1) and Lemma 3.3 are the cyclic-cover modulus and quasiconformal distortion. Lemmas 3.4–3.6 and Proposition 3.7 give the analytic gain detailed below. Proposition 3.8 applies it once with $m=1$ at $K$ and separately with $m=k$ in the parent at $K^-$, using the same multiplier since the $k$-th parent return is $F$. At the child root use equality of multipliers directly.
* **§4, pp. 20–22.** In 4.1(c) simple roots persist while $\mu\ne1$, and the loop around 1 preserves the unordered cycle by A.9. For (a),(b) a repeat through $jn$ gives at most $jn$ positive critical images. Failure of the escape bound gives $G_c(c)\ge 2^{1-jn}$. Corollary A.7 with its integer $k=jn/l$ then gives $\log|m|\ge a l^2/(jn)^2$. Use $l=n$ for $\mu\ne1$ and the shorter parabolic period at the root. The parameter bound follows from $s_H\le2$ and 2.2(a). For 4.2 the estimate $\Delta(\mu)<c_*/N$ is used only for $|\mu|>1$. Lemma A.6 gives $N'>4Nn\ge Nn+5$ since $n\ge2$; then $G_c(0)<2^{5-N'}$ in the escaping case. For $|\mu|\le1$, all finite lengths are covered by 4.1. The implication to (b) counts at most $l+n$ orbit points after landing on the cycle at time $l$. These deductions use the Appendix estimates as stated.

## Explicit version of Lemma 3.4 and the gain

Use the strip $0<x=\Re s<h$ with $h=2\pi^2/L$. The key distinction is that $F:F^{-1}Y\to Y$ is an unbranched covering, but $F^{-1}Y$ need not be contained in $Y$. This causes no problem. Both projections $q,q_1$ in the preprint omit $K$, the latter by $F(K)=K$, and only this is needed to take the two logarithms in the exterior coordinate of $\mathbb C\setminus K$. At the lower end the two coverings have degrees one and two. Reflection in the analytic annulus coordinates gives real parts $u,u_1$ vanishing there. Their means are $x,x/2$ over periods $2\pi,4\pi$ by Cauchy–Riemann. The signs are forced by positivity.

For either function $v$ compare $v(x,y+t)$ to $v(x,y)$ on the midline $x=h/2$ by Harnack with factor $e^{\pi|t|/h}$. Apply the periodic maximum principle to this inequality and its reverse up to the lower edge. Its normal derivative $\rho(y)=v_x(0,y)$ satisfies the same comparison. If $\rho$ has period $T$, mean $b$ and $s=\pi T/(2h)$, integration over $-T/2\le t\le T/2$ gives
$$
          b\,\frac{s}{e^s-1}\le \rho(y)\le
                         b\,\frac{s}{1-e^{-s}} .
$$
The pairs $(b,s)$ are $(1,L/2)$ and $(1/2,L)$. Thus the quotient of the speeds in the differentiated identity $A(\phi^{-1}q_1)=\phi^{-1}q$ gives on the entire circle
$$
                 e^{-L}+e^{-L/2}\le |A'|\le e^L+e^{L/2}.
$$
At $L=0$ use the right half-plane and move the comparison line to $+\infty$ or use the monic quadratic external map directly. This improves the unspecified constant in the stated lemma.

A periodic global ray is in the exterior of $K$ and converges to a circle direction by contraction of the repeated inverse on fundamental arcs in the doubled annular metric. Rays cyclically permuted with relatively prime rotation cannot share a direction. An iterate fixing their putative common direction would permute distinct ordered exterior-side germs at that direction. It is locally orientation preserving on the doubled circle and hence preserves their linear order. The derivative $D=(A^{mp})'(y)$ at the periodic direction exceeds one by strict hyperbolic expansion over the full period.

For clarity, convergence of $\Phi(D^{-j}w)$ in 3.7 follows on one fixed compact ray arc in the linearizing half-plane, since its contracted copies are consecutive fundamental arcs landing at $z$. The maps are bounded on each compact part of the half-plane for large $j$. Normality and the identity theorem give local uniform convergence to $z$. The renormalized maps then stabilize by exact linearization. If $E(w)=\lambda^i E(w')$, take $i\ge0$ by exchange and shrink both arguments. This gives the dynamical relation by $F^{mi}$ in the marked local chart, so in exterior coordinates $A^{mi}(y)=y$. The distinct directions force $p\mid i$. Univalence then gives $w=D^{i/p}w'$. Hence the logarithmic map embeds the cylinder modulo $\log D$ into the torus of area $2\pi\log|\lambda|$; the vertical width $\pi$ of the logarithmic half-plane strip is responsible for the factor two in Lemma 3.6.

The integer in the period deserves attention. In the linearizing plane, extending the $p$ ray germs by $\lambda^p$ gives disjoint proper arcs from zero to infinity. Any putative intersection scales down to an intersection of the original germs. Lift them to the logarithm plane as ordered disjoint lines. Translation by $2\pi i$ advances by $p$ lines. Translation by any $\log\lambda$ advances by a fixed integer $a'$ congruent to $a$ modulo $p$, since the original cyclic order is preserved. Thus $p\log\lambda-2\pi i a'$ preserves a chosen lift. The actual arc increment equals this number since the exponential is one-to-one on that lift. Adjust the log branch to write $\nu=p\log\lambda-2\pi i a$. In particular
$$
 |\nu|^2\le 2\log|\lambda|\log D,\qquad p\log|\lambda|\le|\nu|,\qquad
 \log D\le mp\log(e^L+e^{L/2}).
$$
Dividing first by $|\nu|>0$ yields
$$
       |\lambda-e(a/p)|\le
             \exp\!\left(\frac{2m\log(e^L+e^{L/2})}{p}\right)-1 .
$$
This is a genuine period saving when $1+L$ is small. No intrinsic estimate for $L$ follows from the cylinder embedding alone.

## Points worth clarifying

1. In Proposition 3.1(a) the critical-value normalization gives an immediate route to the central convention of [McMullen, Chapter 7](https://doi.org/10.1515/9781400882557). Every global preimage of $z_1$ under $f^n$ is critical since $f^{-1}z_1=\{0\}$. Thus the branch value of the proper double restriction containing $z_1$ is necessarily $z_1$, and $f^{n-1}$ maps the source conformally onto $f^{-1}V$. Connectedness places $z_1$ in $K$. The pulled-back map $F:f^{-1}V'\to f^{-1}V$ is a central quadratic-like restriction with filled set $f^{-1}K$. This justifies using the central uniqueness theorem without an implicit marking choice. The exclusion of $z_2,\ldots,z_n$ from $K$ then uses the pairwise repelling intersection property exactly as written.
2. In Lemma 3.4 the continuous extension should always be read for $\phi^{-1}q,\phi^{-1}q_1$, by reflection after taking logarithmic moduli. No continuous physical landing map for the full boundary of $K$ is needed.
3. Section 2's analytic continuation is local near a chosen component of a chart preimage. It cannot identify $\psi_H(\mu(c))=c$ on an arbitrary disconnected small-multiplier set. The proof of 2.7 respects this condition. The standing restriction before 2.3 should be repeated in 2.7(b) to make the role of $H^-$ explicit.
