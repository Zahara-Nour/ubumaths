"""Vérification des résultats des corrigés — « Dénombrement · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), par énumération directe
dès que possible ; les programmes Python des énoncés et des corrigés sont extraits des fichiers et exécutés ;
les figures sont comparées à verif/figures.py, et relues (chemin, croisements, régions) à partir du texte du bloc.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-denombrement/classiques/verif/assert_all.py
"""

import contextlib
import importlib.util
import io
import itertools
import json
import math
import random
import re
import sys
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path

getcontext().prec = 40
sys.dont_write_bytecode = True
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n_ok = 0
ln, e = math.log, math.e


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def arr(x, texte, label):
    """x, arrondi au nombre de décimales de `texte`, s'écrit `texte`."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    ok(f"{x:.{d}f}" == texte, f"{label} : {x} écrit {texte}")


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


# ── Fichiers : au complet, même numérotation, mêmes formules en FR et EN, interdits, renvois ──
cles = [x["key"] for x in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == [f"C0{i}" for i in range(1, 9)], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-e]\.)", re.M)
INTERDITS = (
    r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\lfloor|\\rfloor|\\sum|\\ln [^(]|\d\{,\}\d|@@|~~"
    r"|arrangement[s]? de \w+ parmi|loi binomiale|binomial distribution|congru"
)
FICHE = re.compile(r"```figure.*?```", re.S)


def formules(t):
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", FICHE.sub("", t), re.S)


for d in DOSSIERS:
    ok({p.name for p in (DIR / d).iterdir()} == {f"{a}.md" for a in attendus}, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout {nums}")
    premier = sum(x[0] != " " for x in nums[0])
    ok(premier <= 6 if nom.endswith("guided") else 2 <= premier <= 4, f"{nom} : nombre de questions")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = Counter(formules(lire(fr, nom))), Counter(formules(lire(en, nom)))
        ok(a == b, f"{fr}/{nom} : formules différentes {a - b} {b - a}")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(INTERDITS, t), f"{d}/{nom} : {re.search(INTERDITS, t)}")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"questions? (\d)\)(?: ([a-e])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")
        nu = re.sub(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~|`[^`]+`", "", t, flags=re.S)
        ok(not re.search(r"[\[\]]", nu), f"{d}/{nom} : crochet dans le texte")

# ── Figures ─────────────────────────────────────────────────────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
trouves = {}
for d in DOSSIERS:
    for nom in attendus:
        blocs = [
            "\n".join(ligne.removeprefix(m[1]) for ligne in m[0].split("\n")) for m in figures.MOTIF.finditer(lire(d, nom))
        ]
        if blocs:
            trouves[f"{d}/{nom}"] = blocs
ok(trouves == figures.attendus(), "figures calculées")
SEGMENT = re.compile(r'^segment\(point\(([-\d.]+), ([-\d.]+), visible=faux\), point\(([-\d.]+), ([-\d.]+), visible=faux\), couleur="(\w+)"', re.M)
POINT = re.compile(r'^(\w+) = point\(([-\d.]+), ([-\d.]+), etiquette="[\w-]+", couleur="(\w+)"\)', re.M)


def segments(bloc, couleur):
    return [tuple(map(float, m[:4])) for m in SEGMENT.findall(bloc) if m[4] == couleur]


def points(bloc, couleur):
    return [(float(x), float(y)) for _, x, y, c in POINT.findall(bloc) if c == couleur]


# ── C01 anniversaires ───────────────────────────────────────────────────────


def p1(n, jours=365):
    return 1 - F(math.perm(jours, n), jours**n)


for jours in (3, 4, 5):  # formule contrôlée par énumération, sur une année très courte
    for n in range(1, 6):
        tous = list(itertools.product(range(jours), repeat=n))
        ok(F(sum(len(set(u)) < n for u in tous), len(tous)) == p1(n, jours), f"C01 formule {jours}, {n}")
P1 = {n: p1(n) for n in range(1, 368)}
ok(P1[1] == 0 and P1[365] < 1 and P1[366] == P1[367] == 1, "C01 cas limites")
ok(all(1 - P1[n + 1] == (1 - P1[n]) * F(365 - n, 365) and P1[n + 1] > P1[n] for n in range(1, 366)), "C01 relation, croissance")
for n, t in ((22, "0.476"), (23, "0.507"), (30, "0.706"), (57, "0.990")):
    arr(float(P1[n]), t, f"C01 p({n})")
SEUILS = [min(n for n in P1 if P1[n] > s) for s in (F(1, 2), F(9, 10), F(99, 100))]
ok(SEUILS == [23, 41, 57], "C01 seuils")
q = F(364, 365)
arr(float(1 - q**22), "0.059", "C01 le même que vous")
ok(min(m for m in range(1, 400) if 1 - q**m > F(1, 2)) == 253 == comb(23, 2), "C01 253")
arr(ln(2) / ln(365 / 364), "252.7", "C01 quotient")
ok(len(list(itertools.combinations(range(23), 2))) == 253, "C01 paires")
ok(all(math.exp(-x) >= 1 - x for x in (k / 50 for k in range(-300, 301))), "C01 e^-x")
ok(all(1 - float(P1[n]) <= math.exp(-n * (n - 1) / 730) for n in range(2, 366)), "C01 majoration")
L2 = Decimal(2).ln()
ok(str(Decimal(253) / 365).startswith("0.6931506") and Decimal(253) / 365 > Decimal("0.69315") > L2, "C01 de justesse")
for N, avant, apres, t in ((10**4, 118, 119, "13862.9"), (10**6, 1177, 1178, "1386294.4")):
    borne = 2 * N * L2
    arr(borne, t, f"C01 2N ln 2, N = {N}")
    ok(min(n for n in range(2, 2000) if n * (n - 1) > borne) == apres == avant + 1, f"C01 codes, N = {N}")
    libre = 1.0
    for k in range(apres):
        libre *= 1 - k / N
    ok(libre < 0.5, f"C01 doublon probable, N = {N}")
ok((118 * 117, 119 * 118, 1177 * 1176, 1178 * 1177) == (13806, 14042, 1384152, 1386506), "C01 produits")

# ── C02 dérangements ────────────────────────────────────────────────────────


def derangements(n):
    return [s for s in itertools.permutations(range(1, n + 1)) if all(s[i] != i + 1 for i in range(n))]


LD = {n: derangements(n) for n in range(1, 9)}
D = {n: len(LD[n]) for n in LD}
ok([D[n] for n in range(1, 7)] == [0, 1, 2, 9, 44, 265], "C02 petits cas")
ok(LD[3] == [(2, 3, 1), (3, 1, 2)], "C02 liste n = 3")
ok([s for s in LD[4] if s[0] == 2] == [(2, 1, 4, 3), (2, 3, 4, 1), (2, 4, 1, 3)], "C02 liste n = 4")
for n in range(3, 9):
    for k in range(1, n):
        avec = [s for s in LD[n] if s[n - 1] == k]
        ok(sum(s[k - 1] == n for s in avec) == D[n - 2], f"C02 échange {n}, {k}")
        ok(sum(s[k - 1] != n for s in avec) == D[n - 1], f"C02 pas d'échange {n}, {k}")
for n in range(9, 31):
    D[n] = (n - 1) * (D[n - 1] + D[n - 2])
ok([D[n] for n in range(7, 11)] == [1854, 14833, 133496, 1334961], "C02 D(7) à D(10)")
ok(all(D[n] == n * D[n - 1] + (-1) ** n for n in range(2, 31)), "C02 seconde relation")
p2 = {n: F(D[n], factorial(n)) for n in D}
ok(all(p2[n] == p2[n - 1] + F((-1) ** n, factorial(n)) for n in range(2, 31)), "C02 relation sur p")
ok(p2[4] == F(9, 24) == F(3, 8), "C02 p(4)")
arr(float(p2[5]), "0.3667", "C02 p(5)")
arr(float(p2[6]), "0.3681", "C02 p(6)")
arr(float(p2[10]), "0.3679", "C02 p(10)")
arr(1 / e, "0.3679", "C02 1/e")
E = Decimal(1).exp()
I = {0: E - 1}
for n in range(1, 13):
    I[n] = E - n * I[n - 1]


def integrale(n, m=2000):
    """Méthode de Simpson sur [0 ; 1]."""
    g = [(k / m) ** n * math.exp(k / m) for k in range(m + 1)]
    return (g[0] + g[m] + 4 * sum(g[1:m:2]) + 2 * sum(g[2:m:2])) / (3 * m)


ok(abs(I[1] - 1) < Decimal(10) ** -30, "C02 I(1)")
for n in range(0, 11):
    ok(abs(integrale(n) - float(I[n])) < 1e-9 and 0 <= I[n] <= E / (n + 1), f"C02 I({n})")
for n in range(1, 11):
    pn = Decimal(p2[n].numerator) / p2[n].denominator
    ok(abs(pn - (1 / E + (-1) ** n * I[n] / (E * factorial(n)))) < Decimal(10) ** -30, f"C02 formule {n}")
    ok(abs(pn - 1 / E) <= Decimal(1) / factorial(n + 1), f"C02 écart {n}")
ok(all(D[n] == int(factorial(n) / E + Decimal("0.5")) for n in range(2, 31)), "C02 entier le plus proche")
ok(F(1, factorial(11)) < F(3, 10**8), "C02 1/11!")
arr(factorial(10) / E, "1334960.92", "C02 10!/e")
ok(factorial(10) == 3628800, "C02 10!")
for n in range(1, 8):
    perms = list(itertools.permutations(range(n)))
    ok(all(sum(s[i] == i for s in perms) == factorial(n - 1) for i in range(n)), f"C02 X_i, n = {n}")
    ok(F(sum(sum(s[i] == i for i in range(n)) for s in perms), len(perms)) == 1, f"C02 E(X), n = {n}")

# ── C03 poker ───────────────────────────────────────────────────────────────


def compter_mains(hauteurs, basse_as):
    """Énumère toutes les mains : hauteurs codées de 0 (la plus petite) à h − 1 (l'as)."""
    h = len(hauteurs)
    suites = {tuple(range(i, i + 5)) for i in range(h - 4)} | ({(0, 1, 2, 3, h - 1)} if basse_as else set())
    noms = {(4, 1): "carré", (3, 2): "full", (3, 1, 1): "brelan", (2, 2, 1): "double paire", (2, 1, 1, 1): "paire"}
    total = Counter()
    for ens in itertools.combinations_with_replacement(range(h), 5):
        c = Counter(ens)
        if max(c.values()) > 4:
            continue
        mains = math.prod(comb(4, k) for k in c.values())
        if len(c) < 5:
            total[noms[tuple(sorted(c.values(), reverse=True))]] += mains
        else:
            unies = sum(len(set(x)) == 1 for x in itertools.product(range(4), repeat=5))
            suite = ens in suites
            total["quinte flush" if suite else "couleur"] += unies
            total["quinte" if suite else "rien"] += mains - unies
    return total


ok(len(list(itertools.combinations(range(16), 5))) == comb(16, 5), "C03 combinaisons")
M = compter_mains(range(13), True)
attendu = {
    "quinte flush": 40, "carré": 624, "full": 3744, "couleur": 5108, "quinte": 10200,
    "brelan": 54912, "double paire": 123552, "paire": 1098240, "rien": 1302540,
}  # fmt: skip
ok(dict(M) == attendu and sum(M.values()) == comb(52, 5) == 2598960, f"C03 neuf mains {M}")
ok(list(attendu.values()) == sorted(attendu.values()), "C03 ordre et rareté")
ok(F(624, 2598960) == F(1, 4165), "C03 carré : 1 sur 4 165")
for dossier in ("sol", "sol-en"):
    for v, attendues in (("guided", 9), ("autonomous", 4)):
        lignes = re.findall(r"^ *\| [\w ]+ \| \$([\d\\,]+)\$ \| \$(0\.\d+)\$ \|$", lire(dossier, f"C03-{v}"), re.M)
        ok([int(a.replace(r"\,", "")) for a, _ in lignes] == list(attendu.values())[:attendues], f"C03 tableau {dossier} {v}")
        for a, b in lignes:
            arr(int(a.replace(r"\,", "")) / 2598960, b, "C03 probabilité")
ok(13 * comb(4, 3) * 12 * comb(4, 2) == 3744 and 13 * 4 * comb(12, 2) * 16 == 54912, "C03 full, brelan")
ok(13 * 6 * 12 * 6 * 44 == 247104 == 2 * 123552 and comb(13, 2) * 36 * 44 == 123552, "C03 erreur de l'élève")
ok(comb(13, 5) == 1287 and 4 * 1287 - 40 == 5108 and 10 * 4**5 - 40 == 10200, "C03 couleurs, quintes")
ok(13 * 6 * comb(12, 3) * 64 == 1098240 and comb(12, 3) == 220, "C03 paires")
ok((comb(13, 5) - 10) * (4**5 - 4) == 1277 * 1020 == 1302540, "C03 rien")
ok(40 + 624 + 3744 + 5108 + 10200 == 19716 and 19716 + 54912 + 123552 + 1098240 == 1296420, "C03 sommes partielles")
ok(1296420 + 1302540 == 2598960, "C03 somme")
M32 = Counter()  # 32 cartes : les 201 376 mains une à une, cartes codées 4 × hauteur + couleur
suites32 = {tuple(range(i, i + 5)) for i in range(4)}
for main in itertools.combinations(range(32), 5):
    h = tuple(c // 4 for c in main)
    if len({c % 4 for c in main}) == 1:
        M32["quinte flush" if h in suites32 else "couleur"] += 1
    else:
        motif = sorted(Counter(h).values())
        M32["carré" if motif == [1, 4] else "full" if motif == [2, 3] else "autre"] += 1
ok(sum(M32.values()) == comb(32, 5) == 201376, "C03 32 cartes, total")
ok([M32[x] for x in ("quinte flush", "couleur", "carré", "full")] == [16, 208, 224, 1344], "C03 32 cartes")
ok({k: M32[k] for k in ("quinte flush", "couleur", "carré", "full")} == {k: compter_mains(range(8), False)[k] for k in ("quinte flush", "couleur", "carré", "full")}, "C03 deux méthodes")  # fmt: skip
ok(4 * comb(8, 5) - 16 == 208 and 8 * 28 == 224 and 8 * 4 * 7 * 6 == 1344, "C03 32 cartes, calculs")

# ── C04 anagrammes ──────────────────────────────────────────────────────────
maths = sorted("".join(x) for x in itertools.permutations("MATHS"))
ok(len(maths) == 120 and maths.index("MATHS") + 1 == 53, "C04 rang de MATHS")
ok(sum(m[0] in "AH" for m in maths) == 48 and sum(m.startswith(("MAH", "MAS")) for m in maths) == 4, "C04 avant MATHS")
ok([m for m in maths if m.startswith("MAT")] == ["MATHS", "MATSH"] and "TASHM" in maths, "C04 mots en MAT")
peints = Counter("".join(x) for x in itertools.permutations("ANAGRAMME"))
ok(len(peints) == 30240 and set(peints.values()) == {12} and sum(peints.values()) == 362880, "C04 ANAGRAMME")
ok(Counter("ANAGRAMME") == {"A": 3, "M": 2, "N": 1, "G": 1, "R": 1, "E": 1}, "C04 lettres")
ok((comb(9, 3), comb(6, 2), factorial(4)) == (84, 15, 24) and 84 * 15 * 24 == 30240, "C04 seconde méthode")
ok(sum(m[0] == m[-1] == "A" for m in peints) == 2520 == factorial(7) // 2, "C04 commence et finit par A")
ok(sum("AAA" in m for m in peints) == 2520, "C04 trois A côte à côte")
ok(sum("MM" in m for m in peints) == 6720 == factorial(8) // 6, "C04 deux M côte à côte")
ok(sum("AA" not in m for m in peints) == 12600 == 360 * comb(7, 3), "C04 jamais deux A voisins")
ok(len({m.replace("A", "") for m in peints}) == 360 == factorial(6) // 2, "C04 six autres lettres")
ok(F(12600, 30240) == F(5, 12), "C04 probabilité")
arr(5 / 12, "0.417", "C04 probabilité")


def nb_mots(reste):
    """Nombre de mots différents, compté lettre après lettre."""
    if not any(reste):
        return 1
    return sum(nb_mots((*reste[:i], x - 1, *reste[i + 1 :])) for i, x in enumerate(reste) if x)


ok(Counter("MISSISSIPPI") == {"I": 4, "S": 4, "P": 2, "M": 1} and nb_mots((4, 4, 2, 1)) == 34650, "C04 MISSISSIPPI")
ok(factorial(11) == 39916800 and 24 * 24 * 2 == 1152 and factorial(11) // 1152 == 34650, "C04 11!")
for t in ((1, 2, 3), (2, 2, 2), (4, 1), (3, 3, 1)):
    lettres = "".join(c * x for c, x in zip("abc", t))
    ok(len(set(itertools.permutations(lettres))) == factorial(sum(t)) // math.prod(map(factorial, t)), f"C04 formule {t}")
ok(all(nb_mots((k, n - k)) == comb(n, k) for n in range(1, 10) for k in range(n + 1)), "C04 deux lettres")

# ── C05 chemins ─────────────────────────────────────────────────────────────


def chemins(a, b):
    return ["".join(m) for m in itertools.product("DH", repeat=a + b) if m.count("D") == a]


C64 = chemins(6, 4)
ok(len(C64) == 210 == comb(10, 4), "C05 chemins")
par_A = [m for m in C64 if m[:6].count("D") == 4]
ok(len(par_A) == 90 == comb(6, 2) * comb(4, 2) and len(C64) - len(par_A) == 120, "C05 par A")
ok(all(len(chemins(a, b)) == comb(a + b, a) for a in range(6) for b in range(6)), "C05 cas général")
for dossier in ("md", "en"):
    for v in ("guided", "autonomous"):
        bloc = trouves[f"{dossier}/C05-{v}"][0]
        pas = segments(bloc, "orange")
        ok(pas[0][:2] == (0, 0) and pas[-1][2:] == (6, 4), "C05 figure, extrémités")
        ok(all(a[2:] == b[:2] for a, b in zip(pas, pas[1:])), "C05 figure, chemin d'un seul tenant")
        code = "".join({(1, 0): "D", (0, 1): "H"}[(c - a, d - b)] for a, b, c, d in pas)
        ok(code in C64 and code not in par_A, "C05 figure : évite A")
        ok(dict((n, (x, y)) for n, x, y, _ in POINT.findall(bloc)) == {"O": ("0", "0"), "A": ("4", "2"), "B": ("6", "4")}, "C05 points")  # fmt: skip
for dossier in ("sol", "sol-en"):
    ok(f"**{code}**" in lire(dossier, "C05-guided"), "C05 code du chemin")
for m in range(8):
    for n in range(8):
        for r in range(min(m, n) + 1):
            ok(comb(m + n, r) == sum(comb(m, k) * comb(n, r - k) for k in range(r + 1)), f"C05 Vandermonde {m}, {n}, {r}")
mots10 = [m for m in itertools.product("DH", repeat=10) if m.count("H") == 4]
ok([sum(m[:6].count("H") == k for m in mots10) for k in range(5)] == [1, 24, 90, 80, 15], "C05 découpage m = 6, n = 4")
ok([(comb(6, k), comb(4, 4 - k)) for k in range(5)] == [(1, 1), (6, 4), (15, 6), (20, 4), (15, 1)], "C05 termes")
ok(all(comb(2 * n, n) == sum(comb(n, k) ** 2 for k in range(n + 1)) for n in range(30)), "C05 carrés")


def p5(n):
    return F(comb(2 * n, n), 4**n)


for n in range(1, 6):  # toutes les suites de choix d'Alice et de Bob
    rencontres = 0
    for alice in itertools.product((0, 1), repeat=n):
        for bob in itertools.product((0, 1), repeat=n):
            a, b = (0, 0), (n, n)
            for j in range(n):
                a = (a[0] + alice[j], a[1] + 1 - alice[j])
                b = (b[0] - bob[j], b[1] - 1 + bob[j])
                assert sum(a) == j + 1 and sum(b) == 2 * n - j - 1 and max(a) <= n and min(b) >= 0
                assert j == n - 1 or a != b
            rencontres += a == b
    ok(F(rencontres, 4**n) == p5(n), f"C05 rendez-vous {n}")
ok(p5(4) == F(70, 256) and p5(1) == F(1, 2), "C05 p(4)")
arr(70 / 256, "0.273", "C05 p(4)")
arr(1 / math.sqrt(2), "0.707", "C05 1/√2")
for n in range(1, 200):
    ok(p5(n + 1) == p5(n) * F(2 * n + 1, 2 * n + 2) and p5(n) ** 2 <= F(1, n + 1), f"C05 suite {n}")
    ok((2 * n + 1) ** 2 * (n + 2) == 4 * n**3 + 12 * n**2 + 9 * n + 2, "C05 développement 1")
    ok(4 * (n + 1) ** 3 == 4 * n**3 + 12 * n**2 + 12 * n + 4, "C05 développement 2")
    ok(4 * (n + 1) ** 3 - (2 * n + 1) ** 2 * (n + 2) == 3 * n + 2, "C05 différence")

# ── C06 binôme ──────────────────────────────────────────────────────────────


def produit(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def puissance(p, n):
    r = [1]
    for _ in range(n):
        r = produit(r, p)
    return r


for n in range(1, 11):
    mots = Counter(m.count("a") for m in itertools.product("ab", repeat=n))
    ok([mots[k] for k in range(n + 1)] == [comb(n, k) for k in range(n + 1)] and sum(mots.values()) == 2**n, f"C06 preuve {n}")
    for a, b in ((2, 3), (-1, 1), (F(1, 2), -5)):
        ok((a + b) ** n == sum(comb(n, k) * a**k * b ** (n - k) for k in range(n + 1)), f"C06 formule {n}")
    ok(all(comb(n, k - 1) + comb(n, k) == comb(n + 1, k) for k in range(1, n + 1)), "C06 Pascal")
    parties = [c for k in range(n + 1) for c in itertools.combinations(range(n), k)]
    ok(len(parties) == 2**n and sum(len(c) % 2 == 0 for c in parties) == 2 ** (n - 1), f"C06 parités {n}")
    ok(sum(map(len, parties)) == n * 2 ** (n - 1) == sum(k * comb(n, k) for k in range(n + 1)), f"C06 somme {n}")
    ok(F(sum(map(len, parties)), len(parties)) == F(n, 2), "C06 moyenne")
ok(puissance([2, 1], 5) == [32, 80, 80, 40, 10, 1], "C06 (x + 2)^5")
ok(puissance([-1, 2], 6)[3] == -160 == comb(6, 3) * 8 * -1, "C06 coefficient")
ok(11**4 == 14641 and 11**5 == 161051, "C06 puissances de 11")
ok([comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1] and [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1], "C06 lignes")
quatre = [comb(10, k) * F(1, 100) ** k for k in range(4)]
ok(quatre == [1, F(1, 10), F(45, 10**4), F(12, 10**5)] and sum(quatre) == F(110462, 10**5), "C06 1.01^10, quatre termes")
arr(1.01**10, "1.104622", "C06 1.01^10")
arr(float(F(101, 100) ** 10 - sum(quatre)), "0.000002", "C06 1.01^10, écart")
x, y = 1, 0  # (2 + √3)^n = x + y√3
for _ in range(10):
    x, y = 2 * x + 3 * y, x + 2 * y
ok(2 * x == 524174 and x == 262087, "C06 S")
termes = [(k, comb(10, k), 3 ** (k // 2), 2 ** (10 - k)) for k in range(0, 11, 2)]
for dossier in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        t = lire(dossier, f"C06-{v}").replace(r"\,", "")
        lus = re.findall(r"^ *\| \$(\d+)\$ \| \$(\d+)\\times(\d+)\\times(\d+)\$ \| \$(\d+)\$ \|$", t, re.M)
        ok([tuple(map(int, u)) for u in lus] == [(*u, u[1] * u[2] * u[3]) for u in termes], "C06 tableau")
ok(sum(u[1] * u[2] * u[3] for u in termes) == 262087, "C06 total")
R3 = Decimal(3).sqrt()
petit = (2 - R3) ** 10
ok(R3 > Decimal("1.73") and 0 < petit < Decimal("0.27") ** 10 < Decimal(10) ** -5, "C06 majoration")
arr(0.27**10 * 1e6, "2.1", "C06 0.27^10")
grand = (2 + R3) ** 10
ok(str(grand).startswith("524173.99999") and str(grand)[12] != "9", "C06 exactement cinq 9")
ok(Decimal("524173.99999") < grand < 524174, "C06 encadrement")
arr(grand, "524173.999998", "C06 presque entier")

# ── C07 cordes ──────────────────────────────────────────────────────────────


def R(n):
    return 1 + comb(n, 2) + comb(n, 4)


def regions(pts):
    """Régions du disque, par la formule d'Euler sur le graphe dessiné : S sommets, A arêtes, A − S + 1 (graphe connexe)."""
    n = len(pts)
    cordes = list(itertools.combinations(range(n), 2))
    sur = {c: 0 for c in cordes}
    croix = []
    for (a, b), (c, d) in itertools.combinations(cordes, 2):
        if len({a, b, c, d}) == 4 and (a < c < b) != (a < d < b):
            croix.append(figures.croisement(pts[a], pts[b], pts[c], pts[d]))
            sur[(a, b)] += 1
            sur[(c, d)] += 1
    sommets = n + len(croix)
    aretes = n + sum(x + 1 for x in sur.values())  # n arcs, et chaque corde en morceaux
    return aretes - sommets + 1, croix


ok([R(n) for n in range(1, 11)] == [1, 2, 4, 8, 16, 31, 57, 99, 163, 256], "C07 valeurs")
random.seed(7)
for n in range(2, 11):
    angles = sorted(random.uniform(0, 2 * math.pi) for _ in range(n))
    nb, croix = regions([(math.cos(a), math.sin(a)) for a in angles])
    ok(nb == R(n) and len(croix) == comb(n, 4), f"C07 comptage direct, n = {n}")


def ajout_par_ajout(n):
    """Cordes tracées une à une dans un ordre quelconque : 1 + (croisements avec les précédentes)."""
    cordes = list(itertools.combinations(range(n), 2))
    random.shuffle(cordes)
    total = 1
    for i, (a, b) in enumerate(cordes):
        total += 1 + sum((a < c < b) != (a < d < b) for c, d in cordes[:i] if len({a, b, c, d}) == 4)
    return total


ok(all(ajout_par_ajout(n) == R(n) for n in range(1, 12)), "C07 corde après corde")
ok(all(R(n) == sum(comb(n - 1, k) for k in range(5)) for n in range(2, 60)), "C07 ligne n − 1")
ok(all(R(n) == 2 ** (n - 1) for n in range(1, 6)) and R(6) == 2**5 - 1 and R(10) == 2**8 == 256, "C07 puissances de 2")
ok((comb(6, 2), comb(6, 4), comb(7, 2), comb(7, 4), comb(8, 2), comb(8, 4), comb(10, 2), comb(10, 4)) == (15, 15, 21, 35, 28, 70, 45, 210), "C07 détails")  # fmt: skip
ok(sum(comb(9, k) for k in range(5)) == sum(comb(9, k) for k in range(5, 10)) == 256, "C07 moitié de la ligne 9")
for n in range(1, 60):
    ok(24 * R(n) == n**4 - 6 * n**3 + 23 * n**2 - 18 * n + 24, "C07 polynôme")
    ok(n * (n - 1) * (n - 2) * (n - 3) == n**4 - 6 * n**3 + 11 * n**2 - 6 * n, "C07 produit développé")
    ok(F(R(n), 2 ** (n - 1)) == F(n**4, 12 * 2**n) * (1 - F(6, n) + F(23, n**2) - F(18, n**3) + F(24, n**4)), "C07 quotient")
ok(F(R(200), 2**199) < F(1, 10**40), "C07 limite")
hexagone = [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)) for k in range(6)]
centre = [c for c in regions(hexagone)[1] if math.hypot(*c) < 1e-9]
ok(len(centre) == 3, "C07 hexagone régulier : trois diagonales au centre, donc un triangle de moins")
for dossier in ("md", "en"):
    for v in ("guided", "autonomous"):
        bloc = trouves[f"{dossier}/C07-{v}"][0]
        ok(len(points(bloc, "noir")) == 7 and len(segments(bloc, "bleu")) == 3 + 6, "C07 figure de l'énoncé")
        ok(not re.search(r"\b8\b", bloc.split("---")[0].split("description")[1]), "C07 énoncé sans réponse")
for dossier in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        for bloc, n in zip(trouves[f"{dossier}/C07-{v}"], (5, 6)):
            pts, marques = points(bloc, "noir"), points(bloc, "orange")
            ok(len(pts) == n and all(abs(math.hypot(*u) - 2) < 1e-3 for u in pts), f"C07 figure {n} : points sur le cercle")
            ok({(*a, *b) for a, b in itertools.combinations(pts, 2)} == set(segments(bloc, "bleu")), f"C07 figure {n} : cordes")
            nb, croix = regions(pts)
            ok(nb == R(n) and len(marques) == len(croix) == comb(n, 4), f"C07 figure {n} : régions, croisements")
            ok(all(min(math.dist(c, u) for u in marques) < 2e-3 for c in croix), f"C07 figure {n} : croisements marqués")
            ecart = min(math.dist(a, b) for a, b in itertools.combinations(marques, 2))
            ok(ecart > 0.4, f"C07 figure {n} : croisements bien séparés ({ecart:.3f} pour un rayon de 2)")

# ── C08 tiroirs ─────────────────────────────────────────────────────────────
for n in range(1, 5):
    for k in range(1, 3):
        ok(all(max(Counter(r).values()) >= k + 1 for r in itertools.product(range(n), repeat=k * n + 1)), f"C08 principe {n}, {k}")
ok(9 * 200001 == 1800009 < 2 * 10**6, "C08 cheveux")
for n in range(2, 6):  # toutes les réunions possibles de n personnes
    paires = list(itertools.combinations(range(n), 2))
    for choix in itertools.product((0, 1), repeat=len(paires)):
        mains = [sum(c for c, u in zip(choix, paires) if i in u) for i in range(n)]
        assert len(set(mains)) < n and not {0, n - 1} <= set(mains)
    ok(True, f"C08 poignées de main {n}")
arr(math.sqrt(2) / 2, "0.707", "C08 √2/2")
random.seed(8)
for _ in range(2000):
    nuage = [(random.random(), random.random()) for _ in range(5)]
    assert min(math.dist(a, b) for a, b in itertools.combinations(nuage, 2)) <= math.sqrt(2) / 2
ok(min(math.dist(a, b) for a, b in itertools.combinations([(0, 0), (1, 0), (1, 1), (0, 1)], 2)) == 1, "C08 quatre sommets")
for dossier in ("sol", "sol-en"):
    bloc = trouves[f"{dossier}/C08-guided"][0]
    pts = points(bloc, "bleu")
    cases = Counter((x > 2, y > 2) for x, y in pts)
    (a, b, c, d) = segments(bloc, "orange")[0]
    ok(len(pts) == 5 and sorted(cases.values()) == [1, 1, 1, 2] and (a, b) in pts and (c, d) in pts, "C08 figure")
    ok(cases[(a > 2, b > 2)] == 2 and math.dist((a, b), (c, d)) <= 2 * math.sqrt(2), "C08 figure, les deux points")


def impair(x):
    while x % 2 == 0:
        x //= 2
    return x


ok(len({impair(x) for x in range(1, 101)}) == 50 and 88 == 2**3 * 11, "C08 50 nombres impairs")
for m in range(1, 100, 2):  # dans un tiroir, l'un divise toujours l'autre
    tiroir = [x for x in range(1, 101) if impair(x) == m]
    ok(all(b % a == 0 for a, b in itertools.combinations(tiroir, 2)), f"C08 tiroir {m}")
ok(len(range(51, 101)) == 50 and all(b % a for a, b in itertools.combinations(range(51, 101), 2)), "C08 de 51 à 100")
ok(sum(range(91, 101)) == 955 and 2**10 - 1 == 1023 > 955, "C08 dix nombres")
for _ in range(500):
    nombres = [random.randint(0, 60) for _ in range(random.randint(2, 9))]
    n = len(nombres)
    assert any(sum(nombres[i:j]) % n == 0 for i in range(n) for j in range(i + 1, n + 1))
ok([sum([3, 1, 4, 1, 7][:j]) for j in range(1, 6)] == [3, 4, 8, 9, 16] and 3 % 5 == 8 % 5 == 3, "C08 exemple, n = 5")


# ── Programmes des énoncés et des corrigés ──────────────────────────────────
def code_de(dossier, nom):
    blocs = re.findall(r"^( *)```python\n(.*?)^ *```", lire(dossier, nom), re.S | re.M)
    ok(len(blocs) == 1, f"{dossier}/{nom} : un programme")
    marge, code = blocs[0]
    return "\n".join(ligne.removeprefix(marge) for ligne in code.split("\n"))


def executer(code):
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue().strip()


def trous(nom):
    """Le programme à compléter est celui du corrigé, aux trous près."""
    for a, b in (("md", "sol"), ("en", "sol-en")):
        x, y = code_de(a, nom).split("\n"), code_de(b, nom).split("\n")
        ok(len(x) == len(y) and any("........." in u for u in x), f"{nom} : mêmes lignes")
        for u, v in zip(x, y):
            ok(re.fullmatch(re.escape(u).replace(re.escape("........."), ".+"), v), f"{nom} : {u} / {v}")


avec_programme = {f"{d}/{nom}" for d in DOSSIERS for nom in attendus if "```python" in lire(d, nom)}
ok(
    avec_programme
    == {f"{d}/{n}" for d in DOSSIERS for n in ("C01-guided", "C02-guided", "C08-guided")}
    | {"sol/C01-autonomous", "sol-en/C01-autonomous", "md/C04-guided", "en/C04-guided"},
    "liste des programmes",
)
for nom in ("C01-guided", "C02-guided", "C08-guided"):
    trous(nom)
for d in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        seuil = executer(code_de(d, f"C01-{v}"))[0]["seuil"]
        ok([seuil(0.5), seuil(0.9), seuil(0.99)] == SEUILS and seuil(0) == 2, f"C01 programme {d} {v}")
        ok("`23`, `41`" in lire(d, f"C01-{v}") and "`57`" in lire(d, f"C01-{v}"), "C01 sorties écrites")
    prog = executer(code_de(d, "C02-guided"))[0]
    random.seed(2)  # `shuffle` du programme utilise le même générateur
    ok(prog["derangement"](1) is False and prog["frequence"](1, 50) == 0, "C02 programme, n = 1")
    ok(abs(prog["frequence"](4, 40000) - 9 / 24) < 0.015, "C02 programme, n = 4")
    frequences = [prog["frequence"](10, 10000) for _ in range(20)]
    ok(sum(0.36 <= x <= 0.38 for x in frequences) >= 15, f"C02 programme, n = 10 : {frequences}")
    espace, sortie = executer(code_de(d, "C08-guided"))
    ok(sortie == "([86, 88], [36, 49, 89])" and f"`{sortie}`" in lire(d, "C08-guided"), "C08 programme")
    ok(86 + 88 == 174 == 36 + 49 + 89, "C08 sommes")
    for _ in range(300):
        choisis = random.sample(range(1, 101), 10)
        a, b = espace["meme_somme"](choisis)
        assert a and b and not set(a) & set(b) and sum(a) == sum(b) and set(a) | set(b) <= set(choisis)
    ok(True, "C08 programme, listes au hasard : parties toujours disjointes")
    ok("`30240`" in lire(d, "C04-guided"), "C04 sortie écrite")
for d in ("md", "en"):
    ok(executer(code_de(d, "C04-guided"))[1] == "30240", "C04 programme")

print(f"OK — {n_ok} assertions")
