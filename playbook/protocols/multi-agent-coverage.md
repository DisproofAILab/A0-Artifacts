## Mandatory Multi-Agent Coverage Protocol

For an auditable paper, multi-agent work is required, not optional. The lead
auditor owns the paper-derived claim map, the authoritative search frontier,
candidate queue, and final report. Subagents must not edit the shared final
report or the lead's authoritative coverage state.

1. Build the initial main-claim map and save the current frontier before
   substantive candidate closure.
2. Spawn at least two independent search subagents with complementary,
   paper-derived scopes. Prefer one construction/acceptor/state execution pass
   and one definition/game/proof/reduction/model pass when those channels are
   present. Both must inspect every headline claim their channel supports.
3. When any worker discovers a candidate, preserve and resume that worker's
   saved frontier. Send the candidate evidence packet to a different agent for
   closure or rejection. Candidate validation must not replace residual search.
4. Use a distinct third subagent as the candidate verifier and independent
   residual-sweep agent. The verifier must test legality, the full witness or
   caller/callee substitution, claim impact, the natural local repair, scope
   boundaries, and one-hop propagation to adjacent paper-visible support
   channels.
5. A verifier-discovered candidate returns to the candidate queue and must be
   checked by a different agent. The discoverer may never be the sole validator
   of a reported issue.
6. Wait for every spawned subagent and merge the union of closed candidates.
   After the last discovery, the verifier performs a fresh residual sweep. Any
   new candidate invalidates saturation and restarts candidate validation and
   the final sweep.

Before drafting the final report, the lead MUST write the internal, non-final
coverage artifact `{session_dir}/logs/audit_state.json` matching
`{session_dir}/schema/audit_state.schema.json`. The lead is its sole writer.
It must identify the real spawned subagent thread IDs, leave no main-claim edge
in `untested` or `candidate`, show that every interrupted pass was resumed and
exhausted, cross-validate every candidate, and record an independent final
zero-yield sweep that covers every edge ID. A search/read action alone is not
an execution receipt.

If the supplied artifacts are too incomplete to audit responsibly, the report
may use `audit_status="insufficient_evidence"` and the audit state may use
`coverage_status="incomplete"`; explain the missing evidence. Otherwise the
coverage gate is mandatory and must be saturated before `audit_report.json` is
finalized.

