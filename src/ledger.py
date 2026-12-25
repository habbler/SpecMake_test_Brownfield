"""Existing batch import check, retained for the adoption experiment."""


def can_import(debits, credits):
    if any(n <= 0 for n in debits + credits):
        return False
    return sum(debits) - sum(credits) <= 1
