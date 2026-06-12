import requests # importerar requests lib för att skicka http förfrågningar
import os # importerar os lib för att hantera filer och mappar på systemet
import sys # importerar sys lib för att hantera systemargument och programavslut

def download_file(url, output_path):
    try:
        r=requests.get(url, allow_redirects=True, timeout=10) #hämtar url, anger att requests ska följa redirects by default och har default timeout på 10sek.
        r.raise_for_status() #inbyggd function som kollar om servern returnar en error code (tex 404 eller 500)

        with open(output_path, "wb") as f:# Öppnar filen (output_path) i binärt skrivläge ("wb") och kallar den för f
            f.write(r.content) # Skriver ner webbsvarets rådata (bytes) direkt i filen
        print(f"[+] Downloaded: {output_path} ({len(r.content)} bytes)")
        return True 
    except requests.ConnectionError:#tar emot connection error
        print(f"[!] Connection failed: {url}")
        return False
    except requests.Timeout:#tar emot timeouts
        print(f"[!] Request timed out: {url}")
        return False
    except requests.HTTPError as e: #tar emot http error
        print(f"[!] HTTP error: {e}")
        return False
    #om någon av ovan errors sker så returnerar den False. 
    
def download_large_file(url, output_path, chunk_size=8192): #default chunk size är satt på 8KB 
    try:
        r= requests.get(url, stream=True, allow_redirects=True, timeout=30) 
        r.raise_for_status()

        total = 0
        with open(output_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=chunk_size):#för chunk i r.iter_content 
                f.write(chunk)#skriver den ner chunk
                total +=len(chunk) #total är samma som +längden av chunk. 

            print(f"[+] Downloaded: {output_path} ({total} bytes)")
            return True
        
    except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as e: #samlar alla 3 typer av errors som e
            print(f"[!] Download failed: {e}")
            return False
    
def download_from_list(url_list, output_dir="downloads"):#tar url list och default output directory är "downloads" mappen.
    os.makedirs(output_dir, exist_ok=True) #skapar foldern downloads om den inte finns. Om den redan existerar så förhindrar exist_ok=true error.
    results = {"success": 0, "failed": 0}
    for url in url_list: #för urlen i url listan 
        filename= url.split ("/")[-1] #tar filnamn från varje url genom att dela vid "/ " och index -1 tar sista biten. 
        if not filename: #om de inte är finns en filename dvs slutar på /
            filename="index.html" #defaultar filename till index.html
        output_path= os.path.join(output_dir, filename) #output_path sätts till foldernamn/filnamnet. 

        if download_file(url, output_path):#om nedladdning av url till output path returnerar true.
            results["success"] += 1 #öka värdet på "success" med 1
        else:
            results ["failed"] += 1 # annars (om de blev False), öka värdet för "failed"  med 1


    print(f"\n[*] Complete: {results['success']} downloaded, {results['failed']} failed")
    return results

def run_data_retrieval(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- Automated Data Retrieval Menu ---") # printar en enkel rubrik för verktyget i menyn
    target = input("Enter URL or path to a text file with URLs: ").strip() # tar emot målet (en url eller en filväg) via textinmatning och tar bort tomma mellanslag

    if not target: # kollar om målet lämnades helt tomt
        print("[!] Error: URL or file path is required.") # printar ett felmeddelande att viktig information saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    if os.path.isfile(target): # kollar om det angivna målet är en existerande fil på datorn
        try: # försöker utföra koden nedan för filhantering
            with open(target, "r") as f: # öppnar textfilen i read-läge och sparar som variabeln f
                urls = [line.strip() for line in f if line.strip()] # läser in varje rad, tar bort whitespace och sparar i en lista om raden inte är tom
            print(f"[*] Loaded {len(urls)} URL(s) from {target}") # printar status på hur många urler som laddades in från filen
            download_from_list(urls) # anropar funktionen download_from_list för att ladda ner alla urler i listan
        except FileNotFoundError: # fångar upp fel om filen saknas på angiven sökväg
            print(f"[!] Error: File not found: {target}") # printar felmeddelande att textfilen inte existerar
    else: # om målet inte är en fil tolkar vi det som en enskild url som ska laddas ner
        filename = target.split("/")[-1] or "downloaded_file" # tar filnamnet från urlen genom att dela vid "/" eller sätter namnet till downloaded_file
        print(f"[*] Starting download for single URL: {target}") # printar statusmeddelande att nedladdningen påbörjas
        download_file(target, filename) # anropar download_file för att ladda ner den enskilda filen till datorn

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python3 {sys.argv} <url_or_file>")
        print(f"  Single file:  python3 {sys.argv} http://exempel.com")
        print(f"  From list:    python3 {sys.argv} urls.txt")
        sys.exit(1)

    target = sys.argv

    if os.path.isfile(target):
        with open(target, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
        print(f"[*] Loaded {len(urls)} URL(s) from {target}")
        download_from_list(urls)
    else:
        filename = target.split("/")[-1] or "downloaded_file"
        download_file(target, filename)

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt