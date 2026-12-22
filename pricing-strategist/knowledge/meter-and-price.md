# meter-and-price

Current consumers: set-prices, model-economics, test-hypothesis.

## M05. Designing the charging unit

**Basis:** alignment of the meter with value, behaviour, accounting and cost structure.

**When:** the existing tariff is unclear, perceived by buyers as unfair, or economically unsustainable.

**Needs:** utility and cost variables, different usage profiles, predictability requirements.

**Procedure:** (1) identify the possible units; (2) define each one operationally; (3) compare them with value and costs; (4) check incentives — whether the payment discourages a useful action; (5) calculate light, typical and intensive use; (6) check that the bill is measurable and explainable.

**Contribution:** the unit, the meter, accounting rules and a comparison of alternatives.

**Checks and limits:** a technically measurable indicator may be unclear to the buyer. The most precise pass-through of costs does not necessarily produce the best offer.

**Example:** for monitoring, compare charging per monitored object, per check frequency and per workspace; do not choose per user just because that is customary in SaaS.

## M11. Researching price and the buyer's total costs

**Basis:** analysis of value, alternative costs, choice and price research methods.

**When:** a price hypothesis needs to be set, or sensitivity to price and composition needs to be understood.

**Needs:** a defined offer, segment, alternatives, buyer costs and acceptable economics.

**Procedure:** (1) fix the offer and terms; (2) assess comparable alternatives and switching costs; (3) account for the buyer's own APIs, setup, operation and time without invented monetary estimates; (4) form a range of hypotheses; (5) choose the research method; (6) test with a real offer, if available; (7) separate revenue, contribution and financial result.

**Tools:** deal analysis; offer comparison; Van Westendorp for perception of price ranges; Gabor–Granger for stated willingness to buy at given prices; offer testing and a paid pilot. The method is chosen according to the question and the quality of the available sample.

**Contribution:** price hypotheses, their grounds and a test plan or result.

**Checks and limits:** stated willingness to pay is not actual demand. Maximizing revenue is not maximizing the result after costs. Changing the price sequentially while the audience is changing does not isolate the causal effect of price.

**Example:** compare the buyer's total costs under a licence with their own resource and under a service with consumption included.


## Exact tariff boundary

Volume applies the selected band rate to all units; graduated pricing applies each band only to its portion. Credits require action costs, expiry and unused-balance rules. Base-plus-usage is b + u max(0,q-q0). Validate zero, the threshold and either side, failed/repeated usage, minimum, caps and rounding with [economics.py](../../.group/tools/economics.py). Tariff correctness is separate from willingness to pay.

## M11 application: expression and comparison

After defining the actual tariff, compare the price expression on common scope, quantity and period. Show an annual monthly equivalent alongside the annual amount due and cadence; a unit cost does not replace the payable total. Test contrasting usage and commitment horizons before preferring a plan order or anchor. Preserve genuine alternatives and each plan's fit.

Round prices, 9 endings, temporal framing and option order are contextual response hypotheses. An expression test keeps tariff, entitlements and conditions fixed. A proposed tariff change uses the existing owner decision and exact economics checks. Correct arithmetic, greater choice share and sustainable contribution establish different properties.
