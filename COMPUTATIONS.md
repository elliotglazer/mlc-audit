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

## Tower comparison and sensitivity

```sh
python3 -B checks/majorants.py
```

The [2026-12-22 sensitivity study](verification/f/constants.md) records an important limitation of the original tower routine. It propagates already assumed upper bounds and checks their size. Three synthetic underestimates still pass. They change $32/c_0$ to $1/c_0$, replace $Q^{100}$ by $Q$ in the comparison for $Z$, or drop the factor $1/s$ in the first comparison using it. These variants were never used in an accepted calculation.

The [additional checker](checks/majorants.py) reads the original declarations as data and compares them with a separate list of rational bounds transcribed from S (S3.1), (S4.1), (S4.4), (S5.1), (S7.2), (S8.1) and p. 24. It checks the numbers of binary logarithms, ordering, coefficient sums and exponents. For variables at least one, the sum of nonnegative monomials is bounded above by the sum of their coefficients times a monomial whose exponent in each variable is at least the largest corresponding exponent. The comparison also verifies the size budget and all 22 tower indices. In the height calculation a fixed coefficient less than $2^{100}$ costs at most one additional factor of the largest tower input, which is at least $T_1$.

All three synthetic underestimates and three further invalid inputs were rejected in the [CPython 3.12.14 run](checks/majorants.txt). The mathematical derivation in the sensitivity study is still essential. In particular, the script cannot check that its own formulas correctly translate the paper. It uses exact integer and rational arithmetic and evaluates no giant exponential.

## Application crosswalk

```sh
python3 -B checks/current.py
python3 -B checks/test_register.py
```

The [current checker](checks/current.py) verifies the [submitted and retained digests](verification/notes.json) and ensures that every baseline ID has precisely one current review group. It rejects an empty group or duplicate assignment. The navigation test covers both multiword headings used by the proofs and explicit application anchors. These checks do not inspect mathematical meaning. The [current record](verification/APPLICATIONS.md) is derived from [groups.json](verification/groups.json) and the original catalog. To update it after a deliberate evidence change, run `python3 -B checks/current.py --build`. The original catalog and editions data remain the record at intake.
