# How to read the audit

[Assessment](assessment.md) · [Fifteen-section reading](reading.md) · [Claims](../PROJECT.md) · [Application record](../verification/APPLICATIONS.md) · [Findings](../FINDINGS.md) · [Release](../RELEASE.md)

Start with the finding and proof order on the first numbered page of Volume I. Its [claim guide](assessment.md#reading-guide-by-claim) pairs each result with the sections that examine it and the chapters containing the supporting arguments. The contents pages jump to chapters. A link just above a chapter title opens its underlying note at this private version.

| Volume | Contents | Files | Pages including front matter |
| --- | --- | --- | ---: |
| I | Assessment, claim guide, detailed reading, two numerical examples and comparison notes | [PDF](audit.pdf) · [TeX](audit.tex) | 76 |
| II | Single-copy straightening, composition, laminations, fibers, primitive estimates and Julia sets | [PDF](geometry.pdf) · [TeX](geometry.tex) | 189 |
| III | Multipliers, satellite estimates, bounded type, area and consequences | [PDF](parameters.pdf) · [TeX](parameters.tex) | 157 |

## Short routes through the argument

* **Whole copies before shrinking.** Read I §§1 and 12. Then check II.05–08 and II.30 for the individual coordinate, II.10–13 for composition, II.14–19 for the full rational criterion and II.17 §5 for open neighborhoods. The shorter II.20 applies to classical towers. II.31 explains precisely when the global converse enters.
* **Primitive bounds.** I §§3–4, 13 and 14 separate amplification, analytic identification and the explicit constants. II.21–26 give the width and recovery proofs. II.32 explains the two uses of the finite records. II.27–28 handle the dynamical statements. The finite lower bound for the radius constant has a separate proof in I §15 and note J3.
* **Unbounded satellites.** I §§5–11 and 14 link to III.01–12. Check the proper projection, the near-one first variation and the parent denominator in III.04, III.26 and III.25. The last step in III.11 crosses a continuum. It requires no arc inside the target copy.
* **Bounded periods and measure.** Read I §2 with III.13–18, III.23 and III.24. The bounded case uses a theorem at the original polynomial. The all-scale disk conclusion has additional uniformity requirements. For the finite-level measure exception follow the proof on the original parameter plane before using any transfer chart. III.19–22 and III.27 treat the consequences separately.

## Conventions and provenance

Plain section numbers 1–15 denote the detailed reading. In the assessment its six internal sections are local. F, P, S, N and T refer to the [five fixed manuscripts](../register/FILES.md). The Roman volume numbers and decimal chapter labels are independent of the [review letters](../verification/README.md), [claim IDs](../verification/APPLICATIONS.md) and native lemma numbers of individual notes. Different notes use different letters for local variables. Keep the normalization of each note when following its calculations.

The original [audit and verdict](../audit/jaswal-audit.md) and [intake decisions](../register/README.md) are historical. The present text incorporates the [reviewed changes](../verification/ASSEMBLY.md). If an earlier note refers to the use of a general theorem that has since been replaced, the assessment and the current application record specify the proof now relied upon. The detailed proofs in the other two volumes supplement the summary in Volume I. The digital record also includes source edition sheets, objections, cross-checks and earlier working notes. Independent in a note’s title describes a different computation or line of argument inside the author’s review.

The [typesetting program](../checks/typeset.py) lists the sources in chapter order and generates each TeX file from [the shared design](design.tex) and those texts. It checks counts of inline and display formulas at conversion. The printed edition abbreviates long visible file fingerprints, links to full digest tables, and leaves duplicated application tables and executable code in the complete notes. In particular consult [the original constant calculations](../verification/f/constants.md) and [the edition and application table](../verification/e/sources.md). Long displays may be split or fitted to the page. Two section headings use descriptive words for symbols. The link to the earlier Appendix B review opens its [archived copy](../research/earlier/astra/investigations/M19/audit-jaswal-B.md). Historical GitHub links retain their own revision. All three TeX files are standalone once the indicated TeX packages and fonts are available.

For version checks, source PDF names, commands, negative controls and limitations of the numerical evidence see [Reproducing the checks](../COMPUTATIONS.md). The [research guide](../RESEARCH.md) identifies original notes, edits and redistributable extracts.
