"""Vérification des corrigés — « Inéquations : produit et quotient · Pour aller plus loin » (Seconde), P01.

Les égalités, les tableaux de signes et les intervalles sont LUS dans les .md, puis recalculés :
égalités littérales en plusieurs valeurs, signes en des points de chaque intervalle.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import re
from fractions import Fraction as F
from math import inf, isclose, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
VARIANTES = ("guided", "autonomous")
R3 = sqrt(3)
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(d, v):
    return (ICI / d / f"P01-{v}.md").read_text(encoding="utf8")


def sans_code(t):
    return re.sub(r"^ *```.*?^ *```$", "", t, flags=re.S | re.M)


def blocs(t):
    return [re.sub(r"^ +(?=\S)", "", b, flags=re.M) for b in re.findall(r"```variation\n(.*?)```", t, re.S)]


def numeros(t):
    res, q = [], None
    for ligne in sans_code(t).splitlines():
        if m := re.match(r"(\d)\.( |$)", ligne):
            q = m[1]
            res.append((q, ""))
        elif m := re.match(r"   ([a-f])\. ", ligne):
            res.append((q, m[1]))
    return res


def formules(t):
    return re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", sans_code(t), re.S)


# ── Structure, parité français / anglais ─────────────────────────────────────
for v, attendu in (("guided", 6), ("autonomous", 3)):
    ref = numeros(lire("md", v))
    ok([q for q, s in ref if not s] == [str(i + 1) for i in range(attendu)], f"{v} nombre de questions")
    for d in DOSSIERS[1:]:
        ok(numeros(lire(d, v)) == ref, f"{v} même numérotation dans {d}")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(formules(lire(fr, v)) == formules(lire(en, v)), f"{v} mêmes formules {fr} / {en}")
        ok(blocs(lire(fr, v)) == blocs(lire(en, v)), f"{v} mêmes tableaux {fr} / {en}")
    ok(all(not re.search(r"\d,\d|\{,\}", sans_code(lire(d, v))) for d in DOSSIERS), f"{v} décimaux")
    for d in ("md", "en"):
        ok(lire(d, v).count("discriminant") == 1, f"{d}/{v} discriminant : phrase de culture seulement")
    for d in ("sol", "sol-en"):
        ok("discriminant" not in lire(d, v), f"{d}/{v} discriminant absent")
for d in ("md", "en"):
    debuts = [re.split(r"^1\. ", lire(d, v), flags=re.M)[0] for v in VARIANTES]
    ok(debuts[0] == debuts[1] and len(debuts[0]) > 2000, f"{d} même explication dans les deux variantes")
ok((ICI / "generic.txt").read_text() == "", "generic.txt vide")


# ── Lecteur d'expressions ────────────────────────────────────────────────────
def h(t):
    return -5 * t * t + 20 * t + 1


def en_python(expr):
    e = expr.replace("&", "").replace(r"\left", "").replace(r"\right", "").replace(r"\,", "")
    e = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", e)
    e = re.sub(r"\\sqrt\{(\d+)\}", r"R(\1)", e).replace(r"\times", "*").replace(" ", "").strip()
    if not e or not re.fullmatch(r"[\d+\-*/()^xbctABhR]+", e):
        return None
    e = re.sub(r"(?<=[\dxbctAB)])(?=[xbctABhR(])", "*", e)
    return e.replace("^", "**")


def valeur(expr, **env):
    code = en_python(expr)
    if code is None:
        return None
    return eval(code, {"R": sqrt, "h": h, **env})  # noqa: S307 - alphabet contrôlé


ok(valeur("3(x+1)^2-4", x=2) == 23 and valeur(r"\dfrac{b^2}{4}", b=6) == 9, "lecteur de formules")
ok(valeur("h(t)-16", t=2) == 5, "lecteur : h")

# ── Toutes les égalités lues dans les .md ────────────────────────────────────
ENVS = [
    {"x": x, "b": b, "c": c, "t": t, "A": x + 3, "B": 2}
    for x, b, c, t in ((-7, 3, 11, 0.5), (0, -4, 2, 1), (2.5, 6, -1, 3.2), (9, 1, 9, 4))
]
FIXE = re.compile(r"^[xt]=-?(\d+|1[+-]\\sqrt\{3\}|\\dfrac\{b\}\{2\})$")  # « x=-5 » : valeur donnée, pas une égalité
nb_eg = 0
for v in VARIANTES:
    for d in DOSSIERS:
        for f in formules(lire(d, v)):
            f = re.sub(r"\\(begin|end)\{align\*\}", "", f.strip("$~"))
            if "=" not in f or FIXE.match(f.replace(" ", "")) or re.search(r"[<>]|\\geq|\\leq|\\neq", f):
                continue
            precedent = None
            for ligne in f.split(r"\\"):
                cotes = [c.strip(" &\n") for c in ligne.split("=")]
                if not cotes[0]:
                    cotes[0] = precedent
                precedent = cotes[-1]
                for env in ENVS:
                    vals = [valeur(c, **env) for c in cotes]
                    ok(
                        len(vals) > 1 and None not in vals and all(isclose(a, vals[0], abs_tol=1e-9) for a in vals),
                        f"{d}/{v} égalité {ligne} : {vals}",
                    )
                nb_eg += 1
ok(nb_eg > 200, f"égalités réellement lues ({nb_eg})")


# ── Tableaux de signes lus dans les .md ──────────────────────────────────────
def borne(s):
    s = s.strip().replace(r"+\infty", "+inf").replace(r"-\infty", "-inf")
    return {"-inf": -inf, "+inf": inf}.get(s) if "inf" in s else valeur(s)


def points(a, b):
    """Quelques points strictement entre a et b."""
    a, b = (b - 20 if a == -inf else a), (a + 20 if b == inf else b)
    return [a + (b - a) * k / 50 for k in range(1, 50)]


def signe(y):
    return "z" if isclose(y, 0, abs_tol=1e-9) else "+" if y > 0 else "-"


TABLEAUX = {
    ("md", "guided"): ["x^2+6x+5"],
    ("md", "autonomous"): ["x^2+6x+5"],
    ("sol", "guided"): ["x^2-4x-5", "x^2-6x+9", "2x^2+4x-6", "-x^2+6x-8", "x^2-2x-2", "h(t)-16"],
    ("sol", "autonomous"): ["x^2-4x-5", "-x^2+6x-8", "x^2-2x-2", "h(t)-16"],
}
for (d, v), finales in TABLEAUX.items():
    lus = blocs(lire(d, v))
    ok(len(lus) == len(finales), f"{d}/{v} nombre de tableaux")
    for bloc, finale in zip(lus, finales):
        var = re.search(r"variable: (\w)", bloc)[1]
        cles = [c.strip() for c in re.search(r"domain: (.*)", bloc)[1].split(",")]
        bornes = [borne(c) for c in cles]
        ok(bornes == sorted(bornes), f"{finale} : bornes dans l'ordre")
        lignes = re.split(r"^sign: ", bloc, flags=re.M)[1:]
        ok(lignes[-1].splitlines()[0] == finale, f"{d}/{v} dernière ligne {finale}")
        for ligne in lignes:
            nom, *cellules = [x for x in ligne.splitlines() if x.strip()]
            cel = dict(c.rsplit(": ", 1) for c in cellules)
            vus = 0
            for i in range(len(cles) - 1):
                attendu = {signe(valeur(nom, **{var: p})) for p in points(bornes[i], bornes[i + 1])}
                ok(attendu == {cel[f"{cles[i]},{cles[i + 1]}"]}, f"{nom} sur {cles[i]},{cles[i + 1]}")
                vus += 1
            for cle, b in list(zip(cles, bornes))[1:-1]:
                ok((signe(valeur(nom, **{var: b})) == "z") == (cel.get(cle) == "z"), f"{nom} en {cle}")
                vus += cle in cel
            ok(vus == len(cel), f"{nom} : aucune cellule en trop")


# ── Ensembles de solutions ───────────────────────────────────────────────────
def verifie(expr, test, ensemble, var="x", domaine=(-30, 30)):
    """L'ensemble (écriture LaTeX lue au corrigé) est exactement celui des valeurs qui vérifient test."""
    morceaux = []
    for g, a, b, dr in re.findall(r"([\[\]])([^;\[\]]+)\\,;([^;\[\]]+)([\[\]])", ensemble):
        morceaux.append((g == "[", borne(a), borne(b), dr == "]"))
    ok(morceaux, f"intervalles lus dans {ensemble}")

    def dedans(x):
        return any((a < x < b) or (ga and x == a) or (dr and x == b) for ga, a, b, dr in morceaux)

    essais = [domaine[0] + (domaine[1] - domaine[0]) * k / 997 for k in range(998)]
    ok(all(test(valeur(expr, **{var: x})) == dedans(x) for x in essais), f"{expr} : {ensemble}")
    for ga, a, b, dr in morceaux:
        for x, compris in ((a, ga), (b, dr)):
            if abs(x) != inf:
                y = valeur(expr, **{var: x})
                y = 0 if isclose(y, 0, abs_tol=1e-9) else y
                ok(test(y) == compris, f"{expr} borne {x}")


def neg(y):
    return y < 0


def pos(y):
    return y > 0


def pos_nul(y):
    return y >= 0


for v, d, ens, expr, test in (
    *((v, "md", r"]-5\,;-1[", "x^2+6x+5", neg) for v in VARIANTES),
    ("guided", "sol", r"]-1\,;5[", "x^2-4x-5", neg),
    ("guided", "sol", r"]-3\,;1[", "2x^2+4x-6", neg),
    ("guided", "sol", r"]2\,;4[", "-x^2+6x-8", pos),
    ("guided", "sol", r"]-\infty\,;1-\sqrt{3}]\cup[1+\sqrt{3}\,;+\infty[", "x^2-2x-2", pos_nul),
    ("autonomous", "sol", r"]-1\,;5[", "x^2-4x-5", neg),
    ("autonomous", "sol", r"]2\,;4[", "-x^2+6x-8", pos),
    ("autonomous", "sol", r"]1-\sqrt{3}\,;1+\sqrt{3}[", "x^2-2x-2", neg),
):
    ok(ens in lire(d, v), f"{d}/{v} contient {ens}")
    verifie(expr, test, ens)
for v, d, a, b, expr, test in (
    *((v, "md", r"]-\infty\,;-5[", r"]-1\,;+\infty[", "x^2+6x+5", pos) for v in VARIANTES),
    ("autonomous", "sol", r"]-\infty\,;-1[", r"]5\,;+\infty[", "x^2-4x-5", pos),
    ("autonomous", "sol", r"]-\infty\,;2[", r"]4\,;+\infty[", "-x^2+6x-8", neg),
    ("autonomous", "sol", r"]-\infty\,;1-\sqrt{3}[", r"]1+\sqrt{3}\,;+\infty[", "x^2-2x-2", pos),
):
    ok(a in lire(d, v) and b in lire(d, v), f"{d}/{v} contient {a} et {b}")
    verifie(expr, test, a + b)
for v in VARIANTES:
    ok(r"[1\,;3]" in lire("sol", v), f"{v} intervalle du ballon")
    verifie("h(t)-16", pos_nul, r"[1\,;3]", "t", (0, 4))

# ── Résultats énoncés en phrases ─────────────────────────────────────────────
Q = [F(k, 8) for k in range(-240, 241)]
ok(valeur("x^2+6x+5", x=0) == 5 and valeur("x^2+6x+5", x=-3) == -4, "exemple : contrôle")
ok([x for x in Q if x * x - 6 * x + 9 <= 0] == [3], "2a jamais négatif, nul en 3 seulement")
ok(min(x * x + 2 * x + 5 for x in Q) == 4, "2b minimum 4 : toujours strictement positif")
for c in [F(k, 4) for k in range(-40, 80)]:
    ok(all(x * x + 6 * x + c > 0 for x in Q) == (c > 9), f"5b c = {c}")
    ok(9 - 18 + c == c - 9, "5b valeur en x = -3")
for b in range(-10, 11):
    for c in [F(k, 4) for k in range(-20, 110, 3)]:
        mini = F(b * b, 4) - F(b * b, 2) + c  # valeur en x = -b/2
        ok(mini == c - F(b * b, 4) and all(x * x + b * x + c >= mini for x in Q), f"5d minimum b={b} c={c}")
        ok((mini > 0) == (b * b - 4 * c < 0), f"5d condition b={b} c={c}")
ok(2**2 - 4 * 5 == -16, "5d contrôle sur x²+2x+5")
ok(h(1) == h(3) == 16 and 3 - 1 == 2, "6b hauteur 16 aux bornes, 2 secondes")
instants = [F(k, 100) for k in range(401)]
ok(max(map(h, instants)) == 21 and [t for t in instants if h(t) == 21] == [2], "6c maximum 21 en t = 2")
ok(all(h(t) > 0 for t in instants), "modèle : hauteur positive de 0 à 4")
ok(h(0) == h(4) == 1, "modèle : 1 mètre au départ et à 4 secondes")

print(f"OK : {nb} assertions ({nb_eg} égalités lues dans les .md)")
