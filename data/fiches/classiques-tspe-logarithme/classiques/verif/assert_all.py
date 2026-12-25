"""Vérification des résultats des corrigés — « Logarithmes · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres) ; les programmes Python
des corrigés sont extraits des fichiers et exécutés, figures comparées à verif/figures.py.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-logarithme/classiques/verif/assert_all.py
"""

import contextlib
import importlib.util
import io
import json
import math
import re
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

getcontext().prec = 40
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n_ok = 0
ln, e, pi = math.log, math.e, math.pi


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def arr(x, texte, label):
    """x, arrondi au nombre de décimales de `texte`, s'écrit `texte`."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    ok(f"{x:.{d}f}" == texte, f"{label} : {x} écrit {texte}")


def log(x):
    return ln(x) / ln(10)


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


# ── Fichiers : au complet, même numérotation, mêmes formules en FR et EN, interdits, renvois ──
cles = [x["key"] for x in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05", "C06"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-d]\.)", re.M)
INTERDITS = r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\lfloor|\\rfloor|\\sum|\\int|\\sin|\\cos|\\ln [^(]|\\log [^(]|\d\{,\}\d|intérêts continus|continuous(ly)? compound"


def formules(t):
    t = re.sub(r"^ *(description|titre|axes|texte)[:(].*$", "", t, flags=re.M)
    t = t.replace("~x~-coordinates", "").replace("~x~-axis", "").replace("~y~-axis", "")
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout")
    premier = sum(x[0] != " " for x in nums[0])
    ok(premier <= 6 if nom.endswith("guided") else 2 <= premier <= 4, f"{nom} : nombre de questions")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(formules(lire(fr, nom))), sorted(formules(lire(en, nom)))
        ok(a == b, f"{fr}/{nom} : formules différentes {set(a) ^ set(b)}")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(INTERDITS, t), f"{d}/{nom} : {re.search(INTERDITS, t)}")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"questions? (\d)\)(?: ([a-d])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")
    if "\\log" in lire("md", nom):
        for d in ("md", "en"):
            ok(r"\log(x)=\dfrac{\ln(x)}{\ln(10)}" in lire(d, nom), f"{d}/{nom} : log défini")

spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for nom, blocs in figures.attendus().items():
    trouves = [
        "\n".join(ligne.removeprefix(m[1]) for ligne in m[0].split("\n"))
        for m in figures.MOTIF.finditer((DIR / f"{nom}.md").read_text())
    ]
    ok(trouves == blocs, f"{nom} : figures calculées")


def programme(dossier, nom, suite=""):
    """Exécute le programme du corrigé (avec `suite` ajoutée) et rend ce qu'il affiche."""
    blocs = re.findall(r"^( *)```python\n(.*?)^ *```", lire(dossier, nom), re.S | re.M)
    ok(len(blocs) == 1, f"{dossier}/{nom} : un programme")
    marge, code = blocs[0]
    code = "\n".join(ligne.removeprefix(marge) for ligne in code.split("\n"))
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code + suite, {})
    return sortie.getvalue().strip()


def trous(nom, dossiers=("md", "sol")):
    """Le programme à compléter est celui du corrigé, aux trous près."""
    a, b = (re.search(r"```python\n(.*?)```", lire(d, nom), re.S)[1].split("\n") for d in dossiers)
    ok(len(a) == len(b), f"{nom} : mêmes lignes")
    for x, y in zip(a, b):
        ok(re.fullmatch(re.escape(x).replace(re.escape("........."), ".+"), y), f"{nom} : {x} / {y}")


# ── C01 échelles ────────────────────────────────────────────────────────────
for a, b in ((2, 3), (0.5, 40), (7, 0.01)):
    ok(math.isclose(log(a * b), log(a) + log(b)) and math.isclose(log(a / b), log(a) - log(b)), "C01 log(ab), log(a/b)")
    ok(math.isclose(log(10 * a), 1 + log(a)), "C01 log(10x)")
for y in (-7, 0.3, 4.5):
    ok(math.isclose(log(math.exp(y * ln(10))), y) and math.isclose(math.exp(y * ln(10)), 10**y), "C01 log(10^y)")
ok(F(1, 100) / F(1, 10**12) == 10**10 and math.isclose(10 * log(10**10), 100), "C01 concert 100 dB")
arr(10 * log(2), "3.01", "C01 doubler")
arr(80 + 10 * log(2), "83", "C01 deux machines")
ok((160 - 80) / 10 == 8, "C01 160 dB : 10^8 machines")
ok(math.isclose(60 + 10 * log(100), 80), "C01 100 voix")
ok(math.isclose(10 * log(1000), 30), "C01 bouchon")
ok(math.isclose(80 + 10 * log(10), 90), "C01 10 machines")
ok(F(48, 10) + F(15, 10) * 6 == F(138, 10), "C01 M = 6")
arr(10**13.8 / 1e13, "6.3", "C01 énergie")
arr(10**1.5, "31.6", "C01 magnitude + 1")
ok(F(15, 10) * 2 == 3 and F(15, 10) * 3 == F(9, 2), "C01 magnitudes + 2 et + 3")
arr(10**4.5, "31623", "C01 magnitude 9 contre 6")
ok(round(10**4.5, -2) == 31600, "C01 31 600")
ok(F(1, 10**2) / F(1, 10**7) == 10**5, "C01 pH 2 contre 7")
c = (F(1, 1000) + F(1, 100000)) / 2
ok(c == F(505, 10**6), "C01 mélange c")
arr(-log(float(c)), "3.30", "C01 mélange pH")
arr(10**0.1, "1.26", "C01 océans")

# ── C02 gamme tempérée ──────────────────────────────────────────────────────
q = math.exp(ln(2) / 12)
ok(math.isclose(q**12, 2), "C02 q^12")
arr(q, "1.0595", "C02 q")
arr(440 * q**3, "523.25", "C02 do")
arr(440 * q**7, "659.26", "C02 mi")
ok(math.isclose(440 / q**12, 220), "C02 la grave")
arr(12 * ln(3 / 2) / ln(2), "7.020", "C02 quinte")
arr(12 * ln(5 / 4) / ln(2), "3.863", "C02 tierce")
arr(q**7, "1.4983", "C02 q^7")
arr(q**4, "1.2599", "C02 q^4")
arr(4 - 12 * ln(5 / 4) / ln(2), "0.14", "C02 tierce trop haute")
ok(4 - 12 * ln(5 / 4) / ln(2) < 0.14, "C02 « presque » 0.14")
ok(F(3, 2) ** 12 / 2**7 == F(3**12, 2**19) == F(531441, 524288), "C02 comma")
arr(531441 / 524288, "1.0136", "C02 comma approché")
arr(12 / ln(2) * ln(531441 / 524288), "0.235", "C02 comma en demi-tons")
ok(all(F(3, 2) ** a != 2**b for a in range(1, 60) for b in range(60)), "C02 non-fermeture (exemples)")
ok(all(3**a % 2 == 1 for a in range(1, 60)), "C02 3^a impair")
quinte = ln(3 / 2) / ln(2)
arr(quinte, "0.58496", "C02 log2(3/2)")
for N, k, ecart in ((5, 3, "0.180"), (7, 4, "0.162"), (12, 7, "0.020"), (19, 11, "0.072")):
    ok(round(N * quinte) == k, f"C02 k pour N = {N}")
    arr(12 * abs(k / N - quinte), ecart, f"C02 écart N = {N}")
for d, nom in (("sol", "C02-guided"), ("sol-en", "C02-guided"), ("sol", "C02-autonomous"), ("sol-en", "C02-autonomous")):
    lignes = [tuple(x.split()) for x in programme(d, nom).split("\n")]
    table = re.findall(r"^ *\| \$(\d+)\$ \| \$(\d+)\$ \| \$([\d.]+)\$ \|$", lire(d, nom), re.M)
    ok(len(lignes) == 9 and lignes == table, f"C02 programme de {d}/{nom} : {lignes}")
trous("C02-guided")
ok(7.5 < 0.1624 / 0.0196 < 8.5, "C02 huit fois plus petit")
dist = [65 * (1 - 2 ** (-n / 12)) for n in range(25)]
for n, t in ((1, "3.65"), (5, "16.31"), (7, "21.62"), (12, "32.5")):
    arr(dist[n], t, f"C02 frette {n}")
ecarts = [dist[n + 1] - dist[n] for n in range(24)]
ok(all(math.isclose(ecarts[n + 1] / ecarts[n], 1 / q) for n in range(23)), "C02 suite géométrique")
arr(1 / q, "0.944", "C02 raison")
ok(math.isclose(ecarts[0], dist[1]), "C02 premier terme")

# ── C03 règle à calcul ──────────────────────────────────────────────────────


def p(x):
    return 25 * log(x)


ok(p(1) == 0 and math.isclose(p(10), 25), "C03 p(1), p(10)")
arr(p(2), "7.526", "C03 p(2)")
arr(p(3), "11.928", "C03 p(3)")
p2, p3 = 7.526, 11.928  # valeurs données : elles suffisent pour les centièmes
for x, v, t in ((4, 2 * p2, "15.05"), (5, 25 - p2, "17.47"), (6, p2 + p3, "19.45"), (8, 3 * p2, "22.58"), (9, 2 * p3, "23.86")):
    arr(v, t, f"C03 p({x}) déduit")
    arr(p(x), t, f"C03 p({x}) exact")
arr(p(7), "21.13", "C03 p(7)")
for x in (1, 2.5, 9):
    h = 1e-6
    ok(math.isclose((p(x + h) - p(x - h)) / (2 * h), 25 / (x * ln(10)), rel_tol=1e-7), "C03 p'")
ok(all(math.isclose(p(k + 1) - p(k), 25 * log(1 + 1 / k)) for k in range(1, 10)), "C03 écart des traits")
ok(all(p(k + 2) - p(k + 1) < p(k + 1) - p(k) for k in range(1, 9)), "C03 traits serrés")
ok(math.isclose(p(3) + p(2), p(6)), "C03 3 × 2")
ok(p(4) + p(5) > 25 and math.isclose(p(4) - 25 + p(5), p(2)), "C03 4 × 5")
ok(math.isclose(p(8) - p(5), p(1.6)) and F(8, 5) == F(16, 10), "C03 8 ÷ 5")
ok(all(math.isclose(12.5 * log(x * x), p(x), abs_tol=1e-12) for x in (1, 2, 7, 10)), "C03 carrés")
arr(math.sqrt(50), "7.07", "C03 √50")
ok(F(1, 100) / 25 == F(4, 10000), "C03 0.0004")
arr(10**0.0004 - 1, "0.00092", "C03 erreur relative")
arr(100 * (10**0.0004 - 1), "0.09", "C03 0.09 %")
for x, t in ((2, "0.0018"), (9, "0.0083")):
    arr(x * (10**0.0004 - 1), t, f"C03 erreur près de {x}")
    arr(x * 0.00092, t, f"C03 erreur près de {x}, depuis l'arrondi")

# ── C04 nombre premier géant ────────────────────────────────────────────────
P = 136279841
L2, L9 = Decimal(2).ln() / Decimal(10).ln(), Decimal(9).ln() / Decimal(10).ln()
ok(all(10 ** (len(str(a)) - 1) <= a < 10 ** len(str(a)) for a in (1, 9, 10, 99, 100, 2**100)), "C04 encadrement")
arr(100 * log(2), "30.103", "C04 100 log 2")
ok(len(str(2**100)) == 31 == int(100 * L2) + 1, "C04 2^100")
for d in ("sol", "sol-en"):
    ok(programme(d, "C04-guided", "\nprint(nb_chiffres(2**100), nb_chiffres(9), nb_chiffres(10))") == "31 1 2", "C04 programme")
trous("C04-guided")
ok(all(len(str(2**m)) == len(str(2**m - 1)) and 2**m % 5 for m in range(1, 400)), "C04 2^m et 2^m − 1")
donne = Decimal("0.30102999566")
ok(abs(L2 - donne) < Decimal(10) ** -11 and P * abs(L2 - donne) < Decimal("0.002"), "C04 précision")
arr(P * donne, "41024319.945", "C04 p log 2 (valeur donnée)")
arr(P * L2, "41024319.945", "C04 p log 2")
ok(int(P * L2) + 1 == 41024320, "C04 nombre de chiffres")
arr(41024320 / 3000, "13674.8", "C04 pages")
ok(math.ceil(F(41024320, 3000)) == 13675, "C04 13 675 pages")
arr(P * Decimal("0.301"), "41020232.1", "C04 avec 0.301")
ok(41024320 - 41020233 == 4087, "C04 écart")
arr(L2 - Decimal("0.301"), "0.00003", "C04 erreur sur log 2")
s = P * L2 - 41024319
arr(s, "0.945", "C04 s")
arr(Decimal(10) ** s, "8.8", "C04 10^s")
ok(8 < 10**0.945 < 9, "C04 premier chiffre")
ok(P == 4 * 34069960 + 1 and pow(2, P, 10) == 2 and (pow(2, P, 10) - 1) % 10 == 1, "C04 dernier chiffre")
ok([2**k % 10 for k in range(1, 6)] == [2, 4, 8, 6, 2], "C04 cycle")
arr(99999999 / L2, "332192806.2", "C04 prix")
arr(99999999 / donne, "332192806.2", "C04 prix (valeur donnée)")
ok(int(332192807 * L2) + 1 == 10**8 and int(332192806 * L2) + 1 == 10**8 - 1, "C04 m = 332 192 807")
ok(9**9 == 387420489 and abs(L9 - Decimal("0.95424250944")) < Decimal(10) ** -11, "C04 9^9, log 9")
arr(9**9 * Decimal("0.95424250944"), "369693099.6", "C04 log du géant")
ok(int(9**9 * L9) + 1 == 369693100 and round(369693100 / 41024320) == 9, "C04 géant")

# ── C05 loi de Benford ──────────────────────────────────────────────────────
loi = [log(1 + 1 / d) for d in range(1, 10)]
ok(all(x > 0 for x in loi) and math.isclose(sum(loi), 1), "C05 loi")
ok(math.prod(F(d + 1, d) for d in range(1, 10)) == 10, "C05 télescopage exact")
textes = "0.301 0.176 0.125 0.097 0.079 0.067 0.058 0.051 0.046".split()
for d, t in enumerate(textes, 1):
    arr(loi[d - 1], t, f"C05 p({d})")
for dossier in ("sol", "sol-en"):
    t = lire(dossier, "C05-guided")
    ok(re.findall(r"\| \$\d\$ \| \$(0\.\d+)\$ \|", t) == textes, "C05 tableau")
    barres = re.findall(r"^ *(\d) = ([\d.]+) %$", t, re.M)
    ok([(int(a), b) for a, b in barres] == [(d, f"{100 * loi[d - 1]:.1f}") for d in range(1, 10)], "C05 diagramme")
arr(ln(2) / ln(1.05), "14.2", "C05 chiffre 1")
arr(ln(10 / 9) / ln(1.05), "2.2", "C05 chiffre 9")
arr(ln(10) / ln(1.05), "47.2", "C05 de 1 000 à 10 000")
for taux in (1.05, 1.02, 1.3):
    ok(all(math.isclose(ln(1 + 1 / d) / ln(taux) / (ln(10) / ln(taux)), loi[d - 1]) for d in range(1, 10)), "C05 part")
puissances = [str(2**k) for k in range(1000)]
ok(len(puissances[-1]) == 301, "C05 2^999")
for n in range(1, 302):
    memes = [x for x in puissances if len(x) == n]
    ok([x[0] == "1" for x in memes] == [True] + [False] * (len(memes) - 1), f"C05 {n} chiffres")
compte = [sum(x[0] == str(d) for x in puissances) for d in range(10)]
ok(compte == [0, 301, 176, 125, 97, 79, 69, 56, 52, 45] and sum(compte) == 1000, "C05 comptage")
for d in ("sol", "sol-en"):
    ok(programme(d, "C05-guided") == str(compte) and f"`{compte}`" in lire(d, "C05-guided"), "C05 programme")
trous("C05-guided")
prevu = [round(1000 * x) for x in loi]
ok(prevu == [301, 176, 125, 97, 79, 67, 58, 51, 46] and sum(prevu) == 1000, "C05 effectifs prévus")
ok(max(abs(a - b) for a, b in zip(compte[1:], prevu)) == 2, "C05 écarts d'au plus 2")
releve = [120, 95, 100, 90, 175, 160, 140, 65, 55]
ok(sum(releve) == 1000 and sum(releve[4:7]) == 475 and sum(prevu[4:7]) == 204, "C05 comptabilité")
for d in ("md", "en"):
    ok([int(x) for x in re.findall(r"^ *\| \$\d\$ \| \$(\d+)\$ \|$", lire(d, "C05-guided"), re.M)] == releve, "C05 relevé")
for d in ("sol", "sol-en"):
    lignes = re.findall(r"^ *\| \$\d\$ \| \$(\d+)\$ \| \$(\d+)\$ \|$", lire(d, "C05-guided"), re.M)
    ok([(int(a), int(b)) for a, b in lignes] == list(zip(releve, prevu)), "C05 relevé et prévu")

# ── C06 a^b = b^a ───────────────────────────────────────────────────────────


def f(x):
    return ln(x) / x


for x in (0.2, 1, 2, e, 5, 50):
    h = 1e-6 * x
    ok(abs((f(x + h) - f(x - h)) / (2 * h) - (1 - ln(x)) / x**2) < 1e-6 / x, "C06 f'")
ok(f(1e-9) < -1e9 and 0 < f(1e12) < 1e-10, "C06 limites")
grille = [k / 100 for k in range(1, 2000)]
ok(all((f(a) < f(b)) if b <= e else (f(a) > f(b)) if a >= e else True for a, b in zip(grille, grille[1:])), "C06 variations")
ok(math.isclose(f(e), 1 / e) and all(f(x) < 1 / e for x in grille), "C06 maximum")
for a in range(1, 12):
    for b in range(1, 12):
        ok((a**b > b**a) == (f(a) > f(b) + 1e-15), f"C06 équivalence {a}, {b}")
ok(f(e) > f(pi), "C06 e^π > π^e")
arr(e**pi, "23.14", "C06 e^π")
arr(pi**e, "22.46", "C06 π^e")
ok(all(x**e < e**x for x in grille), "C06 x^e < e^x")
ok(2026**2027 > 2027**2026, "C06 2026 et 2027 (entiers exacts)")
arr(e, "2.72", "C06 e")
ok([(a, b) for a in range(1, 80) for b in range(a + 1, 80) if a**b == b**a] == [(2, 4)], "C06 unique couple")
ok(2**4 == 4**2 == 16 and math.isclose(f(4), f(2)), "C06 f(4) = f(2)")
ok(max(range(1, 200), key=f) == 3 and 2**3 < 3**2, "C06 plus grand n^(1/n)")
arr(3 ** (1 / 3), "1.442", "C06 racine cubique de 3")


def solutions(k):
    """Changements de signe de f − k sur une grille fine, de 10^-3 à 10^6."""
    xs = [10 ** (j / 1000) for j in range(-3000, 6001)]
    return sum((f(a) - k) * (f(b) - k) < 0 for a, b in zip(xs, xs[1:]))


ok([solutions(k) for k in (-2, -1e-9, 0.01, 0.2, 0.36, 0.37, 1)] == [1, 1, 2, 2, 2, 0, 0], "C06 nombre de solutions")

print(f"OK — {n_ok} assertions")
