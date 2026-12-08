# Lucrarea de laborator Nr. 13

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** with și pytest: unealtă de forensics de încredere, cu resurse sigure și teste  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Sarcina lucrării

În cadrul acestei lucrări de laborator s-a dezvoltat și testat modulul arsenal/forensics în depozitul Git Tehnici-de-Programare. Scopul principal a fost transformarea unui script într-o unealtă de forensics de încredere: fișierele ridicate de pe o țintă sunt citite cu instrucțiunea with (care închide singură resursa), tipul fiecărui fișier este detectat după primii octeți (magic bytes: PNG, PDF, ZIP), iar amprenta SHA-256 este calculată din octeții citiți în mod binar ("rb"). În Lucrarea A au fost scrise funcțiile tip, amprenta_fisier și scaneaza, linia de comandă cu argparse și trei teste pytest. În Lucrarea B a fost rulată suita de teste pe o unealtă stricată din folderul reparare/, iar cele trei greșeli au fost reparate fără modificarea testelor și a probelor. Rezultatele au fost trimise în depozitul remote de pe GitHub.

![captură](media/image1.png)

*Fig-13.1*

În această imagine sunt pregătite fișierele de start. Prima încercare de intrare în folder (cd ~/Downloads/"TehniciDe Programare") a dat eroarea „No such file or directory”, din cauza numelui scris greșit, apoi cd ~/Downloads/Tehnici-de-Programare a reușit. Comanda ls -la ~/Downloads arată fișierele descărcate, inclusiv start.zip și start(1).zip. Arhiva a fost dezarhivată în /tmp/start_lab, probele au fost copiate în arsenal/forensics/probe/ (arhiva.zip, imagine.png, note.txt, raport.pdf), iar folderul reparare/ (amprente.py, test_amprente.py și probe/) a fost copiat în rădăcina depozitului. Prima comandă nano arsenal/forensiscs/amprente.py conținea o greșeală de scriere în numele folderului (forensiscs), de aceea a fost repetată corect cu nano arsenal/forensics/amprente.py. Rularea python3 -m arsenal.forensics.amprente arsenal/forensics/probe începe să afișeze rezultatul: arhiva.zip – ZIP – e026715077436f53 și imagine.png – PNG – ea3a9848da7e6c1d.

![captură](media/image2.png)

*Fig-13.2*

Imaginea arată rezultatul complet al scanării, câte un rând pe fișier, cu tipul detectat după magic bytes: arhiva.zip – ZIP – e026715077436f53, imagine.png – PNG – ea3a9848da7e6c1d, note.txt – necunoscut – 27f8884260c60ec9 și raport.pdf – PDF – 9023842e09242e5d. Prima rulare a comenzii python3 -m pytest -q arsenal/forensics/test_amprente.py a dat „no tests ran” și „file or directory not found”, deoarece fișierul de teste nu fusese încă creat. După crearea lui cu nano, aceeași comandă a dat 3 passed in 0.03s. Urmează Lucrarea B: din folderul reparare, python3 -m pytest -q arată FFF, adică toate cele trei teste pică. Primul eșec este assert 'necunoscut' == 'PDF' în test_tip_din_magic, iar al doilea, în test_amprenta_png, începe cu o eroare în amprenta_fisier, la linia date = f.read().

![captură](media/image3.png)

*Fig-13.3*

Imaginea continuă analiza eșecurilor. test_amprenta_png pică cu UnicodeDecodeError: 'utf-8' codec can't decode byte 0x89 in position 0, deoarece fișierul PNG a fost deschis ca text, nu în mod binar. test_scaneaza_toate pică cu TypeError: startswith first arg must be str or a tuple of str, not bytes, fiindcă funcția tip primește text în loc de octeți (head = 'PK\x03\x04cont'). Rezumatul pytest arată 3 failed in 0.11s. Fișierul reparare/amprente.py a fost deschis cu nano și au fost reparate cele trei greșeli: (1) return „necunoscut” a fost mutat după bucla for din funcția tip, pentru ca toate semnăturile să fie verificate; (2) open(cale) a devenit open(cale, "rb"); (3) hexdigest()[:8] a devenit hexdigest()[:16]. După reparații, python3 -m pytest -q dă 3 passed in 0.03s, fără modificarea testelor.

![captură](media/image4.png)

*Fig-13.4*

În această imagine se vede predarea lucrării prin Git. După cele 3 passed din folderul reparare și comanda cd .., git add arsenal/forensics reparare adaugă ambele lucrări, iar git commit -m „forensics: tip + amprenta cu with si teste; reparare suita” creează commit-ul 03d10cb cu 12 fișiere și 132 de inserări: amprente.py, test_amprente.py și probele din arsenal/forensics, respectiv amprente.py, test_amprente.py și probele din reparare. Primul git push a fost respins de GitHub (! [rejected] main -> main (fetch first)), deoarece depozitul remote conținea modificări care lipseau local. A fost rulat git pull --rebase, care a adus modificările de pe remote (497fa18..451621f) și a pus commit-ul local peste ele, apoi a început un nou git push.

![captură](media/image5.png)

*Fig-13.5*

Imaginea arată finalul predării: după git pull --rebase („Successfully rebased and updated refs/heads/main”), al doilea git push a reușit. Au fost scrise 14 obiecte, iar linia 451621f..07576f4 main -> main confirmă că ambele lucrări (arsenal/forensics și reparare) au ajuns în depozitul remote Tehnici-de-Programare de pe GitHub.

## Concluzii

În cadrul lucrării de laborator Nr. 13 a fost realizată o unealtă de forensics de încredere, cu resurse sigure și teste automate. Instrucțiunea with a fost folosită la deschiderea fișierelor în mod binar ("rb") și garantează că fișierul se închide automat, chiar dacă apare o eroare. Tipul fișierelor a fost determinat după magic bytes (PNG – \x89PNG, PDF – %PDF, ZIP – PK\x03\x04), iar amprenta SHA-256 identifică un fișier: dacă se schimbă un singur octet, amprenta se schimbă complet. Scanarea folderului de probe a găsit patru fișiere: ZIP, PNG, PDF și un fișier necunoscut (note.txt). Cele trei teste pytest, rulate cu python3 -m pytest din rădăcina depozitului, verifică rezultate cunoscute și pot pica dacă se strică codul. În Lucrarea B suita a arătat FFF pe unealta stricată, iar cele trei greșeli au fost reparate pe rând: return „necunoscut” scos din buclă, deschiderea fișierului în mod binar și amprenta completă de 16 caractere, până la 3 passed, fără modificarea testelor. Lucrarea a fost predată prin Git; respingerea push-ului a fost rezolvată cu git pull --rebase, apoi git push.

---

## Cod sursă

### Lucrarea A: arsenal/forensics/amprente.py

```python
import os
import hashlib
import argparse

MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"          


def amprenta_fisier(cale):
    with open(cale, "rb") as f:
        date = f.read()
    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder):
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


def amprente_lenes(folder):          
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            yield amprenta_fisier(cale)


def main():
    parser = argparse.ArgumentParser(description="Amprente forensics")
    parser.add_argument("folder", help="folderul cu probe")
    args = parser.parse_args()
    for fisa in scaneaza(args.folder):
        print(f"{fisa['nume']:14} {fisa['tip']:11} {fisa['sha256']}")


if __name__ == "__main__":
    main()
```

### Lucrarea A: arsenal/forensics/test_amprente.py

```python
import os
from arsenal.forensics.amprente import tip, amprenta_fisier, scaneaza

PROBE = os.path.join(os.path.dirname(__file__), "probe")


def test_tip_din_magic():
    assert tip(b"\x89PNG") == "PNG"
    assert tip(b"text") == "necunoscut"


def test_amprenta_png():
    r = amprenta_fisier(os.path.join(PROBE, "imagine.png"))
    assert r["sha256"] == "ea3a9848da7e6c1d"


def test_scaneaza_toate():
    assert len(scaneaza(PROBE)) == 4
```

### Lucrarea B: reparare/amprente.py

```python
# arsenal/forensics/amprente.py (DE REPARAT - contine 3 greseli)
# Ruleaza suita (pytest) in Lucrarea B: vei vedea testele picand. Repara pe rand,
# cate o greseala, pana la "3 passed". NU modifica testele si NU modifica probele.
import os, hashlib

MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"          # greseala 1


def amprenta_fisier(cale):
    with open(cale, "rb") as f:             # greseala 2
        date = f.read()
    return {"nume": os.path.basename(cale),
            "tip": tip(date[:8]),
            "sha256": hashlib.sha256(date).hexdigest()[:16]}   # greseala 3


def scaneaza(folder):
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez
```

### Lucrarea B: reparare/test_amprente.py

```python
# Teste pentru Lucrarea B. NU le modifica: ele descriu cum TREBUIE sa se poarte unealta.
# Ruleaza cu: pytest -q  (din folderul reparare/)
import os
from amprente import tip, amprenta_fisier, scaneaza

PROBE = os.path.join(os.path.dirname(__file__), "probe")


def test_tip_din_magic():
    assert tip(b"\x89PNG\r\n") == "PNG"
    assert tip(b"%PDF-1.4") == "PDF"
    assert tip(b"text oarecare") == "necunoscut"


def test_amprenta_png():
    r = amprenta_fisier(os.path.join(PROBE, "imagine.png"))
    assert r["tip"] == "PNG"
    assert r["sha256"] == "ea3a9848da7e6c1d"


def test_scaneaza_toate():
    rez = scaneaza(PROBE)
    assert len(rez) == 4
    assert {f["tip"] for f in rez} == {"PNG", "PDF", "ZIP", "necunoscut"}
```
