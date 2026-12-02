"""Standalone educational example; not EVE private implementation."""
def independent_count(records):
    """Count distinct declared primary origins, ignoring missing origins."""
    return len({r["origin"].strip().casefold() for r in records
                if isinstance(r.get("origin"), str) and r["origin"].strip()})

def run():
    cases = [
        ([{"origin":"A"},{"origin":"A"},{"origin":"A"}], 1),
        ([{"origin":"A"},{"origin":"B"}], 2),
        ([{"origin":" A "},{"origin":"a"}], 1),
        ([{},{"origin":""},{"origin":None}], 0),
        ([], 0),
        ([{"origin":"A"},{"origin":"B"},{"origin":"A"}], 2),
    ]
    for records, expected in cases:
        actual = independent_count(records)
        if actual != expected:
            raise AssertionError((records, expected, actual))
    print(f"{len(cases)}/{len(cases)} checks passed")

if __name__ == "__main__":
    run()
