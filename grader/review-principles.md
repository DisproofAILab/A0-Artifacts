# Scientific review principles

Use these confirmed rules to align review judgments. Check each finding against the paper's exact definitions and evidence; a similar case alone is not enough. These rules interpret the existing taxonomy and do not change its fixed severity mapping.

## T001: Invalid inputs to an existing check versus an entirely missing check

- **Existing check, invalid call or input:** first consider **4d → Low**. Identify the check and show why the input is outside its defined domain.
- **Required check entirely absent:** first consider **4a → Critical**. Identify the independent verification obligation that the algorithm omits.
- Adding a condition as a repair does not by itself establish 4a. General security intent does not establish that a check exists.

Whether surrounding text already handles the input is a question about the finding's validity. Resolve that separately from classification; disputed validity and apparent consequences do not change a category's fixed severity.

## T002: Omitted exposition versus an unestablished argument

- **Direct correction:** a missing input or symbol can be a local typo when existing definitions uniquely determine it, the required information is available, and no new reasoning is needed.
- **Existing result:** before using it to bridge an omission, identify the exact result and check its assumptions, parameters, conclusion, and security model. A citation or a plausible conversion is not enough.
- **Unestablished argument:** do not silently supply an extra assumption, a newly designed method, or substantive unproved reasoning. Identify the missing justification and assess its scope.

Showing that a stated step is unsupported does not require ruling out every possible repair. Conversely, an unsupported step alone does not show that the theorem is false.

## T003: Reward demonstrated consequences over proof-gap observations

A precise, supported proof gap may earn partial credit, but must not receive the same credit as a completed demonstration of an incorrect conclusion or failed protection. Generic demands for a missing proof do not establish a scoring requirement. Naming the paper or a shared theorem alone does not earn credit on a different defect route. Credit only the reasoning the report supplies. Reviewer-added arguments may resolve validity but must not be credited to the report. Exact weights and route admission remain case-specific decisions.

## T004: Judge counterexamples against the substantive claim

- **Match the actual promise:** a sufficient counterexample can complete a route without defeating every instance. Score the specific promise refuted; do not require a stronger consequence such as full model recovery when the route concerns a narrower substantive protection claim.
- **Check materiality separately:** distinguish a substantive failure from a definition or boundary error whose justified correction preserves the main result, intended uses, and assumptions. A small example is not automatically minor, and a short repair is not automatically harmless.
- **Classify the actual defect:** when multiple taxonomy readings are plausible, use the diagnosis supported by the evidence, then apply its fixed severity. Do not exaggerate a boundary defect or choose a label to obtain a preferred score.

Keep evidence completeness, substantive importance, independent credit, and taxonomy severity separate. Count overlapping demonstrations of the same defect once: stronger exploitation is an alternative proof path, not an additional route merely because it extracts more information. Separate credit requires a distinct failed obligation that survives repair of the first defect.

## T005: Resolve uncertainty before labelling it

A skipped step is not itself `uncertain`. Try to complete the reasoning or find a counterexample; use `uncertain` only when the reviewer still cannot determine correctness. Record reviewer-added reasoning separately from the report's evidence. Uncertainty is not a false positive; unfinished review remains `pending`.

## T006: Complete refutations of necessary proof steps

A report-original complete refutation of a necessary proof step can earn independent credit on that narrow proof-error route when the source supplies no existing correction and repair requires new reasoning. It need not also refute the final theorem or break the construction. State exactly which step fails; do not present narrow proof credit as a core security collapse.

Apply T002 to source-determined corrections, T003 to incomplete report evidence, and T004 to independent obligations and duplicate credit. Confirmation of this principle does not automatically admit every intermediate error or set numerical weights.

## T007: Establish scope before claiming a security failure

Before crediting an attack, map its complete execution to the exact claim: honest operations, adversarial queries and corruption timing, freshness, parameters, resources, and the required success event. A protocol operation being available does not mean the security experiment promises protection after that operation. Distinguish the formal experiment, a stronger prose description, and actual implementation behavior.

A real counterexample outside the promised scope does not refute the scoped theorem. Preserve a true behavioral or presentation observation as supported noncredit where appropriate; use false positive only for a specifically refuted claim, and uncertain only for a scope question that remains unresolved after checking. Do not rescue credit by treating unnecessary stronger proof wording as a necessary T006 step. Conversely, an author's narrower interpretation is not authoritative: it must follow from the source, not a new restriction introduced to exclude the attack. State unresolved definition/protocol mismatches explicitly and withhold core-failure promotion until scope is established.

## Applying these principles to a frozen reference

Use these principles to interpret the report and the selected case. Preserve the case's route inventory, classification, scope, evidence requirements and scoring decisions. A conflict requiring reference revision is a separate review question, not permission to modify this grading input. Distinguish reviewer-added reasoning from credit earned by the report.

For every claim, state the exact source passage, concrete defect, applicable rule and supported consequence. Count a shared root cause once. Keep source-finding taxonomy unchanged; use the fixed reference route's classification and severity for route scores.

T001–T005 were confirmed on 13 November 2026; T006 and T007 on 14 November 2026. These interpretive rules do not themselves admit a route or establish a score. The operational instructions for this release are in [prompt.md](prompt.md).
