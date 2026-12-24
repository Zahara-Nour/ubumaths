"""Vérification des résultats des corrigés — « Suites · Applications » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés ; ceux à trous des énoncés
sont complétés par ceux du corrigé (même squelette, vérifié ligne à ligne).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/suites-classiques-1spe/applications/verif/assert_all.py
"""

import contextlib
import importlib.util
import io
import itertools
import json
import math
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
n = 0
N, K, A = sp.symbols("n k A", positive=True)
Q = sp.Rational


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def programmes(dossier, nom):
    texte = (DIR / dossier / f"{nom}.md").read_text()
    return [textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", texte, re.S | re.M)]


def lancer(code):
    """Exécute un programme de corrigé ; rend (espace de noms, sortie)."""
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


# ── Fichiers : FR et EN au complet, mêmes programmes ────────────────────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == [f"C{i:02d}" for i in range(1, 11)], "plan : C01 à C10")
AUTONOMES = {"C01", "C02", "C05", "C06", "C08"}
attendus = {f"{c}-guided" for c in cles} | {f"{c}-autonomous" for c in AUTONOMES}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in attendus:
    ok(programmes("md", nom) == programmes("en", nom), f"{nom} programmes énoncé FR = EN")
    ok(programmes("sol", nom) == programmes("sol-en", nom), f"{nom} programmes corrigé FR = EN")
    if programmes("md", nom):
        ok(meme_squelette(programmes("md", nom)[0], programmes("sol", nom)[0]), f"{nom} programme à trous complété")

# ── Figures : les blocs des énoncés sont ceux de figures.py ─────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for cle, fig in figures.FIGURES.items():
    for nom in (x for x in attendus if x.startswith(cle)):
        ok(fig() in (DIR / "md" / f"{nom}.md").read_text(), f"{nom} figure FR")
        ok(fig(en=True) in (DIR / "en" / f"{nom}.md").read_text(), f"{nom} figure EN")

# ── C01 flocon de Koch ──────────────────────────────────────────────────────


def lacet(zs):
    return abs(sum((a.conjugate() * b).imag for a, b in zip(zs, zs[1:] + zs[:1]))) / 2


zs = [0j, 1 + 0j, complex(0.5, math.sqrt(3) / 2)]
aire0 = lacet(zs)
for k in range(6):  # le dessin lui-même confirme côtés, périmètre et aire
    cotes = [abs(b - a) for a, b in zip(zs, zs[1:] + zs[:1])]
    ok(len(zs) == 3 * 4**k, f"C01 c_{k}")
    ok(all(math.isclose(c, 3.0**-k) for c in cotes), f"C01 l_{k}")
    ok(math.isclose(sum(cotes), 3 * (4 / 3) ** k), f"C01 p_{k}")
    ok(math.isclose(lacet(zs), aire0 * (8 / 5 - 3 / 5 * (4 / 9) ** k)), f"C01 a_{k}")
    zs = figures.koch_suivant(zs)
p = [3 * F(4, 3) ** k for k in range(60)]
a = [F(8, 5) - F(3, 5) * F(4, 9) ** k for k in range(60)]
ok((p[0], p[1]) == (3, 4), "C01 p_0, p_1")
ok(all(x < y for x, y in zip(p, p[1:])), "C01 (p_n) croissante")
ok(round(float(p[12]), 1) == 94.7 and round(float(p[13]), 1) == 126.3, "C01 p_12, p_13")
ok(a[0] == 1, "C01 a_0=A")
for k in range(20):
    ok(a[k + 1] - a[k] == 3 * 4**k * F(1, 9 ** (k + 1)) == F(1, 3) * F(4, 9) ** k, f"C01 a_{k + 1}-a_{k}")
    ok(k == 0 or a[k] == 1 + F(1, 3) * sum(F(4, 9) ** j for j in range(k)), f"C01 somme a_{k}")
ok(1 / (1 - F(4, 9)) == F(9, 5) and all(x < F(8, 5) for x in a), "C01 a_n<8A/5")
ns, _ = lancer(programmes("sol", "C01-guided")[0])
ok(ns["seuil"](100) == 13 and ns["seuil"](1000) == 21, "C01 seuil(100)=13, seuil(1000)=21")
ok(next(k for k in range(60) if p[k] > 100) == 13 and next(k for k in range(60) if p[k] > 1000) == 21, "C01 seuils exacts")
ok(lancer(programmes("sol", "C01-autonomous")[0])[1] == "13\n", "C01 autonome affiche 13")

# ── C02 Hanoï ───────────────────────────────────────────────────────────────


def hanoi_minimal(nb):
    """Nombre minimal de déplacements par exploration en largeur de TOUTES les positions."""
    depart, but = (0,) * nb, (2,) * nb  # position[i] = tige du disque i (0 = plus petit)
    vus, front, d = {depart}, [depart], 0
    while but not in vus:
        d, suite = d + 1, []
        for pos in front:
            for x, y in itertools.permutations(range(3), 2):
                sommets = [next((i for i in range(nb) if pos[i] == t), nb) for t in (x, y)]
                if sommets[0] < sommets[1]:
                    q = pos[: sommets[0]] + (y,) + pos[sommets[0] + 1 :]
                    if q not in vus:
                        vus.add(q)
                        suite.append(q)
        front = suite
    return d


for k, h in enumerate((1, 3, 7, 15, 31), start=1):
    ok(hanoi_minimal(k) == h == 2**k - 1, f"C02 h_{k}={h} (exploration)")
ok(all(2 ** (k + 1) - 1 == 2 * (2**k - 1) + 1 for k in range(1, 70)), "C02 h_{n+1}=2h_n+1")
for d, nom in (("sol", "Déplacement"), ("sol-en", "Move")):
    coups = re.findall(r"\| \$(\d)\$ \| \$(\d)\$ \| \$([ABC])\$ \| \$([ABC])\$ \|", (DIR / d / "C02-guided.md").read_text())
    tiges = {"A": [3, 2, 1], "B": [], "C": []}
    for _, disque, de, vers in coups:
        x = tiges[de].pop()
        assert x == int(disque) and (not tiges[vers] or tiges[vers][-1] > x), "C02 coup interdit"
        tiges[vers].append(x)
    ok(len(coups) == 7 and tiges["C"] == [3, 2, 1], f"C02 les 7 déplacements ({nom})")
ok(365 * 24 * 3600 == 31536000, "C02 secondes par an")
ok(f"{(2**64 - 1) / 31536000:.1e}" == "5.8e+11", "C02 5.8e11 ans")
ok(round((2**64 - 1) / 31536000, -10) == 580e9, "C02 580 milliards")
ok(2**11 - 1 == 2047 <= 3600 < 4095 == 2**12 - 1, "C02 11 disques en une heure")

# ── C03 Fibonacci ───────────────────────────────────────────────────────────
ages, totaux, naissances = [0], [], []  # simulation du modèle : âge (en mois) de chaque couple
for mois in range(1, 18):
    totaux.append(len(ages))
    ages = [x + 1 for x in ages]
    nes = sum(x >= 2 for x in ages)
    naissances.append(nes)
    ages += [0] * nes
f = [0] + totaux
ok(f[1:13] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144], "C03 f_1 à f_12")
ok(naissances[1:5] == [1, 1, 2, 3] and f[2:6] == [1, 2, 3, 5] and f[3:7] == [2, 3, 5, 8], "C03 tableau")
ok(all(f[k + 2] == f[k + 1] + f[k] for k in range(1, 16)), "C03 récurrence")
ok((f[2] - f[1], f[3] - f[2]) == (0, 1) and (F(f[2], f[1]), F(f[3], f[2])) == (1, 2), "C03 ni arithmétique ni géométrique")
fib = lancer(programmes("sol", "C03-guided")[0])[0]["fibonacci"]
ok(fib(2) == [1, 1] and fib(12) == f[1:13] and fib(17)[-2:] == [987, 1597], "C03 fibonacci(n)")
ok(lancer(programmes("sol", "C03-guided")[0].replace("L[-1] + L[-2]", "L[k] + L[k + 1]"))[0]["fibonacci"](17) == fib(17), "C03 variante")
ok(next(k for k in range(1, 18) if f[k] > 1000) == 17, "C03 rang 17")
ok([(f[k + 1], f[k]) for k in (5, 8, 10, 11)] == [(8, 5), (34, 21), (89, 55), (144, 89)], "C03 quotients")
ok([f"{f[k + 1] / f[k]:.3f}" for k in (5, 8, 10, 11)] == ["1.600", "1.619", "1.618", "1.618"], "C03 valeurs")
ok(all(sum(f[1 : k + 1]) == f[k + 2] - 1 for k in range(1, 16)), "C03 somme")
ok(sum(f[1:6]) == 12 == f[7] - 1, "C03 S_5=12")

# ── C04 Syracuse ────────────────────────────────────────────────────────────


def vol(u):
    L = [u]
    while L[-1] != 1:
        L.append(L[-1] // 2 if L[-1] % 2 == 0 else 3 * L[-1] + 1)
    return L


ok(vol(7) == [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1], "C04 termes depuis 7")
ok(len(vol(7)) - 1 == 16 and max(vol(7)) == 52, "C04 7 : 16 étapes, 52")
ok(3 * 1 + 1 == 4 and vol(4) == [4, 2, 1], "C04 cycle 1, 4, 2")
ok(vol(32) == [32, 16, 8, 4, 2, 1], "C04 32 : 5 étapes")
ok(all(len(vol(2**k)) - 1 == k for k in range(40)), "C04 2^k : k étapes")
code_vol, code_alt = programmes("sol", "C04-guided")
tv, alt = lancer(code_vol)[0]["temps_de_vol"], lancer(code_alt)[0]["altitude"]
ok(tv(7) == 16 and tv(27) == 111 == len(vol(27)) - 1, "C04 temps_de_vol(27)=111")
ok(alt(7) == 52 and alt(27) == 9232 == max(vol(27)), "C04 altitude(27)=9232")
nul(3 * (4 * K + 1) + 1 - (12 * K + 4), "C04 12k+4")
ok(all(vol(4 * k + 1)[:4] == [4 * k + 1, 12 * k + 4, 6 * k + 2, 3 * k + 1] for k in range(1, 200)), "C04 4k+1 → 3k+1")
nul(4 * K + 1 - (3 * K + 1) - K, "C04 écart k")
ok(vol(13)[1:4] == [40, 20, 10], "C04 13")
ok(all(vol(k)[-1] == 1 for k in range(1, 10001)), "C04 vrai de 1 à 10000")

# ── C05 carrés et cubes ─────────────────────────────────────────────────────
S = N * (N + 1) * (2 * N + 1) / 6
C = (N * (N + 1) / 2) ** 2
T = N * (N + 1) / 2
nul((K + 1) ** 3 - K**3 - (3 * K**2 + 3 * K + 1), "C05 (k+1)³-k³")
nul((K + 1) ** 4 - K**4 - (4 * K**3 + 6 * K**2 + 4 * K + 1), "C05 (k+1)⁴-k⁴")
nul((N + 1) ** 3 - 1 - (3 * S + 3 * T + N), "C05 somme des lignes, cubes")
nul((N + 1) ** 4 - 1 - (4 * C + 6 * S + 4 * T + N), "C05 somme des lignes, puissances 4")
nul(3 * S - ((N + 1) ** 3 - 1 - N - 3 * N * (N + 1) / 2), "C05 3S_n")
for e in (2 * (N + 1) ** 3 - 2 * (N + 1) - 3 * N * (N + 1), (N + 1) * (2 * (N + 1) ** 2 - 2 - 3 * N), (N + 1) * (2 * N**2 + 4 * N + 2 - 2 - 3 * N), (N + 1) * (2 * N**2 + N)):
    nul(6 * S - e, "C05 6S_n")
for e in ((N + 1) ** 4 - (N + 1) - N * (N + 1) * (2 * N + 1) - 2 * N * (N + 1), (N + 1) * ((N + 1) ** 3 - 1 - N * (2 * N + 1) - 2 * N), (N + 1) * (N**3 + 3 * N**2 + 3 * N - 2 * N**2 - N - 2 * N), (N + 1) * (N**3 + N**2), N**2 * (N + 1) ** 2):
    nul(4 * C - e, "C05 4C_n")
nul(4 * T - 2 * N * (N + 1), "C05 4T_n")
nul(C - T**2, "C05 C_n=T_n²")
for k in range(1, 30):
    ok(sum(j**2 for j in range(1, k + 1)) == S.subs(N, k), f"C05 S_{k}")
    ok(sum(j**3 for j in range(1, k + 1)) == C.subs(N, k), f"C05 C_{k}")
ok(S.subs(N, 3) == 14 == F(84, 6) and S.subs(N, 20) == 2870 == F(20 * 21 * 41, 6), "C05 S_3, S_20")
ok(1 + 8 + 27 + 64 == 100 == (1 + 2 + 3 + 4) ** 2, "C05 n=4")

# ── C06 emprunt ─────────────────────────────────────────────────────────────
q = Q(105, 100)
aa = sp.symbols("a")
u = [sp.Integer(12000)]
for k in range(8):
    u.append(sp.expand(q * u[-1] - aa))
nul(u[1] - (12600 - aa), "C06 u_1=12600-a")
for k in range(8):
    nul(u[k + 1] - 20 * aa - q * (u[k] - 20 * aa), f"C06 v_{k + 1}=1.05v_{k}")
    nul(u[k] - (q**k * (12000 - 20 * aa) + 20 * aa), f"C06 u_{k}")
sol = sp.solve(sp.Eq(u[5], 0), aa)
ok(sol == [600 * q**5 / (q**5 - 1)], "C06 a exact")
ok(f"{float(sol[0]):.2f}" == "2771.70", "C06 a≈2771.70")
ok(Q(277170, 100) * 5 == Q(1385850, 100) and Q(1385850, 100) - 12000 == Q(185850, 100), "C06 total et coût")
ok(f"{float(5 * sol[0]):.1f}" == "13858.5", "C06 total exact ≈13858.5")
lignes = [
    (1, 600.0, 2171.7, 9828.3), (2, 491.42, 2280.28, 7548.02), (3, 377.4, 2394.3, 5153.72),
    (4, 257.69, 2514.01, 2639.71), (5, 131.99, 2639.71, 0.0),
]
for nom in ("C06-guided", "C06-autonomous"):
    sortie = lancer(programmes("sol", nom)[0])[1]
    ok([tuple(map(float, x.split())) for x in sortie.splitlines()] == lignes, f"{nom} sortie du programme")
    for d in ("sol", "sol-en"):
        tab = re.findall(r"\| \$(\d)\$ \| \$([\d.]+)\$ \| \$([\d.]+)\$ \| \$([\d.]+)\$ \|", (DIR / d / f"{nom}.md").read_text())
        ok([tuple(map(float, x)) for x in tab] == lignes, f"{nom} tableau de {d}")
ok(f"{float(u[5].subs(aa, Q(277170, 100))):.2f}" == "-0.01", "C06 u_5≈-0.01 avec a arrondi")
ok(sol[0] < Q(277170, 100), "C06 arrondi par excès")

# ── C07 Achille ─────────────────────────────────────────────────────────────
achille, tortue, d, t = F(0), F(100), [], []  # simulation de la course
for k in range(12):
    d.append(tortue - achille)
    t.append(d[-1] / 10)
    achille, tortue = tortue, tortue + t[-1]
ok(d[:3] == [100, 10, 1] and t[:2] == [10, 1], "C07 d_0, d_1, d_2, t_0, t_1")
ok(all(d[k] == 100 * F(1, 10) ** k and t[k] == 10 * F(1, 10) ** k for k in range(12)), "C07 d_n, t_n")
ok([float(sum(d[:k])) for k in (1, 2, 3, 4)] == [100, 110, 111, 111.1], "C07 D_1 à D_4")
for k in range(1, 12):
    ok(sum(d[:k]) == F(1000, 9) * (1 - F(1, 10) ** k) < F(1000, 9), f"C07 D_{k}")
    ok(sum(t[:k]) == F(100, 9) * (1 - F(1, 10) ** k) < F(100, 9), f"C07 R_{k}")
x = sp.symbols("x")
ok(sp.solve(sp.Eq(10 * x, 100 + x), x) == [Q(100, 9)] and 10 * Q(100, 9) == Q(1000, 9), "C07 rattrapage")
ok(round(100 / 9, 1) == 11.1 and round(1000 / 9, 1) == 111.1, "C07 valeurs approchées")

# ── C08 Sierpiński ──────────────────────────────────────────────────────────
ts = [(0j, 1 + 0j, complex(0.5, math.sqrt(3) / 2))]
for k in range(6):
    ok(len(ts) == 3**k, f"C08 t_{k}")
    ok(all(math.isclose(abs(b - a_), 0.5**k) for a_, b, _ in ts), f"C08 c_{k}")
    ok(math.isclose(sum(lacet(list(z)) for z in ts), aire0 * 0.75**k), f"C08 a_{k}")
    ok(math.isclose(sum(abs(z[1] - z[0]) + abs(z[2] - z[1]) + abs(z[0] - z[2]) for z in ts), 3 * 1.5**k), f"C08 p_{k}")
    ts = figures.sierpinski_suivant(ts)
ok(f"{0.75**16:.5f}" == "0.01002" and f"{0.75**17:.4f}" == "0.0075", "C08 (3/4)^16, (3/4)^17")
ok(next(k for k in range(40) if F(3, 4) ** k < F(1, 100)) == 17, "C08 étape 17")
ok(round(3 * 1.5**10) == 173 and round(3 * 1.5**20) == 9976, "C08 p_10, p_20")
ok(all(sum(3**j for j in range(k)) == F(3**k - 1, 2) for k in range(1, 20)), "C08 triangles retirés")

# ── C09 carrés emboîtés ─────────────────────────────────────────────────────
r2 = sp.sqrt(2)
c = [sp.Integer(10)]
for k in range(14):
    c.append(sp.sqrt(2 * (c[-1] / 2) ** 2))
ok(c[1] == 5 * r2, "C09 c_1=5√2")
ok(all(sp.simplify(c[k] - 10 * (1 / r2) ** k) == 0 for k in range(12)), "C09 c_n")
ok(all(sp.simplify(c[k] ** 2 - Q(100, 2**k)) == 0 for k in range(12)), "C09 a_n")
ok(next(k for k in range(40) if F(100, 2**k) < F(1, 10)) == 10 and 2**9 == 512 and 2**10 == 1024, "C09 carré numéro 10")
qq = 1 / r2
nul(sp.radsimp(1 / (1 - qq)) - (2 + r2), "C09 1/(1-q)=2+√2")
for k in range(1, 12):
    ok(abs(float(sum(4 * z for z in c[:k]) - 40 * (1 - qq**k) / (1 - qq))) < 1e-9, f"C09 L_{k}")
    ok(float(40 * (1 - qq**k) / (1 - qq)) < float(40 * (2 + r2)), f"C09 L_{k} majorée")
ok(round(float(40 * (2 + r2)), 1) == 136.6 and 40 * (2 + r2) < 137 < 140, "C09 ficelle")

# ── C10 poignées de main ────────────────────────────────────────────────────


def paires(m):
    return list(itertools.combinations(range(m), 2))


ok([len(paires(m)) for m in (1, 2, 3, 4)] == [0, 1, 3, 6], "C10 p_1 à p_4")
for m in range(1, 41):
    ok(len(paires(m)) == m * (m - 1) // 2 and len(paires(m + 1)) == len(paires(m)) + m, f"C10 p_{m}")
ok(len(paires(30)) == 435 == 30 * 29 // 2, "C10 30 personnes")
ok(set(sp.solve(x**2 - x - 380, x)) == {-19, 20} and 1 + 4 * 380 == 1521 == 39**2, "C10 190 poignées")
for m in range(3, 20):
    diag = [(i, j) for i, j in paires(m) if (j - i) % m not in (1, m - 1)]
    ok(len(diag) == m * (m - 3) // 2, f"C10 diagonales, {m} côtés")
ok(set(sp.solve(x**2 - 3 * x - 70, x)) == {-7, 10} and 9 + 280 == 289 == 17**2, "C10 35 diagonales")
for m in range(1, 15):
    ok(sum(i // 2 != j // 2 for i, j in paires(2 * m)) == 2 * m * (m - 1), f"C10 {m} couples")
ok(2 * 2 * 1 == 4, "C10 2 couples : 4")

print(f"{n} assertions : toutes vérifiées.")
