# Test Report 2026-12-05
Environment: Python 3.12.3, Linux, standard library only
Command: python -m unittest discover -s tests
Result: Ran 11 tests in 0.002s OK 
Failures found during development: test_b004 caught that combined flags such as -lw were treated as a filename. Root cause: flag parsing only accepted exact single flags. Fixed in mywc.py; the same test now passes (acts as the regression test).
Behavior comparison (run): 5 inputs x 6 flag combinations on stdin, plus 2 files, compared with the real wc on the same Linux machine: all outputs identical.
NOT RUN: other operating systems, other locales, very large files - manual step: run the same inputs through both tools and compare output; expected result: identical for Must items.
