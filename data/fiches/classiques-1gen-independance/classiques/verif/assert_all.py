"""Vérification des résultats des corrigés — « Probabilités conditionnelles · Grands classiques » (1re générale).

Chaque probabilité est recalculée par énumération des issues ou des chemins (Fraction, sans sympy), sans reprendre les
formules des corrigés. Toute relation numérique écrite dans une formule est relue ; « ≈ » est contrôlé à la précision affichée.
Les programmes Python des corrigés FR et EN sont exécutés avec une graine fixée.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-independance/classiques/verif/assert_all.py
"""

import json
import random
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from math import prod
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
    return [textwrap.dedent(b) for b in re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def brutes(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


def ecrit(cle, *morceaux, versions=DEUX):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            for m in morceaux:
                ok(m in lire(d, f"{cle}-{v}"), f"{d}/{cle}-{v} : « {m} » écrit")


# ── Fichiers : FR et EN au complet, mêmes formules, mêmes arbres, même numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : C01 à C04")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
probas = lambda b: re.findall(r"^( *).*?:([^:\n]+)$", b, re.M)
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = brutes(lire(fr, nom)), brutes(lire(en, nom))
        ok({x for x in a if len(x) == 1} == {x for x in b if len(x) == 1}, f"{nom} symboles isolés {fr}/{en}")
        a, b = (sorted(x for x in t if len(x) > 1) for t in (a, b))  # l'anglais glose P_A(T) : « probability of T given A »
        ok(a == b, f"{nom} formules {fr}/{en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        ok([probas(x) for x in blocs(fr, nom, "probtree")] == [probas(x) for x in blocs(en, nom, "probtree")], f"{nom} arbres {fr}/{en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout : {n}")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(4 <= q <= 5 if nom.endswith("guided") else 3 <= q <= 4, f"{nom} nombre de questions")
    for d in ("md", "en"):
        for b in blocs(d, nom, "probtree"):
            ok({p for _, p in probas(b)} == {"..."}, f"{d}/{nom} : l'arbre d'énoncé ne donne aucune probabilité")
    for d in ("md", "sol", "en", "sol-en"):
        t = lire(d, nom)
        ok(not re.search(r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\!|@", t), f"{d}/{nom} : commandes interdites")
        ok(all(len(l) <= 42 for b in blocs(d, nom, "python") for l in b.splitlines()), f"{d}/{nom} : lignes Python courtes")


# ── Toutes les relations numériques écrites sont recalculées ────────────────────
def valeur(e):
    e = e.replace("&", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "").replace("−", "-")
    for _ in range(2):
        e = re.sub(r"\\dfrac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", r"((\1)/(\2))", e)
    e = re.sub(r"\^\{(-?\d+)\}", r"^(\1)", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(" ", "")
    if not e or not re.fullmatch(r"[\d.+\-*/^()]+", e) or re.search(r"\^\(?\d{4,}", e):
        return None  # la puissance un million est contrôlée plus bas, en flottants
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    return eval(e.replace("^", "**"), {"F": F})


def vaut_environ(x, ecriture):
    """x arrondi à la précision affichée (décimale ou notation scientifique)."""
    e = ecriture.replace(r"\,", "").replace("&", "").strip()
    m = re.fullmatch(r"(\d+(?:\.(\d+))?)(?:\\times10\^\{(-?\d+)\})?", e)
    ok(m, f"valeur approchée lisible : {ecriture}")
    return abs(x - valeur(e)) <= F(1, 2) * F(10) ** (int(m[3] or 0) - len(m[2] or ""))


relues, nommees = 0, []
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        for brute in brutes(lire(d, nom)):
            brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
            for ligne in re.sub(r"\\\\\s*&", " ", brute).split("\\\\"):
                m = re.split(r"(\\approx|=|<|>)", ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y = valeur(m[i - 1]), valeur(m[i + 1])
                    if x is None and y is not None and m[i] not in "<>" and re.match(r"[Pfg][_(]", m[i - 1].strip()):
                        nommees.append((d, nom, re.sub(r"[ &]", "", m[i - 1]), m[i], m[i + 1], y))
                    if x is None or y is None:
                        continue  # calcul littéral : contrôlé plus bas
                    vrai = {"=": x == y, "<": x < y, ">": x > y}[m[i]] if m[i] != r"\approx" else vaut_environ(x, m[i + 1])
                    ok(vrai, f"{d}/{nom} : {m[i - 1]} {m[i]} {m[i + 1]}")
                    relues += 1
ok(relues == 216, f"relations numériques relues : {relues}")


# ── Les arbres des corrigés : chaque nœud a pour somme 1 ────────────────────────
def chemins(bloc):
    """[(étiquettes, probabilité)] pour chaque feuille d'un arbre."""
    lignes = [re.fullmatch(r"( *)(.+?):([^:]+)", l).groups() for l in bloc.splitlines() if l.strip()]
    lignes = [(len(i) // 2, e, F(p)) for i, e, p in lignes]
    pile, feuilles = [], []
    for k, (prof, e, p) in enumerate(lignes):
        pile = pile[:prof] + [(e, p)]
        if k + 1 == len(lignes) or lignes[k + 1][0] <= prof:
            feuilles.append((tuple(x for x, _ in pile), prod((y for _, y in pile), start=F(1))))
    return feuilles


def arbre(cle, v, d="sol", rang=0):
    c = chemins(blocs(d, f"{cle}-{v}", "probtree")[rang])
    ok(sum(p for _, p in c) == 1, f"{d}/{cle}-{v} arbre {rang} : somme 1")
    return c


def total(c, test):
    return sum((p for e, p in c if test(e)), F(0))


# ── C01 Le lièvre et la tortue ──────────────────────────────────────────────────
def gagnant(lancers, n, lievre=(6,)):
    for i, x in enumerate(lancers, 1):
        if x in lievre:
            return "L", i
        if i == n:
            return "T", i


def tortue(n, faces=6, lievre=(6,)):
    """Énumération complète des lancers."""
    issues = list(product(range(1, faces + 1), repeat=n))
    return F(sum(gagnant(x, n, lievre)[0] == "T" for x in issues), len(issues))


ok(gagnant((3, 5, 1, 6), 4) == ("L", 4) and gagnant((2, 2, 4, 5), 4) == ("T", 4), "C01 deux parties")
ok(max(gagnant(x, 4)[1] for x in product(range(1, 7), repeat=4)) == 4, "C01 4 lancers au plus")
ok(tortue(2) == F(25, 36) and 1 - tortue(2) == F(11, 36), "C01 piste de 2 cases")
ok(tortue(4) == F(625, 1296) and 1 - tortue(4) == F(671, 1296) and tortue(4) < F(1, 2), "C01 piste de 4 cases")
ok(tortue(3) == F(125, 216) > F(1, 2), "C01 piste de 3 cases")
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = arbre("C01", v, d)
        ok(len(c) == 3 and total(c, lambda e: e[-1] != "S") == F(25, 36), f"{d}/C01-{v} arbre")
quatre = list(product(range(1, 7), repeat=4))
evA = [x for x in quatre if 6 not in x[:3]]
evT = [x for x in quatre if gagnant(x, 4)[0] == "T"]
ok(set(evT) <= set(evA) and F(len(evA), len(quatre)) == F(125, 216), "C01 T inclus dans A, P(A)")
ok(F(sum(x[3] == 6 for x in evA), len(evA)) == F(1, 6), "C01 le dé n'a pas de mémoire")
ok(F(len(evT), len(evA)) == F(5, 6) != tortue(4), "C01 P_A(T) = 5/6, A et T dépendants")
ok([round(float(tortue(n)), 3) for n in range(1, 5)] == [0.833, 0.694, 0.579, 0.482], "C01 tableau")
for q in (F(5, 6), F(2, 3)):
    ok(all(q ** (n + 1) < q**n for n in range(1, 50)) and all(q**n != F(1, 2) for n in range(1, 50)), f"C01 pas de piste équitable, raison {q}")
ok(tortue(4, 10, (10,)) == F("0.6561"), "C01 dé à dix faces")
ok([tortue(n, 6, (5, 6)) for n in (1, 2)] == [F(2, 3), F(4, 9)], "C01 le lièvre gagne sur 5 ou 6")
ok(tortue(1, 2, (1,)) == F(1, 2), "C01 pièce, une case")
ecrit("C01", r"P(T)=\dfrac{25}{36}", r"P(L)=\dfrac{11}{36}", r"\dfrac{625}{1296}\approx0.482", r"\dfrac{671}{1296}\approx0.518", r"\dfrac{5}{6} \end{align*}")
ecrit("C01", r"| $0.833$ | $0.694$ | $0.579$ | $0.482$ |", "~52~")
ecrit("C01", "~0.9^4=0.6561~", "~66~", r"\dfrac{125}{216}\approx0.579", versions=G)
ecrit("C01", r"\dfrac{4}{9}\approx0.444", "~0.4837~", "~0.4806~", "~0.4797~", versions=A)
for enonce, sol, course, freq, tort in (("md", "sol", "course", "frequence", "tortue"), ("en", "sol-en", "race", "frequency", "tortoise")):
    troue, complet = blocs(enonce, "C01-autonomous", "python")[0], blocs(sol, "C01-autonomous", "python")[0]
    ok(re.fullmatch(re.escape(troue).replace(re.escape("..."), r"[^\n]+"), complet) and troue.count("...") == 4, f"{sol}/C01 programme complété, 4 trous")
    ns = {}
    exec(complet, ns)
    random.seed(2)
    tirages = [ns[freq](4) for _ in range(3)]
    ok(tirages == [0.4837, 0.4806, 0.4797], f"{sol}/C01 fréquences citées : {tirages}")
    ok(all(abs(ns[freq](4) - 625 / 1296) < 0.02 for _ in range(10)), f"{sol}/C01 simulation proche")
    ok({ns[course](4) for _ in range(200)} == {tort, "lièvre" if sol == "sol" else "hare"}, f"{sol}/C01 noms renvoyés")
ok(F(1, 100) / (float(tortue(4) * (1 - tortue(4))) / 10000) ** 0.5 > 2, "C01 écart de 0.01 : plus de deux écarts types")

# ── C02 Pierre-feuille-ciseaux ──────────────────────────────────────────────────
BAT = {("P", "C"), ("C", "F"), ("F", "P")}
hasard, habitude = dict.fromkeys("PFC", F(1, 3)), {"P": F(1, 2), "F": F(1, 4), "C": F(1, 4)}


def manche(max_, test):
    return sum(hasard[a] * max_[b] for a in "PFC" for b in "PFC" if test(a, b))


gagne = lambda a, b: (a, b) in BAT
ok(manche(hasard, gagne) == manche(hasard, lambda a, b: a == b) == manche(hasard, lambda a, b: (b, a) in BAT) == F(1, 3), "C02 1/3 partout")
fg = manche(hasard, lambda a, b: a == "F" and gagne(a, b))
ok(fg == F(1, 9) == F(1, 3) * F(1, 3), "C02 F et G indépendants")
ok(manche(habitude, gagne) == F(1, 3), "C02 habitude : P(G) = 1/3")
fg = manche(habitude, lambda a, b: a == "F" and gagne(a, b))
ok(fg / F(1, 3) == F(1, 2) != F(1, 3) and fg != F(1, 9), "C02 P_F(G) = 1/2, dépendants")
ok([sum(habitude[b] for b in "PFC" if gagne(a, b)) for a in "PFC"] == [F(1, 4), F(1, 2), F(1, 4)], "C02 feuille est le meilleur geste")
trois = {e: prod(F(1, 3) if x else F(2, 3) for x in e) for e in product((0, 1), repeat=3)}
ok(trois[1, 1, 1] == F(1, 27), "C02 trois victoires")
ok(1 - trois[0, 0, 0] == F(19, 27), "C02 au moins une")
ok(sum(p for e, p in trois.items() if sum(e) == 2) == F(2, 9), "C02 exactement deux")
ok(F(1, 3) / (1 - F(1, 3)) == F(1, 2), "C02 sachant pas d'égalité")
ok(F(1, 3) ** 4 == F(1, 81) and F(1, 5) ** 4 == F(1, 625), "C02 quatre égalités")
cinq = [(a, b) for a in range(5) for b in range(5)]
bat5 = lambda a, b: (a - b) % 5 in (1, 2)
ok(all(sum(bat5(a, b) for b in range(5)) == sum(bat5(b, a) for b in range(5)) == 2 for a in range(5)), "C02 cinq gestes : 2 battus, 2 perdants")
ok((F(sum(a == b for a, b in cinq), 25), F(sum(bat5(a, b) for a, b in cinq), 25), F(sum(bat5(b, a) for a, b in cinq), 25)) == (F(1, 5), F(2, 5), F(2, 5)), "C02 cinq gestes")
GESTE = {"Pi": "P", "Fe": "F", "Ci": "C", "Ro": "P", "Pa": "F", "Sc": "C"}
RES = {"Max": lambda a, b: (b, a) in BAT, "Léa": gagne, "égalité": lambda a, b: a == b, "draw": lambda a, b: a == b}
for d in ("sol", "sol-en"):
    for v in DEUX:
        c = arbre("C02", v, d)
        ok({tuple(GESTE[x] for x in e): p for e, p in c} == {(a, b): hasard[a] * habitude[b] for a in "PFC" for b in "PFC"}, f"{d}/C02-{v} arbre de l'habitude")
        lignes = [l for l in lire(d, f"C02-{v}").splitlines() if re.match(r"\s*\| (pierre|feuille|ciseaux|rock|paper|scissors) \|", l)]
        ok(len(lignes) == 3, f"{d}/C02-{v} tableau")
        for a, l in zip("PFC", lignes):
            for b, r in zip("PFC", [x.strip() for x in l.split("|")[2:5]]):
                ok(RES[r](a, b), f"{d}/C02-{v} case {a}{b} : {r}")
    c = arbre("C02", "guided", d, 1)
    ok(len(c) == 8 and total(c, lambda e: e.count("G") == 2) == F(2, 9) and total(c, lambda e: "G" in e) == F(19, 27), f"{d}/C02 arbre des trois manches")
ecrit("C02", r"P(G)=\dfrac{1}{3}", r"P_F(G)=\dfrac{1}{2}", r"\dfrac{19}{27}", r"\dfrac{6}{27}=\dfrac{2}{9}", r"\dfrac{1}{81}", "~70~", "~22~")
ecrit("C02", r"\dfrac{1}{27}$", r"P_{\overline{N}}(G)=\dfrac{1}{2}", versions=G)
ecrit("C02", r"\dfrac{5}{25}=\dfrac{1}{5}", r"\dfrac{10}{25}=\dfrac{2}{5}", r"\dfrac{1}{625}", versions=A)

# ── C03 Le singe dactylographe ──────────────────────────────────────────────────
mots = ["".join(x) for x in product("AB", repeat=3)]
ok(F(mots.count("ABA"), len(mots)) == F(mots.count("AAA"), len(mots)) == F(1, 8), "C03 ABA et AAA")
ok(F(sum("A" in m for m in mots), len(mots)) == F(7, 8), "C03 au moins un A")
for d in ("sol", "sol-en"):
    c = arbre("C03", "guided", d)
    ok(sorted("".join(e) for e, _ in c) == sorted(mots) and {p for _, p in c} == {F(1, 8)}, f"{d}/C03 arbre")
ok(26**2 == 676 and 26**4 == 456976, "C03 LE et MATH")
p = 1 / 456976
reussi = lambda n: 1 - (1 - p) ** n
ok(round((1 - p) ** 10**6, 3) == 0.112 and round(reussi(10**6), 3) == 0.888, "C03 un million d'essais")
ok(round(10**6 / 86400, 1) == 11.6, "C03 11.6 jours")
ok([round(reussi(n), 5) for n in (10**5, 10**6, 3 * 10**6, 5 * 10**6)] == [0.19654, 0.88789, 0.99859, 0.99998], "C03 tableau")
ok((round(reussi(316751), 7), round(reussi(316752), 7)) == (0.4999997, 0.5000008), "C03 seuil 316 752")
ok([round(reussi(n), 4) for n in (300000, 316000, 317000)] == [0.4813, 0.4992, 0.5003], "C03 milliers, une chance sur deux")
ok([round(reussi(n), 5) for n in (2000000, 2104000, 2105000)] == [0.98743, 0.98999, 0.99001], "C03 milliers, 99 %")
ok(reussi(2104449) < 0.99 <= reussi(2104450) and 24 < 2104450 / 86400 < 24.5, "C03 seuil 2 104 450, 24 jours")


def puissance(q, n, chiffres=60):
    """q^n en entiers à virgule fixe : contrôle indépendant des flottants."""
    u = 10**chiffres
    r, b = u, q.numerator * u // q.denominator
    while n:
        if n & 1:
            r = r * b // u
        b, n = b * b // u, n >> 1
    return F(r, u)


Q = 1 - F(1, 456976)
ok(puissance(Q, 316751) > F(1, 2) > puissance(Q, 316752), "C03 seuil 1/2 en précision étendue")
ok(puissance(Q, 2104449) > F(1, 100) > puissance(Q, 2104450), "C03 seuil 0.99 en précision étendue")
phrase = "Rien ne sert de courir ; il faut partir à point"
for d in ("md", "en"):
    for v in DEUX:
        ok(phrase in lire(d, f"C03-{v}"), f"{d}/C03-{v} phrase")
ok(sum(x.isalpha() for x in phrase) == 36, "C03 36 lettres")
ok(vaut_environ(F(26**36), r"8.7\times10^{50}"), "C03 26^36")
essais = 10**9 * 10**9 * 44 * 10**16
ok(essais == F("4.4") * 10**35, "C03 nombre d'essais")
ok(vaut_environ(F(essais, 26**36), r"5.1\times10^{-16}") and F(essais, 26**36) < F(1, 10**15), "C03 majorant")
ok(all(1 - (1 - q) ** n <= n * q for q in (F(1, 2), F(1, 10), F(1, 1000)) for n in range(1, 40)), "C03 propriété admise, sur des exemples")
ok(1 - 1 / 26**36 == 1.0, "C03 la calculatrice affiche 1")
ecrit("C03", r"\dfrac{1}{456\,976}\approx2.2\times10^{-6}", r"\approx0.112", "~0.888~", r"\approx11.6", r"4.4\times10^{35}$", r"\approx5.1\times10^{-16}", r"$316\,752$")
ecrit("C03", r"\dfrac{1}{676}", r"\dfrac{7}{8}", r"| $100\,000$ | $0.19654$ |", r"| $1\,000\,000$ | $0.88789$ |", r"| $3\,000\,000$ | $0.99859$ |", r"| $5\,000\,000$ | $0.99998$ |", "~0.4999997~", "~0.5000008~", versions=G)
ecrit("C03", r"| $300\,000$ | $0.4813$ |", r"| $316\,000$ | $0.4992$ |", r"| $317\,000$ | $0.5003$ |", r"| $2\,000\,000$ | $0.98743$ |", r"| $2\,104\,000$ | $0.98999$ |", r"| $2\,105\,000$ | $0.99001$ |", r"$317\,000$", r"$2\,105\,000$", r"$2\,104\,450$", versions=A)

# ── C04 Deux moteurs valent-ils mieux qu'un ? ───────────────────────────────────
def chute(n, minimum, p):
    """n moteurs, il en faut au moins `minimum` en marche ; énumération des pannes."""
    return sum((prod(p if x else 1 - p for x in e) for e in product((0, 1), repeat=n) if n - sum(e) < minimum), F(0))


X, Y, Z = (lambda p: chute(2, 1, p)), (lambda p: chute(2, 2, p)), (lambda p: chute(4, 2, p))
u = F("0.1")
ok((X(u), Y(u), Z(u)) == (F("0.01"), F("0.19"), F("0.0037")), "C04 X, Y, Z pour p = 0.1")
ok(X(u) < u < Y(u) and Z(u) < X(u) and u / X(u) == 10, "C04 classement")
ok(chute(4, 1, u) == F("0.0001") and Z(u) - chute(4, 1, u) == F("0.0036"), "C04 quatre pannes, trois pannes")
ok(sum(sum(e) == 3 for e in product((0, 1), repeat=4)) == 4, "C04 quatre chemins")
ok((X(F("0.4")), Z(F("0.4"))) == (F("0.16"), F("0.1792")), "C04 p = 0.4")
for k in range(1, 120):
    t = F(k, 120)
    f, g = X(t), Z(t)
    ok(f == t**2 and g == 4 * t**3 * (1 - t) + t**4 == 4 * t**3 - 3 * t**4, f"C04 f et g en {t}")
    ok(f - g == t**2 * (1 - t) * (1 - 3 * t) == t**2 - 4 * t**3 + 3 * t**4, f"C04 f − g en {t}")
    ok((1 - t) * (1 - 3 * t) == 1 - 4 * t + 3 * t**2, f"C04 développement en {t}")
    ok((g < f) == (t < F(1, 3)) and (g == f) == (t == F(1, 3)), f"C04 signe en {t}")
r, b = F("0.001"), F("0.0001")
ok(X(r) == F("0.000001"), "C04 sans batterie")
C = b + (1 - b) * X(r)
M = b + (1 - b) * r
ok(C == F("0.0001009999") and M == F("0.0010999"), "C04 batterie commune")
for d in ("sol", "sol-en"):
    c = arbre("C04", "guided", d)
    ok(total(c, lambda e: e == ("M_1", "M_2")) == F("0.01") and total(c, lambda e: "M_1" in e or "M_2" in e) == F("0.19"), f"{d}/C04 arbre des moteurs")
    for v, rang in (("guided", 1), ("autonomous", 0)):
        ok(total(arbre("C04", v, d, rang), lambda e: e[-1] == "C") == C, f"{d}/C04-{v} arbre de la batterie")
ok(vaut_environ(C, "0.000101") and 100 < C / X(r) < 102, "C04 cent fois plus")
ok(vaut_environ(M * M, "0.0000012") and C != M * M, "C04 M1 et M2 dépendants")
ok(r / X(r) == 1000 and round(M / C) == 11 and C < M, "C04 risque divisé par 1000, puis par 11")
ok(all(b < b + (1 - b) * r**n < C for n in range(3, 8)), "C04 plus de moteurs : on reste au-dessus de 0.0001")
ecrit("C04", "~0.01~", "~0.19~", "~0.0037~", r"$p<\dfrac{1}{3}$.**", "~0.000001~", "0.0001009999", r"P(M_2)=0.0010999", r"0.0000012", "~11~", "~1000~")
ecrit("C04", "~0.0036~", r"0.4^2=0.16", "0.1792", versions=G)
ecrit("C04", "~f(0.4)=0.16~", "~g(0.4)=0.1792~", versions=A)

# ── Toute probabilité nommée, « P(…) = nombre », a la valeur recalculée ci-dessus ──
t2, t3, t4, tiers = tortue(2), tortue(3), tortue(4), F(1, 3)
VALEURS = {
    ("C01", "P(T)"): {t2, t3, t4}, ("C01", "P(L)"): {1 - t2, 1 - t4}, ("C01", "P(A)"): {t3}, ("C01", "P_A(T)"): {F(5, 6)},
    ("C02", "P(G)"): {tiers}, ("C02", "P(N)"): {tiers}, ("C02", "P(F)"): {tiers}, ("C02", r"P(F\cap G)"): {F(1, 9)},
    ("C02", r"P(F)\times P(G)"): {F(1, 9)}, ("C02", "P_F(G)"): {F(1, 2)}, ("C02", r"P(\overline{N})"): {F(2, 3)},
    ("C02", r"P_{\overline{N}}(G)"): {F(1, 2)},
    ("C04", r"P(M_1\cap M_2)"): {X(u), C}, ("C04", "P(C)"): {C}, ("C04", "P(M_1)"): {M}, ("C04", "P(M_2)"): {M},
    ("C04", r"P(M_1)\times P(M_2)"): {M * M}, ("C04", "f(0.4)"): {X(F("0.4"))}, ("C04", "g(0.4)"): {Z(F("0.4"))},
}
VALEURS = {(k, e.replace(" ", "")): v for (k, e), v in VALEURS.items()}
for d, nom, nomme, signe, ecriture, y in nommees:
    vals = VALEURS[nom[:3], nomme]
    ok(y in vals if signe == "=" else any(vaut_environ(v, ecriture) for v in vals), f"{d}/{nom} : {nomme} {signe} {ecriture}")
ok({(n[:3], e) for _, n, e, *_ in nommees} == set(VALEURS), "toutes les probabilités nommées sont lues")

print(f"OK : {nb} assertions ({relues} relations numériques et {len(nommees)} probabilités nommées relues)")
