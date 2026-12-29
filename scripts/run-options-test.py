#!/usr/bin/env python
"""
Check the string representation of pyjson5.Options.

Exits 0 on success, 1 if any representation is wrong.
"""

from collections import OrderedDict
from sys import exit

from pyjson5 import Options


CASES = [
    (Options(), "Options()"),
    (Options(quotationmark="'"), "Options(quotationmark=\"'\")"),
    (Options(tojson="__json__"), "Options(tojson='__json__')"),
    (Options(mappingtypes=False), "Options(mappingtypes=False)"),
    (
        Options(mappingtypes=[OrderedDict]),
        "Options(mappingtypes=(<class 'collections.OrderedDict'>,))",
    ),
    (
        Options(quotationmark="'", mappingtypes=False),
        "Options(quotationmark=\"'\", mappingtypes=False)",
    ),
    (
        Options(mappingtypes=False).update(mappingtypes=[OrderedDict]),
        "Options(mappingtypes=(<class 'collections.OrderedDict'>,))",
    ),
]


if __name__ == "__main__":
    failed = 0
    for options, expected in CASES:
        actual = repr(options)
        if actual != expected:
            print(f"BAD: expected {expected}, got {actual}")
            failed += 1
    if failed:
        print(f"{failed} of {len(CASES)} representations were wrong")
        exit(1)
    print(f"All {len(CASES)} representations are correct")
