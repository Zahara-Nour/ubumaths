"""Vérification des résultats des corrigés — « Équations de droites · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les figures (puzzle, parabole,
crible, faisans, trains) sont LUES dans les .md et contrôlées ; les égalités numériques écrites sont recalculées.
Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-droites/classiques/verif/assert_all.py
"""

import json
import math
import re
import textwrap
from fractions import Fraction as Fr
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
    trouves = re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    return [textwrap.dedent(b) for b in trouves]


def formules(texte):
    toutes = re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$\$?([^$\n]+)\$", texte)
    return sorted(f for f in toutes if re.search(r"[\d=<>]", f))


def ecrit(nom, *morceaux):
    for d in ("sol", "sol-en"):
        for m in morceaux:
            ok(m in lire(d, nom), f"{d}/{nom} : « {m} » écrit")


def droite(P, Q):
    """Pente et ordonnée à l'origine de (PQ)."""
    m = Fr(Q[1] - P[1]) / (Q[0] - P[0])
    return m, P[1] - m * P[0]


def intersection(d1, d2):
    x = (d2[1] - d1[1]) / (d1[0] - d2[0])
    return x, d1[0] * x + d1[1]


def aire(P):
    """Aire d'un polygone, par la formule des lacets (contrôle indépendant)."""
    return abs(sum(Fr(a[0]) * b[1] - Fr(b[0]) * a[1] for a, b in zip(P, P[1:] + P[:1]))) / 2


# ── Fichiers : FR et EN au complet, mêmes formules, figures et numérotation ─────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : C01 à C04")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
sans_mots = lambda b: re.sub(r"^(description|axes):.*$", "", b, flags=re.M)
num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for genre in ("figure", "courbe"):
            f, e = ([sans_mots(b) for b in blocs(d, nom, genre)] for d in (fr, en))
            ok(f == e, f"{nom} blocs {genre} {fr} = {en}")
    numeros = [num(lire(d, nom)) for d in ("md", "sol", "en", "sol-en")]
    ok(all(n == numeros[0] for n in numeros), f"{nom} numérotation")
    questions = [x for x in numeros[0] if x[0].isdigit()]
    ok(len(questions) <= (6 if nom.endswith("guided") else 4), f"{nom} nombre de questions")
    for d in ("md", "sol", "en", "sol-en"):
        interdits = ("vecteur normal", "discriminant", "PGCD", "combinaison", "Fibonacci", "tangente", "normal vector")
        ok(not any(m in lire(d, nom) for m in interdits), f"{d}/{nom} : rien hors de portée")

# Égalités et comparaisons purement numériques : toutes recalculées.
egalites = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        t = lire(d, nom)
        for f in re.findall(r"~([^~\n]+)~", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t):
            g = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", f)
            g = re.sub(r"\\sqrt\{([^{}]+)\}", r"((\1)**0.5)", g)
            g = g.replace("\\times", "*").replace("\\div", "/").replace("^", "**")
            if not re.fullmatch(r"[\d.+\-*/()<>= ]+", g.replace("\\approx", "=")) or not re.search(r"[<>=]|approx", g):
                continue
            exact, *approches = g.split("\\approx")
            valeurs = re.split(r"(<=|>=|<|>|=)", exact)
            v = [eval(x) for x in valeurs[::2]]
            for x, signe, y in zip(v, valeurs[1::2], v[1:]):
                ok(math.isclose(x, y, abs_tol=1e-9) if signe == "=" else eval(f"x {signe} y"), f"{d}/{nom} : {f}")
            for a in approches:
                ok(round(v[-1], len(a.partition(".")[2])) == float(a), f"{d}/{nom} : {f}")
            egalites += 1
ok(egalites >= 100, "garde contre un repérage cassé")


# ── C01 : le carré manquant ────────────────────────────────────────────────
def pieces(bloc):
    """Polygones d'une figure, avec leur couleur."""
    p = {}
    for ligne in bloc.splitlines():
        if ligne.startswith("polygone("):
            pts = [(Fr(a), Fr(b)) for a, b in re.findall(r"point\(([\d.]+), ([\d.]+), visible=faux\)", ligne)]
            p[re.search(r'remplissage="(\w+)"', ligne)[1]] = pts
    return p


def cotes(P):
    """Carrés des longueurs des côtés, triés : deux pièces superposables ont les mêmes."""
    return sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a, b in zip(P, P[1:] + P[:1]))


for nom in ("C01-guided", "C01-autonomous"):
    carre, rect = (pieces(b) for b in blocs("md", nom, "figure"))
    ok(carre.keys() == rect.keys() and len(carre) == 4, f"{nom} mêmes quatre couleurs")
    for c in carre:
        ok(cotes(carre[c]) == cotes(rect[c]) and aire(carre[c]) == aire(rect[c]), f"{nom} pièce {c} superposable")
    ok(sorted(aire(p) for p in carre.values()) == [12, 12, 20, 20], f"{nom} aires des pièces")
    ok(sum(map(aire, carre.values())) == 64 == 8 * 8, f"{nom} le carré est exactement recouvert")
    coins = {s for p in rect.values() for s in p}
    ok(coins == {(0, 0), (8, 0), (8, 3), (13, 0), (13, 5), (5, 5), (5, 2), (0, 5)}, f"{nom} sommets du rectangle")
    ok(not re.search(r"fente|gap|chevauch|align", lire("md", nom).split("---")[0] + blocs("md", nom, "figure")[1]), f"{nom} figure muette")
    ok("n'est pas à l'échelle" in lire("sol", nom) and "not to scale" in lire("sol-en", nom), f"{nom} échelle annoncée")
    fente = pieces(blocs("sol", nom, "figure")[0])
    ok(Fr("2.7") > 5 * Fr(5, 13) and Fr("2.3") < 8 * Fr(5, 13) and len(fente) == 4, f"{nom} fente du bon côté")

A, B, C, D = (0, 0), (5, 2), (13, 5), (8, 3)
det = lambda P, Q, R: (Q[0] - P[0]) * (R[1] - Q[1]) - (Q[1] - P[1]) * (R[0] - Q[0])
ok(det(A, B, C) == -1, "C01 déterminant")
ok(droite(A, B) == (Fr(2, 5), 0) and droite(B, C) == (Fr(3, 8), Fr(1, 8)) and droite(A, C) == (Fr(5, 13), 0), "C01 équations")
ok(2 - Fr(25, 13) == Fr(1, 13) and Fr(40, 13) - 3 == Fr(1, 13), "C01 écarts en B et D")
ok((B[0] - A[0], B[1] - A[1]) == (C[0] - D[0], C[1] - D[1]) == (5, 2), "C01 parallélogramme")
ok(aire([A, B, C, D]) == 1 == 65 - 64, "C01 aire de la fente")
B, C, D = (8, 3), (21, 8), (13, 5)
ok(det(A, B, C) == 1 and aire([A, B, C, D]) == 1 == 169 - 168, "C01 carré 13")
ok(3 < Fr(64, 21) and 5 > Fr(104, 21), "C01 B au-dessous, D au-dessus")
ok((8, 3) == (C[0] - D[0], C[1] - D[1]), "C01 parallélogramme du carré 13")
ok(2 * (Fr(5 * 13, 2)) + 2 * Fr((5 + 8) * 8, 2) == 169, "C01 pièces du carré 13")
for c in range(2, 40):
    for u in range(1, c):
        if c - u < u:
            P, Q, R = (0, 0), (u, 2 * u - c), (c + u, u)
            ok((det(P, Q, R) == 0) == (c * c == u * (c + u)), "C01 aires égales = points alignés")
            ok((Fr(c, u) ** 2 == Fr(c, u) + 1) == (c * c == u * (c + u)), "C01 condition sur r")
r = (1 + math.sqrt(5)) / 2
ok(math.isclose(r * r, r + 1) and math.isclose(r * r, (3 + math.sqrt(5)) / 2) and round(r, 3) == 1.618, "C01 nombre d'or")
ecrit("C01-guided", r"\approx0.385", "-1~", "169-168=1", "~1.618~")

# ── C02 : la parabole qui multiplie ────────────────────────────────────────
par = lambda x: (x, x * x)
for a in range(1, 13):
    for b in range(1, 13):
        ok(droite(par(-a), par(b)) == (b - a, a * b), "C02 y = (b - a)x + ab")
        if a != b:
            ok(droite(par(a), par(b)) == (a + b, -a * b), "C02 même côté")
ok(droite(par(-2), par(3)) == (1, 6) and droite(par(-3), par(4)) == (1, 12), "C02 exemples")
ok(droite((-5, 25), (0, 35)) == (2, 35) and 2 * 7 + 35 == 49 == 7**2, "C02 division")
ok(droite(par(2), par(3)) == (5, -6), "C02 y = 5x - 6")
couples = lambda n: [(a, n // a) for a in range(2, n) if n % a == 0 and n // a >= 2]
ok(couples(12) == [(2, 6), (3, 4), (4, 3), (6, 2)] and couples(7) == [], "C02 hauteurs 12 et 7")
ok([a for a, _ in couples(36)] == [2, 3, 4, 6, 9, 12, 18], "C02 hauteur 36")
premier = lambda n: all(n % k for k in range(2, math.isqrt(n) + 1))
for n in range(2, 300):
    ok((not couples(n)) == premier(n), "C02 crible = nombres premiers")
    ok((len(couples(n)) % 2 == 1) == (math.isqrt(n) ** 2 == n), "C02 nombre impair = carrés")
for nom in ("C02-guided", "C02-autonomous"):
    enonce = blocs("md", nom, "courbe")
    ok(len(enonce) == 1 and enonce[0].count("(x) =") == 1 and "points:" not in enonce[0], f"{nom} énoncé sans segment")
    crible = blocs("sol", nom, "courbe")[0]
    segments = re.findall(r"= (-?\d)\*x\+(\d+) sur \[-(\d) ; (\d)\]", crible)
    ok({(int(a), int(b)) for *_, a, b in segments} == {(a, b) for a in (2, 3, 4) for b in (2, 3, 4)}, f"{nom} neuf segments")
    ok(all(droite(par(-int(a)), par(int(b))) == (int(m), int(k)) for m, k, a, b in segments), f"{nom} segments justes")
    marques = [int(y) for y in re.findall(r"P\(0 ; (\d+)\)", crible)]
    ok(marques == [n for n in range(2, 17) if premier(n)], f"{nom} points P")
    atteints = {int(k) for _, k, *_ in segments}
    ok(set(range(2, 17)) - atteints - set(marques) == {10, 14, 15}, f"{nom} 10, 14 et 15 restent à atteindre")

# ── C03 : les faisans et les lapins ────────────────────────────────────────
solutions = lambda t, p: [(x, t - x) for x in range(t + 1) if 2 * x + 4 * (t - x) == p]
tetes, pattes = (Fr(-1), Fr(35)), (Fr(-1, 2), Fr(47, 2))
ok(intersection(tetes, pattes) == (23, 12) and solutions(35, 94) == [(23, 12)], "C03 23 faisans, 12 lapins")
ok(94 // 2 - 35 == 12 and Fr(-35, 2) + Fr(47, 2) == 6, "C03 astuce ; point (35 ; 6)")
for t in range(1, 41):
    for p in range(1, 4 * t + 10):
        s = solutions(t, p)
        ok(bool(s) == (p % 2 == 0 and 2 * t <= p <= 4 * t), "C03 condition nécessaire et suffisante")
        ok(not s or s == [(2 * t - p // 2, p // 2 - t)], "C03 formules")
ok(solutions(35, 93) == [] and solutions(35, 150) == [] and 2 * 35 - 75 == -5, "C03 93 et 150 pattes")
ok(sum(1 for x in range(36) if 2 * x + 2 * (35 - x) == 70) == 36, "C03 36 répartitions")
ok(not any(2 * x + 2 * (35 - x) == 94 for x in range(36)), "C03 canards, 94 pattes")
ok(intersection((Fr(8), Fr(-3)), (Fr(7), Fr(4))) == (7, 53), "C03 achat en commun")
for nom in ("C03-guided", "C03-autonomous"):
    ok(not blocs("md", nom, "courbe"), f"{nom} pas de graphique à l'énoncé")
    ok("f(x) = -x+35" in (g := blocs("sol", nom, "courbe")[0]) and "-0.5*x+23.5" in g and "I(23 ; 12)" in g, f"{nom} graphique")
    ecrit(nom, "~36~", "y=8x-3", "y=7x+4", "~53~")

# ── C04 : les trains ───────────────────────────────────────────────────────
gares = {0: "A", 60: "B", 120: "C", 180: "D", 240: "E"}
heure = lambda t: (int(8 + t), int(Fr(t) * 60 % 60))
omnibus = [(Fr(0), 0), (Fr(1), 60), (Fr(3, 2), 60), (Fr(3), 240)]
ok([droite(P, Q)[0] for P, Q in zip(omnibus, omnibus[1:])] == [60, 0, 120] and 240 / 3 == 80, "C04 omnibus")
T1, T2, T3, T4 = (Fr(80), Fr(0)), (Fr(-120), Fr(300)), (Fr(180), Fr(-180)), (Fr(180), Fr(-300))
passe = lambda d, t: d[0] * t + d[1]
ok(passe(T1, 0) == 0 and passe(T1, 3) == 240 and heure(3) == (11, 0), "C04 train 1")
ok(passe(T2, Fr(1, 2)) == 240 and passe(T2, Fr(5, 2)) == 0 and heure(Fr(5, 2)) == (10, 30), "C04 train 2")
ok(intersection(T1, T2) == (Fr(3, 2), 120) and heure(Fr(3, 2)) == (9, 30), "C04 croisement en C")
ok(passe(T3, 1) == 0 and passe(T3, Fr(7, 3)) == 240, "C04 rapide de 9 h")
ok(intersection(T3, T2) == (Fr(8, 5), 108) and heure(Fr(8, 5)) == (9, 36) and 108 not in gares, "C04 km 108")
ok(intersection(T3, T1) == (Fr(9, 5), 144) and heure(Fr(9, 5)) == (9, 48) and 144 not in gares, "C04 km 144")
ok(passe(T4, Fr(5, 3)) == 0 and heure(Fr(5, 3)) == (9, 40) and passe(T4, 3) == 240, "C04 départ à 9 h 40")
ok(intersection(T4, T2) == (2, 60) and heure(2) == (10, 0) and gares[60] == "B", "C04 croisement en B")
ok(intersection(T4, T1) == (3, 240), "C04 trains 1 et 3 ensemble en E seulement")
for minutes in range(1, 100):  # départ après 8 h et avant 9 h 40 : le rapide double toujours le train 1
    t, y = intersection((Fr(180), -180 * Fr(minutes, 60)), T1)
    ok(t < 3 and y < 240, "C04 aucun départ plus tôt")
ok(all(passe(T1, Fr(k, 60)) - passe((Fr(80), Fr(-20)), Fr(k, 60)) == 20 for k in range(181)), "C04 20 km d'écart")
for nom in ("C04-guided", "C04-autonomous"):
    lu = blocs("md", nom, "courbe")
    ok(len(lu) == 1 and "données: (0 ; 0) ; (1 ; 60) ; (1.5 ; 60) ; (3 ; 240)" in lu[0], f"{nom} omnibus de l'énoncé")
    ok(not re.search(r"arrêt|stop\b", re.search(r"description:.*", lu[0])[0]), f"{nom} description muette")
    traces = [re.findall(r"= (-?\d+)\*x([+-]\d+)? sur \[([\d./]+) ; ([\d./]+)\]", g) for g in blocs("sol", nom, "courbe")]
    ok([len(t) for t in traces] == [2, 3, 3], f"{nom} trois graphiques au corrigé")
    for m, k, a, b in (x for t in traces for x in t):
        bornes = {int(m) * Fr(s) + int(k or 0) for s in (a, b)}
        ok(bornes == {0, 240}, f"{nom} chaque trait va de A à E")
    noms = re.findall(r"\w\(([\d.]+) ; (\d+)\)", " ".join(re.findall(r"points:.*", lire("sol", nom))))
    ok([(float(a), int(b)) for a, b in noms] == [(1.5, 120), (1.6, 108), (1.8, 144), (1.5, 120), (2, 60)], f"{nom} points nommés")
    ok("9\u00a0h\u00a040" in lire("sol", nom) and "9.40\u00a0am" in lire("sol-en", nom), f"{nom} heure écrite")

print(f"OK : {nb} assertions ({egalites} égalités numériques relues)")
