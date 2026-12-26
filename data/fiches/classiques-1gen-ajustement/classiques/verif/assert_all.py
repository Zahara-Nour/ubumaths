"""Vérification des résultats des corrigés — « Statistique à deux variables · Grands classiques » (1re générale).

Les droites des moindres carrés et de Mayer sont recalculées depuis les données LUES dans les énoncés (tableaux, nuages).
Toute relation numérique écrite dans une formule est recalculée : « = » en valeur exacte, « ≈ » à la précision affichée.
Fraction, sans sympy.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-ajustement/classiques/verif/assert_all.py
"""

import json
import re
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DEUX = ("guided", "autonomous")
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text().replace("\u00a0", " ")


def arrondi(x, attendu, label):
    """`attendu` (chaîne) est l'arrondi de x : au plus une demi-unité du dernier chiffre écrit."""
    demi = F(5) * F(10) ** (Decimal(attendu).as_tuple().exponent - 1)
    ok(abs(F(x) - F(attendu)) <= demi, f"{label} : {float(x)} / {attendu}")


def ecrit(cle, *morceaux, versions=DEUX, dossiers=("sol", "sol-en")):
    for d in dossiers:
        for v in versions:
            for m in morceaux:
                ok(m in lire(d, f"{cle}-{v}"), f"{d}/{cle}-{v} : « {m} » écrit")


def moyen(pts):
    return sum(p[0] for p in pts) / F(len(pts)), sum(p[1] for p in pts) / F(len(pts))


def ajuster(pts):
    mx, my = moyen(pts)
    a = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return a, my - a * mx


def par(p, q):
    a = (q[1] - p[1]) / (q[0] - p[0])
    return a, p[1] - a * p[0]


def blocs(dossier, nom, langue):
    return re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)


def nuages(dossier, nom):
    res = []
    for b in blocs(dossier, nom, "nuage"):
        xs, ys = ([F(v) for v in re.search(rf"^\s*{k}: (.*)$", b, re.M)[1].split(" ; ")] for k in "xy")
        ok(len(xs) == len(ys), f"{dossier}/{nom} : nuage")
        res.append(list(zip(xs, ys)))
    return res


def lignes(dossier, nom):
    """Lignes numériques des tableaux : première colonne (année ou $x$) puis les nombres des cellules en $…$."""
    res = []
    for x in lire(dossier, nom).splitlines():
        if x.strip().startswith("|"):
            c = [y.strip() for y in x.strip().strip("|").split("|")]
            if re.fullmatch(r"\d{4}|\$[\d.]+\$", c[0]):
                res.append([[F(v) for v in re.findall(r"\d+(?:\.\d+)?", y)] if "$" in y or y.isdigit() else y for y in c])
    return res


# ── Fichiers, langues, numérotation, sources ────────────────────────────────────
def brutes(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def sans_texte(b):
    return re.sub(r"^\s*(titre|nom x|nom y|description|axes):.*$", "", b, flags=re.M)


plan = json.loads((DIR / "plan.json").read_text())
CLES = [e["key"] for e in plan["exercises"]]
ok(CLES == ["C01", "C02", "C03"], "plan : C01 à C03")
NOMS = sorted(f"{c}-{v}" for c in CLES for v in DEUX)
INTERDITS = r"corr[ée]lation|dérivée|derivative|logarithm|écart[- ]type|standard deviation|\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\sum|indicateurs"
SOURCES = {
    "C01": ("Rogers", "Risk Analysis of the Space Shuttle"),
    "C02": ("World Athletics", "Momentous sprint at the 2156 Olympics?"),
    "C03": ("Global Monitoring Laboratory", "Laboratory for Satellite Altimetry", "2025"),
}
for d in ("md", "sol", "en", "sol-en"):
    ok(sorted(p.stem for p in (DIR / d).glob("*.md")) == NOMS, f"fichiers de {d}/")
for nom in NOMS:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {set(a) ^ set(b)}")
        for t in ("courbe", "nuage"):
            ok([sans_texte(x) for x in blocs(fr, nom, t)] == [sans_texte(x) for x in blocs(en, nom, t)], f"{nom} {t} {fr} = {en}")
        ok([[y for y in x if isinstance(y, list)] for x in lignes(fr, nom)] == [[y for y in x if isinstance(y, list)] for x in lignes(en, nom)], f"{nom} tableaux {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q in ((4, 5) if nom.endswith("guided") else (3, 4)), f"{nom} nombre de questions")
    ok("   d." not in n[0], f"{nom} : 3 sous-questions au plus")
    for d in ("md", "sol", "en", "sol-en"):
        ls = lire(d, nom).split("\n")
        ok(not re.search(INTERDITS, lire(d, nom), re.I), f"{d}/{nom} : rien hors programme")
        for i, x in enumerate(ls):
            if re.match(r"\s*Source ?:", x):
                ok(ls[i - 1] == "" and ls[i + 1] == "", f"{d}/{nom} : source en paragraphe à part, ligne {i + 1}")
    for d in ("md", "en"):
        t = lire(d, nom)
        src = " ".join(x for x in t.split("\n") if re.match(r"\s*Source ?:", x))
        ok(all(s in src for s in SOURCES[nom[:3]]), f"{d}/{nom} : sources écrites")
        ok("ajustement" not in t and not blocs(d, nom, "courbe"), f"{d}/{nom} : aucune droite dans l'énoncé")
ecrit("C01", "Rogers")
ecrit("C02", "World Athletics")
ecrit("C03", "2021.")

# ── Toute relation numérique écrite est recalculée ──────────────────────────────
FCT = {"h": lambda t: F("-0.011") * t + F("10.916"), "f": lambda t: F("-0.01682") * t + F("12.385")}


def valeur(e):
    e = e.replace("&", "").replace(r"\,", "")
    e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(" ", "")
    if not re.search(r"\d", e) or not re.fullmatch(r"[\d.+\-*/()hf]+", e):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e), {"F": F, **FCT})


relues = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in NOMS:
        for brute in brutes(lire(d, nom)):
            for ligne in re.sub(r"\\(begin|end)\{align\*\}", "", brute).split("\\\\"):
                m = re.split(r"(\\approx|=)", ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y = valeur(m[i - 1]), valeur(m[i + 1])
                    if x is None or y is None:
                        continue
                    if m[i] == "=":
                        ok(x == y, f"{d}/{nom} : {ligne}")
                    else:
                        arrondi(x, m[i + 1].replace(r"\,", "").strip(), f"{d}/{nom} : {ligne}")
                    relues += 1
ok(relues >= 150, f"relations relues : {relues}")

# ── C01 Challenger ──────────────────────────────────────────────────────────────
sept, tous = nuages("md", "C01-guided")
ok(len(sept) == 7 and len(tous) == 23 and nuages("md", "C01-autonomous") == [tous], "C01 nuages")
ok(sorted(p for p in tous if p[1] > 0) == sorted(sept), "C01 les sept vols touchés")
tab = lignes("md", "C01-guided")
ok([(r[0][0], r[1][0]) for r in tab[:7]] == sept, "C01 tableau des sept")
for t in (tab[7:], lignes("md", "C01-autonomous")):
    pts = []
    for temp, vols, touches in t:
        k = {1: lambda: [touches[0]] * int(vols[0]), 2: lambda: None}[len(touches)]()
        if k is None:  # « 1 pour deux vols, 0 pour trois » (21 °C) ; « 2 pour un vol, 0 pour trois » (24 °C)
            k = {21: [1, 1, 0, 0, 0], 24: [2, 0, 0, 0]}[int(temp[0])]
            ok(touches == [k[0], 0] and len(k) == vols[0], "C01 ligne partagée")
        pts += [(temp[0], F(v)) for v in k]
    ok(sorted(pts) == sorted(tous), "C01 tableau complet = nuage")
ok(sum(p[0] for p in sept) == 123 and sum(p[1] for p in sept) == 10, "C01 sommes")
a, b = ajuster(sept)
arrondi(a, "-0.0387", "C01 a"), arrondi(b, "2.109", "C01 b"), arrondi(a, "-0.04", "C01 a"), arrondi(b, "2.1", "C01 b")
zero = [p for p in tous if p[1] == 0]
ok(len(zero) == 16 and min(zero)[0] == 19 and max(zero)[0] == 27, "C01 seize vols de 19 à 27")
froid, doux = [p for p in tous if p[0] < 18], [p for p in tous if p[0] >= 19]
ok(len(froid) == 4 and all(p[1] > 0 for p in froid), "C01 froid : 100 %")
ok(len(doux) == 19 and sorted(p[0] for p in doux if p[1]) == [21, 21, 24], "C01 doux : 3 sur 19")
arrondi(F(300, 19), "16", "C01 16 %")
ok(sum(p[0] for p in doux) == 421 and sum(p[1] for p in doux) == 4, "C01 sommes du groupe doux")
g1, g2 = moyen(froid), moyen(doux)
ok(g1 == (F("14.25"), F("1.5")), "C01 G1")
arrondi(g2[0], "22.2", "C01 G2"), arrondi(g2[1], "0.2", "C01 G2")
for q in (g2, (F("22.2"), F("0.2"))):  # valeurs exactes ou arrondies : même droite
    a, b = par(g1, q)
    arrondi(a, "-0.16", "C01 Mayer a"), arrondi(b, "3.8", "C01 Mayer b")
ok(F("1.8") < F("3.96") / F("2.14") < 2, "C01 presque le double")
ok(min(p[0] for p in tous) - (-1) == 13, "C01 13 degrés")
ecrit("C01", "~y=-0.04x+2.1~.**", "~y=-0.16x+3.8~.**", "2.14", "3.96", "1.88", "-0.52", "~16~", "~100~", "~13~")
ecrit("C01", "$(17.6\\,;1.4)$", versions=("guided",))

# ── C02 100 mètres ──────────────────────────────────────────────────────────────
rec = nuages("md", "C02-guided")[0]
for d, v in (("md", "guided"), ("md", "autonomous"), ("sol", "guided"), ("sol", "autonomous")):
    ok(nuages(d, f"C02-{v}") == [rec], f"{d}/C02-{v} nuage")
for v in DEUX:
    t = lignes("md", f"C02-{v}")
    ok([(r[1][0], r[2][0]) for r in t] == rec and all(r[0][0] - 1960 == r[1][0] for r in t), "C02 tableau")
ok(sum(p[0] for p in rec) == 291 and sum(p[1] for p in rec) == F("88.65"), "C02 sommes")
a, b = ajuster(rec)
arrondi(a, "-0.0058", "C02 a"), arrondi(a, "-0.00577", "C02 a"), arrondi(b, "10.037", "C02 b"), arrondi(b, "10.0367", "C02 b")
y = lambda x: F("-0.0058") * x + F("10.037")
arrondi(y(20), "9.92", "C02 1980"), arrondi(y(49), "9.75", "C02 2009"), arrondi(y(65), "9.66", "C02 2025")
arrondi(F("0.457") / F("0.0058"), "78.8", "C02 Bolt"), arrondi(F("10.037") / F("0.0058"), "1731", "C02 zéro")
arrondi(100 / y(1000) * F("3.6"), "85", "C02 km/h")
f, h = FCT["f"], FCT["h"]
arrondi(F("1.469") / F("0.00582"), "252.4", "C02 croisement")
ok([t for t in range(124, 400, 4) if f(t) < h(t)][0] == 256, "C02 premiers Jeux : 2156")
arrondi(h(252), "8.144", "C02"), arrondi(f(252), "8.146", "C02"), arrondi(h(256), "8.100", "C02"), arrondi(f(256), "8.079", "C02")
ok(h(124) < F("9.79") and f(124) < F("10.72"), "C02 Paris : trop optimistes")
arrondi(F("12.385") / F("0.01682"), "736", "C02 zéro des championnes")
ok(2156 - 2004 == 152, "C02 152 ans")
arrondi(h(F("252.4")), "8.14", "C02 point I")
ecrit("C02", "~y=-0.0058x+10.037~.**", "9.7528", "2039", "3691", "2156", r"\approx9.55", r"\approx10.30", "252.4", "~152~")
ecrit("C02", "$(32.3\\,;9.85)$", "9.921", "~23.6~", "~85~", "~1900+736=2636~", versions=("guided",))
ecrit("C02", "$8.144$", "$8.146$", "$8.100$", "$8.079$", versions=("autonomous",))

# ── C03 CO₂ et océans ───────────────────────────────────────────────────────────
for v in DEUX:
    t = lignes("md", f"C03-{v}")
    co2 = [(r[1][0], r[2][0]) for r in t[:10]]
    ok(all(r[0][0] - 1960 == r[1][0] for r in t[:10]) and len(t) == 17, f"C03-{v} années")
    mer = [(r[0][0], r[1][0], r[2][0]) for r in t[10:]]
    ok(nuages("md", f"C03-{v}") == [[(c, s) for _, c, s in mer]], f"C03-{v} nuage")
    g1, g2 = moyen(co2[:2]), moyen(co2[2:4])
    ok(g1 == (5, F("321.3")) and g2 == (25, F("346.65")), "C03 points moyens")
    a, b = par(g1, g2)
    arrondi(a, "1.27", "C03 Mayer a"), arrondi(b, "315", "C03 Mayer b")
    a, b = ajuster(co2[:4])
    arrondi(a, "1.26", "C03 1990 moindres carrés"), arrondi(b, "315", "C03 1990 moindres carrés")
    val = dict(co2)
    ok(val[65] - (F("1.27") * 65 + 315) == F("29.85"), "C03 écart en 2025")
    ok([val[10] - val[0], val[30] - val[20], val[60] - val[50]] == [F("8.8"), F("15.7"), F("24.1")], "C03 hausses")
    a, b = ajuster(co2[4:])
    arrondi(a, "2.30", "C03 a"), arrondi(a, "2.297", "C03 a"), arrondi(b, "276.5", "C03 b"), arrondi(b, "276.47", "C03 b")
    ok(F("2.3") * 52 + F("276.5") - F("394.1") == 2, "C03 2012")
    a, b = ajuster([(c, s) for _, c, s in mer])
    arrondi(a, "1.47", "C03 mer a"), arrondi(a, "1.4747", "C03 mer a"), arrondi(b, "-526", "C03 mer b"), arrondi(b, "-525.99", "C03 mer b")
    a, b = ajuster([(an - 1990, s) for an, _, s in mer])
    arrondi(a, "3.2", "C03 mer/temps a"), arrondi(b, "-12.1", "C03 mer/temps b")
    for d in ("sol", "sol-en"):
        c = blocs(d, f"C03-{v}", "courbe")[0]
        pts = [(F(x), F(y_)) for y_, x in re.findall(r"\(n\) = ([\d.]+) pour n de (\d+) à \2 ", c)]
        ok(pts == co2 and "f(x) = 1.27*x+315 " in c, f"{d}/C03-{v} figure")
ok(F("2.1") < F("3.2") < F("4.1"), "C03 la hausse dépasse la pente")
ecrit("C03", "~y=1.27x+315~.**", "397.55", "29.85", "~y=2.3x+276.5~.**", "2035", "~s=1.47c-526~.**", "135.5", "~14~ cm", "339.9", "~34~ cm")
ecrit("C03", "396.1", versions=("guided",))

# ── Figures du corrigé C01 : points et droites ──────────────────────────────────
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = blocs(d, f"C01-{v}", "courbe")[0]
        pts = {(int(n), int(k)) for k, i, j in re.findall(r"\(n\) = (\d) pour n de (\d+) à (\d+) ", c) for n in range(int(i), int(j) + 1)}
        ok(pts == {(int(x), int(k)) for x, k in tous}, f"{d}/C01-{v} figure : points")
        ok("f(x) = -0.04*x+2.1 " in c and "g(x) = -0.16*x+3.8 " in c and "P(-1 ; 2.14), Q(-1 ; 3.96)" in c, f"{d}/C01-{v} figure : droites")

print(f"OK : {nb} assertions ({relues} relations numériques relues)")
