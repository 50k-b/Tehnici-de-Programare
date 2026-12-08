# ====================================================================
# arsenal/privesc/diferenta.py
# ====================================================================
import os
from arsenal.privesc.enum import citeste_linii, nume, GTFO

def cai(fisier):
    """Întoarce mulțimea căilor citite dintr-un fișier SUID."""
    return set(citeste_linii(fisier))


def main():
    cale_baza = "start/baza_suid.txt"
    cale_acum = "start/suid.txt"     
    # Verificare existență fișiere în directorul curent sau ajustare cale dacă e cazul
    if not os.path.exists(cale_baza):
       cale_baza = "arsenal/privesc/start/baza_suid.txt"
       cale_acum = "arsenal/privesc/start/suid.txt"       
    baza = cai(cale_baza)
    acum = cai(cale_acum)

    print(f"baza: {len(baza)}  acum: {len(acum)}")

    # Diferența de mulțimi: ce e în 'acum' dar nu în 'baza'
    noi = acum - baza
    print(f"{len(noi)} SUID noi fata de sistemul curat")
    for c in sorted(noi):
        print(" ", c)

    # Dicționar de risc și filtrul pentru cele periculoase
    risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
    periculoase = [c for c in sorted(noi) if nume(c) in GTFO]

    print("periculoase NOI:", periculoase)


if __name__ == "__main__":
    main()


# ====================================================================
# arsenal/privesc/enum.py
# ====================================================================
import argparse
import json
import os
import sys

GTFO = {
    "find",
    "vim.basic",
    "vim",
    "nmap",
    "cp",
    "bash",
    "less",
    "awk",
    "python3",
    "perl",
}



def citeste_linii(cale):
  """Citește liniile dintr-un fișier, eliminând spațiile goale,

  liniile goale și comentariile (care încep cu #).
  """
  with open(cale, encoding="utf-8") as f:
    return [
        linie.strip()
        for linie in f
        if linie.strip() and not linie.strip().startswith("#")
    ]


def nume(cale):
  """Întoarce numele fișierului (ceea ce se află după ultimul '/')."""
  return cale.rsplit("/", 1)[-1]


def suid_constatari(cale):
  """Construiește o listă de dicționare sortată și unică pentru fișierele SUID."""
  # Mulțimea păstrează căile unice, apoi sortăm.
  cai_unice = sorted(set(citeste_linii(cale)))
  out = []
  for c in cai_unice:
    n = nume(c)
    out.append({
        "cale": c,
        "nume": n,
        "risc": "mare" if n in GTFO else "normal",
    })
  return out


def sudo_constatari(cale):
  """Analizează drepturile sudo din fișier."""
  out = []
  for ln in citeste_linii(cale):
    if " : " not in ln:
      print(f"avertisment: linie sudo ignorata (fara ' : '): {ln}",
            file=sys.stderr)
      continue
    user, drept = ln.split(" : ", 1)  # despachetare în tuplu
    out.append({
        "user": user.strip(),
        "drept": drept.strip(),
        "risc": "mare" if "NOPASSWD" in drept else "normal",
    })
  return out


def cron_constatari(cale):
  """Analizează sarcinile programate din crontab."""
  out = []
  for ln in citeste_linii(cale):
    campuri = ln.split()
    if len(campuri) >= 7:
      user = campuri[5]
      comanda = " ".join(campuri[6:])
      out.append({"user": user, "comanda": comanda})
  return out


def citeste_sigur(functie, cale):
  """Rulează funcția de analiză; dacă fișierul lipsește, întoarce o listă goală."""
  try:
    return functie(cale)
  except FileNotFoundError:
    print(f"avertisment: lipseste fisierul {cale}", file=sys.stderr)
    return []


def enumereaza(d):
  """Grupează toate constatările într-un dicționar central."""
  return {
      "suid": citeste_sigur(suid_constatari, os.path.join(d, "suid.txt")),
      "sudo": citeste_sigur(sudo_constatari, os.path.join(d, "sudo.txt")),
      "cron": citeste_sigur(cron_constatari, os.path.join(d, "crontab.txt")),
  }


def main():
  p = argparse.ArgumentParser()
  p.add_argument("capturi")
  p.add_argument("--json", action="store_true")
  a = p.parse_args()

  raport = enumereaza(a.capturi)

  if a.json:
    print(json.dumps(raport, indent=2, ensure_ascii=False))
    return

  for categorie, lista in raport.items():
    mari = [c for c in lista if c.get("risc") == "mare"]
    print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")

  # Utilizatorii implicați: reuniunea mulțimilor de useri din sudo și cron.
  useri_sudo = {item["user"] for item in raport["sudo"]}
  useri_cron = {item["user"] for item in raport["cron"]}
  utilizatori_implicati = sorted(useri_sudo | useri_cron)
  print(f"utilizatori implicati: {', '.join(utilizatori_implicati)}")

  with open("enum.json", "w", encoding="utf-8") as f:
    json.dump(raport, f, indent=2, ensure_ascii=False)
  print("Raport salvat in enum.json")


if __name__ == "__main__":
  main()


# ====================================================================
# arsenal/privesc/test_diferenta.py
# ====================================================================
from arsenal.privesc.diferenta import cai


def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}


def test_cai_citeste_multime(tmp_path):
    f = tmp_path / "suid.txt"
    f.write_text("# comentariu\n/bin/a\n/bin/a\n\n/bin/b\n")
    assert cai(str(f)) == {"/bin/a", "/bin/b"}


# ====================================================================
# arsenal/privesc/test_enumerare.py
# ====================================================================
import os
import tempfile
import unittest

from arsenal.privesc import enum as enumerare


def scrie(folder, nume_fisier, text):
  cale = os.path.join(folder, nume_fisier)
  with open(cale, "w", encoding="utf-8") as f:
    f.write(text)
  return cale


class TesteEnumerare(unittest.TestCase):

  def setUp(self):
    self.tmp = tempfile.TemporaryDirectory()
    self.d = self.tmp.name

  def tearDown(self):
    self.tmp.cleanup()

  def test_citeste_linii_ignora_goale_si_comentarii(self):
    cale = scrie(self.d, "x.txt", "# comentariu\n\n  a  \nb\n")
    self.assertEqual(enumerare.citeste_linii(cale), ["a", "b"])

  def test_nume_ia_ce_e_dupa_ultimul_slash(self):
    self.assertEqual(enumerare.nume("/usr/bin/find"), "find")

  def test_suid_unic_sortat_si_risc(self):
    cale = scrie(self.d, "suid.txt",
                 "/usr/bin/vim\n/usr/bin/passwd\n/usr/bin/vim\n")
    rez = enumerare.suid_constatari(cale)
    self.assertEqual([r["cale"] for r in rez],
                     ["/usr/bin/passwd", "/usr/bin/vim"])
    self.assertEqual([r["risc"] for r in rez], ["normal", "mare"])

  def test_sudo_nopasswd_este_risc_mare(self):
    cale = scrie(self.d, "sudo.txt",
                 "alice : (ALL) NOPASSWD: /bin/vim\nbob : (ALL) /usr/bin/apt\n")
    rez = enumerare.sudo_constatari(cale)
    self.assertEqual(rez[0]["risc"], "mare")
    self.assertEqual(rez[1]["risc"], "normal")
    self.assertEqual(rez[0]["user"], "alice")

  def test_sudo_linie_gresita_este_ignorata(self):
    cale = scrie(self.d, "sudo.txt",
                 "alice NOPASSWD ALL\nbob : (ALL) /usr/bin/apt\n")
    rez = enumerare.sudo_constatari(cale)
    self.assertEqual([r["user"] for r in rez], ["bob"])

  def test_cron_user_si_comanda(self):
    cale = scrie(self.d, "crontab.txt",
                 "*/5 * * * * root /opt/backup.sh\n"
                 "0 3 * * * www-data /tmp/job.sh --fast\n"
                 "linie scurta\n")
    rez = enumerare.cron_constatari(cale)
    self.assertEqual(len(rez), 2)
    self.assertEqual(rez[0], {"user": "root", "comanda": "/opt/backup.sh"})
    self.assertEqual(rez[1]["comanda"], "/tmp/job.sh --fast")

  def test_fisier_lipsa_da_lista_goala(self):
    rez = enumerare.citeste_sigur(enumerare.cron_constatari,
                                  os.path.join(self.d, "nu_exista.txt"))
    self.assertEqual(rez, [])

  def test_enumereaza_are_toate_cheile(self):
    scrie(self.d, "suid.txt", "/usr/bin/find\n")
    scrie(self.d, "sudo.txt", "alice : (ALL) ALL\n")
    scrie(self.d, "crontab.txt", "0 3 * * * root /opt/x.sh\n")
    rez = enumerare.enumereaza(self.d)
    self.assertEqual(set(rez), {"suid", "sudo", "cron"})
    self.assertEqual(rez["suid"][0]["risc"], "mare")


if __name__ == "__main__":
  unittest.main()
