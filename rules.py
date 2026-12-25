"""Replacement starter for RP05 Scenario B. Contains a deliberate practice bug."""


def can_create(people, total_sar):
    return 2 <= people <= 6 and total_sar >= 100


def order_status(total_sar):
    if total_sar <= 100:
        return "on_hold"
    return "ready"
