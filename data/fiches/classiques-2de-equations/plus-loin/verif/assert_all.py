"""Vérification des corrigés — « Équations : premier degré · Pour aller plus loin » (Seconde), P01.

Solutions retrouvées par énumération complète des entiers, sans passer par les équations réduites.
Les programmes et les tableaux sont LUS dans les .md ; toutes les égalités numériques sont recalculées.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import contextlib
import io
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
VARIANTES = ("guided", "autonomous")
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(d, v):
    return (ICI / d / f"P01-{v}.md").read_text(encoding="utf8")


def sans_code(t):
    return re.sub(r"^ *```.*?^ *```$", "", t, flags=re.S | re.M)


def programmes(t):
    return [textwrap.dedent(c) for _, c in re.findall(r"^( *)```python\n(.*?)^\1```$", t, re.S | re.M)]


def sortie(code):
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(code, {})  # noqa: S102 - code de la fiche elle-même
    return [tuple(map(int, li.split())) for li in tampon.getvalue().splitlines()]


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


def tableau(t):
    """Lignes du dernier tableau numérique du texte."""
    lignes = re.findall(r"^ *\|((?: \$\d+\$ \|)+)$", t, re.M)
    return [tuple(map(int, re.findall(r"\d+", li))) for li in lignes]


# ── Structure, parité français / anglais ─────────────────────────────────────
for v, attendu in (("guided", 6), ("autonomous", 4)):
    ref = numeros(lire("md", v))
    ok([q for q, s in ref if not s] == [str(i + 1) for i in range(attendu)], f"{v} nombre de questions")
    for d in DOSSIERS[1:]:
        ok(numeros(lire(d, v)) == ref, f"{v} même numérotation dans {d}")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(sorted(formules(lire(fr, v))) == sorted(formules(lire(en, v))), f"{v} mêmes formules {fr} / {en}")
        ok(re.findall(r"`[^`\n]+`", lire(fr, v)) == re.findall(r"`[^`\n]+`", lire(en, v)), f"{v} même code {fr}")
    ok(all(not re.search(r"\d,\d|\{,\}", lire(d, v)) for d in DOSSIERS), f"{v} décimaux avec un point")
ok((ICI / "generic.txt").read_text() == "", "generic.txt vide")

# ── Égalités numériques et égalités littérales lues dans les .md ─────────────
VARS = "abcxyzuvwkmpnt"


def en_python(expr):
    e = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", expr)
    e = e.replace(r"\times", "*").replace("&", "").strip()
    if not e or not re.fullmatch(rf"[\d.+\-*/() {VARS}]+", e):
        return None
    e = re.sub(r"\d+\.\d+|\d+", lambda m: f"F('{m[0]}')", e)
    e = re.sub(rf"(?<=[\){VARS}])\s*(?=[\({VARS}F])", "*", e)
    return e


def valeur(expr, **env):
    code = en_python(expr)
    if code is None or (set(re.findall(rf"[{VARS}]", code)) - set(env)):
        return None
    return eval(code, {"F": F, **env})  # noqa: S307 - alphabet contrôlé


ok(valeur(r"5\times4+3\times18+\dfrac{78}{3}") == 100 and valeur("4(25-y)", y=F(18)) == 28, "lecteur de formules")

# Une solution du problème correspondant rend vraies les égalités écrites avec ces lettres.
SOLUTION = [
    {"a": F(a), "b": F(6 - 3 * a / 2), "c": F(4 + a / 2), "x": F(4 * k), "y": F(25 - 7 * k), "z": F(75 + 3 * k),
     "k": F(k), "u": F(u), "v": F(20 - 19 * u / 5), "w": F(80 + 14 * u / 5)}
    for a, k, u in ((0, 0, 0), (2, 1, 5), (4, 2, 0), (2, 3, 5))
]
# Égalités qui fixent une valeur (« x=1 »), données ou refusées (« 6m+9p=100 ») : traitées plus bas.
HORS = re.compile(r"^([a-z])=\d+$|^6m\+9p=100$|^n=(8|9|10)\+3t$|^y=25-(1\.75|3\.5)=|^5v=100|^[vw]=[\d-]+=\d+$")
nb_num = nb_lit = 0
for v in VARIANTES:
    for d in DOSSIERS:
        for f in formules(lire(d, v)):
            f = re.sub(r"\\(begin|end)\{align\*\}", "", f.strip("$~"))
            precedent = None
            for ligne in f.split(r"\\"):
                cotes = [c.strip(" &\n") for c in ligne.split("=")]
                if len(cotes) > 1 and not cotes[0]:
                    cotes[0] = precedent
                precedent = cotes[-1]
                if len(cotes) < 2 or re.search(r"[<>]|\\geq|\\leq|\\approx", ligne):
                    continue
                num = [x for x in map(valeur, cotes) if x is not None]
                if len(num) > 1:
                    ok(len(set(num)) == 1, f"{d}/{v} égalité {ligne}")
                    nb_num += 1
                if HORS.match("=".join(cotes)) or len(num) == len(cotes):
                    continue
                if re.search(r"[mpt]", re.sub(r"\\[a-z]+", "", "=".join(cotes))):
                    env = [{"m": F(m), "p": F(p)} for m in range(5) for p in range(5)]
                else:
                    env = SOLUTION
                for s in env:
                    vals = [valeur(c, **s) for c in cotes]
                    ok(None not in vals and len(set(vals)) == 1, f"{d}/{v} égalité littérale {ligne} : {vals}")
                nb_lit += 1
ok(nb_num > 60 and nb_lit > 100, f"égalités réellement lues ({nb_num}, {nb_lit})")

# ── Exemple des fruits ───────────────────────────────────────────────────────
fruits = [(a, b, 10 - a - b) for a in range(11) for b in range(11 - a) if 4 * a + 3 * b + 10 - a - b == 22]
ok(fruits == [(0, 6, 4), (2, 3, 5), (4, 0, 6)], "exemple : trois solutions")
for d in ("md", "en"):
    for v in VARIANTES:
        ok(tableau(lire(d, v)) == fruits, f"{d}/{v} tableau de l'exemple")

# ── Les cent volailles : énumération complète des triplets ───────────────────
volailles = [
    (x, y, 100 - x - y)
    for x in range(101)
    for y in range(101 - x)
    if 5 * x + 3 * y + F(100 - x - y, 3) == 100
]
ok(volailles == [(0, 25, 75), (4, 18, 78), (8, 11, 81), (12, 4, 84)], "2 / 4b les quatre solutions")
ok((4, 18, 78) in volailles, "1b l'achat donné convient")
ok(all(z % 3 == 0 for *_, z in volailles), "4b poussins multiples de 3")
ok(sum(x >= 1 for x, *_ in volailles) == 3, "4b trois solutions avec un coq")
for d in ("sol", "sol-en"):
    for v in VARIANTES:
        ok(tableau(lire(d, v)) == [(k, *s) for k, s in enumerate(volailles)], f"{d}/{v} tableau")
        for x, y, z in volailles:
            ok(f"{5 * x}+{3 * y}+{z // 3} &= 100" in lire(d, v), f"{d}/{v} prix de {x, y, z}")
paires = [(x, y) for x in range(101) for y in range(101)]
ok([(x, y) for x, y in paires if 7 * x + 4 * y == 100] == [s[:2] for s in volailles], "2b équation réduite équivalente")
ok(25 - F(7, 4) == F("23.25") and 25 - F(14, 4) == F("21.5"), "2c y pour x=1 et x=2")
ok(all(7 * x + 4 * (25 - 7 * x / 4) == 100 for x in (F(i, 7) for i in range(-50, 50))), "2c tout réel x convient")
ok(all((7 * x) % 4 or x % 4 == 0 for x in range(500)), "3b 7x multiple de 4 donc x aussi")
ok([k for k in range(100) if 25 - 7 * k >= 0] == [0, 1, 2, 3], "4a valeurs de k")
ok(round(25 / 7, 2) == 3.57 and round(100 / 3, 1) == 33.3 and round(100 / 19, 2) == 5.26, "valeurs approchées")
ok(max(x for x in range(101) if 5 * x <= 100) == 20, "4c range(21)")
ok(max(y for y in range(101) if 3 * y <= 100) == 33, "4c range(34)")

# ── Les bœufs ────────────────────────────────────────────────────────────────
boeufs = [
    (u, v, 100 - u - v)
    for u in range(101)
    for v in range(101 - u)
    if 10 * u + 3 * v + F(100 - u - v, 2) == 100
]
ok(boeufs == [(0, 20, 80), (5, 1, 94)], "3 / 5c les deux solutions")
ok([(u, v) for u, v in paires if 19 * u + 5 * v == 100] == [s[:2] for s in boeufs], "5a équation réduite")
ok(all((19 * u) % 5 or u % 5 == 0 for u in range(500)), "5b u multiple de 5")
ok(all(w % 2 == 0 for *_, w in boeufs) and sum(min(s) >= 1 for s in boeufs) == 1, "5c pairs, une seule complète")
ok([u for u in range(0, 101, 5) if 19 * u <= 100] == [0, 5], "5c u=0 ou u=5")
ok(max(u for u in range(101) if 10 * u <= 100) == 10, "5d range(11)")

# ── Programmes ───────────────────────────────────────────────────────────────
for enonce, corrige in (("md", "sol"), ("en", "sol-en")):
    (p1,), (p2,) = programmes(lire(enonce, "guided")), programmes(lire(corrige, "guided"))
    ok(all(len(li) <= 45 for li in (p1 + p2).splitlines()), "lignes de 45 au plus")
    ok(sortie(p1) == volailles, f"{enonce} programme des volailles")
    ok(sortie(p2) == boeufs, f"{corrige} programme des bœufs")
    affiche = [tuple(map(int, s.split())) for s in re.findall(r"`(\d+ \d+ \d+)`", lire(corrige, "guided"))]
    ok(affiche == volailles + boeufs, f"{corrige} affichages recopiés")
ok(programmes(lire("md", "guided")) == programmes(lire("en", "guided")), "même programme FR / EN")
ok(programmes(lire("sol", "guided")) == programmes(lire("sol-en", "guided")), "même corrigé FR / EN")
ok(all("```" not in lire(d, "autonomous") for d in DOSSIERS), "autonome sans programme")

# ── Les timbres ──────────────────────────────────────────────────────────────
ok(all(6 * m + 9 * p != 100 for m in range(20) for p in range(20)), "6a 100 impossible")
ok(100 == 3 * 33 + 1, "6a 100 non multiple de 3")
possibles = {3 * i + 5 * j for i in range(700) for j in range(400)}
ok([n for n in range(1, 2001) if n not in possibles] == [1, 2, 4, 7], "6b les montants impossibles")
ok({3, 5, 6, 8, 9, 10} <= possibles, "6b petits montants possibles")
for n in range(8, 2001):
    t, r = divmod(n - 8, 3)
    assert n == (8, 9, 10)[r] + 3 * t and t >= 0, n
ok(True, "6c disjonction de cas, n de 8 à 2000")
ok(100 == 2 * 5 + 30 * 3 and divmod(100 - 8, 3) == (30, 2), "6c exemple n=100")

print(f"OK : {nb} assertions ({nb_num} égalités numériques, {nb_lit} littérales lues dans les .md)")
