"""Vérification des résultats des corrigés — « Pour aller plus loin », convexité (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; celui de l'énoncé, à trous, doit
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import math
import random
import re
import textwrap
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
random.seed(1)
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def formules(chemin):
    """Formules centrées, dans l'ordre : elles doivent être les mêmes en français et en anglais."""
    return re.findall(r"\$\$(.*?)\$\$", lire(chemin), re.S)


def nombres(chemin):
    """Nombres écrits hors programmes et figures (comparaison français / anglais)."""
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


def q(rng=9):
    return F(random.randint(-40, 40), random.randint(1, rng))


def poids(n):
    bruts = [random.randint(0, 9) for _ in range(n - 1)] + [random.randint(1, 9)]
    return [F(b, sum(bruts)) for b in bruts]


# ── Français = anglais ──────────────────────────────────────────────────────
for cle in ("P01-guided", "P01-autonomous", "P02-guided"):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        ok(formules(a) == formules(b), f"{cle} {fr}/{en} mêmes formules centrées")
        ok(nombres(a) == nombres(b), f"{cle} {fr}/{en} mêmes nombres")
        ok(programmes(a) == programmes(b), f"{cle} {fr}/{en} mêmes programmes")

# ── P01 Jensen ──────────────────────────────────────────────────────────────
ok(F(1, 4) * 8 + F(3, 4) * 16 == 14, "P01 énoncé moyenne 14")
carre = lambda x: x * x  # noqa: E731
for _ in range(200):
    a, b, fa, fb = q(), q(), q(), q()
    if a == b:
        continue
    a, b = min(a, b), max(a, b)
    t = F(random.randint(0, 20), 20)
    m = (1 - t) * a + t * b
    ok(m - a == t * (b - a) and b - m == (1 - t) * (b - a) and a <= m <= b, "P01 1a")
    ok(fa + (fb - fa) / (b - a) * (m - a) == (1 - t) * fa + t * fb, "P01 1b ordonnée de la corde")
    ok(carre(m) <= (1 - t) * carre(a) + t * carre(b), "P01 1c (carré)")
p, xs, ys = [F(1, 4), F(1, 4), F(1, 2)], [-1, 1, 2], [1, 1, 4]
ok(ys == [x * x for x in xs], "P01 2 points sur la parabole")
G = sum(u * x for u, x in zip(p, xs)), sum(u * y for u, y in zip(p, ys))
ok(G == (1, F(5, 2)) and G[1] > G[0] ** 2, "P01 2 G(1 ; 5/2) au-dessus")
# à l'intérieur de ABC : à x = 1, entre B (y = 1) et la corde [AC] (y = x + 2 = 3)
ok(1 < G[1] < 1 + 2 and [x + 2 for x in (-1, 2)] == [1, 4], "P01 2b G dans le triangle")
for _ in range(200):
    n = random.randint(1, 7)
    w, x = poids(n), [q() for _ in range(n)]
    m = sum(u * v for u, v in zip(w, x))
    ok(sum(w) == 1 and min(x) <= m <= max(x), "P01 3a")
    ok(all(v * v >= m * m + 2 * m * (v - m) for v in x), "P01 3b tangente (carré)")
    pente = q()
    ok(sum(pente * (u * v - u * m) for u, v in zip(w, x)) == 0, "P01 3c le terme en f'(m) s'annule")
    e2 = sum(u * v * v for u, v in zip(w, x))
    ok(m * m <= e2 and -m * m >= -e2, "P01 3c-3d-4b")
    ok(sum(u * (v - m) ** 2 for u, v in zip(w, x)) == e2 - m * m, "P01 4c variance")
ok(F(1, 4) * 1 + F(1, 4) * 1 + F(1, 2) * 9 == 5 == F(1, 2) * 1 + F(1, 2) * 9, "P01 4 E(X²) = 5")
duree = [F(60, v) for v in (60, 90, 180)]
ok(duree == [1, F(2, 3), F(1, 3)] and sum(duree) == 2, "P01 5a durées")
ok(180 / sum(duree) == 90 and F(60 + 90 + 180, 3) == 110, "P01 5a vitesses")
for _ in range(200):
    n = random.randint(1, 7)
    v = [abs(q()) + F(1, 5) for _ in range(n)]
    lg = abs(q()) + 1
    w = n * lg / sum(lg / u for u in v)
    ok(1 / w == sum(1 / u for u in v) / n, "P01 5b")
    ok(w <= sum(v) / n, "P01 5c w ≤ m")
    L, S = sum(v), sum((u / 4) ** 2 for u in v)
    c = L / n
    ok(S == sum(u * u for u in v) / 16 >= L * L / (16 * n), "P01 6a")
    ok(S == L * L / (16 * n) + sum((u - c) ** 2 for u in v) / 16, "P01 6b")
    ok((S == L * L / (16 * n)) == (len(set(v)) == 1), "P01 6b cas d'égalité")
    ok(n * (c / 4) ** 2 == L * L / (16 * n), "P01 autonome 3 valeur atteinte")
    ok(all(u * u - (2 * c * u - c * c) == (u - c) ** 2 for u in v), "P01 autonome 3 identité")
    racines = sum(math.sqrt(u) for u in v) / n
    ok(racines <= math.sqrt(sum(v) / n) + 1e-12, "P01 7")
pas = 1e-4
for x in (0.5, 1.0, 2.0, 7.0):
    num = lambda f: (f(x + pas) - 2 * f(x) + f(x - pas)) / pas**2  # noqa: B023, E731
    ok(abs(num(math.sqrt) + 1 / (4 * x * math.sqrt(x))) < 1e-5, "P01 7 dérivée seconde de √")
    ok(abs(num(lambda u: 1 / u) - 2 / x**3) < 1e-4, "P01 5c dérivée seconde de 1/x")
ok((1 + 7) / 2 == 4 and math.sqrt((1 + 49) / 2) == 5, "P01 7 avec 1 et 49")

# ── P02 Newton ──────────────────────────────────────────────────────────────
# Figure de l'énoncé : f(x) = x²/2 - 1, x0 = 3
ok(3**2 / 2 - 1 == 3.5 and abs(3 - 3.5 / 3 - 1.8333) < 1e-4 and abs(math.sqrt(2) - 1.4142) < 1e-4, "P02 figure")
for _ in range(50):
    x = abs(q()) + F(1, 3)
    ok(x - (x * x - 2) / (2 * x) == (x + 2 / x) / 2 > 0, "P02 2a")

FN = {}
for enonce, corrige in (("md", "sol"), ("en", "sol-en")):
    e, s = programmes(f"{enonce}/P02-guided.md"), programmes(f"{corrige}/P02-guided.md")
    ok(len(e) == 2 and len(s) == 1, "P02 nombre de programmes")
    motif = r".+".join(re.escape(m) for m in re.split(r"\.{6,}", e[1]))
    ok("......" in e[1] and re.fullmatch(motif, s[0]), "P02 énoncé complété = corrigé")
    # Tableau de l'énoncé = sortie réelle du programme donné
    espace = {}
    exec(e[0], espace)  # noqa: S102 - code de la fiche elle-même
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        espace["ecarts"](6)
    affiche = [re.fullmatch(r"(\d) (\S+)e(-\d+)", li).groups() for li in sortie.getvalue().splitlines()]
    tableau = re.findall(r"\| \$(\d)\$ \| \$([\d.]+)\\times10\^\{(-\d+)\}\$ \|", lire(f"{enonce}/P02-guided.md"))
    ok(affiche == tableau and len(tableau) == 7, "P02 2b tableau des écarts")
    ok([int(li[2]) for li in tableau[2:]] == [-3, -6, -12, -25, -49], "P02 2b exposants")
    espace = {}
    exec(s[0], espace)  # noqa: S102
    FN[corrige] = espace["newton"]
    x5 = FN[corrige](5)
    ok(f"{x5:.20f}" == "0.79205996843067700142", "P02 4f newton(5)")

# 3) identité g(α) et inégalités, sur f(x) = (x-α)(x-β) + s(x-α) exact : f'' = 2, r = f'(α)
for _ in range(200):
    al, r = q(), abs(q()) + F(1, 4)
    f = lambda x: (x - al) ** 2 + r * (x - al)  # noqa: B023, E731
    fp = lambda x: 2 * (x - al) + r  # noqa: B023, E731
    M = 2 + abs(q())
    b = al + abs(q()) + 1
    a = al + (b - al) * F(random.randint(0, 20), 20)
    c = a - f(a) / fp(a)
    g = lambda x: f(x) - f(a) - fp(a) * (x - a) - M / 2 * (x - a) ** 2  # noqa: B023, E731
    ok(f(a) == fp(a) * (a - c) and al <= c <= a, "P02 3a-3b")
    ok(g(a) == 0 and all(g(al + (b - al) * F(i, 20)) <= 0 for i in range(21)), "P02 3c")
    ok(g(al) == fp(a) * (c - al) - M / 2 * (a - al) ** 2 <= 0, "P02 3d")
    ok(0 <= c - al <= M / (2 * r) * (a - al) ** 2, "P02 3e")
ok(all((F(1, 10**k)) ** 2 == F(1, 10 ** (2 * k)) for k in range(20)), "P02 3f")

getcontext().prec = 60
h = lambda x: x.exp() + x - 3  # noqa: E731
E1 = D(1).exp()
ok(h(D(0)) == -2 and h(D(1)) == E1 - 2 and round(E1 - 2, 2) == D("0.72"), "P02 4a h(0), h(1)")
ok(round(h(D("0.7")), 2) == D("-0.29"), "P02 4a h(0.7)")
bas, haut = D(0), D(1)
for _ in range(190):
    mil = (bas + haut) / 2
    bas, haut = (mil, haut) if h(mil) < 0 else (bas, mil)
alpha = bas
ok(D("0.7") < alpha < 1, "P02 4a encadrement")
ok(D(0).exp() + 1 == 2 and round(E1 / 4, 2) == D("0.68") and E1 / 4 < 1, "P02 4b r, M, K")
x, ecart = D(1), []
for n in range(6):
    ok(alpha <= x <= 1, "P02 4c x_n dans [α ; 1]")
    ecart.append(x - alpha)
    ok(ecart[n] <= D("0.3") ** (2**n), "P02 4d majorant")
    x = x - h(x) / (x.exp() + 1)
ok(all(0 <= ecart[n + 1] <= E1 / 4 * ecart[n] ** 2 <= ecart[n] ** 2 for n in range(5)), "P02 4c")
ok(D("0.3") ** 16 < D("4.4e-9") and D("0.3") ** 32 < D("1.9e-17"), "P02 4e")
ok(all((D("0.3") ** (2**n)) ** 2 == D("0.3") ** (2 ** (n + 1)) for n in range(4)), "P02 4d hérédité")
x5 = FN["sol"](5)
ok(x5.quantize(D("1e-16")) == D("0.7920599684306770"), "P02 4f arrondi de x_5")
app = D("0.7920599684306770")
ok(abs(app - alpha) < D("2e-17"), "P02 4f α à 2e-17 près")
ok(max(abs(app - x5), abs(app - (x5 - D("1.9e-17")))) < D("2e-17"), "P02 4f erreur démontrée")
ok(f"{D(2) ** -55:.1e}" == "2.8e-17" and f"{D(2) ** -56:.1e}" == "1.4e-17", "P02 4g valeurs")
ok(min(n for n in range(99) if D(2) ** -n < D("1.9e-17")) == 56, "P02 4g 56 étapes")
x = F(1)
for n in range(30):
    ok(x == F(1, 2**n) and x - x * x / (2 * x) == x / 2, "P02 5a")
    x = x - x * x / (2 * x)
ok(2**3 < 10 < 2**4, "P02 5b plus de trois étapes par décimale")

print(f"{nb} assertions vérifiées")
