> Edited historical extract from [the pinned note](https://github.com/elliotglazer/personal-research/blob/7aab6a1cf3f937dfbfbdf654564e92a5fc10af3a/projects/mandelbrot/opus/reports/jaswal-overlap.md#L101-L175), lines 101–175. See the [provenance table](../../README.md).

# Historical numerical observations

These exploratory tests do not certify the analytic conclusions.

## 5. Numerical test of P Theorem 1.1

**Method.**
- Characteristic angles come from tuning words. Partner angles were computed from itineraries and agreed with Lavaurs' algorithm for all 51 pairs of period 3 to 6.
- The tip and the other Misiurewicz points were found from their own parameter rays, then by Newton's method in integer fixed-point arithmetic with 160 bits or more.
- The center was reached from the tip by continuation of the critical value; its exact period was checked against all proper divisors.
- r is formula (1.1) of P. The points are those for -2, i, -i, -1.5437, -0.228 +- 1.115i and -3/4.
- Check: period three gives 1/r = 105.067 and ratio 3.7246, as in P.
- A copy counts as verified when each ray ends within 0.9 r of its point (0.5 r in the searches).

An early run gave 10.3 for one copy. The ray was too short and Newton's method had found a point of another copy. With longer rays the value is 4.045.

| Family | Largest ratio | Trend |
|---|---|---|
| All 510 primitive copies of period 3 to 10, upper half plane | 4.201 | Maxima by period 3.72, 3.96, 3.99, 4.05, 4.10, 4.14, 4.17, 4.20; medians tend to 4.000 |
| Limbs 1/q near the cusp, q = 3 to 48, period q + 1 to q + 3 | 4.292 | At period q + 2: 4.201, 4.258, 4.277, 4.288, 4.291, 4.292 for q = 8, 12, 16, 24, 32, 48 |
| Two passages near the cusp, words 0^(q-1) 1 0^k 11 | **4.404** | 4.367, 4.395, 4.404 for q = 12, 20, 28 |
| Three and four passages, q = 8 and 12 | 4.193 | Smaller than with two |
| Limbs k/(2k+1), k = 1 to 20 | 4.143 | Peak at k = 6 to 8, then down to 4.089 at 20/41 |
| Limbs near golden and other rotations, 12 limbs up to 13/34 and 12/37 | 4.174 | None |
| Airplane tuned into 1/q, q = 2 to 48 | 3.772 | Levels off: 3.7712, 3.7715, 3.7715, 3.7716 at q = 24, 32, 40, 48 |
| Five other primitives in 1/q, q up to 8 (one of them to 24) | 4.142 | Falls with q |
| Airplane and one more in k/(2k+1), k up to 12 | 3.800 | Levels off |
| After two satellite steps, 11 pairs up to (1/6,1/7), (1/16,1/2), (1/2,1/16) | 3.767 | None |
| After three satellite steps, 6 triples | 3.719 | None |
| Copies near -2 tuned into 1/q, q = 2, 4, 8, 16 | 4.035 | Returns to 4 |
| Copies in limbs 1/q of the components 1/2 and 1/3, q up to 16 | 4.148 | Levels off or falls |
| Hill climbing on words, 6 starts, about 20000 trials, length up to 44 | 4.395 | Finds the cusp families again |

**Reading.**
- No growth was found. The farthest point was the tip in every copy examined individually.
- The constant must be at least 4 (PROVED, given the known convergence of copies to M near a Misiurewicz parameter, since that limit has ratio 2/(1/2)). Numerically it must be at least 4.40. P notes only that C > 3.7; this is consistent.
- A finite search cannot prove a bound. A family with very slow growth, or one with many unequal passages, could have been missed.

**Not decided.**
- Chains of three or more *unequal* long passages, for example 6,7,8,9: the double-precision rays failed.
- The limb 1/8 of the airplane, and limbs of the component 1/8, were not finished.
- One copy in a limb of the component 1/3 missed the ray test by a little (ratio 4.0001).

## 6. Numerical test of Sat Theorem 1.3

**What it says.** For a record p = q_j with q_(j-1) >= p^theta, abs(t_j) <= p^(-theta) and p >= p_0(theta), put q = integer part of p^(theta/2). Then abs(mu - 1) < 20 pi/q and 0 <= log abs(mu) <= C/q^2 on the copy, and the copy has diameter at most C s_H/q. I decoded these formulas from the text operators of the PDF.

I tested the stronger version with q = floor(p/2), and also the natural scale p^2. If the stronger version stays bounded, the claim survives.

**Method.** 260 or 300 bits. Every component was reached by continuation of the multiplier of its parent cycle. Exact periods were checked. For words with small period the points were matched to parameter rays; the distance falls as the ray is continued, for instance 0.61, 0.19, 0.04 of the center-root distance for (1/2, 1/30). Deeper levels start from the multiplier found for the last two or three letters, and the solution moves by less than 0.001 of the size. The diameter is a lower bound from eight points: root, center and the six Misiurewicz points (only three of the latter in the longest chain).

| Prefix, last letter | Period of the copy | diam times floor(p/2)/s_H | diam times p^2/s_H | floor(p/2) times abs(mu-1) | floor(p/2)^2 times log abs(mu), largest |
|---|---|---|---|---|---|
| 1/3, 1/4 | 12 | 0.379 | 3.03 | 3.12 | 0.72 |
| ..., 1/5 | 60 | 0.244 | 3.04 | 2.53 | 0.48 |
| ..., 1/6 | 360 | 0.260 | 3.12 | 3.18 | 0.78 |
| ..., 1/7 | 2520 | 0.197 | 3.21 | 2.73 | 0.59 |
| ..., 1/8 | 20160 | 0.206 | 3.30 | 3.18 | 0.83 |
| ..., 1/9 | 181440 | 0.167 | 3.38 | 2.77 | 0.67 |
| 1/8, 1/9 | 72 | 0.159 | 3.22 | 2.83 | 0.67 |
| 1/8, 1/9, 1/10 | 720 | 0.173 | 3.46 | 3.18 | 0.86 |
| 1/8, 1/9, 1/10, 1/11 | 7920 | 0.145 | 3.52 | 2.89 | 0.72 |
| 1/20, 1/21 | 420 | 0.085 | 3.73 | 3.02 | 0.88 |
| 1/30, 1/31 | 930 | 0.062 | 3.97 | 3.06 | 0.96 |
| 1/40, 1/41 | 1640 | 0.049 | 4.14 | 3.08 | 1.01 |
| 1/2, 1/30, 1/31 | 1860 | 0.063 | 4.06 | 3.06 | 0.96 |
| 1/3, 1/8, 1/40 | 960 | 0.054 | 4.34 | 3.16 | 1.05 |
| 1/9, 2/11 | 99 | 0.159 | 3.85 | 5.51 | 0.86 |
| 1/10, 3/13 | 130 | 0.147 | 4.13 | 8.07 | 0.97 |
| 1/8, 2/15 | 120 | 0.129 | 4.14 | 5.77 | 0.97 |

**Reading.**
- With q = floor(p/2) the ratio *falls* roughly like 2/p, and does not depend visibly on depth. The copy behaves like a copy of size s_H/p^2, the lower order given in the remark after Sat 1.3.
- The column with p^2 rises slowly with p. This looks like convergence at a rate 1/p (compare 1/4, 1/p: 3.70, 3.92, 4.07, 4.18 for p = 14, 20, 26, 32), as for plain satellites 1/q in our earlier search. It is not proved.
- log abs(mu) was positive at all points, as Sat requires.
- The theorem allows much larger prefixes than a computation can reach. What is hard in its proof, uniformity over all prefixes and the behaviour of the ray, is not tested by these numbers.
- The points for (1/8, 1/40) and (1/3, 1/8, 1/40) rest on a weaker ray check at (1/4, 1/32), supported only by smooth dependence on p.

One earlier value for (1/3,...,1/8), 3.36 in place of 3.30, came from an unverified starting point and was discarded.
