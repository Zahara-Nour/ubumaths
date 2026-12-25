"""Vérification des résultats des corrigés — « Pour aller plus loin », récurrence et limites (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; ceux des énoncés, à trous, doivent
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import math
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

getcontext().prec = 80
ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


# Points rationnels : une égalité entre fractions rationnelles de petit degré vraie en autant
# de points est vraie partout (calcul exact, sans sympy, absent du venv des fiches).
PTS = [F(i, 7) for i in range(1, 60)]
PTSR = [F(i, 7) for i in range(-59, 60)]


def pareil(f, g, label, points=PTS):
    ok(all(f(t) == g(t) for t in points), label)


def proche(a, b, label):
    ok(abs(a - b) < Decimal("1e-70"), label)


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def execute(code):
    espace = {}
    exec(code, espace)  # noqa: S102 - code de la fiche elle-même
    return espace


# ── Programmes : (clé, version) → programmes donnés dans l'énoncé, programmes du corrigé ──
# a_trous : indices (corrigé) des programmes donnés à trous ; donnes : programmes complets de l'énoncé
FN = {}
for cle, version, nb_sol, nb_md in [
    ("P01", "guided", 2, 1),
    ("P01", "autonomous", 1, 0),
    ("P02", "guided", 1, 1),
    ("P03", "guided", 2, 3),
    ("P04", "guided", 0, 0),
]:
    langues = []
    for corrige, enonce in (("sol", "md"), ("sol-en", "en")):
        s, e = programmes(f"{corrige}/{cle}-{version}.md"), programmes(f"{enonce}/{cle}-{version}.md")
        ok(len(s) == nb_sol and len(e) == nb_md, f"{cle} {version} {corrige} nombre de programmes")
        espace = {}
        for code in s:
            espace.update(execute(code))
        i = 0
        for code in e:
            if "......" in code:
                motif = r".+".join(re.escape(p) for p in re.split(r"\.{6,}", code))
                ok(re.fullmatch(motif, s[i]), f"{cle} {enonce} énoncé complété = corrigé")
                i += 1
            else:
                espace.update(execute(code))
        langues.append((s, e))
        FN[cle, version, corrige] = espace
    ok(langues[0] == langues[1], f"{cle} {version} mêmes programmes en français et en anglais")

# ── P01 suites adjacentes ───────────────────────────────────────────────────
an, bn = (lambda n: 1 - 1 / F(n)), (lambda n: 1 + 1 / F(n) ** 2)
pareil(lambda n: an(n + 1) - an(n), lambda n: 1 / (n * (n + 1)), "P01 1a a_{n+1}-a_n")
ok(all(F(1, (m + 1) ** 2) < F(1, m * m) for m in range(1, 200)), "P01 1a b décroissante")
pareil(lambda n: bn(n) - an(n), lambda n: 1 / n**2 + 1 / n, "P01 1b écart")
ok(all(0 < bn(10**k) - an(10**k) <= F(2, 10**k) for k in range(30)), "P01 1b écart vers 0")
ok(all(abs(an(10**k) - 1) <= F(1, 10**k) >= abs(bn(10**k) - 1) for k in range(30)), "P01 1b limites 1")
quad = [(a, b, a * b - 3, a + 5 * b) for a in range(-4, 5) for b in range(-4, 5)]
ok(all((d - b) - (c - a) == (d - c) - (b - a) for a, b, c, d in quad), "P01 2a d_{n+1}-d_n")
S = [F(0)]
for k in range(1, 201):
    S.append(S[-1] + F((-1) ** (k + 1), k))
ok(S[1:5] == [1, F(1, 2), F(5, 6), F(7, 12)], "P01 3a S1..S4")
ok(all(S[2 * m + 2] - S[2 * m] == F(1, (2 * m + 1) * (2 * m + 2)) > 0 for m in range(99)), "P01 3b")
ok(all(S[2 * m + 3] - S[2 * m + 1] == F(-1, (2 * m + 2) * (2 * m + 3)) < 0 for m in range(98)), "P01 3c")
ok(all(S[2 * m + 1] - S[2 * m] == F(1, 2 * m + 1) for m in range(99)), "P01 3d écart")
ln2 = Decimal(2).ln()
dec = lambda q: Decimal(q.numerator) / Decimal(q.denominator)  # noqa: E731
ok(all(dec(S[2 * m]) <= ln2 <= dec(S[2 * m + 1]) for m in range(99)), "P01 4a S_2p ≤ s ≤ S_2p+1")
ok(all(abs(dec(S[m]) - ln2) <= Decimal(1) / (m + 1) for m in range(201)), "P01 4a |S_n-s| ≤ 1/(n+1)")
ok(all(S[2 * m + 1] - S[2 * m + 2] == F(1, 2 * m + 2) for m in range(99)), "P01 4a cas impair")
ok(round(float(ln2), 4) == 0.6931, "P01 4b ln 2")
for d in ("sol", "sol-en"):
    somme = FN["P01", "guided", d]["somme"]
    ok(somme(0) == 0 and all(abs(somme(m) - float(S[m])) < 1e-12 for m in range(201)), "P01 4b somme(n)=S_n")
    ok((round(somme(10), 4), round(somme(11), 4)) == (0.6456, 0.7365), "P01 4b S10, S11")
ok(F(645, 1000) < S[10] and S[11] < F(737, 1000), "P01 4b encadrement 0.645 et 0.737")


def controle_alternee(w, limite, nom, tol=1e-12):
    T, t = [], 0
    for m, wm in enumerate(w):
        t += (-1) ** m * wm
        T.append(t)
    ok(all(T[m + 2] <= T[m] for m in range(0, len(T) - 2, 2)), f"P01 5a {nom} T_2n décroissante")
    ok(all(T[m + 2] >= T[m] for m in range(1, len(T) - 2, 2)), f"P01 5a {nom} T_2n+1 croissante")
    ok(all(T[m] - T[m + 1] == w[m + 1] for m in range(0, len(T) - 1, 2)), f"P01 5b {nom} écart")
    ok(all(T[m + 2] - T[m] == -w[m + 1] + w[m + 2] for m in range(0, len(T) - 2, 2)), f"P01 5a {nom} formule")
    ok(all(T[m + 1] - T[m] == w[m + 1] for m in range(1, len(T) - 1, 2)), f"P01 5c {nom} cas impair")
    ok(all(abs(float(T[m]) - limite) <= float(w[m + 1]) + tol for m in range(len(T) - 1)), f"P01 5c {nom} majoration")
    return T


controle_alternee([F(1, m + 1) for m in range(150)], math.log(2), "1/(n+1)")
controle_alternee([F(1, 2**m) for m in range(80)], 2 / 3, "1/2^n")
# cas large : suite décroissante au sens large (termes répétés)
controle_alternee([F(1, m // 2 + 1) for m in range(150)], 0.0, "termes répétés")
T = controle_alternee([F(1, 2 * m + 1) for m in range(203)], math.pi / 4, "1/(2n+1)")
pareil(lambda n: 1 / (2 * (n + 1) + 1), lambda n: 1 / (2 * n + 3), "P01 6a w_{n+1}")
ok(all(abs(4 * float(T[m]) - math.pi) <= 4 / (2 * m + 3) for m in range(203)), "P01 6a |4T_n-π|")
ok(F(4, 2 * 199 + 3) <= F(1, 100) < F(4, 2 * 198 + 3), "P01 6b n=199 premier garanti")
ok((400 - 3) / 2 == 198.5 and len(range(199 + 1)) == 200, "P01 6b 198.5 et 200 termes")
for version in ("guided", "autonomous"):
    for d in ("sol", "sol-en"):
        pi_ = FN["P01", version, d]["approche_pi"]
        ok(all(abs(pi_(m) - 4 * float(T[m])) < 1e-12 for m in range(200)), "P01 6c approche_pi(n)=4T_n")
        ok(round(pi_(199), 5) == 3.13659 and round(math.pi - pi_(199), 3) == 0.005, "P01 6c valeur et écart")

# ── P02 Cesàro ──────────────────────────────────────────────────────────────
moy = lambda u, m: sum(u(k) for k in range(1, m + 1)) / F(m)  # noqa: E731
inv, alt = (lambda k: F(1, k)), (lambda k: F((-1) ** k))
ok([moy(inv, m) for m in range(1, 5)] == [1, F(3, 4), F(11, 18), F(25, 48)], "P02 1a c1..c4")
ok([moy(alt, m) for m in range(1, 5)] == [-1, 0, F(-1, 3), 0], "P02 1b c1..c4")
ok(all(moy(alt, m) == (0 if m % 2 == 0 else F(-1, m)) for m in range(1, 100)), "P02 1b c_n selon la parité")
ok(all(-F(1, m) <= moy(alt, m) <= 0 for m in range(1, 100)), "P02 1b encadrement")
ok(next(m for m in range(1, 999) if F(1, m) < F(1, 100)) == 101, "P02 2a rang 101")
ok(next(m for m in range(1, 999) if F(1, m) < F(1, 200)) == 201, "P02 2a rang 201")
ok(abs(3 + (-5) + 1) == 1 and abs(3) + abs(-5) + abs(1) == 9, "P02 2b")
# 3b sur une suite de limite 0 qui change de signe : u_n = 5(-1)^n/n, ε = 1/10, N = 100
osc = lambda k: F(5 * (-1) ** k, k)  # noqa: E731
eps, N = F(1, 10), 100
ok(all(abs(osc(k)) < eps / 2 for k in range(N + 1, 600)), "P02 3a rang N")
Aa = sum(abs(osc(k)) for k in range(1, N + 1))
for m in (101, 150, 400, 900):
    cm = abs(moy(osc, m))
    ok(cm <= Aa / m + F(m - N, m) * eps / 2 <= Aa / m + eps / 2, "P02 3b deux majorations")
ok(all(abs(moy(osc, m)) < eps for m in (int(2 * Aa / eps) + 1, 900)), "P02 3c conclusion")
us = [F(3), F(-2), F(5, 3), F(1, 7), F(9), F(-4, 5), F(0)]
pareil(lambda t: sum(u - t for u in us) / 7, lambda t: sum(us) / 7 - t, "P02 4 moyenne décalée", PTSR)
xs = [F(k * k + 3, k + 2) for k in range(30)]
ok(all(sum(xs[k] - xs[k - 1] for k in range(1, m + 1)) == xs[m] - xs[0] for m in range(1, 30)), "P02 5a télescopage")
ok(all((xs[m] - xs[0]) / m + xs[0] / m == xs[m] / m for m in range(1, 30)), "P02 5b décomposition")
suiv = lambda y: y / (1 + y + y**2)  # noqa: E731
pareil(lambda y: 1 / suiv(y) - 1 / y, lambda y: 1 + y, "P02 6c")
pareil(lambda t: t * (1 + t + t**2) - t, lambda t: t**2 * (1 + t), "P02 6b factorisation, donc L=0", PTSR)
Y = [Decimal(1)]
for _ in range(1000):
    Y.append(Y[-1] / (1 + Y[-1] + Y[-1] ** 2))
ok(all(0 < Y[m + 1] < Y[m] for m in range(1000)), "P02 6a positive et décroissante")
for d in ("sol", "sol-en"):
    produit = FN["P02", "guided", d]["produit"]
    ok([round(produit(m), 3) for m in (10, 100, 1000)] == [0.746, 0.948, 0.992], "P02 6e valeurs")
    ok(all(abs(produit(m) - float(m * Y[m])) < 1e-9 for m in (1, 10, 100, 1000)), "P02 6e = n·y_n")
ok(abs(produit(10**6) - 1) < 2e-5, "P02 6d limite 1")

# ── P03 suite logistique ────────────────────────────────────────────────────
pareil(lambda t: (t - F(1, 2)) ** 2, lambda t: F(1, 4) - t * (1 - t), "P03 1a", PTSR)
pareil(lambda t: t**2 - t + F(1, 4), lambda t: F(1, 4) - t * (1 - t), "P03 1a étape", PTSR)


def suite(r_, u_, m):
    L = [u_]
    for _ in range(m):
        L.append(r_ * L[-1] * (1 - L[-1]))
    return L


getcontext().prec = 80
for i in range(0, 41):
    r_ = Decimal(i) / 10
    for j in range(0, 11):
        L = suite(r_, Decimal(j) / 10, 25)
        assert all(0 <= t <= 1 for t in L), "P03 1b"
        assert i >= 10 or all(t <= r_**m * L[0] + Decimal("1e-70") for m, t in enumerate(L) if m or i), "P03 1c"
ok(True, "P03 1b termes dans [0;1], 1c u_n ≤ r^n u_0 (41 × 11 cas)")
ok(all(r * c * (1 - c) - c == c * (r - 1 - r * c) for r in PTS for c in PTSR), "P03 1d factorisation")
ok(all(r * c * (1 - c) == c for r in PTS for c in (0, 1 - 1 / r)), "P03 1d points fixes")
ok(all((1 - 1 / r >= 0) == (r >= 1) for r in PTS), "P03 1d positif seulement si r ≥ 1")
ok(1 - 1 / F(5, 2) == F(3, 5), "P03 2 point fixe 0.6")
for d in ("sol", "sol-en"):
    logi = FN["P03", "guided", d]["logistique"]
    ok(len(logi(2.5, 0.3, 107)) == 108 and len(logi(2.5, 0.3, 107)[100:]) == 8, "P03 2 rangs 100 à 107")
    ok(all(abs(t - 0.6) < 1e-6 for t in logi(2.5, 0.3, 107)[100:]), "P03 2 r=2.5")
    ok([round(t, 4) for t in logi(3.2, 0.3, 107)[100:]] == [0.7995, 0.5130] * 4, "P03 2 r=3.2")
    ok([round(t, 4) for t in logi(3.5, 0.3, 107)[100:]] == [0.3828, 0.8269, 0.5009, 0.8750] * 2, "P03 2 r=3.5")
    v = logi(3.9, 0.3, 107)[100:]
    ok(min(abs(a - b) for i, a in enumerate(v) for b in v[:i]) > 1e-3, "P03 2 r=3.9 aucune valeur ne revient")
    pe = FN["P03", "guided", d]["premier_ecart"]
    ok([pe(1e-6), pe(1e-9), pe(1e-12)] == [18, 28, 37], "P03 5 rangs 18, 28, 37")
    m, a, b = FN["P03", "guided", d]["deux_ecritures"]()
    ok((m, round(a, 4), round(b, 4)) == (52, 0.1202, 0.0035), "P03 6a rang 52")
rac = Decimal("0.84").sqrt()
al, be = (Decimal("4.2") - rac) / Decimal("6.4"), (Decimal("4.2") + rac) / Decimal("6.4")
SOM, PRO = Decimal(21) / 16, Decimal(105) / 256
proche(al + be, SOM, "P03 3a somme")
proche(al * be, PRO, "P03 3a produit")
ok(F(42, 10) ** 2 == F(1764, 100) and F(64, 10) ** 2 == F(4096, 100) and F(1680, 4096) == F(105, 256), "P03 3a étapes")
proche(al**2, SOM * al - PRO, "P03 3b")
proche(al * (1 - al), -Decimal(5) / 16 * al + PRO, "P03 3c étape")
ok(F(16, 5) == F(32, 10) and F(16, 5) * F(105, 256) == F(21, 16) and F(16, 5) * F(5, 16) == 1, "P03 3c 3.2=16/5")
proche(Decimal("3.2") * al * (1 - al), be, "P03 3c f(α)=β")
proche(Decimal("3.2") * be * (1 - be), al, "P03 3c f(β)=α (admis)")
ok(round(float(al), 4) == 0.5130 and round(float(be), 4) == 0.7995, "P03 3c valeurs approchées")
racine3 = math.sqrt(3) / 2
ok(math.isclose(math.sin(math.pi / 3), racine3), "P03 4a membre de gauche")
ok(math.isclose(2 * math.sin(math.pi / 6) * math.cos(math.pi / 6), racine3), "P03 4a membre de droite")
# Angle t de cosinus 3/5 et de sinus 4/5 : cos(kt) + i sin(kt) = ((3+4i)/5)^k, en fractions exactes
CS = [(F(1), F(0))]
for _ in range(256):
    co, si = CS[-1]
    CS.append((co * F(3, 5) - si * F(4, 5), co * F(4, 5) + si * F(3, 5)))
ok(all(CS[2 * k][1] == 2 * CS[k][1] * CS[k][0] for k in range(129)), "P03 4 formule admise")
ok(all(4 * CS[k][1] ** 2 * (1 - CS[k][1] ** 2) == CS[2 * k][1] ** 2 for k in range(129)), "P03 4b")
L = suite(4, F(16, 25), 8)
ok(all(L[m] == CS[2**m][1] ** 2 for m in range(9)), "P03 4c u_n = sin²(2^n t)")
ok(2**19 == 524288 < 10**6 < 2**20 == 1048576, "P03 4d n=20")
ok(2**29 == 536870912 < 10**9 < 2**30 == 1073741824, "P03 4d n=30")
ok(2**10 == 1024, "P03 5 2^10")
ref = suite(Decimal(4), Decimal("0.3"), 60)
for h, attendu in (("1e-6", 18), ("1e-9", 28), ("1e-12", 37)):
    autre = suite(Decimal(4), Decimal("0.3") + Decimal(h), 60)
    ok(next(m for m in range(61) if abs(ref[m] - autre[m]) > Decimal("0.1")) == attendu, "P03 5 en calcul exact")
ok(round(float(ref[52]), 4) == 0.2887, "P03 6a u_52 avec 80 chiffres")
a1, b1 = suite(4, 0.3, 3), [0.3]
for _ in range(3):
    b1.append(4 * b1[-1] - 4 * b1[-1] * b1[-1])
ok(0 < max(abs(i - j) for i, j in zip(a1, b1)) < 1e-15, "P03 6a premier écart ~1e-16")

# ── P04 Cantor ──────────────────────────────────────────────────────────────
pairs = [2 * m - 2 for m in range(1, 50)]
ok(pairs[:4] == [0, 2, 4, 6] and all(pairs[k] == 2 * k for k in range(49)), "P04 déf. pairs, numéro de 2k = k+1")
rel = [None, 0]
for k in range(1, 300):
    rel += [k, -k]
ok(rel[1:8] == [0, 1, -1, 2, -2, 3, -3], "P04 1 début")
ok(rel.index(100) == 200 and rel.index(-100) == 201, "P04 1a")
ok(all(rel[2 * k] == k for k in range(1, 300)) and all(rel[2 * k + 1] == -k for k in range(300)), "P04 1b")
frac = [None] + [(i, t - i) for t in range(2, 60) for i in range(1, t)]
ok(frac[1:7] == [(1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (3, 1)], "P04 2 début")
ok(frac[7:11] == [(1, 4), (2, 3), (3, 2), (4, 1)], "P04 2a")
ok(all(sum(1 for f in frac[1:] if sum(f) == t) == t - 1 for t in range(2, 60)), "P04 2b")
ok(all((i + j - 1) * (i + j - 2) // 2 + i == m for m, (i, j) in enumerate(frac[1:], 1)), "P04 2c")
ok(all(sum(range(1, t - 1)) == (t - 2) * (t - 1) // 2 for t in range(2, 60)), "P04 2c somme")
ok(frac.index((3, 4)) == 18 and frac[50] == (5, 6) and frac[46] == (1, 10) and frac[55] == (10, 1), "P04 2d")


def intervalles(liste):
    a, b, res = F(0), F(1), [(F(0), F(1))]
    for t in liste:
        tiers = (b - a) / 3
        a, b = (a, a + tiers) if not a <= t <= a + tiers else (b - tiers, b)
        res.append((a, b))
    return res


ok(intervalles([F(1, 2), F(1, 5), F(0)])[1:] == [(0, F(1, 3)), (0, F(1, 9)), (F(2, 27), F(1, 9))], "P04 3a")
rat = [F(0)] + [F(i, j) for i, j in frac[1:] if i <= j]
ok(rat[:7] == [0, 1, F(1, 2), F(1, 3), 1, F(1, 4), F(2, 3)], "P04 5a début de la liste")
for liste in (rat[:200], [F(1, 3)] * 5 + [F(k, 7) for k in range(8)], [F(k * k % 101, 101) for k in range(100)]):
    II = intervalles(liste)
    ok(all(b - a == F(1, 3**m) for m, (a, b) in enumerate(II)), "P04 3c longueur 1/3^n")
    ok(all(not II[m + 1][0] <= t <= II[m + 1][1] for m, t in enumerate(liste)), "P04 3b x_{n+1} hors de I_{n+1}")
    ok(all(II[m][0] <= II[m + 1][0] <= II[m + 1][1] <= II[m][1] <= 1 for m in range(len(liste))), "P04 4a")
    ok(all(II[m][0] <= II[-1][0] <= II[m][1] for m in range(len(II))), "P04 4b a_n ≤ a_m ≤ b_n")
alterne = [z for m in range(1, 30) for z in (("z", m), ("y", m))]
ok(all(alterne[2 * m - 2] == ("z", m) and alterne[2 * m - 1] == ("y", m) for m in range(1, 30)), "P04 5b rangs")
for d in ("sol", "sol-en"):  # figure du corrigé : unité 9 pour la longueur 1
    fig = re.search(r"```figure\n(.*?)```", lire(f"{d}/P04-guided.md"), re.S).group(1)
    P = {k: float(v) for k, v in re.findall(r"^ *(\w+) = point\(([\d.]+),", fig, re.M)}
    ok([P["A0"], P["B0"], P["A1"], P["X1"]] == [0, 9, 9 / 3, 9 * 0.5], "P04 figure étape 1")
    ok([P["C0"], P["D0"], P["C1"], P["X2"]] == [0, 9 / 3, 9 / 9, 9 * 0.2], "P04 figure étape 2")
    ok(abs(P["E1"] - 9 * 2 / 27) < 1e-4 and [P["E0"], P["F0"], P["X3"]] == [0, 1, 0], "P04 figure étape 3")

# ── Fichiers de la fiche ────────────────────────────────────────────────────
plan = json.loads(lire("plan.json"))
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["P01", "P02", "P03", "P04"], "plan : P01 à P04")
attendus = {f"{k}-guided.md" for k in cles} | {"P01-autonomous.md"}
for d in ("md", "sol", "en", "sol-en"):
    ok({f.name for f in (ICI / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for fr, en in (("md", "en"), ("sol", "sol-en")):
    for f in attendus:
        a, b = lire(f"{fr}/{f}"), lire(f"{en}/{f}")
        num = lambda t: re.findall(r"^ *(?:\d+|[a-z])\.(?= |$)", t, re.M)  # noqa: E731
        ok(num(a) == num(b), f"{f} même numérotation {fr}/{en}")
        ok(re.findall(r"\$\$.*?\$\$", a) == re.findall(r"\$\$.*?\$\$", b), f"{f} mêmes formules {fr}/{en}")
    for f in attendus:
        ok(num(lire(f"{'md' if fr == 'md' else 'en'}/{f}")) == num(lire(f"{'sol' if fr == 'md' else 'sol-en'}/{f}")),
           f"{f} même numérotation énoncé/corrigé")

print(f"✅ {nb} assertions passées")
