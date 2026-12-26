"""Vérification des résultats des corrigés — « Fonction exponentielle · Évolutions · Grands classiques » (1re générale).

1. FR et EN : mêmes fichiers, mêmes formules, mêmes courbes, même numérotation.
2. Toute relation numérique écrite (=, ≈, <, >) est recalculée ; « ≈ » est contrôlé à la précision affichée.
   Toute égalité avec une variable est une identité, ou figure dans la liste fermée des équations.
3. Les résultats du plan sont recalculés par un autre chemin, puis cherchés dans le texte des corrigés.
Fraction dès que l'exposant est entier, flottants sinon. Sans sympy.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-exponentielles/classiques/verif/assert_all.py
"""

import json
import math
import re
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DEUX, G, A = ("guided", "autonomous"), ("guided",), ("autonomous",)
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def courbes(dossier, nom):
    return re.findall(r"^[ ]*```courbe\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)


def brutes(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


class N:
    """Nombre exact (Fraction) tant que les exposants sont entiers, flottant ensuite."""

    def __init__(self, v):
        self.v = v.v if isinstance(v, N) else v

    def _op(self, o, f):
        a, b = self.v, N(o).v
        if isinstance(a, float) or isinstance(b, float):
            a, b = float(a), float(b)
        return N(f(a, b))

    def __add__(self, o): return self._op(o, lambda a, b: a + b)
    def __sub__(self, o): return self._op(o, lambda a, b: a - b)
    def __mul__(self, o): return self._op(o, lambda a, b: a * b)
    def __truediv__(self, o): return self._op(o, lambda a, b: a / b)
    def __neg__(self): return N(-self.v)

    def __pow__(self, o):
        e = N(o).v
        if isinstance(e, F) and e.denominator == 1:
            return N(self.v ** int(e))
        return N(float(self.v) ** float(e))


def n(x):
    return N(F(str(x)))


def valeur(e, fonctions, **v):
    """Valeur d'une expression (LaTeX ou notation maison), None si elle n'est pas calculable."""
    e = e.replace("&", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "")
    e = re.sub(r"\^\{([^{}]*)\}", r"^(\1)", e)
    e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(" ", "")
    lettres = "".join([*fonctions, *v]) or "@"
    if not e or not re.fullmatch(rf"[\d.+\-*/^(){lettres}]+", e):
        return None
    var = "".join(v)
    if var:  # 120x, 100a
        e = re.sub(rf"(?<=[\d)])(?=[{var}])", "*", e)
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"_N('{m[0]}')", e)
    return eval(e.replace("^", "**"), {"_N": n, **fonctions, **{k: n(x) for k, x in v.items()}}).v


REL = r"(\\approx|<=|>=|=|<|>)"


def lignes_calcul(brute):
    brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
    return re.sub(r"\\\\\s*&", " ", brute).split("\\\\")


def egal(x, y):
    if isinstance(x, F) and isinstance(y, F):
        return x == y
    return math.isclose(float(x), float(y), rel_tol=1e-9)


def precision(ecrit):
    """Demi-unité du dernier chiffre écrit : 3.18 × 10^11 → 0.005 × 10^11."""
    m = re.fullmatch(r"([\d.]+)(?:\\times10\^\{?(\d+)\}?)?", ecrit.replace(r"\,", "").replace("&", "").replace(" ", ""))
    assert m, f"arrondi illisible : {ecrit}"
    dec = len(m[1].split(".")[1]) if "." in m[1] else 0
    return 0.5 * 10 ** (int(m[2] or 0) - dec)


# ── Les fonctions du plan, écrites indépendamment des corrigés ──────────────────
def expo(depart, coef, duree=1):
    return lambda x: n(depart) * n(coef) ** (N(x) / n(duree))


FONCTIONS = {
    "C01": {"f": expo(1000, "1.12"), "g": lambda x: n(1000) + n(120) * x},
    "C02": {"f": expo(24, "1.06")},
    "C03": {"Q": expo(100, "0.5", 4), "P": expo(100, "0.5", 2), "R": expo(100, "0.5", 8), "u": expo(100, "0.5")},
    "C04": {},
}
FONCTIONS_C04 = {"f": expo(100, "0.337")}  # utilisable une fois a connu
VARIABLES = {"C01": "x", "C02": "x", "C03": "tnd", "C04": "x"}
C12 = 1.12 ** (1 / 12)

# ── Fichiers ────────────────────────────────────────────────────────────────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : C01 à C04")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def sans_texte(bloc):
    return re.sub(r"^\s*(description|axes):.*$", "", bloc, flags=re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        ok([sans_texte(x) for x in courbes(fr, nom)] == [sans_texte(x) for x in courbes(en, nom)], f"{nom} courbes {fr} = {en}")
    nums = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(nums[0] == nums[1] == nums[2] == nums[3], f"{nom} même numérotation partout")
    q = len([x for x in nums[0] if x[0].isdigit()])
    ok(5 <= q <= 6 if nom.endswith("guided") else 3 <= q <= 4, f"{nom} nombre de questions")
    ok("   d." not in nums[0], f"{nom} 3 sous-questions au plus")
    for d in ("md", "en"):
        ok(not courbes(d, nom), f"{d}/{nom} : aucune courbe dans l'énoncé")
    for d in ("md", "en", "sol", "sol-en"):
        t = lire(d, nom)
        ok(not re.search(r"\\(ln|log|exp|sqrt|lim|quad|boxed|phantom|varphi|varepsilon)\b|logarithm|dériv|derivative|\d,\d|[<>]=? ?-\d", t), f"{d}/{nom} : hors programme ou notation interdite")

# ── Toutes les relations écrites sont recalculées ───────────────────────────────
relues = litterales = 0
non_identites = set()
PUISSANCES = {"a^{x+y}=a^x*a^y", "(a^x)^y=a^{xy}"}
# Arrondi volontaire, annoncé comme tel dans le texte : 1 024 ≈ 1 000.
ok(2**10 == 1024 and round(1024, -3) == 1000, "2^10 ≈ 1 000")
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        cle = nom[:3]
        fct = FONCTIONS_C04 if cle == "C04" and d.startswith("sol") else FONCTIONS[cle]
        for brute in brutes(lire(d, nom)):
            for ligne in lignes_calcul(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y, op = valeur(m[i - 1], fct), valeur(m[i + 1], fct), m[i]
                    ecrit_ = (m[i - 1] + op + m[i + 1]).replace("&", "").replace(" ", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "").replace(r"\times", "*")
                    if ecrit_ == r"2^{10}\approx1000":
                        continue
                    if x is not None and y is not None:
                        if op == r"\approx":
                            vrai = abs(float(x) - float(y)) <= precision(m[i + 1]) * (1 + 1e-9)
                        else:
                            vrai = {"=": egal(x, y), "<": x < y, ">": x > y, "<=": x <= y, ">=": x >= y}[op]
                        ok(vrai, f"{d}/{nom} : {ecrit_}")
                        relues += 1
                    elif op == "=" and ecrit_ not in PUISSANCES:
                        for var in VARIABLES[cle]:
                            t = [(valeur(m[i - 1], fct, **{var: k}), valeur(m[i + 1], fct, **{var: k})) for k in ("3", "0.7", "11.25")]
                            if None not in t[0] and all(egal(p, r) for p, r in t):
                                ok(True, "")
                                litterales += 1
                                break
                        else:
                            non_identites.add((cle, ecrit_))
                    elif op == r"\approx":
                        non_identites.add((cle, ecrit_))
ok(relues >= 300, f"relations numériques relues : {relues}")
ok(litterales >= 60, f"identités littérales relues : {litterales}")

# Équations, définitions : liste fermée (tout autre écrit faux serait ici en trop). Chacune est vérifiée avec sa solution.
a_terrain = (1.7e12 / 24) ** (1 / 400)
EQUATIONS = {
    ("C01", "c^{12}=1.12"): ("c", C12), ("C01", "c=1.12^{1/12}"): ("c", C12),
    ("C02", "24*a^{400}=1.7*10^{12}"): ("a", a_terrain), ("C02", r"a^{400}=\dfrac{1.7*10^{12}}{24}"): ("a", a_terrain),
    ("C02", r"a=(\dfrac{1.7*10^{12}}{24})^{1/400}"): ("a", a_terrain), ("C02", r"a\approx1.06445"): ("a", a_terrain),
    ("C03", "t=6"): ("t", 6),
    ("C04", "f(1)=33.7"): ("a", F("0.337")), ("C04", "100a=33.7"): ("a", F("0.337")), ("C04", "a=0.337"): ("a", F("0.337")),
    ("C04", "f(x)=100*a^x"): ("a", F("0.337")), ("C04", "f(1)=100*a^1"): ("a", F("0.337")), ("C04", "100*a^1=100a"): ("a", F("0.337")),
}
ok(non_identites == set(EQUATIONS), f"équations : {non_identites ^ set(EQUATIONS)}")
for (cle, eq), (var, sol) in EQUATIONS.items():
    if eq == "f(x)=100*a^x":
        continue  # définition du modèle
    fct = FONCTIONS_C04 if cle == "C04" else FONCTIONS[cle]
    g, r = (valeur(c, fct, **{var: repr(sol) if isinstance(sol, float) else sol}) for c in re.split(r"=|\\approx", eq))
    ok(math.isclose(g, r, rel_tol=1e-9) or r"\approx" in eq and abs(g - r) < 5e-6, f"{cle} : {sol} est solution de {eq}")


def ecrit(cle, *morceaux, versions=DEUX):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def tableaux(dossier, nom):
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[float(v) for v in re.findall(r"\$(-?[\d.]+)\$", x)] for x in lignes]
    return [c for c in cellules if c]


def premier(cond, valeurs):
    return next(v for v in valeurs if cond(v))


def r(x, d):
    return round(x, d)


# ── C01 : 12 % par an, 1 % par mois ─────────────────────────────────────────────
capital = 1000.0
for _ in range(12):
    capital += capital * 0.01
ok(r(capital, 2) == 1126.83 and r((capital / 1000 - 1) * 100, 2) == 12.68, "C01 placement A")
ok(r((1.12 ** (1 / 12) - 1) * 100, 2) == 0.95 and math.isclose((1.12 ** (1 / 12)) ** 12, 1.12), "C01 taux mensuel")
B = lambda x: 1000 * 1.12**x
T = lambda x: 1000 + 120 * x
ok((r(B(0.5), 2), r(B(1.25), 2)) == (1058.30, 1152.19), "C01 f(0.5), f(1.25)")
ok(all(math.isclose(B(x / 8 + 1), 1.12 * B(x / 8)) and B(x / 8 + 0.125) > B(x / 8) for x in range(100)), "C01 +12 % par an, croissante")
xs = (0, 0.5, 1, 2, 3, 5)
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C01-guided") == [[x, r(B(x), 2), T(x)] for x in xs], f"{d}/C01 tableau")
ok(r(T(0.5) - B(0.5), 2) == 1.70 and 160 < B(5) - T(5) and r(B(5) - T(5), 2) == 162.34, "C01 écarts à six mois et cinq ans")
ok(all(T(k / 1000) > B(k / 1000) for k in range(1, 1000)) and all(B(k / 100) > T(k / 100) for k in range(101, 501)), "C01 g au-dessus entre 0 et 1 an seulement")
ok(all(B(k + 1) - T(k + 1) > B(k) - T(k) for k in range(1, 20)), "C01 l'écart grandit")
ok(premier(lambda k: B(k) > 2000, range(50)) == 7, "C01 7 années entières")
ok(premier(lambda m: B(m / 12) > 2000, range(200)) == 6 * 12 + 2, "C01 6 ans et 2 mois")
global_ = F("1.08") * F("0.95") * F("1.12")
ok(global_ == F("1.14912") and r((float(global_) - 1) * 100, 1) == 14.9, "C01 coefficient global")
ok(r((float(global_) ** (1 / 3) - 1) * 100, 2) == 4.74 and F(8 - 5 + 12, 3) == 5 and F("1.05") ** 3 > global_, "C01 taux moyen")
dette = 1.0
for _ in range(12):
    dette *= 1.02
ok(r((dette - 1) * 100, 2) == 26.82, "C01 dette")
ecrit("C01", "~12.68~ %", "~0.95~ %", "~4.74~ %", "~1.70~ €", "~2~ mo")
ecrit("C01", r"$1\,126.83$ €", r"$1\,058.30$ €", r"$1\,152.19$ €", "~7~", "~14.9~ %", versions=G)
ecrit("C01", "~26.82~ %", "~162.34~ €", versions=A)

# ── C02 : Manhattan ─────────────────────────────────────────────────────────────
M = lambda x, t=6: 24 * F(100 + t, 100) ** x
ok(M(1) == F("25.44") and r(float(M(10)), 2) == 42.98 and round(M(100)) == 8143, "C02 premières années")
ok(24 + (2026 - 1626) * F(6, 100) * 24 == 600, "C02 intérêts simples")
ok(r(float(F(106, 100) ** 100), 1) == 339.3 and M(250) == F(106, 100) ** 100 * M(150), "C02 un siècle")
ok(round(M(400) / 10**9) == 318, "C02 318 milliards")
ok(premier(lambda k: M(k) > 10**6, range(400)) == 183 and 1626 + 183 == 1809, "C02 premier million en 1809")
ok(r(float(F(106, 100) ** 12), 2) == 2.01 and 400 // 12 == 33, "C02 doublements")
ok(24 * 8 * 10**9 == 192 * 10**9 and 1 < M(400) / (200 * 10**9) < 2, "C02 ordre de grandeur")
ok(M(400) > 24 * 2**33 > 24 * 8 * 10**9, "C02 estimation trop basse")
ok(round(M(400, 5) / 10**9) == 7 and round(M(400, 7) / 10**11) == 136, "C02 5 % et 7 %")
ok(round(M(400, 7) / M(400, 5), -2) == 1900, "C02 rapport 1 900")
ok(r((a_terrain - 1) * 100, 1) == 6.4 and r(a_terrain, 5) == 1.06445, "C02 taux du terrain")
ok(M(400) < 17 * 10**11 < M(400, 7) and 24 * 1.064**400 < 1.7e12 < 24 * 1.065**400, "C02 terrain ou placement")
ecrit("C02", "~600~ dollars", "~318~", "~33~", "~200~", r"$13\,600$", r"$1\,900$", "~6.4~ %")
ecrit("C02", "~25.44~", "~42.98~", r"$8\,143$", "~339~", "~183~", "1809", versions=G)

# ── C03 : le café ───────────────────────────────────────────────────────────────
reste = lambda mg, h, demi=4: mg * 0.5 ** (h / demi)
ok([reste(100, h) for h in (4, 8, 12)] == [50, 25, 12.5], "C03 demi-vies")
ok(r(reste(100, 2), 1) == 70.7 and r((1 - 0.5**0.25) * 100, 1) == 15.9, "C03 Q(2) et taux horaire")
ts = (0, 2, 4, 6, 8, 12)
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C03-guided") == [list(ts), [r(reste(100, t), 1) for t in ts]], f"{d}/C03 tableau")
ok(reste(100, 6.9) > 30 > reste(100, 7) and reste(100, 22 - 15) < 30 < reste(100, 22 - 16), "C03 sous 30 mg, café à 15 h")
q, apres = 0.0, []
for h in range(8, 23):
    q = reste(q, 1) + (100 if h in (8, 12, 16) else 0)
    apres += [r(q, 6)] if h in (8, 12, 16) else []
ok(apres == [100, 150, 175] and r(q, 1) == 61.9, "C03 trois cafés, heure par heure")
ok(r(sum(reste(100, 22 - h) for h in (8, 12, 16)), 1) == 61.9, "C03 trois cafés, un par un")
ok(reste(100, 6, 2) == 12.5 and r(reste(100, 6, 8), 1) == 59.5 and 4.5 < reste(100, 6, 8) / 12.5 < 5, "C03 Paul et Rose")
q, suite = F(0), []
for _ in range(40):
    q = q / 2 + 100
    suite.append(q)
ok([float(x) for x in suite[:5]] == [100, 150, 175, 187.5, 193.75] and all(x < 200 for x in suite), "C03 sous 200 mg")
ok(all((200 - y) * 2 == 200 - x for x, y in zip(suite, suite[1:])), "C03 écart divisé par 2")
ecrit("C03", "~15.9~ %", "~6.9~", "~7~", "~12.5~ mg", "~59.5~ mg")
ecrit("C03", "~70.7~ mg", "~35.4~ mg", "~61.9~ mg", "~150~ mg", "~175~ mg", versions=G)
ecrit("C03", "~35.4~ mg", "~193.75~ mg", versions=A)

# ── C04 : Ebbinghaus ────────────────────────────────────────────────────────────
mesures = {1: F("33.7"), 2: F("27.8"), 6: F("25.4"), 31: F("21.1")}
for d in ("md", "en"):
    for v in DEUX:
        ok(tableaux(d, f"C04-{v}")[:6] == [[20, 58.2], [1, 44.2], *([j, float(x)] for j, x in mesures.items())], f"{d}/C04-{v} mesures")
ok(100 - F("44.2") == F("55.8") > 50 and mesures[6] - mesures[31] == F("4.3"), "C04 lecture")
ok((r(100 * 0.337**2, 1), r(100 * 0.337**6, 1)) == (11.4, 0.1), "C04 modèle f")
taux = [r((1 - float(mesures[j] / mesures[i]) ** (1 / (j - i))) * 100, 1) for i, j in ((1, 2), (2, 6), (6, 31))]
ok(taux == [17.5, 2.2, 0.7], "C04 trois taux")
oubli, durees = F(30), []
for _ in range(4):
    base = 1 - float(oubli) / 100
    durees.append(max(k for k in range(200) if base ** (k / 10) >= 0.8) / 10)
    dernier, oubli = base, oubli / 2
ok(durees == [0.6, 1.3, 2.8, 5.8] and dernier == 0.9625, "C04 durées")
ok(all(2 < y / x < 2.2 for x, y in zip(durees, durees[1:])), "C04 durées doublées à peu près")
ok((r(100 * 0.7**7, 1), r(100 * dernier**7, 1)) == (8.2, 76.5), "C04 une semaine après")
ecrit("C04", "~17.5~ %", "~2.2~ %", "~0.7~ %", "~0.6~", "~1.3~", "~2.8~", "~5.8~", "~76.5~ %", "~8.2~ %", "11.4")
ecrit("C04", "~55.8~", "~4.3~", versions=G)

# ── Courbes des corrigés ────────────────────────────────────────────────────────
for d in ("sol", "sol-en"):
    for nom, nb_courbes in {"C01-guided": 1, "C01-autonomous": 1, "C02-guided": 1, "C02-autonomous": 1, "C03-guided": 2, "C03-autonomous": 1, "C04-guided": 2, "C04-autonomous": 2}.items():
        cs = courbes(d, nom)
        ok(len(cs) == nb_courbes, f"{d}/{nom} : {nb_courbes} courbe(s)")
        for c in cs:
            haut = float(re.search(r"y: [\d.]+ ; ([\d.]+)", c)[1])
            for lettre, expr, x1, x2 in re.findall(r"^\s*(\w)\(x\) = (\S+) sur \[([\d.]+) ; ([\d.]+)\]", c, re.M):
                trace = lambda x: eval(expr.replace("^", "**"), {"x": x})
                ok(max(trace(float(x1)), trace(float(x2))) <= haut, f"{d}/{nom} {lettre} dans la fenêtre")
                if nom.startswith("C04") and lettre != "f":  # dents de scie : part de 100, finit juste au-dessus de 80
                    ok(math.isclose(trace(float(x1)), 100) and 80 <= trace(float(x2)) < 81.1, f"{d}/{nom} dent {lettre}")
                    ok(r(float(x2) - float(x1), 1) == durees["ghkp".index(lettre)], f"{d}/{nom} durée {lettre}")
                else:
                    fct = (FONCTIONS_C04 if nom.startswith("C04") else FONCTIONS[nom[:3]])[lettre]
                    ok(all(math.isclose(trace(k), float(fct(n(k)).v)) for k in (0, 1, 2.5, 5)), f"{d}/{nom} tracé de {lettre}")
            for x, y in re.findall(r"\((\d+) ; ([\d.]+)\)", "".join(re.findall(r"données: (.*)", c))):
                ok(mesures[int(x)] == F(y), f"{d}/{nom} mesure au jour {x}")
ok([round(M(k)) for k in (12, 24, 36, 48)] == [48, 97, 196, 393], "C02 hauteurs de la description")

print(f"OK : {nb} assertions ({relues} relations numériques et {litterales} identités littérales relues)")
