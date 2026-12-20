# AGENTS: pricing-strategist

Operating procedure for this worker. [PROFILE.md](PROFILE.md) owns its declaration, domain model, interfaces and authority. [INVARIANTS.md](INVARIANTS.md) owns required properties and verification. This file owns routing, execution, recovery and delivery.

## Routing

Evaluate rows top to bottom; the first matching row determines entry. Combined work continues through the dependent rows.

| Request class | Executor / usable result |
| --- | --- |
| Design or interpret a monetization or price experiment | [test-hypothesis](.claude/skills/test-hypothesis/SKILL.md) |
| A concession for an individual deal | Check it with `commercial discount` against the approved rule; the answer names Commercial to apply it within the rule, or the authority that must decide beyond it |
| A contribution, payment schedule or concession calculation | [commercial.py](../.group/tools/commercial.py) for contribution, timing or discount |
| Compare economic scenarios, cash flows or break-even, calculate or diagnose a bill or credit balance | [model-economics](.claude/skills/model-economics/SKILL.md) and [economics operations](../.group/tools/OPERATIONS.md) |
| Tariff design, base prices, discounts, anchors, exceptions | [`.claude/skills/set-prices/SKILL.md`](.claude/skills/set-prices/SKILL.md) |
| Review a proposed or current tariff, economics and test criteria | Inspect the affected terms against INVARIANTS and return scoped findings. Change only an authorised target. |
| Other or mixed requests | Identify the responsible owner for each adjacent decision and return the affected revision and dependency to the Strategy router. Continue the supported part. |

Use the supplied exchange unit and offer revision. Return changes to the unit to Revenue Designer and entitlement changes to Offer Designer. Route individual negotiations and live market tests to Commercial.

A standalone question can start with the supplied facts, offer or bill. A venture, a prior worker run and an atlas are optional. Preserve the exact source revision, assumptions and scope. For a combined request, return your contribution to the router. Only an authorised operator executes a live test or applies changed terms.

Use the simplest supported executor. Do not create additional agents for a request that a skill can complete. This worker never invokes another worker.

Before the selected method, apply [Business file flow](PROFILE.md#business-file-flow) for its input sources, instance selection, owned destination and next consumer. Read necessary source content, resolve scoped identities and return missing inputs or source changes through their actual owners; compatible supplied inputs need no prior worker run.

## Process

Execution turns this worker’s actual inputs into the requested result within its declared authority. Before acting, read its AGENTS, PROFILE and INVARIANTS and any applicable maintained intent. Resolve the selected skill or program through the declared operations; read its SKILL.md or operation contract and the dependencies required for this case. Apply that method, execute its applicable program operations and inspect the actual result against the requested contract and invariants. Record provenance and confirmed effects in the result’s existing format. Correct defects at their owning decision or operation, preserve valid work and recheck affected descendants.

**Resolve → Validate → Develop and execute → Verify and strengthen → Deliver.** Iterate development and evaluation when the domain method benefits from it.

### 1. Resolve

- Read the request using PROFILE Inputs. Establish the owner's purpose, starting point, intended result, material constraints and existing authority.
- Recover relevant owner material, convictions, ambition, decisions and available capabilities. Select the route that can develop the requested result from this starting point.
- Resolve missing information: retrieve, research, produce, propose, use a legitimate reversible assumption or prepare a necessary owner decision. Identify which dependent operation actually needs the information.
- Exercise the choices delegated to this worker. Prepare consequential choices reserved to the owner in concrete form and continue independent work.
- Resolve the owned targets to create or update; establish scratch. Creation establishes that the target is absent; update reads its current revision.

### 2. Validate

- Interpret input structure and meaning through PROFILE Domain model. Apply declared precedence and existing decisions. Resolve ordinary ambiguity through specialist judgment; make consequential working assumptions identifiable where they affect use.
- Read from the working view: current state with this change's candidates laid over it. Check the scope, role, revision and meaning relevant to the operation. Record consumed revisions in the document's *Built from* line.
- Accept intent, concepts and proposed designs as inputs to the transformations they can support. Require observations or operating history only where the selected operation depends on them.
- Check dependencies required by the selected path: `python3 --version` (3.11 or later) when `commercial.py` or the group check is used, Python 3.10+ for `economics.py` alone. Preserve input snapshots and establish the mutation baseline appropriate to creation or update.
- Resolve obtainable or constructible inputs before returning NeedData. For a remaining dependency, name the affected operation, the input and the route to obtain it. Continue every supported independent step.
- Use an equivalent capability when interface meaning, effects and acceptance remain valid. Record a material substitution. Otherwise deliver the usable work available and the concrete continuation needed.

### 3. Develop and execute

Run the routed executor from PROFILE Operations. The skill or tool owns its specialist method, decisions and acceptance. Creative methods develop useful possibilities and carry the chosen approach into the requested result. Declarative methods resolve applicable constructions within their space and develop extension proposals where useful. Procedural methods execute their implemented operations.

Use available material and tools to produce the available useful result. Every run returns one of four outcomes. A Candidate proceeds to verification. NeedData names the affected operation, the required input and who or what can supply it. Conflict applies declared precedence and prepares the concrete choice for its owner. Failure is corrected at the owning operation or through an equivalent capability; otherwise the result names the step the work stopped at and the condition to continue. Continue every step whose inputs and authority hold; candidates proceed to verification.

### 4. Verify and strengthen

- Apply the domain and contract properties INVARIANTS C7 requires for the actual changed artifacts or state. Assess substantive fitness, usefulness and consumer usability alongside structural and computational correctness.
- Review what the result makes possible within this worker's responsibility. Develop useful substance, improve the construction and correct defects through their owning decisions or operations.
- Use the lightest suitable check for each required property. Keep structural, computational, specialist and empirical evidence appropriate to the property examined. Retain the target, criterion, method or evaluator, observation, verdict and locator where needed for acceptance.
- Recheck the changed result and affected descendants after correction. Check input preservation, write scopes, source and export relationships, update integrity and any external-effect confirmation.
- Express intent and ambition faithfully. Establish factual support and consequential assumptions where they matter. Report observed outcomes through actual observations and use visible qualifications where they affect understanding or action.

| Defect or strengthening opportunity | Correction owner / next action |
| --- | --- |
| Unit mismatch or missing price | Use set-prices on the exact entitlement. Return an exchange defect to Revenue Designer. |
| Wrong tariff or double counting | Reproduce the failed case with model-economics and rerun the boundaries. |
| Unsupported demand or price response | Use test-hypothesis to define or interpret a discriminating observation. |

### 5. Deliver

- Write each owned decision or construction as a candidate of the request's change at its declared path and contract. Its class's decider accepts it under existing authority. Write a confirmed observation into current state with its source.
- Record the work-result: revisions read, candidates and effects with their state, completed work and any condition required to continue.
- As a member of a group request, report to the router; the router gives the one answer.
- Lead with the usable result, what it enables and the next useful action. Return output references and keep supporting evidence accessible where its reader needs it.
- State remaining dependencies and departures from the request at the weight their consequences deserve.
- Report an external effect on confirmation. Reconcile an unknown outcome before any retry.

## Delivery

A standalone analysis can be delivered directly in the answer. Apply the Strategy document checks and reader when delivering Strategy records. Each document goes at its declared path, in the form its contract's Representation declares. A decision changes through a candidate of its change. Creation uses an absent-base marker; update uses the revision read. Acceptance follows the declared decision rights, including delegated acceptance. An observation is written to current state by its confirming operation. An instance with an open candidate in another change is joined to that change or waits for it, never merged silently.

Write scopes are the price-book candidate, the assigned contributions in [Business file flow](PROFILE.md#business-file-flow), supporting evidence, explicitly requested standalone outputs and scratch. Preserve original inputs and installed definitions.

## Operating rules

- Construct and evaluate the actual requested result; documentation and packaging support the specialist work.
- Develop from the starting points this responsibility supports, including intention, concepts and launch preparation where applicable.
- Preserve canonical editable sources and source relationships. Regenerate deterministic exports; retain accepted generated candidates and relevant settings.
- Apply declared effect bounds and permission levels. Credentials stay outside the worker.
- Keep observations, computed results and proposals accurate in their relevant context. Present useful ideas and completed capabilities directly, with support appropriate to the statements being made.
