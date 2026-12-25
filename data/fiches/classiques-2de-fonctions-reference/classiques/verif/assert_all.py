"""Vérification des résultats des corrigés — « Fonctions de référence · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les valeurs des tableaux sont LUES
dans les .md. Toute égalité, comparaison ou approximation purement numérique écrite dans une formule est recalculée ;
« ≈ » est contrôlé à la précision affichée. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-fonctions-reference/classiques/verif/assert_all.py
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


def formules(texte):
    """Formules portant un nombre ou une relation (l'ordre des mots peut changer d'une langue à l'autre)."""
    toutes = re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$\$?([^$\n]+)\$", texte)
    return sorted(f for f in toutes if re.search(r"[\d=<>]", f))


def tableaux(dossier, nom):
    """Lignes numériques des tableaux, dans l'ordre ; une ligne sans nombre est ignorée."""
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[float(v) for v in re.findall(r"\$(\d+(?:\.\d+)?)\$", x)] for x in lignes]
    return [c for c in cellules if c]


def ecrit(cle, *morceaux):
    """Chaque résultat vérifié est bien celui qui est écrit dans les quatre corrigés de l'exercice."""
    for d in ("sol", "sol-en"):
        for v in ("guided", "autonomous"):
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def chiffres_sign(x, n):
    return float(f"{x:.{n - 1}e}")


# ── Fichiers : FR et EN au complet, mêmes formules, tableaux et figures ─────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05", "C06"], "plan : C01 à C06")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def sans_mots(bloc):
    return re.sub(r"^description:.*$", "", bloc, flags=re.M)


def descriptions(bloc):
    return re.findall(r"^description: (.+)$", bloc, re.M)


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for genre in ("figure", "courbe"):
            a, b = blocs(fr, nom, genre), blocs(en, nom, genre)
            ok([sans_mots(x) for x in a] == [sans_mots(x) for x in b], f"{nom} blocs {genre} {fr} = {en}")
            for x, y in zip(a, b):
                ok(len(descriptions(x)) == len(descriptions(y)) == 1 and descriptions(x) != descriptions(y),
                   f"{nom} {genre} : description présente et traduite")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    ok(len([x for x in n[0] if x[0].isdigit()]) <= (6 if nom.endswith("guided") else 4), f"{nom} nombre de questions")

# ── Relations purement numériques des formules : toutes recalculées ─────────────


def en_python(e):
    """Traduit une formule numérique (LaTeX ou notation maison) en Python ; None s'il y reste une lettre."""
    e = e.replace("&", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "")
    for _ in range(4):
        e = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
        e = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", e)
    e = e.replace(r"\times", "*").replace("^", "**")
    e = re.sub(r"(?<=[\d)])\s*(?=[√(])", "*", e)
    return e.strip() if re.fullmatch(r"[\d.+\-*/()√\s]+", e.strip()) else None


def valeur(e):
    p = en_python(e)
    return None if p is None else eval(p.replace("√", "math.sqrt"))


def precision(e):
    m = re.fullmatch(r"-?[\d]+(?:\.(\d+))?", e.replace(r"\,", "").strip())
    return None if m is None else 0.5 * 10 ** -len(m[1] or "") * (1 + 1e-9)


relues = 0
REL = r"(\\approx|\\geqslant|\\leqslant|<=|>=|=|<|>)"
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        t = lire(d, nom)
        brutes = re.findall(r"~([^~\n]+)~", t) + re.findall(r"\$\$?([^$\n]+)\$", t)
        for brute in brutes:
            # Une ligne d'align* poursuit la précédente : on enlève les sauts de ligne.
            brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute).replace("\\\\ &", " ")
            morceaux = re.split(REL, brute)
            for i in range(1, len(morceaux) - 1, 2):
                a, op, b = morceaux[i - 1], morceaux[i], morceaux[i + 1]
                x, y = (valeur(z) if z.strip() else None for z in (a, b))
                if x is None or y is None:
                    continue
                if op == r"\approx":
                    p = precision(b)
                    ok(p is not None and abs(x - y) <= p, f"{d}/{nom} : {a} ≈ {b}")
                else:
                    vrai = {"=": proche(x, y, 1e-9 * max(1, abs(x))), "<": x < y, ">": x > y,
                            "<=": x <= y, ">=": x >= y, r"\leqslant": x <= y, r"\geqslant": x >= y}[op]
                    ok(vrai, f"{d}/{nom} : {a} {op} {b}")
                relues += 1
ok(relues >= 300, f"relations relues : {relues} (garde contre un repérage cassé)")

# ── C01 géants ──────────────────────────────────────────────────────────────────
t = tableaux("sol", "C01-guided")
ok(t == [[2, 3, 10], [k**2 for k in (2, 3, 10)], [k**3 for k in (2, 3, 10)]], "C01 tableau du cube")
ok(tableaux("md", "C01-guided") == t[:1], "C01 tableau de l'énoncé vide")
ok(proche(1.70 * 10, 17) and 70 * 10**3 == 70000 and 70000 / 1000 == 70, "C01 géant : 17 m, 70 tonnes")
ks = [k / 100 for k in range(1, 1000)]
ok(all(proche(k**3 / k**2, k, 1e-9) and proche(k**2 / k**3, 1 / k, 1e-6) for k in ks), "C01 quotients k et 1/k")
ok(all(proche(k**3 - k**2, k**2 * (k - 1), 1e-9) for k in ks), "C01 factorisation")
ok(all((k**3 < k**2) == (k < 1) and (k**3 > k**2) == (k > 1) for k in ks), "C01 position des courbes")
ok(0**3 == 0**2 and 1**3 == 1**2, "C01 égalité en 0 et en 1")
ok(round(1000 / 70, 2) == 14.29 and 70 * 2.42**3 < 1000 < 70 * 2.43**3, "C01 une tonne : 2.42 < k < 2.43")
ok(round(1.70 * (1000 / 70) ** (1 / 3), 1) == 4.1 == round(1.70 * 2.42, 1) == round(1.70 * 2.43, 1), "C01 taille 4.1 m")
ok(math.sqrt(4**3) == 8 and math.sqrt(9**3) == 27, "C01 diamètre des os")
ok(proche(1.70 * 0.01 * 100, 1.7) and proche(1 / 0.01, 100), "C01 réduction : 1.7 cm, 100 fois sa masse")
ok(all(1 / a > 1 / b for a, b in zip(ks, ks[1:])), "C01 inverse décroissante")
ecrit("C01", "$k^3\\approx14.29$", "**~2.42<k<2.43~**", "~4.1~ m", "\\sqrt{k^3}", "~1/0.01=100~", "~1.7~", "$70\\,000$")
for d, v in (("md", "guided"), ("sol", "autonomous")):
    c = blocs(d, f"C01-{v}", "courbe")[0]
    ok("f(x) = x^2 sur [0 ; 2]" in c and "g(x) = x^3 sur [0 ; 2]" in c, f"C01 courbes tracées ({d})")

# ── C02 horizon ─────────────────────────────────────────────────────────────────
RT = 6371
D = lambda x: 3.57 * math.sqrt(x)
exact = lambda h: math.sqrt((RT + h) ** 2 - RT**2)
ok(2 * RT == 12742 and all(proche(exact(h) ** 2, 12742 * h + h * h, 1e-3) for h in (0.002, 1, 10, 400)), "C02 Pythagore")
ok(proche(12742 * 0.002, 25.484) and proche(0.002**2, 0.000004) and round(exact(0.002), 2) == 5.05, "C02 œil à 2 m : 5.05 km")
ok(25.484 / 0.000004 > 6e6, "C02 h² six millions de fois plus petit")
ok(round(math.sqrt(12.742), 2) == 3.57, "C02 coefficient 3.57")
for v in ("guided", "autonomous"):
    t = tableaux("sol", f"C02-{v}")
    ok(t[0] == [1, 4, 9, 25, 100] and all(proche(D(x), y) for x, y in zip(*t)) and len(t) == 2, f"C02-{v} tableau de D")
ok(tableaux("md", "C02-guided") == [[1, 4, 9, 25, 100]], "C02 tableau de l'énoncé vide")
ok(all(proche(D(4 * x), 2 * D(x)) for x in range(101)), "C02 D(4x) = 2D(x)")
ok(round((50 / 3.57) ** 2) == 196 and round(D(196)) == 50, "C02 horizon à 50 km : 196 m")
ok(round((20 / 3.57) ** 2, 1) == 31.4 and all((D(x / 10) >= 20) == (x / 10 >= (20 / 3.57) ** 2) for x in range(1000)), "C02 D(x) ≥ 20")
ok(proche(D(64) + D(4), 35.7) and round(D(68), 1) == 29.4 and round(math.sqrt(68), 1) == 8.2, "C02 phare")
ok(D(10000) == 357 == round(exact(10)), "C02 avion")
ok(round(D(400000)) == 2258 and round(exact(400)) == 2293, "C02 station")
ok(round(100 * (exact(400) - D(400000)) / exact(400), 1) == 1.5, "C02 écart 1.5 %")
ok(12742 * 10 == 127420 and 12742 * 400 == 5096800 and 400**2 == 160000, "C02 termes exacts")
ecrit("C02", "~5.05~", "$x\\approx196$", "~31.4~", "~35.7~ km", "$D(68)\\approx29.4$", "~1.5~ %", "~D(4x)=2D(x)~")
for d, v in (("md", "guided"), ("md", "autonomous")):
    f = blocs(d, f"C02-{v}", "figure")[0]
    M, H = (tuple(map(float, re.search(rf"^{p} = point\((\S+), (\S+),", f, re.M).groups())) for p in "MH")
    ok(proche(math.hypot(*H), 5, 1e-3), f"C02-{v} figure : H sur le cercle")
    ok(proche((M[0] - H[0]) * H[0] + (M[1] - H[1]) * H[1], 0, 1e-2), f"C02-{v} figure : angle droit en H")
for v in ("guided", "autonomous"):
    f = blocs("sol", f"C02-{v}", "figure")[0]
    ok(all(re.search(rf"^{p} = point\(\S+, 5,", f, re.M) for p in "LMH"), f"C02-{v} schéma : L, H, M sur la tangente")
    pieds = re.findall(r"point\((-?[\d.]+), (-?[\d.]+), visible=faux\), couleur", f)
    ok(len(pieds) == 2 and all(proche(math.hypot(*map(float, p)), 5, 2e-3) for p in pieds), f"C02-{v} schéma : pieds sur la mer")
    ok("D(x) = 3.57*sqrt(x) sur [0 ; 100]" in blocs("sol", f"C02-{v}", "courbe")[0], f"C02-{v} courbe")

# ── C03 chute ───────────────────────────────────────────────────────────────────
d_ = lambda t: 4.9 * t * t
m_ = lambda t: 0.81 * t * t
ok([sum(2 * i + 1 for i in range(n)) for n in (1, 2, 3, 4)] == [1, 4, 9, 16], "C03 distances totales")
ok(all((n + 1) ** 2 - n**2 == 2 * n + 1 for n in range(100)), "C03 nombres impairs")
ok(2 * 9 + 1 == 19 and sum(2 * i + 1 for i in range(10)) == 100, "C03 dixième durée")
ok(proche(d_(1), 4.9) and proche(d_(2), 19.6) and proche(d_(3), 44.1), "C03 d(1), d(2), d(3)")
temps = [k / 20 for k in range(101)]
ok(all(proche(d_(b) - d_(a), 4.9 * (b - a) * (b + a)) and d_(b) > d_(a) for a in temps for b in temps if a < b), "C03 variations")
ok(all(proche(d_(2 * t), 4 * d_(t)) for t in temps), "C03 durée doublée")
ok(proche(d_(4), 78.4) and proche(78.4 / 4.9, 16), "C03 chute de 78.4 m")
ok(round(math.sqrt(57 / 4.9), 1) == 3.4, "C03 tour de 57 m")
ok(proche(d_(2.5), 30.625) and all((math.sqrt(y / 4.9) < 2.5) == (y < 30.625) for y in (k / 10 for k in range(1, 800))), "C03 moins de 2.5 s")
ok(proche(78.4 / 4, 19.6) and round(19.6 * 3.6) == 71, "C03 vitesse moyenne")
ok(proche(d_(4) - d_(3), 34.3) and round(34.3 * 3.6) == 123, "C03 dernière seconde")
ok(round(math.sqrt(1.6 / 0.81), 1) == 1.4 and round(math.sqrt(1.6 / 4.9), 2) == 0.57, "C03 marteau et plume")
ok(all(round(math.sqrt(y / 0.81) / math.sqrt(y / 4.9), 1) == 2.5 for y in (0.5, 1.6, 10, 57, 300)), "C03 Lune : 2.5 fois plus long")
ecrit("C03", "~2*9+1=19~", "~30.625~", "~71~ km/h", "~123~ km/h", "~34.3~ m/s", "~2.5~", "$t\\approx0.57$", "$t\\approx1.4$")
for v in ("guided", "autonomous"):
    c = blocs("sol", f"C03-{v}", "courbe")[0]
    ok("d(x) = 4.9*x^2 sur [0 ; 3]" in c and "m(x) = 0.81*x^2 sur [0 ; 3]" in c, f"C03-{v} courbes")

# ── C04 Kepler ──────────────────────────────────────────────────────────────────
for v in ("guided", "autonomous"):
    e, s = tableaux("md", f"C04-{v}"), tableaux("sol", f"C04-{v}")
    a, T = e[0] + e[2], e[1] + e[3]
    ok(a == [0.387, 0.723, 1, 1.524, 5.203, 9.537] and T == [0.241, 0.615, 1, 1.881, 11.86, 29.45], f"C04-{v} données")
    ok(s[0] + s[2] == [chiffres_sign(x**3, 3) for x in a], f"C04-{v} a³")
    ok(s[1] + s[3] == [chiffres_sign(x**2, 3) for x in T], f"C04-{v} T²")
    ok(all(abs(x**3 / y**2 - 1) < 0.003 for x, y in zip(a, T)), f"C04-{v} T² = a³ à 0.3 % près")
periode = lambda x: x * math.sqrt(x)
w = lambda x: 29.8 / math.sqrt(x)
ok(round(11.86 / 5.203, 2) == 2.28, "C04 T/a pour Jupiter")
ok(all(proche(periode(x) ** 2, x**3, 1e-6) for x in ks), "C04 T = a√a")
ok(periode(4) == 8 and periode(9) == 27 and all(proche(periode(4 * x), 8 * periode(x), 1e-9) for x in ks), "C04 T(4), T(9), × 8")
ok(all(periode(x) < periode(y) and w(x) > w(y) for x, y in zip(ks, ks[1:])), "C04 variations")
ok(round(periode(19.2)) == 84, "C04 Uranus")
ok(76**2 == 5776 and 17.94**3 < 5776 < 17.95**3 and round(5776 ** (1 / 3)) == 18, "C04 Halley")
ok(all(proche(2 * math.pi * x / periode(x), 2 * math.pi / math.sqrt(x), 1e-6) for x in ks), "C04 vitesse en ua par an")
ok(round(w(0.387), 1) == 47.9 and round(w(5.203), 1) == 13.1 and w(1) == 29.8, "C04 vitesses")
ok(all(proche(w(4 * x), w(x) / 2, 1e-9) for x in ks), "C04 vitesse divisée par 2")
ok(proche(27.3**2, 745.29) and 9.06**3 < 745.29 < 9.07**3, "C04 satellite : x")
r = 384400 / 745.29 ** (1 / 3)
ok(round(r, -2) == 42400 == round(384400 / 9.06, -2) == round(384400 / 9.07, -2), "C04 satellite : distance")
ok(round(r - 6371, -3) == 36000 == round(42400 - 6371, -3), "C04 satellite : altitude")
ecrit("C04", "$T=a\\sqrt{a}$", "\\approx2.28$", "~84~", "**~17.94<a<17.95~**", "~47.9~", "~13.1~", "**~9.06<x<9.07~**", "$36\\,000$ km")

# ── C05 Mariotte ────────────────────────────────────────────────────────────────
for v in ("guided", "autonomous"):
    e = tableaux("md", f"C05-{v}")
    vol, pre = e[0] + e[2], e[1] + e[3]
    ok(vol == [60, 50, 40, 30, 24, 20] and pre == [1002, 1199, 1502, 1995, 2504, 3003], f"C05-{v} mesures")
    produits = [int(x * y) for x, y in zip(vol, pre)]
    for d in ("sol", "sol-en"):
        ecrits = [int(p.replace(r"\,", "")) for p in re.findall(r"^ *- \$\d+\\times[\d\\,]+=([\d\\,]+)\$$", lire(d, f"C05-{v}"), re.M)]
        ok(ecrits == produits, f"{d}/C05-{v} six produits")
    ok(max(produits, key=lambda p: abs(p - 60000)) == 59850 and all(abs(p - 60000) < 0.003 * 60000 for p in produits), f"C05-{v} à moins de 0.3 %")
P = lambda x: 60000 / x
B = lambda x: 60 / (10 + x)
vs = [k / 10 for k in range(200, 601)]
ok(all(P(x) > P(y) for x, y in zip(vs, vs[1:])), "C05 P décroissante")
ok(P(25) == 2400 and P(40) == 1500 and [x for x in vs if P(x) <= 1500] == [x for x in vs if x >= 40], "C05 P = 2 400, P ≤ 1 500")
ok(all(proche(P(x / 2), 2 * P(x), 1e-6) for x in vs), "C05 volume divisé par 2")
ok(P(50) - P(60) == 200 and P(20) - P(30) == 1000, "C05 hausses de pression")
ok(all(proche(x * P(x), 60000, 1e-6) for x in vs) and 30 * P(30) == 60 * P(60) == 60000, "C05 rectangles")
ps = [k / 10 for k in range(401)]
ok(all(proche(B(x) * (1 + x / 10), 6) for x in ps) and all(B(x) > B(y) for x, y in zip(ps, ps[1:])), "C05 ballon")
t = tableaux("sol", "C05-guided")
ok(t[0] == [0, 10, 20, 30, 40] and all(proche(B(x), y) for x, y in zip(*t)), "C05 tableau de B")
ok(B(5) == 4 and B(0) - B(10) == 3 and proche(B(30) - B(40), 0.3), "C05 4 L, pertes")
ok((1 + 10 / 10) * 5 == 10 and proche(6 * (1 + (20 / 3) / 10), 10), "C05 poumons")
ok(round(20 / 3, 1) == 6.7 and round(10 - 20 / 3, 1) == 3.3, "C05 remontée")
ecrit("C05", "~0.25~ %", "$[40\\,;60]$", "**$B(x)=\\dfrac{60}{10+x}$**", "~x=5~", "~6.7~", "~3.3~ m")
for v in ("guided", "autonomous"):
    c = blocs("sol", f"C05-{v}", "courbe")[0]
    ok("P(x) = 60000/x sur [20 ; 60]" in c and "M(30 ; 2000), N(60 ; 1000)" in c, f"C05-{v} courbe")
    ok("r(x) = 2000 sur [0 ; 30]" in c and "s(x) = 1000 sur [0 ; 60]" in c, f"C05-{v} rectangles")

# ── C06 miroir ──────────────────────────────────────────────────────────────────
for v in ("guided", "autonomous"):
    t = tableaux("sol", f"C06-{v}")
    ok(t[0] == [0, 0.5, 1, 1.5, 2] and t[1] == [x**2 for x in t[0]], f"C06-{v} tableau de f")
    ok(t[2] == [0, 0.25, 1, 2.25, 4] and t[3] == [math.sqrt(x) for x in t[2]], f"C06-{v} tableau de g")
    ok(t[0] == t[3] and t[1] == t[2], f"C06-{v} lignes échangées")
    c = blocs("sol", f"C06-{v}", "courbe")[0]
    xmax, ymax = (float(re.search(rf"^{k}: 0 ; (\S+)$", c, re.M)[1]) for k in "xy")
    ok(proche(ymax / xmax, 3 / 4), f"C06-{v} repère orthonormé (le cadre d'un bloc courbe est au format 4:3)")
    ok("f(x) = x^2 sur [0 ; 2]" in c and "g(x) = sqrt(x) sur [0 ; 4]" in c and "h(x) = x sur [0 ; 4]" in c, f"C06-{v} courbes")
ok(tableaux("md", "C06-guided") == [[0, 0.5, 1, 1.5, 2], [0, 0.25, 1, 2.25, 4]], "C06 tableaux de l'énoncé vides")
grille = [k / 4 for k in range(41)]
ok(all((b == a * a) == (a == math.sqrt(b)) for a in grille for b in [x * x for x in grille]), "C06 équivalence")
for d, v in (("md", "guided"), ("sol", "autonomous")):
    f = blocs(d, f"C06-{v}", "figure")[0]
    pts = {p: tuple(map(float, re.search(rf"^{p} = point\((\S+), (\S+),", f, re.M).groups())) for p in "ENFM"}
    ok(pts == {"E": (1, 1), "N": (3, 1), "F": (3, 3), "M": (1, 3)}, f"C06 figure ({d})")


def carre(E, N, F, M):
    cotes = [(q[0] - p[0], q[1] - p[1]) for p, q in ((E, N), (N, F), (F, M), (M, E))]
    droits = all(a[0] * b[0] + a[1] * b[1] == 0 for a, b in zip(cotes, cotes[1:] + cotes[:1]))
    return droits and len({math.hypot(*c) for c in cotes}) == 1 and math.hypot(*cotes[0]) > 0


for a in range(-5, 6):
    for b in range(-5, 6):
        if a != b:
            ok(carre((a, a), (b, a), (b, b), (a, b)), f"C06 ENFM carré pour a={a}, b={b}")
ok(all((x * x < x) == (x < 1) and (math.sqrt(x) > x) == (x < 1) and (x * x > x) == (x > 1) and (math.sqrt(x) < x) == (x > 1) for x in ks), "C06 positions")
ok([x for x in [0] + ks if x * x == math.sqrt(x)] == [0, 1], "C06 points communs")
ok(round(math.sqrt(0.5), 3) == 0.707, "C06 exemple 0.5")
ok(math.sqrt(4) == 2 and (-2) ** 2 == 4, "C06 (−2 ; 4) et √4")
ok(all(proche(math.sqrt(x * x), abs(x)) for x in range(-20, 21)), "C06 √(x²) = |x|")
ok(all(proche(1 / (1 / a), a) for a in (-3, -0.5, 0.2, 7)), "C06 reflet de la fonction inverse")
ok(2**3 == 8 and (-3) ** 3 == -27, "C06 c(8), c(−27)")
ecrit("C06", "~c(8)=2~", "~c(-27)= -3~", "$\\sqrt{x^2}=|x|$", "$(0\\,;0)$", "$(1\\,;1)$", "$\\mathbb{R}$")

print(f"OK : {nb} assertions ({relues} relations numériques relues)")
