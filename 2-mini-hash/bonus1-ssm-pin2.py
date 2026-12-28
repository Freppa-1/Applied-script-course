#!/usr/bin/env python3
"""Ovning 2 - Bonus 1: SSM-PIN2 (upprepad hashning, begransad nyckelrymd).

Utmaningen anvander UPPREPAD hashning: utdatan fran en hashfunktion matas in i
nasta. Eftersom en PIN-kod har en liten nyckelrymd (t.ex. 10^4 = 10000 varden)
gar hela utrymmet att testa pa ett ogonblick - det ar sjalva poangen.

VIKTIGT: Hardkoda inget facit. Oppna utmaningssidan "Pin2 - SSM" och las i
Dev Tools vilka algoritmer som faktiskt kors och i vilken ordning. Satt sedan
--chain till samma kedja. Exempel pa kedjor du kan stota pa:
    --chain md5,sha256        # sha256(md5(pin)), hex matas vidare
    --chain sha256,sha256     # dubbel sha256
    --chain sha1              # enkel sha1

Masken (nyckelrymden) styrs av --length (antal siffror) och --charset.

Anvandning:
    ./bonus1-ssm-pin2.py <mal-hash> --chain md5,sha256 --length 4
    ./bonus1-ssm-pin2.py <mal-hash> --chain sha256 --length 6 --charset 0123456789
"""

import argparse
import hashlib
import itertools
import sys

VALID = set(hashlib.algorithms_available)


def apply_chain(pin: str, chain: list[str]) -> str:
    """Applicerar hash-kedjan: forsta steget pa klartext-PIN:en, darefter
    matas foregaende hex-digest in som text till nasta algoritm (det vanliga
    monstret for upprepad hashning i den har typen av utmaning)."""
    data = pin.encode("utf-8")
    digest = ""
    for algo in chain:
        digest = hashlib.new(algo, data).hexdigest()
        data = digest.encode("utf-8")
    return digest


def main() -> None:
    p = argparse.ArgumentParser(description="SSM-PIN2 brute-force (upprepad hashning).")
    p.add_argument("target", help="Mal-hashen (hex) fran utmaningen.")
    p.add_argument("--chain", default="sha256",
                   help="Komma-separerad hash-kedja, t.ex. md5,sha256 (default: sha256).")
    p.add_argument("--length", type=int, default=4, help="Antal tecken i PIN (default 4).")
    p.add_argument("--charset", default="0123456789",
                   help="Tillatna tecken (default 0-9).")
    args = p.parse_args()

    chain = [a.strip().lower() for a in args.chain.split(",") if a.strip()]
    for algo in chain:
        if algo not in VALID:
            print(f"[!] Okand algoritm '{algo}'. Tillgangliga t.ex.: "
                  f"{', '.join(sorted(hashlib.algorithms_guaranteed))}")
            sys.exit(2)

    target = args.target.strip().lower()
    total = len(args.charset) ** args.length
    print(f"[*] Kedja: {' -> '.join(chain)} | langd: {args.length} | "
          f"nyckelrymd: {total} varden")

    for combo in itertools.product(args.charset, repeat=args.length):
        pin = "".join(combo)
        if apply_chain(pin, chain) == target:
            print(f"[+] TRAFF! PIN = {pin}")
            print(f"    {' -> '.join(chain)}('{pin}') = {target}")
            sys.exit(0)

    print("[-] Ingen traff. Kontrollera algoritm-kedjan (--chain), "
          "langden (--length) och teckenuppsattningen (--charset) mot Dev Tools.")
    sys.exit(1)


if __name__ == "__main__":
    main()
