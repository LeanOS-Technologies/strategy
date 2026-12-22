---
name: recommend
description: Recommend a revenue mechanism from feasible alternatives and identify what would reverse the choice.
---

# S06. Compare variants and recommend a decision

**Transformation:** developed candidates and their grounds → an explainable choice or a precise formulation of the decisive test.

**Input:** C1 and C2 for the material variants; the owner's goals, constraints and current decisions.

**Work:** compare usefulness, saleability, fulfilment, economics, cash timing, obligations and quality of evidence. Separate out dominated variants; explain substantive tradeoffs. Check whether the choice is robust to material unknowns. If an unknown changes the choice, determine which observation will allow it to be decided.

**Output:** C2 with the recommendation, its scope of applicability, alternatives and the next test; the chosen C1 remains a proposal until accepted by the authorized owner.

**Readiness:** it is possible to explain why this variant was chosen, what was rejected and what new evidence would change the recommendation.

**Diagnostics:** an arbitrary total score; a criterion weight hiding a mandatory constraint; choosing by maximum revenue without costs; a confident recommendation while demand, the decisive unknown, remains unknown.

## Execution and interface

Contracts: [rationale](../../../../.group/contracts/rationale.md). Accept the necessary meaning in plain text or compatible published material; no prior skill or worker must run. Before updating an owned result, record its exact current revision; creation confirms absence. Inputs and accepted direction keep their authority.

1. **K-grounded/open, select and develop.** Apply the methods below at the stated decision points, using supplied facts and owner intent as anchors. From sparse intention, construct proposals and explicit consequential assumptions. Evaluate mandatory feasibility/rights constraints first; compare value, sale, contribution, cash timing, obligation term and evidence quality without invented weights. Recommend under explicit premises, state what reverses the recommendation, or identify the decisive test for Pricing Strategist when it changes the choice. Preserve accepted owner direction and describe only actual delegated decisions as accepted.
2. **S, specified operations.** For assigned arithmetic use `python3 ../.group/tools/economics.py OP INPUT_JSON` from the worker root; exact input/output and limits are in [OPERATIONS](../../../../.group/tools/OPERATIONS.md). Programs do not choose offers or evaluate source truth.
3. **K, evaluate and repair.** Compare the actual result with the skill readiness/diagnostic criteria above and the applicable checks in [INVARIANTS](../../../INVARIANTS.md). Detect an unsupported premise, inconsistent obligation or unusable path; correct its owning decision, recalculate affected values and reread the result. Do not rerun unrelated methods merely to fill a workflow.
4. **Deliver.** Write the applicable contract parts to the declared candidate/evidence paths, keeping exact source and offer revisions. Report usable result and status. Candidate, NeedData (specific dependency and acquisition route), Conflict (concrete owner decision) or Failure (named operation and correction) preserve independent work. The authorised operator performs external actions and confirms outcomes before any retry.

## Shared methods at the point of use

Compare like periods, currencies, scope and treatment of shared costs. Inspect who pays for ongoing support and whether cash arrives before costs fall due. Give the smallest observation that would reverse the recommendation and return any live test to its authorised owner.

- [mechanism-development](../../../knowledge/mechanism-development.md): apply M10 when its stated cue changes the construction, keeping the source and stated limits.

## Example and boundary

For monitoring software, distinguish selling a tool, producing reports and granting client-use rights. Changes alter delivery, costs, rights and buyer work; they are not three names for a subscription. Unknown connection usability prompts a runnable connection/purchase test. A narrow billing fix uses pricing and repair alone, preserving approved wording and all unrelated terms.
