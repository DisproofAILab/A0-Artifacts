# Sources and scope

## KF42

The 42 cases and 212 routes come from the aligned Test reference at
`6c5cfc76071a3cfc501fd7f74177c732690d6bf3`. The
[case hash map](provenance/case-hash-map.json) binds each released Answerbook
to its previous candidate and historical reference. Historical grades remain
bound to their original inputs. Scientific locator and quotation edits produce
new candidate case hashes.

The [paper-source manifest](datasets/test/paper-sources.json) records 84
paper roles and their frozen PDF SHA-256 values. A verified source is either
a direct download or a named member of a public archive. Other URLs can serve
a later revision or direct the reader to a publication page. Seven target
records carry `institutional_download_watermark: true`. Each of those PDF
records has a publisher link and the hash of the held watermarked copy. A
fresh download of the same edition can have a different hash.

The Grader verifies the supplied PDFs against the frozen hashes before
preparing the private workspace. Bundled OCR captures an earlier extraction
and may contain transcription or layout errors. The case-local evidence
preserves the source locators for excerpts omitted from this package.

[Third-party notices](NOTICE.md) and the
[material inventory](provenance/third-party-materials.json) identify the
specific included OCR, crops and code and their applicable terms.
OCR line numbers refer to the research transcript. Added `pdf_page` and
`pdf_end_page` fields use the one-based physical pages identified by that
transcript's page markers. Use any recorded page, section, figure, or named premise
when consulting the PDF. Some citations name the source without a PDF page.

## Production

The [paper ID list](datasets/production/paper-sources.json) and
[redacted index](datasets/production/redacted-index/data/catalog.json)
use opaque IDs for Production papers. Issue entries record priority,
taxonomy, discovery flags, review and disclosure states, and fingerprints
of hidden details. Those fields do not determine a grading result.
Production and KF42 use separate paper ID namespaces.

## Evaluation scope

The [Auditor guide](playbook/CODEX.md) and [Grader guide](grader/README.md)
describe the independent handoff workspaces. The public candidate supports
private PDF-based preparation and offline validation of a completed grade.
It does not recreate identical historical OCR or generate a grade. Study
runtime settings and exact historical experimental inputs remain separate.
A validated score certifies the structural checks and arithmetic of the
supplied judgments. It does not certify their scientific correctness.
