# FSD ETC Reverse Engineering

An AI skill that turns your agent into a disciplined engineering team: **Analyzer, Architect, Developer, Debugger, Tester, Documenter**.

It studies how an app, tool, mod or plugin **behaves**, writes a behavior spec, then builds an **original, independent version** with tests and docs. Inspiration, not copying.

## What's inside

- `fsd-engineering-agent/` — the skill: `SKILL.md`, reference guides, check scripts, and a working example (`examples/wc-clean-room/`)

## Install

Copy the `fsd-engineering-agent` folder into your agent's skills directory, then restart the agent.

- **Claude Code:** `~/.claude/skills/fsd-engineering-agent/`
- **OpenAI Codex:** `~/.codex/skills/fsd-engineering-agent/` (user) or `.codex/skills/fsd-engineering-agent/` (inside a repo)
- **Other agents:** if your agent does not read `SKILL.md` folders, paste the contents of `SKILL.md` (and the references you need) into its custom instructions or project instructions file such as `AGENTS.md`.

Check your agent's own docs for the exact current location and format, since these can change.

## Check that it works

```bash
cd fsd-engineering-agent
python scripts/validate_skill.py                        # packaging check
python scripts/check_project.py examples/wc-clean-room  # example passes all checks
cd examples/wc-clean-room && python -m unittest discover -s tests
```

## How it works

1. **Authorization gate** — classifies the target (GREEN / YELLOW / RED) before any analysis.
2. **Analyze** — behavior spec with evidence labels (VERIFIED / INFERRED / UNVERIFIED).
3. **Design** — the simplest stack that fits your constraints.
4. **Build MVP** — smallest working slice first, built from the spec only.
5. **Test** — every Must-have covered by a test that actually ran.
6. **Document** — README, CHANGELOG, decisions, provenance.

## Responsible use

Use this skill on your own software, open-source projects (follow their licenses), public documentation and formats, and software you have permission to analyze. The skill is built to refuse license/DRM/security bypass, malware, asset or code theft. This is not legal advice; rules vary by country and license.

## License

MIT License — see [LICENSE](LICENSE).

---

Built by [FSD ETC](https://fsdetc.web.app) — Freedom, Success, Dream.
