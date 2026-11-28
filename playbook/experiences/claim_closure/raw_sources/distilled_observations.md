# Distilled Observations Behind Claim Closure

Paper audits often identify an exact algebraic, algorithmic, or reduction defect
but stop after establishing the first defensible consequence. The largest lost
opportunities arise when the same paper-visible defect also supports a complete
game execution, applies under another adversary model, or becomes stronger under
repeated use. Conversely, modified-input attacks become unsupported when the
audit skips an implied validity check, a freshness rule, or the exact submitted
object in the game.

A related stopping error occurs after the audit has already closed one central
break. Papers frequently place several independently claimed guarantees on the
same public equation, persistent state, secret-derived value, transcript, or
setup path. The first break does not prove the others, but it exposes a concrete
capability that can be tested against adjacent consumers.
Useful pivots include comparing a verifier's acceptance set with the honest
producer image, following a recovered relation into later phases, testing
whether authenticators bind all intended roles and transported values, and
turning a distribution flaw into an efficient public consistency test.

The reusable lesson is a focus rule: after validating a central candidate,
perform a closure pass that executes the formal game, checks the most plausible
same-defect or adjacent-claim axes, and tests the natural repair.
Adjacent claims require fresh capability and winning-condition checks; shared
construction text never transfers an oracle or corruption permission between
games. Promote a conclusion only when legality, acceptance, outcome,
probability, and claim dependency are all shown from the target paper.
Otherwise retain the narrower proof or specification gap.

A further recurring loss occurs inside that same closure pass. An audit may
notice that two transition guards, producer/verifier contracts, or
real/simulated distributions differ, yet exercise only one convenient part of
the difference. Conditional witnesses can then displace a direct boundary
value, an underspecified security game can halt construction-level testing, or
a single-sample support test can miss a joint structural relation. The reusable
correction is to atomize the mismatch, choose the least-assumptive
paper-admitted witness, then prioritize the highest-consequence untested rows
that can change the supported conclusion.
Condition-on-success must be included in the probability space, and every
algebraic or multi-sample extension must still close the literal legality,
observability, acceptance, and winning conditions.

Game-based and random-oracle proofs add a related false-positive boundary. The
executable reduction may sample an object whose literal fixed-oracle validity
frequency differs sharply from the real game while the analysis couples
still-unqueried oracle values to a hidden experiment until a critical event.
The literal frequency alone does not refute that coupling. The reusable audit
test is to identify the asserted game relation, compare the complete observable
prefix before the bad event, and check lazy sampling or programming against
existing oracle state and joint distributions. At the same time, the later
probability calculation must be audited independently: conditional event
partitions require normalized conditional weights, even when the coupling
itself is sound.

Several probability audits reach the correct local defect but stop one layer
too early. A per-path bound may be used for an aggregate endpoint, equal hidden
branch weights may be mistaken for equality of public views, or a false product
bound for correlated internal events may never be carried through the final
construction outputs. In each case, the strongest paper-visible conclusion
depends on closing the probability object rather than merely naming the
missing proof step.

The reusable correction has two narrow branches. First test normalization and
support conservation: exhaustive output probabilities sum to one, and
paper-established injectivity or invertibility may exclude outcomes and force a
pigeonhole lower bound that directly contradicts a strict universal claim.
Otherwise propagate the biased or correlated relation through the complete
construction and derive a public likelihood test, invariant, period, or
acceptance event, with real-versus-ideal probabilities and resource costs.
This does not license overclaiming: a malformed local estimate remains only a
proof gap unless the universal contradiction, admissible counterinstance, or
complete observable experiment closes.

This note records a generalized audit-process observation. It is not evidence
for any target-paper finding.

Another repeated audit failure is fragmentation after a strong candidate has
been found. A report may split one causal chain into several positive issues
because the observations occur in different sections, use different taxonomy
labels, or describe both a local defect and its theorem consequence. The
runtime-safe lesson is to compare root defect, attacked claim, evidence path,
game context, and supported conclusion before final reporting. Dependent
premises, consequences, caveats, and disclosed limitations belong inside the
same issue unless they independently close a different claim.

Scope observations need the same care. A convention attached where a metric or
experiment is defined can govern later uses without being restated in every
theorem. Likewise, an explicit disclosure that the full game or proof is
deferred makes the visible artifact incomplete but does not, by itself, prove
that no coherent completion exists. The reusable check is to trace the claimed
object through its governing definition, standing assumptions, footnotes,
imports, and disclosures before retaining an omission. Reject a candidate that
only requests restatement or repeats a disclosed absence. Reopen it when a
local claim exceeds that inherited scope, an inconsistency or visible proof
failure remains after applying it, or a concrete paper-permitted execution
violates the claim. This two-sided gate preserves genuine interface and attack
findings while preventing limitations from becoming unsupported positive
issues.

Quantitative reports can also stop at a symbolic objection even when the paper
supports a concrete contradiction. A missing session qualifier or a formula
such as `1-(1-p)^q` is not enough by itself. The reusable closure is to build one
nontrivial legal attempt, establish observable success feedback, derive its
probability from the printed construction, justify the available repetition
budget and dependence model, and substitute the advertised parameters. This
also supplies a false-positive boundary: literal replay, unexposed verification
outcomes, or an upper-bound-only union calculation cannot establish the claimed
multi-attempt break.
