"""Vérification des résultats — « Probabilités conditionnelles · Pour aller plus loin » (Seconde).

Chaque résultat des corrigés est recalculé (Fraction) ET cherché dans sol/ et sol-en/. Les arbres et les tableaux
sont relus dans les .md, les programmes sont extraits puis exécutés.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import contextlib
import io
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(d, cle, v):
    return (ICI / d / f"{cle}-{v}.md").read_text(encoding="utf8")


def corrige(cle, *textes, v=VERSIONS, dossiers=("sol", "sol-en")):
    for t in textes:
        for d in dossiers:
            for x in v:
                ok(t in lire(d, cle, x), f"{d}/{cle}-{x} : « {t} » absent")


def enonce(cle, *textes, v=VERSIONS):
    corrige(cle, *textes, v=v, dossiers=("md", "en"))


G, AU = ("guided",), ("autonomous",)

# --- P01 : le dé
DE = range(1, 7)
prob = lambda e: F(sum(1 for i in DE if e(i)), 6)
A, B, C = (lambda i: i % 2 == 0), (lambda i: i >= 5), (lambda i: i >= 4)
ok(prob(A) == F(1, 2) and prob(B) == F(1, 3), "P(A), P(B)")
ok(prob(lambda i: A(i) and B(i)) == F(1, 6) == prob(A) * prob(B), "A et B indépendants")
ok(prob(lambda i: A(i) and B(i)) / prob(A) == F(1, 3), "P_A(B)")
enonce("P01", r"$P(A\cap B)=\dfrac{1}{6}$", r"$P_A(B)=\dfrac{1}{3}$")
ok(prob(C) == F(1, 2) and prob(lambda i: A(i) and C(i)) == F(1, 3), "P(C), P(A et C)")
ok(prob(A) * prob(C) == F(1, 4) != F(1, 3), "A et C non indépendants")
ok(prob(lambda i: A(i) and C(i)) / prob(A) == F(2, 3), "P_A(C)")
corrige("P01", r"\dfrac{1}{3}\neq\dfrac{1}{4}", r"\dfrac{2}{3}")

# --- P01 : les tests
N, pm, se, sp = 10000, F(1, 100), F(9, 10), F(9, 10)
m, s = N * pm, N * (1 - pm)
ok((m, s) == (100, 9900) and s / m == 99, "malades, non malades")
m1, s1 = m * se, s * (1 - sp)
ok((m1, s1, m1 + s1) == (90, 990, 1080), "un test positif")
ok((m - m1, s - s1, N - m1 - s1) == (10, 8910, 8920), "un test négatif")
corrige("P01", "| $M$ | $90$ | $10$ | $100$ |", r"| $\overline{M}$ | $990$ | $8910$ | $9900$ |", "| $1080$ | $8920$ | $10000$ |")
ok(m1 / (m1 + s1) == F(1, 12) and round(1 / 12, 3) == 0.083, "P_T1(M)")
corrige("P01", r"\dfrac{1}{12}", "0.083")
m2, s2 = m1 * se, s1 * (1 - sp)
ok((m2, s2) == (81, 99) and m2 / (m2 + s2) == F(9, 20) == F(45, 100), "deux tests")
corrige("P01", r"\dfrac{81}{180}=\dfrac{9}{20}")
m3, s3 = m2 * se, s2 * (1 - sp)
ok((m3, s3) == (F(729, 10), F(99, 10)), "effectifs, trois tests")
ok(m3 / (m3 + s3) == F(729, 828) == F(81, 92) and f"{81 / 92:.3f}" == "0.880", "trois tests")
corrige("P01", "72.9", "9.9", r"\dfrac{729}{828}", r"\dfrac{81}{92}", r"0.880")
ok(50 * se == 45 and 50 * (1 - sp) == 5, "exemples de l'énoncé")
enonce("P01", r"50\times0.9=45", r"50\times0.1=5")
pt1 = (m1 + s1) / N
pt12 = pm * se * se + (1 - pm) * (1 - sp) ** 2
ok(pt1 == F(108, 1000), "P(T1)")
ok(pm * se**2 == F(81, 10000) and (1 - pm) * (1 - sp) ** 2 == F(99, 10000) and pt12 == F(18, 1000), "P(T1 et T2)")
ok(pt12 / pt1 == F(1, 6) == (m2 + s2) / (m1 + s1) != pt1 and round(1 / 6, 3) == 0.167, "P_T1(T2)")
corrige("P01", "0.108", r"\dfrac{180}{1080}=\dfrac{1}{6}\approx0.167")
corrige("P01", "0.0081+0.0099", r"\dfrac{0.018}{0.108}=\dfrac{1}{6}", v=G)
ok(m - m2 == 19 and m * (1 - se) ** 2 == 1, "malades manqués")
ok(s * sp**2 == 8019 == (s - s1) * sp and s - 8019 == 1881 == s * F(19, 100), "faux positifs")
corrige("P01", "100-81=19", "9900-8019=1881")
corrige("P01", "$19$ | $99$ |", "$1$ | $1881$ |")

# --- Arbres : somme 1 à chaque nœud, probabilités du modèle
nb_arbres = 0
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        for bloc in re.findall(r"```probtree\n(.*?)```", lire(d, "P01", v), re.S):
            nb_arbres += 1
            chemin, total = [], 0
            sommes = {}
            for ligne in textwrap.dedent(bloc).splitlines():
                n = (len(ligne) - len(ligne.lstrip())) // 2
                nom, p = ligne.strip().rsplit(":", 1)
                chemin = chemin[:n] + [(nom, F(p))]
                cle = tuple(x for x, _ in chemin[:n])
                sommes[cle] = sommes.get(cle, 0) + F(p)
                if n:
                    attendu = se if chemin[0][0] == "M" else 1 - sp
                    ok(F(p) == (1 - attendu if "overline" in nom else attendu), f"arbre {d} {v} {ligne}")
                if n == 2 and "overline" not in nom + chemin[1][0]:
                    total += chemin[0][1] * chemin[1][1] * chemin[2][1]
            ok(len(sommes) == 7 and all(x == 1 for x in sommes.values()), f"arbre {d} {v}")
            ok(total == pt12, f"arbre {d} {v} : T1 et T2")
ok(nb_arbres == 4, "quatre arbres lus")

# --- P02 : l'exemple de la pluie
cote = lambda p: p / (1 - p)
retour = lambda c: c / (1 + c)
c0 = cote(F(20, 100))
ok(c0 == F(1, 4) == F(20, 80) and retour(c0) == F(1, 5), "cote de la pluie")
ok(20 * F(9, 10) == 18 and 80 * F(3, 10) == 24 and 18 + 2 == 20 and 24 + 56 == 80, "tableau de la pluie")
ok(c0 * F(9, 10) / F(3, 10) == F(3, 4) == F(18, 24), "nuages")
ok(retour(F(3, 4)) == F(3, 7) == F(18, 42) and round(3 / 7, 3) == 0.429, "p après nuages")
ok(F(3, 4) * 2 == F(3, 2) == (18 * F(1, 2)) / (24 * F(1, 4)) and F(50, 25) == 2, "vent")
enonce("P02", r"\dfrac{18}{24}=\dfrac{3}{4}", r"\dfrac{3}{7}\approx0.429", r"\dfrac{9}{6}=\dfrac{3}{2}")

# --- P02 : les mots
MOTS = {}
for d, noms in (("md", ("gratuit", "urgent", "cliquez", "réunion")), ("en", ("free", "urgent", "click", "meeting"))):
    for v in VERSIONS:
        for nom, ref in zip(noms, ("g", "u", "k", "r")):
            x, y = re.search(rf"^\| {nom} \| \$([\d.]+)\$ \| \$([\d.]+)\$ \|$", lire(d, "P02", v), re.M).groups()
            ok(MOTS.setdefault(ref, (F(x), F(y))) == (F(x), F(y)), f"fréquences de {nom}")
fact = {k: x / y for k, (x, y) in MOTS.items()}
ok(fact == {"g": 10, "u": 5, "k": 4, "r": F(1, 10)}, "facteurs")
c = F(400, 600)
ok(c == F(2, 3), "cote de départ")
gs, gu = 400 * MOTS["g"][0], 600 * MOTS["g"][1]
ok((gs, gu, 400 - gs, 600 - gu, gs + gu, 1000 - gs - gu) == (200, 30, 200, 570, 230, 770), "tableau")
corrige("P02", "| $S$ | $200$ | $200$ | $400$ |", r"| $\overline{S}$ | $30$ | $570$ | $600$ |", "| $230$ | $770$ | $1000$ |", v=G)
cg = c * fact["g"]
ok(cg == F(20, 3) == gs / gu and retour(cg) == F(20, 23) == gs / (gs + gu) and round(20 / 23, 3) == 0.870, "gratuit")
corrige("P02", r"\dfrac{200}{230}=\dfrac{20}{23}", "0.870")
cu = cg * fact["u"]
us, uu = gs * MOTS["u"][0], gu * MOTS["u"][1]
ok(cu == F(100, 3) and retour(cu) == F(100, 103) and round(100 / 103, 3) == 0.971, "gratuit, urgent")
ok((us, uu) == (60, F(18, 10)) and us / (us + uu) == F(600, 618) == F(100, 103), "effectifs, deux mots")
corrige("P02", r"\dfrac{60}{60+1.8}=\dfrac{600}{618}=\dfrac{100}{103}", "0.971")
cr = cu * fact["r"]
ok(cr == F(10, 3) and retour(cr) == F(10, 13) and round(10 / 13, 3) == 0.769, "réunion")
ok(c * fact["r"] * fact["u"] * fact["g"] == cr, "ordre des mots")
corrige("P02", r"\dfrac{10}{13}\approx0.769")
ok(retour(F(99)) == F(99, 100), "seuil atteint")
ok(all((retour(F(k, 10)) >= F(99, 100)) == (F(k, 10) >= 99) for k in range(0, 3000)), "seuil équivalent")
ok(cu < 99 and f"{float(cu):.1f}" == "33.3", "pas de corbeille")
ck = cu * fact["k"]
ok(ck == F(400, 3) and ck >= 99 and f"{float(ck):.1f}" == "133.3", "corbeille")
ok(retour(ck) == F(400, 403) and round(400 / 403, 3) == 0.993, "p, trois mots")
corrige("P02", r"\dfrac{400}{403}\approx0.993", r"\dfrac{400}{3}\approx133.3", r"\dfrac{100}{3}\approx33.3")

# règle de mise à jour, démontrée dans le corrigé : contrôle sur une grille de valeurs exactes
for a in range(1, 10):
    for x in range(0, 11):
        for y in range(1, 11):
            pa, pb, pc = F(a, 10), F(x, 10), F(y, 10)
            tot = pa * pb + (1 - pa) * pc
            q = pa * pb / tot
            assert q / (1 - q) == cote(pa) * pb / pc and retour(cote(pa)) == pa
ok(True, "règle sur 990 cas")

# limites
cc = c * 10 * 10
ok(cc == F(200, 3) and retour(cc) == F(200, 203) and round(200 / 203, 3) == 0.985, "cadeau compté deux fois")
corrige("P02", r"\dfrac{200}{203}\approx0.985")
ok(F(30, 600) == F(5, 100) and ck * 0 == 0, "facteur nul")
f2 = F(1, 402) / F(31, 602)
ok(f2 == F(602, 402 * 31) == F(301, 6231) and round(float(f2), 4) == 0.0483, "facteur corrigé")
cf = ck * f2
ok(round(float(cf), 2) == 6.44 and round(float(retour(cf)), 2) == 0.87 == round(6.44 / 7.44, 2), "facture")
corrige("P02", r"\dfrac{301}{6231}", "0.0483", r"\approx6.44", r"\dfrac{6.44}{7.44}\approx0.87")

# --- Programmes : extraits des corrigés, exécutés ; l'énoncé guidé a les mêmes lignes hors trous
for d, e in (("sol", "md"), ("sol-en", "en")):
    for v in VERSIONS:
        (code,) = re.findall(r"```python\n(.*?)```", lire(d, "P02", v), re.S)
        code = textwrap.dedent(code)
        sortie, env = io.StringIO(), {}
        with contextlib.redirect_stdout(sortie):
            exec(code, env)
        lignes = [tuple(map(float, x.split())) for x in sortie.getvalue().splitlines()]
        ok([round(x, 2) for x in lignes[0]] == [33.33, 0.97] and round(lignes[0][1], 3) == 0.971, f"sortie {d} {v}")
        maj = "cote_apres" if d == "sol" else "new_odds"
        fin = env[maj](lignes[0][0], 0.2, 0.05)
        ok(round(fin, 2) == 133.33 and round(env["proba"](fin), 3) == 0.993, f"cliquez {d} {v}")
        if v == "guided":
            ok(f"`c = {maj}(c, 0.2, 0.05)`" in lire(d, "P02", v), f"ligne ajoutée {d}")
            (trou,) = re.findall(r"```python\n(.*?)```", lire(e, "P02", v), re.S)
            trou = textwrap.dedent(trou).splitlines()
            ok(len(trou) == len(code.splitlines()), f"programme {e}")
            ok(sum("....." in x for x in trou) == 2, f"deux trous {e}")
            ok(all("....." in x or x == y for x, y in zip(trou, code.splitlines())), f"mêmes lignes {e}")
        else:
            ok(len(lignes) == 2 and round(lignes[1][0], 2) == 133.33 and round(lignes[1][1], 3) == 0.993, f"2e ligne {d}")
corrige("P02", "~33.33~", "~0.971~", "~133.33~", "~0.993~")

print(f"✅ {nb} assertions vérifiées")
