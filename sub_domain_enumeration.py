#!/usr/bin/env python3
"""
Skript för Subdomän Enumeration

"""

import requests # importerar requests lib för att skicka http förfrågningar
import sys # importerar sys lib för att hantera systemargument och programavslut

filväg= "Desktop/wordlist.txt" # sparar en standardsökväg till en ordlista i variabeln filväg
def ladda_ordlista(filepath): # funktion tar emot en filväg för att läsa in ordlistan
    try: # försöker utföra koden nedan för filhantering
        with open(filepath,"r") as f: # öppnar angiven ordlista i read-läge och sparar som variabeln f
            ord= [line.strip() for line in f if line.strip()] # läser in varje rad, tar bort whitespace och sparar i en lista om raden inte är tom
            print (f"[*]laddad{len(ord)} entries from {filepath}") # printar ut hur många rader som laddades in från filen
            return ord # returnerar listan med ord om allt gick bra
    except FileNotFoundError: # fångar upp fel om filen saknas på angiven sökväg
        print (f"[!] Error: '{filepath}'not found.") # printar felmeddelande att filen inte existerar
        return [] # returnerar en tom lista eftersom ingen fil kunde läsas

def enumerera_subdomain(domain, ordlista): # funktion för att testa subdomäner mot måldomänen
    found= [] # skapar en tom lista för att spara hittade subdomäner

    for sub in ordlista: # loopar igenom varje subdomän i ordlistan
        url= f"http://{sub}.{domain}" # bygger upp urlen med subdomänen och måldomänen
        try: # försöker utföra koden nedan för http anropet
            requests.get(url, timeout=3) # skickar en http get förfrågan med en timeout på 3 sekunder
            print (f"[+] Found: {url}") # printar ut den hittade subdomänen i terminalen
            found.append (url) # lägger till den fungerande urlen i listan found
        except requests.ConnectionError: # tar emot felmeddelande om anslutningen misslyckas
            pass # hoppar över och fortsätter loopen om anslutningen nekas
        except requests.Timeout: # tar emot felmeddelande om anropet tar för lång tid
            pass # hoppar över och fortsätter loopen vid timeout

    return found # returnerar listan med alla hittade subdomäner när loopen är klar
    
def run_subdomain_enum(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- Subdomain Enumeration Menu ---") # printar en enkel rubrik för verktyget i menyn
    domain = input("Enter target domain (e.g., example.com): ").strip() # tar emot måldomänen via textinmatning och tar bort tomma mellanslag
    ordlista_filepath = input(f"Enter wordlist path (default: {filväg}): ").strip() or filväg # tar emot sökväg till ordlistan, vid tom inmatning används variabeln filväg

    if not domain: # kollar om måldomänen lämnades helt tom
        print("[!] Error: Domain is required.") # printar ett felmeddelande att domän saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    print(f"[*] Startar subdomän enumeration för {domain}") # printar statusmeddelande att skanningen påbörjas
    ordlista = ladda_ordlista(ordlista_filepath) # anropar funktionen ladda_ordlista med den angivna eller förvalda sökvägen

    if not ordlista: # kollar om listan är tom eller inte kunde läsas
        print("[!] Inga ord att testa, Avslutas.") # printar felmeddelande att inga ord hittades
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn

    results = enumerera_subdomain(domain, ordlista) # anropar enumerera_subdomain funktionen med insamlade argument och sparar svaret i results
    print(f"\n [*] Enumeration klar. Hittat {len(results)} resultat.") # printar slutsammanfattningen med antalet hittade subdomäner

def main(): # definierar huvudfunktionen där programmet startar vid direktkörning
    if len(sys.argv) < 2: # kollar om användaren skickade med färre än 2 argument i terminalen
        print(f"Använder: python3 {sys.argv[0]} <domain> [ordlista]") # sys.argv används för att acceptera domän och ordlistans sökväg som commandline arguments. 
        print(f"exempel: python3 {sys.argv[0]} exempel.com subdomains.txt") # printar ett exempel på hur körningen kan se ut
        sys.exit(1) # avslutar programmet med felkod 1

    domain=sys.argv[1] # sparar det första argumentet från terminalen som målets domän
    ordlista_filepath = sys.argv[2] if len(sys.argv) > 2 else filväg # sätter filväg till argument två om det finns, annars sätts standardfilen från variabeln filväg

    print(f"[*] Startar subdomän enumeration för {domain}") # printar statusmeddelande att skanningen påbörjas
    ordlista= ladda_ordlista(ordlista_filepath) # anropar funktionen ladda_ordlista med den insamlade sökvägen

    if not ordlista: # kollar om listan är tom eller inte kunde läsas
        print("[!] Inga ord att testa, Avslutas.") # printar felmeddelande att inga ord hittades
        sys.exit(1) # avslutar programmet med felkod 1
        
    results= enumerera_subdomain(domain, ordlista) # anropar enumerera_subdomain funktionen med insamlade argument och sparar svaret i results
    print(f"\n [*] Enumeration klar. Hittat {len(results)} resultat.") # printar slutsammanfattningen med antalet hittade subdomäner

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt