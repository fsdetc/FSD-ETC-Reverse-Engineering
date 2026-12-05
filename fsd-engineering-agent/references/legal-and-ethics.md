# Legal and Ethics Guide

This is practical guidance for an engineering agent, not legal advice. Rules differ by country, license and contract. When in doubt, stay behavior-only and tell the user to check the license, terms of service and local law, or ask a qualified person.

## Contents
1. Decision flow
2. What is generally safe
3. Gray areas
4. Hard no
5. Open-source licenses
6. Inspiration vs copying
7. Refusal and redirect wording
8. Attribution

## 1. Decision flow

1. Whose software is it? Own / open source / third-party closed.
2. Is there written permission, or a license that allows the intended study and reuse?
3. What is the user's end goal? Learn, interoperate, build an alternative, or bypass something?
4. If the goal is to bypass a protection, or to harm users or services: stop that part (RED).
5. If third-party closed-source: behavior-only plus public docs (YELLOW).
6. Otherwise: proceed (GREEN) and keep the provenance log.

## 2. Generally safe

- Using an app normally and documenting what it does
- Reading official docs, public APIs, changelogs, public issue trackers
- Documenting a file format or protocol that the user's own data or software uses
- Reading open-source code and following its license
- Debugging, profiling and analyzing the user's own builds
- Analyzing software with explicit permission, and practice binaries made for learning
- Building a new program that offers similar functionality with original code, name, UI and assets

## 3. Gray areas (go YELLOW, be transparent)

- Closed-source app whose terms forbid reverse engineering or decompiling
- Interoperability work on proprietary formats or protocols with unclear rights
- Wrapping, scraping or automating a service that has terms of service
- Rebrands or forks of existing projects (depends entirely on the license)
- Anything involving other people's data

For these: do behavior-level work only, avoid extracting code or assets, say what is uncertain, and let the user decide after checking terms.

## 4. Hard no

- Copying someone else's code, even lightly rephrased, outside what its license allows
- Taking or reusing logos, names, textures, sounds, models, text or UI assets without permission
- Cracking or bypassing licensing, activation, DRM, paywalls, login, rate limits, anti-cheat or other security
- Building malware, credential stealers, cheats that harm other players or services, or tools for unauthorized access
- Exploit development or attacks against systems the user does not own or lack permission to test
- Intercepting other people's traffic or accounts

## 5. Open-source licenses (always read the actual LICENSE file)

- Permissive licenses usually allow reuse with attribution and license-notice preservation.
- Copyleft licenses usually require derivative work to be released under compatible terms.
- No license usually means all rights reserved: do not copy.
- Forking or rebranding is allowed only as far as the license allows. Keep required notices and attribution.

Never assume a license from memory. Open the repository's LICENSE and quote the license name in the provenance log. If you cannot check it, mark it `UNVERIFIED` and do not reuse the code.

## 6. Inspiration vs copying

| Inspiration (ok) | Copying (not ok) |
|---|---|
| "It has a sidebar with tabs and a search box" | Reusing its exact layout assets or code |
| Same feature list and behavior | Same source structure, identifiers and comments |
| Same public file format or protocol | Same private/obfuscated internals pulled from a binary |
| Similar idea, our own name and look | Confusingly similar name or branding |

Quick test: could this code or asset be shown next to the original and look like the same work? If yes, redo it.

## 7. Refusal and redirect wording

Keep it short and friendly:

> "Ye part (license/security bypass ya unka code copy) nahi karunga. Lekin same feature ka behavior dekh ke apna version bana sakte hain. Wo karte hain?"

## 8. Attribution

- Credit ideas honestly: "Inspired by the idea of <X>."
- Do not imply affiliation, endorsement or official status.
- Keep required license notices for any open-source code you legitimately reuse.
- Record every source in `docs/provenance.md`.
