# Lucrarea de laborator Nr. 10

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** Utilitare HTTP și automatizări în Python: httpstools.py, sesiuni, cookie-uri și autentificare  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Sarcina lucrării

În cadrul acestei lucrări de laborator s-a dezvoltat și testat modulul arsenal/aparare în depozitul Git Tehnici-de-Programare. Scopul principal a fost implementarea scripturilor parse_auth.py și detector.py pentru analiza fișierelor de jurnal de autentificare (ex. auth.log), identificarea tentativelor eșuate de autentificare pe adrese IP, detectarea atacurilor de tip Brute Force (pe baza depășirii unui prag prestabilit de încercări) și exportul structurat al rezultatelor în format JSON. De asemenea, lucrarea a inclus validarea codului prin suite automate de teste (pytest), gestionarea pachetelor Python prin fișiere __init__.py și sincronizarea corectă a modificărilor cu repozitoriul remote de pe GitHub prin rezolvarea divergențelor de Git.

![captură](media/image1.png)

*Fig-10.1*

În această imagine este ilustrată etapa inițială de structurare a pachetului Python prin comanda mkdir -p arsenal/aparare și crearea fișierelor modulului (__init__.py, parse_auth.py, detector.py, test_detector.py). Este prezentată rularea suitei de teste pytest -q arsenal/aparare/test_detector.py (rezultat 2 passed in 0.02s). Se observă depanarea execuției modulelor Python, crearea fișierului de jurnal auth.log și rularea scripturilor parse_auth și detector pe fișierul de jurnal, cu afișarea numărului de eșecuri per IP (ex: 203.0.113.9: 13, 198.51.100.7: 2) și identificarea suspecților de Brute Force la depășirea pragului de 10 încercări. De asemenea, este prezentat flag-ul --json pentru structurarea rezultatelor.

![captură](media/image2.png)

*Fig-10.2*

Această imagine prezintă finalul ieșirii în format JSON pentru detectorul de atacuri Brute Force și rerularea cu succes a suitei de teste unitare via pytest (2 passed in 0.01s). În continuare sunt ilustrate operațiunile de versionare a codului sursă: adăugarea fișierelor modificate în staging (git add arsenal/aparare), crearea commit-ului "aparare: parse_auth robust + detector brute force" și încercările de trimitere a modificărilor prin git push. Se observă respingerea push-ului de către GitHub (! [rejected] main -> main (fetch first)) din cauza existenței unor modificări la distanță (remote) ce nu se regăseau în depozitul local.

![captură](media/image3.png)

*Fig-10.3*

În această imagine este ilustrată rezolvarea divergențelor din repozitoriu prin executarea comandei git pull. Se observă descărcarea obiectelor remote, aplicarea strategiei de îmbinare automată (ort strategy) și crearea commit-ului de merge care integrează raportul anterior (Lucrarea de laborator nr 9 Tehnici de programare.docx). După reconcilierea istoricului local cu cel remote, modificările din modulul arsenal/aparare au fost trimise cu succes către depozitul de pe GitHub prin comanda git push (rezultat 0506a22..f6ef51a main -> main).

## Concluzii

În cadrul lucrării de laborator Nr. 10 au fost exersate și aplicate tehnici de analiză și defensivă cibernetică prin dezvoltarea unor instrumente de parsare a jurnalelor de sistem și detectare a atacurilor de tip Brute Force în Python. A fost structurat corect pachetul modular arsenal.aparare, s-a asigurat formatarea flexibilă a datelor (text simplu și JSON) și s-a validat funcționalitatea codului prin teste automate cu pytest. Procesul de dezvoltare a fost completat de bunele practici de versionare cu Git, incluzând gestionarea ramurilor, reconcilierea modificărilor concurente prin git pull și sincronizarea securizată a depozitului pe platforma GitHub.

---

## Cod sursă

### arsenal/aparare/parse_auth.py

```python
import re
from collections import Counter

TIPAR = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+) port")

def esec(linie):
    """
    Întoarce un tuplu (user, ip) dacă rândul reprezintă un eșec de autentificare, altfel None.
    """
    m = TIPAR.search(linie)
    if m is None:
        return None
    return (m.group(1), m.group(2))

def citeste_esecuri(cale):
    """
    Parcurge fișierul jurnal și strânge eșecurile într-o listă de dicționare.
    Gestionează excepția FileNotFoundError pentru a evita un traceback urât.
    """
    esecuri = []
    try:
        f = open(cale, encoding="utf-8")
    except FileNotFoundError:
        print("nu gasesc", cale)
        return esecuri
    
    with f:
        for linie in f:
            r = esec(linie)
            if r is not None:
                esecuri.append({"user": r[0], "ip": r[1]})
    return esecuri

def pe_ip(esecuri):
    """
    Întoarce un obiect Counter cu numărul de apariții pentru fiecare adresă IP.
    """
    return Counter(e["ip"] for e in esecuri)

def main():
    import sys
    cale = sys.argv[1] if len(sys.argv) > 1 else "arsenal/aparare/start/auth.log"
    esecuri = citeste_esecuri(cale)
    counts = pe_ip(esecuri)
    
    print(f"Esecuri de autentificare: {len(esecuri)}")
    for ip, n in counts.most_common():
        print(f"  {ip}: {n}")

if __name__ == "__main__":
    main()
```

### arsenal/aparare/detector.py

```python
import argparse
import json
from collections import Counter
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip

def suspecti(counts, prag=10):
    """
    Întoarce o listă de tupluri (ip, n) cu n >= prag, sortate descrescător după n.
    Validează ca pragul să fie cel puțin 1, altfel ridică ValueError.
    """
    if prag < 1:
        raise ValueError(f"prag invalid: {prag} (cel putin 1)")
    
    # Filtrare și sortare descrescătoare după numărul de eșecuri (n)
    rezultat = [(ip, n) for ip, n in counts.items() if n >= prag]
    rezultat.sort(key=lambda x: x[1], reverse=True)
    return rezultat

def main():
    p = argparse.ArgumentParser(description="Detector de brute force din auth.log")
    p.add_argument("log", help="Calea către fișierul auth.log")
    p.add_argument("--prag", type=int, default=10, help="Pragul minim pentru suspiciune")
    p.add_argument("--json", action="store_true", help="Afișează rezultatul în format JSON")
    a = p.parse_args()
    
    esecuri = citeste_esecuri(a.log)
    counts = pe_ip(esecuri)
    
    try:
        sus = suspecti(counts, a.prag)
    except ValueError as e:
        print(e)
        return

    if a.json:
        raport = {
            "esecuri": len(esecuri),
            "pe_ip": dict(counts),
            "suspecti": sus
        }
        print(json.dumps(raport, indent=2))
    else:
        print(f"Esecuri de autentificare: {len(esecuri)}")
        for ip, n in counts.most_common():
            print(f"  {ip}: {n}")
        
        print(f"Suspecti (prag {a.prag}):")
        for ip, n in sus:
            print(f"  {ip}  ({n} incercari)  BRUTE FORCE")

if __name__ == "__main__":
    main()
```

### arsenal/aparare/test_detector.py

```python
from collections import Counter
import pytest
from arsenal.aparare.detector import suspecti

def test_pragul_taie():
    c = Counter({"a": 13, "b": 2})
    assert suspecti(c, 10) == [("a", 13)]

def test_prag_invalid():
    with pytest.raises(ValueError):
        suspecti({}, 0)
```
