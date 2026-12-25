"""Vérification des résultats des corrigés — « Dénombrement · Pour aller plus loin » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), par
énumération directe chaque fois que c'est possible. Les programmes sont LUS dans les .md et
exécutés ; celui d'un énoncé, à trous, doit redonner exactement celui du corrigé.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import json
import re
import textwrap
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def proche(a, b, tol, label):
    ok(abs(a - b) <= tol, f"{label} : {a} / {b}")


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def executer(code):
    sortie, espace = io.StringIO(), {}
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return sortie.getvalue().split("\n")[:-1], espace


# ---------- Fichiers : dossiers complets, français et anglais de même structure
CLES = [f"{e['key']}-{v}" for e in json.loads(lire("plan.json"))["exercises"] for v in ("guided", "autonomous")]
ok(len(CLES) == 10, "dix textes")
for dossier in ("md", "sol", "en", "sol-en"):
    ok(sorted(p.name for p in (ICI / dossier).iterdir()) == sorted(f"{c}.md" for c in CLES), f"dossier {dossier}")


def nu(chemin):
    return re.sub(r"```.*?```", "", lire(chemin), flags=re.S)


def formules(chemin):
    return re.findall(r"\$\$(.*?)\$\$", nu(chemin), re.S)


def enligne(chemin):
    texte = re.sub(r"\$\$.*?\$\$", "", nu(chemin), flags=re.S)
    return sorted(re.findall(r"\$([^$\n]+)\$", texte)), sorted(re.findall(r"~([^~\n]+)~", texte))


def structure(chemin):
    return re.findall(r"^( *)(\d+\.|[a-z]\.|-)(?: |$)", nu(chemin), re.M)


def dessins(chemin):
    blocs = re.findall(r"```figure\n(.*?)```", lire(chemin), re.S)
    return [re.sub(r"description:.*", "", b) for b in blocs]


INTERDITS = ("\\quad", "\\boxed", "\\phantom", "\\varphi", "\\varepsilon", "\\lfloor", "\\rfloor", "\\sum", "{,}", "arrangement")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        ok(formules(a) == formules(b), f"formules centrées {a} / {b}")
        for x, y in zip(enligne(a), enligne(b)):
            ok(x == y, f"formules en ligne {a} / {b} : {set(x) ^ set(y)}")
        ok(programmes(a) == programmes(b), f"programmes {a} / {b}")
        ok(structure(a) == structure(b), f"numéros {a} / {b}")
        ok(dessins(a) == dessins(b), f"figures {a} / {b}")
        for chemin in (a, b):
            ok(not any(m in lire(chemin) for m in INTERDITS), f"interdits {chemin}")
            brut = re.sub(r"\$\$.*?\$\$|\$[^$\n]+\$|~[^~\n]+~|`[^`\n]+`", "", nu(chemin), flags=re.S)
            ok("[" not in brut and "]" not in brut, f"crochets {chemin}")
            ok(not re.search(r"^ *- .*\n\n +(?!\d+\.|[a-z]\. |- )\S", nu(chemin), re.M), f"V388 {chemin}")
    # mêmes questions et sous-questions dans l'énoncé et dans le corrigé
    num = lambda c: [m for _, m in structure(c) if m != "-"]
    ok(num(f"md/{cle}.md") == num(f"sol/{cle}.md"), f"questions énoncé / corrigé {cle}")
    ok(sum(i == "" and m != "-" for i, m in structure(f"md/{cle}.md")) <= 6, f"au plus 6 questions {cle}")


def trous(cle, *remplacements):
    code = programmes(f"md/{cle}.md")[0]
    for r in remplacements:
        code = re.sub(r"\.{6,}", lambda _: r, code, count=1)
    ok(code == programmes(f"sol/{cle}.md")[0], f"programme à trous {cle}")


for cle in CLES:
    ok(len(programmes(f"md/{cle}.md")) <= len(programmes(f"sol/{cle}.md")), f"programme corrigé {cle}")

# ---------- P01, combinaisons avec répétition
coupes = list(combinations_with_replacement(range(1, 6), 3))
triplets = list(product(range(1, 6), repeat=3))
ok(len(triplets) == 125, "P01 1a")
proche(125 / 6, 20.83, 5e-3, "P01 1b")
ordres = lambda c, univers: sum(tuple(sorted(t)) == c for t in univers)
ok([ordres(c, triplets) for c in ((1, 2, 3), (1, 1, 2), (1, 1, 1))] == [6, 3, 1], "P01 1c")


def decoder(mot):
    return tuple(i for i, zone in enumerate(mot.split("B"), 1) for _ in zone)


ok(decoder("EEBBEBB") == (1, 1, 3), "P01 exemple")
ok(decoder("BEBEBBE") == (2, 3, 5) and decoder("BBBEEEB") == (4, 4, 4), "P01 2a")
mots = ["".join(m) for m in product("EB", repeat=7) if m.count("E") == 3]
ok(sorted(map(decoder, mots)) == sorted(coupes) and len(mots) == comb(7, 3) == 35, "P01 2b")
ok([sum(len(set(c)) == k for c in coupes) for k in (3, 2, 1)] == [10, 20, 5], "P01 2c")
for n in range(1, 7):
    for k in range(1, 7):
        ok(len(list(combinations_with_replacement(range(n), k))) == comb(n + k - 1, k), "P01 3a")
ok(len({tuple(sorted(d)) for d in product(range(7), repeat=2)}) == comb(8, 2) == 28, "P01 3b")
partages = [x for x in product(range(11), repeat=4) if sum(x) == 10]
ok(len(partages) == comb(13, 3) == comb(13, 10) == 286, "P01 3c")
ok(sum(min(x) >= 1 for x in partages) == comb(9, 3) == comb(9, 6) == 84, "P01 3d")
des = list(product(range(1, 7), repeat=3))
ok(len({tuple(sorted(d)) for d in des}) == comb(8, 3) == 56 and len(des) == 216, "P01 4a")
ok([F(ordres(c, des), 216) for c in ((1, 1, 1), (1, 1, 2), (1, 2, 3))] == [F(1, 216), F(1, 72), F(1, 36)], "P01 4b")
decale = lambda a: tuple(x + i for i, x in enumerate(a))
ok([decale(a) for a in ((1, 1, 3), (2, 4, 4), (5, 5, 5))] == [(1, 2, 5), (2, 5, 6), (5, 6, 7)], "P01 5a")
for n in range(1, 7):
    for k in range(1, 6):
        images = [decale(a) for a in combinations_with_replacement(range(1, n + 1), k)]
        ok(sorted(images) == list(combinations(range(1, n + k), k)), "P01 5c correspondance")
trous("P01-guided", "p1", "p2")
prog = programmes("sol/P01-guided.md")[0]
ok(executer(prog)[0] == ["35"], "P01 6a")
ok(prog.count("6") == 3 and executer(prog.replace("6", "7"))[0] == ["56"], "P01 6b")

# ---------- P02, formule du crible
A, B, C = ({x for x in range(1, 1001) if x % d == 0} for d in (2, 3, 5))
ok([len(A), len(B), len(C)] == [500, 333, 200], "P02 1c")
ok([len(A & B), len(A & C), len(B & C), len(A & B & C)] == [166, 100, 66, 33], "P02 1c")
ok(len(A | B | C) == 734 and 1000 - 734 == 266, "P02 1c")
ok(500 + 333 + 200 - 166 - 100 - 66 + 33 == 734, "P02 1c formule")
ok(len({1, 2, 3, 4} | {3, 4, 5}) == 5 and len({1, 2, 3, 4} & {3, 4, 5}) == 2, "P02 exemple")
for r in range(1, 12):
    ok(sum((-1) ** (k - 1) * comb(r, k) for k in range(1, r + 1)) == 1, "P02 2b, 2d")
    ok(sum(comb(r, k) for k in range(0, r + 1, 2)) == sum(comb(r, k) for k in range(1, r + 1, 2)), "P02 2c")
for r in range(1, 7):
    parties = [frozenset(c) for k in range(r + 1) for c in combinations(range(r), k)]
    change = lambda T: T ^ {0}
    ok(all(change(change(T)) == T and (len(T) + len(change(T))) % 2 == 1 for T in parties), "P02 2c échange")
tous = lambda c, e: sum(len(set(d)) == e for d in product(range(e), repeat=c))
ok(tous(5, 3) == 150 == 243 - 93 and 3 * 32 - 3 == 93 and 3**5 == 243, "P02 3c")
ok(sum(0 not in d for d in product(range(3), repeat=5)) == 32, "P02 3b")
ok(sum(0 not in d and 1 not in d for d in product(range(3), repeat=5)) == 1, "P02 3b")
ok(tous(6, 4) == 1560 == 4096 - 2536 and 4 * 3**6 == 2916 and 6 * 2**6 == 384, "P02 3d")
ok(2916 - 384 + 4 == 2536 and 4**6 == 4096, "P02 3d")


def toutes_faces(m):
    """Suites de m lancers selon le nombre de faces déjà vues (compte direct, sans le crible)."""
    etats = [1] + [0] * 6
    for _ in range(m):
        etats = [etats[v] * v + (etats[v - 1] * (7 - v) if v else 0) for v in range(7)]
    return etats[6]


ok(toutes_faces(7) == tous(7, 6), "P02 4 compte direct contrôlé par énumération")
ok(toutes_faces(10) == 16435440 and 6**10 == 60466176, "P02 4c")
ok(6**10 - 6 * 5**10 + 15 * 4**10 - 20 * 3**10 + 15 * 2**10 - 6 == 16435440, "P02 4c formule")
ok([comb(6, k) for k in range(1, 7)] == [6, 15, 20, 15, 6, 1], "P02 4c coefficients")
proche(16435440 / 60466176, 0.272, 5e-4, "P02 4c probabilité")
trous("P02-guided", "comb(6, k) * (6 - k) ** m", "m + 1")
for cle in ("P02-guided", "P02-autonomous"):
    sortie, esp = executer(programmes(f"sol/{cle}.md")[0])
    m, p = sortie[0].split()
    ok(m == "13", "P02 5b")
    proche(float(p), 0.514, 5e-4, "P02 5b")
    proche(esp["proba"](12), 0.438, 5e-4, "P02 5b")
    for m in range(1, 16):
        proche(esp["proba"](m), toutes_faces(m) / 6**m, 1e-9, "P02 5 programme")

# ---------- P03, nombres de Catalan
hauteurs = lambda mot: [mot[: i + 1].count("M") - mot[: i + 1].count("D") for i in range(len(mot))]
passe = lambda mot: min(hauteurs(mot), default=0) >= 0
files = lambda n: ["".join(m) for m in product("MD", repeat=2 * n) if m.count("M") == n]
echange = str.maketrans("MD", "DM")


def reflechir(mot):
    i = hauteurs(mot).index(-1) + 1
    return mot[:i] + mot[i:].translate(echange)


ok(hauteurs("MMDD") == [1, 2, 1, 0] and hauteurs("MDDM") == [1, 0, -1, 0], "P03 1a")
ok(set(filter(passe, files(2))) == {"MMDD", "MDMD"} and list(filter(passe, files(1))) == ["MD"], "P03 1b")
ok(set(filter(passe, files(3))) == {"MMMDDD", "MMDMDD", "MMDDMD", "MDMMDD", "MDMDMD"}, "P03 1b")
ok(hauteurs("MDDMMMDD")[:3] == [1, 0, -1] and reflechir("MDDMMMDD") == "MDDDDDMM", "P03 2a")
ok(hauteurs("MDDDDDMM")[-1] == -2, "P03 2a")
c = [1]
for n in range(1, 7):
    bloquees = [f for f in files(n) if not passe(f)]
    cibles = sorted("".join(m) for m in product("MD", repeat=2 * n) if m.count("M") == n - 1)
    ok(sorted(map(reflechir, bloquees)) == cibles, "P03 2c correspondance")
    ok(len(bloquees) == comb(2 * n, n + 1) and len(files(n)) == comb(2 * n, n), "P03 2d")
    c.append(len(files(n)) - len(bloquees))
    ok(c[n] == F(comb(2 * n, n), n + 1), "P03 3a")
    ok(comb(2 * n, n + 1) == F(n, n + 1) * comb(2 * n, n), "P03 3a")
    ok(c[n] == sum(c[k] * c[n - 1 - k] for k in range(n)), "P03 4b")
ok(c == [1, 1, 2, 5, 14, 42, 132], "P03 3b")
ok([comb(8, 4), comb(10, 5), comb(12, 6)] == [70, 252, 924], "P03 3b")
ok(comb(20, 10) == 184756 and F(16796, 184756) == F(1, 11), "P03 3c")
proche(1 / 11, 0.091, 5e-4, "P03 3c")
ok(5 + 2 + 2 + 5 == 14, "P03 4c")
bien = {f.replace("M", "(").replace("D", ")") for f in filter(passe, files(3))}
ok(bien == {"((()))", "(()())", "(())()", "()(())", "()()()"}, "P03 5a")
for cle in ("sol/P03-guided.md", "sol-en/P03-guided.md"):
    ok(all(f"`{x}`" in lire(cle) for x in bien), "P03 5a texte")


def decoupages(m):
    """Triangulations d'un polygone à m côtés : ensembles de m - 3 diagonales sans croisement."""
    diagonales = [(i, j) for i, j in combinations(range(m), 2) if j - i > 1 and (i, j) != (0, m - 1)]
    croise = lambda d, e: d[0] < e[0] < d[1] < e[1] or e[0] < d[0] < e[1] < d[1]
    return sum(not any(croise(d, e) for d, e in combinations(s, 2)) for s in combinations(diagonales, m - 3))


t = {2: 1} | {m: decoupages(m) for m in range(3, 9)}
ok([t[3], t[4], t[5], t[6]] == [1, 2, 5, 14], "P03 5b, 5c")
ok(all(t[n + 2] == c[n] for n in range(7)), "P03 5c")
ok(all(t[n + 3] == sum(t[k + 2] * t[n - k + 2] for k in range(n + 1)) for n in range(6)), "P03 5c relation")
trous("P03-guided", "c[k] * c[n - k]")
sortie, _ = executer(programmes("sol/P03-guided.md")[0])
ok(sortie == ["[1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796]"], "P03 6")

# ---------- P04, colliers et petit théorème de Fermat
decaler = lambda x, k: x[k:] + x[:k]
famille = lambda x: {decaler(x, k) for k in range(len(x))}
rangees = lambda p, a: ["".join(x) for x in product("BOVR"[:a], repeat=p)]
fam = lambda p, a: {frozenset(famille(x)) for x in rangees(p, a)}
ok(decaler("BBOBO", 1) == "BOBOB", "P04 figure")
ok(fam(3, 2) == {frozenset(f) for f in ({"BBB"}, {"OOO"}, {"BBO", "BOB", "OBB"}, {"OOB", "OBO", "BOO"})}, "P04 1a")
ok(famille("BBOO") == {"BBOO", "BOOB", "OOBB", "OBBO"} and famille("BOBO") == {"BOBO", "OBOB"}, "P04 1b")
ok(2**4 - 2 == 14 and 14 % 4 != 0, "P04 1b")
for p in (2, 3, 5, 7):
    for a in (1, 2, 3):
        for x in rangees(p, a):
            s = next(k for k in range(1, p + 1) if decaler(x, k) == x)
            ok(s == (1 if len(set(x)) == 1 else p) == len(famille(x)), "P04 2")
        ok((a**p - a) % p == 0 and len(fam(p, a)) == (a**p - a) // p + a, "P04 3a, 3b")
        ok(a % p == 0 or (a ** (p - 1) - 1) % p == 0, "P04 3c")
ok(len(fam(5, 3)) == 51 and 3**5 - 3 == 240 and 240 // 5 == 48, "P04 3b")
ok(2**9 - 2 == 510 == 9 * 56 + 6, "P04 4a")
ok(11 * 31 == 341 and pow(2, 341, 341) == 2 and (2**341 - 2) % 341 == 0, "P04 4b, 4c")
trous("P04-guided", "total + 1")
sortie, esp = executer(programmes("sol/P04-guided.md")[0])
ok(sortie == ["51"] and esp["colliers"](4, 2) == 6 == len(fam(4, 2)), "P04 5")
ok(F(14, 4) + 2 == F(11, 2), "P04 5b")

# ---------- P05, trois amis ou trois inconnus
uni = lambda lien, g: len({lien[p] for p in combinations(g, 2)}) == 1
penta = {(i, j): int((j - i) % 5 in (1, 4)) for i, j in combinations(range(5), 2)}
ok(sum(penta.values()) == 5 and not any(uni(penta, g) for g in combinations(range(5), 3)), "P05 2")
ok([b * (5 - b) for b in range(6)] == [0, 4, 6, 6, 4, 0], "P05 3b")
ok(comb(6, 3) == 20 and comb(6, 2) == 15 and 2**15 == 32768, "P05 3a, 3d")
paires = list(combinations(range(6), 2))
trois = list(combinations(range(6), 3))
for num_coloriage, couleurs in enumerate(product([0, 1], repeat=15)):
    if num_coloriage % 8:  # un coloriage sur huit suffit : le programme de l'énoncé les essaie tous
        continue
    lien = dict(zip(paires, couleurs))
    bleus = [sum(lien[p] for p in paires if v in p) for v in range(6)]
    angles = sum(b * (5 - b) for b in bleus)
    non_unis = sum(not uni(lien, g) for g in trois)
    ok(angles == 2 * non_unis and angles <= 36 and non_unis <= 18, "P05 3c")
trous("P05-guided", "lien[j, k]", "unis")
ok(executer(programmes("sol/P05-guided.md")[0])[0] == ["2"], "P05 3d")
ok(all(x >= 4 or 9 - x >= 6 for x in range(10)), "P05 4a")
ok(all(max(x, y, 16 - x - y) >= 6 for x in range(17) for y in range(17 - x)), "P05 5a")
ok(comb(10, 2) == 45 and F(2, 2**45) == F(1, 2**44), "P05 6a")
ok(comb(100, 10) == 17310309456440, "P05 6b")
proche(comb(100, 10) / 2**44, 0.984, 5e-4, "P05 6b")
ok(F(comb(100, 10), 2**44) < F(99, 100), "P05 6b, 6c")
ok(factorial(3) == 6, "factorielle")

print(f"✅ {nb} assertions vérifiées")
