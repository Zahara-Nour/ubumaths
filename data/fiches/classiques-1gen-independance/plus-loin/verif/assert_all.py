"""Vérification des résultats des corrigés — « Indépendance · Pour aller plus loin » (1re générale), P01.

Le jeu est recalculé depuis le tableau des probabilités de but, sans les formules des corrigés. Puis toute relation « = »
écrite dans une formule des huit fichiers est relue et recalculée en valeur exacte. Fraction, sans sympy.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-independance/plus-loin/verif/assert_all.py
"""

import json
import re
from fractions import Fraction as F
from itertools import product
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(d, v):
    return (DIR / d / f"P01-{v}.md").read_text()


# ── Le jeu, depuis le tableau : TAB[tir][plongeon] ──────────────────────────────
def but(tab, x, y):
    """Probabilité de but : tir à gauche avec la probabilité x, plongeon à gauche avec la probabilité y, choix indépendants."""
    tir, plongeon = {"g": F(x), "d": 1 - F(x)}, {"g": F(y), "d": 1 - F(y)}
    return sum(tir[t] * plongeon[p] * tab[t][p] for t, p in product("gd", "gd"))


TAB = {"g": {"g": F("0.6"), "d": F("0.9")}, "d": {"g": F("0.9"), "d": F("0.7")}}
TAB2 = {"g": TAB["g"], "d": {"g": F("0.9"), "d": F("0.8")}}
GRILLE = [F(k, 40) for k in range(41)]
f = lambda x: but(TAB, x, 1)
g = lambda x: but(TAB, x, 0)
h = lambda x: but(TAB2, x, 0)
garantie = lambda x, tab=TAB: min(but(tab, x, y) for y in GRILLE)  # contre tout plongeon, au hasard compris
pire = lambda y: max(but(TAB, x, y) for x in GRILLE)

# Question 1 (stratégies pures)
ok(garantie(0) == F("0.7") == but(TAB, 0, 0) < but(TAB, 0, 1), "toujours à droite : 0.7")
ok(garantie(1) == F("0.6") == but(TAB, 1, 1) < but(TAB, 1, 0), "toujours à gauche : 0.6")
ok(pire(0) == F("0.9") == but(TAB, 1, 0), "gardienne toujours à droite : 0.9")
# Pile ou face
ok(f(F(1, 2)) == F("0.75") and g(F(1, 2)) == F("0.8"), "pile ou face : 0.75 et 0.8")
ok(garantie(F(1, 2)) == F("0.75") > garantie(0) > garantie(1), "garantie 0.75, meilleure que les pures")
ok(all(F("0.75") <= but(TAB, F(1, 2), y) <= F("0.8") for y in GRILLE), "plongeons variés : entre 0.75 et 0.8")
# Dosage
ok(all(f(x) == F("0.9") - F("0.3") * x and g(x) == F("0.7") + F("0.2") * x for x in GRILLE), "f et g réduites")
ok(all(garantie(x) == min(f(x), g(x)) for x in GRILLE), "garantie = la plus petite de f et g")
ok(all(garantie(x) == (g(x) if x <= F("0.4") else f(x)) for x in GRILLE), "la garantie suit g puis f")
haut = max(map(garantie, GRILLE))
ok([x for x in GRILLE if garantie(x) == haut] == [F("0.4")], "x = 0.4 seul maximum")
ok(f(F("0.4")) == g(F("0.4")) == F("0.78"), "garantie 0.78")
# Gardienne et équilibre
ok(all(but(TAB, 1, y) == F("0.9") - F("0.3") * y and but(TAB, 0, y) == F("0.7") + F("0.2") * y for y in GRILLE), "expressions en y")
bas = min(map(pire, GRILLE))
ok([y for y in GRILLE if pire(y) == bas] == [F("0.4")] and pire(F("0.4")) == F("0.78"), "y = 0.4, 0.78")
ok(all(but(TAB, F("0.4"), t) == F("0.78") == but(TAB, t, F("0.4")) for t in GRILLE), "équilibre : aucun gain à changer seule")
# Quatre tirs
p = {"g": F("0.4"), "d": F("0.6")}
issues = {"".join(s): p[s[0]] * p[s[1]] * p[s[2]] * p[s[3]] for s in product("gd", repeat=4)}
ok(sum(issues.values()) == 1 and issues["gdgd"] == issues["dgdg"] == F("0.0576"), "gdgd et dgdg : 0.0576")
alterne = sum(v for s, v in issues.items() if all(a != b for a, b in zip(s, s[1:])))
ok(alterne == F("0.1152") and round(alterne * 100) == 12, "alternance : 0.1152, environ 12 %")
ok(max(TAB["g"]["g"], TAB["d"]["d"]) == F("0.7") < F("0.78"), "tireuse devinée : 0.6 ou 0.7, moins que 0.78")
ok(F(len([0, 1, 2, 3]), 10) == F("0.4"), "chiffres 0 à 3 : 0.4")
# Entraînement (autonome)
ok(all(h(x) == F("0.8") + F("0.1") * x and but(TAB2, x, 1) == f(x) for x in GRILLE), "h réduite, f inchangée")
g2 = lambda x: garantie(x, TAB2)
haut2 = max(map(g2, GRILLE))
ok([x for x in GRILLE if g2(x) == haut2] == [F("0.25")] and g2(F("0.25")) == F("0.825"), "x = 0.25, 0.825")
ok(g2(0) == F("0.8") < F("0.825") and F("0.25") == F(1, 4), "toujours à droite : 0.8 seulement")


# ── Lecture des fichiers ────────────────────────────────────────────────────────
def blocs(t, langue):
    return re.findall(rf"^ *```{langue}\n(.*?)^ *```", t, re.S | re.M)


def brutes(t):
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", t, re.S)
    t = re.sub(r"\$\$.+?\$\$", "", t, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", t) + re.findall(r"\$([^$\n]+)\$", t)


num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
VARIANTES = ("guided", "autonomous")
ok([e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]] == ["P01"], "plan : P01")
ok((DIR / "generic.txt").read_text().strip() == "P01: f,g,h", "generic.txt")
for d in ("md", "sol", "en", "sol-en"):
    ok({q.name for q in (DIR / d).glob("*")} == {f"P01-{v}.md" for v in VARIANTES}, f"fichiers de {d}/")

COURBE = ["f(x) = 0.9-0.3*x sur [0 ; 1]", "g(x) = 0.7+0.2*x sur [0 ; 1]", "données: (0 ; 0.7) ; (0.4 ; 0.78) ; (1 ; 0.6)", "E(0.4 ; 0.78)"]
MOTS = {
    "md": ["stratégie pure", "stratégie mixte", "garantie", "stratégie prudente", "équilibre"],
    "en": ["pure strategy", "mixed strategy", "guarantee", "cautious strategy", "equilibrium"],
}
for v in VARIANTES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(sorted(brutes(lire(fr, v))) == sorted(brutes(lire(en, v))), f"{v} : mêmes formules {fr} / {en}")
    n = [num(lire(d, v)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{v} : même numérotation")
    for d in ("md", "en"):
        t = lire(d, v)
        ok(not any(s in t for s in ("```", "0.78", "0.4", "0.75", "0.25", "0.825")), f"{d}/{v} : ni figure ni réponse dans l'énoncé")
        for mot in MOTS[d]:
            ok(f"**{mot}**" in t, f"{d}/{v} : « {mot} » expliqué")
            if mot != MOTS[d][4]:
                ok(t.index(f"**{mot}**") < t.index("\n1. "), f"{d}/{v} : « {mot} » expliqué avant les questions")
            else:
                ok(t.index(mot) == t.index(f"**{mot}**") + 2, f"{d}/{v} : « {mot} » expliqué à sa première apparition")
        lignes = [re.findall(r"\$([\d.]+)\$", x) for x in t.splitlines() if x.startswith("|")][2:]
        ok([[F(c) for c in li] for li in lignes] == [[TAB[a][b] for b in "gd"] for a in "gd"], f"{d}/{v} : tableau")
    for d in ("sol", "sol-en"):
        cs, arbres = blocs(lire(d, v), "courbe"), blocs(lire(d, v), "probtree")
        ok(len(cs) == 1 and all(x in cs[0] for x in COURBE), f"{d}/{v} : courbe")
        ok(len(arbres) == 1 and re.findall(r":([\d.]+)", arbres[0]) == ["0.5", "0.6", "0.4", "0.5", "0.9", "0.1"], f"{d}/{v} : arbre")
for x, y in ((0, "0.7"), (F("0.4"), "0.78"), (1, "0.6")):
    ok(garantie(x) == F(y), f"point ({x} ; {y}) de la garantie")


# ── Toute relation « = » écrite est recalculée ──────────────────────────────────
def valeur(e, x):
    """Valeur exacte de e quand x (ou y) vaut x ; erreur si l'expression n'est pas lisible."""
    e = e.replace("&", "").replace(r"\,", "").replace(r"\times", "*").replace(" ", "")
    e = re.sub(r"\\dfrac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", e)
    assert re.fullmatch(r"[\d.+\-*/()xyfgh]+", e), f"illisible : {e}"
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    e = re.sub(r"(?<=\))(?=[xy(])", "*", e)
    return eval(e, {"F": F, "f": f, "g": g, "h": h, "x": x, "y": x})


EQUATIONS = {"0.9-0.3x &= 0.7+0.2x": "0.4", "0.9-0.3x &= 0.8+0.1x": "0.25"}  # équations : vraies en la solution seulement
relues = 0
for v in VARIANTES:
    for d in ("md", "en", "sol", "sol-en"):
        for brute in brutes(lire(d, v)):
            if "=" not in brute:
                continue
            corps = re.sub(r"\\(begin|end)\{align\*\}", "", brute).strip()
            sol = next((s for debut, s in EQUATIONS.items() if corps.startswith(debut)), None)
            corps = re.sub(r"\\\\\s*&=", "=", corps)
            for ligne in corps.split(r"\\"):
                m = [c.replace("&", "").strip() for c in ligne.split("=")]
                if m[0] in ("x", "y"):
                    permis = {"x": ("0.4", "0.25", "0.5"), "y": ("0.4",)}[m[0]]
                    ok(len(m) == 2 and m[1] in permis and (sol is None or m[1] == sol), f"{d}/{v} : {ligne}")
                    relues += 1
                    continue
                for t in [F(sol)] if sol else (F(0), F("0.37"), F(1)):
                    vals = [valeur(c, t) for c in m]
                    ok(len(set(vals)) == 1, f"{d}/{v} : {ligne}")
                relues += 1
ok(relues >= 80, f"relations relues : {relues}")

print(f"OK : {nb} assertions ({relues} relations écrites recalculées)")
