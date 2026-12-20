# AGENTS: strategy

## Identity

| Field | Value |
| --- | --- |
| Id | `strategy` |
| Name | Strategy |
| State | The venture's definition and its connected commercial choices: what the venture is, whom it serves, why customers choose it, how it earns and what it advances next |

The state is the objects, decisions, commitments and observations recorded under `venture/{v}/strategy/`. Their contracts are in [`.group/contracts/`](.group/contracts/); the group's HTML view is in `.group/view/`. The router sends each request to the members responsible for the instances it concerns, in the order those instances are built from each other, inside one change. It checks the must-agree rules the change touched on the combined result before giving the request's one answer.

Every Strategy document follows the shared [document rules](.group/contracts/document-rules.md): envelope, basis, requiredness and quantities. Strategy prepares and recommends; decision changes become current under the owner's existing decision rights, including delegated acceptance.

## Members

| Member | Definition | Responsible for |
| --- | --- | --- |
| `venture-strategist` | [`venture-strategist/PROFILE.md`](venture-strategist/PROFILE.md) | [`venture-definition`](.group/contracts/venture-definition.md), [`objectives`](.group/contracts/objectives.md), [`bet-portfolio`](.group/contracts/bet-portfolio.md), [`focus-plan`](.group/contracts/focus-plan.md), [`strategy-review`](.group/contracts/strategy-review.md), [`document-rules`](.group/contracts/document-rules.md); the coherence of the combined strategy |
| `market-strategist` | [`market-strategist/PROFILE.md`](market-strategist/PROFILE.md) | [`segments`](.group/contracts/segments.md), [`target-segments`](.group/contracts/target-segments.md), [`opportunities`](.group/contracts/opportunities.md) |
| `positioning-strategist` | [`positioning-strategist/PROFILE.md`](positioning-strategist/PROFILE.md) | [`differentiation`](.group/contracts/differentiation.md), [`positioning-decision`](.group/contracts/positioning-decision.md), [`category-definition`](.group/contracts/category-definition.md) |
| `revenue-designer` | [Revenue Designer](revenue-designer/PROFILE.md) | [revenue-model](.group/contracts/revenue-model.md), [rationale](.group/contracts/rationale.md) |
| `offer-designer` | [Offer Designer](offer-designer/PROFILE.md) | [offer-catalogue](.group/contracts/offer-catalogue.md), [construction](.group/contracts/construction.md), [change](.group/contracts/change.md) |
| `pricing-strategist` | [Pricing Strategist](pricing-strategist/PROFILE.md) | [price-book](.group/contracts/price-book.md), [experiment](.group/contracts/experiment.md) |

## Must-agree rules

`check` is `python3 workers/strategy/.group/tools/check.py venture/{v}/strategy --owner-material {paths}`, run on the working view of the change; `{paths}` is the owner material supplied for the change, and a later check without it leaves recorded quotes standing. It establishes structure, references, units, arithmetic and quoted attribution; the specialist comparisons establish meaning.

| Rule | Documents | How it is checked | Fixed by |
| --- | --- | --- | --- |
| The venture-definition is a self-contained account of the business, and every other document agrees with it or proposes the corresponding revision; a narrow target or frame never replaces the accepted scope | `venture-definition` and every other type | Specialist comparison of the combined change against the venture-definition | `venture-strategist` (define-venture) with the originating decision owner |
| Every bet serves a current objective, and its mechanism agrees with the selected market and commercial choices | `bet-portfolio`, `objectives`, `target-segments`, `offer-catalogue`, `price-book` | `check` (rule REF on objective references); specialist comparison of mechanisms | `venture-strategist` (prioritize-bets) |
| Targets refer to declared segments; opportunities refer to targets; offers refer to targets, opportunities and a revenue-model exchange; prices refer to offers | `segments`, `target-segments`, `opportunities`, `offer-catalogue`, `revenue-model`, `price-book` | `check` (rule REF) | The skill whose reference fails |
| Opportunity, target, advantage and offer address the same buying situations | `opportunities`, `target-segments`, `differentiation`, `offer-catalogue` | Specialist comparison | The skill that changed the scope; consumers re-evaluate |
| Leading differentiation addresses important outcomes against actual alternatives, with available and planned capability distinguished; the frame, offers and venture-definition present planned capability as planned | `differentiation`, `positioning-decision`, `offer-catalogue`, `venture-definition` | `check` (rule REF on alternatives and advantages); positioning chain check; specialist comparison of availability against offer status and frame expectations | `positioning-strategist` with `offer-designer` |
| A proposed monetization change preserves acquired rights and agrees with the selected offer revision, unit and price on adoption | Supporting analysis, `revenue-model`, `offer-catalogue`, `price-book` | Compare the old and new bill, entitlements, dates and protected rights for each affected cohort | Offer Designer for transition, Pricing Strategist for calculations |
| Every offer is priced; each price's charging unit matches its offer's revenue-model exchange; discounts stay within approved authority | `offer-catalogue`, `price-book`, `revenue-model` | `check` (rules PRICED, UNIT); commercial discount check | Pricing Strategist for prices and bounds, Revenue Designer for the unit |
| The path to purchase and adoption is credible within the horizon or has explicit enabling work | `target-segments`, `offer-catalogue`, `bet-portfolio`, `focus-plan` | Specialist comparison | `venture-strategist` (set-focus) or the originating skill |
| The focus-plan advances the bets through actual executors, keeps real dependencies, lets independent work proceed, and holds no money or hour estimate | `focus-plan`, `bet-portfolio` | `check` (rules REF, FOCUS-MONEY); focus ready-set tool; specialist review of executors | `venture-strategist` (set-focus) |
| Each record's status is carried in its status column and consumers use it at that status. An observation cites the record it rests on. | Every type | `check` (rules NUM-BASIS, CIRCULAR); specialist comparison of each consumed claim with its origin | The consumer that changed the status, or the originating skill |
| Every owner attribution quotes the owner's exact words | Every type | `check` (rules ATTRIB-QUOTE, ATTRIB-PHRASE; ATTRIB-ABSENT against the owner material supplied for the change) | The skill that made the attribution |
| Calculations hold and use compatible units | Every type | `check` (rule ARITH) | The skill that wrote the calculation |

## Shared subjects and sources

Before routing, use the selected members' **Business file flow** in their PROFILEs to bind each needed input to its actual business instance and each output to its consumer. Select only the sources needed by that operation; read their relevant content, version and status. Keep local IDs qualified, distinguish a shared subject from a related offer/release/episode or derived view, and preserve the separate property owners. An existing custom destination is not a reason to create a second instance at the default path.

Within an active change, read its protected working view and consumed candidate revisions for design; a candidate is not an accepted public condition or a confirmed effect. The router assigns a missing required input to its source owner with the target/property and dependent continuation; members do not invoke peers. A negative conclusion or proposed source change returns to the cause owner. The next owner changes or reasonedly retains its source and supplies a concrete next action; completion of a local contribution alone does not close that decision. Historical episodes retain their version. Existing grants and ordinary local work require no new general approval or task schema.

A name correspondence requires an explicit owner mapping or matching native identity and scope in the inspected records; label similarity is insufficient. Read intended capability, available release, commercial condition and native operation fact from their separate sources. A derived view preserves its source authority; a disagreement returns to the owners before dependent reliance.

| Input role | Acting source and selection |
| --- | --- |
| `intent` | Task and governing scope: the actual request and named owner material; `strategy/venture.md`, `objectives.md`, `focus-plan.md` when an existing direction governs this decision. Owner retains direction; no invented prior strategy at inception. |
| `market` | Chosen recipient and opportunity: `strategy/{segments,target-segments,opportunities}.md`, qualified SEG/TGT/OPP in their owning record; factual episodes from `research/customers/{type}/{subject}.md` and its cited material. A research candidate, market segment, buyer and native account are different subjects unless an inspected mapping establishes otherwise. |
| `product` | Capability and intended scope: the subject's accepted `product-invention/product-definition/{id}.md` / `product-family/{id}.md`, or its explicitly bound specification/owner account; inspect the linked native implementation, `product-engineering/{product-implementation,domain-model,agent-capability}/{id}.md` and relevant verification for claims about behaviour. Use supplied compatible product material when these defaults do not exist. |
| `monetization` | Author construction: `monetization/{construction,rationale,experiment,change}/{subject}.md`, scoped offer variant/period and its actual product/cost/rights grounds. Accepted Strategy terms stay their own source; adopting a construction is a decision with explicit correspondence, not a second independent price. |
| `cost` | Costs/resources: the actual scoped resource/financial grounds or supplier/native provider record named by the task, and `site/capacity.md` for Site capacity. Finance may be a declared boundary without an installed worker: use the actual owner, never invent a financial-report or treat unknown balance as available. |
| `auth` | Authority: actual request/autonomy grant and the source owner's decision within its scope; confirmed native operation records for effects. A filled authority label, package, file location or source observation grants no additional write/spend/contact/publication right. |
| `release` | Available composition/version/access: `product-operations/active-release/{id}.md` and its exact package/manifest/README/licence/native repository; `products/README.md` and `products/releases.json` locate configured supplies, not proof of a newer publication. Resolve release slug/product alias through those records' repository/scope/version correspondence. |
| `exchange` | Accepted exchange/offer/price: `strategy/{revenue-model,offer-catalogue,price-book}.md`, exact RM/OFR/PRC and applicability; applicable accepted licence/agreement for an acquired version. Commercial owner supplies conditions; a campaign or value explanation cannot amend them. |
| `research` | Research grounds: `research/index.md` / `sources.json` locate material; read the relevant `research/{customers,trends,opportunities,discourse}/` source/result and its version, episode and claim basis; `market-size` is `research/trends/market-size/{market}.md`, written by trend-researcher, with its factors, statuses and `unknown`s. Index and prose interpretation do not replace the underlying source. External evidence stays scoped to retrieval/date/population. |
| `measure` | Use/measurement: the related owning `execution`, `measurement`, `experiment`, verification or operational-state record and its actual event/data source. Bind target/version/cohort/window/denominator and native operation ID. A designed example or content engagement does not establish customer use, payment or causation. |

## Routing

| Request | Workers, in order |
| --- | --- |
| Revenue model, who pays, what triggers payment, charging unit, alternatives or recommendation | Revenue Designer. An optional Monetization Atlas result supplies possibilities. |
| Offer design, packaging, delivery, entitlement or transition | Offer Designer. Check affected cohorts and send any changes in units or prices to their owners. |
| Amounts, tariffs, discount rules, bills, economic scenarios or monetization experiments | Pricing Strategist. Commercial runs authorised market tests and returns observations at the tested revision. |
| Standalone monetization question or complete proposal | Start with the owner of the requested decision. For a full proposal, Revenue Designer compares exchanges, Offer Designer defines scope, Pricing Strategist models the terms and Revenue Designer synthesises the recommendation. Skip settled decisions. |
| Initial direction for a venture | `venture-strategist` (define-venture, set-objectives) → `market-strategist` (segment-market) → `positioning-strategist` (define-differentiation on candidate segments) → `market-strategist` (choose-targets) with `positioning-strategist` (choose-frame; design-category for a chosen or live category option) → `market-strategist` (prioritize-opportunities) → `revenue-designer` (design-revenue-model) → `offer-designer` (design-offers) → `pricing-strategist` (set-prices) → `venture-strategist` (prioritize-bets, set-focus, define-venture to reconcile) → must-agree check → owner acceptance |
| Commercial revision from a changed customer or market observation | The owner of the affected opportunity, target or advantage → the affected exchange, offer or price owner → `venture-strategist` (prioritize-bets, set-focus; define-venture when the whole venture changes) |
| Performance review | `venture-strategist` (review-strategy) → the owners of the decisions it names → `venture-strategist` (prioritize-bets, set-focus) where required |
| Focused request | The skill that owns the affected document, then only the actual consumers of its change |

Use the same exchange, entitlement revision, charging unit and buyer cohort across contributions. A rate change alone goes to Pricing Strategist. A change from per-seat to per-use starts with Revenue Designer. A change to included support starts with Offer Designer. Return contradictions to the source owner before adopting dependent terms.

Supporting monetization documents keep their existing locations. The responsible member integrates contributions to the same candidate. Adoption maps the selected terms to RM, OFR and PRC records under existing decision rights. Sales negotiates within approved bounds. A proposal or test never changes live terms.

Targets and differentiation iterate inside one change during initial direction. A request is answered with the documents it needs; producing every document is never a requirement.

## Execution

The router selects the members responsible for the requested result, binds their inputs and carries their returns. Each member owns its specialist transformation; the router checks that the contributions satisfy the group's joint conditions and intended next use.

Before a contribution is performed, read the selected member's AGENTS, PROFILE and INVARIANTS, and any maintained intent governing that work. Use its declared operations and Business file flow to establish the result, input revisions, destination and authority. Read the selected SKILL.md or program operation contract at its declared path, together with the dependencies needed for this case.

The member applies that method to the actual inputs, executes the program operations its applicable path requires and inspects the actual result against its acceptance criteria and invariants. Record provenance and confirmed effects in the result's existing contract. A partial or read-only request ends at its own result; compatible published inputs remain usable without rerunning their authors.

Return a defect to the decision or operation that caused it, preserve valid work and recheck the affected contributions and joint conditions. An unresolved prerequisite holds only dependent work; acceptance and external effects remain with their authorised owners.

## Boundary

| Adjacent responsibility | Owned by | Exchange |
| --- | --- | --- |
| Scope, venture intent and commitments | The venture owner | Decides changes to scope or intent; Strategy decisions follow the owner's existing acceptance and delegation rights |
| Mandate, decision rights, autonomy policy | Governance | Strategy reads `mandate`, `decision-rights`, `autonomy-policy`; business acceptance follows the applicable decision rights |
| Legal interpretation, candidate wording and legal exposure of offers/prices | `legal-specialist` | The invoking router supplies the accepted commercial decision and version; the specialist returns findings/candidates, and surface owners apply accepted wording. Business acceptance and substantive legal review remain distinct; the specialist may complete its own supported review. |
| Customer and market observations, metrics, experiments | Evidence | Strategy reads `customer-knowledge`, `market-landscape`, `channel-map`, `discourse-snapshot`, `readout`, `experiment-result`; Evidence reads objectives, targets and opportunities |
| Market size: total, serviceable and obtainable market, in buyers and revenue | `trend-researcher` (Intelligence) | Strategy reads `market-size` at `research/trends/market-size/{market}.md` with its factors, statuses and `unknown`s; trend-researcher reads segments, targets, offers and prices, and names the Strategy owner as supplier of a missing market, price or purchase type |
| Money management: budget, cash, forecasts, financial records | Finance | Strategy reads `unit-economics` and `financial-report` when they bear on a decision; Finance reads `focus-plan` purchase needs, offers and prices, and decides spending on its own terms |
| Product capability, requirements, roadmap | Product | Strategy reads `requirements`, `roadmap`, `documentation`; Product reads targets, opportunities, bets, focus and offers |
| Messages, identity, distribution, customer delivery | Meaning, Identity, Engagement, Customers | They read the venture-definition, positioning, targets, offers and prices; Strategy never writes their documents |

## Human-readable result delivery

For standalone monetization analysis, deliver the requested answer or supporting documents directly. The reader applies to Strategy records.

After the affected native documents and combined checks are final, generate the product-owned reader with `python3 {product-root}/.group/tools/result_html.py {state-directory} --open`. Resolve `{product-root}` to this installed group's root and `{state-directory}` to the current strategy state; the command does not run another worker or alter the native Markdown. It writes `result.html` inside that state and opens once at final delivery. Intermediate exports omit `--open`. Return that HTML path alongside the existing native deliverables. A failed browser opening retains the complete HTML and reports its path; do not claim it opened.

The reader is a derived, offline view governed by [the result-reader contract](.group/tools/result-reader.md). Its source includes the renderer, `reader_support.py`, `result_reader.js`, `reader.css` and `reader-assets/` under `.group/tools/`; package them together. No website, other product, service or network dependency is needed after installation. Generation does not accept decisions or upgrade evidence status.

For a final delivery that combines current documents and proposed revisions, pass `--candidate` explicitly to overlay matching files from `STATE_DIRECTORY/_candidate/`. The HTML records those exact candidate source paths and statuses; generation grants no acceptance. Without this flag the current source set is exported. Point `STATE_DIRECTORY` directly at a standalone final/candidate document directory when that is the complete delivered result. Never substitute older current documents for the version actually delivered.

## Two HTML views

The installed product has two view types using the same bundled fonts, tokens, surfaces and controls. `python3 .group/tools/view.py` generates the tool guide from definitions; `--check` verifies that guide is current. `.group/tools/result_html.py STATE_DIRECTORY` generates the produced-result reader. Final result delivery still opens once after checks.

Package the complete `.group/tools/` bundle, including `tool.css`, `tool.js`, `reader_support.py` and `reader-assets/`. The derived-reader contract is `.group/tools/result-reader.md`; native domain contracts remain under `.group/contracts/`.
