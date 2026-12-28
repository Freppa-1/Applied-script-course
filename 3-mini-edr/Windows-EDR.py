import platform
import hashlib
import time

# --- Kontrollera operativsystem -------------------------------------------
system = platform.system()

if system == "Windows":
    print("Windows upptäckt. Scriptet fortsätter..")
elif system == "Linux":
    print("Scriptet är gjort för Windows, inte Linux. Avbryter.")
    exit()
elif system == "Darwin":
    print("Scriptet är gjort för Windows, inte macOS. Avbryter.")
    exit()
else:
    print(f"Okänt operativsystem ({system}). Scriptet är gjort för Windows. Avbryter körning.")
    exit()

# --- EICAR-signatur + SHA-256 (IOC) + VirusTotal-länk ---------------------
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

# --- Skriv EICAR-testfilen till disk --------------------------------------
filnamn = "AV-TEST-NOT-DANGEROUS.txt"
with open(filnamn, "wb") as file:
    file.write(eicar_str.encode("ascii"))
print("EICAR-fil skapad")

# Vänta så att AV/EDR hinner reagera
time.sleep(3)

# --- Kontrollera om AV/EDR har agerat -------------------------------------
try:
    with open(filnamn, "rb") as file:
        innehall = file.read().decode("ascii")
    if innehall == eicar_str:
        print("[OK] Filen finns kvar och matchar EICAR – AV/EDR har INTE agerat "
              "(skyddet är av, eller katalogen scannas inte).")
    else:
        print("[??] Filen finns kvar men innehållet har ändrats.")
except OSError as e:
    print(f"[!!!] Filen kunde inte läsas: {e}")
    print("[!!!] AV/EDR har tagit bort eller karantänat filen – skyddet fungerar.")

print(f"EICAR length: {len(eicar_str)}")
