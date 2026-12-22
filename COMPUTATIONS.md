# Reproducing the checks

[Audit](audit/jaswal-audit.md) · [Outputs](checks/coverage.txt) · [File hashes](register/FILES.md)

The snapshot was checked with CPython 3.12.14 and Poppler pdftotext 24.04.0. The Python programs use the standard library. No command here downloads data or requires a GitHub account. All commands start at the repository root. For checks against the original manuscripts, put the five PDFs in a separate directory called `papers` or supply a different path. Keep the original Zenodo filenames or use M.pdf for F, P.pdf, S.pdf, N.pdf and U.pdf for T.

## Arithmetic and analytic interpretation

```sh
python -B audit/check_jaswal.py papers
python -B audit/check_primitive.py
```

Omitting `papers` skips only the first program’s file-identity check.

| Program | What is verified | What the reader still needs |
| --- | --- | --- |
| [check_jaswal.py](audit/check_jaswal.py) | Exact rational margins, propagated tower bounds, the period-three example, finite binary word and circular-gap tests, and optionally five SHA-256 identities. [Recorded run](checks/arithmetic.txt) | Audit §§3–4 and 8 for the analytic inequalities, recurrences, general angle argument and admissibility conditions. A tied parent gap is included as a negative control. |
| [check_primitive.py](audit/check_primitive.py) | Integer disk operations in units of $10^{-80}$, isolated roots, return disks, separation, finite covers of parameter boundaries, and two witnesses beyond the tips. [Recorded run](checks/primitive.txt) | Audit §15 for Rouché’s theorem, the proper family, its straightening and the interpretation of the normalized radii. |

The latter program uses both input rows stored as decimal strings in `EXAMPLES`. The period-59 example passed with 438 boundary arcs. The period-2003 example passed with 400. The witness periods are 3009 and 96144. The lower bound on a universal constant follows from the second example. The certified upper bounds apply to only these two copies. There is no dependence on a floating-point search program for acceptance of either certificate.

## Citation register

```sh
python -B checks/register.py
python -B checks/register.py --pdf-dir papers
python -B checks/test_register.py
```

The [first program](checks/register.py) checks the original audit against [the SHA-256 manifest](checks/audit.sha256). It validates IDs, source aliases, citation groups, consumer coverage and the correspondence of the generated files to [catalog.json](register/catalog.json) and [editions.json](register/editions.json). The optional second invocation runs `pdftotext -layout -enc UTF-8` and compares the complete ordered sequence of page numbers and cited labels with the register after removing the bibliographies. It normalizes whitespace and the superscript spacing in HGG+99. A different PDF text extractor may insert different spaces or change reading order. Compare such discrepancies with the page image. [Recorded comparison](checks/coverage.txt).

The [tests](checks/test_register.py) reject a misassigned reference, an orphaned citation, a period-59 upper bound reduced to 4.40 and the center supplied as the tip. They also resolve internal Markdown links. These controls test selected failures. They do not certify mathematical correctness or external link availability.

To regenerate the derived tables and note copies after editing the two JSON inputs, use `python -B checks/register.py --build`. This overwrites the derived Markdown and TSV in `register` and the generated note files in `notes`. The audit files and the separately written guides are outside that generation step. Review the resulting diff and rerun both checks. The count and label assertions belong to the pinned five-file snapshot.

## Recheck on 22 December 2026

From the repository root, with CPython 3.12.14 and Poppler pdftotext 26.11.0, run

```sh
python3 -B checks/replay.py papers
```

The [driver](checks/replay.py) uses only the standard library, the two unchanged programs and the register comparison above. It also verifies the [historical file inventory](research/earlier/sources.json). All three transcripts matched the original bytes, including the comparison of citation labels with the PDFs. See the [new transcript](checks/replay.txt). A changed byte of a temporary copy of the first PDF failed the file check. Each of four additional invalid certificate inputs was rejected for the intended reason.

| Change | Required rejection |
| --- | --- |
| Substitute the period-59 center for its later center | Earlier return to zero |
| Use the bounded orbit of $-1$ for the first tip | The tip polynomial is nonzero |
| Shrink the second parameter radius to $10^{-45}$ | The claimed parameter disk omits the tip |
| Parse $10^{-81}$ | The input is off the $10^{-80}$ grid |

These controls do not change any accepted input. The new [proof review of §15](verification/i/certificates.md) checks why the whole-circle cover, degree, markings and copy identification matter. Replaying the programs tests the finite assertions, including the coverage of the parameter circles. The passage from those assertions to statements about copies requires the analytic argument. The computations trust Python integer arithmetic, standard-library operations, process execution and the file system. Poppler is used only for the citation inventory.
