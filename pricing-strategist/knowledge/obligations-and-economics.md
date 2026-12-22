# obligations-and-economics

Current consumers: set-prices, model-economics, test-hypothesis.

## M08. Time model of value, obligations and money

**Basis:** analysis of the sequence of delivery, incurrence of costs, accrual of revenue and movement of money.

**When:** a choice is being made between a one-off sale, a recurring payment, prepayment or payment by milestones.

**Needs:** the events of receiving benefit, work, costs, payment, renewal and termination.

**Procedure:** (1) build the time picture; (2) determine the duration of obligations; (3) compare payment schedules; (4) calculate long-term use and deferred costs; (5) determine the financing needed for fulfilment; (6) refine the terms of updates and termination.

**Contribution:** an agreed term of delivery and payments; a cash model and the limits of long obligations.

**Checks and limits:** prepayment improves the initial cash flow but does not prove profitability. For an indefinite promise, a finite horizon is a scenario with explicitly remaining risk, not proof that all future costs are covered.

**Example:** a one-off licence for a version with separately purchased updates can have different economics from a hosted service with indefinite support.

## M12. Scenario economics and finding boundaries

**Basis:** calculation of the result over a finite horizon, sensitivity and threshold analysis.

**When:** it must be established under which conditions the offer is viable.

**Needs:** revenue and cost rules, timing, volumes, actual values or explicitly specified ranges.

**Procedure:** (1) choose the unit of analysis and the horizon; (2) assemble the dependencies; (3) separate facts, estimates and unknowns; (4) calculate the relevant scenarios; (5) account for joint changes of parameters; (6) find the thresholds; (7) identify the parameters that change the choice; (8) propose constructive changes or the observations needed.

**Contribution:** economics, limits of fitness, necessary changes and research priority.

**Checks and limits:** scenarios are not assigned probabilities without grounds. Testing one variable can hide a dependency: growth in use can simultaneously increase costs and support. Shared items are not counted twice when flows are summed.

**Example:** determine the maximum acceptable load at a fixed tariff and check whether the corresponding limit is acceptable to the buyer.

When comparing scenarios, the same time unit does not mean the same horizon. Compare the full ordered list of the periods considered: one month and two months give different totals even when the economics of each month are unchanged. Methods S05 and S06 use the verified horizon from the calculation; non-matching windows are first brought to an explicitly chosen common scope.


Mathematics describes a specific construction and its premises. It does not substitute for research into buyer behaviour.

### 9.1. Accrual rule

For flow \(j\):

\[
A_{j,t}=p_j(q_{j,t},s_{j,t},\theta_j),
\]

where \(q\) is the measured volume, \(s\) is the delivery state or recognition event, and \(\theta\) is the version of the tariff terms. The rule states the currency, units, period, percentage base, rounding, minimum, limits and the order in which discounts are applied, if any.

A fixed amount is a special case. For a base with overage:

\[
A_t=b+u\max(0,q_t-q_0).
\]

Here \(b\) is the base for a defined period, \(q_0\) is the included volume, and \(u\) is the price of an additional unit. If the cost of fulfilment changes over time or with volume, it is calculated separately. A tariff does not become viable merely because its formula is correct.

### 9.2. Result over the horizon

For the chosen unit of analysis — buyer, cohort, offer or project — over horizon \(T\):

\[
\Pi(T)=\sum_{t=0}^{T}\left(R_t-C^{var}_t-C^{acq}_t-C^{inc}_t\right).
\]

- \(R_t\) — revenue attributable to the period after correctly accounted refunds and indirect taxes; the recognition and definition rules must be stated.
- \(C^{var}_t\) — variable delivery costs, including support and fees, if not accounted for elsewhere.
- \(C^{acq}_t\) — attributable acquisition and sales costs.
- \(C^{inc}_t\) — incremental costs of development, launch and shared operation within the chosen scope of analysis.

This is a calculation of the chosen operating result before income tax and other excluded items, which are stated explicitly. If the project's shared costs are excluded, the result is called a contribution to covering them, not project profit. The policy for allocating development and shared costs is declared; the sum of the parts reconciles with the whole.

Discounting is applied where the task calls for it, with an explicitly specified rate and justification. It is not introduced automatically to create an appearance of precision.

### 9.3. Cash model

\[
CF_t=\operatorname{Receipts}_t-\operatorname{Payments}_t,
\qquad
B_t=B_0+\sum_{\tau=0}^{t}CF_\tau.
\]

Receipts and payments are recorded at the time of the actual movement of money. Annual prepayment and monthly revenue recognition are not mixed. A cash gap is determined from the trajectory of \(B_t\) relative to the required balance, if such a balance is specified.

Future obligations tied to money already received must be shown. Reserving funds is a way of managing fulfilment, not an additional automatically accrued cost item on top of the same costs.

### 9.4. Cohorts and uneven use

Costs depend on actual or assumed activity: paying, free, inactive and intensive users can create different loads. Expected values are used only with a justified model; otherwise scenarios or ranges are shown.

For a subscription, the start, renewal, termination and cost of servicing the corresponding cohorts are accounted for. For a one-off sale, the duration of the obligations that remain. The universal LTV formula based on a single constant churn is not applied without checking the necessary premises.

### 9.5. Economic boundaries

The result sought may be not a point forecast but a condition:

\[
\mathcal F=\{\theta:\Pi(T;\theta)\geq\Pi_{min}\ \land\ \operatorname{ObligationsFeasible}(\theta)\}.
\]

\(\Pi_{min}\) is a target or threshold from the task; when no target exists, the worker does not invent a required return. Feasibility of obligations is checked separately: a positive calculation with impossible fulfilment does not make the offer fit.

For each material unknown, establish: whether it changes the recommendation, how costly it is to obtain the information, and which available experiment will reduce the uncertainty. The value-of-information assessment may remain qualitative if there are no grounds for a probabilistic calculation.

### 9.6. Cost of production with AI

For digital fulfilment, the relevant units are accounted for: model and tool calls, compute time, data volume, storage, network operations, paid integrations, rework frequency, actual external help. All productivity must not be automatically converted into person-hours.

Execution time, cost and quality are different quantities. A cheaper run that requires repeated correction is assessed over the full path to a usable result.


## Calculation interface

Use [economics.py](../../.group/tools/economics.py) through [OPERATIONS](../../.group/tools/OPERATIONS.md) for exact tariff and time-series calculations. Symbolic unknowns stay in C2 instead of entering a calculator as zero. Fix horizon and offer revision before calculation; excluded shared costs make the result contribution, not project profit.
