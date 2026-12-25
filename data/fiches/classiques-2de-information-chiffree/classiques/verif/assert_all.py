"""Vérification des résultats des corrigés — « Mesurer une hausse ou une baisse · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Toute égalité, comparaison ou
approximation purement numérique écrite dans une formule est recalculée ; « ≈ » est contrôlé à la précision affichée.
Les identités littérales sont lues dans les corrigés et testées en valeurs exactes. Les programmes sont LUS dans les .md
et exécutés ; l'énoncé à trous est comparé au corrigé (même squelette). Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-information-chiffree/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import re
import textwrap
from fractions import Fraction as F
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
ok(cles == ["C01", "C02", "C03"], "plan : C01 à C03")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        courbes = [[re.sub(r"^description:.*$", "", x, flags=re.M) for x in blocs(d, nom, "courbe")] for d in (fr, en)]
        ok(courbes[0] == courbes[1], f"{nom} courbes {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q <= 6 if nom.endswith("guided") else 3 <= q <= 4, f"{nom} nombre de questions")
    for d in ("md", "sol"):
        ok(not re.search(r"\bsuites?\b|logarithme|u_n", lire(d, nom).replace("de suite", "")), f"{d}/{nom} : ni suite ni logarithme")
    for d in ("md", "sol", "en", "sol-en"):
        ok(all(len(x) <= 45 for b in blocs(d, nom, "python") for x in b.splitlines()), f"{d}/{nom} lignes Python courtes")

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
ok(relues >= 220, f"relations relues : {relues} (garde contre un repérage cassé)")


def arrondi(x, n):
    return round(float(x), n)


DEUX = ("guided", "autonomous")
G, A = ("guided",), ("autonomous",)

# ── C01 pastèque ────────────────────────────────────────────────────────────────
D = lambda s: F(s)
seche = D("0.01") * 10
ok(seche == D("0.1") and 10 - seche == D("9.9"), "C01 matière sèche 0.1 kg, eau 9.9 kg")
apres = seche / D("0.02")
ok(apres == 5 and (apres - seche) / apres == D("0.98"), "C01 5 kg, dont 98 % d'eau")
ok(arrondi(100 * D("9.8") / D("9.9"), 2) == 98.99, "C01 l'eau à 98.99 %")
ok((apres - 10) / 10 == D("-0.5"), "C01 masse totale : −50 %")
ok(arrondi(100 * (apres - seche - D("9.9")) / D("9.9"), 1) == -50.5, "C01 eau : −50.5 %")
ok(D("0.02") / D("0.01") == 2, "C01 proportion de matière sèche doublée : +100 %")
M = lambda p: F(10) / (100 - p)
ok(all(M(p) * (100 - p) / 100 == seche for p in range(100)), "C01 M(p) : 0.1 kg de matière sèche")
ok(M(99) == 10 and M(98) == apres, "C01 M(99), M(98)")
t = tableaux("sol", "C01-guided")
ok(t == [[80, 90, 95, 98, 99], [M(p) for p in (80, 90, 95, 98, 99)]], "C01 tableau de M")
ok(tableaux("md", "C01-guided") == t[:1], "C01 tableau de l'énoncé vide")
ok(M(99) - M(98) == 5 and M(90) - M(80) == D("0.5"), "C01 masses perdues")
ps = [F(k, 10) for k in range(991)]
ok(all(M(p) < M(q) for p, q in zip(ps, ps[1:])), "C01 M croissante")
ok(M(96) == D("2.5") and [p for p in ps if M(p) == D("2.5")] == [96], "C01 2.5 kg : 96 %")
for a in range(1, 100):
    b = 2 * a - 100
    ok(F(1) / (100 - b) == F(1, 2) / (100 - a), f"C01 masse divisée par 2 pour a={a}, b={b}")
    ok((b >= 0) == (a >= 50), f"C01 possible si et seulement si a ≥ 50 (a={a})")
ok([2 * a - 100 for a in (99, 90, 60, 50, 40)] == [98, 80, 20, 0, -20], "C01 valeurs de b")
frais = D("0.84") / D("0.2")
ok(frais == D("4.2") and arrondi(100 * (1 / frais - 1), 1) == -76.2 and 1 / frais < D("0.25"), "C01 raisins")
ecrit("C01", "~5~ kg", "~98.99~ %", "~b=2a-100~", "$-76.2$ %", "~4.2~ kg", "~96~ %", "~a=50~", "\\dfrac{10}{100-p}")
ecrit("C01", "$-50$ %", "$-50.5$ %", "$+100$ %", "**~0.5~ kg**", "~98~, ~80~", "$b=2\\times40-100=-20$", versions=G)
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = blocs(d, f"C01-{v}", "courbe")
        ok(len(c) == 1 and "M(x) = 10/(100-x) sur [80 ; 99]" in c[0], f"{d}/C01-{v} courbe de M")
        for x, y in re.findall(r"[ABC]\((\d+) ; (\d+)\)", re.search(r"^points: (.*)$", c[0], re.M)[1]):
            ok(M(int(x)) == int(y), f"{d}/C01-{v} point ({x} ; {y}) sur la courbe")
for d in ("md", "en"):
    ok(not blocs(d, "C01-guided", "courbe") and "**5" not in lire(d, "C01-guided"), f"{d}/C01 : l'énoncé ne trace pas la réponse")


# ── C02 vin et eau : simulation exacte ──────────────────────────────────────────
def manoeuvre(v1, e1, v2, e2, c):
    """Une cuillère de c mL à l'aller, une au retour ; (vin, eau) de chaque verre."""
    p = c / (v1 + e1)
    v1, e1, v2, e2 = v1 - p * v1, e1 - p * e1, v2 + p * v1, e2 + p * e1
    p = c / (v2 + e2)
    return v1 + p * v2, e1 + p * e2, v2 - p * v2, e2 - p * e2


fin = manoeuvre(F(100), F(0), F(0), F(100), F(10))
ok(fin == (F(1000, 11), F(100, 11), F(100, 11), F(1000, 11)), "C02 contenus à la fin")
ok(arrondi(F(100, 11), 2) == 9.09 and arrondi(F(100, 11), 1) == 9.1, "C02 9.09 mL ; 9.1 %")
ok(tableaux("sol", "C02-guided") == [[fin[0], fin[1], 100], [fin[2], fin[3], 100]], "C02 tableau")
ok(tableaux("md", "C02-guided") == [], "C02 tableau de l'énoncé vide")
for V in (20, 50, 100, 250):
    for c in (1, 5, F(19, 2)):
        r = manoeuvre(F(V), F(0), F(0), F(V), F(c))
        ok(r[1] == r[2] == F(c) * V / (V + c) and r[0] + r[1] == V == r[2] + r[3], f"C02 cas général V={V}, c={c}")
identites("C02", DEUX, r"\dfrac{cV}{V+c}", [{"c": 10, "V": 100}, {"c": 3, "V": 7}, {"c": F(1, 2), "V": 9}], 2)
for noires in range(6):
    rouges = 5 - noires  # cartes rendues au premier paquet : noires + rouges = 5
    ok(21 + rouges + noires == 26 and noires == 5 - rouges, f"C02 cartes : {noires} noires d'un côté, autant de rouges de l'autre")
r = manoeuvre(F(100), F(0), F(0), F(200), F(10))
ok(r[1] == r[2] == F(200, 21) and arrondi(r[1], 2) == 9.52, "C02 volumes différents : 200/21 mL")
ok(r[0] + r[1] == 100 and r[2] + r[3] == 200, "C02 volumes totaux 100 et 200")
ok(arrondi(100 * r[1] / 100, 1) == 9.5 and arrondi(100 * r[2] / 200, 1) == 4.8, "C02 9.5 % et 4.8 %")
for w in range(0, 101, 5):
    w = F(w)
    s = manoeuvre(w, 100 - w, 100 - w, w, F(10))
    ok(s[0] == (9 * w + 100) / 11 and s[2] == 100 - s[0], f"C02 (9w+100)/11 pour w={w}")
    ok(100 - w + w / 10 == 100 - D("0.9") * w, f"C02 vin du second verre pour w={w}")
    ok(s[0] - s[1] == F(9, 11) * (2 * w - 100), f"C02 écart × 9/11 pour w={w}")
W = [{"w": x} for x in (0, 10, 55, 100, F(1, 3))]
identites("C02", DEUX, "2w-100", W, 2)
identites("C02", DEUX, r"\dfrac{100-0.9w}{11}", W, 1)
identites("C02", DEUX, "+0.1w", W, 1)
ok(arrondi(100 * (F(9, 11) - 1), 1) == -18.2 and F(81, 121) - 1 == F(-40, 121), "C02 taux −18.2 %")
ok(arrondi(100 * F(-40, 121), 1) == -33.1 and arrondi(100 * F(81, 121), 1) == 66.9, "C02 deux manœuvres")
etat, n = (F(100), F(0), F(0), F(100)), 0
while etat[0] - etat[1] >= 1:
    etat, n = manoeuvre(*etat, F(10)), n + 1
ok(n == 23 and etat[0] - etat[1] > 0, "C02 23 manœuvres (valeurs exactes), écart jamais nul")
ecrit("C02", "~9.09~ mL", "~9.52~ mL", "~9.5~ %", "~4.8~ %", "$-18.2$ %", "~23~", "\\dfrac{9w+100}{11}", "~w-(100-w)=2w-100~", "\\dfrac{200}{21}")
ecrit("C02", "**~9.1~ %**", "$-33.1$ %", "~66.9~ mL", "\\dfrac{8\\,100}{121}", "**~0.9w~ mL", "~V-x~", versions=G)

# ── C03 doubler ─────────────────────────────────────────────────────────────────
c2 = D("1.02")
ok(1000 * c2 == 1020 and 1000 * c2**2 == D("1040.4"), "C03 1 020 € et 1 040.40 €")
ok(round(100 * (c2**50 - 1)) == 169, "C03 +169 % en 50 ans")
ok(1000 * c2**35 < 2000 <= 1000 * c2**36 and arrondi(2000 - 1000 * c2**35, 2) == 0.11, "C03 36 ans, 11 centimes")


def duree(t):
    s, k = F(1), 0
    while s < 2:
        s, k = s * (1 + F(t) / 100), k + 1
    return k


taux = [1, 2, 5, 7, 10]
for v in DEUX:
    ok(tableaux("sol", f"C03-{v}") == [[*taux], [duree(x) for x in taux], [F(70, x) for x in taux]], f"C03-{v} tableau")
ok(tableaux("md", "C03-guided") == [taux], "C03 tableau de l'énoncé vide")
ok(all(0 <= duree(x) - F(70, x) <= 1 for x in taux), "C03 écart d'un an au plus, règle exacte ou trop courte")
ok(duree(35) == 3 and duree(100) == 1, "C03 35 % : 3 ans ; 100 % : 1 an")
for S in (1, 37, 1000):
    ok(all((S * c2**k >= 2 * S) == (c2**k >= 2) for k in range(60)), f"C03 durée indépendante de S={S}")
ok(all((1 + F(k, 100)) ** 2 == 1 + 2 * F(k, 100) + F(k, 100) ** 2 for k in range(-50, 50)), "C03 (1+x)²")
identites("C03", DEUX, "(1+x)^2", [{"x": x} for x in (F(1, 100), 2, -3)], 1)
u = D("1.01")
ok(u**2 - c2 == D("0.0001"), "C03 écart x²")
ok(arrondi(u**5 - D("1.05"), 4) == 0.001 and arrondi(u**10 - D("1.1"), 4) == 0.0046, "C03 écarts 0.0010 et 0.0046")
ok(u**69 < 2 < u**70, "C03 70 ans à 1 %")
ok(round(D("1.07") ** 100) == 868 < 2**10 == 1024 and round(D("1.07") ** 100 / c2**100) == 120, "C03 100 ans : 868, 120 fois")
ok(F(7, 2) == D("3.5"), "C03 taux 3.5 fois plus grand")
ok(D("1.07") ** 10 < 2 and D("1.071") ** 10 < 2 < D("1.072") ** 10, "C03 entre 7.1 % et 7.2 %")
ok(arrondi(100 * (1 / c2 - 1), 2) == -1.96, "C03 pouvoir d'achat −1.96 %")
ok(F(1, 2) < 1 / c2**35 < D("0.5001"), "C03 presque exactement la moitié en 35 ans")
ok(D("0.98") ** 34 > F(1, 2) > D("0.98") ** 35, "C03 population : 35 ans")
ecrit("C03", "$+169$ %", "~36~", "~7.1~ %", "~7.2~ %", "$-1.96$ %", "~70/2=35~", "~70/100=0.7~", "1.01^{69}\\approx1.987", "1.01^{70}\\approx2.007")
ecrit("C03", "$1\\,020$ €", "$1\\,040.40$ €", "~11~", "~868~", "~120~", "`annees(35)`", "~0.0046~", "0.98^{35}", versions=G)


# ── Programmes : lus dans les corrigés, exécutés ; énoncés à trous comparés ─────
def lancer(code):
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue().strip()


def meme_squelette(trous, complet):
    a, b = trous.splitlines(), complet.splitlines()
    return len(a) == len(b) and all(
        re.fullmatch(".+".join(re.escape(m) for m in x.split("......")), y) if "......" in x else x == y
        for x, y in zip(a, b)
    )


for d in ("sol", "sol-en"):
    for v in DEUX:
        p2, p3 = blocs(d, f"C02-{v}", "python"), blocs(d, f"C03-{v}", "python")
        ok(len(p2) == len(p3) == 1, f"{d} {v} : un programme dans C02 et dans C03")
        ok(lancer(p2[0])[1] == "23", f"{d}/C02-{v} programme : 23")
        f = lancer(p3[0])[0]["annees"]
        ok(all(f(x) == duree(x) for x in [*taux, 3, 4, 14, 35, 100]), f"{d}/C03-{v} fonction annees")
for d, s in (("md", "sol"), ("en", "sol-en")):
    for c in ("C02", "C03"):
        e, r = blocs(d, f"{c}-guided", "python"), blocs(s, f"{c}-guided", "python")
        ok(len(e) == len(r) == 1 and "......" in e[0] and meme_squelette(e[0], r[0]), f"{d}/{c} programme à trous")
        ok(not blocs(d, f"{c}-autonomous", "python"), f"{d}/{c} autonome : pas de programme donné")

print(f"OK : {nb} assertions ({relues} relations numériques relues)")
