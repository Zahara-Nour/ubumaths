"""Vérification des résultats des corrigés — « Tableaux croisés · Grands classiques » (2de).

Les effectifs de départ sont saisis ici une seule fois ; tout le reste en est calculé. Contrôles :
- chaque tableau des quatre dossiers est comparé case par case à un tableau CALCULÉ, et tout total est refait ;
- toute égalité, comparaison ou approximation numérique d'une formule est recalculée (« ≈ » à la précision affichée) ;
- tout pourcentage écrit appartient à la liste des pourcentages calculés de l'exercice ;
- les programmes sont LUS dans les .md et exécutés, l'énoncé à trous est comparé au corrigé.
Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-tableaux-croises/classiques/verif/assert_all.py
"""

import json
import re
import textwrap
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
SOLS = ("sol", "sol-en")
DEUX = ("guided", "autonomous")
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(d, nom):
    return (DIR / d / f"{nom}.md").read_text()


def blocs(d, nom, langue):
    return [textwrap.dedent(b) for b in re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(d, nom), re.S | re.M)]


def sans_code(t):
    return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", t, flags=re.S))


def brutes(t):
    t = re.sub(r"\\text\{[^{}]*\}", "", sans_code(t))
    doubles = re.findall(r"\$\$(.+?)\$\$", t, re.S)
    t = re.sub(r"\$\$.+?\$\$", "", t, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", t) + re.findall(r"\$([^$\n]+)\$", t)


def en_python(e, lettres=""):
    e = e.replace("&", "").replace(r"\,", "")
    while (g := re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)) != e:
        e = g
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(" ", "")
    if not e or not re.fullmatch(rf"[\d.+\-*/(){lettres}]+", e):
        return None
    e = re.sub(r"(?<=[\d)a-zA-Z])(?=[a-zA-Z(])", "*", e)
    return re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)


def valeur(e, **v):
    p = en_python(e, "".join(v))
    return None if p is None else eval(p, {"F": F, **{k: F(x) for k, x in v.items()}})


def pas(e):
    m = re.fullmatch(r"-?\d+(?:\.(\d+))?", e.replace(r"\,", "").replace("&", "").strip())
    return None if m is None else F(1, 2 * 10 ** len(m[1] or ""))


def arr(x, n=1):
    """Arrondi exact, écrit avec n décimales."""
    x = F(x)
    q = Decimal(1).scaleb(-n)
    return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(q, ROUND_HALF_UP))


def pc(a, b, n=1):
    return arr(100 * F(a, b), n)


REL = r"(\\approx|\\leqslant|=|<|>)"


def lignes(brute):
    return re.sub(r"\\(begin|end)\{align\*\}", "", brute).split("\\\\")


def tableaux(d, nom):
    """Chaque tableau : liste de lignes (sans la ligne de tirets), cases en texte brut."""
    res, courant = [], []
    for x in lire(d, nom).splitlines() + [""]:
        if x.strip().startswith("|"):
            courant.append([c.strip() for c in x.strip().strip("|").split("|")] if not re.fullmatch(r"[\s|\-]+", x) or "---" not in x else None)
        elif courant:
            res.append([y for y in courant if y is not None])
            courant = []
    return res


def case(c):
    """Nombre d'une case : '$1\\,989$', '~7.8~ %', '$\\dfrac{a}{b}\\approx0.625$' → texte normalisé, '' si vide."""
    return re.sub(r"[$~ %]", "", c).replace(r"\,", "")


def corps(t):
    return [[case(c) for c in l[1:]] for l in t[1:]]


# ── Fichiers : FR et EN au complet, mêmes formules, tableaux, blocs, numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : C01 à C03")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
ok((DIR / "generic.txt").read_text() == "", "generic.txt vide")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def barres(d, nom):
    return [re.findall(r"= (.*)$", b, re.M) for b in blocs(d, nom, "barres")]


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        ok([corps(t) for t in tableaux(fr, nom)] == [corps(t) for t in tableaux(en, nom)], f"{nom} tableaux {fr} = {en}")
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        ok(barres(fr, nom) == barres(en, nom), f"{nom} diagrammes {fr} = {en}")
    n = [num(lire(d, nom)) for d in DOSSIERS]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q == (6 if nom.endswith("guided") else 4), f"{nom} nombre de questions")
    for d in DOSSIERS:
        ok(all(len(x) <= 45 for b in blocs(d, nom, "python") for x in b.splitlines()), f"{d}/{nom} lignes Python courtes")
        ok(all(len({len(l) for l in t}) == 1 for t in tableaux(d, nom)), f"{d}/{nom} tableaux rectangulaires")
        ok(not blocs(d, nom, "barres") or d in SOLS, f"{d}/{nom} pas de diagramme dans l'énoncé")

# ── Relations numériques : toutes recalculées en valeur exacte ─────────────────
relues = 0
for d in DOSSIERS:
    for nom in sorted(attendus):
        for brute in brutes(lire(d, nom)):
            for ligne in lignes(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y, op = valeur(m[i - 1]), valeur(m[i + 1]), m[i]
                    if x is None or y is None:
                        continue
                    vrai = (abs(x - y) <= pas(m[i + 1])) if op == r"\approx" else {"=": x == y, "<": x < y, ">": x > y, r"\leqslant": x <= y}[op]
                    ok(vrai, f"{d}/{nom} : {m[i - 1]} {op} {m[i + 1]}")
                    relues += 1
ok(relues >= 250, f"relations relues : {relues} (garde contre un repérage cassé)")

# ── Tout total de tableau écrit (dernière ligne et dernière colonne « Total ») ──
totaux = 0
for d in DOSSIERS:
    for nom in sorted(attendus):
        for t in tableaux(d, nom):
            nombres = [[int(x) if re.fullmatch(r"\d+", x) else None for x in l] for l in corps(t)]
            if t[-1][0] == "Total":
                for j in range(len(nombres[0])):
                    col = [l[j] for l in nombres]
                    if None not in col:
                        ok(sum(col[:-1]) == col[-1], f"{d}/{nom} total de colonne {col}")
                        totaux += 1
            if t[0][-1] == "Total" and len(t[0]) == 4:
                for l in nombres:
                    if None not in l:
                        ok(l[0] + l[1] == l[2], f"{d}/{nom} total de ligne {l}")
                        totaux += 1
ok(totaux == 2 * (2 * (5 + 3 + 4 + 3) + 2 * (3 + 3) + 2 * (3 + 3)), f"totaux contrôlés : {totaux}")


def s(l):
    return [[str(x) for x in r] for r in l]


def verifier_tableaux(cle, v, dossiers, attendu):
    for d in dossiers:
        lus = [corps(t) for t in tableaux(d, f"{cle}-{v}")]
        ok(len(lus) == len(attendu), f"{d}/{cle}-{v} : {len(lus)} tableaux")
        for i, (a, b) in enumerate(zip(lus, attendu)):
            ok(len(a) == len(b), f"{d}/{cle}-{v} tableau {i + 1} : nombre de lignes")
            for la, lb in zip(a, b):
                ok(len(la) == len(lb), f"{d}/{cle}-{v} tableau {i + 1} : nombre de cases")
                for x, y in zip(la, lb):
                    ok(x == y, f"{d}/{cle}-{v} tableau {i + 1} : {x} lu, {y} calculé")


def ecrit(cle, morceaux, versions=DEUX):
    for d in SOLS:
        for v in versions:
            for m in morceaux:
                ok(m in lire(d, f"{cle}-{v}"), f"{d}/{cle}-{v} : « {m} » écrit")


def pourcentages(cle, permis):
    """Tout pourcentage écrit (énoncés et corrigés) est donné ou calculé."""
    for d in DOSSIERS:
        for v in DEUX:
            for x in re.findall(r"(?:~|\$)(-?[\d.]+)(?:~|\$) %", sans_code(lire(d, f"{cle}-{v}"))):
                ok(x in permis, f"{d}/{cle}-{v} : {x} % n'est pas un résultat calculé")


G, A = ("guided",), ("autonomous",)

# ── C01 Titanic ─────────────────────────────────────────────────────────────────
tot = {"1": 325, "2": 285, "3": 706}
bord, resc = 2201, 711
bons = [n for n in range(326) if pc(n, 325) == "62.5"]
ok(bons == [203], "C01 un seul entier donne 62.5 %")
r = {"1": bons[0], "2": 118, "3": 706 - 528}
r["E"], tot["E"] = resc - sum(r.values()), bord - sum(tot.values())
K = "123E"
croise = s([r[k], tot[k] - r[k], tot[k]] for k in K) + s([[resc, bord - resc, bord]])
donne = [["", "", "325"], ["118", "", "285"], ["", "528", "706"], ["", "", ""], ["711", "", "2201"]]
ok(all(x in ("", y) for a, b in zip(donne, croise) for x, y in zip(a, b)), "C01 cases données compatibles")
ok((r["E"], tot["E"]) == (212, 885), "C01 équipage")
fem = {"1": (141, 145), "2": (93, 106), "3": (90, 196), "E": (20, 23)}
hom = {k: (r[k] - fem[k][0], tot[k] - fem[k][1]) for k in K}
Fr, Ft = (sum(x[i] for x in fem.values()) for i in (0, 1))
ok((Fr, Ft) == (344, 470) and sum(x[0] for x in hom.values()) == 367 and sum(x[1] for x in hom.values()) == 1731, "C01 sexe : sommes")
surv = {k: pc(r[k], tot[k]) for k in K}
part = {k: pc(r[k], resc) for k in K}
sF, sH = ({k: pc(*x[k]) for k in K} for x in (fem, hom))
tF = s(list(fem[k]) for k in K)
tH = s(list(hom[k]) for k in K)
tS = [[sF[k], sH[k]] for k in K]
frac = [[rf"\dfrac{{{r[k]}}}{{{tot[k]}}}\approx{arr(F(r[k], tot[k]), 3)}"] for k in K]
compare = [[surv["3"], surv["E"]], [sF["3"], sF["E"]], [sH["3"], sH["E"]]]

espace = {}
exec(blocs("sol", "C01-guided", "python")[0], espace)
classe, survie = espace["classe"], espace["survie"]
ok(len(classe) == len(survie) == 12, "C01 fichier de 12 personnes")
eff = [[sum(c == k and v == x for c, v in zip(classe, survie)) for x in ("oui", "non")] for k in (1, 2, 3)]
fichier = [[*l, sum(l)] for l in eff]
fichier = s(fichier + [[sum(c) for c in zip(*fichier)]])
ok(fichier == s([[2, 1, 3], [1, 2, 3], [2, 4, 6], [5, 7, 12]]), "C01 tableau du fichier")
for v in DEUX:
    verifier_tableaux("C01", v, ("md", "en"), [donne, tF])
verifier_tableaux("C01", "guided", SOLS, [croise, frac, tH, tS, compare, fichier])
verifier_tableaux("C01", "autonomous", SOLS, [croise, [[surv[k], part[k]] for k in K], tH, tS, fichier])
for d in SOLS:
    ok(barres(d, "C01-guided") == [[f"{float(surv[k]):g} % ; {float(pc(tot[k] - r[k], tot[k])):g} %" for k in K]], f"{d}/C01 diagramme")
pourcentages("C01", {"0.1", "100", pc(resc, bord), pc(tot["E"], bord), pc(Fr, Ft), pc(367, 1731), pc(Ft, bord), pc(Fr, resc), pc(57, 109),
                     pc(resc - 57, bord - 109), pc(27, 79), pc(196, 706), pc(23, 885)} | {*surv.values(), *part.values(), *sF.values(), *sH.values()})
ok(max(r, key=r.get) == "E" == min(K, key=lambda k: F(r[k], tot[k])) == max(tot, key=tot.get), "C01 équipage : plus de rescapés, plus petite fréquence, plus nombreux")
ok(F(212, 885) < F(711, 2201), "C01 équipage sous la fréquence marginale")
ok(109 - 30 == 79 and 57 - 30 == 27, "C01 enfants de 3e classe")
ok(all(F(*fem[k]) > F(*hom[k]) for k in K), "C01 femmes devant dans chaque catégorie")
ok(all(max(K, key=lambda k: F(*x[k])) == "1" for x in (fem, hom)), "C01 1re classe devant à sexe égal")
ok(F(178, 706) > F(212, 885) and F(*fem["E"]) > F(*fem["3"]) and F(*hom["E"]) > F(*hom["3"]), "C01 la surprise")
ecrit("C01", ["~3+5-2=6~", f"~{pc(23, 885)}~ %", f"~{pc(196, 706)}~ %", f"~{pc(Fr, Ft)}~ %", f"~{pc(367, 1731)}~ %", f"~{pc(885, 2201)}~ %"])
ecrit("C01", [f"~{pc(711, 2201)}~ %", f"~{pc(57, 109)}~ %", f"~{pc(654, 2092)}~ %", f"~{pc(27, 79)}~ %", f"~{pc(470, 2201)}~ %", f"~{pc(344, 711)}~ %", "~0.667~", "~0.333~"]
      + [f"~{part[k]}~ %" for k in K], G)
for d in SOLS:
    for v in DEUX:
        e = {}
        exec(blocs(d, f"C01-{v}", "python")[0], e)
        ok(e["classe"] == classe and e["survie"] == survie, f"{d}/C01-{v} mêmes listes")
        ok([[e["effectif"](k, x) for x in ("oui", "non")] for k in (1, 2, 3)] == eff, f"{d}/C01-{v} effectif")
        ok([arr(F(e["frequence"](k)), 3) for k in (1, 2, 3)] == ["0.667", "0.333", "0.333"], f"{d}/C01-{v} frequence")
        ok([F(eff[k][0], sum(eff[k])) for k in range(3)] == [F(2, 3), F(1, 3), F(1, 3)], f"{d}/C01-{v} fractions")
        e = {}
        code = blocs(d, f"C01-{v}", "python")[0]
        ok(code.count(" and ") == 1, f"{d}/C01-{v} un seul and")
        exec(code.replace(" and ", " or "), e)
        ok(e["effectif"](1, "oui") == 6, f"{d}/C01-{v} avec or : 6")
ok((classe[0], classe[1], survie[1]) == (1, 3, "non"), "C01 exemples de classe[i]")


def meme_squelette(trous, complet):
    a, b = trous.splitlines(), complet.splitlines()
    return len(a) == len(b) and all(
        re.fullmatch(".+".join(re.escape(m) for m in x.split("......")), y) if "......" in x else x == y for x, y in zip(a, b)
    )


for d, c in (("md", "sol"), ("en", "sol-en")):
    e, f = blocs(d, "C01-guided", "python")[0], blocs(c, "C01-guided", "python")[0]
    ok(e.count("......") == 3 and meme_squelette(e, f), f"{d}/C01 programme à trous")
    ok(f.startswith(blocs(d, "C01-autonomous", "python")[0]) and "def" not in blocs(d, "C01-autonomous", "python")[0], f"{d}/C01 autonome : listes seules")

# ── C02 Semmelweis ──────────────────────────────────────────────────────────────
S1 = [(3036, 237), (3287, 518), (3060, 274), (3157, 260), (3492, 241), (4010, 459)]
S2 = [(2442, 86), (2659, 202), (2739, 164), (2956, 68), (3241, 66), (3754, 105)]
(n1, d1), (n2, d2) = ([sum(c) for c in zip(*x)] for x in (S1, S2))
ok((n1, d1, n2, d2) == (20042, 1989, 17791, 691), "C02 totaux des six années")
croise = s([[d1, n1 - d1, n1], [d2, n2 - d2, n2], [d1 + d2, n1 + n2 - d1 - d2, n1 + n2]])
annees = s([*a, *b] for a, b in zip(S1, S2))
quot = [F(b, a) / F(e, c) for (a, b), (c, e) in zip(S1, S2)]
freq = [[pc(b, a), pc(e, c), arr(q)] for (a, b), (c, e), q in zip(S1, S2, quot)]
a48, b48 = (3556, 45), (3219, 43)
ans = [[pc(459, 4010, 2), pc(45, 3556, 2)], [pc(105, 3754, 2), pc(43, 3219, 2)]]
verifier_tableaux("C02", "guided", ("md", "en"), [[[""] * 3] * 3, annees])
verifier_tableaux("C02", "autonomous", ("md", "en"), [annees])
for v in DEUX:
    verifier_tableaux("C02", v, SOLS, [croise, freq, ans])
for d in DOSSIERS:
    for v in DEUX:
        for t in tableaux(d, f"C02-{v}"):
            if t[1][0].isdigit():
                ok([l[0] for l in t[1:]] == [str(y) for y in range(1841, 1847)], f"{d}/C02-{v} années")
ok(all(q > 1 for q in quot), "C02 premier service au-dessus chaque année")
ok(1841 + quot.index(min(quot)) == 1843 and 1841 + quot.index(max(quot)) == 1846, "C02 années du plus petit et du plus grand quotient")
ok(max(S1, key=lambda x: F(x[1], x[0])) == S1[1] and max(S2, key=lambda x: F(x[1], x[0])) == S2[1], "C02 1842 : la plus mauvaise année des deux services")
rapport = F(d1, n1) / F(d2, n2)
ok(arr(rapport, 2) == "2.56" and rapport > F(5, 2), "C02 plus de deux fois et demie")
ok(arr(n1 * F(d2, n2), 0) == "778" and arr(d1 - n1 * F(d2, n2), 0) == "1211", "C02 778 décès, 1 211 de moins")
baisse, evol = F(57, 312) - F(6, 268), F(6, 268) / F(57, 312) - 1
e1, e2 = F(45, 3556) / F(459, 4010) - 1, F(43, 3219) / F(105, 3754) - 1
ok(arr(100 * baisse) == "16.0" and arr(100 * evol) == "-87.7", "C02 avril à juin 1847")
ok((arr(100 * e1), arr(100 * e2)) == ("-88.9", "-52.2"), "C02 1846 à 1848")
ok(arr(3556 * F(459, 4010), 0) == "407", "C02 407 décès au rythme de 1846")
ok(arr(F(45, 3556) / F(43, 3219), 2) == "0.95", "C02 rapport en 1848")
pourcentages("C02", {"0.1", "0.01", "90", "50", "40", "-20", pc(d1, n1), pc(d2, n2), pc(d1 + d2, n1 + n2), pc(n1, n1 + n2), pc(d1, d1 + d2),
                     pc(n1 - d1, n1), pc(n2 - d2, n2), pc(57, 312), pc(6, 268), arr(100 * evol), arr(100 * e1), arr(100 * e2)}
             | {x for l in freq for x in l[:2]} | {x for l in ans for x in l})
ecrit("C02", [f"~{pc(d1, n1)}~ %", f"~{pc(d2, n2)}~ %", f"~{pc(d1 + d2, n1 + n2)}~ %", f"~{pc(n1, n1 + n2)}~ %", f"~{pc(d1, d1 + d2)}~ %",
              f"~{pc(n1 - d1, n1)}~ %", f"~{pc(n2 - d2, n2)}~ %", f"~{arr(rapport, 2)}~", "~778~", f"~{arr(100 * baisse)}~", f"${arr(100 * evol)}$ %",
              f"${arr(100 * e1)}$ %", f"${arr(100 * e2)}$ %", f"~{arr(min(quot))}~", f"~{arr(max(quot))}~", "1843"])
ecrit("C02", [f"~{pc(57, 312)}~ %", f"~{pc(6, 268)}~ %", "~407~"], G)

# ── C03 Berkeley ────────────────────────────────────────────────────────────────
H = [(825, 512), (560, 353), (325, 120), (417, 138), (191, 53), (373, 22)]
W = [(108, 89), (25, 17), (593, 202), (375, 131), (393, 94), (341, 24)]
som = lambda x: tuple(sum(c) for c in zip(*x))
(hc, ha), (wc, wa) = som(H), som(W)
croise = s([[ha, hc - ha, hc], [wa, wc - wa, wc], [ha + wa, hc + wc - ha - wa, hc + wc]])
ok(croise == s([[1198, 1493, 2691], [557, 1278, 1835], [1755, 2771, 4526]]), "C03 tableau total")
dep = s([*a, *b] for a, b in zip(H, W))
fdep = [[pc(a[1], a[0]), pc(b[1], b[0])] for a, b in zip(H, W)]
Ho, Hs, Wo, Ws = som(H[:2]), som(H[2:]), som(W[:2]), som(W[2:])
groupes = [[str(n), str(a), pc(a, n)] for n, a in (Ho, Wo, Hs, Ws)]
lettres = [["a", "b"], ["c", "d"]]
donne = [["1198", "", "2691"], ["", "1278", ""], ["", "", "4526"]]
ok(all(x in ("", y) for a, b in zip(donne, croise) for x, y in zip(a, b)), "C03 cases données compatibles")
verifier_tableaux("C03", "guided", ("md", "en"), [donne, dep, [[""] * 3] * 4, lettres])
verifier_tableaux("C03", "autonomous", ("md", "en"), [dep, lettres])
for v in DEUX:
    verifier_tableaux("C03", v, SOLS, [croise, fdep, groupes])
    for d in SOLS:
        ok(barres(d, f"C03-{v}") == [[f"{pc(o[0], t)} % ; {pc(z[0], t)} %" for o, z, t in ((Ho, Hs, hc), (Wo, Ws, wc))]], f"{d}/C03-{v} diagramme")
devant = [k for k, a, b in zip("ABCDEF", H, W) if F(b[1], b[0]) > F(a[1], a[0])]
ok(devant == ["A", "B", "D", "F"], "C03 femmes devant dans A, B, D, F")
ok(all(0 < F(a[1], a[0]) - F(b[1], b[0]) < F(4, 100) for a, b in (z for i, z in enumerate(zip(H, W)) if i in (2, 4))), "C03 C et E : moins de 4 points")
f = lambda x: F(x[1], x[0])
ok(f(Wo) > f(Ho) and f(Ws) > f(Hs) and F(wa, wc) < F(ha, hc), "C03 paradoxe")
ouv, sel = som(H[:2] + W[:2]), som(H[2:] + W[2:])
ok(ouv == (1518, 971) and sel == (3008, 784) and F(7, 10) < 1 - f(sel) < F(3, 4), "C03 ouverts et sélectifs, près de 3 refus sur 4")
for o, z, n, a in ((Ho, Hs, hc, ha), (Wo, Ws, wc, wa)):
    ok(F(o[0], n) * f(o) + F(z[0], n) * f(z) == F(a, n), "C03 fréquence totale = moyenne pondérée")
egal = Ho[0] * f(Wo) + Hs[0] * f(Ws)
ok(arr(egal, 0) == "1450" and pc(1450, hc) == arr(100 * egal / hc) == "53.9" and egal / hc > F(ha, hc), "C03 à répartition égale")
qh, qw = [F(x[2]) / 100 for x in (groupes[0], groupes[2])], [F(x[2]) / 100 for x in (groupes[1], groupes[3])]
identites = 0
for d in SOLS:
    for v in DEUX:
        t = lire(d, f"C03-{v}")
        mh, mw = r"p\times a+(1-p)\times b", r"p\times c+(1-p)\times d"
        dif = r"p\times(c-a)+(1-p)\times(d-b)"
        ok(all(x in t for x in (mh, mw, dif)), f"{d}/C03-{v} formules générales écrites")
        for p in [F(k, 10) for k in range(11)]:
            for a, b, c, e in ((F(1, 5), F(1, 10), F(1, 4), F(3, 5)), (F(7, 10), F(3, 10), F(4, 5), F(2, 5)), (F(0), F(9, 10), F(1, 100), F(1))):
                z = dict(p=p, a=a, b=b, c=c, d=e)
                x = valeur(dif, **z)
                ok(x == valeur(mw, **z) - valeur(mh, **z) and x > 0, f"{d}/C03-{v} différence en {z}")
                identites += 1
        for x in range(0, 101, 5):
            ok(valeur("0.8x+0.4(100-x)", x=x) == valeur("0.8x+40-0.4x", x=x) == valeur("0.4x+40", x=x), f"{d}/C03-{v} tirs réussis pour x={x}")
            ok(F(4, 5) * x % 1 == 0 == F(2, 5) * (100 - x) % 1, f"C03 nombres entiers pour x={x}")
            ok((valeur("0.4x+40", x=x) < 66) == (x < 65), f"C03 paradoxe pour x={x}")
        ok("0.8x+0.4(100-x) &= 0.8x+40-0.4x" in t and "&= 0.4x+40" in t, f"{d}/C03-{v} calcul de x écrit")
    t = lire(d, "C03-guided")
    lh, lw, ld = "0.625p+0.255(1-p)", "0.797p+0.265(1-p)", "0.172p+0.010(1-p)"
    ok(all(f"~{x}~" in t for x in (lh, lw, ld)), f"{d}/C03 formules en p écrites")
    for p in [F(k, 7) for k in range(8)]:
        ok(valeur(lh, p=p) == p * qh[0] + (1 - p) * qh[1] and valeur(lw, p=p) == p * qw[0] + (1 - p) * qw[1], f"{d}/C03 fréquences en p={p}")
        ok(valeur(ld, p=p) == valeur(lw, p=p) - valeur(lh, p=p) > 0, f"{d}/C03 différence en p={p}")
ok([x for x in range(5, 100, 5) if F(2, 5) * x + 40 < 66] == list(range(5, 61, 5)), "C03 multiples de 5, de 5 à 60")
ok(F(2, 5) * 65 + 40 == 66 and F(2, 5) * 90 + 40 == 76 and F(63, 90) < F(4, 5) and F(3, 10) < F(2, 5), "C03 égalité à 65, 76 à 90")
pourcentages("C03", {"0.1", "50", "40", "70", "30", "80", "66", "44", "76", pc(ha + wa, hc + wc), pc(ha, hc), pc(wa, wc), pc(*ouv[::-1]), pc(*sel[::-1]),
                     pc(Ho[0], hc), pc(Wo[0], wc), pc(1450, hc)} | {x for l in fdep for x in l} | {l[2] for l in groupes})
ecrit("C03", [f"~{pc(ha, hc)}~ %", f"~{pc(wa, wc)}~ %", f"~{pc(Ho[0], hc)}~ %", f"~{pc(Wo[0], wc)}~ %", "~53.9~ %", "~0<x<65~", "~76~ %", "~44~ %", "~66~ %"])
ecrit("C03", [f"~{pc(ha + wa, hc + wc)}~ %", f"~{arr(100 * (F(ha, hc) - F(wa, wc)))}~", f"~{pc(971, 1518)}~ %", f"~{pc(784, 3008)}~ %"], G)

print(f"OK : {nb} assertions ({relues} relations numériques relues, {totaux} totaux de tableau)")
