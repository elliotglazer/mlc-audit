# The sibling path, long chains and the final consumers

This note closes the T-RECORD check for [T, v2](https://doi.org/10.5281/zenodo.25506943) pp. 111–133. See h-sources for file hashes, h-first for T-TAIL, T-LENGTH, T-POWER and the first alternative, h-passage for the angle labels and the actual step error, and h-root for the compactness and inverse diameter bounds. The last section checks T-SHRINK and T-DISK against [F](https://doi.org/10.5281/zenodo.25506929) and [P](https://doi.org/10.5281/zenodo.25506930). These are mathematical checks of a proof by estimates. No numerical cutoff or sampled computation is used to establish a universal assertion.

## Phase, height and sign tests, T §§19–20 pp. 111–124

Keep $q=\lfloor p^{\theta/2}\rfloor$, $n\ge k\ge q^2$, $\mathsf T=q+\tau$, $v=2\pi i/\mathsf T$. Use
\[
 \ell_*=\lfloor q^{1/25}\rfloor,\quad
 \ell_1=\lceil q^{3/50}\rceil,\quad
 \ell=\lfloor q^{1/10}\rfloor,\quad
 J=\lfloor q^{2/5}\rfloor,\quad
 U=1+\log^2(2p).
\]
For fixed $\theta$ each of $U,\ell_*,\ell_1,\ell,J,q$ is little-oh of the next. Where the parameter moves on the ray of angle $\gamma$ its depth $nd$ is that of $0$, so the critical value has height $2^{1-nd}$. A point on the dynamical ray of angle $\gamma_d$ denoted $y_d(s)$ in §19 has depth $n(d+s)-1$. Here the subscript is an integer angle index and need not be the depth parameter of §20.

**T 19.1–19.4.** At $d_0=\lceil2\log^2(10p)\rceil+6$ the minimum depth $n(d_0-4)-1$ still exceeds $2n\log^2(10p)$. The internal angle $2^{q-d}/(2^q-1)$ is positive below $1/2$ for $d\ge d_0$. Following the upper square root at the cut halves this angle and moves the exterior label from $\gamma_d$ to $\gamma_{d+1}$. Sliding the starting radius from $2^{-1/2}$ back to $1/2$ is a homotopy in the punctured basin. Thus the based lifts iterate by the same $I$ from 6.7. Starting at bounded multiple of $\log(2p)$ in disk distance by 11.1, they enter each prescribed $D_{A'}$ in $O_{A'}(\log(2p))$ turns. By 17.6 this gives (19.2) on the fixed real range $J_0\le J\le2J_0$ uniformly for all $s\ge-4$.

With $d/J\to\sigma>0$ and $s=o(d)$, $U=o(d)$, the upper level estimate follows from depth. For the lower one choose $10\delta<\min(\lambda,\sigma-\lambda)$, $0<\lambda<\sigma$. Descent from a hypothetical level in $[\lambda-\delta,\lambda+\delta]$ would leave angle index $\ge(\sigma-\lambda-6\delta)J\ge4\delta J$, still in $[1,q]$. Thus (19.2) at level $\lambda+2\delta$ contradicts the final level. To decide the side of this forbidden band, start at $s=-4$. The equipotential arc from $\vartheta_0$ to $\gamma_d$ has length in the exterior metric bounded by
\[
 \frac{2\pi\,2^{-n(d-1)}}{2^{1-n(d-4)}}=\pi2^{-3n}.
\]
The twice-punctured-plane lower density on the radius-$1/8$ disk about the limiting middle prevents this arc from leaving the disk. It therefore stays in the edge of $(w_{1-h},w_1)$. The estimates hold uniformly for every $s'$ between $-4$ and $s$ by the same sequence test. Continuity and disjointness of the middle disks prevent an edge change.

For (19.5), $|a|=|dv|<\epsilon\le\pi/7$ gives $(3d+4)|v|<\pi$ eventually. By 16.4 the height of every mark through $(d+1)n$ is at most $C2^{-n(2d+3)}$, strictly below that of $y_d(s)$. The normalized function omits 0 and 1 on the disk, including across the phase cut. On the negative real segment first use $f(w^+(d))$ at depth $nd-1$. The change from phase 0 to phase 1 tends to identity, and $\delta_{1-h}/e_{d,1}\to1$. The limit $-1/2+a/(2\pi i)$ on this segment determines the normal family on the disk. If $d=o(q)$ and $|\tau|\le q^{1/4}$ it becomes $-1/2+o(1)$.

Now $f^{n-1}y_{j+1}(s)=\zeta_j(s)$ with depth $n(j+s)$, and $F\zeta_{j+1}=\zeta_j$. On $\ell_1\le j\le\ell$, $-4\le s\le\ell_*$ use the preceding comparison and Rouché for $f(P)=y_{j+1}(s)$ in the phase-zero chart. Then $F(P)=\zeta_j(s)$ regardless of any other choice of preimage. The neighboring chart change is $O(1/j)$ in origin and $1+O(1/j)$ in scale. Thus the position tends to $-1/2$ and $b_j(\zeta_j(s))=o(j)$ uniformly. This alone does not imply $o(\ell_1)$ at $j=\ell$. Sum the actual outgoing corrections $\sum_{j>\ell_1}O(j^{-2})$ back to the estimate at $\ell_1$. This gives $b_\ell(\zeta_\ell(s))=o(\ell_1)$ on this initial range.

**T 20.1–20.2.** For $d=(m+1)q+s$, the iterate $z_{(mq+j)n}$ has depth $n(q-j+s)$ and angle $2^{jn-1}\gamma\bmod1$ by the period $qn$ of $\gamma$. Hence it equals $\zeta_{q-j}(s)$ for $1\le j\le q$. The index $m$ can vary. Throughout the following block estimates $d\ge q-4$, $|\tau|\le q^{1/3}$, so $|v|\le4\pi/q$.

MOT-CRIT and MOT-PRE in h-sources prove the two required motions over the **one** disk $|v|<c_5/K$, $K=J$ or $\ell$. In the turn-$J$ coordinates choose the marked motion $h_v$ and its lift $H_v$ once. They satisfy $F_v^{2J}H_v=h_vF_*^{2J}$. For every genuine return index put
\[
 P_i=z_{(iq+J)n},\quad Q_i=z_{(iq-J)n}\ (i\ge1),\quad
 P_0=u_J,\quad\beta_i=A_{J,v}(P_i).
\]
The definition of $\beta$ first uses the $1/50$ position disk. If $|\beta_i|\le q^{1/3}$, the lower Lipschitz bound places $P_i$ in the smaller inverse disk, at distance $O(q^{1/3}/J)=o(1)$ from its center. For adjacent such values we have $|\tau-\beta_{i-1}|\le2q^{1/3}=o(J)$ and $J=o(q)$, so 16.9 with $j=l=J$ gives
\[
 b_{J,v}(Q_i)=\tau-\beta_{i-1}+O(J^{-1}),\qquad F_v^{2J}Q_i=P_i .
\]
Apply $H_v^{-1}$ to $Q_i$ and $h_v^{-1}$ to $P_i$, denoting the results $Q_i^0,P_i^0$ at the root. Displacement is $O(J/q)$ in chart units, and the derivative bounds in position and in $v$ are $O(J)$ and $O(J^2)$ on the needed margin by 16.7. Thus the change in either coordinate is $O(J^2/q)$.

Take the single inverse $d_J$ of $y\mapsto b_{J,0}(\Psi(J+y))$ on $|w|<c'_2J/4$ with values in $|y|<c'_2J/2$. It exists by Rouché and the derivative estimate $1+O(J^{-2})$ in 18.4. The actual choice
\[
 x_i=d_J\big(b_{J,0}(Q_i^0)\big)
\]
works for every adjacent pair on its admissible parameter set, since all the targets are $o(J)$. By univalence of $b_{J,0}$, $\Psi(J+x_i)=Q_i^0$. The translation sign then gives $F_*^J\Psi(x_i)=P_i^0$. To put this point in the correct component, invert the segment from 0 to $A_{J,0}(P_i^0)$ in the incoming chart. Its inverse lies at position $o(1)$ throughout and (18.1) keeps $|\phi-J|<c_\Omega J$ there. Thus it connects to $u_J$ in $\Omega_J(c_\Omega J)$. The comparisons are
\[
 x_i=\tau-\beta_{i-1}+O(J^{-1}+J^2/q),\qquad
 \Phi_J(x_i)=\beta_i+O(J^{-1}+J^2/q).
\]
These errors are $O(q^{-1/5})$, independent of $i,m$ since they start from actual iterates each time. The same choice is continuous at shared endpoints for indices that already exist by joint continuity of the motions and their inverses. The final $x_{m+1}=\tau-\beta_m$ used only in 21.3 is auxiliary. When the next genuine index is available one uses the formula above. Equality with an earlier auxiliary value is neither assumed nor necessary.

## Following the last genuine return

**T 20.3.** Here $q^{3/20}\le\rho\le q^{1/4}$ and $|\tau|\le\eta\rho$, $0<\eta\le c'_\omega/10$. Choose the small constant $\epsilon$ before the cutoffs. On the outgoing side, (17.2) for $w(j+r)$, $\ell_*\le j\le\lfloor\epsilon q\rfloor$, $0\le r\le1$, gives position $-1/2+jv/(2\pi i)+o(1)$. The outgoing values are within the half-radius range by smallness of $\epsilon$. Starting at $\ell_*$ and summing the differences gives the bound $O(\ell_*)$ throughout. At $y_\epsilon=\lfloor\epsilon q\rfloor$ on the entering side the continuation of the logarithm in (17.2) must be tracked. Along $a=i\epsilon t$, $0\le t\le2\pi$, at limiting time ratio $(1-\epsilon)/\epsilon$ the quotient is
\[
 e^{-it/2}\frac{\sin((1-\epsilon)t/2)}{\sin(\epsilon t/2)} .
\]
The ratio is positive on $(0,2\pi]$ and is 1 at the right endpoint. The logarithm ends at $-\pi i$, placing the entering point at $o(1)$. This allows the passage at $j=l=y_\epsilon$ which yields $A_{y_\epsilon}=\tau+O(\ell_*)$ by the outgoing bound.

In descending the indices maintain both the selected inverse disk and the value estimate. At $y\ge\rho/2$, $|\tau|\le2\eta y\le c'_\omega y/5$ and $\ell_*=o(\rho)$, so the values are strictly inside $c'_\omega(y-1)/4$ for large $q$. The inverse transition gives a unique preimage in the smaller position disk with value $<c'_\omega(y-1)/2$ in modulus. To recognize it when $r=0$, use the entering point with $r=1$ at turn $y$. Moving back one origin adds $1+O(y^{-2})$ at that same point. It stays inside the inverse disk by the lower Lipschitz bound and $O(1/y)$ neighboring chart landing error. This selects the branch. The two continuous preimages agree on $0\le r\le1$ by local uniqueness, which holds with strict room along the interval. For corresponding $r$ the difference is $O(y^{-2})$, with no added unit. The total descent error is $O(1/\rho)$.

**T 20.4.** Set $s_*=(1-\epsilon/2)q$, $m_s=\lfloor s\rfloor$ up to $s_*$ and $\lceil q-s\rceil$ thereafter. The first charts put $w(s)$ at $-1/2+m_sv/(2\pi i)+o(1)$ by (17.2). In the second charts it lies at $O(\eta)+o(1)$ by 20.3. The opposite preceding bit at $j=0$ gives the angular gap from the antipode, at most $2^{-n(q-1)}$. The Böttcher coordinate is odd by the even polynomial and normalization at infinity, on the whole exterior of critical height by continuation. On the logarithmic disk of radius $2^{-ns}/2$ about the coordinate of $w(s)$ the inverse is univalent since $d\ge q-4>s+1$. For $c_{13}<\epsilon/4$, $u_{\lfloor c_{13}m_s\rfloor}$ is omitted there by height and is bounded in chart units by (16.3). In the first range $d-s\ge\epsilon q/2-4$ and in the second $d-s\ge m_s-5$, proving the required margins. Koebe therefore gives
\[
 |\zeta_0(s)+w(s)|\le C2^{-n(\rho-1)}|e_{m_s}|.
\]
Evenness of $F$ and (16.2) imply $F'(\zeta_0(s))=-1+o(1)$.

To test exclusion suppose a critical value $P=z_{jn+i}$ of $F^\ell$ approached $-w(s)$ by $o(|e_{m_s}|)$ along a sequence with $\eta\to0$. Then $F'(P)\to-1$. If $j\to\infty$, (16.2) at its own turn would give $+1$. Take $j$ bounded. Compare with $w(s)$ **after** one return by evenness. In a fixed bounded part of the $m_s$ chart, orbit errors are multiplied by at most $(1+C/m_s)^{C'm_s}$, and the second derivative bound $O(1/m_s)$ gives derivative difference $o(1/m_s)$. Put $\chi=\lim s/q$. At the further time $L$ compare the points $w(s-1-L)$ and the origin of chart $j+1+L$ in phase $i$. The respective limits of the scaled value of $F'-1$ are

| $\chi$ | $L$ | scale | ray | critical image |
| --- | --- | --- | --- | --- |
| $0$ | $\lfloor m_s/4\rfloor$ | $m_s$ | $4/3$ | $-4$ |
| $1$ | $m_s$ | $m_s$ | $-1/2$ | $-1$ |
| $0<\chi<1$ | $\lfloor\epsilon' q\rfloor$ | $q$ | $2\pi i/(1-e^{-2\pi i(\chi-\epsilon')})$ | $2\pi i/(1-e^{2\pi i\epsilon'})$ |

The first two comparisons use the lifted translation of $\varpi$ from $-1$ to $-3/4$ and from 1 to 2, both a positive distance from 0. In the middle case choose $0<\epsilon'<\chi$ so small that the $O(1/m_s)$ steps stay on a larger compact disk. Here $m_s/q$ is bounded below. The ray position in the new chart of index $\lfloor s\rfloor-1-L$ is $-1/2+(\lfloor s\rfloor-1-L)v/(2\pi i)+o(1)$ by (17.2), a compact comparison since $\chi-\epsilon'<1$. Substitution in (20.6) gives the table. Equality there would require $e^{-2\pi i\chi}=1$. Each case contradicts the derivative comparison, giving an absolute exclusion radius and a permitted upper bound for $\eta$.

Subdivide geometrically on each side in the variables $s,q-s$. At the interval starting precisely at $s_*$ retain the first chart at its left end. The right endpoint is $\le(1-\epsilon/4)q$ for subdivision ratio $1+\delta_0\le2$, so (17.2) has a fixed margin. On the other right intervals the multipliers of successive chart units are $1+O(1/m)$ over $O(\delta_0m+1)$ steps with indices comparable to $m$, hence the total change is $1+O(\delta_0)+o(1)$. The origin displacement is $O(\delta_0)+o(1)$ by (16.3). Choose $\delta_0$ after the exclusion radius and then $\eta$ sufficiently small. The resulting $C_3\log(2q)$ disks $D_I$ avoid critical **values**, with the points $\zeta_0(s)$ in their concentric half disks.


**T 20.5.** Since $\ell+q-\rho<q-4$ all the ray points needed for the lift exist at the parameter in question. For each $\delta>0$, there is $c_4>0$ such that $\ell_*\le|b_\ell|\le c_4\ell$ implies $|b_\ell/|b_\ell|+1|<\delta$ on this lift. Indeed a contradicting sequence with $|b_\ell|/\ell\to0$ and limiting direction $\upsilon\ne-1$ permits descent to $j_1=\lceil\Lambda |b_\ell|\rceil$ for fixed $\Lambda>4/c'_\omega$. The sum of corrections is $O(1/j_1)$, within the half-radius margins. At $j_1$ the limiting translated coordinate $\varpi$ starts at $-1-\upsilon/\Lambda$. Its translation by $[0,1]$ misses 0 unless $\upsilon=-1$. Finite-time comparison would keep $\zeta_0(s)$ in a bounded chart position with derivative tending to $+1$, contradicting 20.4.

Decrease $c_4$ so that $4c_4<c'_2$. The bounded zero $\tau_*$ of $\Psi$ provides the points $\Psi(\ell+\tau_*-i)$ hitting zero after $\ell-i$ turns, $1\le i\le2c_4\ell+2$. These are critical **points** of $F_*^\ell$. Continue them by 20.1(b) as simple roots of $f^{(\ell-i)n}=0$. Their outgoing values move by $O(\ell^2/q)$ and are $-i+O(1)$. If $|b|\ge\ell_*$ choose the closest integer to $|b|$ and otherwise take 1. By the cone estimate and lower Lipschitz bound the distance to one of these critical points is at most $C(\ell_*+\delta|b|)|e_\ell|/\ell$. The constant here does not depend on $\delta,c_4$.

Each disk $D_I$ avoiding the critical values supports the prescribed univalent inverse branch of $F^\ell$ by the lift from the left endpoint. Its image avoids the critical points. Koebe at the starting point and distortion over the half disk give for $B_I=|b_\ell(\zeta_\ell(s_I))|$ the bound
\[
 |b_\ell(\zeta_\ell(s))|\le(1+C_{23}\delta)B_I+C_{23}\ell_*
\]
as long as $B_I\le c_4\ell/2$. Indeed the same distortion first keeps all positions inside the larger $1/50$ disk after starting inside the selected $1/200$ inverse disk, then the upper Lipschitz estimate applies. Take $\delta$ so $C_3\log(1+C_{23}\delta)<1/100$, choose $c_4$ next and finally the cutoff. With the initial bound $\ell_1$, the recurrence over at most $C_3\log(2q)$ intervals gives
\[
 O\!\left(q^{7/100}+q^{1/20}\log q\right)=o(\ell).
\]
This strict improvement closes the induction at each shared endpoint.

**T 20.6.** Now the parameter varies with $s$ on $[-\rho',s_1]$, where $q^{3/20}\le\rho'\le\rho\le q^{1/4}$, $s_1\le q-\rho$. Keep $|\tau|\le\eta\rho$. For $s\le-4$ put $y=J+\lceil-s\rceil$, $r=s+\lceil-s\rceil$. Then $q-y+r=q-J+s$. By 20.3 the comparison point $w(q-J+s)$ has $A_y=\tau+O(\ell_*)$. The charts $J,\ldots,y$ all have origins at $o(1)$ relative to chart $J$ and units in ratio $1+o(1)$ by (16.3) and at most $O(\rho')=o(J)$ transitions. The difference $A_J-A_y$ at the **same** point is the sum of step integrals along the origins, $\lceil-s\rceil+O(\rho'/J^2)$. The leading shift is real. The actual point $P=z_{(mq+J)n}$ has angular separation divided by height at most $2^{n(1+s)}\le2^{-3n}$ from that comparison point by the bit formula. The omitted point $u_{\lfloor J/2\rfloor}$ gives a Koebe bound as in 20.4, costing $O(J2^{-3n})=o(1)$ in $A_J$. Thus $\beta_m-\tau=\lceil-s\rceil+O(\ell_*+1)$.

For $s\ge-4$, the actual $P$ obeys $F^{q-J-\ell}P=\zeta_\ell(s)$ while $|b_\ell(\zeta_\ell(s))|=o(\ell)$. Lemma 16.9(b) with $j=J,l=\ell$ supplies one candidate $\beta(s)$ in $|\beta-\tau|\le c_2\ell/2$, and $\beta(s)=\tau+o(\ell)$. Its physical preimage $Q(s)$ has the correct image by univalence of $b_\ell$ in the larger disk. The choice is continuous by uniqueness and the strict Rouché margin. At $s=-4$ the actual point is at position $o(1)$ and within this value disk since $\ell_*=o(\ell)$. Wherever its position is in the $1/200$ disk and its value strictly inside the above bound, uniqueness gives $P=Q$, with position $o(1)$ and difference $o(\ell)$ in value. The set satisfying the two strict conditions is therefore both relatively closed and open. This proves the assertion for the whole interval. In either range $|\beta_m-\tau|\le C_7\rho'$ and $|\Im(\beta_m-\tau)|\le\ell$ uniformly. This step selects the correct preimage under a varying parameter without requiring a global branch of the full iterate.

## No winding component, T 21.1 pp. 124–125

At the root let $\mathcal E$ be the eventual $D_0$ set in the plane of $\Psi$, with periodic $G$ as in 18.7. Any component $V$ of $\{\Re G>1\}$ or $\{\Re G<-1\}$ lies in the strip $-Y\le\Im z<Y$. A path in $V$ joining distinct points differing by an integer would project to an essential loop on the cylinder. Perturb polygonally there and split at the finitely many crossings. Winding is additive so one simple polygon has nonzero winding, necessarily $\pm1$ by the Jordan theorem in the punctured plane model. Its full lift is a proper simple line $\Gamma$, invariant under unit translation. It lies in the union of translates of $V$, disjoint or equal components. Connectedness puts the line in one and translation invariance then puts it in $V$. This proof does not require $\Gamma$ to be a graph.

The image $\Psi(\Gamma)$ lies in a component of the physical eventual basin mapping into itself because $F_*\Psi(\Gamma)=\Psi(\Gamma)$. That component must meet $D_0$ and hence equals it, since the whole eventual basin lies in the interior of the filled set. The line $\Gamma'$ at imaginary part $-Y-2$ has the same property. Far to the right in the band $|\Im z|\le Y+2$, $\Psi$ tends to the vertex by 18.4(d) for the fixed map. It is injective there. If two values agreed, they would agree after translating both arguments one step to the right by local injectivity of $F_*$ near the vertex. Repetition places both arguments in a common expanding univalence disk of 18.4(c). A value equal to the vertex would similarly force equality one unit apart.

Join the two disjoint image tails by a compact simple arc in $D_0$, trimming to the portion from the last hit of the first tail before the first hit of the second. These hits exist by compactness since the arc misses the limiting vertex. The resulting Jordan curve through the vertex has inside contained in $D_0$ by fullness and connectedness. Farther right the image of the band misses the compact connector, and the only preimages of this curve there are on the two tails. For a generic vertical segment from between the lines to the upper boundary of the band the crossing count with $\Gamma$ is odd, by separation in the cylinder and lifting. Its image changes sides exactly at these crossings since $\Psi$ is locally injective there. The upper endpoint is outside by 18.7(a). Thus the lower one maps inside. Exceptional verticals follow by a small perturbation avoiding the lines at the endpoint and staying in the far-right band. Translation extends the conclusion to the whole region between the lines. Everything farther down already belongs to $\mathcal E$.

Now $\exp(-2\pi iz)$ maps the lower end to zero, and the portion below $\Gamma$ modulo integers becomes a punctured Jordan domain about zero. The periodic $G$ extends across zero with value 0 by 18.7(b). Its boundary has real part strictly above 1 or strictly below $-1$, impossible by harmonic comparison. Therefore the projected unit-strip pieces of $V$ are disjoint, and $\operatorname{area}V\le2Y$.

## Inverse ranges and chain estimates, T 21.2–21.5 pp. 126–130

**The inverse estimate.** Given a continuous path $x$ in the stated domain, let $y=\Phi_j(x)$, $|y|\le c_\Omega j/20$, $X=\operatorname{osc}\Re y$, $h_1=1+\sup|\Im y|$. Choose an integer $y_0$ within $1/2$ of the midpoint of the real range and $M=\lceil X/2+h_1+1\rceil$, $a=j+y_0$. Then $|y-y_0|<M$, $|y_0|+M+1\le c_\Omega j$ at $j\ge100/c_\Omega$, $a\ge j/2$ and $M+1/2\le2c_\Omega a$. Lemma 18.3(c) and injectivity on the larger component put $F_*^j\Psi(x)$ inside the core $K_a(M)$.

Translate $x$ by an integer $m_0>|y_0|+M+1$ before taking the inverse component at depth $j+m_0$. The translated image $\Psi(x+m_0)$ lies in one component $V$ by connectedness. No point of the closed positive postcritical set lies in $V$. A postcritical point in it would be of phase zero by invariance and disjointness of the other basins. Its image would have $\phi$ value at least $j+m_0$, outside the target disk. The only further limits are Julia vertices and $V$ lies in the interior of the filled set. Thus 18.6 supplies an inverse of $\Psi$ on the simply connected $V$ matching the translated path at the initial point. Uniqueness of lifts gives equality over the path. In the image domain $D$ of this inverse shifted back by $m_0$ the path $x$ has hyperbolic **diameter** $\le C_\Omega(M+1)$ by 18.8, and
\[
 |G(z)-z-y_0|<M+1/2\qquad(z\in D).
\]
This is a bound on the entire domain and hence also on a geodesic between extreme points, although the geodesic need not lie on $x$.

Let $r_\pm=-y_0\pm(M+2)$. At any connected excursion of this geodesic beyond $r_++2$ put $\delta(u)=\operatorname{dist}(z(u),\partial D)$ and $\sigma(u)=\min(1,\delta(u))/2$, using hyperbolic arclength $u$. Koebe gives $|z'|\le2\delta$, so $\delta$ and $\sigma$ vary by at most a factor $e^2$ per unit. Here $\delta\le2Y$ because $D\subset\mathcal E$ lies below $Y$ and $\Re G>1$ forces height $\ge-Y$. Sample every unit. The disks of radii $\sigma$ lie in the same component of $\Re G>1$ and in intrinsic balls of radius $\log3$. The minimizing geodesic property bounds multiplicity by five, so the sum of squared Euclidean radii is at most $10Y/\pi$. Cauchy–Schwarz bounds the length of that excursion by $C'\sqrt{M+1}$. The left bound uses the other sign. For an endpoint outside the band use only its last excursion, paying at most two additional units of horizontal distance. If the whole geodesic lies to one side, the same estimate controls its horizontal extent. Thus with $R=A(h_1+\sqrt{1+X})$ either $\operatorname{osc}\Re x\le R$ or
\[
 -\max\Re y-R\le\Re x\le-\min\Re y+R.
\]
The first alternative retains a possible large offset. The formula for $R$ is monotone under restricting the parameter interval.

**Extrema on subintervals.** Let $B$ bound the two errors in (20.2), $R\ge2B$ dominate the inverse errors and $E_i=(3i^2-2i)R$. For any subinterval where $\operatorname{osc}\Re\tau\ge(6i-2)R$ the induction claims
\[
 \max\Re x_i\ge i\max\Re\tau-E_i,\qquad
 \min\Re x_i\le i\min\Re\tau+E_i .
\]
The base uses $\beta_0=0$. On an interval eligible for $i+1$ start at the maximum $\Theta$ of $\Re\tau$, move toward a minimum and stop at the first drop of $(6i-2)R$. On this trimmed interval $\operatorname{osc}\Re x_i\ge i(6i-2)R-2E_i=2iR>R$. Hence the second inverse alternative applies, giving $-\min\Re y_i\ge i\Theta-E_i-R$. At the point realizing this minimum the value of $\Re\tau$ is still at least $\Theta-(6i-2)R$. This makes the penalty at most $(6i-2)R+R+2B\le6iR<E_{i+1}-E_i$. The analogous trim starting at the minimum gives the second inequality. This allows different points for the extrema. With the auxiliary $x_{m+1}=\tau-\beta_m$ the bound is
\[
 \operatorname{osc}\Re\tau\le
 \frac{\operatorname{osc}\Re(\tau-\beta_m)}{m+1}
 +6(m+1)R .
\]
If the interval is too short in real range for induction this bound holds directly. Independently each backward step for $\operatorname{osc}\Re\beta_{i-1}$ costs at most $\operatorname{osc}\Re\tau+\operatorname{osc}\Re\beta_i+4B+2R$ by the two endpoint errors of each comparison.

**Closing the induction on the ray.** For the terminal tail apply 17.11 to the sibling itself, counting turns $d/q$ rather than $d$. At $d\ge C_8Uq$, $|\log\nu|\le Cq/d$ in its own multiplier. Thus 2.4 gives $|\mathsf T-q|\le C$, including the landing. Choose $m_*=\lceil C_8U\rceil+2$, $\rho_1=q^{1/5}$ and $\rho_{m+1}=\rho_m(1+C_9/(m+1))$ with $C_9\ge2(2C_7+2)/\eta$. The harmonic sum bound gives $\rho_{m_*+1}\le q^{1/5}(m_*+1)^{C_9}$. Since $m_*=O_\theta(1+\log^2 q)$, all $\rho_m$ are strictly between $q^{3/20}$ and $q^{1/4}$ eventually, and $(m_*+1)\rho_{m_*+1}=o(q^{1/3})$.

At $d=q-4$ the connector gives $|\tau|=O(U)=o(\ell)$. On the first block up to $2q-\rho_1$, test the closed disk $|\tau|\le c_2\ell$ through its compact chart image. On it, 16.9 with $\beta=0$ gives $b_\ell(u_{q-\ell})=\tau+O(1/\ell)$ whereas 20.5 bounds the same value by $o(\ell)$. The improvement to $|\tau|<c_2\ell/2$ makes the tested set open as well as closed on the interval.

At block $m\ge1$ take the maximal closed initial interval with $|\tau|\le\eta\rho_{m+1}$ and the old coordinates through $\beta_{m-1}$ bounded by $q^{1/3}$. Existence follows from the preceding block and the strict position margin $O(q^{1/3}/J)$ even at a limit point. On this interval invoke 20.6 **first** with $\rho'=\rho_m,\rho=\rho_{m+1}$. It supplies $\beta_m$ with $|\beta_m-\tau|\le C_7\rho_m$, $|\Im(\beta_m-\tau)|\le\ell$. Consequently 20.2 applies and all $|\beta_i|+B\le c_\Omega J/20$ eventually. If $|\Im x_i|\le Y$, then $|\Im\beta_{i-1}|\le C_0+Y+B$. Otherwise $|G(x_i)|\le1$, giving $|\Im\beta_{i-1}|\le|\Im\beta_i|+C_0+2B+1$. With the endpoint estimate all imaginary parts are $O(\ell+m+1)$. The real ranges of $y_i$ are at most $2q^{1/3}+2B$. Thus $R=Cq^{1/6}$ suffices and
\[
 \frac{(m_*+1)^2R}{\rho_1}
 =O_\theta\!\left((1+\log q)^4 q^{-1/30}\right)\longrightarrow0.
\]
The extrema bound therefore gives variation of $\tau$ at most $(2C_7+1)\rho_m/(m+1)$ including the bounded imaginary part. From $|\tau|\le\eta\rho_m/2$ at the start this improves to $|\tau|<\eta\rho_{m+1}/2$. Using the unrounded range bound above in the backward recursion gives
\[
 \operatorname{osc}\Re\beta_i\le
 4C_7\rho_m+6(m+1)^2R+(m+1)(4B+2R)\le(4C_7+1)\rho_m.
\]
The imaginary variation costs at most another $\rho_m$. With $C_{10}=5C_7+3$ the moduli therefore stay below $C_{10}(m+1)\rho_{m+1}<q^{1/3}/2$. All criteria have strict margins, so the initial interval extends to the full block. The blocks terminate at $d=(m_*+2)q-\rho_{m_*+1}>C_8Uq$, overlapping the already controlled tail. This proves $|\mathsf T-q|<q^{1/4}$ for the required whole sibling ray segment.


## Why the entire copy is on the small side, T §22 pp. 130–133

Use the coordinate and branch from 2.3 and 2.7. With $r=20\pi/q$, at the attachment $\widehat c$ one has $|\mu-1|\le 2\pi/q^2$, $\mathsf T=1/t\ge q^2$. If the level $r$ is reached on $N$, by 2.7 the component through $\widehat c$ of the closed sublevel reaches it. The whole component has $\Re\mathsf T>0$ and $0\le\Im\mathsf T\le C_0$, and where equality with $r$ holds we have $|\mathsf T|=(1+o(1))q/10$. First cut along $\Re\mathsf T\ge q/2$ at the component through $\widehat c$, then along $\Re\mathsf T\le 2q$ at a point of the new left boundary. The closed-sublevel lemma 2.5, first for $-\Re\mathsf T$, then for $\Re\mathsf T$, gives a continuum $Q_2$ meeting the two vertical sides of
\[
 R=[q/2,2q]\times[-1,C_0+1].
\]
It misses both horizontal sides. The argument requires no path in the original copy. The chart identifies $R$ injectively with a compact set in the parameter plane since $|\mathsf T|\ge q/2$.

The two bounding rays of the wake $W_H$ meet $M$ only in the landing point $r_H$ after adjoining endpoints. As $N$ avoids $r_H$ and contains $\widehat c\in W_H$, connectedness puts it in the open wake. Also $N\cap\overline H=\{\widehat c\}$. These are root and orbit-portrait assertions from 2.6, independent of any assumption on local connectivity of $M$.

* From $q-i$ to $q$, the open portion is in $H$ and the endpoint on $\partial H$ differs from $\widehat c$.
* On the sibling ray to depth $n(q-4)$, use 21.5. On the equipotential to the $\vartheta_0$ ray use 17.14, with variation $O(2^{-3n})$. These portions have $0\le\Im\mathsf T\le C_0$ and stay strictly between the vertical sides. They are outside $M$ except at the sibling root.
* Let $T_1$ be the latter endpoint and maximize height on the vertical through $T_1$ among points in $R$ on the two rays bounding $W_H$. Adjoining $r_H$ and infinity makes the rays compact on the sphere and neither extra endpoint is in the chart image of $R$. The maximum $T_2$ exists since the test includes $T_1$. At each tested point $\Re\mathsf T=q+O(U)$, $|\mathsf T|/q\to1$. Hence with $J=\lfloor q/2\rfloor$ we have $|Jv|\to\pi$. By 16.4 depth in turns is at least $J-(\log_2 C)/n\ge q/3$. Proposition 17.13 now excludes $\vartheta_1$ by the negative real sign and gives depth $q+O(U)$ on $\vartheta_0$. The intervening arc on $\vartheta_0$ also stays in the interior of $R$, by the same estimate for every intermediate depth. There is no need for the height along that arc to be monotone.
* The rest of the vertical to the top edge has no further intersection with the wake boundary and ends in $H^-$ outside $\overline{W_H}$. Thus it misses $N$.

The resulting compact path misses $Q_2$, so one can polygonally approximate within half the separation, keeping the endpoints and other vertices in the interior. Convexity of the rectangle keeps all intermediate segments inside apart from the endpoints. Subdivide at intersections and at the ends of any shared edges, then take a simple path in the resulting finite graph. This crosscut separates the open vertical sides, by Jordan separation. It cannot miss a connected set meeting both of them. This rules out the assumed level contact.

Thus 2.7 applies on **all** of $N$. Taking $C$ there gives
\[
 \operatorname{diam}N\le 2Cs_H(20\pi/q+2\pi/q^2)
      \le42\pi Cs_H/q,\qquad
 0\le\Re v=\frac{\Im\mathsf T}{2\pi}|v|^2
      \le800\pi C_0/q^2,
\]
where $|v|\le2|\mu-1|$ for large $q$. The constant is absolute, with a threshold allowed to depend on the fixed $\theta$. Conjugation restores negative $t$ and leaves absolute values, periods, denominators and the conformal radius unchanged.

## Exact consumers

**T-RECORD, F047, F075, P037, T §22.** For [F pp. 6, 9](https://zenodo.org/api/records/25506929/files/jaswal-mandelbrot-locally-connected.pdf/content#page=9) and [P p. 4](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies.pdf/content#page=4), first take the absolute $\theta$ from 1.2 and then the maximum of the two thresholds for this $\theta$. At $j\ge2$, $p=q_j>\max_{i<j}q_i$, either $k=q_{j-1}<p^\theta$ or $|t_j|>p^{-\theta}$ gives a **radius** $s_Hp^{-1/5}$ about the root. Otherwise the just-proved estimate gives **diameter** $Cs_H/\lfloor p^{\theta/2}\rfloor$, with both dividing equalities allowed. Here the floor is the sibling denominator and differs from $p$. A diameter bound in the first case includes a factor of two. In either case a point-to-root estimate $\le s_H$ holds for all sufficiently large records since the copy contains its root. Both estimates here use a nest starting from $M$.

**T-SHRINK, F009b, F026, F031b, F033b, F048, F074, P027.** For F pp. 2–4, 6, 9, §4.2 and P p. 4, the hypotheses are weaker. Strict records tend to infinity along a subsequence in any unbounded sequence of positive integer denominators. For the nest starting at $M$, $s_H\le2$ follows from Schwarz–Pick on $\psi_H/2$. The diameter along the records tends to zero and containment does the rest. For a general starting copy use T-TAIL and the uniform continuity of one fixed tuning. Nested compactness gives a single intersection. Apply [P B.16](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies.pdf/content#page=66) to the tuning maps of these full copies, each simple in P's sense. The ambient fiber lies in each copy, hence is trivial. This is the separate P-LC input for local connectivity in $M$. Neither a growth rate for all the denominators nor a common sign is used. P's overview of the satellite result and of F's area conclusion is independent of the proof of P B.16. The latter implication does not use F 1.1.

**T-DISK, F076, [F pp. 9, 12–13](https://zenodo.org/api/records/25506929/files/jaswal-mandelbrot-locally-connected.pdf/content#page=12).** In the all-satellite case the parent $H$ at each record is satellite since $j\ge2$. For the root $z$ of the next copy, 2.2(a) gives $|z-c_H|\le C_{\rm sat}s_H$ by continuity on the closed disk. T-RECORD bounds $|c-z|$ by $s_H$. Thus the disk of radius $s_H/4$ about $c_H$ lies in $H\cap D(c,(C_{\rm sat}+2)s_H)$ by Koebe. Its relative radius is $1/[4(C_{\rm sat}+2)]$. The radii tend to zero by disjointness of these disks in the bounded region $M$.

In the remaining case remove the whole word through the last primitive level $N_0$, using the level classification F 2.1–2.2. At the untuned point $x$ the preceding estimate applies. Fix an inverse of the quasiconformal extension in LY-EXT for this particular $N_0$, with bound $K$, and restrict it to a fixed round disk $V$ about $x$. Eventually $x$ and the closed disk of radius $s_H/4$ about $c_H$ lie in its half disk. F 4.1 excludes $x=c_H$. For $A=4(C_{\rm sat}+1)$ and $d=|\tau(c_H)-c|>0$, QS-LOCAL gives a disk of radius $d/L_K(A)$ about $\tau(c_H)$ lying inside $D(c,2d)$ and inside the image of the small disk. This image belongs to a hyperbolic component since tuning on $H$ gives a hybrid equivalence on the filled Julia set of the return and is conformal on the attracting basin, and $\tau(H)$ is connected. Continuity gives $d\to0$. This yields relative radius $1/(2L_K(A))$ depending on $N_0$, at a sequence of scales. It gives neither uniformity over arbitrary primitive prefixes nor the all-scales assertion of F 5.4.

The conclusions here use the external level, wake, hybrid, quasiconformal extension and fiber results at their stated interfaces. The deductions from those interfaces do not require a stronger version of them. T-NEAR1 and T-SAT1, which supply the chart used above, are treated independently in G2 and rechecked in the accompanying cross-review.
