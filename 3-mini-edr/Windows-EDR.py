import platform 
import hashlib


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

file = open("AV-TEST-NOT-DANGEROUS.", "W")
with open(file) as f:
    file.write(eicar_str)
print("Eicar-string fil skapad")

          



