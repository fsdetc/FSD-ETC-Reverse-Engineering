# Analysis

Target: GNU `wc` (coreutils 9.4, observed on Linux)      Platform: Linux
Class: GREEN - ordinary command-line use, no source or binary inspected
Why we study it: demo of the clean-room workflow on a tiny tool
Allowed sources: running the command as a normal user
Constraints: stdlib-only Python, stdin and file input
Success looks like: our tool matches the observed behavior in the spec for the Must items

Method: ran the tool with small inputs and recorded input -> output pairs (see behavior spec evidence column).
