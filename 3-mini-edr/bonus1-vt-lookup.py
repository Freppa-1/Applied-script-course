#!/usr/bin/env python3
"""Ovning 3 - Bonus 1: VirusTotal Hash Lookup.

Tar emot en SHA-256-hash (via argument eller inmatning), fragar VirusTotals
API om filen/hashen ar kand/flaggad och skriver ut en sammanfattning.

API-nyckeln lases fran miljovariabeln VT_API_KEY - hardkoda ALDRIG nyckeln
i kallkoden och committa den ALDRIG till GitHub.

    export VT_API_KEY="din_nyckel_har"     # Linux/macOS
    $env:VT_API_KEY="din_nyckel_har"       # PowerShell

Anvandning:
    ./bonus1-vt-lookup.py <sha256>
    ./bonus1-vt-lookup.py            # fragar efter hashen interaktivt
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request

VT_URL = "https://www.virustotal.com/api/v3/files/{}"
SHA256_RE = re.compile(r"^[A-Fa-f0-9]{64}$")


def get_hash() -> str:
    """Hamtar hashen fran argv eller interaktiv inmatning och validerar den."""
    if len(sys.argv) > 1:
        value = sys.argv[1].strip()
    else:
        value = input("Ange SHA-256-hash: ").strip()

    if not SHA256_RE.match(value):
        print("[!] Ogiltigt format: en SHA-256 ar exakt 64 hexadecimala tecken.")
        sys.exit(2)
    return value.lower()


def lookup(sha256: str, api_key: str) -> None:
    req = urllib.request.Request(
        VT_URL.format(sha256),
        headers={"x-apikey": api_key, "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"[404] Hashen finns inte i VirusTotal: {sha256}")
        elif e.code == 401:
            print("[401] Felaktig eller saknad API-nyckel (VT_API_KEY).")
        elif e.code == 429:
            print("[429] Rate limit natt (free tier: 4/min, 500/dygn). "
                  "Vanta och forsok igen.")
        else:
            print(f"[{e.code}] Ovantat HTTP-fel: {e.reason}")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"[!] Natverksfel: {e.reason}")
        sys.exit(1)

    stats = data["data"]["attributes"]["last_analysis_stats"]
    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)
    total = sum(stats.values())

    print(f"\n[200] Traff for {sha256}")
    print("=" * 50)
    print(f"  Malicious : {malicious}")
    print(f"  Suspicious: {suspicious}")
    print(f"  Ovriga (harmless/undetected): {total - malicious - suspicious}")
    print(f"  Totalt antal motorer: {total}")
    verdict = "SKADLIG" if malicious else "ren/okand"
    print(f"\n  Sammanfattning: {malicious}/{total} motorer flaggar denna som {verdict}.")


def main() -> None:
    api_key = os.environ.get("VT_API_KEY")
    if not api_key:
        print("[!] Miljovariabeln VT_API_KEY ar inte satt.")
        print("    Satt den forst, t.ex.: export VT_API_KEY=\"din_nyckel\"")
        sys.exit(2)

    sha256 = get_hash()
    lookup(sha256, api_key)


if __name__ == "__main__":
    main()
