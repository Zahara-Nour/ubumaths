"""Vérification des résultats des corrigés — « Pour aller plus loin », intégration (Tle spé).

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
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
ln, exp, sqrt, pi, e = math.log, math.exp, math.sqrt, math.pi, math.e
sin, cos, fact = math.sin, math.cos, math.factorial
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
    return espace


def derivee(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


# Polynômes : liste de coefficients (Fraction), du degré 0 au plus grand
def pmul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def pint(p):
    """Intégrale exacte de 0 à 1."""
    return sum((F(c) / (i + 1) for i, c in enumerate(p)), F(0))


# ---------- Fichiers : mêmes formules et mêmes programmes en français et en anglais
CLES = ["P01-guided", "P01-autonomous", "P02-guided", "P02-autonomous"]
CLES += ["P03-guided", "P03-autonomous", "P04-guided", "P05-guided"]


def formules(chemin):
    texte = lire(chemin).replace(r"\text{ et }", r"\text{ and }").replace(r"\text{ avec }", r"\text{ with }")
    return re.findall(r"\$\$(.*?)\$\$", texte, re.S)


def enligne(chemin):
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    texte = re.sub(r"\$\$.*?\$\$", "", texte, flags=re.S)
    return sorted(re.findall(r"\$([^$\n]+)\$", texte))


def figures(chemin):
    """Blocs figure et courbe, sans leur description (traduite)."""
    blocs = re.findall(r"```(?:figure|courbe)\n.*?```", lire(chemin), re.S)
    return [re.sub(r"description:.*", "", b) for b in blocs]


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        ok(formules(a) == formules(b), f"formules centrées {a} / {b}")
        x, y = enligne(a), enligne(b)
        ok(x == y, f"formules en ligne {a} / {b} : {set(x) ^ set(y)}")
        ok(programmes(a) == programmes(b), f"programmes {a} / {b}")
        ok(figures(a) == figures(b), f"figures {a} / {b}")

# ---------- P01, sommes de Riemann
R = lambda f, n: sum(f(F(k, n)) for k in range(1, n + 1)) / n
Rf = lambda f, n: sum(f(k / n) for k in range(1, n + 1)) / n
carre = lambda x: x * x
ok(R(carre, 4) == F(15, 32) and R(carre, 10) == F(385, 1000), "P01 1a")
proche(15 / 32, 0.469, 5e-4, "P01 1a approché")
ok(pint([0, 0, 1]) == F(1, 3), "P01 1b")
for v in ("guided", "autonomous"):
    fig = figures(f"md/P01-{v}.md")[0]
    for k in range(1, 6):
        nom, x0, x1, h = "abcdh"[k - 1], round((k - 1) / 5, 1), round(k / 5, 1), round(k * k / 25, 2)
        ok(f"\n{nom}(x) = {h:g} sur [{x0:g} ; {x1:g}]   orange\n" in fig, f"P01 figure, rectangle {k}")
        ok(f"\naire: {nom} ; {x0:g} ; {x1:g} hachures\n" in fig, f"P01 figure, aire {k}")
CAS = [(carre, 1 / 3), (sqrt, 2 / 3), (lambda x: ln(1 + x), 2 * ln(2) - 1)]
CAS += [(lambda x, p=p: x**p, 1 / (p + 1)) for p in (1, 3, 5)]
for f, integrale in CAS:
    for n in (1, 2, 7, 50, 1000):
        ecart = Rf(f, n) - integrale
        ok(-1e-12 <= ecart <= (f(1) - f(0)) / n + 1e-12, "P01 2b encadrement")
        for k in range(1, min(n, 8) + 1):
            morceau = simpson(f, (k - 1) / n, k / n, 400)
            ok(f((k - 1) / n) / n - 1e-6 <= morceau <= f(k / n) / n + 1e-6, "P01 2a")
        somme_gauche = sum(f((k - 1) / n) for k in range(1, n + 1)) / n
        proche(somme_gauche, Rf(f, n) - (f(1) - f(0)) / n, 1e-12, "P01 2b somme de gauche")
proche(Rf(lambda x: exp(-x), 10**5), 1 - 1 / e, 1e-5, "P01 2c décroissante")
for p in (1, 2, 5):
    ok(F(sum(k**p for k in range(1, 31)), 30 ** (p + 1)) == R(lambda x: x**p, 30), "P01 3b écriture")
    proche(sum(k**p for k in range(1, 5001)) / 5000 ** (p + 1), 1 / (p + 1), 2e-4, "P01 3b limite")
prim = lambda x: 2 / 3 * x * sqrt(x)
G1 = lambda x: (1 + x) * ln(1 + x) - x
for x in (0.05, 0.3, 0.7, 1.0):
    proche(derivee(prim, x), sqrt(x), 1e-6, "P01 4a dérivée")
    proche(derivee(lambda t: t * sqrt(t), x), 1.5 * sqrt(x), 1e-6, "P01 aut. 2 dérivée")
    proche(derivee(G1, x), ln(1 + x), 1e-6, "P01 5b dérivée")
S = lambda n: sum(sqrt(k) for k in range(1, n + 1))
for n in (1, 5, 100):
    proche(S(n) / (n * sqrt(n)), Rf(sqrt, n), 1e-12, "P01 4b")
    ok(2 / 3 * n * sqrt(n) <= S(n) <= 2 / 3 * n * sqrt(n) + sqrt(n), "P01 4c")
ok(666.6 <= 2000 / 3 <= S(100) <= 2030 / 3 <= 676.7, "P01 4c S(100)")
proche(S(100), 671.46, 5e-3, "P01 4c valeur")
P = lambda n: math.prod(1 + k / n for k in range(1, n + 1)) ** (1 / n)
for n in (1, 5, 200):
    proche(ln(P(n)), Rf(lambda x: ln(1 + x), n), 1e-12, "P01 5a")
proche(G1(1) - G1(0), 2 * ln(2) - 1, 1e-15, "P01 5b intégrale")
proche(exp(2 * ln(2) - 1), 4 / e, 1e-14, "P01 5c")
proche(4 / e, 1.4715, 5e-5, "P01 5c valeur")
proche(P(1000), 4 / e, 1e-3, "P01 5c limite")
somme = executer(programmes("md/P01-guided.md")[0])["somme"]
proche(somme(4, 1), 15 / 32, 1e-15, "P01 6a c = 1")
proche(somme(100, 1), 0.33835, 1e-10, "P01 6b bord droit")
proche(somme(100, 0.5), 0.333325, 1e-10, "P01 6b milieu")
for n, d, m in ((10, "5.2e-02", "8.3e-04"), (100, "5.0e-03", "8.3e-06"), (1000, "5.0e-04", "8.3e-08")):
    ok(f"{abs(somme(n, 1) - 1 / 3):.1e}" == d, f"P01 6b tableau, droit {n}")
    ok(f"{abs(somme(n, 0.5) - 1 / 3):.1e}" == m, f"P01 6b tableau, milieu {n}")

# ---------- P02, factorielle
# t = s^4 : intégrande lisse en 0, même pour un exposant x non entier (sinon Simpson perd sa précision)
I = lambda x, a: simpson(lambda s: 4 * s ** (4 * x + 3) * exp(-(s**4)), 0, a**0.25, 8000)
for a in (0.5, 2.0, 10.0):
    proche(I(0, a), 1 - exp(-a), 1e-9, "P02 1a")
    for n in range(5):
        proche(I(n + 1, a), -(a ** (n + 1)) * exp(-a) + (n + 1) * I(n, a), 1e-7, "P02 1b")
        ok(I(n, a) <= fact(n) + 1e-9, "P02 3b majoration")
for n in range(7):
    proche(I(n, 60), fact(n), 1e-5 * fact(n), "P02 2")
for x in (0.3, 0.5, 1.7, 3.0, 4.2):
    n = math.ceil(x)
    for t in (0.0, 0.01, 0.5, 1.0, 1.5, 20.0):
        ok(0 <= t**x <= 1 + t**n, "P02 3a")
    for a in (1.0, 5.0, 30.0):
        ok(I(x, a) <= 1 + fact(n), "P02 3b")
    ok(I(x, 1) <= I(x, 2) <= I(x, 9), "P02 3c croissance")
    ok(200 ** (x + 1) * exp(-200) < 1e-60, "P02 4a limite")
    proche(I(x + 1, 60), (x + 1) * I(x, 60), 1e-8, "P02 4b")
Fx = lambda x: math.gamma(x + 1)
proche(I(0.5, 60), sqrt(pi) / 2, 1e-8, "P02 4c valeur admise")
proche(Fx(0.5), sqrt(pi) / 2, 1e-14, "P02 4c valeur admise (Gamma)")
proche(Fx(1.5), 3 * sqrt(pi) / 4, 1e-14, "P02 4c F(3/2)")
proche(Fx(2.5), 15 * sqrt(pi) / 8, 1e-14, "P02 4c F(5/2)")
ok(round(Fx(1.5), 3) == 1.329 and round(Fx(2.5), 3) == 3.323 and 2 < Fx(2.5) < 6, "P02 4c valeurs")
V = lambda n: pi ** (n / 2) / Fx(n / 2)
EXACT = {2: pi, 3: 4 * pi / 3, 4: pi**2 / 2, 5: 8 * pi**2 / 15, 6: pi**3 / 6, 20: pi**10 / fact(10)}
for n, val in EXACT.items():
    proche(V(n), val, 1e-13, f"P02 5a V({n})")
ok([round(V(n), 2) for n in (4, 5, 6)] == [4.93, 5.26, 5.17] and round(V(20), 3) == 0.026, "P02 5 valeurs")
for n in range(1, 60):
    proche(V(n + 2) / V(n), 2 * pi / (n + 2), 1e-12, "P02 5b")
    ok((V(n + 2) / V(n) < 1) == (n >= 5), "P02 5b rang")
    ok((V(n + 1) > V(n)) == (n < 5), "P02 5c maximum en dimension 5")
ok(2 * pi / 7 < 0.9, "P02 5c raison")
for k in range(40):
    ok(0 < V(5 + 2 * k) <= V(5) * 0.9**k + 1e-15 and 0 < V(6 + 2 * k) <= V(6) * 0.9**k + 1e-15, "P02 5c")

# ---------- P03, 22/7
inv = lambda x: 1 / (1 + x * x)
A = lambda x: simpson(inv, 0, x, 400)
q = lambda t: sin(t) / cos(t)
for t in (0.0, 0.2, 0.5, pi / 4):
    proche(derivee(q, t), 1 + q(t) ** 2, 1e-7, "P03 1a")
    proche(A(q(t)), t, 1e-10, "P03 1b")
proche(simpson(lambda x: 4 * inv(x), 0, 1), pi, 1e-12, "P03 1c")
un_moins = [F(1), F(-1)]
p4 = [F(1)]
for _ in range(4):
    p4 = pmul(p4, un_moins)
ok(p4 == [1, -4, 6, -4, 1], "P03 2 (1 - x)^4")
num4 = [F(0)] * 4 + p4
quotient = [F(c) for c in (4, 0, -4, 0, 5, -4, 1)]
droite = pmul([F(1), F(0), F(1)], quotient)
droite[0] -= 4
ok(droite == num4, "P03 2 identité")
ok(pint(quotient) == F(22, 7), "P03 3a polynôme")
J = simpson(lambda x: x**4 * (1 - x) ** 4 * inv(x), 0, 1)
proche(J, 22 / 7 - pi, 1e-12, "P03 3a")
ok(J > 0 and pi < 22 / 7, "P03 3b")
ok(pint(num4) == F(1, 630) == F(70 - 315 + 540 - 420 + 126, 630), "P03 4a")
ok(1 / 1260 <= J <= 1 / 630, "P03 4b")
bas, haut = F(22, 7) - F(1, 630), F(22, 7) - F(1, 1260)
ok(bas == F(1979, 630) and haut == F(3959, 1260), "P03 4c fractions")
ok(F("3.1412") < bas < pi < haut < F("3.1421"), "P03 4c")
ok(round(float(bas), 5) == 3.14127 and round(float(haut), 5) == 3.14206, "P03 4c valeurs")
L = lambda n: sum((-1) ** k / (2 * k + 1) for k in range(n + 1))
for n in (0, 1, 2, 5, 40):
    for x in (0.0, 0.4, 1.0, 2.5):
        partielle = sum((-1) ** k * x ** (2 * k) for k in range(n + 1))
        reste = (-1) ** (n + 1) * x ** (2 * n + 2) * inv(x)
        proche(partielle + reste, inv(x), 1e-9 * (1 + x ** (2 * n + 2)), "P03 5a")
    proche(pi / 4 - L(n), (-1) ** (n + 1) * simpson(lambda x: x ** (2 * n + 2) * inv(x), 0, 1), 1e-9, "P03 5b")
    ok(abs(pi / 4 - L(n)) <= 1 / (2 * n + 3), "P03 5b majoration")
rang = next(n for n in range(5000) if F(4, 2 * n + 3) <= F(1, 1000))
ok(rang == 1999 and 1 / 1260 < 0.001, "P03 5c rang")
p8 = pmul(p4, p4)
num8 = [F(0)] * 8 + p8
ok(pint(num8) == F(1, 218790), "P03 6 intégrale donnée (2)")
# division exacte de x^8 (1 - x)^8 par 1 + x^2 : reste 16, soit -188684/15015 + 16 A(1) = 4 pi - ...
reste8, quot8 = num8[:], [F(0)] * (len(num8) - 2)
for d in range(len(num8) - 1, 1, -1):
    quot8[d - 2] = reste8[d]
    reste8[d - 2] -= reste8[d]
    reste8[d] = F(0)
ok(reste8[:2] == [16, 0] and pint(quot8) == F(-188684, 15015), "P03 6 intégrale donnée (1)")
bas8 = F(47171, 15015) + F(1, 1750320)
haut8 = F(47171, 15015) + F(1, 875160)
ok(F(188684, 4) == 47171 and 4 * 437580 == 1750320 and 4 * 218790 == 875160, "P03 6 calculs")
ok(F("3.141592") < bas8 < pi < haut8 < F("3.141593"), "P03 6")
ok(f"{float(bas8):.8f}" == "3.14159231" and f"{float(haut8):.8f}" == "3.14159288", "P03 6 valeurs")

# ---------- P04, irrationalité de pi
fn = lambda n, x: (x * (pi - x)) ** n / fact(n)
In = lambda n: simpson(lambda x: fn(n, x) * sin(x), 0, pi)
II = [In(n) for n in range(12)]
proche(II[0], 2, 1e-10, "P04 1a")
proche(II[1], 4, 1e-10, "P04 1b")
proche(II[2], 24 - 2 * pi**2, 1e-9, "P04 3b")
ok(round(24 - 2 * pi**2, 2) == 4.26, "P04 3b valeur")
for n in range(1, 8):
    for x in (0.0, 0.4, 1.5, 3.0, 4.0):
        proche(derivee(lambda t: fn(n, t), x), (pi - 2 * x) * fn(n - 1, x), 1e-5, "P04 2a")
        proche((pi - 2 * x) ** 2, pi**2 - 4 * x * (pi - x), 1e-10, "P04 2b")
        if n >= 2:
            proche(x * (pi - x) * fn(n - 2, x), (n - 1) * fn(n - 1, x), 1e-9, "P04 2b")
            seconde = derivee(lambda t: (pi - 2 * t) * fn(n - 1, t), x)
            proche(seconde, pi**2 * fn(n - 2, x) - (4 * n - 2) * fn(n - 1, x), 1e-4, "P04 2c")
for n in range(2, 12):
    proche(II[n], (4 * n - 2) * II[n - 1] - pi**2 * II[n - 2], 1e-7, "P04 3b relation")
for n in range(12):
    ok(0 < II[n] <= pi * (pi**2 / 4) ** n / fact(n), "P04 4b")
# relation sur K_n : avec un « pi » rationnel, tout reste entier (les deux versions)
for p, qq in ((22, 7), (355, 113)):
    for carre_p in (p * p, p * qq):
        K = [2, 4 * qq]
        for n in range(2, 15):
            K.append((4 * n - 2) * qq * K[-1] - carre_p * K[-2])
        ok(all(isinstance(k, int) for k in K), "P04 5b entiers")
for qq in (2, 7):  # q^n I_n vérifie la relation avec q^2 pi^2
    K = [qq**n * II[n] for n in range(8)]
    for n in range(2, 8):
        proche(K[n] / qq**n, ((4 * n - 2) * qq * K[n - 1] - (qq * pi) ** 2 * K[n - 2]) / qq**n, 1e-7, "P04 5a")
for c in (0.5, 7 * pi**2 / 4, 30.0):
    N = math.ceil(2 * c)
    for n in range(N, N + 60):
        ok(c / (n + 1) <= 0.5, "P04 6a")
    ok(c**160 / fact(160) < 1e-40, "P04 6a limite")

# ---------- P05, intégrale de Gauss
gauss = lambda x: exp(-x * x)
for a in (0.0, 0.5, 1.0, 3.0, 8.0):
    ok(simpson(gauss, 0, a) <= e / 2 - exp(1 - 2 * a) / 2 + 1e-12, "P05 1a")
    proche(simpson(lambda x: exp(1 - 2 * x), 0, a), e / 2 - exp(1 - 2 * a) / 2, 1e-9, "P05 1a primitive")
aire = executer(programmes("sol/P05-guided.md")[0])["aire"]
ok(f"{aire(1000):.5f}" == "1.77245" and f"{aire(1000) ** 2:.5f}" == "3.14159", "P05 2b")
trou = programmes("md/P05-guided.md")[0].replace("s + ............", "s + exp(-x ** 2) * largeur")
ok(trou == programmes("sol/P05-guided.md")[0], "P05 2a programme à trous")
ok(2 * simpson(gauss, 4, 12) < 1e-6, "P05 2 aire négligeable hors de [-4 ; 4]")
for z in (0.05, 0.4, 0.99):
    rayon = sqrt(-ln(z))
    proche(exp(-(rayon**2)), z, 1e-12, "P05 3a rayon")
    proche(derivee(lambda t: t * ln(t) - t, z), ln(z), 1e-6, "P05 3b primitive")
for m in (0.1, 0.5, 1.0):
    proche(simpson(lambda z: -pi * ln(z), m, 1), pi * (1 - m + m * ln(m)), 1e-8, "P05 3b")
proche(pi * (1 - 1e-9 + 1e-9 * ln(1e-9)), pi, 1e-6, "P05 3c")
Gint = simpson(gauss, -10, 10)
for y in (0.0, 0.7, 2.0):
    proche(simpson(lambda x: exp(-(x * x + y * y)), -10, 10), exp(-y * y) * Gint, 1e-10, "P05 4a")
proche(Gint, sqrt(pi), 1e-10, "P05 4c")
ok(simpson(gauss, 0, 1) >= 1 / e, "P05 4c G > 0")
proche(simpson(lambda x: exp(-x * x / 2), -14, 14), sqrt(2 * pi), 1e-10, "P05 5a")
for a in (0.5, 1.0, 4.0):
    gauche = simpson(lambda x: x * x * gauss(x), 0, a)
    proche(gauche, -a / 2 * gauss(a) + simpson(gauss, 0, a) / 2, 1e-10, "P05 5b")
proche(simpson(lambda x: x * x * gauss(x), -10, 10), sqrt(pi) / 2, 1e-10, "P05 5b limite")

print(f"{nb} assertions vérifiées")
