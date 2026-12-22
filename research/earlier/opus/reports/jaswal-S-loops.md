> Status: one AI reading of sections 3 to 13 of the Jaswal satellite preprint (v2), from extracted text and not page images. No error found; CONDITIONAL on its Theorem 2.1. Not peer review.

# Referee notes: Jaswal, satellite preprint, Sections 3-13 (Theorem 1.2)

## Verdict
**I found no error in Sections 3-13.** Presuming one, I attacked every point on the list; each closes.
Theorem 1.2 follows from these sections **conditional on Theorem 2.1** (multiplier chart extends a
uniform distance past the unit circle; p. 9). That rests on the author's other unrefereed preprint
[Jas26b, Thm 1.3] and on Proposition A.3 (pp. 134-150). I checked neither.
This is a one-pass referee reading, not a certification. "CONFIRMED" = I redid the argument, taking
earlier cited lemmas and standard theorems as given. "NO ERROR FOUND" = I read it closely and followed
it, but did not rederive every estimate.

## Points asked about

1. **Lemma 3.4 (pp. 16-18): CONFIRMED.** Backward invariance of the removed set is not used.
   Needed only: F: F^-1(Y) -> Y is a covering (all critical values of F lie outside Y) and F(K)=K.
   - q lifts to q1 with F q1 = q; both omit K, so u = log|phi^-1 q| and u1 = log|phi^-1 q1| are positive
     harmonic on the strip, zero on the K-side.
   - Their vertical means are exactly x and x/2 (periods 2 pi i and 4 pi i, each one turn).
   - Points at most 4 pi apart on Re s = min(1,h/2) are C(1+L) apart, so Harnack plus the maximum principle
     gives both normal derivatives up to exp(C(1+L)). |A'| is their quotient, on the WHOLE circle, so the
     ray cycle needs no separate control. No iterate, contraction or invariant metric is involved.
2. **Lemmas 3.5, 3.6, Prop 3.7, Prop 3.8 = (1.1) (pp. 18-20): CONFIRMED.** |nu|^2 <= 2 log|lambda| log D,
   log D <= Cmp(1+L), p log|lambda| <= |nu| give |nu| <= Cm(1+L). The parent version (m = k) is the same line.
   The p rays do have p different directions (order argument). Prop 3.1: CONDITIONAL on standard tuning and
   orbit-portrait theorems.
3. **Lemma 9.4 (pp. 40-44): CONFIRMED**, given (8.1) and Lemmas 6.9, 9.3.
   - Overlap: if two pulled-back neighborhoods meet, comparing arguments along kappa and F(kappa) forces the
     internal angle to be near 0; then the connecting path is homotopic to its F-image, so its lifted end is a
     fixed point of the contraction I, i.e. 0. Hence same vertex and identical lifts.
   - Multiplicity: the ends then lie in balls B(u_i,Lambda) with a common point, so their directions lie in an arc
     of length 1/k; ends of lifted arms are 1/(Ck)-separated, so at most C indices. The total area is therefore
     at most C * 2 pi (n-1).
   - Inequality (9.3) (distance^2 <= C * area * length) checked, both slice cases.
   - "Path already ends near the origin" is the negation of the standing assumption; there (9.2) holds at once.
   - It yields only ONE good basin; Prop 9.5(a) spreads it by the n forward images and inverse lifts. CONFIRMED.
4. **Repetition l -> C(L + sqrt l), L = log(10p) (Prop 9.5(b), p. 44; Prop 10.7, p. 50): CONFIRMED** given
   Lemma 10.1. Homotopy classes are kept exactly (homotopies lift). Depth lost is O(log K) turns per repetition,
   geometric in total, <= C(L + log x) < L^2/2. Along the nest nothing accumulates: the parent's bound is used at
   depth L^2 parent-turns = L^2/k turns of H, costs a power of p once, and is brought back to the same D*L.
5. **Lemma 10.1 (pp. 45-50, passage through the root): NO ERROR FOUND, not fully rederived.** Checked: marks
   z_0..z_n and the ray point stay distinct through the root (Lemma 4.1); number of motion steps is
   O(log(k+d/n_-)); positions of marks and cut in Lemma 10.4(a); change of marks at s = -s0 costs a power of k; the
   period-dependent s_2 does not enter constants. Read only: continuity of the path at s = 0 (Lemmas 10.2, 10.3).
6. **Section 6, log k + O(1) (Lemmas 6.1-6.9, pp. 28-33): CONFIRMED** except 6.9(c), NO ERROR FOUND.
   Upper bound from Julia's inequality with angular derivative <= 2; lower bound from the area count (6.7).
7. **Section 7 (pp. 33-37): CONFIRMED.** Path to mu has hyperbolic length O(1+loglog(1/delta)), hence O(log L)
   steps; scale grows by a factor CL per step, total exp(C(log L)^2) <= B^C.
8. **Section 8, delay (pp. 37-39): CONFIRMED** given Lemma 5.3. tau <= (3/4) tau_parent + C log L.
9. **Lemma 11.1-11.5, Prop 11.6 (curve round the piece, pp. 51-57): CONFIRMED.** For pairs in the critical-value
   basin the log(2k) loss of (9.4) is really absent (no passage of phase 0). C19 is independent of C18, so
   2^h beats exp(2 rho*). Length is counted on a net of <= B^C points, not on the 2^l boundary points.
10. **Section 12 (pp. 57-62): CONFIRMED**, except the bookkeeping of turns in Lemma 12.4: NO ERROR FOUND.
    - Lemma 12.2: area/crossing argument checked.
    - Escaping parameters occur only inside the last motion disk; marks and rays there are separated by height
      down to the captured arcs and by the capturing domain below. The final parameter lies in M.
    - Number of steps O(log N), N = a power of B_delta, so dilatation <= B_delta^C.
    - N is chosen after an exponent C21 that does not depend on N: no circularity.
    - K cannot leak out through landing points: the two rays at alpha define the same direction outside K because the
      circle map has a single fixed point; the detours lift to the preimages.
    - Points where |mu - zeta| is not small are never claimed; Prop 12.1 is only for |mu - zeta| < B_delta^{-C*}.
11. **Section 13 (pp. 62-64): CONFIRMED; not circular.** On the component Q of {|mu - zeta| <= r/2} containing the
    root, r = p^{-1/4}, the bounds improve this to < r/4; a connected copy then cannot leave. Case |t| >= p^-b uses
    H, delta = p^-b. Case |t| < p^-b: since theta < b, the hypothesis forces k < p^theta, and the parent is used with
    delta = 1/k (or L^- = 0 for the cardioid). The two cases exhaust the hypothesis. Exponents check
    (p^{-9/10}, p^{-14/15}).

## Other inputs
- Lemma 4.1, Cor 4.2 (pp. 20-22): CONFIRMED given Theorem 2.1. Their source, Lemmas A.5, A.6 and Cor A.7
  (pp. 151-154), CONFIRMED: area argument, including the escaping case.
- Lemma 5.1, 5.2 (pp. 22-25): CONDITIONAL on standard results (Milnor, Slodkowski).
- Lemma 5.3 (pp. 25-27): CONDITIONAL on Theorem 2.1; argument followed and formulas checked, NO ERROR FOUND.
  The constant c_V comes from compactness, so theta and p_0 are not explicit.
- Theorem 2.1 / A.1: UNRESOLVED by me. The deduction on p. 156 from Props A.3, A.8, A.9 reads correctly as far
  as I followed it.
- WRONG: none. REPAIRABLE: none that needs a repair.

## Numerical test (own code, double precision, at centers)
L estimated by random walks in the cyclic covering (probability of not returning to K in the loop's class, divided
by the mean exterior potential). K was replaced by the closed critical-value basin, which can only lower L.
1500-3000 walks (400 for the last word); expect errors of some 5-10%, and more for the last word.

| word | period | L (approx.) |
|---|---|---|
| 1/3 | 3 | 6.3 |
| 1/10 | 10 | 10.7 |
| 1/30 | 30 | 11.4 |
| 1/100 | 100 | 12.9 |
| 1/3,1/4 | 12 | 8.4 |
| 1/3,1/4,1/5 | 60 | 9.7 |
| 1/3,1/4,1/5,1/6 | 360 | 10.1 |
| 1/3,1/10 | 30 | 11.9 |
| 1/10,1/3 | 30 | 7.4 |
| 1/10,1/10 | 100 | 11.6 |
| 1/2,1/30 | 60 | 12.9 |
| 1/2,1/30,1/31 | 1860 | 10.7 |

L does not follow the period; growth is slow, at most logarithmic-looking in the last denominator. Also, at these
centers, Z(0) of Lemma 5.3 lay near 1 (real part 0.85 to 1.02, imaginary part below 0.07 in modulus) and |A| sigma_0
of Lemma 6.1 lay in 1.46-1.99 (claimed < 128). All consistent with the text; this proves nothing asymptotic. One
attempted word, 1/2 five times, failed in the root-following code and was not tested.

## Single weakest step
Inside Sections 3-13: **Lemma 10.1**, the passage of a pair's homotopy class from the parent's center through the
parabolic root (pp. 45-50). Many topological choices, terse proof, and every later bound depends on it.
Outside them: **Theorem 2.1**, above all Proposition A.3 and [Jas26b, Thm 1.3]. If the uniform radius fails, Theorem 1.2
fails as proved. That is where a further referee should go first.

## Not checked
Pages 134-150; the companion preprints; Section 14 onward (Theorem 1.3, Theorem 1.1); cited classical theorems;
explicit constants; the pair lengths of Sections 9-11 numerically; L away from centers. I read a text extraction, not
page images (no renderer was available), so a misprint visible only in the typeset formulas could have escaped me.
