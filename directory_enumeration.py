#!/usr/bin/env python3
"""
Skript för enumeration av mappar
Användning:
    python3 dir_enum.py <target_url> <ordlist> [extension]

Exempel:
    python3 dir_enum.py http://10.10.10.5 ordlista.txt .html
"""

import requests # importerar requests lib för att skicka http förfrågningar
import sys # importerar sys lib för att hantera systemargument och programavslut

def ladda_ordlista(filepath): # funktion tar emot en filväg för att läsa in ordlistan
    try: # försöker utföra koden nedan för filhantering
        with open(filepath, "r") as f: # KORRIGERAD: Ändrat från "ordlista" till filepath så att variabeln faktiskt används vid öppning
            ord= [line.strip() for line in f if line.strip()] # läser in varje rad, tar bort whitespace och sparar i en lista om raden inte är tom
        print(f"[*] laddats {len(ord)} entries from {filepath}") # printar ut hur många rader som laddades in från filen
        return ord # returnerar listan med ord om allt gick bra
    except FileNotFoundError: # fångar upp fel om filen saknas på angiven sökväg
        print(f"[!] Error: '{filepath}' kunde inte hittas.") # printar felmeddelande att filen inte existerar
        return [] # returnerar en tom lista eftersom ingen fil kunde läsas

def enumerera_dir(target_url, ordlista, extension=".html"): # funktion för att testa kataloger mot mål-urlen
    found = [] # skapar en tom lista för att spara hittade kataloger och filer

    for entry in ordlista: # loopar igenom varje ord i ordlistan
        url= f"{target_url}/{entry}{extension}" # bygger upp urlen med mål-urlen, ordet från listan och filändelsen
        try: # försöker utföra koden nedan för http anropet
            r= requests.get(url,timeout=3) # skickar en http get förfrågan med en timeout på 3 sekunder
            if r.status_code !=404: # kollar om serverns svar inte är en 404 error (sidan saknas)
                print(f"[+] {r.status_code} - {url}") # KORRIGERAD: Flyttat f-tecknet till rätt plats före citattecknet så strängen formateras rätt
                found.append(url) # lägger till den fungerande urlen i listan found
        except requests.ConnectionError: # tar emot felmeddelande om anslutningen misslyckas
            pass # hoppar över och fortsätter loopen om anslutningen nekas
        except requests.Timeout: # tar emot felmeddelande om anropet tar för lång tid
            pass # hoppar över och fortsätter loopen vid timeout

    return found # KORRIGERAD: Flyttat ut denna rad ur for-loopen (minskat indenderingen) så att skriptet inte avbryts efter första ordet
    
def run_directory_enum(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- Directory Enumeration Menu ---") # printar en enkel rubrik för verktyget i menyn
    target_url = input("Enter target URL (e.g., http://10.10.10.5): ").strip() # tar emot mål-urlen via textinmatning och tar bort tomma mellanslag
    ordlista_filepath = input("Enter wordlist path: ").strip() # tar emot sökvägen till ordlistan via textinmatning och tar bort tomma mellanslag
    extension = input("Enter file extension (default: .html): ").strip() or ".html" # tar emot filändelse, vid tom inmatning används standardvärdet ".html"

    if not target_url or not ordlista_filepath: # kollar om någon av de två obligatoriska fälten lämnades helt tomma
        print("[!] Error: Target URL and wordlist path are required.") # printar ett felmeddelande att viktig information saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    print(f"[*] Startar directory enumeration för {target_url}") # printar statusmeddelande och visar målets url
    ordlista = ladda_ordlista(ordlista_filepath) # anropar funktionen ladda_ordlista med den angivna sökvägen

    if not ordlista: # kollar om listan är tom eller inte kunde läsas
        print("[!] Inga ord att testa, Avslutas.") # printar felmeddelande att inga ord hittades
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn

    results = enumerera_dir(target_url, ordlista, extension) # anropar enumerera_dir funktionen med insamlade argument och sparar svaret i results
    print(f"\n [*] Enumeration klar. Hittat {len(results)} fungerande länk(ar).") # printar slutsammanfattningen med antalet hittade kataloger

def main(): # definierar huvudfunktionen där programmet startar vid direktkörning
    if len(sys.argv) < 3: # kollar om användaren skickade med färre än 3 argument i terminalen
        print(f"Använder: python3 {sys.argv} <target_url> <ordlista> [extension]") # printar instruktion för hur skriptet ska användas
        print(f"Exempel: python3 {sys.argv} http://10.10.10.5 ordlista.txt .html") # printar ett exempel på hur körningen kan se ut
        sys.exit(1) # avslutar programmet med felkod 1

    target_url = sys.argv # sparar det första argumentet från terminalen som målets url
    ordlista_filepath = sys.argv # sparar det andra argumentet från terminalen som sökvägen till ordlistan
    extension = sys.argv if len(sys.argv) > 3 else ".html" # sätter filändelse till argument tre om det finns, annars sätts standard till ".html"

    print(f"[*] Startar directory enumeration för {target_url}") # printar statusmeddelande och visar målets url
    ordlista = ladda_ordlista(ordlista_filepath) # anropar funktionen ladda_ordlista med den insamlade sökvägen

    if not ordlista: # kollar om listan är tom eller inte kunde läsas
        print("[!] Inga ord att testa, Avslutas.") # printar felmeddelande och varnar att skriptet stängs av
        sys.exit(1) # avslutar programmet med felkod 1

    results = enumerera_dir(target_url, ordlista, extension) # anropar enumerera_dir funktionen med insamlade argument och sparar svaret i results
    print(f"\n [*] Enumeration klar. Hittat {len(results)} fungerande länk(ar).") # printar slutsammanfattningen med antalet hittade kataloger

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt