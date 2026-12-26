"""Vérification des résultats des corrigés — « Suites géométriques · Grands classiques » (1re générale).

1. Fichiers : FR et EN au complet, mêmes formules, mêmes figures, même numérotation.
2. Toute relation écrite dans une formule est recalculée en valeur exacte ; « ≈ » est contrôlé à la précision affichée.
3. Chaque résultat des corrigés est recalculé indépendamment (terme à terme, sans la formule du terme général).
Fraction, sans sympy. Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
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


# ── Les suites du plan, calculées terme à terme (aucune formule du terme général) ──
def geo(premier, raison, rang0=0):
    termes = [F(premier)]

    def terme(n):
        n = F(n)
        assert n.denominator == 1 and n >= rang0
        while len(termes) <= n - rang0:
            termes.append(termes[-1] * F(raison))
        return termes[int(n) - rang0]

    return terme


def ari(premier, raison):
    return lambda n: F(premier) + F(raison) * F(n)


SUITES = {
    "C01": {"u": geo("0.1", 2), "v": geo(F(21) * F("29.7"), F(1, 2))},
    "C02": {"v": geo(1, F(1, 2))},
    "C03": {"u": geo(2, 2, 1)},
    "C04": {"p": geo(160, F(1500, 1000)), "q": geo(160, F(1100, 1000))},
    "C05": {"p": geo(1, 2), "r": ari(1, 1), "a": geo(10, 1 + F(3, 100)), "b": ari(15, "0.6")},
    "C06": {"c": geo(10, 3), "d": geo(1000, "0.8")},
}
VARIABLES = {"C01": "n", "C02": "k", "C03": "n", "C04": "n", "C05": "n", "C06": "nx"}


def valeur(e, fonctions, **v):
    """Valeur exacte d'une expression (LaTeX ou notation maison), None si elle n'est pas calculable."""
    e = e.replace("&", "").replace(r"\,", "").replace("R_0", "3")
    e = re.sub(r"\\dfrac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace("{", "(").replace("}", ")").replace(" ", "")
    lettres = "".join([*fonctions, *v]) or "@"
    if not e or not re.fullmatch(rf"[\d.+\-*/^(){lettres}]+", e):
        return None
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    var = "".join(v)
    e = re.sub(rf"(?<=\))(?=[(F{lettres}])", "*", e)
    if var:
        e = re.sub(rf"(?<=[{var}])(?=[(F{lettres}])", "*", e)
    return F(eval(e.replace("^", "**"), {"F": F, **fonctions, **{k: F(x) for k, x in v.items()}}))


REL = r"(\\approx|<=|>=|=|<|>)"
# Ordres de grandeur annoncés comme tels : vérifiés à 15 % près, et non à la dernière décimale.
ORDRES = {r"10^3", r"(10^3)^4", r"10^{12}", r"3\,700"}


def presque(x, texte):
    """x arrondi donne bien le nombre décimal écrit (éventuellement suivi d'une puissance de dix)."""
    t = texte.replace("&", "").strip()
    y = valeur(t, {})
    if t in ORDRES:
        return abs(x - y) <= F(15, 100) * y
    m = re.fullmatch(r"([\d.]+)(?:\\times10\^(?:\{(\d+)\}|(\d)))?", t.replace(r"\,", ""))
    assert m, f"approximation illisible : {texte}"
    dec = len(m[1].split(".")[1]) if "." in m[1] else 0
    return abs(x - y) <= F(1, 2 * 10**dec) * 10 ** int(m[2] or m[3] or 0)


def lignes_calcul(brute):
    brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
    return re.sub(r"\\\\\s*&", " ", brute).split("\\\\")


# ── Fichiers : FR et EN au complet, mêmes formules, tableaux, figures, numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == [f"C0{i}" for i in range(1, 7)], "plan : C01 à C06")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
generic = dict(x.split(": ") for x in (DIR / "generic.txt").read_text().splitlines())
ok({c: set(l.split(",")) for c, l in generic.items()} == {c: set(s) for c, s in SUITES.items()}, "generic.txt : les suites de chaque exercice")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def sans_texte(bloc):
    bloc = re.sub(r"^\s*(description|axes):.*$", "", bloc, flags=re.M)
    return re.sub(r'"(la personne|the person|g[ée]n[ée]ration)', '"', bloc)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        for t in ("courbe", "figure"):
            ok([sans_texte(x) for x in blocs(fr, nom, t)] == [sans_texte(x) for x in blocs(en, nom, t)], f"{nom} {t} {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = [x for x in n[0] if x[0].isdigit()]
    ok(4 <= len(q) <= 5 if nom.endswith("guided") else 3 <= len(q) <= 4, f"{nom} nombre de questions")
    ok("   d." not in n[0], f"{nom} : 3 sous-questions au plus")
    for d in ("md", "en"):
        ok(not blocs(d, nom, "courbe"), f"{d}/{nom} : aucun nuage de points dans l'énoncé")
        ok(len(blocs(d, nom, "figure")) == (nom[:3] in ("C03", "C06")), f"{d}/{nom} : figure d'énoncé")
    for d in ("md", "sol", "en", "sol-en"):
        ok(not re.search(r"\\(log|ln|sum|lim|quad|boxed|phantom|varphi|varepsilon)|logarithm", lire(d, nom)), f"{d}/{nom} : hors programme ou commande interdite")

# ── Toutes les relations écrites sont recalculées ───────────────────────────────
relues = litterales = 0
restes = set()
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        cle = nom[:3]
        fct = SUITES[cle]
        for brute in brutes(lire(d, nom)):
            for ligne in lignes_calcul(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    op, g, r = m[i], m[i - 1], m[i + 1]
                    if not g.replace("&", "").strip():  # ligne « &≈ … » : suite de la ligne précédente
                        continue
                    x, y = valeur(g, fct), valeur(r, fct)
                    if x is not None and y is not None:
                        vrai = presque(x, r) if op == r"\approx" else {"=": x == y, "<": x < y, ">": x > y, "<=": x <= y, ">=": x >= y}[op]
                        ok(vrai, f"{d}/{nom} : {g} {op} {r}")
                        relues += 1
                        continue
                    ecrit_ = (cle, (g + op + r).replace("&", "").replace(" ", "").replace(r"\,", ""))
                    for var in VARIABLES[cle]:
                        t = [(valeur(g, fct, **{var: k}), valeur(r, fct, **{var: k})) for k in (3, 6, 11)]
                        if op == "=" and None not in t[0] and all(p == s for p, s in t):
                            ok(True, "")
                            litterales += 1
                            break
                    else:
                        restes.add(ecrit_)
ok(relues >= 560, f"relations numériques relues : {relues}")
ok(litterales >= 80, f"identités littérales relues : {litterales}")
# Ce qui reste n'est ni une égalité numérique ni une identité : liste fermée (valeurs d'une variable, inéquations de C06).
INEQUATIONS = {
    F(2, 3): ["3(1-x)<1", "3-3x<1", "2<3x", r"\dfrac{2}{3}<x"],
    F(14, 15): ["15(1-x)<1", "15-15x<1", "14<15x", r"\dfrac{14}{15}<x"],
}
VALEURS = {("C02", "k=7")} | {("C05", f"n={k}") for k in (0, 1, 2, 4, 65, 66)}
ok(restes == VALEURS | {("C06", l) for ls in INEQUATIONS.values() for l in ls}, f"relations non classées : {restes}")
for seuil, ls in INEQUATIONS.items():
    for l in ls:
        g, r = l.split("<")
        for x in [F(i, 60) for i in range(61)] + [seuil, seuil + F(1, 10**6)]:
            ok((valeur(g, {}, x=x) < valeur(r, {}, x=x)) == (x > seuil), f"C06 {l} en {x}")


def ecrit(cle, *morceaux, versions=DEUX):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def absent(cle, *morceaux, versions=DEUX):
    """L'énoncé (figures et descriptions comprises) ne donne pas la réponse."""
    for d in ("md", "en"):
        for v in versions:
            for m in morceaux:
                ok(m not in lire(d, f"{cle}-{v}"), f"{d}/{cle}-{v} : « {m} » dévoilé dans l'énoncé")


def tableaux(dossier, nom):
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[F(v) for v in re.findall(r"\$([+-]?[\d./]+)\$", x)] for x in lignes]
    return [c for c in cellules if c]


def premier(test, debut=0):
    """Premier rang qui convient ; le précédent ne convient pas."""
    n = next(n for n in range(debut, 500) if test(n))
    ok(n > debut and not test(n - 1), "rang précédent exclu")
    return n


arrondi = lambda x, dec=0: F(int(x * 10**dec + F(1, 2)), 10**dec)

# ── C01 pliage ──────────────────────────────────────────────────────────────────
u, v = SUITES["C01"]["u"], SUITES["C01"]["v"]
ok([u(1), u(2), u(3)] == [F("0.2"), F("0.4"), F("0.8")], "C01 premiers termes")
ok(all(u(n) == F("0.1") * 2**n and v(n) == F("623.7") * F("0.5") ** n for n in range(60)), "C01 termes généraux")
ok(all(u(n + 1) > u(n) and v(n + 1) < v(n) for n in range(60)), "C01 sens de variation")
for n, mm in ((10, 100), (20, 10**5), (30, 10**8)):
    ok(abs(u(n) - mm) < F(8, 100) * mm, f"C01 ordre de grandeur après {n} plis")
ok(u(20) == F("104857.6") and arrondi(u(20) / 1000) == 105, "C01 u(20)")
ok(premier(lambda n: u(n) > 330 * 1000) == 22 and (arrondi(u(21) / 1000), arrondi(u(22) / 1000)) == (210, 419), "C01 tour Eiffel")
ok(premier(lambda n: u(n) > 8849 * 1000) == 27 and (arrondi(u(26) / 1000), arrondi(u(27) / 1000)) == (6711, 13422), "C01 Everest")
lune = 384400 * 10**6
ok(lune == F("3.844") * 10**11 and premier(lambda n: u(n) > lune) == 42, "C01 Lune")
ok((arrondi(u(41) / 10**6), arrondi(u(42) / 10**6)) == (219902, 439805), "C01 km aux plis 41 et 42")
ok(F(1, 2) < u(41) / lune < F(6, 10), "C01 un peu plus de la moitié du chemin")
ok(F(21) * F("29.7") == F("623.7") and (arrondi(v(7), 1), u(7)) == (F("4.9"), F("12.8")), "C01 après 7 plis")
ok((arrondi(v(10), 1), u(10), arrondi(u(10) / 10, 1)) == (F("0.6"), F("102.4"), F("10.2")) and v(10) < 1, "C01 après 10 plis")
ok(u(12) == F("409.6") and arrondi(u(12) / 10) == 41, "C01 12 plis")
ecrit("C01", "~27~", "~42~", r"$219\,902$ km", "~10.2~ cm", "~41~ cm", r"$6\,711$ m", r"$13\,422$ m")
ecrit("C01", "~22~", "~210~ m", "~419~ m", "~105~ m", r"$439\,805$ km", "~4.9~ cm²", "~12.8~ mm", versions=G)
absent("C01", "Gallivan", r"0.1\times", "0.5^", "~22~", "~27~", "~42~")

# ── C02 nénuphar ────────────────────────────────────────────────────────────────
jour = lambda j: SUITES["C02"]["v"](30 - j)  # part du lac à la fin du jour j
ok(jour(30) == 1 and jour(29) == F(1, 2) and jour(28) == F(1, 4), "C02 devinette")
ok(all(jour(j + 1) == 2 * jour(j) for j in range(1, 30)), "C02 double chaque jour")
ok([F(j, 30) for j in range(31)].index(F(1, 2)) == 15, "C02 croissance linéaire : 15e jour")
ok(jour(25) == F(1, 32) and arrondi(100 * jour(25), 1) == F("3.1"), "C02 25e jour")
ok(premier(lambda k: jour(30 - k) < F(1, 100)) == 7 and premier(lambda j: jour(j) > F(1, 100), 1) == 24, "C02 23e et 24e jours")
ok((arrondi(100 * jour(23), 1), arrondi(100 * jour(24), 1)) == (F("0.8"), F("1.6")), "C02 0.8 % et 1.6 %")


def couvert(part, lac=1):
    """Jour où une surface qui double, égale à part à la fin du jour 30, couvre le lac."""
    j = 30
    while part >= 2 * lac:
        part, j = part / 2, j - 1
    while part < lac:
        part, j = part * 2, j + 1
    return j, part == lac


ok(couvert(F(2)) == (29, True) and couvert(F(1), 2) == (31, True) and couvert(F(1), 1000) == (40, False), "C02 29e, 31e, 40e jours")
reste, table = jour(28) * (1 - F(3, 4)), []
for j in range(28, 33):
    table.append(reste)
    reste *= 2
ok(table == [F(1, 16), F(1, 8), F(1, 4), F(1, 2), 1], "C02 arrachage des trois quarts : 32e jour")
ok([2 * (1 - F(t, 100)) for t in (40, 60, 50)] == [F("1.2"), F("0.8"), 1], "C02 arrachage chaque soir")
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C02-guided") == [[*range(28, 33)], table], f"{d}/C02 tableau")
    for w in DEUX:
        c = blocs(d, f"C02-{w}", "courbe")
        ok(len(c) == 1 and "w(n) = 100*0.5^(30-n) pour n de 22 à 30" in c[0], f"{d}/C02-{w} nuage")
        pts = re.findall(r"\((\d+) ; ([\d.]+)\)", c[0])
        ok([int(x) for x, _ in pts] == [*range(22, 31)] and all(abs(100 * jour(int(x)) - F(y)) <= F(5, 1000) for x, y in pts), f"{d}/C02-{w} description")
for w in DEUX:
    for t in ("29e", "40e"):
        ok(t in lire("sol", f"C02-{w}"), f"C02-{w} {t}")
    for t in ("29th", "40th"):
        ok(t in lire("sol-en", f"C02-{w}"), f"C02-{w} {t}")
ok(all(t in lire("sol", "C02-guided") for t in ("28e", "15e", "23e", "31e", "32e")) and "24e" in lire("sol", "C02-autonomous"), "C02 jours FR")
ok(all(t in lire("sol-en", "C02-guided") for t in ("28th", "15th", "23rd", "31st", "32nd")) and "24th" in lire("sol-en", "C02-autonomous"), "C02 jours EN")
ecrit("C02", "~1.2~", "~0.8~", "~20~ %", "~50~ %")
ecrit("C02", "~3.1~ %", "~2~", versions=G)
ecrit("C02", "~0.8~ %", "~1.6~ %", versions=A)
absent("C02", "29e", "29th", "15e", "15th", "23e", "23rd", "24e", "24th", "0.5^", "~50~")

# ── C03 ancêtres ────────────────────────────────────────────────────────────────
u = SUITES["C03"]["u"]
ok([u(n) for n in (1, 2, 3, 4, 10)] == [2, 4, 8, 16, 1024] and all(u(n) == 2**n for n in range(1, 60)), "C03 u(n) = 2^n")
ok(10 * 25 == 250 and F(1000, 25) == 40, "C03 250 ans, 40 générations")
terre = 300 * 10**6
ok(F("1.1") * 10**12 <= u(40) + 5 * 10**10 and u(40) > 10**12 and 3000 < u(40) / terre < 3700, "C03 plus de 3 000 fois")
ok(premier(lambda n: u(n) > terre, 1) == 29 and (u(28), u(29)) == (268435456, 536870912) and 29 * 25 == 725, "C03 génération 29, 725 ans")
ok(1000 // 30 == 33 and arrondi(u(33) / 10**9, 1) == F("8.6") and 28 < u(33) / terre < 30, "C03 30 ans par génération")


def lire_arbre(bloc):
    points = [(F(x), F(y), c) for x, y, c in re.findall(r'^\s*point\((\S+), (\S+), etiquette="aucune", couleur="(\w+)"\)', bloc, re.M)]
    traits = [tuple(F(z) for z in t) for t in re.findall(r"segment\(point\((\S+), (\S+), visible=faux\), point\((\S+), (\S+), visible=faux\)", bloc)]
    return points, traits


for d in ("md", "en"):
    for w in DEUX:
        points, traits = lire_arbre(blocs(d, f"C03-{w}", "figure")[0])
        etages = [[p for p in points if p[1] == y] for y in sorted({p[1] for p in points})]
        ok([len(e) for e in etages] == [1, 2, 4, 6], f"{d}/C03-{w} : 1, 2, 4, 6 points")
        ok([p[2] for p in points].count("orange") == 2, f"{d}/C03-{w} : couple orange")
        for i, e in enumerate(etages):
            for x, y, c in e:
                parents = [t for t in traits if t[:2] == (x, y)]
                enfants = [t for t in traits if t[2:] == (x, y)]
                ok(len(parents) == (2 if i < 3 else 0), f"{d}/C03-{w} : deux parents")
                ok(len(enfants) == (0 if i == 0 else 2 if c == "orange" else 1), f"{d}/C03-{w} : enfants")
        gp = sorted({t[0] for t in traits for p in points if p[2] == "orange" and t[2:] == p[:2]})
        ok(gp == sorted(p[0] for p in etages[2])[1:3], f"{d}/C03-{w} : B et C, un de chaque côté")
ok(8 - 2 == 6 and 6 * 2 == 12, "C03 cousins germains")
ecrit("C03", "~29~", "~725~", "~6~", "~12~", "~u(3)=8~", "~u(4)=16~", r"3\,700")
ecrit("C03", "~250~", "~40~", "~33~", "~30~", versions=G)
absent("C03", "~4~ grands", "~6~", "~8~", "~12~", "~29~", "~40~", " 6 ", " six ", " 8 ")
absent("C03", "2^n", versions=A)

# ── C04 Ponzi ───────────────────────────────────────────────────────────────────
p, q = SUITES["C04"]["p"], SUITES["C04"]["q"]
entree = [160]
for n in range(5):
    entree.append(F(entree[-1] * 1500, 1000))  # l'argent du mois n+1 paie exactement les clients du mois n
ok(entree == [160, 240, 360, 540, 810, 1215] == [p(n) for n in range(6)], "C04 premiers mois")
ok(all(p(n) == 160 * F("1.5") ** n and q(n) == 160 * F("1.1") ** n for n in range(80)), "C04 termes généraux")
ok(160 * 1000 == 160000 and 160 * 1500 == 240000, "C04 mois 0")
ok(arrondi(p(12)) == 20759, "C04 mois 12")
ok(premier(lambda n: p(n) >= 100000) == 16 and premier(lambda n: p(n) >= 8 * 10**9) == 44 and F(44, 12) < 4, "C04 mois 16 et 44")
ok(premier(lambda n: q(n) >= 100000) == 68, "C04 mois 68")
perte, gain = entree[5] * 1000, sum(entree[:5]) * 500
ok(sum(entree[:5]) == 2110 and (perte, gain, perte - gain) == (1215000, 1055000, 160000), "C04 bilan")
ok(sum(entree) * 1000 - sum(entree[:5]) * 1500 == 160000 == entree[0] * 1000, "C04 la caisse de l'escroc")
for d in ("sol", "sol-en"):
    for w in DEUX:
        t = tableaux(d, f"C04-{w}")
        ok(t == [[0, 4, 2110, 500, gain], [5, 1215, -1000, -perte], [1, 160000, 160000]], f"{d}/C04-{w} tableau")
        ok(sum(l[-1] for l in t) == 0, f"{d}/C04-{w} somme nulle")
ecrit("C04", "~16~", "~44~", "~68~", r"$1\,215\,000$ €", r"$1\,055\,000$ €", r"$160\,000$ €", "~1.5~", "~1.1~")
ecrit("C04", r"$240\,000$ €", "~p(2)=360~", "~p(3)=540~", r"$20\,759$", versions=G)
absent("C04", "~1.5~", "1.5^", "~240~", "~360~", "~16~", "~44~", "~68~", r"160\,000", r"1\,215")
absent("C04", "1.1", versions=A)

# ── C05 Malthus ─────────────────────────────────────────────────────────────────
p, r, a, b = (SUITES["C05"][x] for x in "prab")
ok([p(n) for n in range(6)] == [1, 2, 4, 8, 16, 32] and [r(n) for n in range(6)] == [1, 2, 3, 4, 5, 6], "C05 premiers termes")
ok([r(n) / p(n) for n in (0, 1, 2, 4)] == [1, 1, F("0.75"), F("0.3125")] and F("0.3125") < F(1, 3), "C05 part de chacun")
ok((F(200, 25), p(8), r(8), arrondi(100 * r(8) / p(8), 1)) == (8, 256, 9, F("3.5")), "C05 200 ans")
ok((F(300, 25), p(12), r(12)) == (12, 4096, 13), "C05 300 ans")
ok(premier(lambda n: a(n) > b(n)) == 52 and all(a(n) > b(n) for n in range(52, 300)), "C05 52 ans")
ok(premier(lambda n: a(n) > b(n) + 15) == 66 and 66 - 52 == 14, "C05 66 ans, 14 ans de répit")
ecart = [b(n) - a(n) for n in range(70)]
ok(all((ecart[n + 1] > ecart[n]) == (a(n) < 20) for n in range(69)), "C05 l'écart grandit tant que a < 20 millions, puis se réduit")
rangs = [0, 20, 40, 51, 52]
for d in ("sol", "sol-en"):
    for w in DEUX:
        t = tableaux(d, f"C05-{w}")
        if w == "guided":
            ok(t[:3] == [[*range(5)], [p(n) for n in range(5)], [r(n) for n in range(5)]], f"{d}/C05 tableau 1")
            t = t[3:]
        ok(t[0] == rangs and t[2] == [b(n) for n in rangs] and len(t) == 4, f"{d}/C05-{w} rangs, b")
        ok(all(abs(x - a(n)) <= F(5, 1000) for x, n in zip(t[1], rangs)) and len(t[1]) == 5, f"{d}/C05-{w} a")
        ok(all(abs(x - b(n) + a(n)) <= F(5, 1000) for x, n in zip(t[3], rangs)) and len(t[3]) == 5, f"{d}/C05-{w} écart")
        c = blocs(d, f"C05-{w}", "courbe")
        ok(len(c) == 1 and "p(n) = 2^n pour n de 0 à 5   bleu" in c[0] and "r(n) = n+1 pour n de 0 à 5   orange" in c[0], f"{d}/C05-{w} nuages")
        ok("1, 2, 4, 8, 16, 32" in c[0] and "1, 2, 3, 4, 5, 6" in c[0], f"{d}/C05-{w} description")
ok(2025 - 1800 == 225 == 9 * 25 and 2**9 == 512 and F(512, 8) == 64, "C05 512 milliards")
ok(2022 - 1800 == 222 and 2**3 == 8 and F(222, 3) == 74, "C05 un doublement tous les 74 ans")
ecrit("C05", "~52~ ", "~66~ ", "~14~ ", "~512~", "~74~", "~3.5~ %", "~64~")
ecrit("C05", r"$4\,096$", "~13~", "~0.75~", "~0.3125~", versions=G)
absent("C05", "~52~", "~66~", "~14~", "~512~", "~74~", "2^n", "1+n", "~3.5~")
absent("C05", "1.03", "0.6n", versions=A)

# ── C06 épidémie ────────────────────────────────────────────────────────────────
c, e = SUITES["C06"]["c"], SUITES["C06"]["d"]
ok([c(n) for n in range(5)] == [10, 30, 90, 270, 810] and all(c(n) == 10 * 3**n for n in range(30)), "C06 c(n)")
ok(F(30, 5) == 6 and c(6) == 7290, "C06 30 jours")
ok(premier(lambda n: c(n) >= 10**6) == 11 and (c(10), c(11)) == (590490, 1771470) and 11 * 5 == 55, "C06 un million")
ok(c(15) == 143489070 and F("1.9") < c(15) / (69 * 10**6) < F("2.2"), "C06 c(15), le double de la population")
ok(all(e(n) == 1000 * F("0.8") ** n and e(n + 1) < e(n) for n in range(60)) and 10 * F("0.8") == 8, "C06 d(n)")
ok(premier(lambda n: e(n) < 10) == 21 and 21 * 5 == 105, "C06 105 jours")
ok([3 * (1 - F(x, 100)) for x in (50, 70)] == [F("1.5"), F("0.9")], "C06 50 % et 70 %")
ok(F("0.66") < F(2, 3) < F("0.67") and arrondi(100 * F(14, 15), 1) == F("93.3"), "C06 67 % et 93.3 %")
for d in ("sol", "sol-en"):
    for w in DEUX:
        k = blocs(d, f"C06-{w}", "courbe")
        ok(len(k) == 1 and "c(n) = 10*3^n pour n de 0 à 4" in k[0], f"{d}/C06-{w} nuage")
        ok(re.findall(r"\((\d) ; (\d+)\)", k[0]) == [(str(n), str(c(n))) for n in range(5)], f"{d}/C06-{w} description")
for d in ("md", "en"):
    for w in DEUX:
        points, traits = lire_arbre(blocs(d, f"C06-{w}", "figure")[0])
        ok([x[2] for x in points] == ["rouge"] + ["orange"] * 3 + ["bleu"] * 9 and len(traits) == 12, f"{d}/C06-{w} : 1, 3, 9 points")
        ok(all(len([t for t in traits if t[:2] == x[:2]]) == (0 if x[2] == "bleu" else 3) for x in points), f"{d}/C06-{w} : 3 traits par malade")
ecrit("C06", r"$7\,290$", "~55~", "~105~", "~21~", "~67~ %", "~93.3~ %", r"143\,489\,070", "~143~")
ecrit("C06", "~1.5~", "~0.9~", "~8~", versions=G)
absent("C06", "3^", "0.8^", "~55~", "~105~", "~21~", "~11~", r"7\,290", r"\dfrac", "~67~", "93")

print(f"OK : {nb} assertions ({relues} relations numériques et {litterales} identités littérales relues)")
