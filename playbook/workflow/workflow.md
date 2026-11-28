# Audit Workflow

Use this as a priority rule, not as an exhaustive checklist. Adapt the search to
the paper, but preserve the order of effort: central security claims first,
minor specification or quantitative defects later. Priority controls where to
spend effort; it is not evidence that the audit is complete. Closing a critical
finding is not a stopping signal.

## Build a Paper-Visible Claim Map

Identify the main security and correctness claims, their formal games or ideal
functionalities, the constructions they govern, and the lemmas, assumptions,
and reductions they consume. Record adversary classes, oracle permissions,
freshness rules, corruption timing, parameter domains, and imported transforms.
This map lets you trace a local defect to exactly the claims that depend on it.

## Maintain Search State and Stop Only at Saturation

Keep a compact working ledger while auditing:

`claim or surface | current pass frontier | search lenses tried | last yield | unresolved candidates`

This is memory, not a taxonomy quota or a checklist to satisfy mechanically.
Add rows from the paper's own claims and interfaces. Use lenses such as
construction/interface execution, definition/game consistency, proof/assumption
support, and quantitative/distribution analysis only where they fit the paper.

Anchor that search state to the paper's own dependency graph. For each main
claim, expand its direct material dependencies as a second ledger:

`claim | dependency edge | callee requirement | caller's actual object | comparison evidence | state`

Rows come from the paper's stated theorem, lemma, assumption, construction, and
reduction dependencies; they are not a fixed taxonomy of bug classes. Record
the relevant input law, domain, parameters, quantifiers, and adversary
capabilities on both sides of an edge. Mark an edge `aligned`, `candidate`, or
`rejected` only after performing the caller/callee substitution and recording
the evidence. Reading the relevant section or running a keyword search does not
move an edge out of `untested`. A finding on one incoming edge does not discharge
the other incoming edges of the same claim.

Keep the paper's distinct support channels separate. When a main claim is
supported by more than one paper-visible channel—such as a definition or game
against the construction's acceptance behavior, a theorem against its proof
dependencies, or a symbolic model against the printed algorithms—give each
present channel its own edge row. These examples are not a required taxonomy;
create only the channels the paper actually uses. Evidence from one channel
cannot mark another channel aligned.

For a construction acceptance or honest-correctness edge, use an execution
ledger rather than a prose summary:

`semantic branch | producer or adversary choice | choice time | accepted term | binding or check | full substitution | state`

Include every independent paper-permitted degree of freedom that reaches the
acceptor, decoder, or state transition and can affect the main claim. Expand the
complete acceptance or output equation, record which earlier hash, challenge,
commitment, transcript field, or state binds each term, and substitute a legal
choice through the final result. For a sender/receiver path, feed the sender's
actual outputs into the receiver's actual argument roles. A field-lineage search
or a statement that the equations were read is navigation, not execution
evidence, and leaves this edge `untested`.

If the selected edge exposes a public algebraic acceptance relation or several
outputs under reused key or state, also normalize the complete equations by
what is fixed, public, adversary-chosen, and independently sampled. Contrast an
honest object with one legal perturbation, or two legal transcripts, and solve
the resulting equality for an efficiently constructible degree of freedom.
Execute that contrast through the acceptor and game predicate. Honest
correctness, branch coverage, and a list of bound fields do not by themselves
discharge adversarial acceptance. Record the contrast as a candidate or reject
it under the evidence gate. Do not mark the relation aligned merely because one
perturbation rejects; alignment needs a paper-visible validation, binding,
injectivity, uniqueness, or normalized-equation argument that covers the
adversary's permitted domain.

Before marking this edge aligned, derive a smallest **branch basis** from the
paper's own semantic partitions. Select a representative when a mode or
sentinel, minimum or next nontrivial length, initialization or repeated-state
phase, successful or rejected transition, or forward/inverse direction changes
a producer, guard, operation, returned tuple, poststate, acceptor, or theorem
premise. Execute the smallest legal representative of each such contract row;
use a paired execution when the claimed relation itself is round-trip,
cross-mode, or replay behavior. One execution may cover several rows. Do not
take a Cartesian product, enumerate cosmetic branches, or infer a defect from
an unreachable endpoint. Collapse rows only after substitution or a stated
invariant shows that their complete contracts agree. A keyword sweep over the
remaining branches is navigation, not execution coverage.

Minimize and propagate any accepting counterexample across the acceptors the
paper itself exposes. If a composed, aggregate, batched, or wrapped acceptor
fails, project the same uncontrolled degree of freedom into the smallest
component or base acceptor that uses it and execute that equation too. If the
component fails first, propagate the witness into the composed acceptor. Prefer
the smallest legal witness as the primary construction issue, while recording
material propagation to broader claims. Do not stop at the first accepting
variant when a simpler paper-defined acceptance scope remains untested.

Close support channels bidirectionally. A proof or definition defect triggers a
construction execution check, but a direct construction counterexample also
leaves the proof and reduction edges open. After either kind of discovery,
instantiate the same claim path in the other paper-presented channels and test
their actual inputs and outputs. Keep an independent proof defect when it would
remain after the natural local construction repair; do not let the stronger
construction finding silently absorb it.

Run the audit as an outer search loop:

1. Select the highest-consequence residual surface and an appropriate lens.
   Record the paper-derived scope of that pass and its next untested frontier.
2. When the pass opens a candidate, pause the pass and close or reject that
   candidate using the evidence gates below. Do not erase the saved frontier.
3. Resume the interrupted pass at that frontier. A discovery does not justify
   abandoning the remaining fields, interfaces, claims, or transitions that
   defined the pass. Only after its residual scope produces no new candidate
   may you mark that pass exhausted and switch lenses.
4. Return to the claim map. Exclude only root causes already resolved, not the
   rest of the paper, and search the remaining main claims and interfaces with
   a materially different or not-yet-exhausted lens.
5. Every new independent candidate invalidates any earlier saturation state:
   close or reject it, resume any interrupted pass, and perform another
   residual pass.

The audit is saturated only when no candidate remains unresolved and one
complete residual sweep after the last discovery produces no new independent
candidate. It is not saturated while a direct material dependency edge of a
main claim remains `untested`, even if a broad text search visited that edge's
section. Nor can a checked proof channel discharge an unexecuted construction
or model channel for the same claim. Grouping several consequences into one
report does not count as such a sweep.

## Run a Central-Interface Pass

Before collecting local candidates, use
[central interface invariants](../experiences/central_interface_invariants/experience.md)
to trace short chains whose failure would falsify a main correctness or
security claim. Start with the highest-consequence chains first. Prefer:

1. a formal equivalence predicate—matching sessions, corresponding objects, or
   accepted encodings—feeding a role-, order-, identity-, or phase-sensitive
   derivation; and
2. a composite signature, transcript, certificate, proof, ciphertext, or state
   history whose fields are carried through an aggregate, recursive,
   rerandomizing, or verification step, especially when a later hash,
   challenge, or claimed fresh distribution may cover only a projection; and
3. a verifier or theorem equation whose inputs come from a hash, sampler, or
   global algebraic domain that may be richer than the proof assumes; and
4. an admissibility, freshness, unpredictability, or leakage restriction
   checked with one stage's view when the successful adversary later receives a
   key, state, oracle, or challenge-dependent capability that can make the
   earlier transcript useful; and
5. a decryption, decapsulation, parsing, decoding, verification, oracle, or
   simulation boundary whose callers may supply values outside an honest
   producer's image, or whose return tuple, error branch, or poststate feeds a
   central correctness or security claim.

If a main theorem explicitly claims security of a composition, iterated state,
multi-mode wrapper, or variable-length transform, include its caller-to-callee
or transition chain when it is likely to dominate the claim's validity.
Trace the actual joint inputs, prestate, output, poststate, next consumer, and
local theorem premise; a component guarantee does not compose merely because
each call is well typed.

For each chain, place the definition, producer, consumer, and proof premise side
by side. Substitute the smallest paper-permitted execution through the whole
chain. If the chain has materially different executable contracts, substitute
the bounded branch basis defined above rather than one convenient path. Check
semantic role and order, exact domain and representation, and the actual output
or acceptance result. If the selected representatives agree and the remaining
rows are equivalent under the same paper-visible invariant, deprioritize that
path and move to the next high-consequence interface rather than inventorying
every variable. Do not manufacture an attack outside the paper's quantified
domain.

At a security-facing algorithm boundary, make the substitution executable:
record every argument's producer and semantic domain, the governing adversary
and model restrictions, every guard and error branch, the returned fields and
state, and the next consumer. From the initialized state, evaluate the literal
guards and path-changing assignments in printed order before using a downstream
call or value; confirm security-critical indentation and equality symbols in
the normative artifact. If the printed path stalls, returns, or skips that
endpoint, do not use the endpoint as a literal execution. Analyze it only under
an explicitly named natural repair, separately from the printed defect.

For a game query, derive the effective admissible set from both the handler and
the theorem's governing definition, adversary class, preamble, and imported
restrictions. A semantic restriction on adversaries remains binding even when
the handler does not redundantly enforce it. Absence of a handler-side guard is
not a flaw by itself when the witness violates that restriction; continue only
with an admissible witness, an express broader claim, or a proof failure that
survives on admissible queries. Run the honest and game-exposed representatives
selected by the branch basis, including paired executions only when the
contract claims a relation between them. An undefined call can make the printed
game or construction malformed, but it supports an attack only when the paper
defines an observable response, acceptance, state change, or released value
that closes the game.

For a central composite object, first make one row per security-relevant field
or independently sampled source coin. Trace its producer, transformation,
later binding or validation, and claimed output distribution. This is a bounded
coverage check: test an omitted binding or preserved support only when it can
change a main acceptance, freshness, or distribution claim, and stop when the
paper establishes direct or indirect coverage.

For a staged definition, also place the admissibility checker and the final
adversary side by side. Record their exact inputs, oracle access, output tasks,
and timing. A condition that makes a hidden object hard to output need not make
all leakage about it useless after a later reveal. Prove both admissibility and
the final game outcome for the same candidate; do not infer one from the other.
An omitted full proof limits proof auditing, but it does not prevent testing a
paper-visible definition, game, algorithm interface, or proof-sketch step.

## Triage Candidates by Consequence

Prioritize candidates that may yield a direct break of a main game, failure of
central functionality, or loss of an essential theorem premise. Do not multiply
small notation or coefficient findings while a central candidate remains only
partly analyzed. Validate suspicious source text against the normative paper
artifact before investing in it.

## Run a Claim-Closure Pass

Before finalizing a central candidate or moving to lower-impact findings, use
[claim closure](../experiences/claim_closure/experience.md). In brief:

1. State the exact failed operation or proof obligation and every paper claim
   that consumes it. If two predicates, algorithms, or distributions disagree,
   list the mismatch one conjunct, bound, binding, support restriction, or
   conditioning event at a time.
2. Try to close an explicit in-game witness: permitted setup and queries, full
   algorithm execution, acceptance or winning condition, success probability,
   and cost. Prefer the smallest witness supplied by the paper's own domain and
   algorithms over one that needs a specially constructed primitive or wrapper.
   For a repeated-attempt contradiction, instantiate one legal nontrivial
   attempt, show what outcome is observable, derive its probability, compose it
   over a paper-permitted concrete attempt budget, and compare the resulting
   number with the advertised bound.
3. If a direct break or central correctness failure closes, consider targeted
   follow-ups across (a) extensions of the same defect and (b) independently
   stated headline obligations that reuse its decisive equation, state, secret,
   transcript, or setup path. Select by consequence, not by ease. If an untested
   mismatch row on the same critical surface remains, close it when it can
   materially change the strongest supported conclusion before branching to a
   different claim; do not turn this into an unstructured inventory pass.
   Re-derive the exact adversary permissions and winning condition for each
   obligation; do not transfer capabilities between games.
4. For a selected follow-up, trace the concrete capability the first analysis
   exposed—such as an accepted out-of-image value, a public algebraic relation,
   a recovered reusable value, or an observable bias—through the adjacent
   consumer and close a separate execution. Discard it if legality, acceptance,
   efficiency, or claim impact does not close.
5. Test the natural local repair. Determine whether it removes the candidate,
   leaves an independent proof obligation, or exposes a construction attack.

This is a focused critical-neighborhood pass, not permission to inventory every
variant or speculate. Continue exploration when a paper-visible adjacent claim
may change severity or supported impact; stop exploratory branches that do not
close legality, acceptance, efficiency, or claim impact. If an explicit attack
does not close, report the exact proof, definition, or specification gap and say
that insecurity was not established. These are stopping rules for the current
candidate, not for the audit: after closure or rejection, return to the outer
search loop, resume the saved frontier of any interrupted pass, and test the
residual paper surface.

## Pass the Pre-Draft Saturation Gate

Before drafting the report, identify the last independent discovery in the
working ledger and the search actions performed after it. Draft only if:

- every candidate is closed or rejected;
- every direct material dependency edge of each main claim has an explicit
  caller/callee comparison and is no longer `untested`;
- every paper-presented construction, proof, and model support channel for a
  main claim has been discharged independently, with actual acceptance or
  output substitution for construction channels;
- every selected executable-contract family has executed its material branch
  basis, or merged residual rows only with substitution or invariant evidence
  that their complete contracts agree;
- every selected public algebraic acceptor or repeated-output relation exposed
  to adversarial choice has an executed legal contrast, or paper-visible
  binding, injectivity, or uniqueness evidence that rules the contrast out;
- every pass interrupted by a discovery was resumed and its saved frontier was
  exhausted; and
- a fresh sweep of the remaining paper-visible main claims and
  high-consequence interfaces, using a not-yet-exhausted appropriate lens,
  produced zero new independent candidates.

The qualifying sweep must occur after the last discovery and contain actual
paper-side search, reading, or substitution. Candidate grouping, report
formatting, evidence cleanup, and repeating the same repair check do not count.
A sweep that produced one of the current findings occurred before that finding
and therefore cannot certify saturation. If these conditions are not met,
resume the search rather than drafting.

## Group Related Observations After Search Stops

Only after saturation, make a short paper-visible reporting ledger for each
candidate:

- root defect or failed obligation;
- attacked formal claim;
- supported conclusion;
- adversary/game or correctness context; and
- causal relationship to other candidates.

Keep dependent observations inside one issue when they are parts of the same
causal path: a missing premise and the proof step that consumes it, a
construction defect and its direct theorem consequence, a concrete exploit and
the definition caveat needed to state it accurately, or a local equation error
and downstream failures that are only consequences of that error.

Report candidates separately only when each one remains valid if the other is
removed, has its own evidence chain, reaches its own supported conclusion, and
does not merely restate or qualify the other candidate. Different taxonomy
labels, equations, or paper locations do not by themselves make separate
issues.

For a candidate based on a missing qualifier, omitted game or proof, or
underspecified detail, resolve its governing context before reporting it. Trace
the named object or metric back to its definition and carry forward applicable
global conventions, preambles, footnotes, imported definitions, and explicit
deferrals. The absence of a repeated local qualifier is not a defect when the
claim uses the same defined object under the same scope; a disclosed omission
does not by itself show that no coherent completion exists. Reject an
omission-only candidate when this context answers it. Keep auditing the printed
interfaces, and reopen the candidate if the local claim expressly exceeds the
inherited scope, the requirements remain inconsistent after applying it, a
visible proof step fails under it, or a concrete in-domain execution violates
the claim. Use
[claim closure](../experiences/claim_closure/experience.md) for the complete
rejection and reopening gate.

## Evidence and Reporting Gate

For each retained issue, cite the definition, algorithm or proof step, and
affected claim. Execute every required validity check, freshness restriction,
and state transition; reconstruct an omitted check only when the paper clearly
imports or describes it. Quantify probabilities and parameter restrictions when
they affect the conclusion. Treat independently claimed properties as separate
branches: evidence that breaks one game does not supply another game's
corruption, setup, or oracle capabilities.

Keep distinct conclusions distinct: an invalid written proof is not necessarily
a false theorem, and a false theorem is not necessarily an attack on the
construction. Report the strongest conclusion fully supported by the target
paper, include repair and scope caveats, and omit exploratory branches that did
not pass the evidence gate.
