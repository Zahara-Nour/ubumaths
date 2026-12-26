"""Vérification des résultats des corrigés — « Arithmétique · Grands classiques » (2de).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés ; ceux à trous des énoncés sont
comparés ligne à ligne à ceux du corrigé (même squelette). Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-multiples-diviseurs/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import math
import re
import textwrap
from itertools import permutations, product
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [
        textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


def lancer(code):
    """Exécute un programme ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def meme_squelette(trous, complet):
    """Le programme à trous, trous remplis, est bien celui du corrigé."""
    a, b = trous.splitlines(), complet.splitlines()
    return len(a) == len(b) and all(
        re.fullmatch(".+".join(re.escape(m) for m in re.split(r" ?\.{3,} ?", x)), y) if "..." in x else x == y
        for x, y in zip(a, b)
    )


def sans_mots(texte):
    """Formules `~…~` d'un texte, dans l'ordre (les mots changent d'une langue à l'autre, pas elles)."""
    return sorted(re.findall(r"~([^~\n]+)~", texte))


def tableaux(dossier, nom):
    """Cellules numériques des tableaux, ligne par ligne."""
    lignes = [x for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    return [[int(v) for v in re.findall(r"\$(?:\\mathbf\{)?(\d+)\}?\$", x)] for x in lignes]


def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def premier(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def facteurs(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n //= d
        d += 1
    return f + [n] * (n > 1)


def chiffres(n):
    return [int(c) for c in str(n)]


# ── Fichiers : FR et EN au complet, mêmes programmes, mêmes formules, mêmes tableaux ────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(sorted(cles) == [f"C{i:02d}" for i in range(1, 8)], "plan : C01 à C07")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
AVEC_TROUS = {"C01-guided", "C02-guided", "C06-guided", "C04-guided", "C05-guided", "C07-guided"}
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(sans_mots(lire(fr, nom)) == sans_mots(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for bloc in programmes(fr, nom):
            ok(all(len(x) <= 45 for x in bloc.splitlines()), f"{nom} lignes Python ≤ 45 caractères")
    ok(bool(programmes("sol", nom)) == (nom in AVEC_TROUS), f"{nom} programme au corrigé")
    if nom in AVEC_TROUS:
        ok(meme_squelette(programmes("md", nom)[0], programmes("sol", nom)[0]), f"{nom} programme complété")
    # même numérotation : questions et sous-questions de l'énoncé et du corrigé
    num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
    ok(num(lire("md", nom)) == num(lire("sol", nom)), f"{nom} numérotation énoncé = corrigé")
    ok(num(lire("md", nom)) == num(lire("en", nom)) == num(lire("sol-en", nom)), f"{nom} numérotation EN")

# Égalités et comparaisons numériques écrites dans ~…~ et $…$ : toutes recalculées.
egalites = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        t = lire(d, nom)
        brut = re.findall(r"~([^~\n]+)~", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t)
        for f in brut:
            g = f.replace("\\times", "*").replace("\\,", "").replace("^", "**").replace("{", "(").replace("}", ")")
            if not re.fullmatch(r"[\d+\-*()<>= ]+", g) or not re.search(r"[<>=]", g):
                continue
            ok(eval(re.sub(r"(?<![<>=])=(?!=)", "==", g)), f"{d}/{nom} : {f}")
            egalites += 1
ok(egalites > 300, "assez d'égalités numériques relues")

# ── C01 critères de divisibilité ────────────────────────────────────────────
ok(4518 == 4 * (999 + 1) + 5 * (99 + 1) + 1 * (9 + 1) + 8 == 9 * 500 + 18 == 9 * 502, "C01 4518")
ok(4 * 111 + 5 * 11 + 1 == 500, "C01 500")
for a, b, c, d in product(range(1, 10), range(10), range(10), range(10)):
    N, S, T = 1000 * a + 100 * b + 10 * c + d, a + b + c + d, -a + b - c + d
    assert N == 9 * (111 * a + 11 * b + c) + S == 11 * (91 * a + 9 * b + c) + T
    assert N % 9 == S % 9 and (N % 3 == 0) == (S % 3 == 0) and (N % 11 == 0) == (T % 11 == 0)
ok(True, "C01 formules et critères sur les 9 000 nombres à quatre chiffres")
ok(sum(chiffres(7352)) == 17 and 7352 % 9 == 8, "C01 reste de 7352")
ok(sum(chiffres(16)) % 7 == 0 and 16 % 7 == 2, "C01 contre-exemple 16")
ok(-9 + 1 - 7 + 4 == -11 and 9174 == 11 * 834, "C01 9174")
ok(all((1001 * a + 110 * b) % 11 == 0 for a in range(1, 10) for b in range(10)), "C01 abba")
ok(3773 == 11 * 343, "C01 3773")
effaces = [(x, y) for x in range(10) for y in range(10) if (5002 + 100 * x + 10 * y) % 99 == 0]
ok(effaces == [(7, 4)] and 5742 == 9 * 638 == 11 * 522, "C01 5742 seule solution")
C = [(x, y) for x in range(10) for y in range(10)]
ok({x + y for x, y in C if (x + y + 7) % 9 == 0} == {2, 11}, "C01 x+y")
ok({x - y for x, y in C if (x - y - 3) % 11 == 0} == {3, -8}, "C01 x-y")
ok(7352 - 2357 == 4995 and sum(chiffres(4995)) == 27, "C01 4995")
for n in range(100, 2000, 7):  # le tour marche toujours : une seule réponse non nulle, la bonne
    for q in {int("".join(p)) for p in permutations(str(n))} - {n}:
        r = chiffres(abs(n - q))
        for x in (x for x in r if x):
            annonce = sum(r) - x
            assert [z for z in range(1, 10) if (annonce + z) % 9 == 0] == [x]
ok(True, "C01 tour de magie, testé sur tous les mélanges")
ok([z for z in range(10) if (13 + z) % 9 == 0] == [5], "C01 annonce 13 : chiffre 5")
ok([z for z in range(10) if (18 + z) % 9 == 0] == [0, 9], "C01 0 et 9 ne se distinguent pas")
somme = lancer(programmes("sol", "C01-guided")[0])[0]["somme"]
ok(all(somme(n) == sum(chiffres(n)) for n in range(1, 5000)), "C01 somme(n)")
ok(all((somme(n) % 9 == 0) == (n % 9 == 0) for n in range(1, 5000)), "C01 test somme(n) % 9 == 0")
ok((4518 % 10, 4518 // 10) == (8, 451), "C01 4518 % 10 et 4518 // 10")

# ── C02 code-barres ─────────────────────────────────────────────────────────


def S_de(douze):
    return sum(c * (1 if i % 2 == 0 else 3) for i, c in enumerate(douze))


def total(code):
    return S_de(code[:12]) + code[12]


douze = chiffres(204713560928)
ok(sum(douze[0::2]) == 14 and sum(douze[1::2]) == 33 and S_de(douze) == 113, "C02 S=113")
ok(-S_de(douze) % 10 == 7 and total(chiffres(2047135609287)) == 120, "C02 clé 7")
faux = chiffres(2047235609287)
ok(S_de(faux[:12]) == 114 and total(faux) == 121, "C02 code non valable, total 121")
efface = [x for x in range(10) if total(chiffres(int(f"210{x}463052182"))) % 10 == 0]
ok(all(total(chiffres(int(f"210{x}463052182"))) == 68 + 3 * x for x in range(10)), "C02 68+3x")
ok(efface == [4] and total(chiffres(2104463052182)) == 80, "C02 x=4, total 80")
ok([3 * x % 10 for x in range(10)] == [0, 3, 6, 9, 2, 5, 8, 1, 4, 7], "C02 derniers chiffres de 3x")
for nom in ("C02-guided", "C02-autonomous"):
    t = [x for x in tableaux("sol", nom) if x]
    ok(t[0] + t[3] == list(range(10)) and t[1] + t[4] == [3 * x for x in range(10)], f"{nom} tableau 3x")
    ok(t[2] + t[5] == [3 * x % 10 for x in range(10)], f"{nom} tableau derniers chiffres")
ok("2047135609287" not in lire("md", "C02-guided") + lire("md", "C02-autonomous"), "C02 clé non donnée à l'énoncé")
valable = chiffres(2047135609287)
for i, z in product(range(13), range(10)):
    code = valable[:i] + [z] + valable[i + 1 :]
    assert (total(code) % 10 == 0) == (z == valable[i])
ok(all(t % 10 and 3 * t % 10 for t in range(-9, 10) if t), "C02 ni t ni 3t multiple de 10")
ok(2 * (6 - 1) == 10 and 5 * (3 - 1) == 10, "C02 coefficients 2 et 5 : erreurs invisibles")
echange = valable[:2] + [valable[3], valable[2]] + valable[4:]
ok((valable[2], valable[3]) == (4, 7) and total(echange) == 114, "C02 échange 4 et 7 : total 114")
for a, b in product(range(10), repeat=2):
    assert (b + 3 * a) - (a + 3 * b) == 2 * (a - b) and (3 * b + a) - (3 * a + b) == 2 * (b - a)
    if a != b:
        assert (2 * (a - b) % 10 == 0) == (abs(a - b) == 5)
ok(True, "C02 échange invisible si et seulement si écart 5")
prog = programmes("sol", "C02-guided")[0]
cle = lancer(prog)[0]["cle"]
ok(cle(204713560928) == 7 and cle(210446305218) == 2, "C02 cle(n) sur les codes de l'énoncé")
ok(all(cle(n) == -S_de(chiffres(n)) % 10 for n in range(10**11, 10**12, 987654321)), "C02 cle(n) = formule")
sans = lancer(prog.replace("return (10 - S % 10) % 10", "return 10 - S % 10"))[0]["cle"]
n120 = next(n for n in range(10**11, 10**12, 7) if S_de(chiffres(n)) % 10 == 0)
ok(sans(n120) == 10 and cle(n120) == 0 and 10 - 120 % 10 == 10, "C02 dernier % 10")

# ── C06 multiplication égyptienne ───────────────────────────────────────────


def lignes(a, b):
    r = [(a, b)]
    while r[-1][0] > 1:
        r.append((r[-1][0] // 2, 2 * r[-1][1]))
    return r


def puissances(n):
    r = []
    while n:
        k = n.bit_length() - 1
        assert 2**k <= n < 2 * 2**k and n - 2**k < 2**k
        r.append(2**k)
        n -= 2**k
    return r


ok(192 + 96 + 24 == 312 == 13 * 24 and puissances(13) == [8, 4, 1], "C06 13×24")
ok(592 + 148 + 74 + 37 == 851 == 23 * 37 and puissances(23) == [16, 4, 2, 1], "C06 23×37")
ok(puissances(100) == [64, 32, 4], "C06 100=64+32+4")
ok(all(len(set(puissances(n))) == len(puissances(n)) and sum(puissances(n)) == n for n in range(1, 3000)), "C06 unicité")
ok((f"{5:b}", f"{13:b}", f"{100:b}") == ("101", "1101", "1100100"), "C06 base deux")
ok(304 + 76 + 38 + 19 == 437 == 23 * 19 and 2 * 304 == 608, "C06 437÷19")
ok(divmod(450, 19) == (23, 13), "C06 450÷19")
ok([437 - 304, 133 - 76, 57 - 38] == [133, 57, 19], "C06 restes 437")
ok([450 - 304, 146 - 76, 70 - 38, 32 - 19] == [146, 70, 32, 13], "C06 restes 450")
ok(lignes(13, 24) == [(13, 24), (6, 48), (3, 96), (1, 192)], "C06 paysan 13×24")
ok(lignes(23, 37) == [(23, 37), (11, 74), (5, 148), (2, 296), (1, 592)], "C06 paysan 23×37")
ok(sum(b for a, b in lignes(23, 37) if a % 2) == 37 + 74 + 148 + 592 == 851, "C06 somme paysan")
ok([a for a, _ in lignes(1000, 1)] == [1000, 500, 250, 125, 62, 31, 15, 7, 3, 1], "C06 10 lignes pour 1000")
t = [x for x in tableaux("sol", "C06-guided") if x]
ok(t[:5] == [[2**i, 37 * 2**i] for i in range(5)], "C06 tableau 37")
ok(t[5:10] == [[2**i, 19 * 2**i] for i in range(5)], "C06 tableau 19")
ok(t[10:19] == [list(x) for x in lignes(13, 24) + lignes(23, 37)], "C06 tableaux du paysan")
for nom, dossier in (("C06-guided", "sol"), ("C06-autonomous", "md")):
    code = programmes(dossier, nom)[0]
    f = lancer(code)[0]["produit"]
    ok(all(f(a, b) == a * b for a in range(60) for b in range(60)), f"{nom} produit(a, b)")
    ok(f(1000, 24) == 24000, f"{nom} produit(1000, 24)")
    # état des variables à la fin de chaque tour, relevé dans le programme lui-même
    etats = []
    trace = code.replace("        b = 2 * b\n", "        b = 2 * b\n        note(a, b, s)\n")
    espace = {"note": lambda *x: etats.append(list(x))}
    exec(trace, espace)
    espace["produit"](13, 24)
    ok(etats == [[6, 48, 24], [3, 96, 24], [1, 192, 120], [0, 384, 312]], f"{nom} états")
    ok(all(a * b + s == 312 for a, b, s in etats), f"{nom} ab+s constant")
    sol = [x for x in tableaux("sol", nom) if len(x) == 4]
    ok(sol == [[0, 13, 24, 0]] + [[i, *e] for i, e in enumerate(etats, 1)], f"{nom} tableau d'état")
    etats.clear()
    espace["produit"](1000, 24)
    ok(len(etats) == 10, f"{nom} 10 tours pour 1000")
ok(13 - 1 == 12 and 8 + 4 + 1 == 13 and 3 + 2 == 5, "C06 x^13 : 12 et 5 multiplications")

# ── C04 crible ──────────────────────────────────────────────────────────────
P = [n for n in range(1, 121) if premier(n)]
crible = set(range(2, 121))
for q in (2, 3, 5, 7):
    crible -= set(range(2 * q, 121, q))
ok(sorted(crible) == P and len(P) == 30, "C04 30 premiers, crible arrêté à 7")
for d in ("sol", "sol-en"):
    for nom in ("C04-guided", "C04-autonomous"):
        t = lire(d, nom)
        ok([int(x) for x in re.findall(r"\\mathbf\{(\d+)\}", t)] == P, f"{d}/{nom} gras")
        ok(", ".join(f"~{x}~" for x in P) in t, f"{d}/{nom} liste")
for d, nom in product(("md", "sol"), ("C04-guided", "C04-autonomous")):
    ok([v for x in tableaux(d, nom) for v in x] == list(range(1, 121)), f"{d}/{nom} tableau 1 à 120")
ok("mathbf" not in lire("md", "C04-guided") + lire("md", "C04-autonomous"), "C04 énoncé sans réponse")
ok(91 == 7 * 13, "C04 91")
ok({(p - 1) % 6 + 1 for p in P if p > 6} == {1, 5}, "C04 colonnes 1 et 5")
ok(all(p % 6 in (1, 5) for p in range(5, 10000) if premier(p)), "C04 6k+1 ou 6k+5")
ok(not premier(25) and not premier(35) and (25 % 6, 35 % 6) == (1, 5), "C04 contre-exemples")
ok(all((p + 1) % 6 == 0 for p in range(5, 10000) if premier(p) and premier(p + 2)), "C04 jumeaux")
ok([p * p - 1 for p in (5, 7, 11)] == [24, 24 * 2, 24 * 5], "C04 24, 48, 120")
for m in range(1, 500):
    assert (6 * m + 1) ** 2 - 1 == 36 * m * m + 12 * m == 12 * m * (3 * m + 1)
    assert (6 * m - 1) ** 2 - 1 == 36 * m * m - 12 * m == 12 * m * (3 * m - 1)
    assert m * (3 * m + 1) % 2 == 0 == m * (3 * m - 1) % 2
ok(all((p * p - 1) % 24 == 0 for p in range(5, 10000) if premier(p)), "C04 multiple de 24")
ok(facteurs(2021) == [43, 47] and premier(2027), "C04 2021 et 2027")
essais = [p for p in P if p <= 43]
ok(len(essais) == 14 and 47**2 == 2209 > 2027, "C04 14 essais")
ok([2027 % p for p in essais] == [1, 2, 2, 4, 3, 12, 4, 13, 3, 26, 12, 29, 18, 6], "C04 restes de 2027")
ns = lancer(programmes("sol", "C04-guided")[0])[0]
ok(all(ns["est_premier"](n) == premier(n) for n in range(0, 3000)), "C04 est_premier(n)")
ok([ns["compte"](N) for N in (120, 1000, 10000)] == [30, 168, 1229], "C04 compte(N)")
ok((168 / 1000, 1229 / 10000) == (0.168, 0.1229), "C04 pourcentages")

# ── C03 infinité de nombres premiers ────────────────────────────────────────
prod = [math.prod(P[:i]) + 1 for i in range(2, 7)]
ok(prod == [7, 31, 211, 2311, 30031] and all(map(premier, prod[:4])), "C03 produits + 1")
ok(facteurs(30031) == [59, 509], "C03 30031")
ok([diviseurs(n)[1] for n in (15, 49, 13)] == [3, 7, 13], "C03 plus petit diviseur")
ok(all(premier(diviseurs(n)[1]) for n in range(2, 1500)), "C03 il est premier")
machine = [2]
while len(machine) < 6:
    machine.append(facteurs(math.prod(machine) + 1)[0])
ok(machine == [2, 3, 7, 43, 13, 53], "C03 machine")
ok(2 * 3 * 7 * 43 + 1 == 1807 == 13 * 139, "C03 1807")
ok(2 * 3 * 7 * 43 * 13 + 1 == 23479 == 53 * 443 and facteurs(23479)[0] == 53, "C03 23479")
ok(next(p for p in range(51, 100) if premier(p)) == 53, "C03 premier après 50")
A = math.prod(range(2, 102))
ok(all((A + k) % k == 0 and A + k > k for k in range(2, 102)), "C03 désert")
ok(len(range(2, 102)) == 100, "C03 100 entiers")
ok([p for p in P if p % 4 == 3][:5] == [3, 7, 11, 19, 23], "C03 cinq premiers 4m+3")
for m, r in product(range(30), repeat=2):
    assert (4 * m + 1) * (4 * r + 1) == 4 * (4 * m * r + m + r) + 1
for i in range(1, 7):  # listes finies : 4B-1 a bien un facteur 4m+3, hors de la liste
    L = [p for p in P if p % 4 == 3][:i]
    C4 = 4 * math.prod(L) - 1
    assert C4 % 4 == 3 and [p for p in facteurs(C4) if p % 4 == 3 and p not in L]
ok(True, "C03 forme 4m+3")

# ── C05 nombres parfaits ────────────────────────────────────────────────────


def stricts(n):
    return diviseurs(n)[:-1]


ok(stricts(6) == [1, 2, 3] and stricts(28) == [1, 2, 4, 7, 14] and sum(stricts(28)) == 28, "C05 6 et 28")
ok(stricts(8) == [1, 2, 4] and sum(stricts(8)) == 7, "C05 8 déficient")
ok(stricts(12) == [1, 2, 3, 4, 6] and sum(stricts(12)) == 16, "C05 12 abondant")
ok(all(sum(stricts(p)) == 1 for p in P), "C05 premier jamais parfait")
ok(all(sum(2**j for j in range(k + 1)) == 2 ** (k + 1) - 1 for k in range(60)), "C05 somme des 2^k")
ok(all(sum(stricts(2**k)) == 2**k - 1 for k in range(13)), "C05 puissances de 2")
ok([(2 ** (k + 1) - 1, 2**k * (2 ** (k + 1) - 1)) for k in (1, 2, 4)] == [(3, 6), (7, 28), (31, 496)], "C05 k=1,2,4")
ok(stricts(496) == [1, 2, 4, 8, 16, 31, 62, 124, 248] and sum(stricts(496)) == 496, "C05 496")
ok(sum([1, 2, 4, 8, 16]) == 31 and sum([31, 62, 124, 248]) == 465, "C05 deux groupes")
ok(stricts(120) == [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30, 40, 60] and sum(stricts(120)) == 240, "C05 120")
ok(2**6 - 1 == 63 == 7 * 9 and not premier(63), "C05 k=5")
ok(premier(127) and 64 * 127 == 8128 == sum(stricts(8128)), "C05 k=6 : 8128")
ok(premier(8191) and 2**13 - 1 == 8191 and 4096 * 8191 == 33550336, "C05 k=12")
grand = 33550336
petits = [d for d in range(1, math.isqrt(grand) + 1) if grand % d == 0]
ok(sum(petits) + sum(grand // d for d in petits) == 2 * grand, "C05 33 550 336 parfait")
for k in (1, 2, 4, 6):
    p = 2 ** (k + 1) - 1
    n = 2**k * p
    ok(diviseurs(n) == sorted([2**j for j in range(k + 1)] + [2**j * p for j in range(k + 1)]), f"C05 diviseurs k={k}")
    ok(p * (p + 1) // 2 == n == sum(range(1, p + 1)), f"C05 n = 1+…+p, k={k}")
espace, sortie = lancer(programmes("sol", "C05-guided")[0])
ok(sortie.split() == ["6", "28", "496"], "C05 programme : 6, 28, 496")
ok(all(espace["somme_diviseurs"](n) == sum(stricts(n)) for n in range(1, 400)), "C05 somme_diviseurs(n)")
ok(stricts(220) == [1, 2, 4, 5, 10, 11, 20, 22, 44, 55, 110] and sum(stricts(220)) == 284, "C05 220")
ok(stricts(284) == [1, 2, 4, 71, 142] and sum(stricts(284)) == 220, "C05 284")

# ── C07 cigales ─────────────────────────────────────────────────────────────


def ppcm(n, p):
    return next(m for m in range(n, n * p + 1, n) if m % p == 0)


ok([4 * k for k in range(1, 13)] == [4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48], "C07 liste 4k")
ok(all(4 * k % 13 for k in range(1, 13)) and ppcm(17, 13) == 221, "C07 221")
ok(2024 + 221 == 2245, "C07 2245")
table = [[ppcm(n, p) for p in range(2, 7)] for n in range(12, 19)]
ok([x for x in tableaux("sol", "C07-guided") if len(x) == 5] == table, "C07 tableau du corrigé")
donnees = [x for x in tableaux("md", "C07-guided") if len(x) == 5]
ok(donnees == [table[i] for i in (0, 2, 4, 6)], "C07 lignes données : 12, 14, 16, 18")
ok([n for n, x in zip(range(12, 19), table) if n not in x] == [13, 17], "C07 seuls 13 et 17")
ok(all(ppcm(n, p) == n * p for n in P if n < 60 for p in range(2, n)), "C07 M=np")
rencontre = lancer(programmes("sol", "C07-guided")[0])[0]["rencontre"]
ok(all(rencontre(n, p) == ppcm(n, p) for n in range(1, 40) for p in range(1, 40)), "C07 rencontre(n, p)")
ok(rencontre(17, 5) == 85 and list(range(17, 86, 17)) == [17, 34, 51, 68, 85], "C07 rencontre(17, 5)")
x17, x13 = list(range(2021, 2091, 17)), list(range(2024, 2091, 13))
ok(x17 == [2021, 2038, 2055, 2072, 2089] and x13 == [2024, 2037, 2050, 2063, 2076, 2089], "C07 années")
ok(set(x17) & set(x13) == {2089}, "C07 2089")
communes = sorted(set(range(2021, 2400, 17)) & set(range(2024, 2400, 13)))
ok(communes == [2089, 2310], "C07 2310")
ok(ppcm(18, 12) == 36, "C07 36")

print(f"OK : {nb} assertions, dont {egalites} égalités numériques relues dans les textes")
