# The identity limit and the first variation in T A.2–A.3

I checked [T v2, pp. 135–150](https://zenodo.org/api/records/25506943/files/jaswal-unbounded-denominators.pdf/content) against [G2](../g/G2.md) and [H-C3–5](../h/cross.md) at revision `c7e484c`. I find the punctured-neighborhood conclusion of A.3 supported. The passage from a return converging to the identity to a nonzero first variation is essential. No rate of convergence of the partial iterates is assumed.

## Where the identity is allowed

Consider an exact quadratic cycle of period $p\ge2$ with stationary multiplier $\mu=1+\delta$, $0<|\delta|\to0$. The fixed-point case has derivative $2/(1-\mu)$. Use the [G1 balance computation](../g/G1.md) for the stationary differential $Q$ of T p. 143. Thus $f_*Q=Q$ and $\vartheta=f_*|Q|-|Q|\ge0$ has mass $2\pi\log|\mu|\le2\pi|\delta|$. For a compact test avoiding cycle points and one chosen inverse branch, let $Y_i$ be its nodes at inverse depths $i=0,\ldots,m$. The two inverse sheets over $Y_i$ are $Y_{i+1}$ and $-Y_{i+1}$. The branch derivative excludes 0 on $Y_{i+1}$ and both sheets miss the cycle by forward invariance. Writing $M(Y)=\int_Y|Q|$, we have
$$
 M(-Y_{i+1})=M(Y_i)-M(Y_{i+1})+\int_{Y_i}\vartheta .
$$
Pulling the difference of successive differential terms back to the test and summing bounds its total absolute difference by the sum of these discarded masses. This proves (A.11) even on an annulus. The multiplicity charge counts depths $0,\ldots,m-1$.

On small tests near the marked origin, disjoint nonterminal nodes give equality in the limiting triangle inequality after normalization. The inverse pullback ratio is holomorphic off isolated points, lies in $[0,1]$ and tends to 1 at the fixed point since the limiting derivative is 1. In the isolated-scale alternative $L\to\infty$, T B.2 gives a quadratic limit with derivative 1 at 0. Invariance is impossible by polynomial degree or the extra simple preimage of the sole pole, as in G2. For bounded $L$, in closest-pair coordinates $\Psi(x)=b_0+\ell x$, $\ell=b_j-b_0$, the limiting differential has order $m\ge-2$ at 0. A term $\gamma x^{k+1}$ first differing from the identity in the inverse contributes $(m+2k+2)\gamma$ at relative order $k\ge1$. Thus the limiting inverse really **is** the identity. Inversion on a smaller disk supplies the hypothesis of A.2 for $G=\Psi^{-1}f^p\Psi$.

I used the corrected spacing constants and base point of G2 at T pp. 137–138. In the second alternative of A.2 the identity may fix every accessible mark. Distinct partial symmetries are distinguished by their values at 0 on the filled hull. For the extension step on p. 140 one need not integrate along an arbitrary hull boundary. A bounded complementary component $V$ of a compact $K\subset\Omega$ has bounded open image with boundary contained in $g_a(\partial V)\subset g_a(K)$ by compactness and openness. Any path to infinity from this image must meet $g_a(K)$. The same applies to the inverse. The finite-area quotient argument therefore applies to actual automorphisms. It restores the elliptic fixed point before the energy test on the full surface. These checks preserve the use of (A.9) and A.4.

## Excluding a lost first variation

Write $q_N=\Psi^*Q/N\to q\not\equiv0$, $N\ge1$, as in (A.13). On a fixed closed circular annulus $A$ avoiding the limiting marks and zeros, take $I=G^{-1}=\mathrm{id}+u$ on a larger disk and $\zeta=I^*q_N/q_N-1$. A.4 bounds overlap independently of $p$. Depth zero lies in the original disk and the other nonterminal nodes use forward exponents $1,\ldots,p-1$ of the enlarged disk. Since $|q_N|$ is bounded below on $A$, (A.11) and $|1+\zeta|\ge1+\Re\zeta$ give
$$
 \int_A(|\zeta|+\Re\zeta)\le C_A|\delta|/N .
$$
Put $\sigma=\max(|\delta|,\operatorname{mean}_A|\zeta|)$. This remains positive even for zero pullback discrepancy. The area mean bound gives $\zeta=O(\sigma)$ locally inside $A$. On a middle circle put $e=\max |u|$. Expanding the pullback gives
$$
 2u'q_N+uq_N'=\zeta q_N+O((|u|+|u'|)^2).
$$
Since $u,u'\to0$, absorption gives $|u'|\le C(\sigma+e)$ on the circle. If $e/\sigma\to\infty$, the maximum principle for both $u/e$ and its derivative gives uniform compactness on the **closed** inner disk. A limit $w$ retains maximum 1. But $w(0)=w'(0)=0$ since $u'(0)=-\delta/\mu$. On the inner part of the annulus $(w^2q)'=0$, hence throughout the disk by meromorphic continuation. Its constant is zero by the order at 0. This contradiction gives $e=O(\sigma)$.

If $\sigma/|\delta|\to\infty$, the integral forces a holomorphic limit of $\zeta/\sigma$ to be constant real nonpositive. Its real area mean tends to $-1$. This mean equals the real mean on any one interior circle by the constant Laurent coefficient, so no loss at the boundary is possible. The limit $w$ of $u/\sigma$ would satisfy $2w'q+wq'=-q$ with $w(0)=w'(0)=0$, impossible by the lowest order at 0. Thus $u=O(|\delta|)$ on each fixed disk by taking larger annuli. Extraction and inversion give $v=\lim(G-\mathrm{id})/\delta$ entire. At each moving mark the normalized derivative is **exactly 1**, so $v'(a)=1$ and $v(a)=0$ at every limiting mark. The case $\delta=0$ itself is outside A.3.

The simple coefficients converge at each such mark to $-v''(a)$, bounding the first divisor at 0. If $N\to\infty$, the remaining normalization leaves affine $q$. The integral divided by $|\delta|$ forces $\zeta/\delta$ into a limiting half-line after extraction, hence gives $2v'q+vq'=\gamma q$ for a constant $\gamma$. Even $\gamma=0$ forces $v$ affine, by comparing coefficients about the root of linear $q$ with factors $2k+1$, or directly for constant $q$. This contradicts $v(0)=v(1)=0$, $v'(0)=1$.

## The winding sign

With the divisor removed, $S=2v'q+vq'$ has both principal coefficients zero at each mark. The first variation in (A.11) is $|S|-\Re(\theta S\overline q/|q|)$ with $\theta=\lim\delta/|\delta|$. Compact exhaustion off zeros and poles gives (A.22) by nonnegativity. I checked the circular means in G2 with this conjugation. At the periodic ends one uses the coefficient functions in $W^{\pm1}$ and integrates means against $ds/s$. The resulting $S=0$ gives $v^2q=1$ by the value at 0, excluding a rotation center and leaving (A.24)–(A.25).

In the forward numbering of p. 149 the two subchains give $m_0\le m_k+2\pi\nu|\delta|$ and absolute difference at most $m_p-m_k+2\pi\nu|\delta|$. The combined bound tends uniformly to zero because the two endpoint masses have the same limit. This fixes one differential across all edges. For the field, divide $T_k(G(t))-T_k(t)$ by $\delta$ using the integral of $T_k'$ along the segment. This works even when $G(t)=t$.

In longer-edge units all bounded neighboring labels are consecutive integer translates. Thus the displaced midpoint connector limits to a vertical segment at a half-integer, meeting only its starting edge transversely. This puts the displaced simple polygon inside the innermost polygon. Reversal only requires an asymptotically closest neighbor. In (A.24) the small arguments of $e_k^2Q/(-4\pi^2)$ jump at a common vertex by exactly twice the exterior angle, so $Q$ has total change $-4\pi$ with no poles inside. In (A.25) the factor $e^{-2\pi ix}$ contributes $-2\pi+o(1)$ on each edge while $1-W$ and the relative approximation have small arguments. Every change is negative for the polynomial $f^p(z)-z$. Both contradictions hold for unbounded polygon lengths.
