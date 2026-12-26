"""Vérification des résultats des corrigés — « Inéquations : produit et quotient · Grands classiques » (2de).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), en calcul exact.
Le programme Python est LU dans les énoncés et exécuté. Toutes les relations numériques, tous les calculs
en colonne et tous les tableaux de signes sont relus dans les textes. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-tableaux-signes/classiques/verif/assert_all.py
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
CORRIGES = ("sol", "sol-en")
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langage):
    motif = rf"^[ ]*```{langage}\n(.*?)^[ ]*```"
    return [textwrap.dedent(b) for b in re.findall(motif, lire(dossier, nom), re.S | re.M)]


def formules(texte):
    """Formules $$…$$ puis ~…~ et $…$ (triées : l'ordre des mots change d'une langue à l'autre)."""
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    affichees = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return affichees, sorted(re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte))


def S(x):
    return x + 1 / F(x)


# ── Lecture d'une formule : LaTeX ou notation maison → calcul exact ─────────
SIGNES = {"=": operator.eq, "<": operator.lt, ">": operator.gt, "<=": operator.le, ">=": operator.ge}


def en_python(g):
    g = g.replace("\\left", "").replace("\\right", "").replace("\\times", "*")
    while (h := re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", g)) != g:
        g = h
    g = g.replace(" ", "").replace("^", "**")
    g = re.sub(r"(?<=[\w)])(?=[a-zA-Z(])", "*", g).replace("S*(", "S(")
    g = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", g)
    return re.sub(r"\*\*F\('(\d)'\)", r"**\1", g)


def relation(f):
    """« membre signe membre… » → ([membres en Python], [signes]) ; None si ce n'est pas un calcul."""
    g = f.replace("\\leqslant", "<=").replace("\\geqslant", ">=").replace("&", "")
    morceaux = [en_python(m) for m in re.split(r"(<=|>=|=|<|>)", g)[::2]]
    if any(re.search(r"[\\\[\]{},;]", m) for m in morceaux):
        return None
    return morceaux, re.findall(r"<=|>=|=|<|>", g)


def lettres(membres):
    return set(re.findall(r"(?<![A-Za-z'])[a-zA-Z](?![A-Za-z'(])", " ".join(membres)))


def valeur(membre, **v):
    return eval(membre, {"F": F, "S": S}, v)


def vraie(rel, **v):
    membres, signes = rel
    val = [valeur(m, **v) for m in membres]
    return all(SIGNES[s](a, b) for a, s, b in zip(val, signes, val[1:]))


# ── Fichiers : FR et EN au complet, mêmes programmes, formules, tableaux, numéros ───────
plan = json.loads((DIR / "plan.json").read_text())
ok([x["key"] for x in plan["exercises"]] == ["C02", "C01"], "plan : C02 puis C01")
NOMS = ["C02-guided", "C02-autonomous", "C01-guided", "C01-autonomous"]
TABLEAUX = {"C02-guided": 3, "C02-autonomous": 4, "C01-guided": 2, "C01-autonomous": 2}
for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == set(NOMS), f"fichiers de {d}/")
ok((DIR / "generic.txt").read_text().split() == ["C01:", "S"], "generic.txt")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def lignes_tableau(d, nom):
    return [x.strip() for x in lire(d, nom).splitlines() if x.strip().startswith("|")]


for nom in NOMS:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        ok(blocs(fr, nom, "variation") == blocs(en, nom, "variation"), f"{nom} tableaux de signes {fr} = {en}")
        ok(lignes_tableau(fr, nom) == lignes_tableau(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
    ok(len(blocs("md", nom, "python")) == (nom == "C02-guided"), f"{nom} programme")
    ok(len(blocs("sol", nom, "variation")) == TABLEAUX[nom], f"{nom} nombre de tableaux de signes")
    ok(not blocs("md", nom, "variation") and not blocs("md", nom, "courbe"), f"{nom} énoncé sans tableau ni courbe")
    ok(num(lire("md", nom)) == num(lire("en", nom)) == num(lire("sol-en", nom)), f"{nom} numérotation EN")
    ok(num(lire("md", nom)) == num(lire("sol", nom)), f"{nom} numérotation énoncé = corrigé")
    questions = [int(x[0]) for x in num(lire("md", nom)) if x[0].isdigit()]
    ok(questions == list(range(1, len(questions) + 1)), f"{nom} questions dans l'ordre")
    ok(len(questions) == (6 if "guided" in nom else 4), f"{nom} nombre de questions")

# ── Relations numériques écrites dans les textes : toutes recalculées ───────
FAUSSES = {("C02-guided", r"2\leqslant1")}  # inégalité dite fausse dans le texte
numeriques = 0
for d, nom in product(DOSSIERS, NOMS):
    affichees, lignes = formules(lire(d, nom))
    for f in lignes + [b for b in affichees if "align" not in b]:
        rel = relation(f)
        if rel and rel[1] and not lettres(rel[0]):
            ok(vraie(rel) != ((nom, f) in FAUSSES), f"{d}/{nom} : {f}")
            numeriques += 1
ok(numeriques == 72, f"toutes les relations numériques relues : {numeriques}")

# ── Calculs en colonne : chaînes d'égalités, inéquations équivalentes ───────
ESSAIS = [F(k, 8) for k in range(-96, 97) if k not in (0, 24)]
chaines = resolutions = 0
for d, nom in product(CORRIGES, NOMS):
    for bloc in formules(lire(d, nom))[0]:
        if "align" not in bloc:
            continue
        lignes = [x.strip() for x in re.search(r"\}(.*)\\end", bloc, re.S)[1].split("\\\\")]
        rels = [relation(x) for x in lignes]
        ok(all(rels), f"{d}/{nom} bloc lisible : {bloc}")
        if all(x.startswith("&") for x in lignes[1:]):  # une seule chaîne d'égalités
            rel = [m for r in rels for m in r[0] if m], [s for r in rels for s in r[1]]
            ok(set(rel[1]) == {"="}, f"{d}/{nom} chaîne d'égalités")
            ok(all(vraie(rel, x=x, a=abs(x), b=F(7, 3)) for x in ESSAIS), f"{d}/{nom} chaîne : {bloc}")
            chaines += 1
        else:  # une inéquation par ligne : mêmes solutions
            positifs = "20" in lignes[0]  # l'enclos : x > 0
            essais = [x for x in ESSAIS if x > 0 or not positifs]
            verite = [[vraie(r, x=x) for x in essais] for r in rels]
            ok(all(v == verite[0] for v in verite) and 0 < sum(verite[0]) < len(essais), f"{d}/{nom} : {bloc}")
            resolutions += 1
ok((chaines, resolutions) == (34, 10), f"tous les blocs relus : {chaines}, {resolutions}")

# ── Tableaux de signes : chaque cellule recalculée, ligne du bas = règle des signes ─────
cellules = 0
for d, nom in product(CORRIGES, NOMS):
    for bloc in blocs(d, nom, "variation"):
        bornes = re.search(r"^domain: (.*)$", bloc, re.M)[1].split(", ")
        points = [b for b in bornes if "inf" not in b]
        intervalles = [f"{a},{b}" for a, b in zip(bornes, bornes[1:])]
        for ligne in re.split(r"^sign: ", bloc, flags=re.M)[1:]:
            nom_ligne, *reste = ligne.strip().splitlines()
            lu = dict(re.split(r": ", x.strip()) for x in reste)
            expr = en_python(nom_ligne)
            ok([c for c in lu if "," in c] == intervalles, f"{nom} {nom_ligne} : tous les intervalles")
            for c in intervalles:
                a, b = c.split(",")
                g = F(b) - 5 if a == "-inf" else F(a)
                h = F(a) + 5 if b == "+inf" else F(b)
                dedans = [g + (h - g) * F(k, 9) for k in range(1, 9)]
                ok({valeur(expr, x=x) > 0 for x in dedans} == {lu[c] == "+"}, f"{nom} {nom_ligne} sur {c}")
                cellules += 1
            for p in points:
                if p == "0" and bornes[0] == "0":
                    continue  # bord du tableau de l'enclos, où x = 0 n'est pas permis
                try:
                    attendu = "z" if valeur(expr, x=F(p)) == 0 else None
                except ZeroDivisionError:
                    attendu = "||"
                ok(lu.get(p) == attendu, f"{nom} {nom_ligne} en {p}")
                cellules += 1

# ── Ensembles de solutions : comparés à l'inéquation de départ ──────────────
EPS = F(1, 1000)


def solutions(condition, attendu, interdits=(), positifs=False):
    bords = {b + e for b in (-5, -4, -1, 0, F(1, 2), 1, 2, 3, 9) for e in (-EPS, 0, EPS)}
    essais = [x for x in set(ESSAIS) | bords | {F(3)} if x not in interdits and (x > 0 or not positifs)]
    return all(condition(x) == attendu(x) for x in essais)


def ecrit(ensemble, *noms):
    return all(ensemble in lire(d, n) for d in CORRIGES for n in noms)


C02, C01 = ("C02-guided", "C02-autonomous"), ("C01-guided", "C01-autonomous")
ok(solutions(lambda x: 1 / F(x) <= 1, lambda x: x < 0 or x >= 1, {0}), "C02 1/x ≤ 1")
ok(ecrit(r"$]-\infty\,;0[\,\cup\,[1\,;+\infty[$", *C02), "C02 ensemble 1")
ok(solutions(lambda x: (2 * x + 1) / F(x - 3) >= 1, lambda x: x <= -4 or x > 3, {3}), "C02 (2x+1)/(x−3) ≥ 1")
ok(ecrit(r"$]-\infty\,;-4]\,\cup\,]3\,;+\infty[$", *C02), "C02 ensemble 2")
ok(solutions(lambda x: x * x > 3 * x, lambda x: x < 0 or x > 3), "C02 x² > 3x")
ok(ecrit(r"$]-\infty\,;0[\,\cup\,]3\,;+\infty[$", *C02), "C02 ensemble 3")
ok(solutions(lambda x: 4 / F(x * x + 1) >= 2, lambda x: -1 <= x <= 1), "C02 4/(x²+1) ≥ 2")
ok(ecrit(r"$[-1\,;1]$", *C02), "C02 ensemble 4")
ok(solutions(lambda x: S(x) <= F(5, 2), lambda x: x < 0 or F(1, 2) <= x <= 2, {0}), "C01 S(x) ≤ 5/2")
ok(ecrit(r"$]-\infty\,;0[\,\cup\left[\dfrac{1}{2}\,;2\right]$", *C01), "C01 ensemble 1")
ok(solutions(lambda x: 2 * (x + 9 / F(x)) <= 20, lambda x: 1 <= x <= 9, positifs=True), "C01 enclos, 20 m")
ok(ecrit(r"$[1\,;9]$", *C01), "C01 ensemble 2")

# ── C02 : l'erreur classique ────────────────────────────────────────────────
ok([1 / F(x) <= 1 for x in (2, F(1, 2), -1)] == [True, False, True], "C02 tests 2, 1/2, −1")
ok(1 / F(-1) <= 1 and not -1 >= 1, "C02 contre-exemple −1")
ok(all(1 / F(x) <= 1 and not x >= 1 for x in ESSAIS if x < 0), "C02 tout négatif est un contre-exemple")
ok((2 * 5, 3 * 5, 2 * -5, 3 * -5) == (10, 15, -10, -15) and 10 < 15 and -10 > -15, "C02 2 < 3 multiplié")
ok(solutions(lambda x: 2 * x + 1 >= x - 3, lambda x: x >= -4), "C02 multiplication sans réfléchir : x ≥ −4")
q = lambda x: F(2 * x + 1, x - 3)  # noqa: E731
ok(q(0) == F(-1, 3) < 1 and 0 >= -4, "C02 0 ne convient pas")
ok(q(-5) == F(9, 8) >= 1 and not -5 >= -4, "C02 −5 convient")
ok((-1) ** 2 == 1 > 3 * -1 == -3 and not -1 > 3, "C02 −1 perdue par la division")
ok([x for x in range(-50, 51) if x * x == 3 * x] == [0, 3], "C02 x² = 3x : 0 et 3")
ok(solutions(lambda x: 1 / F(x) <= 1, lambda x: x * (x - 1) >= 0, {0}), "C02 copie réparée : x(x − 1) ≥ 0")

for d in ("md", "en"):
    programme = blocs(d, "C02-guided", "python")[0]
    ok(all(len(x) <= 45 for x in programme.splitlines()), f"C02 {d} lignes Python ≤ 45 caractères")
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(programme, espace)
    affiches = sortie.getvalue().split()
    ok(affiches == [str(k / 10) for k in range(-30, 0)], f"C02 {d} affichage")
    ok(len(affiches) == 30 and affiches[:2] == ["-3.0", "-2.9"] and affiches[-1] == "-0.1", f"C02 {d} 30 nombres")
    ok("-0.1" not in lire(d, "C02-guided") and "30~" not in lire(d, "C02-guided"), f"C02 {d} énoncé sans réponse")
    ok(espace["vraie"](-1) is True and espace["copie"](-1) is False, f"C02 {d} True et False")
    try:
        espace["vraie"](0)
        ok(False, "C02 1 / 0 devrait échouer")
    except ZeroDivisionError:
        ok(True, "C02 division par zéro")
ok(len([k for k in range(-30, 31) if k != 0]) == 60, "C02 60 nombres testés")

# ── C01 : un nombre plus son inverse ────────────────────────────────────────
ok(S(3) == F(10, 3), "C01 exemple 10/3")
ok([S(x) for x in (F(1, 4), F(1, 2), 1, 2, 4)] == [F(17, 4), F(5, 2), 2, F(5, 2), F(17, 4)], "C01 tableau")
ligne = r"| $S(x)$ | $\dfrac{17}{4}$ | $\dfrac{5}{2}$ | $2$ | $\dfrac{5}{2}$ | $\dfrac{17}{4}$ |"
ok(ecrit(ligne, "C01-guided"), "C01 tableau écrit")
ok(all("17" not in lire(d, n) for d in ("md", "en") for n in C01), "C01 énoncé sans réponse")
ok(all(S(1 / x) == S(x) for x in ESSAIS), "C01 S(1/x) = S(x)")
ok(S(-2) == F(-5, 2) < 2 and S(-1) == -2, "C01 S(−2) = −5/2, S(−1) = −2")
ok(all(S(x) - 2 == (x - 1) ** 2 / x and S(x) + 2 == (x + 1) ** 2 / x for x in ESSAIS), "C01 identités")
ok(all(S(x) >= 2 and (S(x) == 2) == (x == 1) for x in ESSAIS if x > 0), "C01 minimum 2 en 1")
ok(all(S(x) <= -2 and (S(x) == -2) == (x == -1) for x in ESSAIS if x < 0), "C01 S ≤ −2, égalité en −1")
ok(not any(-2 < S(x) < 2 for x in ESSAIS), "C01 aucune valeur entre −2 et 2")
ok(all((2 * x - 1) * (x - 2) == 2 * x * x - 5 * x + 2 for x in ESSAIS), "C01 (2x − 1)(x − 2)")
ok(all(S(x) - F(5, 2) == (2 * x - 1) * (x - 2) / (2 * x) for x in ESSAIS), "C01 S(x) − 5/2")
ok(S(F(1, 2)) == S(2) == F(5, 2) and S(4) > F(5, 2), "C01 bornes 1/2 et 2")
for d, n in product(CORRIGES, C01):
    courbe = blocs(d, n, "courbe")
    ok(len(courbe) == 1 and "S(x) = x+1/x " in courbe[0] and "description:" in courbe[0], f"C01 courbe {d}/{n}")
    ok("g(x) = 2 " in courbe[0] and "h(x) = -2 " in courbe[0], f"C01 droites {d}/{n}")

perimetre = lambda x: 2 * (x + 9 / F(x))  # noqa: E731
ok(perimetre(3) == 12 and 9 / F(3) == 3, "C01 carré de côté 3, périmètre 12")
ok(all(x + 9 / x - 6 == (x - 3) ** 2 / x for x in ESSAIS), "C01 x + 9/x − 6")
ok(all(perimetre(x) > 12 for x in ESSAIS if x > 0), "C01 périmètre minimal 12 (3 exclu des essais)")
ok(perimetre(1) == perimetre(9) == 20, "C01 bornes 1 et 9")

ok((F(25, 20), F(20, 25)) == (F("1.25"), F("0.8")) and S(F(25, 20)) == F("2.05"), "C01 balance : 2.05 kg")
ok((F("2.05") - 2) * 1000 == 50, "C01 50 g de plus")
for a, b in product(range(1, 30), repeat=2):
    m1, m2 = F(a, b), F(b, a)
    assert 1 * a == m1 * b and 1 * b == m2 * a  # équilibre des deux pesées
    assert m1 + m2 == S(F(a, b)) >= 2 and (m1 + m2 == 2) == (a == b)
    assert (a + b) * (F(1, a) + F(1, b)) == 2 + m1 + m2 >= 4
ok(True, "C01 balance : S(a/b) ≥ 2, égalité si a = b ; (a + b)(1/a + 1/b) ≥ 4")

print(
    f"OK : {nb} assertions, dont {numeriques} relations numériques, {chaines} calculs en chaîne, "
    f"{resolutions} résolutions et {cellules} cellules de tableaux de signes relus dans les textes"
)
