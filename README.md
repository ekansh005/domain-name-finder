# domain-name-finder

An [Agent Skill](https://agentskills.io) that brainstorms brandable names, checks whether their domains are free, and vets the one you pick.

## What it does

- Generates candidate names from a short brief
- Bulk-checks domain availability and prices
- Uses RDAP for country TLDs the bulk tool does not cover (for example `.fi` and `.in`)
- Runs a full check on a chosen name: web use, company register, trademarks, social handles, meaning and legal points

## Requirements

- An agent that supports the `SKILL.md` format
- Web access (search and fetch, or a shell with network)
- Optional: Python 3 for the bundled RDAP checker, a browser tool for trademark and social handle checks, and a registrar or domain search tool for prices

## Install

```bash
git clone https://github.com/ekansh005/domain-name-finder
```

Then copy the skill to the folder your agent reads.

Codex, Cursor, GitHub Copilot, Gemini CLI and OpenCode:

```bash
mkdir -p ~/.agents/skills
cp -r domain-name-finder/skills/domain-name-finder ~/.agents/skills/
```

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r domain-name-finder/skills/domain-name-finder ~/.claude/skills/
```

Claude app: zip the `skills/domain-name-finder` folder and upload it as a skill.

Folder locations can change, so check your agent's documentation. For an agent without skill support, point it at `SKILL.md` in your prompt or instructions file.

## Use

> Find 10 brandable names for a recipe website, with .com and .de free.

## Limits

Availability results can be out of date, so confirm at a registrar before you rely on them. The trademark checks are not legal advice.

## License

MIT
