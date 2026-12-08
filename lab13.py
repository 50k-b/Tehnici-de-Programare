# ====================================================================
# Lucrarea A - arsenal/forensics/amprente.py
# ====================================================================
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


# ====================================================================
# Lucrarea A - arsenal/forensics/test_amprente.py
# ====================================================================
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


# ====================================================================
# Lucrarea B - reparare/amprente.py
# ====================================================================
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


# ====================================================================
# Lucrarea B - reparare/test_amprente.py
# ====================================================================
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
