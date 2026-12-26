"""Vérification des résultats des corrigés — « Loi binomiale · Grands classiques » (Tle spé).

Chaque résultat des corrigés est recalculé (Fraction, dénombrement complet), puis le texte est LU
dans les .md : programmes extraits et exécutés, nombres annoncés cherchés en français et en anglais.
Usage : <python> -I data/fiches/classiques-tspe-loi-binomiale/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, sqrt
from pathlib import Path

getcontext().prec = 50
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
CLES = [f"C0{i}-{v}" for i in range(1, 7) for v in ("guided", "autonomous")]
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, cle):
    return (DIR / dossier / f"{cle}.md").read_text()


def dit(cle, *extraits):
    """Le corrigé, FR et EN, contient chaque résultat vérifié."""
    for d in ("sol", "sol-en"):
        for e in extraits:
            ok(e in lire(d, cle), f"{d}/{cle} ne contient pas « {e} »")


def deux(num, *extraits):
    dit(f"{num}-guided", *extraits)
    dit(f"{num}-autonomous", *extraits)


def arrondi(x, attendu, label):
    """`attendu` est bien l'arrondi de x (erreur d'au plus une demi-unité du dernier chiffre)."""
    if isinstance(x, F):
        x = Decimal(x.numerator) / Decimal(x.denominator)
    x, a = Decimal(x), Decimal(attendu)
    ok(abs(x - a) <= Decimal(5).scaleb(a.as_tuple().exponent - 1), f"{label} : {x} / {attendu}")


def programmes(dossier, cle):
    motif = r"^[ ]*```python\n(.*?)^[ ]*```"
    return [textwrap.dedent(p) for p in re.findall(motif, lire(dossier, cle), re.S | re.M)]


def executer(dossier, cle):
    """Exécute à la suite tous les programmes du corrigé : (variables, texte affiché)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(compile("\n".join(programmes(dossier, cle)), f"{dossier}/{cle}", "exec"), espace)
    return espace, sortie.getvalue().split()


def meme_squelette(trous, complet):
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) == len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in p.split(".........")), q) for p, q in zip(u, v)
    )


def b(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def au_moins(n, k, p):
    return sum(b(n, j, p) for j in range(k, n + 1))


def poly(*c):
    """Polynôme : liste des coefficients, du degré 0 au plus haut."""
    return list(c)


def fois(*facteurs):
    r = [F(1)]
    for g in facteurs:
        s = [F(0)] * (len(r) + len(g) - 1)
        for i, x in enumerate(r):
            for j, y in enumerate(g):
                s[i + j] += x * y
        r = s
    return r


def plus(*termes):
    n = max(map(len, termes))
    return [sum((t[i] if i < len(t) else 0) for t in termes) for i in range(n)]


def moins(u, v):
    return plus(u, [-x for x in v])


def deriver(u):
    return [i * x for i, x in enumerate(u)][1:]


# ── Fichiers : complets, mêmes formules, mêmes questions et mêmes programmes en FR et en EN ──
EN_NOM = {
    "gagne": "wins", "plus_petit": "smallest", "seuil": "threshold", "esperance": "expected_value",
    "objectif": "target", "bit_faux": "wrong_bit",
}
plan = json.loads((DIR / "plan.json").read_text())
ok([e["key"] for e in plan["exercises"]] == [f"C0{i}" for i in range(1, 7)], "plan.json")
for d in DOSSIERS:
    ok(sorted(p.stem for p in (DIR / d).glob("*.md")) == sorted(CLES), f"fichiers de {d}")


def formules(texte):
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    texte = re.sub(r"\\text\{[^}]*\}", "", texte)
    return re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", texte, re.S)


def puces(texte):
    return re.findall(r"^\s*(\d+\.|[a-z]\.|-)(?=\s)", texte, re.M)


INTERDITS = (r"\quad", r"\boxed", r"\phantom", r"\varphi", r"\varepsilon", r"\lfloor", r"\rfloor", "{,}")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        u, v = lire(fr, cle), lire(en, cle)
        ok(sorted(formules(u)) == sorted(formules(v)), f"{cle} {fr}/{en} : formules différentes {set(formules(u)) ^ set(formules(v))}")
        ok(puces(u) == puces(v), f"{cle} {fr}/{en} : questions différentes")
        pu = [re.sub(r"\w+", lambda m: EN_NOM.get(m[0], m[0]), p) for p in programmes(fr, cle)]
        ok(pu == programmes(en, cle), f"{cle} {fr}/{en} : programmes différents")
    ok(puces(lire("md", cle)) == puces(lire("sol", cle)), f"{cle} : énoncé et corrigé, questions différentes")
    for d in DOSSIERS:
        t = lire(d, cle)
        ok(not any(m in t for m in INTERDITS), f"{d}/{cle} : commande interdite")
        ok(not re.search(r"\d,\d", re.sub(r"```.*?```", "", t, flags=re.S)), f"{d}/{cle} : virgule décimale")
        # `~0!=1~` se lit « 0 différent de 1 » : factorielle suivie de « = » entre dollars
        ok(not re.search(r"~[^~\n$]*!=[^~\n$]*~", t), f"{d}/{cle} : != dans ~…~")
        for ligne in "\n".join(programmes(d, cle)).splitlines():
            ok(len(ligne) <= 48, f"{d}/{cle} : ligne Python trop longue")

SIXIEME, DEMI = F(1, 6), F(1, 2)

# ── C01 Pepys ───────────────────────────────────────────────────────────────
ok(au_moins(6, 1, SIXIEME) == 1 - F(5, 6) ** 6 == F(31031, 46656), "C01 pari I exact")
dit("C01-guided", r"\dfrac{31\,031}{46\,656}")
ok(au_moins(12, 2, SIXIEME) == 1 - F(5, 6) ** 12 - 2 * F(5, 6) ** 11, "C01 pari II exact")
ok(12 * SIXIEME == 2, "C01 12/6")
for x, a in ((au_moins(6, 1, SIXIEME), "0.6651"), (au_moins(12, 2, SIXIEME), "0.6187"),
             (au_moins(18, 3, SIXIEME), "0.5973"), (b(18, 0, SIXIEME), "0.0376"),
             (b(18, 1, SIXIEME), "0.1352"), (b(18, 2, SIXIEME), "0.2299"),
             (au_moins(13, 2, SIXIEME), "0.6635"), (au_moins(14, 2, SIXIEME), "0.7040")):
    arrondi(x, a, "C01")
    deux("C01", a)
for x, a in ((b(6, 1, SIXIEME), "0.4019"), (b(12, 2, SIXIEME), "0.2961"), (b(18, 3, SIXIEME), "0.2452")):
    arrondi(x, a, "C01 tomber juste")
    dit("C01-guided", a)
for n in range(2, 40):
    ok(au_moins(n, 2, SIXIEME) == 1 - F(5, 6) ** n - F(n, 6) * F(5, 6) ** (n - 1), "C01 4a formule")
    ok(au_moins(n + 1, 2, SIXIEME) > au_moins(n, 2, SIXIEME), "C01 4b")
ok(min(n for n in range(2, 40) if au_moins(n, 2, SIXIEME) >= au_moins(6, 1, SIXIEME)) == 14, "C01 14 dés")
TABLE = {1: "0.6651", 2: "0.6187", 3: "0.5973", 4: "0.5845", 5: "0.5757", 10: "0.5536", 100: "0.5170"}
for N, a in TABLE.items():
    arrondi(au_moins(6 * N, N, SIXIEME), a, f"C01 N={N}")
    deux("C01", f"| ${N}$ | ${6 * N}$ | ${a}$ |")
for v in ("guided", "autonomous"):
    for d in ("sol", "sol-en"):
        esp, aff = executer(d, f"C01-{v}")
        ok([float(x) for x in aff] == [float(y) for N, a in TABLE.items() for y in (N, a)], f"C01 {d} {v} affichage")
        ok(abs(esp["proba"](18, 3) - float(au_moins(18, 3, SIXIEME))) < 1e-12, "C01 proba")
for d, s in (("md", "sol"), ("en", "sol-en")):
    ok(meme_squelette(programmes(d, "C01-guided")[0], programmes(s, "C01-guided")[0]), "C01 programme à trous")
ok(all(abs(comb(9, j) * (1 / 6) ** j * (5 / 6) ** (9 - j) - comb(9, j) * 5 ** (9 - j) / 6**9) < 1e-12 for j in range(10)), "C01 autre écriture")

# ── C02 Tennis ──────────────────────────────────────────────────────────────
P, Q = poly(F(0), F(1)), poly(F(1), F(-1))
f = plus(fois([F(3)], P, P, Q), fois(P, P, P))
g = plus(fois([F(10)], P, P, P, Q, Q), fois([F(5)], P, P, P, P, Q), fois(P, P, P, P, P))
ok(f == [0, 0, 3, -2], "C02 f")
ok(g == [0, 0, 0, 10, -15, 6], "C02 g")
h = moins(g, f)
ok(h == [0, 0, -3, 12, -15, 6] == fois([F(3)], P, P, Q, Q, [F(-1), F(2)]), "C02 h factorisée")
ok(fois(Q, Q, [F(-1), F(2)]) == [-1, 4, -5, 2], "C02 3a développement")
ok(fois([F(-1), F(1)], [F(1), F(-3), F(2)]) == [-1, 4, -5, 2], "C02 A2 factorisation")
ok(fois([F(-1), F(1)], [F(-1), F(2)]) == [1, -3, 2], "C02 A2 trinôme")
ok(deriver(h) == [0, -6, 36, -60, 30] == fois([F(6)], P, Q, [F(-1), F(5), F(-5)]), "C02 h'")
ok(fois(Q, [F(-1), F(5), F(-5)]) == [-1, 6, -10, 5] == fois([F(-1), F(1)], [F(1), F(-5), F(5)]), "C02 h' cubique")
ok((2 - 5 + 4 - 1, 5 - 10 + 6 - 1) == (0, 0) and 5**2 - 4 * 5 * 1 == 5, "C02 racines, discriminant")


# dénombrement : le vainqueur du match réel est celui des sets tous joués ; durée du match
def match(sets, m):
    a = c = 0
    for i, s in enumerate(sets):
        a, c = a + s, c + 1 - s
        if m in (a, c):
            return a == m, i + 1
    raise AssertionError


p6 = F(3, 5)
for m, ref in ((2, f), (3, g)):
    total, duree = F(0), {}
    for sets in product((0, 1), repeat=2 * m - 1):
        gagne, t = match(sets, m)
        ok(gagne == (sum(sets) >= m), "C02 1a sets inutiles")
        w = p6 ** sum(sets) * (1 - p6) ** (2 * m - 1 - sum(sets))
        total += w * gagne
        duree[t] = duree.get(t, 0) + w
    ok(total == sum(c * p6**i for i, c in enumerate(ref)), "C02 dénombrement")
    esp = sum(t * w for t, w in duree.items())
    if m == 2:
        ok(total == F("0.648") and duree == {2: F("0.52"), 3: F("0.48")} and esp == F("2.48"), "C02 5a")
    else:
        ok(total == F("0.68256"), "C02 g(0.6)")
        ok(duree == {3: F("0.28"), 4: F("0.3744"), 5: F("0.3456")} and esp == F("4.0656"), "C02 5bc")
ok(sum(c * DEMI**i for i, c in enumerate(f)) == sum(c * DEMI**i for i, c in enumerate(g)) == DEMI, "C02 p=1/2")
arrondi(F("4.0656"), "4.07", "C02 E(T)")
arrondi(F("4.0656") - F("2.48"), "1.59", "C02 écart de durée")
arrondi(F("0.68256"), "0.683", "C02 0.683")
ok(3 * p6 * (1 - p6) * (p6**2 + (1 - p6) ** 2) == F("0.3744") and p6 * (1 - p6) == F("0.24"), "C02 5b formule")
dit("C02-guided", "$0.648$ | $0.68256$", "=2.48$$", "0.216+0.064=0.28", "&= 0.3744", "0.3456", "4.0656", "~4.07~", "~1.59~", "~0.683~")
R5 = Decimal(5).sqrt()
p0 = (5 + R5) / 10
ok(abs(-5 * p0**2 + 5 * p0 - 1) < Decimal("1e-40") and abs(p0 * (1 - p0) - Decimal("0.2")) < Decimal("1e-40"), "C02 p0")
ok(abs(2 * p0 - 1 - R5 / 5) < Decimal("1e-40"), "C02 2p0-1")
hp0 = sum(Decimal(int(c)) * p0**i for i, c in enumerate(h))
ok(abs(hp0 - 3 * R5 / 125) < Decimal("1e-40") and hp0 < Decimal("0.054"), "C02 h(p0)")
arrondi(hp0, "0.0537", "C02 h(p0)")
arrondi(p0, "0.724", "C02 p0")
arrondi(p0, "0.72", "C02 72 %")
arrondi((5 - R5) / 10, "0.276", "C02 autre racine")
ok(max(range(500, 1001), key=lambda i: sum(float(c) * (i / 1000) ** j for j, c in enumerate(h))) == 724, "C02 maximum")
deux("C02", r"\approx 0.276", r"\approx 0.724", r"\dfrac{3\sqrt{5}}{125}", r"\approx 0.0537", "~5.4~")
for d, nom in (("sol", "gagne"), ("sol-en", "wins")):
    esp, aff = executer(d, "C02-guided")
    ok(aff == ["34", "135"], "C02 6 affichage")
    for p, m in ((p6, 34), (F(11, 20), 135)):
        ok(abs(esp[nom](m, float(p)) - float(au_moins(2 * m - 1, m, p))) < 1e-10, "C02 6 fonction")
ok(all(au_moins(2 * m - 1, m, p6) < F(19, 20) for m in range(1, 34)), "C02 34 minimal")
ok(all(au_moins(2 * m - 1, m, F(11, 20)) < F(19, 20) for m in range(1, 135)), "C02 135 minimal")
arrondi(au_moins(67, 34, p6), "0.9515", "C02 m=34")
arrondi(au_moins(65, 33, p6), "0.9490", "C02 m=33")
arrondi(au_moins(269, 135, F(11, 20)), "0.9501", "C02 m=135")
ok((2 * 34 - 1, 2 * 135 - 1) == (67, 269), "C02 nombres de sets")
dit("C02-guided", "`34 135`", "~67~", "~269~", "~0.9515~", "~0.9490~", "~0.9501~")
for v in ("guided", "autonomous"):
    for d in DOSSIERS:
        ok(("```courbe" in lire(d, f"C02-{v}")) == d.startswith("sol"), "C02 courbe au corrigé seulement")

# ── C03 Banach ──────────────────────────────────────────────────────────────


def loi_banach(n):
    """Par dénombrement de toutes les suites de 2n+1 choix, arrêtées à l'ouverture d'une boîte vide."""
    loi, suites = {}, {}
    for choix in product("GD", repeat=2 * n + 1):
        reste = {"G": n, "D": n}
        for i, c in enumerate(choix):
            if reste[c] == 0:
                k = reste["D" if c == "G" else "G"]
                loi[k] = loi.get(k, 0) + F(1, 2 ** (2 * n + 1))
                suites.setdefault(k, set()).add("".join(choix[: i + 1]))
                break
            reste[c] -= 1
    return loi, suites


def banach(n, k):
    return F(comb(2 * n - k, n), 2 ** (2 * n - k))


loi2, suites2 = loi_banach(2)
ok(loi2 == {0: F(3, 8), 1: F(3, 8), 2: F(1, 4)}, "C03 n=2")
ok(suites2[2] == {"GGG", "DDD"} and suites2[1] == {"GGDG", "GDGG", "DGGG", "DDGD", "DGDD", "GDDD"}, "C03 suites")
for s in suites2[1] | suites2[2]:
    ok(s in lire("sol", "C03-guided") and s.replace("G", "L").replace("D", "R") in lire("sol-en", "C03-guided"), f"C03 suite {s}")
for n in range(1, 8):
    loi, _ = loi_banach(n)
    ok(all(loi[k] == banach(n, k) for k in range(n + 1)) and sum(loi.values()) == 1, f"C03 formule n={n}")
for n in range(1, 60):
    for k in range(n):
        q = banach(n, k + 1) / banach(n, k)
        ok(q == F(2 * (n - k), 2 * n - k) and (q == 1) == (k == 0) and q <= 1, "C03 rapport")
ok([banach(4, k) for k in range(5)] == [F(35, 128), F(35, 128), F(15, 64), F(5, 32), F(1, 16)], "C03 n=4")
ok([256 * banach(4, k) for k in range(5)] == [70, 70, 60, 40, 16], "C03 256e")
deux("C03", r"| $\dfrac{35}{128}$ | $\dfrac{35}{128}$ | $\dfrac{15}{64}$ | $\dfrac{5}{32}$ | $\dfrac{1}{16}$ |")
ok(sum(k * banach(4, k) for k in range(5)) == F(374, 256) == F(187, 128), "C03 E(K)")
arrondi(F(187, 128), "1.46", "C03 E(K)")
dit("C03-guided", r"\dfrac{374}{256}", r"\dfrac{187}{128}\approx 1.46")
for k, a in enumerate(("27.3", "27.3", "23.4", "15.6", "6.3")):
    arrondi(100 * banach(4, k), a, "C03 barres")
    deux("C03", f"{k} = {a} %")
cumul = [sum(banach(50, j) for j in range(k + 1)) for k in range(51)]
arrondi(cumul[0], "0.0796", "C03 P(K=0)")
for k, a in ((5, "0.4616"), (6, "0.5295"), (16, "0.9370"), (17, "0.9525")):
    arrondi(cumul[k], a, f"C03 P(K≤{k})")
    dit("C03-guided", rf"$P(K\leqslant {k})\approx {a}$")
    if k < 10:
        dit("C03-autonomous", rf"$P(K\leqslant {k})\approx {a}$")
ok(cumul[5] < DEMI <= cumul[6] and cumul[16] < F(19, 20) <= cumul[17], "C03 seuils")
arrondi(sum(k * banach(50, k) for k in range(51)), "7.04", "C03 E(K) n=50")
for d in ("sol", "sol-en"):
    ok(executer(d, "C03-guided")[1] == ["0.0796", "6", "17", "7.04"], f"C03 {d} guidé")
    ok(executer(d, "C03-autonomous")[1] == ["7.04", "6"], f"C03 {d} autonome")
dit("C03-guided", "`0.0796`", "`6 17`", "`7.04`")
dit("C03-autonomous", "`7.04`", "`6`")

# ── C04 Condorcet ───────────────────────────────────────────────────────────


def M(n, p):
    return au_moins(n, (n + 1) // 2, p)


ok([M(n, p6) for n in (1, 3, 5, 7)] == [F("0.6"), F("0.648"), F("0.68256"), F("0.710208")], "C04 p=0.6")
ok([M(n, F(2, 5)) for n in (1, 3, 5)] == [F("0.4"), F("0.352"), F("0.31744")], "C04 p=0.4")
arrondi(M(51, F(2, 5)), "0.0735", "C04 M51")
deux("C04", "0.648", "0.68256", "0.352", "0.31744")
dit("C04-guided", "0.03456", "0.027648", "0.710208", r"\approx 0.0735")
ok(3 * F("0.24") ** 2 * F("0.2") == F("0.03456") and 10 * F("0.24") ** 3 * F("0.2") == F("0.027648"), "C04 3a")
for m in range(12):
    n = 2 * m + 1
    ok(comb(n, m) == comb(n, m + 1), "C04 symétrie")
    ok(F(comb(n + 2, m + 1), comb(n, m)) == F(2 * (2 * m + 3), m + 2), "C04 4a")
    for p in (F(2, 5), DEMI, p6, F(9, 10)):
        q = 1 - p
        d = comb(n, m) * p ** (m + 1) * q ** (m + 1) * (2 * p - 1)
        ok(M(n + 2, p) - M(n, p) == d == b(n, m, p) * p**2 - b(n, m + 1, p) * q**2, "C04 relation")
        ok((d > 0) == (p > DEMI) and (d == 0) == (p == DEMI), "C04 signe")
        ok(p != DEMI or M(n, p) == DEMI, "C04 p=1/2")
for x in range(6):  # 2a, 2b : quand la décision change (m = 2, x bonnes réponses sur 5)
    for y in range(3):
        avant, apres = x >= 3, x + y >= 4
        ok((not avant and apres) == (x == 2 and y == 2), "C04 2a")
        ok((avant and not apres) == (x == 3 and y == 0), "C04 2b")
arrondi(M(65, p6), "0.9490", "C04 M65")
arrondi(M(67, p6), "0.9515", "C04 M67")
dit("C04-guided", r"$M_{65}\approx 0.9490$", r"$M_{67}\approx 0.9515$", "`67 6763`", r"$6\,763$")
for d in ("sol", "sol-en"):
    ok(executer(d, "C04-guided")[1] == ["67", "6763"], "C04 programme")
# 6 763 : contrôle indépendant, en décimal à 50 chiffres, de M_6761 < 0.95 <= M_6763
pd = Decimal("0.51")


def M_decimal(n):
    t = pd**n
    s = Decimal(0)
    for k in range(n, n // 2, -1):
        s += t
        t = t * k / (n - k + 1) * (1 - pd) / pd
    return s


ok(M_decimal(6761) < Decimal("0.95") <= M_decimal(6763), "C04 6763 par somme directe")
for d, s in (("md", "sol"), ("en", "sol-en")):
    ok(meme_squelette(programmes(d, "C04-guided")[0], programmes(s, "C04-guided")[0]), "C04 programme à trous")
expert = sum(
    F(9 if x else 1, 10) * F(3 if y else 2, 5) * F(3 if z else 2, 5)
    for x, y, z in product((0, 1), repeat=3) if x + y + z >= 2
)
ok(expert == F("0.792") == F("0.756") + F("0.036") and F("0.9") * (1 - F("0.4") ** 2) == F("0.756"), "C04 experte")
deux("C04", "0.756+0.036", "0.792", "~0.792<0.9~")

# ── C05 La dame et le thé ───────────────────────────────────────────────────
ok([au_moins(8, k, DEMI) for k in (8, 7, 6)] == [F(1, 256), F(9, 256), F(37, 256)], "C05 1b")
for k, a in ((8, "0.0039"), (7, "0.0352"), (6, "0.1445")):
    arrondi(au_moins(8, k, DEMI), a, "C05 1b")
    deux("C05", rf"\approx {a}")
arrondi(100 * F(9, 256), "3.5", "C05 3.5 %")
arrondi(100 * F(37, 256), "14.5", "C05 14.5 %")
SEUIL = F(1, 20)
ok(min(k for k in range(9) if au_moins(8, k, DEMI) <= SEUIL) == 7, "C05 seuil 7")
ok(min(k for k in range(21) if au_moins(20, k, DEMI) <= SEUIL) == 15, "C05 seuil 15")
for x, a in ((au_moins(8, 7, F(4, 5)), "0.5033"), (au_moins(20, 14, DEMI), "0.0577"),
             (au_moins(20, 15, DEMI), "0.0207"), (au_moins(20, 15, F(4, 5)), "0.8042")):
    arrondi(x, a, "C05 2")
    deux("C05", a)
ok(au_moins(8, 7, F(4, 5)) == 8 * F(4, 5) ** 7 * F(1, 5) + F(4, 5) ** 8, "C05 2a formule")
choix = [len(set(c) & {0, 1, 2, 3}) for c in combinations(range(8), 4)]
ok((len(choix), choix.count(4), choix.count(3)) == (70, 1, 16) and F(17, 70) > SEUIL >= F(1, 70), "C05 3")
ok(all((8 - 2 * (4 - c)) != 7 for c in choix) and 8 - 2 * (4 - 3) == 6, "C05 3a jamais 7 ; 3c deux mal classées")
for x, a in ((F(1, 70), "0.0143"), (F(17, 70), "0.2429")):
    arrondi(x, a, "C05 3")
    deux("C05", rf"\approx {a}")
arrondi(F(16, 70), "0.2286", "C05 3c")
arrondi(F(1, 6), "0.1667", "C05 4")
arrondi(F(100, 70), "1.4", "C05 1.4 %")
ok([comb(2 * m, m) for m in (1, 2, 3)] == [2, 6, 20] and F(1, 20) == SEUIL < F(1, 6), "C05 4")
dit("C05-guided", r"\approx 0.2286", r"\dfrac{1}{6}\approx 0.1667", r"\dfrac{1}{20}=0.05", "~3.5~", "~14.5~")

# ── C06 Répéter le message ──────────────────────────────────────────────────
ok(f == [0, 0, 3, -2] and moins(f, P) == [0, -1, 3, -2] == fois([F(-1)], P, Q, [F(1), F(-2)]), "C06 f(p)-p")
ok(fois(Q, [F(1), F(-2)]) == [1, -3, 2], "C06 2a")
ok(au_moins(3, 2, F(1, 10)) == F("0.028"), "C06 f(0.1)")
dit("C06-guided", "=0.028$")
for i in range(1, 100):
    p = F(i, 100)
    ok((au_moins(3, 2, p) < p) == (p < DEMI) and (au_moins(3, 2, p) == p) == (p == DEMI), "C06 2b")
    ok(b(2, 1, p) == 2 * p * (1 - p) and b(2, 2, p) == p**2, "C06 2c")
C = F(1, 100)
ok(au_moins(3, 2, C) == F("0.000298"), "C06 f(0.01)")


def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator)


intact = {r: (1 - dec(au_moins(r, (r + 1) // 2, C))) ** 1000 for r in (1, 3, 5, 7)}
for r, a in ((1, "0.00004"), (3, "0.7423"), (5, "0.9902"), (7, "0.9997")):
    arrondi(intact[r], a, f"C06 r={r}")
    deux("C06", a)
arrondi(au_moins(5, 3, C) * 10**6, "9.85", "C06 r=5")
arrondi(au_moins(7, 4, C) * 10**7, "3.42", "C06 r=7")
dit("C06-guided", r"9.85\times10^{-6}", r"3.42\times10^{-7}")
ok(intact[5] < Decimal("0.999") <= intact[7], "C06 r=7 minimal")
bloc = 1 - au_moins(7, 2, C)
ok(bloc == F(99, 100) ** 7 + 7 * C * F(99, 100) ** 6, "C06 bloc")
arrondi(bloc, "0.99797", "C06 bloc")
arrondi(dec(bloc) ** 250, "0.6015", "C06 Hamming")
ok((1000 // 4, 250 * 7, 1750 - 1000, 3000 - 1000) == (250, 1750, 750, 2000), "C06 coûts")
deux("C06", "0.99797", r"| $1\,750$ | $0.6015$ |", r"| $3\,000$ | $0.7423$ |", r"$7\,000$", "~750~", r"$2\,000$")
for d in ("sol", "sol-en"):
    aff = executer(d, "C06-guided")[1]
    ok(aff[0] == "7" and [aff[i] for i in (1, 4, 7, 10)] == ["1", "3", "5", "7"], f"C06 {d} affichage")
    for j, r in enumerate((1, 3, 5, 7)):
        ok(abs(float(aff[3 + 3 * j]) - float(intact[r])) < 1e-9, f"C06 {d} tableau r={r}")
        ok(abs(float(aff[2 + 3 * j]) - float(au_moins(r, (r + 1) // 2, C))) < 1e-12, f"C06 {d} bit faux r={r}")
    aff = executer(d, "C06-autonomous")[1]
    ok(aff[0] == "7" and abs(float(aff[1]) - float(intact[5])) < 1e-9 and abs(float(aff[2]) - float(intact[7])) < 1e-9, f"C06 {d} autonome")

print(f"{n_ok} vérifications, tout est juste.")
