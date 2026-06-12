#!/usr/bin/env python3
"""
Arp-Scanner, vår skanner kommer broadcasta en ARP förfrågan för varje IP inom target range.
Varje live enhet svarar med  dess MAC address, vi kommer att samla informationen för att mappa nätverket.
"""
from scapy.all import Ether, ARP, srp #Scapy är en  library för packet manipulation, man kan skapa, skicka samt tolka nätverkspaket via Python. 
import sys

def bygg_arp_paket(ip_range): #function för att bygga arp paketet med input av ip_Range
    broadcast_mac= "ff:ff:ff:ff:ff:ff" #sätter broadcast mac till broadcast adress. 
    ether_layer= Ether(dst=broadcast_mac) #skapar en ethernet frame adressed to broadcast mac adress.
    arp_layer= ARP(pdst=ip_range) #skapar en arp förfrågan för specifierade ip rangen. pdst(protokol destination) accepterar både individuella adresser och cidr ranges, dvs 10.10.10.10 och 10.10.10.0/24
    return ether_layer/arp_layer #operatorn stackar 2 lager till ett packet, dvs ethernet player och arp som payload. 


def scan_network(ip_range,interface="eth0", timeout=2): #function med ip range och interface "eth0" och timeout=2. 
    packet= bygg_arp_paket(ip_range)
    answered, unanswered = srp(packet, timeout=timeout, iface=interface, inter=0.1, verbose=False) #srp funktionen returnerar 2 listor, hosts som svarade och hosts som inte svarade. 
    hosts= []
    
    for sent, received in answered: 
        ip= received[ARP].psrc #vi extraherar ip adressen från arp layer (psrc) protokoll source. 
        mac= received[Ether].src #och dess mac adress från ethernetlayer (src)
        hosts.append((ip, mac)) #lägger till ip och mac i slutet av hosts variabeln.

    return hosts #returnerar innehållet av hosts. 

def run_arp_scan(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- ARP Scanner Menu ---") # printar en enkel rubrik för verktyget i menyn
    ip_range = input("Enter IP range to scan (e.g., 10.10.10.0/24): ").strip() # tar emot ip-rangen eller nätverket via textinmatning och tar bort tomma mellanslag
    interface = input("Enter network interface (default: eth0): ").strip() or "eth0" # tar emot nätverkskort som sträng, vid tom inmatning används standardvärdet "eth0"

    if not ip_range: # kollar om ip-rangen lämnades helt tom
        print("[!] Error: IP range is required.") # printar ett felmeddelande att viktig information saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    print(f"[*] Scannar {ip_range} on interface {interface}...") # printar texten och anger variabeln ip range och interface.
    hosts = scan_network(ip_range, interface) # sätter scan network med ip range och interface som input in i hosts variabeln.

    if hosts: # om hosts innehåller hittade enheter (inte är tom)
        print(f"\n [*] Hittad {len(hosts)} Live host(s):\n") # printar ut antalet hittade live-enheter i terminalen
        print(f"{'IP Adress': <20}{'MAC Adress':<20}") # printar kolumnrubriker för ip och mac med fast utrymme till vänster
        print("-" * 40) # printar ut en linje-avskiljare med 40 streck
        for ip, mac in hosts: # loopar igenom alla ip- och mac-par som lagrats i listan hosts
            print(f"{ip:<20}{mac:<20}") # printar ut varje enskild enhets ip och mac med snygg formatering
    else: # om inga svar erhölls på nätverket och listan är tom
        print("[!] Inga Hosts hittades. Dubbelkolla din ip range och interface.") # printar felmeddelande att inga enheter kunde hittas

def main():
    if len(sys.argv) < 2: # om längden av sys.argv är mindre än 2
    
        print(f"Usage: sudo python3 {sys.argv} <ip_range> [interface]") #outputtar texten och variabeln {sys.argv[0]}
        print(f"Exempel: sudo python3 {sys.argv} 10.10.10.0/24") #outputtar texten och variabeln sys.argv index 0.
        sys.exit(1) #avslutar
    
    ip_range= sys.argv
    interface= sys.argv if len(sys.argv) > 2 else "eth0" # variabeln interface sätts till sys argv index2 om längden av sys.argv är högre än 2, annars sätts eth0 till variabeln.

    print(f"[*] Scannar {ip_range} on interface {interface}...") #printar texten och anger variabeln ip range och interface.
    hosts= scan_network(ip_range, interface) #sätter scan network med ip range och interface som input in i hosts variabeln.

    if hosts:
        print(f"\n [*] Hittad {len(hosts)} Live host(s):\n")
        print(f"{'IP Adress': <20}{'MAC Adress':<20}")
        print("-" * 40)
        for ip, mac in hosts:
            print(f"{ip:<20}{mac:<20}")
    else:
            print("[!] Inga Hosts hittades. Dubbelkolla din ip range och interface.")

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt




#ARP skan är tystare än en ping sweep men den är inte osynlig. NIDS som snort eller suricata kan detektera ARP stormar, som innefattar stor menge arp förfrågningar som täcker subnet under en kort tidsperiod. 
# DAI (Dynamic ARP inspection) Kan också vara implementerad på hanterade switchar vilket innebär att arp paket checkas mot en trovärdig tabel och man droppar suspekta förfrågningar.
#