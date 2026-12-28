#!/usr/bin/env python3
import subprocess
import getpass
import platform
from datetime import datetime

#Banner i början av skriptet
def print_banner():
    username = getpass.getuser()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        distro = platform.freedesktop_os_release()["PRETTY_NAME"]
    except OSError:
        distro = "Okänd distribution"

    title = "Välkommen till mitt RECON-skript för Linux-miljö"
    details = f"Körs av: {username} | Distribution: {distro} | Datum: {timestamp}"
    border = "*" * (max(len(title), len(details)) + 4)

    print(border)
    print(f"  {title}")
    print(f"  {details}")
    print(border)

#Omgjord version på run.subprocess som hanterar fel och skriver ut relevant information
def print_section(title, command):
    print(f"\n=== {title} ===")

    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print(f"Command unavailable: {command[0]}")
        return
    except subprocess.CalledProcessError as error:
        print(f"Command failed (exit code {error.returncode}).")
        if error.stderr:
            print(error.stderr.strip())
        return

    output = result.stdout.rstrip()
    print(output or "(no output)")

#Alla bash kommandon som körs i skriptet
print_banner()
print_section("Hostname", ["hostname"])
print_section("Current directory", ["pwd"])
print_section("Operating system", ["cat", "/etc/os-release"])
print_section("Kernel version", ["uname", "-r"])
print_section("CPU", ["lscpu"])
print_section("Memory", ["free", "-h"])
print_section("Disk space on /", ["df", "-h", "/"])
print_section("Network interfaces", ["ip", "-brief", "address"])
print_section("Default route", ["ip", "route", "show", "default"])
print_section("Current processes", ["ps", "-ef"])
print_section("Listening ports", ["ss", "-tuln"])
print_section(
    "Lokala konton med känt interaktivt skal",
    ["awk", "-F:", '$7 ~ /\\/(bash|dash|sh|zsh|fish|ksh|ash)$/ {print $1, $7}',
     "/etc/passwd"],
)
print_section("Nuvarande användare", ["id"])

print_section(
    "Senaste paketuppgradering i aktuell APT-logg",
    ["awk", """
        /^Start-Date:/ { upgraded = 0; failed = 0 }
        /^Upgrade:/    { upgraded = 1 }
        /^Error:/      { failed = 1 }
        /^End-Date:/ && upgraded && !failed { latest = $2 " " $3 }
        END {
            if (latest) print latest
            else print "Ingen slutförd paketuppgradering hittades i aktuell logg."
        }
    """, "/var/log/apt/history.log"],
)
print_section("Uptime", ["uptime"])
print_section("Sökväg för denna process", ["printenv", "PATH"])
print_section("Lösenord status", ["passwd", "-S"])

# Hashade lösenord och sudoers kräver root; print_section rapporterar felet
# kontrollerat om vi kör som vanlig användare.
print_section("Hashed passwords", ["cat", "/etc/shadow"])
print_section("Sudoers", ["cat", "/etc/sudoers"])

# --- Bonus 1 (LinPEAS): lokal privilege-escalation-enumeration -------------
# Två läsande kontroller hämtade från LinPEAS (peass-ng/PEASS-ng, linpeas.sh).
# Körs som vanlig användare, utan sudo, och ändrar inget på systemet.
#
# 1) SUID-binärer. LinPEAS listar filer med SUID-biten satt eftersom en
#    felkonfigurerad SUID-binär kan ge privilege escalation.
#    Källa: linpeas.sh -> avsnittet "SUID - Check easy privesc, exploits and write perms".
print_section(
    "SUID-binärer (potentiell privesc)",
    ["bash", "-c", "find / -perm -4000 -type f 2>/dev/null"],
)

# 2) Världsskrivbara kataloger. LinPEAS flaggar skrivbara sökvägar eftersom de
#    kan möjliggöra manipulation av filer, cron-jobb eller PATH-kapning.
#    Källa: linpeas.sh -> avsnittet "Interesting writable files/folders".
print_section(
    "Världsskrivbara kataloger (potentiell privesc)",
    ["bash", "-c", "find / -path /proc -prune -o -type d -perm -0002 -print 2>/dev/null"],
)
