#!/usr/bin/env python3
"""mywc - our own original implementation of the line/word/byte counting behavior.

Written from docs/behavior-spec.md only (clean room). Not affiliated with any other tool.
Usage: python mywc.py [-l] [-w] [-c] [FILE ...]   (reads stdin when no FILE is given)
"""
import sys

WHITESPACE = b" \t\n\r\x0b\x0c"


def count_bytes(data: bytes):
    lines = data.count(b"\n")
    words = 0
    in_word = False
    for b in data:
        if b in WHITESPACE:
            in_word = False
        elif not in_word:
            in_word = True
            words += 1
    return lines, words, len(data)


def format_row(counts, width, label=None):
    parts = [str(c).rjust(width) for c in counts]
    row = " ".join(parts)
    return f"{row} {label}" if label else row


def run(args, stdin_bytes=None, out=sys.stdout, err=sys.stderr):
    selected, files = set(), []
    for a in args:
        if len(a) > 1 and a.startswith("-") and set(a[1:]) <= set("lwc"):
            selected.update("-" + ch for ch in a[1:])  # supports -l, -w, -c and combined like -lw
        else:
            files.append(a)
    show = [f for f in ("-l", "-w", "-c") if (f in selected or not selected)]
    idx = {"-l": 0, "-w": 1, "-c": 2}

    results, status = [], 0
    if not files:
        data = stdin_bytes if stdin_bytes is not None else sys.stdin.buffer.read()
        results.append((None, count_bytes(data)))
        width = 7 if len(show) > 1 else 0
    else:
        for name in files:
            try:
                with open(name, "rb") as fh:
                    data = fh.read()
            except OSError as exc:
                msg = exc.strerror or "error"
                print(f"mywc: {name}: {msg}", file=err)
                status = 1
                continue
            results.append((name, count_bytes(data)))
        total_bytes = sum(r[1][2] for r in results)
        width = len(str(total_bytes)) if len(show) > 1 else 0

    for name, counts in results:
        print(format_row([counts[idx[f]] for f in show], width, name), file=out)
    if len(files) > 1 and results:
        tot = [sum(r[1][i] for r in results) for i in range(3)]
        print(format_row([tot[idx[f]] for f in show], width, "total"), file=out)
    return status


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
