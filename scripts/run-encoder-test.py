#!/usr/bin/env python
"""
Check that the encoder output for unusual objects can be decoded again.

Exits 0 on success, 1 if any check fails.
"""

from sys import exit

from pyjson5 import decode, encode


class Falsy:
    def __bool__(self):
        return False


CASES = [
    (Falsy(), "null", None),
    ([Falsy()], "[null]", [None]),
    ({"key": Falsy()}, '{"key":null}', {"key": None}),
]


if __name__ == "__main__":
    failed = 0
    for data, expected, decoded in CASES:
        actual = encode(data)
        if actual != expected:
            print(f"BAD: expected {expected}, got {actual}")
            failed += 1
            continue
        if decode(actual) != decoded:
            print(f"BAD: {actual} did not decode to {decoded!r}")
            failed += 1
    if failed:
        print(f"{failed} of {len(CASES)} checks failed")
        exit(1)
    print(f"All {len(CASES)} checks passed")
