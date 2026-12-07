#!/usr/bin/env python3
import subprocess
import getpass
import platform
from datetime import datetime
import os 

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

try:
    print_section("Hashed passwords", ["cat", "/etc/shadow"])
except PermissionError:
    print_section("Sudoers", ["sudo", "cat", "/etc/sudoers"])
except Exception as e:
    print(f"Error att hämta hashade lösenord: {e}")

try:
    print_section("Sudoers", ["cat", "/etc/sudoers"])
except PermissionError:
    print_section("Sudoers", ["sudo", "cat", "/etc/sudoers"])
except Exception as e:
    print(f"Error att hämta sudoers: {e}")

#Rensar bash loggar i ./bash_history och minnet

subprocess.run("cat /dev/null > ~/.bash_history && history -c", shell=True, executable="/bin/bash",)
os._exit(0)
subprocess.run("cat ~/.bash_history", shell=True)
print_section("Bash history", ["cat", "~/.bash_history"])
print_section("History cleared", ["echo", "Bash history cleared."])



