"""Standalone educational example; not EVE private implementation."""
import re

def independent_count(records):
    """Count distinct declared ASCII origins, not verified independent sources."""
    origins = set()
    for record in records:
        origin = record.get("origin")
        if origin is None or (isinstance(origin, str) and not origin.strip(" \t")):
            continue
        if not isinstance(origin, str) or not re.fullmatch(r"[A-Za-z0-9._-]+", origin.strip(" \t")):
            raise ValueError("Use ASCII origin identifiers only")
        origins.add(origin.strip(" \t").lower())
    return len(origins)

def run():
    cases = [
        ([{"origin":"A"},{"origin":"A"},{"origin":"A"}], 1),
        ([{"origin":"A"},{"origin":"B"}], 2),
        ([{"origin":" A "},{"origin":"a"}], 1),
        ([{},{"origin":""},{"origin":None}], 0),
        ([], 0),
        ([{"origin":"A"},{"origin":"B"},{"origin":"A"}], 2),
        ([{"origin":"\tA\t"},{"origin":"a"}], 1),
        ([{"origin":"a-b_1.2"}], 1),
    ]
    for records, expected in cases:
        actual = independent_count(records)
        if actual != expected:
            raise AssertionError((records, expected, actual))
    invalid = ["Straße", "É", "A B", 42, "\n"]
    for origin in invalid:
        try:
            independent_count([{"origin": origin}])
        except ValueError:
            continue
        raise AssertionError("Invalid origin accepted")
    print(f"{len(cases)+len(invalid)} checks passed")

if __name__ == "__main__":
    run()
