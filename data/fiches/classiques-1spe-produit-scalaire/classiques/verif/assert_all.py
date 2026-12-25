"""Vérification des résultats des corrigés — « Produit scalaire · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Le programme Python est LU dans le corrigé et exécuté ; celui à trous de l'énoncé
est complété par celui du corrigé (même squelette, vérifié ligne à ligne).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-produit-scalaire/classiques/verif/assert_all.py
"""

import importlib.util
import json
import re
import sys
import textwrap
from math import isclose
from pathlib import Path

import sympy as sp

sys.dont_write_bytecode = True
DIR = Path(__file__).resolve().parent.parent
n = 0
a, b, c, p, R = sp.symbols("a b c p R", positive=True)
x, y, B, C, S = sp.symbols("x y B C S", real=True)
Q = sp.Rational
rac = sp.sqrt
V = sp.Matrix
DEG = sp.pi / 180


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def nulv(vec, label):
    ok(all(sp.simplify(sp.expand(e)) == 0 for e in vec), label)


def arrondi(expr, decimales, attendu, label):
    ok(f"{sp.N(expr, 40):.{decimales}f}" == attendu, label)


def heron(u, v, w):
    d = Q(u + v + w, 2)
    return rac(d * (d - u) * (d - v) * (d - w))


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [textwrap.dedent(t) for t in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def meme_squelette(trous, complet):
    """Le programme à trous, trous remplis, est bien celui du corrigé."""
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) == len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in re.split(r" ?\.{3,} ?", s)), t) if "..." in s else s == t
        for s, t in zip(u, v)
    )


# ── Fichiers : FR et EN au complet, mêmes programmes, mêmes formules ─────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : quatre exercices")
attendus = {f"{cle}-{v}" for cle in cles for v in ("guided", "autonomous")}
for dossier in ("md", "sol", "en", "sol-en"):
    ok({f.stem for f in (DIR / dossier).glob("*.md")} == attendus, f"fichiers de {dossier}/")
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
        blocs = [re.findall(r"^\s*\$\$.*\$\$$", lire(z, nom), re.M) for z in (fr, en)]
        ok(blocs[0] == blocs[1], f"{nom} formules centrées {fr} = {en}")
        ligne = [sorted(re.findall(r"(?<!\$)\$[^$\n]+\$(?!\$)", lire(z, nom))) for z in (fr, en)]
        ok(ligne[0] == ligne[1], f"{nom} formules en ligne {fr} = {en}")

# ── Figures : blocs de figures.py, à l'échelle ──────────────────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)


def sans_marge(t):
    return "\n".join(ligne.strip() for ligne in t.splitlines())


for (dossier, nom), fig in figures.FIGURES.items():
    ok(sans_marge(fig()) in sans_marge(lire(dossier, nom)), f"{dossier}/{nom} figure FR")
    ok(sans_marge(fig(en=True)) in sans_marge(lire({"md": "en", "sol": "sol-en"}[dossier], nom)), f"{dossier}/{nom} figure EN")


def points(bloc):
    return {k: V([sp.Rational(u), sp.Rational(v)]) for k, u, v in re.findall(r"^([A-Z]) = point\(([-\d.]+), ([-\d.]+),", bloc, re.M)}


f = points(figures.champ())
for u, v, lg in (("A", "B", 13), ("B", "C", 14), ("C", "D", 4), ("D", "A", 13), ("A", "C", 15)):
    ok((f[u] - f[v]).norm() == lg, f"C01 figure {u}{v}")
f = points(figures.chaine())
for (u, s, v), mes in {("B", "A", "C"): 58, ("C", "B", "A"): 71, ("D", "B", "C"): 64, ("B", "C", "D"): 67}.items():
    k, m = f[u] - f[s], f[v] - f[s]
    ok(abs(sp.N(sp.acos(k.dot(m) / (k.norm() * m.norm())) / DEG) - mes) < 0.01, f"C02 figure angle en {s}")

# ── C01 formule de Héron ────────────────────────────────────────────────────
ok(13**2 + 14**2 - 15**2 == 140 and 2 * 13 * 14 == 364 and Q(140, 364) == Q(5, 13), "C01 cos Ĉ")
ok(1 - Q(25, 169) == Q(144, 169) and rac(Q(144, 169)) == Q(12, 13), "C01 sin Ĉ")
ok(Q(1, 2) * 13 * 14 * Q(12, 13) == 84, "C01 aire 84")
cosC = (a**2 + b**2 - c**2) / (2 * a * b)
nul(c**2 - (a**2 + b**2 - 2 * a * b * cosC), "C01 Al-Kashi, cos Ĉ")
nul((a * b * sp.sin(C)) ** 2 - (a**2 * b**2 - a**2 * b**2 * sp.cos(C) ** 2), "C01 4S²")
quatreS2 = a**2 * b**2 * (1 - cosC**2)
nul(quatreS2 - (a**2 * b**2 - (a**2 + b**2 - c**2) ** 2 / 4), "C01 4S² sans angle")
seizeS2 = 4 * a**2 * b**2 - (a**2 + b**2 - c**2) ** 2
nul(4 * quatreS2 - seizeS2, "C01 16S²")
nul(2 * a * b - (a**2 + b**2 - c**2) - (c**2 - (a - b) ** 2), "C01 premier facteur")
nul(2 * a * b + (a**2 + b**2 - c**2) - ((a + b) ** 2 - c**2), "C01 second facteur")
nul(seizeS2 - ((a + b) ** 2 - c**2) * (c**2 - (a - b) ** 2), "C01 produit de deux facteurs")
nul((a + b) ** 2 - c**2 - (a + b + c) * (a + b - c), "C01 (a+b)²-c²")
nul(c**2 - (a - b) ** 2 - (c + a - b) * (c - a + b), "C01 c²-(a-b)²")
P = (a + b + c) / 2
nul(a + b - c - 2 * (P - c), "C01 a+b-c")
nul(c + a - b - 2 * (P - b), "C01 c+a-b")
nul(c - a + b - 2 * (P - a), "C01 c-a+b")
nul(seizeS2 - 16 * P * (P - a) * (P - b) * (P - c), "C01 Héron")
ok((13 + 14 + 15) / 2 == 21 and 21 * 8 * 7 * 6 == 7056 and heron(13, 14, 15) == 84, "C01 13, 14, 15")
ok((7 + 8 + 9) / 2 == 12 and 12 * 5 * 4 * 3 == 720 and heron(7, 8, 9) == 12 * rac(5), "C01 7, 8, 9")
arrondi(12 * rac(5), 2, "26.83", "C01 12√5")
(prog,) = programmes("sol", "C01-guided")
espace = {}
exec(prog, espace)
for cotes, aire in (((13, 14, 15), 84), ((7, 8, 9), 12 * 5**0.5), ((140, 150, 130), 8400), ((150, 40, 130), 2400), ((6, 5, 5), 12)):
    ok(isclose(espace["aire"](*cotes), aire), f"C01 aire{cotes}")
ok(meme_squelette(programmes("md", "C01-guided")[0], prog), "C01 programme à trous complété")
ok((130 + 140 + 150) / 2 == 210 and rac(210 * 80 * 70 * 60) == 8400 == heron(140, 150, 130), "C01 ABC")
ok((150 + 40 + 130) / 2 == 160 and rac(160 * 10 * 120 * 30) == 2400 == heron(150, 40, 130), "C01 ACD")
ok(8400 + 2400 == 10800 and Q(10800, 10000) == Q(108, 100), "C01 champ 1.08 ha")
nul(8 * (8 - 6) * (8 - b) * (8 - (10 - b)) - 16 * (b * (10 - b) - 16), "C01 S² = 16(bc-16)")
nul((8 - b) * (8 - c) - (64 - 8 * (b + c) + b * c), "C01 développement")
nul(b * (10 - b) - (25 - (b - 5) ** 2), "C01 bc maximal en 5, égal à 25")
ok(16 * (25 - 16) == 144 and heron(6, 5, 5) == 12, "C01 aire maximale 12")
ok(all(heron(6, Q(k, 10), 10 - Q(k, 10)) < 12 for k in range(21, 80) if k != 50), "C01 autres triangles")

# ── C02 loi des sinus ───────────────────────────────────────────────────────
nul(b * c * sp.sin(x) / (a * b * c) - sp.sin(x) / a, "C02 division par abc")
ok(180 - 58 - 71 == 51 and 180 - 64 - 67 == 49 and 71 + 64 == 135, "C02 angles")
s = lambda d: sp.sin(d * DEG)  # noqa: E731
BC, AC = 10 * s(58) / s(51), 10 * s(71) / s(51)
BD = BC * s(67) / s(49)
AD2 = 100 + BD**2 - 2 * 10 * BD * sp.cos(135 * DEG)
for v, d, att, nom in ((BC, 2, "10.91", "BC"), (AC, 2, "12.17", "AC"), (BD, 2, "13.31", "BD"), (AD2, 2, "465.37", "AD²"), (rac(AD2), 2, "21.57", "AD")):
    arrondi(v, d, att, f"C02 {nom}")
ok(abs(sp.N((f["A"] - f["D"]).norm() - rac(AD2))) < 0.01, "C02 AD sur la figure")
ok(8 * sp.sin(sp.pi / 6) / 5 == Q(4, 5), "C02 sin B̂ = 0.8")
aigu = sp.asin(Q(4, 5)) / DEG
arrondi(aigu, 1, "53.1", "C02 B̂ aigu")
arrondi(180 - aigu, 1, "126.9", "C02 B̂ obtus")
arrondi(150 - aigu, 1, "96.9", "C02 Ĉ, B̂ aigu")
arrondi(aigu - 30, 1, "23.1", "C02 Ĉ, B̂ obtus")
nul(64 + c**2 - 2 * 8 * c * sp.cos(sp.pi / 6) - 25 - (c**2 - 8 * rac(3) * c + 39), "C02 équation en c")
ok((8 * rac(3)) ** 2 - 4 * 39 == 36, "C02 discriminant")
c1, c2 = 4 * rac(3) - 3, 4 * rac(3) + 3
ok(set(sp.solve(c**2 - 8 * rac(3) * c + 39, c)) == {c1, c2}, "C02 solutions")
arrondi(c1, 2, "3.93", "C02 c petit")
arrondi(c2, 2, "9.93", "C02 c grand")
for v, ang in ((c1, 180 - aigu), (c2, aigu)):
    ok(abs(sp.N(sp.acos((25 + v**2 - 64) / (10 * v)) / DEG - ang)) < 1e-9, "C02 couple (c ; B̂)")
    ok(abs(sp.N(10 * sp.sin((150 - ang) * DEG) - v)) < 1e-9, "C02 c = 10 sin Ĉ")
OA2 = (c * sp.cos(B) - a / 2) ** 2 + (c * sp.sin(B) - y) ** 2
OB2 = a**2 / 4 + y**2
nul(OA2 - (c**2 - a * c * sp.cos(B) + a**2 / 4 - 2 * c * y * sp.sin(B) + y**2), "C02 OA²")
yO = (c - a * sp.cos(B)) / (2 * sp.sin(B))
nul((OA2 - OB2).subs(y, yO), "C02 ordonnée de O")
nul((a / 2 - a) ** 2 + y**2 - OB2, "C02 OC = OB")
num = a**2 + c**2 - 2 * a * c * sp.cos(B)
nul(OB2.subs(y, yO) - num / (4 * sp.sin(B) ** 2), "C02 R²")
nul((c * sp.cos(B) - a) ** 2 + (c * sp.sin(B)) ** 2 - num, "C02 Al-Kashi : numérateur = b²")

# ── C03 centre de gravité ───────────────────────────────────────────────────
u = sp.symbols("u0:8", real=True)
A_, B_, C_, M_ = (V(u[2 * i : 2 * i + 2]) for i in range(4))
G_ = A_ + ((B_ - A_) + (C_ - A_)) / 3
car = lambda w: w.dot(w)  # noqa: E731
nulv((A_ - G_) + (B_ - G_) + (C_ - G_), "C03 GA+GB+GC = 0")
Z = V(sp.symbols("z0 z1", real=True))
nulv((A_ - Z) + (B_ - Z) + (C_ - Z) - (3 * (A_ - Z) + (B_ - A_) + (C_ - A_)), "C03 Chasles")
for P0, P1, P2 in ((A_, B_, C_), (B_, C_, A_), (C_, A_, B_)):
    I_ = (P1 + P2) / 2
    nulv((P1 - P0) + (P2 - P0) - 2 * (I_ - P0), "C03 somme = 2 AA'")
    nulv(G_ - P0 - Q(2, 3) * (I_ - P0), "C03 deux tiers de la médiane")
nul(car(A_ - M_) - (car(G_ - M_) + 2 * (G_ - M_).dot(A_ - G_) + car(A_ - G_)), "C03 MA²")
somme = car(A_ - G_) + car(B_ - G_) + car(C_ - G_)
nul(car(A_ - M_) + car(B_ - M_) + car(C_ - M_) - 3 * car(G_ - M_) - somme, "C03 somme des carrés")
nul(car(B_ - A_) - (car(A_ - G_) + car(B_ - G_) - 2 * (A_ - G_).dot(B_ - G_)), "C03 AB²")
prod = (A_ - G_).dot(B_ - G_) + (B_ - G_).dot(C_ - G_) + (C_ - G_).dot(A_ - G_)
nul(2 * prod + somme, "C03 2s")
cotes = car(B_ - A_) + car(C_ - B_) + car(A_ - C_)
nul(cotes - 2 * somme + 2 * prod, "C03 somme des trois côtés")
nul(somme - cotes / 3, "C03 tiers de la somme des côtés")
Av, Bv, Cv, Gv = V([0, 0]), V([6, 0]), V([0, 9]), V([2, 3])
ok((Av + Bv + Cv) / 3 == Gv, "C03 G(2;3)")
ok([car(Gv - k) for k in (Av, Bv, Cv)] == [13, 25, 40] and 13 + 25 + 40 == 78, "C03 13, 25, 40, 78")
ok([car(Av - Bv), car(Bv - Cv), car(Cv - Av)] == [36, 117, 81] and Q(36 + 117 + 81, 3) == 78, "C03 côtés")
ok((90 - 78) / 3 == 4 and 60 - 78 == -18, "C03 niveaux 90, 78, 60")
t = sp.symbols("t", real=True)
Mt = Gv + 2 * V([sp.cos(t), sp.sin(t)])
nul(sum(car(Mt - k) for k in (Av, Bv, Cv)) - 90, "C03 cercle de rayon 2")

# ── C04 droite d'Euler ──────────────────────────────────────────────────────
Ae, Be, Ce = V([0, 6]), V([-3, 0]), V([6, 0])
Ge, He, Oe = V([1, 2]), V([0, 3]), V([Q(3, 2), Q(3, 2)])
nulv((Ae - Ge) + (Be - Ge) + (Ce - Ge), "C04 G(1;2)")
ok(list(He - Be) == [3, 3] and list(Ce - Ae) == [6, -6] and list(He - Ce) == [-6, 3] and list(Be - Ae) == [-3, -6], "C04 vecteurs")
ok((He - Be).dot(Ce - Ae) == 0 and (He - Ce).dot(Be - Ae) == 0, "C04 H orthocentre")
ok(sp.solve(V([3, t]).dot(Ce - Ae), t) == [3] and V([3, t]).dot(Ce - Ae) == 18 - 6 * t, "C04 ordonnée de H")
ok([car(k - Oe) for k in (Ae, Be, Ce)] == [Q(45, 2)] * 3, "C04 OA² = OB² = OC²")
nul((Q(9, 4) + (6 - t) ** 2) - (Q(81, 4) + t**2) - (36 - 12 * t - 18), "C04 équation de l'ordonnée de O")
ok(sp.solve(36 - 12 * t - 18, t) == [Q(3, 2)], "C04 ordonnée de O")
ok(list(Ge - Oe) == [-Q(1, 2), Q(1, 2)] and He - Oe == 3 * (Ge - Oe), "C04 OH = 3 OG")
al, be, ga = sp.symbols("alpha beta gamma", real=True)
oa, ob, oc = (R * V([sp.cos(k), sp.sin(k)]) for k in (al, be, ga))
oh = oa + ob + oc
nul((oh - oa).dot(oc - ob), "C04 AH·BC = 0")
nul((oh - ob).dot(oa - oc), "C04 BH·CA = 0")
nul((oh - oc).dot(ob - oa), "C04 CH·AB = 0")
nulv(oh - 3 * (oa + ob + oc) / 3, "C04 OH = 3 OG, cas général")
nulv((oh - oa) - 2 * (ob + oc) / 2, "C04 AH = 2 OA'")
nulv((oh - oa).subs(ga, be + sp.pi), "C04 triangle rectangle : H = A")
# O = G : 2R² + 2 OA·OB = R²
pr = sp.solve(2 * R**2 + 2 * t - R**2, t)[0]
nul(pr + R**2 / 2, "C04 OA·OB = -R²/2")
nul(2 * R**2 - 2 * pr - 3 * R**2, "C04 AB² = 3R²")
nulv(oh.subs({be: al + 2 * sp.pi / 3, ga: al + 4 * sp.pi / 3}).applyfunc(sp.expand_trig), "C04 équilatéral : O = H")
a2, b2, c2_ = car(oc - ob), car(oa - oc), car(ob - oa)
nul(oa.dot(ob) - (R**2 - c2_ / 2), "C04 OA·OB")
nul(ob.dot(oc) - (R**2 - a2 / 2), "C04 OB·OC")
nul(oc.dot(oa) - (R**2 - b2 / 2), "C04 OC·OA")
nul(car(oh) - (9 * R**2 - (a2 + b2 + c2_)), "C04 formule d'Euler")
ok([car(Ce - Be), car(Ae - Ce), car(Be - Ae)] == [81, 72, 45] and 81 + 72 + 45 == 198, "C04 a², b², c²")
ok(9 * Q(45, 2) == Q(4050, 20) and 9 * Q(45, 2) - 198 == Q(9, 2) == car(He - Oe), "C04 OH² = 4.5")
# Pieds des hauteurs de la figure du corrigé
for pied, som, k, m in ((V([Q(3, 2), Q(9, 2)]), Be, Ae, Ce), (V([-Q(6, 5), Q(18, 5)]), Ce, Ae, Be), (V([0, 0]), Ae, Be, Ce)):
    ok((pied - som).dot(m - k) == 0 and V.hstack(pied - k, m - k).det() == 0, "C04 pied d'une hauteur")

print(f"✅ {n} assertions")
