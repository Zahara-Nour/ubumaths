"""Vérification des résultats des corrigés — « Généralités sur les fonctions · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les programmes Python sont LUS
dans les .md et exécutés ; celui à trous de l'énoncé est comparé ligne à ligne à celui du corrigé. Les formules qui
tracent les quatre courbes de C01 sont LUES dans la figure de l'énoncé et comparées au volume réel de chaque vase,
lui aussi lu dans la figure des coupes. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-notion-fonction/classiques/verif/assert_all.py
"""

import json
import math
import re
import textwrap
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    return [
        textwrap.dedent(b)
        for b in re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


def lancer(code):
    espace = {}
    exec(code, espace)
    return espace


def meme_squelette(trous, complet):
    a, b = trous.splitlines(), complet.splitlines()
    return len(a) == len(b) and all(
        re.fullmatch(".+".join(re.escape(m) for m in x.split("......")), y) if "......" in x else x == y
        for x, y in zip(a, b)
    )


def formules(texte):
    """Formules portant un nombre ou une relation (les lettres seules changent d'une langue à l'autre)."""
    texte = re.sub(r"\\text\{[^}]*\}", "", texte)
    toutes = re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$\$?([^$\n]+)\$", texte)
    return sorted(f for f in toutes if re.search(r"[\d=<>]", f))


def tableaux(dossier, nom):
    """Cellules numériques des tableaux ; une ligne sans nombre est ignorée."""
    lignes = [x for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[float(v) for v in re.findall(r"\$(\d+(?:\.\d+)?)\$", x)] for x in lignes]
    return [c for c in cellules if c]


def ecrit(nom, *morceaux):
    """Les résultats vérifiés sont bien ceux qui sont écrits dans les deux corrigés."""
    for d in ("sol", "sol-en"):
        t = lire(d, nom)
        for m in morceaux:
            ok(m in t, f"{d}/{nom} : « {m} » écrit")


# ── Fichiers : FR et EN au complet, mêmes programmes, formules, tableaux et figures ─────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : C01 à C03")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
sans_mots = lambda b: re.sub(r"^description:.*$", "", b, flags=re.M).replace('"courbe ', '"graph ')
num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for genre in ("figure", "courbe"):
            f, e = ([sans_mots(b) for b in blocs(d, nom, genre)] for d in (fr, en))
            ok(f == e, f"{nom} blocs {genre} {fr} = {en}")
        for bloc in blocs(fr, nom, "python"):
            ok(all(len(x) <= 45 for x in bloc.splitlines()), f"{nom} lignes Python ≤ 45 caractères")
    ok(num(lire("md", nom)) == num(lire("sol", nom)) == num(lire("en", nom)) == num(lire("sol-en", nom)), f"{nom} numérotation")
    ok(len([x for x in num(lire("md", nom)) if x[0].isdigit()]) <= 6, f"{nom} au plus 6 questions")

# Égalités et comparaisons purement numériques écrites dans ~…~ et $…$ : toutes recalculées.
egalites = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        t = lire(d, nom)
        for f in re.findall(r"~([^~\n]+)~", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t):
            g = f.replace("^", "**")
            if re.fullmatch(r"[\d.+\-*/()<>= ]+", g) and re.search(r"[<>=]", g):
                ok(eval(re.sub(r"(?<![<>=])=(?!=)", "==", g)), f"{d}/{nom} : {f}")
                egalites += 1
ok(egalites >= 100, "relecture des égalités : les 100 repérées à l'écriture (garde contre un repérage cassé)")

# ── C01 vases ──────────────────────────────────────────────────────────────
ok(50 * 20 == 1000 and 1000 / 20 == 50, "C01 cylindre : 1 000 cm³, 50 s")
ok(all(proche(50 * (0.4 * t), 20 * t) and proche(100 * (0.2 * t), 20 * t) for t in range(51)), "C01 h(t) = 0.4t puis 0.2t")
ok(proche(0.4 * 50, 20), "C01 point (50 ; 20)")
ok(100 * 10 / 50 == 20 and 25 * 10 / 50 == 5, "C01 deux cylindres : 20 s puis 5 s")


def h2(t):
    v = 50 * t
    return v / 100 if v <= 1000 else 10 + (v - 1000) / 25


ok(all(proche(h2(t / 4), 0.5 * t / 4) for t in range(81)), "C01 0.5t sur [0 ; 20]")
ok(all(proche(h2(20 + t / 4), 2 * (20 + t / 4) - 30) for t in range(21)), "C01 2t − 30 sur [20 ; 25]")
ok(h2(22) == 14 and all(h2(t / 8) != 14 for t in range(201) if t != 176), "C01 antécédent de 14 : 22 seulement")
ok(h2(20) == 10 and 20 / 25 == 0.8 and h2(25) == 20, "C01 mi-hauteur à 80 % de la durée")
ok("données: (0 ; 0) ; (20 ; 10) ; (25 ; 20)" in blocs("sol", "C01-guided", "courbe")[0], "C01 courbe tracée")

# Les quatre vases : profils lus dans la figure des coupes, courbes lues dans les deux repères.
figs = blocs("md", "C01-guided", "figure")
ok(figs == blocs("md", "C01-autonomous", "figure"), "C01 mêmes figures dans les deux variantes")
coupes = next(f for f in figs if '"D"' in f)
centres = {n: float(x) for x, n in re.findall(r'texte\((\S+), \S+, "([ABCD])"\)', coupes)}
traits = [tuple(map(float, s)) for s in re.findall(
    r"segment\(point\((\S+), (\S+), visible=faux\), point\((\S+), (\S+), visible=faux\)", coupes)]


def rayon(vase, z):
    """Rayon du vase à la hauteur z, lu sur le bord droit de sa coupe."""
    for x1, y1, x2, y2 in traits:
        if y1 != y2 and 0 < x1 - centres[vase] < 4 and y1 <= z <= y2:
            return x1 - centres[vase] + (x2 - x1) * (z - y1) / (y2 - y1)
    raise ValueError(vase, z)


def volume(vase, z, pas=1200):
    """Volume sous la hauteur z (Simpson, exact sur chaque tronc de cône : aire du second degré en z)."""
    total, bornes = 0, [0] + [b for b in (6, 12) if b < z] + [z]
    for a, b in zip(bornes, bornes[1:]):
        eps = 1e-9 if b > a else 0
        total += (b - a) / 6 * (rayon(vase, a + eps) ** 2 + 4 * rayon(vase, (a + b) / 2) ** 2 + rayon(vase, b - eps) ** 2)
    return total


courbes = {}
for f in figs:
    for (lettre, expr), numero in zip(re.findall(r"    ([PQ])\[i\] = point\((.+), i/2, visible=faux\)", f),
                                      re.findall(r'"courbe (\d)"', f)):
        courbes[int(numero)] = expr.replace("^", "**")
ok(sorted(courbes) == [1, 2, 3, 4], "C01 quatre courbes numérotées de 1 à 4")
association = {1: "B", 2: "D", 3: "A", 4: "C"}
for n, expr in courbes.items():
    instants = {v: [12 * volume(v, i / 2) / volume(v, 12) for i in range(25)] for v in "ABCD"}
    trace = [eval(expr, {"abs": abs, "i": i}) for i in range(25)]
    ok([v for v in "ABCD" if all(proche(a, b, 1e-6) for a, b in zip(trace, instants[v]))] == [association[n]],
       f"C01 courbe {n} = vase {association[n]} et lui seul")
for d, mot, sep in (("sol", "Courbe", " : vase"), ("sol-en", "Graph", ": vase")):
    for nom in ("C01-guided", "C01-autonomous"):
        for n, v in association.items():
            ok(f"**{mot} ~{n}~{sep} {v}.**" in lire(d, nom), f"{d}/{nom} courbe {n} : {v}")


def hauteur(expr, t):
    a, b = 0.0, 24.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if eval(expr, {"abs": abs, "i": m}) < t else (a, m)
    return a / 2


ok([round(hauteur(courbes[n], 4), 2) for n in (3, 1, 4, 2)] == [5.93, 2.61, 3.04, 4.70], "C01 valeurs de contrôle du plan en t = 4")
cbrt = lambda x: x ** (1 / 3)
plan_h = {
    3: lambda t: 24 * (cbrt(1 / 8 + 7 * t / 96) - 1 / 2),
    1: lambda t: 24 * (1 - cbrt(1 - 7 * t / 96)),
    4: lambda t: 12 * (1 - cbrt(1 - 7 * t / 48)) if t <= 6 else 6 + 12 * (cbrt(1 / 8 + 7 * (t - 6) / 48) - 1 / 2),
    2: lambda t: 12 * (cbrt(1 / 8 + 7 * t / 48) - 1 / 2) if t <= 6 else 6 + 12 * (1 - cbrt(1 - 7 * (t - 6) / 48)),
}
ok(all(proche(plan_h[n](t / 4), hauteur(courbes[n], t / 4), 1e-6) for n in plan_h for t in range(1, 48)), "C01 expressions du plan")
ok([v for v in "ABCD" if proche(volume(v, 6) / volume(v, 12), 0.5, 1e-6)] == ["C", "D"], "C01 mi-hauteur à 6 s : C et D")
ok(sorted(n for n in courbes if proche(hauteur(courbes[n], 6), 6, 1e-6)) == [2, 4], "C01 courbes 2 et 4 par (6 ; 6)")

V = lambda x: math.pi * x**3 / 12
ok(all(proche(V(x), math.pi * (x / 2) ** 2 * x / 3) for x in range(11)) and proche(10 / 5, 2), "C01 V(x) = πx³/12")
ok(tableaux("sol", "C01-guided")[1] == [round(V(x), 1) for x in (2, 4, 6, 8, 10)] == [2.1, 16.8, 56.5, 134.0, 261.8], "C01 tableau")
ok(proche(V(5), V(10) / 8) and 1000 == 8 * 125, "C01 un huitième")
ok(7.93**3 < 500 < 7.94**3 and round(7.93**3, 1) == 498.7 and round(7.94**3, 1) == 500.6, "C01 encadrement")
ok(proche(V(500 ** (1 / 3)), V(10) / 2, 1e-6) and 0.79 < 500 ** (1 / 3) / 10 < 0.8, "C01 presque 80 %")
ok("données: (0 ; 0) ; (2 ; 4) ; (8 ; 6) ; (10 ; 10)" in blocs("md", "C01-guided", "courbe")[0], "C01 courbe donnée")
pts = [(0, 0), (2, 4), (8, 6), (10, 10)]
parts = [(b[1] - a[1], b[0] - a[0], 30 * (b[0] - a[0]), 30 * (b[0] - a[0]) / (b[1] - a[1])) for a, b in zip(pts, pts[1:])]
ok(parts == [(4, 2, 60, 15), (2, 6, 180, 90), (4, 2, 60, 15)], "C01 trois cylindres")
r = [float(x) for x in re.findall(r"point\((\d\S*), [046], visible=faux\), point\(\1, (?:4|6|10), visible=faux\), couleur=\"bleu\"", blocs("sol", "C01-guided", "figure")[-1])]
ok([round(math.pi * x * x) for x in r] == [15, 90, 15], "C01 coupe dessinée à l'échelle")
ok(all(m not in lire(d, n) for d in ("md", "en") for n in ("C01-guided", "C01-autonomous") for m in ("sqrt[3]", "^(1/3)")), "C01 pas de racine cubique")

# ── C02 parkings ───────────────────────────────────────────────────────────
E_ = math.floor


def compte(t, tranche):
    """Nombre de nouvelles tranches commencées après l'entrée (à l'instant k × tranche, une tranche commence)."""
    k = 0
    while (k + 1) * tranche <= t:
        k += 1
    return k


P = lambda t: 3 + 2 * compte(t, 1)
Q = lambda t: 1.5 + 1.5 * compte(t, 0.5)
R = lambda t: 2 * math.ceil(t)
ok([P(x) for x in (40 / 60, 1, 2.5, 3 + 59 / 60)] == [3, 5, 7, 9], "C02 quatre prix")
quarts = [k / 8 for k in range(0, 400)]
ok([t for t in quarts if P(t) == 7] == [t for t in quarts if 2 <= t < 3], "C02 antécédents de 7")
ok(all(P(t) != 6 and P(t) % 2 == 1 for t in quarts), "C02 6 sans antécédent")
ok([t for t in quarts if P(t) <= 10] == [t for t in quarts if t < 4] and P(4) == 11, "C02 10 € : moins de 4 h")
ok([E_(x) for x in (2.6, 3.7, 5, -1.2, math.pi, math.sqrt(50))] == [2, 3, 5, -2, 3, 7], "C02 parties entières")
ok(all(P(t) == 3 + 2 * E_(t) and Q(t) == 1.5 + 1.5 * E_(2 * t) for t in quarts), "C02 formules de P et Q")
ok([E_(x + 0.5) for x in (3.2, 3.7, 3.5)] == [3, 4, 4], "C02 arrondi à l'unité")
reels = [k / 16 for k in range(-400, 401)]
ok(all(E_(x + 1) == E_(x) + 1 for x in reels), "C02 E(x + 1)")
ok(E_(2 * 0.5) == 1 and 2 * E_(0.5) == 0, "C02 contre-exemple 0.5")
ok(all(E_(2 * x) == 2 * E_(x) + (x - E_(x) >= 0.5) for x in reels), "C02 E(2x), les deux cas")
for nom in ("C02-guided", "C02-autonomous"):
    demi = [k / 2 for k in range(8)]
    ok(tableaux("sol", nom) == [[P(t) for t in demi[:4]], [Q(t) for t in demi[:4]], [P(t) for t in demi[4:]], [Q(t) for t in demi[4:]]], f"{nom} tableaux")
    palier = re.findall(r"^\w\(x\) = (\d+) sur \[(\d) ; (\d)\[", blocs("sol", nom, "courbe")[0], re.M)
    ok([tuple(map(int, p)) for p in palier] == [(P(k), k, k + 1) for k in range(5)], f"{nom} paliers tracés")
sur4 = [t for t in quarts if t < 4]
ok([t for t in sur4 if Q(t) < P(t)] == [t for t in sur4 if t < 0.5 or 1 <= t < 1.5], "C02 Q < P")
ok([t for t in sur4 if Q(t) == P(t)] == [t for t in sur4 if 0.5 <= t < 1], "C02 Q = P")
ok([t for t in sur4 if Q(t) > P(t)] == [t for t in sur4 if t >= 1.5], "C02 A moins cher sur [1.5 ; 4[")
ok(all(E_(2 * t) >= 2 * E_(t) and Q(t) >= 1.5 + 3 * E_(t) > 3 + 2 * E_(t) == P(t) for t in quarts if t >= 2), "C02 A moins cher dès 2 h")
ok([R(t) for t in (0.5, 1, 1.5, 2)] == [2, 2, 4, 4] and R(1 + 1 / 60) == 4 and 2 + 2 * E_(1) == 4, "C02 parking C")
ok([E_(-t) for t in (0.5, 1, 1.5, 2)] == [-1, -1, -2, -2], "C02 E(−t)")
ok(all(R(t) == -2 * E_(-t) for t in quarts if t > 0), "C02 R(t) = −2E(−t)")
trous, = blocs("md", "C02-guided", "python")
prog, prix = blocs("sol", "C02-guided", "python")
ok(meme_squelette(trous, prog), "C02 programme complété")
esp = lancer(prog + "\n" + prix)
ok(all(esp["E"](t) == E_(t) and esp["prix"](t) == P(t) for t in quarts), "C02 programmes E et prix")
ok(esp["prix"](2.5) == 7 and int(3.7) == 3 and int(-1.2) == -1 != E_(-1.2), "C02 int")

# ── C03 longueur d'une courbe ──────────────────────────────────────────────
f = lambda x: x**2
seg = lambda x, y: math.hypot(y - x, f(y) - f(x))
ok(round(seg(0, 1), 3) == 1.414 and proche(seg(0, 1), math.sqrt(2)), "C03 AB")
ok(proche(seg(0, 0.5), math.sqrt(0.3125)) and round(seg(0, 0.5), 4) == 0.5590, "C03 AC")
ok(proche(seg(0.5, 1), math.sqrt(0.8125)) and round(seg(0.5, 1), 4) == 0.9014, "C03 CB")
ok(round(seg(0, 0.5) + seg(0.5, 1), 3) == 1.460, "C03 ACB")
x4 = [0, 0.25, 0.5, 0.75, 1]
ok([f(x) for x in x4] == [0, 0.0625, 0.25, 0.5625, 1], "C03 ordonnées")
ligne = [[k + 1, f(b) - f(a), round(seg(a, b), 4)] for k, (a, b) in enumerate(zip(x4, x4[1:]))]
ok(round(sum(seg(a, b) for a, b in zip(x4, x4[1:])), 3) == 1.474, "C03 quatre segments")
exacte = math.sqrt(5) / 2 + math.asinh(2) / 4
ok(round(exacte, 3) == 1.479 and exacte > 1.47, "C03 valeur exacte de la longueur")
trous, = blocs("md", "C03-guided", "python")
ok(meme_squelette(trous, blocs("sol", "C03-guided", "python")[0]), "C03 programme complété")
for nom in ("C03-guided", "C03-autonomous"):
    prog_f, prog_g = blocs("sol", nom, "python")
    Lf, Lg = lancer(prog_f)["longueur"], lancer(prog_g)["longueur"]
    t = tableaux("sol", nom)
    ok(t[:4] == ligne, f"{nom} tableau des quatre segments")
    rampe, cercle = t[4:-4], t[-4:]
    ok(rampe == [[n, round(Lf(0, 1, int(n)), 6)] for n, _ in rampe] and len(rampe) >= 4, f"{nom} tableau de la rampe")
    ok(cercle == [[n, round(6 * Lg(0, 0.5, int(n)), 6)] for n in (1, 10, 100, 1000)], f"{nom} tableau du cercle")
    ok(cercle[-1][1] == round(math.pi, 6), f"{nom} π au millionième")
    ok([round(Lf(0, 1, n), 6) for n in (1, 2, 4, 10, 100, 1000, 10000)]
       == [1.414214, 1.460405, 1.474280, 1.478197, 1.478935, 1.478943, 1.478943], f"{nom} valeurs du plan")
    ok(all(Lf(0, 1, n) < exacte for n in (1, 10, 100, 1000, 10000)), f"{nom} toujours plus court que la courbe")
g = lambda x: math.sqrt(1 - x * x)
ok(all(proche(math.hypot(k / 100, g(k / 100)), 1) for k in range(51)), "C03 OM = 1")
ok(proche(math.degrees(math.asin(0.5)), 30) and 360 / 30 == 12, "C03 30°, un douzième")
ok(proche(math.asin(0.5), math.pi / 6), "C03 longueur π/6")
ok(all(proche(sum([1 / n] * n) + sum([1 / n] * n), 2, 1e-6) for n in (4, 8, 1000, 1000000)), "C03 escaliers : 2")
ecrit("C03-guided", "1.460", "1.474", "1.479", "0.5590", "0.9014", "$3.141593$")
ecrit("C01-guided", "~2t-30=14~", "~t=22~", "~7.93<x<7.94~", "~180/2=90~")

print(f"OK : {nb} assertions ({egalites} égalités numériques relues)")
