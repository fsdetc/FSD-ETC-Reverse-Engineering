# Analysis Playbook

How to understand a target without copying it. Everything here applies to GREEN targets (and the behavior-only parts to YELLOW).

## Contents
1. Target card
2. Passive research
3. Black-box behavior analysis
4. File format analysis
5. Protocol analysis
6. Authorized code and binary analysis
7. Architecture inference
8. Feature triage
9. Writing the behavior spec
10. Common mistakes

## 1. Target card

Fill this before anything else (template in `templates.md`): name, version, platform, class (GREEN/YELLOW/RED), why we are studying it, sources allowed, constraints, success criteria.

## 2. Passive research

Collect, with source and date:
- Official docs, help pages, API references, store listings
- Changelogs and release notes (they reveal features and bug history)
- Public issue trackers and forums (common pain points, requested features)
- Screenshots and public demos
- Public source repositories (license first)

Label each fact VERIFIED with a source, or UNVERIFIED if it came from a rumor or a single unclear post.

## 3. Black-box behavior analysis

Treat the app as a box. For every feature:

1. **Inputs**: what can the user give (text, files, settings, clicks, commands)?
2. **Outputs**: what comes back (screen, file, message, side effect)?
3. **States**: first run, normal, empty, loading, error, offline, locked.
4. **Rules**: ordering, limits, defaults, validation, permissions.
5. **Errors**: exact messages and when they appear.

Build a behavior matrix:

| ID | Feature | Input | Expected output | Edge cases tried | Evidence |
|---|---|---|---|---|---|
| B-001 | ... | ... | ... | empty, huge, unicode, wrong type | VERIFIED: tried on <date/version> |

Edge-case checklist: empty input, one item, many items, very long text, special characters and unicode, wrong type, missing file, no permission, no network, repeated action, interrupted action, different settings, different OS or version.

Capture **golden examples** (real input and real output pairs). They become tests later.

## 4. File format analysis (files the user owns or may study)

1. Collect several sample files, changing one thing at a time.
2. Check the extension, magic bytes, size, text vs binary.
3. Look for structure: header, length fields, repeated records, checksums, compression.
4. Form a hypothesis, label it INFERRED, then test it by changing a field and observing behavior.
5. Write the format spec (field, offset, type, meaning, evidence).
6. Write our own parser and writer, then a round-trip test: parse -> write -> parse gives identical data.
7. Keep unknown fields intact when rewriting files.

Prefer official format docs when they exist; they beat guessing.

## 5. Protocol analysis (own client/server or documented protocols)

- Only observe traffic of software you control or are permitted to analyze, on networks you control. Never intercept other people's traffic or bypass authentication or encryption.
- Record message types, fields, order, timing and error replies. Packet-capture tools exist for this on your own traffic.
- Write a message table and a sequence diagram in the spec.
- Build a small client or mock server from the spec and test against it.

## 6. Authorized code and binary analysis

Only for: the user's own builds, open-source code under its license, explicit written permission, or practice binaries.

- **Open source**: read the code to learn the design, then close it and write our own implementation from your spec. No pasting.
- **Own builds**: use logs, debuggers, profilers and tracing to find bugs and understand performance.
- **Permitted closed binaries**: tool categories include disassemblers/decompilers, debuggers, tracers and strings/symbol viewers. Record findings as *behavior and interface facts* in the spec (what it does, formats it reads, calls it exposes). Do not transcribe code, keys, or protected logic into our project.
- Never use any of this to bypass licensing, DRM, authentication or anti-cheat, or to find and use exploits against systems you do not own.

## 7. Architecture inference

From the outside you can only guess the internals. Write guesses as INFERRED and design our own architecture anyway. Our architecture should serve our constraints, not mimic theirs.

## 8. Feature triage

- **Must**: without it, the tool is pointless.
- **Should**: clearly useful, can ship in v1.1.
- **Could**: nice to have.
- **Skip**: not needed, risky, or legally gray.

Aim for a small Must list. A working small tool beats an unfinished big one.

## 9. Writing the behavior spec

Use the template in `templates.md`. Rules:
- Describe behavior in plain language, with IDs (B-001...).
- Every requirement has an acceptance check that can become a test.
- Mark evidence level on each item.
- Keep implementation hints out; the Architect decides how.

## 10. Common mistakes

- Starting to code before the spec exists
- Treating a guess as a fact
- Copying structure or names "just for speed"
- Testing only the happy path
- Forgetting versions: behavior changes between releases
- Skipping the license check
