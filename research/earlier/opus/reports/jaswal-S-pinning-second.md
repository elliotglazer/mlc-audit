> Status: second AI reading of the sibling-ray argument in the Jaswal satellite preprint (v2): Lemmas 20.4 and 20.5 and section 21 rederived. No error found; CONDITIONAL on named results. Not peer review.

# Second reading of the pinning step (Jaswal, satellite nests, Sections 14 to 22 and what feeds them)

Page numbers are PDF pages. All formulas were read from the page images.

## Verdict

**I looked for an error in the pinning argument and did not find one.** Lemmas 20.4 and 20.5 and the block recursion of Section 21 were rederived by hand and hold as stated, given the results they quote. No constant in them grows with the number of blocks, with p, or with the number of earlier levels in a way the proof does not account for. No step marked WRONG, REPAIRABLE or UNRESOLVED came up.

This is not a verification of Theorem 1.3. The argument rests on results I only read or did not check: the multiplier chart of absolute size (Theorem 2.1, part of which is quoted from the author's other paper [Jas26b]), Lemma 4.1, Lemma 5.3, the length machinery of Sections 7 to 10, and quoted theorems of Douady, Milnor and Slodkowski. If an error exists, I now think it is more likely there than in Sections 14 to 22.

The numerical test agrees with the claim in every completed case, and suggests much more than is claimed: |T - q| looks bounded, not merely below q^(1/4).

The bound |T - q| < q^(1/4) is Proposition 21.5 (p. 128). Theorem 1.3 (p. 3) is the consequence for the nest. The bound is for large p only. At depth q - 4 turns |T - q| is about 4, so it really does fail for small q; that does not contradict the statement.

## Meaning of the marks

- CONFIRMED: I rederived the step, taking the results it quotes as given.
- CONDITIONAL: the step is right if the named result is right; I did not check that result, or only read it.
- "Read, no error found": I followed the text but did not rederive it. This is weaker than CONFIRMED.

## 1. Lemmas 20.4, 20.5 and Section 21

| Step | Pages | Mark |
|---|---|---|
| 20.1 to 20.3 (motions near the root; position along q turns; descent) | 116-119 | CONFIRMED, given Slodkowski's theorem and Lemma 16.4 |
| 20.4 (F' = -1 + o(1) at the marked point) | 119-121 | CONFIRMED |
| 20.5 (b_l(s) within 1 of -1/2) | 122-123 | CONFIRMED |
| 20.6 | 123-124 | CONFIRMED |
| 21.1 to 21.3 (oscillation lemmas) | 124-128 | CONFIRMED |
| 21.5 (block recursion and tail) | 128-131 | CONFIRMED, given 17.11 and 19.4 |
| 22.1 (from the ray to the copy) | 131-132 | Read, no error found |

The page ranges are approximate at the ends.

**Lemma 20.4.** The order of choice is: epsilon (from 20.3); then c3 and eta0 by compactness; then delta0; then eta; then C3; then the lower bound for p.

- The compactness step has three cases for the limit chi of the position. In each I recomputed the two candidate limits: 4/3 against -4 for chi = 0; -1/2 against -1 for chi = 1; and for 0 < chi < 1 two values that agree only if chi is an integer. So the separation c3 is positive and absolute.
- The interval that contains the change-over between the two position formulas is covered.
- All constants are absolute. None depends on the block number or on earlier levels.

**Lemma 20.5.** The order is: C3 and C23; then delta with C3 log(1 + C23 delta) < 1/100; then c4; then p.

- Each interval multiplies the error by at most 1 + C23 delta and adds C23 l_*. There are about C3 log q intervals.
- **The growth over all intervals is therefore a small power, at most (2q)^(1/100). It is not bounded.** This is the only real growth. It is absorbed: the total is (2q)^(1/100) (q^(3/50) + q^(1/25) log q) up to a constant, which is o(q^(1/10)).
- The start needs only an error o(q^(3/50)). Lemma 19.4 supplies O(U), with U = 1 + log^2(2p).
- This is where q being a fixed power of p is used, and the cutoff for p depends on theta. That is allowed by the statement.
- The direction claim (the error can only point near -1) holds: the relevant segment meets 0 only for that direction. The Koebe factor 8 is right.

**Block recursion.** rho_1 = q^(1/5) and rho_(m+1) = rho_m (1 + C9/(m+1)).

- Hence rho_m is at most rho_1 (m+1)^C9. Only m = O(log^2 p) blocks are used, so rho_m is q^(1/5) times a power of log q, below q^(1/4).
- What grows with the block number is polynomial in m: the factor 6(m+1)R in 21.3, and moduli of size (m+1) rho_(m+1). With m polylogarithmic both stay within the margins used.
- The recursion could not be run for a number of blocks that is a power of q. It does not need to be: after about C8 U blocks, Proposition 17.11(b) applied to the sibling gives |T - q| <= C.
- I recomputed the sums and factors in 21.1 to 21.3. Nothing depends on the number of earlier levels.

## 2. The entry time of Lemma 11.1 (pp. 51-53), and its use in Sections 17 and 19

CONFIRMED as a transfer; CONDITIONAL on Lemma 11.1 itself, through Section 9 and Lemma 10.1.

- **From the center to the parameters used.** The holomorphic motion is evaluated only at mu = exp(-1/J) with J between J0 and 2 J0, J0 fixed. Its dilatation is therefore bounded. It is never carried to multipliers whose distance to 1 depends on p.
- **Multipliers close to 1** are reached afterwards by the descent of 17.8, which halves the scale. The descent costs a bounded multiple of J turns. Then 17.9 to 17.13 pass to the parameters by normal families.
- **Rays.** Lemma 11.1 is applied to the two characteristic rays, and the other rays of the portrait follow by the Schwarz lemma (17.4). For the angles of the sibling, Lemma 19.1 applies Lemma 11.1 at the center of H to a pair with nonzero periodic internal angle, which its hypotheses allow. This covers all s >= -4.
- **Sibling.** Section 17 is stated for every component of a chain with denominators at most p. The sibling is one, with last denominator q and the same U. It is used only in the tail of 21.5.
- **Induction over levels (10.7, p. 50).** One turn of H is k >= 2 turns of the parent, so the parent's bound is available after 1 + L^2/k turns of H. The loss exp(C K) at each change of center is removed by 9.5(b) before the next level. So nothing accumulates. I confirmed this bookkeeping. I read the proofs of 10.1 and of Section 9 without finding an error, but did not rederive them.

## 3. Corollary 4.2, Proposition 15.3, and rates

- **Corollary 4.2 (pp. 20-22): CONFIRMED** from Lemma A.6, with absolute constants. The area count compares disjoint pieces with total area 2 pi (N - 1), and the period cancels. It is CONDITIONAL on Theorem 2.1.
- **Proposition 15.3: CONFIRMED**, given 6.8(a), 6.9(a) and Lemma 15.2. It holds for every k >= 2 with arbitrary earlier levels. The maximum principle in the k-th root variable removes any dependence on k.
- **Section 6 (pp. 28-33): read, no error found.** I followed 6.3, 6.4, 6.5, 6.7 and 6.8 step by step. Earlier levels enter only through the area 2 pi (n - 1) and the bounds of 5.3(c), both uniform. Section 6 needs [Jas26b, Lemma 2.1], not checked.

**Rates.** Convergence to the root configuration (Lemma 15.4) comes from a Liouville argument on a disk of radius about log(1/|mu - 1|). It gives no better than a logarithmic rate, and none is claimed. A rate might seem to be needed at three places:

1. *Summing step errors over about q turns (Section 16).* The O(1/j^2) terms come from Lemma 16.6 with displacement O(1/j), which follows from boundedness and the maximum principle. They do not come from the convergence. The main term is exact, by a residue identity.
2. *Comparing the root with a nearby parameter (20.1).* The rate used is linear in |v| and is proved by the Schwarz lemma.
3. *The small delta in 20.5.* Only the qualitative limit is used, because delta is a fixed number.

No hidden rate was found.

## 4. Appendix B.5 in Lemma 14.2 (pp. 159-160)

CONDITIONAL on the cited proposition of Douady (used for part (c)) and on Milnor's orbit portrait theorems.

Given these, parts (a) and (b) are CONFIRMED, including which of the two words belongs to which side. There is no circularity, since (c) is cited and not derived from (b). Proposition 14.1 and its angle formulas were rederived and are correct. The computation below also supports them: the rays with these angles approach the predicted roots.

## 5. Numerical test

**Method.** Own code.

- The angle of the ray is taken exactly from its periodic binary word.
- The parameter ray is followed by Newton's method in small steps of potential.
- At each point the period-n cycle of H is continued from the root of the sibling, and T = 2 pi i / log(multiplier) is computed.
- Arithmetic is double or double-double (about 31 digits).

**Checks.**

- T = q at the root of the sibling to at least 8 digits.
- The two precisions agree in all printed digits for three prefixes (1/16; 3/16; 1/2,1/16; all with q = 8).
- Halving the step changes no printed value for 1/2,1/16 with q = 8.
- For 1/2,1/16 the ray bounding the wake of H gives T - d between 0.18 and -0.01 for d = 4 to 16 turns, as Section 17 predicts.

**Results.** The table gives |T - q| at depth d turns of H. This was also the maximum over the rest of the block. "Hyp." says whether k >= q^2, as the theorem requires.

| Prefix | q | Hyp. | d = q-4 | d = q | d = 2q | d = 3q | followed to |
|---|---|---|---|---|---|---|---|
| 1/16 | 8 | no | 3.98 | 1.04 | 0.485 | 0.323 | 6q |
| 1/16 | 32 | no | 4.23 | 1.11 | 0.497 | 0.328 | 6q |
| 1/16 | 64 | no | 4.26 | 1.12 | 0.500 | 0.329 | 4q |
| 1/32 | 8 | no | 4.00 | 1.03 | 0.483 | 0.322 | 6q |
| 1/32 | 32 | no | 4.25 | 1.10 | 0.496 | 0.327 | 4q |
| 1/64 | 8 | yes | 4.01 | 1.03 | 0.483 | 0.322 | 4q |
| 1/256 | 16 | yes | 4.20 | 1.08 | | | 2q |
| 3/16 | 8 | no | 3.80 | 1.15 | 0.500 | 0.327 | 4q |
| 1/2,1/16 | 8 | no | 3.98 | 1.04 | 0.485 | 0.324 | 6q |
| 1/2,1/16 | 64 | no | 4.27 | 1.13 | 0.502 | | 3q |
| 1/2,1/64 | 8 | yes | 3.99 | 1.03 | 0.484 | 0.323 | 4q |
| 1/2,5/16 | 12 | no | 3.93 | 1.26 | 0.516 | 0.333 | 4q |
| 1/3,1/16 | 16 | no | 4.17 | 1.09 | 0.493 | 0.327 | 4q |
| 1/16,1/16 | 8 | no | 3.97 | 1.04 | | | 2q |
| 1/2,1/2,1/2,1/16 | 8 | no | 4.06 | 1.06 | 0.488 | | 3q |
| 1/16,1/2 | 8 | no | 3.74 | 1.26 | 0.523 | 0.339 | 4q |
| 1/2 | 256 | no | 3.91 | 1.22 | 0.507 | 0.330 | 4q |

- After m blocks |T - q| is close to 1/m. It hardly depends on q, k or the earlier letters. Later blocks show no growth.
- Im T stayed between 0.04 and 2.2.
- For depth at least q turns the bound q^(1/4) held in every case. Between q - 4 and q turns |T - q| starts near 4, so q^(1/4) is exceeded there unless q is above roughly 330. Only q = 256 (3.91 against 4.00) met it on the whole range.

**Limits.** Three runs with k >= q^2 at q = 8 and 16 cannot test an asymptotic statement. They would have shown a gross failure, such as drift from block to block or dependence on the prefix. The quantities inside Lemmas 20.4 and 20.5 were not computed separately. A few runs failed in double precision for lack of digits; those prefixes were repeated in double-double and are in the table, 1/256 to 2q instead of 3q.

## 6. What I did not check

- Theorem 2.1 and Theorem A.1 (chart of absolute size) and [Jas26b], on which nearly everything rests.
- Sections 3 and 7, Lemmas 5.1 and 5.2, and Lemma 2.7. Section 7 was seen only at its end.
- Lemma 4.1, Lemma 5.3, Lemmas 2.2 to 2.4, Sections 6, 9 and 10 and Lemma 8.3 were read, not rederived. The proof of Lemma 8.1 was read only in part.
- The cited theorems of Douady, Milnor, Slodkowski and Bers-Royden, and whether they are quoted with the right hypotheses beyond what is said above.
- Theorem 1.2, and the deduction of Theorem 1.1.

**Where I would look next:** Theorem 2.1 with Theorem A.1 and [Jas26b, Theorem 1.3]; then Lemma 5.3 for bounded k (pp. 25-27); then Lemma 9.5 with Lemma 8.1, which give the log^2 p entry time.
