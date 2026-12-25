"""Vérification des résultats des corrigés — « Arithmétique · Pour aller plus loin » (Seconde).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; ceux des énoncés, à trous, doivent
redonner exactement celui du corrigé une fois les pointillés remplis. Les tableaux sont
lus dans les corrigés, et toutes les égalités et congruences numériques sont recalculées.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import re
import textwrap
from datetime import date, timedelta
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    trouves = re.findall(r"^( *)```python\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


def execute(code):
    espace = {}
    exec(code, espace)  # noqa: S102 - code de la fiche elle-même
    return espace


CLES = [f"P0{i}-{v}" for i in (1, 2, 3) for v in ("guided", "autonomous")]

# ── Structure : fichiers, numérotation, parité des nombres FR / EN ───────────


def numeros(chemin):
    """Liste (question, sous-question) dans l'ordre du fichier, hors blocs de code."""
    texte = re.sub(r"^ *```.*?^ *```$", "", lire(chemin), flags=re.S | re.M)
    res, q = [], None
    for ligne in texte.splitlines():
        if m := re.match(r"(\d)\.( |$)", ligne):
            q = m[1]
            res.append((q, ""))
        elif m := re.match(r"   ([a-f])\. ", ligne):
            res.append((q, m[1]))
    return res


def formules(chemin):
    """Contenu mathématique hors texte et hors `\\text`, blocs de code exclus."""
    texte = re.sub(r"^ *```.*?^ *```$", "", lire(chemin), flags=re.S | re.M)
    return sorted(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", texte, re.S))


for cle in CLES:
    ref = numeros(f"md/{cle}.md")
    ok(len(ref) > 3, f"{cle} numérotation lue")
    for d in ("sol", "en", "sol-en"):
        ok(numeros(f"{d}/{cle}.md") == ref, f"{cle} même numérotation dans {d}")
    ok(set(formules(f"md/{cle}.md")) == set(formules(f"en/{cle}.md")), f"{cle} mêmes formules md / en")
    ok(formules(f"sol/{cle}.md") == formules(f"sol-en/{cle}.md"), f"{cle} mêmes formules sol / sol-en")

# ── Toutes les égalités et congruences purement numériques ───────────────────


def valeur(expr):
    expr = expr.replace(r"\times", "*").replace(r"\,", "").replace("&", "")
    expr = expr.strip()
    if not re.fullmatch(r"[\d+\-*() ]+", expr) or not re.search(r"\d", expr):
        return None
    try:
        return eval(expr)  # noqa: S307 - chiffres et opérateurs seulement
    except SyntaxError:
        return None


nb_egalites = nb_congruences = 0
for d in ("md", "sol", "en", "sol-en"):
    for cle in CLES:
        for f in formules(f"{d}/{cle}.md"):
            f = f.strip("$~")
            f = re.sub(r"\\(begin|end)\{align\*\}", "", f)
            for ligne in f.split(r"\\"):
                m = re.search(r"\\ \[(7|26)\]", ligne)
                mod = int(m[1]) if m else None
                ligne = re.sub(r"\\ \[(7|26)\]", "", ligne)
                for bloc in ligne.split(r"\equiv"):
                    vals = [v for v in map(valeur, bloc.split("=")) if v is not None]
                    if len(vals) > 1:
                        ok(len(set(vals)) == 1, f"{d}/{cle} égalité {ligne}")
                        nb_egalites += 1
                if mod and r"\equiv" in ligne:
                    cotes = [
                        [v for v in map(valeur, b.split("=")) if v is not None]
                        for b in ligne.split(r"\equiv")
                    ]
                    if all(cotes):
                        ok(len({c[0] % mod for c in cotes}) == 1, f"{d}/{cle} congruence {ligne}")
                        nb_congruences += 1
ok(nb_egalites > 150 and nb_congruences > 60, "égalités et congruences réellement lues")

# ── Programmes ───────────────────────────────────────────────────────────────
FONCTIONS = {}
for cle, a_trous in [("P01-guided", True), ("P03-guided", True)]:
    codes = []
    for corrige, enonce in (("sol", "md"), ("sol-en", "en")):
        progs = programmes(f"{corrige}/{cle}.md")
        ok(len(progs) == 1, f"{cle} {corrige} : un programme")
        codes.append(progs[0])
        trous = programmes(f"{enonce}/{cle}.md")
        ok(len(trous) == 1 and "......" in trous[0], f"{cle} {enonce} énoncé à trous")
        motif = r".+?".join(re.escape(p) for p in re.split(r"\.{6,}", trous[0]))
        ok(re.fullmatch(motif, progs[0]), f"{cle} {enonce} énoncé complété = corrigé")
        ok(all(len(x) <= 45 for x in (progs[0] + trous[0]).splitlines()), f"{cle} lignes de 45 au plus")
    ok(codes[0] == codes[1], f"{cle} même programme en français et en anglais")
    FONCTIONS[cle] = execute(codes[0])
for cle in ("P01-autonomous", "P02-guided", "P02-autonomous", "P03-autonomous"):
    ok(all(programmes(f"{d}/{cle}.md") == [] for d in ("md", "sol", "en", "sol-en")), f"{cle} sans programme")


# ── P01 Euclide ──────────────────────────────────────────────────────────────
def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def communs(a, b):
    return [d for d in diviseurs(a) if b % d == 0]


def divisions(a, b):
    lignes = []
    while b:
        lignes.append((a, a // b, b, a % b))
        a, b = b, a % b
    return lignes


pgcd = FONCTIONS["P01-guided"]["pgcd"]
ok(diviseurs(12) == [1, 2, 3, 4, 6, 12] and diviseurs(18) == [1, 2, 3, 6, 9, 18], "P01 exemple diviseurs")
ok(communs(12, 18) == [1, 2, 3, 6], "P01 exemple PGCD(12,18)=6")
ok(diviseurs(84) == [1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84], "P01 1a diviseurs de 84")
ok(diviseurs(60) == [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60], "P01 1a diviseurs de 60")
ok(communs(84, 60) == [1, 2, 3, 4, 6, 12], "P01 1b diviseurs communs")
ok((84 // 12) * (60 // 12) == 35, "P01 1b 35 carreaux")
ok(divisions(84, 60) == [(84, 1, 60, 24), (60, 2, 24, 12), (24, 2, 12, 0)], "P01 2 divisions")
ok(60**2 + 2 * 24**2 + 2 * 12**2 == 84 * 60, "P01 2 les carrés remplissent le rectangle")
ok(diviseurs(24) == [1, 2, 3, 4, 6, 8, 12, 24] and communs(60, 24) == communs(84, 60), "P01 3a")
ok(all(communs(a, b) == communs(b, a % b) for a in range(1, 80) for b in range(1, 80) if a % b), "P01 3 lemme")
ok(divisions(50, 15) == [(50, 3, 15, 5), (15, 3, 5, 0)], "P01 4 exemple 50 et 15")
ok(divisions(1071, 462) == [(1071, 2, 462, 147), (462, 3, 147, 21), (147, 7, 21, 0)], "P01 4a divisions")
ok(max(communs(1071, 462)) == 21, "P01 4a PGCD 21")
ok(all(pgcd(a, b) == max(communs(a, b)) for a in range(1, 80) for b in range(1, 80)), "P01 4c programme")
ok(pgcd(5, 0) == 5 and pgcd(1071, 462) == 21, "P01 4c cas b=0")
ok(pgcd(87654321, 12345678) == 9, "P01 4c grands nombres")
d34 = divisions(34, 21)
ok(len(d34) == 7 and [x[1] for x in d34] == [1, 1, 1, 1, 1, 1, 2] and d34[-1][2] == 1, "P01 4d 34 et 21")
ok(max(len(divisions(a, b)) for a in range(2, 35) for b in range(1, a)) == 7, "P01 4d pire cas admis")
ok(462 == 21 * 22 and 1071 == 21 * 51 and pgcd(22, 51) == 1, "P01 5a 22/51")
ok(all(pgcd(a // pgcd(a, b), b // pgcd(a, b)) == 1 for a in range(1, 80) for b in range(1, 80)), "P01 5c")
ok(147 == 1071 - 2 * 462 and 21 == 462 - 3 * 147 == 7 * 462 - 3 * 1071, "P01 6a")


def etats(A, B):
    """Tous les états atteignables, avec remplir, vider, verser."""
    vus, pile = {(0, 0)}, [(0, 0)]
    while pile:
        x, y = pile.pop()
        v, w = min(x, B - y), min(y, A - x)
        for e in [(A, y), (x, B), (0, y), (x, 0), (x - v, y + v), (x + w, y - w)]:
            if e not in vus:
                vus.add(e)
                pile.append(e)
    return vus


g5 = g3 = 0
for _ in range(2):
    g3 = 3
    v = min(g3, 5 - g5)
    g3, g5 = g3 - v, g5 + v
ok((g3, g5) == (1, 5) and (1, 5) in {(y, x) for x, y in etats(5, 3)}, "P01 6b gestes")
ok({q for e in etats(9, 6) for q in e} == {0, 3, 6, 9}, "P01 6c multiples de 3 seulement")

# ── P02 calendrier ───────────────────────────────────────────────────────────
JOURS = {
    "sol": ["samedi", "dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi"],
    "sol-en": ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
}


def code_reel(d):
    return (d.weekday() - 5) % 7  # date.weekday() : lundi 0, samedi 5


def bissextile(a):
    return a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)


def lignes_table(chemin, debut):
    """Nombres des lignes de tableau dont la première cellule est `debut`."""
    motif = rf"^ *\| {re.escape(debut)} \|(.*)\|$"
    return [[int(x) for x in re.findall(r"-?\d+", li)] for li in re.findall(motif, lire(chemin), re.M)]


DEC = [(date(2023, mo, 1) - date(2023, 1, 1)).days % 7 for mo in range(1, 13)]
ok(DEC == [0, 3, 3, 6, 1, 4, 6, 2, 5, 0, 3, 5], "P02 2b décalages")
CORR = [6, 2] + DEC[2:]
for d in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        ch = f"{d}/P02-{v}.md"
        ok(sum(lignes_table(ch, "$m$"), []) == DEC, f"{ch} tableau des décalages")
        sans = re.findall(r"^ *\| ((?:\$\d\$ \| ){5}\$\d\$) \|$", lire(ch), re.M)
        ok([int(x) for li in sans for x in re.findall(r"\d", li)] == CORR, f"{ch} tableau bissextile")
ok(DEC[1] == DEC[2], "P02 2a février et mars")


def methode(j, mo, n):
    c = j + DEC[mo - 1] + n + n // 4
    return c - 1 if bissextile(2000 + n) and mo <= 2 else c


jour, erreurs, comptes = date(1901, 1, 1), 0, {1: 0, 2: 0}
while jour.year <= 2099:
    if jour.year >= 2000:
        c, siecle = methode(jour.day, jour.month, jour.year - 2000), 2
    else:
        c, siecle = methode(jour.day, jour.month, jour.year - 1900) + 1, 1
    erreurs += c < 0 or c % 7 != code_reel(jour)
    comptes[siecle] += 1
    jour += timedelta(days=1)
ok(erreurs == 0, "P02 méthode = datetime tous les jours de 1901 à 2099")
ok(sum(comptes.values()) == (date(2099, 12, 31) - date(1901, 1, 1)).days + 1, "P02 tous les jours vus")
ok(code_reel(date(2000, 1, 1)) == 0 and methode(1, 1, 0) == 0, "P02 1er janvier 2000 samedi")
ok(bissextile(2000) and not bissextile(1900) and not bissextile(2100), "P02 bissextiles")


def fev29(n):
    return sum(bissextile(a) for a in range(2000, 2000 + n))


ok(fev29(11) == 3 and fev29(12) == 3, "P02 3a 2011 et 2012")
ok(all(fev29(n) == n // 4 + (not bissextile(2000 + n)) for n in range(100)), "P02 3a q ou q+1")
ok(
    all(code_reel(date(2000 + n, 1, 1)) == (n + n // 4 + (not bissextile(2000 + n))) % 7 for n in range(100)),
    "P02 3b code du 1er janvier",
)
for (j, mo, n), total, reste, versions in [
    ((14, 7, 11), 33, 5, ["guided"]),
    ((29, 2, 12), 46, 4, ["guided"]),
    ((25, 12, 26), 62, 6, ["guided", "autonomous"]),
    ((5, 5, 10), 18, 4, ["guided", "autonomous"]),
]:
    ok(methode(j, mo, n) == total and total % 7 == reste, f"P02 4 {j}/{mo}/{2000 + n}")
    ok(code_reel(date(2000 + n, mo, j)) == reste, f"P02 4 {j}/{mo}/{2000 + n} datetime")
    for d in JOURS:
        for v in versions:
            t = lire(f"{d}/P02-{v}.md")
            suite = t[t.index(f"={total}") :]
            premier = min(JOURS[d], key=lambda s: suite.find(s) if s in suite else 10**9)
            ok(premier == JOURS[d][reste], f"P02 4 {j}/{mo} jour écrit dans {d}/{v}")
ok(
    all(
        (date(a + 100, mo, j) - date(a, mo, j)).days == 36525
        for a in range(1901, 2000)
        for mo, j in [(1, 1), (2, 28), (3, 1), (12, 31)] + ([(2, 29)] if bissextile(a) else [])
    ),
    "P02 5a 36 525 jours",
)
ok(36525 == 7 * 5217 + 6, "P02 5b reste 6")
ok(all(bissextile(a) == bissextile(a + 100) for a in range(1901, 2000)), "P02 5b bissextiles ensemble")
ok(methode(12, 7, 98) + 1 == 141 and 141 % 7 == 1 == code_reel(date(1998, 7, 12)), "P02 5c 12 juillet 1998")
V13 = {a: [mo for mo in range(1, 13) if date(a, mo, 13).weekday() == 4] for a in range(1901, 2100)}
for a in V13:
    n, sup = (a - 2000, 0) if a >= 2000 else (a - 1900, 1)
    K = 13 + sup + n + n // 4
    t = CORR if bissextile(a) else DEC
    ok([mo for mo in range(1, 13) if (K + t[mo - 1]) % 7 == 6] == V13[a], f"P02 6ab K+m en {a}")
ok(set(DEC) == set(CORR) == set(range(7)), "P02 6ab les sept valeurs")
ok(min(map(len, V13.values())) == 1 and max(map(len, V13.values())) == 3, "P02 6 entre 1 et 3")
ok([i + 1 for i in range(12) if DEC[i] == 3] == [2, 3, 11] and max(map(DEC.count, DEC)) == 3, "P02 6c 3")
ok([i + 1 for i in range(12) if CORR[i] == 6] == [1, 4, 7] and max(map(CORR.count, CORR)) == 3, "P02 6c 6")
ok(sum(DEC.count(v) == 3 for v in range(7)) == sum(CORR.count(v) == 3 for v in range(7)) == 1, "P02 6c seule")
ok(max(len(V13[a]) for a in V13 if a >= 2000) == 3 and V13[2026] == [2, 3, 11], "P02 6c 2026")
ok(13 + 26 + 6 == 45 and 45 % 7 == 3, "P02 6c K=45")
ok(all(sum(bissextile(a) for a in range(x, x + 400)) == 97 for x in range(1, 500)), "P02 6d 97 bissextiles")
ok(400 * 365 + 97 == 146097 == 7 * 20871, "P02 6d 146 097")
ok((date(2400, 1, 1) - date(2000, 1, 1)).days == 146097, "P02 6d datetime")

# ── P03 chiffrement ──────────────────────────────────────────────────────────
chiffre, code_mot = (FONCTIONS["P03-guided"][f] for f in ("chiffre", "code_mot"))
num = {chr(65 + i): i for i in range(26)}
for d in ("md", "en"):
    for v in ("guided", "autonomous"):
        lus = {}
        for deb, li in re.findall(r"^\| \$(\d+)\$ \|((?: [A-Z]? ?\|){6})$", lire(f"{d}/P03-{v}.md"), re.M):
            for i, c in enumerate(li.strip("|").split("|")):
                if c.strip():
                    lus[c.strip()] = int(deb) + i
        ok(lus == num, f"P03 {d} {v} tableau des lettres")
ok(num["R"] == 17 and code_mot("Y", 1, 3) == "B" and code_mot("K", 3, 1) == "F", "P03 exemples")
ok(code_mot("MATHS", 1, 3) == "PDWKV", "P03 2a PDWKV")
ok(code_mot("ODFOHHVWFDFKHH", 1, 23) == "LACLEESTCACHEE", "P03 2b message")
ok(code_mot("LACLEESTCACHEE", 1, 3) == "ODFOHHVWFDFKHH", "P03 2b aller")
ok(len({code_mot("MATHS", 1, s) for s in range(26)} - {"MATHS"}) == 25, "P03 2c 25 décalages")
ok(code_mot("MATHS", 5, 8) == "QIZRU", "P03 3a QIZRU")
ok([5 * num[c] + 8 for c in "MATHS"] == [68, 8, 103, 43, 98], "P03 3a 5x+8")
ok([21 * (num[c] - 8) for c in "QIZRU"] == [168, 0, 357, 189, 252], "P03 4b 21(y-8)")
ok([21 * (num[c] - 8) % 26 for c in "QIZRU"] == [num[c] for c in "MATHS"], "P03 4b MATHS")
for d in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        ch = f"{d}/P03-{v}.md"
        x_, y_ = [num[c] for c in "MATHS"], [num[c] for c in "QIZRU"]
        ok(lignes_table(ch, "$x$") == [x_] * (3 if v == "guided" else 2), f"{ch} lignes x")
        cesar = [[(x + 3) % 26 for x in x_]] if v == "guided" else []
        ok(lignes_table(ch, "$y$") == cesar + [y_, y_], f"{ch} lignes y")
        ok(re.findall(r"^ *\| \$5x\+8\$ \| (.*) \|$", lire(ch), re.M) == ["$68$ | $8$ | $103$ | $43$ | $98$"], f"{ch} 5x+8")
        ok(
            re.findall(r"^ *\| \$21\(y-8\)\$ \| (.*) \|$", lire(ch), re.M) == ["$168$ | $0$ | $357$ | $189$ | $252$"],
            f"{ch} 21(y-8)",
        )
        A_ = sum(lignes_table(ch, "$a$")[:2], [])
        ok(A_ == [a for a in range(26) if a % 2 and a != 13], f"{ch} valeurs de a")
        inv = sum(lignes_table(ch, "inverse"), [])
        ok(len(inv) == 12 and all(a * c % 26 == 1 for a, c in zip(A_, inv)), f"{ch} inverses")
        nom = "reste de" if d == "sol" else "remainder of"
        ok(sum(lignes_table(ch, f"{nom} $4a$"), []) == [4 * a % 26 for a in A_], f"{ch} restes de 4a")
ok(code_mot("AN", 4, 1) == "BB", "P03 3b A et N")
ok(all(chiffre(0, a, b) == chiffre(13, a, b) for a in range(0, 26, 2) for b in range(26)), "P03 3c a pair")
ok(all(chiffre(0, 13, b) == chiffre(2, 13, b) for b in range(26)), "P03 3c a=13")
bonnes = [(a, b) for a in range(26) for b in range(26) if len({chiffre(x, a, b) for x in range(26)}) == 26]
ok(sorted({a for a, _ in bonnes}) == [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25], "P03 5b 12 valeurs")
ok(len(bonnes) == 312, "P03 5b 312 clés")
ok([k for k in bonnes if all(chiffre(x, *k) == x for x in range(26))] == [(1, 0)], "P03 5b clé neutre, 311")
ok([k for k in bonnes if code_mot("EA", *k) == "CI"] == [(5, 8)], "P03 6b clé (5, 8)")
ok([a for a, b in bonnes if b == 0 and 4 * a % 26 == 20] == [5], "P03 6b seul a=5")

print(f"OK : {nb} assertions ({nb_egalites} égalités, {nb_congruences} congruences lues dans les .md)")
