"""Vérification des résultats des corrigés — « Loi binomiale · Pour aller plus loin » (Tle complémentaires).

Chaque résultat est recalculé, puis cherché dans les corrigés français et anglais. Les programmes
des élèves sont extraits des corrigés et exécutés avec une graine fixée.
Usage : <python> -I data/fiches/classiques-tcomp-loi-binomiale/plus-loin/verif/assert_all.py
"""

import contextlib
import io
import random
import re
import textwrap
from fractions import Fraction as Fr
from math import ceil, comb, exp, floor, lgamma, log, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
GUIDE, AUTO = "P01-guided", "P01-autonomous"
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, cle):
    return (DIR / dossier / f"{cle}.md").read_text()


def dit(cles, *extraits, dossiers=("sol", "sol-en")):
    for cle in cles:
        for d in dossiers:
            for e in extraits:
                ok(e in lire(d, cle), f"{d}/{cle} ne contient pas « {e} »")


def proba(n, p, a, b):
    """P(a <= X <= b) pour X de loi B(n ; p), par lgamma."""
    if p in (0, 1):
        return float(a <= n * p <= b)
    lp, lq, c = log(p), log(1 - p), lgamma(n + 1)
    return sum(
        exp(c - lgamma(k + 1) - lgamma(n - k + 1) + k * lp + (n - k) * lq)
        for k in range(max(a, 0), min(b, n) + 1)
    )


def bornes(n, p):
    """Entiers k tels que k/n est à au plus 1/racine(n) de p."""
    return ceil(n * p - sqrt(n)), floor(n * p + sqrt(n))


def exacte(n, p, a, b):
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(a, b + 1))


LES_DEUX = (GUIDE, AUTO)
marge = 1 / sqrt(1000)

# --- Énoncé : exemple et résultat admis -------------------------------------------------------
ok(1 / sqrt(1600) == 0.025, "marge de l'exemple")
ok((Fr(3, 10) - Fr(1, 40), Fr(3, 10) + Fr(1, 40)) == (Fr(275, 1000), Fr(325, 1000)), "exemple")
dit(LES_DEUX, r"$[0.275\,;0.325]$", dossiers=("md", "en"))

# n = 1 000 : grille de p au millième, et p juste avant / juste après chaque saut des bornes.
grille = [i / 1000 for i in range(1001)]
for k in range(1001):
    for saut in (k / 1000 - marge, k / 1000 + marge):
        grille += [p for p in (saut - 1e-9, saut + 1e-9) if 0 < p < 1]
minimum = min((proba(1000, p, *bornes(1000, p)), p) for p in grille)
ok(minimum[0] >= 0.95, f"résultat admis, n = 1 000 : {minimum}")
# Quelques n plus grands, avec p près de 0.5 (cas le moins favorable) et ailleurs.
for n in (1001, 1023, 1024, 1025, 1100, 1300, 1600, 2000, 2501, 4000, 10000):
    for p in (0.1, 0.3, 0.45, 0.48, 0.495, 0.499, 0.5, 0.501, 0.505, 0.52, 0.55):
        ok(proba(n, p, *bornes(n, p)) >= 0.95, f"résultat admis, n = {n}, p = {p}")
for n in range(1000, 2000):
    ok(proba(n, 0.5, *bornes(n, 0.5)) >= 0.95, f"résultat admis, n = {n}, p = 0.5")

# --- 1. Un cas où l'on connaît p --------------------------------------------------------------
ok(round(marge, 4) == 0.0316, "marge")
ok(round(0.5 - marge, 4) == 0.4684 and round(0.5 + marge, 4) == 0.5316, "bornes de F")
ok(bornes(1000, 0.5) == (469, 531), "469 et 531")
ok(round(float(exacte(1000, Fr(1, 2), 469, 531)), 3) == 0.954, "P(469 <= X <= 531)")
dit([GUIDE], r"0.4684\leqslant F\leqslant0.5316", r"468.4\leqslant X\leqslant531.6", r"\approx 0.954")
for i in range(101):
    p = Fr(i, 100)
    ok(Fr(1, 4) - p * (1 - p) == (p - Fr(1, 2)) ** 2, "identité 1/4 - p(1 - p)")
    ok(4 * 1000 * p * (1 - p) <= 1000, "(2 sigma)² <= n")

# --- 2. Retourner l'inégalité -------------------------------------------------------------------
for i in range(41):
    for j in range(41):
        F, p, m = Fr(i, 40), Fr(j, 40), Fr(1, 32)
        ok((p - m <= F <= p + m) == (F - m <= p <= F + m), "équivalence")

# --- 3. Le sondage ------------------------------------------------------------------------------
ok(round(0.52 - marge, 4) == 0.4884 and round(0.52 + marge, 4) == 0.5516, "bornes à 0.0001")
ok(round(0.52 - marge, 3) == 0.488 and round(0.52 + marge, 3) == 0.552, "bornes à 0.001")
ok(0.52 - marge < 0.49 < 0.5, "l'intervalle contient 0.49")
dit(LES_DEUX, r"$[0.488\,;0.552]$", r"n>2\,500", r"$2\,501$")
# 0.52 - 1/racine(n) > 0.5 <=> n > (1/0.02)²
ok(Fr(1) / Fr(2, 100) == 50 and 50**2 == 2500, "seuil exact")
ok(min(n for n in range(1, 5000) if n * Fr(2, 100) ** 2 > 1) == 2501, "plus petit n")
ok(all(abs(1 / sqrt(4 * n) - 1 / sqrt(n) / 2) < 1e-15 for n in range(1000, 1100)), "marge / 2")
ok(1 / sqrt(10000) == 0.01, "marge d'un point")
dit([GUIDE], r"$10\,000$")
ok(round(marge / 0.01) == 3, "marge environ 3 fois plus petite")

# --- 4. Voir les 95 % ---------------------------------------------------------------------------
ok(bornes(1000, 0.52) == (489, 551), "489 et 551")
ok(round(float(exacte(1000, Fr(52, 100), 489, 551)), 3) == 0.954, "P(489 <= X <= 551)")
dit([GUIDE], r"P(489\leqslant X\leqslant551)", "~0.954~")
programmes = {}
for d, enonce in (("sol", "md"), ("sol-en", "en")):
    code = re.findall(r"```python\n(.*?)```", lire(d, GUIDE), re.S)
    trous = re.findall(r"```python\n(.*?)```", lire(enonce, GUIDE), re.S)
    ok(len(code) == len(trous) == 1, "un programme par version guidée")
    ok("compte" in code[0] if d == "sol" else "count" in code[0], "nom du compteur")
    motif = re.escape(textwrap.dedent(trous[0]).strip()).replace(re.escape("........."), "(.+)")
    ok(re.fullmatch(motif, textwrap.dedent(code[0]).strip()), "le corrigé complète l'énoncé")
    random.seed(2026)
    sortie = io.StringIO()
    espace = {}
    with contextlib.redirect_stdout(sortie):
        exec(textwrap.dedent(code[0]), espace)
    programmes[d] = (float(sortie.getvalue()), espace)
ok(programmes["sol"][0] == programmes["sol-en"][0], "même programme en français et en anglais")
ok(abs(programmes["sol"][0] - 0.954) < 0.025, f"affichage : {programmes['sol'][0]}")

moyenne_r = sum(k * comb(20, k) * Fr(1, 20) ** k * Fr(19, 20) ** (20 - k) for k in range(21))
ok(moyenne_r == 1, "E(R)")
ok(round(float(1 - Fr(19, 20) ** 20), 2) == 0.64, "P(R >= 1)")
dit(LES_DEUX, r"E(R)=20\times0.05=1", r"\approx 0.64")

# Figure : 20 sondages simulés par la fonction de l'élève, graine 29 ; un seul intervalle manque p.
random.seed(29)
freq = [programmes["sol"][1]["sondage"](1000, 0.52) for _ in range(20)]
manques = [i for i, f in enumerate(freq) if not f - marge <= 0.52 <= f + marge]
ok(manques == [12], "seul le treizième sondage manque p")
ok(freq[12] + marge < 0.52, "il s'arrête à gauche de p")
for cle in LES_DEUX:
    for d in ("sol", "sol-en"):
        segments = re.findall(
            r"segment\(point\(([\d.]+), ([\d.]+), visible=faux\), point\(([\d.]+), ([\d.]+), "
            r'visible=faux\), couleur="(bleu|orange)"',
            lire(d, cle),
        )
        ok(len(segments) == 20, "20 segments")
        for i, (a, y, b, z, couleur) in enumerate(segments):
            ok(y == z, "segment horizontal")
            ok(abs(float(a) - 100 * (freq[i] - marge)) < 0.006, "borne gauche")
            ok(abs(float(b) - 100 * (freq[i] + marge)) < 0.006, "borne droite")
            ok((float(a) <= 52 <= float(b)) == (couleur == "bleu"), "couleur du segment")

# --- 5. Une marge plus juste --------------------------------------------------------------------
m52 = 1.96 * sqrt(0.52 * 0.48 / 1000)
m03 = 1.96 * sqrt(0.03 * 0.97 / 1000)
ok(f"{m52:.4f}" == "0.0310" and m52 < marge, "nouvelle marge, f = 0.52")
ok(f"{m03:.4f}" == "0.0106", "nouvelle marge, f = 0.03")
ok(round(0.03 - marge, 3) == -0.002 and round(0.03 + marge, 3) == 0.062, "intervalle absurde")
ok(round(0.03 - m03, 3) == 0.019 and round(0.03 + m03, 3) == 0.041, "intervalle plus juste")
ok(round(marge / m03) == 3, "trois fois plus étroit")
ok(Fr(52, 100) * Fr(48, 100) == Fr(2496, 10000), "0.52 x 0.48")
ok(Fr(3, 100) * Fr(97, 100) == Fr(291, 10000), "0.03 x 0.97")
ok(abs(1.96 * sqrt(1 / 4) - 0.98) < 1e-12, "0.98")
dit([GUIDE], r"\approx0.0310")
dit(LES_DEUX, r"$[-0.002\,;0.062]$", r"\approx0.0106", r"$[0.019\,;0.041]$", "~0.2496~", "~0.0291~", "0.98")
# « Niveau d'environ 95 % » : probabilité réelle que l'intervalle contienne p.
for p, mini in ((0.52, 0.94), (0.03, 0.93)):
    reelle = sum(
        proba(1000, p, k, k)
        for k in range(1001)
        if abs(k / 1000 - p) <= 1.96 * sqrt(k / 1000 * (1 - k / 1000) / 1000)
    )
    ok(mini <= reelle <= 0.96, f"niveau réel pour p = {p} : {reelle}")

# --- 6. Le million de volontaires ---------------------------------------------------------------
ok(1 / sqrt(10**6) == 0.001, "marge du million")
dit(LES_DEUX, "=0.001$")

# --- Français et anglais : mêmes formules, dans le même ordre -----------------------------------
for fr, en in (("md", "en"), ("sol", "sol-en")):
    for cle in LES_DEUX:
        textes = [re.sub(r"```.*?```", "", lire(d, cle), flags=re.S) for d in (fr, en)]
        formules = [sorted(re.findall(r"\$\$.*?\$\$|\$.*?\$|~.*?~", t, re.S)) for t in textes]
        ok(formules[0] == formules[1], f"formules différentes : {fr}/{cle} et {en}/{cle}")

print(f"OK : {n_ok} assertions ; minimum du résultat admis pour n = 1 000 : {minimum[0]:.4f} (p = {minimum[1]:.4f}) ; programme : {programmes['sol'][0]}")
