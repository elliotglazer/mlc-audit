# Audit of Jaswal’s Mandelbrot papers

**Integrated review · 22 December 2026**
[Assessment](manuscript/assessment.md) · [Revised reading](manuscript/reading.md) · [Proof notes](verification/README.md) · [Read the original audit](audit/jaswal-audit.md) · [Download the PDF](audit/jaswal-audit.pdf) · [Source versions and hashes](https://github.com/elliotglazer/personal-research/blob/b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/astra/investigations/M22/jaswal-sources.md)

This repository records a mathematical audit of the four preprints by Manvir Jaswal dated 21 December 2026, including the constants supplement. The review covers the proposed proof of local connectivity of the Mandelbrot set, the boundary area claim, and the quantitative statements that feed them.

The [assembled assessment](manuscript/assessment.md) finds support for the conclusions with additional arguments and corrections. See [the integration checks](verification/ASSEMBLY.md) for the changes to the draft and to three proof notes. This is an AI-assisted working audit. No formal verification, independent endorsement or [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) completion is claimed.

## Theorem and convention register

[Browse by topic](register/README.md) · [Sources and editions](register/SOURCES.md) · [Citations in paper order](register/SITES.md) · [Conventions](CONVENTIONS.md) · [Findings](FINDINGS.md)

The [current application record](verification/APPLICATIONS.md) links the proof notes for each ID. The second review supplies alternative arguments for all 28 uses that had an open source qualification. The additional checks are recorded in [the proof guide](verification/README.md). The [intake register](register/README.md) links 722 individual references in 699 brackets to 323 application records. Each record states what the cited source provides, what the argument needs and how the two fit. The [earlier warnings](register/OPEN.md) remain available for comparison.

Read [scope and dependencies](PROJECT.md) for the order of proof and [the research guide](RESEARCH.md) for the eight supplementary arguments, pinned earlier notes and remaining work. The [original audit snapshot](https://github.com/elliotglazer/mlc-audit/tree/0ab63ff7f52304140afa48532ba7ef207bab1b3c) is unchanged.

## Where to start

| File | Version | Audit sections | Question |
| --- | --- | --- | --- |
| [F](https://doi.org/10.5281/zenodo.25506929) | v3 | 1–2 | How do the four cases fit together, and what is needed for the area argument? |
| [P and S](https://doi.org/10.5281/zenodo.25506930) | v3 and supplement | 3–4, 12–13 | Which bounds survive arbitrary ancestry, and what is proved about fibers? |
| [N](https://doi.org/10.5281/zenodo.25506946) | v2 | 5 | Why is the multiplier chart uniform in the period? |
| [T](https://doi.org/10.5281/zenodo.25506943) | v2 | 6–11 | Which estimates force an unbounded satellite nest to shrink? |

Section 14 reviews sources. Section 15 gives independent certificates for two primitive copies, implying that the constant in P Theorem 1.1 exceeds $4.41361689757910$. The [earlier research notes](research/earlier/README.md) can now be read here. The provenance links still point to the original private repository. The five original PDFs remain on Zenodo.

## Reproduce the finite checks

Use Python 3.8 or later, standard library only. Run from the repository root.

```sh
python audit/check_jaswal.py
python audit/check_primitive.py
```

Pass the directory containing the five original PDFs as the sole argument to `check_jaswal.py` to check their hashes as well. [Arithmetic and file identity](checks/arithmetic.txt) and [primitive certificates](checks/primitive.txt) were reproduced with CPython 3.12.14. The proofs explaining the scope of each finite test are in the audit. A successful run does not prove the analytic estimates.

[Reproduction and negative tests](COMPUTATIONS.md) · [SHA-256 of the original audit files](checks/audit.sha256) · [Citation comparison](checks/coverage.txt)
