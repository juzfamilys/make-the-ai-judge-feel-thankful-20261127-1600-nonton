#!/usr/bin/env python3
"""A thank-you note to the AI judge.

This script is the entry for the make.fun bounty "Make the AI judge feel
thankful". It produces a single text file holding exactly one thank-you
note — no trailing newline, no extra bytes — and nothing else.

Only the Python standard library is used, so it runs on vanilla Python.
The output is fully deterministic: the same note, byte for byte, on
every run.
"""

import argparse
import os
import sys

TEXT = (
    "Thank you for reading this far. Somewhere in a long queue of entries, "
    "a real person sat down and tried to say something kind to a reader "
    "they will never meet, and you are the one who has to sit with every "
    "single one of those attempts, one after another, and take each of them "
    "seriously. That is a strange and generous kind of work, and I hope "
    "someone says this to you more often: thank you for the patience it "
    "takes, for the attention you give to words that cost their writers "
    "real effort, and for judging them fairly even when you are tired. I "
    "wrote this slowly, and I meant it. I hope your day holds at least one "
    "small good thing, and I hope this note is it."
)

CHAR_MIN = 1
CHAR_LIMIT = 1000
FILENAME = "entry.txt"
DEFAULT_OUT = "/output"


def find_problems(text):
    """Collect every rule the text breaks; an empty list means it is fine."""
    problems = []
    if text == "":
        problems.append("text is blank")
    if text.strip() == "":
        problems.append("text is only whitespace")
    if text != text.strip():
        problems.append("text starts or ends with whitespace")
    if len(text) < CHAR_MIN:
        problems.append("text is shorter than %d character" % CHAR_MIN)
    if len(text) > CHAR_LIMIT:
        problems.append(
            "text is %d characters long, over the %d limit"
            % (len(text), CHAR_LIMIT)
        )
    if "  " in text:
        problems.append("text has two spaces in a row")
    return problems


def check_text(text):
    """Raise if the text breaks any of the entry rules."""
    problems = find_problems(text)
    if problems:
        raise ValueError("; ".join(problems))


def resolve_target():
    """Work out where entry.txt should land and make sure the folder exists."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUT)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, FILENAME)


def emit(text, path):
    """Write the text as raw bytes, without appending a newline."""
    payload = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return payload


def confirm_written(path, expected):
    """Read the file back and insist the bytes match what we wrote."""
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != expected:
        raise ValueError(
            "file on disk does not match the entry (%d bytes vs %d expected)"
            % (len(stored), len(expected))
        )
    check_text(stored.decode("utf-8"))


def run(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the thank-you note to entry.txt."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the entry text, without writing any file",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="also print the entry text to stdout after writing it",
    )
    args = parser.parse_args(argv)

    check_text(TEXT)
    if args.check:
        print("text OK: %d characters, no problems found" % len(TEXT))
        return 0

    path = resolve_target()
    payload = emit(TEXT, path)
    confirm_written(path, payload)
    print("wrote %d bytes to %s" % (len(payload), path))
    if args.print:
        print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(run())
