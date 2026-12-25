"""Replacement test scaffold. QA Tester adds the required four cases."""
from rules import can_create, order_status

LIMIT_CASES = [
    # Add two participant limit cases here.
    (6, 100, True), #TC1
    (7, 100, False), #TC2
]
SPECIAL_CASES = [
    # Add two order status boundary cases here.
    (99, "on_hold"), #TC3
    (100, "ready"), #TC4
]

def run_tests():
    total = len(LIMIT_CASES) + len(SPECIAL_CASES)
    passed = 0
    for people, amount, expected in LIMIT_CASES:
        actual = can_create(people, amount)
        passed += actual == expected
        print(f"{people} people, {amount} SAR: {actual} (expected {expected})")
    for amount, expected in SPECIAL_CASES:
        actual = order_status(amount)
        passed += actual == expected
        print(f"{amount} SAR: {actual} (expected {expected})")
    print(f"{passed}/{total} tests passed")
    return total > 0 and passed == total

if __name__ == "__main__":
    raise SystemExit(0 if run_tests() else 1)
