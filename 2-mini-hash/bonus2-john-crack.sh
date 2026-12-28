#!/bin/bash
# Ovning 2 - Bonus 2: Ordlisteattack mot yescrypt-hash ($y$) med John the Ripper.
#
# Tar emot en shadow-rad ELLER en fil med shadow-poster, extraherar
# anvandarnamn + hash, sakerstaller att rockyou finns och kor en
# ordlisteattack med John. Inget losenord eller facit ar hardkodat.
#
# Anvandning:
#   ./bonus2-john-crack.sh "kali:\$y\$j9T\$...\$..."      # en rad direkt
#   ./bonus2-john-crack.sh /etc/shadow                      # hel fil (kraver sudo)
#   sudo ./bonus2-john-crack.sh                             # laser sista raden i /etc/shadow

set -euo pipefail

WORKFILE="$(mktemp /tmp/john_shadow.XXXXXX)"
ROCKYOU_GZ="/usr/share/wordlists/rockyou.txt.gz"
ROCKYOU="/usr/share/wordlists/rockyou.txt"

cleanup() { rm -f "$WORKFILE"; }
trap cleanup EXIT

# --- 1. Bygg arbetsfilen med shadow-poster --------------------------------
if [[ $# -eq 0 ]]; then
    if [[ ! -r /etc/shadow ]]; then
        echo "[!] Kan inte lasa /etc/shadow - kor med sudo eller ange en shadow-rad/fil." >&2
        exit 2
    fi
    tail -n 1 /etc/shadow > "$WORKFILE"
elif [[ -f "$1" ]]; then
    if [[ ! -r "$1" ]]; then
        echo "[!] Filen $1 gar inte att lasa (behovs sudo for /etc/shadow?)." >&2
        exit 2
    fi
    grep -E '^[^:]+:\$' "$1" > "$WORKFILE" || true
else
    echo "$1" > "$WORKFILE"
fi

if [[ ! -s "$WORKFILE" ]]; then
    echo "[!] Hittade inga shadow-poster att knacka." >&2
    exit 2
fi

echo "[*] Shadow-poster som ska knackas:"
cut -d: -f1 "$WORKFILE" | sed 's/^/    anvandare: /'

# --- 2. Sakerstall att rockyou finns --------------------------------------
if [[ ! -f "$ROCKYOU" ]]; then
    if [[ -f "$ROCKYOU_GZ" ]]; then
        echo "[*] Packar upp rockyou.txt.gz ..."
        gunzip -k "$ROCKYOU_GZ"
    else
        echo "[!] Hittar varken $ROCKYOU eller $ROCKYOU_GZ." >&2
        echo "    Installera med: sudo apt install wordlists" >&2
        exit 3
    fi
fi

# --- 3. Kor John the Ripper med ordlistan ---------------------------------
if ! command -v john &>/dev/null; then
    echo "[!] John the Ripper ar inte installerat (sudo apt install john)." >&2
    exit 4
fi

echo "[*] Startar ordlisteattack med John the Ripper ..."
john --wordlist="$ROCKYOU" "$WORKFILE" || true

echo ""
echo "[*] Knackta losenord (--show):"
echo "=================="
john --show "$WORKFILE"
echo "=================="
echo "[*] Klart!"
