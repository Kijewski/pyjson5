#!/usr/bin/env python
"""
Check encoding at and above Python's integer string conversion limit.

Exits 0 on success or skip, 1 if any check fails.
"""

from io import BytesIO, StringIO
import sys

import pyjson5


def check_long_integers(limit):
    too_long = 10**limit
    cases = [
        ("encode", pyjson5.encode, (too_long,)),
        ("encode_bytes", pyjson5.encode_bytes, (too_long,)),
        ("encode_callback", pyjson5.encode_callback, (too_long, [].append)),
        ("encode_io", pyjson5.encode_io, (too_long, BytesIO())),
        ("encode_noop", pyjson5.encode_noop, (too_long,)),
        ("dump", pyjson5.dump, (too_long, StringIO())),
        ("dumps", pyjson5.dumps, (too_long,)),
        ("list item", pyjson5.encode, ([too_long],)),
        ("mapping key", pyjson5.encode, ({too_long: None},)),
        ("negative integer", pyjson5.encode, (-too_long,)),
    ]

    failed = 0
    for name, encode, args in cases:
        try:
            encode(*args)
        except Exception as exc:
            if type(exc) is not pyjson5.Json5EncoderException:
                print(f"BAD: {name} raised {type(exc).__name__}, expected Json5EncoderException")
            elif type(exc.__cause__) is not ValueError:
                print(f"BAD: {name} did not retain the original ValueError as its cause")
            elif len(exc.args) != 1 or not isinstance(exc.args[0], str):
                print(f"BAD: {name} should include only a message in the exception arguments")
            else:
                continue
        else:
            print(f"BAD: {name} did not raise Json5EncoderException")
        failed += 1

    callback_error = ValueError("callback failed")

    def fail_write(_):
        raise callback_error

    try:
        pyjson5.encode_callback(42, fail_write)
    except Exception as exc:
        if exc is not callback_error:
            print("BAD: encode_callback did not propagate the callback's ValueError unchanged")
            failed += 1
    else:
        print("BAD: encode_callback suppressed the callback's ValueError")
        failed += 1

    if pyjson5.encode(10 ** (limit - 1)) != "1" + "0" * (limit - 1):
        print("BAD: an integer with exactly the allowed number of digits encoded incorrectly")
        failed += 1

    total = len(cases) + 2
    if failed:
        print(f"{failed} of {total} long integer checks failed")
        return 1
    print(f"All {total} long integer checks passed")
    return 0


def main():
    if not hasattr(sys, "get_int_max_str_digits"):
        print("SKIP: Python does not support an integer string conversion limit")
        return 0

    previous_limit = sys.get_int_max_str_digits()
    limit = 4300
    sys.set_int_max_str_digits(limit)
    try:
        return check_long_integers(limit)
    finally:
        sys.set_int_max_str_digits(previous_limit)


if __name__ == "__main__":
    sys.exit(main())
