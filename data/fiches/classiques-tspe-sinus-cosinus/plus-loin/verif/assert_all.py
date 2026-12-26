"""Une assertion par résultat des corrigés de « Fonctions trigonométriques · Pour aller plus loin »."""
import io
import re
from contextlib import redirect_stdout
from fractions import Fraction as F
from math import acos, asin, atan, atan2, cos, degrees, hypot, pi, radians, sin, sqrt, tan
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
LANGUES = (("md", "sol"), ("en", "sol-en"))
nb = 0


def ok(cond, nom):
    global nb
    assert cond, nom
    nb += 1


def proche(a, b, nom, e=1e-9):
    ok(abs(a - b) < e, f"{nom} : {a} ≠ {b}")


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf-8")


def der(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def dans(a, b, n=400):
    return [a + (b - a) * k / n for k in range(1, n)]


# ── P01 : la fonction tangente ──────────────────────────────────────────────
proche(tan(pi / 6), 1 / sqrt(3), "P01 1a π/6")
proche(tan(pi / 4), 1, "P01 1a π/4")
proche(tan(pi / 3), sqrt(3), "P01 1a π/3")
for x in dans(-1.5, 1.5):
    proche(tan(-x), -tan(x), "P01 1b")
    proche(tan(x + pi), tan(x), "P01 1c", 1e-9 * (1 + tan(x) ** 2))
    proche(cos(x + pi), -cos(x), "P01 1c cos")
    proche(sin(x + pi), -sin(x), "P01 1c sin")
    k = 1 / cos(x)
    ok(k > 0, "P01 1d k > 0")
    proche(k * sin(x), tan(x), "P01 1d")
    proche(1 / cos(x) ** 2, 1 + tan(x) ** 2, "P01 2a égalité")
    if abs(x) < 1.3:
        proche(der(tan, x), 1 + tan(x) ** 2, "P01 2a dérivée", 1e-6)
        proche(der(lambda t: 1 + tan(t) ** 2, x), 2 * tan(x) * (1 + tan(x) ** 2), "P01 3a", 1e-4)
    ok((tan(x) >= x) if x >= 0 else (tan(x) <= x), "P01 3c")
ok(tan(pi / 2 - 1e-8) > 1e7 and tan(-pi / 2 + 1e-8) < -1e7, "P01 2c limites")
proche(tan(3 * pi / 4), -1, "P01 2d")
for m in (-50, -1, 0, 0.1, 3, 1000):
    a = atan(m)
    ok(-pi / 2 < a < pi / 2 and abs(tan(a) - m) < 1e-6, "P01 4a")
    ok(all(abs(tan(a + k * pi) - m) < 1e-4 * (1 + m * m) for k in range(-4, 5)), "P01 4b")
proche(atan(1 / sqrt(3)), pi / 6, "P01 4c")
ok(round(atan(0.1), 4) == 0.0997 and round(degrees(atan(0.1)), 1) == 5.7, "P01 4d")
d = lambda t: 100 * tan(pi * t / 6)  # noqa: E731
dp = lambda t: 100 * pi / 6 * (1 + tan(pi * t / 6) ** 2)  # noqa: E731
ok(F(2, 12) == F(1, 6), "P01 5a vitesse angulaire")
ok(all(abs(der(d, t) - dp(t)) < 1e-3 for t in dans(0, 2.5)), "P01 5b")
ok(round(dp(0), 1) == 52.4 and round(dp(2), 1) == 209.4, "P01 5b valeurs")
proche(dp(2) / dp(0), 4, "P01 5b facteur 4")
ok(d(3 - 1e-9) > 1e10, "P01 5c")
v = lambda x: tan(x) - x  # noqa: E731
xs = dans(pi / 2 + 1e-6, 3 * pi / 2 - 1e-6, 5000)
ok(all(v(a) < v(b) for a, b in zip(xs, xs[1:])), "P01 6a croissante")
ok(all(abs(der(v, x) - tan(x) ** 2) < 1e-5 for x in dans(2, 4.2)), "P01 6a dérivée")
ok(v(pi / 2 + 1e-8) < -1e7 and v(3 * pi / 2 - 1e-8) > 1e7, "P01 6b")
ok(v(4.493) < 0 < v(4.494) and v(4.4935) > 0, "P01 6c arrondi 4.493")

# ── P02 : l'arc-en-ciel ─────────────────────────────────────────────────────
N = 4 / 3
R = lambda i, n=N: asin(sin(i) / n)  # noqa: E731
phi = lambda i, n=N: 4 * R(i, n) - 2 * i  # noqa: E731
psi = lambda i: pi + 2 * i - 6 * R(i)  # noqa: E731


def trajet(i, reflexions, n=N):
    """Déviation totale (sens des aiguilles) par tracé réel : cordes, réflexions, réfractions."""
    p, u, total = (-cos(i), sin(i)), (1.0, 0.0), 0.0

    def tourne(u, w):
        a = atan2(u[1], u[0]) - atan2(w[1], w[0])
        return a % (2 * pi)

    def refracte(u, normale, rapport):  # loi vectorielle, normale dans le sens de u
        c = u[0] * normale[0] + u[1] * normale[1]
        tg = (u[0] - c * normale[0], u[1] - c * normale[1])
        s2 = (rapport**2) * (tg[0] ** 2 + tg[1] ** 2)
        c2 = sqrt(1 - s2)
        return tuple(rapport * tg[k] + c2 * normale[k] for k in (0, 1))

    w = refracte(u, (-p[0], -p[1]), 1 / n)
    total += tourne(u, w)
    u, sommets = w, [p]
    for etape in range(reflexions + 1):
        t = -2 * (p[0] * u[0] + p[1] * u[1])
        p = (p[0] + t * u[0], p[1] + t * u[1])
        sommets.append(p)
        if etape < reflexions:
            c = u[0] * p[0] + u[1] * p[1]
            w = (u[0] - 2 * c * p[0], u[1] - 2 * c * p[1])
        else:
            w = refracte(u, p, n)
        total += tourne(u, w)
        u = w
    return total, sommets, u


for i in dans(0.001, 1.55, 100):
    r = R(i)
    proche(trajet(i, 1)[0], pi + 2 * i - 4 * r, "P02 1c tracé réel")
    proche(trajet(i, 2)[0], 2 * pi + 2 * i - 6 * r, "P02 6b tracé réel")
    proche((i - r) + (pi - 2 * r) + (i - r), pi + 2 * i - 4 * r, "P02 1c")
    proche(pi - (pi + 2 * i - 4 * r), phi(i), "P02 φ = π − D")
    proche(der(R, i), 3 * cos(i) / (4 * cos(r)), "P02 3a", 1e-6)
    proche(der(phi, i), 3 * cos(i) / cos(r) - 2, "P02 3b", 1e-6)
    proche(cos(r) ** 2, 7 / 16 + 9 / 16 * cos(i) ** 2, "P02 3c")
    ok((3 * cos(i) >= 2 * cos(r)) == (cos(i) ** 2 >= 7 / 27), "P02 3c équivalence")
    proche(der(psi, i), 2 - 9 * cos(i) / (2 * cos(r)), "P02 6b dérivée", 1e-6)
    proche(16 * cos(r) ** 2, 7 + 9 * cos(i) ** 2, "P02 6b carré")
    ok((4 * cos(r) >= 9 * cos(i)) == (cos(i) ** 2 <= 7 / 72), "P02 6b équivalence")
ok(F(9, 1) - F(9, 4) == F(27, 4) and 4 * F(7, 16) == F(7, 4) and 81 - 9 == 72, "P02 coefficients")

table = {}
for dossier in ("md", "en"):  # le tableau de l'énoncé, puis ses cases vides
    for ligne in re.findall(r"^ +\| \$\d+\$ .*$", lire(f"{dossier}/P02-guided.md"), re.M):
        c = [x.strip(" $") for x in ligne.strip(" |").split("|")]
        for i, r, f in (c[:3], c[3:]):
            table[int(i)] = (r, f)
            if r != "…":
                ok(abs(float(r) - degrees(R(radians(int(i))))) <= 0.05001, f"P02 table r({i})")
                ok(abs(float(f) - degrees(phi(radians(int(i))))) <= 0.05001, f"P02 table φ({i})")
    ok(sorted(table) == list(range(0, 91, 10)), "P02 table complète")
ok({i for i in table if table[i][0] == "…"} == {30, 60}, "P02 vides")
D = degrees
ok((round(D(R(radians(30))), 2), round(D(phi(radians(30))), 1)) == (22.02, 28.1), "P02 2a 30°")
ok((round(D(R(radians(60))), 2), round(D(phi(radians(60))), 1)) == (40.51, 42.0), "P02 2a 60°")
ok(round(4 * 22.02 - 60, 1) == 28.1 and round(4 * 40.51 - 120, 1) == 42.0, "P02 2a calculs affichés")
ok(round(0.75 * sqrt(3) / 2, 4) == 0.6495, "P02 2a sin r")
i0 = acos(sqrt(7 / 27))
ok(round(sqrt(7 / 27), 3) == 0.509, "P02 4a cos")
ok((round(D(i0), 2), round(D(R(i0)), 2), round(D(phi(i0)), 2)) == (59.39, 40.20, 42.03), "P02 4a")
ok(all(phi(x) < phi(i0) for x in dans(0, pi / 2) if abs(x - i0) > 1e-9), "P02 4a maximum")
ok((round(D(phi(radians(55))), 1), round(D(phi(radians(65))), 1)) == (41.6, 41.3), "P02 4b")
bande = [D(phi(radians(55 + k / 100))) for k in range(1001)]
ok(round(min(bande), 2) == 41.29 and round(max(bande), 2) == 42.03 and max(bande) - min(bande) < 1, "P02 4b écart")
ok(9 < D(phi(radians(20)) - phi(radians(10))) < 10, "P02 4b de 10° à 20°")
res = {}
for n in (N, 1.331, 1.343, 1.05, 1.9):
    m = acos(sqrt((n * n - 1) / 3))
    proche(der(lambda x: phi(x, n), m), 0, "P02 5a dérivée nulle", 1e-6)
    ok(all(phi(x, n) <= phi(m, n) + 1e-12 for x in dans(0, pi / 2)), "P02 5a maximum admis")
    res[n] = [D(m), D(R(m, n)), D(phi(m, n))]
ok(F(16, 9) - 1 == F(7, 9) and F(7, 9) / 3 == F(7, 27), "P02 5a retour à 7/27")
ok([round(res[1.331][0], 2), round(res[1.331][1], 2), round(res[1.331][2], 1)] == [59.53, 40.36, 42.4], "P02 5b rouge")
ok([round(res[1.343][0], 2), round(res[1.343][1], 2), round(res[1.343][2], 1)] == [58.83, 39.58, 40.6], "P02 5b violet")
ok(round(res[1.331][2], 2) == 42.37 and round(res[1.343][2], 2) == 40.65, "P02 5b centièmes")
ok(round(res[1.331][2] - res[1.343][2], 1) == 1.7, "P02 5b largeur")
i2 = acos(sqrt(7 / 72))
ok((round(D(i2), 2), round(D(R(i2)), 2), round(D(psi(i2)), 1)) == (71.83, 45.45, 51.0), "P02 6b")
ok(all(psi(x) >= psi(i2) for x in dans(0, pi / 2)), "P02 6b minimum")
ok(all(-1e-12 <= phi(x) for x in dans(0, pi / 2)) and D(phi(i0)) < 43 < 50 < D(psi(i2)), "P02 6c bande sombre")


# Figures de P02 : coordonnées relues dans l'énoncé
def points(bloc):
    return {m[1]: (float(m[2]), float(m[3])) for m in re.finditer(r"^\s*(\w+) = point\((-?[\d.]+), (-?[\d.]+)", bloc, re.M)}


def vec(p, q):
    return (q[0] - p[0], q[1] - p[1])


def ecart(u, w):
    return D(acos(max(-1, min(1, (u[0] * w[0] + u[1] * w[1]) / hypot(*u) / hypot(*w)))))


for dossier in ("md", "en"):
    goutte, ciel = re.findall(r"```figure\n(.*?)```", lire(f"{dossier}/P02-guided.md"), re.S)
    p = points(goutte)
    A, B, C, O = p["A"], p["B"], p["C"], p["O"]
    ok(all(abs(hypot(*q) - 1) < 1e-3 for q in (A, B, C)), "figure goutte : A, B, C sur le cercle")
    i, r = ecart(vec(A, p["P"]), vec(O, A)), ecart(vec(A, O), vec(A, B))
    proche(i, 45, "figure goutte : i", 0.02)
    proche(sin(radians(i)), N * sin(radians(r)), "figure goutte : réfraction en A", 1e-3)
    proche(ecart(vec(B, A), vec(B, O)), ecart(vec(B, C), vec(B, O)), "figure goutte : réflexion en B", 0.02)
    proche(ecart(vec(C, B), vec(C, O)), r, "figure goutte : r en C", 0.02)
    proche(ecart(vec(C, p["W"]), vec(O, C)), i, "figure goutte : i en C", 0.02)
    proche(ecart(vec(C, p["W"]), (-1, 0)), 4 * r - 2 * i, "figure goutte : φ", 0.1)
    q = points(ciel)
    E, G, X = q["E"], q["G"], q["X"]
    ok(abs(vec(q["P1"], G)[0] * X[1] - vec(q["P1"], G)[1] * X[0]) < 1e-2, "figure ciel : rayons parallèles")
    f, s = ecart(vec(E, G), vec(E, X)), ecart((1, 0), vec(E, X))
    proche(f, 42, "figure ciel : φ", 0.1)
    proche(s, 14, "figure ciel : s", 0.1)
    proche(ecart((1, 0), vec(E, G)), f - s, "figure ciel : hauteur φ − s", 0.02)
    proche(ecart(vec(G, E), vec(G, q["P1"])), f, "figure ciel : φ en G", 0.02)
    for nom in ("guided", "autonomous"):
        c = points(re.search(r"```figure\n(.*?)```", lire(f"{dossier}/P01-{nom}.md"), re.S)[1])
        proche(hypot(*c["M"]), 1, "figure cercle : M", 1e-3)
        proche(c["T"][1], c["M"][1] / c["M"][0], "figure cercle : T", 1e-3)

# ── P03 : le signal carré ───────────────────────────────────────────────────
S = lambda n, x: 4 / pi * sum(sin(m * x) / m for m in range(1, 2 * n, 2))  # noqa: E731
Sp = lambda n, x: 4 / pi * sum(cos(m * x) for m in range(1, 2 * n, 2))  # noqa: E731
for n in (1, 2, 3, 4, 7):
    for x in dans(-3.1, 3.1, 60):
        proche(S(n, -x), -S(n, x), "P03 1a impaire")
        proche(S(n, x + 2 * pi), S(n, x), "P03 1a période")
        proche(S(n, pi - x), S(n, x), "P03 1b")
        proche(2 * sin(x) * Sp(n, x), 4 / pi * sin(2 * n * x), "P03 3c")
        proche(der(lambda t: S(n, t), x), Sp(n, x), "P03 dérivée", 1e-6)
        for m in range(-5, 6):
            proche(2 * sin(x) * cos(m * x), sin((m + 1) * x) - sin((m - 1) * x), "P03 3a")
    for x in dans(0, pi, 50):
        proche(Sp(n, x), 2 / pi * sin(2 * n * x) / sin(x), "P03 3c quotient", 1e-7)
    zeros = [j * pi / (2 * n) for j in range(1, 2 * n)]
    ok(len(zeros) == 2 * n - 1 and all(0 < z < pi and abs(Sp(n, z)) < 1e-9 for z in zeros), "P03 5a")
    fin = [Sp(n, x) for x in dans(0, pi, 9973)]
    ok(sum(a * b < 0 for a, b in zip(fin, fin[1:])) == 2 * n - 1, "P03 5a aucun autre zéro")
    ok(all(Sp(n, x) > 0 for x in dans(0, pi / (2 * n))), "P03 5b croissante")
    if n >= 2:
        ok(all(Sp(n, x) < 0 for x in dans(pi / (2 * n), pi / n)), "P03 5b décroissante")
ok([round(S(n, pi / 2), 3) for n in (1, 2, 3, 4)] == [1.273, 0.849, 1.103, 0.922], "P03 2a")
ok(abs(S(10**5, pi / 2) * pi / 4 - pi / 4) < 1e-5, "P03 2b")
proche(Sp(2, 0), 8 / pi, "P03 4b dérivée en 0")
proche(S(2, pi / 4), 8 * sqrt(2) / (3 * pi), "P03 4b maximum")
proche(S(2, pi / 2), 8 / (3 * pi), "P03 4b fin")
ok(round(S(2, pi / 4), 3) == 1.2 and round(S(2, pi / 2), 3) == 0.849, "P03 4b arrondis")
ok(all((Sp(2, x) > 0) == (x < pi / 4) for x in dans(0, pi / 2, 401)), "P03 4b signe")

attendu = {1: 1.2732, 2: 1.2004, 3: 1.1884, 5: 1.1823, 10: 1.1798, 50: 1.1790}
for enonce, corrige in LANGUES:
    prog = re.search(r"```python\n(.*?)```", lire(f"{enonce}/P03-guided.md"), re.S)[1]
    ligne = re.search(r"```python\n(.*?)```", lire(f"{corrige}/P03-guided.md"), re.S)[1]
    prog = "\n".join(x[6:] for x in prog.split("\n"))
    ok("s = s + ............" in prog, "P03 6a pointillés")
    prog = prog.replace("s = s + ............", ligne.strip())
    sortie = io.StringIO()
    with redirect_stdout(sortie):
        exec(compile(prog, "programme", "exec"), {})
    lu = {int(x.split()[0]): round(float(x.split()[1]), 4) for x in sortie.getvalue().splitlines()}
    ok(lu == attendu, f"P03 6a programme : {lu}")
    for n, h in attendu.items():
        ok(re.search(rf"\${n}\$ \| \${h:.4f}\$", lire(f"{corrige}/P03-guided.md")), "P03 6a table")
h = [S(n, pi / (2 * n)) for n in range(1, 400)]
ok(all(a > b for a, b in zip(h, h[1:])), "P03 6b décroissante (admis)")
pas = 20000  # limite admise : (2/π) ∫ sin t / t de 0 à π, contrôle numérique
limite = 2 / pi * sum(sin(t) / t for t in (pi * (k + 0.5) / pas for k in range(pas))) * pi / pas
ok(round(limite, 5) == 1.17898 and min(h) > limite > 1.17, "P03 6b limite (admise)")
ok(pi / 32 < 0.1 < pi / 30 and round(5 * pi, 1) == 15.7, "P03 6c")
ok(3 * 440 == 1320 and 5 * 440 == 2200, "P03 6d")

# ── Français et anglais : mêmes formules ────────────────────────────────────
for a, b in (("md", "en"), ("sol", "sol-en")):
    for f in sorted((ICI / a).glob("*.md")):
        t, u = lire(f"{a}/{f.name}"), lire(f"{b}/{f.name}")
        nues = [sorted(re.findall(r"\$\$.*?\$\$", re.sub(r"```.*?```", "", x, flags=re.S), re.S)) for x in (t, u)]
        ok(nues[0] == nues[1], f"{f.name} : formules centrées identiques")
        ok(len(re.findall(r"(?m)^ *(\d\.|[a-f]\.)", t)) == len(re.findall(r"(?m)^ *(\d\.|[a-f]\.)", u)), f"{f.name} : questions")

print(f"✅ {nb} assertions passées")
