# Saturation of a tuning copy by parameter fibers

This is an auxiliary proof for the primitive, mixed, and satellite papers. We take the classical quadratic tuning theorem as input. The argument below does not use the decoration theorem or the stronger specific separation asserted in [Schleicher, Theorem 3.1](https://arxiv.org/pdf/math/9902156#page=6).

**Lemma.** Let $C$ be a classical tuned copy of the Mandelbrot set $M$. Every connected subset $F$ of $M$ containing no parabolic or Misiurewicz parameter and meeting $C$ lies in $C$. In particular $C$ is a union of fibers.

**Short proof by parameter cuts.** For a proper copy with center $c_0$ and root $c_1$, [Haïssinsky, Proposition 11.1.1(i) and proof, pp. 132–134](https://www.numdam.org/item/BJHTUP11_1998__0511__P0_0.pdf#page=147) gives nested open regions $\Lambda_n$ such that
$$
 M\cap\bigcap_n\Lambda_n=C\setminus(\widehat D_2\cup\{c_1\}).
$$
The parameters of $\widehat D_2$ have critical value eventually mapping to the characteristic repelling orbit. Such a critical value is strictly preperiodic, since periodicity would also make its unique preimage zero periodic. The first boundary cuts use root rays and an equipotential. Subsequent cuts use rational parameter ray pairs and their landing points. Thus $F$ meets every $\Lambda_n$ and avoids its boundary. By connectedness it stays in each, proving the assertion. This argument uses the parameter puzzle statement, without any shrinking assertion about its pieces. The last claim on fibers follows as below.

**Alternative proof from the classical strip description.** For a proper copy, denote its orbit portrait by $P$, with ray period $n\ge 2$ and characteristic arc $(t_-,t_+)$ of length $\ell$. Use [Milnor, §8, Lemma 8.1, the definition following it and Theorem 8.2](https://arxiv.org/pdf/math/9905169#page=35). The two parameter rays of the wake meet the set $M$ only at its parabolic root, upon including their landing point. Hence $F$ lies in the open wake of $P$.

For $c\in F$ put $f_c(z)=z^2+c$. Write $S'_c$ for the strip of Lemma 8.1. Its sides are two dynamic ray pairs including their landing points, of angles

$$
(t_-,t_+),\qquad (t_-+\ell/2^n,t_+-\ell/2^n).
$$

Each pair uses the indicated arc at infinity. The strip lies inside the first sector and outside the second. In this wake, within $M$, membership in $C$ is precisely nonescape of the critical value under the $n$-th iterate from the *closed* strip. This is the dynamical description in the classical tuning theorem. Testing only the larger sector would in general be insufficient.

Fix $j\ge0$. The test point $f_c^{jn}(c)$ lies in the filled Julia set. The only points of the strip boundary there are a repelling periodic point and one of its preimages. Thus the test point misses the boundary, since a hit would make $c$ Misiurewicz. The four closed ray segments to any fixed positive potential move continuously near every $c\in F$, by [Schleicher, Lemma 2.2](https://arxiv.org/pdf/math/9711213#page=7). Indeed, the periodic vertex is repelling and the preperiodic vertex cannot pass through the critical point, since this too would imply the Misiurewicz condition.

Consequently the test of membership in $S'_c$ is locally constant on $F$. For instance, truncate each sector by the same positive equipotential, and use the winding numbers of the two resulting Jordan curves about $f_c^{jn}(c)$. These are continuous families of parametrized curves by the same ray theorem and the Böttcher coordinate off the filled set. By connectedness the test is constant on $F$, and it holds at any one point of $F\cap C$. Now let $j$ vary. All tests hold throughout $F$, which proves the assertion. No uniform neighborhood in $j$ is involved.

For the last claim, a nonsingleton parameter fiber is connected and misses every parabolic and Misiurewicz parameter, by symmetry and triviality of the fibers there. See [Schleicher, Lemma 3.4, §5, Theorem 6.4 and Theorem 7.1](https://arxiv.org/pdf/math/9902155#page=10). $\square$

**Consequence.** If the diameters of a nested sequence of classical copies containing $c$ tend to zero, the fiber of $c$ is trivial. By [the same paper, Proposition 3.5](https://arxiv.org/pdf/math/9902155#page=11), $M$ is locally connected at $c$. This holds after any fixed finite tuning prefix, since a continuous tuning on the compact set $M$ is uniformly continuous and compositions are again tunings.

**Reverse inclusion for infinite tuning nests.** In the other direction, an intersection of nested tuning copies with periods tending to infinity lies in a single fiber. Here we use the usual period multiplication for tuned components and for the *ray* periods of tuned roots. The root of a satellite copy need not have dynamical orbit period equal to its ray period. By [Schleicher, Proposition 7.6](https://arxiv.org/pdf/math/9902155#page=25) we need only consider separation lines using periodic parameter rays, including lines through hyperbolic components. A fixed such line misses all sufficiently deep copies. Indeed the periods of the hyperbolic components meeting the copy, and the ray periods at all parabolic parameters of the copy, are at least the copy period. Connectedness rules out separation. Together with the lemma, the intersection is exactly one fiber.

The proof of the forward implication, including the fixed prefix assertion, uses neither period multiplication nor reduction to periodic cuts. For the parallel dynamical definition of the copies see [Dudko, Definition 3.1.2](https://d-nb.info/1035220091/34#page=33).
