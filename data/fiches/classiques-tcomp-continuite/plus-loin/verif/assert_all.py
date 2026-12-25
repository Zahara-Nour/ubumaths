"""Vérification des résultats des corrigés : « Pour aller plus loin », continuité (Tle complémentaires).

UNE assertion par résultat vérifiable de P01 (sol/ et sol-en/, mêmes nombres). Les programmes sont
extraits des fichiers et exécutés tels quels ; les écarts sont recalculés avec 60 chiffres.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import json
import re
import textwrap
from collections import Counter
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction as F
from pathlib import Path

getcontext().prec = 60
ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def dec(q):
    return D(q.numerator) / D(q.denominator)


def sci(x):
    """Écriture à deux chiffres significatifs, comme dans les corrigés."""
    m, e = f"{x:.1e}".split("e")
    return rf"{m}\times10^{{{int(e)}}}"


# ── Fichiers : deux variantes en quatre exemplaires, mêmes formules en français et en anglais ──
VARIANTES = ["P01-autonomous", "P01-guided"]
for dossier in ("md", "sol", "en", "sol-en"):
    ok(sorted(f.stem for f in (ICI / dossier).glob("*.md")) == VARIANTES, f"fichiers {dossier}")
ok([e["key"] for e in json.loads(lire("plan.json"))["exercises"]] == ["P01"], "clés du plan")


def sans_code(texte):
    return re.sub(r"```.*?```", "", texte, flags=re.S)


def formules(texte):
    blocs = re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", sans_code(texte), re.S)
    return Counter(re.sub(r"\s+", " ", b) for b in blocs)


def codes(texte):
    return [textwrap.dedent(c) for c in re.findall(r"^ *```python\n(.*?)^ *```", texte, re.S | re.M)]


for v in VARIANTES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        t_fr, t_en = lire(f"{fr}/{v}.md"), lire(f"{en}/{v}.md")
        a, b = formules(t_fr), formules(t_en)
        ok(a == b, f"{v} : formules différentes {fr}/{en} : {(a - b) + (b - a)}")
        ok(sum(a.values()) > 30, f"{v} {fr} : formules trouvées")
        ok(codes(t_fr) == codes(t_en), f"{v} {fr}/{en} : mêmes programmes")
        num = [re.findall(r"^ *(?:\d\.|[a-e]\.)(?=\s|$)", t, re.M) for t in (t_fr, t_en)]
        ok(num[0] == num[1], f"{v} {fr}/{en} : même numérotation")
    ok(
        re.findall(r"^ *(?:\d\.|[a-e]\.)(?=\s|$)", lire(f"md/{v}.md"), re.M)
        == re.findall(r"^ *(?:\d\.|[a-e]\.)(?=\s|$)", lire(f"sol/{v}.md"), re.M),
        f"{v} : le corrigé répond à chaque question",
    )


# ── Programmes, extraits des fichiers et exécutés ──
def executer(sources, appel):
    espace, sortie = {}, io.StringIO()
    exec("\n".join(sources), espace)
    with contextlib.redirect_stdout(sortie):
        exec(appel, espace)
    return [ligne.split() for ligne in sortie.getvalue().splitlines()]


guide, auto = codes(lire("sol/P01-guided.md")), codes(lire("sol/P01-autonomous.md"))
trous, fausse = codes(lire("md/P01-guided.md"))
ok(len(guide) == 1 and len(auto) == 2, "programmes trouvés")
ok(auto == [guide[0], fausse], "mêmes programmes, guidée et autonome")
complet = trous
for reponse in ("b - f(b)*(b-a)/d", "b", "c"):
    complet = complet.replace(".........", reponse, 1)
ok(complet == guide[0], "programme à trous complété = programme du corrigé")
ok(all(len(li) <= 38 for c in guide + auto for li in c.splitlines()), "lignes courtes")

sec5 = [float(x[0]) for x in executer(guide, "secante(5)")]
sec6 = [float(x[0]) for x in executer(guide, "secante(6)")]
fp = [(int(k), float(a), float(b)) for k, a, b in executer([guide[0], fausse], "fausse_position(12)")]


# ── 1. L'équation de Fibonacci ──
def f(x):
    return x**3 + 2 * x**2 + 10 * x - 20


ok(4**2 - 4 * 3 * 10 == -104, "discriminant de f'")
ok(all(3 * x * x + 4 * x + 10 > 0 for x in (F(i, 10) for i in range(-100, 101))), "f' > 0")
for x in (F(-3), F(1, 2), F(2)):  # dérivée exacte : partie en e du développement de f(x + e) − f(x)
    e = F(1, 10**6)
    ok(f(x + e) - f(x) == (3 * x * x + 4 * x + 10) * e + (3 * x + 2) * e**2 + e**3, "f'(x)")
ok((f(1), f(2)) == (-7, 16), "f(1), f(2)")
ok((2**29, 2**30) == (536870912, 1073741824), "puissances de 2")
ok(2**29 < 10**9 < 2**30, "30 étapes de dichotomie")

bas, haut = D(1), D(2)
for _ in range(190):
    mil = (bas + haut) / 2
    bas, haut = (mil, haut) if f(mil) < 0 else (bas, mil)
alpha = bas
ok(haut - bas < D(10) ** -55 and f(bas) < 0 <= f(haut), "α à 10^-55 près")


# ── 2. La sécante ──
def secante(fct, a, b):
    return b - fct(b) * (b - a) / (fct(b) - fct(a))


def par_a(fct, a, b):
    return a + (b - a) * (-fct(a)) / (fct(b) - fct(a))


c = secante(f, F(1), F(2))
ok(c == 2 - F(16, 23) == F(30, 23) and f"{float(c):.3f}" == "1.304", "c = 30/23")
ok(f"{float(f(c)):.3f}" == "-1.335" and dec(c) < alpha, "f(c), c < α")
for a in range(-6, 7):
    for b in range(-6, 7):
        if a != b:
            x, y = F(a, 2), F(b, 2)
            z = secante(f, x, y)
            pente = (f(y) - f(x)) / (y - x)
            ok(f(y) + pente * (z - y) == 0 and par_a(f, x, y) == z, "C sur (AB), deux formules")
            if x < y and f(x) < 0 < f(y):
                ok(x < z < y, "fausse position : a < c < b")


# Figure : A, B sur la courbe et la droite, C sur l'axe ; la courbe coupe l'axe plus à droite
def fig(x):
    return 2 * x - 4 - F(3, 10) * (x - 1) * (5 - x)


ok((fig(1), fig(5)) == (-2, 6) and 2 * 1 - 4 == -2 and 2 * 5 - 4 == 6 and 2 * 2 - 4 == 0, "figure A B C")
ok(fig(F(2)) < 0 < fig(F(3)), "figure : solution à droite de C")

# ── 3. Suite de Fibonacci (l'équation) ──
attendus = ["1.3043478261", "1.3579123047", "1.3690133260", "1.3688074597", "1.3688081078"]
exacts = [F(1), F(2)]
for _ in range(6):
    exacts.append(secante(f, exacts[-2], exacts[-1]))
for i, att in enumerate(attendus):
    ok(f"{sec5[i]:.10f}" == att, f"x_{i + 2} par le programme")
    ok(f"{dec(exacts[i + 2]):.10f}" == att, f"x_{i + 2} exact")
    ok(rf"x_{i + 2} &\approx {att}" in lire("sol/P01-guided.md"), f"x_{i + 2} dans le corrigé")
v = D("1.3688081078")
h9 = D(10) ** -9
ok(v - h9 == D("1.3688081068") and v + h9 == D("1.3688081088"), "v ± 10^-9")
ok(sci(f(v - h9)) == r"-2.2\times10^{-8}" and sci(f(v + h9)) == r"2.1\times10^{-8}", "images")
ok(sci(f(1.3688081068)) == r"-2.2\times10^{-8}" and sci(f(1.3688081088)) == r"2.1\times10^{-8}", "Python")
ok(sci(f(1.3688081078 - 10**-9)) == r"-2.2\times10^{-8}", "f(v − 10^-9) tapé en Python")
ok(sci(f(1.3688081078 + 10**-9)) == r"2.1\times10^{-8}", "f(v + 10^-9) tapé en Python")
ok(v - h9 < alpha < v + h9, "encadrement de α")
ok(abs(dec(exacts[5]) - alpha) > h9 > abs(dec(exacts[6]) - alpha), "5 calculs, pas moins")


# ── 4. x² = 5 ──
def g(x):
    return x * x - 5


r = D(5).sqrt()
for i in range(1, 25):
    for j in range(1, 25):
        if i == j:
            continue
        a, b = F(i, 3), F(j, 3)
        c = secante(g, a, b)
        ok(c == (a * b + 5) / (a + b), "4a c")
        facteurs = (dec(a) - r) * (dec(b) - r) / dec(a + b)
        ok(abs(dec(c) - r - facteurs) < D("1e-55"), "4a c − r")
        ok(c - 2 == ((a - 2) * (b - 2) + 1) / (a + b), "4b c − 2")
        if a >= 2 and b >= 2:
            ok(c > 2, "4b c > 2")
            ecart = abs(dec(a) - r) * abs(dec(b) - r) / 4
            ok(abs(dec(c) - r) <= ecart, "4b majoration")
u = [F(2), F(3)]
for _ in range(6):
    u.append(secante(g, u[-2], u[-1]))
ok(u[2:6] == [F(11, 5), F(29, 13), F(161, 72), F(9349, 4181)], "u_2 à u_5")
ok((3 * F(11, 5) + 5) / (3 + F(11, 5)) == F(58, 26), "calcul de u_3")
ok(all(t >= 2 for t in u) and all(x != y for x, y in zip(u, u[1:])), "termes ≥ 2, distincts")
eu = [abs(dec(t) - r) for t in u]
textes = [lire(f"sol/{x}.md") for x in VARIANTES]
for i, att in ((2, "3.6e-02"), (3, "5.3e-03"), (4, "4.3e-05"), (5, "5.1e-08")):
    ok(f"{eu[i]:.1e}" in (att, att.replace("e-0", "e-")), f"écart de u_{i}")
    ok(all(rf"|u_{i}-r| &\approx {sci(eu[i])}" in t for t in textes), f"écart de u_{i} écrit")
ok(eu[2] < D("1e-1") and eu[3] < D("1e-2") and eu[4] < D("1e-3"), "règle sur u_4")
ok(eu[4] < D("1e-4") and eu[5] < D("1e-6"), "règle sur u_5")
for n in range(6):  # règle : exposants p et m les plus grands possibles
    p, m = (max(k for k in range(60) if eu[n + i] < D(10) ** -k) for i in (0, 1))
    ok(eu[n + 2] < D(10) ** -(p + m), "4d les décimales s'ajoutent")
x6 = dec(exacts[6])
ex = {i: abs(dec(exacts[i]) - x6) for i in (3, 4, 5)}
for i in ex:
    ok(sci(ex[i]) == sci(abs(dec(exacts[i]) - alpha)), f"x_6 ou α : même écart pour x_{i}")
    ok(all(rf"|x_{i}-\alpha| &\approx {sci(ex[i])}" in t for t in textes), f"écart de x_{i} écrit")
ok(ex[3] < D("1e-1") and ex[4] < D("1e-3") and ex[5] < D("1e-4"), "règle observée sur x_5")
ok(ex[5] < D("1e-6") and abs(x6 - alpha) < h9, "règle observée sur x_6")


# ── 5. Précaution et fausse position ──
def h(x):
    return x**3 - 4 * x + 1


ok((h(0), h(1), h(2)) == (1, -2, 1), "h(0), h(1), h(2)")
try:
    executer([guide[0].replace("x**3+2*x**2+10*x-20", "x**3-4*x+1").replace("a = 1", "a = 0")], "secante(1)")
    ok(False, "division par zéro attendue")
except ZeroDivisionError:
    ok(True, "sécante horizontale : division par zéro")
ok([f"{a:.5f}" for _, a, _ in fp[:4]] == ["1.30435", "1.35791", "1.36698", "1.36850"], "bornes a")
ok(all(b == 2 for _, _, b in fp) and len(fp) == 12, "la borne 2 ne change jamais")
ok(all(x < y for (_, x, _), (_, y, _) in zip(fp, fp[1:])), "a est remplacée à chaque étape")
ok(f"{sec6[-1]:.12f}" == "1.368808107821" and abs(D(sec6[-1]) - alpha) < D("1e-14"), "x_7")
for ref in (D(sec6[-1]), alpha):
    ecarts = [abs(D(a) - ref) for _, a, _ in fp]
    ok(sci(ecarts[10]) == r"1.1\times10^{-9}", "écart après 11 calculs")
    ok(sci(ecarts[11]) == r"1.9\times10^{-10}", "écart après 12 calculs")
    ok(next(k for k, e in enumerate(ecarts, 1) if e < h9) == 12, "12 calculs pour 10^-9")

print(f"OK : {nb} assertions")
