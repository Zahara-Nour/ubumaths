"""Vérification des résultats des corrigés — « Suites · Grands classiques » (Tle spé, récurrence et limites).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés (les énoncés n'en donnent aucun).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-recurrence-limites/classiques/verif/assert_all.py
"""

import contextlib
import io
import itertools
import json
import math
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
getcontext().prec = 120
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


# Valeurs d'essai exactes : plus nombreuses que le degré des identités vérifiées (4 au plus), donc
# l'égalité sur ces valeurs prouve l'identité entre fractions rationnelles (une variable à la fois).
ESSAIS = [F(p, d) for p in (2, 3, 5, 7, 11, 13, 17) for d in (1, 9)]


def nul(f, label):
    """f (une ou deux variables) est nulle sur toutes les valeurs d'essai, en calcul exact."""
    nb = f.__code__.co_argcount
    ok(all(f(*xs) == 0 for xs in itertools.product(ESSAIS, repeat=nb)), label)


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def lancer(code):
    """Exécute un programme de corrigé ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


# ── Fichiers : FR et EN au complet, même numérotation, mêmes programmes ─────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C04", "C03", "C05"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(r"^(\d\.|   [a-d]\.)", lire(d, nom), re.M) for d in ("md", "sol", "en", "sol-en")]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    ok(programmes("sol", nom) == programmes("sol-en", nom), f"{nom} : programmes FR = EN")
    ok(programmes("md", nom) == programmes("en", nom) == [], f"{nom} : pas de programme dans l'énoncé")
    # Tout renvoi « question 2) b) » désigne une question qui existe.
    for d in ("md", "sol", "en", "sol-en"):
        existants, courant = set(), ""
        for x in re.findall(r"^(\d\.|   [a-d]\.)", lire(d, nom), re.M):
            if x[0] != " ":
                courant = x[0]
                existants.add((courant, ""))
            else:
                existants.add((courant, x.strip()[0]))
        for ligne in re.findall(r"questions? \d\)[^.,;:]{0,14}", lire(d, nom)):
            for q, s in re.findall(r"(\d)\)(?: ([a-d])\))?", ligne):
                ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

# ── C01 crayons ─────────────────────────────────────────────────────────────
for k in range(1, 30):  # crayons communs aux deux groupes de k crayons parmi k + 1
    communs = set(range(1, k + 1)) & set(range(2, k + 2))
    ok(len(communs) == k - 1, f"C01 {k - 1} crayons communs")
    ok((len(communs) >= 1) == (k >= 2), "C01 argument correct ssi n >= 2")
ok(set(range(1, 4)) & set(range(2, 5)) == {2, 3}, "C01 de 3 à 4 : c_2 et c_3 communs")


def couleurs_forcees(k):
    """Deux groupes unicolores de k crayons parmi k + 1 : les k + 1 sont-ils forcément unicolores ?"""
    coloriages = [[(m >> i) & 1 for i in range(k + 1)] for m in range(2 ** (k + 1))]
    return all(len(set(c)) == 1 for c in coloriages if len(set(c[:-1])) == 1 and len(set(c[1:])) == 1)


ok([couleurs_forcees(k) for k in range(1, 7)] == [False] + [True] * 5, "C01 l'argument n'échoue qu'à n=1")
ok([2**k for k in range(5)] == [1, 2, 4, 8, 16] and [k**2 for k in range(5)] == [0, 1, 4, 9, 16], "C01 tableau")
ok([2**k >= k**2 for k in range(5)] == [True, True, True, False, True], "C01 Q(0) à Q(4)")
nul(lambda k: 2 * k**2 - (k + 1) ** 2 - (k**2 - 2 * k - 1), "C01 2n²-(n+1)²")
nul(lambda k: (k - 1) ** 2 - 2 - (k**2 - 2 * k - 1), "C01 (n-1)²-2")
ok(all(2 * k * k >= (k + 1) ** 2 for k in range(3, 500)), "C01 2n²>=(n+1)² pour n>=3")
ok([k for k in range(500) if 2**k < k * k] == [3], "C01 faux seulement en 3")

# ── C02 Bernoulli ───────────────────────────────────────────────────────────
nul(lambda k, x: (1 + k * x) * (1 + x) - (1 + (k + 1) * x + k * x**2), "C02 développement")
for num in range(-19, 60):
    x = F(num, 20)
    ok(all((1 + x) ** k >= 1 + k * x for k in range(40)), f"C02 Bernoulli x={x}")
    ok(all((1 + x) ** (k + 1) >= (1 + k * x) * (1 + x) >= 1 + (k + 1) * x for k in range(40)), f"C02 hérédité x={x}")
for q in (F(1, 2), F(9, 10)):
    ok(all(q**k == 1 / (1 / q) ** k for k in range(20)) and q**200 < F(1, 10**6), f"C02 q={q} : limite 0")
for q in (F(-1, 2), F(-9, 10)):
    ok(all(-(abs(q) ** k) <= q**k <= abs(q) ** k for k in range(40)) and abs(q**200) < F(1, 10**6), f"C02 q={q}")
    ok(all(q**k == (abs(q) ** k if k % 2 == 0 else -(abs(q) ** k)) for k in range(40)), "C02 parité")
ok(F(0) ** 0 == 1 and all(F(0) ** k == 0 for k in range(1, 9)), "C02 q=0 : nul à partir du rang 1")
ok(all((-1) ** (2 * p) == 1 and (-1) ** (2 * p + 1) == -1 for p in range(20)), "C02 q=-1")
q = F(-3, 2)
ok(all(q ** (2 * p) == (q * q) ** p and q ** (2 * p + 1) == q * (q * q) ** p for p in range(40)), "C02 q<-1")
ok(q * q > 1 and q**80 > 10**12 and q**81 < -(10**12), "C02 q<-1 : +oo et -oo")
r = F(101, 100)
ok(min(k for k in range(99000, 101000) if 1 + F(k, 100) > 1000) == 99901, "C02 rang garanti 99901")
ok(next(k for k in range(2000) if r**k > 1000) == 695, "C02 premier rang 695 (exact)")
ok((f"{float(r**694):.1f}", f"{float(r**695):.1f}") == ("997.8", "1007.8"), "C02 valeurs encadrantes")
ok(99901 / 695 > 100, "C02 plus de 100 fois plus grand")
for nom in ("C02-guided", "C02-autonomous"):
    ok(lancer(programmes("sol", nom)[0])[1] == "695\n", f"{nom} programme affiche 695")

# ── C04 somme des inverses des carrés ───────────────────────────────────────
nul(lambda k: 1 / (k - 1) - 1 / k - 1 / (k * (k - 1)), "C04 1/(k-1)-1/k")
nul(lambda k: 1 / k - 1 / (k + 1) - 1 / (k * (k + 1)), "C04 1/k-1/(k+1)")
s = [F(0)]
for k in range(1, 121):
    s.append(s[-1] + F(1, k * k))
ok(s[1:4] == [1, F(5, 4), F(49, 36)], "C04 S_1, S_2, S_3")
ok(all(F(1, k * k) <= F(1, k - 1) - F(1, k) for k in range(2, 400)), "C04 majoration de 1/k²")
ok(all(F(1, k * k) >= F(1, k) - F(1, k + 1) for k in range(1, 400)), "C04 minoration de 1/k²")
ok(all(s[k] <= 2 - F(1, k) for k in range(1, 121)), "C04 S_n<=2-1/n")
ok(all(2 - F(1, k) + F(1, (k + 1) ** 2) <= 2 - F(1, k + 1) for k in range(1, 400)), "C04 hérédité")
ok(
    all(F(1, a + 1) - F(1, p + 1) <= s[p] - s[a] <= F(1, a) - F(1, p) for a in range(1, 60) for p in range(a + 1, 121)),
    "C04 encadrement de S_p-S_n",
)
ell = math.pi**2 / 6
ok(all(float(s[k]) + 1 / (k + 1) <= ell <= float(s[k]) + 1 / k for k in range(1, 121)), "C04 encadrement de l")
somme = lancer(programmes("sol", "C04-guided")[0])[0]["somme"]
ok(str(somme(10)).startswith("1.5497677") and f"{float(s[10]):.6f}" == "1.549768", "C04 S_10")
bas, haut = s[10] + F(1, 11), s[10] + F(1, 10)
ok((f"{float(bas):.5f}", f"{float(haut):.5f}") == ("1.64068", "1.64977"), "C04 bornes n=10")
ok(F(164, 100) < bas and haut < F(165, 100), "C04 1.640<l<1.650")
ok(haut - bas == F(1, 110) and f"{1 / 110:.3f}" == "0.009", "C04 amplitude 1/110")
m = float((bas + haut) / 2)
ok(abs(m - float(s[10]) - (1 / 11 + 1 / 10) / 2) < 1e-12 and f"{m:.5f}" == "1.64522", "C04 milieu")
ok(f"{ell:.5f}" == "1.64493", "C04 pi²/6")
ok((f"{somme(100):.5f}", f"{somme(1000):.5f}") == ("1.63498", "1.64393"), "C04 S_100, S_1000")
ok((f"{somme(100):.6f}", f"{somme(1000):.6f}") == ("1.634984", "1.643935"), "C04 S_100, S_1000 à 1e-6")
ecarts = [abs(ell - v) for v in (somme(100), somme(1000), m)]
ok((f"{ecarts[0]:.2f}", f"{ecarts[1]:.3f}", f"{ecarts[2]:.4f}") == ("0.01", "0.001", "0.0003"), "C04 écarts")
ok(min(ecarts) == ecarts[2], "C04 le milieu est le plus proche")
lignes = lancer(programmes("sol", "C04-autonomous")[0])[1].split("\n")
ok([x.split()[0] for x in lignes[:3]] == ["10", "100", "1000"], "C04 autonome : trois lignes")
ok([f"{float(x.split()[1]):.6f}" for x in lignes[:3]] == ["1.549768", "1.634984", "1.643935"], "C04 autonome : valeurs")

# ── C03 moyenne arithmético-géométrique (120 chiffres) ──────────────────────
# On pose x = racine de a_n et y = racine de b_n : a_n = x², b_n = y², racine de a_n b_n = xy.
nul(lambda x, y: (x * x + y * y) / 2 - x * y - (x - y) ** 2 / 2, "C03 a_{n+1}-b_{n+1}")
nul(lambda x, y: (x - y) * (x + y) - (x * x - y * y), "C03 identité remarquable")
nul(lambda x, y: (x - y) ** 2 / 2 - (x * x - y * y) ** 2 / (2 * (x + y) ** 2), "C03 e_{n+1}")
nul(lambda x, y: (x + y) / 2 - x - (y - x) / 2, "C03 a_{n+1}-a_n")
a, b = [Decimal(2)], [Decimal(1)]
for _ in range(7):
    a.append((a[-1] + b[-1]) / 2)
    b.append((a[-2] * b[-1]).sqrt())
ok(a[1] == Decimal("1.5") and b[1] == Decimal(2).sqrt(), "C03 a_1, b_1")
ok((f"{a[2]:.4f}", f"{b[2]:.4f}") == ("1.4571", "1.4565"), "C03 a_2, b_2")
for k in range(6):
    ok(1 <= b[k] <= b[k + 1] <= a[k + 1] <= a[k] <= 2, f"C03 encadrement rang {k}")
    e, e2 = a[k] - b[k], a[k + 1] - b[k + 1]
    ok(a[k].sqrt() + b[k].sqrt() >= 2 and 0 <= e2 <= e * e / 8, f"C03 e_{k + 1}<=e_{k}²/8")
borne = [F(1)]
for _ in range(4):
    borne.append(borne[-1] ** 2 / 8)
ok(borne[1:] == [F(1, 8), F(1, 512), F(1, 2097152), F(1, 2**45)], "C03 majorants")
ok(2097152 == 2**21, "C03 2^21")
ok(all(F(a[k] - b[k]) <= borne[k] for k in range(5)), "C03 e_n <= majorant")
ok(borne[3] < F(5, 10**7) and borne[4] < F(3, 10**14) < F(1, 10**12), "C03 5e-7, 3e-14, 1e-12")
ok(f"{float(borne[4]):.1e}" == "2.8e-14", "C03 2^-45")
ok(borne[3] > F(1, 10**12), "C03 la garantie commence bien au rang 4")
lim = a[7]
ok((f"{lim:.10f}", f"{lim:.12f}") == ("1.4567910310", "1.456791031047"), "C03 limite")
ok((f"{a[3]:.8f}", f"{b[3]:.8f}") == ("1.45679105", "1.45679101"), "C03 a_3, b_3")
for nom in ("C03-guided", "C03-autonomous"):
    sortie = [x.split() for x in lancer(programmes("sol", nom)[0])[1].splitlines()]
    ok([int(x[0]) for x in sortie] == [1, 2, 3, 4], f"{nom} programme : rangs")
    for k, x, y in sortie:
        ok(abs(Decimal(x) - a[int(k)]) < Decimal("1e-14") and abs(Decimal(y) - b[int(k)]) < Decimal("1e-14"), f"{nom} rang {k}")
    ok(sortie[3][1][:12] == sortie[3][2][:12] == "1.4567910310", f"{nom} dix décimales communes")

# ── C05 Fibonacci et nombre d'or ────────────────────────────────────────────
f = [0, 1, 1]
while len(f) < 60:
    f.append(f[-1] + f[-2])
ok(f[1:12] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89], "C05 F_1 à F_11")
qn = [None] + [F(f[k + 1], f[k]) for k in range(1, 59)]
ok(qn[1:6] == [1, 2, F(3, 2), F(5, 3), F(8, 5)], "C05 q_1 à q_5")
ok(all(f[k] > 0 and f[k + 1] >= f[k] and qn[k] >= 1 for k in range(1, 59)), "C05 F_n>0, croissante, q_n>=1")
ok(all(qn[k + 1] == 1 + 1 / qn[k] for k in range(1, 58)), "C05 q_{n+1}=1+1/q_n")
phi, psi = (1 + Decimal(5).sqrt()) / 2, (1 - Decimal(5).sqrt()) / 2
petit = Decimal("1e-100")
ok((-1) ** 2 - 4 * 1 * (-1) == 5, "C05 discriminant")
ok(all(abs(x * x - x - 1) < petit for x in (phi, psi)), "C05 solutions de x²-x-1=0")
ok((f"{phi:.3f}", f"{psi:.3f}") == ("1.618", "-0.618"), "C05 valeurs des solutions")
ok(abs(phi - 1 - 1 / phi) < petit, "C05 Phi=1+1/Phi")
nul(lambda x, y: 1 / x - 1 / y - (y - x) / (y * x), "C05 q_{n+1}-Phi")
dq = [None] + [Decimal(x.numerator) / Decimal(x.denominator) for x in qn[1:]]
ec = [None] + [abs(x - phi) for x in dq[1:]]
ok(abs(ec[1] - 1 / phi) < petit, "C05 |q_1-Phi|=1/Phi")
ok(all(ec[k + 1] <= ec[k] / phi + petit for k in range(1, 58)), "C05 contraction")
ok(all(ec[k] <= (1 / phi) ** k + petit for k in range(1, 59)), "C05 |q_n-Phi|<=(1/Phi)^n")
ok(all((dq[k] - phi) * (dq[k + 1] - phi) < 0 for k in range(1, 58)), "C05 Phi entre deux quotients consécutifs")
ok((qn[9], qn[10]) == (F(55, 34), F(89, 55)) and dq[9] < phi < dq[10], "C05 encadrement q_9, q_10")
ok((f"{dq[9]:.5f}", f"{dq[10]:.5f}") == ("1.61765", "1.61818"), "C05 valeurs q_9, q_10")
ok((89 * 34, 55 * 55, 55 * 34) == (3026, 3025, 1870) and qn[10] - qn[9] == F(1, 1870), "C05 amplitude 1/1870")
ok(next(k for k in range(1, 60) if (1 / phi) ** k <= Decimal("1e-6")) == 29, "C05 rang garanti 29")
ok((f"{(1 / phi) ** 28:.2E}", f"{(1 / phi) ** 29:.2E}") == ("1.41E-6", "8.70E-7"), "C05 puissances 28 et 29")
ok(next(k for k in range(1, 59) if ec[k] <= Decimal("1e-6")) == 16, "C05 premier rang 16 (exact)")
ok((f"{phi**2:.1f}", f"{phi:.1f}") == ("2.6", "1.6"), "C05 Phi², Phi")
ok(all(abs(ec[k] / ec[k + 1] - phi * dq[k]) < Decimal("1e-60") for k in range(1, 40)), "C05 écart divisé par Phi q_n")
for nom in ("C05-guided", "C05-autonomous"):
    espace, sortie = lancer(programmes("sol", nom)[0])
    ok(sortie == "16\n", f"{nom} programme affiche 16")
    ok((espace["a"], espace["b"]) == (f[16], f[17]), f"{nom} a=F_n et b=F_(n+1)")

print(f"{n} assertions vérifiées")
