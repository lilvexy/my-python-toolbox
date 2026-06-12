import sys # importerar sys lib för att hantera systemargument och programavslut
import subprocess # importerar subprocess lib för att kunna köra terminalkommandon inifrån python

# ----- Automatisk installation av beroenden -----
def installera_beroenden(): # funktion för att kontrollera och installera saknade externa paket
    required_packages = { # skapar en dictionary med modulnamn mappat till version för pip
        "requests": "requests>=2.31.0",
        "paramiko": "paramiko>=3.4.0",
        "scapy": "scapy>=2.5.0"
    }
    
    for module_name, pip_name in required_packages.items(): # loopar igenom varje paket i vår dictionary
        try: # försöker utföra koden nedan för att se om biblioteket redan finns
            __import__(module_name) # testar att importera modulen för att se om den är installerad
        except ImportError: # om modulen saknas på systemet triggas detta undantag
            print(f"[*] Saknad modul upptäckt: {module_name}") # meddelar användaren att biblioteket inte hittades
            print(f"[*] Installerar {pip_name} automatiskt globalt...") # meddelar att en automatisk installation påbörjas
            try: # försöker köra terminalkommandot för installationen
                # Kör "pip install" via samma python-miljö och tillåter installation på moderna Linux-system
                subprocess.check_call([sys.executable, "-m", "pip", "install", pip_name, "--break-system-packages"]) 
                print(f"[+] Installation av {module_name} slutförd!") # meddelar i terminalen att installationen lyckades
            except subprocess.CalledProcessError as e: # fångar upp fel om pip-kommandot misslyckas
                print(f"[!] Fel: Kunde inte installera {module_name} automatiskt. ({e})") # varnar användaren att den automatiska biten misslyckades
                print("[!] Vänligen kör manuellt: sudo pip install -r requirements.txt --break-system-packages") # ger manuella instruktioner till användaren
                sys.exit(1) # avslutar programmet med felkod 1

# Kör igenom kollen och installationen av externa paket innan dina egna filer importeras
installera_beroenden()

# ----- Import från dina separata skriptfiler -----
try: # försöker importera alla funktioner från dina andra skriptfiler i samma mapp
    from simple_hash_cracker import run_hash_cracker # importerar hashknäckarfunktionen
    from socket_port_scanner import run_port_scan # importerar portskannarfunktionen
    from ssh_brute_force import run_ssh_brute # importerar ssh brute force-funktionen
    from sub_domain_enumeration import run_subdomain_enum # importerar subdomän enumeration-funktionen
    from arp_scanner import run_arp_scan # importerar arp-skannarfunktionen
    from automated_data_retrieval import run_data_retrieval # importerar data retrieval-funktionen från din fil
    from directory_enumeration import run_directory_enum # importerar katalog enumeration-funktionen
except ImportError as e: # fångar upp fel om någon av dina egna .py-filer saknas eller har felaktiga namn i mappen
    print(f"[!] Error importing modules: {e}") # printar ut exakt vilket av dina egna skript som inte kunde hittas
    print("[!] Make sure all script files are in the same folder.") # påminner användaren att hålla alla filer samlade i samma katalog
    sys.exit(1) # avslutar programmet med felkod 1

def show_menu(): # funktion för att visa textmenyn i terminalen
    """Display the toolbox menu."""
    print("\n" + "=" * 40) # printar ut en ram av likhetstecken
    print("   Python Pentester Toolbox") # printar verktygslådans huvudtitel
    print("=" * 40) # printar ut en ram av likhetstecken
    print("  1. Simple Hash Cracker") # printar menyval nummer 1
    print("  2. Socket Port Scanner") # printar menyval nummer 2
    print("  3. SSH Brute Force") # printar menyval nummer 3
    print("  4. Subdomain Enumeration") # printar menyval nummer 4
    print("  5. ARP Scanner") # printar menyval nummer 5
    print("  6. Automated Data Retrieval") # printar menyval nummer 6
    print("  7. Directory Enumeration") # printar menyval nummer 7
    print("  8. Exit") # printar menyval nummer 8 för att stänga av programmet
    print("=" * 40) # printar ut en ram av likhetstecken

def main(): # definierar huvudfunktionen där programmets loop körs
    actions = { # skapar en dictionary (mappning) som kopplar menyvalen till rätt funktioner
        "1": run_hash_cracker, # kopplar strängen "1" till funktionen run_hash_cracker
        "2": run_port_scan, # kopplar strängen "2" till funktionen run_port_scan
        "3": run_ssh_brute, # kopplar strängen "3" till funktionen run_ssh_brute
        "4": run_subdomain_enum, # kopplar strängen "4" till funktionen run_subdomain_enum
        "5": run_arp_scan, # kopplar strängen "5" till funktionen run_arp_scan
        "6": run_data_retrieval, # kopplar strängen "6" till funktionen run_data_retrieval
        "7": run_directory_enum, # kopplar strängen "7" till funktionen run_directory_enum
    } # avslutar dictionaryn actions

    while True: # startar en oändlig loop för att hålla igång menyn tills användaren stänger av
        show_menu() # anropar funktionen show_menu för att visa alternativen för användaren
        choice = input("\nSelect an option: ").strip() # tar emot användarens menyval och tar bort tomma mellanslag

        if choice == "8" or choice == "exit": # kollar om användaren valde 8 alternativt skrev "exit"
            print("[*] Exiting toolbox. Goodbye.") # printar ett hejdå-meddelande i terminalen
            break # avbryter loopen vilket gör att programmet avslutas
        elif choice in actions: # kollar om användarens val finns med i vår dictionary actions
            print() # printar en tom rad för att göra det mer lättläst
            try: # försöker köra det valda verktyget
                actions[choice]() # anropar funktionen som hör till det valda numret
            except Exception as e: # fångar upp om det blir något oväntat fel inuti det skript som körs
                print(f"\n[!] An error occurred while running this tool: {e}") # printar ut ett felmeddelande med information om vad som kraschade
        else: # om användaren matar in något annat än siffrorna 1 till 8
            print("[!] Invalid option. Enter 1-8.") # printar en varning och uppmanar användaren att välja rätt siffra

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta igång hela verktygslådan