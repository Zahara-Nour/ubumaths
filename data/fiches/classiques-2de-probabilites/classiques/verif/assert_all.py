"""Vérification des corrigés — « Probabilités conditionnelles · Grands classiques » (2de).

Chaque résultat est recalculé (Fraction, dénombrement complet), puis le texte est LU dans
les .md : programmes extraits, comparés à l'énoncé et exécutés, arbres multipliés, tableaux
relus, nombres annoncés cherchés dans les corrigés français et anglais.
Usage : <python> -I data/fiches/classiques-2de-probabilites/classiques/verif/assert_all.py
"""

import json
import random
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
CLES = [f"C0{i}-{v}" for i in range(1, 6) for v in ("guided", "autonomous")]
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, cle):
    return (DIR / dossier / f"{cle}.md").read_text()


def dit(cle, *extraits):
    """Le corrigé, FR et EN, contient chaque résultat vérifié."""
    for d in ("sol", "sol-en"):
        for e in extraits:
            ok(e in lire(d, cle), f"{d}/{cle} ne contient pas « {e} »")


def deux(num, *extraits):
    dit(f"{num}-guided", *extraits)
    dit(f"{num}-autonomous", *extraits)


def tex(x):
    return rf"\dfrac{{{x.numerator}}}{{{x.denominator}}}"


def programmes(dossier, cle):
    motif = r"^[ ]*```python\n(.*?)^[ ]*```"
    return [textwrap.dedent(p) for p in re.findall(motif, lire(dossier, cle), re.S | re.M)]


def executer(source, graine):
    espace = {}
    exec(compile(source, "programme", "exec"), espace)
    random.seed(graine)
    return espace


def meme_squelette(trous, complet):
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) == len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in p.split(".........")), q) for p, q in zip(u, v)
    )


def chemins(dossier, cle):
    """Arbres du fichier : pour chacun, {(étiquettes du chemin): probabilité}."""
    arbres = []
    for bloc in re.findall(r"^[ ]*```probtree\n(.*?)^[ ]*```", lire(dossier, cle), re.S | re.M):
        lignes = []
        for ligne in textwrap.dedent(bloc).splitlines():
            nom, p = ligne.strip().rsplit(":", 1)
            lignes.append(((len(ligne) - len(ligne.lstrip())) // 2, nom, F(p)))
        feuilles, pile = {}, []
        for i, (niveau, nom, p) in enumerate(lignes):
            pile = pile[:niveau] + [(nom, p)]
            if i + 1 == len(lignes) or lignes[i + 1][0] <= niveau:
                prod = F(1)
                for _, q in pile:
                    prod *= q
                feuilles[tuple(e for e, _ in pile)] = prod
        arbres.append((feuilles, lignes))
    return arbres


def tableaux(dossier, cle):
    """Lignes de nombres des tableaux ($…$ entiers seulement)."""
    res = []
    for ligne in lire(dossier, cle).splitlines():
        if ligne.strip().startswith("|"):
            cellules = [c.strip() for c in ligne.strip().strip("|").split("|")][1:]
            if cellules and all(re.fullmatch(r"\$\d+\$", c) for c in cellules):
                res.append([int(c.strip("$")) for c in cellules])
    return res


# ── Structure : fichiers complets, français et anglais parallèles ──────────────
MOTS = {
    "partie": "game", "frequence": "frequency", "une": "one", "deux": "two", "aine": "elder",
    "cadet": "younger", "changer": "switch", "voiture": "car", "choix": "choice", "ouverte": "opened",
}
plan = json.loads((DIR / "plan.json").read_text())
ok([e["key"] for e in plan["exercises"]] == [f"C0{i}" for i in range(1, 6)], "plan.json")
for d in DOSSIERS:
    ok(sorted(p.stem for p in (DIR / d).glob("*.md")) == sorted(CLES), f"fichiers de {d}")


def formules(texte):
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", texte, re.S)


def puces(texte):
    return re.findall(r"^\s*(\d+\.|[a-z]\.|-)(?=\s)", texte, re.M)


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = lire(fr, cle), lire(en, cle)
        ok(sorted(formules(a)) == sorted(formules(b)), f"{cle} {fr}/{en} : formules différentes")
        ok(puces(a) == puces(b), f"{cle} {fr}/{en} : questions différentes")
        pa = [re.sub(r"\w+", lambda m: MOTS.get(m[0], m[0]), p) for p in programmes(fr, cle)]
        ok(pa == programmes(en, cle), f"{cle} {fr}/{en} : programmes différents")
        ok([list(f.values()) for f, _ in chemins(fr, cle)] == [list(f.values()) for f, _ in chemins(en, cle)],
           f"{cle} {fr}/{en} : arbres différents")
    q = [[x for x in puces(lire(d, cle)) if x != "-"] for d in ("md", "sol")]
    ok(q[0] == q[1], f"{cle} : énoncé et corrigé n'ont pas les mêmes questions")
    ok(sum(x[0].isdigit() for x in q[0]) <= (6 if "guided" in cle else 4), f"{cle} : trop de questions")
    for d in DOSSIERS:
        t = lire(d, cle)
        ok(not re.search(r"\\(quad|boxed|phantom|varphi|forall|exists)|\{,\}", t), f"{d}/{cle} : commande interdite")
        ok(not re.search(r"ind[ée]pendan|probabilités totales|total probability|Bayes|espérance", t),
           f"{d}/{cle} : notion hors programme")
        for ligne in "\n".join(programmes(d, cle)).splitlines():
            ok(len(ligne) <= 45, f"{d}/{cle} : ligne Python trop longue")
        for feuilles, lignes in chemins(d, cle):
            ok(d.startswith("sol"), f"{d}/{cle} : arbre dans un énoncé")
            ok(sum(feuilles.values()) == 1, f"{d}/{cle} : arbre de somme différente de 1")
            for i, (niveau, _, _) in enumerate(lignes):
                fils = []
                for n2, _, p2 in lignes[i + 1:]:
                    if n2 <= niveau:
                        break
                    if n2 == niveau + 1:
                        fils.append(p2)
                ok(not fils or sum(fils) == 1, f"{d}/{cle} : un nœud ne fait pas 1")

for num in ("C01", "C02", "C04"):
    for md, sol in (("md", "sol"), ("en", "sol-en")):
        ok(meme_squelette(programmes(md, f"{num}-guided")[0], programmes(sol, f"{num}-guided")[0]),
           f"{num} : squelette de {md}")

# ── C01 ────────────────────────────────────────────────────────────────────────
issues = list(product("PF", repeat=2))
p = F(sum("P" in i for i in issues), len(issues))
ok(p == F(3, 4), "au moins un pile")
deux("C01", rf"$\dfrac{{1}}{{2}}\times\dfrac{{1}}{{2}}={tex(F(1, 4))}$", r"$$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$$")
for cle in ("C01-guided", "C01-autonomous"):
    for d, pile, face in (("sol", "Pile", "Face"), ("sol-en", "Heads", "Tails")):
        a = chemins(d, cle)[0][0]
        ok(a == {(pile,): F(1, 2), (face, pile): F(1, 4), (face, face): F(1, 4)}, f"{cle} arbre")
        ok(a[(pile,)] + a[(face, pile)] == p, "somme des chemins")
        ok(a[(pile,)] == 2 * a[(face, pile)] == 2 * a[(face, face)], "P deux fois plus probable")
loi = [F(sum(i.count("P") == k for i in issues), 4) for k in range(3)]
ok(loi == [F(1, 4), F(1, 2), F(1, 4)], "nombre de piles")
deux("C01", r"| $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |")
des = list(product(range(1, 7), repeat=2))
sept = [c for c in des if sum(c) == 7]
ok(len(des) == 36 and len({sum(c) for c in des}) == 11, "36 couples, 11 sommes")
ok(sept == [(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)] and F(len(sept), 36) == F(1, 6), "somme 7")
ok(sum(sum(c) == 2 for c in des) == 1, "somme 2 : un seul couple")
deux("C01", "~6*6=36~", *[rf"$({a}\,;{b})$" for a, b in sept], r"\dfrac{6}{36}=\dfrac{1}{6}")
trois = list(product("PF", repeat=3))
p3 = F(sum("P" in i for i in trois), 8)
ok(p3 == F(7, 8) == F(1, 2) + F(1, 4) + F(1, 8), "trois lancers")
ok(len({"".join(i)[: "".join(i).find("P") + 1] or "FFF" for i in trois}) == 4, "quatre cas")
deux("C01", r"$$1-\dfrac{1}{8}=\dfrac{7}{8}$$")
ok(abs(0.7545 - 0.75) < 0.01 and 0.7545 - 2 / 3 > 0.08, "0.7545 écarte 2/3")
ok(abs(0.7 - 2 / 3) < abs(0.7 - 0.75), "0.7 plus proche de 2/3")
ok(f"{2 / 3:.3f}" == "0.667", "2/3")
for sol, nom in (("sol", "frequence"), ("sol-en", "frequency")):
    for v in ("guided", "autonomous"):
        source = programmes(sol, f"C01-{v}")[0]
        ok(executer(source, 2)[nom](10000) == 0.7545, f"C01 {v} : n = 10000")
        f = executer(source, 2)[nom]
        ok([f(10), f(10), f(10)] == [0.8, 0.7, 1], f"C01 {v} : n = 10")
        # la condition « or » donne la même fonction
        autre = executer(source.replace("a + b >= 1", "a == 1 or b == 1"), 2)[nom]
        ok(autre(10000) == 0.7545, "condition or")
deux("C01", "~0.7545~", "~0.7~", "~1~")
for d, cle in (("md", "C01-guided"), ("en", "C01-guided"), ("sol", "C01-autonomous"), ("sol-en", "C01-autonomous")):
    ok("~0.7545~" in lire(d, cle) and re.search(r"~0\.8~, ~0\.7~ (et|and) ~1~", lire(d, cle)), f"{d}/{cle} : appels")

# ── C02 ────────────────────────────────────────────────────────────────────────
fam = list(product("FG", repeat=2))
D = [f for f in fam if f == ("F", "F")]
A = [f for f in fam if f[0] == "F"]
M = [f for f in fam if "F" in f]
ok(F(len(D), 4) == F(1, 4) and F(len(M), 4) == F(3, 4), "P(D), P(M)")
ok(F(len(D), len(A)) == F(1, 2) and F(len(D), len(M)) == F(1, 3), "P_A(D), P_M(D)")
ok(F(1, 4) / F(3, 4) == F(1, 3), "définition")
ouvre = [100 * F(f.count("F"), 2) for f in fam]
ok(ouvre == [100, 50, 50, 0] and F(100, sum(ouvre)) == F(1, 2), "une fille ouvre")
attendu = [[100, 100, 0, 0, 200], [100, 100, 100, 0, 300], [100, 50, 50, 0, 200]]
for v in ("guided", "autonomous"):
    for sol in ("sol", "sol-en"):
        ok(tableaux(sol, f"C02-{v}") == attendu, f"C02 {v} : tableaux")
deux("C02", r"P(D)=\dfrac{1}{4}", r"P_A(D)=\dfrac{1}{2}", r"P_M(D)=\dfrac{1}{3}",
     r"\dfrac{100}{200}=\dfrac{1}{2}", r"\dfrac{100}{300}=\dfrac{1}{3}", r"P_O(D)=\dfrac{100}{200}=\dfrac{1}{2}")
dit("C02-guided", r"P(M)=\dfrac{3}{4}")
enfants = list(product("FG", range(7)))
couples = list(product(enfants, repeat=2))
mardi = [c for c in couples if ("F", 1) in c]
filles = [c for c in mardi if c[0][0] == c[1][0] == "F"]
ok((len(enfants), len(couples), len(mardi), len(filles)) == (14, 196, 27, 13), "mardi")
ok(f"{13 / 27:.3f}" == "0.481" and abs(13 / 27 - 1 / 2) < abs(13 / 27 - 1 / 3), "13/27")
dit("C02-guided", "~14*14=196~", "~14+14-1=27~", "~7+7-1=13~", r"\dfrac{13}{27}\approx0.481")
# figure : colonne (1 ; 2), ligne (12 ; 13), carré des filles x < 7 et y > 7
cases = {(x, y) for x in range(14) for y in range(14) if x == 1 or y == 12}
ok(len(cases) == 27 and sum(x < 7 and y >= 7 for x, y in cases) == 13, "figure 14 × 14")
for sol, nom in (("sol", "frequence"), ("sol-en", "frequency")):
    for v in ("guided", "autonomous"):
        r = executer(programmes(sol, f"C02-{v}")[0], 2)[nom](10000)
        ok(f"{r:.3f}" == "0.338", f"C02 {v} : simulation {r}")
deux("C02", "~0.338~")

# ── C03 ────────────────────────────────────────────────────────────────────────
coffrets = {1: "OO", 2: "AA", 3: "OA"}
tirages = [(c, t) for c in coffrets for t in range(2)]
RR = [(c, t) for c, t in tirages if coffrets[c][t] == "O"]
ok(len(tirages) == 6 and F(1, 3) * F(1, 2) == F(1, 6), "six pièces")
ok(F(sum(coffrets[c][1 - t] == "O" for c, t in RR), len(RR)) == F(2, 3), "l'autre pièce en or")
barre = r"\overline{R}"
for v in ("guided", "autonomous"):
    for sol in ("sol", "sol-en"):
        a = chemins(sol, f"C03-{v}")[0][0]
        ok(a == {("C_1", "R"): F(1, 3), ("C_2", barre): F(1, 3), ("C_3", "R"): F(1, 6), ("C_3", barre): F(1, 6)},
           f"C03 {v} : arbre")
        pr = sum(q for k, q in a.items() if k[1] == "R")
        ok(pr == F(1, 2) and a["C_1", "R"] / pr == F(2, 3) and a["C_3", "R"] / pr == F(1, 3), "P_R")
deux("C03", r"P(C_1\cap R)=\dfrac{1}{3}\times1=\dfrac{1}{3}", r"P(C_3\cap R)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}",
     r"P(R)=\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}", r"\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}")
dit("C03-guided", r"\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}", r"\dfrac{200}{300}=\dfrac{2}{3}")
eff = [[200 * sum(x == m for x in coffrets[c]) // 2 for c in (1, 2, 3)] for m in "OA"]
eff = [ligne + [sum(ligne)] for ligne in eff]
eff.append([a + b for a, b in zip(*eff)])
ok(eff == [[200, 0, 100, 300], [0, 200, 100, 300], [200, 200, 200, 600]], "tableau de 600")
for sol in ("sol", "sol-en"):
    ok(tableaux(sol, "C03-guided") == eff, "C03 : tableau")
ok(300 // 2 + 300 // 2 == 300 != 400 == 200 + 200, "Bertrand")
deux("C03", "~150+150=300~", "~200+200=400~", r"$400\neq300$")


def variante(m):
    pieces = [(0, "O")] * 2 + [(k, x) for k in range(1, m + 1) for x in "OA"]
    ors = [c for c, x in pieces if x == "O"]
    return F(ors.count(0), len(ors)), len(pieces), len(ors)


ok(variante(9) == (F(2, 11), 20, 11) and f"{2 / 11:.2f}" == "0.18" and F(2, 11) > F(1, 10), "2/11")
ok(all(variante(m)[0] == F(2, m + 2) for m in range(1, 300)), "2/(m+2)")
ok(min(m for m in range(1, 1000) if F(2, m + 2) < F(1, 100)) == 199, "m = 199")
deux("C03", "~2+9=11~", r"\dfrac{2}{11}\approx0.18", r"\dfrac{2}{m+2}", "~m=199~")

# ── C04 ────────────────────────────────────────────────────────────────────────
barre = r"\overline{C}"
for v in ("guided", "autonomous"):
    for sol in ("sol", "sol-en"):
        (a, _), (b, _) = chemins(sol, f"C04-{v}")
        ok(a == {("V_1", "O_2"): F(1, 6), ("V_1", "O_3"): F(1, 6), ("V_2", "O_3"): F(1, 3), ("V_3", "O_2"): F(1, 3)},
           f"C04 {v} : animateur informé")
        po = a["V_1", "O_3"] + a["V_2", "O_3"]
        ok(po == F(1, 2) and a["V_1", "O_3"] / po == F(1, 3) and a["V_2", "O_3"] / po == F(2, 3), "P_O3")
        pc = sum(q for k, q in b.items() if k[1] == "C")
        ok(pc == F(2, 3) and b["V_1", "C"] == F(1, 3) and b["V_1", "C"] / pc == F(1, 2), "animateur distrait")
        ok(b["V_2", "C"] == b["V_3", "C"] == b["V_2", barre] == F(1, 6), "chemins de 1/6")
deux("C04", r"P(V_1\cap O_3)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}", r"P(V_2\cap O_3)=\dfrac{1}{3}\times1=\dfrac{1}{3}",
     r"P(O_3)=\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{2}", r"P_{O_3}(V_1)=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}",
     r"P_{O_3}(V_2)=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}", r"P(C)=\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{6}=\dfrac{2}{3}",
     r"\dfrac{1}{3}\div\dfrac{2}{3}=\dfrac{1}{2}", r"1-\dfrac{1}{100}=\dfrac{99}{100}", r"1-\dfrac{1}{n}=\dfrac{n-1}{n}")
# distrait, sachant que la porte 3 précisément montre une chèvre : même réponse
ok(F(1, 6) / (F(1, 6) + F(1, 6)) == F(1, 2), "distrait, porte 3")
for n in range(3, 101):
    # voiture derrière v ; choix 1 ; on change pour la seule autre porte fermée
    gagne = sum(v != 1 for v in range(1, n + 1))
    ok(F(gagne, n) == 1 - F(1, n) == F(n - 1, n), f"{n} portes")
for sol, nom in (("sol", "partie"), ("sol-en", "game")):
    for v in ("guided", "autonomous"):
        source = programmes(sol, f"C04-{v}")[0]
        g = executer(source, 2)[nom]
        ok(sum(g(False) for _ in range(10000)) / 10000 == 0.3329, f"C04 {v} : garder")
        ok(sum(g(True) for _ in range(10000)) / 10000 == 0.669, f"C04 {v} : changer")
        e = executer(source, 0)
        for voiture in (1, 2, 3):
            for ouverte in (2, 3) if voiture == 1 else (5 - voiture,):
                suite = iter([voiture, ouverte] * 2)
                e["randint"] = lambda a, b: next(suite)
                ok(e[nom](False) == (voiture == 1), "garder, cas par cas")
                suite = iter([voiture, ouverte])
                ok(e[nom](True) == (voiture != 1), "changer, cas par cas")
deux("C04", "~0.3329~", "~0.669~")
for d in ("md", "en"):
    ok("~0.3329~" in lire(d, "C04-guided") and "~0.669~" in lire(d, "C04-guided"), f"{d}/C04 : fréquences")

# ── C05 ────────────────────────────────────────────────────────────────────────
t = F(1, 10000)
innocents = 200000
ok(innocents * t == 20 and innocents - 20 == 199980, "effectifs")
p_inno = (F(innocents, innocents + 1) * t) / (F(innocents, innocents + 1) * t + F(1, innocents + 1))
ok(p_inno == F(20, 21) and f"{20 / 21:.3f}" == "0.952", "P_T(I)")
for v in ("guided", "autonomous"):
    for sol in ("sol", "sol-en"):
        ok(tableaux(sol, f"C05-{v}") == [[20, 199980, 200000], [1, 0, 1], [21, 199980, 200001]], "C05 : tableau")
rapport = F(1, 21) / F(1, 200001)
ok(rapport == F(66667, 7) and round(rapport) == 9524, "facteur")
deux("C05", r"\dfrac{20}{21}\approx0.952", r"\dfrac{66667}{7}", "9524", r"P_I(T)=\dfrac{1}{10000}")


def innocent(n):
    return (n * t) / (n * t + 1)


ok(all(innocent(n) == F(n, n + 10000) for n in (1, 101, 102, 10000, 200000)), "N/(N+10000)")
ok(innocent(10000) == F(1, 2) and innocent(200000) == F(20, 21), "N = 10000, N = 200000")
ok([n for n in range(1, 5000) if innocent(n) <= F(1, 100)] == list(range(1, 102)), "N <= 101")
ok(f"{100 / 0.99:.2f}" == "101.01", "100/0.99")
deux("C05", r"\dfrac{N}{N+10000}", r"\dfrac{100}{0.99}\approx101.01", "~N<=101~")
dit("C05-guided", r"\dfrac{10000}{20000}=\dfrac{1}{2}", "0.0001")

print(f"{n_ok} assertions vérifiées")
