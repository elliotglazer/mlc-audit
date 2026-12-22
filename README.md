# Audit of Jaswal’s Mandelbrot papers

**22 December 2026 · Private edition 1.0.0 · [Release record](RELEASE.md)**

[Read the assessment](manuscript/assessment.md) · [Find a claim](manuscript/assessment.md#reading-guide-by-claim) · [What needed correction](FINDINGS.md#which-errors-were-in-the-original-papers) · [Proof notes](verification/README.md) · [Findings](FINDINGS.md) · [Research handoff](RESEARCH.md)

**Finding.** With the corrections and additional arguments recorded here, the audit found no unresolved mathematical gap in the route to local connectivity of the Mandelbrot set, zero planar area of its boundary and the associated bounds in the [specified versions](PROJECT.md). In particular, the bounded-type estimate gives a disk in a hyperbolic component at every sufficiently small radius. Its radius fraction is uniform at a fixed combinatorial bound. The starting scale may depend on the parameter.

This finding concerns the five files below with the proof supplements in this repository. Some statements needed additional hypotheses or a replacement proof. The [assembly record](verification/ASSEMBLY.md) also identifies errors corrected in the audit itself. The status is **Protocol_A tracked author verification** of this mathematical audit. Eight parallel AI readers and a coordinating review supplied the checks. This work has no independent human endorsement or formal proof certificate. It makes no claim of acceptance by the mathematical community.

## Manuscript

| Volume | What to read | Files |
| --- | --- | --- |
| I | The audit and its conclusions, including the order of proof and the two finite examples | [PDF](manuscript/audit.pdf) · [TeX](manuscript/audit.tex) |
| II | Tuning, fibers, primitive geometry, explicit bounds and Julia sets | [PDF](manuscript/geometry.pdf) · [TeX](manuscript/geometry.tex) |
| III | Multiplier charts, satellite estimates, bounded type, boundary area and consequences | [PDF](manuscript/parameters.pdf) · [TeX](manuscript/parameters.tex) |

[Reading guide](manuscript/README.md) · [Detailed reading in Markdown](manuscript/reading.md) · [Proof order](PROJECT.md) · [Conventions](CONVENTIONS.md)

## Evidence

The [current register](verification/APPLICATIONS.md) records 323 applications in 80 groups. The [intake register](register/README.md) preserves the original 722 references in 699 brackets. Each of the [28 applications with a source qualification at intake](register/OPEN.md) has a direct justification for the required use. Several historical edition comparisons remain open. The added arguments avoid relying on agreement with those inaccessible editions. For the specific versions consulted see [sources](register/SOURCES.md), [fingerprints](register/FILES.md) and the edition notes in the [proof guide](verification/README.md).

The [original report](audit/jaswal-audit.md) and [original PDF](audit/jaswal-audit.pdf) preserve the earlier conditional assessment. Use the current volumes for the verdict. The [cumulative handoff](RESEARCH.md) links the intermediate revisions, [earlier mathematical notes](research/earlier/README.md), objections and repairs.

## Files examined

| Manuscript by Manvir Jaswal | Version | Sections of the detailed reading |
| --- | --- | --- |
| [F · The Mandelbrot set is locally connected](https://doi.org/10.5281/zenodo.25506929) | v3 | 1–2 |
| [P · The size of primitive copies of the Mandelbrot set and local connectivity](https://doi.org/10.5281/zenodo.25506930) | v3 | 3, 12–13 |
| [S · Explicit constants](https://zenodo.org/api/records/25506930/files/jaswal-mandelbrot-primitive-copies-constants.pdf/content) | Supplement to P v3 | 4 |
| [N · Nearly neutral cycles of unicritical polynomials](https://doi.org/10.5281/zenodo.25506946) | v2 | 5 |
| [T · Local connectivity of the Mandelbrot set at satellite parameters with unbounded denominators](https://doi.org/10.5281/zenodo.25506943) | v2 | 6–11 |

Section 14 checks additional sources and estimates. Section 15 establishes the separate strict lower bound $C>4.41361689757910$ for the universal radius constant of P 1.1. The [analytic identification](verification/i/certificates.md) is needed in addition to the integer calculations.

## Reproduce the audit checks

From the repository root run the following commands. The second needs the five original PDFs in a separate directory, in this example a sibling directory named papers. See the [reproduction guide](COMPUTATIONS.md) for input names, tool versions, rebuilding the volumes and negative controls.

~~~sh
python3 -B checks/release.py --manifest-only
python3 -B checks/release.py --pdf-dir ../papers
~~~

The finite tests check the certificates, arithmetic, file identities and coverage. The analytic proofs and source applications are reviewed in the manuscript and linked notes.
