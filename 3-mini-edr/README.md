# Övning 3 – AV/EDR malware test i Windows-miljö

Testar antivirus-/EDR-funktioner genom att skapa en känd men **helt ofarlig**
EICAR-testsignatur med Python och observera hur Windows Defender reagerar.
Detektionen verifieras via Event Viewer och PowerShell.

## Filer

| Fil | Beskrivning |
|-----|-------------|
| `Windows-EDR.py` | Kontrollerar OS (`platform`), beräknar SHA-256 (`hashlib`), skriver EICAR-filen och verifierar med `try/except` om AV/EDR tagit bort/karantänat den. |
| `get-telemetry.ps1` | Hämtar Event ID **1116** (detektion) och **1117** (åtgärd) ur Windows Defenders loggkanal med `Get-WinEvent`. |
| `bonus1-vt-lookup.py` | **Bonus** – frågar VirusTotals API (v3) om en SHA-256 är känd/flaggad. Nyckeln läses ur `VT_API_KEY`. |
| `dump.png` | Skärmdump: körning av båda skripten + detektionen i Defender-loggen + VT-träffen. |

## Systemkrav

- Windows 10/11 med Python 3
- Aktivt AV/EDR-skydd (Windows Defender på som standard)

## Användning

```powershell
python Windows-EDR.py      # skapar EICAR-filen, kollar AV-responsen
.\get-telemetry.ps1        # visar Defender-loggen (Event ID 1116 & 1117)
```

> ⚠️ Kör inte i produktionsmiljö med central loggning/aktiv XDR – EICAR är ofarlig
> men kan trigga larm mot en SOC/NOC.

## EICAR SHA-256 (IOC)

```
275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

VirusTotal: <https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f>

## Resultat (fyll i efter din körning)

- **Hotnamn (Event ID 1116):** `Virus:DOS/EICAR_Test_File` *(verifiera i din egen logg)*
- **Åtgärd (Event ID 1117):** Quarantine / Remove *(verifiera i din egen logg)*

![AV/EDR-detektion](dump.png)

## Bonus

- `bonus1-vt-lookup.py` – VirusTotal API-uppslag (kräver gratis API-nyckel i `VT_API_KEY`).
- ClamAV CI-pipeline – se `.github/workflows/malware-scan.yml` i repots rot.
