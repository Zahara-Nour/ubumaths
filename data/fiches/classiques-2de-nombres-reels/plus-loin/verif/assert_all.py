"""Vérification des résultats des corrigés — « Ensembles de nombres · Pour aller plus loin » (seconde).

Une assertion par résultat des corrigés (sol/ et sol-en/), programmes du corrigé exécutés, et
formules identiques entre le français et l'anglais.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-nombres-reels/plus-loin/verif/assert_all.py
"""

import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import gcd
from pathlib import Path

getcontext().prec = 60
ICI = Path(__file__).resolve().parent.parent
R2, R5 = Decimal(2).sqrt(), Decimal(5).sqrt()
PI = Decimal("3.14159265358979323846264338327950288419716939937510")
n = 0


def ok(condition, nom):
    global n
    assert bool(condition), nom
    n += 1


def dec(f):
    return Decimal(f.numerator) / Decimal(f.denominator)


def developper(x, etapes=50):
    """Le procédé de l'énoncé, sur une fraction (exact) ou un Decimal."""
    entiers = []
    for _ in range(etapes):
        e = int(x)
        entiers.append(e)
        if x == e:
            return entiers
        x = 1 / (x - e)
    return entiers


def recomposer(entiers):
    x = F(entiers[-1])
    for e in reversed(entiers[:-1]):
        x = e + 1 / x
    return x


# ------------------------------------------------ énoncé : exemple
ok(F(30, 13) == 2 + F(4, 13) and F(13, 4) == 3 + F(1, 4), "exemple, étapes")
ok(developper(F(30, 13)) == [2, 3, 4], "exemple, procédé")
ok(recomposer([2, 3, 4]) == F(30, 13), "exemple, sens inverse")
ok(round(dec(F(30, 13)), 2) == Decimal("2.31"), "30/13 environ 2.31")
ok(F("1.41") == F(141, 100), "1.41 = 141/100")

# ------------------------------------------------ 1)
ok(F(43, 19) == 2 + F(5, 19) and F(19, 5) == 3 + F(4, 5) and F(5, 4) == 1 + F(1, 4), "1a étapes")
ok(developper(F(43, 19)) == [2, 3, 1, 4], "1a")
ok(2 + 1 / (3 + 1 / (1 + F(1, 4))) == F(43, 19), "1a fraction étagée")
ok(2 + F(1, 2) == F(5, 2) and 1 + F(2, 5) == F(7, 5) == recomposer([1, 2, 2]), "1b")
arret = True
for a in range(1, 121):
    for b in range(1, 121):
        num, den, etapes = a, b, 0
        while True:
            etapes += 1
            q, r = divmod(num, den)
            arret &= F(num, den) == q + F(r, den) and 0 <= r < den
            if r == 0:
                break
            num, den = den, r
        arret &= etapes <= b
ok(arret, "1c-d : dénominateurs décroissants, b étapes au plus")

# ------------------------------------------------ 2)
petit = Decimal(10) ** -50
ok(1 < R2 < 2 and 2 < 1 + R2 < 3, "2a, 2c encadrements")
ok(abs((R2 - 1) * (R2 + 1) - 1) < petit, "2b")
ok(abs(1 / (R2 - 1) - (1 + R2)) < petit and abs((1 + R2 - 2) - (R2 - 1)) < petit, "2c le nombre revient")
ok(developper(R2, 30) == [1] + [2] * 29, "2c développement")

# ------------------------------------------------ 3)
LISTE = [(1, 1)]
for _ in range(11):
    p, q = LISTE[-1]
    LISTE.append((p + 2 * q, p + q))
ok(LISTE[:6] == [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70)], "3c six fractions")
for i, (p, q) in enumerate(LISTE):
    ok(recomposer([1] + [2] * i) == F(p, q), f"3 fraction coupée {i + 1}")
    ok(1 + 1 / (1 + F(p, q)) == F(p + 2 * q, p + q) == 1 + F(q, p + q), f"3b-c règle {i + 1}")
    ok(p * p - 2 * q * q == (-1) ** (i + 1), f"4 valeur {i + 1}")
    ok((dec(F(p, q)) < R2) == (i % 2 == 0), f"4c trop petite, trop grande {i + 1}")
    ok(F(p, q) >= 1 and abs(dec(F(p, q)) - R2) < Decimal(1) / (2 * q * q), f"5b erreur {i + 1}")
    ok(
        abs(abs(dec(F(p, q)) - R2) - 1 / (q * q * (dec(F(p, q)) + R2))) < petit,
        f"5b formule {i + 1}",
    )
ok(41 + 2 * 29 == 99 and 41 + 29 == 70, "3c exemple")

# ------------------------------------------------ 4)
ok((9 - 8, 49 - 50, 289 - 288) == (3**2 - 2 * 2**2, 7**2 - 2 * 5**2, 17**2 - 2 * 12**2), "4a")
ok(
    all(
        (p + 2 * q) ** 2 == p * p + 4 * p * q + 4 * q * q
        and 2 * (p + q) ** 2 == 2 * p * p + 4 * p * q + 2 * q * q
        and (p + 2 * q) ** 2 - 2 * (p + q) ** 2 == -(p * p - 2 * q * q)
        for p in range(-5, 6)
        for q in range(-5, 6)
    ),
    "4b identité",
)

# ------------------------------------------------ 5)
e99, e141 = dec(F(99, 70)) - R2, R2 - Decimal("1.41")
ok(2 * 70**2 == 9800 and 0 < e99 < Decimal(1) / 9800, "5c garantie")
ok(round(Decimal(1) / 9800, 4) == Decimal("0.0001"), "5c 1/9800")
ok(round(e99, 5) == Decimal("0.00007") and round(e141, 4) == Decimal("0.0042"), "5c erreurs")
ok(round(e141 / e99) == 58, "5c 58 fois")
ok(F(297, 210) == F(99, 70) and gcd(99, 70) == 1 and 70 == 2 * 5 * 7, "5d A4")


# ------------------------------------------------ 6) programmes des corrigés, exécutés
def programme(fichier):
    blocs = re.findall(r"^ *```python\n(.*?)^ *```", (ICI / fichier).read_text(), re.S | re.M)
    ok(len(blocs) == 1, f"{fichier} : un programme")
    return textwrap.dedent(blocs[0])


for sol, enonce, nom in (
    ("sol/P01-guided.md", "md/P01-guided.md", "approche"),
    ("sol-en/P01-guided.md", "en/P01-guided.md", "approximate"),
):
    code = programme(sol)
    espace = {}
    exec(code, espace)
    ok(espace[nom](10 ** (-6)) == (1393, 985), f"6b {nom}")
    ok(espace[nom](1) == (1, 1) and espace[nom](0.0002) == (99, 70), f"6 {nom}, autres seuils")
    trous = programme(enonce).splitlines()
    ok(len(trous) == len(code.splitlines()), f"6a {nom} : même nombre de lignes")
    for t, c in zip(trous, code.splitlines()):
        debut, trou, fin = t.partition(".........")
        ok(c.startswith(debut) and c.endswith(fin) and (trou or c == t), f"6a {nom} : {t}")
ok(LISTE[7] == (577, 408) and LISTE[8] == (1393, 985), "6c précédente")
e577 = dec(F(577, 408)) - R2
ok(round(e577 * 10**6, 1) == Decimal("2.1") and e577 > Decimal(10) ** -6, "6c erreur")
ok(abs(dec(F(1393, 985)) - R2) < Decimal(10) ** -6, "6b erreur")

# ------------------------------------------------ autonome 3) √5
ok(2 < R5 < 3 and 4 < 2 + R5 < 5, "A3 encadrements")
ok(abs((R5 - 2) * (R5 + 2) - 1) < petit, "A3 produit")
ok(developper(R5, 20) == [2] + [4] * 19, "A3 développement")
CINQ = [(2, 1)]
for _ in range(3):
    p, q = CINQ[-1]
    ok(2 + 1 / (2 + F(p, q)) == F(2 * p + 5 * q, p + 2 * q), "A3 règle")
    CINQ.append((2 * p + 5 * q, p + 2 * q))
ok(CINQ == [(2, 1), (9, 4), (38, 17), (161, 72)], "A3 quatre fractions")
ok([recomposer([2] + [4] * i) for i in range(4)] == [F(*f) for f in CINQ], "A3 coupées")
ok(161**2 == 25921 and 5 * 72**2 == 25920 and dec(F(161, 72)) > R5, "A3 quatrième")

# ------------------------------------------------ autonome 4) π
for valeur in (PI, Decimal("3.14159265")):
    ok(developper(valeur, 4) == [3, 7, 15, 1], "A4 quatre entiers")
    x1 = 1 / (valeur - 3)
    x2 = 1 / (x1 - 7)
    x3 = 1 / (x2 - 15)
    ok(round(x1 - 7, 4) == Decimal("0.0625"), "A4 reste 2")
    ok(round(x2 - 15, 3) == Decimal("0.997"), "A4 reste 3")
    ok(round(x3 - 1, 3) == Decimal("0.003"), "A4 reste 4")
ok(
    [recomposer([3, 7, 15, 1][:k]) for k in (1, 2, 3, 4)] == [3, F(22, 7), F(333, 106), F(355, 113)],
    "A4 fractions",
)
ok(7 + F(1, 15) == F(106, 15) and 7 + F(1, 16) == F(113, 16), "A4 intermédiaires")
e355 = dec(F(355, 113)) - PI
ok(round(dec(F(355, 113)), 8) == Decimal("3.14159292"), "A4 355/113")
ok(round(e355, 8) == Decimal("0.00000027") and e355 < Decimal(10) ** -6, "A4 erreur")


# ------------------------------------------------ mêmes formules en français et en anglais
def formules(fichier):
    texte = re.sub(r"```.*?```", "", (ICI / fichier).read_text(), flags=re.S)
    return sorted(re.findall(r"\$\$.+?\$\$|\$.+?\$|~.+?~", texte, re.S))


for fr, en in (("md", "en"), ("sol", "sol-en")):
    for cle in ("P01-guided.md", "P01-autonomous.md"):
        a, b = formules(f"{fr}/{cle}"), formules(f"{en}/{cle}")
        ok(set(a) - set(b) <= {"~0~"} and set(b) - set(a) <= {"~0~", "~n~", "~r~"}, f"{fr}/{en} {cle}")

print(f"{n} assertions vérifiées")
