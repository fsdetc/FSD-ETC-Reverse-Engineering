# Templates

## Contents
1. Target card
2. Behavior spec
3. Architecture doc
4. Test plan and report
5. Provenance log
6. README skeleton
7. Changelog entry

## 1. Target card (`docs/analysis.md`, top section)

```
Target: <name> <version>        Platform: <...>
Class: GREEN | YELLOW | RED     Reason: <one line>
Why we study it: <goal>
Allowed sources: <docs, own use, repo + license, permission>
Constraints: <device, budget, tools, deadline>
Success looks like: <measurable>
```

## 2. Behavior spec (`docs/behavior-spec.md`)

```
# Behavior Spec: <tool>

## Summary
<2-3 lines>

## Requirements
| ID | Priority (Must/Should/Could) | Behavior | Acceptance check | Evidence |
|---|---|---|---|---|
| B-001 | Must | <what happens, plain words> | <input -> expected output> | VERIFIED: <source/date> |

## States and errors
<state list, exact error cases>

## Out of scope
<what we deliberately do not do>

## Open questions
<UNVERIFIED items and how to verify>
```

## 3. Architecture doc (`docs/architecture.md`)

```
# Architecture
Stack: <language/framework> (why: <one line>)
Modules: <name: one-line job>
Data flow: <input -> ... -> output>
Config: <format, location>
Folder tree: <tree>
Decisions: <decision - reason>
Risks: <risk - mitigation>
```

## 4. Test plan and report

Plan: table mapping B-IDs to tests.

```
# Test Report <date>
Environment: <OS, runtime, versions>
Command: <exact command>
Result: <passed X / failed Y / skipped Z>
Failures: <test - cause - status>
NOT RUN: <item - reason - manual steps - expected result>
```

## 5. Provenance log (`docs/provenance.md`)

```
| Date | Source (URL/doc/own use) | License/terms | What we learned (behavior only) | Used in |
|---|---|---|---|---|
```
Statement to include: "No source code, assets or protected material from the studied software was copied into this project."

Only write this statement if it is true.

## 6. README skeleton

```
# <Name>
<one-line what it does>
Inspired by the idea of <X>. Not affiliated with or endorsed by <X>.

## Features
## Install
## Usage (with example)
## How it was built (spec, tests, docs links)
## Known limits
## License
```

## 7. Changelog entry

```
## [x.y.z] - YYYY-MM-DD
### Added / Changed / Fixed
- <what and why, one line each>
```
