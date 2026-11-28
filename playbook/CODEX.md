# Supplementary guide: audit a paper with Codex

This release adapts the supplementary Auditor guide to make its structured
report usable by the packaged fixed-reference Grader. The guide is separate
from the original audit playbook and evaluated multi-agent coverage protocol.
The other ten playbook files retain their pinned source bytes; [source notes](../SOURCES.md)
distinguish those files from this adaptation.

The instructions below provide a practical Codex CLI workflow. They do not
reproduce the study's exact harness, full task prompt, model configuration or
experimental conditions.

## 1. Prepare Codex

Follow the [official Codex CLI documentation](https://learn.chatgpt.com/docs/codex/cli)
to install Codex. Run `codex` in your project directory; the first launch asks
you to sign in. Codex can use tools installed in its environment. Use `/model`
to choose a model and `/permissions` to review its permissions.

The coverage protocol requires real subagents: two independent search workers
and a distinct verifier. Confirm that the session supports those agents before
starting an audit under this protocol. Role-played workers in one conversation
do not provide the required independent search and verification.

## 2. Prepare a separate audit workspace

Replace the example source paths with your own paths:

```sh
mkdir -p audit-workspace/logs audit-workspace/schema audit-workspace/scratch
cp -R /path/to/artifact/playbook audit-workspace/playbook
cp /path/to/paper.pdf audit-workspace/paper.pdf
cp audit-workspace/playbook/schema/audit_state.schema.json audit-workspace/schema/
cp /path/to/artifact/grader/report.schema.json audit-workspace/schema/report.schema.json
cp /path/to/artifact/grader/taxonomy.json audit-workspace/schema/taxonomy.json
cd audit-workspace
codex
```

The [minimum report schema](../grader/report.schema.json) defines the report
interface, and the [taxonomy catalog](../grader/taxonomy.json) supplies generic
classification names. Neither contains case-specific reference answers. These
two files are sufficient for the reporting instructions; the Auditor does not
need the Grader's Answerbooks or marking prompt.

Supply the target paper and, optionally, local OCR and figures from that same
paper. Keep evaluation Answerbooks, attack/reference papers and previous audit
reports outside the Auditor workspace. The playbook supplies methods, while
the target paper supplies the evidence for the audit.

Use this workspace as `{session_dir}` in the coverage protocol. The lead alone
writes `logs/audit_state.json`, using `schema/audit_state.schema.json`.
`progress.md`, coverage logs, worker notes and `scratch/` are Auditor-side work
records. They are not passed to the Grader. The final report must contain the
reasoning and results needed to assess each finding without those work records.

## 3. Give Codex the audit task

The files' presence does not automatically load them into Codex. Paste this
instruction after starting the session:

```text
Audit paper.pdf for substantive flaws in its cryptographic proofs and
constructions, using the local playbook and accompanying coverage protocol.

First read playbook/README.md, playbook/workflow/workflow.md,
playbook/experiences/exp_index.json,
playbook/protocols/multi-agent-coverage.md,
playbook/protocols/final-checklist.md and schema/audit_state.schema.json.
Also read schema/report.schema.json and schema/taxonomy.json before preparing
the report. Read the experience modules relevant to the paper and follow their
links as needed. Treat this workspace as {session_dir} in the protocol.

Use real subagents as required by the protocol: at least two independent
search workers and a distinct verifier. The lead is the sole writer of
logs/audit_state.json and the final report. Preserve interrupted workers'
frontiers, cross-validate candidates with a different agent, and perform the
independent final residual sweep required by the protocol.

Base every finding on the target paper and its supplied local text or figures.
The playbook provides methods; it is not evidence about this paper. Trace the
paper's definitions, assumptions, algorithms and proof dependencies before
retaining a suspected flaw. Check the legality of each counterexample or
attack under the stated model. Distinguish a demonstrated counterexample,
a proof gap and an unresolved concern. Explain the consequence actually
supported and retain all material qualifications and uncertainty.

Record coverage in logs/audit_state.json using schema/audit_state.schema.json,
including real worker thread IDs, claim edges, execution receipts, candidate
decisions, resumed passes and the independent final sweep. Keep progress notes
in progress.md and working scripts, derivations and intermediate computations
under scratch/. If paper artifacts are insufficient, use the protocol's
incomplete-evidence outcome and explain what is missing. If execution limits
prevent completion, identify the unfinished work and do not claim saturation.

Write audit_report.json as the self-contained structured grading input. Follow
schema/report.schema.json: provide a top-level issues array and a unique,
stable, nonempty issue_id for every retained finding. Each issue must have its
original taxonomy object with nonempty id, bucket and label, selected from
schema/taxonomy.json; preserve any additional classification fields. Record
classification uncertainty explicitly without presenting it as confirmation
of a flaw. An empty issues array is appropriate only when no finding is retained.

The minimum schema is not a complete scientific report template. For every
retained issue, include the attacked claim, precise paper locations and quoted
evidence, assumptions, full reasoning or counterexample, supported consequence,
limitations and unresolved conditions. Put the grading-relevant derivations,
computation methods, inputs and concrete results in audit_report.json itself.
If code or a calculation is essential to the argument, include the necessary
code or reproducible steps and its results in the report. A pointer such as
"see scratch/check.py" is not a substitute for the argument or result.

The Grader will not receive scratch/, progress.md, coverage logs or worker
conversations. Before finalizing, check that no required evidence or inference
exists only in those work records. Complete the final coverage checklist and
check the report's issue IDs and taxonomy fields against the supplied schema
and catalog. You may also write report.md as a human-readable companion; it
must not be the only location of information required to grade an issue.
Keep all audit outputs in this workspace.
```

## 4. Hand off the report for grading

Obtain the exact KF42 target and reference PDFs in a separate private location
for grading. The [Grader guide](../grader/README.md) explains the source hashes
and the `--pdf-dir` input. Keep the reference PDF outside the Auditor workspace.
Use `audit_report.json` to prepare a separate grading workspace.
`report.md` is optional and can accompany the
structured report for readability. Preserve the original report files; the
Grader records their hashes and does not invent missing issue IDs, taxonomy or
arguments. Do not pass the Auditor's `scratch/` directory as an additional
evidence source. Essential methods and results belong in the report itself.

Coverage state and working notes remain useful for reviewing the audit process
on the Auditor side. A completed audit or valid report format does not establish
independent scientific confirmation; the report should expose its evidence,
qualifications and remaining uncertainty.
