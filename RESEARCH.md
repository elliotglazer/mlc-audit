# Research guide

[Scope and dependencies](PROJECT.md) · [Cited works](register/SOURCES.md) · [Conventions](CONVENTIONS.md) · [Findings](FINDINGS.md)

## What is preserved

The [first commit](https://github.com/elliotglazer/mlc-audit/tree/0ab63ff7f52304140afa48532ba7ef207bab1b3c) preserves the Markdown and PDF versions of the written audit and its two Python programs. The [SHA-256 list](checks/audit.sha256) binds those four files to the originals. Their assessment predates the separate source register. Later notes here supplement the report without editing that earlier assessment. This snapshot records work through 22 December 2026.

The original input was [the version record in M22](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/M22/jaswal-sources.md). The [initial interface review](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/opus/reports/jaswal-interfaces.md) raised five issues. The opening of the [audit](audit/jaswal-audit.md) answers them. The first thirteen sections point to the underlying notes at revision b5736945. Section 14 reviews the [later reports](https://github.com/elliotglazer/personal-research/tree/5afd3dbaa5273eba100a90c98eaa218a3d373ed0/projects/mandelbrot/opus/reports) as of 5afd3dba. Section 15 records the lead from the [numerical study](https://github.com/elliotglazer/personal-research/blob/7aab6a1cf3f937dfbfbdf654564e92a5fc10af3a/projects/mandelbrot/opus/reports/jaswal-overlap.md) and gives an independently checkable certificate.

The [local collection of 48 records](research/earlier/README.md) preserves the available mathematical notes from those links with provenance, plus three pairs of historical programs and outputs and an additional satellite reading. The [manifest](research/earlier/sources.json) distinguishes originals, edits to links and excerpts. Read the local copies without access to the other private repository. Links there retain the earlier revision for comparison. See the [new review](verification/README.md) for the arguments now being checked and the [fresh computation log](checks/replay.txt) for reproduction against all five source PDFs. It does not copy personal correspondence, unrelated project files, attached research libraries or third-party paper PDFs. No complete release history of the original research project is claimed.

## How the review changed the argument

1. **Assembly.** Distinguish containment of a fiber in a classical copy, the stronger identity for an arbitrary simple tuning, and the later converse after MLC. The [copy saturation note](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/copy-saturation.md), [Appendix B review](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/M19/audit-jaswal-B.md) and audit §§1 and 12 give different routes, with different trust boundaries.
2. **Primitive estimate.** A bound using all sheets of the full iterate would lose exponential control. Audit §§3 and 13 retain the starting island and count using the degree of one component. Section 14 rechecks disjointness. The flag correction is recorded at [E06](FINDINGS.md#e06).
3. **Satellite estimate.** Local estimates at individual stages require separate control across arbitrarily long chains. Audit §§6–7 track the shortening step. Sections 8–11 separate the qualitative limit, summable errors, the inverse common to all labels and the final topological crossing. The older notes sometimes call this satellite paper S. S here always denotes the explicit constants supplement.
4. **Source checks.** The supplementary register tracks the exact location, needed inference and comparison. A printed theorem can have a convention error. The Beltrami equation, the phase of the critical value and the two directions of properness are concrete examples. See [E05](FINDINGS.md#e05), [E01](FINDINGS.md#e01) and [E13](FINDINGS.md#e13).
5. **Numerical examples.** Sampling led to a question about the farthest point in a primitive copy. The disk certificates test entire boundary covers in two examples, and deeper centers lie strictly farther away than the tuned tips. Section 15 explains the hybrid-class identification. The finite checks alone do not establish it.

## Supplementary arguments

These eight notes are original working arguments written for this audit. Their assumptions and limits appear in the notes themselves. The text is also stored in [catalog.json](register/catalog.json) under the corresponding ID. The register and [edition notes](register/editions.json) are newly assembled records of the checks. They are not source manuscripts.

| Note | Question | Applications |
| --- | --- | --- |
| [H1](notes/H1.md) | The twice-punctured plane | [HEM-SHARP](register/topics/05.md#hem-sharp), [HEM-LOG](register/topics/05.md#hem-log) |
| [H2](notes/H2.md) | The complex dilatation in the constants supplement | [LY-BEL](register/topics/13.md#ly-bel) |
| [H3](notes/H3.md) | Which parts of the primitive argument need Kahn I? | [KA-RECT](register/topics/14.md#ka-rect), [KA-LOC](register/topics/14.md#ka-loc), [KA-FLAG](register/topics/15.md#ka-flag) |
| [H4](notes/H4.md) | Four elementary reductions for the lecture-note citations | [M90-PCF](register/topics/17.md#m90-pcf), [M90-DIR](register/topics/17.md#m90-dir), [M90-ARC](register/topics/17.md#m90-arc) |
| [H5](notes/H5.md) | A route from P’s first-landing estimate to Julia local connectivity | [P-JLC](register/topics/25.md#p-jlc), [LB-REALM](register/topics/18.md#lb-realm) |
| [H6](notes/H6.md) | The forward exception and the quantifier over all copies | [DEC-STRONG](register/topics/20.md#dec-strong), [DOU-CODE](register/topics/20.md#dou-code) |
| [H7](notes/H7.md) | The effective consequences in F §6 | [HER-SIGNED](register/topics/20.md#her-signed), [BRA-PIXEL](register/topics/20.md#bra-pixel) |
| [H8](notes/H8.md) | The degree of the unicritical multiplier and the target curve | [MULT-D](register/topics/21.md#mult-d), [BG-GAP](register/topics/21.md#bg-gap) |

## Parallel rechecks

The [proof notes and cross-checks](verification/README.md) preserve new arguments in full. In the earlier review the difficult source attributions included the fiber theorem, rational laminations, the moving tuning family and the finite-level area exception. See the [periodic-side construction](verification/a/PERIODIC.md), [marked return argument](verification/b/Membership.md), [construction of continuous disks](verification/c/moving.md) and [finite-level reduction](verification/d/d-area.md). These are alternative justifications. The earlier references remain available for readers comparing the original routes.

The [width calculation](verification/f/width.md) and [quantitative recovery](verification/f/recovery.md) should be read before the [sensitivity study](verification/f/constants.md). The old tower check accepted three artificial underestimates. The [new computation](COMPUTATIONS.md) tests the missing comparisons. For the two certified examples, the [new identification](verification/i/certificates.md) needs uniqueness at a fixed period on just the punctured copy. For the unbounded tail, [the long chain](verification/h/h-chain.md) should be read with the [near-one estimate](verification/g/G2.md). These checks use the final fixed prefix only after the record argument.

## Work identified at intake

Start with the [open application list](register/OPEN.md). Compare the 2004 Schleicher volume, the 2000 Haïssinsky chapter, the 2012 Inou–Kiwi text, the modified Kiwi work and the 2005 Avila–Moreira printing. Read [the edition note for each work](register/SOURCES.md) before treating an accessible revision as interchangeable with the cited source. For Sch04 avoid substituting Sch00, which gives a different theorem. For IK12 the 2007 single-author draft is insufficient. The application record takes priority over coincidences of title or theorem number.

A possible shorter argument for **classical** copies uses the finite strip tests in [MIL-STRIP](register/topics/03.md#mil-strip). At fixed depth, the side hits force a bounded critical-orbit relation. The remaining issue for this approach is to check local constancy on the complement of finitely many exceptional parameters and then justify that the closed pass sets give connected neighborhoods in the ambient set. This is a direction for further review. It does not replace P B.15 in the recorded dependencies.

For a change of manuscript, retain this snapshot, assign any new citation occurrences fresh IDs and recheck the applications and downstream claims. A change in numerical input also requires regenerating the affected certificate. The [computation notes](COMPUTATIONS.md) distinguish rerunning the checks from rebuilding the inventory. The review is an author-side AI audit only. No independent signoff or measured labor data accompany this snapshot.
