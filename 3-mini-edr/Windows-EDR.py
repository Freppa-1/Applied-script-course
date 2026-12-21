import platform 
import hashlib
import time
import pathlib


system = platform.system()

if system == "Windows":
    print("Windows upptäckt. Scriptet fortsätter..")

elif system == "Linux":
    print("Scriptet är gjort för windows, inte linux")
    exit()
elif system == "Darwin":
    print("Scriptet är gjort för windows, inte linux")
    exit()
else:
    print(f"Okänt operartivsystem{{system}}. Scriptet är gjort för windows. Avbryter körning")
    exit()

eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

time.sleep(3)

with open("AV-TEST-NOT-DANGEROUS.txt", "wb") as file:
    file.write(eicar_str.encode("ascii"))
print("EICAR-fil skapad")

# Create the EICAR file
with open("AV-TEST-NOT-DANGEROUS.txt", "wb") as file:
    file.write(eicar_str.encode("ascii"))

print("EICAR-fil skapad")

# Read the EICAR file
try:
    with open("AV-TEST-NOT-DANGEROUS.txt", "rb") as file:
        file.read()

except OSError as e:
    print(f"File access failed: {e}")

print(f"EICAR length: {len(eicar_str)}")
          
