# Economics interface

From a Strategy member directory, use Python 3.10+ standard library; no network or external effects. `python3 ../.group/tools/economics.py OP INPUT_JSON` writes JSON to stdout, exit 0; malformed, missing, unsupported or nonfinite input yields stderr JSON and exit 2. Caller retains input/output alongside C1/C2 evidence. All financial inputs are decimal strings or integers; floats and booleans are rejected to preserve exactness. Currency conversion and market estimation are outside these operations.

## Common numeric metadata

charge, timeline, break-even and each sensitivity scenario require currency, unit, period, source, status (observed/estimate/scenario) and offer_revision. Source/status applies to that input snapshot; heterogeneous individual inputs retain their own sources within it. Unknown numbers never enter as zero: preserve symbolic dependencies in the rationale or make explicit scenarios. Individual row sources identify the underlying values; source truth and correct accounting allocation need specialist review. Retain the precise offer revision, not only its name.

## charge

Add quantity and rule. Supported rules:

| kind | Fields | Meaning |
| --- | --- | --- |
| fixed / negotiated | amount | Fixed amount in the resolved offer; negotiation is not simulated |
| unit | rate | quantity × rate |
| base-usage | base, included, rate | base + rate × max(0, quantity − included) |
| percentage | rate, base_definition | rate is fraction in [0,1]; quantity is the defined monetary base |
| volume | bands [{up_to, rate}] | Selected band's rate applies to whole quantity |
| graduated | bands [{up_to, rate}] | Each portion uses its own band rate |
| package | size, amount | Whole packages sufficient for requested quantity; zero quantity buys zero |
| combination | parts [rules] | Sum independently computed charge components |

Bands are strictly increasing positive upper bounds, inclusive; the final band has up_to:null. At quantity exactly equal to the threshold the lower band applies. Optional minimum then cap then rounding apply in that order. rounding is a positive quantum and uses half-up to the nearest quantum. Declare amount rounding and subrule rounding explicitly. This operation does not decide the unit, attribution, accrual event, due date or refund policy; C1 must state them.

Example:
```json
{"currency":"USD","unit":"checks","period":"month","source":"owner scenario","status":"scenario","offer_revision":"offer-r1","quantity":"101","rule":{"kind":"base-usage","base":"20","included":"100","rate":"0.5","rounding":"0.01"}}
```

## timeline

Common metadata plus scope buyer/cohort/offer/project, exclusions (explicit list), opening_balance, recognition_policy, cost_allocation, shared_costs_included, future_obligations (including beyond horizon) and ordered rows. Each row has unique period, revenue (net under declared refund/tax policy), receipts, payments, source and costs. Each cost has unique id within period, amount, category variable/acquisition/incremental/shared, causal driver and source. A recurring cost may recur under the same ID in another period; aliases for the same actual cost require specialist deduplication before the call.

period names the time unit/frequency, such as month. horizon is the exact ordered list of row period identifiers and is included in the result. Existing inputs may omit horizon; the program derives it from rows. If supplied, it must equal that list. Different period identifiers, missing periods and different order are different horizons even when row counts or frequency labels agree.

Result per period is revenue minus included costs. Cash flow is receipts minus payments; balance includes opening cash. Receipts/payments are cash views, never added again as operating expenses. The result is contribution before excluded common costs unless scope=project and shared_costs_included=true. Even that label states excluded items; no automatic profit or tax conclusion. Include paid and free serviced cohorts and actual AI calls/tools/data/storage/rework; human effort enters when actually relevant, without a universal hours proxy. Finite-horizon arithmetic never discharges an indefinite promise. Future obligations remain in the output.

## sensitivity and break-even

sensitivity accepts scenarios [{name, model: timeline input}]. Same unit, currency and horizon are required; scenario changes may be joint and carry sources. No probabilities are assigned. break-even accepts fixed, price and variable in the common currency/unit/period. Returns ceil(fixed/(price−variable)) if contribution is positive, otherwise null. It assumes linear constant unit economics with fixed costs once; capacity, discounts and obligation feasibility require separate examination. No target return is invented.

Sensitivity checks both the common period label and the full ordered horizon list before returning a comparison. Unequal horizons are rejected; align the analysis windows with explicit inputs rather than treating longer exposure as a parameter effect.

## credits

opening (nonnegative credits), action_costs {action:credits-per-unit}, expires (timezone-aware ISO timestamp), unused (forfeit/carry/refund) and events [{id, at, action, quantity}]. Event IDs unique; timestamps ordered and before expiry; unknown action, overspend and use at/after expiry reject. The output retains remaining credits and the declared expiry disposition. Monetary conversion, refund amount and carry terms belong to the offer; no charge/refund occurs here. At expiry, cancel/carry/refund is a prepared instruction, not a performed event.

## Acceptance and recovery

Validate zero, boundaries, negative or missing quantity, currency/time/unit consistency, double counting and unsupported values. Read actual outputs, tie each to C1's exact revision and inspect scenario meaning. Correct the owning rule/input and rerun the affected case. Stdout success proves the arithmetic implemented, not correct source values, willingness to pay or the selected commercial strategy.
