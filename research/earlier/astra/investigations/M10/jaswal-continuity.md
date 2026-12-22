# Continuous return points in Jaswal’s satellite preprint

22 December 2026, M10. Second reading, with §§1–4 derived from the paper before seeing the first audit. I used the [v2 PDF](https://zenodo.org/api/records/25506943/files/jaswal-unbounded-denominators.pdf/content), DOI 10.5281/zenodo.25506943, in the M22/check source collection. Its SHA-256 verifies as 972244c47e4bc2a0ff60d0c53d8823016ce5ac875d9b1c671456da36c5ece6c5. The target is Lemma 20.2, pp. 117–118. I checked the stated local inputs at Lemmas 2.3, 16.4, 16.7, Proposition 16.9(a), Proposition 18.2(b), Lemma 18.3 and Proposition 18.4(a)–(c). Their proofs are outside this check. The motion and the use of the lemma at block endpoints are considered below.

**Verdict.** Under those inputs I find no loss of continuity, no branch obstruction, and no accumulated error in Lemma 20.2. One pair of normalized motions suffices simultaneously for every index and every interval at fixed data. Even the stronger return errors $O(J^{-1}+J^2/q)$ hold. This conclusion concerns the local lemma and its interface with §21. It does not certify the rest of the paper.

## 1. One parameter disk, including the reference root

Keep $p,H,q,n$ fixed as in §20.1, $J=\lfloor q^{2/5}\rfloor$, $v=2\pi i/T$, $T=q+\tau$, $|\tau|\le q^{1/3}$. The ray points in this range have a single continuous $T$ by 2.3(a). They all satisfy $|v|\le 4\pi/q$ and lie in the central half of a **single** disk $V=\{|v|<c_5/J\}$ for a small absolute $c_5$. In the affine chart $z=u_J(v)+e_J(v)x$ write $R_v$ for the return $F_v=f_v^n$ and $\Pi_v=R_v^{2J}$ for its iterate. All evaluations in what follows use this moving chart, including at $v=0$. In particular $0<h<n$ by §15.1, and §16.1 uses $e_J=z_{Jn+h}-z_{Jn}$. These chart labels are single-valued functions of $\mu=e^v$, even though the auxiliary periodic cycle $W$ of §15.1 may undergo monodromy. The coordinate integrals defining $A_{J,v}$ and $b_{J,v}$ in §16.5 are based on the specified chart and a convex pole-free domain. No choice from the universal cover of §16.1 remains in these evaluations.

For $c_5\le\pi/6$ and large $J$, Lemma 16.4 with $4J+2$ in place of its time bound and $\epsilon=\pi$ separates the first $(4J+2)n+1$ critical-orbit points throughout $V$. In particular the affine chart is defined and the motion of $z_1,\ldots,z_{(4J+2)n}$ fixes the chart positions $0,1$ of $z_{Jn},z_{Jn+h}$. Extend it and $\infty$ to a motion $h_v$ of the sphere as in Lemma 20.1(a), using the motion extension theorem cited there.

Set $N=2Jn$. The critical points of $\Pi_v$ in physical coordinates are the roots of $f_v^a(z)=0$, $0\le a<N$, with critical image $z_{N-a}$. For each $a$ these roots are simple, and the sets are disjoint, since any failure forces a positive return to zero in fewer than $N$ iterates. The orbit meets zero exactly once up to the iterate in question, so the local degree is two. The critical values are distinct as $a$ varies. Consequently for every fixed target $y$ in the root chart the distinct preimages of $h_v(y)$ move without collision. For a target outside the marked critical values this follows by injectivity of $h_v$. Over a marked critical value the prescribed double roots persist locally as the same holomorphic roots of $f_v^a(z)=0$, and all other roots stay simple. In particular a regular preimage cannot disappear into one of the persistent double roots, which would increase its local multiplicity. Labels of all distinct preimages thus continue on $V$, since the leading coefficient never vanishes on compact paths and the disk is simply connected.

This constructs $H_v$ with $\Pi_v H_v=h_v\Pi_0$, based at the identity, choosing the label by its **root** preimage. Every fiber is exhausted, so $H_v$ is onto as well as one-to-one. In particular the preimages $0,1$ above the marked $z_{3Jn},z_{3Jn+h}$ stay $0,1$. No part of this construction uses the later return index $i$.

## 2. Continuous forward and inverse motions

For either normalized motion $g_v$ the joint continuity can be seen directly. For any sequence $x_a\to x$ on the sphere, discard constant subsequences and assume $x_a\notin\{0,1,\infty,x\}$. The holomorphic functions $g_\bullet(x_a)$ omit $0,1,\infty$. By normality a subsequence converges spherically on compact subsets. Its limit agrees with $g_\bullet(x)$ at the base parameter, and agrees everywhere by Hurwitz and injectivity, working in a local sphere coordinate near equality. This proves joint continuity. For the inverses use compactness of the sphere and uniqueness of the preimage. Lemma 20.1(c) gives uniform displacement $O(J|v|)$ on any fixed bounded chart disk for both directions. For the inverse bound one can apply Schwarz–Pick first to the forward path from $g_v^{-1}(y)$ to bounded $y$. Its length in the twice-punctured plane is bounded by a constant on the central half-disk, and a bounded hyperbolic neighborhood of a bounded Euclidean set avoids a neighborhood of infinity. The forward Schwarz estimate therefore applies on a fixed larger bounded disk.

## 3. A single-valued formula for the returning label

Put $P_{i-1}=z_{((i-1)q+J)n}$, $Q_i=z_{(iq-J)n}$ and $P_i=z_{(iq+J)n}$ in the moving chart. Suppose the adjacent incoming coordinates $\beta_{i-1},\beta_i$ are defined and bounded by $q^{1/3}$. The canonical small solution in Lemma 16.7(c) represents each of the two actual points by univalence on the larger incoming disk. Also $2q^{1/3}=o(J)$, $J=o(q)$, so all three smallness hypotheses of Proposition 16.9(a) hold with the same cutoff at every index. It gives
$$
 Q_i=R_v^{q-2J}P_{i-1},\qquad
 b_{J,v}(Q_i)=\tau-\beta_{i-1}+O(J^{-1}).
$$
The other $2J$ iterates give $\Pi_v Q_i=P_i$ exactly. With $Q_i^0=H_v^{-1}Q_i$ and $P_i^0=h_v^{-1}P_i$ we thus have $\Pi_0Q_i^0=P_i^0$ and both displacements are $O(J/q)$. The chart points stay inside the $1/50$ disks because the original points are within $1/200$ of their respective centers. By 16.7(b),(d), varying first the point and then $v$ at fixed chart coordinate costs at most $O(J)\,O(J/q)+O(J^2)\,O(1/q)$. Hence
$$
 b_{J,0}(Q_i^0)=\tau-\beta_{i-1}+O(J^{-1}+J^2/q),\qquad
 A_{J,0}(P_i^0)=\beta_i+O(J^2/q).
$$

Write $D_J(y)=b_{J,0}(\Psi(J+y))$ with $\Psi$ interpreted in the root chart. On $|y|<c'_2J$, Proposition 18.4 gives $D_J(y)=y+O(J^{-1})$, $D_J'=1+O(J^{-2})$. On the concentric disk of half this radius the derivative bound gives univalence by straight segments. Rouché gives an inverse branch $d_J$ on $|w|<c'_2J/4$ with $d_J(w)=w+O(J^{-1})$. Every target above lies there for large $q$. The same fixed formula
$$
                     x_i=d_J\big(b_{J,0}(H_v^{-1}Q_i)\big)             \tag{JC}
$$
therefore works for every $i$. It gives a continuous function on the entire admissible parameter set for this pair of incoming coordinates. Univalence of $b_{J,0}$ on its $1/50$ disk shows $\Psi(J+x_i)=Q_i^0$. The translation law has sign $F_*\Psi(x+1)=\Psi(x)$, whence
$$
          F_*^J\Psi(x_i)=F_*^{2J}\Psi(J+x_i)=P_i^0 .
$$
The incoming inverse segment $A_{J,0}^{-1}([0,A_{J,0}(P_i^0)])$ stays at chart distance $O(q^{1/3}/J)=o(1)$ from zero by 16.7(b),(c). Along this segment (18.1) applies, and $|\varphi-J|\le q^{1/3}+O(J^2/q+J^{-1})<c_\Omega J$. Thus $P_i^0$ lies in the required component $\Omega_J(c_\Omega J)$, with
$$
     x_i=\tau-\beta_{i-1}+O(J^{-1}+J^2/q),\qquad
     \Phi_J(x_i)=\beta_i+O(J^{-1}+J^2/q).
$$
The right-hand errors tend to zero as $O(q^{-1/5})$, with no dependence on $m$ or $i$.

## 4. What is carried across intervals

There is no recursion in (JC). In particular one must not assume that $H_v$ and $h_v$ coincide or that the orbit at the root models all $mq$ iterates. Every use starts again with the **actual** critical orbit of the given parameter and ends with the actual next $\beta_i$ up to the displayed error. Motion choices need not give unique answers, but fixing them once gives exactly the same answer at shared indices on overlaps. The nonperiodic lift here is fixed by $d_J$ on a disk. It is never selected by a moving logarithm or by transporting $\Psi^{-1}$ past its critical values.

Proposition 21.3 only requires continuous paths on each compact interval with these two one-step bounds. Its terminal auxiliary variable $x_{m+1}=\tau-\beta_m$ need not equal the next block's genuine $x_{m+1}$. The induction in Proposition 21.5 carries the bounds on $\tau,\beta_0,\ldots,\beta_m$ across a block endpoint, all functions of the original parameter, not the auxiliary variable. Even inside a block the stated downstream accumulation $O((m+1)R)$ in (21.3) is allowed. There $m=O((\log q)^2)$ and $R=O(q^{1/6})$, so $(m+1)^2R/q^{1/5}\to0$. Verifying the independent area and inverse estimates underlying that choice of $R$ is outside this local check.
## 5. Comparison after the independent calculation

The estimates and interpretation agree with [M08, §3](../M08/jaswal-19-20.md). The additional check here makes the simultaneous choice (JC) and the difference between a block's auxiliary last variable and the next genuine return explicit. A useful expository addition after the statement of Lemma 20.2 would be to fix the two motions for $K=J$ throughout the ray and use (JC) on the common target disk.
