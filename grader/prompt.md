# Grade one report against a frozen Answerbook

Read `manifest.json`, the case named by `case`, the original structured report named by `report`, any original `report_markdown`, the selected `paper_sources`, and `grader/review-principles.md`. Read the case's scientific evidence and linked files. Produce one `results/grade.json` conforming to `grader/output.schema.json`.

This is fixed-reference evaluation. Keep all inputs, route membership, scientific boundaries, taxonomy assignments, severities, weights, prerequisites and alternative paths unchanged. Do not adopt a new finding, revise a reference decision, or change the Answerbook. A supported finding outside the frozen inventory earns no independent route credit: explain its scope as supported noncredit. A material reference conflict or genuinely unresolved credit decision stays pending with a precise question; do not settle it by editing the reference. Record proposed future reference review separately in the rationale or pending questions.

## Interpret the evidence

Judge the exact scoped claim against the paper's definitions, surrounding text and evidence. `audited_paper` is the target being assessed. `reference_paper`, when supplied, is the attack or supporting reference. The selected paper-source record gives each title, public PDF link, PDF SHA-256, bundled material paths and any verified `pdf.local_path`. All of these file paths are relative to `inputs/dataset/`. Relative links inside the case or evidence files resolve from the containing file.

For a source pointer whose extract was withheld from the public package, inspect the role's verified local PDF at the cited page, figure, section or statement. The fields `pdf_page` and `pdf_end_page` give one-based physical page positions. Historical OCR line numbers identify a prior transcript. Use the corresponding PDF text and its surroundings as evidence and make any unresolved locator explicit. If you use an additional PDF obtained from a source URL, verify the recorded SHA-256 first. Record which material you inspected and any unavailable or mismatched evidence.

For an attack, map honest operations, adversarial permissions, corruption timing, freshness, parameters, resources and the success event to the exact promised experiment. Availability of a protocol operation does not promise security after that operation. An author's later interpretation requires support in the source. Separate a supported observation from an exaggerated conclusion.

Preserve every issue's complete source `taxonomy` object unchanged, including outlier fields, even for rejected or noncredit findings. Reviewed route taxonomy is a different object. The `reviewed` profile requires its canonical label, bucket and severity. The internal `historical-training` profile retains the historical route taxonomy and severity without inventing reviewed labels.

Do not supply report credit for an argument missing from this report just because the Answerbook or another report supplies it. Reviewer-added reasoning may help establish correctness; identify it separately from report-original evidence. A narrow complete refutation need not prove a different, stronger failure. A precise proof-gap observation must not receive the credit reserved for a completed refutation. Ease of repair and taxonomy severity do not decide correctness.

## Keep correctness and credit separate

Split mixed findings into scoped claims. Preserve every source issue, with at least one claim and a reasoned disposition.

- `correctness: supported`: the scoped observation is established. Use `credit: accepted` or `partial` only for reasoning supporting a frozen route. Use `supported_noncredit` for true observations without independent route credit and explain why.
- `correctness: false_positive`, `credit: none`: the scoped claim is confirmed incorrect. Missing evidence alone does not prove this.
- `correctness: uncertain`, `credit: none`: after trying to resolve the question, available evidence still does not confirm or refute the claim. Explain what was checked and the remaining uncertainty. This is a reviewed scientific outcome, distinct from unfinished review.
- `correctness: pending` or `credit: pending`: a review or credit decision is unfinished. Supply a non-null `pending_question`; keep affected route scores and final severity totals null.

Use a current `decision_boundaries` entry only when its precise claim and applicability match. Its `false_positive` or `supported_noncredit` outcome must agree with the claim. Preserve reconsideration conditions. A legacy `false_positive_boundaries` entry does not supply a trustworthy correctness label merely from its container name; read its actual scope and rationale.

For an established false positive, optionally state its primary cause: `ocr_transcription_error` only after checking the original target PDF; `source_misreading` for contradiction by the actual text; `mathematical_error` for a demonstrated algebraic, arithmetic or logical error; `model_or_scope_mismatch` for a claim outside the promised game, assumptions or scope. Reuse a matching current boundary's recorded reason exactly. Do not assign reasons by keyword. Every settled correctness judgment needs concrete evidence with a source and locator.

## Score the frozen routes

Account for every accepted route and every node, including routes the report never mentions. Use `not_reported` with every node scored zero and no supporting issues for an unreported route. Keep route support consistent with claims that receive accepted or partial credit.

For every node, apply its descriptions, full-credit requirements and partial-credit guidance. A passed node earns its exact weight; partial credit lies strictly between zero and that weight; failed or blocked nodes earn zero; pending nodes have null scores. Explain the evidence and why that amount is justified.

Apply prerequisites within each complete declared alternative path. A zero prerequisite blocks its descendants on that path, including transitive dependencies. A shared node can be supported through another path, but cannot carry credit past a failed prerequisite on the first path. Normalize each path by the sum of its own node weights, then use the maximum normalized score. One declared path is valid. Without declared alternatives, the full node set is the single path. Never combine fragments across paths or count the same route twice.

Sum distinct route scores separately for `critical`, `medium` and `low`. False positives and supported noncredit claims supply no independent positive credit and do not subtract other valid credit. An empty accepted-route list has zero route totals when all finding dispositions are settled; it does not certify the target paper free of flaws. Unresolved work requires `review_status: in_progress` and null final totals, even if some route scores are known.

## Write and verify the result

Use the exact `case_id`, `report_id`, `report_sha256`, `answerbook_case_sha256` and `answerbook_commit` values from `manifest.json`. The prepared clean case has `answerbook_commit: null`; the case SHA-256 binds its exact bytes. Historical grades retain their original hashes and are separate records.

Write only the grade and optional explanatory results. Run `python3 grader/grade.py validate --workspace .` from the workspace. Resolve structural, coverage, identity and arithmetic errors in the grade. Never change an input to make validation pass. A successful validator establishes mechanical consistency; the evidence and scientific judgment still require review. Report whether the result is complete or remains in progress.
