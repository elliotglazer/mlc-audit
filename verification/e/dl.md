# The depth index in the published beau bound

This is an application and objection note for DL-BEAU and DL-MLC. The input is the published Theorems A and B of [Dudko–Lyubich 2026, p. 99](https://pmihes.centre-mersenne.org/item/10.5802/pmihes.2.pdf#page=4), with (2.1), (2.7), §§2.2.3–5 and the precise quantifiers after (2.7). See [B2](bounded.md) for the application to F. The discussion below checks the passage among levels in §§6–7 for the polynomial inputs actually needed. It does not assert a re-proof of the underlying geometric theorems, or extend their hypotheses. The observations are the auditor's own. I found no corresponding author-issued correction in the publication record.

## D1. The indexing question

Theorem 7.1 on pp. 137–138 is stated for powers of one block operator $R^{n\bullet}$. Theorem 7.2 on pp. 138–139 seeks ordinary quadratic-like bounds at all late depths. Its proof looks one step ahead of $G_m=(R^{n\bullet})^mF$ and eventually needs the width of $R^{2\bullet}(G_m)$. These indices are not literal instances of the displayed block sequence. Moreover (3.17) is an inclusion of domains. Arbitrary regroupings of the same number of steps cannot simply be taken equal. In the preceding argument for 7.1, the second alternative of (6.2) at $F_{n-1}$ gives a large width at level $n-1$, while the desired conclusion (I) concerns the beginning of the block. A record argument is compressed there. The following estimates supply a route to both passages.

Use the ordinary polynomial restricted between equipotentials of fixed sufficiently large heights as starting map $F$, with inclusion immersion. Write $V$ for its target and $B_{j,i}$ for the level-$j$ little bushes, with $B_j=B_{j,0}$. We use the disjoint full connected bushes of §§2.3.1 and 3.4.3, the central ones marked at the critical point. By (2.8), each $B_j$ contains the little Julia sets of the *next* level in its own central filled set. Hence $B_{j+k}\subset B_j$ and all the little bushes at relative level $k\ge1$ of the central return are among the level-$(j+k)$ bushes of $F$ in $B_j$. The return time of a point in that central cycle is measured in units of the absolute level-$j$ period. This is exactly the phase indexing in (2.5)–(2.6), with nested central restrictions as in R4. No little Julia sets in a satellite flower are being assumed disjoint.

Denote by $H_j=R^{j\bullet}(F)$ the **direct** pseudo-quadratic-like renormalization, and let $w_j=W^\bullet(H_j)$. Its target minus its marked bush is the cyclic covering annulus of
$$
 V\setminus\bigcup_i B_{j,i}
$$
at $B_j$, by (3.6), (3.15) on pp. 118, 121–122. Its width is the reciprocal of its modulus. The cover is filled in along the marked bush in the target of $H_j$. Proposition 2.7, Remark 2.8 and this description give constants $\Delta>1$, $C_0<\infty$ depending only on the combinatorial bound for the chosen starting family such that
$$
 w_j\le C_0\Delta^j .
 \tag{D1}
$$
Indeed let $X_j\Subset Y_j$ be the restriction in Proposition 2.7. Its little filled set $K_j$ contains $B_j$, and $Y_j$ avoids the other level-$j$ bushes by Remark 2.8. There is no need to assume $Y_j\subset V$. Intersect $Y_j$ with $V$ and retain the component containing $K_j$. Use the minimum construction of D2 below for the condenser with inner set $B_j$ in this component. One function is for $Y_j\setminus\overline X_j$ (one may instead take $Y_j\setminus K_j$ by monotonicity), the other for a fixed equipotential collar in $V$ surrounding $K(F)$. Their extensions both equal one near $B_j$. The annulus thus obtained lifts simply around $B_j$ and its width is at most the sum of the width in Proposition 2.7 and the fixed collar width. This proves the inequality with an enlarged $C_0$. The proof on p. 114 uses compact truncations of the finite maximal alphabet away from deleted roots. One may keep all two-letter subcopies. They are compact, disjoint from the first letter's deleted root by C1, and there are only finitely many. Thus the initial choice can be made uniformly for all polynomial realizations here. Normalize absolute level periods by products of *relative* periods when reading the product notation on p. 114.

## D2. A comparison in the reverse direction

For $a,k\ge1$ we claim
$$
 w_{a+k}\ \le\
 W^\bullet\big(R^{k\bullet}(H_a)\big)
 \ \le\ 2\big(w_a+w_{a+k}\big).
 \tag{D2}
$$
The first inequality is (3.17) and monotonicity for the corresponding marked bush. Here are details of the second, which also avoid identifying different extension domains.

In a finitely connected disk with disjoint nondegenerate full compact holes, the half of the peripheral cyclic covering annulus between its marked end and its hyperbolic core embeds in the original disk with holes. Indeed the peripheral free homotopy class has a simple representative and its geodesic representative is simple. In the universal disk the lifts of a simple representative are disjoint proper lines, each invariant by a conjugate of the primitive peripheral deck transformation. The ends of each line at infinity are its two fixed points, by taking translates of a compact fundamental segment. End pairs cannot interlace, so the corresponding hyperbolic axes do not cross. Coinciding axes project with degree one for a primitive class. The stabilizer of an oriented axis acts discretely by translations and the peripheral loop is primitive, for instance by winding number one. This proves simplicity. The annulus bounded by that geodesic on the side of the marked end lifts one-to-one since its fundamental group is precisely the peripheral subgroup. Its lift occupies the whole marked side of the core, by path lifting up to the projected geodesic. A round annulus has core at the geometric mean radius, hence this side has half the full modulus. These arguments also work with non-locally-connected physical boundaries since the open annular ends and their lifts suffice.

After filling the hole this gives a disk $D_j$ in $V$ bounded by the simple geodesic, containing $B_j$, avoiding the other level-$j$ bushes and with
$$
 \operatorname{mod}(D_j\setminus B_j)=1/(2w_j).
$$
Its lift including $B_j$ is conformal in the target of $H_j$ by the collar used to define the filled cover. Let $E$ be the component of $D_a\cap D_{a+k}$ containing $C=B_{a+k}$. It is a disk by R1 and contains the whole connected set $C$. The lift to the target of $H_a$ avoids the other marked bushes of relative level $k$, by the indexing in D1 and the avoidance property of $D_{a+k}$. Consequently $E\setminus C$ embeds in the corresponding peripheral cyclic cover, because its fundamental group is generated by the marked peripheral class. That cover is the target annulus of $R^{k\bullet}(H_a)$.

It remains to estimate the modulus of $E\setminus C$. For each of the two annuli $D_j\setminus B_j$ take the condenser test function equal to one at the inner end and zero at the outer end, with energy arbitrarily close to $2w_j$. Explicitly in logarithmic round coordinates use a linear function of log radius, first truncating tiny collars to constants to make the extension by constants across both ends immediate. The energy tends to the reciprocal modulus, by conformal invariance and direct integration on the cylinder. Take the **minimum** of the two extended functions, one on a neighborhood of $C$ and zero near the boundary of $E$. Its Dirichlet energy on $E$ is at most the sum, since its gradient is one of the two gradients almost everywhere. The Dirichlet energy of any such test function is at least the reciprocal modulus of $E\setminus C$, by Cauchy–Schwarz on radial lines in round coordinates. Thus
$$
 \frac1{\operatorname{mod}(E\setminus C)}\le2w_a+2w_{a+k}.
$$
The annular embedding gives the second inequality in (D2). This estimate requires no uniform separation of physical boundaries and incurs a fixed linear loss.

## D3. A record argument for direct widths

Fix the combinatorial bound $b$. If desired, use the slightly larger integer $p=b+1$ in DL §§4–6. This makes the strict $10p\,p_1>10p_2$ on p. 135 valid even at a largest allowed relative period. At the original bound the weak inequality would already exceed $6p_2$ in Lemma 2.1.

Use Theorem 4.1 p. 129 and Theorem 6.1 p. 134, specifically (6.2). The $K$ in (6.1)–(6.2) is a lower bound for the width of the almost periodic rectangle. This is how it enters (6.3) on p. 136 and the spiraling estimate on p. 137. One can take the actual rectangle width, or any smaller bound. Denote by $C_\delta$ the amplification there, tending to infinity as $\delta\downarrow0$ for fixed $p$. Choose $\delta$ small enough that $D=C_\delta/40-2>\Delta$. Fix a sufficiently large single $n>1$ for Theorem 4.1 and a threshold $K_0$ large enough for both theorems, allowing the factor $20$ in 4.1. All these choices depend only on the bound.

Take $j>n$ with $w_j>K_0$, and apply Theorem 4.1 to $G=H_{j-n}$ and its direct relative level $n$. This width $K$ is at least $w_j$ by (D2). The recurrence is
$$
 w_{j-n}\ge2w_j
 \quad\text{or}\quad
 w_{j-1}\ge D w_j
 \quad\text{or}\quad
 w_{j+1}\ge D w_j .
 \tag{D3}
$$
Indeed case (P) gives the first option. In case (S) there is a rectangle of width at least $K/20$ at $R^{(n-1)\bullet}(G)$. By (6.2) either this latter map or $R^{(n+1)\bullet}(G)$ has width at least $C_\delta K/20$. Using (D2) at $a=j-n$, $k=n-1$ or $n+1$ respectively, and excluding the first option, gives one of the other two. It is important here to use (6.2) with base $G$, since (6.1) additionally regroups the last two steps.

Follow any available arrow in (D3) while the index exceeds $n$. Width increases by a factor at least $\min(2,D)>1$ at each step. Dividing at index $j$ by $\Delta^j$, the rescaled width increases by a factor at least $\min(2,D/\Delta)>1$. Thus an infinite path contradicts (D1). A finite path ends at an index at most $n$ with width at most $C_0\Delta^n$. Since each downward step has length at most $n$, a path from $j$ has at least $(j-n)/n$ steps. This is impossible for sufficiently large $j$, uniformly in the starting polynomial. We conclude that all late direct $w_j$ are at most $K_0$.

## D4. Converting back to ordinary returns

By (D2), both $W^\bullet(H_j)$ and $W^\bullet(R^{2\bullet}(H_j))$ are bounded for **every** late $j$. Now run the published proof of (7.2) on pp. 138–139 with $H_j$ in place of $G_m$. Its input (7.1) is exactly the first bound. The proof considers level-one components in the dynamical plane of that map. Its final alternative, with Remark 6.3, contradicts one of the two bounds just proved if (7.2) is unbounded. This also explains the opening reference to pseudo bounds on p. 139, which should point to 7.1 in the published numbering, not 7.2 itself. An extra comparison is needed before applying Lemma 3.7. Formula (7.2), with the definition in (3.1), controls curves to other boundaries. The cyclic cover can also see separating returns to the marked boundary. [The collar argument](../final/h.md) uses the whole-bush bound as well as (7.2) to obtain a definite annulus around the first filled set excluding the other first bushes. This gives the required cyclic-cover bound in §3.4.5. Lemma 3.7 and Remark 3.8 now give the ordinary return with definite modulus at absolute depth $j+1$. Every sufficiently late depth occurs. No comparison of arbitrary regroupings by equality was needed.

The result used in F is the published Theorem A. D1–D4 address the level-counting and monotonicity questions at the portion relevant to F's polynomial realizations. They still invoke the substantive statements at the indicated places of that paper. They do not audit every earlier step of its geometry. In particular references in that source's own background to an unpublished book are not independently taken here as theorems. The converse copy application in F, P and audit §15 has the separate argument in C1–C4.
