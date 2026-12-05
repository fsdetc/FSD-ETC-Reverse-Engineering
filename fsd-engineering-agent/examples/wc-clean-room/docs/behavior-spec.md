# Behavior Spec: line/word/byte counter

## Summary
Counts lines, words and bytes from standard input or from files and prints them in a fixed order.

## Requirements
| ID | Priority | Behavior | Acceptance check | Evidence |
|---|---|---|---|---|
| B-001 | Must | With no flags it prints lines, words, bytes in that order | `"hello world\nfoo bar baz\n"` -> `2 5 24` | VERIFIED: observed on coreutils 9.4 |
| B-002 | Must | Lines = number of newline characters. Text without a final newline counts 0 lines | `"no newline"` -> `0 2 10`; `"a\n\nb\n"` with -l -> `3` | VERIFIED: observed |
| B-003 | Must | Words = runs of non-whitespace characters. Empty input gives zeros | `""` -> `0 0 0`; `"  many   spaces\there\n"` words -> `3` | VERIFIED: observed |
| B-004 | Must | Flags -l, -w, -c select columns; output order stays lines, words, bytes whatever the flag order | `-w -l` and `-lw` both print lines then words | VERIFIED: observed with -lw and -w -l |
| B-005 | Must | A single selected column prints with no padding | `-l` on a file -> `2 a.txt` | VERIFIED: observed |
| B-006 | Must | From stdin with several columns, each count is right-aligned to width 7 | default on stdin -> `      2       5      24` | VERIFIED: observed |
| B-007 | Should | With file arguments and several columns, width = number of digits in the total byte count of all files, and the file name follows | `a.txt` (24 bytes) -> ` 2  5 24 a.txt` | VERIFIED for 1 and 2 files; rule for other sizes is INFERRED |
| B-008 | Should | More than one file adds a final `total` row | two files -> extra `total` row | VERIFIED: observed |
| B-009 | Should | A missing file prints an error to stderr, processing continues, exit status is 1 | `nofile.txt` -> error, exit 1 | VERIFIED: observed (our message text uses our own name prefix) |

## Out of scope
Character counting with -m (depends on locale; in the observed environment it matched the byte count), longest-line option, reading file lists from a file, Unicode whitespace handling.

## Open questions
- B-007 width rule for very large files: INFERRED, verify before relying on it.
