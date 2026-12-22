# Private release 1.0.0

**Tag [audit-v1.0.0](https://github.com/elliotglazer/mlc-audit/tree/audit-v1.0.0) · 22 December 2026 · [Protocol_A tracked author verification](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md)**

This first tagged edition covers a paper-level mathematical audit of the [five pinned files](research/earlier/astra/investigations/M22/jaswal-sources.md), including the quantitative and application claims in [the project brief](PROJECT.md). The [manuscript](manuscript/README.md) includes the three TeX sources and the corresponding PDFs. The release and [cumulative handoff](RESEARCH.md) share the same private visibility.

## Verdict and review boundary

The author review found support for the announced conclusions at the stated scope **with** the supplied additions. This includes F 1.1–1.3, the scale distinction in F 1.2, the associated P, S, N and T inputs and the consequences specified in the brief. The two certified examples and the strict lower bound for the constant in P are additional work of the audit. See [the finding and proof order](manuscript/assessment.md) and [the claim guide](manuscript/assessment.md#reading-guide-by-claim).

The fixed manuscripts are the subject of the assessment. They are not imported as published theorems. An application requiring unavailable or insufficient outside material has a restricted argument here or is excluded from the dependency chain as a historical comparison. No unresolved mathematical premise or source comparison is known to be required for the audited route. Some original attributions remain unconfirmed. In particular see the [fiber](verification/a/FIB-SOURCES.md), [lamination](verification/b/Applications.md), [classical tuning](verification/c/editions.md), [measure and model](verification/d/d-sources.md) and [multiplier](verification/g/G4.md) edition checks. The review does not certify unneeded generalizations or the completeness of any literature survey.

Eight parallel AI-assisted readings tested assigned applications, checked selected arguments across assignments and compared the integrated manuscript to the proof notes. The coordinating review assembled the proof, checked the implications and addressed objections. All of this is on the author side. No independent human expert signoff or formal verification is represented. An assessment of a proposed proof can contain mathematical errors.

## What was checked after the last repairs

| Claim or risk | Last check |
| --- | --- |
| Coherence of the global proof | [The four cases](manuscript/reading.md) and [global converse](verification/final/d.md) keep the parameter theorem before global triviality of fibers and the density consequence. |
| Individual copy, simple tuning and parameter estimates | [Single-copy degree](verification/final/c.md), [rational criterion](verification/b/Membership.md) and [recovery](verification/final/g.md) distinguish period, label and center. |
| Quantitative satellite statements | [The first variation](verification/final/f.md), [corrected uniform estimate](verification/final/e.md) and [crossing argument](verification/h/h-chain.md) retain the nonzero multiplier, the two record tests and the choice of a common inverse. |
| Bounded type and area | [The last annulus](verification/final/h.md), [uniform disks](verification/e/bounded.md) and [finite levels](verification/final/b.md) check the two different widths, the pointwise starting scale and both alternatives of the area input. |
| Further conclusions and examples | [Decoration proof](verification/final/a.md), [model](verification/d/d-model.md), [effective claims](verification/d/d-consequences.md) and [whole-copy certificates](verification/i/certificates.md) check the exceptions, representation and scope. |

The [findings ledger](FINDINGS.md) links the earlier reports, the [integration corrections](verification/ASSEMBLY.md) and the three [reversible amendments](verification/corrections.json). Older observations and hashes retain their original dates and scope. The [application register](verification/APPLICATIONS.md) records 154 direct applications or replacements, 60 published applications, 42 internal uses and 67 contextual comparisons. The 28 earlier W entries are included in the direct count. These numbers describe the inventory, not a measure of mathematical confidence.

## Release inputs and verification

The [file manifest](checks/release.sha256) binds the repository tree apart from its own file. The tag identifies the commit containing that list. The [reproduction guide](COMPUTATIONS.md) describes all essential inputs, outputs, tools and limitations. The complete local verification from the root, using a directory of the five originals and the populated TeX cache, is

~~~sh
python3 -B checks/release.py --pdf-dir ../papers --rebuild
~~~

The [replay](checks/replay.txt) reproduced the original transcripts against the five inputs. The [product checks](checks/majorants.txt) include the negative controls for the tower majorants. The [print record](checks/print.txt) identifies the typeset formula counts and the combined rendering for each volume. The checks operate on exact inputs and compare the integrity and reproducibility of the files. Mathematical correctness rests on the arguments.

For an objection, preserve this tag and cite the paper, theorem, application ID and affected proof passage. Record any new counterexample and rerun the affected comparisons and downstream checks before issuing a new edition.
