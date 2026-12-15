"""Valeurs de référence de la somme S = X + Y (chantier lois-post-bac, L1e),
calculées par R : X et Y indépendantes, la loi de S par convolution.

Notre test (`src/lib/ubumark/__tests__/stat-chart/somme-reference.test.ts`) lit X et Y
comme le bloc ```loi, demande la loi de S à `resolveLawSum` et la compare à ces
valeurs, écart relatif toléré 1e-10.

    python3 -I scripts/lois/valeurs-somme.py

Il ne demande que Python (bibliothèque standard) et `Rscript` (variable
`RSCRIPT` pour un autre chemin), R de base sans paquet.

Ce que R calcule, et comment :
- deux lois finies (tableau, B(n ; p), U(a ; b), H(N ; K ; n)) : toutes les
  paires, additionnées par valeur de x + y (`tapply`), EN LOGARITHMES : le
  produit des probabilités devient `outer(lx, ly, '+')`, la somme d'un groupe
  un log-sum-exp. En flottants ordinaires, les extrémités de
  B(500 ; 0,3) + B(499 ; 0,5) (10⁻⁴¹¹) tombent à 0 et 46 valeurs de S
  disparaîtraient ; notre code, en fractions exactes, les garde. Les
  probabilités viennent de `dbinom(…, log = TRUE)`, `dhyper(…, log = TRUE)`, ou
  du tableau (`log`) ; les valeurs
  d'un tableau (décimales, fractions) sont mises sur un dénominateur commun par
  Python, pour que R additionne des entiers : en flottants, 0,1 + 0,2 et
  0,2 + 0,1 ne tomberaient pas sur la même valeur. Une valeur de S n'existe que
  si l'une de ses paires a une probabilité non nulle ;
- familles reconnues : la convolution, pas la loi nommée, pour vérifier que le
  nom donné par notre code est le bon. B + B et P + P par sommes finies
  (`dbinom`, `dpois`) ; N + N et χ² + χ² par `integrate` du produit des
  densités (rel.tol = 1e-13).

Écrit `tests/fixtures/lois/somme-reference.json`.
"""

import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

SORTIE = Path(__file__).resolve().parents[2] / "tests/fixtures/lois/somme-reference.json"

# Lois finies, écrites comme l'auteur les écrit dans le bloc
FINIES = [
    ("X ~ U(1 ; 6)", "Y ~ U(1 ; 6)"),
    ("X ~ U(1 ; 4)", "Y ~ U(1 ; 20)"),
    ("X ~ B(10 ; 0,3)", "Y ~ B(5 ; 0,5)"),
    ("X ~ B(12 ; 1/3)", "Y ~ U(0 ; 5)"),
    ("X ~ B(500 ; 0,3)", "Y ~ B(499 ; 0,5)"),
    ("X ~ H(32 ; 4 ; 5)", "Y ~ B(3 ; 0,25)"),
    ("X ~ H(20 ; 8 ; 6)", "Y ~ H(10 ; 3 ; 4)"),
    ("X = 0 ; 1 : 0,5 ; 0,5", "Y = 1 ; 2,5 ; 4 : 0,2 ; 0,5 ; 0,3"),
    ("X = 0,1 ; 0,2 : 0,4 ; 0,6", "Y = 0,2 ; 0,1 ; 0,05 : 0,1 ; 0,7 ; 0,2"),
    ("X = -2 ; 0 ; 3 : 1/3 ; 1/6 ; 1/2", "Y ~ B(4 ; 1/3)"),
    ("X = 1/3 ; 1/2 ; 2 : 1/4 ; 1/4 ; 1/2", "Y = -1/6 ; 0 ; 1/2 : 1/3 ; 1/3 ; 1/3"),
    ("X = 1 ; 2 ; 3 : 0,5 ; 0 ; 0,5", "Y = 0 ; 10 : 0 ; 1"),
    ("X = -5 ; 5 : 0,25 ; 0,75", "Y = 5 ; -5 ; 0 : 0,3 ; 0,3 ; 0,4"),
]

# Familles reconnues : (X, Y, loi annoncée de S, points où lire la convolution)
FAMILLES = [
    ("X ~ B(10 ; 0,3)", "Y ~ B(5 ; 3/10)", "B(15 ; 0,3)", None),
    ("X ~ B(40 ; 0,05)", "Y ~ B(60 ; 0,05)", "B(100 ; 0,05)", None),
    ("X ~ P(2)", "Y ~ P(3,5)", "P(5,5)", list(range(0, 31)) + [40, 50]),
    ("X ~ P(0,1)", "Y ~ P(1/4)", "P(0,35)", list(range(0, 16))),
    ("X ~ N(1 ; 4)", "Y ~ N(2 ; 0,25)", "N(3 ; 4,25)", [-5, -2, 0, 1.5, 3, 4, 7.5, 11]),
    ("X ~ N(-10 ; 9)", "Y ~ N(0,5 ; 16)", "N(-9,5 ; 25)", [-30, -20, -9.5, -3, 5, 10]),
    ("X ~ χ²(3)", "Y ~ χ²(4)", "χ²(7)", [0.5, 1, 3, 5, 7, 10, 15, 25]),
    ("X ~ χ²(1)", "Y ~ χ²(2)", "χ²(3)", [0.1, 0.5, 1, 2, 5, 12]),
]


# =============================================================================
# Lecture des écritures de l'auteur (les quatre formes ci-dessus seulement)
# =============================================================================

def nombre(texte):
    """`0,3`, `1/3`, `-2` : la valeur exacte."""
    t = texte.strip().replace(",", ".")
    if "/" in t:
        num, den = t.split("/")
        return Fraction(int(num), int(den))
    return Fraction(t)


def r_exact(f):
    """Une fraction pour R, sans arrondi intermédiaire : 1/3 reste 1/3."""
    return f"({f.numerator} / {f.denominator})" if f.denominator != 1 else str(f.numerator)


def loi_finie(texte):
    """(valeurs exactes, expression R du vecteur des logarithmes des probabilités)."""
    corps = texte.split("~", 1)[1].strip() if "~" in texte else None
    if corps is None:
        valeurs, probas = texte.split("=", 1)[1].split(":")
        vs = [nombre(v) for v in valeurs.split(";")]
        ps = [nombre(p) for p in probas.split(";")]
        return vs, "log(c(" + ", ".join(r_exact(p) for p in ps) + "))"
    m = re.fullmatch(r"([A-Z])\((.*)\)", corps)
    famille, params = m.group(1), [nombre(p) for p in m.group(2).split(";")]
    if famille == "U":
        a, b = int(params[0]), int(params[1])
        return [Fraction(k) for k in range(a, b + 1)], f"rep(-log({b - a + 1}), {b - a + 1})"
    if famille == "B":
        n, p = int(params[0]), params[1]
        return [Fraction(k) for k in range(n + 1)], f"dbinom(0:{n}, {n}, {r_exact(p)}, log = TRUE)"
    if famille == "H":
        N, K, n = (int(p) for p in params)
        return [Fraction(k) for k in range(n + 1)], f"dhyper(0:{n}, {K}, {N - K}, {n}, log = TRUE)"
    raise ValueError(f"loi non prévue : {texte}")


def parametres(texte):
    corps = texte.split("~", 1)[1].strip()
    m = re.fullmatch(r"(B|P|N|χ²)\((.*)\)", corps)
    return m.group(1), [nombre(p) for p in m.group(2).split(";")]


# =============================================================================
# R
# =============================================================================

def entiers(valeurs, d):
    return "c(" + ", ".join(str(int(v * d)) for v in valeurs) + ")"


def script_r():
    lignes = [
        "options(warn = 1)",
        "f <- function(x) paste(sprintf('%.17g', unname(x)), collapse = ';')",
        "somme <- function(vx, px, vy, py) { p <- as.vector(outer(px, py));"
        " v <- as.vector(outer(vx, vy, '+')); t <- tapply(p, v, sum);"
        " t <- t[tapply(p > 0, v, any)]; list(v = as.numeric(names(t)), p = as.vector(t)) }",
        "lse <- function(l) { m <- max(l); m + log(sum(exp(l - m))) }",
        "somme_log <- function(vx, lx, vy, ly) { l <- as.vector(outer(lx, ly, '+'));"
        " v <- as.vector(outer(vx, vy, '+')); garde <- is.finite(l); t <- tapply(l[garde], v[garde], lse);"
        " list(v = as.numeric(names(t)), l = as.vector(t)) }",
    ]
    for i, (x, y) in enumerate(FINIES):
        (vx, px), (vy, py) = loi_finie(x), loi_finie(y)
        d = math.lcm(*(v.denominator for v in vx + vy))
        lignes += [
            f"s <- somme_log({entiers(vx, d)}, {px}, {entiers(vy, d)}, {py})",
            f"cat('f', {i}, 'valeurs', f(s$v), '\\n', sep = '\\t')",
            f"cat('f', {i}, 'logs', f(s$l), '\\n', sep = '\\t')",
        ]
    for i, (x, y, _, points) in enumerate(FAMILLES):
        (fx, ax), (fy, ay) = parametres(x), parametres(y)
        if fx == "B":
            n, m, p = int(ax[0]), int(ay[0]), r_exact(ax[1])
            lignes.append(f"s <- somme(0:{n}, dbinom(0:{n}, {n}, {p}), 0:{m}, dbinom(0:{m}, {m}, {p}))")
            lignes.append(f"cat('l', {i}, 'points', f(s$v), '\\n', sep = '\\t')")
            lignes.append(f"cat('l', {i}, 'valeurs', f(s$p), '\\n', sep = '\\t')")
            continue
        pts = "c(" + ", ".join(repr(t) for t in points) + ")"
        if fx == "P":
            a, b = r_exact(ax[0]), r_exact(ay[0])
            corps = f"sapply({pts}, function(k) sum(dpois(0:k, {a}) * dpois(k:0, {b})))"
        elif fx == "N":
            m1, v1, m2, v2 = (r_exact(t) for t in ax + ay)
            corps = (f"sapply({pts}, function(s) integrate(function(t) dnorm(t, {m1}, sqrt({v1}))"
                     f" * dnorm(s - t, {m2}, sqrt({v2})), -Inf, Inf, rel.tol = 1e-13)$value)")
        else:
            a, b = r_exact(ax[0]), r_exact(ay[0])
            corps = (f"sapply({pts}, function(s) integrate(function(t) dchisq(t, {a})"
                     f" * dchisq(s - t, {b}), 0, s, rel.tol = 1e-13, subdivisions = 1000L)$value)")
        lignes.append(f"cat('l', {i}, 'points', f({pts}), '\\n', sep = '\\t')")
        lignes.append(f"cat('l', {i}, 'valeurs', f({corps}), '\\n', sep = '\\t')")
    return "\n".join(lignes) + "\n"


def lance_r():
    rscript = os.environ.get("RSCRIPT") or shutil.which("Rscript")
    if not rscript:
        sys.exit("Rscript introuvable : installer R (brew install r) ou donner son chemin par RSCRIPT=…")
    version = subprocess.run([rscript, "-e", "cat(R.version.string)"],
                             capture_output=True, text=True, check=True).stdout.strip()
    with tempfile.TemporaryDirectory() as dossier:
        fichier = Path(dossier) / "somme.R"
        fichier.write_text(script_r(), encoding="utf-8")
        sortie = subprocess.run([rscript, "--vanilla", str(fichier)], capture_output=True, text=True)
    if sortie.returncode != 0 or sortie.stderr.strip():
        sys.exit(f"R a échoué ou averti :\n{sortie.stderr}")
    lu = {}
    for ligne in sortie.stdout.splitlines():
        genre, i, cle, valeur = ligne.split("\t")[:4]
        lu[(genre, int(i), cle)] = [float(t) for t in valeur.split(";")]
    return version, lu


def ecrit(f):
    """Une valeur exacte, comme `Fraction.toString` : `7`, `-1/6`."""
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def main():
    version, lu = lance_r()
    finies = []
    for i, (x, y) in enumerate(FINIES):
        vx, _ = loi_finie(x)
        vy, _ = loi_finie(y)
        d = math.lcm(*(v.denominator for v in vx + vy))
        valeurs = [ecrit(Fraction(int(v), d)) for v in lu[("f", i, "valeurs")]]
        logs = lu[("f", i, "logs")]
        finies.append({"x": x, "y": y, "values": valeurs,
                       "probabilities": [math.exp(t) for t in logs], "logProbabilities": logs})
    familles = []
    for i, (x, y, loi, _) in enumerate(FAMILLES):
        familles.append({"x": x, "y": y, "law": loi, "points": lu[("l", i, "points")],
                         "values": lu[("l", i, "valeurs")]})
    contenu = {"source": f"{version} (base, sans paquet), scripts/lois/valeurs-somme.py",
               "finite": finies, "families": familles}
    SORTIE.write_text(json.dumps(contenu, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
    print(f"Écrit {SORTIE.relative_to(SORTIE.parents[3])} : {len(finies)} sommes finies,"
          f" {len(familles)} familles ({version})")


if __name__ == "__main__":
    main()
