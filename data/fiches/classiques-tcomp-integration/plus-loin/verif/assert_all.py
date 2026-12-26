"""Vérification des résultats des corrigés : « Pour aller plus loin », intégration (Tle complémentaires).

UNE assertion par résultat vérifiable de P01 (sol/ et sol-en/, mêmes nombres). Les programmes sont
extraits des fichiers et exécutés tels quels. Polynômes : listes de Fraction, coefficient de x^i au rang i.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import math
import re
import textwrap
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VARIANTES = ["P01-autonomous", "P01-guided"]
PAIRES = (("md", "en"), ("sol", "sol-en"))
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def egal(a, b):
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def ecrit(valeur, texte, label, variantes=VARIANTES):
    """Le nombre écrit est le bon arrondi, et il figure dans les corrigés FR et EN des variantes citées."""
    dec = len(texte.split(".")[1]) if "." in texte else 0
    ok(abs(float(valeur) - float(texte)) < 0.5 * 10**-dec, f"{label} : {float(valeur)} n'est pas {texte}")
    present(re.compile(r"(?<![\d.])" + re.escape(texte) + r"(?!\d|\.\d)"), label, variantes)


def present(motif, label, variantes=VARIANTES):
    for v in variantes:
        for d in ("sol", "sol-en"):
            t = lire(f"{d}/{v}.md")
            ok(motif.search(t) if isinstance(motif, re.Pattern) else motif in t, f"{label} : absent de {d}/{v}")


# ── Fichiers : mêmes formules, mêmes programmes, même numérotation ──
NUM = re.compile(r"^ *(?:\d\.|[a-e]\.)(?=\s|$)", re.M)
INTERDIT = re.compile(r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\lfloor|arctan|récurrence|\bby parts\b|\d,\d")


def sans_blocs(t):
    return re.sub(r"```.*?```", "", t, flags=re.S)


def formules(t):
    t = re.sub(r"\\text\{[^}]*\}", r"\\text{}", sans_blocs(t)).replace("~x~-values", "")
    t = t.replace("entre les abscisses", "")
    return Counter(re.sub(r"\s+", " ", b) for b in re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", t, re.S))


def codes(t):
    return [textwrap.dedent(c) for c in re.findall(r"^ *```python\n(.*?)^ *```", t, re.S | re.M)]


def figures(t):
    blocs = re.findall(r"^ *```figure\n(.*?)^ *```", t, re.S | re.M)
    return [re.sub(r"description:.*|trou de bonde|bung hole", "", b) for b in blocs]


ok([e["key"] for e in json.loads(lire("plan.json"))["exercises"]] == ["P01"], "clés du plan")
for d in ("md", "sol", "en", "sol-en"):
    ok(sorted(f.stem for f in (ICI / d).glob("*.md")) == VARIANTES, f"fichiers {d}")
for v in VARIANTES:
    for fr, en in PAIRES:
        a, b = lire(f"{fr}/{v}.md"), lire(f"{en}/{v}.md")
        ok(formules(a) == formules(b), f"{v} {fr}/{en} : {(formules(a) - formules(b)) + (formules(b) - formules(a))}")
        ok(sum(formules(a).values()) > 30, f"{v} {fr} : formules trouvées")
        ok(codes(a) == codes(b) and figures(a) == figures(b), f"{v} {fr}/{en} : blocs identiques")
        ok(NUM.findall(a) == NUM.findall(b), f"{v} {fr}/{en} : même numérotation")
        for t in (a, b):
            ok(not INTERDIT.search(sans_blocs(t)), f"{v} : {INTERDIT.search(sans_blocs(t))}")
    ok(len(figures(lire(f"md/{v}.md"))) == 2, f"{v} : deux figures")
    ok(NUM.findall(lire(f"md/{v}.md")) == NUM.findall(lire(f"sol/{v}.md")), f"{v} : une réponse par question")


# ── Polynômes ──
def val(p, x):
    return sum(c * x**i for i, c in enumerate(p))


def integ(p, a, b):
    prim = [F(0)] + [F(c) / (i + 1) for i, c in enumerate(p)]
    return val(prim, F(b)) - val(prim, F(a))


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += F(x) * F(y)
    return r


def regle(s, a, b):
    a, b = F(a), F(b)
    return (b - a) / 6 * (s(a) + 4 * s((a + b) / 2) + s(b))


# ── 1. Le cône (coefficients de π) ──
for H, R in ((3, 2), (F(7, 2), 5), (1, 1)):
    ok(integ([0, 0, F(R) ** 2 / F(H) ** 2], 0, H) == F(R) ** 2 * H / 3, "volume du cône")

# ── 2. La règle : exacte jusqu'au degré 3 ──
for c, k, p, q, u in ((2, 5, 3, -7, 11), (F(3, 2), -4, F(1, 3), 2, -1), (1, 0, 0, 1, 0)):
    S2, S3, attendu = [u, q, p], [u, q, p, k], 2 * F(p) * c**3 / 3 + 2 * F(u) * c
    ok(integ(S2, -c, c) == attendu, "V au degré 2")
    ok(regle(lambda x: val(S2, x), -c, c) == attendu, "K au degré 2")
    ok(F(c, 3) * (2 * p * c**2 + 6 * u) == attendu, "étape c/3 (2pc² + 6u)")
    ok(integ(S3, -c, c) == attendu, "V au degré 3")
    ok(regle(lambda x: val(S3, x), -c, c) == attendu, "K au degré 3")
    for a, b in ((0, 5), (F(-1, 3), 4)):
        ok(integ(S3, a, b) == regle(lambda x: val(S3, x), a, b), "intervalle quelconque")
ok(integ([0, 0, 0, 0, 1], -1, 1) == F(2, 5), "∫ x⁴ = 2/5")
ok(regle(lambda x: x**4, -1, 1) == F(2, 3), "règle pour x⁴ = 2/3")

# ── 3. Le tonneau (coefficients de π) ──
L = F(9, 2)
ok(F(5, 2) ** 2 * 9 == F("56.25") and 3**2 * 9 == 81, "cylindres")
ecrit(56.25 * math.pi, "176.7", "petit cylindre")
ecrit(81 * math.pi, "254.5", "grand cylindre")
ok(56.25 * math.pi > 176.7 and 81 * math.pi < 254.5, "l'encadrement arrondi reste vrai")
K = F(9, 6) * (F("6.25") + 4 * 9 + F("6.25"))
ok(K == F("1.5") * F("48.5") == F("72.75"), "K = 72.75π")
ecrit(K * F(math.pi), "228.6", "règle en litres")
rayon = [F(3), F(0), F(-2, 81)]
ok(val(rayon, 0) == 3 and val(rayon, L) == val(rayon, -L) == F(5, 2), "rayons de la parabole")
ok(2 * L**2 == F("40.5") and L**2 == F("20.25"), "40.5 et 20.25")
Sp = mul(rayon, rayon)
ok(Sp == [9, 0, F(-4, 27), 0, F(4, 6561)], "S développée")
G = [0, 9, 0, F(-4, 81), 0, F(4, 32805)]
ok([i * c for i, c in enumerate(G)][1:] == Sp, "G' = S")
ok([c * L**i for i, c in enumerate(G)][1::2] == [F("40.5"), F("-4.5"), F("0.225")], "termes de G(4.5)")
ok(val(G, L) == F("36.225") == -val(G, -L), "G(4.5) et G(-4.5)")
Vp = integ(Sp, -L, L)
ok(Vp == F("72.45"), "V = 72.45π")
ecrit(Vp * F(math.pi), "227.6", "volume parabolique")
ecrit((K - Vp) / Vp, "0.004", "erreur relative")
ecrit(100 * (K - Vp) / Vp, "0.4", "erreur en %")
Se = [F(9), F(0), F(-11, 81)]
ok(F(11) * L**2 / 81 == F("2.75") and val(Se, L) == val(Se, -L) == F("6.25") and val(Se, 0) == 9, "sections de l'ellipse")
ok(integ(Se, -L, L) == K, "ellipse : règle exacte")
ok(all(egal(val(Se, x), 9 * (1 - x * x / (729 / 11))) for x in (0.0, 1.7, 4.5)), "S/π = carré du rayon d'une ellipse")

# ── Figures : proportions et mesures ──
for v in VARIANTES:
    tonneau, coupe = figures(lire(f"md/{v}.md"))
    pts = [(float(x), float(y)) for x, y in re.findall(r"point\((-?[\d.]+), (-?[\d.]+)", tonneau.split("polygone")[1].split("\n")[0])]
    ok(len(pts) == 38 and all(abs(abs(y) - val([3, 0, -2 / 81], x)) < 6e-4 for x, y in pts), "profil dessiné")
    fen = [float(x) for x in re.search(r"fenetre: (.*)", tonneau)[1].split(";")]
    ok(fen[0] < -4.5 and fen[1] > 4.5 and fen[2] < -3 and fen[3] > 3, "fenêtre")
    ok("point(0, 4.4, visible=faux), point(4, 0, visible=faux)" in coupe, "règle : du milieu du haut au coin")
    ok(abs(8 / 4.4 - math.sqrt(2)) > 0.3, "la figure ne montre pas la forme idéale")

# ── 4. Le programme ──
trous = codes(lire("md/P01-guided.md"))[0]
prog = [codes(lire(f"sol/{v}.md")) for v in VARIANTES]
ok(prog[0] == prog[1] and len(prog[0]) == 1, "même programme dans les deux corrigés")
complet = trous
for r in ("(x + y) / 2", "f(x) + f(y)", "(2 * M + T) / 3"):
    complet = complet.replace(".........", r, 1)
ok(complet == prog[0][0], "programme à trous complété = programme du corrigé")
ok(max(map(len, complet.splitlines())) <= 45, "lignes courtes")
inv, cloche = {}, {}
exec(prog[0][0], inv)
exec(prog[0][0].replace("1 / x", "exp(-x ** 2)"), cloche)
ln2 = math.log(2)
GUIDE = ["P01-guided"]

for f, a, b in ((math.exp, 0, 1), (math.sin, 1, 6), (lambda x: 1 / x, 1, 2)):
    m, M, T = (a + b) / 2, (b - a) * f((a + b) / 2), (b - a) * (f(a) + f(b)) / 2
    ok(egal((2 * M + T) / 3, (b - a) / 6 * (f(a) + 4 * f(m) + f(b))), "K = (2M + T)/3")
T1, M1 = F(1, 2) * (1 + F(1, 2)), 1 / F(3, 2)
ok(T1 == F(3, 4) and M1 == F(2, 3) and (2 * M1 + T1) / 3 == F(25, 36) == regle(lambda x: 1 / x, 1, 2), "n = 1")
ok(all(egal(x, y) for x, y in zip(inv["approche"](1, 2, 1), (T1, M1, F(25, 36)))), "programme, n = 1")
for x, t in ((M1, "0.6667"), (F(25, 36), "0.6944"), (F(25, 36) - F(ln2), "0.0013"), (F(ln2) - M1, "0.0265"), (T1 - F(ln2), "0.0569")):
    ecrit(x, t, "n = 1", GUIDE)
ecrit(ln2, "0.693147", "ln 2")
ecrit(ln2, "0.69314718", "ln 2", GUIDE)
for n, attendus in ((2, ("0.708333", "0.685714", "0.693254")), (10, ("0.693771", "0.692835", "0.693147"))):
    for x, t in zip(inv["approche"](1, 2, n), attendus):
        ecrit(x, t, f"n = {n}")
    present(f"| ${n}$ | " + " | ".join(f"${t}$" for t in attendus) + " |", f"ligne n = {n}")
ecrit(inv["approche"](1, 2, 10)[2], "0.69314737", "K_10", GUIDE)


def sci(x):
    m, e = f"{x:.1e}".split("e")
    return rf"${m}\times10^{{{int(e)}}}$"


ecarts = {n: [abs(x - ln2) for x in inv["approche"](1, 2, n)] for n in (5, 10)}
for n, (t, _, k) in ecarts.items():
    present(f"| ${n}$ | {sci(t)} | {sci(k)} |", f"écarts n = {n}")
ok(round(ecarts[5][0] / ecarts[10][0]) == 4, "trapèzes : divisé par 4 environ")
ok(round(ecarts[5][2] / ecarts[10][2]) == 16, "règle : divisé par 16 environ")
g10, g20 = cloche["approche"](0, 1, 10)[2], cloche["approche"](0, 1, 20)[2]
ecrit(g10, "0.746824", "∫ e^(-x²)")
ok(f"{g10:.8f}"[:8] == f"{g20:.8f}"[:8] == "0.746824", "n = 20 : mêmes six décimales")
ok(abs(g10 - math.sqrt(math.pi) / 2 * math.erf(1)) < 1e-6, "valeur de référence")

# ── 5. Le marchand ──
for w in (1.0, 7.3):
    V = lambda h: math.pi / 4 * (w * w * h - h**3 / 4)
    dV = lambda h: math.pi / 4 * (w * w - 3 * h * h / 4)
    ideal = 2 * w / math.sqrt(3)
    for i in range(1, 40):
        h = 2 * w * i / 40
        r = math.sqrt(w * w - h * h / 4) / 2
        ok(egal(w * w, (h / 2) ** 2 + (2 * r) ** 2) and egal(V(h), math.pi * r * r * h), "V(h) = πr²h")
        ok(abs((V(h + 1e-6) - V(h - 1e-6)) / 2e-6 - dV(h)) < 1e-4, "V'(h)")
        ok((dV(h) > 0) == (h < ideal), "signe de V'")
        t = h / ideal
        ok(egal(V(h), math.pi * w**3 / (6 * math.sqrt(3)) * (3 * t - t**3)), "V en fonction de t")
        ok(egal(V(h) / V(ideal), (3 * t - t**3) / 2) and t < math.sqrt(3), "quotient")
    r = math.sqrt(w * w - ideal**2 / 4) / 2
    ok(0 < ideal < 2 * w and abs(dV(ideal)) < 1e-9, "maximum")
    ok(egal((2 * r) ** 2, 2 * w * w / 3) and egal(ideal, math.sqrt(2) * 2 * r), "h = √2 × 2r")
ecrit(math.sqrt(2), "1.4", "√2")
q = lambda t: (3 * t - t**3) / 2
ok((3 * F("0.9"), F("0.9") ** 3, 3 * F("1.1"), F("1.1") ** 3) == (F("2.7"), F("0.729"), F("3.3"), F("1.331")), "étapes")
ok(q(F("0.9")) == F("0.9855") and q(F("1.1")) == F("0.9845"), "0.9855 et 0.9845")
present("0.9855", "t = 0.9")
present("0.9845", "t = 1.1")
ok(all(0 < 1 - q(t) < F(2, 100) for t in (F("0.9"), F("1.1"))), "moins de 2 % de perte")
ok(all(abs(100 * (1 - q(t)) - F("1.5")) <= F("0.05") for t in (F("0.9"), F("1.1"))), "environ 1.5 %")

print(f"{nb} assertions passées")
