# Python Pentester Toolbox

En samling av sju fristående nätverks- och säkerhetsverktyg integrerade i ett gemensamt menysystem.

## Inkluderade verktyg
1. **Simple Hash Cracker** (`simple_hash_cracker.py`)
2. **Socket Port Scanner** (`socket_port_scanner.py`)
3. **SSH Brute Force** (`ssh_brute_force.py`)
4. **Subdomain Enumeration** (`sub_domain_enumeration.py`)
5. **ARP Scanner** (`arp_scanner.py`)
6. **Automated Data Retrieval** (`automated_data_retrieval.py`)
7. **Directory Enumeration** (`directory_enumeration.py`)

## Installation och körning

Följ dessa steg för att ladda ner och köra verktygslådan på din dator:

### 1. Klona projektet
Öppna din terminal och kör följande kommandon för att ladda ner mappen och hoppa in i den:
```bash
git clone https://github.com/lilvexy/my-python-toolbox.git
cd my-python-toolbox
```

### 2. Installera externa bibliotek
Installera de nödvändiga paketen globalt på systemet. Vi använder flaggan `--break-system-packages` för att tillåta installationen på moderna Linux-distributioner:
```bash
sudo pip install -r requirements.txt --break-system-packages
```

### 3. Gör skripten körbara
För att kunna starta verktygslådan och dess moduler direkt som program i Linux, ge filerna körrättigheter:
```bash
chmod +x Toolbox.py
```

### 4. Starta verktyget
Kör verktygslådan med administratörsrättigheter (`sudo`), vilket krävs för att ARP-skannern ska kunna skicka råa paket på nätverket:
```bash
sudo ./Toolbox.py
```