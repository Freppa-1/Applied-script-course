# Applied-script (AS20) – Frans Schartau Handelsinstitut

Lösningar för övning 1–3 i kursen **Applied Script (20p)**. Varje katalog har en
egen `README.md`; nedan en översikt.

## Övningar

- [Övning 1 – Linuxinventering (recon)](1-mini-linux/README.md)
- [Övning 2 – MD5-hashar & Hashcat](2-mini-hash/README.md)
- [Övning 3 – AV/EDR-test (EICAR) i Windows](3-mini-edr/README.md)

## Bonusövningar (VG)

| Övning | Bonus | Lösning |
|--------|-------|---------|
| 1 – Bonus 1 | LinPEAS-analys | Två privesc-kontroller ur `linpeas.sh` (SUID-binärer, världsskrivbara kataloger) återimplementerade i `1-mini-linux/test.py` och `test.sh`, dokumenterade i README. |
| 1 – Bonus 2 | Signerade commits | SSH-signeringsnyckel (ed25519) kopplad som *Signing Key* på GitHub → commits visas som **Verified**. |
| 2 – Bonus 1 | SSM-PIN2 | `2-mini-hash/bonus1-ssm-pin2.py` – upprepad hashning, liten nyckelrymd. `--chain` sätts efter Dev Tools; inget facit hårdkodat. |
| 2 – Bonus 2 | yescrypt + John | `2-mini-hash/bonus2-john-crack.sh` – ordlisteattack (rockyou) mot `$y$`-hash. |
| 3 – Bonus 1 | VirusTotal API | `3-mini-edr/bonus1-vt-lookup.py` – SHA-256-uppslag mot VT (nyckel i `VT_API_KEY`). |
| 3 – Bonus 2 | ClamAV CI | `.github/workflows/malware-scan.yml` – ClamAV-scan vid push/PR. |

## Miljö

- Övning 1 & 2: Kali/Ubuntu (WSL)
- Övning 3: Windows 10/11 med Python 3 och Windows Defender
