#!/usr/bin/env python3
import subprocess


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
print_section("Accounts with shell", ["cat", "/etc/passwd", "|", "grep", "sh$"])
print_section("Current user", ["id"])
print_section("Last updates", ["ls", "-lt", "/var/log/apt/history.log"])
print_section("Uptime", ["uptime"])
print_section("Global path", ["echo", "$PATH"])


