"""Vérification des résultats des corrigés — « Continuité · Grands classiques » (Tle complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les énoncés et les corrigés, puis exécutés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-continuite/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import re
import textwrap
from fractions import Fraction as F
from math import asin, isclose, pi, sin
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
faites = 0


def ok(cond, label):
    global faites
    assert cond, label
    faites += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    motif = rf"^[ ]*```{langue}\n(.*?)^[ ]*```"
    return [textwrap.dedent(b) for b in re.findall(motif, lire(dossier, nom), re.S | re.M)]


def lancer(code):
    """Exécute un programme ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def racine(f, a, b):
    """Racine de f entre a et b (changement de signe), par dichotomie."""
    assert f(a) * f(b) <= 0
    for _ in range(100):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return a


# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules ───────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
NUMERO = r"^(\d\.|   [a-d]\.)(?=\s)"


def formules(texte):
    texte = re.sub(r"```(figure|courbe).*?```", "", texte, flags=re.S)
    # Anglais : « €1200 » en texte (le symbole ne se coupe pas du nombre) = « ~1200~ € » en français
    texte = re.sub(r"€(\d+)", r"~\1~", texte)
    return sorted(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", texte, re.S))


for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(NUMERO, lire(d, nom), re.M) for d in ("md", "sol", "en", "sol-en")]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} : programmes {fr} = {en}")
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        # « ~x~-coordinate » (anglais) = « abscisse » : seules les ~x~ peuvent différer en nombre.
        ok([f for f in a if f != "~x~"] == [f for f in b if f != "~x~"], f"{nom} : formules {fr} = {en}")
        for langue in ("figure", "courbe", "variation"):
            sans = [
                [re.sub(r"^(description|axes):.*$", "", x, flags=re.M) for x in blocs(d, nom, langue)] for d in (fr, en)
            ]
            ok(sans[0] == sans[1], f"{nom} : {langue} {fr} = {en}")
    # Tout renvoi « question 2) b) » désigne une question qui existe.
    for d in ("md", "sol", "en", "sol-en"):
        existants, courant = set(), ""
        for x in re.findall(NUMERO, lire(d, nom), re.M):
            if x[0] != " ":
                courant = x[0]
                existants.add((courant, ""))
            else:
                existants.add((courant, x.strip()[0]))
        for q, s in re.findall(r"questions? (\d)\)(?: ([a-d])\))?", lire(d, nom)):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")
ok(len(blocs("md", "C01-guided", "figure")) == len(blocs("md", "C01-autonomous", "figure")) == 1, "C01 figures")
ok(len(blocs("md", "C01-guided", "courbe")) == len(blocs("sol", "C01-guided", "courbe")) == 1, "C01 courbes")


def dec(texte):
    """Décimal exact."""
    return F(texte)


def arrondi(x, texte):
    """x s'arrondit au nombre écrit, avec ses décimales."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    return f"{float(x):.{d}f}" == texte


# ── C01 boule qui flotte ────────────────────────────────────────────────────
# Polynômes : une égalité vraie en plus de points que le degré est vraie partout.
GRILLE = [F(k, 100) for k in range(201)]


def f(h):
    return h**2 * (3 - h)


def vol(h, r=1):
    """Volume immergé divisé par pi."""
    return h**2 * (3 * r - h) / F(3)


# La formule admise : volume = intégrale des disques de rayon² 2ry - y² (somme des milieux).
for hh, r in ((F(1), 1), (F(2), 1), (F(3), 5)):
    pas = hh / 2000
    somme = sum(2 * r * y - y**2 for y in ((2 * i + 1) * pas / 2 for i in range(2000))) * pas
    ok(abs(somme - vol(hh, r)) < F(1, 10**5), "C01 volume de la calotte")
ok((vol(F(1)), vol(F(2))) == (F(2, 3), F(4, 3)), "C01 1a V(1), V(2)")
ok(dec("0.6") * F(4, 3) == dec("0.8"), "C01 1b masse 0.8 pi")
ok(arrondi(0.8 * pi, "2.5"), "C01 1b environ 2.5 kg")
ok(dec("0.8") * 3 == dec("2.4") and all(vol(h) * 3 == f(h) for h in GRILLE), "C01 1c équation")
ok(all(f(h) == 3 * h**2 - h**3 for h in GRILLE), "C01 2a développement")
eps = F(1, 10**6)
ok(
    all(abs((f(h + eps) - f(h - eps)) / (2 * eps) - 3 * h * (2 - h)) < F(1, 10**10) for h in GRILLE),
    "C01 2a dérivée",
)
ok(all(6 * h - 3 * h**2 == 3 * h * (2 - h) for h in GRILLE), "C01 2a dérivée factorisée")
ok(all(3 * h * (2 - h) > 0 for h in GRILLE[1:-1]), "C01 2a signe de la dérivée")
ok((f(0), f(1), f(2)) == (0, 2, 4), "C01 2 f(0), f(1), f(2)")
ok(f(0) < dec("2.4") < f(2) and f(1) < dec("2.4"), "C01 2bc valeur intermédiaire, alpha > 1")
ok((f(dec("1.1")), f(dec("1.2"))) == (dec("2.299"), dec("2.592")), "C01 3a pas de 0.1")
ok(arrondi(f(dec("1.13")), "2.388") and arrondi(f(dec("1.14")), "2.417"), "C01 3a pas de 0.01")
ok(f(dec("1.13")) < dec("2.4") < f(dec("1.14")), "C01 3a encadrement au centième")
ok(arrondi(f(dec("1.135")), "2.4025") and f(dec("1.135")) > dec("2.4"), "C01 3b f(1.135)")
alpha = racine(lambda h: f(h) - 2.4, 0.0, 2.0)
ok(1.13 < alpha < 1.135 and arrondi(10 * alpha, "11.3"), "C01 3b 11.3 cm")
for d in (F(1, 100), F(2, 5), F(3, 5), F(9, 10)):
    ok(sum((f(a) - 4 * d) * (f(b) - 4 * d) < 0 or f(b) == 4 * d for a, b in zip(GRILLE, GRILLE[1:])) == 1, "C01 4b d<1")
ok([h for h in GRILLE if f(h) == 4] == [2], "C01 4b d=1")
ok(4 * dec("1.1") == dec("4.4") > max(f(h) for h in GRILLE) == 4, "C01 4b ébène")
ok(all(f(2 - h) == 4 - f(h) == 4 - 3 * h**2 + h**3 for h in GRILLE), "C01 4c symétrie")
ok(all((2 - h) ** 2 == 4 - 4 * h + h**2 and 3 - (2 - h) == 1 + h for h in GRILLE), "C01 4c étapes")
ok(4 * dec("0.4") == 4 - dec("2.4") == dec("1.6"), "C01 4d second membre")
ok((2 - dec("1.135"), 2 - dec("1.13")) == (dec("0.865"), dec("0.87")), "C01 4d encadrement")
beta = racine(lambda h: f(h) - 1.6, 0.0, 2.0)
ok(isclose(beta, 2 - alpha) and arrondi(10 * beta, "8.7"), "C01 4d 8.7 cm")


def k(h):
    return f(h) / F(4)


ok((k(0), k(1), k(2)) == (0, F(1, 2), 1), "C01 5b valeurs de k, donc de g")
ok(arrondi(k(F(1, 2)), "0.16") and arrondi(k(F(3, 2)), "0.84"), "C01 5c tableau")
for y in GRILLE[:101]:  # formule du bloc courbe : c'est bien la réciproque de k
    g = 1 + 2 * sin(asin(2 * float(y) - 1) / 3)
    ok(abs(g * g * (3 - g) / 4 - float(y)) < 1e-9 and -1e-9 <= g <= 2 + 1e-9, "C01 5c courbe de g")
ok("g(x) = 1+2*sin(arcsin(2*x-1)/3) sur [0 ; 1]" in blocs("sol", "C01-guided", "courbe")[0], "C01 5c formule de g")
ok("arcsin" not in lire("md", "C01-guided"), "C01 formule de g absente de l'énoncé")
ok(arrondi(f(dec("0.11")), "0.035") and arrondi(f(dec("0.12")), "0.041"), "C01 5d valeurs")
ok(f(dec("0.11")) < dec("0.04") < f(dec("0.12")), "C01 5d encadrement")
ok((dec("0.11") / 2, dec("0.12") / 2) == (dec("0.055"), dec("0.06")), "C01 5d pourcentages")
for r in (F(1, 2), F(1), F(5), F(7)):
    ok(all(vol(x * r, r) == r**3 * x**2 * (3 - x) / 3 for x in GRILLE), "C01 6a volume")
ok((50 * dec("1.13"), 50 * dec("1.135")) == (dec("56.5"), dec("56.75")), "C01 6b encadrement")
ok(arrondi(50 * alpha, "57") and 2 * 50 == 100, "C01 6b 57 cm")


# ── C02 vrai taux ───────────────────────────────────────────────────────────
def S(v, n=12):
    return sum(v**k for k in range(1, n + 1))


ok(12 * 110 == 1320 and F(1320, 1200) == dec("1.1"), "C02 énoncé : 10 % de plus")
for q in (F(1), F(101, 100), F(3, 2), F(2), F(5, 3)):
    D = [F(1200)]
    for _ in range(12):
        D.append(q * D[-1] - 110)
    ok(D[1] == 1200 * q - 110, "C02 1b D1")
    ok(D[2] == 1200 * q**2 - 110 * q - 110, "C02 1b D2")
    ok(D[3] == 1200 * q**3 - 110 * q**2 - 110 * q - 110, "C02 1b D3")
    ok(D[12] == 1200 * q**12 - 110 * sum(q**k for k in range(12)), "C02 1c D12")
    ok(D[12] / q**12 == 1200 - 110 * S(1 / q), "C02 1c division par q^12")
    ok((1 / q) ** 7 * q**7 == 1, "C02 1d valeur 1")
ok(F(1200, 110) == F(120, 11) and arrondi(F(120, 11), "10.91"), "C02 1c 120/11")
for v in (F(0), F(1, 3), F(9, 10), F(1)):
    derivee = sum(k * v ** (k - 1) for k in range(1, 13))
    ok(abs((S(v + eps) - S(v - eps)) / (2 * eps) - derivee) < F(1, 10**8) and derivee >= 1, "C02 2a dérivée")
ok(S(F(0)) == 0 < F(120, 11) < S(F(1)) == 12, "C02 2b valeur intermédiaire")
ok(all(1 / v - 1 == q - 1 for q in (F(5, 4), F(101, 100)) for v in (1 / q,)), "C02 2c t = 1/v - 1")
ok(1 / F(9, 10) - 1 > 1 / F(99, 100) - 1, "C02 2c sens")
ok(arrondi(S(dec("0.9")), "6.458"), "C02 3a S(0.9)")

trous = blocs("md", "C02-guided", "python")[0]
complet = blocs("sol", "C02-guided", "python")[0]
ok(trous.count("...") == 2, "C02 3b deux lignes à compléter")
rempli = trous.replace("...", "a = c", 1).replace("...", "b = c", 1)
ok(rempli == complet, "C02 3b programme complété = énoncé + deux lignes")
espace, sortie = lancer(complet)
a, b = espace["a"], espace["b"]
ok(espace["i"] == 17 and sortie.split()[0] == "17", "C02 3c 17 étapes")
ok(arrondi(0.1 / 2**16 * 1e6, "1.5") and arrondi(0.1 / 2**17 * 1e7, "7.6"), "C02 3c amplitudes")
ok(0.1 / 2**17 < 1e-6 < 0.1 / 2**16, "C02 3c arrêt")
ok(arrondi(a, "0.98524399") and arrondi(b, "0.98524475"), "C02 3d bornes")
ok(S(F(98524, 10**5)) < F(120, 11) < S(F(98525, 10**5)), "C02 3d encadrement de alpha")
ok(dec("0.01497") < 1 / dec("0.98525") - 1 and 1 / dec("0.98524") - 1 < dec("0.01499"), "C02 3d encadrement de t")
ok(arrondi(100 * (1 / a - 1), "1.50") and arrondi(100 * (1 / b - 1), "1.50"), "C02 3d 1.50 %")
ok(all(arrondi(1 / x**12 - 1, "0.1953") for x in (a, b)), "C02 4b T = 0.1953")
ok(all(arrondi(100 * (1 / x**12 - 1), "19.5") for x in (a, b)), "C02 4b 19.5 %")

t = 1 / racine(lambda v: S(v) - 120 / 11, 0.5, 1.0) - 1
D = [1200.0]
for _ in range(12):
    D.append(D[-1] * (1 + t) - 110)
ok(abs(D[12]) < 1e-6, "C02 dette nulle après la 12e mensualité")
ok(isclose(sum(D[:12]), 120 / t, rel_tol=1e-9), "C02 4c somme des dettes")
ok(arrondi(t, "0.014977") and arrondi(10 / t, "668") and arrondi(sum(D[:12]) / 12, "668"), "C02 4d 668 euros")
ok(120 / 668 > 0.17, "C02 4d bien plus que 10 %")


def p(v):
    return S(v, 3)


ok(400 - 108 == 292 and F(8, 400) == dec("0.02"), "C02 5a 292 euros, 2 % de frais")
for q in (F(1), F(3, 2), F(2)):
    ok(((292 * q - 100) * q - 100) * q - 100 == 292 * q**3 - 100 * (q**2 + q + 1), "C02 5a dette après 3")
    ok((292 * q**3 - 100 * (q**2 + q + 1)) / q**3 == 292 - 100 * p(1 / q), "C02 5a division par q^3")
ok(p(F(0)) == 0 < dec("2.92") < p(F(1)) == 3, "C02 5b valeur intermédiaire")
for v in (F(0), F(1, 2), F(1)):
    ok(abs((p(v + eps) - p(v - eps)) / (2 * eps) - (1 + 2 * v + 3 * v**2)) < F(1, 10**10), "C02 5b dérivée")
for x, y in (
    ("0.98", "2.8816"),
    ("0.99", "2.9404"),
    ("0.986", "2.9168"),
    ("0.987", "2.9227"),
    ("0.9865", "2.91973"),
    ("0.9866", "2.92032"),
):
    ok(arrondi(p(dec(x)), y), f"C02 5c f({x})")
for x, y in (("0.98", "0.99"), ("0.986", "0.987"), ("0.9865", "0.9866")):
    ok(p(dec(x)) < dec("2.92") < p(dec(y)), "C02 5c encadrement")
t1, t2 = 1 / dec("0.9866") - 1, 1 / dec("0.9865") - 1
ok(arrondi(t1, "0.01358") and arrondi(t2, "0.01368"), "C02 5d bornes de t")
ok(dec("0.0135") < t1 < t2 < dec("0.0137"), "C02 5d 1.35 % à 1.37 %")
T1, T2 = (1 + t1) ** 12 - 1, (1 + t2) ** 12 - 1
ok(arrondi(T1, "0.1757") and arrondi(T2, "0.1772"), "C02 5d bornes de T")
ok(dec("0.175") < T1 < T2 < dec("0.178"), "C02 5d 17.5 % à 17.8 %")

# Autonome : formule générale, condition nm > M, programme.
for q, M, m, n in ((F(3, 2), 7, 2, 5), (F(11, 10), 100, 30, 4), (F(2), 5, 3, 1)):
    D = [F(M)]
    for _ in range(n):
        D.append(q * D[-1] - m)
    ok(D[1] == M * q - m, "C02 A1 D1")
    ok(n < 2 or D[2] == M * q**2 - m * q - m, "C02 A1 D2")
    ok(n < 3 or D[3] == M * q**3 - m * q**2 - m * q - m, "C02 A1 D3")
    ok(D[n] == M * q**n - m * sum(q**k for k in range(n)), "C02 A1 Dn")
    ok(D[n] / q**n == M - m * S(1 / q, n), "C02 A1 division par q^n")
for M, m, n in ((1200, 110, 12), (100, 30, 3), (90, 30, 3), (50, 60, 1), (50, 40, 1)):
    change = [S(v, n) > F(M, m) for v in (F(1, 10**6), 1 - F(1, 10**6))]
    ok((change == [False, True]) == (n * m > M), "C02 A2 condition nm > M")
espace, sortie = lancer(blocs("sol", "C02-autonomous", "python")[0])
ok(len(sortie.strip().splitlines()) == 3, "C02 A3 trois affichages")
for n, m, mois, an in ((6, 220, "2.79", "39.2"), (12, 110, "1.50", "19.5"), (24, 55, "0.78", "9.7")):
    r = espace["taux"](1200, n, m)
    ok(n * m == 1320 and arrondi(100 * r[0], mois) and arrondi(100 * r[1], an), f"C02 A3 {n} mensualités")
r4 = espace["taux"](292, 3, 100)
ok(arrondi(r4[0], "0.01364") and arrondi(r4[1], "0.17649") and arrondi(100 * r4[1], "17.6"), "C02 A4 17.6 %")
ok(espace["taux"](1200, 24, 55)[1] < r4[1] < espace["taux"](1200, 12, 110)[1], "C02 A4 comparaison")

print(f"{faites} assertions vérifiées, 0 échec")
