"""Vérification des résultats — « Vecteurs · Pour aller plus loin » (Seconde), P01 Ceva et Ménélaüs.

Les résultats des corrigés sont recalculés en exact (Fraction) ET cherchés dans les textes, FR et EN.
Les théorèmes sont contrôlés sur des triangles tirés au hasard (graine fixe) ; les figures sont relues
à partir du script écrit dans les .md.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import random
import re
import textwrap
from fractions import Fraction as F
from math import dist
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
G, AU = ("guided",), ("autonomous",)
C = "P01"
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(d, v):
    return (ICI / d / f"{C}-{v}.md").read_text(encoding="utf8")


def cherche(dossiers, textes, vs):
    for t in textes:
        for d in dossiers:
            for v in vs:
                ok(t in lire(d, v), f"{d}/{C}-{v} : « {t} » absent")


def corrige(*t, v=VERSIONS):
    cherche(("sol", "sol-en"), t, v)


def enonce(*t, v=VERSIONS):
    cherche(("md", "en"), t, v)


def vec(nom):
    return r"\overrightarrow{" + nom + "}"


# ── Géométrie exacte ─────────────────────────────────────────────────────────
def V(m, n):
    return (n[0] - m[0], n[1] - m[1])


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def fois(k, u):
    return (k * u[0], k * u[1])


def place(m, n, t):
    """Point X de (MN) de nombre t, de M vers N : MX = t/(1+t) MN."""
    k = F(t) / (1 + F(t))
    return (m[0] + k * (n[0] - m[0]), m[1] + k * (n[1] - m[1]))


def nombre(m, x, n):
    """Nombre de X, de M vers N : MX = t XN."""
    u, v = V(m, x), V(x, n)
    assert det(u, v) == 0 and v != (0, 0)
    return F(u[0]) / v[0] if v[0] else F(u[1]) / v[1]


def inter(m, n, k, l):
    u, v = V(m, n), V(k, l)
    d = det(u, v)
    if d == 0:
        return None
    t = F(det(V(m, k), v)) / d
    return (m[0] + t * u[0], m[1] + t * u[1])


def aire(a, b, c):
    return abs(det(V(a, b), V(a, c))) / F(2)


# ── Structure et parité FR / EN ──────────────────────────────────────────────
def sans_blocs(t):
    return re.sub(r"^ *```.*?^ *```$", "", t, flags=re.S | re.M)


def numeros(t):
    res, q = [], None
    for ligne in sans_blocs(t).splitlines():
        if m := re.match(r"(\d)\.( |$)", ligne):
            q = m[1]
            res.append((q, ""))
        elif m := re.match(r"   ([a-f])\. ", ligne):
            res.append((q, m[1]))
    return res


def formules(t):
    t = sans_blocs(t).replace("{area}", "{aire}").replace(r"\text{if }", r"\text{si }").replace(r"\text{then }", r"\text{alors }")
    return [re.sub(r"\s+", " ", f) for f in re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", t, re.S)]


def figures(t):
    return [textwrap.dedent(c) for _, c in re.findall(r"^( *)```figure\n(.*?)^\1```$", t, re.S | re.M)]


PLAN = {"guided": ["abc", "abcd", "abc", "abc", "abcd", "abc"], "autonomous": ["ab", "", "ab", "ab"]}
for v in VERSIONS:
    ref = [(str(i), s) for i, l in enumerate(PLAN[v], 1) for s in ["", *l]]
    for d in ("md", "sol", "en", "sol-en"):
        t = lire(d, v)
        ok(numeros(t) == ref, f"{d} {v} numérotation {numeros(t)}")
        ok(not re.search(r"\\quad|\\boxed|\\phantom|barycent|centre de gravité|centroid|centre of gravity|∀|∃|\d,\d", sans_blocs(t)), f"{d} {v} interdit")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        fa, fb = formules(lire(a, v)), formules(lire(b, v))
        ok(len(fa) > 60 and sorted(fa) == sorted(fb), f"{v} formules {a}/{b} : {set(fa) ^ set(fb)}")
        na, nb_ = ([re.sub(r"(?m)^description:.*$", "", c) for c in figures(lire(x, v))] for x in (a, b))
        ok(na and na == nb_, f"{v} mêmes figures {a}/{b}")
        ok(all("description: " in c and "taille: " in c for x in (a, b) for c in figures(lire(x, v))), "description et taille")

# Les trois explications sont dans chaque variante, à l'identique
for d, marques in (("md", ("**Un outil nouveau", "**Comparer deux aires.**", "**Le théorème de Thalès avec")), ("en", ("**A new tool", "**Comparing two areas.**", "**Thales' theorem with"))):
    ta, tb = (re.sub(r"(?m)^ +", "", lire(d, v)) for v in VERSIONS)
    fin_aire = "sur une même droite." if d == "md" else "on the same line."
    for m, fin in zip(marques, ("\n\n1. ", fin_aire, "\n\na. ")):
        x, y = (t[t.index(m) : t.index(fin, t.index(m))] for t in (ta, tb))
        ok(x == y and len(x) > 400, f"{d} {m} identique dans les deux variantes")

# ── L'outil : nombre d'un point ──────────────────────────────────────────────
b0, c0 = (F(0), F(0)), (F(6), F(3))
ok(nombre(b0, (F(3), F(3, 2)), c0) == 1, "milieu : 1")
ok(nombre(b0, (F(4), F(2)), c0) == 2, "deux tiers : 2")
x0 = (F(-6), F(-3))
ok(nombre(b0, x0, c0) == F(-1, 2) and b0 == ((x0[0] + c0[0]) / 2, (x0[1] + c0[1]) / 2), "B milieu de [PC] : −1/2")
enonce("~p=1~", "~p=2~", r"$p=-\dfrac{1}{2}$", rf"{vec('BP')} &= \dfrac{{p}}{{1+p}}\,{vec('BC')}", rf"${vec('CP')}=\dfrac{{1}}{{p}}\,{vec('PB')}$")
vus = set()
for t in [F(i, 7) for i in range(-40, 41) if i not in (0, -7)]:
    x = place(b0, c0, t)
    ok(nombre(b0, x, c0) == t and nombre(c0, x, b0) == 1 / t, "position ; autre sens : inverse")
    entre = 0 < x[0] < 6
    ok(entre == (t > 0) and (not entre or abs(dist(b0, x) / dist(x, c0) - t) < 1e-9), "signe ; quotient des longueurs")
    vus.add(x)
ok(len(vus) == 79, "deux nombres différents, deux points différents")

# Comparer deux aires
ok(F(6 * 4, 2) == 12 and F(3 * 4, 2) == 6 and F(12, 6) == 2 == F(6, 3), "exemple des aires")
enonce("~12~ cm²", "~6~ cm²")

# Thalès en vecteurs
ok(F(2, 5) / (1 - F(2, 5)) == F(2, 3) and 1 - F(2, 5) == F(3, 5), "exemple de Thalès : 2/3")
enonce(rf"${vec('EF')}=\dfrac{{2}}{{3}}{vec('FG')}$", rf"${vec('EH')}=\dfrac{{2}}{{3}}{vec('HJ')}$", r"$\dfrac{k}{1-k}$")
e0, g0, j0 = (F(1), F(2)), (F(6), F(4)), (F(3), F(9))
for k in (F(2, 5), F(-3, 4), F(7, 3), F(5, 8)):
    f0 = (e0[0] + k * (g0[0] - e0[0]), e0[1] + k * (g0[1] - e0[1]))
    w = V(g0, j0)
    h0 = inter(f0, (f0[0] + w[0], f0[1] + w[1]), e0, j0)
    ok(nombre(e0, f0, g0) == nombre(e0, h0, j0) == k / (1 - k), "même nombre sur les deux droites")

# ── Question 1 : l'exemple ───────────────────────────────────────────────────
A, B, D0, Cc = (F(0), F(0)), (F(12), F(0)), (F(-24), F(0)), (F(3), F(9))
P, Q, R = place(B, Cc, 2), place(Cc, A, 1), place(A, B, F(1, 2))
O = (F(18, 5), F(18, 5))
ok(P == (6, 6) and Q == (F(3, 2), F(9, 2)) and R == (4, 0), "P, Q, R")
corrige(r"$P(6\,;6)$", r"$Q(1.5\,;4.5)$", r"$R(4\,;0)$", rf"${vec('BC')}(-9\,;9)$", rf"${vec('BP')}(-6\,;6)$", rf"${vec('AB')}(12\,;0)$", v=G)
ok(V(B, Cc) == (-9, 9) and V(B, P) == (-6, 6), "vect. BC, BP")
for m, x, k, noms in ((A, P, F(3, 5), "AO=0.6 AP"), (B, Q, F(4, 5), "BO=0.8 BQ"), (Cc, R, F(3, 5), "CO=0.6 CR")):
    ok(V(m, O) == fois(k, V(m, x)), noms)
    a, b = noms.split("=")
    corrige(rf"${vec(a)}={b[:3]}\,{vec(b[4:])}$", v=G)
ok((V(B, Q), V(B, O), V(Cc, R), V(Cc, O)) == ((F(-21, 2), F(9, 2)), (F(-42, 5), F(18, 5)), (1, -9), (F(3, 5), F(-27, 5))), "coordonnées")
corrige(r"(-10.5\,;4.5)$", r"(-8.4\,;3.6)$", r"(1\,;-9)$", r"(0.6\,;-5.4)$", r"$pqr=2\times1\times\dfrac{1}{2}=1$", v=G)
ok(2 * 1 * F(1, 2) == 1 and inter(A, P, B, Q) == inter(A, P, Cc, R) == O, "pqr = 1 et point commun")
Rp = place(A, B, F(-1, 2))
ok(Rp == (-12, 0) and F(-1, 2) / (1 - F(1, 2)) == -1, "R′")
ok(V(Rp, Q) == (F(27, 2), F(9, 2)) and V(Rp, P) == (18, 6) and F(27, 2) * 6 == F(9, 2) * 18 == 81, "alignés")
corrige(r"$R'(-12\,;0)$", r"(13.5\,;4.5)$", r"(18\,;6)$", r"$13.5\times6-4.5\times18=81-81=0$", r"\left(-\dfrac{1}{2}\right)=-1$", v=G)

# ── Questions 2 et 3 : Ceva et sa réciproque ─────────────────────────────────
rnd = random.Random(20261225)


def triangle():
    while True:
        t = [(F(rnd.randint(-9, 9)), F(rnd.randint(-9, 9))) for _ in range(3)]
        if aire(*t) > 3:
            return t


def oppose(m, n, x, y):
    """X et Y de part et d'autre de (MN), strictement."""
    return det(V(m, n), V(m, x)) * det(V(m, n), V(m, y)) < 0


for _ in range(150):
    a, b, c = triangle()
    p, q = F(rnd.randint(1, 9), rnd.randint(1, 9)), F(rnd.randint(1, 9), rnd.randint(1, 9))
    pp, qq = place(b, c, p), place(c, a, q)
    # réciproque : position des points
    ok(oppose(a, pp, b, qq) and oppose(b, qq, a, pp), "B et Q, A et P de part et d'autre")
    o = inter(a, pp, b, qq)
    ok(nombre(a, o, pp) > 0 and nombre(b, o, qq) > 0, "O entre A et P, entre B et Q")
    ok(oppose(c, o, a, b), "A et B de part et d'autre de (CO)")
    s = inter(c, o, a, b)
    r = nombre(a, s, b)
    ok(r > 0 and nombre(c, o, s) > 0 and p * q * r == 1, "S entre A et B, O entre C et S, pqs = 1")
    ok(place(a, b, 1 / (p * q)) == s, "pqr = 1 donne R = S")
    # aires
    oab, obc, oca = aire(o, a, b), aire(o, b, c), aire(o, c, a)
    ok(aire(a, b, pp) / aire(a, c, pp) == p == aire(o, b, pp) / aire(o, c, pp), "deux rapports égaux à p")
    ok(aire(a, b, pp) - aire(o, b, pp) == oab and aire(a, c, pp) - aire(o, c, pp) == oca, "découpages (côté BC)")
    ok(aire(b, c, qq) - aire(o, c, qq) == obc and aire(b, a, qq) - aire(o, a, qq) == oab, "découpages (côté CA)")
    ok(aire(c, a, s) - aire(o, a, s) == oca and aire(c, b, s) - aire(o, b, s) == obc, "découpages (côté AB)")
    ok((oab / oca, obc / oab, oca / obc) == (p, q, r), "p, q, r en aires")
for d, mot in (("sol", "aire"), ("sol-en", "area")):
    m = r"\text{" + mot + "}"
    cherche((d,), (
        rf"p &= \dfrac{{{m}(OAB)}}{{{m}(OCA)}}", rf"q &= \dfrac{{{m}(OBC)}}{{{m}(OAB)}}", rf"r &= \dfrac{{{m}(OCA)}}{{{m}(OBC)}}",
        rf"&= p\times{m}(OCA)", rf"${m}(OBC)=q\times{m}(OAB)$", rf"${m}(OCA)=r\times{m}(OBC)$",
    ), VERSIONS)
corrige("~pqs=1~", "~s=r~", "~p=q=r=1~")

# ── Question 4 : cercle inscrit, triangle 9, 12, 15 ──────────────────────────
a, b, c = (F(27, 5), F(36, 5)), (F(0), F(0)), (F(15), F(0))
i, x, y, z = (F(6), F(3)), 3, 6, 9
ok((dist(a, b), dist(a, c), dist(b, c)) == (9, 12, 15) and (x + y, x + z, y + z) == (9, 12, 15), "côtés")
pp, qq, rr = place(b, c, F(y, z)), place(c, a, F(z, x)), place(a, b, F(x, y))
ok((F(y, z), F(z, x), F(x, y)) == (F(2, 3), 3, F(1, 2)) and F(2, 3) * 3 * F(1, 2) == 1, "nombres")
for t, (m, n) in zip((pp, qq, rr), ((b, c), (c, a), (a, b))):
    u, w = V(i, t), V(m, n)
    ok(u[0] ** 2 + u[1] ** 2 == 9 and u[0] * w[0] + u[1] * w[1] == 0, "point de contact : rayon 3, perpendiculaire")
ok(abs(dist(a, rr) - 3) < 1e-9 and abs(dist(a, qq) - 3) < 1e-9 and abs(dist(b, pp) - 6) < 1e-9 and abs(dist(c, qq) - 9) < 1e-9, "x, y, z")
mm = inter(a, pp, b, qq)
ok(mm == inter(a, pp, c, rr) and mm != i and det(V(a, pp), V(a, i)) != 0, "M commun, différent de I ; I n'est pas sur (AP)")
corrige("$AB=9$, $CA=12$", "$BC=15$", "~x=3~, ~y=6~", "~z=9~", r"$p=\dfrac{2}{3}$, ~q=3~", r"=\dfrac{y}{z}", r"=\dfrac{z}{x}", r"=\dfrac{x}{y}")

# ── Questions 5 et 6 : Ménélaüs et sa réciproque ─────────────────────────────
ok(V(Cc, D0) == (-27, -9) and V(P, Q) == (F(-9, 2), F(-3, 2)) and V(Cc, D0) == fois(6, V(P, Q)), "(CD) // (PQ)")
ok(V(B, Rp) == (-24, 0) and V(Rp, D0) == (-12, 0) and nombre(B, Rp, D0) == 2, "de B vers D : 2")
ok(V(D0, Rp) == (12, 0) == V(Rp, A) and nombre(D0, Rp, A) == 1, "de D vers A : 1")
enonce(r"$D(-24\,;0)$", v=G)
corrige(r"(-27\,;-9)$", r"(-4.5\,;-1.5)$", rf"${vec('CD')}=6\,{vec('PQ')}$", r"(-24\,;0)$", r"(-12\,;0)$", r"(12\,;0)$", v=G)

faits = negatifs = 0
while faits < 200:
    a, b, c = triangle()
    p, q = (F(rnd.choice((-1, 1)) * rnd.randint(1, 9), rnd.randint(1, 9)) for _ in range(2))
    if -1 in (p, q):
        continue
    pp, qq = place(b, c, p), place(c, a, q)
    ok(pp != qq and all(det(V(pp, qq), V(pp, s)) != 0 for s in (a, b, c)), "(PQ) ne passe par aucun sommet")
    rr = inter(pp, qq, a, b)
    if p * q == 1:
        ok(rr is None, "pq = 1 : (PQ) parallèle à (AB)")
        continue
    ok(rr is not None, "sinon (PQ) coupe (AB)")
    r = nombre(a, rr, b)
    ok(p * q * r == -1 and place(a, b, -1 / (p * q)) == rr, "Ménélaüs et réciproque")
    w = V(pp, qq)
    dd = inter(c, (c[0] + w[0], c[1] + w[1]), a, b)
    ok(dd is not None and dd not in (a, b, rr), "D existe, différent de A, B et R")
    ok(nombre(b, rr, dd) == p and nombre(dd, rr, a) == q, "BR = pRD, DR = qRA")
    ok(V(b, rr) == fois(-p * q, V(rr, a)) and V(rr, a) == fois(r, V(b, rr)), "BR = −pq RA ; RA = r BR")
    n = sum(t < 0 for t in (p, q, r))
    ok(n in (1, 3), "un ou trois nombres négatifs")
    negatifs += n == 3
    faits += 1
ok(negatifs > 5, "le cas « aucun côté coupé » est bien rencontré")
corrige(rf"&= -pq\,{vec('RA')}", rf"$${vec('BR')}=-pqr\,{vec('BR')}$$", "~-pqr=1~", "~pqr=-1~")
corrige("~pq=1~", "~r=-1~", "~pqt=-1~", "~t=r~", rf"${vec('CP')}=q\,{vec('PB')}$", v=G)


# ── Figures ──────────────────────────────────────────────────────────────────
def points(fig):
    return {n: (float(x), float(y)) for n, x, y in re.findall(r"(?m)^([A-Z]'?) = point\(([-\d.]+), ([-\d.]+),", fig)}


def segments(fig):
    return [((float(a), float(b)), (float(c), float(d)), k) for a, b, c, d, k in re.findall(r'segment\(point\(([-\d.]+), ([-\d.]+), visible=faux\), point\(([-\d.]+), ([-\d.]+), visible=faux\), couleur="(\w+)"', fig)]


def aligne(a, b, c, tol=0.002):
    return abs(det(V(a, b), V(a, c))) <= tol * dist(a, b)


def cotes(p):
    ok(aligne(p["B"], p["C"], p["P"]) and aligne(p["C"], p["A"], p["Q"]) and aligne(p["A"], p["B"], p["R"]), "P, Q, R sur les droites des côtés")


vues = {}
for d in ("md", "sol"):
    for v in VERSIONS:
        for fig in figures(lire(d, v)):
            p, segs = points(fig), segments(fig)
            x0_, x1_, y0_, y1_ = map(float, re.search(r"fenetre: (.*)", fig)[1].split(";"))
            ok(all(x0_ < x < x1_ and y0_ < y < y1_ for x, y in [*p.values(), *(e for s in segs for e in s[:2])]), "dans la fenêtre")
            ok(len(set(re.findall(r'couleur="(\w+)"', fig)) - {"noir"}) <= 4, "4 couleurs au plus")
            oranges = [s for s in segs if s[2] == "orange"]
            rouges = [s for s in segs if s[2] == "rouge"]
            if "E" in p:
                genre = "thales"
                ok(aligne(p["E"], p["G"], p["F"]) and aligne(p["E"], p["J"], p["H"]) and abs(det(V(p["F"], p["H"]), V(p["G"], p["J"]))) < 1e-9, "Thalès : (FH) // (GJ)")
                ok(abs(dist(p["E"], p["F"]) / dist(p["F"], p["G"]) - 2 / 3) < 1e-9, "figure de l'exemple 2/5")
            else:
                cotes(p)
                com = p.get("M", p.get("O"))
                if com:
                    ok(len(oranges) == 3 and all(aligne(a, b, com) for a, b, _ in oranges), "trois segments concourants")
                    ok({(a, b) for a, b, _ in oranges} == {(p["A"], p["P"]), (p["B"], p["Q"]), (p["C"], p["R"])}, "[AP], [BQ], [CR]")
                if "M" in p:
                    genre = "inscrit"
                    ok("rayon=3" in fig and p["I"] == (6, 3) and dist(p["M"], (float(mm[0]), float(mm[1]))) < 0.001, "cercle inscrit et M")
                elif "R'" in p:
                    genre = "exemple"
                    ok(p["P"] == (6, 6) and p["Q"] == (1.5, 4.5) and p["R"] == (4, 0) and p["R'"] == (-12, 0) and p["O"] == (3.6, 3.6), "exemple")
                    ok(all(aligne(*rouges[0][:2], p[n], 0.01) for n in ("P", "Q", "R'")), "droite des points alignés")
                elif com:
                    genre = "aires" if "polygone" in fig else "ceva"
                else:
                    genre = "menelaus D" if "D" in p else "menelaus"
                    ok(all(aligne(*rouges[0][:2], p[n], 0.01) for n in ("P", "Q", "R")), "P, Q, R sur d")
                    if "D" in p:
                        ok(aligne(*rouges[1][:2], p["C"], 0.01) and aligne(*rouges[1][:2], p["D"], 0.01) and p["D"][1] == 0, "D et C sur la parallèle")
                        ok(abs(det(V(p["C"], p["D"]), V(p["P"], p["R"]))) < 0.01, "(CD) // d")
            vues.setdefault((d, v), []).append(genre)
ok(vues == {
    ("md", "guided"): ["ceva", "menelaus D", "thales"], ("md", "autonomous"): ["ceva", "menelaus", "thales"],
    ("sol", "guided"): ["exemple", "aires", "inscrit"], ("sol", "autonomous"): ["aires", "inscrit", "menelaus D"],
}, f"figures attendues : {vues}")

print(f"{nb} assertions vérifiées")
