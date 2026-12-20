# INVARIANTS: offer-designer

Each invariant states a required property, its observable violation, its status and verification appropriate to that property. Verification examines actual artifacts, operations or observations. Use the lightest suitable checks that establish the required properties and strengthen the usable result.

Status: **Enforced**, invalid construction or transition is prevented within the stated boundary; **Verified**, the stated check establishes the property under relevant premises; **Assumed**, correctness depends on a named condition not established here. These are verification statuses, not labels required on the worker's prose.

Notation: `D` = the owned document paths and their candidates (`venture/{v}/strategy/offer-catalogue.md` and the same paths under `_candidate/`), supporting monetization candidates, evidence and requested standalone results within PROFILE authority; `T` = scratch scope; `U` = none. `RM`, `OFR`, `PRC`, `RUL` are the exchange, offer, price and rule records; `unit(x)` is the charging unit token of a record; `check` is `python3 workers/strategy/.group/tools/check.py venture/{v}/strategy --owner-material {paths}` on the working view; `commercial` is `python3 workers/strategy/.group/tools/commercial.py`.

## Domain invariants and laws

### I1 Exchange coherence

**Property.** For every exchange `RM`, the payer, purchase event, entitlement and charging unit describe one purchase: the payer is the party whose money pays for that entitlement, the event triggers that payment, and the unit is what the payment counts. Every offer except a free component references exactly the exchanges it implements, and its entitlement is the exchange's entitlement or a stated part of it.

**Violation signature.** A "licence" whose entitlement implies indefinite updates or hosting (an access period sold as a one-off); a payer who is not the party with the budget; an offer whose entitlement includes something its exchange does not charge for; an offer with no exchange.

**Status.** Verified per request by specialist evaluation; offer → exchange references Enforced by `check` rule REF.

**Verification.**

- Class: specialist evaluation; structural for references.
- Target and method: the candidate `revenue-model` and `offer-catalogue`; for each exchange, read the four roles, the event, the entitlement and the obligation together and test whether one purchase is described; run `check` for REF.
- Acceptance: every exchange describes one coherent purchase; every non-free offer references an exchange; REF reports no error.
- Evidence: the request's work-result (evaluation note and `check` output).
- Correction owner: design-revenue-model for the exchange, design-offers for the entitlement; recheck price-book.

### I4 Every offer states what it makes possible for its buyer

**Property.** Each offer connects a valuable buyer possibility to its entitlement, customer contribution and path to first value. Packaging and price reasoning preserve that useful outcome.

**Violation signature.** The offer is a list of features or deliverables; the buyer cannot tell what they can accomplish; first value requires an undisclosed contribution.

**Status.** Verified by specialist evaluation per request.

**Verification.**

- Class: specialist evaluation; structural where the group check applies.
- Target and method: Read Offers, Delivery and first value and the pricing rationale as the target buyer; trace possibility → entitlement → customer action → usable result.
- Acceptance: A buyer can explain the outcome, what they receive and how to reach first value; the entitlement can deliver that outcome under its stated conditions.
- Evidence: the candidate, cited owner material, check output and evaluation in the request's work-result.
- Correction owner: design-offers; recheck design-revenue-model and set-prices.

### I5 Deliverable promises

**Property.** Every element an offer promises is available now, or sold on a stated future condition; an offer with status `available` includes only available capability. A roadmap capability never enters an entitlement silently.

**Violation signature.** An available offer whose entitlement includes a planned capability; a delivery claim with a number and no basis; a future offer listed as available.

**Status.** Verified per request by specialist evaluation against `documentation`, `roadmap` and owner material.

**Verification.**

- Class: specialist evaluation.
- Target and method: each row of Offers and Delivery and first value against the capability sources; check quantitative delivery claims for a basis.
- Acceptance: every promised element has an availability basis or a stated future condition.
- Evidence: evaluation note in the work-result.
- Correction owner: design-offers; positioning-strategist rechecks frame expectations.

### I7 Constructs have a customer reason

**Property.** Recurrence, tiers, variants, bundles, entry offers, trials, guarantees and anchors each carry a decision-relevant purpose and delivery condition. A subscription requires something recurring for the customer; a tier requires a distinct need, entitlement, purchasing condition or delivery cost; an anchor requires an accurate comparison.

**Violation signature.** A subscription justified by predictable revenue alone; three tiers with cosmetic differences; a guarantee on a delivered service; an anchor to an inflated or unsourced price.

**Status.** Verified per request by specialist evaluation.

**Verification.**

- Class: specialist evaluation.
- Target and method: Charging mechanics, Variants and conditions, Commercial rules; for each construct, find its stated purpose and condition.
- Acceptance: each construct has a customer reason; a simple direct offer is accepted without added constructs.
- Evidence: evaluation note.
- Correction owner: design-revenue-model for recurrence; design-offers for packaging; set-prices for anchors.

### I9 Compared with the real alternative

**Property.** The revenue model states its strongest alternative arrangement and the condition that would favour it; each offer states why it beats the buyer's actual alternative; each price is reasoned against the buyer's reference on equivalent scope and time.

**Violation signature.** No alternative arrangement; an offer justified by its own features only; a price compared with a competitor's price for a different scope or period.

**Status.** Verified per request by specialist evaluation.

**Verification.**

- Class: specialist evaluation.
- Target and method: Economics and alternatives prose, Offer logic, Pricing choice and the differentiation references.
- Acceptance: each comparison names the alternative and the scope basis.
- Evidence: evaluation note.
- Correction owner: the skill owning the document.

### I10 Useful exchange

**Property.** Every offer connects a real or hypothesized recipient job, payer value, subject, rights, payment and feasible end-to-end delivery.

**Violation signature.** Feature list, duplicate subscription names, absent payer or broken buyer path.

**Status.** Verified per request.

**Verification.** Class: specialist evaluation. Target and method: Read C1/C2 and walk an intended recipient through inputs, delivery and obligations. Acceptance: the property above holds for the actual result. Evidence: retain the exact input, result, command output or review finding in request evidence. Correction owner: Revenue Designer for buyer and exchange, Offer Designer for scope; recheck affected descendants.

### I11 Scope and obligations

**Property.** Rights, support, hosting, resource payment, termination and existing commitments remain distinct and accounted for.

**Violation signature.** Buyer API account implies self-hosting; one-time payment hides indefinite hosting; old rights silently removed.

**Status.** Verified per request.

**Verification.** Class: specialist evaluation. Target and method: Inspect exact C1/C4 terms and all relevant cohorts, parties and cost causes. Acceptance: the property above holds for the actual result. Evidence: retain the exact input, result, command output or review finding in request evidence. Correction owner: Offer Designer; recheck affected descendants.

### I12 Exact meaningful economics

**Property.** Quantities carry source/status, unit, currency, horizon and exact offer revision; accrual, cash, contribution and project result remain distinct.

**Violation signature.** Unknown cost becomes zero, shared expense counted twice, free use omitted or finite model proves indefinite viability.

**Status.** Verified per request; exact numeric primitives Enforced by economics.py.

**Verification.** Class: specialist evaluation. Target and method: Execute actual pricing/timeline cases; inspect recognition, allocation, future obligations and unknowns. Acceptance: the property above holds for the actual result. Evidence: retain the exact input, result, command output or review finding in request evidence. Correction owner: Pricing Strategist or the calculator maintainer; recheck affected descendants.

### I15 Closed repair

**Property.** Diagnosis changes its causal source, recalculates affected terms and preserves acquired rights in transition.

**Violation signature.** Repeated discounts without diagnosis, invalid bill uncorrected or new terms applied retroactively.

**Status.** Verified per request.

**Verification.** Class: specialist evaluation. Target and method: Exercise triggering symptom and inspect corrected C1/C2/C4 and monitoring criterion. Acceptance: the property above holds for the actual result. Evidence: retain the exact input, result, command output or review finding in request evidence. Correction owner: Offer Designer and affected skill; recheck affected descendants.

### I16 Independent and composable

**Property.** Each skill accepts necessary meaning directly; optional atlas input retains identity and conditions while Revenue Designer owns the recommendation.

**Violation signature.** Atlas installation required, compatible result regenerated from scratch or consumed proposal becomes observation.

**Status.** Verified per request.

**Verification.** Class: specialist evaluation. Target and method: Walk a standalone narrow skill, full early-stage case and exact atlas-snapshot consumption. Acceptance: the property above holds for the actual result. Evidence: retain the exact input, result, command output or review finding in request evidence. Correction owner: owning skill/interface; recheck affected descendants.

## Contract invariants

### C1 Ownership and write scopes

**Property.** Input snapshots and unrelated state remain unchanged. Writes are confined to `D`, `T` and any declared `U`. An authorised update affects only worker-owned targets. Corrections to another owner's state are prepared for that owner through the declared interface.

**Violation signature.** Input snapshot changed; an unrelated object was modified; a write exceeded its declared scope; another owner's state was silently corrected.

**Status.** Verified per request by comparison of writes with the declared scopes.

**Verification.** Class: structural. Method: record the current revisions and relevant write scope at intake, then compare the actual writes with `D`, `T` and any declared `U`; confirm input snapshots and unrelated state are unchanged. Prepare corrections outside offer-designer's ownership for the named source owner. Evidence: intake revisions and the work-result's write list; endpoint equality establishes preservation at those endpoints. Correction owner: the operation that wrote out of scope.

### C2 Request distinction and update integrity

**Property.** Creation confirms that its target is absent and does not overwrite another result. An update has an explicit owned target, is based on its current revision and preserves unrelated content. Request inputs, outputs and material changes remain distinguishable. Creation needs no prior instance.

**Violation signature.** A collision overwrites a prior result; an update target lacks authority; its base moved without reconciliation; unrelated content changes; a result cannot be tied to its request; creation is blocked merely because no prior instance exists.

**Status.** Verified through creation or update preflight and final comparison.

**Verification.** Class: structural. Method: creation checks that the target is absent; inspect `_candidate/` for another change before writing. For updates, compare the target's current revision with the revision read using `strategy_docs.py rev`, reconcile movement and inspect the candidate for unrelated changes. Tie each output to its request. Evidence: preflight revisions and work-result. Correction owner: offer-designer's delivery step.

### C3 Canonical sources and derived representations

**Property.** Each object has one declared authority for its concern. Deterministic exports are regenerated from canonical sources. Accepted nondeterministic candidates are retained with relevant inputs and settings. Derived representations preserve their source relationship; exact regeneration is claimed when a supporting mechanism establishes it.

**Violation signature.** An export disagrees with its source; an unrecorded edit changes a derived representation; a generated result is claimed reproducible without a supporting mechanism; competing authorities govern the same concern.

**Status.** Verified for canonical documents and regenerated views; generated prose is retained with its inputs.

**Verification.** Class: structural and computational. Method: treat the owned Markdown as canonical, retain the selected candidate and consumed revisions, for definition changes regenerate the group view with `workers/strategy/.group/tools/view.py` and compare using `--check`. Inspect source relationships for any generated material; exact replay is asserted only for a checked deterministic operation. Evidence: candidate, Built from, work-result and view check output. Correction owner: offer-designer's generating operation or canonical source.

### C4 Faithful intent and factual accuracy

**Property.** The owner's purpose, convictions, ambition and decisions retain their meaning and authority through the work. Material factual claims have support appropriate to their consequences. Computations use valid inputs and methods; observations record relevant conditions. Designs, proposals and working assumptions are identifiable where the distinction affects a decision, expectation or action. Convictions, ambitions and useful constructions are expressed directly. Relevant context and references carry detailed support.

**Violation signature.** Owner intent is treated as a factual assertion requiring proof; ambition or an idea loses substance through blanket qualification; a factual claim is fabricated or materially unsupported; a calculation has invalid premises; a proposed result is presented as an observed outcome; a consequential assumption is concealed; repeated labels obscure the usable meaning.

**Status.** Verified by specialist evaluation of governing intent and factual support; computational checks establish their declared subset.

**Verification.** Class: specialist evaluation; computational where applicable. Method: compare the owned result with owner material for purpose, convictions and ambition; inspect consequential factual support, calculations and assumptions through the group's document check and the worker's tools. Evidence: source passages, command output and the request's evaluation in its work-result. Correction owner: the skill that interpreted, constructed or stated the material.

### C5 Coherent execution and dependencies

**Property.** Every PROFILE operation has an actual executor. Composed operations satisfy postcondition-to-precondition, or pass through a declared check or adapter. Specialist decisions use their methods; specified operations use executable capabilities. Required dependencies resolve before dependent execution. Substitutions preserve interface meaning, effects and acceptance. Available resolution, construction and independent work proceed within their inputs and authority.

**Violation signature.** An unexecuted capability is declared available; a generic instruction conceals a missing specialist method; a calculation is inconsistent; an actual dependency is absent; a substitution changes required semantics; an obtainable input is delegated back without proportionate resolution; an independent branch is halted by an unrelated dependency.

**Status.** Verified by executor checks, tool results and specialist review of the selected route.

**Verification.** Class: structural, computational and specialist evaluation. Method: resolve PROFILE executors and required dependencies; run the selected worker tool checks and, for Strategy documents, `python3 workers/strategy/.group/tools/check.py venture/{v}/strategy`. Inspect an obtainable-input case and an independent-work continuation. Confirm that substitutions preserve the consuming interface and that specialist choices use their declared methods. Evidence: command results and the work-result's actual resolution and continuation. Correction owner: the responsible operation, method or dependency.

### C6 Authorised and confirmed effects

**Property.** External or consequential actions stay within declared authority, permission level and bounds. Existing authorisation is applied within its scope. Choices requiring owner authority are prepared concretely while independent work continues. An external effect is reported on confirmation; an unknown outcome is reconciled before retry.

**Violation signature.** An action exceeds authority or a bound; preparation is treated as permission to effect; existing authorisation is repeatedly requested; a consequential owner choice is silently assumed; submission is reported as delivery; an uncertain effect is repeated without reconciliation.

**Status.** Verified per request against local execution and existing authority.

**Verification.** Class: structural. Method: compare actual writes and recorded commands with offer-designer's local scopes and effect bounds; apply existing authority and prepare reserved owner choices concretely. Inspect any effect confirmation and uncertain-outcome reconciliation before claiming completion or retrying. Evidence: work-result, write list and any command confirmations. Correction owner: the effecting operation or reserved decision.

### C7 Whole, useful and developed result

**Property.** The actual result fulfils the request, meets its contract and required domain properties, and is usable by its intended consumer. Specialist work develops the requested substance from the starting point the responsibility supports. Creative work develops useful possibilities and carries the chosen approach into a substantive result. Verification assesses the actual construction and strengthens it where needed. The answer leads with what was produced, what it enables and the next useful action, with relevant support and remaining dependencies proportionate to their consequences.

**Violation signature.** The result omits requested work; a concept is blocked by an irrelevant demand for operating history; paperwork replaces specialist production; critique removes substance without repairing the construction; a useful possibility is left as a plan despite available means to produce it; structure is used to claim specialist success; a consequential dependency is hidden; a reported result lacks the appropriate check or observation.

**Status.** Verified through the actual checks and specialist consumer-use evaluation below.

**Verification.** Determine acceptance from the required properties below and actual retained evidence, including specialist evaluation where needed. Check usefulness, substantive quality and correctness at the result's intended stage. Correction owner: the decision, method, operation or deliverable requiring strengthening or repair.

| Document type | Required properties | Evidence class / method |
| --- | --- | --- |
| `offer-catalogue` | I1, I4, I5, I7, I9, C1–C7 | `check`; specialist buyer possibility, first-value and delivery review; Commercial can explain and Customers can fulfil the offer |
| C1 construction | I10, I11, I12, I16, C1–C7 | Offer walkthrough, rights/obligation review and boundary tariff checks |
| C4 change | I11, I12, I15, I16, C1–C7 | Cohort/rights transition walkthrough, affected calculations and confirmed scope |
