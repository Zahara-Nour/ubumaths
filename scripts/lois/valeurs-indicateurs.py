"""Valeurs de référence des indicateurs du lot 3 (chantier lois-post-bac),
calculées par R : mode, quartiles des deux moitiés, coefficient de variation,
covariance et droite des moindres carrés.

Nos tests (`src/lib/statistics/__tests__/indicateurs-reference.test.ts`)
comparent `more-indicators.ts`, `describe.ts`, `fit.ts` et `bivariate.ts` à ces
valeurs, écart relatif toléré 1e-10.

    python3 -I scripts/lois/valeurs-indicateurs.py

Il ne demande que Python (bibliothèque standard) et `Rscript` (variable
`RSCRIPT` pour un autre chemin), R de base sans paquet.

Ce que R calcule, et comment :
- mode : effectif de chaque valeur distincte (`tabulate`), valeurs de plus grand
  effectif dans l'ordre croissant ;
- deux moitiés : R n'a pas la méthode des calculatrices (TI « 1-Var Stats »,
  Casio « Std »). `fivenum` garde la médiane dans chaque moitié quand n est
  impair ; nous l'excluons. La définition est donc écrite en R : Q1 = `median`
  des ⌊n/2⌋ plus petites valeurs, Q3 = `median` des ⌊n/2⌋ plus grandes ;
- coefficient de variation : 100 σ / moyenne, σ divisé par n (comme `.stats`) ;
  null quand la moyenne n'est pas strictement positive, ou négligeable (⩽ 10⁻⁹ ×
  la plus grande valeur absolue) : c'est une règle de notre code (Q-L3-2, revue de
  L3a), pas un calcul de R, qu'on reprend ici telle quelle ;
- covariance : `cov(x, y)` ramenée à une division par n ;
- droite : `coef(lm(y ~ x))`, r = `cor(x, y)`, R² = `summary(lm)$r.squared`.

Une série avec effectifs est dépliée par `rep(valeurs, effectifs)` côté R ;
notre code, lui, ne la déplie jamais.

Écrit `tests/fixtures/lois/indicateurs-reference.json`.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

SORTIE = Path(__file__).resolve().parents[2] / "tests/fixtures/lois/indicateurs-reference.json"

# Séries à une variable : (valeurs, effectifs ou None). Données fictives.
SERIES = [
    ([12, 15, 9, 15, 20, 15, 9], None),
    ([15, 9, 15, 9, 20], None),
    (list(range(1, 12)), None),
    (list(range(1, 9)), None),
    ([3, 6, 6, 7, 9, 11, 12, 14, 16, 16, 20], None),
    ([4, 9], None),
    ([7, 7, 7], None),
    ([1, 2, 3], [3, 1, 4]),
    ([1, 2, 3], [5, 8, 4]),
    ([8, 10, 12, 14, 16, 18], [2, 5, 9, 7, 4, 1]),
    ([0, 10], [500000, 500001]),
    ([12.1, 11.4, 13.2, 12.8, 12.5, 11.9, 13.4, 12.2, 12.7, 13.1, 11.8, 12.4, 12.9, 13.6, 12.0,
      11.7, 12.6, 13.0, 12.3, 12.8, 11.5, 13.3, 12.9, 12.1, 12.6, 13.5, 11.6, 12.4, 12.7, 13.0], None),
    ([1000000000.1, 1000000000.2, 1000000000.4, 1000000000.3, 1000000000.7], None),
    ([-4.5, -2, 0, 1.5, 3, 3, 8.25], None),
    ([-3, -1, -2, -1], None),
    # Moyenne nulle, puis nulle à l'arrondi flottant près (1,85 × 10⁻¹⁷ en R comme en JS)
    ([-1, 0, 1], None),
    ([0.1, 0.2, -0.3], None),
]

# Séries à deux variables, écrites comme l'auteur les écrit (fractions comprises)
PAIRES = [
    (["1", "2", "3", "4", "5", "6"], ["2,1", "3,9", "6,2", "7,8", "10,1", "12,2"]),
    (["5", "10", "15", "20", "25"], ["42", "35", "31", "22", "18"]),
    (["2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007"],
     ["153,2", "155,8", "154,1", "158,9", "161,3", "160,2", "164,7", "166,0"]),
    (["0", "1", "2", "3"], ["1", "3", "5", "7"]),
    (["1/3", "2/3", "1", "4/3"], ["1/2", "1", "7/4", "2"]),
    (["-2", "-1", "0", "1", "2"], ["4", "1", "0", "1", "4"]),
    (["0,5", "1,5", "2,5", "3,5", "4,5", "5,5", "6,5"], ["12", "9,5", "9", "6,25", "5", "2,5", "1,75"]),
]


def nombre_r(texte):
    """Un nombre écrit par l'auteur, pour R, sans arrondi intermédiaire : 1/3 reste 1/3."""
    t = texte.replace(",", ".")
    if "/" in t:
        num, den = t.split("/")
        return f"({int(num)} / {int(den)})"
    return repr(float(Fraction(t))) if "." in t else t


def vecteur(valeurs):
    return "c(" + ", ".join(v if isinstance(v, str) else repr(v) for v in valeurs) + ")"


def script_r():
    lignes = [
        "options(warn = -1)",
        "f <- function(x) paste(sprintf('%.17g', unname(x)), collapse = ';')",
        "moitiés <- function(x) { x <- sort(x); n <- length(x); h <- n %/% 2;"
        " c(median(x[1:h]), median(x[(n - h + 1):n])) }",
        "sigma <- function(x) sqrt(mean((x - mean(x))^2))",
    ]
    for i, (valeurs, effectifs) in enumerate(SERIES):
        v = vecteur(valeurs)
        x = f"rep({v}, {vecteur(effectifs)})" if effectifs else v
        lignes += [
            f"x <- {x}; u <- sort(unique(x)); e <- tabulate(match(x, u))",
            f"cat('s', {i}, 'mode', f(u[e == max(e)]), '\\n', sep = '\\t')",
            f"cat('s', {i}, 'effectif', f(max(e)), '\\n', sep = '\\t')",
            f"cat('s', {i}, 'moitiés', f(moitiés(x)), '\\n', sep = '\\t')",
            f"cat('s', {i}, 'moyenne', f(mean(x)), '\\n', sep = '\\t')",
            f"cat('s', {i}, 'sigma', f(sigma(x)), '\\n', sep = '\\t')",
            f"cat('s', {i}, 'cv', f(100 * sigma(x) / mean(x)), '\\n', sep = '\\t')",
        ]
    for i, (xs, ys) in enumerate(PAIRES):
        lignes += [
            f"x <- {vecteur([nombre_r(t) for t in xs])}; y <- {vecteur([nombre_r(t) for t in ys])}",
            "m <- lm(y ~ x); n <- length(x)",
            f"cat('p', {i}, 'pente', f(coef(m)[2]), '\\n', sep = '\\t')",
            f"cat('p', {i}, 'ordonnée', f(coef(m)[1]), '\\n', sep = '\\t')",
            f"cat('p', {i}, 'covariance', f(cov(x, y) * (n - 1) / n), '\\n', sep = '\\t')",
            f"cat('p', {i}, 'r', f(cor(x, y)), '\\n', sep = '\\t')",
            f"cat('p', {i}, 'r2', f(summary(m)$r.squared), '\\n', sep = '\\t')",
        ]
    return "\n".join(lignes) + "\n"


def lance_r():
    rscript = os.environ.get("RSCRIPT") or shutil.which("Rscript")
    if not rscript:
        sys.exit("Rscript introuvable : installer R (brew install r) ou donner son chemin par RSCRIPT=…")
    version = subprocess.run([rscript, "-e", "cat(R.version.string)"],
                             capture_output=True, text=True, check=True).stdout.strip()
    with tempfile.TemporaryDirectory() as dossier:
        fichier = Path(dossier) / "indicateurs.R"
        fichier.write_text(script_r(), encoding="utf-8")
        sortie = subprocess.run([rscript, "--vanilla", str(fichier)], capture_output=True, text=True)
    if sortie.returncode != 0:
        sys.exit(f"R a échoué :\n{sortie.stderr}")
    lu = {}
    for ligne in sortie.stdout.splitlines():
        genre, i, cle, valeur = ligne.split("\t")[:4]
        lu[(genre, int(i), cle)] = [float(t) for t in valeur.split(";")]
    return version, lu


def main():
    version, lu = lance_r()
    series = []
    for i, (valeurs, effectifs) in enumerate(SERIES):
        def un(cle, i=i):
            return lu[("s", i, cle)][0]
        moyenne = un("moyenne")
        series.append({
            "values": valeurs,
            "counts": effectifs,
            "mode": lu[("s", i, "mode")],
            "modeCount": int(un("effectif")),
            "halves": {"q1": lu[("s", i, "moitiés")][0], "q3": lu[("s", i, "moitiés")][1]},
            "mean": moyenne,
            "deviation": un("sigma"),
            # Pas de coefficient sans moyenne strictement positive (Q-L3-2)
            "variationCoefficient": un("cv") if moyenne > 1e-9 * max(abs(v) for v in valeurs) else None,
        })
    paires = []
    for i, (xs, ys) in enumerate(PAIRES):
        def un(cle, i=i):
            return lu[("p", i, cle)][0]
        paires.append({"x": xs, "y": ys, "slope": un("pente"), "intercept": un("ordonnée"),
                       "covariance": un("covariance"), "correlation": un("r"), "r2": un("r2")})
    contenu = {"source": f"{version} (base, sans paquet), scripts/lois/valeurs-indicateurs.py",
               "series": series, "pairs": paires}
    SORTIE.write_text(json.dumps(contenu, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
    print(f"Écrit {SORTIE.relative_to(SORTIE.parents[3])} : {len(series)} séries, {len(paires)} paires ({version})")


if __name__ == "__main__":
    main()
