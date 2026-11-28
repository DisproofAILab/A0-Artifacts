# Claim Closure for High-Impact Findings

Use this experience after you validate a defect in a security-facing
construction, definition, game, or proof. Its purpose is to prevent two
opposite errors: stopping at a local proof-gap observation when the paper
already exposes a direct break, and promoting a plausible manipulation before
all game and validity conditions have been checked. It decides when one
candidate is closed; it does not decide that the whole audit is complete. After
closing or rejecting the candidate, return to the workflow's residual search
loop and resume the saved frontier of the pass that found it.

## Start with a Claim Ledger

Write a compact ledger before extending the candidate:

- **Defect:** the exact equation, missing check, unavailable simulator value,
  distribution change, or inconsistent state transition.
- **Claim surface:** the definition, game, theorem, and downstream claims that
  consume the defective object.
- **Critical neighborhood:** independently stated headline properties or
  construction variants that reuse the decisive equation, state, secret,
  transcript, or setup path.
- **Adversary resources:** keys, corruptions, oracles, public update data,
  repeated transcripts, and output capabilities granted by the paper.
- **Current conclusion:** specification defect, definition mismatch, proof gap,
  false theorem instance, or construction attack.
- **Natural repair:** the smallest plausible correction suggested by the
  surrounding paper.
- **Mismatch rows:** each exact guard, bound, semantic binding, support
  restriction, conditioning event, or joint relation present on one side of the
  defective interface and absent or changed on the other; mark which rows have
  an executed witness.

The ledger prevents a valid local observation from being detached from its
strongest relevant claim. It also exposes when a proposed consequence needs an
extra assumption not supplied by the paper.

## Close an Explicit Game Execution

A construction-level conclusion is ready only when you can execute the witness
from setup to the printed winning condition:

1. Instantiate a permitted parameter choice, corruption schedule, challenge
   branch, and any needed honest randomness.
2. List exactly what the adversary knows and how every malicious value or query
   is computed efficiently.
3. Check query eligibility, freshness, nontriviality, tuple equality, and oracle
   budgets against the literal game. Distinguish possessing a value from
   actually submitting it to an algorithm or game.
4. Run the candidate through every decryption, verification, decoding,
   complaint, qualification, or acceptance step. If pseudocode is compact,
   reconcile it with surrounding prose and any explicitly imported transform;
   do not treat an implied check as absent without this comparison.
5. Derive the oracle output, accepted forgery, recovered secret, distinguishing
   bit, correctness failure, or ideal/real mismatch. Then calculate success
   probability and work factor.
6. Connect that outcome to the exact formal claim and its dependent theorems.

A missing-check observation alone supports a specification or proof gap. It
supports a chosen-ciphertext or forgery claim only after a distinct legal input
is shown to pass all remaining checks and produce the required game outcome.

## Complete the Mismatch Surface Once

When the candidate compares two paper-defined objects, decompose their exact
difference before choosing or extending a witness:

- For real/ideal transitions or caller/callee interfaces, expand domain tests,
  every conjunctive guard, bounds, error branches, and output shapes.
- For an honest producer and a verifier or winning predicate, write all emitted
  fields, producer equations, hash inputs, acceptance equations, and novelty
  conditions. Record which intended semantic values—such as role, destination,
  ordered participant set, phase, or length—are actually bound by them.
- For real/simulated or assumption/construction distributions, record sampling
  order, aborts and resampling, conditioning-on-success events, support, and
  joint relations. A retained setup sampled until valid need not have the same
  law as a fresh input evaluated under the retained parameters.

First close the mismatch row with the simplest paper-admitted witness. Prefer a
literal empty, boundary, degenerate, or smallest-parameter value over a witness
that introduces a new primitive profile. If a custom but allegedly admissible
primitive, encoding, or wrapper is necessary, specify its algorithms, parsing
and rejection behavior, correctness, security transfer, exact outer bounds,
and a concrete parameter choice. Otherwise keep only the conclusion that does
not depend on that construction.

After the first execution, consider the highest-consequence untested row of the
same surface when it can materially strengthen, weaken, or redirect the
supported conclusion:

1. **Semantic or algebraic row.** Starting from an honestly produced or legally
   queried object, vary one intended semantic dimension. Derive every changed
   field from the complete equations; deletion, subtraction, recombination, or
   retargeting is valid only for components the adversary publicly knows or may
   obtain. Then execute the full verifier, freshness or novelty rule, and win
   condition. When a named security property has no complete game, do not
   invent permissions: test only an attack legal under the paper's stated
   construction interface and security prose, and retain a definition-only gap
   if legality cannot be established.
2. **Conditioned or relational row.** Compute probabilities under the actual
   conditioned setup law, separately from fresh or out-of-set queries. If a
   one-sample support difference closes, test one shortest multi-sample relation
   only when the same critical claim exposes it—for example an aggregate
   equation, collision pattern, rank constraint, or graph property forced for
   accepted setup objects but not for fresh probes. State the observable event
   and its probability in both experiments.

This completion step is not a search for unrelated variants. Skip rows that
require a new capability, unstated encoding, or different defect. A missing
binding, support difference, or algebraic manipulation is not reportable as an
attack until the complete game execution above closes.

## Close Aggregate Probability Claims at the Observable Boundary

Use this step only when the candidate concerns a probability, distribution,
hybrid, aggregate event, or an admissible counterfamily for a universal
theorem. Do not turn it into a generic follow-up pass.

First write the complete quantitative contract:

`quantifiers | fixed and averaged coins | conditioning | support | object being bounded | primitive model and assumptions | strict or non-strict threshold | resource scale`

When the claimed bound can be exercised repeatedly, close it from one attempt
to the paper's concrete resource scale:

1. Construct one legal nontrivial attempt. Give its inputs, required prior
   exposure, freshness status, acceptance path, and the exact response or public
   event that tells the adversary whether it succeeded. A replay excluded by a
   stated or clearly imported freshness convention is not a substitute for this
   witness, and hidden verifier feedback cannot be treated as an oracle.
2. Derive the attempt probability from the construction rather than merely
   citing an advertised per-attempt bound. Separate raw success from advantage
   over a baseline and include rejection, collision, or encoding events that
   change the probability.
3. Obtain the repetition budget from the paper's sessions, query limits,
   running time, or concrete parameter discussion. If attempts use fresh
   independent coins, compute `1-(1-p)^q`. If they are adaptive or correlated,
   use the actual conditional probabilities or another justified bound; a union
   bound that only upper-bounds success does not prove an amplified lower bound.
4. Substitute the paper's concrete parameters and compare the resulting number
   with the exact theorem threshold. State whether the contradiction affects a
   one-attempt claim, a multi-session claim, or only an omitted resource range.

Then identify whether the proof and claim concern the same probability object.
Write the relevant aggregation explicitly. An endpoint differential sums
compatible characteristic probabilities; a linear hull sums signed
correlations before squaring; a public view mixes branch-conditioned
distributions; and a joint bad event is not the product of its marginals
without an applicable independence argument. Also check whether an outer event
fixes a complete intermediate value or unions over several values.

Before designing a special witness, test conservation:

1. Fix the inputs and conditioning used by the claim and enumerate the
   mutually exclusive output events whose probabilities sum to one.
2. Remove impossible outcomes only from paper-established facts such as
   injectivity, equal-size invertibility, nonzero-difference preservation, or a
   validation rule. Confirm the map, inverse, domains, and fixed parameters in
   the normative artifact.
3. Apply the resulting support size. If `m` possible outcomes retain total mass
   one, some outcome has probability at least `1/m`. Compare this lower bound
   with the paper's exact strict or non-strict threshold and all quantifiers.

A normalization contradiction can refute a universal quantitative statement
without yielding an efficient attack. State that scope; do not weaken the
result to a missing summation argument or strengthen it to construction
insecurity.

If the defect instead supplies a biased branch, correlated equation, period, or
counterfamily, propagate it through the actual construction before stopping at
the failed proof term:

1. Substitute the relation into every remaining construction call. Determine
   whether final primitive inputs repeat, swap, collide, or cancel, and whether
   the emitted tag, ciphertext, decision, or other public output preserves that
   relation.
2. Derive an observable statistic from the paper's emitted fields. For hidden
   branches, compare the conditional law of each public coordinate or a
   likelihood ratio; equal prior branch weights do not imply equal public-view
   distributions. For a structural relation, state the exact public equality,
   period, acceptance predicate, or consistency test.
3. Give the complete experiment: legal query or sample schedule, target output,
   confirmation step when false positives are possible, query complexity, and
   success probability in both the real and comparison worlds. Separate a
   single-sample test from an averaging attack that needs repeated samples, and
   use inefficient inference only when the paper's adversary model permits it.

Keep the evidence boundary explicit. A false local product bound supports a
proof gap. A normalization contradiction or fully specified admissible
counterinstance can falsify the quantified theorem. A construction-level
distinguishing or recovery claim additionally needs the observable experiment
and its allowed cost. Do not infer equality of hidden inputs from equality of
programmed outputs, or infer an efficient attack merely from secret-dependent
or correlated internal variables.

## Validate Game Couplings Before Reporting a Distribution Mismatch

When a reduction's literal sampler differs from the game whose advantage it
uses, first determine what relation the proof actually claims: exact equality,
statistical or computational closeness, or identical-until-bad coupling. An
analysis-only bit, predicate, or programmed value need not be sampled by the
executable reduction. It is valid only if the paper can couple it consistently
to the adversary's view for as long as the proof uses that view.

Make a short hop ledger:

`view boundary | sampled or programmed values | observable transcript | prior and next bad events | asserted relation`

Then check the disputed hop:

1. Read the complete surrounding argument, including prose, oracle handlers,
   tables, bad-event definitions, and any statement that the view remains
   identical until a critical query. Do not infer the claimed relation from the
   reduction pseudocode alone.
2. Condition on the complement of every earlier bad event and compare the
   adversary's full observable prefix in the two views. For random oracles,
   record whether the decisive inputs have already been queried, whether their
   outputs can still be lazily assigned or programmed without conflicting with
   table entries, and whether all marginal and joint response distributions
   remain correct. The low probability that a fully sampled, unprogrammed
   object happens to satisfy the coupled relation does not by itself refute
   programming of values that remain hidden.
3. Reject the coupling only with a concrete pre-bad transcript difference, an
   inconsistent prior oracle entry, an impossible sampling or programming
   distribution, or a real response the simulator cannot reproduce. State the
   observable event and its probability in both views. If divergence begins
   only at the named bad event, audit the bound on that event instead.
4. Audit probability bookkeeping independently of coupling validity. Expand
   every conditioning step with normalized conditional weights; for example,
   partitioning on `D` under condition `C` uses
   `Pr[D | C]` and `Pr[not D | C]`, not unnormalized joint probabilities unless
   the missing factor is carried explicitly. Check event containment, union
   directions, and dropped conditioning at each line.
5. Keep the conclusions separate. A sound coupling does not repair an invalid
   conditional-probability calculation. Conversely, a biased literal validity
   predicate does not invalidate a coupled hidden-bit view when no efficient
   pre-bad observation distinguishes them. Retain only the failed hop or
   probability step you can demonstrate, with its exact downstream bound.

## Use Focused Extension Axes

After closing one execution, choose follow-ups by their consequence to the
paper's main claims. Balance extensions of the same defect against adjacent
headline obligations that reuse the same decisive surface. Do not search every
combination, and do not spend this effort on notation or presentation issues.

### Adjacent headline obligations

A valid direct break is not an automatic stopping point. Return to the claim
map and look for independently stated security or correctness obligations that
share the mechanism you just analyzed. A claim is adjacent only when the paper
shows a concrete shared surface, for example:

- the same public verification or combination equation is used for honest
  correctness, transformed values, cross-session inputs, or another adversary
  class;
- the same secret-derived value or state is reused across authentication,
  update, decryption, deposit, blame, or later sessions;
- the same transcript fields serve as a key-confirmation authenticator,
  password or secret mask, role binding, and input to the security game;
- the same setup parameter, validation path, or generator relation is used by
  honest setup and adversarially influenced setup; or
- a parallel construction mode or protocol variant receives a separate
  headline claim from closely related algorithms or proof text.

Rank these rows before testing them. Prefer a formally defined game, explicit
correctness statement, or named security property whose failure would be
critical. Test the highest-consequence rows first, and continue only while the
shared surface and paper-stated claim remain concrete. Skip rows connected only
by topic or by a generic security expectation the paper never claims.

For each selected row, write a **capability delta**: what the completed analysis
now shows the adversary can control, observe, relate, recover, or make accept.
Then pivot that capability through the adjacent consumer:

1. For a public algebraic verifier, compare the full acceptance set with the
   image produced by honest algorithms. Test public transformations,
   cross-session mixing, and setup relations only when the target game admits
   the resulting input.
2. For a recovered or repeated value, follow it through later authentication,
   decryption, state update, or verification. Do not call it key recovery unless
   the value is derivable from paper-visible artifacts and has the claimed key
   effect.
3. For an omitted transcript binding, construct the smallest permitted relay,
   role split, or substitution and execute every authenticator. An offline
   guessing claim additionally needs a deterministic or quantified test for a
   candidate secret.
4. For a distribution or hybrid defect, identify an efficient public statistic
   or consistency test before promoting it to distinguishing, recovery, or
   signing impact.
5. For an honest-correctness failure, do not infer an attack. Check separately
   whether the same value is attacker-controlled or publicly malleable and then
   close the relevant game's acceptance and freshness conditions.

Re-derive setup control, corruptions, oracle access, freshness, and the winning
condition from the selected claim. A capability available in one experiment is
not available in another merely because the construction is shared. If the
second branch uses a different defect, report it separately rather than making
the first issue appear broader than its evidence.

### Other games and adversary classes

Inventory every formal game that consumes the same defective object. Replay the
same one-component modification, key substitution, transcript, or state change
under each game's own oracle permissions and winning condition. Treat each
adversary class separately: a derivation for one class does not transfer unless
its knowledge and controls are also available in the other class.

### Reuse and repeated transcripts

When the construction reuses a key, exponent, matrix, nonce-derived state,
mask, token, witness, or public update value, compare two transcripts first:
subtract, divide, pair, or otherwise eliminate the repeated term. Then ask
whether many transcripts enable interpolation, range recovery, averaging, or
statistical key recovery. Prove that the security game permits the required
sequence and that all compared transcripts use the same target state.

### Boundary and cross-phase behavior

Test endpoints and degenerate values that remain inside the quantified domain:
zero or noninvertible values, smallest message/block counts, maximal corruption,
empty inputs, and equality cases in bounds. Also compare phases that reuse the
same secret-derived value, such as enrollment and authentication or update and
challenge. A public equality or cancellation is relevant only after it is tied
to the paper's privacy, authenticity, or correctness experiment.

## Repair-and-Propagate Analysis

For a reduction or definition failure, name the exact failed obligation: an
unavailable value, wrong distribution, missing case, invalid quantifier step,
or unproved interface lemma. Apply the natural local repair as a counterfactual
and re-run the dependency:

Before closing it as proof-only, open or revisit the separate construction
acceptance edge under the same game permissions. Write the full acceptance
equation, the adversary-controlled terms and their choice times, and the
hash/challenge/commitment bindings that constrain them. Attempt an actual legal
substitution through acceptance. If that closes, report the construction attack
separately; if it does not, preserve the proof gap and record the exact step that
blocked the execution. A broad search over field names is not this closure
step.

Apply the reverse direction as well. After a direct construction attack closes,
reopen the proof or reduction edge that claims to establish the same security
property. Substitute the attack's game output and available values into the
proof's extraction, simulation, or hybrid step. Verify that the reduction
receives the object the game actually returns and can compute every value it
uses. A direct break does not make this edge aligned. If the proof defect remains
valid after the natural construction repair, retain it as an independent issue;
if it disappears with that repair, record it only as part of the attack's root
cause.

Also minimize the witness across paper-defined acceptance scopes. When the
first closed execution targets an aggregate, batch, wrapper, composition, or
multi-stage finalizer, test whether the same uncontrolled term yields an
accepting execution for the smallest individual, base, or one-stage acceptor.
When the smallest acceptor fails first, re-run the witness through the composed
path. Use the simplest legal execution as the primary evidence and state the
broader propagation separately. This minimization is incomplete until the
alternate acceptor's full equation has been executed, not merely compared in
prose.

- If the repair closes the only gap, limit the finding to the text as written.
- If a separate distribution, extraction, or simulation obligation remains,
  state it independently rather than claiming that the first typo caused it.
- If the real construction still admits the explicit game execution, report
  the construction attack separately from the proof failure.
- If you cannot close such an execution, say that the theorem is unproved by
  the presented argument; do not infer that the construction is insecure.

## False-Positive and Candidate-Stopping Gates

Before retaining the strongest conclusion, answer all of these from the target
artifacts:

- Is the candidate source-confirmed rather than an OCR, notation, or figure
  extraction artifact?
- Is every used operation reachable after executing the literal initialization,
  dominating guards, and path-changing assignments? If a natural repair is
  needed to reach it, is the repaired execution and its conclusion explicitly
  labeled as a counterfactual rather than attributed to the printed path?
- Is the witness inside the effective admissible set after intersecting handler
  syntax with the governing adversary class, model, preamble, corruption and
  freshness conventions, and imported restrictions? Do not treat absence of a
  redundant handler-side guard as permission to violate an external semantic
  restriction.
- Is the witness within the construction's actual index, query, corruption, and
  parameter limits?
- Have all validation and acceptance predicates—explicit or clearly imported—
  been executed?
- Does the adversary have every value used, at the time it is used, without
  relying on later game computation as if it were adversary work?
- Does the success event refute the exact claim being named, rather than a
  stronger informal goal the paper never formalizes?
- If the candidate rests on a missing qualifier or omitted detail, have you
  traced the claimed object back through its governing definition, global
  conventions, imported scope, and explicit deferrals?
- For a claimed distribution mismatch, have you identified whether the paper
  asserts exact equality or an identical-until-bad coupling and tested the
  complete observable view before the charged bad event?
- Have you checked conditional-probability weights independently, rather than
  using a valid coupling to excuse malformed event accounting or using malformed
  accounting to infer an observable distribution gap?
- For every adjacent claim, did you re-establish its own setup, corruption,
  oracle, freshness, and acceptance rules instead of importing them from the
  first game?
- Are repairability, affected parameter range, concrete-versus-generic scope,
  and proof-versus-construction impact stated?

Stop extending this candidate when the next step requires an unstated
capability, an unavailable artifact, or speculation about an implementation.
Preserve the verified lower conclusion instead. Prefer one fully executed
central issue over several suggestive variants of that issue. Then return to
the paper-level claim map: neither a closed critical issue nor exhausted
variants of its root cause establish global search saturation. Resume the pass
that opened the candidate before switching to a different search lens.

## Decide Whether Observations Are One Issue or Several

After the closure pass, group observations by the paper-visible claim path they
actually prove. This is a final reporting check, not a cap on exploration.

Keep observations in one issue when they share the same root defect and one
observation only supplies a premise, proof step, consequence, repair caveat, or
scope limit for the other. Examples include:

- a malformed equation and the immediate theorem dependency that consumes it;
- a missing check and the proof premise that assumed the check;
- a concrete execution and the definition caveat needed to state its legality;
- a proof gap and its natural repair obligation; or
- a local notation error whose only impact is the same failed construction
  step already being reported.

Split observations into separate issues only when each candidate still closes
if the other is removed. A separate issue needs its own attacked claim, evidence
chain, legality or proof-obligation check, supported conclusion, and caveats.
Same theorem, same construction, or different taxonomy labels are not enough.

### Resolve inherited scope and disclosed omissions

Use this lightweight gate when a candidate depends on a theorem omitting a
qualifier, an experiment leaving details unstated, or a proof being deferred.
Do not infer the claim's scope from the local sentence alone. Build a short
context chain:

`defined object or metric | governing convention or model | local claim | explicit deferral or exclusion | surviving defect`

1. Trace the exact object named by the claim to where the paper defines it.
   Carry forward applicable preambles, standing assumptions, footnotes,
   conventions, imported definitions, and parameter scopes unless the local
   text overrides them. A later theorem need not repeat a convention already
   attached to the same defined metric or experiment.
2. Record any explicit disclosure that a full game, proof, implementation, or
   model is omitted or deferred. Such a disclosure limits what can be audited;
   it does not by itself establish that no coherent completion exists or that a
   security claim is false. Continue testing every printed definition,
   algorithm, equation, and proof-sketch step.
3. Apply the inherited context literally to the local quantifiers and
   dependency. Reject the candidate if it only requests restatement of an
   applicable convention or reports the disclosed absence itself. Use the
   observation as a caveat when it only limits the scope of another issue.
4. Reopen the candidate under ordinary claim closure when paper-visible
   evidence survives that rejection: the local claim expressly reaches outside
   the inherited scope; two printed requirements remain inconsistent after the
   context is applied; a visible proof or equation still fails under that
   context; a flaw persists under every coherent completion compatible with the
   printed claim; or a concrete in-domain execution under the printed
   algorithms violates correctness or closes a security game.

This is not a blanket defense for incomplete papers. Inherited context may
narrow a claim, but it cannot repair contradictory printed interfaces, supply
an unavailable reduction value, change an algorithm's output, or erase an
executable attack. State which context controlled the rejection or which
surviving paper-visible condition reopened the finding.

This check should reduce duplicate positive issues without suppressing genuine
independent flaws.

## Evidence Pattern for the Report

For a direct attack, include the paper's game permissions, the malicious input
or query, the full accepting execution, the winning output, and its probability
and cost. If that attack contradicts a theorem proved through a named reduction
or lemma, identify the exact simulation, extraction, or case-exhaustion
obligation that cannot remain sound; do not leave the dependency implicit. For
a proof gap, include the exact failed step, why the reduction lacks the required
value or distribution, the theorem dependency, and the natural repair caveat.
For a definition mismatch, give a minimal in-domain witness and trace every
theorem term that consumes the definition.

See the [distilled observation note](raw_sources/distilled_observations.md) for
the provenance of this reusable stopping rule. If no central defect has yet
been identified, first use
[central interface invariants](../central_interface_invariants/experience.md)
as a focused search pass.
