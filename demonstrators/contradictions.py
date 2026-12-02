"""Public synthetic experiment, not the private EVE engine."""
from collections import defaultdict
from itertools import permutations


def assess(records):
    groups = defaultdict(set)
    unknown = 0
    for origin, claim in records:
        if claim not in (True, False) or type(claim) is not bool:
            raise ValueError('claim must be Boolean')
        if not isinstance(origin, str) or not origin.strip():
            unknown += 1
            continue
        groups[origin.strip().casefold()].add(claim)
    support = sum(v == {True} for v in groups.values())
    oppose = sum(v == {False} for v in groups.values())
    conflict = sum(len(v) == 2 for v in groups.values())
    if conflict or (support and oppose):
        status = 'contested'
    elif support >= 2:
        status = 'corroborated_support'
    elif oppose >= 2:
        status = 'corroborated_opposition'
    else:
        status = 'insufficient'
    return status, support, oppose, conflict, unknown


def test():
    cases = [
        ([], ('insufficient',0,0,0,0)),
        ([('A',True)]*10, ('insufficient',1,0,0,0)),
        ([('A',True),('B',True)], ('corroborated_support',2,0,0,0)),
        ([('A',False),('B',False)], ('corroborated_opposition',0,2,0,0)),
        ([('A',True),('B',False)], ('contested',1,1,0,0)),
        ([('A',True),(' a ',False)], ('contested',0,0,1,0)),
        ([('',True),(None,False)], ('insufficient',0,0,0,2)),
        ([('A',True),('B',True),('C',False)], ('contested',2,1,0,0)),
        ([('A',True),(' a ',True),('B',True)], ('corroborated_support',2,0,0,0)),
        ([('A',True),('B',True),('',False)], ('corroborated_support',2,0,0,1)),
    ]
    checks = 0
    for records, expected in cases:
        assert assess(records) == expected
        checks += 1
        if len(records) <= 3:
            for order in set(permutations(records)):
                assert assess(order) == expected
                checks += 1
        for origin, claim in records:
            if isinstance(origin,str) and origin.strip():
                assert assess(records + [(origin,claim)]) == expected
                checks += 1
    for invalid in [1, 'true', None]:
        try:
            assess([('A',invalid)])
        except ValueError:
            checks += 1
        else:
            raise AssertionError('Invalid input accepted')
    print(f'{checks} checks passed; {len(cases)} base scenarios')

if __name__ == '__main__':
    test()
