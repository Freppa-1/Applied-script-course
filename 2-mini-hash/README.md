# Övning 2 – MD5 och numeriska lösenord

En övning i kursen Applied-script på Frans Schartau Handelsinstitut. Syftet är att undersöka hur lösenordets längd påverkar antalet möjliga kombinationer och att jämföra uppslag i en färdig hashtabell med att testa kandidater i Hashcat.

## Lösenordspolicy

`safe-hash.py` genererar 10 slumpmässiga testlösenord med Pythons `secrets`-modul. Varje lösenord består av 10 siffror (0–9) och kan börja med noll.

## Filer

- `safe-hash.py` genererar lösenorden och skriver ut ett MD5-hashvärde per rad.
- `my_passwords.txt` innehåller hashvärdena som används som testdata.
- `crack-hash.sh` kör Hashcat och visar vilka hashvärden som fick en matchning.

Knäckte alla dina lösenord under 10min, försök hårdade nästa gång >:) 
![pwned](pwned.png)
