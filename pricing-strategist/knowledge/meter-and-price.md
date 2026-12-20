# meter-and-price

Current consumers: set-prices, model-economics, test-hypothesis.

## M05. Проектирование единицы оплаты

**Основание:** соответствие измерителя ценности, поведения, учёта и структуры затрат.

**Когда:** существующий тариф непонятен, несправедлив в восприятии покупателей или экономически неустойчив.

**Нужно:** переменные полезности и затрат, разные профили использования, требования к предсказуемости.

**Процедура:** (1) выделить возможные единицы; (2) определить каждую операционально; (3) сопоставить с ценностью и расходами; (4) проверить стимулы — не препятствует ли платёж полезному действию; (5) рассчитать малое, обычное и интенсивное использование; (6) проверить измеримость и объяснимость счёта.

**Вклад:** единица, измеритель, правила учёта и сравнение альтернатив.

**Проверка и ограничения:** технически измеримый показатель может быть непонятен покупателю. Самая точная передача затрат не обязательно даёт лучшее предложение.

**Пример:** для мониторинга сопоставить оплату за объект, частоту проверки и рабочее пространство; не выбирать пользователя только потому, что так принято в SaaS.

## M11. Исследование цены и совокупных затрат покупателя

**Основание:** анализ ценности, альтернативных расходов, выбора и методов исследования цены.

**Когда:** нужно установить ценовую гипотезу или понять чувствительность к цене и составу.

**Нужно:** определённое предложение, сегмент, альтернативы, покупательские затраты и допустимая экономика.

**Процедура:** (1) зафиксировать предложение и условия; (2) оценить сопоставимые альтернативы и затраты перехода; (3) учесть собственные API, настройку, эксплуатацию и время покупателя без выдуманных денежных оценок; (4) сформировать диапазон гипотез; (5) выбрать исследование; (6) проверить реальным предложением, если это доступно; (7) отделить доход, вклад и финансовый результат.

**Инструменты:** анализ сделок; сопоставление предложений; Van Westendorp для восприятия ценовых диапазонов; Gabor–Granger для заявленной готовности покупать при заданных ценах; проверка предложения и платный пилот. Метод выбирается по вопросу и качеству доступной выборки.

**Вклад:** ценовые гипотезы, основания и план или результат проверки.

**Проверка и ограничения:** заявленная готовность платить не равна фактическому спросу. Максимизация выручки не равна максимизации результата после расходов. Последовательное изменение цены при изменяющейся аудитории не изолирует причинное влияние цены.

**Пример:** сравнить общие затраты покупателя при лицензии с собственным ресурсом и при сервисе с включённым потреблением.


## Exact tariff boundary

Volume applies the selected band rate to all units; graduated pricing applies each band only to its portion. Credits require action costs, expiry and unused-balance rules. Base-plus-usage is b + u max(0,q-q0). Validate zero, the threshold and either side, failed/repeated usage, minimum, caps and rounding with [economics.py](../../.group/tools/economics.py). Tariff correctness is separate from willingness to pay.

## M11 application: expression and comparison

After defining the actual tariff, compare the price expression on common scope, quantity and period. Show an annual monthly equivalent alongside the annual amount due and cadence; a unit cost does not replace the payable total. Test contrasting usage and commitment horizons before preferring a plan order or anchor. Preserve genuine alternatives and each plan's fit.

Round prices, 9 endings, temporal framing and option order are contextual response hypotheses. An expression test keeps tariff, entitlements and conditions fixed. A proposed tariff change uses the existing owner decision and exact economics checks. Correct arithmetic, greater choice share and sustainable contribution establish different properties.
