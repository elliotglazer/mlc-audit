# Finite levels, bounded type and disks at all small radii

This is a check of the assembly in F pp. 2–3 and 7–19 at d09a04a. [Sources and consumers](sources.md) gives versions. [Returns](returns.md) and [Copies](copies.md) fix the conventions. The result below is an application check of the named inputs. See also [the independent reductions X2–X5](../d/cross.md) for scalar graph coordinates, inverse coverage at connected points and the final transfer. The new primitive and satellite theorems enter where indicated and must be supported by their separate proof audits.

## B1. The exhaustive split

A level means a proper classical tuned copy containing $c$. C1 orders these by word prefixes, with absolute periods $p_j$ and $p_0=1$. The ratios $p_j/p_{j-1}$ are the periods of the letters. The last letter detects the status of the copy. In particular, after a last primitive level $C_r$ every later step is a satellite of the preceding main component and its relative period is the reduced angle denominator. Put $r=0$ if there is no primitive level, with $C_0=M$. The four cases in F 2.2 are disjoint even though some of the available input theorems cover more than one of them.

1. With finite levels R6 rules out an infinite tower under Hubbard's more restrictive convention as well as arbitrary unbounded return periods under Shishikura's convention. [Hubbard 1993, Theorem III pp. 469, 497](https://pi.math.cornell.edu/~hubbard/Yoccoz.pdf#page=3) gives a base of closed connected relative neighborhoods. There is no all-repelling hypothesis in this parameter theorem. The extra hypothesis on cycles in Theorem II concerns the dynamical plane. Theorem 14.4 pp. 505–506 sketches the finite renormalization transfer. The quoted conclusion is the printed full theorem, also covering parameters with indifferent cycles. It is unnecessary to treat ordinary tuning as a transfer of local connectivity in ambient $M$.
2. With infinitely many primitive levels use P Corollary 1.2. The diameter estimate applies on a cofinal subsequence. Its proof of **ambient** local connectivity uses P B.15 and B.16, with the fiber contained in every copy.
3. With infinitely many levels, finitely many primitive, and bounded ratios use B2 at $c$ itself. Increase the bound to cover the finite prefix. A pointwise connected-neighborhood result at the straightening alone would not give the required ambient conclusion.
4. With infinitely many levels, finitely many primitive, and unbounded ratios apply T Theorem 1.1 at the nest starting from $C_r$, since the tail denominators are unbounded. The theorem permits this fixed starting copy. The shrinking conclusion follows from the estimates at records starting from $M$ by uniform continuity of the one fixed tuning. Ambient local connectivity is the additional fiber implication, as in case 2.

For every point of the intersection of an infinite nest, root exclusion holds **before** uniqueness by R6. R4 applied to a level of period greater than any given finite cycle length forces repulsion. This verifies F 4.1. Given connected neighborhoods of arbitrarily small diameter at every point of $M$, every component of any relatively open subset is relatively open. Indeed at each point take such a neighborhood contained in the subset. Thus the assembled pointwise assertions give local connectivity in the usual global sense.

For arbitrary nests, the proof of F 4.3 after that conclusion uses periodic separations and singleton fibers. The intersection is connected by nested compactness, misses the interiors of hyperbolic components and the landing points of all periodic angles by F 4.1, and hence misses every such separation line. A connected set disjoint from a line lies in one component of its complement. The periodic version of the fiber theorem then puts the entire intersection in a singleton. This uses the fiber results audited separately. The book in preparation cited on F p. 11 is background here. The bounded nest conclusion used below also has a route independent of global local connectivity.

## B2. Which theorem on bounded type applies

Read [Dudko–Lyubich, published version, pp. 99–100 and §§2.2.3–2.2.5 pp. 106–107](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.2.pdf#page=4). A DH return here has connected little filled set, central phase containing the critical point, and disjoint phases or allowed $\beta$ contacts. Renormalization is up to linear change. Uniqueness refers to a **fixed** period, as justified in R4. The increasing sequence of absolute periods uses the least next period, and the type bound concerns consecutive ratios. The indexing in (2.4) uses $i$, despite a stray $k$ in the range. The optional adjectives primitive and satellite for a whole infinite type require purity. Theorems A and B have no such requirement.

Let $u_0=1<u_1<\cdots$ enumerate the simple periods, including any conceivable intermediate ones. Since every $p_j$ occurs by C1, if $j$ is least with $p_j>u_{n-1}$ then $p_{j-1}\le u_{n-1}<u_n\le p_j$. Thus
$$
 u_n/u_{n-1}\le p_j/p_{j-1}\le b .
$$
Moreover $p_j=u_{n(j)}$ implies $n(j)\ge j$. This is the right direction for transferring a late cutoff. It requires no converse classification of simple returns.

Theorem A and the quantifiers after (2.7) say there is a $\mu(b)>0$ such that for every initial lower modulus $\nu>0$ one cutoff $n_0(b,\nu)$ works for all maps of that bound and for all later renormalizations. The modulus in (2.1) is the supremum over representatives. For actual annuli choose $\mu_b=\mu(b)/2$ to avoid an attainment assumption. Initial quadratic polynomials with $c\in M$ admit modulus at least $1$ by cutting off between Green heights $h$ and $2h$, with modulus $h/(2\pi)$, for sufficiently large $h$. These restrictions retain the marked set. For fixed $b$ write $n_b=n_0(b,1)$, enlarged to at least one. F 3.5 and 4.2 follow. [A supplemental check of the level indices](dl.md) records the compressed last step of the published argument and a way of controlling it for the polynomial consumers.

Theorem B is pointwise local connectivity **in $M$** at every Feigenbaum parameter. It furnishes case 3. Although the discussion on p. 100 states singleton intersections as a consequence, we can also check the implication directly. Every point of the bounded nest has that same maximal-letter string and all genuine returns. Every one has a priori bounds by Theorem A, taking a minimum with its finitely many early moduli. Bounded strings satisfy the secondary limbs condition by [Lyubich 1997, pp. 198–199](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6546-11511_2006_Article_BF02392694.pdf#page=14). The Rigidity Theorem p. 187 gives at most one quadratic polynomial in that combinatorial class satisfying those two hypotheses. Thus the nested compact copies have singleton intersection. Their diameters tend to zero, since otherwise two subsequences of points separated by a common positive distance would have distinct limits in the intersection. The same argument works for **every** one-sided itinerary on the finite alphabet in B4.

Theorems C and D on p. 100 concern the hyperbolic horseshoe and self-similarity. Lyubich 1999 Theorem 7.1 gives stationary hairiness, and §9.2 pp. 402–403 gives the bounded-type extension under the hypotheses checked below. Its quantity (9.2) is the largest relative size of disks in the *exterior*. None of these statements alone provides an interior hyperbolic component disk at every radius. The Julia-set consequence in the DL abstract p. 97 is separate from parameter Theorem B, and F p. 22 mentions it only as background.

## B3. Geometric transfer and the subsequence assertions

For hyperbolic components $H$ put $s_H=\operatorname{rad}(H,c_H)$, defined as the modulus of the derivative at zero of a conformal map of the unit disk onto $H$ sending $0$ to its center. The multiplier coordinate gives such a map by Milnor 6.5. Koebe gives $D(c_H,s_H/4)\subset H$. The open disks are pairwise disjoint and lie in $D(0,2)$, so $\sum_H s_H^2\le64$. More precisely $M\subset\overline D(0,2)$ by escape, and each open $H$ is contained in the open disk. If $D(0,2)$ on F p. 11 denotes an open disk, the assertion that it contains all of $M$ misses $-2$. Only the open components are needed. Countability follows by taking a different rational point in each. The conformal radii tend to zero along any sequence of distinct components.

The local distortion statement used twice is [Väisälä 1990, §5.6 p. 370](https://www.acadsci.fi/mathematica/Vol15/vol15pp355-379.pdf#page=16) in dimension two with relative radius $1/2$. For a $K$-quasiconformal embedding $F$ of a round disk $V$, let $\eta_K$ be the resulting control function on its concentric half. Put $L_K(A)=\max(1,\eta_K(A))$. If $x$ and $D(a,t)$ are in that half and $0<|x-a|\le At$, then for $d=|F(a)-F(x)|$ each point of $F(\partial D(a,t))$ is at distance at least $d/L_K(A)$ from $F(a)$ by the three-point inequality. Boundary contact with the half-disk can be handled by continuity from within it. The full closed disk is compactly inside $V$. The Jordan image therefore contains $D(F(a),d/L_K(A))$, and the latter lies in $D(F(x),2d)$ by the triangle inequality. These are the precise hypotheses of F 5.1.

For every primitive level $N$ with component $H$, P 1.1 gives $|c-c_H|\le C_{\rm pr}s_H$, hence at $R=(C_{\rm pr}+1)s_H$ the Koebe disk works with $\kappa=1/[4(C_{\rm pr}+1)]$. Distinct levels have distinct components by period. This proves F 5.2 without a bound on the gaps between the periods.

For a purely satellite nest from $M$ with unbounded denominators there are infinitely many strict records $p=q_j$ with $j\ge2$. At such a record the preceding main component $H$ is satellite. Use T 1.2 and 1.3 with the common thresholds, also requiring $\lfloor p^{\theta/2}\rfloor\ge C$. In case (a) the root-centered bound has radius at most $s_H$. In case (b) the diameter is at most $s_H$ and the root belongs to the copy. In either case $|c-z|\le s_H$ at the root $z$. T 2.2(a) extends to the boundary by closure and gives $|z-c_H|\le C_{\rm sat}s_H$. Thus $R=(C_{\rm sat}+2)s_H$ and $\kappa=1/[4(C_{\rm sat}+2)]$ suffice. Again the components are distinct.

For a last primitive prefix $N$ untune $c$ to $x=\tau_N^{-1}c$, losing exactly that prefix by C1. Apply the preceding result at $x$. [Lyubich 1999 Theorem 5.5 and proof p. 366](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=48) concerns the canonical homeomorphism of a primitive copy, with a quasiconformal extension to a neighborhood. In fact the local result in Lemma 5.4 suffices. At each point one can invert a local extension agreeing with $\sigma_N$ and then shrink so every nearby $x'\in M$ has $\tau_N(x')$ in its domain by continuity. Compactness of $N$ gives finitely many charts and a common bound $K(N)$ on dilatation. Thus this application is independent of the global gluing in the proof of 5.5. Choose a disk about $x$ in the inverse chart. Eventually $x$ and $D(c_H,s_H/4)$ lie in its half-disk. They have $0<|x-c_H|\le(C_{\rm sat}+1)s_H$, since $x$ has no attracting cycle. With $A=4(C_{\rm sat}+1)$ and $d=|\tau_N(c_H)-c|$, F 5.1 gives $\kappa=1/(2L_{K(N)}(A))$ at $R=2d\to0$. A hybrid conjugacy is conformal inside the filled set, where the attracting cycle lies. The multiplier of a return is a positive integral power of the original multiplier. Hence $\tau_N(H)$ is connected and hyperbolic, so is in one component. This proves F 5.3(b), with dependence only on $N$.

The exclusion of the satellite cusp from such an extension is genuine. The model cardioid is parametrized by $e^{it}/2-e^{2it}/4$ at the cusp. The endpoints for $\pm t$ are at distance $O(t^3)$ and the intervening small arc has diameter comparable to $t^2$. It violates the local bounded-turning estimate satisfied by a quasiconformal image of a regular analytic arc, obtained by applying local quasisymmetry to each endpoint and intervening point. A satellite boundary is regular at its root by [Milnor Lemma 6.1 pp. 308–309](https://smf.emath.fr/system/files/filepdf/AST_2000__261__277_0.pdf#page=33). Taking the extension in the direction from satellite root to cusp rules it out. No such extension is used in the preceding proof.

## B4. The uniform hypothesis and the graph domains

Let $\mathcal A$ be the alphabet of all maximal proper copies with period at most $b$. It is finite and disjoint by C1, and nonempty for $b\ge2$ because it contains the period-two copy. This is the finite family $\mathcal L$ in [Lyubich 1999, §8.1 and Lemma 8.1 pp. 389–391](https://ftp.gwdg.de/pub/EMIS/journals/Annals/149_2/lyubich.pdf#page=71). Its hypothesis (8.1) has the order
$$
 \exists\,\nu>0\quad\forall\,\text{one-sided words }\tau
 \quad\exists\,g_\tau\quad\forall\,j\ge0,\qquad
 \operatorname{mod}(R^j g_\tau)\ge\nu .
$$
The germ $g_\tau$ must realize the prescribed itinerary. The qualification for real families later in the lemma gives extra conclusions. The stated general hypothesis permits complex words and mixed letters.

Prepend $n_b$ arbitrary letters of this alphabet to $\tau$. Compact nesting realizes this longer word at a quadratic parameter $c'$. The proper next letter excludes every deletion at a root. By C1, $R^mP_{c'}$ straightens to the parameter of the suffix after $m$ letters, and is the same normalized germ as the direct period-$p_m$ return. This last statement uses the common central set, shrinking, and linear normalization. Take $g_\tau=R^{n_b}P_{c'}$. B2 provides the bound $\nu=\mu_b$ for every subsequent iterate **including $j=0$**, independent of $\tau$. A parameter-by-parameter minimum of early moduli would not prove (8.1).

Use the natural extension in Lemma 8.1. For each two-sided word $\omega$ we get a germ $f_\omega$ continuously, with $Rf_\omega=f_{\sigma\omega}$ for left shift $\sigma$, and with modulus at least $\mu_b$. The proof takes limits of shifted realizations with the same bound. On p. 391 the type condition written $\chi(f_i)=M_i$ is membership in $M_i$, as defined in §5.5. Every fixed future prefix persists under straightening by closedness and continuity, and the next prefix excludes a deleted root. B2 identifies $\chi(f_\omega)$ with the unique parameter of that future. We keep the **past** when selecting an unstable line. No injectivity of the map from two-sided sequences to the projected germs is needed.

Theorem 8.4 pp. 394–398 gives, on this natural extension, a splitting into the contracting tangent of the hybrid class and a continuous expanding complex line $E_\omega$. Theorem 8.8 pp. 398–399 gives local unstable manifolds and uniform straightening dilatation. The disk version in F uses the construction for the fixed iterate $L=R^\ell$ on p. 399, **before** forming the finite union of forward images for the one-step map. Write $S=\sigma^\ell$. These $W_\omega$ are analytic graphs over the entire ball of fixed radius $\delta$ in the unstable line. Projection along the stable subspace followed by division by a vector of norm $\delta$ gives the conformal coordinate $\pi_\omega:W_\omega\to\mathbb D$ of F, sending the base to zero. Compare (9.1) p. 401. No assertion about the projection of a union of graphs is required.

For precision, the truncated graph transform restricts the image to the next product of disks. The expanding projection on each graph is univalent over the target disk, with inverse through the base. In adapted coordinates one can see the assertion directly. Choose the fixed iterate large so the unstable linear factor has modulus greater than $4$. On a small product ball the differential of the nonlinear remainder in the unstable projection has norm less than $1$ in the maximum norm, by the uniform analytic estimates in the construction. Slopes are at most one. Differences on the graph then expand by a factor greater than $3$ in the unstable projection, and Rouché on a circle of radius between $\delta/2$ and $\delta$ gives coverage of the radius-$\delta$ target. The horizontal contraction keeps the covered part in the target product. Thus the inverse branches
$$
 B_\omega:W_{S\omega}\longrightarrow W_\omega
$$
are holomorphic and univalent on the whole indicated disks. Equivalently these are properties (i)–(iii) of 8.8 for $L$ as stated in the construction. The backward norm bound $C\rho^n$ is taken in the Banach fiber at the **backward** base. Fixing $\omega$, a composition from $S^n\omega$ back to $\omega$ therefore tends uniformly to $f_\omega$ over its whole terminal disk, also after the one fixed initial projection. The one-step extensions $R^j$ for $0\le j\le\ell$ are taken on these small graphs as specified on p. 399. All intermediate trajectories defining the restricted maps lie in their domains. No expression is evaluated on a larger unstable manifold by continuation along a long orbit.

Continuity of the graph family, using a local choice of vector in $E_\omega$ and shrinking the parameter disk, gives local injective analytic charts $\gamma_\omega:\mathbb D\to W_\omega$ through the base varying continuously with $(\omega,z)$. One can work in a common nearby Banach fiber after restriction by properties W1–W3, p. 395, and the continuous graph construction. It is enough that these charts cover a neighborhood of zero in the graph and have the stated continuity in germs. We do not assume the $\pi_\omega$ vary continuously.

## B5. Holonomy in both directions and the attracting disks

Write $\mathcal C$ for the connectedness locus of quadratic-like germs. By Lyubich 1999 Theorem 4.11 p. 350, a hybrid leaf is a connected complex analytic hypersurface transverse to the quadratic family. The Beltrami path there can be taken along a hybrid conjugacy near the compact set, integrating the invariant coefficient multiplied by $t\in[0,1]$ after extension to the plane. See [Charts](charts.md) for the complex coefficient and normalization. In the deep slices of Lemma 4.17 and Theorem 4.18 pp. 354–357 the extension of the foliation has $\mathcal C$ saturated by plaques. Along this path the local holonomies between transversals can be composed, shrinking domains at finitely many overlaps as in the proof of Theorem 4.19. At an overlap the connected correspondence is unchanged by taking a common deep restriction. The genuine plaque correspondence at either end sends connected points to connected points **in both directions**. On those points it is exactly straightening by the choice of terminal polynomial transversal.

There are two separate extension facts.

* For every fixed initial word, sufficiently close parameters $u\in M$ arise from points of $W_\omega\cap\mathcal C$ close to $f_\omega$. This is the inverse implication just discussed. A completely local verification follows below.
* By §4.10 p. 357 the dilatation at a point of a transversal means the **infimum** over local extensions. By Theorem 8.8(iv) there is a common upper bound for the unstable family. Increase it by one, calling the result $K_b$. In the conformal coordinate $\pi_\omega$ choose one $K_b$-quasiconformal embedding $F_\omega$ on a neighborhood of zero with $F_\omega(0)=\chi(f_\omega)$ and agreeing there on connected germs with $\chi\circ\pi_\omega^{-1}$. Restriction to the pre-union graph preserves the bound. The domain radius may depend on $\omega$. This particular extension need not be the holonomy chosen in the first step. It has the same values at the connected points found by that step.

Here is the local verification, also avoiding a need to identify extended foliations off $\mathcal C$ in different slices. Given $u_i\in M$ tending to $c=\chi(f_\omega)$, take the germs with that label and the external coordinate fixed at that of $f_\omega$ in the product of Theorem 4.13 p. 351. They converge to $f_\omega$. By Lemma 11.6 pp. 416–417 pass to a subsequence converging in one slice and then restrict to a common deep slice with the local chart of $W_\omega$ where Lemma 4.17 applies. The local plaques through these points are graphs over a common horizontal ball with bounded slope. Their graphs tend to the base plaque along the compact horizontal projection of a small closed chart disk by continuity in the foliation box. For a coordinate splitting $(h,v)$ with one-dimensional vertical coordinate, write $v=\psi_i(h)$ for these graphs. Along $\gamma_\omega$ the limiting difference $v-\psi_0(h)$ has a simple zero at zero by transversality. Rouché gives nearby zeros tending to zero for the approaching plaques. Their labels are $u_i$ and all are connected. This proves the needed neighborhood coverage by contradiction, since one could otherwise choose a sequence missing any fixed small chart neighborhood. It also proves directly the existence of a sequence of attracting points in the chart from a sequence of centers. Agreement with $F_\omega$ on connected germs suffices.

Attraction is open within each slice. Choose small mutually compatible disks along the finite cycle in the interior of the domain. The fixed-iterate equation has a simple zero, which persists by Rouché, and the derivative varies by Cauchy. The immediate basin contains a critical point by DH85 I Proposition 1. Hence the quadratic-like germ is connected, and straightening preserves attraction in both directions by conformality in the basin. For the restricted iterate in an analytic continuation of $R$, the full intermediate itinerary lies in the preceding source. If a cycle is attracting for that return it is attracting for the preceding map, since the return multiplier is a positive integral power of the ordinary multiplier even if the period drops. This proves the three claims in F 5.5, and their repeated use in (5.3).

Each base label is the limit of distinct component centers of its levels by B2, and no center is the base by R4. The preceding inverse implication gives attracting points arbitrarily near zero in the chart $\gamma_\omega$. Choose a closed disk $\overline D(\alpha,\varrho)$ of such points in the half-disk avoiding zero. Continuity of the charts and openness of attraction give the same disk after shrinking the neighborhood of the word, by compactness of the closed disk. Choose a finite cover by clopen cylinders contained in these neighborhoods, then subtract earlier cylinders from each. The remaining pieces are clopen and disjoint. Keep their chosen charts and disks. We obtain joint continuity and the two finite bounds
$$
 m=\min_\omega|\alpha_\omega|>0,\qquad
 A=\max_\omega|\alpha_\omega|/\varrho_\omega<\infty .
$$
The choices were made once on this alphabet, hence depend only on $b$.

## B6. Uniform upper bound on one forward derivative

The inverse through the base gives the conformal germ
$$
 h_\omega=\gamma_{S\omega}^{-1} L\gamma_\omega,\qquad
 B_\omega\gamma_{S\omega}h_\omega=\gamma_\omega .
$$
We need $|h'_\omega(0)|\le U(b)$, without assuming a common disk on which the inverses of the smaller $\gamma_{S\omega}$ are defined. The point in F p. 17 about a nonzero derivative uses the fact that the injection maps to a smooth **one-dimensional graph**. Composing with its conformal projection is an injective scalar function, hence immersive. An injection into the ambient Banach space alone would not imply this.

Fix $\omega_0$. A nonzero tangent at a connected germ cannot vanish in all Taylor coefficients at zero, by analytic continuation on a connected neighborhood of its filled set. If $P_j$ denotes the coefficient of degree $j$, choose $j$ with $(P_j\gamma_{S\omega_0})'(0)\ne0$. Continuity and Cauchy's formula on a fixed small parameter circle give a positive local lower bound for the denominator in
$$
 h_\omega'(0)=
 \frac{(P_j L\gamma_\omega)'(0)}{(P_j\gamma_{S\omega})'(0)} .
$$

In a cylinder fix the first $\ell$ letters and let $p$ be their period product. For $g=\gamma_\omega(z)$ the return is represented near zero by
$$
 Lg(w)=\lambda g^p(w/\lambda),\qquad
 \lambda=P_2(g^p),\qquad P_j(Lg)=\lambda^{1-j}P_j(g^p).
$$
Critical point zero fixes the translation. The successive linear conjugacies multiply, and the degree-two coefficient must be one. At the base $P_2(f_{\omega_0}^p)\ne0$ because the central return has local degree two. For clarity about uniformity, if the numerator functions were unbounded on every product neighborhood of $(\omega_0,0)$, take $\omega_i\to\omega_0$, $z_i\to0$ with values tending to infinity in modulus. Then $g_i=\gamma_{\omega_i}(z_i)\to f_{\omega_0}$. Lemma 11.6 supplies finitely many slices with the corresponding convergence in norm. Pass to one subsequence and fix the limiting representative $f$. Its critical orbit is in the compact filled set. Choose small disks along the first $p$ points from the last backwards, each closure inside the domain and each image compactly in the next disk. The same inclusions hold eventually. Then $g_i^p\to f^p$ uniformly on a closed disk about zero, and Cauchy gives convergence of all coefficients there, including the nonzero limiting normalization. This contradicts the supposed divergence. The formula only concerns a fixed finite orbit segment in a common representative, so no compactness of a family of arbitrary long compositional domains has been assumed.

Cauchy in the parameter now bounds the numerator derivative locally. Divide by the positive local denominator bound, take a finite cover of the compact two-sided shift, and increase the result to at least one. This gives the required $U$. A uniform lower bound for $h'_\omega(0)$ is unnecessary.

## B7. Consecutive scales and the first crossing

Fix an arbitrary past for the future of $c$. Take $F=F_\omega$ just at this starting word. In the whole-graph coordinates let $G_{\omega,n}$ be the composed inverse branches from $S^n\omega$ to $\omega$. Set
$$
 \Phi_n=G_{\omega,n}\pi_{S^n\omega}\gamma_{S^n\omega},\qquad
 y_n=\Phi_n(\alpha_{S^n\omega}).
$$
These are univalent unit-disk embeddings fixing zero, tending uniformly to zero. Near zero $\Phi_{n+1}h_{S^n\omega}=\Phi_n$. Hence $|\Phi'_n(0)|\le U|\Phi'_{n+1}(0)|$. Koebe's quarter theorem on the disk of radius $|\alpha_{S^n\omega}|$, and growth on the half-disk, give
$$
 \tfrac m4|\Phi'_n(0)|\le |y_n|\le 2|\Phi'_n(0)|,\qquad
 0<|y_n|\le Q|y_{n+1}|,\quad Q=8U/m .
$$
Choose a round neighborhood $V$ of zero in the domain of $F$. Fix $k=k(\omega)$ so all $\Phi_n(\mathbb D)$ for $n\ge k$ are in the half-disk of $V$. The numbers $d_n=|F(y_n)-c|$ are positive and tend to zero. Quasisymmetry on that half-disk gives $d_n\le L_{K_b}(Q)d_{n+1}$, including equal points by $L\ge1$. Alternatively apply F 5.1 to the disk of radius $|y_{n+1}|$ at zero and use injectivity to exclude the image of its boundary point.

Apply B3 separately to $F\Phi_n$ on $\mathbb D$, with the attracting disk of $S^n\omega$, marked point zero and ratio $A$. The image contains
$$
 D\big(F(y_n),d_n/L_{K_b}(A)\big)\ \subset\ D(c,2d_n).
$$
On that input disk the terminal germs attract. By the backward implication of B5 the initial ones attract, are connected, and have labels given by the chosen $F$. Consequently the whole connected disk image lies in a single hyperbolic component.

For $0<r<2d_k$ choose the least $n\ge k$ such that $2d_n\le r$, possible by convergence. Then $n>k$ and
$$
 2d_n\le r<2d_{n-1}\le2L_{K_b}(Q)d_n .
$$
The desired subdisk of $D(c,r)$ has relative radius at least
$$
 \kappa_b=\big(2 L_{K_b}(Q)L_{K_b}(A)\big)^{-1}.
$$
The constant involves only the alphabet and fixed choices made on its compact shift. The threshold depends on the initial word, which can depend on $c$. This first-crossing argument allows oscillation of the scales. It covers bounded strings with infinitely many primitive levels too, as required by F Theorem 1.2, whose last clause is stronger than case 3 alone.

Finally each infinite case gives disks avoiding the boundary with relative area at least $\kappa(c)^2$ at a null sequence of scales. Thus no such parameter can be a density point of $\partial M$. This is enough for the density argument independently of measurability of the infinite subset, by applying the density theorem to the closed boundary. The separate finite-level area input and its proof are outside this note.
