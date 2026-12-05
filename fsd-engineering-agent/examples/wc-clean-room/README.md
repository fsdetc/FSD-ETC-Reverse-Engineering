# mywc (example project)

Tiny demo of the fsd-engineering-agent workflow: observe behavior -> spec -> own code -> tests -> docs.
Inspired by the idea of the classic `wc` tool. Not affiliated with or endorsed by it.

## Usage
    python mywc.py [-l] [-w] [-c] [FILE ...]
    echo "hello world" | python mywc.py

## Tests
    python -m unittest discover -s tests

## Known limits
No -m (character) option, ASCII whitespace only, whole file read into memory. See docs/behavior-spec.md.

## How it was built
See docs/analysis.md, docs/behavior-spec.md, docs/architecture.md, docs/test-report.md, docs/provenance.md.
