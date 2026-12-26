"""Vérification des résultats des corrigés — « Second degré · Grands classiques » (1re générale).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Toute relation numérique ou littérale
écrite dans une formule est recalculée en valeur exacte ; « ≈ » est contrôlé à la précision affichée. Fraction, sans sympy.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-second-degre/classiques/verif/assert_all.py
"""

import json
import re
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DEUX, G, A = ("guided", "autonomous"), ("guided",), ("autonomous",)
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    return re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)


def brutes(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


def valeur(e, fonctions, **v):
    """Valeur exacte d'une expression (LaTeX ou notation maison), None si elle n'est pas calculable."""
    e = e.replace("&", "").replace(r"\,", "")
    e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(" ", "")
    lettres = "".join([*fonctions, *v]) or "@"
    if not e or not re.fullmatch(rf"[\d.+\-*/^(){lettres}]+", e):
        return None
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    var = "".join(v)
    e = re.sub(rf"(?<=\))(?=[(F{lettres}])", "*", e)
    if var:
        e = re.sub(rf"(?<=[{var}])(?=[(F{lettres}])", "*", e)
    return eval(e.replace("^", "**"), {"F": F, **fonctions, **{k: F(x) for k, x in v.items()}})


REL = r"(\\approx|\\geqslant|\\leqslant|<=|>=|=|<|>)"


def lignes_calcul(brute):
    brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
    return re.sub(r"\\\\\s*&", " ", brute).split("\\\\")


# ── Les fonctions du plan, écrites sous leur forme de départ (jamais celle que l'élève doit trouver) ──
def D_cout(c):
    """Bénéfice = (prix - coût) × quantité."""
    return lambda x: (F(x) - c) * (1200 - 100 * F(x))


cable = lambda x: F(45 - 5, 200**2) * F(x) ** 2 + 5
FONCTIONS = {
    "C01": {"f": cable, "g": lambda x: cable(F(x) - 200)},
    "C02": {
        "f": lambda x: F(x) - F("0.005") * F(x) ** 2,
        "g": lambda x: 2 * F(x) - F("0.0125") * F(x) ** 2,
        "h": lambda x: F("0.5") * F(x) - F("0.003125") * F(x) ** 2,
    },
    "C03": {"R": D_cout(0), "B": D_cout(2), "D": D_cout(4)},
    "C04": {k: (lambda p: lambda x: F(x) / 100 * (800 - p * F(x)))(p) for k, p in (("f", 8), ("g", 10), ("h", 5))},
}
VARIABLES = {"C01": "xa", "C02": "xt", "C03": "xc", "C04": "x"}

# ── Fichiers : FR et EN au complet, mêmes formules, tableaux, figures, numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : C01 à C04")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def sans_texte(bloc):
    return re.sub(r"^\s*(description|axes):.*$", "", bloc, flags=re.M)


INTERDITS = r"discriminant|canonique|dérivée|completed square|derivative|b/\(2a\)|\\quad|\\boxed|\\phantom"
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        for t in ("courbe", "figure", "variation"):
            ok([sans_texte(x) for x in blocs(fr, nom, t)] == [sans_texte(x) for x in blocs(en, nom, t)], f"{nom} {t} {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q in (4, 5) if nom.endswith("guided") else 3 <= q <= 4, f"{nom} nombre de questions")
    ok("   d." not in n[0], f"{nom} : 3 sous-questions au plus")
    for d in ("md", "sol", "en", "sol-en"):
        ok(not re.search(INTERDITS, lire(d, nom), re.I), f"{d}/{nom} : rien hors programme")
    for d in ("md", "en"):
        ok(not blocs(d, nom, "courbe") and not blocs(d, nom, "variation"), f"{d}/{nom} : ni courbe ni tableau dans l'énoncé")
        ok(len(blocs(d, nom, "figure")) == (nom[:3] == "C01"), f"{d}/{nom} : figure du pont seulement en C01")

# ── Toutes les relations écrites sont recalculées ───────────────────────────────
# Purement numériques : valeur exacte. Avec une variable : identité testée sur un échantillon ; les équations et
# valeurs données (membres non identiques) sont comptées à part, avec la liste fermée de leurs solutions.
relues = litterales = 0
non_identites = set()
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        cle = nom[:3]
        fct = FONCTIONS[cle]
        for brute in brutes(lire(d, nom)):
            for ligne in lignes_calcul(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y = valeur(m[i - 1], fct), valeur(m[i + 1], fct)
                    ok(m[i] == "=", f"{d}/{nom} : seule relation attendue « = », lu {ligne}")
                    if x is not None and y is not None:
                        ok(x == y, f"{d}/{nom} : {m[i - 1]} = {m[i + 1]}")
                        relues += 1
                        continue
                    essais = [dict(zip(VARIABLES[cle], v)) for v in ((6, 3), (7, 5), (11, 2))]
                    t = [(valeur(m[i - 1], fct, **e), valeur(m[i + 1], fct, **e)) for e in essais]
                    if None in t[0]:
                        non_identites.add((cle, "?" + ligne.strip()))
                    elif all(p == r for p, r in t):
                        ok(True, "")
                        litterales += 1
                    else:
                        non_identites.add((cle, (m[i - 1] + "=" + m[i + 1]).replace("&", "").replace(" ", "").replace(r"\,", "")))
ok(relues >= 240, f"relations numériques relues : {relues}")
ok(litterales >= 160, f"identités littérales relues : {litterales}")

# Équations : liste fermée, avec TOUTES leurs solutions parmi les entiers de -500 à 500 et les dixièmes utiles.
EQUATIONS = {
    ("C01", "40000a+5=45"): {F("0.001")}, ("C01", "40000a=40"): {F("0.001")}, ("C01", "a=0.001"): {F("0.001")},
    ("C01", "g(x)=45"): {0, 400}, ("C01", "0.001x^2-0.4x+45=45"): {0, 400}, ("C01", "0.001x^2-0.4x=0"): {0, 400},
    ("C01", "x(0.001x-0.4)=0"): {0, 400}, ("C01", "0.001x=0.4"): {400},
    ("C02", "f(x)=0"): {0, 200}, ("C02", "0.005x=1"): {200}, ("C02", "0.0125x=2"): {160}, ("C02", "0.003125x=0.5"): {160},
    ("C04", "g(x)=0"): {0, 80}, ("C04", "h(x)=0"): {0, 160}, ("C04", "0.1x=8"): {80}, ("C04", "0.05x=8"): {160},
}
ESSAIS = [F("0.001"), *map(F, range(-500, 501))]
for (cle, eq), sols in EQUATIONS.items():
    var = "a" if "a" in eq else "x"
    g, r = eq.split("=")
    trouve = {s for s in ESSAIS if valeur(g, FONCTIONS[cle], **{var: s}) == valeur(r, FONCTIONS[cle], **{var: s})}
    ok(trouve == sols, f"{cle} : solutions de {eq} : {trouve}")
# Équations à racines carrées ou en t, traitées plus bas ; valeurs de x, t, c et égalités avec y ou des lettres.
AUTRES = {("C01", e) for e in ("f(x)=30", "0.001x^2+5=30", "0.001x^2=25", "x^2=25000", "?c=5", "?f(x)=ax^2+c", "f(x)=ax^2+5")}
AUTRES |= {("C02", e) for e in ("5t^2=45", "t^2=9", "x=20t", r"t=\dfrac{x}{20}", "?a=-0.0125", "?c=45", "?y=45-0.0125x^2", "?y=45-5t^2")}
AUTRES |= {("C01", f"x={k}") for k in (-150, 0, 100, 150, 200, 400)} | {("C02", f"t={k}") for k in range(4)}
AUTRES |= {("C02", f"x={k}") for k in (0, 40, 80, 100, 160, 200)} | {("C03", f"c={k}") for k in (0, 2, 4)}
AUTRES |= {("C03", f"x={k}") for k in (4, 6, 8)} | {("C04", f"x={k}") for k in (0, 30, 40, 50, 70, 80, 160)}
reste = {x for x in non_identites if not x[1].startswith("?y &=")}
ok(reste == set(EQUATIONS) | AUTRES, f"équations : {reste ^ (set(EQUATIONS) | AUTRES)}")
ok(len(non_identites - reste) == 1, "C02 : un seul calcul de y sur plusieurs lignes")


def ecrit(cle, *morceaux, versions=DEUX):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def tableaux(dossier, nom):
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[F(v) for v in re.findall(r"\$(-?[\d.]+)\$", re.sub(r"^\s*\|[^|]*\|", "|", x))] for x in lignes]
    return [c for c in cellules if c]


def lire_variation(bloc):
    """domaine, puis pour chaque ligne : (genre, étiquette, {clé: valeur})."""
    domaine = [F(x) for x in re.search(r"domain: (.*)", bloc)[1].split(",")]
    lignes = []
    for genre, nom, corps in re.findall(r"^\s*(sign|variation): (.*)\n((?:\s+-?[\d.,-]+: .*\n)+)", bloc, re.M):
        lignes.append((genre, nom, dict(x.strip().split(": ") for x in corps.strip().splitlines())))
    return domaine, lignes


def verifie_variation(bloc, cle, label):
    dom, lignes = lire_variation(bloc)
    ok(dom == sorted(dom) and lignes, f"{label} : domaine")
    for genre, nom, cases in lignes:
        fct = lambda x: valeur(nom, FONCTIONS[cle], x=x)
        if genre == "variation":
            ok(len(cases) == len(dom) == 3, f"{label} : trois valeurs")
            hauteurs = [cases[str(x)].split(", ") for x in dom]
            ok([F(h[0]) for h in hauteurs] == [fct(x) for x in dom], f"{label} : images de {nom}")
            for k in (0, 1):
                pts = [fct(dom[k] + (dom[k + 1] - dom[k]) * F(i, 40)) for i in range(41)]
                sens = 1 if hauteurs[k + 1][1] == "top" else -1
                ok({hauteurs[k][1], hauteurs[k + 1][1]} == {"top", "bottom"}, f"{label} : flèche")
                ok(all((b - a) * sens > 0 for a, b in zip(pts, pts[1:])), f"{label} : sens de variation")
        else:
            for a, b in zip(dom, dom[1:]):
                signe = cases[f"{a},{b}"]
                pts = [fct(a + (b - a) * F(i, 40)) for i in range(1, 40)]
                ok(all((y > 0) == (signe == "+") and y != 0 for y in pts), f"{label} : signe de {nom} sur ({a} ; {b})")
            ok({F(k) for k in cases if "," not in k} == {x for x in dom if fct(x) == 0}, f"{label} : zéros de {nom}")


NB_TABLEAUX = {"C01-guided": 2, "C01-autonomous": 1, "C02-guided": 2, "C02-autonomous": 1}
for nom in sorted(attendus):
    tabs = blocs("sol", nom, "variation")
    ok(len(tabs) == NB_TABLEAUX.get(nom, 2), f"{nom} : nombre de tableaux de variation et de signes")
    for i, b in enumerate(tabs):
        verifie_variation(b, nom[:3], f"{nom} tableau {i + 1}")


def verifie_courbe(bloc, cle, sommets, label):
    """Formules tracées = fonctions de l'exercice ; points nommés = sommets."""
    for nom, expr, a, b in re.findall(r"^\s*([a-zA-Z])\(x\) = (\S+) sur \[(\d+) ; (\d+)\]", bloc, re.M):
        for i in range(21):
            x = int(a) + (int(b) - int(a)) * F(i, 20)
            cible = 45 - 5 * (x / 20) ** 2 if nom == "p" else FONCTIONS[cle][nom](x)
            ok(valeur(expr, {}, x=x) == cible, f"{label} : courbe {nom} en {x}")
    lus = re.findall(r"([A-Z])\((\d+) ; (\d+)\)", re.search(r"^\s*points: (.*)$", bloc, re.M)[1])
    ok([(n, int(x), int(y)) for n, x, y in lus] == sommets, f"{label} : points")


def sommet(fct, a, b, pas=F(1, 2)):
    """Maximum cherché par balayage, sans formule."""
    xs = [a + pas * i for i in range(int((b - a) / pas) + 1)]
    m = max(fct(x) for x in xs)
    return [x for x in xs if fct(x) == m], m


# ── C01 pont suspendu ───────────────────────────────────────────────────────────
f, g = FONCTIONS["C01"]["f"], FONCTIONS["C01"]["g"]
ok(all(f(x) == F("0.001") * x * x + 5 for x in range(-200, 201)), "C01 f(x)")
ok(f(200) == f(-200) == 45 and f(0) == 5 == min(f(x) for x in range(-200, 201)), "C01 données")
ok([f(x) for x in (0, 50, 100, 150)] == [5, F("7.5"), 15, F("27.5")] == [f(-x) for x in (0, 50, 100, 150)], "C01 suspentes")
ok(len(range(-150, 151, 50)) == 7 and sum(f(x) for x in range(-150, 151, 50)) == 105, "C01 105 m")
ok(f(100) - f(0) == 10 == F(1, 4) * (f(200) - f(0)), "C01 un quart de la montée")
ok(F("157.5") ** 2 < 25000 < F("158.5") ** 2 and f(F("157.5")) < 30 < f(F("158.5")), "C01 158 à l'unité")
ok((200 - F("42.5")) ** 2 < 25000 < (200 - F("41.5")) ** 2, "C01 42 m à 1 m près")
ok(all(g(x) == F("0.001") * x * x - F("0.4") * x + 45 for x in range(401)), "C01 g(x) = f(x - 200)")
ok(g(0) == g(400) == 45 and [x for x in range(401) if g(x) == min(map(g, range(401)))] == [200] and g(200) == 5, "C01 sommet (200 ; 5)")
ecrit("C01", "~f(x)=0.001x^2+5~.**", "~105~ m", "~158~", "~-158~", "~42~ m", "~x=200~")
ecrit("C01", "$(200\\,;5)$.**", "~10~ m, ", versions=G)
for nom in ("C01-guided", "C01-autonomous"):
    b = blocs("md", nom, "figure")[0]
    ok("0.05*i*i+2.5" in b and "0.05*(i+1)*(i+1)+2.5" in b, f"{nom} figure : câble")  # abscisses / 10, hauteurs / 2
    ok(all(F("0.05") * X * X + F("2.5") == f(10 * X) / 2 for X in range(-20, 21)), f"{nom} figure : échelle")
    haut = {int(x): F(y) for x, y in re.findall(r"segment\(point\((-?\d+), 0, visible=faux\), point\(\1, ([\d.]+), visible=faux\), couleur=\"orange\"", b)}
    ok(haut == {X: f(10 * X) / 2 for X in range(-15, 16, 5)}, f"{nom} figure : suspentes")

# ── C02 boulet ──────────────────────────────────────────────────────────────────
f, g, h = (FONCTIONS["C02"][k] for k in "fgh")
ts, xs2, ys2 = [0, 1, 2, 3], [20 * t for t in range(4)], [45 - 5 * t * t for t in range(4)]
ok(xs2 == [0, 20, 40, 60] and ys2 == [45, 40, 25, 0], "C02 tableau")
ok(all(45 - 5 * F(x, 20) ** 2 == 45 - F("0.0125") * x * x == 45 - F(5 * x * x, 400) for x in range(61)), "C02 y en fonction de x")
ok([t for t in range(100) if 5 * t * t == 45] == [3], "C02 3 secondes")
ok(all(f(x) == x * (1 - F("0.005") * x) for x in range(201)) and f(200) == 0, "C02 portée 200")
ok(sommet(f, 0, 200) == ([100], 50) and f(160) == 32 and f(160) - 30 == 2, "C02 sommet, rempart")
ok(all((f(F(x, 2)) > 32) == (80 < x < 320) for x in range(401)), "C02 au-dessus de 32 m")
ok(all(g(x) == x * (2 - F("0.0125") * x) and h(x) == x * (F("0.5") - F("0.003125") * x) for x in range(161)), "C02 g et h factorisées")
ok(g(160) == h(160) == 0 and sommet(g, 0, 160) == ([80], 80) and sommet(h, 0, 160) == ([80], 20), "C02 portées et sommets de g et h")
# cohérence du modèle : même vitesse v (v² = 2 000), y = x·p − 5x²(1 + p²)/v², pentes 1, 2 et 0.5 ; pente 1 = 45°, portée maximale
portee = lambda p: F(2000) * p / (5 * (1 + p * p))
ok(all(F(5) * (1 + p * p) / 2000 == a for p, a in ((F(1), F("0.005")), (F(2), F("0.0125")), (F(1, 2), F("0.003125")))), "C02 même vitesse de départ")
ok(portee(F(1)) == 200 == max(portee(F(k, 20)) for k in range(1, 200)) and portee(F(2)) == portee(F(1, 2)) == 160, "C02 45° va le plus loin")
ecrit("C02", "~200~ m", "~50~ m.**", "~2~ m", "~160~ m", "~3~", "~40~ m", r"$45^\circ$")
ecrit("C02", "~80~ m", "~20~ m", versions=G)
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C02-guided") == [ts, xs2, ys2], f"{d}/C02 tableau de points")
    ok(tableaux(d, "C02-autonomous") == [ts, xs2, ys2, [200, 160, 160], [50, 80, 20]], f"{d}/C02 tableau des tirs")
    for v in DEUX:
        c = blocs(d, f"C02-{v}", "courbe")
        ok(len(c) == 2, f"{d}/C02-{v} deux graphiques")
        verifie_courbe(c[0], "C02", [("A", 0, 45), ("B", 20, 40), ("C", 40, 25), ("D", 60, 0)], f"{d}/C02-{v}")
        verifie_courbe(c[1], "C02", [("S", 100, 50), ("T", 80, 80), ("U", 80, 20)], f"{d}/C02-{v}")

# ── C03 prix ────────────────────────────────────────────────────────────────────
R, B, D = (FONCTIONS["C03"][k] for k in "RBD")
quantite = lambda x: 1200 - 100 * F(x)
ok([R(x) for x in (1, 4, 8, 10)] == [1100, 3200, 3200, 2000] and [quantite(x) for x in (1, 4)] == [1100, 800], "C03 recettes")
ok(all(R(x) == -100 * x * (x - 12) for x in range(13)) and R(0) == R(12) == 0, "C03 R factorisée")
ok(sommet(R, 0, 12) == ([6], 3600) and quantite(6) == 600, "C03 prix idéal sans coût")
ok(all((R(F(x, 10)) >= 3200) == (40 <= x <= 80) for x in range(121)), "C03 de 4 € à 8 €")
ok(sommet(B, 2, 12) == ([7], 2500) and quantite(7) == 500 and B(6) == 2400, "C03 coût de 2 €")
ok(sommet(D, 4, 12) == ([8], 1600), "C03 coût de 4 €")
for c in range(0, 12):
    ok(sommet(D_cout(c), F(c), F(12))[0] == [6 + F(c, 2)] == [F(c + 12, 2)], f"C03 coût {c} : prix idéal")
ok((F(9) + 2) / 2 - F(9) / 2 == 1, "C03 la moitié de la hausse")
ecrit("C03", "~6~ €", "~600~", r"$3\,600$ €", "~4~ €", "~8~ €", "~7~ €", r"$2\,500$ €", "~1~ €", r"$6+\dfrac{c}{2}$ euros.**")
ecrit("C03", "~8~ €", r"$1\,600$ €", "~500~", versions=G)
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = blocs(d, f"C03-{v}", "courbe")
        ok(len(c) == 1, f"{d}/C03-{v} un graphique")
        verifie_courbe(c[0], "C03", [("S", 6, 3600), ("T", 7, 2500)], f"{d}/C03-{v}")

# ── C04 Laffer ──────────────────────────────────────────────────────────────────
f, g, h = (FONCTIONS["C04"][k] for k in "fgh")
ok([800 - 8 * x for x in (0, 50, 100)] == [800, 400, 0], "C04 revenus déclarés")
for fct, a in ((f, "0.08"), (g, "0.1"), (h, "0.05")):
    ok(all(fct(x) == 8 * x - F(a) * x * x for x in range(101)), f"C04 8x - {a}x²")
ok(sommet(f, 0, 100) == ([50], 200) and f(0) == f(100) == 0, "C04 sommet de f")
ok([f(x) for x in (70, 60, 30, 20)] == [168, 192, 168, 128], "C04 quatre recettes")
ok(all((f(F(x, 2)) >= 168) == (60 <= x <= 140) for x in range(201)), "C04 au moins 168")
ok(sommet(g, 0, 80) == ([40], 160) and g(80) == 0 and 800 - 10 * 80 == 0, "C04 sommet de g")
ok(sommet(h, 0, 100) == ([80], 320) and h(160) == 0 and h(100) == 300 == 800 - 5 * 100, "C04 sommet de h")
lignes = [[fct(x) for fct in (f, g, h)] for x in (45, 40)]
ok(lignes == [[198, F("157.5"), F("258.75")], [192, 160, 240]], "C04 de 45 % à 40 %")
ok([b > a for a, b in zip(*lignes)] == [False, True, False], "C04 le ministre : vrai avec g seulement")
ecrit("C04", "~200~", "~192~", "~128~", "~30~ %", "~70~ %", "~160~", "~320~", "~50~ %", "~40~ %", "~80~ %")
ecrit("C04", "~300~", r"$(80\,;320)$", r"$(50\,;200)$", versions=G)
for d in ("sol", "sol-en"):
    for v in DEUX:
        ok(tableaux(d, f"C04-{v}") == lignes, f"{d}/C04-{v} tableau du ministre")
        c = blocs(d, f"C04-{v}", "courbe")
        ok(len(c) == 1, f"{d}/C04-{v} un graphique")
        verifie_courbe(c[0], "C04", [("S", 50, 200), ("T", 40, 160), ("U", 80, 320)], f"{d}/C04-{v}")

print(f"OK : {nb} assertions ({relues} relations numériques et {litterales} identités littérales relues)")
