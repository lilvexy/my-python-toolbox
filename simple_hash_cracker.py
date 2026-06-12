import hashlib # importerar hashlib lib för kryptografiska hasfunktioner
import sys # importerar sys lib för att hantera systemargument och programavslut

def compute_hash(text, algorithm="md5"): #tar input av text och defaultar md5 algo.
    h=hashlib.new(algorithm) #sparar new funktionen från hashlib som h vilket gör att vi kan ange alternativa algos istället för att hårdkoda md5.
    h.update(text.encode()) #encodar string till bytes, vilket krävs för hashlib. 
    return h.hexdigest()  #returns the hash as hecadecimal string.

def crack_hash(target_hash, wordlist_path, algorithm="md5"):
    try:
        with open(wordlist_path, "r") as f: #öppnar ordlistan for reading. 
            for line_number, line in enumerate(f, start=1): #Loopar filen. line_number får radnumret (startar på 1) och line får texten 
                candidate = line.strip() #tar bort radbrytning och tomma textsträngar.
                if not candidate: # Om raden är tom, hoppa över den och gå till nästa varv i loopen.
                    continue
                candidate_hash = compute_hash(candidate, algorithm)
                print (f"[*] {candidate} -> {candidate_hash}") #printar * innehåll av candidate -> candidate_hash innehållet till terminalen. 

                if candidate_hash == target_hash.lower(): #om kandidat hashen är samma som target_hash i små bokstäver
                  print(f"[+] Match found after {line_number} attempts!") 
                  print(f"[+] Plaintext: {candidate}")
                  return candidate  
                
        print(f"[-] Exhausted wordlist. No match found.")
        return None
    except FileNotFoundError:
        print(f"[!] Wordlist not found: {wordlist_path}")
        return None
    
def run_hash_cracker(): # funktion som anropas automatiskt när användaren väljer alternativet i Toolbox.py
    print("--- Simple Hash Cracker Menu ---") # printar en enkel rubrik för verktyget i menyn
    target_hash = input("Enter target hash: ").strip() # tar emot hashen som ska knäckas via textinmatning och tar bort tomma mellanslag
    wordlist_path = input("Enter wordlist path: ").strip() # tar emot sökvägen till ordlistan via textinmatning och tar bort tomma mellanslag
    algorithm = input("Enter algorithm (default: md5): ").strip() or "md5" # tar emot algoritm som sträng, vid tom inmatning används standardvärdet "md5"

    if not target_hash or not wordlist_path: # kollar om någon av de två obligatoriska fälten lämnades helt tomma
        print("[!] Error: Target hash and wordlist path are required.") # printar ett felmeddelande att viktig information saknas
        return # avbryter funktionen och hoppar tillbaka till huvudmenyn i Toolbox.py

    print(f"[*] Target hash: {target_hash}") # printar ut den angivna målhashen i terminalen
    print(f"[*] Algorithm:   {algorithm}") # printar ut vilken hashalgoritm som kommer att användas
    print(f"[*] Wordlist:    {wordlist_path}") # printar ut sökvägen till ordlistan som läses
    print(f"[*] Cracking...\n") # printar ut ett statusmeddelande att knäckningen påbörjas

    result = crack_hash(target_hash, wordlist_path, algorithm) # anropar crack_hash funktionen med de insamlade värdena och sparar svaret i result

    if result: # kollar om result innehåller det knäckta lösenordet (om värdet inte är none)
        print(f"\n[*] Hash cracked successfully.") # printar framgångsmeddelande i terminalen
    else: # om result är none och inget lösenord matchade hashen
        print(f"\n[*] Try a larger wordlist or a different algorithm.") # printar tips om att testa en större ordlista eller annan algoritm

def main():
    if len(sys.argv) < 3:
       print(f"Usage: python3 {sys.argv} <hash> <wordlist> [algorithm]")
       print(f"Exempel: python3 {sys.argv} 5f4dcc3b5aa765d61d8327deb882cf99 wordlist.txt md5")
       print(f"Supported: md5, sha1, sha256, sha512")
       sys.exit(1)

    target_hash = sys.argv
    wordlist_path = sys.argv
    algorithm = sys.argv if len(sys.argv) > 3 else "md5"  

    print(f"[*] Target hash: {target_hash}")
    print(f"[*] Algorithm:   {algorithm}")
    print(f"[*] Wordlist:    {wordlist_path}")
    print(f"[*] Cracking...\n")

    result = crack_hash(target_hash, wordlist_path, algorithm)

    if result:
        print(f"\n[*] Hash cracked successfully.")
    else:
        print(f"\n[*] Try a larger wordlist or a different algorithm.")

if __name__ == "__main__": # kollar om skriptet körs direkt som huvudprogram istället för att importeras som en modul
    main() # anropar huvudfunktionen för att starta hela skriptet om filen kördes direkt


## Väljer att använda en for loop istället för .read() eller .readlines() för att läsa in en ordlista som rockyou.txt med över 14mil lösenord skulle ta upp mycket ram utrymme.