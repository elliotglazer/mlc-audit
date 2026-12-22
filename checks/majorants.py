"""Check the discrete majorants that feed the tower calculation in S.

The exponent vectors and rational inequalities below encode the bounds
derived in verification/f/constants.md. They are a second transcription,
not an automatic translation of the primary paper. The original program
is read, never changed. Run with Python 3.8+ from any directory.
"""

import ast
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'audit/check_jaswal.py'


def require(truth, label):
    if not truth:
        raise ValueError(label)


def rows():
    tree = ast.parse(SCRIPT.read_text(encoding='utf-8'))
    routine, = [n for n in tree.body
                if isinstance(n, ast.FunctionDef) and n.name == 'towers']
    result = []
    for statement in routine.body:
        if not isinstance(statement, ast.Expr):
            continue
        call = statement.value
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)
                and call.func.id == 'bound'):
            continue
        name, depth, coeff, powers = call.args
        require(not call.keywords, 'unexpected keywords')
        if isinstance(coeff, ast.BinOp):
            # The one fixed power in the pinned script is 100**10.
            require(isinstance(coeff.op, ast.Pow)
                    and ast.literal_eval(coeff.left) == 100
                    and ast.literal_eval(coeff.right) == 10, 'fixed power')
            c = 100**10
        else:
            c = ast.literal_eval(coeff)
        table = ast.literal_eval(powers)
        require(isinstance(powers, ast.Dict) and len(powers.keys) == len(table),
                'duplicate input')
        result.append((ast.literal_eval(name), ast.literal_eval(depth), c, table))
    return result


def formulas():
    # All factors in the upper bounds are >=1. Each row consists of
    # a name, a count of binary logarithms, and a list of upper monomials
    # to be SUMMED. A pair (a, p) denotes a * product(x ** p[x]).
    pi_upper = 4
    log85_lower = Q(3, 8)
    log2e_upper = log23_upper = 2

    def power(name, x, exponent):
        return name, 0, [(1, {x: exponent})]

    def harnack(name, x, factor, extra):
        # log2(3 ** (ceil(factor*x) + extra))
        return name, 1, [(log23_upper * factor, {x: 1}),
                         (log23_upper * (1 + extra), {})]

    def exponential(name, xs, exponent):
        return name, 1, [(log2e_upper, {x: exponent for x in xs})]

    return [
        ('1/nu', 0, [(2 * (1 + pi_upper / log85_lower), {'1/c0': 1})]),
        harnack('Theta1', '1/nu', 16, 1),
        ('1/s', 0, [(16, {'Theta1': 1, '1/nu': 1})]),
        harnack('Theta2', '1/s', 32, 1),
        ('1/b', 1, [(1, {}), (8 * pi_upper * log2e_upper, {'1/s': 1})]),
        # s<1, so bound the positive term 4*pi*s*log2(e) by a constant.
        ('D*', 1, [(1 + 4 * pi_upper * log2e_upper, {}),
                   (2 * pi_upper * log2e_upper, {'1/s': 1})]),
        ('1/t*', 0, [(128, {'Theta2': 1, '1/s': 1})]),
        ('1/m0', 0, [(2 * 16, {'Theta2': 1, '1/s': 1})]),
        ('1/eps', 0, [(1000, {'1/t*': 2})]),
        ('R*', 0, [(100**10, {x: 10 for x in ('D*', '1/b', '1/eps', '1/m0')})]),
        power('Lambda', 'R*', 100),
        exponential('1/t1', ['Lambda'], 100),
        harnack('Theta3', '1/t1', 100, 0),
        ('1/t2', 0, [(100, {'Theta3': 1, '1/t1': 1})]),
        harnack('Theta4', '1/t2', 100, 0),
        exponential('Q', ['Lambda', 'Theta4', '1/t2'], 100),
        ('Z', 2, [(1, {}), (log2e_upper, {'Q': 100})]),
        exponential('S', ['Z'], 100),
        exponential('Gamma*', ['S'], 10),
        ('k', 1, [(1, {}), (log2e_upper, {'Gamma*': 20})]),
        # log2(1 + 8*Lambda*exp(4*k)) <= 4 + Lambda + 8*k.
        ('Craw', 1, [(4, {}), (1, {'Lambda': 1}), (4 * log2e_upper, {'k': 1})])
    ]


def verify(entries):
    """Demand dominance before computing each integer height."""
    expected = formulas()
    require(len(entries) == len(expected) == 21, 'row count')
    require(262144 < 10**8, 'initial exponent')
    require(7 + 10**7 * 10**8 < 2**51 and 51 < 10**8, 'growth base')
    levels = {'1/c0': 2}
    for (key, logs, c, exps), (name, depth, terms) in zip(entries, expected):
        require(key == name and name not in levels, 'row order ' + name)
        require(type(logs) is int and logs == depth, 'logs ' + name)
        require(type(c) is int and 0 < c < 2**100, 'size ' + name)
        require(all(type(d) is int and d > 0 and x in levels
                    for x, d in exps.items()), 'domain ' + name)
        require(sum(exps.values()) + 1 <= 10**7, 'budget ' + name)
        require(sum(a for a, _ in terms) <= c, 'coefficient ' + name)
        require(all(exps.get(x, 0) >= d for _, p in terms for x, d in p.items()),
                'exponents ' + name)
        levels[name] = max(levels[x] for x in exps) + 1 + logs
    require(list(levels.values()) == [2, 3, 5, 6, 8, 8, 8, 9, 9, 10, 11, 12,
                                     14, 16, 17, 19, 21, 24, 26, 28, 30, 32],
            'height list')
    return levels


def negative(entries, key, field, new_value, expected):
    variant = deepcopy(entries)
    index, = [i for i, row in enumerate(variant) if row[0] == key]
    row = list(variant[index])
    if type(field) is int:
        row[field] = new_value
    else:
        row[3][field] = new_value
    variant[index] = tuple(row)
    try:
        verify(variant)
    except ValueError as err:
        require(str(err) == expected + ' ' + key, 'unexpected rejection ' + str(err))
        print('Rejected', err)
    else:
        raise ValueError('accepted invalid variant of ' + key)


if __name__ == '__main__':
    entries = rows()
    levels = verify(entries)
    print('Base and 21 product comparisons verified. Last index', levels['Craw'])
    negative(entries, '1/nu', 2, 1, 'coefficient')
    negative(entries, 'Z', 'Q', 1, 'exponents')
    negative(entries, 'Theta2', '1/s', 0, 'domain')
    negative(entries, 'Z', 1, 1, 'logs')
    negative(entries, 'R*', '1/eps', 9, 'exponents')
    negative(entries, '1/t*', 2, 127, 'coefficient')
    print('This verifies the encoded dominations, not the translation from S.')
