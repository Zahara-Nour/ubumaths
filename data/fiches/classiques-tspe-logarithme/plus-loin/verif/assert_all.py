"""Vérification des résultats des corrigés — « Pour aller plus loin », logarithme (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; celui de l'énoncé, à trous, doit
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import math
import re
import textwrap
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction as F
from itertools import product
from pathlib import Path

getcontext().prec = 60
ICI = Path(__file__).resolve().parent.parent
ln, exp, sqrt, pi, e = math.log, math.exp, math.sqrt, math.pi, math.e
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def proche(a, b, tol, label):
    ok(abs(a - b) <= tol, f"{label} : {a} / {b}")


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def executer(code):
    sortie, espace = io.StringIO(), {}
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return sortie.getvalue().split("\n")[:-1], espace


def derivee(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


# ---------- Fichiers : mêmes formules centrées et mêmes programmes en français et en anglais
CLES = ["P01-guided", "P01-autonomous", "P02-guided", "P02-autonomous", "P03-guided", "P04-guided", "P04-autonomous"]


def formules(chemin):
    texte = lire(chemin).replace(r"\text{ secondes}", r"\text{ seconds}")
    return re.findall(r"\$\$(.*?)\$\$", texte, re.S)


def enligne(chemin):
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    texte = re.sub(r"\$\$.*?\$\$", "", texte, flags=re.S)
    return sorted(re.findall(r"\$([^$\n]+)\$", texte))


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        ok(formules(a) == formules(b), f"formules centrées {a} / {b}")
        ok(enligne(a) == enligne(b), f"formules en ligne {a} / {b}")
        ok(programmes(a) == programmes(b), f"programmes {a} / {b}")

# ---------- P01, constante d'Euler
H = [F(0)]
for k in range(1, 301):
    H.append(H[-1] + F(1, k))
ok(H[1] == 1 and H[2] == F(3, 2) and H[3] == F(11, 6), "P01 H(1), H(2), H(3)")
f = lambda x: ln(1 + x) - x
for x in (-0.9, -0.5, -0.1, 0.0, 0.3, 2.0, 50.0):
    proche(derivee(f, x), -x / (1 + x), 1e-5, "P01 1a dérivée")
    ok(f(x) <= 0, "P01 1b inégalité")
ok(f(0) == 0, "P01 1b maximum")
for n in range(1, 300):
    ok(1 / (n + 1) <= ln(n + 1) - ln(n) <= 1 / n, "P01 2 encadrement")
u = lambda n: float(H[n]) - ln(n)
v = lambda n: float(H[n]) - ln(n + 1)
ok(u(1) == 1, "P01 3a u1")
proche(v(1), 0.307, 5e-4, "P01 3a v1")
for n in range(1, 300):
    ok(u(n + 1) <= u(n) and v(n + 1) >= v(n), "P01 3b variations")
    proche(u(n) - v(n), ln(1 + 1 / n), 1e-12, "P01 3c écart")
    ok(v(n) <= 0.5772156649 <= u(n), "P01 3e gamma")
    ok(ln(n + 1) <= H[n] <= 1 + ln(n), "P01 4a")
    if n >= 2:
        ok(1 <= float(H[n]) / ln(n) <= 1 + 1 / ln(n), "P01 4c")
for cle in ("P01-guided", "P01-autonomous"):
    _, esp = executer(programmes(f"sol/{cle}.md")[0])
    v1000, u1000 = esp["encadrer"](1000)
    ok(round(v1000, 5) == 0.57672 and round(u1000, 5) == 0.57772, "P01 5b valeurs")
    ok(v1000 < 0.577 < u1000 and u1000 - v1000 < 0.001, "P01 5b précision")
trou = programmes("md/P01-guided.md")[0].replace("H + ......", "H + 1 / k").replace("............", "H - log(n)")
ok(trou == programmes("sol/P01-guided.md")[0], "P01 5a programme à trous")
proche(exp(99) / 1e42, 9.9, 0.05, "P01 6a e^99")
ok(9.9e33 / 4.4e17 > 1e16 and exp(99) / 1e9 / 4.4e17 > 1e16, "P01 6b âge de l'Univers")

# ---------- P02, (1 + x/n)^n
for n, val in ((1, "2"), (10, "2.5937"), (100, "2.7048"), (1000, "2.7169")):
    ok(round((1 + D(1) / n) ** n, 4) == D(val), "P02 1a tableau")
for h in (1e-3, -1e-3, 1e-6, -1e-6):
    proche(ln(1 + h) / h, 1, 1e-3, "P02 2b limite")
for x in (-3.0, -1.0, 0.5, 1.0, 2.0):
    n = 10**7
    proche((1 + x / n) ** n, exp(x), 1e-4, "P02 3c limite")
    proche(ln((1 + x / 50) ** 50), x * ln(1 + x / 50) / (x / 50), 1e-12, "P02 3b égalité")
for h in (0.0, 0.01, 0.5, 1.0, 7.0):
    ok(h - h * h / 2 <= ln(1 + h) <= h, "P02 4a encadrement")
    proche(derivee(lambda t: t - ln(1 + t), h), h / (1 + h), 1e-6, "P02 4a f'")
    proche(derivee(lambda t: ln(1 + t) - t + t * t / 2, h), h * h / (1 + h), 1e-6, "P02 4a g'")
E = D(1).exp()
for n in (1, 2, 10, 1000, 1359141, 10**15):
    an = (1 + D(1) / n) ** n
    ok(1 - D(1) / (2 * n) <= an.ln() <= 1, "P02 4b")
    ok(0 <= E - an <= E / (2 * n), "P02 4c")
proche(e * 1e6 / 2, 1359140.9, 0.05, "P02 4d borne")
ok(E / (2 * 1359141) <= D("1e-6") < E / (2 * 1359140), "P02 4d entier")
ok(E - (1 + D(1) / 1359141) ** 1359141 <= D("1e-6"), "P02 4d précision atteinte")
sorties, _ = executer(programmes("md/P02-guided.md")[0])
proche(float(sorties[0]), 3.035, 5e-4, "P02 5 premier résultat")
ok(sorties[1] == "1.0", "P02 5 second résultat")
ok(E < D("2.72") and E / (2 * 10**15) < D("2e-15"), "P02 5a")
ok(len(str(D(1) + D("1e-16")).replace(".", "")) == 17, "P02 5b dix-sept chiffres")
ok(1 + 10**-16 == 1, "P02 5b arrondi")
proche(((1 + 10**-15) - 1) * 1e15, 1.11, 5e-3, "P02 5c nombre enregistré")
proche(exp(1.11), 3.03, 5e-3, "P02 5c exponentielle")
proche(1 / e, 0.368, 5e-4, "P02 6a")
proche(0.99**100, 0.366, 5e-4, "P02 6b")
proche(1 - 0.99**100, 0.634, 5e-4, "P02 6b")
proche(1 - 1 / e, 0.632, 5e-4, "P02 6b")

# ---------- P03, Stirling
d = lambda n: math.lgamma(n + 1) - (n + 0.5) * ln(n) + n
S = lambda n: sqrt(2 * pi * n) * (n / e) ** n
ok(math.factorial(3) == 6 and math.factorial(10) == 3628800, "P03 factorielles")
proche(d(1), 1, 1e-12, "P03 d1")
proche(d(2), 2 - 1.5 * ln(2), 1e-12, "P03 d2")
proche(d(2), 0.960, 5e-4, "P03 d2 approché")
g = lambda x: ln(1 + x) - 2 * x / (2 + x)
dg = lambda x: x * x / ((1 + x) * (2 + x) ** 2)
ok(g(0) == 0, "P03 g(0)")
for x in (0.0, 0.1, 0.5, 1.0, 3.0, 20.0):
    proche(derivee(g, x), dg(x), 1e-6, "P03 2a g'")
    ok(0 <= dg(x) <= x * x / 4, "P03 2b")
    ok(0 <= g(x) <= x**3 / 12, "P03 2d")
delta = ln(sqrt(2 * pi))
c = lambda n: d(n) - 1 / (4 * n)
for n in range(1, 200):
    x = 1 / n
    ecart = (n + 0.5) * ln(1 + 1 / n) - 1
    proche(d(n) - d(n + 1), ecart, 1e-10, "P03 1c")
    ok(F(n) + F(1, 2) == (2 + F(1, n)) / (2 * F(1, n)), "P03 3a fraction")
    proche((2 + x) / (2 * x) * g(x), ecart, 1e-10, "P03 3a")
    X = F(1, n)
    ok(0 <= ecart <= (2 + x) * x * x / 24 + 1e-15, "P03 3b premier majorant")
    ok((2 + X) * X**2 / 24 <= X**2 / 8 <= F(1, 4 * n * (n + 1)), "P03 3b, 3c majorants")
    ok(F(1, 4 * n * (n + 1)) == F(1, 4 * n) - F(1, 4 * (n + 1)), "P03 3c différence")
    ok(d(n + 1) <= d(n) and c(n + 1) >= c(n), "P03 4a variations")
    ok(d(n) >= 0.75 and c(n) <= delta <= d(n), "P03 4b, 4c")
proche(c(1), 0.75, 1e-12, "P03 c1")
proche(d(10), 0.9273, 5e-5, "P03 4d")
proche(c(10), 0.9023, 5e-5, "P03 4d")
ok(0.902 <= c(10) and d(10) <= 0.928, "P03 4d encadrement")
proche(exp(0.902), 2.465, 6e-4, "P03 5b")
proche(exp(0.928), 2.529, 6e-4, "P03 5b")
ok(2.46 <= exp(0.902) and exp(0.928) <= 2.53, "P03 5b encadrement de K")
proche(sqrt(2 * pi), 2.507, 5e-4, "P03 5c")
for n in (1, 2, 10, 100):
    proche(d(n), ln(math.factorial(n) / (sqrt(n) * (n / e) ** n)), 1e-10, "P03 5a")
    quotient = math.factorial(n) / S(n)
    proche(quotient, exp(d(n) - delta), 1e-10, "P03 5d")
    ok(1 <= quotient <= exp(1 / (4 * n)), "P03 5d encadrement")
proche(exp(1 / 400), 1.0025, 5e-5, "P03 5d")
ok(exp(1 / 400) - 1 < 0.0026 and math.factorial(100) > 10**157, "P03 5d erreur")
proche(math.log10(524), 2.72, 5e-3, "P03 6 exemple")
logS = 0.5 * math.log10(2000 * pi) + 1000 * (3 - math.log10(e))
proche(logS, 2567.60, 5e-3, "P03 6a")
log1000 = math.log10(math.factorial(1000))
ok(0 <= log1000 - logS <= 1 / (4000 * ln(10)) < 0.001, "P03 6b")
ok(2567 <= log1000 < 2568, "P03 6b nombre de chiffres")
ok(executer(programmes("md/P03-guided.md")[0])[0] == ["2568"], "P03 6c")

# ---------- P04, entropie
log2 = lambda x: ln(x) / ln(2)
info = lambda p: -log2(p)
entropie = lambda ps: sum(p * info(p) for p in ps)
h = lambda p: -p * log2(p) - (1 - p) * log2(1 - p)
proche(log2(8), 3, 1e-12, "P04 log2(8)")
proche(info(1 / 8), 3, 1e-12, "P04 exemple 3 bits")
proche(entropie([0.5, 0.25, 0.25]), 1.5, 1e-12, "P04 exemple 1.5 bit")
proche(info(0.5), 1, 1e-12, "P04 1a pièce")
proche(info(1 / 32), 5, 1e-12, "P04 1a carte")
ok(info(1) == 0, "P04 1a certain")
proche(info(0.3 * 0.2), info(0.3) + info(0.2), 1e-12, "P04 1b")
proche(info(8 / 32), 2, 1e-12, "P04 1c cœur")
proche(info(4 / 32), 3, 1e-12, "P04 1c roi")
ok(F(8, 32) * F(4, 32) == F(1, 32), "P04 1c indépendance")
ok(h(1e-9) < 1e-7 and h(1 - 1e-9) < 1e-7, "P04 2a limites")
for p in (0.05, 0.1, 0.3, 0.5, 0.7, 0.95):
    proche(h(1 - p), h(p), 1e-12, "P04 2a symétrie")
    proche(derivee(h, p), log2((1 - p) / p), 1e-6, "P04 2b dérivée")
    ok(h(p) <= 1, "P04 2c maximum")
proche(h(0.5), 1, 1e-12, "P04 2c valeur")
proche(h(0.1), 0.469, 5e-4, "P04 2d")
ok(h(0.1) < 0.5, "P04 2d moins de la moitié")
for x in (0.01, 0.5, 1.0, 2.0, 30.0):
    ok(ln(x) <= x - 1, "P04 3a")
    proche(derivee(lambda t: ln(t) - t + 1, x), (1 - x) / x, 1e-3, "P04 3a dérivée")
for ps in ([0.5, 0.3, 0.2], [0.7, 0.1, 0.1, 0.1], [0.01, 0.99]):
    n = len(ps)
    for p in ps:
        ok(p * log2(1 / (n * p)) <= (1 / n - p) / ln(2) + 1e-12, "P04 3b")
    proche(sum(p * log2(1 / (n * p)) for p in ps), entropie(ps) - log2(n), 1e-12, "P04 3d")
    ok(entropie(ps) <= log2(n), "P04 3d borne")
for n in (2, 3, 9, 50):
    proche(entropie([1 / n] * n), log2(n), 1e-12, "P04 3e")
code = {"A": "0", "B": "10", "C": "110", "D": "111"}
proba = {"A": F(1, 2), "B": F(1, 4), "C": F(1, 8), "D": F(1, 8)}
ok(all(not y.startswith(x) for x in code.values() for y in code.values() if x != y), "P04 4 préfixes")


def decoder(message):
    texte, mot = "", ""
    for chiffre in message:
        mot += chiffre
        for symbole, m in code.items():
            if m == mot:
                texte, mot = texte + symbole, ""
                break
    assert mot == ""
    return texte


ok(decoder("100") == "BA", "P04 4 exemple")
ok(decoder("0100110111") == "ABACD", "P04 4a")
ok(sum(proba[s] * len(code[s]) for s in code) == F(7, 4), "P04 4b longueur moyenne")
ok(2**1 < 4 <= 2**2, "P04 4b longueur fixe")
proche(entropie([float(p) for p in proba.values()]), 1.75, 1e-12, "P04 4c")
ok(all(info(float(proba[s])) == len(code[s]) for s in code), "P04 4c informations = longueurs")
ok(2**20 == 1048576 and 2**19 < 10**6 <= 2**20, "P04 5a, 5b, 5c")
proche(log2(10**6), 19.93, 5e-3, "P04 5b")
proche(log2(3), 1.585, 5e-4, "P04 6a")
proche(log2(9), 3.170, 5e-4, "P04 6b")
proche(log2(9), 2 * log2(3), 1e-12, "P04 6b double")


def pesee(gauche, droite, lourde):
    return 0 if lourde in gauche else 1 if lourde in droite else 2


for lourde in range(9):
    paquets = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
    reste = paquets[pesee(paquets[0], paquets[1], lourde)]
    ok(reste[pesee([reste[0]], [reste[1]], lourde)] == lourde, "P04 6c méthode")
ok(3 < 9 <= len(list(product("GDE", repeat=2))), "P04 6c nombre de pesées")

print(f"✅ {nb} assertions vérifiées")
