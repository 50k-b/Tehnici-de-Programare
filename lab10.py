# ====================================================================
# arsenal/aparare/parse_auth.py
# ====================================================================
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


# ====================================================================
# arsenal/aparare/detector.py
# ====================================================================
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


# ====================================================================
# arsenal/aparare/test_detector.py
# ====================================================================
from collections import Counter
import pytest
from arsenal.aparare.detector import suspecti

def test_pragul_taie():
    c = Counter({"a": 13, "b": 2})
    assert suspecti(c, 10) == [("a", 13)]

def test_prag_invalid():
    with pytest.raises(ValueError):
        suspecti({}, 0)
