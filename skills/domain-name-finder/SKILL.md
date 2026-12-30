---
name: domain-name-finder
description: Use when asked to brainstorm brandable names, check domain availability or prices, or vet a chosen name (web use, company register, trademarks, social handles, meaning) before buying.
license: MIT
compatibility: Works with any agent that supports Agent Skills. Needs web access; Python 3 and a browser are optional.
---

# Domain name finder

## 1. Brief
From the request take: what the site does, language(s), target TLDs (ask if unclear; .com is a sensible default, plus the country TLD of the target market) and how many names. Default to 10.

## 2. Brainstorm
Generate 50-80 candidates that are short, easy to say and spell, and hint at what the site does. Mix descriptive words, animals or mascots, and local slang. Avoid ä/ö, or flag it.

## 3. Check availability
Use whatever your environment offers. No particular vendor tool is required.

1. **Script** (needs Python 3 and network access): `python3 scripts/check_domains.py name.com name.fi`, run from this skill's folder. It reports `registered`, `likely-free` or `unknown`.
2. **Web fetch** (if the shell has no network): find the RDAP server for the TLD in https://data.iana.org/rdap/dns.json, then fetch `<server>/domain/<name>`. A domain record means registered. A 404 most likely means unregistered. Other errors tell you nothing.
3. **Registrar or domain search tool** (optional, for example an MCP connector): useful for bulk checks and prices. Such a tool may report TLDs it does not sell as unavailable, so test it with a gibberish name before trusting it for a TLD.

Rules:
- Some TLDs have no listed RDAP server (for example .io). Use a registrar tool or website for those.
- On a rate limit, retry once later, one at a time; otherwise mark the name unchecked.
- Never call a name free on an `unknown` result. A registrar confirms availability and price.

## 4. Present the shortlist
Table: name, meaning, why it works. Then a top pick, prices, and caveats (confirm at a registrar, trademarks not yet checked). List only names that passed.

## 5. Full check of a chosen name (when asked)
Write a short report covering (mark any step your tools cannot do as not checked):
1. Exact-name web search.
2. Company register of the target market. Example for Finland: `https://avoindata.prh.fi/opendata-ytj-api/v3/companies?name=<name>`.
3. Trademarks on TMview (needs a browser; if you have none, give the user the steps): the exact name, then each half of the name, filtered to relevant offices. List close marks with owner, class and status.
4. Handles on Instagram, TikTok, X, YouTube, Facebook. A missing profile does not guarantee the handle can be registered. Do not sign in; decline optional cookies.
5. Typo and alternative domains with renewal prices, since cheap first years often renew high.
6. Meaning, slang or negative undertones, pronunciation and spelling traps.
7. Competitors and any legal points for the business model.
8. Verdict and next steps.

State what was not verified. This is not legal advice.

## Never
Buy or register a domain or create an account unless the user asks and confirms.