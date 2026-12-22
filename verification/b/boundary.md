# Global straightening of the closed-strip locus

This is a direct argument for the embedding and inverse-straightening part of Milnor 8.2 needed in [Membership §§2–4](Membership.md), HA-TUNE and MIL-STRIP. It is independent of the assertion of 8.2, the 2004 printing of the fiber paper and the unavailable general proof of tuning. It does not establish the associative law here. One can use this argument in place of the statement of 8.2 for the **individual** images and their inverses. The polynomial-like analytic families below are local, with no tubing required on an entire wake. No global parameter local connectivity, full limb shrinking, density of hyperbolicity or prior existence of any proper little copy is used.

## 1. Inputs and assertion

The texts read for this argument on 22 December 2026 were the following.

* [Milnor 2000, Astérisque 261, pp. 277–333](https://smf.emath.fr/system/files/filepdf/AST_2000__261__277_0.pdf), SHA-256 `d882484eb7cd3b66c59183d3d4085f2c5b410d4e1c4f2696bc2a1fb70b932093`. Use Theorems 1.1–1.2, §§2, 4, 6, Theorem 9.1 and Corollaries 9.2–9.3 on pp. 322–325. The proofs of §9 use orbit continuation, the limb decomposition and the multiplier disks. They do not use the homeomorphism in §8. The printed ranges in 4.7 and §9 include attracting period two and portrait point period one respectively. For the disk charts one may equivalently use [Schleicher 2000, Corollary 5.4, pp. 438–440](https://www.numdam.org/item/AST_2000__261__405_0.pdf#page=35). The enumeration problem in Milnor 5.2 is separately treated in [G2](../g/G2.md).
* [Douady–Hubbard 1985, On the dynamics of polynomial-like mappings](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf), abbreviated DH85, SHA-256 `588fcd2b40dafb4363ef029dfe944ad1956135785c1b5edb3fbd8fdeb3065321`. Use I §1 Proposition 2 and Theorem 1 p. 296, II §§1–2 pp. 304–305 and Proposition 14 pp. 313–314, IV §§1, 3 pp. 321–323 and 326–327. Chapter V's announcement of more general copies is not an input.
* [Hubbard, Local connectivity of Julia sets and bifurcation loci, Theorems I.A–B, p. 470 and §3.6 p. 476](https://pi.math.cornell.edu/~hubbard/Yoccoz.pdf#page=4), SHA-256 `eb28f6376e63683007fee394dee1b4e217d1b8d4fbd43118c2fa7e7f1754bf5d`. The theorem on p. 470 uses external rays and a fixed point of a monic polynomial with connected filled set. The form with the reduced denominator follows also from the displayed inequality in §3.6. Only one cyclic orbit of the rays is needed here. The transitivity wording on p. 470 cannot apply to arbitrary fixed-point stars, since an iterate can fix two different rays. At both applications in §4, however, the nonzero-rotation stars are transitive by Milnor 2.7 for quadratic portraits. For the degree-$D$ application the return is the exact-period return of a quadratic, with the same exterior coordinate.
* For local dynamics use the direct construction of [strip §§2–4](../c/strip.md), read at `5e08017aa3cfe1e12706b191e451b5a42d462837a5f4a146625be1f2d7926fbd`. Take (3) of that note as the **definition** of a subset of parameter space for now. Nothing is inferred yet from its identification with a tuned image. The only other ingredients from these audit notes are the elementary inverse-coordinate argument at the beginning of [Membership §4](Membership.md), read at `512fd98847beed911b15cf727e7e5bca0501ee973cb0404df46ccf962e6a7693`, and the fixed-phase check in [strip §5](../c/strip.md). The elementary part of the angle argument is also detailed in §4 below.

Fix a proper component $H$, center $a$, root $r$, open wake $W$, and characteristic portrait of **ray** period $n>1$. Its orbit period may divide $n$ properly. For $c\in W\cap M$ write $f_c(z)=z^2+c$, $F_c=f_c^n$, $D=2^n$. Let $S_c,S'_c$ be the open characteristic sector and inner strip of the strip note. Write $b_c,b'_c$ for the outer and inner vertices, so $b_c$ repels and is fixed by $F_c$, while $b'_c$ is strictly preperiodic. For fixed $R>0$ set
$$
 A_c=\overline{S_c\cap\{G_c<R\}},\quad
 A'_c=\overline{S'_c\cap\{G_c<R/D\}},\quad
 K_c^*=\{z:F_c^j(z)\in A'_c\ \text{for every }j\ge0\}.
$$
Here $G_c$ is the full polynomial's Green function. The strip argument gives compact Jordan disks $A'_c\subset A_c$, degree two between the interiors, and an arbitrarily close smooth thickening to a quadratic-like map with filled set exactly $K_c^*$. The sets $K_c^*$ are independent of $R$ by escape. The unique critical point of the restriction is sent to $c$, since every solution of $F_c(z)=c$ satisfies $f_c^{n-1}(z)=0$ and consumes at least two sheets.

Define
$$
 X=\{c\in W\cap M:c\in K_c^*\},\quad X^+=X\cup\{r\},\quad M^*=M\setminus\{1/4\}.
$$
The connectedness criterion for the thickening is exactly $c\in X$ by DH85 I Proposition 2. A retained critical value retains its critical preimage in the source, and conversely. On $X$ define $\chi(c)$ to be the normalized straightening parameter, in $M$ by connectedness. The germ near $K_c^*$ is the same for any such thickening and DH85 I Theorem 1 gives uniqueness.

**Claim.** The map $\chi:X\to M^*$ is a homeomorphism extending by $\chi(r)=1/4$ to a homeomorphism $X^+\to M$. Its inverse takes $0$ to $a$, the main cardioid onto $H$, and preserves the attracting multiplier there. Away from the root the inverse is marked at $\beta$ and simple in the sense of P B.1. For the formal zero portrait use the identity.

## 2. Which fixed points survive

First $H\subset X$. For $c\in H$ the immediate component $U_1$ containing $c$ lies inside $S_c$ because it contains the critical value and misses the bounding ray pair. The unique $F_c$-fixed point on its boundary belongs to the orbit of the root portrait by [Milnor Lemma 4.7 pp. 302–303](https://smf.emath.fr/system/files/filepdf/AST_2000__261__277_0.pdf#page=27) and the proof of Lemma 6.3 p. 310. That point is $b_c$ since the closure of $S_c$ contains no other point of the portrait orbit by Theorem 1.1. The closed sector cut off inside $S_c$ by the second pair misses $b_c$. The connected set $U_1$ meets its exterior and misses the second pair, so $U_1\subset S'_c$. The whole return orbit of $c$ remains there because $F_c(U_1)=U_1$.

By [Milnor 9.1–9.3](https://smf.emath.fr/system/files/filepdf/AST_2000__261__277_0.pdf#page=48), the associated orbit $O^*(c)$ is distinct from the portrait orbit and has exact period $n$ throughout $W$. It varies holomorphically. Label a point $z(c)$ in that orbit by $z(a)=a$. This is possible on the simply connected wake. Its return multiplier $\Lambda(c)$ never equals one there, so the local analytic labels give a covering, also directly by distinctness of the $n$ points. The cycle attracts on $H$, is indifferent on $\partial H\setminus\{r\}$, and repels at the remaining parameters in $W\cap M$. At each of these remaining parameters it has the nonzero rotation portrait of a satellite wake at $H$. As $c\to r$ in the wake, $\Lambda(c)\to1$, since the limiting parabolic orbit has ray period $n$ and the multiplier of the $n$-iterate there is one. This covers the drop in exact period at a satellite root.

The two ray pairs and the truncated bounding curves vary continuously on $W\cap M$ by the avoidance and regular landing checks of strip §§2 and 7. More precisely the compact parametrizations of the two sets of rays, including their ends, and of the positive-height equipotential arcs vary continuously. Thus the closed disks vary in Hausdorff distance and their interiors persist locally at interior points. Indeed off a limiting boundary use constancy of winding number. Boundary points are limits of points of the nearby boundaries, and all disks are uniformly bounded locally. This also proves $X$ relatively closed in $W$ by the countably many closed tests. The only point of $M$ on $\partial W$ is $r$, so $X^+$ is compact.

For all $c\in W\cap M$ the fixed point $z(c)$ avoids both strip vertices by distinctness and strict preperiodicity. It cannot lie on any positive-height boundary. Thus membership in $A'_c$ is locally constant for $z(c)$. It holds at $a$ by the preceding basin argument and hence everywhere by connectedness of $W\cap M$ (Milnor 9.3). Consequently $b_c,z(c)\in K_c^*$, since both are fixed under $F_c$. On $X$ they furnish two distinct fixed points of the straightened quadratic $Q_u(w)=w^2+u$, $u=\chi(c)$. In particular $u\ne1/4$. We will check the mark in §4. On $H$, conformality of a hybrid conjugacy on the interior gives
$$
                  \chi(c)=\Lambda(c)/2-\Lambda(c)^2/4.
\tag{1}
$$
Indeed the attracting fixed point of the model is the image of $z(c)$ and has multiplier twice its coordinate. Here $z(c)$ belongs to the interior of $K_c^*$ throughout $H$, as a small disk about this retained attracting fixed point is mapped strictly inside itself in the source. This gives a homeomorphism of $H$ onto the main cardioid by the multiplier chart.

## 3. Local analytic families with the exact parameter test

It is insufficient to know that each strip has some thickening if the nearby connectedness locus of a chosen family could be larger. We check equality locally, including critical orbits hitting the inner or outer vertex.

Fix $c_0\in X$ and abbreviate disks at $c_0$ by $A,A'$. At $c_0$ take the smooth Jordan disks $V'_s\Subset V_s$ from strip §4, with $s$ small, containing $A',A$ respectively in their interiors, with closures converging to $A',A$. The target boundary avoids all critical values. For each fixed $s$ keep $V_s$ constant and continue the source boundary inside $F_c^{-1}(\partial V_s)$ over a small complex parameter disk about $c_0$ contained in $W$. This gives smooth Jordan disks $V'_{s,c}\Subset V_s$. Indeed near the compact regular boundary the inverse sheets are simple. Each point of the source boundary has a unique nearby continuation over the same target point, by the local inverse theorem and compactness. These continuations agree locally on overlap by uniqueness, giving a small smooth perturbation of the embedding. It remains a twofold boundary covering. The argument principle then gives properness of degree two on the bounded source disk. The source disks are trivialized by a collar diffeomorphism extending the small boundary perturbation, for example by cutting off the normal displacement in a fixed tubular coordinate. On compact parameter subdisks the compact containment is uniform. A limit point on the source boundary maps to the target boundary, so the total map $(c,w)\mapsto(c,F_c(w))$ is proper over the target product. This is an analytic family in exactly the sense of [DH85 II §1, p. 304](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf#page=19). Its critical value is $c$ throughout after shrinking, since the target contains $c$ and every inverse of this value consumes at least two sheets.

For $c\in M$ sufficiently close we have $A_c\subset V_s$ and $A'_c\subset V'_{s,c}$. The two sheets of the unthickened disks exhaust the sheets over $\operatorname{int} A_c$. Thus
$$
               F_c^{-1}(A_c)\cap V'_{s,c}=A'_c .
\tag{2}
$$
A preimage of a boundary point in that source is approximated there by preimages of interior points, by openness, so the assertion also holds on the boundary.

For uniform control of small lifts, first fix one auxiliary thickness $s_0$ and its parameter neighborhood. Its continued source contains a fixed neighborhood of $A'$ on shrinking the parameter disk. Write $L=A'\cap\partial A$. The length density $\rho\ge1$ in strip §4 at $c_0$ satisfies
$$
             |F_c'(w)|\,\rho(F_c(w))\ge\lambda\rho(w)
\tag{3}
$$
with $\lambda>1$ on a neighborhood of $L$ for all nearby $c$. Use continuity and decrease the original expansion factor slightly. The points of $L$ are regular. By finitely many inverse charts, for $w$ sufficiently near $L$ and $c$ sufficiently near $c_0$ there is an inverse starting at $w$ on a disk of fixed positive Euclidean radius about $F_c(w)$, whose image stays in the expansion neighborhood and in $V'_{s_0,c}$. The fixed radius follows by shrinking at each center and taking a finite subcover. Use the length distance $d$ of this one density.

Now choose a sufficiently small $s$ and then a sufficiently small parameter disk for that $s$. Every $w\in V'_{s,c}\setminus A_c$ with $c\in M$ lies in the stated neighborhood of $L$ and $d(w,A_c)$ is smaller than half the fixed lift radius. To see the order of choices, at $c_0$ the closures converge to $A'$, and a compact portion of $A'$ away from the chosen neighborhood of $L$ is interior to $A$. The needed containments therefore hold with strict margins by first using a smaller neighborhood and smaller distance threshold, then using interior persistence and Hausdorff continuity for the chosen $s$. On a bounded ball this continuous positive density gives the usual topology and has a finite upper bound.

A point retained by the family and outside $A'_c$ has all subsequent images outside $A_c$ by (2). For two successive such images $w,y=F_c(w)$ lift a near-minimal path from $y$ to $A_c$. Its length controls its Euclidean extent because $\rho\ge1$. The endpoint of the lift is in $A'_c$ by (2) in the **auxiliary** source, whether or not the lift remains in the thinner source. By (3) we obtain
$$
           0<d(w,A_c)\le d(w,A'_c)\le\lambda^{-1}d(y,A_c).
$$
Iteration contradicts boundedness. In the reverse direction any orbit in $A'_c$ stays in the source. This proves exact equality of the family filled set and $K_c^*$ for nearby $c\in M$. For $c\notin M$ a connected family filled set would retain the critical value $c$ under $F_c$ and force a bounded critical orbit under $f_c$. This is impossible. Hence on the whole parameter disk $B$ the family connectedness locus is exactly $B\cap X$.

[DH85 II Proposition 8 and Proposition 14](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf#page=20) give a tubing on this contractible base and a continuous straightening function $\chi_B:B\to\mathbb C$. By the preceding check and [IV p. 321](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf#page=36), $\chi_B^{-1}(M)=B\cap X$ and $\chi_B=\chi$ there. Consequently $\chi$ is continuous on $X$, and (1) holds on $\overline H\setminus\{r\}$ by taking limits. This latter set is contained in $X$ by relative closedness.

No $\chi_B$ is constant. If a constant value $u\in M$ occurs on such a disk, consider all parameters of $W$ with a planar neighborhood contained in $X$ on which $\chi=u$. This nonempty open set is relatively closed in $W$. Any new limit point belongs to $X$ by relative closedness, and its chart would have accumulating preimages of $u$. By [DH85 IV Theorem 4 pp. 326–327](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf#page=41) a nonconstant chart has isolated fibers over $M$, so the new chart too is constant and its entire disk belongs to $X$. This would force $W\subset M$, impossible since the wake is unbounded. Thus each local chart is topologically holomorphic over $M$, meaning that its fibers there are discrete with strictly positive local indices.

## 4. Transfer of a ray cycle and the limit at the root

For $c\in X$ let $\psi$ be a hybrid conjugacy of the chosen return to $Q_u$, $u=\chi(c)$. Consider an ambient ray $r_\theta(s)$ at a retained fixed point $w$, parametrized by full Green height $s>0$, with angular period $q$ under multiplication by $D$. All the $q$ ray tails lie off $K_c^*$ and in the conjugacy domain on shortening. Their images lie off $K(Q_u)$. In the model exterior coordinate write
$$
              \phi_u\psi(r_\theta(s))=\exp\big(h(s)+2\pi i A(s)\big)
$$
with $h>0$ and a real continuous lift $A$. Conjugacy on the tails gives
$$
 h(D^q s)=2^q h(s),\qquad A(D^q s)=2^q A(s)+k
$$
for a constant integer $k$ on a sufficiently short interval. For $a_\theta=-k/(2^q-1)$ we get $h(s)\to0$ and $|A(s)-a_\theta|\le C h(s)$ by scaling from a compact fundamental segment. Thus the limiting angle in turns is $a_\theta\bmod 1$, fixed under $2^q$, and the limiting labels double under passage to the next ray.

For completeness, a nontangential limit at this rational direction is the radial landing. Given $h_j\downarrow0$, the holomorphic functions
$$
 \zeta\ \longmapsto\ \phi_u^{-1}\!\left(\exp(2\pi i a_\theta+h_j\zeta)\right)
 \qquad(\Re\zeta>0)
$$
are locally bounded because the exterior coordinate is normalized at infinity. Every normal-family limit equals the radial landing on the positive real axis by rational landing, hence is constant. Evaluating on the compact segment with real part one and bounded imaginary part proves the claim. In particular the model ray of angle $a_\theta$ lands at $\psi(w)$ without a local connectivity hypothesis. For $w=b_c$ a characteristic ray has $q=1$, so the label is zero modulo one. Hence $\psi(b_c)=\beta_u$ and $\psi(z(c))=\alpha_u$, the other fixed point.

Suppose now that $c\in X\setminus\overline H$. The point $z(c)$ repels, with nonzero reduced rotation $t=p/q$ in the cyclic order of the rays under $F_c$ and $q\ge2$. The model point $\alpha_u$ also repels. Indeed the inverse near $z(c)$ contracts a small closed disk strictly into itself, with iterates converging uniformly to the fixed point. The corresponding local inverse at $\alpha_u$ has iterates converging uniformly on a neighborhood by conjugacy. Its derivative has modulus less than one by differentiation of this locally uniform convergence.

Choose a single $q$-cycle of the ambient rays at $z(c)$. Its transported limiting labels are **distinct**. Here is a check against a possible loss of cyclic order at a nonlocally connected boundary.

1. Each transported tail is a simple arc out of $\alpha_u$, and the finite arcs otherwise miss one another. Start at the common endpoint and stop each at its first meeting with the same sufficiently low positive model equipotential. The stopped arcs (apart from endpoints) lie in the open Jordan disk bounded by the equipotential. Their endpoints occur in the same cyclic order as the original ambient star. Indeed the orientation-preserving conjugacy preserves the local order, and Jordan separation inside the disk transfers it to the boundary. These first hits tend down the tails as height tends to zero, since a compact piece away from the endpoint has strictly positive minimum height. Their angles tend to the labels just computed.
2. Equal labels must therefore occur in cyclically consecutive groups. For multiple different labels take disjoint small angular intervals about them and pass to sufficiently low equipotentials. The first hits carrying each label already lie in its interval. Equality of labels is invariant under the cyclic permutation since labels double and the $q$th iterate of doubling fixes them. That permutation is a rotation through $p$ steps on the chosen $q$ rays and generates all cyclic shifts. Thus any repeated label gives an adjacent repeated pair and then gives equality of every label. In that case the common label is fixed by doubling, hence zero, impossible at $\alpha_u\ne\beta_u$.
3. The resulting $q$ distinct model rays have rotation $t$. Any further model rays at that repelling fixed point are finite in number and cyclically permuted. A rotation by $p'$ places on $q'$ rays restricts to the same reduced fraction $p'/q'$ on each of its orbits. Hence the full rotation is $t$ as well.

We can now prove
$$
         c_j\in X,\quad c_j\to r
              \quad\Longrightarrow\quad \chi(c_j)\to 1/4 .
\tag{4}
$$
For terms in $\overline H$ this follows from (1) and $\Lambda(c_j)\to 1$. Consider the remaining terms. The polynomial $F_{c_j}$ is monic of fixed degree $D$ with the same exterior coordinate and connected filled set as $f_{c_j}$. Its repelling fixed point $z(c_j)$ has a nonzero rotation $t_j=p_j/q_j$ in reduced form. [Hubbard I.B p. 470](https://pi.math.cornell.edu/~hubbard/Yoccoz.pdf#page=4) gives a logarithm $v_j$ of $\Lambda(c_j)$ such that
$$
         |v_j-2\pi i t_j|^2
          \le \frac{2\log D}{q_j}\operatorname{Re}v_j.
$$
We discarded the additional factor counting cycles in the denominator. Since $\Re v_j=\log|\Lambda(c_j)|\to0$ and $\Lambda(c_j)\to1$, it follows that $\exp(2\pi i t_j)\to1$. Nonzero reduced fractions with bounded denominator stay a positive distance from zero modulo one, so $q_j\to\infty$.

Apply the same theorem to the quadratic model at $\alpha_{\chi(c_j)}$ using the rotation transfer above. For some logarithm $v'_j$ of its multiplier $\mu_j$,
$$
       |v'_j-2\pi i t_j|
              \le \frac{2\log 2}{q_j}\longrightarrow0.
$$
This follows from the squared inequality since the real part is at most the absolute difference on the left. Hence $\mu_j\to1$ and $\chi(c_j)=\mu_j/2-\mu_j^2/4\to1/4$. This proves (4) including all possible satellite approaches. There is no need for any uniform choice of hybrid dilatation or of polynomial-like disks near the parabolic parameter.

## 5. Global degree and the use in B.11

Extend $\chi$ to $X^+$ using (4). Its restriction $X\to M^*$ is proper since the extended map is continuous on a compactum and the only preimage of the removed cusp is $r$. The local charts of §3 can have different values outside $X$. The following argument shows that their degrees over $M^*$ nevertheless agree where needed.

By [DH85 IV Proposition 17 and corollary, pp. 322–323](https://pi.math.cornell.edu/~hubbard/PolyLikeMaps.pdf#page=37), near any $x\in X$ the chart restricted to $X$ identifies with the restriction of a branched $d$-fold cover, $d>0$, over a disk about $u=\chi(x)$ intersected with $M$. In particular there is just one point over $u$ in a sufficiently small chosen source neighborhood, exactly $d$ distinct points there over every sufficiently close $u'\in M\setminus\{u\}$, and each of those other points is unramified. Their preimages approach $x$ uniformly as $u'\to u$, by properness of the local model. This count is intrinsic. For two charts use a smaller common source neighborhood and take $u'$ sufficiently close to ensure all the preimages just counted lie in that common neighborhood. The target $M^*$ has no isolated points since $M$ is a nondegenerate continuum. Thus both charts give the same positive integer $d(x)$. In particular a point unramified in one of the charts has intrinsic degree one.

Here is an explicit check of the lifting criterion in DH85 IV Proposition 17(b). It requires no simple connectivity of the smaller source component. Take a coordinate disk about $u$ and a relatively compact disk $B_0$ about $x$ in the chart, with closure mapping into that target coordinate disk and containing no other preimage of $u$. Choose a smaller round disk $U$ centered at $u$ whose closure is inside the target coordinate disk and avoids the image of $\partial B_0$. The component $V$ of the inverse image of $U$ through $x$ is relatively compact in $B_0$ and maps properly to $U$. Any loop in $V\setminus\{x\}$ can be considered in the larger punctured disk $B_0\setminus\{x\}$. Its image has winding about $u$ equal to its source winding about $x$ times the local index $d$, computed in the larger punctured target coordinate disk. This is also its winding in $U\setminus\{u\}$, since the inclusion induces the same winding coordinate. Thus the map on the punctured component lifts to the $d$-fold cover of the punctured target disk. The lift extends at $x$ by the branch point since its modulus in centered coordinates is the $d$th root of the image modulus. It is proper, and its degree is one by multiplicativity of the local indices at the unique point over the branch point. Over the inverse image of $M$ every other local index of the lift is positive by topological holomorphy and the unbranched projection there. Properness and degree one therefore make it a homeomorphism on this closed relative locus, as used above.

Each fiber in $X$ is compact and discrete, hence finite. For $u\in M^*$ let
$$
                    N(u)=\sum_{x\in\chi^{-1}(u)} d(x).
$$
Take disjoint small model neighborhoods around the finitely many points over $u$. Properness excludes any preimage of a sufficiently close parameter outside their union, since otherwise a sequence of such points would have a limit in the missing part of the fiber. The same observation applies to an empty fiber. The local count above shows that $N$ is locally constant, even at a branch value. By Milnor 9.3 for the zero portrait, $M^*$ is connected.

The fiber over $0$ consists of $a$ alone. At a model superattracting fixed point the local degree is two and is preserved by the hybrid conjugacy. Its preimage must therefore be a critical fixed point of $F_c$ in $K_c^*$. It cannot be $b_c$, which repels, and the two fixed points already identified exhaust the model's two fixed points. Thus $\Lambda(c)=0$ on $O^*(c)$, forcing the center of $H$ by Milnor 9.2 and the multiplier chart. Conversely (1) gives $\chi(a)=0$. The local degree is one by (1) on the open set $H$. Hence $N\equiv1$ and $\chi:X\to M^*$ is bijective. Its extension to $X^+$ is a continuous bijection of compact to Hausdorff, proving the claim about the homeomorphism.

Finally the mark and contact assertions for the inverse now use [strip §5](../c/strip.md) with $c\in X$. The fixed-ray argument in §4 identifies $b_c$ with the model $\beta$ without a new parameter assertion. The first $n-1$ factors of the value-phase thickening are conformal, the last factor uses the critical point zero, and the pullback to the central phase carries the same model. The intermediate phases meet only at images of that mark by the angular avoidance in strip §§2, 5. These are exactly the data used to call the inverse simple in P B.1. At $r$ only the parameter value of the extension is prescribed. In particular [Membership §§2–4](Membership.md) may use $X^+$ and this inverse wherever the individual classical embedding or its inverse was cited. The proof above does not invoke the lamination criterion being proved there, and it supplies no separate theorem for a general schema. Composition of the embeddings, symbolic substitution and uniqueness outside the indicated scope are separate questions.
