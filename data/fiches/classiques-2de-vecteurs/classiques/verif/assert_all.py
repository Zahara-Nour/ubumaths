"""Vérification des résultats des corrigés — « Vecteurs · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes formules) : coordonnées et
combinaisons de vecteurs en Fraction, cas généraux sur des tirages quelconques, figures relues dans les
fichiers .md et confrontées aux calculs, parité des formules entre le français et l'anglais.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import random
import re
from fractions import Fraction as F
from math import asin, degrees, hypot, isclose, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
random.seed(2026)
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text(encoding="utf-8")


def ecrit(nom, *textes):
    """Le résultat calculé est bien celui qui est imprimé, en français et en anglais."""
    for dossier in ("sol", "sol-en"):
        contenu = lire(dossier, nom)
        for t in textes:
            ok(t in contenu, f"{dossier}/{nom} : {t}")


# ── Vecteurs du plan ────────────────────────────────────────────────────────
def v(p, q):
    return (q[0] - p[0], q[1] - p[1])


def k(c, u):
    return (c * u[0], c * u[1])


def s(*us):
    return (sum(u[0] for u in us), sum(u[1] for u in us))


def opp(u):
    return (-u[0], -u[1])


def mil(p, q):
    return (F(p[0] + q[0]) / 2, F(p[1] + q[1]) / 2)


def det(u, w):
    return u[0] * w[1] - u[1] * w[0]


def scal(u, w):
    return u[0] * w[0] + u[1] * w[1]


def n2(u):
    return u[0] ** 2 + u[1] ** 2


def alignes(*ps):
    return all(det(v(ps[0], ps[1]), v(ps[0], p)) == 0 for p in ps[2:])


def aire(*ps):
    return abs(sum(det(ps[i], ps[(i + 1) % len(ps)]) for i in range(len(ps)))) / F(2)


def inter(p, q, r, t):
    """Point commun de (pq) et (rt)."""
    a = F(det(v(p, r), v(r, t)), det(v(p, q), v(r, t)))
    return s(p, k(a, v(p, q)))


def hasard(n=9):
    return (F(random.randint(-n, n)), F(random.randint(-n, n)))


def triangle():
    while True:
        a, b, c = hasard(), hasard(), hasard()
        if det(v(a, b), v(a, c)) != 0:
            return a, b, c


O = (0, 0)
demi, tiers = F(1, 2), F(1, 3)


# ── C01 · Varignon ──────────────────────────────────────────────────────────
def milieux(a, b, c, d):
    return mil(a, b), mil(b, c), mil(c, d), mil(d, a)


A, B, C, D = (0, 0), (8, 2), (6, 8), (2, 6)
I, J, K, L = milieux(A, B, C, D)
ok((I, J, K, L) == ((4, 1), (7, 5), (4, 7), (1, 3)), "C01 milieux")
ok(v(I, J) == (3, 4) == v(L, K), "C01 IJ = LK")
ok(v(A, C) == (6, 8) and v(B, D) == (-6, 4) and n2(v(A, C)) == 100 and n2(v(B, D)) == 52 == 4 * 13, "C01 diagonales")
perim = sum(hypot(*v(p, q)) for p, q in ((I, J), (J, K), (K, L), (L, I)))
ok(isclose(perim, 10 + 2 * sqrt(13)) and round(perim, 1) == 17.2, "C01 périmètre")
ok(aire(A, B, C, D) == 36 and aire(I, J, K, L) == 18, "C01 aires 36 et 18")
E_, F_, G_ = (8, 0), (8, 8), (0, 8)
coins = [aire(A, E_, B), aire(B, F_, C), aire(C, G_, D), aire(A, G_, D)]
ok(coins == [8, 6, 6, 8] and 64 - sum(coins) == 36, "C01 découpage du carré")
ecrit("C01-guided", "$I(4\\,;1)$, $J(7\\,;5)$, $K(4\\,;7)$", "10+2\\sqrt{13}\\approx17.2", "~S=64-28=36~", "$B(7\\,;2)$, $C(7\\,;8)$")

for _ in range(200):
    a, b, c, d = (hasard() for _ in range(4))
    i, j, m, l = milieux(a, b, c, d)
    ok(v(i, j) == k(demi, v(a, c)) == v(l, m) and v(j, m) == k(demi, v(b, d)), "C01 théorème, cas général")
    # Losange <=> diagonales égales ; rectangle <=> diagonales perpendiculaires.
    ok((n2(v(i, j)) == n2(v(j, m))) == (n2(v(a, c)) == n2(v(b, d))), "C01 losange")
    ok((scal(v(i, j), v(j, m)) == 0) == (scal(v(a, c), v(b, d)) == 0), "C01 rectangle")
    # Problème à l'envers : L est le milieu de [DA].
    pp, qq, rr = hasard(), hasard(), hasard()
    tt = s(pp, v(qq, rr))  # PQRT parallélogramme
    a2 = hasard()
    b2 = s(pp, v(a2, pp))
    c2 = s(qq, v(b2, qq))
    d2 = s(rr, v(c2, rr))
    ok(mil(d2, a2) == tt, "C01 à l'envers, cas général")


def convexe(*q):
    sg = [det(v(q[i], q[(i + 1) % 4]), v(q[(i + 1) % 4], q[(i + 2) % 4])) for i in range(4)]
    return all(x > 0 for x in sg) or all(x < 0 for x in sg)


faits = 0
while faits < 60:
    q = [hasard() for _ in range(4)]
    if not convexe(*q):
        continue
    faits += 1
    a, b, c, d = q
    i, j, m, l = milieux(*q)
    S = aire(*q)
    ok(aire(b, i, j) == aire(b, a, c) / 4 and aire(b, i, j) + aire(d, m, l) == S / 4, "C01 BIJ et DKL")
    ok(aire(a, i, l) + aire(c, j, m) == S / 4 and aire(i, j, m, l) == S / 2, "C01 aire moitié")
    ok(det(v(a, c), v(b, d)) != 0, "C01 convexe : jamais aplati")
ok(convexe(A, B, C, D), "C01 exemple convexe")
los, rec, car = ((-3, 0), (0, 1), (3, 0), (0, -1)), ((0, 0), (5, 0), (5, 2), (0, 2)), ((0, 0), (4, 0), (4, 4), (0, 4))
for q, est_los, est_rec in ((los, False, True), (rec, True, False), (car, True, True)):
    i, j, m, _l = milieux(*q)
    ok((n2(v(i, j)) == n2(v(j, m))) == est_los and (scal(v(i, j), v(j, m)) == 0) == est_rec, "C01 cas particuliers")
A2 = (1, 0)
B2 = s(I, v(A2, I))
C2 = s(J, v(B2, J))
D2 = s(K, v(C2, K))
ok((B2, C2, D2) == ((7, 2), (7, 8), (1, 6)) and mil(D2, A2) == (1, 3) == L, "C01 à l'envers, exemple")
ok(v(A2, I) == (3, 1) and v(B2, J) == (0, 3) and v(C2, K) == (-3, -1), "C01 vecteurs AI, BJ, CK")

# ── C02 · Thalès ────────────────────────────────────────────────────────────
for _ in range(150):
    a, b, c = triangle()
    x = F(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 9))
    y = F(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 9))
    m, n = s(a, k(x, v(a, b))), s(a, k(y, v(a, c)))
    ok(v(m, n) == s(k(y, v(a, c)), k(-x, v(a, b))), "C02 MN en fonction de x et y")
    ok((det(v(m, n), v(b, c)) == 0) == (x == y), "C02 parallèles si et seulement si x = y")
    n_ = s(a, k(x, v(a, c)))
    ok(v(m, n_) == k(x, v(b, c)), "C02 réciproque, MN = xBC")
    ok(n2(v(a, m)) == x**2 * n2(v(a, b)) and n2(v(m, n_)) == x**2 * n2(v(b, c)), "C02 rapports de longueurs")
    # Outil : pu = qv, u et v non colinéaires, force p = q = 0 (déterminant du système non nul).
    u, w = v(a, b), v(a, c)
    p_, q_ = random.randint(-5, 5), random.randint(-5, 5)
    ok((k(p_, u) == k(q_, w)) == (p_ == q_ == 0), "C02 outil")
    # Partage en trois et en cinq : la parallèle à (GB) passant par le premier point.
    for nb, i in ((3, 1), (3, 2), (5, 1)):
        e = s(a, k(F(i, nb), v(a, c)))
        ok(inter(a, b, e, s(e, v(c, b))) == s(a, k(F(i, nb), v(a, b))), f"C02 partage {i}/{nb}")
ok((3 - 3, -1 + 1) == (0, 0), "C02 exemple de l'outil : a = 3, b = -1")
for x, y in ((demi, demi), (-demi, -demi), (demi, -demi), (-demi, demi)):
    a, b, c = (3, 4), (0, 0), (8, 0)
    m, n = s(a, k(x, v(a, b))), s(a, k(y, v(a, c)))
    ok(4 * n2(v(a, m)) == n2(v(a, b)) and 4 * n2(v(a, n)) == n2(v(a, c)), "C02 piège, longueurs")
    ok((det(v(m, n), v(b, c)) == 0) == (x * y > 0), "C02 piège, signes")
    if (x, y) == (demi, -demi):
        ok(v(m, n) == s(k(-demi, v(a, c)), k(-demi, v(a, b))), "C02 piège, MN")
ecrit("C02-guided", "~a=3~", "~b=-1~", "$k=-\\dfrac{1}{2}$", "\\overrightarrow{AR}=\\dfrac{1}{3}\\overrightarrow{AB}")
ecrit("C02-autonomous", "\\overrightarrow{AR}=\\dfrac{1}{5}\\overrightarrow{AB}", "$x=-\\dfrac{1}{2}$")

# ── C03 · Trapèze ───────────────────────────────────────────────────────────
A, B, C, D = (0, 0), (12, 0), (6, 6), (2, 6)
Pt, Ot, I, J = (F(9, 2), F(9, 2)), (3, 9), mil(A, B), mil(C, D)
ok(v(A, D) == (2, 6) and v(A, Ot) == (3, 9) == k(F(3, 2), v(A, D)), "C03 O sur (AD)")
ok(v(B, C) == (-6, 6) and v(B, Ot) == (-9, 9) == k(F(3, 2), v(B, C)), "C03 O sur (BC)")
ok(v(A, C) == (6, 6) and v(A, Pt) == k(F(3, 4), v(A, C)), "C03 P sur (AC)")
ok(v(B, D) == (-10, 6) and v(B, Pt) == (F(-15, 2), F(9, 2)) == k(F(3, 4), v(B, D)), "C03 P sur (BD)")
ok(inter(A, D, B, C) == Ot and inter(A, C, B, D) == Pt, "C03 intersections")
ok(I == (6, 0) and J == (4, 6), "C03 I et J")
ok(v(Ot, I) == (3, -9) == k(3, v(Ot, J)) and v(Ot, J) == (1, -3), "C03 OI = 3 OJ")
ok(v(Ot, Pt) == (F(3, 2), F(-9, 2)) == k(F(3, 2), v(Ot, J)), "C03 OP = 1.5 OJ")
ecrit("C03-guided", "$I(6\\,;0)$", "$J(4\\,;6)$", "=1.5\\overrightarrow{OJ}", "=0.75\\overrightarrow{BD}", "~r=s=-k~", "~m=n=k~")
for _ in range(150):
    a, b, d = triangle()
    r = F(random.randint(1, 12), random.randint(1, 12))
    c = s(d, k(r, v(a, b)))
    i, j, p = mil(a, b), mil(c, d), inter(a, c, b, d)
    ok(v(p, c) == k(-r, v(p, a)) and v(p, d) == k(-r, v(p, b)) and v(p, j) == k(-r, v(p, i)), "C03 point P")
    ok(s(v(p, a), v(p, b)) == k(2, v(p, i)), "C03 PA + PB = 2PI")
    if r == 1:
        ok(p == mil(i, j) and det(v(a, d), v(b, c)) == 0, "C03 parallélogramme")
        continue
    o = inter(a, d, b, c)
    ok(v(o, d) == k(r, v(o, a)) and v(o, c) == k(r, v(o, b)) and v(o, j) == k(r, v(o, i)), "C03 point O")
    ok(i != j and alignes(o, i, p, j) and alignes(i, j, o, p), "C03 alignement")
    # Règle seule : d coupe (OA) et (OB) entre O et (AB).
    t = F(random.randint(1, 9), 10)
    d_, c_ = s(o, k(t, v(o, a))), s(o, k(t, v(o, b)))
    ok(inter(o, inter(a, c_, b, d_), a, b) == mil(a, b), "C03 règle seule")
    ok(n2(v(d_, c_)) < n2(v(a, b)), "C03 CD plus petite que AB")
a, b, d = (0, 0), (5, 1), (2, 4)
c = s(d, v(a, b))
ok(inter(a, c, b, d) == mil(mil(a, b), mil(c, d)), "C03 k = 1 : P milieu de [IJ]")


# ── C04 · Trésor ────────────────────────────────────────────────────────────
def gauche(u):
    return (-u[1], u[0])


def droite(u):
    return (u[1], -u[0])


ok(gauche((3, 1)) == (-1, 3) and droite((3, 1)) == (1, -3) == opp(gauche((3, 1))), "C04 exemple de l'outil")
chene, pin = (0, 0), (10, 0)


def piquets(g, au_chene, au_pin):
    m, n = s(chene, au_chene(v(g, chene))), s(pin, au_pin(v(g, pin)))
    return m, n, mil(m, n)


ok(piquets((2, -4), droite, gauche) == ((4, 2), (6, 8), (5, 5)), "C04 premier essai")
ok(v((2, -4), chene) == (-2, 4) and v((2, -4), pin) == (8, 4) and gauche((8, 4)) == (-4, 8), "C04 vecteurs du 1er essai")
ok(piquets((6, 2), droite, gauche) == ((-2, 6), (12, 4), (5, 5)), "C04 second essai")
ok(v((6, 2), chene) == (-6, -2) and v((6, 2), pin) == (4, -2) and gauche((4, -2)) == (2, 4), "C04 vecteurs du 2e essai")
for _ in range(150):
    x, y = hasard(20)
    u = hasard()
    for tour in (gauche, droite):
        ok(n2(tour(u)) == n2(u) and scal(tour(u), u) == 0, "C04 même norme, angle droit")
    ok(det(u, gauche(u)) >= 0 >= det(u, droite(u)), "C04 sens des quarts de tour")
    ok(piquets((x, y), droite, gauche) == ((-y, x), (10 + y, 10 - x), (5, 5)), "C04 cas général")
    ok(piquets((x, y), gauche, droite) == ((y, -x), (10 - y, x - 10), (5, -5)), "C04 droite et gauche échangées")
    ok(piquets((x, y), droite, droite) == ((-y, x), (10 - y, x - 10), (5 - y, x - 5)), "C04 deux fois à droite")
T = (5, 5)
ok(n2(v(chene, T)) == 50 == n2(v(pin, T)) and v(pin, T) == (-5, 5) and n2(v(chene, pin)) == 100, "C04 triangle ATB")
ok(isclose(sqrt(50), 5 * sqrt(2)) and round(sqrt(50), 2) == 7.07 and round(10 * sqrt(50)) == 71, "C04 71 pas")
ok(s(k(5, (1, 0)), k(5, gauche((1, 0)))) == T, "C04 trajet 50 pas, quart de tour à gauche, 50 pas")
for nom in ("C04-guided", "C04-autonomous"):
    ecrit(nom, "$T(5\\,;5)$", "$T'(5\\,;-5)$", "$(5-y\\,;x-5)$", "~71~", "\\approx7.07")

# ── C05 · Rivière ───────────────────────────────────────────────────────────
c_, fort = F(3, 5), F(5, 4)
ok(c_**2 + 1 == F(34, 25) == F("1.36") and round(sqrt(1.36), 2) == 1.17, "C05 norme de w")
ok(40 * c_ == 24 and 24**2 + 40**2 == 2176 and round(sqrt(2176), 1) == 46.6, "C05 arrivée et distance")
ok(1 - c_**2 == F("0.64") == F("0.8") ** 2 and 40 / F("0.8") == 50, "C05 en face, 50 s")
ok(round(degrees(asin(0.6))) == 37, "C05 angle du cap")
ok(fort**2 == F("1.5625") > 1 and F("0.75") ** 2 == F("0.5625") and 2 * F("0.75") == F("1.5"), "C05 carrés")


def derive(a, b):
    ok(a**2 + b**2 == 1, "C05 cap unitaire")
    return 40 * (a + fort) / b


caps = [(F(0), F(1)), (F("-0.6"), F("0.8")), (F("-0.8"), F("0.6")), (F("-0.96"), F("0.28"))]
ds = [derive(*cap) for cap in caps]
ok(ds[:3] == [50, F("32.5"), 30] and round(float(ds[3]), 1) == 41.4 and min(ds) == 30, "C05 quatre dérives")
ok(F("0.96") ** 2 == F("0.9216") and F("0.28") ** 2 == F("0.0784"), "C05 0.9216 + 0.0784")
ok([a + fort for a, _ in caps] == [F("1.25"), F("0.65"), F("0.45"), F("0.29")], "C05 dérives par seconde")
for _ in range(150):
    a, b = hasard()
    q34 = F(3, 4)
    ok((q34 * b - a) ** 2 + (q34 * a + b) ** 2 == fort**2 * (a**2 + b**2), "C05 identité")
    ok((q34 * b - a) ** 2 == F("0.5625") * b**2 - F("1.5") * a * b + a**2, "C05 développement")
    t = F(random.randint(-99, 99), 100)  # cap rationnel : ((1-t²)/(1+t²)) en ordonnée
    a, b = 2 * t / (1 + t**2), (1 - t**2) / (1 + t**2)
    ok(derive(a, b) >= 30 and (derive(a, b) == 30) == (t == F(-1, 2)), "C05 minimum 30 m")
    ok(0 < b <= 1 and 40 / b >= 40, "C05 durée minimale 40 s")
for nom in ("C05-guided", "C05-autonomous"):
    ecrit(nom, "(24\\,;40)", "~50~ s", "=32.5$ m", "=30$ m", "\\approx41.4$ m", "$37^\\circ$")
ecrit("C05-guided", "\\sqrt{2176}\\approx46.6", "\\sqrt{1.36}\\approx1.17")

# ── Figures : coordonnées relues dans les fichiers ──────────────────────────
NB = r"(-?[\d.]+)"


def figures(dossier, nom):
    return re.findall(r"^ *```figure\n(.*?)^ *```$", lire(dossier, nom), flags=re.S | re.M)


def noms(fig):
    pts = {n: (float(x), float(y)) for n, x, y in re.findall(rf"^ *([A-Z]) = point\({NB}, {NB},", fig, flags=re.M)}
    return pts


def traits(fig, mot):
    motif = rf"^ *{mot}\(point\({NB}, {NB}, visible=faux\), point\({NB}, {NB}, visible=faux\)"
    return [((float(a), float(b)), (float(c), float(d))) for a, b, c, d in re.findall(motif, fig, flags=re.M)]


def pres(u, w, tol=2e-3):
    return hypot(*v(u, w)) < tol


def quatre_milieux(P):
    return all(pres(P[m], mil(P[a], P[b])) for m, a, b in (("I", "A", "B"), ("J", "B", "C"), ("K", "C", "D"), ("L", "D", "A")))


toutes = 0
for md, sol in (("md", "sol"), ("en", "sol-en")):
    for var in ("guided", "autonomous"):
        f1, f2, f3, f4, f5 = (figures(md, f"C0{i}-{var}") for i in range(1, 6))
        g1, g2, g3, g4, g5 = (figures(sol, f"C0{i}-{var}") for i in range(1, 6))
        ok([len(x) for x in (f1, f2, f3, f4, f5)] == [1, 1, 1, 2, 1], "nombre de figures d'énoncé")
        ok([len(x) for x in (g1, g2, g3, g4, g5)] == [2, 3 if var == "guided" else 2, 1, 1, 2], "nombre de figures de corrigé")
        for fig in f1 + f2 + f3 + f4 + f5 + g1 + g2 + g3 + g4 + g5:
            toutes += 1
            ok(len(set(re.findall(r'(?:couleur|remplissage)="(\w+)"', fig)) - {"noir", "gris"}) <= 4, "4 couleurs au plus")
            x0, x1, y0, y1 = (float(t) for t in re.search(rf"fenetre: {NB} ; {NB} ; {NB} ; {NB}", fig).groups())
            ok(all(x0 <= float(x) <= x1 and y0 <= float(y) <= y1 for x, y in re.findall(rf"point\({NB}, {NB}", fig)), "points dans la fenêtre")
        P = noms(f1[0])
        ok(quatre_milieux(P) and P["C"] == (6, 8) and not traits(f1[0], "segment"), "C01 énoncé, milieux non reliés")
        P = noms(g1[0])
        ok(quatre_milieux(P) and not convexe(*(P[x] for x in "ABCD")), "C01 corrigé, quadrilatère à creux")
        ok(quatre_milieux(noms(g1[1])), "C01 corrigé, aires")
        P = noms(f2[0])
        ok(pres(v(P["A"], P["M"]), k(2 / 3, v(P["A"], P["B"]))) and pres(v(P["A"], P["N"]), k(2 / 3, v(P["A"], P["C"]))), "C02 énoncé")
        if var == "guided":
            P = noms(g2[0])
            ok(pres(v(P["A"], P["M"]), k(-0.5, v(P["A"], P["B"]))) and pres(v(P["A"], P["N"]), k(-0.5, v(P["A"], P["C"]))), "C02 papillon")
        P = noms(g2[-2])
        ok(pres(v(P["A"], P["M"]), k(0.5, v(P["A"], P["B"]))) and pres(v(P["A"], P["N"]), k(-0.5, v(P["A"], P["C"]))), "C02 piège")
        P = noms(g2[-1])
        nb, bout, coupes = (3, "G", (("E", "R", 1), ("F", "T", 2))) if var == "guided" else (5, "H", (("E", "R", 1),))
        for e, r, i in coupes:
            ok(pres(v(P["A"], P[e]), k(i / nb, v(P["A"], P[bout]))) and pres(v(P["A"], P[r]), k(i / nb, v(P["A"], P["B"]))), "C02 partage, figure")
            ok(abs(det(v(P[e], P[r]), v(P[bout], P["B"]))) < 1e-2, "C02 partage, parallèles")
        P = noms(f3[0])
        ok(pres(P["O"], (3, 9)) and pres(P["P"], (4.5, 4.5)) and pres(P["I"], (6, 0)) and pres(P["J"], (4, 6)), "C03 énoncé")
        ok(not any({p, q} == {P["O"], P["I"]} for p, q in traits(f3[0], "segment")), "C03 énoncé : (OI) non tracée")
        P = noms(g3[0])
        F3 = {n: (F(x).limit_denominator(1000), F(y).limit_denominator(1000)) for n, (x, y) in P.items()}
        ok(pres(inter(F3["A"], F3["C"], F3["B"], F3["D"]), P["P"]), "C03 règle, P")
        ok(alignes(F3["O"], F3["D"], F3["A"]) and alignes(F3["O"], F3["C"], F3["B"]) and P["C"][1] == P["D"][1] == 4, "C03 règle, C et D")
        ok(pres(inter(F3["O"], inter(F3["A"], F3["C"], F3["B"], F3["D"]), F3["A"], F3["B"]), P["I"]), "C03 règle, I")
        p_reel = re.search(rf"P = point\({NB}, {NB},", g3[0]).groups()
        ok(pres(tuple(map(float, p_reel)), inter(F3["A"], F3["C"], F3["B"], F3["D"])), "C03 règle, P dessiné")
        ok(noms(f4[0]) == {"A": (0, 0), "B": (10, 0), "G": (2, -4)} and not traits(f4[0], "vecteur"), "C04 énoncé sans piquets")
        ok([q for _, q in traits(f4[1], "vecteur")] == [(3, 1), (-1, 3), (1, -3)], "C04 outil, figure")
        P = noms(g4[0])
        ok((P["M"], P["N"], P["T"]) == ((4, 2), (6, 8), (5, 5)), "C04 essai, figure")
        ok({(P["G"], P["A"]), (P["G"], P["B"]), (P["A"], P["M"]), (P["B"], P["N"])} == set(traits(g4[0], "vecteur")), "C04 essai, vecteurs")
        ok(len(traits(f5[0], "vecteur")) == 5 and "w⃗" not in f5[0], "C05 énoncé sans la somme")
        for fig, a, b in ((g5[0], 0, 10), (g5[1], -6, 8)):
            ok(traits(fig, "vecteur") == [((0, 0), (a, b)), ((a, b), (a + 6, b)), ((0, 0), (a + 6, b))], "C05 somme, à l'échelle 10")
ok(toutes == 2 * (6 * 2 + 9 + 8), "toutes les figures ont été lues")

# ── Parité français / anglais, renvois, notation ────────────────────────────
def formules(t):
    t = re.sub(r"^ *```figure.*?^ *```$", "", t, flags=re.S | re.M)
    return sorted(re.findall(r"\$\$.+?\$\$|\$.+?\$|~.+?~", t, flags=re.S))


def script(fig):
    return [re.sub(r'"[^"]*[a-zàâéèêîô]{3,}[^"]*"', '""', x) for x in fig.split("---\n")[1].splitlines() if "texte(" not in x]


cles = [f"{e['key']}-{var}" for e in json.loads((DIR / "plan.json").read_text())["exercises"] for var in ("guided", "autonomous")]
ok(len(cles) == 10, "dix énoncés")
for nom in cles:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        tf, te = lire(fr, nom), lire(en, nom)
        ok(formules(tf) == formules(te), f"{nom} mêmes formules {fr}/{en} : {set(formules(tf)) ^ set(formules(te))}")
        ok([script(f) for f in figures(fr, nom)] == [script(f) for f in figures(en, nom)], f"{nom} mêmes figures {fr}/{en}")
        motif = r"^( *)(\d\.|[a-f]\.|-) "
        ok([m[0] for m in re.finditer(motif, tf, flags=re.M)] == [m[0] for m in re.finditer(motif, te, flags=re.M)], f"{nom} même plan {fr}/{en}")
        ok(not re.search(r"^ *\d\. [a-f]\. ", tf + te, flags=re.M), f"{nom} pas de « 1. a. »")
        for interdit in ("\\quad", "\\boxed", "\\phantom", "\\varphi", "\\varepsilon", "{,}", "barycent", "centre de gravité"):
            ok(interdit not in tf + te, f"{nom} sans {interdit}")
    ok(re.findall(r"^ *(?:\d|[a-f])\.", lire("md", nom), flags=re.M) == re.findall(r"^ *(?:\d|[a-f])\.", lire("sol", nom), flags=re.M), f"{nom} : une réponse par question")
print(f"{n_ok} assertions vérifiées")
