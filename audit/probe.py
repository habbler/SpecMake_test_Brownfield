"""Compare the original interface to a hypothesis without asserting it as policy."""
from src.ledger import can_import


def compare():
    cases = [
        ("balanced", [60, 40], [100], True),
        ("one cent over", [101], [100], False),
        ("one cent under", [99], [100], False),
        ("large credit excess", [1], [100], False),
        ("zero line", [0, 100], [100], False),
        ("boolean", [True], [1], False),
        ("float", [1.0], [1], False),
        ("empty", [], [], False),
    ]
    for label, debit, credit, proposed in cases:
        yield label, can_import(debit, credit), proposed


if __name__ == "__main__":
    differences = 0
    for label, actual, proposed in compare():
        differs = actual != proposed
        differences += int(differs)
        print(f"{label:22} observed={actual!s:5} proposed={proposed!s:5}", "*" if differs else "")
    print(f"{differences} differences from proposal, pending review")
