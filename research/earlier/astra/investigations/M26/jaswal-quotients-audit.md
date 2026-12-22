> Edited historical extract from [the pinned note](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/M26/jaswal-quotients-audit.md#L1-L264), lines 1–264. See the [provenance table](../../../README.md).

# Audit of Jaswal §§9–10 and an alternate conversion at boundary labels

22 December 2026. I read the 21 December PDF *The size of primitive
copies of the Mandelbrot set and local connectivity*, pp. 40–49,
in [the preprint](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies.pdf/content)
(reported record [Zenodo 25506930](https://zenodo.org/records/25506930)).
I checked the displayed closures and chart formulas on the rendered
pp. 45–46, where the plain text loses some overlines. The public
record itself did not open in the web reader. The check concerns
the supplied paper. I have not audited the amplification, geometric
recovery, surgery or the full appendices in this note.

**Verdict.** I find no gap in §§9–10 given the inputs from §§1–8 and
the stated fiber input. In particular the quotient comparison is
valid even at a removable zero, and the weighted maximum is over
compact sets. Below is also a shorter conditional route from the
boundary case of the ordinary primitive modulus bound to all the
size conclusions, using the separate uniform parameter disks argument.
It does not require Jaswal's extension to disconnected changed maps.
This alternate route is conditional on the uniform disks manuscript.

## 1. What the quotient argument requires

Fix $y\in M\setminus\{0\}$. For each copy $N$ put $x=\tau(y)$.
Jaswal's notation is $A=\tfrac12(f_c^p)''(0)$,
$R_c(Z)=A f_c^p(Z/A)$ and $B(c)=A f_c^p(0)$.
This differs from the critical-value normalization of our manuscripts.
The following are the exact inputs used on pp. 45–47.

1. A constant $L$ independent of $N,y$ with $|B|<L/4$ on
   $N$, from (8.2). The polynomial $B$ is nonconstant. Its
   absolute degree is immaterial.
2. For this fixed $y$, finitely many charts $i$, independent of
   $N$, with open parameter sets $O_i$ for each $N$. On
   $\overline O_i$ one has $|c|<4,\ |B|\le L/2,\ A\ne0$ and
   $\sup_{U_i^+}|R_c|\le L/2$, with a holomorphic class equation
   $\Psi_i(R_c)$ in a neighborhood of that compact set.
   Its only possible zero on the compact set is $x$, there
   simple (Lemmas 8.3–8.4). In particular $x$ need not belong
   to every chart.
3. The compact family $X_y$ and finite Taylor jets $J_i$
   with $P_i(f)=\|J_i(f)-J_i(G_i)\|^2$. At parameter-boundary
   points of chart $i$, $P_i(R_c)\ge3$; the neighborhoods
   belonging to charts with $P_i<1$ cover $X_y$ (§8.5).
4. The essential compactness statement is Proposition 8.5.
   For $c_j\in\overline O_i$ with $\Psi_i(R_{c_j})\to0$, a
   subsequence has an actual limiting pair in $X_y$ whose map
   $G$ agrees with the local limit $g$ near their entire common
   filled set. Every chart containing that pair contains the
   corresponding $c_j$ in its **open** parameter set eventually.
   The latter statement is the paragraph *Limits in a chart* on
   p. 45. Lemma 8.2 identifies any two class equations by
   holomorphic units on restriction to a common smaller disk.
5. For $y_j\to y$, the returns at $\tau(y_j)$ have a convergent
   subsequence of pairs with limit in $X_y$ and the same open
   membership statement (first case of §8.1 and Lemma 8.1).

The cited transversality at a genuine marked return, used in
Lemma 8.4, agrees with [Lyubich, Theorem 4.11 and Lemma 5.3,
pp. 32 and 47 of the PDF](https://arxiv.org/pdf/math/9903201).
In §5.1 the domain $\widehat M$ includes a primitive root
and deletes a satellite root. Thus this citation does cover the
primitive cusp. It gives pointwise simplicity only, which is
what the maximum argument uses.

## 2. The apparent boundary issues in §9

Let $\Omega$ be the component of $\{|B|<L\}$ containing $N$.
It exists by connectedness of $N$. It is bounded by polynomial
growth. Every Jordan curve in $\Omega$ encloses a region in
the same component by the maximum principle. Thus $\Omega$ is
simply connected and $|B|=L$ on its boundary. The PDF reads
$$
             \mathcal Q_i=\overline O_i\cap\Omega .
$$
This is compact, since every limit in $\overline O_i$ has
$|B|\le L/2$ and so cannot be on $\partial\Omega$.
The quotient $\Xi_i=\pi_\Omega/\Psi_i(R_c)$, with a Riemann map
vanishing at $x$, is holomorphic near $\mathcal Q_i$.
There is no global lower bound asserted on the derivative of the
denominator. Simplicity at each common zero gives removability.

The intermediate claim in Proposition 9.1 has one constant $M_*>1$
for **both** the large-value threshold and the comparison loss.
If no such constant existed, take failures for $M_*=n$, pass to
a single offending chart $i$ and use
$|\Psi_i(R_c)|\le1/n$. This inequality holds at a removed zero
as well. By inputs 3–4 a fixed chart $l$ then has
$c\in O_l$, $P_l(R_c)<1$ eventually. On a smaller disk
about the common filled set the equations satisfy
$$
                \Psi_*=e_i\Psi_i=e_l\Psi_l.
$$
The units $e_i,e_l$ are evaluated at maps converging in their
own fixed chart spaces. They are bounded and bounded away from
zero on the tail, even though that bound need not be uniform
across all candidate sequences. Since
$\Xi_l=(e_l/e_i)\Xi_i$, the desired comparison holds for all
sufficiently large $n$, a contradiction. This identity is
between holomorphic germs in the parameter, so remains true
at the removed zeros. Agreement only at a single parameter
would not justify this last step. Lemma 8.2 supplies the germ
identity and the two restrictions come from the same $R_c$.

The common Taylor penalty is valid even on $\mathcal Q_i$
where a different chart $l$ need not apply. All $J_l$ are
finite jets of the same $R_c$ at zero. A circle about 0 inside
every $U_i^+$ exists by finiteness, and Cauchy's estimates
there bound every jet on the whole union. With
$\Sigma=\sum_l\|J_l(R_c)\|^2$, the expression
$$
      \Sigma-P_i
       =\sum_{l\ne i}\|J_l(R_c)\|^2+
         2\operatorname{Re}\langle J_i(R_c),J_i(G_i)\rangle
           -\|J_i(G_i)\|^2
$$
is subharmonic. Thus
$u_i=\log|\Xi_i|+\beta(\Sigma-P_i)+|c|^2$ is upper
semicontinuous and strictly subharmonic at every finite interior
maximum candidate. A global finite maximum occurs on one
$\partial O_i\cap\Omega$. If $|\Xi_i|>M_*$, the competing
chart has $u_l-u_i>2\beta-\log M_*>0$, impossible. All
penalties are bounded in both directions, so the quotient bound
is uniform. No choice of chart partition of unity is needed.

For Corollary 9.2 input 5 gives one chart with
$\Psi_i(R_{\tau(y_j)})\to0$ along a subsequence. The quotient
bound forces $|\pi_\Omega(\tau(y_j))|\to0$ in the varying
domains. Hyperbolic distance is exactly
$2\operatorname{artanh}|\pi_\Omega|$ with the paper's
normalization. The sequential contradiction is uniform over
copies and local in $y$.

## 3. The conversion in §10

The compact set $Y=M\setminus D(0,1/8)$ is connected.
The fixed circle belongs to it because $D(0,1/4)\subset M$.
In a separation of $Y$ the entire circle is on one side;
adjoining its filled disk to that side would separate $M$.
A finite relatively open cover of $Y$ from Corollary 9.2
therefore has connected intersection graph. With $k$ sets of
image diameter at most 2 the hyperbolic diameter of $\tau(Y)$
is at most $2k$, uniformly. A hyperbolic ball in $\Omega$
becomes a Euclidean disk under a centered uniformization, so
contains the region bounded by any Jordan curve in it.
The tuned circle is Jordan since tuning is injective and its
closed disk maps to the enclosed region by invariance of domain.
The first application of this observation gives
$d_\Omega(v,N)\le2k$ in the pointwise sense for every
$v\in\tau(Y)$. Symmetry and a second application give the same
diameter bound for all of $N$. A single application followed
by a triangle inequality would give $4k$, also sufficient.

Near the center $a$ the fixed-point equation in the $A$-coordinate
gives $\zeta'(a)=B'(a)$ and $\rho'(a)=2B'(a)$. The holomorphic
variation of the higher Taylor coefficients introduces no term at
$\zeta=0$. The multiplier uniformization of the main component
then gives $r=1/(2|B'(a)|)$. For
$\omega:\mathbb D\to\Omega$, $\omega(0)=a$, Schwarz on
$B\circ\omega/L$ yields $|\omega'(0)|\le2Lr$.
The radius corresponding to $2k$ is $t_0=\tanh k$;
Koebe gives $|c-a|\le 2Lt_0r/(1-t_0)^2$ throughout $N$.
This confirms the direction of the inequalities and the factors
of two.

Disjoint disks of radii $r/4$ inside $|c|\le2$ give
$\sum r^2\le64$, hence $\sum(\operatorname{diam}N)^2\le256C^2$.
For a nested family, $S_j=\sum_{i\ge j}d_i^2\le64 C^2d_j^2$
by the same argument inside a radius $d_j$ disk. Subtract
$d_j^2$ to get $S_{j+1}\le(1-(64C^2)^{-1})S_j$.
Shrinking, and area zero by the summability, follow. The final
local-connectivity assertion uses the separate fiber inclusion
of Appendix B. It is not a consequence of the area estimate alone.

## 4. An alternative using only actual boundary witnesses

Here use [Uniform Disks](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/uniform-disks.tex), specifically
its uniform capture and first-mark statements. For any fixed
$\mu>0$ they give $p_0,\delta>0$ such that, for $p\ge p_0$,
$y\in\partial M$, $c=\tau(y)$ and $m(N,c)\ge\mu$,
$$
 |\tau(z)-c|<\tfrac12 d_p(c)\le\tfrac12 |c-a|
      \qquad(z\in M,\ |z-y|<\delta),                         \tag{2}
$$
where $d_p$ is the distance to a zero of $P_c^p(0)$.
This also follows by applying Rouché on sufficiently small
fixed parameter circles in the capture proof and Koebe. The
point $c$ lies on $\partial M$: the boundary of a tuning
copy lies there by rational separation as in
[M26, Lemma ltr:null](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/uniform-disks.tex#L1805), and tuning carries the
boundary onto the boundary by invariance of domain in both
directions.

Assume first that every boundary label is good with this same
$\mu$. More generally a $\delta/8$-net of good labels suffices.
Take a maximal $\delta/8$-separated subcollection of the good
labels. Its size is uniformly bounded by planar packing, and the
open disks of radius $\delta/2$ there cover $\partial M$.
This boundary is connected because $M$ is connected and full
(the closures of exterior round collars under exterior
uniformization are nested continua with intersection the boundary).
On each member the distances $|\tau(z)-a|$ vary by a factor
at most 3 by (2). The intersection graph gives a uniform bound
on the ratio of their maximum to their minimum over all boundary
labels. Some boundary label is at distance at most $r$ from
$a$, since $\partial H\subset\partial N$ and
$\operatorname{dist}(a,\partial H)\le r$ by monotonicity of
conformal radius. Thus $N\subset D(a,C_\mu r)$. The remainder
of Jaswal §10 applies exactly. Bounded periods, if present, are
absorbed by finiteness.

In particular this argument requires only the actual polynomial
case of the primitive modulus bound of Jaswal §§1–6 on the
boundary, assuming that bound and Uniform Disks. It gives an
independent conversion without the changed maps, finite class
charts or weighted quotients. The same reasoning works with
pointwise bounds depending on the fixed boundary label, provided
each bound is uniform over the family of copies. Use one open
disk for each such label and extract a finite subcover.

## 5. Connected subsets away from a deleted root

A variant works for any connected compact label subset
$E\subset\partial M$ covered by such a net of good labels
and containing a set of fixed-point multiplier angles of
Lebesgue length at least $\eta>0$ in radians. Assume the
angles are interpreted under tuning as the corresponding
multiplier coordinates on $\partial H$, as usual. The
chain argument reduces the desired scale bound on $\tau(E)$
to a single point at distance $O_\eta(r)$ from $a$.

Indeed write $\omega:\mathbb D\to H$ for the inverse multiplier
and $h=(\omega-a)/r$, so $h(0)=0,\ |h'(0)|=1$. At radius
$1/2$, Koebe gives $|h|\le2$. If on the selected angles
the limiting moduli exceed $R>2$, each radial path crosses
$2<|h|<R$. Integrating $|h'|/|h|$ there gives at least
$\log(R/2)$ on each such ray. Cauchy–Schwarz with the radial
area element and change of variables by univalence give
$$
 \eta\,\log^2(R/2)
 \le(\log2)\int_{\{2<|h|<R\}}\frac{|h'|^2}{|h|^2}\,dA
 \le 2\pi(\log2)\log(R/2).
$$
Thus a point of the selected arc has distance at most
$2\exp(2\pi\log2/\eta)r$ from $a$ (or use any slightly
larger constant). This proves
$\operatorname{diam}\tau(E)\le C_{\mu,\eta}r$.
The set need not contain the cusp. This applies unchanged to
satellite prefixes when the specified subset admits the indicated
uniform actual modulus witnesses. It supplies no such bound
by itself.

## 6. Limits of the quotient device

The weighted chart comparison is abstractly valid for other
families whenever inputs 1–5 hold, including a uniform chart
recovery statement at **all small-equation limits**, which may
come from disconnected returns. A single compact actual return
does not supply input 4. Likewise a connected good set staying
away from a deleted cusp need not contain all boundary labels.
For satellites the small-equation comparison through a disjoint
primitive cycle and the inclusion of the root in the strip are
both lost. In particular §9 as written gives no uniform whole-copy
bound for arbitrary satellite levels.
