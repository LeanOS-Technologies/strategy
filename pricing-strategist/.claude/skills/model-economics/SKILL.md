---
name: model-economics
description: Calculate tariffs, credits, contribution, cash flows, sensitivity and break-even for an explicit offer revision.
---

# S05. Установить экономику и границы жизнеспособности

**Преобразование:** конструкция и параметры → расчёт результата, движения денег, чувствительности и условий пригодности.

**Вход:** C1, расходы, нагрузка, продажи, сроки, ресурсы и существенные неизвестности.

**Работа:** определить единицу анализа и горизонт; разделить индивидуальные и общие расходы, производство и эксплуатацию, продажи и обслуживание. Рассчитать фактические данные и сценарии; проверить длительное использование, бесплатную нагрузку, общие ресурсы и будущие обязательства. Найти пороги безубыточности и параметры, способные изменить вывод.

**Выход:** экономическая часть C2 с формулами, входами, источниками, сценариями и границами вывода.

**Готовность:** расчёт воспроизводим; доход и затраты не задвоены; неизвестные не скрыты средними значениями; понятны условия, при которых конструкция перестаёт работать.

**Диагностика:** разовая выручка названа прибылью; неучтённые бесплатные пользователи; CAC равен нулю из-за наличия аудитории; бессрочное обязательство оценено на удобном коротком сроке.

For one bill, credit balance or break-even question, run only that operation on its supplied inputs. Use a timeline for period results and sensitivity for comparable scenarios.

## Исполнение и интерфейс

Contracts: [rationale](../../../../.group/contracts/rationale.md). Accept the necessary meaning in plain text or compatible published material; no prior skill or worker must run. Before updating an owned result, record its exact current revision; creation confirms absence. Inputs and accepted direction keep their authority.

1. **K-grounded/open, select and develop.** Apply the methods below at the stated decision points, using supplied facts and owner intent as anchors. From sparse intention, construct proposals and explicit consequential assumptions. For a period model execute timeline with one currency, unit of analysis, horizon and exact offer revision. For sensitivity, match the ordered horizon identifiers as well as the time-unit label; align windows explicitly before comparing. Include all serviced cohorts, free use and causal AI/tool/data/rework costs. Unknown quantities stay symbolic or become stated scenarios. Report both contribution/project result as appropriate and cash balance; check future obligations beyond the horizon.
2. **S, specified operations.** For assigned arithmetic use `python3 ../.group/tools/economics.py OP INPUT_JSON` from the worker root; exact input/output and limits are in [OPERATIONS](../../../../.group/tools/OPERATIONS.md). Programs do not choose offers or evaluate source truth.
3. **K, evaluate and repair.** Compare the actual result with the skill readiness/diagnostic criteria above and the applicable checks in [INVARIANTS](../../../INVARIANTS.md). Detect an unsupported premise, inconsistent obligation or unusable path; correct its owning decision, recalculate affected values and reread the result. Do not rerun unrelated methods merely to fill a workflow.
4. **Deliver.** Write the applicable contract parts to the declared candidate/evidence paths, keeping exact source and offer revisions. Report usable result and status. Candidate, NeedData (specific dependency and acquisition route), Conflict (concrete owner decision) or Failure (named operation and correction) preserve independent work. The authorised operator performs external actions and confirms outcomes before any retry.

## Shared methods at the point of use

Trace each delivery step to its executor and cost bearer. Charge each expense once, separate buyer-supplied resources and test the highest plausible use of every entitlement.

- [meter-and-price](../../../knowledge/meter-and-price.md): apply M05 when its stated cue changes the construction, keeping the source and stated limits.
- [obligations-and-economics](../../../knowledge/obligations-and-economics.md): apply M08, M12 when its stated cue changes the construction, keeping the source and stated limits.

## Example and boundary

For monitoring software, distinguish selling a tool, producing reports and granting client-use rights. Changes alter delivery, costs, rights and buyer work; they are not three names for a subscription. Unknown connection usability prompts a runnable connection/purchase test. A narrow billing fix uses pricing and repair alone, preserving approved wording and all unrelated terms.
