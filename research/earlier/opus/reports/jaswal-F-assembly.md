> Status: one AI reading of the Jaswal assembly preprint (v3), granting the main theorems of the other three preprints. No error found; CONDITIONAL. Not peer review.

# Referee report: assembly of "The Mandelbrot set is locally connected" (F)

## Verdict

**I found no error in the assembly.** If the main theorems of P (primitive copies), Sat (satellite nests) and N (nearly neutral cycles) are granted as stated, Theorem 1.1 (MLC) follows from them together with:

- Yoccoz's theorem,
- Dudko-Lyubich Theorem B,
- standard facts on tuning and on Schleicher's fibers.

The deduction of Theorem 1.1 is short and I checked it line by line, given those inputs. The mismatch I was asked to presume did not turn up.

Zero area (Theorem 1.2) also follows, but it leans on more outside material. Its bounded-type part needs specific statements of Lyubich's 1999 Annals paper (Theorems 8.4 and 8.8, including part (iv)) for families that contain satellite copies. I could not read that paper under the no-PDF rule. This is the least verified point of F. **It does not affect Theorem 1.1.**

This says nothing about whether P, Sat and N are correct. All the new difficulty is there.

Marks: CONFIRMED = I checked the argument, given its stated inputs. CONDITIONAL = right if the named outside theorem says what F says. "No error found" is used where I read but did not verify.

## 1. The four cases (F pp. 3, 7-8)

| Step | Mark | Reason |
|---|---|---|
| Copies containing c form one nested sequence; words are initial segments; periods tend to infinity (Lemma 2.1(a)) | CONFIRMED | Uses unique factorization into prime copies (Lyubich 1999, 5.1), a standard fact not re-read. |
| Satellite level = satellite copy of the preceding level, p_j = q_j p_{j-1} (2.1(b)); relative period = period of the letter (2.1(c)) | CONFIRMED | Relative and absolute periods are kept apart correctly. |
| Cases 1-4 are exhaustive and exclusive (2.2) | CONFIRMED | Finite/infinite levels; then infinitely/finitely many primitive levels; then bounded/unbounded ratios. |
| Finitely many primitive levels first | CONFIRMED | The nest starts at the last primitive level C_r. The finitely many earlier ratios do not change boundedness. |
| Records only after a long prefix | CONFIRMED | Unbounded denominators always give infinitely many records with j >= 2. Nothing is claimed about the first one. |
| Roots of copies | CONFIRMED | 1/4 lies in no small copy, so the root of a level lies in no deeper level and has finitely many levels. It is in case 1. |
| Interior points, main cardioid, Misiurewicz points | CONFIRMED | Finitely many levels: case 1. A point of a hypothetical non-hyperbolic interior component is trivial for local connectivity in any case. |

## 2. Use of P, Sat and N within their hypotheses

- **P, Corollary 1.2 -> F Theorem 3.2: CONFIRMED.** Identical statement. It allows any number of satellite levels between primitive ones.
- **P, Theorem 1.1 -> F (3.1): CONFIRMED.** Holds for every primitive copy, prime or not. F applies it only to primitive levels.
- **Sat, Theorem 1.1 -> F Theorem 3.3: CONFIRMED.** It allows the nest to start at any copy. The reduction to M is Sat Lemma 2.8 (uniform continuity of the tuning map). No bound on relative size is claimed there, and F does not use one.
- **Sat, Theorems 1.2 and 1.3 -> F Theorem 3.4 (p. 9): CONFIRMED.** Compared on page images. Same exponents (-1/5; floor of p^(theta/2)), same j >= 2, same definition of record, same start at M. Theorem 1.3 holds for every theta in (0,1), so F may insert the absolute theta of Theorem 1.2; the two hypotheses are then exactly complementary.
- **Sat, Lemma 2.2(a) -> F (3.2): CONFIRMED.** Stated for satellite components only. F uses it for the main component of N_{j-1} with j >= 2, which is a satellite component.
- **Start at M respected in Section 5: CONFIRMED.** Proposition 5.3(a) uses Theorem 3.4 only for nests from M; 5.3(b) first untunes by the last primitive level.
- **N: CONFIRMED.** F does not use N directly. Sat uses N Theorem 1.3(1) for multipliers at distance at least a fixed amount from 1, inside its hypothesis, and proves the case near 1 itself (Sat Theorem A.1, for satellite components only, which is all it needs).
- **Copies versus renormalizations: CONFIRMED.** Off the root, a level gives a simple renormalization; Lemma 4.1 excludes roots. Lemma 4.2 handles the fact that Dudko-Lyubich count all simple renormalization periods u_n while F counts levels p_j: the first p_j above u_{n-1} satisfies p_{j-1} <= u_{n-1} and u_n <= p_j, so u_n/u_{n-1} <= b.
- **Simple versus all renormalizations: CONDITIONAL** on McMullen, Theorem 8.4 (infinitely many renormalizations imply infinitely many simple ones). F invokes it where Shishikura's wider notion matters (p. 19). The same remark is needed, but not made, if Hubbard's notion in Yoccoz's theorem is the wider one. Trivial repair.

## 3. Published inputs

- **Yoccoz (Hubbard 1993): CONDITIONAL.** Original not read. Secondary sources (Schleicher; Jiang's preprint) state it as F does. Search excerpts say Hubbard treats the non-renormalizable case in detail and that the transfer to finitely many copies also follows from Schleicher's tuning result. P Proposition B.15 supplies that transfer too, so this is not a gap.
- **Dudko-Lyubich, "MLC at Feigenbaum points": CONDITIONAL, on a refereed theorem.**
  - Published: Publ. Math. IHES 143 (2026), 97-141; received December 2023, accepted November 2025.
  - Theorem A: beau bounds for every infinitely renormalizable quadratic-like map with bounded relative periods. The bound depends only on the type bound, the threshold also on the initial modulus. F quotes this correctly.
  - Theorem B: local connectivity at every Feigenbaum parameter. No restriction to pure primitive or pure satellite nests; mixed nests are covered by the statement. F case 3 needs only nests that are satellite from some level on, but F Section 5.4 needs the full mixed statement.
  - The key step (their Theorem 4.1) is a level-by-level alternative, so mixing levels is natural in the proof. I saw only part of the proof, in an HTML conversion of the arXiv version.
  - Theorem B uses Lyubich's 1997 Rigidity Theorem. As I recall it, that theorem has a secondary-limbs condition. Bounded type should satisfy it, since only finitely many limbs of bounded denominator occur. Neither paper was seen to spell this out. Not a defect of F.
  - Not conditional on a conjecture, as far as I could see. Theorem C cites Lyubich 1999; Theorem D uses Theorem C.
- **Schleicher on fibers: CONFIRMED against an HTML version.** Definitions 3.1-3.2, Propositions 3.3 and 3.5, Corollaries 3.6, 5.3 and 7.2, Theorem 6.4, and Propositions 7.4 and 7.6 say what F and P use. In particular a trivial fiber at one point gives local connectivity at that point.

## 4. From shrinking copies to MLC (pp. 10-11)

- **Shrinking to local connectivity at c: CONFIRMED.** P Proposition B.15 gives F(tau(c)) = tau(F(c)), hence the fiber lies in every level; P Lemma B.16 concludes. I read P Appendix B. It uses fiber triviality only at parabolic, hyperbolic and Misiurewicz parameters, so there is no circle. The one deep step, membership in a copy read from the rational lamination (B.11), is CONDITIONAL on Inou-Kiwi and on the existence of tuning maps (Douady-Hubbard, Haissinsky).
- **All points to M: CONFIRMED.** F uses connected, not necessarily open, neighborhoods. Having them at every point gives local connectivity.
- **Lemma 4.1 (no root, all cycles repelling): CONFIRMED.** The period argument is right: a non-repelling cycle of period l < p would have to be the beta-fixed point, which repels off the root.
- **Proposition 4.3 (all infinite nests shrink): CONFIRMED.** It uses Theorem 1.1, and Theorem 1.1 does not use it. It also follows directly from P Lemma B.3 once fibers are trivial. In case 3 Dudko-Lyubich state it independently (their 1.2).

## 5. Zero area (pp. 11-19)

| Step | Mark | Reason |
|---|---|---|
| (5.1), Lemma 5.1, Proposition 5.2 | CONFIRMED | Koebe, disjoint disks in D(0,2), local quasisymmetry. Constants check. |
| Proposition 5.3(a) | CONFIRMED | \|c - c_H\| <= (C_sat + 1)s_H; radius ratio 1/(4(C_sat + 2)). |
| Proposition 5.3(b) | CONDITIONAL | Lyubich 1999, Theorem 5.5: quasiconformal extension of the inverse tuning map of a primitive copy. The last primitive copy need not be prime. If the theorem is stated only for prime copies, composing local extensions along the word repairs it: only a neighborhood of one point off all roots is needed. |
| Verification of Lyubich's uniform bounds (p. 15) | CONFIRMED given DL Theorem A | Putting n_b letters in front of the sequence is legitimate; n_b depends only on b. |
| Horseshoe, unstable disks, uniform dilatation (pp. 15-16) | CONDITIONAL | Lyubich 1999, Lemma 8.1, Theorems 8.4 and 8.8 with (iv), for finite families that include satellite copies. NOT read. Dudko-Lyubich Theorems C and D support this use, as they assert hyperbolicity and uniform self-similarity for every bounded type. |
| Lemmas 5.5, 5.6 | CONFIRMED given the above | Openness, pullback of attracting cycles, and centers converging to c (from 4.3). |
| Bound on h'(0) (pp. 17-18) | CONFIRMED given Lyubich's topology on germs | The rescaling identity P_j(R^l g) = lambda^(1-j) P_j(g^p) is correct; so is the contradiction argument. |
| Consecutive scales, final constant (pp. 18-19) | CONFIRMED | Rechecked: Phi_{n+1} o h = Phi_n, Q = 8U/m, d_n <= L(Q) d_{n+1}, constant 1/(2 L(Q) L(A)), depending only on b. |
| Density argument | CONFIRMED | Disks in hyperbolic components miss the boundary, so c is not a density point. |
| Not infinitely renormalizable: zero area | CONDITIONAL | Shishikura, Theorem 4; proof published in Avila-Moreira. Their Theorem F says this for non-hyperbolic parameters. Their Appendix B proves the non-renormalizable recurrent case and reduces the rest to it by a remark; I saw only part of that proof. |

The disks for infinitely many primitive levels, for unbounded satellite nests and for bounded type cover every infinitely renormalizable c. No case is missing.

## 6. Consequences (pp. 19-21)

- Density of hyperbolicity, and hyperbolicity for almost every c: CONFIRMED given Theorems 1.1 and 1.2.
- No invariant line fields: CONDITIONAL on McMullen, Theorem 4.9.
- Combinatorial rigidity, landing of all parameter rays: CONFIRMED from Schleicher 7.4 and 3.5.
- Pinched-disk model: CONDITIONAL on Lyubich's book draft (unpublished). A standard fact; nothing else depends on it.
- Computability, decorations, polynomial-time Julia sets: CONDITIONAL on Hertling, Dudko's thesis, Braverman, and Dudko-Yampolsky. Not checked.
- Section 8, porosity remark: the category argument is sound, given Shishikura's dimension theorem and the dimension bound for uniformly porous sets.

None of these feeds back into Theorems 1.1 or 1.2.

## 7. Cross-citations and circularity

- **No circular dependence found.** In proofs the arrows are P -> Sat -> F, N -> Sat, P -> N (only N Corollary 10.1, which nothing else uses), P -> F.
- P mentions F, Sat and the Multibrot paper only in its introduction. N mentions F and Sat only in introductory remarks (among them the answer to the Belova-Gorbovickis question). Sat mentions F only in its introduction. I searched all cross-citation keys in all four texts.
- **Trap for readers:** the keys change meaning. [Jas26a] is P in F and in Sat, but F in P and in N. [Jas26b] is Sat in F, P and N, but N in Sat. [Jas26c] is the Multibrot paper in F and P, F in Sat, and P in N.
- The theorem numbers I followed agree in number and content: P 1.1, 1.2, 1.4, 3.3, 5.1, B.1, B.7, B.8, B.15, B.16; Sat 1.1-1.3, (1.1), 2.2(a), 2.8, 3.4, 12.1; N 1.3.
- **The Multibrot paper is not in the folder and is not needed.** It is cited only for analogues in higher degree.
- Unrefereed outside input inside P: Kahn's 2006 preprint and the 2026 preprint of Kahn, Kapiamba and Lyubich, whose arguments P adapts. This belongs to the audit of P.

## 8. Dependency list

**Theorem 1.1**
- Case 1: Yoccoz (Hubbard 1993).
- Case 2: P Corollary 1.2 <- P Theorem 1.1 (<- P Theorems 1.3, 1.4 <- Kahn 2006; Kahn-Lyubich quasi-additivity; Kahn-Kapiamba-Lyubich 2026; Lyubich 1999) and P Lemma B.16.
- Case 3: F Lemmas 4.1, 4.2; Dudko-Lyubich Theorem B <- their Theorem A and Lyubich 1997 rigidity.
- Case 4: Sat Theorem 1.1 <- Sat Theorems 1.2, 1.3; Sat Lemma 2.8; P Lemma B.16. Sat Theorem 2.1 <- N Theorem 1.3 and Sat Appendix A (which reuses lemmas of N).
- Common: tuning maps (Douady-Hubbard; Haissinsky 1998, 2000); Lyubich 1999, Section 5; Milnor 2000; McMullen 1994; P Appendix B <- Schleicher 2004, Inou-Kiwi 2012.

**Theorem 1.2**
- Theorem 1.1 (through Proposition 4.3; case 3 could cite Dudko-Lyubich 1.2 instead).
- Infinitely many primitive levels: P Theorem 1.1.
- Unbounded satellite: Sat Theorems 1.2, 1.3, Lemma 2.2(a); Lyubich 1999, Theorem 5.5.
- Bounded type: Dudko-Lyubich Theorem A; Lyubich 1999, Theorems 4.11-4.20, 8.4, 8.8, Lemmas 5.2, 8.1, 11.6.
- Other parameters: Shishikura 1995, Theorem 4 = Avila-Moreira 2005, Theorem F; McMullen 1994, Theorem 8.4.

**Corollary 1.3** <- Theorems 1.1, 1.2; Douady-Hubbard Expose XXII or Schleicher 2004.

## 9. Not checked

- The proofs of the main theorems of P, Sat and N (granted by assignment). For these I read introductions, the parts named above, and P Appendix B.
- Hubbard 1993; Lyubich 1997, 1999 and the book draft; McMullen's book; Haissinsky; Inou-Kiwi; Milnor's numbering. The HTML conversion of Lyubich 1999 is broken.
- The published text of Dudko-Lyubich. I used the journal's abstract page and an HTML conversion of an arXiv version, read in excerpt; section numbers may differ in print.
- Historical claims and computed figures in F Sections 1, 7 and 8.
- F was read in full as text. Formulas were compared with page images on pp. 9, 12, 16 and 18 of F and p. 3 of Sat.

## 10. Where to look next

1. Sat Theorems 1.2 and 1.3 and P Theorem 1.4: the claim stands or falls there.
2. For area only: Lyubich 1999, Theorem 8.8(iv), read against F p. 16, for families with satellite copies.

## Web sources

arxiv.org/abs/2309.02107 and its ar5iv version; pmihes.centre-mersenne.org/articles/10.5802/pmihes.2; ar5iv versions of math/9902155 and math/0306156; search excerpts for Yoccoz's theorem.
