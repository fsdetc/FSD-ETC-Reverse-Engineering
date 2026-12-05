# Architecture
Stack: Python 3 standard library only (why: runs anywhere, no installs)
Modules: `count_bytes` counts lines/words/bytes; `format_row` handles padding; `run` handles flags, files, stdin, errors
Data flow: args -> read bytes -> count -> choose columns -> format -> print
Decisions: read bytes not text (so counts are exact and encoding-independent); width computed from total bytes (B-007)
Risks: very large files are read fully into memory - acceptable for a demo
