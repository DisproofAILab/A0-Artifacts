# Central Interface Invariants

Use this experience for the first central-interface pass after mapping the
paper's main claims and before spending time on local notation or proof defects.
Revisit it only for a residual high-consequence interface that the first pass
did not exhaust. Its purpose is to find a central failure that remains invisible
when each definition, algorithm, and equation is read in isolation.

## Select High-Consequence Chains

For each main theorem or construction claim, first list every direct material
lemma, assumption, reduction, or correctness premise that its proof invokes.
Do not treat the highest-consequence chain as the only incoming edge worth
checking. Keep each edge separate until its caller/callee interface has been
compared. A defect on one edge raises its priority for closure but leaves the
other edges untested.

For each edge, write the callee's required signature next to the caller's actual
instantiation: object shape, distribution, parameter value, domain, quantifier,
and adversary capability where relevant. Substitute the caller's values into
the callee requirement. A section read, symbol search, or prose-level summary
is navigation evidence, not interface evidence; it cannot mark the edge
aligned. This edge ledger is derived from the paper's claim graph rather than a
generic checklist, and it expands only along dependencies material to a main
claim.

When a main claim has both a construction-level acceptance or correctness path
and a proof or model path, keep them as independent edges. Do not infer that
checking all lemmas covers the construction, or that executing the construction
covers the reduction. For the construction edge, expand the full verifier,
decoder, or transition equation. List each independently adversary-controlled
term, when it is chosen, and which earlier hash, challenge, commitment, or state
binds it. Then make a legal symbolic substitution through the final acceptance
result. For an honest sender/receiver edge, substitute the sender's actual
output into each receiver argument by semantic role. Merely locating every
field is not enough to mark the edge aligned.

Start with the shortest highest-consequence chains. Prefer these kinds when the
paper exposes them:

- A definition declares two sessions, transcripts, policies, encodings, or
  objects equivalent, matching, or corresponding, while a downstream key
  derivation, verifier, state update, or ideal functionality consumes their
  role, order, identity, or phase.
- A construction samples or hashes values from a broad algebraic domain, while
  a verifier or proof treats them as if they share a generator, subgroup,
  representation, distribution, or other structural relation.
- A definition admits only sources, transcripts, or sessions satisfying an
  unpredictability, leakage, entropy, freshness, or query restriction, while a
  later stage gives the successful adversary a key, corruption state, oracle,
  or challenge-dependent capability absent from the admissibility check.
- An aggregate, recursive, rerandomized, or otherwise transformed object carries
  several fields or independently sampled coordinates, while the next hash,
  challenge, verifier, or fresh-output claim may bind or refresh only a
  projection.
- A decryption, decapsulation, parsing, decoding, verification, oracle, or
  simulation boundary receives adversarially influenced values or feeds a main
  correctness claim, while the paper proves behavior only for honest producer
  outputs or silently changes an argument, unit, tuple shape, branch result, or
  state field.

When the paper's main theorem explicitly concerns a composed construction,
iterated state, multi-mode wrapper, or variable-length transform, include a
composition chain when it is central to the security result. Prefer this over a
local prose, coefficient, or notation candidate when the composed claim is the
paper's central security result. Write it as **claim -> caller inputs or
prestate -> callee premise or transition -> output and poststate -> next
consumer or finalizer -> proof premise**.

For ordinary chain types, write **claim -> definition predicate -> producer ->
consumer -> proof premise**. Record the required invariant in semantic terms,
not just as a syntactic type. Examples include ordered party roles, canonical transcript
order, common subgroup membership, exact group order, encoding injectivity,
state version, and distributional independence.

## Test Whether a Defined Relation Is Preserved

When a correctness or security definition classifies two objects as matching
or equivalent, treat its relation as a proof obligation for every consumer
that must return the same result:

1. Expand the literal predicate and list which role, direction, identity,
   order, phase, or state fields it compares and which it ignores.
2. Expand every equality-sensitive consumer, including the complete KDF input,
   associated data, session identifier, verification tuple, and state-update
   index. Do not summarize an ordered tuple as merely containing the same
   values.
3. Construct the smallest paper-permitted pair that the predicate relates:
   swap an order, cross two flows, reuse a permitted identifier, or choose
   another boundary case only when the activation and completion rules allow
   it.
4. Execute both sides through output or rejection. If the definition requires
   equal outputs, show either the algebraic equality or the precise differing
   input that removes any equality guarantee.
5. Tie the result to the universal correctness clause or exact theorem. A
   single honest in-domain counterexecution can refute universal correctness;
   it need not recover a secret or break a computational assumption.

Do not infer a same-role, reordered, or crossed execution from notation alone.
Show that the paper's message-delivery, activation, state, and completion rules
actually admit both objects and that any claimed matching predicate applies.

## Execute Security-Boundary Algorithm Contracts

Use this check when a main correctness or security claim depends on a
decryption, decapsulation, parser, decoder, recovery routine, verifier, oracle
handler, or simulator response. These algorithms often receive a broader set
than an honest producer emits. A declared input type therefore does not by
itself establish total behavior, and an honest-only correctness calculation
does not establish behavior on game-permitted adversarial inputs.

For one central algorithm family, make a compact executable-contract ledger:

`semantic branch | value and producer | governing model restriction | domain, shape, length, and unit | entry state and dominating path | guard or parser | operation | returned value, error, and poststate | next consumer or postcondition`

Then execute the contract:

1. **Type the whole call.** Expand tuple positions, encodings, bit and byte
   lengths, exact-weight or bounded-weight sets, canonical representatives,
   error symbols, and state fields. For an encoding and claimed inverse, compare
   source and target cardinalities and identify whether the caller uses the
   whole declared domain or only the honest image. Trace every direct producer,
   including decoder outputs and loop-carried values; check that every reachable
   branch assigns all returned fields and state used later.
2. **Resolve the executable path and admissible domain.** Do both parts before
   substituting a candidate into a downstream call.

   - Starting from the printed initialization and selected inputs, execute each
     path-changing assignment, loop condition, and guard that dominates the
     candidate endpoint. Preserve exact equality or inequality symbols and
     indentation; confirm ambiguous security-critical control flow in the
     normative artifact. If the path returns, rejects, skips the call, or makes
     no progress, that later endpoint is not evidence about the literal
     execution. A mismatch at that endpoint may still be a specification defect
     exposed by a minimal repair, but name the repair first and keep every
     repaired execution and consequence separate from the printed path.
   - Intersect the handler's syntactic input set with restrictions imposed by
     the named definition, adversary class, theorem preamble, corruption or
     freshness convention, and explicitly imported model. Such restrictions
     can constrain admissible algorithms or query sequences without appearing
     as redundant handler-side state or rejection code. Do not report a missing
     handler guard from a witness outside that effective set. Reopen the surface
     if a witness satisfies all inherited restrictions, the claim expressly
     ranges beyond them, or a proof step still fails on admissible inputs.
3. **Build the smallest branch basis.** Derive rows only from semantic
   partitions authored by the paper. A row is material when a mode or sentinel,
   minimum or next nontrivial length, first or later iteration, initialization
   or repeated state, success or rejection transition, or forward/inverse
   direction changes a producer, guard, operation, return shape, poststate,
   acceptor, or theorem premise. Select the smallest legal representative for
   each different contract. Use a pair when the claimed property is itself a
   round trip, cross-mode separation, replay rule, or state-transition
   relation. One execution may discharge several rows; do not take a Cartesian
   product. Collapse two rows only after literal substitution or a proved
   invariant shows that their complete contracts agree.
4. **Run the honest representatives.** Substitute values from honest setup and the
   honest producer through parsing, inversion, decoding, validation,
   re-encryption, acceptance, output, and the next state or protocol round. Use
   the construction equations rather than citing its correctness theorem. An
   admitted honest execution that is undefined or rejects can directly refute a
   universal correctness claim. Check that every value consumed after a join or
   unconditional return is assigned on each reachable selected branch.
5. **Run the adversarial boundary representatives.** Only when the formal game
   or public interface exposes the call, choose the smallest syntactically legal
   values outside the honest image or perturb one challenge coordinate while
   preserving every query restriction. Useful candidates include zero or
   identity values, noncanonical encodings, lower-weight decoder outputs,
   out-of-range recovered values, and a one-coordinate ciphertext change.
   Execute every guard, inverse, decoder, validity equation, re-encryption
   comparison, novelty rule, and error branch in printed order. Prove challenge
   distinctness when the game requires it. If acceptance is algebraic or the
   same key or state appears in several outputs, use the adversarial-contrast
   procedure below rather than treating an arbitrary perturbation as coverage.
6. **Carry the result to an observation.** Distinguish three outcomes. An
   unassigned value, impossible inverse, wrong-typed call, or missing branch may
   make the printed algorithm or experiment undefined. A defined rejection or
   abort becomes security-relevant only if the adversary observes it and the
   resulting signal has a quantified relation to a protected value. Acceptance
   or released output becomes an attack only after its exact game consequence,
   probability, and cost close. Do not convert unspecified malformed-input
   behavior into a chosen-ciphertext oracle by assumption.
7. **Compare real and simulated contracts.** Match argument order, output type,
   tuple arity, sampling order, initialized tables, branch coverage, and
   poststate. Follow the same returned object into extraction or the next game
   stage. Matching one marginal value does not repair an omitted public field,
   stale stage output, or checkable relation in the complete view.
8. **Test the local repair.** Check surrounding prose, explicitly imported
   algorithms, and the normative artifact for a domain rejection, inverse,
   re-encryption check, tuple permutation, or branch assignment that repairs the
   literal pseudocode. Re-execute the witness after that narrow repair. If the
   consequence disappears, scope the finding to the printed specification or
   proof; if an independent accepted execution remains, analyze it separately.

This is not a paper-wide lint pass. Apply it to one algorithm family that
directly feeds a main claim, and follow only its direct producers, callers,
material branch rows, and consumers. If every selected representative satisfies
the contract and the residual rows are equivalent under a paper-visible
invariant, move on. Send a retained mismatch to
[claim closure](../claim_closure/experience.md) for legality, probability,
dependency, and reporting scope.

## Probe Public Relations for Adversarial Degrees of Freedom

Use this extension when the selected main-claim interface exposes a public
verification, linking, reconstruction, identification, aggregation, or output
relation and the paper's game permits chosen submissions or repeated
observations. Also use it when a proof relies on that relation having a unique
response, full rank, binding, or fresh independent support. A successful honest
execution establishes correctness on the producer image; it does not establish
that the public acceptance set contains only that image.

Make one compact contrast ledger:

`relation | fixed secret or state | public fixed terms | adversary-chosen or derived terms | fresh coins | legal observations | target change`

Then execute the relation adversarially:

1. **Normalize the actual equation.** Substitute the construction's produced
   values and expand every verifier, hash, counter, coefficient, and final
   transformation. Preserve tuple order, noncommutative operation order,
   modulus, subgroup, representation, and conditioning. Classify each term by
   when it is fixed and whether the adversary knows, chooses, or can query it.
2. **Derive a contrast equation.** Compare an accepted object with one proposed
   modification, or subtract, divide, or compare two paper-permitted transcripts
   that reuse the decisive key or state. Search only transformations suggested
   by the printed algebra: a zero or identity choice, sign or inverse symmetry,
   permutation, public shift or rescaling, cancellation of public offsets,
   repeated randomness or counters, a kernel element, or a rank deficiency.
   These are prompts for solving the selected relation, not a paper-wide list to
   enumerate.
3. **Prove constructibility.** Give formulas for every changed field using only
   public values, admitted malicious choices, or legal oracle outputs. For a
   multi-transcript relation, verify that the game really keeps the relevant
   secret, state, randomness, nonce, or challenge component fixed or related.
   Do not replace an unknown secret with a convenient scalar, assume a discrete
   logarithm, or infer a computable kernel from dimension counting alone.
4. **Execute the decisive consumer.** Recompute hashes and derived fields, run
   registration and domain checks, substitute the complete modified object into
   the printed equality, and then check freshness, novelty, target identity,
   oracle restrictions, and the terminal winning predicate. If the same
   relation feeds several independently claimed games, close each game with its
   own permissions rather than transferring the first result.
5. **Quantify the surviving condition.** State any invertibility, rank,
   weak-key, collision, subgroup, or exceptional-value condition and its
   probability under the paper's actual sampler. Distinguish an all-key attack,
   a non-negligible key class, an excluded class, and a negligible bad event.
   Connect repeated samples to a legal query budget before claiming recovery or
   amplification.

Reject or narrow the candidate when canonical encoding, a validated hash or
commitment, key registration, independent fresh randomness, a uniqueness
lemma, or an exact domain restriction blocks the contrast. Check that all
algebraic operations exist in the paper's domain and that the adversary model
permits the required computation; for example, do not use a quantum kernel
algorithm in a classical-only model. If the candidate needs a specially chosen
primitive or wrapper, instantiate its full algorithms and prove that it meets
the theorem's premises. A failed uniqueness or rank proof remains a proof gap
unless a constructible accepted object or observable output closes. An honest
rejection remains a correctness defect unless a separate game execution turns
the same equation into an attack.

One failed perturbation is not a proof that the acceptance set is sound. Mark
this selected relation aligned only when the paper supplies a binding,
injectivity, uniqueness, or representation argument covering the adversary's
permitted domain, or when the normalized equations themselves establish it.
Send every surviving contrast to
[claim closure](../claim_closure/experience.md) for probability, resource,
repair, and consequence closure.

## Trace Composite Objects Field by Field

Use this check when a main security or correctness claim consumes a composite
signature, proof, certificate, transcript, ciphertext, state, or history. It is
especially useful for sequential aggregation, recursive verification,
rerandomization, and transforms claimed to output a fresh distribution.

Make a compact field-lineage ledger:

`field or coordinate | producer and source coin | adversary control or knowledge | carried or transformed value | later hash, challenge, or validation | acceptance or distribution obligation`

Then audit the decisive surface:

1. **Expand the whole object once.** List every field that reaches the central
   consumer and every independently sampled source coordinate that determines
   its distribution. Do not compress distinct coins into “the randomness” or a
   prior aggregate into “the history.” Group fields only after proving that the
   same equation, binding, or refresh rule covers them.
2. **Check binding coverage.** Mark whether each security-relevant field is
   committed directly, is uniquely determined by committed fields and validated
   equations, or is not bound. For an aggregate or recurrence, unroll the
   shortest two-step history: record which prior fields the new signer or
   transformer checks, which fields the next challenge commits to, and which
   fields the final verifier carries backward. A hash of messages or a visible
   projection does not automatically bind an omitted tail, prior key, order, or
   state component.
3. **Test one-coordinate freedom.** Starting from an honestly produced or
   legally queried object, vary one allegedly unbound component while keeping
   the bound projection fixed. Recompute only values the adversary knows or can
   obtain under the paper's setup and key-control rules. Then execute every
   recurrence, validator, final acceptance equation, novelty condition, and
   winning predicate. If malicious keys are in scope, establish that the chosen
   key is well typed and passes every printed key check.
4. **Check fresh-output coverage.** When a transform is claimed to match a
   freshly sampled object, compare each independent source coordinate with its
   transformed counterpart. Test an admitted boundary value such as zero for
   each coordinate whose update is multiplicative, deterministic, or inherited.
   State an observable support event and its probability under both the
   transformed and fresh distributions. One refreshed coordinate does not prove
   that the complete output is fresh.
5. **Trace only material consumers.** Continue to another field or adjacent
   consumer only when it can independently change a main claim or the strongest
   supported conclusion. Otherwise send the executed mismatch to claim closure
   and end this candidate branch. Return to the workflow's residual search loop
   after closure, resume at the next untested row of this field-lineage pass,
   and complete its paper-derived residual scope before switching to a proof or
   model lens. Ending a branch does not end the audit.

Absence from a hash input is not by itself a flaw. Discard the candidate when a
canonical encoding, injective parser, validated algebraic equation, prior proof,
or explicit key-registration rule uniquely binds the field. Also discard an
attack claim when the alternate history is not constructible with the
adversary's resources, fails an earlier check, is excluded by freshness, or
changes only ignored metadata. A support mismatch may refute an exact
fresh-distribution claim without yielding a forgery; report that narrower
conclusion unless a complete game execution closes.

## Stress-Test Staged Admissibility and Freshness

Use this check when a security game filters sources, adversaries, sessions, or
transcripts through a side condition and then gives a later algorithm more
information. Typical side conditions concern prediction, high entropy,
leakage, freshness, prior queries, or corruption timing. Write the chain as
**claim -> first-stage coins and oracle queries -> leakage or transcript ->
admissibility experiment -> later-revealed resource -> distinguishing or
winning output**.

Build a stage ledger containing:

- the branch bit, sampling order, and oracle state seen by the first stage;
- the exact object the admissibility checker must output, predict, or avoid,
  plus all of that checker's inputs and oracles;
- every field in the leakage, transcript, or challenge fixed before the later
  reveal;
- the key, state, corruption output, oracle, public parameter, or structured
  query available only in the final game; and
- the final algorithm's output type, winning predicate, running-time class,
  and probability baseline.

Then test the definition rather than its informal motivation:

1. **Compare tasks, not labels.** Determine whether the side condition forbids
   recovering a hidden object, predicting a query, distinguishing a branch,
   testing a relation, or producing an accepted tuple. These are different
   tasks. In particular, computational difficulty of outputting an object does
   not imply that every efficiently produced transcript is semantically useless
   once a key or state is revealed.
2. **Search the stage boundary.** Use the paper's quantified source or
   adversary interface to choose a legal hidden value and form an earlier
   transcript from its oracle response or produced object. Test whether that
   transcript can encode a commitment, ciphertext, predicate, algebraic
   relation, or other protected test that the later resource activates without
   letting the admissibility checker output the hidden value. Do not require
   the paper to present this candidate; do require its algorithms, domains, and
   efficiency to fit the literal universal quantifiers.
3. **Prove admissibility separately.** Analyze the same first-stage algorithm
   in the exact admissibility experiment. Bound direct guessing and searchable
   domains, account for its random-oracle or comparison branch, and give the
   reduction or hybrid needed to show that every allowed checker still fails.
   If the candidate uses a cryptographic primitive or wrapper, define the
   relevant interface and security premise and establish that the paper's
   quantifiers permit it. A claim that the leakage “hides” the value is not
   enough.
4. **Execute the target game separately.** Give the later algorithm only the
   resources printed by that game. Run both challenge branches, show how the
   fixed transcript and late resource are combined, and calculate the winning
   probability or advantage. Confirm that the algorithm can emit the required
   output type and that all stages are polynomial time when the definition
   requires it.
5. **Scope the consequence.** A successful admissible adversary can refute the
   written definition or a claimed realization. If a downstream theorem merely
   assumes an object satisfying that definition, infeasibility or implausibility
   of the assumption does not by itself falsify the conditional implication.
   State conditional primitive assumptions and affected variants explicitly.

Discard the candidate when the admissibility checker already receives the
decisive late resource, the leakage exposes an enumerable or directly
predictable object, the target game never releases the activating resource, or
the custom counterfamily is incompatible with the paper's domains or
quantifiers. Also distinguish a weakness in the formal side condition from a
proof that merely fails to establish that a particular constructed source
satisfies it.

An explicit deferral to a full version is a boundary around absent proof steps,
not around definitions, games, algorithms, or sketch claims printed in the
available paper. Continue executing those visible objects. In a proof sketch,
trace each algorithm identifier and argument tuple back to the construction
interface. If an undefined or mismatched call has one clear local substitution
that restores the claimed distribution, report only the written sketch defect
unless an independent game execution survives the repair.

## Preserve the Actual Algebraic Representation

Type compatibility is weaker than algebraic compatibility. For every central
acceptance equality:

1. Trace each input back to its sampler, hash codomain, setup algorithm, or
   validator, including the paper's concrete global instantiation.
2. Record the structure guaranteed for every admitted value: group and order,
   subgroup, generator relation, torsion component, encoding, and distribution.
3. Substitute the honestly produced values into the complete verifier equation
   before introducing discrete-log notation. Write two values as powers of one
   generator only after the paper establishes that they lie in the same cyclic
   subgroup.
4. If the ambient representation has independent components or multiple
   subgroups, check the equality componentwise. Calculate the probability that
   independently sampled values satisfy any extra relation the proof needs.
5. Test an honest execution first. If a required rejection, revocation,
   decryption, or agreement check already fails there, this is a correctness
   failure rather than merely a simulator gap.

A proof sentence calling values "generators" or asserting an exact recognizer
does not supply a missing common-subgroup or distribution premise. Conversely,
do not report a mismatch when the paper defines the ambient group as cyclic,
restricts the hash range to a common subgroup, validates membership, or proves
the needed representation lemma.

## Re-prove Composition and State Invariants

Use this section only for the conditional replacement chain above. Select one
decisive call or state path feeding the main claim, and make a transition
ledger with these fields:

- the caller's actual inputs and prestate, including their joint distribution
  or algebraic relation rather than only their individual types;
- the callee theorem's literal premises, including independence, freshness,
  domain, length, and prior-state conditions;
- the value released before any update, the complete poststate, and any error
  status; and
- the next call, sibling mode, finalizer, or security game that consumes those
  values.

Then substitute the smallest paper-permitted execution through the ledger:

1. **Composition premise.** Re-establish every local theorem premise for the
   values at the actual call site. Outputs derived from a common input, reused
   randomness, a refresh step, or an earlier call can be related even when each
   marginal has the expected form. Conversely, shared ancestry alone does not
   prove dependence; derive the relation or identify the missing composition
   lemma. Check all central call sites only if the same premise is reused.
2. **Output/state order.** For a forward-, backtracking-, compromise-, ratchet-,
   or stateful-authentication claim, unroll the shortest permitted request or
   block through output generation and the post-output update. Include the
   empty or absent optional-input branch when admitted. After exposing exactly
   the state allowed by the game, test whether it verifies, reconstructs, or
   predicts the immediately preceding or following protected value. Run the
   paper's winning condition; a suggestive state equality is not yet a break.
3. **Sibling branch or mode.** If one primitive exposes several modes or
   stateful sub-oracles over a shared object, keep the challenge-bearing fields
   fixed and vary the selector or branch-specific fields once. First prove the
   sibling query is available and distinct from the forbidden challenge under
   the literal game. Then execute parsing, authentication, state mutation, and
   protected-output release in their printed order. Discard the candidate if a
   binding check rejects before the relevant output.
4. **Iteration and finalization.** For a variable-length hash or block-iterated
   construction, compare the shortest pair using an admitted neutral, zero,
   repeated, empty, or full-boundary block. Track block alignment, padding,
   counters, and state components through finalization. A local collision or
   fixed state matters only if it survives the complete output transform and
   yields a correctness failure or a legal distinguishing, recovery, or
   forgery experiment.

If one transition and boundary perturbation align, deprioritize that path and
continue only when another paper-visible state or composition boundary is likely
to affect a main claim. If actual call inputs violate only an unproved premise,
report a composition proof gap. Claim a construction break only after the full
game schedule, final output, success probability, and resource bound close.
Check whether an explicit composition theorem, domain separator, length
encoding, validation step, or update rule repairs the apparent mismatch before
retaining it.

## Compare the Proof Contract

After the direct substitution, inspect the proof step that transfers the local
operation to the theorem. List every property it uses beyond the declared
interfaces: canonical ordering, role separation, injectivity, full rank,
common-base representation, independence, or exhaustive cases. Locate a paper
statement that establishes each property for the values actually produced.

Classify the consequence precisely:

- If an admitted honest execution violates a formal correctness condition,
  report the false written correctness claim and its dependent security use.
- If only the reduction assumes an unstated invariant while the real algorithm
  still works, report the proof obligation and do not call it a construction
  attack.
- If the alleged mismatch disappears after applying an explicit canonicalizer,
  domain restriction, imported convention, or proven lemma, discard it.
- If a local repair changes the predicate, hash range, encoding, or algorithm,
  scope the finding to the original construction and re-check the repaired
  interface before discussing downstream claims.
- If a full proof is deferred, do not report its absence as a flaw. Test every
  visible definition and sketch interface, and limit a locally repairable
  identifier or argument mismatch to the printed proof step.

## Candidate-Bounded Evidence Gate

This is a focused search pass, not a demand to type-check the whole paper.
When a selected chain aligns, record the result and move to another residual
high-consequence interface relevant to a main claim. Do not keep minor notation
mismatches found along the way unless they independently affect a main claim.
Send any retained candidate through
[claim closure](../claim_closure/experience.md).

This experience may stop a chain or reject a candidate, but only the workflow's
paper-level saturation rule may stop the audit.

The report should cite the exact definition predicate, producer range or state,
consumer equation, theorem or proof dependency, and the full substituted
execution. Confirm decisive notation against the normative artifact. State the
parameter or representation scope and the natural repair, and distinguish
"not guaranteed equal" from a proved unequal output when randomness or an
unspecified function prevents a deterministic conclusion.

See the [distilled observation note](raw_sources/distilled_observations.md) for
the provenance of this reusable search tactic.
