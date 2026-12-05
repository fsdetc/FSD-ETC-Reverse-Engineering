# FSD Engineering Agent

A skill (`SKILL.md` format) that turns an AI agent into a disciplined engineering team: **Analyzer, Architect, Developer, Debugger, Tester, Documenter**.

It teaches the agent to study how an app, tool, mod or plugin **behaves**, write a spec, then build an **original, independent version** with tests and docs. Inspiration, not copying.

## What is inside

| Path | Purpose |
|---|---|
| `SKILL.md` | Main instructions (authorization gate, rules, pipeline, definition of done) |
| `references/` | Legal/ethics guide, analysis playbook, build/test playbook, templates |
| `scripts/check_project.py` | Checks that a finished project has spec, tests, docs, provenance and no obvious secrets |
| `scripts/validate_skill.py` | Checks this skill's own packaging |
| `examples/wc-clean-room/` | Small working example of the full workflow (with tests) |

## Install

Skills use a folder containing `SKILL.md`. Copy the whole `fsd-engineering-agent` folder into your agent's skills directory, then restart the agent.

- **Claude Code:** `~/.claude/skills/fsd-engineering-agent/`
- **OpenAI Codex:** `~/.codex/skills/fsd-engineering-agent/` (user) or `.codex/skills/fsd-engineering-agent/` (inside a repo). Restart Codex after copying.
- **Other agents:** if your agent does not read `SKILL.md` folders, paste the contents of `SKILL.md` (and the references you need) into its custom instructions or project instructions file such as `AGENTS.md`.

Check your agent's own docs for the exact current location and format, since these can change.

## Check that it works

```bash
python scripts/validate_skill.py                       # packaging check
python scripts/check_project.py examples/wc-clean-room  # example passes all checks
cd examples/wc-clean-room && python -m unittest discover -s tests
```

Then ask your agent something like: *"Use the fsd-engineering-agent skill: study how a simple command-line counter behaves and build our own version with tests."* A good run shows an authorization class, a behavior spec with evidence labels, tests that were actually run, and a short final report.

## Responsible use

Use this skill on your own software, open-source projects (follow their licenses), public documentation and formats, and software you have permission to analyze. The skill is built to refuse license/DRM/security bypass, malware, asset or code theft. This is not legal advice; rules vary by country and license.

## License

MIT License — see [LICENSE](LICENSE).
