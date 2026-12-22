# Bounded type and the parameter disks in F §5

Independent check of F pp. 11–19 at `d09a04a42482067bd596852522dd6057c765a248` and the parallel notes on returns R1–R6, copies C1–C3, bounded type B1–B7 and depth indices D1–D4. The manuscript is M in [the edition record](d-sources.md). The other primary file IDs there are Ly, Lyu97, DL and Vai90. Page numbers below refer to printed pagination. This review uses published theorems. It does not certify the proofs of all those theorems from first principles. In particular, the primitive comparison and the unbounded satellite estimates have their own proof obligations.

**Result.** The quantifiers needed in Proposition 5.4 work. The radius fraction can be chosen independently of both halves of the itinerary. The cutoff for the radii is pointwise. The inference from straightening *on* connected germs to coverage of nearby parameters requires an extra argument, supplied by B5 and X3 below. Sections X2 and X4 give an independent way to obtain complete round inverse domains and compare consecutive scales. They use only the local family in Lyubich's unstable-manifold theorem, without a claim about a projection of his final union of graphs. X5 also gives a transfer using transverse differentiability. It is optional.

**Register uses.** X1 checks DL-TYPE, DL-BEAU, DL-MLC, LY-REALIZE and LY-SHIFT. X2 and X4 address LY-SPLIT, LY-DISK, LY-ANALYTIC and LY-SEQ. X3 checks LY-OPEN and LY-HOL. X4 gives the application of LY-K. X5 is an independent route for the last step.

## X1. Which uniform statements enter

* The word length is a count of successive maximal letters. The period is the product of their periods. The simple restrictions in [Lyubich 1999, §§5.1–5.2 pp. 362–364](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=44) allow a common $\beta$ contact. The satellite root is missing from the operator domain, and an infinite continuation misses it at every finite level. Indeed the straightening at any root would be $1/4$, which belongs to no proper letter, by the neutral fixed point and R4, with the satellite root case excluded as in R6. There is no a priori need for injectivity of renormalization on the projected complex horseshoe.
* [Dudko–Lyubich 2026, Theorems A and B pp. 99–100 and (2.7) p. 107](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.2.pdf#page=4) apply to **all** bounded relative periods. Mixed itineraries are allowed. If the absolute copy periods $p_j$ occur in the ordered simple return periods $u_n$, one only needs this inclusion. The first $p_j$ greater than $u_{n-1}$ gives $u_n/u_{n-1}\le p_j/p_{j-1}$ and the position of $p_j$ in the longer list is at least $j$. Thus B2 transfers the cutoff in the right direction, including for all the suffixes used in B4. The initial modulus for a quadratic polynomial in $M$ can be fixed at least one by cutting between heights $h,2h$ for $h\ge2\pi$. One may halve the eventual lower bound to select actual representatives.
* I checked the comparison in D2 against [DL §§3.3.3, 3.4.3–4 pp. 118, 121–123](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.2.pdf#page=23). The embedded half-annulus is on the peripheral side of the simple closed geodesic. In the intersection component containing the smaller marked bush the minimum of the two condenser functions is one near that bush and zero near every boundary point. This gives the asserted factor two and the sum of the **direct** widths. To apply Proposition 2.7 with a fixed outer target $V$ in D1, one can also intersect $Y_j$ with $V$, keep the component containing the central little filled set, and take the minimum with the fixed Green collar potential of $V$. The added energy is bounded independently of $j$, and Remark 2.8 keeps out the other bushes. This removes any need for a separately chosen $Y_j$ to lie inside $V$. In D3, (6.2) of [DL p. 134](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.2.pdf#page=39) is the appropriate alternative. Writing $w_a<2w_j$, the two possible widths on its left or right yield $w_{j\pm1}\ge (C_\delta/40-2)w_j$ using D2. Rescaling by $\Delta^j$ still gives strict growth by one fixed factor if $C_\delta/40-2>\Delta$. Thus every late direct index is controlled. D4 still invokes the geometric proof of (7.2). The published Theorems A and B suffice for my argument.
* The future parameter exists by nested compactness and is unique either by F 4.3 or by the separate rigidity route of B2 using [Lyubich 1997, pp. 187, 198–199](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6546-11511_2006_Article_BF02392694.pdf#page=3). Uniqueness implies that **the whole sequence** of compact levels shrinks by nested compactness. Their distinct centers converge to the base. This uses no uniform rate in the word.
* In [Lyubich 1999, (8.1), Lemma 8.1 pp. 389–391](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=71) the lower bound must hold from time zero and be independent of the future. With the common polynomial cutoff $n_b$, prepend exactly $n_b$ letters to the chosen future and renormalize the realizing polynomial $n_b$ times. The resulting germ and every subsequent return have the required common lower bound. Disjoint letters, the normalized product restriction and the root exclusion above verify the itinerary claim. The hypotheses giving extra injectivity on the real slice are unused. Keep the entire two-sided word when choosing an unstable line.
* In B3 the primitive comparison gives a disk at radii $(C_{\rm pr}+1)s_H$. For the pure satellite case use strict record denominators after the first level and above both thresholds, with the integer part in the second size estimate sufficiently large. Both alternatives give distance at most $s_H$ from the root. Hence $(C_{\rm sat}+2)s_H$ works. These radii tend to zero by disjoint Koebe disks, with $M$ contained in the closed radius-two disk. The open disk misses $-2$, a harmless correction on F p. 11. A finite prefix ending in a primitive letter uses one fixed tuning. Local extensions of the straightening in [Lyubich 1999, Lemma 5.4 p. 366](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=48), inverted and restricted near the base, suffice by compactness. The extension across a satellite cusp is never needed. [Väisälä 1990, §5.6 p. 370](https://www.acadsci.fi/mathematica/Vol15/vol15pp355-379.pdf#page=16) applies in a fixed concentric half-disk. These are subsequence results. They impose no upper bound on gaps in the levels.

## X2. Local unstable charts and one-step maps

Use the full shift $\Sigma$ on the finite complex alphabet, left shift $\sigma$, and the marked germs $f_\omega$ of B4. I use the following content of [Lyubich 1999, Theorem 8.4 p. 394 and Theorem 8.8 pp. 398–399](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=76).

1. The stable tangent is the hybrid tangent. The complementary unstable complex line $E_\omega$ is invariant and uniformly exponentially expanded. In §8.3 p. 393 the norm inequality is read on unit vectors, equivalently with the initial norm as a factor. Our use of it below will be on periodic orbits only.
2. There is a continuous family of local analytic one-dimensional manifolds through the marked points, tangent to $E_\omega$. Renormalization takes one manifold germ to the next with an inverse germ through the base. This last assertion is also explicit in the passage back to the one-step operator on p. 399. The required sense of continuity is the local analytic charts of F p. 15 (iv), as supplied by the continuous graphs on p. 399. An embedded one-dimensional manifold has an immersive chart. An injective analytic map **into that manifold** also has nonzero derivative, by the scalar univalence theorem in a coordinate on the manifold.

Choose a finite partition into clopen pieces subordinate to these chart neighborhoods. After restrictions and rescaling use $\gamma_\omega:\mathbb D\to QG$, with $\gamma_\omega(0)=f_\omega$, holomorphic in the scalar argument and jointly continuous. At this stage these are only local disks. The germ
$$
 h_\omega=\gamma_{\sigma\omega}^{-1}R\gamma_\omega
$$
is conformal at zero. We verify a uniform small scalar domain, including control of the dynamics used to pull back attraction. This step is useful because properties W1–W4 on p. 395 do not by themselves give estimates on all nonlinear remainders in a continuously varying norm.

### Common representatives near a connected base

Here is a local detail concerning the topology in [Lyubich 1999, Proposition 3.1 p. 333, §4.1 pp. 342–343 and Lemma 11.6 pp. 416–417](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=24). Suppose $G:X\to QG$ is continuous on a metric space and $G(x_*)=g_*$ has connected filled set $K_*$. Near $x_*$ one may work on a common domain containing $K_*$, with norm-continuous representatives after a further small restriction. No assertion of local compactness of $QG$ enters.

Take nested smooth quadratic-like source disks $U_j$ of $g_*$ shrinking to $K_*$, by finite pullback of an inner smooth target enclosing it. All pullbacks are disks by the retained critical value. For each $j$ take a bounded small Banach ball about the representative on $U_j$ as in §4.1. Every sequence $x_i\to x_*$ has a subsequence with $G(x_i)$ converging in one Banach slice to a representative of $g_*$. Its domain contains $K_*$. For some $j$, restriction then represents the same germs and converges on $\overline U_j$ into the chosen ball. To see compatibility, take the closed deep domains inside the common component about $K_*$. A preimage of $0$ in $K_*$ persists in this component by Rouché. Choose the quadratic-like representatives in the Banach balls on slightly smaller disks, still containing that compact neighborhood or a further inner one. This is possible by taking the preimage of a fixed inner target with smooth boundary avoiding critical values, which persists under small perturbations. Thus the component of the two source domains containing zero still has image containing zero. Proposition 3.1 gives the common germ, even when a perturbed Julia set is disconnected.

A neighborhood of $x_*$ maps into a **finite** union of the chosen balls. Otherwise take $x_i$ within $1/i$ whose images miss the first $i$ balls and apply the preceding subsequence assertion. On a disk $U$ compactly inside all finitely many source domains, still enclosing $K_*$, the restricted functions are unambiguously determined by their Taylor coefficients at zero and are uniformly bounded. The coefficients vary continuously by §4.1 and Cauchy. Normal families and the identity theorem now give norm continuity on a still smaller closed disk enclosing $K_*$. Here and above a disk enclosing a filled set can be a topological disk. To ensure these deeper representatives define the original germs, retain an extra intermediate disk and use continuity at $x_*$ there. The finitely many original balls can from the start be taken with representative source domains containing fixed smaller neighborhoods of $K_*$. Take the intermediate disk inside all those neighborhoods. The same persistence of a preimage of zero on the common component applies. Finally if $G$ is analytic in a scalar chart variable, the representatives on the smaller disk vary analytically in that variable. Indeed the integrals around parameter triangles have zero Taylor coefficients by scalar analyticity, and so vanish identically.

### Common scalar return

Fix $\omega_*$ and hold its first letter, of period $p$, fixed on a cylinder. Apply the preceding argument at $(\omega_*,0)$ to $g=\gamma_\omega(t)$ and at $(\sigma\omega_*,0)$ to the output charts. With $P_j$ denoting the $j$th coefficient at the dynamical origin, consider
$$
 A_{\omega,t}(w)=\lambda g^p(w/\lambda),\qquad \lambda=P_2(g^p).
$$
At the base $\lambda\ne0$ by local degree two. Choose a connected neighborhood of $K(f_{\sigma\omega_*})$ compactly contained in the output domain and sufficiently small that the first $p$ dynamical evaluations are defined in the source representative. Indeed, after rescaling, the little filled set and all intermediate images belong to $K(f_{\omega_*})$, which is compactly inside the source. Shrinking the parameter neighborhoods preserves these inclusions and keeps $\lambda$ away from zero. We obtain a jointly continuous family $A_{\omega,t}$ on this fixed neighborhood, holomorphic in $t,w$. This is the normalized analytic extension in [Lyubich 1999, §5.3 pp. 364–365](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=46) near each base. Only this fixed itinerary and its continuation as an analytic function are needed.

Choose $j$ with $(P_j\gamma_{\sigma\omega_*})'(0)\ne0$. This exists by immersivity and the identity theorem on a neighborhood of the connected filled set. Solve
$$
 P_j\gamma_{\sigma\omega}(u)=P_j A_{\omega,t}
$$
for $u$ near zero. On a small fixed circle in $u$ the central simple zero is isolated. Rouché gives one simple zero for all nearby $\omega,t$, jointly continuous and analytic in $t$, by the contour formula for that zero. It equals zero at $t=0$ for every such $\omega$. For fixed $\omega$ it agrees near $t=0$ with the prescribed germ $h_\omega$. Hence **all** Taylor coefficients of the two dynamical maps agree throughout this small $t$ disk by analytic continuation. Equivalently the functions agree throughout their common connected dynamical neighborhood. The scalar solutions patch as germs on centered disks, hence agree on intersections. A finite cover gives one common parameter radius and joint continuity there.

Any attracting cycle of the output in this construction lies in the common dynamical neighborhood, after shrinking. For a direct upper semicontinuity check choose a quadratic-like representative of the limiting output with a smaller source compactly contained in that neighborhood and enclosing the limiting filled set. The fixed-inner-target construction above gives representatives on nearby sources still there. The output cycle thus has its full intermediate itinerary in a source representative of $g$. Its multiplier for the restricted return is a positive integral power of its multiplier for $g$, including when periods drop. Therefore
$$
 \gamma_{\sigma\omega}(h_\omega(t))\text{ attracting }
 \quad\Longrightarrow\quad \gamma_\omega(t)\text{ attracting}.
$$
This argument needs no uniqueness of continuation along arbitrary paths of disconnected germs.

## X3. Attracting disks and inverse coverage

The inverse in this paragraph is a local inverse to straightening on connected germs. A quasiconformal extension to a round disk, chosen solely by a bound on its dilatation, has no stipulated value on the complementary set. For that reason B5's separate verification of inverse coverage is important.

Fix $\omega$ and any small chart about $f_\omega$, including any rescaling used below. Put $c=\chi(f_\omega)$. By [Lyubich 1999, Theorems 4.11, 4.13 and Lemma 4.17 pp. 350–355](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=32) transfer a sequence of labels $u_i\to c$, $u_i\in M$, to germs with the external coordinate of $f_\omega$. These converge to $f_\omega$ in the product topology on the connected locus. Take a subsequence in a Banach slice as in Lemma 11.6, then a common deep restriction with the chart and the foliation box. This step involves just one fixed chart and a convergent subsequence. The associated plaques of connected germs are graphs $v=\psi_i(x)$ over the horizontal neighborhood, with scalar vertical coordinate. In a small closed parameter disk the differences
$$
 v(t)-\psi_i(x(t))
$$
converge uniformly to the difference for the base plaque. Indeed the horizontal image is compact and the foliation chart is continuous there. The limiting difference has a simple zero at zero by transversality, since the horizontal tangent is precisely the hybrid tangent. Rouché produces zeros tending to zero, with labels $u_i$. A sequence of missing labels would contradict this, so every sufficiently close label occurs in the given small chart. In particular applying this argument to the sequence of centers in X1 yields attracting points arbitrarily close to zero. No such point is zero by repulsion of all finite cycles at the base.

Here are details of the attraction test. Given a quadratic-like map $g:U\to V$ with an attracting cycle, the critical point must be in its basin. Otherwise no critical value of any properly restricted iterate lies in a small round trapping disk about a point of the cycle. The iterates of period multiples, restricted to the domains of points remaining in $U$ up to the final application, are proper onto $V$. This follows by successive proper pullback since $U\Subset V$. Each has an inverse branch on the trapping disk fixing the cycle point. If the multiplier is zero there is already a critical point on the cycle. Otherwise the inverse derivatives grow without bound while all inverse images stay in bounded $U$, contradicting Cauchy's estimate. Thus the critical point is retained, which gives connectedness. A hybrid conjugacy is conformal throughout the attracting basin inside the filled set and preserves the attracting multiplier. Persistence of the simple fixed point of the period iterate and of its finite itinerary makes attraction open in each Banach slice, hence in $QG$ by its final topology. This verifies F 5.5 together with the last implication in X2.

Consequently in any family of the small rescaled charts $\Gamma_\omega$ below there are finitely many choices of attracting disks
$$
 \overline D(\alpha_\omega,v_\omega)\subset D(0,1/2)\setminus\{0\}.
$$
Choose one disk near an attracting point, keep it for nearby words by continuity and compactness, then take a finite clopen refinement. This gives uniform positive minima $a=\min|\alpha_\omega|$ and $v=\min v_\omega$ and a finite maximum $A=\max|\alpha_\omega|/v_\omega$. The charts may be fixed first, before this second partition is taken.

## X4. Periodic words give scalar expansion and full inverse domains

I give a direct uniform estimate to avoid the need for continuity of projections along varying Banach spaces or any comparison between a pre-union graph and a larger union of graphs in the argument on F p. 15. This also proves the upper bound asked for on F p. 17.

Let $a_0(\omega)=\log|h'_\omega(0)|$. It is continuous by X2 and Cauchy's formula, and finite by invariance and expansion of the unstable line. On an $m$-periodic word $\eta$, which may have smaller least period, the scalar derivative product over $m$ steps is the eigenvalue $\lambda_\eta$ of $DR^m$ on the unstable line. The initial and final chart, line and norm are identical. Applying the expansion in Theorem 8.4 through $k$ circuits gives $|\lambda_\eta|^k\ge c_0\rho^{km}$ with $\rho>1$. Taking $k$th roots and then the limit gives
$$
 \sum_{i=0}^{m-1}a_0(\sigma^i\eta)\ge m\log\rho .
$$
This argument would also work using the strict lower bound above one for the periodic expansion infimum on the one-dimensional quotient in §8.4, since the quotient and the invariant unstable line have the same periodic eigenvalues.

Fix $0<\epsilon<\log\rho$. Choose $L$ so agreement on the coordinates $[-L,L]$ makes the values of $a_0$ differ by at most $\epsilon$. For an arbitrary word $\omega$, periodically repeat the symbols in positions $0,\ldots,m-1$. At most $2L$ of the $m$ shifts fail this test. Thus
$$
 \sum_{i=0}^{m-1}a_0(\sigma^i\omega)
 \ \ge\ m(\log\rho-\epsilon)-4L\|a_0\|_\infty.
$$
Choose **one** $m$ making this greater than $\log4$. The full shift property is essential in this short argument. It includes the one-symbol case.

Write $S=\sigma^m$ and $H_\omega=h_{\sigma^{m-1}\omega}\circ\cdots\circ h_\omega$. For this fixed finite composition, joint continuity, compactness and $h_\omega(0)=0$ give a common disk about zero where all intermediate maps are defined as in X2. Then
$$
 4<|H'_\omega(0)|\le U
$$
for a finite common $U$. Use Cauchy's formula on an inner circle to choose $r_0>0$ so $|H'_\omega(z)-H'_\omega(0)|<1$ on the closed disk of radius $r_0$ for every $\omega$. Integrating the difference from the constant derivative along a straight segment gives
$$
 |H_\omega(z)-H_\omega(w)|>3|z-w|\qquad(z\ne w).
$$
Thus $H_\omega$ is univalent there, and Rouché on the boundary gives an inverse on $D(0,r_0)$ landing in $D(0,r_0/3)$. In the rescaled charts $\Gamma_\omega(z)=\gamma_\omega(r_0 z)$ denote this inverse by $B_\omega:\mathbb D\to\mathbb D$. It fixes zero and contracts distances by at least a factor of three. Attraction of $\Gamma_{S\omega}(z)$ implies attraction of $\Gamma_\omega(B_\omega z)$ by X2, one step at a time.

Use the attracting disks of X3 for the rescaled charts. Set
$$
 \Phi_n=B_\omega B_{S\omega}\cdots B_{S^{n-1}\omega},
 \qquad t_n=|\Phi'_n(0)|,\qquad y_n=\Phi_n(\alpha_{S^n\omega}).
$$
Products of maps denote composition with the rightmost applied first. These univalent embeddings fixing zero converge uniformly to zero, and
$$
 t_n/U\ \le\ t_{n+1}\ <\ t_n/4,\qquad
 a\,t_n/4\ \le\ |y_n|\ \le\ 2t_n .
$$
For the last two bounds use Koebe quarter on the disk of radius $|\alpha_{S^n\omega}|$ and Koebe growth on the half-disk. In particular $|y_n|\le Q|y_{n+1}|$ for $Q=8U/a$.

### Transfer with the input actually used in F

Theorem 8.8(iv) gives a common upper bound for local straightening dilatation. [Lyubich 1999, §4.10 p. 357](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=39) defines it by an infimum. Increase the bound by one to choose actual extensions with dilatation $\le K_b$. Only one such extension $F_\omega$ is used, at the initial word. Its radius can depend on that word. Its values at the connected points found in X3 agree with their labels. This avoids a demand that extensions of two different foliation boxes agree on disconnected germs.

Write $d_n=|F_\omega(y_n)-c|$. Choose $k$ so the whole image of every $\Phi_n$ for $n\ge k$ is in a concentric half-disk of a round domain of $F_\omega$. By local quasisymmetry $0<d_n\le L_{K_b}(Q)d_{n+1}$, where $L_{K_b}$ is as in B3. Applying F 5.1 to $F_\omega\Phi_n$ on the **unit** disk gives a round disk of radius $d_n/L_{K_b}(A)$ in $D(c,2d_n)$. Every point of the marked terminal disk corresponds to an attracting germ. X2 pulls attraction back to the starting chart. X3 ensures these are connected germs, so straightening agrees on their entire image with $F_\omega$. The connected image lies in a single hyperbolic component.

For $0<r<2d_k$ take the first $n\ge k$ with $2d_n\le r$. Then $n>k$ and $r<2d_{n-1}\le2L_{K_b}(Q)d_n$. This gives the uniform fraction
$$
 \kappa_b=\frac1{2L_{K_b}(Q)L_{K_b}(A)} .
$$
Only $k$ and the starting threshold depend on the chosen itinerary. The sequence $d_n$ can oscillate. The same comparison works with the original graph coordinates in B6–B7. There one obtains $t_n\le U t_{n+1}$ by differentiating a germ identity, which is the only side of that comparison used.

## X5. Independent terminal transfer by a derivative on the connected locus

This variant keeps X1–X4 through the estimates on $t_n,y_n$, dispensing with uniform quasiconformal straightening. It invokes the separate published [Lyubich 1999, Lemma 9.3 pp. 403–404](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=85). Its standing assumptions on p. 401 are those of Lemma 8.1, already checked in X1. The definition on p. 384 is transverse conformality on the connectedness subsets of the two transversals. Take the initial analytic chart and the polynomial transversal of Theorem 4.11 on the stable leaf of $f_\omega$. There exist $\tau\ne0$ and $\alpha>0$ such that
$$
 \chi(\Gamma_\omega(z))=c+\tau z+O_\omega(|z|^{1+\alpha})
$$
for small $z$ on the connected locus. The constant and $|\tau|$ need no uniform bound. The proof of Lemma 9.3 is a sketch referring to the stationary argument. This alternative is separate from the preceding proof using Theorem 8.8(iv). It does not use the later universality assertion for special families.

At the terminal disk center the Koebe derivative estimate gives $|\Phi'_n(\alpha_{S^n\omega})|\ge4t_n/27$. Quarter on its radius-$v_{S^n\omega}$ disk therefore gives a **closed** disk $\overline D(y_n,\eta t_n)$ in the image with $\eta=v/54$. Its points are all attracting and connected in the initial chart, and have modulus at most $(2+\eta)t_n$. Thus the error in the last display is at most $\eta|\tau|t_n/2$ throughout this disk for every sufficiently large $n$. The straightening image contains
$$
 D(c+\tau y_n,\eta|\tau|t_n/2).
$$
Indeed the boundary loops of straightening and the affine map have the same winding number about every point of that open disk by the straight-line homotopy. The winding is one, and continuity on the closed disk forces coverage. The connected straightening image is in a single hyperbolic component. The displayed disk is inside $D(c,3|\tau|t_n)$. Taking the first late $n$ with $3|\tau|t_n\le r$ gives $r<3|\tau|U t_n$ and the fraction $\eta/(6U)$ for every sufficiently small $r$. All dependence of $\tau$ and the error term on the starting word has disappeared from the fraction.

This checks the all-scales assertion of F 5.4 even for a bounded sequence having infinitely many primitive levels. The remaining use for boundary area needs only a sequence of radii. The density and finite-level parts are in [the area note](d-area.md).
