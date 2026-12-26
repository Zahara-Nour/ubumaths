"""Vérification des résultats — « Tableaux croisés · Pour aller plus loin » (Seconde), P01, le test du χ².

Chaque résultat des corrigés est recalculé, puis cherché dans sol/ et sol-en/. Les programmes sont lus dans
les .md et exécutés ; le programme à trous est complété par les réponses lues dans le corrigé.
Les pourcentages de la simulation sont ceux de GRAINE, dans l'ordre des SEUILS.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import contextlib
import io
import random
import re
import textwrap
from fractions import Fraction as F
from math import comb
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
DOSSIERS = ("md", "en", "sol", "sol-en")
GRAINE = 0
SEUILS = (1, 2, 3.84, 6.63, 2.02)
SEUIL = F("3.84")
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(d, v):
    # Espace insécable devant « % » en français
    return (ICI / d / f"P01-{v}.md").read_text(encoding="utf8").replace("\u00a0", " ")


def corrige(*textes, v=VERSIONS):
    for t in textes:
        for d in ("sol", "sol-en"):
            for x in v:
                ok(t in lire(d, x), f"{d}/{x} : « {t} » absent")


def enonce(*textes, v=VERSIONS):
    for t in textes:
        for d in ("md", "en"):
            for x in v:
                ok(t in lire(d, x), f"{d}/{x} : « {t} » absent")


def sans_code(t):
    return re.sub(r"^ *```.*?^ *```$", "", t, flags=re.S | re.M)


def programmes(t):
    return [textwrap.dedent(c) for _, c in re.findall(r"^( *)```python\n(.*?)^\1```$", t, re.S | re.M)]


def numeros(t):
    res, q = [], None
    for ligne in sans_code(t).splitlines():
        if m := re.match(r"(\d)\.( |$)", ligne):
            q = m[1]
            res.append((q, ""))
        elif m := re.match(r"   ([a-f])\. ", ligne):
            res.append((q, m[1]))
    return res


def formules(t):
    return sorted(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", re.sub(r"(?m)^ +", "", sans_code(t)), re.S))


def tableaux(t):
    """Lignes de nombres des tableaux, dans l'ordre du texte, sans l'intitulé."""
    lignes = re.findall(r"^ *\|[^|\n]*\|((?: *\$[\d.]+\$ *\|)+)$", t, re.M)
    return [tuple(F(x) for x in re.findall(r"[\d.]+", li)) for li in lignes]


def attendu(obs):
    """Tableau attendu : fréquence au total × taille du groupe."""
    n = sum(map(sum, obs))
    cols = [sum(c) for c in zip(*obs)]
    return [[F(c, n) * sum(li) for c in cols] for li in obs]


def chi2(obs):
    return sum((o - e) ** 2 / F(e) for lo, le in zip(obs, attendu(obs)) for o, e in zip(lo, le))


def essai(a, b, n=100):
    return [[a, n - a], [b, n - b]]


def complet(obs):
    lignes = [(*li, sum(li)) for li in obs]
    return [*lignes, tuple(sum(c) for c in zip(*lignes))]


# ── Structure, parité français / anglais ─────────────────────────────────────
for v, plan in (("guided", "abc abcd abcd abcd ab ab"), ("autonomous", "abc ab abc ab")):
    ref = [(str(i), s) for i, li in enumerate(plan.split(), 1) for s in ["", *li]]
    for d in DOSSIERS:
        t = lire(d, v)
        ok(numeros(t) == ref, f"{d}/{v} numérotation")
        ok(not re.search(r"\\quad|\\boxed|\\phantom|\\sum|\\forall|Σ|95|P_|sachant", t), f"{d}/{v} mot interdit")
        ok("χ" not in t, f"{d}/{v} : le symbole s'écrit en formule")
        ok(all(len(li) <= 45 for p in programmes(t) for li in p.splitlines()), f"{d}/{v} : lignes de 45 au plus")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        fa, fb = formules(lire(a, v)), formules(lire(b, v))
        ok(len(fa) > 40 and fa == fb, f"{v} formules {a}/{b} : {set(fa) ^ set(fb)}")
        ok(tableaux(lire(a, v)) == tableaux(lire(b, v)), f"{v} tableaux {a}/{b}")
        nets = [[re.sub(r" *#.*", "", p) for p in programmes(lire(x, v))] for x in (a, b)]
        ok(nets[0] == nets[1], f"{v} programmes {a}/{b}")

# L'outil, la simulation, ses résultats et la règle : mot pour mot dans les deux variantes
for d, debuts in (
    ("md", ("**L'outil", "*Étape 1", "*Étape 2", "*Étape 3", "*Pourquoi diviser", "**Une simulation", "La fonction `khi2", "Voici des résultats", "**La règle", "*Pourquoi ~3.84~")),
    ("en", ("**The tool", "*Step 1", "*Step 2", "*Step 3", "*Why divide", "**A simulation", "The function `khi2", "Here are some results", "**The usual rule", "*Why ~3.84~")),
):
    for debut in debuts:
        lus = [[p for p in re.sub(r"(?m)^ +", "", lire(d, v)).split("\n\n") if p.startswith(debut)] for v in VERSIONS]
        ok(len(lus[0]) == 1 and lus[0] == lus[1], f"{d} : « {debut} » identique")

# ── L'exemple traité dans l'énoncé ───────────────────────────────────────────
EX = essai(30, 20, 50)
ok(attendu(EX) == [[25, 25], [25, 25]], "exemple : attendu")
ok(chi2(EX) == 4, "exemple : χ² = 4")
ok([o - 25 for li in EX for o in li] == [5, -5, -5, 5], "exemple : écarts")
for d in ("md", "en"):
    for v in VERSIONS:
        ok(tableaux(lire(d, v))[:6] == complet(EX) + complet(attendu(EX)), f"{d}/{v} : tableaux de l'exemple")
enonce(r"&= 4 \end", r"$\dfrac{5^2}{10}=2.5$", r"$\dfrac{5^2}{1000}=0.025$")
ok(F(25, 10) == F("2.5") and F(25, 1000) == F("0.025"), "un écart de 5 sur 10 et sur 1000")
# L'énoncé ne donne ni l'attendu de l'essai, ni son χ², ni le nombre cherché
for d in ("md", "en"):
    for v in VERSIONS:
        ok(not re.search(r"\b55\b|0\.55|2\.02|\b99\b|20\.2|\b64\b", lire(d, v)), f"{d}/{v} : une réponse est donnée")

# ── 1) et 2) L'essai ─────────────────────────────────────────────────────────
OBS = essai(60, 50)
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        ok(tableaux(lire(d, v))[:6] == complet(OBS) + complet(attendu(OBS)), f"{d}/{v} : tableaux de l'essai")
ok((F(60, 100), F(50, 100), F(110, 200)) == (F("0.6"), F("0.5"), F("0.55")), "fréquences")
corrige(r"$\dfrac{60}{100}$", r"$\dfrac{50}{100}$", r"$\dfrac{110}{200}$", r"$0.55\times100=55$", "~100-55=45~")
ec = [o - e for lo, le in zip(OBS, attendu(OBS)) for o, e in zip(lo, le)]
ok(ec == [5, -5, -5, 5] and sum(ec) == 0, "écarts de somme nulle")
corrige("~60-55=5~", "~40-45=-5~", "~50-55=-5~", "~50-45=5~", "$5-5-5+5=0$")
ok(chi2(OBS) == F(200, 99) == F(50, 55) + F(50, 45) == F(10, 11) + F(10, 9), "χ² = 200/99")
ok(round(float(chi2(OBS)), 2) == 2.02, "χ² ≈ 2.02")
corrige(r"\dfrac{200}{99} \end", r"$\chi^2\approx2.02$")
ok(all((chi2(essai(a, b)) == 0) == (a == b) for a in range(1, 100) for b in range(1, 100)), "nul ssi mêmes fréquences")
ok(comb(200, 100) / 2**200 < 0.06, "deux séries de 100 lancers : rarement le même nombre de « pile »")

# ── 3) Les programmes et la simulation ───────────────────────────────────────
for d, s in (("md", "sol"), ("en", "sol-en")):
    trous = programmes(lire(d, "guided"))
    ok(len(trous) == 1 and trous[0].count(".........") == 4, f"{d} : quatre trous")
    ok(programmes(lire(d, "autonomous")) == [], f"{d} : aucun programme donné en autonomie")
    for v in VERSIONS:
        plein, boucle = programmes(lire(s, v))
        lt, lp = trous[0].splitlines(), plein.splitlines()
        ok(len(lt) == len(lp), f"{s}/{v} : même nombre de lignes")
        fini, reponses = [], []
        for x, y in zip(lt, lp):
            if "........." in x:
                m = re.fullmatch(re.escape(x).replace(re.escape(".........") + r"\ :", r"(.+):").replace(re.escape("........."), "(.+)"), y)
                ok(m, f"{s}/{v} : trou « {x.strip()} »")
                reponses.append(m[1])
                x = x.replace("......... :", m[1] + ":").replace(".........", m[1])
            fini.append(x)
        ok(fini == lp, f"{s}/{v} : le programme à trous complété est celui du corrigé")
        ok(reponses == ["0.55", "g", "m", "compteur + 1"], f"{s}/{v} : réponses des trous")
        env = {}
        exec("\n".join(fini), env)  # noqa: S102 - code de la fiche elle-même
        ok(all(abs(env["khi2"](a, b) - float(chi2(essai(a, b)))) < 1e-9 for a in range(1, 100) for b in range(1, 100)), f"{s}/{v} : khi2 juste")
        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon):
            exec(boucle, env)  # noqa: S102
        ok(tampon.getvalue().split() == ["64"], f"{s}/{v} : la boucle affiche 64")
random.seed(GRAINE)
R = [f"{100 * env['frequence'](s):.1f}" for s in SEUILS]
for d in ("md", "en"):
    for v in VERSIONS:
        lus = re.findall(r"^ *\| \$([\d.]+)\$ \| \$([\d.]+)\$ ?% \|$", lire(d, v), re.M)
        ok(lus == [(str(s), r) for s, r in zip(SEUILS[:4], R)], f"{d}/{v} : résultats de la simulation {R}")
corrige(f"~{R[1]}~", f"~{R[4]}~", "frequence(2.02)", r"$2.02\leqslant3.84$")
# Contrôle exact, sans simulation : le hasard de la graine ne trompe pas
p = [comb(100, k) * 0.55**k * 0.45 ** (100 - k) for k in range(101)]
for s, r in zip(SEUILS, R):
    exact = sum(p[a] * p[b] for a in range(1, 100) for b in range(1, 100) if chi2(essai(a, b)) > F(str(s)))
    ok(abs(100 * exact - float(r)) < 1.2, f"seuil {s} : exact {100 * exact:.2f} %, simulé {r} %")
    if s == 2.02:
        ok(abs(exact - 1 / 6) < 0.01, "environ une fois sur six")
    if s == 3.84:
        ok(0.045 < exact < 0.06, "environ 5 fois sur 100")

# ── 4) La taille des groupes ─────────────────────────────────────────────────
MILLE = essai(600, 500, 1000)
ok(attendu(MILLE) == [[550, 450], [550, 450]], "attendu pour 1000")
ok(chi2(MILLE) == F(2000, 99) == F(100, 11) + F(100, 9) and round(float(chi2(MILLE)), 1) == 20.2, "χ² ≈ 20.2")
corrige(r"\dfrac{2000}{99} \end", r"$\chi^2\approx20.2$", r"$\dfrac{1100}{2000}$")
for k in range(1, 50):
    e = essai(60 * k, 50 * k, 100 * k)
    ok(attendu(e) == [[55 * k, 45 * k]] * 2 and chi2(e) == F(200 * k, 99) == F(10 * k, 11) + F(10 * k, 9), f"cas général, k = {k}")
corrige(r"$\chi^2=\dfrac{200k}{99}$", r"$0.55\times100k=55k$", "~60k-55k=5k~", "~40k-45k=-5k~", r"\dfrac{90k+110k}{99}")
ok(SEUIL * 99 == F("380.16") and SEUIL * 99 / 200 == F("1.9008"), "bornes de k")
ok(min(k for k in range(1, 50) if F(200 * k, 99) > SEUIL) == 2 and round(400 / 99, 2) == 4.04, "k = 2")
corrige("200k &> 380.16", "k &> 1.9008", r"$\chi^2=\dfrac{400}{99}\approx4.04$", "~200~")
ok(min(a for a in range(50, 100) if chi2(essai(a, 50)) > SEUIL) == 64, "64 guérisons au moins")
ok(attendu(essai(64, 50)) == [[57, 43]] * 2 and round(float(chi2(essai(64, 50))), 3) == 3.998, "χ² pour 64")
corrige(r"$\dfrac{64+50}{2}=57$", r"&\approx 3.998")
vals = tuple(F(f"{float(chi2(essai(a, 50))):.2f}") for a in range(60, 65))
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        t = lire(d, v)
        ok(re.search(r"\| ~a~ \| \$60\$ \| \$61\$ \| \$62\$ \| \$63\$ \| \$64\$ \|", t), f"{d}/{v} : valeurs de a")
        lu = re.search(r"^ *\| \$\\chi\^2\$ \|((?: \$[\d.]+\$ \|){5})$", t, re.M)
        ok(tuple(F(x) for x in re.findall(r"[\d.]+", lu[1])) == vals, f"{d}/{v} : tableau de χ² {vals}")

# ── 5) et 6) ─────────────────────────────────────────────────────────────────
ok(20 * F("0.05") == 1, "une fausse découverte attendue")
corrige(r"$20\times0.05=1$", "~19~")
ok(F(600, 1000) - F(500, 1000) == F(60, 100) - F(50, 100) == F("0.1"), "toujours 10 points d'écart")

print(f"OK : {nb} assertions")
