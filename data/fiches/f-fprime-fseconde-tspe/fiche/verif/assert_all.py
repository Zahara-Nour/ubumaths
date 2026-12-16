"""Vérification des résultats des corrigés de la fiche « Fonction, dérivée, dérivée seconde : qui dit quoi ? ».
Une assertion par résultat annoncé dans sol/ (et sol-en/, identique), et la cohérence de chaque
courbe tracée (mêmes expressions que les blocs ```courbe) avec ce qui est lu ou dessiné.
Lancer : scripts/fiches/.venv/bin/python -I data/fiches/f-fprime-fseconde-tspe/fiche/verif/assert_all.py
"""
import sympy as sp

x = sp.symbols("x", real=True)
t = sp.symbols("t", real=True)
E = sp.E
nb = 0


def ok(cond, msg):
    global nb
    assert bool(cond), msg
    nb += 1


def d(f, k=1, v=x):
    return sp.diff(f, v, k)


def zeros(f, a, b, v=x):
    """Zéros réels de f dans [a ; b], triés."""
    sols = sp.solveset(sp.Eq(f, 0), v, sp.Interval(a, b))
    return sorted(sols)


def sign_on(f, a, b, s, v=x, n=200):
    """f a le signe s (+1 / -1) sur ]a ; b[ (échantillonnage serré, bornes exclues)."""
    for k in range(1, n):
        val = f.subs(v, a + (b - a) * sp.Rational(k, n))
        if s * float(val) <= 0:
            return False
    return True


def on_grid(f, pts, v=x):
    return all(sp.simplify(f.subs(v, p) - q) == 0 for p, q in pts)


# ============================================================================
# E02 — contre-exemples
# ============================================================================
f = (x - 2) ** 3
ok(sp.expand(d(f) - 3 * (x - 2) ** 2) == 0, "E02 1 f'=3(x-2)^2")
ok(d(f).subs(x, 2) == 0, "E02 1 f'(2)=0")
ok(sign_on(d(f), -10, 2, 1) and sign_on(d(f), 2, 10, 1), "E02 1 f'>0 hors de 2 : pas d'extremum")

f = sp.exp(-x)
ok(sp.simplify(d(f) + sp.exp(-x)) == 0, "E02 2 f'=-e^-x")
ok(sign_on(d(f), -10, 10, -1), "E02 2 f'<0 : f décroissante")
ok(sp.simplify(d(f, 2) - sp.exp(-x)) == 0 and sign_on(d(f, 2), -10, 10, 1), "E02 2 f''>0 : f' croissante")

f = (x - 1) ** 4
ok(sp.expand(d(f) - 4 * (x - 1) ** 3) == 0, "E02 3 f'=4(x-1)^3")
ok(sp.expand(d(f, 2) - 12 * (x - 1) ** 2) == 0, "E02 3 f''=12(x-1)^2")
ok(d(f, 2).subs(x, 1) == 0, "E02 3 f''(1)=0")
ok(sign_on(d(f, 2), -10, 1, 1) and sign_on(d(f, 2), 1, 10, 1), "E02 3 f''>=0 sans changement de signe")

f = -sp.exp(-x)
ok(sp.simplify(d(f) - sp.exp(-x)) == 0 and sign_on(d(f), -10, 10, 1), "E02 5 f'=e^-x>0")
ok(sp.simplify(d(f, 2) + sp.exp(-x)) == 0 and sign_on(d(f, 2), -10, 10, -1), "E02 5 f''<0 : concave")

# ============================================================================
# E03 — f=(x-1)e^x, f'=xe^x, f''=(x+1)e^x ; fenêtre x [-4 ; 1.5], y [-2 ; 6]
# ============================================================================
f3 = (x - 1) * sp.exp(x)
C1, C2, C3 = x * sp.exp(x), (x + 1) * sp.exp(x), f3
ok(sp.simplify(d(f3) - C1) == 0, "E03 C1 = f'")
ok(sp.simplify(d(f3, 2) - C2) == 0, "E03 C2 = f''")
ok(zeros(C1, -4, 1.5) == [0], "E03 1 C1 coupe l'axe en 0")
ok(zeros(C2, -4, 1.5) == [-1], "E03 1 C2 coupe l'axe en -1")
ok(zeros(C3, -4, 1.5) == [1], "E03 1 C3 coupe l'axe en 1")
ok(zeros(d(C1), -4, 1.5) == [-1], "E03 2 C1 tangente horizontale en -1")
ok(zeros(d(C3), -4, 1.5) == [0], "E03 2 C3 tangente horizontale en 0")
ok(d(C1, 2).subs(x, -1) > 0 and d(C3, 2).subs(x, 0) > 0, "E03 2 points les plus bas")
ok(sign_on(C1, -4, 0, -1) and sign_on(C1, 0, 1.5, 1), "E03 3 signe de C1")
ok(sign_on(C2, -1, 1.5, 1) and sign_on(C2, -4, -1, -1), "E03 4 convexe [-1;1.5], concave [-4;-1]")
ok(zeros(d(C2), -4, 1.5) == [-2], "E03 minimum de C2 en -2")
ok(sp.simplify(C2.subs(x, -2) + sp.exp(-2)) == 0 and abs(float(sp.exp(-2)) - 0.14) < 0.005, "E03 -e^-2 ≈ -0.14")
# valeurs aux bords : rien ne sort par le bas de la fenêtre
ok(all(float(g.subs(x, -4)) > -2 for g in (C1, C2, C3)) and float(C3.subs(x, 0)) > -2, "E03 fenêtre en bas")

# ============================================================================
# E04 — f=x^3/4-3x ; A=f', B=-f', C=f'', D=3x^2/4
# ============================================================================
f4 = x ** 3 / 4 - 3 * x
A, B, Cc, D = 3 * x ** 2 / 4 - 3, -(3 * x ** 2 / 4 - 3), 3 * x / 2, 3 * x ** 2 / 4
ok(on_grid(f4, [(-4, -4), (-2, 4), (0, 0), (2, -4), (4, 4)]), "E04 points de grille de C_f")
ok(sp.expand(d(f4) - A) == 0, "E04 A = f'")
ok(sp.expand(d(f4, 2) - Cc) == 0, "E04 C = f''")
ok(zeros(A, -4, 4) == [-2, 2], "E04 f' nulle en -2 et 2")
ok(sign_on(A, -4, -2, 1) and sign_on(A, -2, 2, -1) and sign_on(A, 2, 4, 1), "E04 1 signe de f'")
ok(sign_on(B, -2, 2, 1), "E04 2 B : signe contraire")
ok(zeros(Cc, -4, 4) == [0] and sign_on(Cc, -4, 0, -1), "E04 2 C : nulle en 0 seulement, négative sur [-4;0]")
ok(zeros(D, -4, 4) == [0] and sign_on(D, 0, 4, 1) and sign_on(D, -4, 0, 1), "E04 2 D : positive, nulle en 0")
ok(zeros(d(A), -4, 4) == [0], "E04 3 A tangente horizontale en 0")
ok(sign_on(Cc, 0, 4, 1), "E04 3 convexe sur [0;4], concave sur [-4;0]")
ok(f4.subs(x, 0) == 0, "E04 3 inflexion en O")
ok(A.subs(x, 4) == 9 and A.subs(x, -4) == 9, "E04 f'(±4)=9 (fenêtre y [-5;9])")

# ============================================================================
# E05 — f'=x^2-2x-3 sur [-2 ; 4]
# ============================================================================
fp5 = x ** 2 - 2 * x - 3
ok(sp.expand(fp5 - (x + 1) * (x - 3)) == 0, "E05 factorisation")
ok(on_grid(fp5, [(-2, 5), (-1, 0), (0, -3), (1, -4), (2, -3), (3, 0), (4, 5)]), "E05 points de grille")
ok(zeros(fp5, -2, 4) == [-1, 3], "E05 1 zéros de f'")
ok(sign_on(fp5, -2, -1, 1) and sign_on(fp5, -1, 3, -1) and sign_on(fp5, 3, 4, 1), "E05 1 signe de f'")
ok(zeros(d(fp5), -2, 4) == [1] and fp5.subs(x, 1) == -4, "E05 3 minimum de f' en (1;-4)")
fs5 = d(fp5)
ok(sp.expand(fs5 - (2 * x - 2)) == 0, "E05 f''=2x-2")
ok(sign_on(fs5, -2, 1, -1) and sign_on(fs5, 1, 4, 1), "E05 4 signe de f''")
ok(fp5.subs(x, 0) == -3, "E05 5 f'(0)=-3")
ok(fp5.subs(x, -1.5) > 0, "E05 6 f' positive sur [-2;-1]")

# ============================================================================
# E06 — f'=(x-1)^2(x+2)/2 sur [-2.5 ; 2.5]
# ============================================================================
fp6 = (x - 1) ** 2 * (x + 2) / 2
ok(on_grid(fp6, [(-2, 0), (-1, 2), (0, 1), (1, 0), (2, 2)]), "E06 points de grille")
ok(fp6.subs(x, sp.Rational(-5, 2)) == sp.Rational(-49, 16) and fp6.subs(x, sp.Rational(5, 2)) == sp.Rational(81, 16), "E06 bords -3.0625 et 5.0625")
ok(zeros(fp6, -2.5, 2.5) == [-2, 1], "E06 1 zéros")
ok(sign_on(fp6, -2.5, -2, -1) and sign_on(fp6, -2, 1, 1) and sign_on(fp6, 1, 2.5, 1), "E06 1 signe : pas de changement en 1")
fs6 = d(fp6)
ok(sp.factor(fs6 - sp.Rational(3, 2) * (x - 1) * (x + 1)) == 0, "E06 f''=3(x-1)(x+1)/2")
ok(sign_on(fs6, -2.5, -1, 1) and sign_on(fs6, -1, 1, -1) and sign_on(fs6, 1, 2.5, 1), "E06 3 convexité")
ok(fp6.subs(x, -1) == 2 and fp6.subs(x, 1) == 0, "E06 3 max local 2 en -1, min local 0 en 1")
ok(fp6.subs(x, 1) == 0 and fs6.subs(x, 1) == 0, "E06 4 inflexion à tangente horizontale en 1")

# ============================================================================
# E07 — f''=(x+1)(x-2) ; g, h
# ============================================================================
fs7 = (x + 1) * (x - 2)
ok(on_grid(fs7, [(-3, 10), (-2, 4), (-1, 0), (0, -2), (1, -2), (2, 0), (3, 4), (4, 10)]), "E07 points de grille")
ok(zeros(fs7, -3, 4) == [-1, 2], "E07 1-2 zéros de f''")
ok(sign_on(fs7, -3, -1, 1) and sign_on(fs7, -1, 2, -1) and sign_on(fs7, 2, 4, 1), "E07 1 convexité")
g = x ** 4 / 12 - x ** 3 / 6 - x ** 2
h = g + 20 * x
ok(sp.expand(d(g) - (x ** 3 / 3 - x ** 2 / 2 - 2 * x)) == 0, "E07 4b g'")
ok(sp.expand(d(g, 2) - fs7) == 0 and sp.expand(d(h, 2) - fs7) == 0, "E07 4b g''=h''=(x+1)(x-2)")
ok(d(g).subs(x, 1) == sp.Rational(-13, 6), "E07 4b g'(1)=-13/6")
ok(d(h).subs(x, 1) == sp.Rational(107, 6), "E07 4b h'(1)=107/6")

# ============================================================================
# E08 — f=-x^3/4+3x+1 sur [-3 ; 3]
# ============================================================================
f8 = -x ** 3 / 4 + 3 * x + 1
fp8 = d(f8)
ok(sp.expand(fp8 - (3 - 3 * x ** 2 / 4)) == 0, "E08 f'=3-3x^2/4")
ok(fp8.subs(x, -3) == sp.Rational(-15, 4) and fp8.subs(x, 0) == 3 and fp8.subs(x, 3) == sp.Rational(-15, 4), "E08 tableau de f'")
ok(fp8.subs(x, -2) == 0 and fp8.subs(x, 2) == 0, "E08 f'(±2)=0")
ok(sign_on(d(fp8), -3, 0, 1) and sign_on(d(fp8), 0, 3, -1), "E08 variations de f' (convexe/concave)")
ok(f8.subs(x, -2) == -3 and f8.subs(x, 0) == 1 and f8.subs(x, 2) == 5, "E08 valeurs données")
ok(f8.subs(x, -3) == sp.Rational(-5, 4) and f8.subs(x, 3) == sp.Rational(13, 4), "E08 f(-3)=-1.25, f(3)=3.25")
ok(sign_on(fp8, -3, -2, -1) and sign_on(fp8, -2, 2, 1) and sign_on(fp8, 2, 3, -1), "E08 1 signe de f'")
ok(sp.expand(fp8.subs(x, 0) * x + f8.subs(x, 0) - (3 * x + 1)) == 0, "E08 3 tangente y=3x+1")
ok(all(-4 <= float(f8.subs(x, sp.Rational(k, 10))) <= 6 for k in range(-30, 31)), "E08 4 courbe dans la fenêtre")

# ============================================================================
# E09 — f=x^2(6-x)/8 (choisie) sur [0 ; 6]
# ============================================================================
f9 = x ** 2 * (6 - x) / 8
fp9, fs9 = d(f9), d(f9, 2)
ok(f9.subs(x, 0) == 0 and f9.subs(x, 2) == 2 and f9.subs(x, 4) == 4 and f9.subs(x, 6) == 0, "E09 valeurs 0, 2, 4, 0")
ok(sp.factor(fp9 - 3 * x * (4 - x) / 8) == 0 and sp.factor(fs9 - 3 * (2 - x) / 4) == 0, "E09 f' et f''")
ok(sign_on(fs9, 0, 2, 1) and fs9.subs(x, 2) == 0 and sign_on(fs9, 2, 6, -1), "E09 tableau de signes de f''")
ok(sign_on(fp9, 0, 4, 1) and fp9.subs(x, 4) == 0 and sign_on(fp9, 4, 6, -1), "E09 variations de f")
ok(fp9.subs(x, 2) == sp.Rational(3, 2), "E09 pente au point d'inflexion 3/2")
# O, I, S alignés ; courbe sous [OI] sur ]0;2[, au-dessus de [IS] sur ]2;4[
ok(sign_on(x - f9, 0, 2, 1) and sign_on(f9 - x, 2, 4, 1), "E09 remarque : position / segments")
ok(all(-1 <= float(f9.subs(x, sp.Rational(k, 10))) <= 5 for k in range(0, 61)), "E09 courbe dans la fenêtre")

# ============================================================================
# E10 — fonctions et dérivées
# ============================================================================
F = [x ** 2 / 2 - 2, -x ** 2 / 2 + 1, x ** 3 / 3 - x, sp.exp(-x)]
DER = {"A": -sp.exp(-x), "B": x ** 2 - 1, "C": -x, "D": x}
ASSOC = {0: "D", 1: "C", 2: "B", 3: "A"}
for i, L in ASSOC.items():
    ok(sp.simplify(d(F[i]) - DER[L]) == 0, f"E10 {i + 1} -> {L}")
ok(zeros(DER["B"], -3, 3) == [-1, 1], "E10 B nulle en -1 et 1")
ok(sign_on(DER["A"], -3, 3, -1), "E10 A toujours négative")
ok(zeros(d(F[0]), -3, 3) == [0] and zeros(d(F[1]), -3, 3) == [0], "E10 sommets en 0")

# ============================================================================
# E11 — contre-exemples
# ============================================================================
f = 3 * x - x ** 2 / 2
ok(sp.expand(d(f) - (3 - x)) == 0 and sign_on(d(d(f)), 0, 2, -1), "E11 1 f'=3-x décroissante")
ok(d(f).subs(x, 2) == 1 and sign_on(d(f), 0, 2, 1), "E11 1 f'>=1>0 sur [0;2]")
f = -(x - 4) ** 2
ok(d(f, 2) == -2, "E11 2 f''=-2")
ok(sp.expand(d(f) - (8 - 2 * x)) == 0 and d(f).subs(x, 3) == 2 and sign_on(d(f), 1, 3, 1), "E11 2 f'>=2>0 sur [1;3]")
f = (x - 2) ** 2
ok(d(f).subs(x, 2) == 0 and d(f, 2) == 2, "E11 3 f'(2)=0, f''=2")
f = (x - 3) ** 2
ok(d(f, 2) == 2 and sp.expand(d(f) - (2 * x - 6)) == 0 and sign_on(d(f), 0, 3, -1), "E11 4 convexe, décroissante sur [0;3]")

# ============================================================================
# E12 — v=-0.4t^2+4t, d=-(2/15)t^3+2t^2
# ============================================================================
v = -sp.Rational(2, 5) * t ** 2 + 4 * t
dist = -sp.Rational(2, 15) * t ** 3 + 2 * t ** 2
a = d(v, 1, t)
ok(on_grid(v, [(0, 0), (5, 10), (10, 0)], t), "E12 points de grille")
ok(sp.expand(d(dist, 1, t) - v) == 0 and dist.subs(t, 0) == 0, "E12 d'=v, d(0)=0")
ok(sp.expand(a - (-sp.Rational(4, 5) * t + 4)) == 0 and sp.expand(d(dist, 2, t) - a) == 0, "E12 a=d''=-0.8t+4")
ok(sign_on(a, 0, 5, 1, t) and sign_on(a, 5, 10, -1, t), "E12 1 accélère / freine")
ok(sign_on(v, 0, 10, 1, t), "E12 2 v>=0 : d croissante")
ok(zeros(a, 0, 10, t) == [5] and v.subs(t, 5) == 10, "E12 3 inflexion t=5, v max 10")
ok(v.subs(t, 10) == 0, "E12 3 arrêt en t=10")
ok(a.subs(t, 8) == sp.Rational(-12, 5) and v.subs(t, 8) == sp.Rational(32, 5), "E12 4 a(8)=-2.4, v(8)=6.4")
ok(max(float(v.subs(t, sp.Rational(k, 10))) for k in range(0, 101)) <= 11, "E12 courbe dans la fenêtre")

# ============================================================================
# E13 — N=1000/(1+e^(-0.5(t-10)))
# ============================================================================
u = sp.exp(-sp.Rational(1, 2) * (t - 10))
N = 1000 / (1 + u)
Np = d(N, 1, t)
ok(sp.simplify(Np - 500 * u / (1 + u) ** 2) == 0, "E13 N'=500u/(1+u)^2")
ok(sign_on(Np, 0, 20, 1, t), "E13 1 N croissante")
ok(N.subs(t, 10) == 500, "E13 2 N(10)=500")
ok(sp.simplify(d(N, 2, t).subs(t, 10)) == 0, "E13 2 N''(10)=0")
ok(sign_on(d(N, 2, t), 0, 10, 1, t) and sign_on(d(N, 2, t), 10, 20, -1, t), "E13 2 convexe [0;10], concave [10;20]")
ok(sp.simplify(Np.subs(t, 10)) == 125, "E13 3 N'(10)=125")
ok(sp.simplify(Np.subs(t, 10) * (6 - 10) + 500) == 0, "E13 3b tangente passe par (6;0)")
ok(sp.simplify(Np.subs(t, 10) * (14 - 10) + 500) == 1000, "E13 tangente passe par (14;1000)")
ok(round(float(N.subs(t, 14))) == 881, "E13 4 N(14)≈881")
ok(float(d(Np, 1, t).subs(t, 14)) < 0, "E13 4 N' décroît au jour 14")
ok(0 < float(N.subs(t, 0)) < 10 and 990 < float(N.subs(t, 20)) < 1000, "E13 courbe dans la fenêtre")
ok(max(float(Np.subs(t, sp.Rational(k, 10))) for k in range(0, 201)) <= 140, "E13 5 N' dans la fenêtre [0;140]")

# ============================================================================
# E14 — f=x^6/6-2x^5+25x^4/4, f'=x^3(x-5)^2, f''=5x^2(x-3)(x-5) sur [-1 ; 6]
# ============================================================================
f14 = x ** 6 / 6 - 2 * x ** 5 + sp.Rational(25, 4) * x ** 4
fp14 = d(f14)
fs14 = d(f14, 2)
ok(sp.expand(fp14 - x ** 3 * (x - 5) ** 2) == 0, "E14 f'=x^3(x-5)^2")
ok(sp.expand(fs14 - 5 * x ** 2 * (x - 3) * (x - 5)) == 0, "E14 f''=5x^2(x-3)(x-5)")
# zéros et multiplicités
ok(zeros(fp14, -1, 6) == [0, 5] and sp.roots(sp.Poly(fp14, x)) == {0: 3, 5: 2}, "E14 zéros de f' : 0 (triple), 5 (double)")
ok(zeros(fs14, -1, 6) == [0, 3, 5] and sp.roots(sp.Poly(fs14, x)) == {0: 2, 3: 1, 5: 1}, "E14 zéros de f'' : 0 (double), 3, 5")
ok(fp14.subs(x, 3) != 0, "E14 f'(3) non nul")
# ligne de f' : - | 0 | + | (3) + | 0 | +
ok(sign_on(fp14, -1, 0, -1) and sign_on(fp14, 0, 3, 1) and sign_on(fp14, 3, 5, 1) and sign_on(fp14, 5, 6, 1)
   and fp14.subs(x, 6) > 0, "E14 tableau de signes de f'")
# ligne de f'' : + | 0 | + | 0 | - | 0 | +
ok(sign_on(fs14, -1, 0, 1) and sign_on(fs14, 0, 3, 1) and sign_on(fs14, 3, 5, -1) and sign_on(fs14, 5, 6, 1)
   and fs14.subs(x, 6) > 0 and fp14.subs(x, -1) < 0 and fs14.subs(x, -1) > 0, "E14 tableau de signes de f''")


def change_signe(g, a, h=sp.Rational(1, 100)):
    return float(g.subs(x, a - h)) * float(g.subs(x, a + h)) < 0


# question 1 : le tableau (s'annule, change de signe) pour f' et f''
tab14 = {0: (True, True, True, False), 3: (False, False, True, True), 5: (True, False, True, True)}
for a0, (z1, c1, z2, c2) in tab14.items():
    ok((fp14.subs(x, a0) == 0) == z1 and change_signe(fp14, a0) == c1, f"E14 1 ligne f' en {a0}")
    ok((fs14.subs(x, a0) == 0) == z2 and change_signe(fs14, a0) == c2, f"E14 1 ligne f'' en {a0}")
# question 2 : un seul extremum local sur ]-1;6[, minimum en 0 ; inflexions en 3 et 5
ok([a0 for a0 in zeros(fp14, -1, 6) if -1 < a0 < 6 and change_signe(fp14, a0)] == [0], "E14 2 seul extremum en 0")
ok(float(fp14.subs(x, -sp.Rational(1, 100))) < 0 < float(fp14.subs(x, sp.Rational(1, 100))), "E14 2 minimum en 0")
ok([a0 for a0 in zeros(fs14, -1, 6) if change_signe(fs14, a0)] == [3, 5], "E14 2 inflexions en 3 et 5")
# question 2 : f'(0)=f''(0)=0 et pourtant minimum
ok(fp14.subs(x, 0) == 0 and fs14.subs(x, 0) == 0, "E14 f'(0)=f''(0)=0")
# question 3 : f croissante sur [3;6], convexe sur [-1;3]
ok(sign_on(fp14, 3, 5, 1) and sign_on(fp14, 5, 6, 1) and fp14.subs(x, 5) == 0, "E14 3a f croissante sur [3;6] malgré f'(5)=0")
ok(sign_on(fs14, -1, 0, 1) and sign_on(fs14, 0, 3, 1) and fs14.subs(x, 0) == 0, "E14 3b f convexe sur [-1;3] malgré f''(0)=0")
# question 4 : tangente horizontale en 5, la courbe la traverse
y5 = f14.subs(x, 5)
ok(fp14.subs(x, 5) == 0 and change_signe(fs14, 5), "E14 4 tangente horizontale, inflexion")
ok(float(f14.subs(x, sp.Rational(49, 10)) - y5) < 0 < float(f14.subs(x, sp.Rational(51, 10)) - y5), "E14 4 la courbe traverse sa tangente")

print(f"{nb} assertions OK")
