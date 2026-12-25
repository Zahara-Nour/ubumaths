"""Vérification des résultats des corrigés — « Suites · Grands classiques » (Tle maths complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés (les énoncés n'en donnent aucun).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-suites/classiques/verif/assert_all.py
"""

import contextlib
import io
import itertools
import json
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def pres(valeur, ecrit, label):
    """`ecrit` (texte) est l'arrondi de `valeur` au nombre de décimales écrites."""
    d = len(ecrit.split(".")[1]) if "." in ecrit else 0
    ok(abs(F(valeur) - F(ecrit)) <= F(1, 2 * 10**d), f"{label} : {float(valeur)} contre {ecrit}")


ESSAIS = [F(p, d) for p in (2, 3, 5, 7, 11) for d in (1, 9)]


def nul(f, label):
    """f est nulle sur plus de valeurs d'essai que son degré : l'identité est prouvée."""
    ok(all(f(*xs) == 0 for xs in itertools.product(ESSAIS, repeat=f.__code__.co_argcount)), label)


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def lancer(code):
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


# ── Fichiers : au complet, même numérotation, mêmes programmes, mêmes nombres ─
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C03", "C02", "C04"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
MOTS_INTERDITS = r"raisonnement par récurrence|hérédité|induction|inductive|logarithm|\\ln|convergence monotone"


def nombres(texte):
    """Nombres du texte hors blocs de code, triés (l'ordre des mots change d'une langue à l'autre)."""
    texte = re.sub(r"^[ ]*```python.*?^[ ]*```|^[ ]*description:.*?$", "", texte, flags=re.S | re.M)
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(r"^(\d\.|   [a-d]\.)", lire(d, nom), re.M) for d in DOSSIERS]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    ok(programmes("sol", nom) == programmes("sol-en", nom) != [], f"{nom} : programmes FR = EN")
    ok(programmes("md", nom) == programmes("en", nom) == [], f"{nom} : pas de programme dans l'énoncé")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        ok(nombres(lire(a, nom)) == nombres(lire(b, nom)), f"{nom} : mêmes nombres dans {a} et {b}")
    for d in DOSSIERS:
        ok(not re.search(MOTS_INTERDITS, lire(d, nom), re.I), f"{d}/{nom} : outil hors programme")
        existants, courant = set(), ""
        for x in numeros[0]:
            if x[0] != " ":
                courant = x[0]
                existants.add((courant, ""))
            else:
                existants.add((courant, x.strip()[0]))
        for q, s in re.findall(r"question (\d)\)(?: ([a-d])\))?", lire(d, nom)):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")


def suite(f, u0, rang):
    termes = [F(u0)]
    for _ in range(rang):
        termes.append(f(termes[-1]))
    return termes


# ── C01 toile d'araignée ────────────────────────────────────────────────────
nul(lambda p: 120 - 5 * (-F("0.8") * p + F("21.6")) - (4 * p + 12), "C01 demande = offre")
nul(lambda p: (108 - 4 * p) / 5 - (-F("0.8") * p + F("21.6")), "C01 forme isolée")
p = suite(lambda x: -F("0.8") * x + F("21.6"), 2, 60)
ok(p[1:5] == [20, F("5.6"), F("17.12"), F("7.904")], "C01 p_1 à p_4")
ok(p[1] > p[0] and p[2] < p[1], "C01 ni croissante ni décroissante")
c = F("21.6") / F("1.8")
ok(c == 12 and -F("0.8") * c + F("21.6") == c, "C01 équilibre 12")
ok(120 - 5 * 12 == 4 * 12 + 12 == 60, "C01 60 milliers de caisses")
nul(lambda x: -F("0.8") * x + F("21.6") - 12 + F("0.8") * (x - 12), "C01 v géométrique")
ok(F("21.6") - 12 == F("9.6") == F("0.8") * 12 and p[0] - 12 == -10, "C01 9.6 et v_0")
ok(all(p[k] == 12 - 10 * F("-0.8") ** k for k in range(61)), "C01 formule")
ok(all(p[k] - 12 == (-1 if k % 2 == 0 else 1) * 10 * F("0.8") ** k for k in range(61)), "C01 parité")
ok(all(abs(p[k] - 12) <= 10 * F("0.8") ** k for k in range(61)), "C01 encadrement")
ecarts = [abs(x - 12) for x in p]
ok(next(k for k in range(61) if ecarts[k] <= F("0.1")) == 21, "C01 premier rang 21 (exact)")
ok(all(ecarts[k + 1] < ecarts[k] for k in range(60)), "C01 écart décroissant")
pres(ecarts[20], "0.115", "C01 écart n=20")
pres(ecarts[21], "0.092", "C01 écart n=21")
nul(lambda x: 120 - 5 * (-F("1.2") * x + F("26.4")) - (6 * x - 12), "C01 offre 6p-12")
q = suite(lambda x: -F("1.2") * x + F("26.4"), 11, 60)
ok(F("26.4") / F("2.2") == 12 and 6 * 12 - 12 == 60 and 5 * 12 == 60, "C01 même équilibre")
nul(lambda x: -F("1.2") * x + F("26.4") - 12 + F("1.2") * (x - 12), "C01 w géométrique")
ok(all(q[k] == 12 - F("-1.2") ** k for k in range(61)) and q[0] - 12 == -1, "C01 formule 1.2")
ok(q[1:4] == [F("13.2"), F("10.56"), F("13.728")], "C01 p_1 à p_3, producteurs réactifs")
ok(F("1.2") ** 2 == F("1.44") and F("1.2") ** 3 == F("1.728"), "C01 puissances de 1.2")
pres(q[14], "-0.84", "C01 p_14")
ok(next(k for k in range(61) if q[k] < 0) == 14 and F("1.2") ** 60 > 50000, "C01 premier prix négatif, écart sans borne")
nul(lambda x: 120 - 5 * (24 - x) - 5 * x, "C01 offre 5p")
ok(suite(lambda x: 24 - x, 2, 5) == [2, 22, 2, 22, 2, 22], "C01 alternance")
for nom in ("C01-guided", "C01-autonomous"):
    ok([lancer(b)[1] for b in programmes("sol", nom)] == ["21\n"], f"{nom} programme : 21")

# ── C03 multiplicateur ──────────────────────────────────────────────────────


def cumul(part, rang, depart=10):
    d = [F(depart) * F(part) ** k for k in range(rang + 1)]
    return d, list(itertools.accumulate(d))


d, s = cumul("0.8", 80)
ok(d[1:4] == [8, F("6.4"), F("5.12")], "C03 d_1, d_2, d_3")
ok(s[1:4] == [18, F("24.4"), F("29.52")], "C03 S_1, S_2, S_3")
ok(all(s[k] - F("0.8") * s[k] == d[0] - d[k + 1] for k in range(80)), "C03 soustraction")
ok(all(s[k] == 50 * (1 - F("0.8") ** (k + 1)) for k in range(81)), "C03 formule")
ok(F(10) / F("0.2") == 50 and 0 < 50 - s[80] < F(1, 10**6) and F(50, 10) == 5, "C03 limite 50, multiplicateur 5")
ok(next(k for k in range(81) if s[k] >= 45) == 10, "C03 premier rang 10 (exact)")
pres(s[9], "44.63", "C03 S_9")
pres(s[10], "45.71", "C03 S_10")
ok(s[10] / 50 > F(9, 10), "C03 plus de 90 %")
ok(1 - F("0.8") == F("0.2") and F("0.2") * 50 == 10, "C03 épargne totale 10")
for part in ("0.3", "0.5", "0.75", "0.8", "0.95"):
    _, t = cumul(part, 60)
    ok(all(t[k] == 10 / (1 - F(part)) * (1 - F(part) ** (k + 1)) for k in range(61)), f"C03 formule c={part}")
ok(1 / (1 - F("0.75")) == 4 and 4 * 10 == 40 and 50 - 40 == 10, "C03 c=0.75")
ok(1 / (1 - F("0.5")) == 2, "C03 c=0.5")
ok(100 - 25 == 75 and F("0.8") * 75 == 60 and F(60, 6) == 10 and 60 - 10 == 50, "C03 impôts et importations")
for nom in ("C03-guided", "C03-autonomous"):
    ok([lancer(b)[1] for b in programmes("sol", nom)] == ["10\n"], f"{nom} programme : 10")

# ── C02 ville et campagne ───────────────────────────────────────────────────
ok(F("0.08") * 700 == 56 and F("0.02") * 300 == 6, "C02 départs la première année")
ok(700 - 56 + 6 == 650 and 300 + 56 - 6 == 350, "C02 r_1, v_1")
nul(lambda x: F("0.92") * x + F("0.02") * (1000 - x) - (F("0.9") * x + 20), "C02 relation")
r, v = [F(700)], [F(300)]
for _ in range(80):
    x, y = r[-1], v[-1]
    r.append(F("0.92") * x + F("0.02") * y)
    v.append(F("0.98") * y + F("0.08") * x)
ok(all(a + b == 1000 for a, b in zip(r, v)), "C02 total constant")
ok(F(20) / F("0.1") == 200 and F("0.9") * 200 == 180, "C02 équilibre 200")
ok(all(r[k] == 200 + 500 * F("0.9") ** k for k in range(81)), "C02 formule")
ok(all(r[k + 1] - r[k] == -50 * F("0.9") ** k for k in range(80)), "C02 décroissante")
ok(0 < r[80] - 200 < F("0.2") and -F("0.2") < v[80] - 800 < 0, "C02 limites 200 et 800")
ok(r[2:6] == [605, F("564.5"), F("528.05"), F("495.245")], "C02 r_2 à r_5")
ok(next(k for k in range(81) if r[k] < 500) == 5, "C02 majorité après 5 ans")
ok(next(k for k in range(81) if r[k] <= 210) == 38, "C02 premier rang 38 (exact)")
pres(r[37], "210.14", "C02 r_37")
pres(r[38], "209.12", "C02 r_38")
ok(F("0.08") * 200 == F("0.02") * 800 == 16, "C02 16 milliers dans chaque sens")
z = suite(lambda x: F("0.9") * x + 20, 50, 80)
ok(all(z[k] == 200 - 150 * F("0.9") ** k for k in range(81)), "C02 départ 50")
ok(all(z[k + 1] - z[k] == 15 * F("0.9") ** k for k in range(80)), "C02 départ 50 : croissante")
nul(lambda x, t: F("0.92") * x + t * (1000 - x) - ((F("0.92") - t) * x + 1000 * t), "C02 relation avec t")
t = F(32, 600)
ok(t == F(4, 75) and (F("0.92") - t) * 400 + 1000 * t == 400 and F("0.92") * 400 == 368, "C02 t = 4/75")
pres(100 * t, "5.3", "C02 t en pourcentage")
ok(F("0.08") * 400 == t * 600 == 32, "C02 compensation 32")
ok(F("0.92") == F(69, 75) and F("0.92") - t == F(65, 75) == F(13, 15), "C02 raison 13/15")
z = suite(lambda x: (F("0.92") - t) * x + 1000 * t, 700, 80)
ok(all(z[k] == 400 + 300 * F(13, 15) ** k for k in range(81)) and z[80] - 400 < F(1, 100), "C02 limite 400")
for nom in ("C02-guided", "C02-autonomous"):
    ok([lancer(b)[1] for b in programmes("sol", nom)] == ["38\n"], f"{nom} programme : 38")

# ── C04 lynx et lièvres ─────────────────────────────────────────────────────
ok(F("1.05") ** 14 < 2 <= F("1.05") ** 15, "C04 doublement en 15 mois")
pres(F("1.05") ** 14, "1.98", "C04 1.05^14")
pres(F("1.05") ** 15, "2.08", "C04 1.05^15")
ok(F("0.95") ** 14 <= F(1, 2) < F("0.95") ** 13, "C04 moitié en 14 mois")
pres(F("0.95") ** 13, "0.513", "C04 0.95^13")
pres(F("0.95") ** 14, "0.488", "C04 0.95^14")


def pas(u, v, k=None):
    """Un mois du modèle ; k : 100 ou 200 quand la nourriture est limitée. Exact sur Fraction."""
    frein = 1 if k is None else 1 - u / k
    return u + F("0.05") * u * frein - F("0.005") * u * v, v - F("0.05") * v + F("0.001") * u * v


nul(lambda u, v: pas(u, v)[0] - u - F("0.005") * u * (10 - v), "C04 différence des lièvres")
nul(lambda u, v: pas(u, v)[1] - v - F("0.001") * v * (u - 50), "C04 différence des lynx")
nul(lambda u, v: pas(u, v, 100)[0] - u - F("0.005") * u * (10 - F("0.1") * u - v), "C04 second modèle")
nul(lambda u, v: pas(u, v, 200)[0] - u - F("0.005") * u * (10 - F("0.05") * u - v), "C04 nourriture doublée")
ok(pas(F(40), F(10)) == (40, F("9.9")), "C04 u_1, v_1")
ok(pas(F(40), F("9.9")) == (F("40.02"), F("9.801")), "C04 u_2, v_2")
ok(F("0.005") * 40 * F("9.9") == F("1.98") and F("0.05") * F("9.9") == F("0.495"), "C04 détails de u_2 et v_2")
ok(F("0.001") * 40 * F("9.9") == F("0.396") and F("0.001") * 400 == F("0.4"), "C04 détails des lynx")
ok(pas(F(50), F(10)) == (50, 10), "C04 équilibre 50 et 10")
ok(pas(F(50), F(5), 100) == (50, 5), "C04 équilibre 50 et 5")
ok(pas(F(50), F("7.5"), 200) == (50, F("7.5")), "C04 équilibre 50 et 7.5")


def termes(rang, k=None):
    """Calcul en virgule flottante, comme les programmes des corrigés."""
    u, v = 40.0, 10.0
    us, vs = [u], [v]
    for _ in range(rang):
        frein = 1 if k is None else 1 - u / k
        u, v = u + 0.05 * u * frein - 0.005 * u * v, v - 0.05 * v + 0.001 * u * v
        us.append(u)
        vs.append(v)
    return us, vs


def sommets(xs):
    return [(k, round(xs[k], 1)) for k in range(1, len(xs) - 1) if xs[k] > xs[k - 1] and xs[k] > xs[k + 1]]


us, vs = termes(360)
ok(sommets(us) == [(67, 62.5), (193, 64.9), (320, 67.7)], "C04 sommets des lièvres")
ok(sommets(vs) == [(95, 12.6), (221, 13.1), (348, 13.7)], "C04 sommets des lynx")
ok((193 - 67, 320 - 193, 221 - 95, 348 - 221) == (126, 127, 126, 127) and F(126, 12) == F("10.5"), "C04 cycle")
ok(95 - 67 == 221 - 193 == 348 - 320 == 28, "C04 retard 28")
ok(all((us[k + 1] > us[k]) == (vs[k] < 10) for k in range(1, 360)), "C04 lièvres : condition")
ok(all((vs[k + 1] > vs[k]) == (us[k] > 50) for k in range(360)), "C04 lynx : condition")
ok(min(us + vs) > 0, "C04 termes positifs")
u2, v2 = termes(1200, 100)
ok(sommets(u2)[:3] == [(122, 57.7), (310, 50.8), (498, 50.1)], "C04 sommets, second modèle")
proche = [abs(a - 50) < 1 and abs(b - 5) < 0.1 for a, b in zip(u2, v2)]
ok(all(proche[303:]) and not proche[302], "C04 à partir du mois 303, jusqu'à 1200")

SORTIE_1 = "67 62.5\n193 64.9\n320 67.7\n"
SORTIE_2 = "122 57.7\n310 50.8\n498 50.1\n"
ok([lancer(b)[1] for b in programmes("sol", "C04-guided")] == [SORTIE_1], "C04-guided programme")
ok([lancer(b)[1] for b in programmes("sol", "C04-autonomous")] == [SORTIE_1, SORTIE_2], "C04-autonomous programmes")
espace, _ = lancer(programmes("sol", "C04-guided")[0])
ok(len(espace["U"]) == len(espace["V"]) == 361 and sommets(espace["V"]) == sommets(vs), "C04 listes U et V")

# Points des graphiques du corrigé et nombres des tableaux de l'énoncé.
for nom, dossier in itertools.product(("C04-guided", "C04-autonomous"), ("sol", "sol-en")):
    series = re.findall(r"données( droite)?: (.*?)   ", lire(dossier, nom))
    ok(len(series) == 4, f"{dossier}/{nom} : quatre courbes de données")
    for (_, points), xs, ecart, fin in zip(series, (us, vs, u2, v2), (15, 15, 25, 25), (360, 360, 600, 600)):
        lus = [(int(a), float(b)) for a, b in re.findall(r"\((\d+) ; ([\d.]+)\)", points)]
        ok(lus == [(k, round(xs[k], 1)) for k in range(0, fin + 1, ecart)], f"{dossier}/{nom} : points tracés")
for nom, dossier in itertools.product(("C04-guided", "C04-autonomous"), ("md", "en")):
    lignes = [re.findall(r"\$([\d.]+)\$", x) for x in re.findall(r"^ *\| (?:Mois|Month|Lièvres|Hares|Lynx).*$", lire(dossier, nom), re.M)]
    voulu = []
    for xs in (us, vs, u2):
        haut = sommets(xs)[:3]
        voulu += [[str(a) for a, _ in haut], [str(b) for _, b in haut]]
    ok(lignes == voulu, f"{dossier}/{nom} : tableaux des sommets")

print(f"OK : {n} assertions")
