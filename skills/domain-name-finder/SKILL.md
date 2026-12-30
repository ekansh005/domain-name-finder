---
name: "domain-name-finder"
description: "Use when asked to brainstorm brandable names, check domain availability or prices, or vet a chosen name (web use, company register, trademarks, social handles, meaning) before buying."
---

# Domain name finder

## 1. Brief
From the request take: what the site does, language(s), target TLDs (ask if unclear; .com is a sensible default, plus the country TLD of the target market) and how many names. Default to 10.

## 2. Brainstorm
Generate 50-80 candidates that are short, easy to say and spell, and hint at what the site does. Mix descriptive words, animals or mascots, and local slang. Avoid ä/ö, or flag it.

## 3. Check availability
- Bulk check .com and other gTLDs with the Vercel `search_domains` tool (up to 200 names). It returns first-year and renewal price in USD. It does not buy anything.
- Vercel reports TLDs it does not sell (seen with .fi and .in) as unavailable. Never read that as taken. To confirm the tool supports a TLD, check a gibberish name on it.
- For those TLDs use RDAP. Find the server in https://data.iana.org/rdap/dns.json, then web-fetch `<server>/domain/<name>`. Known: .fi `https://rdap.fi/rdap/rdap/domain/<name>`, .in `https://rdap.nixiregistry.in/rdap/domain/<name>`. .io is not listed.
- A JSON record means registered. A client error most likely means unregistered, but say it is not confirmed. If unsure of a server, test a known registered domain first.
- A rate-limit error says nothing about the name. Retry once later, one at a time; otherwise drop it or mark it unchecked.
- The shell cannot reach RDAP hosts; use web fetch. Results may be stored copies.
- Check the gTLD first and run RDAP only for names that pass it.

## 4. Present the shortlist
Table: name, meaning, why it works. Then a top pick, prices, and caveats (confirm at a registrar, trademarks not yet checked). List only names that passed.

## 5. Full check of a chosen name (when asked)
Write a short report document covering:
1. Exact-name web search.
2. Company register of the target market. Example for Finland: `https://avoindata.prh.fi/opendata-ytj-api/v3/companies?name=<name>`.
3. Trademarks on TMview in a browser: the exact name, then each half of the name, filtered to relevant offices. List close marks with owner, class and status.
4. Handles on Instagram, TikTok, X, YouTube, Facebook. A missing profile does not guarantee the handle can be registered. Do not sign in; decline optional cookies.
5. Typo and alternative domains with renewal prices, since cheap first years often renew high.
6. Meaning, slang or negative undertones, pronunciation and spelling traps.
7. Competitors and any legal points for the business model.
8. Verdict and next steps.

State what was not verified. This is not legal advice.

## Never
Buy or register a domain or create an account unless the user asks and confirms.