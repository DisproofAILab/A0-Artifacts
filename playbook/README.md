# Audit playbook and coverage protocol

This directory contains the original audit playbook: its workflow,
experience index and reusable experience modules. Their contents and relative
links are preserved. The original README is reproduced below with its runtime
instructions intact.

The evaluated auditing procedure also supplied the following coverage
materials alongside that playbook:

- [Mandatory multi-agent coverage protocol](protocols/multi-agent-coverage.md).
- [Final coverage checklist item](protocols/final-checklist.md).
- [Audit-state JSON Schema](schema/audit_state.schema.json).

These three files preserve the original runtime instructions and schema.
The protocol requires two independent search subagents, a distinct verifier,
resumed search frontiers, cross-validation and an independent final sweep.
It records the lead auditor's authoritative coverage state separately from
the final report. In its path placeholders, `{session_dir}` means the current
audit session's workspace, not this artifact's storage directory.

The introduction on this page and the [supplementary Codex guide](CODEX.md)
are added documentation. The Codex guide is not part of the original audit
playbook or the evaluated protocol. Use it to prepare a workspace with the
schema at the location expected by the protocol and to load these materials
explicitly. It does not reproduce the full experimental harness.

## Original playbook README

# A0 Playbook

This playbook guides A0's cryptography and security paper audits. It is not
evidence: prove every finding from the target paper artifacts in the current
session.

## Runtime Use

Use [the workflow](workflow/workflow.md) to sequence the audit. It preserves
open-ended paper exploration while prioritizing central claim interfaces and
highest-consequence closure before lower-impact findings. Candidate closure and
audit completion are separate: after each discovery is closed or rejected, the
workflow returns to the residual paper surface and stops only after a full
post-discovery sweep yields no new independent candidate. If a discovery
interrupts a construction, game, proof, or quantitative pass, closure resumes
at the saved paper-derived frontier before the audit switches to another lens.
For each main claim, a direct material dependency edge remains untested until
the caller's actual object is explicitly substituted into the callee's
requirement; merely
reading or searching the relevant section is not coverage. Construction,
proof, and model support channels remain independent when the paper presents
them; a construction channel requires an actual acceptance or output
substitution and cannot be discharged by proof review alone.

Use [the experience index](experiences/exp_index.json) to retrieve detailed
tactics. Run [central interface invariants](experiences/central_interface_invariants/experience.md)
once while mapping the paper's main claims. Its bounded contract check executes
one security-facing algorithm family through the smallest paper-derived branch
basis needed to cover materially different modes, boundary lengths, state
phases, guards, return shapes, and next consumers. It does not take a Cartesian
product of cases: merge branches only after their executable contracts agree.
Before carrying a value to a downstream call, execute the literal dominating
control flow and intersect the handler's accepted syntax with the governing
model's adversary restrictions. Keep any natural-repair execution separate
from the printed path.
When that family exposes a public algebraic acceptor or repeated-output
relation to the adversary, honest and branch-boundary executions are not enough:
normalize the actual equations and close one paper-permitted adversarial
contrast, or identify the paper-visible binding or uniqueness argument that
rules such a contrast out.
Use
[claim closure](experiences/claim_closure/experience.md) after finding a defect
that may affect a central security game, construction, or theorem. Claim
closure checks adjacent headline obligations that reuse the same equations,
state, or transcript while requiring fresh legality and winning-condition
evidence for each retained issue. It also resolves inherited definitions,
conventions, and explicit deferrals before an apparent omission is reported,
and gives the final gate for deciding whether several correct observations are
one issue, separate issues, or only scope caveats.

Experiences are search and validation guidance, not facts about the target.
Never cite the playbook as support for a report.
