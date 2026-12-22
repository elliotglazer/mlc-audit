# Uniform return collars give the postcritical conclusion directly

**J1.** Applies to P, pp. 5–6 and 29–31, in particular P057, P155–157 and P161–162. This is a new argument for MC-UNBR, MC-POST and the use of MC-TIME. It uses the separated domains in P 1.3, not an a priori bound for an arbitrary quadratic-like representative. It makes no assertion for a purely satellite tail.

## A collar estimate

Let $D$ be a bounded topological disk, let $A\Subset D$ be a nondegenerate full continuum, and suppose the modulus of $D\setminus A$ is at least $m>0$ in the convention $\operatorname{mod}\{r<|z|<1\}=\log(1/r)/(2\pi)$. Then
$$
 \operatorname{dist}(A,\partial D)\ \ge\ b(m)\operatorname{diam} A,
 \qquad b(m)=\tfrac12\exp(-2\pi/m).
$$
Indeed choose $a\in A$ realizing the distance $d$ and put $L=\operatorname{diam} A$. When $d<L/2$, each circle centered at $a$ of radius $d<t<L/2$ meets $A$ by connectedness. It meets the complement of $D$ because that complement is connected on the sphere and includes infinity. There is an arc joining the two plates with open part in the ring. For any admissible metric for joining the plates, extended by zero elsewhere, Cauchy–Schwarz on the circle gives squared-metric integral at least $1/(2\pi t)$. The area infimum is the reciprocal of the ring modulus, hence $\log(L/(2d))/(2\pi)\le 1/m$. The other case is automatic. The reciprocal convention follows by applying the logarithm on a round ring and the extremal length of a rectangle. No regularity of either plate is used.

## Where all the collars come from

Fix one quadratic $f(z)=z^2+c$ in infinitely many primitive levels, with periods increasing to infinity. Write $p$ for such a period, $F=f^p:U'\to U$ for the separated return of P 1.3, $K_0=K(F)$, $K_i=f^iK_0$ for $0<i<p$, and $T_p=\bigcup_{i=0}^{p-1}K_i$. Here and below $K_i$ refers to one period at a time. The sets are disjoint, contain the corresponding phases of the orbit of $0$, and $F(K_0)=K_0$. Indeed $0$ is the only critical point in the degree-two proper return and its orbit stays inside. In this setting $K_0$ is full, connected and nondegenerate, by quadratic-like straightening (DH85, Theorem 1). The disks may be taken bounded, as in P 5.3.

No $f^j(0)$ with $0<j<p$ is in $U$. The closure of the positive critical orbit in $U$ consists precisely of the closure of the positive multiples of $p$ on this orbit. This is because $K_i$ is compact and disjoint from $U$ for $i\ne0$. In particular the unbranched condition concerns *which postcritical points enter the target*. The central return still branches at zero.

Put $D_0=U'$. Since $F^{-1}(K_0)\cap U'=K_0$ and the critical value lies in $K_0$, the covering
$$
 U'\setminus K_0\longrightarrow U\setminus K_0
$$
has degree two. Its source has modulus half the target modulus, by lifting to strips. The target modulus is at least $\mu$, since $U\setminus\overline{U'}$ is an essential subring of modulus at least $\mu$. For $i>0$ the finite critical values of $f^{p-i}$ belong to $\{f^j(0):1\le j\le p-i\}$ and miss $U$. The component $D_i$ of the preimage of $U$ containing $K_i$ therefore maps conformally onto $U$. It takes $K_i$ onto $K_0$ and cannot meet another phase because any other phase maps to a noncentral one. This proves fullness for these images as well. We have proved uniformly
$$
 D_i\cap T_p=K_i,\qquad
 \operatorname{mod}(D_i\setminus K_i)\ge\mu/2 .
$$
The claim is about the collars separately. Simultaneous disjointness of all the disks is unnecessary.

## Shrinkage without a rate on the periods

There is a point of the global Julia set $J$ in each $K_i$. For the central phase, a boundary point of $K_0$ cannot be in the Fatou set. Otherwise equicontinuity of all $F^j$ at that point and $K_0\Subset U'$ put a whole disk of orbits in $U'$, contradicting the boundary property. Forward invariance of $J$ gives the other phases.

If central diameters stay above some $\epsilon>0$ along a subsequence, the collar estimate gives disks of radius $b(\mu/2)\epsilon$ in $U'$ centered on $J$. Pass to convergent centers and a fixed smaller disk about their limit $z\in J$. On this disk the maps $f^p$ omit $f(0),f^2(0),\infty$ once $p>2$, since they map into $U$. These values are distinct. Equality of the finite ones would make the critical orbit eventually fixed, impossible with unbounded disjoint phase cycles. Montel gives a spherically convergent subsequence on the disk. Its limit is infinity on the open portion outside the global filled set, hence everywhere. This contradicts boundedness at $z$. In particular $K_0$ shrinks to $0$.

If some other phase diameters stay above $\epsilon$, repeat this argument on $D_i$ for $f^{p-i}$ when the exponents tend to infinity. Otherwise take a subsequence with $p-i=k$ fixed. Any Hausdorff subsequential limit of the $K_i$ is connected, has diameter at least $\epsilon$, and lies in the finite set $f^{-k}(0)$ by central shrinkage. This too is impossible. Thus
$$
 \max_{0\le i<p}\operatorname{diam}K_i\ \longrightarrow 0.
$$
Here compactness of the hyperspace of nonempty compact subsets of the fixed filled set follows by successively taking finite nets of mesh tending to zero and a diagonal subsequence. A disconnected limit would split all sufficiently close connected approximants between disjoint neighborhoods.

## Identifying the set, the dynamics and its area

Write $Q=\overline{\{f^j(0):j\ge1\}}$. We have $Q\subset T_p$ at every selected period. Every phase contains a positive iterate (use $j=p$ at phase zero). The diameter estimate gives $\bigcap_p T_p=Q$, and in particular $0\in Q$. This argument works before using nesting. To identify the group, use just the divisibility of level periods from the ordering of the tuning word (LY-WORD, MC-ORDER). On $Q$ membership in a phase gives a continuous residue coordinate. Its compatibility with every lower selected period follows first on the positive orbit and then by continuity. These coordinates separate points by shrinkage. Their image is compact and contains the dense set of positive integer residues in the inverse limit, since a finite prescription is realized modulo the largest prescribed period. They conjugate $f$ to addition by one. Including the omitted levels gives the same limit by cofinality. Independent larger coordinates determine each missing residue by reduction. The inverse limit is compact, totally disconnected and has no isolated point since every finite compatible prescription has distinct extensions to a higher period. It has no periodic point under addition by one.

Finally let $x\in Q$ and choose its phase $K_i$ at each selected period. Put $L=\operatorname{diam}K_i$ and $b=b(\mu/2)$. If $y$ maximizes real part on $K_i$, the disk of center $y+bL/2$ and radius $bL/4$ lies in $D_i$, misses $K_i$ and hence misses $Q$. It lies in $D(x,2L)$. The missing area fraction is at least $(b/8)^2$ along radii tending to zero, uniformly in the phase. Lebesgue density proves that $Q$ is null. This gives all of P 1.6, including the choice of initial point, and also (5.2).

## The first landing argument

For primitive periods $a\mid b$ in the chosen cofinal system, use nesting of the central sets as in MC-ORDER. A point first hitting the level-$a$ central set at time $s$ and the level-$b$ central set at $t$ satisfies $s\le t$ and $a\mid t-s$ by disjointness of the level-$a$ phases. No assertion about arbitrary satellite intersections is needed for the cofinal proof of P 1.5. For the mixed version on P p. 31, an intersection with a distinct phase at a simple level is a periodic contact (MC-SIMPLE). Such a contact visited by a point of $R$ would put a periodic orbit in $Q$, impossible by the preceding paragraph. This proves the same divisibility. At each backward step $K_a$ is relatively clopen in $f^{-a}(K_a)$, where now $K_a$ denotes the central set at period $a$. Indeed it is the intersection with the open return source, and it is compact. A connected pullback containing a point of this set stays there. Iterate this observation from time $t$ to $s$ to obtain the landing-component inclusion of P p. 31.

**Scope of the repair.** This argument replaces the application of McMullen 9.4 and 10.7 and the appeal to 8.1(4) here. It does not supply P 1.3 or order the simple returns. Those are independent prerequisites. It uses no Julia local connectivity statement, so the later use in P 1.5 and H5 is acyclic.
