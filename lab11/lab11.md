# Lucrarea de laborator Nr. 11

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** Utilitare HTTP și automatizări în Python: httpstools.py, sesiuni, cookie-uri și autentificare  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Sarcina lucrării

În cadrul acestei lucrări de laborator s-a dezvoltat și testat modulul arsenal/windows în depozitul Git Tehnici-de-Programare. Scopul principal a fost modelarea proceselor și a evenimentelor unui sistem Windows ca obiecte în Python: clasele Proces și Eveniment, definite cu @dataclass, fiecare cu metoda e_suspect, prin care obiectul decide singur dacă este suspect (un proces pornit din folderele Temp sau Roaming; un eveniment cu ID-ul 4625, 1102 sau 7045 ori cu nivelul critical). Datele au fost încărcate din fișierele procese.json și evenimente.json prin despachetarea dicționarelor (Proces(**d)). Apoi a fost realizată clasa Inventar, cu constructorul alternativ din_json (@classmethod), metodele suspecte() și pe_user() și un raport de alarme, afișat în format text sau în format JSON (argparse, opțiunea --json, funcția asdict). Codul a fost validat prin teste automate (pytest), iar rezultatele au fost trimise în depozitul remote de pe GitHub.

![captură](media/image1.png)

*Fig-11.1*

În această imagine este ilustrat codul scris în fișierul arsenal/windows/inventar.py pentru clasele Proces și Eveniment. Se observă rularea python3 -m arsenal.windows.inventar, care afișează 3120 update.exe și reprezentarea obiectului Proces(pid=3120, nume='update.exe', ...), generată automat de @dataclass. A doua rulare, fără argument, a dat eroarea „the following arguments are required: capturi”, deoarece fișierul conținea deja funcția main() cu argparse. Comanda cat arsenal/windows/inventar.py arată începutul fișierului: importurile, constantele CAI_SUSPECTE și SUSPECTE_ID, metoda e_suspect a clasei Proces (any(c in self.cale for c in CAI_SUSPECTE)) și clasa Eveniment, a cărei metodă e_suspect întoarce True dacă ID-ul se află în SUSPECTE_ID sau nivelul este „critical”.

![captură](media/image6.png)

*Fig-11.2*

Imaginea continuă conținutul fișierului inventar.py: funcțiile procese_din_json și evenimente_din_json, care construiesc liste de obiecte cu Proces(**d) și Eveniment(**d) pornind de la json.load; clasa Inventar, cu constructorul alternativ din_json (@classmethod, care primește cls), metoda __len__ și metodele de interogare suspecte() și pe_user() (gruparea proceselor pe utilizator cu setdefault); începutul funcției main(), cu argparse (argumentul capturi și opțiunea --json).

![captură](media/image5.png)

*Fig-11.3*

În această imagine se vede finalul funcției main(): cu opțiunea --json se construiește un dicționar cu cheile suspecte și alarma (obiectele sunt convertite cu asdict) și se scrie cu json.dumps (indent=4, ensure_ascii=False), iar fără opțiune se afișează un rezumat citibil. Rularea python3 -m arsenal.windows.inventar arsenal/windows/start dă rezultatul așteptat: Procese: 7 | suspecte: 2, cu update.exe (pid 3120, din Temp) și svch0st.exe (pid 3890, din Roaming), apoi Evenimente: 8 | alarma: 5, adică trei evenimente 4625 (logon eșuat), evenimentul 7045 (serviciu instalat: WinUpdateSvc) și evenimentul 1102 (jurnalul de audit a fost șters). Ultima comandă rulează raportul cu opțiunea --json.

![captură](media/image4.png)

*Fig-11.4*

Imaginea prezintă continuarea ieșirii în format JSON: lista suspecte, cu cele două procese (pid, nume, user, cale), și lista alarma, cu evenimentele 4625 (de trei ori, nivel warning, cont administrator), 7045 (sursa System, contul SYSTEM, mesajul „A service was installed: WinUpdateSvc”) și începutul evenimentului 1102, de nivel critical. Câmpurile din JSON corespund câmpurilor claselor Proces și Eveniment.

![captură](media/image3.png)

*Fig-11.5*

Imaginea arată finalul ieșirii JSON (evenimentul 1102, nivel critical, mesajul „The audit log was cleared”), apoi crearea fișierului test_inventar.py cu nano și rularea python3 -m pytest -q arsenal/windows/test_inventar.py (3 passed in 0.03s). Urmează versionarea codului: git add arsenal/ și git commit -m „Lab 11: obiecte si clase”, care a adăugat patru fișiere (inventar.py, procese.json, evenimente.json și test_inventar.py), apoi două încercări de git push, respinse de GitHub (! [rejected] main -> main (fetch first)), deoarece depozitul remote conținea modificări care lipseau local.

![captură](media/image2.png)

*Fig-11.6*

În această imagine este rezolvată respingerea push-ului: git pull aduce modificările de pe remote (fișierul Lucrarea de laborator nr 10 Tehnici de programare.docx) și le îmbină cu strategia ort, după care git push reușește (90edc38..744ad6e main -> main). La final, testele rulate din nou dau 3 passed in 0.02s, iar raportul de alarme este afișat din nou: Procese: 7 | suspecte: 2 și Evenimente: 8 | alarma: 5.

## Concluzii

În cadrul lucrării de laborator Nr. 11 au fost aplicate noțiunile de programare orientată pe obiecte în Python pe un scenariu de securitate informațională: inventarul proceselor și jurnalul de evenimente ale unei mașini Windows. Au fost definite clasele Proces, Eveniment și Inventar cu @dataclass, care generează automat metodele __init__, __repr__ și __eq__, iar comportamentul (metoda e_suspect) a fost legat direct de date. S-au folosit un constructor alternativ cu @classmethod, transformarea dicționarelor JSON în obiecte (Proces(**d)) și a obiectelor înapoi în dicționare (asdict), pentru un raport de alarme în format text sau JSON, ales din linia de comandă cu argparse. Analiza a identificat procesele suspecte update.exe (pornit din Temp) și svch0st.exe (pornit din Roaming, cu un nume care imită svchost.exe) și cinci evenimente de alarmă (4625, 7045 și 1102). Codul a fost validat prin trei teste pytest, rulate cu python3 -m pytest din rădăcina depozitului, iar lucrarea a fost predată prin Git; respingerea push-ului a fost rezolvată cu git pull, apoi git push.

---

## Cod sursă

### arsenal/windows/inventar.py

```python
from dataclasses import dataclass, asdict
import json
import argparse

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}

@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str
    
    def e_suspect(self):
        # TODO rezolvat (A2): True dacă una din CAI_SUSPECTE este în self.cale
        return any(c in self.cale for c in CAI_SUSPECTE)

@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str
    
    def e_suspect(self):
        # TODO rezolvat (A3): True dacă self.id în SUSPECTE_ID SAU self.nivel == "critical"
        return self.id in SUSPECTE_ID or self.nivel.lower() == "critical"

def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        # TODO rezolvat (A4): intoarce lista de obiecte Proces
        return [Proces(**d) for d in json.load(f)]

def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]

@dataclass
class Inventar:
    procese: list
    
    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            # TODO rezolvat (B1): returnează instanța cls cu procesele mapate
            return cls([Proces(**d) for d in json.load(f)])
            
    def __len__(self):
        return len(self.procese)
    
    def suspecte(self):
        # TODO rezolvat (B2): lista proceselor cu p.e_suspect()
        return [p for p in self.procese if p.e_suspect()]
    
    def pe_user(self):
        # TODO rezolvat (B2): dict user -> lista de nume folosind setdefault
        rez = {}
        for p in self.procese:
            rez.setdefault(p.user, []).append(p.nume)
        return rez

def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("capturi")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    
    inv = Inventar.din_json(a.capturi + "/procese.json")
    ev = evenimente_din_json(a.capturi + "/evenimente.json")
    alarma = [e for e in ev if e.e_suspect()]
    
    # TODO rezolvat (B3): gestionarea parametru --json vs afișare simplă
    if a.json:
        raport = {
            "suspecte": [asdict(p) for p in inv.suspecte()],
            "alarma": [asdict(e) for e in alarma]
        }
        print(json.dumps(raport, indent=4, ensure_ascii=False))
    else:
        print(f"Procese: {len(inv)} | suspecte: {len(inv.suspecte())}")
        for p in inv.suspecte():
            print(f"  [{p.pid}] {p.nume}  ({p.user})  {p.cale}")
        print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")
        for e in alarma:
            print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")

if __name__ == "__main__":
    main()
```

### arsenal/windows/test_inventar.py

```python
from arsenal.windows.inventar import Proces, Eveniment, Inventar

def test_proces_din_temp_e_suspect():
    p = Proces(1, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
    assert p.e_suspect() is True

def test_proces_din_windows_nu_e_suspect():
    p = Proces(2, "svchost.exe", "SYSTEM", "C:\\Windows\\System32\\svchost.exe")
    assert p.e_suspect() is False

def test_eveniment_alarma():
    e = Eveniment(4625, "warning", "Security", "administrator", "Failed login")
    assert e.e_suspect() is True
```
