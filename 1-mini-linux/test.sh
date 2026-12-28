#!/usr/bin/env bash

# Hostname and current directory
hostname
pwd

# Operating system and kernel
cat /etc/os-release
uname -r

# CPU, memory, and disk usage
lscpu
free -h
df -h /

# Network interfaces and default route
ip -brief address
ip route show default

# Processes and listening sockets
ps -ef
ss -tuln

# Local accounts configured with a common interactive shell
awk -F: '$7 ~ /\/(bash|dash|sh|zsh|fish|ksh|ash)$/ { print $1, $7 }' /etc/passwd

# Current user and password status
id
passwd -S

# Last completed package upgrade recorded in the current APT history log
awk '
    /^Start-Date:/ { upgraded = 0; failed = 0 }
    /^Upgrade:/    { upgraded = 1 }
    /^Error:/      { failed = 1 }
    /^End-Date:/ && upgraded && !failed { latest = $2 " " $3 }
    END { print (latest ? latest : "No completed upgrade found in this log") }
' /var/log/apt/history.log

# Uptime and current command search path
uptime
printf '%s\n' "$PATH"#!/usr/bin/env bash

# Hostname and current directory
# hostname
# pwd
#
# # Operating system and kernel
# cat /etc/os-release
# uname -r
#
# # CPU, memory, and disk usage
# lscpu
# free -h
# df -h /
#
# # Network interfaces and default route
# ip -brief address
# ip route show default
#
# # Processes and listening sockets
# ps -ef
# ss -tuln
#
# # Local accounts configured with a common interactive shell
# awk -F: '$7 ~ /\/(bash|dash|sh|zsh|fish|ksh|ash)$/ { print $1, $7 }' /etc/passwd
#
# # Current user and password status
# id
# passwd -S
#
# # Last completed package upgrade recorded in the current APT history log
# awk '
#     /^Start-Date:/ { upgraded = 0; failed = 0 }
#         /^Upgrade:/    { upgraded = 1 }
#             /^Error:/      { failed = 1 }
#                 /^End-Date:/ && upgraded && !failed { latest = $2 " " $3 }
#                     END { print (latest ? latest : "No completed upgrade found in this log") }
#                     ' /var/log/apt/history.log
#
#                     # Uptime and current command search path
#                     uptime
#                     printf '%s\n' "$PATH"

# --- Bonus 1 (LinPEAS): lokal privilege-escalation-enumeration -------------
# Två läsande kontroller hämtade från LinPEAS (peass-ng/PEASS-ng, linpeas.sh).

# SUID-binärer (LinPEAS: "SUID - Check easy privesc")
echo ""
echo "=== SUID-binärer (potentiell privesc) ==="
find / -perm -4000 -type f 2>/dev/null

# Världsskrivbara kataloger (LinPEAS: "Interesting writable files/folders")
echo ""
echo "=== Världsskrivbara kataloger (potentiell privesc) ==="
find / -path /proc -prune -o -type d -perm -0002 -print 2>/dev/null
