# Linux RECON Script

A Python course project for **Applied-script at Frans Schartau Handelsinstitut**. The exercise simulates the initial reconnaissance stage of a penetration test on a local Linux lab machine. Running one script produces a terminal report that answers questions such as “Which kernel is running?”, “How much disk space is available?” and “Which ports are listening?”

## Current state

The project is a working prototype developed in Ubuntu under WSL. The entry point is `test.py`. It prints a Swedish welcome banner with the current user, Linux distribution and local time, followed by sections with Swedish and English headings.

| Section | Information collected |
| --- | --- |
| System | Hostname, working directory, OS release, kernel and uptime |
| Hardware and storage | CPU details, memory and swap usage, and space available on the root filesystem |
| Networking | Interface addresses, default route and listening TCP and UDP sockets |
| Processes and accounts | Running processes, current user and groups, and the current account’s password status |

## What the exercise demonstrates

The script passes Linux commands and their arguments to Python’s `subprocess.run()`. A shared function captures output, labels each section and reports command failures so later checks can still run. The banner uses Python’s standard library to read system information and format the timestamp.

One lesson from the prototype is how shell syntax works. For example, passing a pipe character in an argument list sends it to the program as a literal argument. This matters for the account-filtering check.

## Running the project

**Review the end of the prototype before running it.** The current draft attempts to clear the user’s Bash history and then exits immediately. Remove that block for a read-only inventory run. The draft also attempts to print protected account and sudo configuration data. Omit those checks before sharing a report, and run the inventory as an ordinary user.

From the project directory on Linux or WSL Ubuntu, run:

```bash
uv run test.py
```

The script uses Python 3.10 or later and standard-library modules. It relies on local Linux utilities such as `ip`, `ss`, `lscpu` and `free`. Output reflects what the current Linux environment can see.

## Known limitations and next steps

- **Accounts with shells:** The draft’s pipeline needs to be replaced with a check of the shell field in each local account entry.
- **Command search path:** The PATH section needs to read the process environment directly.
- **Package updates:** The draft reports the APT history file’s modification time. Reading completed upgrade transactions would give the section a more meaningful result.
- **Portability:** APT-specific checks depend on the distribution. A future revision should distinguish an unavailable check from a successful check with an empty result.

## Bonus 1 – LinPEAS-analys

[LinPEAS](https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS) kördes som
vanlig användare (utan `sudo`) i labbmiljön för att identifiera möjliga vägar
till lokal privilege escalation. Två läsande kontroller valdes ut ur `linpeas.sh`
och återimplementerades i recon-skriptet (`test.py` och `test.sh`):

| Kontroll | Hämtad från LinPEAS | Varför |
|----------|---------------------|--------|
| `find / -perm -4000 -type f` | avsnittet *"SUID – Check easy privesc"* | Felkonfigurerade SUID-binärer är en vanlig privesc-vektor. |
| `find / -type d -perm -0002` | avsnittet *"Interesting writable files/folders"* | Världsskrivbara kataloger kan möjliggöra manipulation av filer, cron-jobb eller PATH. |

Källan till varje kommando står även som kommentar direkt i skripten.
