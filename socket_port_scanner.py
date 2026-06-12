import socket # importerar socket lib för nätverksanslutningar
import sys # importerar sys lib för att hantera systemargument och programavslut

def probe_port(ip, port, timeout=0.5): #denna funktion tar input/ arguments ip , port och anger standard value timeout 0.5 dvs om inget annat anges. 
    try:
        sock=socket.socket(socket.AF_INET, socket.SOCK_STREAM) #vi skapar en tcp socket. AF_INET specifierar ipv4 och sock stream specifierar tcp. Om UDP önskas använd "SOCK_DGRAM". timeout sätts till 0.5sec.
        sock.settimeout(timeout)
        result= sock.connect_ex((ip, port)) #försöker connecta 
        sock.close() #stänger ner socket. 
        return result == 0 #kollar om result blir lika med 0. vilket innebär True. 
    except socket.error: #fångar socket.error 
        return False #om de blir en error returnerar den false.

def scan_ports(ip, port_range, timeout=0.5): #tar emot ip, port_range och default timeout på 0.5.
    open_ports = [] #tom array för att fånga spara resultaten i .

    for port in port_range: #för varje port i port_range
        if probe_port(ip, port, timeout): #om probe_port returnerar true
            print(f"[+] Port {port} is open") #printar den port och innehållet av port variabeln , är öppen.
            open_ports.append(port) #vi lägger in porten i open_ports arrayen.

    return open_ports # KORRIGERAD: Flyttat ut denna rad ur for-loopen (minskat indenderingen) så att skriptet inte avbryts efter första porten i loopen
    
def resolve_target(target): #funktionen tar emot argumenten "target"
    try: 
        ip= socket.gethostbyname(target) #.gethostbyname utför en dns lookup
        if ip != target: #om ipt inte är equal to target
            print(f"[*] Resolved {target} to {ip}") #printar den resolved innehållet av target , to  innehållet av ip.
        return ip # KORRIGERAD: Flyttat ut denna rad ur if-satsen så att den även returnerar IP-adressen om man anger en rå IP direkt (t.ex. 192.168.1.1) istället för ett domännamn
    except socket.gaierror: #tar emot get adress info error vilket sker vid misslyckade av dns resolution.
        print(f"[!] Could not resolve {target}") #printar  could not resolve var target
        return None #returnerar inget. 
    
def run_port_scan(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- Socket Port Scanner Menu ---") # printar en enkel rubrik för verktyget i menyn
    target = input("Enter target IP or hostname: ").strip() # tar emot målets ip eller host via textinmatning och tar bort tomma mellanslag
    max_port_str = input("Enter max port to scan (default: 1024): ").strip() or "1024" # tar emot max port som sträng, vid tom inmatning används standardvärdet "1024"

    try: # försöker konvertera den insamlade maxporten till ett heltal
        max_port = int(max_port_str) # konverterar den angivna maxport-strängen till en integer
    except ValueError: # fångar upp fel om användaren skrev bokstäver istället för siffror
        print("[!] Invalid port number. Using default 1024.") # printar felmeddelande att porten var felaktig och varnar att standard används
        max_port = 1024 # sätter maxporten till standardvärdet 1024 efter misslyckad konvertering

    if not target: # kollar om målet lämnades helt tomt
        print("[!] Error: Target IP or hostname is required.") # printar ett felmeddelande att viktig information saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    ip = resolve_target(target) # anropar funktionen resolve_target med det insamlade målet för dns-uppslagning
    if not ip: # kollar om ip är tomt vilket innebär att dns-uppslagningen misslyckades
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn

    print(f"[*] Scanning {ip} (ports 1-{max_port})...\n") # printar scanning ipt och port 1 till innehållet av max port... Ny rad.
    open_ports = scan_ports(ip, range(1, max_port + 1)) # open_ports är scannade ports output av ip och range 1 till maxport +1
 
    if open_ports: # om open ports true
        print(f"\n[*] Scan complete. {len(open_ports)} open port(s) found:") # printar den complete och antal portar.
        print(f"{'Port':<10}{'Likely Service':<20}") # printar ut kolumnrubriker med fast utrymme till vänster
        print("-" * 30) # printar ut ett linje-avskiljare med 30 streck

        common_services = { # par med key and value som sammanlänkar port med service. 
            21: "FTP", 22: "SSH", 23: "Telnet",
            25: "SMTP", 53: "DNS", 80: "HTTP",
            110: "POP3", 143: "IMAP", 443: "HTTPS",
            445: "SMB", 3306: "MySQL", 3389: "RDP",
            8080: "HTTP Proxy", 8443: "HTTPS Alt"
        }

        for port in sorted(open_ports): # för port i sorted open ports. 
            service = common_services.get(port, "Unknown")  # service blir resultatet av .get() functionen, denna defaultar till unkown om den inte finns med ilistan. 
            print(f"{port:<10}{service:<20}") # printar porten och dess troliga tjänst med snygg formatering i terminalen
    else: # om inga öppna portar hittades i listan
        print("\n[!] No open ports found.") # printar meddelande att inga portar var öppna

def main():
    if len(sys.argv) < 2: #om längden av sys.argv är lägre än 2
        print(f"Usage: python3 {sys.argv[0]} <target> [max_port]") 
        print(f"Exempel: python3 {sys.argv[0]} MACHINE_IP 1024")
        sys.exit(1) 

    target = sys.argv[1] # target är samma som innehållet av sys.argv index 1
    max_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1024 #max port är en integer som innehåller sys.argv index 2, om längden av sys.argv är högre än 2. annars är max port value = 1024.

    ip = resolve_target(target) 
    if not ip:
        sys.exit(1)

    print(f"[*] Scanning {ip} (ports 1-{max_port})...\n") #printar scanning ipt och port 1 till innehållet av max port... Ny rad.
    open_ports = scan_ports(ip, range(1, max_port + 1)) #open_ports är scannade ports output av ip och range 1 till maxport +1
 
    if open_ports: #om open ports true
        print(f"\n[*] Scan complete. {len(open_ports)} open port(s) found:") #printar den complete och antal portar.
        print(f"{'Port':<10}{'Likely Service':<20}") 
        print("-" * 30)

        common_services = { # par med key and value som sammanlänkar port med service. 
            21: "FTP", 22: "SSH", 23: "Telnet",
            25: "SMTP", 53: "DNS", 80: "HTTP",
            110: "POP3", 143: "IMAP", 443: "HTTPS",
            445: "SMB", 3306: "MySQL", 3389: "RDP",
            8080: "HTTP Proxy", 8443: "HTTPS Alt"
        }

        for port in sorted(open_ports): #för port i sorted open ports. 
            service = common_services.get(port, "Unknown")  #service blir resultatet av .get() functionen, denna defaultar till unkown om den inte finns med ilistan. 
            print(f"{port:<10}{service:<20}")
    else:
        print("\n[!] No open ports found.")

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt


## verktyg som nmap testar flertal portal parallelt och utför en synscan och inte hela handshaken vilket gör den mer stealthy. Denna skript kör 1 och 1 och utför en tcp handshake.