"""Exact finite-horizon economics and tariff operations; no external effects."""
import argparse
import json
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value):
    require(isinstance(value, (str, int, Decimal)) and not isinstance(value, bool), 'quantity must be decimal string or integer')
    result = Decimal(value)
    require(result.is_finite(), 'quantity must be finite')
    return result


def positive(value, zero=True):
    n = number(value)
    require(n >= 0 if zero else n > 0, 'quantity outside nonnegative/positive domain')
    return n


def charge(rule, quantity):
    q = positive(quantity)
    require(isinstance(rule, dict), 'charge rule must be object')
    kind = rule.get('kind')
    if kind in ('fixed', 'negotiated'):
        total = positive(rule['amount'])
    elif kind == 'unit':
        total = q * positive(rule['rate'])
    elif kind == 'base-usage':
        total = positive(rule['base']) + max(Decimal(0), q - positive(rule['included'])) * positive(rule['rate'])
    elif kind == 'percentage':
        require('base_definition' in rule and rule['base_definition'], 'percentage base definition required')
        rate = positive(rule['rate'])
        require(rate <= 1, 'percentage rate is a fraction in [0,1]')
        total = q * rate
    elif kind == 'package':
        size = positive(rule['size'], zero=False)
        count = (q / size).to_integral_value(rounding='ROUND_CEILING')
        total = count * positive(rule['amount'])
    elif kind == 'combination':
        require(isinstance(rule.get('parts'), list) and rule['parts'], 'combination parts required')
        total = sum((charge(part, q) for part in rule['parts']), Decimal(0))
    elif kind in ('volume', 'graduated'):
        bands = rule.get('bands')
        require(isinstance(bands, list) and bands, 'bands required')
        lower = Decimal(0)
        total = Decimal(0)
        for i, band in enumerate(bands):
            upper = None if band.get('up_to') is None else positive(band['up_to'], zero=False)
            require(upper is None and i == len(bands) - 1 or upper is not None and upper > lower, 'bands must strictly increase, with final open band only')
            rate = positive(band['rate'])
            if kind == 'volume' and (upper is None or q <= upper):
                total = q * rate
                # Validate remaining bands even after finding the amount.
                for j in range(i + 1, len(bands)):
                    nxt = bands[j]
                    next_upper = None if nxt.get('up_to') is None else positive(nxt['up_to'], zero=False)
                    require(next_upper is None and j == len(bands) - 1 or next_upper is not None and next_upper > upper, 'invalid later band')
                    positive(nxt['rate'])
                    upper = next_upper
                require(bands[-1].get('up_to') is None, 'final open band required')
                break
            if kind == 'graduated':
                units = max(Decimal(0), (q if upper is None else min(q, upper)) - lower)
                total += units * rate
            if upper is not None:
                lower = upper
        require(bands[-1].get('up_to') is None, 'final open band required')
    else:
        raise ValueError('unknown tariff kind')
    if 'minimum' in rule:
        total = max(total, positive(rule['minimum']))
    if 'cap' in rule:
        cap = positive(rule['cap'])
        require('minimum' not in rule or cap >= positive(rule['minimum']), 'cap below minimum')
        total = min(total, cap)
    if 'rounding' in rule:
        quantum = positive(rule['rounding'], zero=False)
        total = (total / quantum).quantize(Decimal(1), rounding=ROUND_HALF_UP) * quantum
    return total


def metadata(data):
    for key in ('currency', 'unit', 'period', 'source', 'status', 'offer_revision'):
        require(isinstance(data.get(key), str) and data[key], 'missing metadata: ' + key)
    require(data['status'] in ('observed', 'estimate', 'scenario'), 'numeric status must be observed, estimate or scenario')


def timeline(data):
    metadata(data)
    require(data.get('scope') in ('buyer', 'cohort', 'offer', 'project'), 'scope required')
    require(isinstance(data.get('exclusions'), list), 'explicit exclusions required')
    rows = data.get('rows')
    require(isinstance(rows, list) and rows, 'nonempty timeline rows required')
    require(isinstance(data.get('future_obligations'), list), 'future obligations, including beyond horizon, required')
    seen, output = set(), []
    balance = number(data.get('opening_balance', '0'))
    result = Decimal(0)
    min_balance = balance
    for index, row in enumerate(rows):
        require(isinstance(row, dict) and row.get('period') is not None, 'timeline period required')
        require(row['period'] not in seen, 'duplicate period')
        seen.add(row['period'])
        for key in ('revenue', 'receipts', 'payments', 'costs', 'source'):
            require(key in row, 'timeline row missing ' + key)
        revenue, receipts, payments = (number(row[k]) for k in ('revenue', 'receipts', 'payments'))
        # Revenue is net under the declared refund/tax recognition policy; receipts are actual cash timing.
        require(row.get('source'), 'row source required')
        require(isinstance(row['costs'], list), 'cost list required')
        ids, cost_total = set(), Decimal(0)
        for cost in row['costs']:
            require(isinstance(cost, dict) and cost.get('id') and cost.get('source') and cost.get('driver'), 'cost identity/source/driver required')
            require(cost['id'] not in ids, 'duplicate cost identity in period')
            ids.add(cost['id'])
            require(cost.get('category') in ('variable', 'acquisition', 'incremental', 'shared'), 'cost category')
            cost_total += positive(cost['amount'])
        contribution = revenue - cost_total
        cf = receipts - payments
        result += contribution
        balance += cf
        min_balance = min(min_balance, balance)
        output.append({'period': row['period'], 'revenue': str(revenue), 'costs': str(cost_total), 'result': str(contribution), 'cash_flow': str(cf), 'balance': str(balance)})
    require(data.get('recognition_policy') and data.get('cost_allocation'), 'recognition and allocation policies required')
    horizon = [row['period'] for row in rows]
    require('horizon' not in data or data['horizon'] == horizon, 'horizon must equal the ordered timeline periods')
    label = 'project operating result before excluded items' if data['scope'] == 'project' and data.get('shared_costs_included') is True else 'contribution before excluded common costs'
    return {'offer_revision': data['offer_revision'], 'currency': data['currency'], 'scope': data['scope'], 'unit': data['unit'], 'period': data['period'], 'horizon': horizon, 'source': data['source'], 'status': data['status'], 'label': label, 'rows': output, 'result': str(result), 'ending_balance': str(balance), 'minimum_balance': str(min_balance), 'exclusions': data['exclusions'], 'future_obligations': data['future_obligations'], 'interpretation': 'Arithmetic follows supplied scenarios; it establishes neither demand nor indefinite obligation coverage.'}


def credits(data):
    require(isinstance(data.get('action_costs'), dict) and data['action_costs'], 'action costs required')
    costs = {key: positive(val) for key, val in data['action_costs'].items()}
    balance = positive(data['opening'])
    expires = datetime.fromisoformat(data['expires'])
    require(expires.tzinfo is not None, 'expiry timezone required')
    require(data.get('unused') in ('forfeit', 'carry', 'refund'), 'unused balance rule required')
    require(isinstance(data.get('events'), list), 'credit events required')
    seen, rows, previous = set(), [], None
    for event in data['events']:
        require(event.get('id') and event['id'] not in seen, 'duplicate/missing credit event')
        seen.add(event['id'])
        when = datetime.fromisoformat(event['at'])
        require(when.tzinfo is not None and (previous is None or when >= previous), 'event times must be timezone-aware and ordered')
        previous = when
        require(event.get('action') in costs, 'unknown action')
        quantity = positive(event['quantity'])
        require(when < expires, 'credit use at or after expiry rejected; process unused balance separately')
        used = costs[event['action']] * quantity
        require(used <= balance, 'insufficient credits')
        balance -= used
        rows.append({'id': event['id'], 'consumed': str(used), 'balance': str(balance)})
    return {'events': rows, 'remaining': str(balance), 'expires': data['expires'], 'unused': data['unused'], 'at_expiry': {'forfeit': 'cancel remainder', 'carry': 'carry remainder only under declared next-period terms', 'refund': 'refund according to declared currency/conversion terms'}[data['unused']]}


def execute(operation, data):
    if operation == 'charge':
        metadata(data)
        return {'amount': str(charge(data['rule'], data['quantity'])), **{k: data[k] for k in ('currency', 'unit', 'period', 'source', 'status', 'offer_revision')}}
    if operation == 'timeline':
        return timeline(data)
    if operation == 'sensitivity':
        require(isinstance(data.get('scenarios'), list) and data['scenarios'], 'explicit scenarios required')
        names = set()
        outputs = []
        for scenario in data['scenarios']:
            require(scenario.get('name') and scenario['name'] not in names, 'unique scenario name required')
            names.add(scenario['name'])
            outputs.append({'name': scenario['name'], 'result': timeline(scenario['model'])})
        require(len({o['result']['currency'] for o in outputs}) == 1 and len({o['result']['unit'] for o in outputs}) == 1 and len({o['result']['period'] for o in outputs}) == 1, 'scenario currency/unit/horizon mismatch')
        require(all(o['result']['horizon'] == outputs[0]['result']['horizon'] for o in outputs), 'scenario horizon mismatch: ordered timeline periods differ')
        return {'scenarios': outputs, 'probabilities': 'not assigned'}
    if operation == 'break-even':
        metadata(data)
        fixed = positive(data['fixed'])
        unit_contribution = number(data['price']) - positive(data['variable'])
        return {'units': str((fixed / unit_contribution).to_integral_value(rounding='ROUND_CEILING')) if unit_contribution > 0 else None, 'unit_contribution': str(unit_contribution), 'condition': 'Linear constant price/variable cost; fixed costs once; obligations checked separately.', 'currency': data['currency'], 'offer_revision': data['offer_revision']}
    if operation == 'credits':
        return credits(data)
    raise ValueError('unknown operation')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=['charge', 'timeline', 'sensitivity', 'break-even', 'credits'])
    parser.add_argument('input')
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text())
        print(json.dumps(execute(args.operation, data), ensure_ascii=False, indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError, InvalidOperation, ZeroDivisionError) as e:
        print(json.dumps({'error': str(e)}), file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
