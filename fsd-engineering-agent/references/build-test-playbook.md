# Build, Test and Debug Playbook

## Contents
1. Design principles
2. MVP slicing
3. Coding standards
4. Test strategy
5. Debug protocol
6. Honest verification
7. Security hygiene
8. Release checklist
9. Minecraft and mod projects

## 1. Design principles

- Simplest design that meets the Must list.
- One module, one job. Clear interfaces between modules.
- Configuration in files, not hardcoded.
- Fail clearly: useful error messages, no silent failures.
- Choose tools the user can actually run (device, budget, skill level).

## 2. MVP slicing

1. Pick the smallest end-to-end slice (input -> core logic -> output).
2. Make it work and test it.
3. Add features one at a time, each with its test.
4. Re-run all tests after every addition.

## 3. Coding standards

- Own names, own structure, own UI text and assets.
- Small functions, clear names, comments only for the "why".
- Validate inputs. Handle empty, huge and malformed data.
- Release resources (files, sockets, threads).
- Pin dependency versions, and check each dependency's license.
- No secrets in code. Use environment variables or local config files that are git-ignored.

## 4. Test strategy

Derive tests from the behavior spec (B-IDs). Name tests after the IDs.

| Type | Purpose |
|---|---|
| Unit | Core logic, one behavior each |
| Golden | Real input/output pairs captured during analysis |
| Edge | Empty, huge, unicode, wrong type, missing file |
| Round-trip | parse -> write -> parse is identical |
| Regression | One test per fixed bug |
| End-to-end | The whole tool, as a user would run it |

Rules:
- Every Must-have has at least one test.
- Tests must fail when the feature is broken (check by briefly breaking it).
- Report real counts. Never say "all tests pass" without running them.
- Compare against the *spec*, never against someone's internals.

## 5. Debug protocol

1. **Reproduce** reliably; write the exact steps.
2. **Isolate**: smallest input and smallest code path.
3. **Hypothesize** causes; test one at a time.
4. **Fix the root cause**, not the symptom.
5. **Regression test** for the bug.
6. **Re-run everything.**
7. Log: what broke, why, what changed.

Common causes: version mismatch, wrong working directory or path, missing dependency, off-by-one, null/empty input, encoding, timing and ordering, stale cache, platform differences.

## 6. Honest verification

- Run what you can in the available environment. Show the command and the real result.
- If something cannot be run here (needs a game client, a device, a GUI, hardware, a paid service): write "NOT RUN", say why, and give the exact manual test steps and the expected result.
- If a test fails, report it. Do not edit the test to pass unless the test itself is wrong, and say so.
- Never invent versions, APIs, flags or file formats. Check official docs or mark UNVERIFIED.

## 7. Security hygiene

- No keys, tokens, passwords, personal data in code, docs, logs or examples.
- Sanitize any sample data.
- Validate all external input; never run untrusted input as code or shell.
- Least privilege for any permissions the tool requests.
- Check dependencies come from official sources.

## 8. Release checklist

- [ ] Version number and CHANGELOG entry
- [ ] README: what, install, usage, examples, limits
- [ ] License file for our project (user chooses)
- [ ] Credits and "inspired by" notes, no false affiliation claims
- [ ] Tests run, report attached
- [ ] No secrets, no copied assets
- [ ] Known issues listed

## 9. Minecraft and mod projects

- Confirm the **game version**, **loader or server software** (for example Fabric, Forge, NeoForge, Paper) and the API version from the loader's or project's official documentation before writing code. Do not assume they are compatible with each other.
- Read the license of any mod, plugin or client before studying or reusing it. Fork and rebrand work follows that license only.
- Do not copy another mod's code, textures, models, sounds or names.
- Features that give unfair advantages in multiplayer: build only for singleplayer, the user's own server, or servers that explicitly allow them. Do not help bypass anti-cheat or server rules.
- Respect Mojang/Microsoft account and launcher security: never build anything that captures or leaks other people's credentials or tokens.
- If the user works mobile-only or has no PC, prefer approaches that can be built in the cloud or on-device, and say clearly what still needs a game client to test. Keep manual test steps ready.
- For recorded or published content: remind the user to credit inspirations, and keep the project's name and branding original.
