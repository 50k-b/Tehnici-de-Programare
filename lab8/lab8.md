# Lucrarea de laborator Nr. 8

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** Sistemul de control al versiunilor Git și platforma GitHub  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Scopul lucrării

1.  Configurarea la o identitatea globală Git (user.name, user.email) și setările de bază.

2.  Inițializarea unui repozitoriu local și să gestionați stările fișierelor (untracked, staged, committed).

3.  Crearea a comituri, și navigarea în istoricul proiectului (git log) și anularea/restaurarea modificărilor (git restore).

4.  Conectarea unui repozitoriu local la un repozitoriu la distanță (remote) de pe GitHub.

5.  Gestionarea sincronizării datelor (git push, git pull, git fetch, git merge).

6.  Rezolvarea erorilor frecvente de autentificare, permisiuni (HTTP 403), potriviri de ramuri (refspec) și divergențe de istoric.

### 1. Configurarea inițială, adăugarea fișierelor și prima încercare de sincronizare

În prima etapă am verificat versiunea Git instalată pe sistem, am setat datele de identificare ale utilizatorului (user.name și user.email), am creat fișierul salut.py, l-am adăugat în zona de staging și am realizat primul comit local.

![captură](media/image1.png)

*Fig. 8.1*

În această figură se observă verificarea versiunii Git (2.53.0) și configurarea datelor globale de utilizator. Este prezentată crearea fișierului salut.py, trecerea lui prin stările Untracked și Staged (git add), crearea comitului 4fadcb8, urmată de eșuarea comandei git push din cauza erorii de autentificare/permisiuni HTTP 403.

### 2. Gestionarea mediului virtual și configurarea fișierului .gitignore

Pentru a preveni încărcarea fișierelor temporare și a dependențelor grele pe GitHub, am creat un mediu virtual Python (.venv/), l-am activat și am adăugat calea acestuia în fișierul .gitignore.

![captură](media/image2.png)

*Fig. 8.2*

În această figură este exemplificată crearea și activarea mediului virtual (.venv/). De asemenea, este prezentată încercarea eșuată de instalare a pachetului requirements.txt, urmată de adăugarea directorului .venv/ în .gitignore, comiterea fișierului de ignorare și salvarea comitului 39fd4a1.

### 3. Rezolvarea conflictelor de sincronizare și îmbinarea modificărilor (git pull)

Apare o eroare la salvare din cauza neconcordanței dintre istoricul local și cel de pe GitHub. Am executat comanda git pull pentru a aduce comiturile de pe server și a efectua un merge automat.

![captură](media/image3.png)

*Fig. 8.3*

În această figură se observă remedierea erorilor de sincronizare. După respingerea comandei git push ([rejected] main -> main (fetch first)), s-a executat git pull care a combinat automat istoricul (aducând rapoartele pentru laboratoarele 6 și 7) și a permis finalizarea cu succes a operațiunii git push.

### 4. Vizualizarea istoricului și restaurarea fișierelor

Am inspectat lista comiturilor efectuate până în prezent folosind opțiunea --oneline și am exersat anularea modificărilor nesalvate.

![captură](media/image4.png)

*Fig. 8.4*

În această figură este afișat istoricul simplificat al comiturilor (git log --oneline), urmat de verificarea diferențelor (git diff) și anularea modificărilor dintr-un fișier prin comanda git restore salut.py. În final, este exemplificată greșeala de dactilografiere a comenzii git innit.

### 5. Tratarea erorilor de inițializare și legare a repozitoriilor noi

Am creat un director nou exercitiu-2 pentru a exersa legarea de la zero a unui repozitoriu local la unul remote.

![captură](media/image5.png)

*Fig. 8.5*

În această figură este prezentată tratarea erorii error: src refspec main does not match any (care apare când se încearcă git push fără a avea vreun comit creat), urmată de crearea primului comit (Initial commit). De asemenea, sunt evidențiate erorile de adresă remote inexistentă (remote: Not Found).

### 6. Configurarea ramurii de urmărire (upstream branch)

Pentru finalizarea legăturii cu repozitoriul remote, a fost necesară setarea explicită a ramurii principale.

![captură](media/image6.png)

*Fig. 8.6*

Această figură detaliază rezolvarea erorii fatal: The current branch main has no upstream branch. Soluția este indicată direct de terminal prin executarea comenzii git push --set-upstream origin main, care stabilește legătura permanentă de urmărire între ramura locală și cea de pe GitHub.

## Concluzii

În cadrul Lucrării de laborator Nr. 8 au fost exersate deprinderile practice de lucru cu sistemul de control al versiunilor **Git** și platforma **GitHub** direct din terminalul Linux.

1.  **Gestiunea stărilor:** Am înțeles diferența dintre fișiere neurmărite (*untracked*), pregătite (*staged*) și salvate (*committed*).

2.  **Sincronizarea rețelei:** Am aplicat fluxul corect de lucru git pull $\rightarrow$ git merge $\rightarrow$ git push pentru păstrarea concordanței dintre mediul local și cel remote.

3.  **Piese de configurare:** Am învățat rolul fișierului .gitignore în protejarea repozitoriului de fișiere temporare sau de mediu (.venv/).

4.  **Tratarea erorilor:** Am identificat și soluționat erori reale de terminal, precum resurse negăsite (HTTP 404/403), absența comiturilor inițiale (refspec main does not match any) și lipsa legăturilor de upstream branch.

---

# Lucrarea de laborator Nr. 8 B

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** Depanarea și refacerea codului (Debugging & Refactoring) în Python  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Sarcina lucrării

În această lucrare de laborator s-a lucrat cu modulul depanare/inventar.py în cadrul depozitului Git Tehnici-de-Programare. Scopul a fost identificarea, izolarea și remedierea sistematică a erorilor de sintaxă, de execuție (runtime) și de logică prezentate în codul sursă, urmărindu-se un istoric ordonat de commit-uri pentru fiecare etapă de remediere.

![captură](media/B_image1.png)

*Figura B.8.1*

În această imagine este ilustrată vizualizarea istoricului commit-urilor din Git prin comanda git --no-pager log --oneline | head -12, care afișează pașii sequențiali de depanare (reparațiile pentru erori de tip *SyntaxError*, *IndentationError*, *NameError*, *TypeError* și *KeyError*). De asemenea, se observă verificarea stării depozitului prin git status, unde fișierul inventar.py apare modificat, iar raport_inventar.json este marcat ca fișier nou neurmărit (*untracked*).

![captură](media/B_image2.png)

*Figura B.8.2*

Această imagine prezintă modificările de cod (*git diff*) realizate în funcția peste_prag și în secțiunea main() (utilizarea funcției port_valid() pentru a preveni erorile de tip *ValueError* la porturi de tip șir de caractere precum "abc", și configurarea argumentului --prag cu tipul întreg type=int). Partea de jos ilustrează salvarea modificărilor printr-un commit cu mesajul descriptiv *"ValueError port abc: peste_prag foloseste port_valid"*.

![captură](media/B_image3.png)

*Figura B.8.3*

Aici este evidențiată refactorizarea funcției pe_servicii, unde liniile care suprascriau sau reinițializau greșit listele de porturi au fost înlocuite cu metoda eficientă grupe.setdefault(serviciu, []).append(port). De asemenea, sunt prezentate rulările de test ale scriptului inventar.py tinte.json --prag 1000 și commit-ul aferent realizat pentru curățarea codului și optimizarea logicii.

![captură](media/B_image4.png)

*Figura B.8.4*

Imaginea surprinde generarea raportului final prin rularea scriptului cu și fără argumentul --prag, urmată de adăugarea fișierului raport_inventar.json în aria de staging (git add) și crearea commit-ului cu mesajul *"Raportul uneltei reparate"*. În secțiunea finală a imaginii sunt afișate operațiunile de trimitere a modificărilor (git push) către depozitul remote de pe GitHub.

![captură](media/B_image5.png)

*Figura B.8.5*

Această imagine reflectă finalizarea cu succes a sincronizării cu repository-ul remote de pe GitHub după rezolvarea autentificării. Se observă mesajul de confirmare a compresiei și scrierii obiectelor, comanda git pull --no-rebase pentru actualizare, verificarea log-ului complet al depanării (*commit history*) și output-ul final al comenzii git status care indică un *working tree clean* (toate modificările sunt salvate și sincronizate).

## Concluzie

În cadrul lucrării de laborator Nr. 8 B au fost exersate tehnici esențiale de **debugging** (izolarea și tratarea excepțiilor SyntaxError, TypeError, ValueError, KeyError, IndentationError) și **refactoring** (utilizarea setdefault, parsarea robusă a argumentelor CLI cu argparse). Toate remedierele au fost salvate treptat, menținând un istoric curat și trasabil în versiunile Git.

---

## Cod sursă

### salut.py

```text
Salut, GitHUb!
```

### Lucrarea 8 B: depanare/inventar.py

```python
# inventar.py - rezumatul tintelor dintr-un fisier JSON
# Unealta a fost scrisa in graba si nu mai merge. Reparati-o.
# Rulare:  python inventar.py tinte.json --prag 1000
import argparse
import json


def incarca(cale):
    """Citeste lista de tinte din fisierul JSON."""
    with open(cale) as f:
        return json.load(f)


def port_valid(text):
    """Intoarce portul ca int, sau None daca nu e un numar."""
    try:
        return int(text)
    except ValueError:
        return None


def pe_servicii(tinte):
    """Dict: serviciu -> lista de porturi."""
    grupe = {}
    for t in tinte:
        serviciu = t.get("serviciu", "necunoscut")
        port = port_valid(t["port"])
        if port is None:
            print("sar peste", t["gazda"], ": port invalid", t["port"])
            continue
        grupe.setdefault(serviciu, []).append(port)
    return grupe

def peste_prag(tinte, prag):
    """Lista gazdelor cu un port mai mare decat pragul."""
    rezultat = []
    for t in tinte:
        port = port_valid(t["port"])
        if port is not None and port>prag: 
            rezultat.append(t["gazda"])
    return rezultat


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fisier")
    p.add_argument("--prag", type=int, default=1024)
    a = p.parse_args()

    tinte = incarca(a.fisier)
    print(f"Tinte citite: {len(tinte)}")

    grupe = pe_servicii(tinte)
    for serviciu, porturi in grupe.items():
        print(f"{serviciu}: {porturi}")

    mari = peste_prag(tinte, a.prag)
    print(f"Peste {a.prag}: {mari}")

    with open("raport_inventar.json", "w") as f:
        json.dump({"servicii": grupe, "peste_prag": mari}, f, indent=2)
    print("Raport salvat in raport_inventar.json")


if __name__ == "__main__":
    main()
```
