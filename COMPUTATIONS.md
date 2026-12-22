# Reproducing the checks

[Release checks](#whole-package-verification) · [Original report](audit/jaswal-audit.md) · [Outputs](checks/coverage.txt) · [File hashes](register/FILES.md)

The original snapshot was checked with CPython 3.12.14 and Poppler pdftotext 24.04.0. The Python programs use the standard library. The verification commands operate locally without a GitHub account. Offline rebuilding requires a populated TeX cache. All commands start at the repository root. For checks against the original manuscripts, put the five PDFs in a separate directory called `papers` or supply a different path. Keep the original Zenodo filenames or use M.pdf for F, P.pdf, S.pdf, N.pdf and U.pdf for T.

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

These controls do not change any accepted input. The new [proof review of §15](verification/i/certificates.md) checks why the whole-circle cover, degree, markings and copy identification matter. Replaying the programs tests the finite assertions, including the coverage of the parameter circles. The passage from those assertions to statements about copies requires the analytic argument. The computations trust Python integer arithmetic, standard-library operations, process execution and the file system. In this arithmetic replay Poppler is used only for the citation inventory.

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

The [current checker](checks/current.py) verifies the [submitted and retained digests](verification/notes.json) with the [later amendments](verification/corrections.json) and ensures that every baseline ID has precisely one current review group. It rejects an empty group or duplicate assignment. The navigation test covers both multiword headings used by the proofs and explicit application anchors. These checks do not inspect mathematical meaning. The [current record](verification/APPLICATIONS.md) is derived from [groups.json](verification/groups.json) and the original catalog. To update it after a deliberate evidence change, run `python3 -B checks/current.py --build`. The original catalog and editions data remain the record at intake.

## Whole-package verification

The recommended command verifies every tracked file in the tagged edition against [the manifest](checks/release.sha256), checks the registers, replays both sets of arithmetic tests, and compares the recorded outputs. Supply a directory with the [five input files](research/earlier/astra/investigations/M22/jaswal-sources.md). To include a complete typesetting check on a machine with the Tectonic packages cached, add the last flag shown below.

~~~sh
python3 -B checks/release.py --pdf-dir ../papers --rebuild
~~~

The audit used CPython 3.12.14, Git 2.39.5, Poppler 26.11.0, Pandoc 3.9 and Tectonic 0.17.0. There are no third-party Python module requirements. The PDF checks use the Poppler tools pdftotext and pdfinfo. The rebuild also uses pdftoppm. [The verifier](checks/release.py) compares the volume contents labels against each start page, checks the repository targets of links in the PDF annotations and looks for empty pages and replacement characters. It checks the shape of external URLs, not network availability. The [layout transcript](checks/print.txt) records formula counts and the stream digests from rendering all pages in order at 800 pixels on the long side.

For just the file hashes use the first command below. This also works in an extracted release without Git. A Git checkout additionally checks coverage against the tracked paths. The second command does all checks against the supplied papers and the released PDFs without regenerating the manuscript. Omitting the input directory skips the full replay. The printed output says when this happens.

~~~sh
python3 -B checks/release.py --manifest-only
python3 -B checks/release.py --pdf-dir ../papers
~~~

For a separate typesetting pass run the following from the root. The Python command checks that the standalone sources match the Markdown inputs and [design](manuscript/design.tex) with the specified Pandoc version. It leaves the sources alone. The next commands compile the released sources in a separate output directory. Tectonic needs its usual package cache, including TeX Gyre Pagella, Heros, Pagella Math and Latin Modern Mono. Remove the cache-only option on a first install if those packages must be fetched.

~~~sh
python3 -B checks/typeset.py
mkdir -p build
tectonic --untrusted -C --keep-logs --outdir build manuscript/audit.tex
tectonic --untrusted -C --keep-logs --outdir build manuscript/geometry.tex
tectonic --untrusted -C --keep-logs --outdir build manuscript/parameters.tex
~~~

Different PDF metadata can change a rebuilt byte digest. The stored PDF byte hashes identify the issued files. The rebuild test compares extracted page text, link annotations and all rendered page images in the recorded toolchain. It also rejects missing glyph reports, overfull boxes and unresolved references. A few underfull lines are typesetting diagnostics. Changes in fonts or Poppler may affect image or text comparisons and require a visual check. These comparisons and the formula counts check document production only.

For a deliberate new edition, change the tag and date in the typesetting program and the version-specific checks, regenerate the TeX with the write option, rebuild and inspect the three PDFs, then copy them to the manuscript folder. Stage just the intended release files before running the following command. It rewrites the hash list for that checkout. Do not run it to check a received edition.

~~~sh
python3 -B checks/release.py --write-manifest
~~~

The SHA-256 list excludes itself. Its identity is fixed by the tagged commit. After staging the list, rerun the whole verification, then check a clean export. The [correction data](verification/corrections.json) let the current checker reverse the edits in RI29–31 before testing the earlier digests. A duplicate and malformed entry are also tried as negative controls for the manifest reader. The software checks do not establish the correctness of the analytic argument or the translation of the mathematics into tests.
