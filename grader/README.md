# Fixed-reference Grader for KF42

Use this Grader to evaluate an Auditor report against one of the 42 KF42
references. Python 3.9 or newer is sufficient for preparation and validation.
The separate Production catalog has no grading references.

## Choose a case

Start with the [case status table](../datasets/test/README.md#kf42-case-status). The
2026-11-28 public-source check matched the frozen SHA-256 for both PDFs in
28 cases. In the other 14 cases, only the reference PDF has a verified public
source. All 42 Answerbooks are available for inspection and `check-reference`.

In this package, `prepare --pdf-dir` requires both PDFs to match their
frozen hashes. A missing PDF or a mismatched hash stops preparation before
the workspace is created. Bundled OCR does not replace a PDF in this
workflow. For example, P004 includes target OCR but still requires the exact
target PDF. P012 has a verified public archive for the reference PDF and still
requires the exact target PDF. Users who already have matching frozen copies
can grade these cases.

## Fetch the selected paper versions

Find the chosen case in the [paper-source manifest](../datasets/test/paper-sources.json).
Use `pdf.verified_download_url` for a verified direct download, or extract the
named member when `pdf.verified_archive` is present. The remaining `pdf.url`
values identify the publisher or archive. If
`pdf.institutional_download_watermark` is set, the hash identifies the held
copy with the institutional download footer. A fresh publisher copy can
differ even for the same edition.

Verify each PDF against `pdf.sha256`. Save it outside the candidate using
the full lowercase SHA-256 followed by `.pdf` as the filename. Two roles
with the same hash can use one file. An `.omitted.md` file points to the source
for an omitted OCR or asset. Supply the verified PDF for grading.

```sh
shasum -a 256 /path/to/downloaded-paper.pdf
```

## Prepare one report

The example uses P006, one of the cases with both PDFs verified from public
sources. Run from the candidate root with the original structured Auditor report.

```sh
python3 grader/grade.py prepare \
  --dataset datasets/test \
  --case-id paper_0a88b3fe9529ceae \
  --pdf-dir /path/to/verified-pdfs \
  --report /path/to/audit_report.json \
  --report-id my-auditor.run1 \
  --workspace /path/to/new-grading-workspace
```

The workspace must be new and outside the dataset. Add
`--report-markdown /path/to/report.md` if a companion report carries useful
reasoning. The structured report must contain an `issues` array, unique issue
IDs and each issue's original taxonomy object. The Auditor should include
grading-relevant reasoning, evidence and computation results in the report.
See the [report schema](report.schema.json) for the format.

Preparation copies the report, selected Answerbook, linked local evidence,
bundled materials and code notice, and verified PDFs. The workspace
paper-source record adds a `pdf.local_path` relative to `inputs/dataset/`.
The workspace manifest records each copied file's hash. The workspace appears
at `--workspace` once preparation succeeds. If preparation fails while building
the workspace, address the reported error and retry with the same path.
Preparation uses local files. It performs no downloads or model calls and
executes no cited code.
Keep the workspace private if it contains materials you cannot redistribute.

Open a separate Grader session in that workspace and supply `TASK.md`.
Follow [the marking prompt](prompt.md) and
[the review principles](review-principles.md). Consult the verified PDFs at
the referenced page, figure, section or statement when a bundled extract is
absent. `pdf_page` and `pdf_end_page` are one-based PDF page positions.
Historical OCR line numbers may also be present as provenance. Use the
matching source text and surrounding context in the PDF to evaluate the claim.
The PDF workflow does not reproduce the historical OCR bytes or line layout.
Keep references and attack evidence outside the original Auditor workspace.
Auditor scratch files are outside the grading handoff.

## Validate the grade

Save the result as `results/grade.json` and validate from the prepared
workspace using its frozen copy of the Grader.

```sh
python3 grader/grade.py validate --workspace .
```

The validator checks input hashes, report identity, unchanged report taxonomy,
finding/route/node coverage, applicable boundaries, route prerequisites and
weights, alternative-path arithmetic, and severity totals. The
[grade schema](output.schema.json) defines the format. Validation checks
mechanical consistency. Report how you assessed the evidence and record
unresolved scientific judgments explicitly.

The `answerbook_case_sha256` identifies the exact reference in the grading
workspace. Historical grades retain their original bindings. Preparation and
validation do not update an Answerbook or adopt a new reference decision.

## Check the package offline

From the package root, verify the full payload, including the static website,
against the [release manifest](../provenance/release-manifest.json). You can
also check a reference and run the test suite.

```sh
shasum -a 256 -c provenance/files.sha256
python3 grader/grade.py check-reference --case datasets/test/answerbook/paper_0a88b3fe9529ceae.json
python3 -B -m unittest discover -s grader -p 'test_*.py' -v
```

In a Git checkout, `python3 -B provenance/release_inventory.py --check` also
checks that the inventory covers the Git release tree.

The tests cover the scoring contract, local PDF preparation and the legacy
`historical-training` profile used with separately supplied data. See
[Grader provenance](source-provenance.json) for the validator and prompt
sources. The study's provider and model settings, sampling parameters,
budgets and original harness are outside this package.
