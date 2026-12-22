# Primitive widths and the constants supplement

M22, 22 December 2026. The [source list](jaswal-sources.md) pins the four public versions. Here P refers to Jaswal’s [primitive v3](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies.pdf/content) and S to the [supplement in the same record](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies-constants.pdf/content).

## Assessment and scope

I checked P §3, its handoff to §4, and S §§S2–S9. I found no period-dependent coefficient, missing degree factor, or numerical failure in those steps. The short proof without explicit constants uses P §§3–4 alone for the linear estimate once its marking, arc diagrams, and tree facts in §2 and Appendix A are admitted. The explicit alternative S §S2 replaces the last walk count, while S §§S3–S9 concern the separate passage to the size of a copy. This is a mathematical audit of these arguments, conditional on the inputs identified below. It is not independent certification of the full series. For a separate check of the marking and the tree argument see [M09](../M09/jaswal-alignment.md).

### Exact consequence for primitive returns

P Theorem 3.1 has two geometric hypotheses in addition to the specified primitive cycle and marking. One uses time $8p$ and a bound $\kappa\le21/20$ on the dilatation of **each composite** up to that time. The other uses an annulus separating the *entire* cycle from the outer end. Write $w$ for the central peripheral geodesic length divided by $\pi$. With $W_{\rm out}$ the width of this annulus, the estimate is
$$
                 W_{\rm out}\ \ge\ c_0 p w-p.
$$
For the polynomial on a height-one target $W_{\rm out}=2\pi$ is available, with $\kappa=1$. P Lemma 5.1 applies to a composite word ending in a primitive letter, since a collision of children in distinct parents at a fixed point of the parent return would force a collision of two different children in one parent. Thus $w\le (1+2\pi/p)/c_0$ at **each** such cut. P Proposition 5.3 then gives a genuine return with a uniform modulus and all intermediate images outside its target and pairwise disjoint. This controls an individual primitive cut without multiplying estimates from earlier cuts. It makes no assertion about a run consisting solely of satellites.

## 1. The linear estimate

### 1.1 End widths, errors and local degree

Take the cyclic strip of height one at an end, with translation length $a$. Each oriented class at that end determines an interval $J$ of length $l$ on the opposite edge, considered modulo translation. Different classes have disjoint open intervals. Vertical segments give quadrilateral width at least $l$ and the metric over the unit enlargement of $J$ gives at most $l+2$. Hence the canonical weight lies in $[(l-2)^+,l]$. To test paths outside $r$ selected classes, cover the complement of the selected intervals by its closed unit neighborhood. A path ending there traverses unit height, or pays a horizontal unit on its final approach. The area is at most $a-\sum u_j+2r$, including $r=0$. A degree-$\delta$ peripheral lift multiplies this cost by $\delta$. Projection of a test by the square root of the sum of squared densities preserves area and dominates every lifted length. This verifies P Lemma 3.2.

S Lemma S2.1 also controls the aggregate deficit without an unspecified topological constant. For $p+1$ ends the compact core has area $2\pi(p-1)$. Positions on its boundary whose normal is uniquely minimizing up to distance one consume area $\pi\sinh(1)$ per unit abscissa. A first tie before distance one gives a segment between two feet of length at most two. In the exponential upper-half-plane coordinate, $\log|\zeta|$ is hyperbolically 1-Lipschitz. The initial abscissa therefore lies within $2/\pi$ of the opposite interval. For any finite choice of tie points the open minimizing legs are disjoint, by uniqueness of the nearest foot along an open leg. At multiple ties take adjacent legs in cyclic order and separate shared legs inside a narrow neighborhood. This realizes disjoint essential classes simultaneously. There are at most $6(p-1)$ oriented ones, also for the union over all choices by the finite-subset test. The deficit is at most
$$
       (p-1)\left(2/\sinh 1+6(2+4/\pi)\right)<32p.
$$
Using P Lemmas 2.2 and 2.4, the horizontal transverse mass is between $pw/(4\kappa)-16p-W_{\rm out}/2$ and $p\kappa w/2$.

For $g=f^{8p}$, a preimage component enters the primary orbit for a final segment of its itinerary, since the images of primary components are primary. Only the primary critical member doubles degree. It occurs at most eight times, exactly eight from a primary start. Thus $d=256$ bounds the degree of any one disk, while the total degree is $2^{8p}$. Compress the disjoint collars after fixing the map. This is possible at arbitrarily small dilatation by linear compression in log-radius. The same compression lifts over annular collars at any intermediate filling time, by $g=f^{8p-t}f^t$ and absence of branch values in these collars. On filled components one uses the identity. There is no uniform smoothing radius in the count. The requisite bounds are additive one on the indicated local widths and weights, and a factor $1.1$ on quadrilateral widths.

The lifted leaf is simple until escape or arrival because its projection is simple. For each such leaf, sufficiently small primary collars meet only its corresponding tails, in the sense that its middle compact subarc stays away from the collars. If the lift escapes, its escaping tail leaves each compact collar. Last exit and first entrance trim it without changing its relative class after filling the other disks. Bounded transverse measure for the one fixed map permits loss below one by taking collars small. Almost every remaining leaf is transverse by Sard and Fubini off the finite exceptional critical set, so the number of crossings is finite, including for escaping leaves. P §A.6 supplies the measurability conventions. In making statistics on lifted copies one keeps their multiplicities.

### 1.2 Rejections

Mark only the first disallowed essential segment, stopping on hitting $m$ disks other than the start. With $s$ distinct disks seen before rejection, link its departure disk to the start by recursively tracing *first* arrivals. An incoming edge chosen when $j$ disks were known has weight at least $a_jw$. The backward indices are strictly decreasing and less than $s$. The number of possible projected edges into a fixed marked end at that stage is at most $2/a_j$ by the weight sum. The first projected end specifies a unique primary disk over it, and each forward lift has at most $d$ choices. Hence for each base disk the number of possible departure disks is bounded by
$$
          M_s=\prod_{j<s}(1+2d/a_j).
$$
The weaker bound in P Lemma 3.5 follows by using $a_{s-1}$ throughout. Revisits do not affect either estimate.

Apply the end metric to everything except the horizontal classes of weight at least $a_s w$ at each end. The summed area is at most
$$
          51p + W_{\rm out} + 6pa_s w .
$$
The three contributions to $51p$ are $32p$ for deficits, $7p$ for smoothing $p$ widths and at most $6p$ weights, and $12p$ for the enlarged interval complements. Multiply by $\kappa d M_s$ by P Lemma 2.3. Taking $m=1000d$, $1/a_1=1400dm$, and $a_s=a_{s-1}/(1+2d/a_{s-1})$ gives $M_sa_s=a_1$ and $7dM_sa_s=1/(200m)$. The sum of rejected masses is bounded by
$$
       \eta pw+C_{\rm rej}(64p+W_{\rm out}),\quad
       \eta=1/200,\quad C_{\rm rej}=2d\sum_{s=1}^m M_s\le 1/a_m.
$$
Here $2dma_1=1/700$. A single fixed cutoff at all stages would lose the small factor already at the second disk.

### 1.3 The large cover and its small neighborhoods

Write $G=g\circ\varpi:\Sigma\to U$ for the regular closure, $\deg\varpi=e$. For each base disk only eight branch values are possible, as the contributions to that phase arise one per complete turn. Mark an orbit of the local monodromy on the original sheets, whose size is bounded by $d$. Its eight actions, padded by fixed points, form one tuple in $(S_d)^8$. An element acting trivially on one orbit of each occurring tuple acts trivially on all of them, by simultaneous evaluation of the same group word. The local subgroup therefore has order at most
$$
                       d_*=(d!)^{(d!)^8}.
$$
A regular-cover island has degree equal to this local subgroup’s order. In particular its number of boundary circles is at most $d_*$, and its Euler characteristic at least $-7d_*$ by Riemann–Hurwitz. This statement controls **one** island independently of $e,p$.

Each surviving path reaching $m$ other disks gives $e$ disjoint copies, stopped at the $m$-th other island. A first-arrival chain of at most $m$ allowed steps puts all visited islands in the radius-$m$ graph ball about the starting island. Its valence bound is $\Delta_*=2d_*/a_m$, so at most $n_*=\sum_{i=0}^m\Delta_*^i$ islands and $n_*\Delta_*$ oriented segment classes occur there. To bound route classes it suffices to handle any finite sample. In its thickening, include complementary disks missing the other islands and the outer boundary. Innermost trivial segments and pairs of adjacent parallel segments each give a removable band together with an empty disk. The surface type stays fixed. The resulting Euler characteristic is at least $-n_*(7d_*+\Delta_*)$. Removing any of the relevant island interiors then costs at most $n_*$ in Euler characteristic and gives at most $1+n_*d_*$ components. One may use collars of all included islands to put the remaining endpoints on actual boundary circles.

Taking one forbidden point on each boundary makes the intervals determining the bases and roofs unambiguous. A finite number of leaves are lost, of mass zero. For any one choice of ordered first hits and any one prefix or terminal segment the arcs are disjoint between distinct boundary circles. Collapsing ordered endpoints in each cut-open boundary interval to one vertex gives the usual triangulation bound $6g+4b-6$ for a component with $b\ge2$ boundary circles. Applying $4(2g+b)$ as an upper bound and summing over components gives at most $8+n_*(36d_*+4\Delta_*+4)$ choices. This is covered by $\theta_*=100 n_*(\Delta_*+d_*+1)$. Thus $C_{\rm gr}=n_*^m\theta_*^{2m}$ bounds the number of bundles **per starting island**. The proof counts proper classes in the actual sample surface before deletion of duplicate bands. The simplified surface serves only to compute a topological upper bound.

### 1.4 Multiplicity and the degree cancellation

[Kahn–Lyubich, §§2.3–2.4](https://arxiv.org/pdf/math/0505191v2) give the route-rectangle facts used here. An elementary way to see the needed version is to take two disjoint prefixes ending on the same first-hit island. In the surface with earlier islands filled, their homotopy with endpoints in prescribed boundary intervals makes a simple null loop with the two corresponding boundary subintervals, hence a disk rectangle. The terminal segments bound a little rectangle with the same roof in the surface with all islands removed. All the big rectangles have the same base. An intervening path disjoint from both sides stays in each big rectangle until its indicated first hit and its terminal segment stays in the little rectangle, as seen by tracing back from the roof to the first boundary. Here terminal segments join distinct islands. No uniform upper bound on the number of earlier visits is required.

Two buffers of mass ten per bundle cost at most $20 C_{\rm gr}ep$ upstairs. For a buffer and a deck translate of another buffer, $\int|\nabla x|^2\le10\kappa$ in the flat transverse coordinate of each. Indeed each inverse branch is $\kappa$-quasiconformal and each copy has vertical length at most one in its original coordinate. The area formula for the two transverse coordinates and Cauchy–Schwarz give an intersection probability at most $\kappa/10$ for each of the four pairs. Choosing four disjoint flanking paths is possible since $4\kappa/10<1$. The formula counts copies separately on local branches. The disjointness and the null exceptional leaves are essential.

Translate any two $k$-th terminal segments over a regular point to a common point. Their little rectangles overlap, with disjoint vertical sides by the buffer choice. One vertical side of one lies inside the other, since otherwise their interiors would have no common points or one would contain the other. The side meets opposite horizontal sides, as its two endpoints are on different islands. Thus the two segments agree in unoriented class. No deck transformation interchanges the two endpoints of an oriented ideal interval pair, because a disk automorphism interchanging disjoint intervals has finite order or an interior fixed point, incompatible with this free action. There are at most two directions.

For matching directions, trace the contained buffer path backwards from the common roof through the big rectangle. It must reach the base. Otherwise its starting island and all $k$ first hits would give $k+1$ distinct islands among just $k$ available. From the last base visit to the roof it must meet all earlier indicated islands by the common-base exit argument. If it had started on one of them, it would return to its starting island. If it had started on some other island than the base, it would already have met $k$ other islands before the roof. Both are excluded. Thus there is a single translated starting island per direction. The inverse image of one regular point on it determines the transformation, and has at most $de$ choices on the actual starting islands over that phase. This yields $2de$ sheets in P Lemma 3.9.

For each $k$ the pulled-back metric testing the oriented classes on their selected terminal pieces has area at most $2de(2pw)$ in the large-width case. The pieces for different $k$ are disjoint up to null sets. The test gives length at least $m$ on each flanked path. P Lemma 2.3 therefore bounds their mass upstairs by $4\kappa de\,pw/m$. Division by $e$, with buffers restored, gives
$$
                   4\kappa d\,pw/m + 20 C_{\rm gr}p .
$$
No threshold depending on the total degree of $g$ or on $e$ occurs in this argument.
