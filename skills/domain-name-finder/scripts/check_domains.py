#!/usr/bin/env python3
"""Check domain registration over RDAP. Standard library only.

Usage: check_domains.py example.com example.fi ...
Output: one line per domain: name<TAB>registered|likely-free|unknown<TAB>detail
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

BOOTSTRAP = os.environ.get("RDAP_BOOTSTRAP", "https://data.iana.org/rdap/dns.json")


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/rdap+json, application/json",
                                               "User-Agent": "domain-name-finder"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def servers():
    return {tld: urls[0] for tlds, urls in get(BOOTSTRAP)["services"] for tld in tlds}


def check(domain, table):
    base = table.get(domain.rsplit(".", 1)[-1])
    if not base:
        return "unknown", "no RDAP server listed for this TLD"
    try:
        data = get(base.rstrip("/") + "/domain/" + domain)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "likely-free", "404, confirm at a registrar"
        return "unknown", f"HTTP {e.code}"
    except (OSError, ValueError) as e:
        return "unknown", str(e)
    if data.get("objectClassName") == "domain":
        return "registered", ", ".join(data.get("status", []))
    return "unknown", "unexpected response"


def main(domains):
    if not domains:
        sys.exit(__doc__)
    try:
        table = servers()
    except (OSError, ValueError, KeyError) as e:
        sys.exit(f"cannot load RDAP server list: {e}")
    for i, domain in enumerate(domains):
        if i:
            time.sleep(1)  # be polite to registry servers
        name = domain.strip().lower().encode("idna").decode()
        print(name, *check(name, table), sep="\t")


if __name__ == "__main__":
    main(sys.argv[1:])
