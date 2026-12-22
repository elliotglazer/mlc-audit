# Uniformity through a satellite prefix

I checked [the first record proof](../h/h-first.md) and [the independent comparison](../g/cross.md) at revision c7e484c against [T v2](https://doi.org/10.5281/zenodo.25506943), pp. 37–64. The local PDF matches the [U digest](../h/h-sources.md). The estimates below check the induction and cutoffs, taking the local dynamical and motion estimates proved there as inputs.

## Inheritance and shortening

Fix **one** sufficiently large denominator bound $p$ for the entire chain from the main cardioid, including every shorter prefix. Write $L=\log(10p)$, $B=e^{\sqrt L}$. Neither the period $n$ nor the number of letters is bounded in terms of $p$. At a step of denominator $k$ the parent period is $n^-=n/k$.

First, the delay estimate of T §8 starts at 4. The transferred logarithmic excess is at most $C\tau_-^C\log(2k)$, so halving costs $O(1+\log\tau_-+\log L)$ turns beyond $\tau_-/k$. Absorb $C\log\tau_-\le\tau_-/4+C'$ to obtain $\tau_H\le3\tau_-/4+C''\log L$. Iteration gives $4+4C''\log L$ even for repeated doublings. Thus the common $B_0$ in 9.4 can be fixed before shortening. Its area inequality $n(\Lambda-1)^2\le CK(n-1)$ loses no period factor.

For 9.5(a) the good phase can vary with the pair and depth. Take all $n$ images of the given pair at depths $d-j$ for $0\le j<n$. With $\tau=\lceil B_0(\log(2K)+\log L)\rceil$, the tested depths $d-j-\tau n$ lie in $[nx_1,nx_2]$ if $n(x_1+\tau+1)\le d\le nx_2$. Returning from the selected phase costs at most one critical join. For (b) apply (a) to the image at $d-\tau n$. This second loss restores admissibility by pulling back a geodesic of cusp heights $O(1+K)$, since $2^{-\tau}C(1+K)\le\log 2$ after enlarging $B_0$. The discard is **$2\tau+1$** turns.

Take $D\ge\max(2,2C_{14},(2C_{14})^4)$. Fix any real $x\ge L^2$. For every $x'\in[1+L^2/k,x]$ the shift in 10.1 gives
$$
 (nx'-j)/n^-\ge k(x'-1)+1/n^->L^2.
$$
Thus the parent bound $DL$ applies, including after any phase shift. At the first letter use 10.1(c) directly. In both cases $d/n^-=kx'\le px$ and $e^{C_{15}DL}=(10p)^{C_{15}D}$, giving the common initial bound $M=(10p(2+x))^E$ for one fixed $E$. The angle-dependent gluing threshold in 10.4 affects homotopies only. The number of motion steps depends logarithmically on $k+\lceil d'/n^-\rceil+3$.

Starting at $K=M$, while $K>DL$, replace $K$ by $\max(DL,K^{3/4})$, which dominates $C_{14}(L+\sqrt K)$. The logarithms of consecutive **input** bounds decrease by a factor $3/4$, so they sum to at most $4\log M$. Since $2\tau+1=O(\log K)$ on these inputs, every partial discard is bounded by $C_0(L+\log(2+x))$. This is smaller than $x-1-L^2/2$ uniformly for $x\ge L^2$ by testing the left endpoint of that range and differentiating the difference. Each invocation therefore has a nonempty interval. The resulting $DL$ holds at every such $x$, which closes the induction with the original $D$.

## From the last shortening to Theorem 1.2

In phase 1 no critical input occurs in fewer than $n$ forward steps. Thus 9.5(a) at $d\ge2nL^2$ gives $\log k+O(\sqrt L)$ with coefficient one. In 11.6 first bound the distance to the spokes by $C_{19}\sqrt L$ subject to $\lceil4L^2\rceil-\lceil C_{18}\sqrt L\rceil\ge2L^2$. Then choose $C_{18}\log2>2C_{19}$ and increase the lower cutoff on $p$. The net costs $O(2^{\lceil C_{18}\sqrt L\rceil}\log(2k))$ points.

Put $B_\delta=B+\delta^{-1}$ and $R=B_\delta+1+\log N$, with $1/p\le\delta\le1$. In 12.4 apply 7.3 afresh at each parameter. Contraction restores the same smaller disk at every interior step. Only the terminal step requires two successive power changes for exclusion. Fix $E_0$ covering these powers so that $2a''<k$ for $k\ge R^{E_0}$. The first capture costs $O(L^2+a')$ turns here. For $k<R^{E_0}$ it costs $O(L^2+k\log(2k/\delta))$ by 11.3(c). These and the $O(1+\log N)$ steps of polynomial cost in $R$ fit in $R^{C_{21}}$. Now $N=\lceil B_\delta^{2C_{21}+10}\rceil$ gives $R\le2B_\delta$ and $R^{C_{21}}\le N$ uniformly. The final power $C_*\ge1$ is fixed before $b=1/(10C_*)$, $\theta=b/(3C_*)$.

**Correction to the comparison at c7e484c.** In its “Power alternative” the intermediate bound $(2k)^{C_*}$ fails for $k=2$ and $p\to\infty$. T p. 63 correctly uses
$$
 B_{1/k}^{C_*}=(B+k)^{C_*}\le(2p^\theta)^{C_*}=2^{C_*}p^{b/3}
$$
once $B\le p^\theta$. For $|t|<p^{-b}$ the hypothesis forces $k<p^\theta$, and the parent chart error $32p^{-b}/k^2$ is strictly below the reciprocal power. For $j=2$ the parent length is zero. The multiplier error is $O(p^{-1+(C_*+1)\theta})$ here and $O(p^{-9/10})$ for $|t|\ge p^{-b}$. Both improve the closed sublevel radius $p^{-1/4}/2$ to less than $p^{-1/4}/4$, including the attachment by equality there. T 2.7(c) then gives radius at most $s_Hp^{-1/5}$ for large $p$. The correction leaves Theorem 1.2 intact. Records outside its strict alternative require Theorem 1.3 separately.
