# domain-name-finder

A Claude skill that brainstorms brandable names, checks whether their domains are free, and vets the one you pick.

## What it does

- Generates candidate names from a short brief
- Bulk-checks domain availability and prices
- Uses RDAP for country TLDs the bulk tool does not cover (for example `.fi` and `.in`)
- Runs a full check on a chosen name: web use, company register, trademarks, social handles, meaning and legal points

## Requirements

- The Vercel connector (`search_domains`) for bulk checks and prices
- Web search and web fetch for RDAP and research
- A browser tool for trademark and social handle checks

## Install

Claude Code:

```bash
git clone https://github.com/ekansh005/domain-name-finder
cp -r domain-name-finder/skills/domain-name-finder ~/.claude/skills/
```

Claude app: zip the `skills/domain-name-finder` folder and upload it as a skill.

## Use

> Find 10 brandable names for a recipe website, with .com and .de free.

## Limits

Availability results can be out of date, so confirm at a registrar before you rely on them. The trademark checks are not legal advice.

## License

MIT
