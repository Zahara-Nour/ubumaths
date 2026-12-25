"""Vérification des résultats des corrigés — « Indicateurs · Grands classiques » (2de, statistiques).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Toute égalité, comparaison ou
approximation purement numérique écrite dans une formule est recalculée ; « ≈ » est contrôlé à la précision affichée.
Les identités littérales sont lues dans les corrigés et testées en valeurs exactes. Les données d'Anscombe et le programme
sont LUS dans les .md. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-statistiques/classiques/verif/assert_all.py
"""

import json
import re
import textwrap
from fractions import Fraction as F
from math import isclose, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    return [
        textwrap.dedent(b)
        for b in re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


def sans_code(texte):
    return re.sub(r"```.*?```", "", texte, flags=re.S)


def brutes(texte):
    texte = sans_code(texte)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


def tableaux(dossier, nom):
    """Lignes numériques des tableaux, dans l'ordre."""
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[valeur(v) for v in re.findall(r"\$([^$]+)\$", x)] for x in lignes]
    return [[v for v in c if v is not None] for c in cellules if any(v is not None for v in c)]


# ── Lecture d'une formule (LaTeX ou notation maison) en valeur exacte ───────────
def en_python(e, lettres=""):
    e = e.replace("&", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "")
    e = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", e)
    while (g := re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)) != e:
        e = g
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace("^", "**").replace(" ", "")
    if not e or not re.fullmatch(rf"[\d.+\-*/(){lettres}]+", e):
        return None
    e = re.sub(r"(?<=[\d)a-zA-Z])(?=[a-zA-Z(])", "*", e)
    # Constantes exactes ; un exposant reste un entier.
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    return e


def valeur(e, **v):
    p = en_python(e, "".join(v))
    return None if p is None else eval(p, {"F": F, **{k: F(x) for k, x in v.items()}})


def precision(e):
    m = re.fullmatch(r"-?\d+(?:\.(\d+))?", e.replace(r"\,", "").strip())
    return None if m is None else F(1, 2 * 10 ** len(m[1] or ""))


REL = r"(\\approx|\\geqslant|\\leqslant|<=|>=|=|<|>)"


def lignes_calcul(brute):
    brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
    return re.sub(r"\\\\\s*&", " ", brute).split("\\\\")


def ecrit(cle, *morceaux, versions=("guided", "autonomous")):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def identites(cle, versions, motif, echantillon, attendu):
    """Les chaînes d'égalités littérales qui contiennent `motif` sont vraies pour tout l'échantillon."""
    lettres = "".join(echantillon[0])
    for d in ("sol", "sol-en"):
        for v in versions:
            vues = 0
            for brute in brutes(lire(d, f"{cle}-{v}")):
                for ligne in lignes_calcul(brute):
                    if motif not in ligne:
                        continue
                    membres = [m for m in ligne.split("=") if en_python(m, lettres) is not None]
                    if len(membres) < 2:
                        continue
                    for s in echantillon:
                        ok(len({valeur(m, **s) for m in membres}) == 1, f"{d}/{cle}-{v} : {ligne} en {s}")
                    vues += 1
            ok(vues == attendu, f"{d}/{cle}-{v} : {vues} identités « {motif} » lues, {attendu} attendues")


# ── Fichiers : FR et EN au complet, mêmes formules, tableaux, blocs, numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : C01 à C05")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
ok((DIR / "generic.txt").read_text() == "C01: m\nC02: f,S\n", "fonctions déclarées : m (C01), f et S (C02)")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


BLOCS = ("courbe", "figure", "line", "variation", "python")
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        for langue in BLOCS:
            x, y = ([re.sub(r"^description:.*$", "", z, flags=re.M) for z in blocs(d, nom, langue)] for d in (fr, en))
            ok(x == y, f"{nom} blocs {langue} {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q <= 6 if nom.endswith("guided") else q == 4, f"{nom} nombre de questions")
    for d in ("md", "sol", "en", "sol-en"):
        t = lire(d, nom)
        ok(not re.search(r"[Vv]ariance|corrélation|correlation|moindres carrés|least squares", t), f"{d}/{nom} : hors programme")
        prose = re.sub(r"\$[^$]*\$|~[^~\n]*~|`[^`\n]*`", "", sans_code(t))
        ok("[" not in prose and "]" not in prose, f"{d}/{nom} : pas de crochet dans le texte")
        ok(not re.search(r"\d,\d", sans_code(t)), f"{d}/{nom} : pas de virgule décimale")
        ok(all(len(x) <= 45 for b in blocs(d, nom, "python") for x in b.splitlines()), f"{d}/{nom} lignes Python courtes")
    for d in ("md", "en"):
        ok(not blocs(d, nom, "courbe") and not blocs(d, nom, "variation"), f"{d}/{nom} : l'énoncé ne trace pas la réponse")

# ── Relations purement numériques : toutes recalculées en valeur exacte ─────────
relues = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        for brute in brutes(lire(d, nom)):
            for ligne in lignes_calcul(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y, op = valeur(m[i - 1]), valeur(m[i + 1]), m[i]
                    if x is None or y is None:
                        continue
                    if op == r"\approx":
                        p = precision(m[i + 1])
                        vrai = p is not None and abs(x - y) <= p
                    else:
                        vrai = {"=": x == y, "<": x < y, ">": x > y, "<=": x <= y, ">=": x >= y,
                                r"\leqslant": x <= y, r"\geqslant": x >= y}[op]
                    ok(vrai, f"{d}/{nom} : {m[i - 1]} {op} {m[i + 1]}")
                    relues += 1
ok(relues >= 400, f"relations relues : {relues} (garde contre un repérage cassé)")

DEUX = ("guided", "autonomous")
G, A = ("guided",), ("autonomous",)
D = F


# ── Indicateurs, avec les définitions du programme (valeurs exactes) ────────────
def moyenne(s):
    return sum(map(F, s)) / len(s)


def mediane(s):
    s, n = sorted(map(F, s)), len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def quartile(s, k):
    s = sorted(map(F, s))
    return next(v for v in s if 4 * sum(w <= v for w in s) >= k * len(s))


def carres(s):
    return sum((F(v) - moyenne(s)) ** 2 for v in s)


def ecart2(s):
    """Carré de l'écart type : moyenne des carrés des écarts (division par l'effectif)."""
    return carres(s) / len(s)


def et(s):
    return sqrt(ecart2(s))


# ── C01 café ────────────────────────────────────────────────────────────────────
neuf = [1200, 1500, 1600, 1800, 2000, 2100, 2300, 2500, 3000]
dix = [*neuf, 10_000_000]
for d in ("md", "en"):
    for v in DEUX:
        lue = next(x for x in lire(d, f"C01-{v}").splitlines() if x.startswith("$1\\,200$"))
        ok([valeur(x) for x in re.findall(r"\$([^$]+)\$", lue)] == neuf, f"{d}/C01-{v} : données")
ok(sum(neuf) == 18000 and moyenne(neuf) == mediane(neuf) == 2000, "C01 avant : moyenne et médiane 2 000")
ok(sum(dix) == 10018000 and moyenne(dix) == 1001800, "C01 après : moyenne 1 001 800")
ok(mediane(dix) == 2050, "C01 après : médiane 2 050")
ok(sum(v > moyenne(neuf) for v in neuf) == 4 and sum(v > moyenne(dix) for v in dix) == 1, "C01 4 sur 9, puis 1 sur 10")
ok((quartile(neuf, 1), quartile(neuf, 3)) == (1600, 2300), "C01 quartiles avant, écart 700")
ok((quartile(dix, 1), quartile(dix, 3)) == (1600, 2500), "C01 quartiles après, écart 900")
ok(sorted(neuf)[2] == 1600 and sorted(neuf)[6] == 2300 and sorted(dix)[7] == 2500, "C01 rangs des quartiles")
ok(round(et(neuf)) == 521, "C01 écart type avant ≈ 521")
ok(round(et(dix), -2) == 2999400, "C01 écart type après ≈ 2 999 400")
m1 = lambda x: moyenne([*neuf, x])
med = lambda x: mediane([*neuf, x])
xs = [*range(0, 4001, 25), 12000, 10**6]
ok(all(m1(x) == F(x, 10) + 1800 for x in xs), "C01 m(x) = 0.1x + 1 800")
ok(m1(4000) == 2200 and m1(12000) == 3000 and m1(2000) == 2000, "C01 m(4 000), m(12 000), m(2 000)")
ok(all(m1(x + 10) - m1(x) == 1 for x in xs), "C01 10 € de plus : 1 € de moyenne en plus")
ok(all((m1(x) > K) == (x > 10 * K - 18000) for x in xs for K in (1500, 1800, 2500, 50000)), "C01 m(x) > K")
ok([med(x) for x in (1000, 1900, 3000)] == [1900, 1950, 2050], "C01 trois médianes")
for x in xs:
    cas = 1900 if x <= 1800 else F(2000 + x, 2) if x <= 2100 else 2050
    ok(med(x) == cas and 1900 <= med(x) <= 2050, f"C01 médiane pour x={x}")
identites("C01", DEUX, r"\dfrac{18\,000+x}{10}", [{"x": x} for x in (0, 7, 2000)], 1)
for n in (2, 5, 10, 37):
    s = [(k * k) % 11 for k in range(n)]
    ok(any(v >= moyenne(s) for v in s), f"C01 une valeur au moins n'est pas sous la moyenne (N={n})")
ok(sum(v < moyenne(dix) for v in dix) == 9, "C01 9 clients sur 10 sous la moyenne")
sal = [1800] * 8 + [3600, 12000]
ok(sum(sal) == 30000 and moyenne(sal) == 3000 and mediane(sal) == 1800, "C01 salaires : 3 000 et 1 800")
double = [*sal[:-1], 24000]
ok(sum(double) == 42000 and moyenne(double) == 4200 and mediane(double) == 1800, "C01 le plus haut salaire double")
ok(moyenne(double) / moyenne(sal) - 1 == D("0.4"), "C01 +40 %")
plus = [v + 100 for v in sal]
ok((moyenne(plus), mediane(plus)) == (3100, 1900) and ecart2(plus) == ecart2(sal), "C01 +100 € : écart type inchangé")
pct = [v * D("1.05") for v in sal]
ok((moyenne(pct), mediane(pct)) == (3150, 1890), "C01 +5 %")
ok(tableaux("sol", "C01-autonomous") == [[2000, 1001800], [521, 2999400], [2000, 2050], [700, 900]], "C01 tableau")
ecrit("C01", "~521~", "$2\\,999\\,400$", "$1\\,001\\,800$", "$2\\,050$", "2\\,300-1\\,600=700", "2\\,500-1\\,600=900", "$12\\,000$ €")
ecrit("C01", "~4~", "**~1~", "$2\\,200$ €", "$4\\,200$ €", "~40~ %", "$3\\,100$ €", "$3\\,150$ €", "$1\\,890$ €", "x &> 10K-18\\,000", "$x=2\\,000$", versions=G)


# ── Blocs courbe : morceaux relus et recalculés ─────────────────────────────────
def morceaux(texte):
    r = re.findall(r"^\w\(x\) = (\S+) sur \[(\S+) ; (\S+)\]\s+(\w+)", texte, re.M)
    return [(e.replace("*", r"\times "), F(a), F(b), c) for e, a, b, c in r]


for d in ("sol", "sol-en"):
    for v in DEUX:
        c = blocs(d, f"C01-{v}", "courbe")
        ok(len(c) == 1 and len(morceaux(c[0])) == 4, f"{d}/C01-{v} : un graphique, quatre morceaux")
        for e, a, b, coul in morceaux(c[0]):
            vraie = m1 if coul == "bleu" else med
            for k in range(5):
                x = a + (b - a) * F(k, 4)
                ok((valeur(e, x=x) if "x" in e else valeur(e)) == vraie(x), f"{d}/C01-{v} : {e} en {x}")

# ── C02 arrêt de bus ────────────────────────────────────────────────────────────
mais = [1, 2, 4, 9, 14]
dist = lambda x, s: sum(abs(F(x) - a) for a in s)
f2 = lambda x: dist(x, mais)
S2 = lambda x: sum((F(x) - a) ** 2 for a in mais)
grille = [F(k, 4) for k in range(4, 57)]
for d in ("md", "en"):
    for v in DEUX:
        b = blocs(d, f"C02-{v}", "line")
        ok(len(b) == 1 and [int(x) for x in re.findall(r"[A-E]=(\d+)", b[0])] == mais, f"{d}/C02-{v} : route")
ok(moyenne(mais) == 6 and mediane(mais) == 4, "C02 moyenne 6, médiane 4")
ok([f2(x) for x in (6, 4, 5, 3)] == [22, 20, 21, 21], "C02 f(6), f(4), f(5), f(3)")
ok([f2(x) for x in (1, 2, 9, 14)] == [25, 22, 25, 40], "C02 f(1), f(2), f(9), f(14)")
ok([abs(6 - a) for a in mais] == [5, 4, 2, 3, 8] and [abs(4 - a) for a in mais] == [3, 2, 0, 5, 10], "C02 distances")
for x in grille:
    e = 28 - 3 * x if x <= 2 else 24 - x if x <= 4 else 16 + x if x <= 9 else 3 * x - 2
    ok(f2(x) == e, f"C02 expression de f en {x}")
    ok(f2(x) > 20 or x == 4, f"C02 minimum 20 en 4 seulement (x={x})")
    ok(dist(x, [1, 14]) == 13, f"C02 paire A et E en {x}")
    ok(dist(x, [2, 9]) == 7 if 2 <= x <= 9 else dist(x, [2, 9]) > 7, f"C02 paire B et D en {x}")
    ok(S2(x) == 5 * x * x - 60 * x + 298 == 5 * (x - 6) ** 2 + 118, f"C02 S({x})")
    ok(max(abs(x - a) for a in mais) > D("6.5") or x == D("7.5"), f"C02 plus grande distance en {x}")
for impair in ([3, 5, 10], [0, 1, 7, 8, 30], [1, 2, 3, 20, 21, 22, 90]):
    ok(min(range(0, 91), key=lambda x: dist(x, impair)) == mediane(impair), "C02 nombre impair de maisons : médiane")
loin = [1, 2, 4, 9, 140]
ok(sum(loin) == 156 and moyenne(loin) == D("31.2") and mediane(loin) == 4, "C02 maison à 140 : 31.2 et 4")
ok(dist(4, loin) == 146 and all(dist(x, loin) > 146 for x in range(1, 141) if x != 4), "C02 maison à 140 : arrêt en 4")
quatre = [1, 2, 4, 9]
ok(mediane(quatre) == 3, "C02 quatre maisons : médiane 3")
ok(all((dist(x, quatre) == 10) == (2 <= x <= 4) and dist(x, quatre) >= 10 for x in grille), "C02 quatre maisons : 10 sur [2 ; 4]")
imm = [1, 2, 4, 9] + [14] * 5
ok(len(imm) == 9 and mediane(imm) == 14 and dist(14, imm) == 40, "C02 immeuble : 14 et 40")
ok(all(dist(x, imm) > 40 for x in grille if x != 14), "C02 immeuble : 14 seulement")
ok(S2(6) == 118 and S2(4) == 138 and ecart2(mais) == D("23.6") and round(et(mais), 2) == 4.86, "C02 S(6), S(4), écart type")
ok(max(abs(6 - a) for a in mais) == 8 and max(abs(D("7.5") - a) for a in mais) == D("6.5"), "C02 8 puis 6.5")
X = [{"x": x} for x in (0, 3, F(1, 2), -7)]
for n in (1, 2, 4, 9, 14):
    identites("C02", DEUX, f"(x-{n})^2 &=", X, 1)
identites("C02", DEUX, "2x-3+27-3x", X, 1)
identites("C02", DEUX, "(x-1)+(x-2)=", X, 1)
identites("C02", DEUX, "(4-x)+(9-x)+(14-x)", X, 1)
identites("C02", DEUX, "5(x^2-12x+36)+118", X, 1)
identites("C02", G, "3x-7+23-2x", X, 1)
identites("C02", G, "(x-1)+(x-2)+(x-4)", X, 1)
identites("C02", G, "(9-x)+(14-x)=23-2x", X, 1)
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = blocs(d, f"C02-{v}", "courbe")
        ok(len(c) == 1 and [(a, b) for _, a, b, _ in morceaux(c[0])] == [(1, 2), (2, 4), (4, 9), (9, 14)], f"{d}/C02-{v} morceaux")
        for e, a, b, _ in morceaux(c[0]):
            ok(valeur(e, x=a) == f2(a) and valeur(e, x=b) == f2(b), f"{d}/C02-{v} : {e}")
        ok("points: M(4 ; 20)" in c[0], f"{d}/C02-{v} : point le plus bas")
    t = blocs(d, "C02-guided", "variation")
    ok(len(t) == 1 and all(f2(int(a)) == int(b) for a, b in re.findall(r"^  (\d+): (\d+), ", t[0], re.M)), f"{d}/C02 tableau de variations")
    ok(re.findall(r"(\d+), (top|bottom)", t[0]) == [("25", "top"), ("20", "bottom"), ("40", "top")], f"{d}/C02 sens de variation")
ecrit("C02", "~31.2~" , "~7.5~", "$2\\,000$ m", "$2\\,200$ m", "13+12+10+5=40", "~650~ m", versions=G)
ecrit("C02", "~156/5=31.2~", "~7.5~", "$2\\,000$ m", "$2\\,200$ m", "13+12+10+5=40", "~650~ m", "~139+7+0=146~", versions=A)
ecrit("C02", "~f(5)=20+1=21~", "~f(3)=20+1=21~", "\\sqrt{23.6}\\approx4.86", "$4\\,000$ m", "~S(4)=138~", versions=G)

# ── C03 quartet d'Anscombe : données lues dans les énoncés ──────────────────────
for d in ("md", "en"):
    for v in DEUX:
        t = [r for r in tableaux(d, f"C03-{v}") if len(r) == 6]
        ok(len(t) == 11, f"{d}/C03-{v} : onze lignes de données")
        x, y1, y2, y3, x4, y4 = (list(c) for c in zip(*t))
        ok(sum(x) == sum(x4) == 99 and carres(x) == carres(x4) == 110, f"{d}/C03-{v} : sommes 99 et 110")
        ok(ecart2(x) == ecart2(x4) == 10 and round(sqrt(10), 2) == 3.16, f"{d}/C03-{v} : écart type √10")
        ok((mediane(x), mediane(x4)) == (9, 8), f"{d}/C03-{v} : médianes 9 et 8")
        ok([sum(y) for y in (y1, y2, y3, y4)] == [D("82.51"), D("82.51"), D("82.50"), D("82.51")], f"{d}/C03-{v} : sommes")
        ok(all(round(float(moyenne(y)), 2) == 7.5 and round(et(y), 2) == 1.94 for y in (y1, y2, y3, y4)), f"{d}/C03-{v} : 7.50 et 1.94")
        ok([mediane(y) for y in (y1, y2, y3, y4)] == [D("7.58"), D("8.14"), D("7.11"), D("7.04")], f"{d}/C03-{v} : médianes")
ok([v - 9 for v in x] == [1, -1, 4, 0, 2, 5, -3, -5, 3, -2, -4] and len(set(x)) == 11, "C03 écarts de x")
ok((min(x), max(x)) == (4, 14) and x4.count(8) == 10 and x4.count(19) == 1, "C03 x de 4 à 14 ; x4 : dix fois 8, une fois 19")
i3, i4 = x.index(13), x4.index(19)
ok((x[i3], y3[i3], x4[i4], y4[i4]) == (13, D("12.74"), 19, D("12.50")), "C03 points isolés")
x3r, y3r = x[:i3] + x[i3 + 1:], y3[:i3] + y3[i3 + 1:]
x4r, y4r = x4[:i4] + x4[i4 + 1:], y4[:i4] + y4[i4 + 1:]
ok(sum(y3r) == D("69.76") and moyenne(y3r) == D("6.976") and round(et(y3r), 2) == 1.05, "C03 III sans le point : 6.98 et 1.05")
ok(sum(x3r) == 86 and moyenne(x3r) == D("8.6") and round(et(x3r), 2) == 3.04, "C03 III, abscisses restantes : 8.6 et 3.04")
ok(set(x4r) == {8} and ecart2(x4r) == 0, "C03 IV, abscisses restantes : 8 et 0")
ok(sum(y4r) == D("70.01") and moyenne(y4r) == D("7.001") and round(et(y4r), 2) == 1.17, "C03 IV, ordonnées restantes : 7.00 et 1.17")
droite = lambda u: D("0.345") * u + D("4.01")
ok((droite(4), droite(9), droite(14)) == (D("5.39"), D("7.115"), D("8.84")), "C03 droite y = 0.345x + 4.01")
ok([y3[x.index(u)] for u in (4, 9, 14)] == [D("5.39"), D("7.11"), D("8.84")], "C03 ordonnées de III en 4, 9 et 14")
ok(all(abs(droite(u) - w) <= D("0.005") for u, w in zip(x3r, y3r)), "C03 les dix points à 0.005 près de la droite")
ordre = sorted(zip(x, y2))
pentes = [b[1] - a[1] for a, b in zip(ordre, ordre[1:])]
ok(all(p > q for p, q in zip(pentes, pentes[1:])), "C03 II : arc régulier (accroissements décroissants)")
ecarts1 = [w - (u / 2 + 3) for u, w in zip(x, y1)]
ok(any(e > 0 for e in ecarts1) and any(e < 0 for e in ecarts1), "C03 I : points des deux côtés de la droite")
P, Q = [9, 9, 9, 11, 11, 11], [9, 9, 10, 10, 10, 12]
for s, etendue in ((P, 2), (Q, 3)):
    ok((sum(s), moyenne(s), mediane(s), carres(s), ecart2(s), max(s) - min(s)) == (60, 10, 10, 6, 1, etendue), f"C03 série {s}")
    n = [3 * v - 18 for v in s]
    ok((sum(n), moyenne(n), carres(n), ecart2(n)) == (72, 12, 54, 9), f"C03 3v − 18 : {n}")
    n = [15 * v - 50 for v in s]
    ok(moyenne(n) == 100 and ecart2(n) == 15**2, "C03 15v − 50 : moyenne 100, écart type 15")
ok([3 * v - 18 for v in P] == [9, 9, 9, 15, 15, 15] and [3 * v - 18 for v in Q] == [9, 9, 12, 12, 12, 18], "C03 nouvelles séries")
for d in ("sol", "sol-en"):
    for v in DEUX:
        t = tableaux(d, f"C03-{v}")
        ok(t == [[D("7.5")] * 4, [D("1.94")] * 4] + ([[D("7.58"), D("8.14"), D("7.11"), D("7.04")]] if v == "guided" else []), f"{d}/C03-{v} : tableaux")
        fig = blocs(d, f"C03-{v}", "figure")
        ok(len(fig) == 4 and len({b.split("---")[0].split("description")[0] for b in fig}) == 1, f"{d}/C03-{v} : quatre figures, mêmes axes")
        for b, (u, w) in zip(fig, ((x, y1), (x, y2), (x, y3), (x4, y4))):
            pts = [(F(p), F(q)) for p, q in re.findall(r"^point\((\S+), (\S+), ", b, re.M)]
            ok(pts == list(zip(u, w)), f"{d}/C03-{v} : onze points de la série")
            ok("segment(point(0, 3, visible=faux), point(20, 13, visible=faux)" in b, f"{d}/C03-{v} : droite y = 0.5x + 3")
for d in ("md", "en"):
    ok(len(blocs(d, "C03-guided", "python")) == 1 and not blocs(d, "C03-autonomous", "python"), f"{d}/C03 : programme")
    ok(not blocs(d, "C03-guided", "figure") and not blocs(d, "C03-autonomous", "figure"), f"{d}/C03 : graphiques au corrigé seulement")
    espace = {}
    exec(blocs(d, "C03-guided", "python")[0], espace)
    for s, r in ((x, 3.16), (x4, 3.16), (y1, 1.94), (y2, 1.94), (y3, 1.94), (y4, 1.94), (y3r, 1.05), (x4r, 0), (P, 1), (Q, 1)):
        z = espace["ecart_type"]([float(k) for k in s])
        ok(round(z, 2) == r and isclose(z, et(s), abs_tol=1e-9), f"{d}/C03 fonction ecart_type : {r}")
ecrit("C03", "$\\sqrt{10}$", "~3.16~", "~6.98~", "~1.05~", "~7.00~", "~a=15~", "~b=-50~", "~110/11=10~")
ecrit("C03", "~9~ ; ~9~ ; ~9~ ; ~15~ ; ~15~ ; ~15~", "~9~ ; ~9~ ; ~12~ ; ~12~ ; ~12~ ; ~18~", "~3*10-18=12~", versions=G)
ecrit("C03", "~3.04~", "~1.17~", "~8.6~", versions=A)

# ── C04 effet Will Rogers ───────────────────────────────────────────────────────
a0, b0 = [12, 14, 16, 18], [4, 6, 8, 10]
passe = lambda s, t, p: ([v for v in s if v != p], [*t, p])
for d in ("md", "en"):
    for v in DEUX:
        g = [[int(k) for k in re.findall(r"~(\d+)~", z)] for z in lire(d, f"C04-{v}").splitlines() if z.startswith("- ")]
        ok(g == [a0, b0], f"{d}/C04-{v} : données")
a1, b1 = passe(a0, b0, 12)
ok((moyenne(a0), moyenne(b0), moyenne(a1), moyenne(b1)) == (15, 7, 16, 8), "C04 moyennes 15, 7, 16, 8")
ok((mediane(a0), mediane(b0), mediane(a1), mediane(b1)) == (15, 7, 16, 8), "C04 médianes 15, 7, 16, 8")
ok(sum(a0 + b0) == 88 and moyenne(a0 + b0) == moyenne(a1 + b1) == 11, "C04 moyenne du club : 11")
ok(F(15 + 7, 2) == 11 and F(16 + 8, 2) == 12, "C04 calcul faux : 11 puis 12")
a2, b2 = passe(a0, b0, 14)
ok(moyenne(a2) == F(46, 3) > 15 and round(46 / 3, 2) == 15.33 and moyenne(b2) == D("8.4") > 7, "C04 départ de 14 : les deux montent")
a3, b3 = passe(a0, b0, 16)
ok(moyenne(a3) == F(44, 3) < 15 and round(44 / 3, 2) == 14.67 and moyenne(b3) == D("8.8") > 7, "C04 départ de 16 : A baisse, B monte")
for k in range(0, 81):
    p = F(k, 4)
    ga, gb = (60 - p) / 3 - 15, (28 + p) / 5 - 7
    ok((ga > 0) == (p < 15) and (gb > 0) == (p > 7), f"C04 conditions pour x={p}")
    ok(ga == (15 - p) / 3 and gb == (p - 7) / 5 and (ga == gb) == (p == 12), f"C04 gains pour x={p}")
    ok(((60 + p) / 5 > 15) == (p > 15) and ((28 - p) / 3 > 7) == (p < 7), f"C04 retour pour y={p}")
    ok(not ((60 + p) / 5 > 15 and (28 - p) / 3 > 7), f"C04 de B vers A : jamais les deux (y={p})")
ok((15 - 12) / 3 == 1 == (12 - 7) / 5, "C04 gain 1")
X = [{"x": x} for x in (0, 12, F(1, 2), -7)]
identites("C04", DEUX, r"\dfrac{60-x}{3}-15", X, 1)
identites("C04", DEUX, r"\dfrac{28+x}{5}-7", X, 1)
s1, s2 = 100 * 10, 80 * 2
ok(F(s1 - 20 * 5, 80) == D("11.25") and F(s2 + 20 * 5, 100) == D("2.6"), "C04 stades : 11.25 et 2.6 ans")
ok(s1 + s2 == 900 + 260 == 1160 and round(1160 / 180, 2) == 6.44, "C04 180 malades : 6.44 ans avant et après")
ok(tableaux("sol", "C04-autonomous") == [[15, 16], [7, 8], [15, 16], [7, 8], [11, 11]], "C04 tableau")
ecrit("C04", "~7<x<15~", "~x=12~", "~11.25~", "~2.6~", "~6.44~", "~88/8=11~", "~15~", "~8~")
ecrit("C04", "\\approx 15.33", "\\approx 14.67", "~x<15~", "~x>7~", "~y>15~", "~y<7~", versions=G)
ecrit("C04", "~15.33~", "~14.67~", "~42/5=8.4~", versions=A)


# ── C05 amis d'amis ─────────────────────────────────────────────────────────────
def reseau(aretes):
    amis = {}
    for u, v in aretes:
        amis.setdefault(u, []).append(v)
        amis.setdefault(v, []).append(u)
    return amis


def etude(amis):
    """(m, M, moyennes des amis, série des nombres d'amis)"""
    n = {p: len(a) for p, a in amis.items()}
    liste = [n[a] for p in amis for a in amis[p]]
    return moyenne(list(n.values())), moyenne(liste), {p: moyenne([n[a] for a in amis[p]]) for p in amis}, n, liste


for d in ("md", "en"):
    for v in DEUX:
        b = blocs(d, f"C05-{v}", "figure")
        aretes = re.findall(r"^segment\((\w), (\w),", b[0], re.M)
        ok(len(b) == 1 and set(aretes) == {("A", "B"), ("A", "C"), ("A", "D"), ("A", "E"), ("B", "C")}, f"{d}/C05-{v} : réseau")
        ok("description: " in b[0], f"{d}/C05-{v} : description")
m, M, chez, n, liste = etude(reseau(aretes))
ok(n == {"A": 4, "B": 2, "C": 2, "D": 1, "E": 1}, "C05 nombres d'amis")
ok(m == 2 and sum(n.values()) == 10 == 2 * len(aretes), "C05 m = 2, somme double du nombre d'amitiés")
ok(chez == {"A": D("1.5"), "B": 3, "C": 3, "D": 4, "E": 4}, "C05 moyennes des amis")
ok([p for p in n if n[p] < chez[p]] == ["B", "C", "D", "E"], "C05 quatre personnes sur cinq")
ok(len(liste) == 10 and sum(liste) == 26 == sum(k * k for k in n.values()) and M == D("2.6"), "C05 liste réunie : 10, 26, 2.6")
ok(all(liste.count(k) == sum(z for z in n.values() if z == k) for k in (4, 2, 1)), "C05 citations")
ok(etude(reseau([(i, (i + 1) % 5) for i in range(5)]))[:2] == (2, 2), "C05 cercle : 2 et 2")
essais = [
    aretes,
    [(i, (i + 1) % 5) for i in range(5)],
    [(0, i) for i in range(1, 101)],
    [(0, 1), (1, 2), (2, 3)],
    [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)],
]
for r in essais:
    am = reseau(r)
    m_, M_, ch, n_, li = etude(am)
    s = list(n_.values())
    q = moyenne([k * k for k in s])
    ok(ecart2(s) == q - m_**2, "C05 s² = q − m²")
    ok(len(li) == len(s) * m_ and sum(li) == len(s) * q, "C05 effectif Nm, somme Nq")
    ok(M_ == q / m_ == m_ + ecart2(s) / m_ and M_ >= m_, "C05 M = q/m = m + s²/m ≥ m")
    ok((M_ == m_) == (len(set(s)) == 1), "C05 égalité si et seulement si tous ont le même nombre d'amis")
    ok(any(n_[p] >= ch[p] for p in am), "C05 jamais possible pour tout le monde")
ok(F(26, 5) == D("5.2") and ecart2(list(n.values())) == D("1.2"), "C05 q = 5.2, s² = 1.2")
ok([v - 2 for v in n.values()] == [2, 0, 0, -1, -1], "C05 écarts à m")
m, M, chez, n, liste = etude(reseau(essais[2]))
ok(len(n) == 101 and sum(n.values()) == len(liste) == 200 and round(float(m), 2) == 1.98, "C05 vedette : 1.98")
ok(sum(liste) == 10100 and M == D("50.5") and sum(n[p] < chez[p] for p in n) == 100, "C05 vedette : 50.5, 100 personnes")
grp = [10, 30]
rep = [10] * 10 + [30] * 30
ok(moyenne(grp) == 20 and len(rep) == 40 and moyenne(rep) == 25, "C05 lycée : 20 et 25")
ok(ecart2(grp) == 100 and moyenne(grp) + ecart2(grp) / moyenne(grp) == 25, "C05 lycée : formule")
K = [{"k": 3, "m": 2}, {"k": 1, "m": F(5, 2)}, {"k": 7, "m": 4}]
identites("C05", DEUX, "(k-m)^2=", K, 1)
QM = [{"q": 9, "m": 2}, {"q": F(7, 2), "m": F(3, 2)}]
for d in ("sol", "sol-en"):
    for v in DEUX:
        chaine = next(b for b in brutes(lire(d, f"C05-{v}")) if "q-2m\\times m+m^2" in b)
        membres = [e.replace("\\", "").strip() for e in re.sub(r"\\(begin|end)\{align\*\}", "", chaine).replace("\\times", "*").split("=")[1:]]
        for z in QM:
            ok(len({valeur(e.replace("*", r"\times "), **z) for e in membres}) == 1 and len(membres) == 3, f"{d}/C05-{v} : s² = q − m²")
SM = [{"s": 3, "m": 2}, {"s": F(1, 2), "m": F(3, 2)}]
ok(all((z["m"] ** 2 + z["s"] ** 2) / F(z["m"]) == z["m"] + F(z["s"]) ** 2 / z["m"] for z in SM), "C05 (m² + s²)/m = m + s²/m")
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C05-guided") == [[4, 2, 2, 1, 1], [4, 2, 2, 1, 1]], f"{d}/C05 tableau")
for d in ("md", "en"):
    ok(tableaux(d, "C05-guided") == [], f"{d}/C05 : tableau de l'énoncé vide")
ecrit("C05", "~M=2.6~", "4^2+2^2+2^2+1^2+1^2=26", "\\dfrac{s^2}{m}", "$M\\geqslant m$", "1.98", "50.5", "\\dfrac{1\\,000}{40}=25", "2+\\dfrac{1.2}{2}=2.6", "10\\,100")
ecrit("C05", "~1.5~", "~3~", "~4~", "=1.2~", "20+\\dfrac{100}{20}=25", versions=G)

print(f"OK : {nb} assertions ({relues} relations numériques relues)")
