"""Vérification des résultats des corrigés — « Probabilités · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; ceux des énoncés, à trous, doivent
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : python -I data/fiches/classiques-1spe-probabilites/plus-loin/verif/assert_all.py (sympy)
"""

import importlib.util
import json
import random
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(expr) == 0, label)


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def execute(code):
    espace = {}
    exec(code, espace)  # noqa: S102 - code de la fiche elle-même
    return espace


def esperance(loi):
    return sum(x * p for x, p in loi.items())


def variance(loi):
    return sum(p * (x - esperance(loi)) ** 2 for x, p in loi.items())


def loin(loi, delta):
    """P(|X − μ| ≥ δ), calculée exactement."""
    return sum(p for x, p in loi.items() if abs(x - esperance(loi)) >= delta)


# ── Programmes ──────────────────────────────────────────────────────────────
FONCTIONS = {}
for cle, version, a_trous in [("P01", "guided", True), ("P01", "autonomous", False), ("P03", "guided", True)]:
    codes = []
    for corrige, enonce in (("sol", "md"), ("sol-en", "en")):
        progs = programmes(f"{corrige}/{cle}-{version}.md")
        ok(len(progs) == 1, f"{cle} {version} {corrige} : un programme")
        codes.append(progs[0])
        trous = programmes(f"{enonce}/{cle}-{version}.md")
        if a_trous:
            motif = r".+?".join(re.escape(p) for p in re.split(r"\.{6,}", trous[0])).replace(r"\ :", r"\ ?:")
            ok("......" in trous[0], f"{cle} {enonce} énoncé à trous")
            ok(re.fullmatch(motif, progs[0]), f"{cle} {enonce} énoncé complété = corrigé")
        else:
            ok(trous == [], f"{cle} autonome : aucun programme donné")
    ok(codes[0] == codes[1], f"{cle} {version} même programme en français et en anglais")
    FONCTIONS[cle, version] = execute(codes[0])

# ── P01 planche de Galton ───────────────────────────────────────────────────
# Dénombrement direct de tous les trajets, sans formule
trajets = {n: ["".join(t) for t in product("GD", repeat=n)] for n in range(1, 11)}
N_ = {n: [sum(t.count("D") == k for t in ts) for k in range(n + 1)] for n, ts in trajets.items()}
ok("DGDD".count("D") == 3 and "GGDG".count("D") == 1, "P01 1a")
ok(all(len(ts) == 2**n for n, ts in trajets.items()), "P01 1c 2^n trajets")
ok(N_[2] == [1, 2, 1], "P01 2a n=2")
ok(N_[3] == [1, 3, 3, 1], "P01 2a n=3")
for k, mots in {0: "GGG", 1: "DGG GDG GGD", 2: "DDG DGD GDD", 3: "DDD"}.items():
    ok(set(mots.split()) == {t for t in trajets[3] if t.count("D") == k}, f"P01 2a liste k={k}")
    anglais = [m.replace("D", "R").replace("G", "L") for m in mots.split()]
    for v in ("guided", "autonomous"):
        ok(", ".join(mots.split()) in lire(f"sol/P01-{v}.md"), f"P01 liste écrite {v} k={k}")
        ok(", ".join(anglais) in lire(f"sol-en/P01-{v}.md"), f"P01 liste écrite EN {v} k={k}")
ok(all(N_[n][0] == N_[n][n] == 1 for n in N_), "P01 2b bords")
ok(
    all(
        sum(t[-1] == "D" and t.count("D") == k for t in trajets[n]) == N_[n - 1][k - 1]
        and sum(t[-1] == "G" and t.count("D") == k for t in trajets[n]) == N_[n - 1][k]
        for n in range(2, 11)
        for k in range(1, n)
    ),
    "P01 3ab dernier rebond",
)
ok(all(N_[n][k] == N_[n - 1][k - 1] + N_[n - 1][k] for n in range(2, 11) for k in range(1, n)), "P01 3b Pascal")
ok(N_[4] == [1, 4, 6, 4, 1] and N_[4][2] == 3 + 3, "P01 3c ligne 4")
for n in (5, 6, 7, 8):
    ligne = ", ".join(f"~{c}~" for c in N_[n])
    for v in ("guided", "autonomous"):
        ok(f"ligne ~{n}~ : {ligne}" in lire(f"sol/P01-{v}.md"), f"P01 ligne {n} {v}")
        ok(f"row ~{n}~: {ligne}" in lire(f"sol-en/P01-{v}.md"), f"P01 ligne {n} EN {v}")
ok(N_[8] == [1, 8, 28, 56, 70, 56, 28, 8, 1], "P01 4c ligne 8")
ok(sum(N_[4]) == 16 and max(range(5), key=lambda k: N_[4][k]) == 2, "P01 4b case la plus probable")
p4 = F(N_[8][4], 256)
ok(p4 == F(35, 128) and round(float(p4), 3) == 0.273, "P01 4c P(X=4)")
centre = F(sum(N_[8][3:6]), 256)
ok(centre == F(182, 256) == F(91, 128) and round(float(centre), 3) == 0.711, "P01 4c P(3≤X≤5)")
ok(round(1000 * p4) == 273, "P01 4e 273 billes")
ok(all(esperance({k: F(c, 2**n) for k, c in enumerate(N_[n])}) == F(n, 2) for n in N_), "P01 5a E=n/2")
ok(0 * 1 + 1 * 4 + 2 * 6 + 3 * 4 + 4 * 1 == 32, "P01 5b")
p = sp.symbols("p", positive=True)
for n in (4, 6):
    for k in range(n + 1):
        somme = sum(sp.prod([p if c == "D" else 1 - p for c in t]) for t in trajets[n] if t.count("D") == k)
        zero(somme - N_[n][k] * p**k * (1 - p) ** (n - k), f"P01 6b n={n} k={k}")
loi6 = {k: N_[4][k] * F(3, 5) ** k * F(2, 5) ** (4 - k) for k in range(5)}
ok([float(v) for v in loi6.values()] == [0.0256, 0.1536, 0.3456, 0.3456, 0.1296], "P01 6c loi")
ok(sum(loi6.values()) == 1, "P01 6c somme")
ok([round(float(k * v), 4) for k, v in loi6.items()] == [0, 0.1536, 0.6912, 1.0368, 0.5184], "P01 6c termes")
ok(esperance(loi6) == F(12, 5) == 4 * F(3, 5), "P01 6c E=2.4")
for v in ("guided", "autonomous"):
    random.seed(1)
    cases = FONCTIONS["P01", v]["planche"](8, 0.5, 1000)
    ok(sum(cases) == 1000 and len(cases) == 9, f"P01 7 total {v}")
    for d in ("sol", "sol-en"):
        ok(f"`{cases}`" in lire(f"{d}/P01-{v}.md") and f"~{cases[4]}~" in lire(f"{d}/P01-{v}.md"), f"P01 7 exemple cité {d} {v}")
    random.seed(2)
    penchee = FONCTIONS["P01", v]["planche"](4, 0.6, 100000)
    ok(all(abs(c / 100000 - float(loi6[k])) < 0.006 for k, c in enumerate(penchee)), f"P01 7 planche penchée {v}")

# Figures : blocs identiques à ceux de figures.py, trajet conforme à l'énoncé
spec = importlib.util.spec_from_file_location("figures", ICI / "verif/figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
ok(fig.TRAJET == "DGDD" and fig.points_trajet()[-1][0] + 2 == 3, "P01 figure : le trajet finit case 3")
ok(all(any(x == a and abs(y - b - 0.14) < 1e-9 for a, b in fig.clous()) for x, y in fig.points_trajet()[1:5]), "P01 figure : un clou par rangée")
ok(fig.CHEMINS_8 == N_[8], "P01 diagramme : ligne 8")
for v in ("guided", "autonomous"):
    for d, en in (("md", False), ("en", True)):
        ok(fig.planche(en) in lire(f"{d}/P01-{v}.md"), f"P01 figure {d} {v}")
        ok("```barres" not in lire(f"{d}/P01-{v}.md"), f"P01 pas de diagramme à l'énoncé {d} {v}")
    for d, en in (("sol", False), ("sol-en", True)):
        ok(fig.barres(en) in textwrap.dedent(re.search(r"^ *```barres.*?```$", lire(f"{d}/P01-{v}.md"), re.S | re.M)[0]), f"P01 barres {d} {v}")

# ── P02 Bienaymé-Tchebychev ─────────────────────────────────────────────────
ok(F(4, 5**2) == F(16, 100), "P02 exemple 0.16")
de = {i: F(1, 6) for i in range(1, 7)}
ok(esperance(de) == F(21, 6) == F(7, 2), "P02 1a μ")
ok(sum(i * i for i in range(1, 7)) == 91 and variance(de) == F(91, 6) - F(49, 4) == F(35, 12), "P02 1a V")
ok([x for x in de if abs(x - F(7, 2)) >= 2] == [1, 6], "P02 1b numéros")
ok(loin(de, 2) == F(1, 3), "P02 1b 1/3")
ok(variance(de) / 4 == F(35, 48) and round(35 / 48, 3) == 0.729 and F(1, 3) == F(16, 48), "P02 1c 35/48")
S = sum(q * (x - F(7, 2)) ** 2 for x, q in de.items() if abs(x - F(7, 2)) >= 2)
ok(S == F(25, 12) and 4 * loin(de, 2) <= S <= variance(de), "P02 2a S=25/12")
alea = random.Random(3)
for _ in range(300):
    poids = [alea.randint(1, 9) for _ in range(5)]
    loi = {x: F(w, sum(poids)) for x, w in zip(alea.sample(range(-20, 21), 5), poids)}
    for delta in (F(1, 2), 3, 8):
        gardes = sum(q * (x - esperance(loi)) ** 2 for x, q in loi.items() if abs(x - esperance(loi)) >= delta)
        assert delta**2 * loin(loi, delta) <= gardes <= variance(loi)
ok(True, "P02 2 δ²P ≤ S ≤ V sur 300 lois")
sg, kk = sp.symbols("sigma k", positive=True)
zero(sg**2 / (kk * sg) ** 2 - 1 / kk**2, "P02 3a 1/k²")
ok(1 - F(1, 2**2) == F(3, 4), "P02 3b 0.75")
Z = {-1: F(1, 8), 0: F(3, 4), 1: F(1, 8)}
ok(sum(Z.values()) == 1 and esperance(Z) == 0 and variance(Z) == F(1, 4), "P02 3c E, V")
ok(loin(Z, 1) == F(1, 4) == variance(Z) / 1**2, "P02 3c égalité")
ok(1 - F(4**2, 10**2) == F(84, 100) and 500 - 10 == 490 and 500 + 10 == 510, "P02 4b 0.84")


def frequence_piles(n):
    return {F(k, n): F(comb(n, k), 2**n) for k in range(n + 1)}


ok(frequence_piles(2) == {0: F(1, 4), F(1, 2): F(1, 2), 1: F(1, 4)}, "P02 5a loi n=2")
ok(esperance(frequence_piles(2)) == F(1, 2) and variance(frequence_piles(2)) == F(1, 8), "P02 5a n=2")
ok(all(esperance(frequence_piles(n)) == F(1, 2) and variance(frequence_piles(n)) == F(1, 4 * n) for n in range(1, 40)), "P02 5 formules admises")
ok(all(F(1, 4 * n) / F(1, 100) == F(25, n) for n in range(1, 50)), "P02 5b 25/n")
ok(min(n for n in range(1, 2000) if F(25, n) <= F(1, 20)) == 500, "P02 5c n=500")
exact = loin(frequence_piles(100), F(1, 10))
ok(round(float(exact), 3) == 0.057, "P02 5d exact 0.057")
ok(F(25, 100) == F(1, 4) and F(1, 4) > 4 * exact, "P02 5d plus de 4 fois")
ok(loin(frequence_piles(500), F(1, 10)) <= F(1, 20), "P02 5c garantie vérifiée")

# ── P03 ruine du joueur ─────────────────────────────────────────────────────


def ruine(N, pr):
    """Résout le système de l'équation de la ruine (exact), sans la formule."""
    # u_1 = t : tous les termes sont proportionnels à t, puis u_N = 1
    u = [F(0), F(1)]
    for _ in range(1, N):
        u.append((u[-1] - (1 - pr) * u[-2]) / pr)
    return [x / u[N] for x in u]


demi = F(1, 2)
ok(ruine(4, demi) == [0, F(1, 4), F(1, 2), F(3, 4), 1], "P03 2 1/4, 1/2, 3/4")
u2 = sp.symbols("u2")
ok(sp.solve(sp.Eq(u2, sp.Rational(1, 4) + u2 / 4 + u2 / 4), u2) == [sp.Rational(1, 2)], "P03 2 résolution")
ok(all(ruine(N, demi) == [F(k, N) for k in range(N + 1)] for N in range(2, 25)), "P03 3b k/N")
for pr in (F(18, 37), F(2, 3), F(1, 5)):
    r = (1 - pr) / pr
    for N in (2, 5, 12):
        u = ruine(N, pr)
        d = [u[k + 1] - u[k] for k in range(N)]
        ok(all(d[k] == r * d[k - 1] for k in range(1, N)), f"P03 4a géométrique p={pr} N={N}")
        ok(all(u[k] == sum(d[:k]) == d[0] * (1 - r**k) / (1 - r) for k in range(1, N + 1)), f"P03 4b somme p={pr} N={N}")
        ok(d[0] == (1 - r) / (1 - r**N), f"P03 4c d0 p={pr} N={N}")
        ok(all(u[k] == (1 - r**k) / (1 - r**N) for k in range(N + 1)), f"P03 4c formule p={pr} N={N}")
rouge = F(18, 37)
r = (1 - rouge) / rouge
ok(1 - rouge == F(19, 37) and r == F(19, 18), "P03 5a r")
valeurs = [float((1 - r**k) / (1 - r ** (2 * k))) for k in (10, 50, 100)]
ok(round(valeurs[0], 3) == 0.368, "P03 5b k=10")
ok(round(valeurs[1], 3) == 0.063, "P03 5b k=50")
ok(round(valeurs[2], 4) == 0.0045, "P03 5b k=100")
ok(ruine(20, rouge)[10] == (1 - r**10) / (1 - r**20), "P03 5b système résolu = formule")
ok(round(18 / 37, 3) == 0.486 and max(valeurs) < 18 / 37 < 0.5, "P03 5c 18/37")
ok(round(1 - valeurs[2], 4) == 0.9955, "P03 5c ruine 0.9955")
jeu, frequence = FONCTIONS["P03", "guided"]["jeu"], FONCTIONS["P03", "guided"]["frequence"]
random.seed(1)
f = frequence(10, 20, 18 / 37, 1000)
for d in ("sol", "sol-en"):
    ok(f"~{f}~" in lire(f"{d}/P03-guided.md"), f"P03 6 exemple cité {d}")
ok(abs(f - valeurs[0]) < 0.03, "P03 6 exemple proche de 0.368")
ok({jeu(3, 6, 0.5) for _ in range(200)} == {0, 6}, "P03 6 le jeu s'arrête à 0 ou N")
ok(abs(frequence(2, 4, 0.5, 20000) - 0.5) < 0.02, "P03 6 jeu équitable")

# ── Fichiers de la fiche, parité français / anglais ─────────────────────────
plan = json.loads(lire("plan.json"))
ok([e["key"] for e in plan["exercises"]] == ["P01", "P02", "P03"], "plan : P01 à P03")
attendus = {"P01-guided.md", "P01-autonomous.md", "P02-guided.md", "P02-autonomous.md", "P03-guided.md"}
for d in ("md", "sol", "en", "sol-en"):
    ok({f_.name for f_ in (ICI / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def nombres(chemin):
    """Nombres du texte et des formules, hors blocs."""
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    return re.findall(r"\d+(?:\.\d+)?", texte)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(nombres(f"{fr}/{nom}")), sorted(nombres(f"{en}/{nom}"))
        ok(a == b, f"mêmes nombres {fr}/{en} {nom} : {set(a) ^ set(b)}")
        ok(len(re.findall(r"^ *(?:\d|[a-z])\. ?", lire(f"{fr}/{nom}"), re.M)) == len(re.findall(r"^ *(?:\d|[a-z])\. ?", lire(f"{en}/{nom}"), re.M)), f"mêmes questions {fr}/{en} {nom}")

print(f"✅ {nb} assertions passées")
