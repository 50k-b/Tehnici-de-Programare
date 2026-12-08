# Lucrarea de laborator Nr. 7

*Ministerul Educației și Cercetării al Republicii Moldova · Universitatea Tehnică a Moldovei · Facultatea Calculatoare, Informatică și Microelectronică*

**Disciplina:** Tehnici de programare  
**Tema:** Utilitare HTTP și automatizări în Python: httpstools.py, sesiuni, cookie-uri și autentificare  
**Efectuat de:** st. gr.SI – 262 Vicol Nadejda  
**Verificat de:** asistent universitar Dumitrașcu Marius  
**Chișinău – 2026**

---

## Sarcina lucrării

Studierea și dezvoltarea modulului Python httpstools.py pentru automatizarea interacțiunilor prin protocolul HTTP, manipularea parametrilor de URL, antetelor, sesiunilor, cookie-urilor și gestionarea erorilor. Activitatea acoperă următoarele aspecte cheie:

- **Parametri în URL și antete:** Construirea cererilor GET cu parametri de interogare (params) și personalizarea antetului User-Agent.

- **Trimiterea datelor:** Transmiterea datelor de tip JSON (json=data) și de tip formular (data=data) prin cereri POST.

- **Tratarea codurilor de stare:** Verificarea codurilor HTTP (succes, erori client 4xx, erori server 5xx) folosind raise_for_status() și gestionarea excepțiilor de tip requests.HTTPError.

- **Redirecționări și istoricul cererilor:** Analiza istoricului de redirecționare (r.history) și determinarea URL-ului final.

- **Sesiuni și Cookie-uri:** Compararea comportamentului unei sesiuni persistente (requests.Session()) cu apelurile simple requests.get() în ceea ce privește salvările de cookie-uri.

- **Generarea rapoartelor HTTP și Autentificare:** Construirea funcției report(path) pentru sintetizarea metadatelor unei pagini web (stare, timp de răspuns, tip de conținut) și crearea funcției check_login(user, password) pentru verificarea autentificării de bază (*Basic Auth*).

![captură](media/image1.png)

*Fig. 7.1*

![captură](media/image2.png)

*Fig. 7.2*

![captură](media/image3.png)

*Fig. 7.3*

![captură](media/image4.png)

*Fig. 7.4*

## Concluzii

Proiectul aferent Lucrării de laborator Nr. 7 a fost completat cu succes, fiind dezvoltat și testat modulul httpstools.py. Au fost consolidate competențele practice privind interacțiunea avansată cu servicii Web prin biblioteci Python, gestiunea sesiunilor, securitatea transmiterii cookie-urilor, izolarea erorilor de rețea cu blocuri try / except și formatarea rapoartelor de diagnoză HTTP.

## Bibliografie

1.  Documentația oficială Python — *Requests: HTTP for Humans*, Disponibil online: <https://requests.readthedocs.io/>.

2.  Serviciul public de testare a cererilor HTTP — *HTTPBin*, Disponibil online: <https://httpbin.org/>.

---

## Cod sursă

### httpstools.py

```python
import requests
BASE = "https://www.google.com"
PATHS = ["/get", "/redirect/2", "/delay/1", "/status/404", "/delay/5"]

# Partea 1: parametri in URL
def search(params):
    """GET pe /get cu parametri in URL; returnează parametrii primiți de server."""
    r = requests.get(f"{BASE}/get", params={"q": "cats", "page": "1"})
    print(r.json().get("args"))

def search_url(params):
    """Returnează adresa completă construită de requests, cu tot cu
    parametri."""
    r = requests.get(f"{BASE}/get", params=params)
    print(r.url)

# Partea 2: anteturi
def fetch_with_agent(agent):
    """GET pe /headers cu User-Agent=agent; returnează User-Agent-ul văzut de
    server."""
    r = requests.get(f"{BASE}/get", headers={"User-Agent": agent})
    print(r.json()["headers"]["User-Agent"])

def default_agent():
    """Returnează User-Agent-ul trimis de requests când nu setezi nimic."""
    r = requests.get(f"{BASE}/get")
    print(r.jason["headers"]["User-Agent"])

# Partea 3: trimiterea datelor
def post_json(data):
    """POST cu datele ca JSON pe /post; returnează JSON-ul primit de
    server."""
    r = requests.post(f"{BASE}/post", json=data)
    print(r.json()["json"])

def post_form(data):
    """POST cu datele ca formular pe /post; returnează formularul primit de
    server."""
    r = requests.post(f"{BASE}/post", data=data)
    print(r.json()["form"])

# Partea 4: coduri de stare
def describe_status(code):
    """GET pe /status/<code>; returnează 'succes', 'eroare client' sau
    'eroare server'."""
    r = requests.get(f"{Base}/status/{code}")
    print(r.status_code)
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        print("a esuat:", e)

def is_ok(code):
    """GET pe /status/<code>; returnează True dacă cererea a reușit, altfel
    False."""
    r = requests.get(f"{BASE}/status/{code}")
    print(r.status_code)
    try:
        r.raise_for_status()
        print("True")
    except requests.HTTPError as e:
        print("Flase", e)

# Partea 5: redirecționări
def count_redirects(n):
    """GET pe /redirect/<n>; returnează câte redirecționări au fost urmate."""
    r = requests.get(f"{BASE}/redirect/{n}")
    print(len(r.history))

def final_url(n):
    """GET pe /redirect/<n>; returnează adresa la care ai ajuns."""
    r = requests.get(f"{BASE}/redirect/{n}", allow_redirects=False)
    print(r.status_code)
    print(r.headers["Location"])

# Partea 6: sesiuni și cookie-uri
def cookie_demo(name, value):
    """Setează un cookie, apoi citește cookie-urile înapoi folosind O SINGURĂ
    sesiune."""
    s = requests.Session()
    s.get(f"{BASE}/cookies/set?{name}={value}")
    r = s.get(f"https://www.google.com/cookies")
    print(r.json["cookies"])

def no_session_demo(name, value):
    """Fă același lucru cu apeluri simple requests.get; returnează cookie-
    urile văzute de server."""
    requests.get(f"{BASE}/cookies/set?{name}={value}")
    r = requests.get(f"{BASE}/cookies")
    print(r.headers["Location"])

# Partea 7: raportul final
def report(path):
    """Returnează un dicționar care descrie pagina de la BASE + path"""
    try:
        r = requests.get(f"{BASE}{path}", timeout=3)
        return {
            "Status": r.status_code,
            "final_url": r.url,
            "redirects": len(r.history),
            "seconds": round(r.elapsed.total_seconds(), 2),
            "content_type": r.headers.get("Content-Type", "").split(";")[0]
        }
    except requests.RequestException:
        return None

def main():
    # Exemplu de apel pentru testare
    print(report("/"))

# Bonus: autentificare
def check_login(user, password):
    """Returnează True dacă serverul acceptă datele de autentificare, altfel False."""
    try:
        url = "https://httpbin.org/basic-auth/admin/secret"
        response = requests.get(url, auth=(user, password))
        return response.status_code == 200
    except requests.RequestException:
        return False

if __name__ == "__main__":
    main()
```
