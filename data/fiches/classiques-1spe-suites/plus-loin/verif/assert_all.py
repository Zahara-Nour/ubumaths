"""Vérification des résultats des corrigés — « Suites · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; ceux des énoncés, à trous, doivent
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-suites/plus-loin/verif/assert_all.py
"""

import json
import math
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

getcontext().prec = 60
ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(expr) == 0, label)


n, k = sp.symbols("n k", integer=True, nonnegative=True)
x, q, A, B, u, a, b, s, w = sp.symbols("x q A B u a b s w", positive=True)

# ── Programmes : lecture dans les .md ───────────────────────────────────────


def programmes(chemin):
    texte = (ICI / chemin).read_text(encoding="utf8")
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", texte, re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def execute(code):
    espace = {}
    exec(code, espace)  # noqa: S102 - code de la fiche elle-même
    return espace


FONCTIONS = {}
for cle, version, a_trous in [
    ("P02", "guided", True),
    ("P02", "autonomous", False),
    ("P03", "guided", True),
    ("P03", "autonomous", False),
    ("P04", "guided", True),
]:
    codes = []
    for corrige, enonce in (("sol", "md"), ("sol-en", "en")):
        progs = programmes(f"{corrige}/{cle}-{version}.md")
        ok(len(progs) == 1, f"{cle} {version} {corrige} : un programme")
        codes.append(progs[0])
        trous = programmes(f"{enonce}/{cle}-{version}.md")
        if a_trous:
            motif = r".+?".join(re.escape(p) for p in re.split(r"\.{6,}", trous[0])).replace(r"\ :", r"\ ?:")
            ok("......" in trous[0], f"{cle} {enonce} énoncé à trous")
            ok(re.fullmatch(motif, progs[0]), f"{cle} {enonce} énoncé complété = corrigé")
        else:
            ok(trous == [], f"{cle} autonome : aucun programme donné")
    ok(codes[0] == codes[1], f"{cle} {version} même programme en français et en anglais")
    FONCTIONS[cle, version] = execute(codes[0])

# ── P01 récurrence ──────────────────────────────────────────────────────────
S = [None] + [sum(2 * i - 1 for i in range(1, m + 1)) for m in range(1, 60)]
ok(S[1:5] == [1, 4, 9, 16], "P01 1a S1..S4")
ok(all(S[m] == m**2 for m in range(1, 60)), "P01 1b S_n=n²")
ok(all(S[m + 1] == S[m] + 2 * m + 1 for m in range(1, 59)), "P01 1b S_{n+1}=S_n+2n+1")
zero(n**2 + 2 * n + 1 - (n + 1) ** 2, "P01 1b hérédité")
U = [1]
for m in range(40):
    U.append(2 * U[m] - m + 1)
ok(U[:5] == [1, 3, 6, 11, 20], "P01 2a u0..u4")
ok([U[m] - 2**m for m in range(5)] == [0, 1, 2, 3, 4], "P01 2a u_n-2^n")
ok(all(U[m] == 2**m + m for m in range(41)), "P01 2b u_n=2^n+n")
zero(2 * (2**n + n) - n + 1 - (2 ** (n + 1) + n + 1), "P01 2b hérédité")
zero((1 + n * x) * (1 + x) - (1 + (n + 1) * x + n * x**2), "P01 3 développement")
ok(all((1 + F(t, 7)) ** m >= 1 + m * F(t, 7) for t in range(1, 40) for m in range(12)), "P01 3 Bernoulli")
zero(10 * (10**n + 1) - 9 - (10 ** (n + 1) + 1), "P01 4a égalité")
zero(10 * 9 * k - 9 - 9 * (10 * k - 1), "P01 4a factorisation")
ok(all((10**m + 1) % 9 == 2 for m in range(200)), "P01 4b reste 2, jamais divisible")
ok(all(10**m - 1 == int("9" * m or "0") for m in range(50)), "P01 4b 10^n-1 = n chiffres 9")

# ── P02 Héron ───────────────────────────────────────────────────────────────
H = [F(2)]
for _ in range(6):
    H.append((H[-1] + 2 / H[-1]) / 2)
ok(H[1:4] == [F(3, 2), F(17, 12), F(577, 408)], "P02 1b u1, u2, u3")
ok(F(3, 2) + F(4, 3) == F(17, 6) and F(17, 12) + F(24, 17) == F(577, 204), "P02 1b sommes intermédiaires")
suiv = (u + 2 / u) / 2
r2 = sp.sqrt(2)
zero(suiv - r2 - (u - r2) ** 2 / (2 * u), "P02 2a u_{n+1}-√2")
zero(suiv - r2 - (u**2 - 2 * r2 * u + 2) / (2 * u), "P02 2a étape")
ok(all(t * t > 2 for t in H), "P02 2b u_n>√2")
zero(suiv - u - (2 - u**2) / (2 * u), "P02 2c différence")
ok(all(H[i + 1] < H[i] for i in range(6)), "P02 2c décroissante")
rac = Decimal(2).sqrt()
E = [Decimal(t.numerator) / Decimal(t.denominator) - rac for t in H]
ok(all(0 < E[i + 1] < E[i] ** 2 / 2 for i in range(5)), "P02 3a 0<e_{n+1}<e_n²/2")
ok(E[0] < 1 and all(E[i + 1] < E[i] / 2 for i in range(5)), "P02 3a e_{n+1}<e_n/2")
ok(all(E[i] <= E[0] / 2**i for i in range(6)), "P02 3a e_n<=e_0/2^n")
ok(round(E[1], 3) == Decimal("0.086"), "P02 3b e1")
ok(round(E[2], 4) == Decimal("0.0025"), "P02 3b e2")
ok(round(E[3], 7) == Decimal("0.0000021"), "P02 3b e3")
for version in ("guided", "autonomous"):
    h4 = FONCTIONS["P02", version]["heron"](4)
    ok(round(h4, 12) == 1.414213562375, f"P02 4 heron(4) {version}")
    ok(FONCTIONS["P02", version]["heron"](0) == 2, f"P02 4 heron(0) {version}")
    ok(f"{h4:.15f}"[:13] == str(rac)[:13] and f"{h4:.15f}"[13] != str(rac)[13], f"P02 4 11 décimales {version}")
    ok(round((h4 - math.sqrt(2)) * 1e12, 1) == 1.6, f"P02 4 écart 1.6e-12 {version}")
ok(str(rac)[:14] == "1.414213562373", "P02 4 √2")

# ── P03 série harmonique ────────────────────────────────────────────────────
Ha = [F(0)]
for m in range(1, 1025):
    Ha.append(Ha[-1] + F(1, m))
ok(Ha[1:5] == [1, F(3, 2), F(11, 6), F(25, 12)], "P03 1a H1..H4")
ok(all(Ha[m + 1] - Ha[m] == F(1, m + 1) for m in range(1, 200)), "P03 1b différence")
ok(all(Ha[2 * m] - Ha[m] >= F(1, 2) for m in range(1, 513)), "P03 2a H_2n-H_n>=1/2")
ok(all(len(range(m + 1, 2 * m + 1)) == m for m in range(1, 50)), "P03 2a n termes")
ok(all(Ha[2**j] >= 1 + F(j, 2) for j in range(11)), "P03 2b H_{2^k}>=1+k/2")
ok(min(j for j in range(100) if 1 + F(j, 2) >= 10) == 18 and 2**18 == 262144, "P03 2c k=18")
# Seuils : sommes en entiers (arrondies par défaut puis par excès), donc sans doute d'arrondi
ECH = 10**40
bas = haut = 0
seuils = {}
certain = True
m = 0
while 10 not in seuils:
    m += 1
    bas += ECH // m
    haut += ECH // m + 1
    for S0 in (5, 10):
        if S0 not in seuils and bas > S0 * ECH:
            seuils[S0] = m
        elif S0 not in seuils:
            certain = certain and haut <= S0 * ECH
ok(certain and seuils == {5: 83, 10: 12367}, "P03 3 seuils exacts")
for version in ("guided", "autonomous"):
    f = FONCTIONS["P03", version]["seuil"]
    ok(f(5) == 83 and f(10) == 12367, f"P03 3 seuil(5), seuil(10) {version}")
    ok(f(2) == 4, f"P03 4 quatre livres {version}")
ok(Ha[3] < 2 < Ha[4] and Ha[4] / 2 == F(25, 24), "P03 4 débord de 4 livres")
# Figures : décalages 1/2, 1/4, 1/6 depuis le haut
ok([round(float(F(1, 6)), 4), round(float(F(1, 6) + F(1, 4)), 4), round(float(Ha[3] / 2), 4)] == [0.1667, 0.4167, 0.9167], "P03 figure")

# ── P04 Archimède ───────────────────────────────────────────────────────────
c = sp.symbols("c")
ok(sp.simplify(sp.solve(sp.sqrt(3) / 2 * c - 1, c)[0] - 2 / sp.sqrt(3)) == 0, "P04 1b côté")
zero(3 * 2 / sp.sqrt(3) - 2 * sp.sqrt(3), "P04 1b a0=2√3")
an = 2 * a * b / (a + b)
zero(an - a - a * (b - a) / (a + b), "P04 2a")
zero(an - b - b * (a - b) / (a + b), "P04 2b")
a_, b_ = 2 * Decimal(3).sqrt(), Decimal(3)
PI = Decimal(str(sp.N(sp.pi, 50)))
e0 = a_ - b_
ab = [(a_, b_)]
for _ in range(10):
    a_ = 2 * a_ * b_ / (a_ + b_)
    b_ = (a_ * b_).sqrt()
    ab.append((a_, b_))
for i, (p, r) in enumerate(ab):
    ok(r < PI < p, f"P04 encadrement rang {i}")
    N = 6 * 2**i
    ok(abs(float(p) - N * math.tan(math.pi / N)) < 1e-12 and abs(float(r) - N * math.sin(math.pi / N)) < 1e-12, f"P04 formules admises, rang {i}")
    if i:
        p0, r0 = ab[i - 1]
        ok(p < p0 and r > r0, f"P04 2 sens de variation, rang {i}")
        ok(p - r < p - r0 < (p0 - r0) / 2, f"P04 3a rang {i}")
        ok(p - r < e0 / 2**i, f"P04 3b rang {i}")
ok(round(e0, 4) == Decimal("0.4641"), "P04 3b 2√3-3")
ok(round(e0 / 32, 4) == Decimal("0.0145") and round(e0 / 64, 4) == Decimal("0.0073"), "P04 3b n=5, n=6")
ok(e0 / 32 > Decimal("0.01") > e0 / 64 and 6 * 2**6 == 384, "P04 3b n=6")
b4, a4 = FONCTIONS["P04", "guided"]["archimede"](4)
ok(round(b4, 5) == 3.14103 and round(a4, 5) == 3.14271, "P04 4b archimede(4)")
ok(6 * 2**4 == 96 and 3.141 < b4 < math.pi < a4 < 3.143, "P04 4b encadrement")
ok(round(a4 - b4, 4) == 0.0017 and round(e0 / 16, 3) == Decimal("0.029"), "P04 4b écarts")

# ── P05 Binet ───────────────────────────────────────────────────────────────
r5 = sp.sqrt(5)
phi, psi = (1 + r5) / 2, (1 - r5) / 2
X = sp.symbols("X", real=True)
ok(set(sp.solve(X**2 - X - 1, X)) == {phi, psi}, "P05 1a solutions")
ok(sp.discriminant(X**2 - X - 1, X) == 5, "P05 1a discriminant")
ok(round(float(phi), 3) == 1.618 and round(float(psi), 3) == -0.618, "P05 1a valeurs")
for v, nom in ((phi, "φ"), (psi, "ψ")):
    ok(all(sp.expand(v ** (i + 2) - v ** (i + 1) - v**i) == 0 for i in range(12)), f"P05 1b {nom}")
zero(phi - psi - r5, "P05 2b φ-ψ")
AA, BB = sp.symbols("AA BB")
sol = sp.solve([AA + BB, AA * phi + BB * psi - 1], [AA, BB])
zero(sol[AA] - 1 / r5, "P05 2b A")
zero(sol[BB] + 1 / r5, "P05 2b B")
Fi = [0, 1]
while len(Fi) < 60:
    Fi.append(Fi[-1] + Fi[-2])
ok(all(sp.expand(phi**i - psi**i - r5 * Fi[i]) == 0 for i in range(31)), "P05 2c Binet")
R5 = Decimal(5).sqrt()
PHI, PSI = (1 + R5) / 2, (1 - R5) / 2
ok(all(abs(PSI**i / R5) < Decimal("0.5") for i in range(60)), "P05 3a |ψ^n/√5|<1/2")
ok(all(int((PHI**i / R5).to_integral_value()) == Fi[i] for i in range(60)), "P05 3a entier le plus proche")
ok(round(PHI**20 / R5, 5) == Decimal("6765.00003") and Fi[20] == 6765, "P05 3b F20")
ok(round(PHI**30 / R5, 7) == Decimal("832040.0000002") and Fi[30] == 832040, "P05 3b F30")
ok(all(sp.expand(Fi[i + 1] - phi * Fi[i] - psi**i) == 0 for i in range(25)), "P05 4 F_{n+1}-φF_n=ψ^n")
ok(Fi[5:7] == [5, 8] and Fi[10:12] == [55, 89] and Fi[15:17] == [610, 987], "P05 4 termes")
ok(8 / 5 == 1.6 and round(89 / 55, 5) == 1.61818 and round(987 / 610, 6) == 1.618033, "P05 4 quotients")
ok(round(float(phi), 6) == 1.618034, "P05 4 φ")

# ── P06 ordre 2 ─────────────────────────────────────────────────────────────


def ordre2(p, r, t0, t1, taille=40):
    t = [t0, t1]
    while len(t) < taille:
        t.append(p * t[-1] + r * t[-2])
    return t


uu = ordre2(5, -6, 1, 4)
ok(uu[2:5] == [14, 46, 146], "P06 1a")
Y = sp.symbols("Y", real=True)
ok(set(sp.solve(Y**2 - 5 * Y + 6, Y)) == {2, 3}, "P06 2a solutions")
ok(sp.discriminant(Y**2 - 5 * Y + 6, Y) == 1, "P06 2a discriminant")
gen = lambda j: A * 3**j + B * 2**j  # noqa: E731
ok(all(sp.expand(gen(j + 2) - 5 * gen(j + 1) + 6 * gen(j)) == 0 for j in range(10)), "P06 2b relation")
ok(sp.solve([AA + BB - 1, 3 * AA + 2 * BB - 4], [AA, BB]) == {AA: 2, BB: -1}, "P06 2b A, B")
ok(all(uu[j] == 2 * 3**j - 2**j for j in range(40)), "P06 2b formule")
vv = ordre2(4, -4, 1, 6)
ok(sp.solve(Y**2 - 4 * Y + 4, Y) == [2], "P06 3a racine double")
ok(all((j + 2) * 2 ** (j + 2) == 4 * (j + 1) * 2 ** (j + 1) - 4 * j * 2**j for j in range(20)), "P06 3a n2^n")
zero(2 * (n + 1) - n - (n + 2), "P06 3a étape")
ok(sp.solve([AA - 1, 2 * (AA + BB) - 6], [AA, BB]) == {AA: 1, BB: 2}, "P06 3b A, B")
ok(all(vv[j] == (1 + 2 * j) * 2**j for j in range(40)), "P06 3b formule")
tt = ordre2(1, -1, 1, 1, 120)
ok(sp.discriminant(Y**2 - Y + 1, Y) == -3, "P06 4a discriminant")
ok(tt[2:8] == [0, -1, -1, 0, 1, 1], "P06 4b t2..t7")
ok(all(tt[j + 6] == tt[j] for j in range(110)), "P06 4b période 6")
ok(100 == 6 * 16 + 4 and tt[100] == tt[4] == -1, "P06 4b t100")

# ── P07 homographique ───────────────────────────────────────────────────────
ff = lambda t: (4 * t - 2) / (t + 1)  # noqa: E731
L = [F(3)]
for _ in range(30):
    L.append(ff(L[-1]))
ok(L[1:3] == [F(5, 2), F(16, 7)], "P07 1a u1, u2")
ok(4 * F(5, 2) - 2 == 8 and F(5, 2) + 1 == F(7, 2), "P07 1a numérateur, dénominateur")
zero(ff(u) - 1 - 3 * (u - 1) / (u + 1), "P07 1b")
ok(all(t > 1 for t in L), "P07 1b u_n>1")
Z = sp.symbols("Z", real=True)
ok(set(sp.solve(sp.Eq(ff(Z), Z), Z)) == {1, 2}, "P07 2a points fixes")
ok(sp.discriminant(Z**2 - 3 * Z + 2, Z) == 1, "P07 2a discriminant")
zero(ff(u) - 2 - 2 * (u - 2) / (u + 1), "P07 2b u_{n+1}-2")
V = [(t - 2) / (t - 1) for t in L]
ok(V[0] == F(1, 2) and all(V[i + 1] == F(2, 3) * V[i] for i in range(30)), "P07 2b géométrique")
ok(all(V[i] == F(1, 2) * F(2, 3) ** i for i in range(31)), "P07 2b v_n")
ok(all(L[i] == (2 - V[i]) / (1 - V[i]) for i in range(31)), "P07 2c u_n")
ok(0 < L[30] - 2 < F(1, 10**4) and all(L[i + 1] < L[i] for i in range(30)), "P07 2c vers 2")
ok([round(float(t), 2) for t in L[1:4]] == [2.5, 2.29, 2.17], "P07 2c valeurs du graphique")
ok(sp.solve(sp.Eq(Z / (1 + Z), Z), Z) == [0], "P07 3a seul point fixe 0")
W = [F(1)]
for _ in range(30):
    W.append(W[-1] / (1 + W[-1]))
zero(1 / (w / (1 + w)) - 1 / w - 1, "P07 3b raison 1")
ok(all(W[i] == F(1, i + 1) > 0 for i in range(31)), "P07 3b w_n=1/(n+1)")

# ── Fichiers de la fiche ────────────────────────────────────────────────────
plan = json.loads((ICI / "plan.json").read_text(encoding="utf8"))
cles = [e["key"] for e in plan["exercises"]]
ok(cles == [f"P0{i}" for i in range(1, 8)], "plan : P01 à P07")
attendus = {f"{c_}-guided.md" for c_ in cles} | {"P02-autonomous.md", "P03-autonomous.md"}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.name for p in (ICI / d).glob("*.md")} == attendus, f"fichiers de {d}/")

print(f"✅ {nb} assertions passées")
