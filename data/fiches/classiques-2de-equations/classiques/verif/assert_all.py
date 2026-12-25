"""Vérification des résultats des corrigés — « Équations : premier degré · Grands classiques » (2de).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), en calcul exact.
Les programmes Python sont LUS dans les corrigés et exécutés ; ceux à trous des énoncés sont comparés
à ceux du corrigé (même squelette). Toutes les égalités numériques, toutes les résolutions d'équations
et tous les calculs littéraux sont relus dans les textes. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-equations/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import operator
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [
        textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


def lancer(code):
    """Exécute un programme ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def meme_squelette(trous, complet):
    a, b = trous.splitlines(), complet.splitlines()
    return len(a) == len(b) and all(
        re.fullmatch(".+".join(re.escape(m) for m in x.split("......")), y) if "......" in x else x == y
        for x, y in zip(a, b)
    )


def formules(texte):
    """Formules ~…~, $…$ et $$…$$ d'un texte (triées : l'ordre des mots change d'une langue à l'autre)."""
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    blocs = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return sorted(blocs), sorted(re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte))


def tableaux(dossier, nom):
    lignes = [x for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    return [[int(v) for v in re.findall(r"\$(\d+)\$", x)] for x in lignes]


# ── Lecture d'une formule : LaTeX ou notation maison → calcul exact ─────────
SIGNES = {"=": operator.eq, "<": operator.lt, ">": operator.gt, "<=": operator.le, ">=": operator.ge}


def relation(f):
    """« membre signe membre… » → ([membres en Python], [signes]) ; None si la formule n'est pas une relation."""
    g = f
    while (h := re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", g)) != g:
        g = h
    g = g.replace("\\leqslant", "<=").replace("\\geqslant", ">=").replace("\\times", "*").replace("^", "**")
    g = re.sub(r"([xE])_([12])", lambda m: {"x1": "p", "x2": "q", "E1": "r", "E2": "s"}[m[1] + m[2]], g)
    if re.search(r"[\\\[{,;]", g):
        return None
    morceaux = [m.replace(" ", "") for m in re.split(r"(<=|>=|=|<|>)", g)]
    membres = [re.sub(r"(?<=[\w)])(?=[a-zA-Z(])", "*", m) for m in morceaux[::2]]
    membres = [re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')" , m) for m in membres]
    membres = [re.sub(r"\*\*F\('(\d)'\)", r"**\1", m) for m in membres]
    return membres, morceaux[1::2]


def lettres(membres):
    return set(re.findall(r"(?<![A-Za-z'])[a-zA-Z](?![A-Za-z'(])", " ".join(membres)))


def vraie(membres, signes, **valeurs):
    v = [eval(m, {"F": F}, valeurs) for m in membres]
    return all(SIGNES[s](a, b) for a, s, b in zip(v, signes, v[1:]))


# ── Fichiers : FR et EN au complet, mêmes programmes, formules, tableaux, numéros ───────
plan = json.loads((DIR / "plan.json").read_text())
cles = [x["key"] for x in plan["exercises"]]
ok(sorted(cles) == [f"C{i:02d}" for i in range(1, 6)], "plan : C01 à C05")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
AVEC_PYTHON = {"C02-guided", "C03-guided"}
AVEC_FIGURE = {"C03-guided", "C03-autonomous"}
for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for bloc in programmes(fr, nom):
            ok(all(len(x) <= 45 for x in bloc.splitlines()), f"{nom} lignes Python ≤ 45 caractères")
    ok(bool(programmes("sol", nom)) == bool(programmes("md", nom)) == (nom in AVEC_PYTHON), f"{nom} programme")
    if nom in AVEC_PYTHON:
        ok(meme_squelette(programmes("md", nom)[0], programmes("sol", nom)[0]), f"{nom} programme complété")
    figures = [re.findall(r"^```figure\n(.*?)^```", lire(d, nom), re.S | re.M) for d in DOSSIERS]
    ok([len(x) for x in figures] == ([1, 0, 1, 0] if nom in AVEC_FIGURE else [0] * 4), f"{nom} figure")
    if nom in AVEC_FIGURE:
        ok(all("description:" in x for x in figures[0] + figures[2]), f"{nom} description de la figure")
        ok(set(re.findall(r"\d+ km", figures[0][0] + figures[2][0])) == {"100 km"}, f"{nom} figure sans réponse")

    def num(t):
        return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)

    ok(num(lire("md", nom)) == num(lire("sol", nom)), f"{nom} numérotation énoncé = corrigé")
    ok(num(lire("md", nom)) == num(lire("en", nom)) == num(lire("sol-en", nom)), f"{nom} numérotation EN")
    questions = [int(x[0]) for x in num(lire("md", nom)) if x[0].isdigit()]
    ok(questions == list(range(1, len(questions) + 1)) and len(questions) <= 6, f"{nom} 6 questions au plus")

# ── Relations numériques écrites dans les textes : toutes recalculées ───────
FAUSSES = {("C01-guided", "4=0"), ("C01-autonomous", "4=0")}  # égalités absurdes, dites fausses
egalites = 0
for d, nom in product(DOSSIERS, sorted(attendus)):
    blocs, lignes = formules(lire(d, nom))
    for f in lignes + [b for b in blocs if "align" not in b]:
        rel = relation(f)
        if rel and rel[1] and not lettres(rel[0]):
            ok(vraie(*rel) != ((nom, f) in FAUSSES), f"{d}/{nom} : {f}")
            egalites += 1
ok(egalites > 200, "assez de relations numériques relues")

# ── Blocs align* : calculs en chaîne, résolutions d'équations et d'inéquations ──────────
INCONNUES = {"x", "t", "v", "y", "z", "a", "L"}
SANS_SOLUTION = {("C04-guided", "0", "3200"), ("C04-autonomous", "0", "3200")}
VALEURS = [
    dict(zip("abcdptqDVT", map(F, v)))
    for v in (("3", "5", "19", "7", "2", "4", "11", "150", "1", "1"), ("60", "40", "-2", "120", "9", "3", "0.5", "7", "1", "1"))
]
for v in VALEURS:
    a, b, c = v["a"], v["b"], v["c"]
    v["V"], v["T"] = 2 * a * b / (a + b), a * b / (a + b)
    v["r"], v["s"] = a * v["p"] + b - c, a * v["q"] + b - c
chaines = resolutions = 0
for d, nom in product(("sol", "sol-en"), sorted(attendus)):
    for bloc in formules(lire(d, nom))[0]:
        if "align" not in bloc:
            continue
        lignes = [x.strip() for x in re.search(r"\}(.*)\\end", bloc, re.S)[1].split("\\\\")]
        rel = [relation(x.replace("&", "")) for x in lignes]
        if len(lignes) > 1 and all(x.startswith("&") for x in lignes[1:]):  # une seule chaîne d'égalités
            membres, signes = [m for r in rel for m in r[0] if m], [s for r in rel for s in r[1]]
            inconnue = lettres(membres) - set("abcdpqrsVTt")
            for v in VALEURS:
                ok(vraie(membres, signes, **{**v, **{k: v["p"] for k in inconnue}}), f"{d}/{nom} chaîne : {bloc}")
            chaines += 1
            continue
        noms = set().union(*(lettres(m) for m, _ in rel))
        if len(noms) == 1 and noms <= INCONNUES:  # résolution : une seule inconnue
            n = noms.pop()
            m, s = rel[-1]
            if (nom, *(x[3:-2] for x in m)) in SANS_SOLUTION:
                essais = [F(k, 7) for k in range(1, 3000, 13)]
                ok(all(not vraie(*r, **{n: k}) for r in rel for k in essais), f"{d}/{nom} aucune solution")
            else:
                u, w = (eval(f"({m[0]})-({m[1]})", {"F": F}, {n: F(k)}) for k in (0, 1))
                borne = u / (u - w)  # la dernière ligne est du premier degré
                essais = [borne + k * F(1, 8) for k in range(-8, 9)] + [borne * 5]
                essais = [k for k in essais if k > 0]
                verite = [[vraie(*r, **{n: k}) for k in essais] for r in rel]
                ok(all(x == verite[0] for x in verite) and 0 < sum(verite[0]) < len(essais), f"{d}/{nom} : {bloc}")
            resolutions += 1
            continue
        # lignes littérales équivalentes, vraies pour toutes les valeurs (positives) permises
        for v in VALEURS:
            w = dict(v)
            if "D" in noms:
                w["t"] = w["D"] / (w["a"] + w["b"])
            if noms == {"x", "c"}:
                w["x"] = 28 * w["c"] / 3
            ok(all(vraie(*r, **w) for r in rel), f"{d}/{nom} littéral : {bloc}")
        chaines += 1
ok(chaines > 30 and resolutions > 40, "assez de blocs relus")

# ── C02 fausse position ─────────────────────────────────────────────────────


def fausse_position(membre, essai, but):
    return essai * F(but) / membre(essai)


ok(fausse_position(lambda x: x + x / 7, F(7), 19) == F(133, 8) == F("16.625"), "C02 problème 24")
ok(F(133, 8) / 7 == F(19, 8) and F(133, 8) + F(19, 8) == F(152, 8) == 19, "C02 vérification 24")
ok(fausse_position(lambda x: x + x / 4, F(4), 15) == 12 and 12 + F(12, 4) == 15, "C02 problème 26")
ok(1 + F(1, 7) == F(8, 7) and 1 + F(1, 4) == F(5, 4), "C02 a = 8/7 puis 5/4")
ok(
    all(fausse_position(lambda x: a * x, t, c) == F(c) / a for a in (F(8, 7), F(-3)) for t in (F(2), F(-5, 3)) for c in (19, 0)),
    "C02 règle indépendante de l'essai",
)
ok(fausse_position(lambda x: x + x / 7 + 3, F(7), 19) == F(133, 11) != 14, "C02 contre-exemple 133/11")
ok(F(14) + F(14, 7) + 3 == 19 and F(133, 11) + F(133, 77) + 3 != 19, "C02 solution 14")
ok(fausse_position(lambda x: x * x, F(5), 100) == 20 and 20**2 == 400 and 10**2 == 100, "C02 x² = 100")
E = [x + x / 7 + 3 - 19 for x in (F(7), F(21))]
ok(E == [-8, 8] and (7 * E[1] - 21 * E[0]) / (E[1] - E[0]) == 14, "C02 deux essais : 14")
for a, b, c, x1, x2 in product((F(3), F(-2, 5)), (F(4), F(-1)), (F(0), F(9)), (F(1), F(7, 2)), (F(-6), F(10))):
    E1, E2 = a * x1 + b - c, a * x2 + b - c
    assert E2 - E1 == a * (x2 - x1) != 0 and x1 * E2 - x2 * E1 == (x1 - x2) * (b - c)
    assert (x1 * E2 - x2 * E1) / (E2 - E1) == (c - b) / a
ok(True, "C02 formule des deux essais")
espace = lancer(programmes("sol", "C02-guided")[0])[0]
ok(all(espace["ecart"](x) == 3 * x - 39 for x in range(-20, 40)), "C02 écart = 3x − 39")
ok((espace["ecart"](10), espace["ecart"](20)) == (-9, 21), "C02 écarts −9 et 21")
ok(repr(espace["double_essai"](10, 20)) == "13.0" and 5 * 13 - 8 == 57 == 2 * 13 + 31, "C02 double_essai(10, 20)")
ok(all(abs(espace["double_essai"](p, q) - 13) < 1e-9 for p in range(9) for q in range(9, 20)), "C02 toujours 13")
try:
    espace["double_essai"](10, 10)
    ok(False, "C02 double_essai(10, 10) devrait échouer")
except ZeroDivisionError:
    ok(True, "C02 division par zéro")

# ── C01 épitaphe ────────────────────────────────────────────────────────────
ok(F(1, 6) + F(1, 12) + F(1, 7) + F(1, 2) == F(75, 84) == F(25, 28), "C01 25/28")
x = 9 / (1 - F(25, 28))
ok(x == 84 and x / 6 + x / 12 + x / 7 + 5 + x / 2 + 4 == x, "C01 84 ans")
ages, age = [], F(0)
for duree in (x / 6, x / 12, x / 7, 5, x / 2, 4):
    age += duree
    ages.append(int(age))
ok(ages == [14, 21, 33, 38, 80, 84] and 80 - 38 == 42 == 84 // 2, "C01 frise")
for nom, d in product(("C01-guided", "C01-autonomous"), ("sol", "sol-en")):
    ok([v for t in tableaux(d, nom) for v in t] == ages, f"C01 tableau {d}/{nom}")
ok(not any(tableaux("md", "C01-guided")), "C01 tableau de l'énoncé sans réponse")
ok([t for t in range(43) if 38 + t == 3 * t] == [19] and 38 + 19 == 57, "C01 triple : 19 et 57")
ok([t for t in range(43) if 38 + t >= 2 * t] == list(range(39)) and 38 + 38 == 76, "C01 double : 0 à 38")
ok([F(28 * c, 3) for c in (9, 6, 10)] == [84, 56, F(280, 3)] and 280 % 3 == 1, "C01 x = 28c/3")
ok(F(1, 2) + F(1, 3) + F(1, 6) == 1, "C01 parts 1/2, 1/3, 1/6")
ok(all(x / 2 + x / 3 + x / 6 + 4 != x == x / 2 + x / 3 + x / 6 for x in map(F, range(1, 200))), "C01 aucune, toutes")
ok([72 / F(k) for k in (4, 8, 2)] == [18, 9, 36] and 18 + 9 + 5 + 36 + 4 == 72, "C01 énigme de 72 ans")
ok(9 / (1 - F(1, 4) - F(1, 8) - F(1, 2)) == 72, "C01 7x/8 + 9 = x")

# ── C03 trains et mouche ────────────────────────────────────────────────────


def rencontre(D, a, b):
    return F(D) / (a + b)


ok(rencontre(100, 50, 50) == 1 and 75 * rencontre(100, 50, 50) == 75, "C03 raccourci : 75 km")
ecart, vols = F(100), []
for _ in range(60):
    t = ecart / (75 + 50)
    vols.append((t, 75 * t))
    suivant = ecart - 100 * t
    assert suivant == ecart / 5 > 0
    ecart = suivant
ok(vols[0] == (F("0.8"), 60) and F("0.8") * 60 == 48, "C03 premier vol 0.8 h, 48 min, 60 km")
ok([v[1] for v in vols[1:3]] == [12, F("2.4")], "C03 vols 2 et 3")
ok(100 - 2 * 50 * vols[0][0] == 20, "C03 20 km restants")
ok(60 + F(75, 5) == 75 and abs(sum(v[1] for v in vols) - 75) < F(1, 10**30), "C03 L = 75")
ok(rencontre(150, 60, 40) == F("1.5") and 90 * F("1.5") == 135 and 120 * F("1.5") == 180, "C03 135 km, 120 km/h")
t = (150 + F(40, 2)) / 100
ok(t == F("1.7") and 60 * t + 40 * (t - F(1, 2)) == 150, "C03 t = 1.7")
ok(8 * 60 + t * 60 == 9 * 60 + 42 and (60 * t, 40 * (t - F(1, 2))) == (102, 48), "C03 9 h 42, 102 km et 48 km")
minutes = [m for m in range(91) if 150 - 100 * F(m, 60) <= 30]
ok(minutes == list(range(72, 91)), "C03 de 9 h 12 à 9 h 30")
nombre, total = lancer(programmes("sol", "C03-guided")[0])[1].split()
ok(nombre == "8" and abs(float(total) - 74.9998) < 5e-5, "C03 programme : 8 vols, 74.9998")
ok("74.9998" not in lire("md", "C03-guided") and "125" not in lire("md", "C03-guided"), "C03 énoncé sans réponse")

# ── C04 vitesse moyenne ─────────────────────────────────────────────────────


def V(a, b, d=F(1)):
    return 2 * d / (d / F(a) + d / F(b))


ok((F(120, 60), F(120, 40), F(240, 5)) == (2, 3, 48) and V(60, 40, 120) == 48, "C04 48 km/h")
ok(all(F(d, 60) + F(d, 40) == F(d, 24) and V(60, 40, F(d)) == 48 for d in range(1, 300)), "C04 d/24")
for a, b, d in product(range(1, 40, 3), range(1, 40, 4), (F(1), F(17, 3))):
    v = V(a, b, d)
    assert v == F(2 * a * b, a + b) < 2 * a
    assert F(a + b, 2) - v == F((a - b) ** 2, 2 * (a + b)) >= 0 and (v == F(a + b, 2)) == (a == b)
ok(True, "C04 V = 2ab/(a+b), V < 2a, comparaison")
ok(V(60, F(300, 7)) == 50 and round(300 / 7, 1) == 42.9, "C04 retour à 300/7")
ok(V(60, 90) == 72 and [x for x in range(1, 400) if V(60, x) >= 72] == list(range(90, 400)), "C04 au moins 72 : x ≥ 90")
ok(all(V(40, x) < 80 for x in range(1, 10**4, 7)) and F(240, 80) == F(120, 40) == 3, "C04 80 impossible")
ok(F(60 + 40, 2) == 50 and all(F(a * 3 + b * 3, 6) == F(a + b, 2) for a in range(9) for b in range(9)), "C04 même durée")

# ── C05 robinets ────────────────────────────────────────────────────────────


def ensemble(*debits):
    return 1 / sum(debits, F(0))


A, B = F(1, 4), F(1, 6)
ok(A + B == F(5, 12) and ensemble(A, B) == F(12, 5) == F("2.4") and F("0.4") * 60 == 24, "C05 2 h 24 min")
ok((4 + 6, F(4 + 6, 2)) == (10, 5), "C05 fausses réponses 10 h et 5 h")
x = F("2.8")
ok(x * A + (x - 1) * B == 1 and (x * A, (x - 1) * B) == (F("0.7"), F("0.3")), "C05 2.8 h")
ok(F("0.8") * 60 == 48, "C05 2 h 48 min")
ok(ensemble(A, B, -F(1, 12)) == 3, "C05 bonde : 3 h")
ok(all((A + B - 1 / y > 0) == (y > F(12, 5)) for y in (F(k, 50) for k in range(1, 600))), "C05 y > 12/5")
ok(ensemble(A, F(1, 12)) == 3 and 3 * A + F(3, 12) == 1, "C05 robinet C : 12 h")
for a, b in product(range(1, 30), repeat=2):
    T = ensemble(F(1, a), F(1, b))
    assert T == F(a * b, a + b) and T < a and T < b and (a != b or T == F(a, 2))
ok(True, "C05 T = ab/(a+b), T < a, T < b, T = a/2")
ok([a for a in range(1, 50) if F(1, a) + F(1, 2 * a) == F(1, 2)] == [3] and F(1, 3) + F(1, 6) == F(1, 2), "C05 3 h et 6 h")

print(
    f"OK : {nb} assertions, dont {egalites} relations numériques, {chaines} calculs en chaîne ou littéraux "
    f"et {resolutions} résolutions relus dans les textes"
)
