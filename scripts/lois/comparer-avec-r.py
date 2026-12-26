"""Contre-vérification par R des valeurs de référence des lois et des tests
(chantier lois-post-bac).

Les deux fichiers de `tests/fixtures/lois/` sont calculés par mpmath à
50 chiffres (`valeurs-de-reference.py`, `valeurs-tests.py`) : ils restent la
référence. R, comme SciPy, ne sert qu'à contre-vérifier : ce script rejoue
chaque valeur avec les fonctions de R de base (`dpois`, `pt`, `qf`,
`binom.test`, `t.test`, `chisq.test`…) et rapporte les écarts, sans rien
écrire dans le dépôt.

    python3 -I scripts/lois/comparer-avec-r.py [--seuil 1e-10] [--tout]

Il ne demande que Python (bibliothèque standard) et `Rscript` (variable
`RSCRIPT` pour un autre chemin). Le script R est produit d'un bloc : une
ligne par valeur, chaque expression protégée par `tryCatch`, nombres écrits
à 17 chiffres significatifs (aller-retour exact d'un double).

Lecture du rapport :
- quantiles discrets : égalité exacte attendue ;
- autres valeurs : écart relatif (absolu sous 1e-300), classé du plus grand
  au plus petit ; au-delà du seuil (1e-10, la tolérance de nos tests), la
  valeur est listée ;
- un écart n'est pas une erreur de notre fichier : il dit où regarder.
  mpmath fait foi tant qu'on n'a pas montré le contraire ;
- code de sortie 1 si un écart reste inexpliqué (quantile discret différent,
  écart sans contre-épreuve, ou contre-épreuve qui donne raison à R), 0 sinon.
"""

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
LOIS = RACINE / "tests/fixtures/lois/scipy-reference.json"
TESTS = RACINE / "tests/fixtures/lois/tests-reference.json"


# -----------------------------------------------------------------------------
# Cas : (famille, où, expression R, valeur attendue, exacte ?)
# -----------------------------------------------------------------------------


class Cas:
    def __init__(self):
        self.liste = []
        # Contre-épreuve des quantiles continus : (indice du cas, P(X ⩽ x) ou P(X > x)
        # en la valeur de mpmath, la même en celle de R, p visé)
        self.contre = []

    def ajoute(self, famille, ou, expression, attendu, exact=False):
        if attendu is None:
            # Valeur écartée du fichier (nulle, infinie ou sous 1e-300) : rien à comparer
            return
        self.liste.append((famille, ou, expression, float(attendu), exact))


def nombre(x):
    """Un nombre écrit pour R : repr de Python rend le double exact."""
    if isinstance(x, bool):
        return "TRUE" if x else "FALSE"
    if isinstance(x, int):
        return str(x)
    return repr(float(x))


def vecteur(valeurs):
    return "c(" + ", ".join(nombre(v) for v in valeurs) + ")"


def queue_r(tail):
    return "TRUE" if tail == "lower" else "FALSE"


def alt_r(alternative):
    # R écrit « two.sided »
    return '"two.sided"' if alternative == "two-sided" else f'"{alternative}"'


# --- Lois ---------------------------------------------------------------------


def points_discrets(cas, nom, appel_d, appel_p, points):
    for pt in points:
        k = pt["k"]
        cas.ajoute(nom, f"P(X = {k})", appel_d(k), pt["mass"])
        cas.ajoute(nom, f"P(X ⩽ {k})", appel_p(k, "TRUE"), pt["lower"])
        cas.ajoute(nom, f"P(X > {k})", appel_p(k, "FALSE"), pt["upper"])


def points_continus(cas, nom, appel_d, appel_p, points):
    for pt in points:
        x = pt["x"]
        cas.ajoute(nom, f"f({x})", appel_d(x), pt["density"])
        cas.ajoute(nom, f"P(X ⩽ {x})", appel_p(x, "TRUE"), pt["lower"])
        cas.ajoute(nom, f"P(X > {x})", appel_p(x, "FALSE"), pt["upper"])


def quantiles(cas, nom, appel_q, liste, cle, exact, appel_p=None):
    """appel_p (lois continues) : la répartition de R, pour trancher un écart en
    regardant laquelle des deux valeurs redonne p."""
    for q in liste:
        t = queue_r(q["tail"])
        quantile_r = appel_q(q["p"], t)
        cas.ajoute(nom, f"quantile {q['tail']} {q['p']}", quantile_r, q[cle], exact)
        if appel_p is not None and q[cle] is not None:
            cas.contre.append((len(cas.liste) - 1, appel_p(nombre(q[cle]), t), appel_p(quantile_r, t),
                               q["p"]))


def lois(cas, d):
    for loi in d["poisson"]:
        lam = nombre(loi["lambda"])
        nom = f"Poisson({loi['lambda']})"
        points_discrets(cas, nom, lambda k: f"dpois({k}, {lam})",
                        lambda k, t: f"ppois({k}, {lam}, lower.tail = {t})", loi["points"])
        quantiles(cas, nom, lambda p, t: f"qpois({nombre(p)}, {lam}, lower.tail = {t})",
                  loi["quantiles"], "k", True)

    for loi in d["binomial"]:
        n, p = loi["n"], nombre(loi["p"])
        nom = f"B({n} ; {loi['p']})"
        points_discrets(cas, nom, lambda k: f"dbinom({k}, {n}, {p})",
                        lambda k, t: f"pbinom({k}, {n}, {p}, lower.tail = {t})", loi["points"])
        quantiles(cas, nom, lambda q, t: f"qbinom({nombre(q)}, {n}, {p}, lower.tail = {t})",
                  loi["quantiles"], "k", True)

    continues = [
        ("student", lambda l: f"T({l['nu']})", lambda l: f"{nombre(l['nu'])}", "t"),
        ("chiSquared", lambda l: f"χ²({l['nu']})", lambda l: f"{nombre(l['nu'])}", "chisq"),
        ("fisher", lambda l: f"F({l['d1']} ; {l['d2']})",
         lambda l: f"{nombre(l['d1'])}, {nombre(l['d2'])}", "f"),
        ("gamma", lambda l: f"Γ({l['k']} ; {l['lambda']})",
         lambda l: f"shape = {nombre(l['k'])}, rate = {nombre(l['lambda'])}", "gamma"),
        ("beta", lambda l: f"β({l['a']} ; {l['b']})",
         lambda l: f"{nombre(l['a'])}, {nombre(l['b'])}", "beta"),
        ("normal", lambda l: f"N({l['mu']} ; {l['sigma']}²)",
         lambda l: f"{nombre(l['mu'])}, {nombre(l['sigma'])}", "norm"),
        ("exponential", lambda l: f"E({l['lambda']})",
         lambda l: f"rate = {nombre(l['lambda'])}", "exp"),
    ]
    for cle, nommer, parametres, r in continues:
        for loi in d[cle]:
            nom, par = nommer(loi), parametres(loi)
            points_continus(cas, nom, lambda x, r=r, par=par: f"d{r}({nombre(x)}, {par})",
                            lambda x, t, r=r, par=par: f"p{r}({nombre(x)}, {par}, lower.tail = {t})",
                            loi.get("points", []))
            quantiles(cas, nom, lambda p, t, r=r, par=par: f"q{r}({nombre(p)}, {par}, lower.tail = {t})",
                      loi["quantiles"], "x", False,
                      lambda x, t, r=r, par=par: f"p{r}({x}, {par}, lower.tail = {t})")

    for loi in d["hypergeometric"]:
        N, K, n = loi["N"], loi["K"], loi["n"]
        nom = f"H({N} ; {K} ; {n})"
        args = f"m = {K}, n = {N - K}, k = {n}"
        for m in loi["masses"]:
            cas.ajoute(nom, f"P(X = {m['k']})", f"dhyper({m['k']}, {args})",
                       Fraction(int(m["num"]), int(m["den"])))
        support = f"{loi['lowest']}:{loi['highest']}"
        esperance = f"sum(({support}) * dhyper({support}, {args}))"
        cas.ajoute(nom, "E(X)", esperance,
                   Fraction(int(loi["expectation"]["num"]), int(loi["expectation"]["den"])))
        cas.ajoute(nom, "V(X)", f"sum(({support})^2 * dhyper({support}, {args})) - ({esperance})^2",
                   Fraction(int(loi["variance"]["num"]), int(loi["variance"]["den"])))


# --- Tests et intervalles -----------------------------------------------------


def tests(cas, d):
    for e in d["samples"]:
        v = vecteur(e["values"])
        cas.ajoute("échantillons", f"moyenne de {e['count']} valeurs", f"mean({v})", e["mean"])
        cas.ajoute("échantillons", f"écart type de {e['count']} valeurs", f"sd({v})", e["deviation"])

    for e in d["proportion"]:
        k, n, p0, alt = e["successes"], e["trials"], nombre(e["p0"]), e["alternative"]
        ou = f"{k}/{n}, p0 = {e['p0']}, {alt}"
        cas.ajoute("proportion (z)", ou,
                   f"prop.test({k}, {n}, {p0}, alternative = {alt_r(alt)}, correct = FALSE)$p.value",
                   e["pValue"])
        cas.ajoute("proportion (binomiale exacte)", ou,
                   f"binom.test({k}, {n}, {p0}, alternative = {alt_r(alt)})$p.value",
                   e["exactPValue"])

    for e in d["twoProportions"]:
        (k1, n1), (k2, n2), alt = e["first"], e["second"], e["alternative"]
        appel = (f"prop.test(c({k1}, {k2}), c({n1}, {n2}), alternative = {alt_r(alt)}, "
                 f"correct = FALSE)")
        ou = f"{k1}/{n1} contre {k2}/{n2}, {alt}"
        cas.ajoute("deux proportions", f"{ou} : z", f"sign({k1}/{n1} - {k2}/{n2}) * sqrt({appel}$statistic)",
                   e["statistic"])
        cas.ajoute("deux proportions", f"{ou} : p", f"{appel}$p.value", e["pValue"])

    for e in d["meanZ"]:
        z = (f"(({nombre(e['mean'])} - {nombre(e['mu0'])}) / "
             f"({nombre(e['sigma'])} / sqrt({e['count']})))")
        alt = e["alternative"]
        p = {"greater": f"pnorm({z}, lower.tail = FALSE)", "less": f"pnorm({z})",
             "two-sided": f"min(1, 2 * pnorm(-abs({z})))"}[alt]
        ou = f"n = {e['count']}, m = {e['mean']}, {alt}"
        cas.ajoute("moyenne (z)", f"{ou} : z", z, e["statistic"])
        cas.ajoute("moyenne (z)", f"{ou} : p", p, e["pValue"])

    def student(famille, ou, appel, e, erreur=True):
        cas.ajoute(famille, f"{ou} : t", f"{appel}$statistic", e["statistic"])
        cas.ajoute(famille, f"{ou} : ddl", f"{appel}$parameter", e["df"])
        cas.ajoute(famille, f"{ou} : p", f"{appel}$p.value", e["pValue"])
        if erreur:
            cas.ajoute(famille, f"{ou} : erreur type", f"{appel}$stderr", e["standardError"])

    for e in d["student"]:
        alt = e["alternative"]
        appel = f"t.test({vecteur(e['values'])}, mu = {nombre(e['mu0'])}, alternative = {alt_r(alt)})"
        student("Student (un échantillon)", f"{len(e['values'])} valeurs, mu0 = {e['mu0']}, {alt}", appel, e)

    for e in d["paired"]:
        alt = e["alternative"]
        appel = (f"t.test({vecteur(e['first'])}, {vecteur(e['second'])}, paired = TRUE, "
                 f"alternative = {alt_r(alt)})")
        student("Student (apparié)", alt, appel, e, erreur=False)

    for e in d["twoSample"]:
        alt, egales = e["alternative"], e["equalVariances"]
        appel = (f"t.test({vecteur(e['first'])}, {vecteur(e['second'])}, "
                 f"var.equal = {nombre(egales)}, alternative = {alt_r(alt)})")
        ou = (f"{len(e['first'])} et {len(e['second'])} valeurs, "
              f"{'variances égales' if egales else 'Welch'}, {alt}")
        student("Student (deux échantillons)", ou, appel, e)

    for e in d["goodnessOfFit"]:
        appel = f"chisq.test({vecteur(e['observed'])}, p = {vecteur(e['probabilities'])})"
        ou = str(e["observed"])
        cas.ajoute("khi-deux (adéquation)", f"{ou} : χ²", f"{appel}$statistic", e["statistic"])
        cas.ajoute("khi-deux (adéquation)", f"{ou} : ddl", f"{appel}$parameter", e["df"])
        cas.ajoute("khi-deux (adéquation)", f"{ou} : p", f"{appel}$p.value", e["pValue"])
        for i, attendu in enumerate(e["expected"]):
            cas.ajoute("khi-deux (adéquation)", f"{ou} : effectif attendu {i + 1}",
                       f"{appel}$expected[{i + 1}]", attendu)

    for e in d["independence"]:
        lignes, colonnes = len(e["table"]), len(e["table"][0])
        cellules = [v for ligne in e["table"] for v in ligne]
        appel = (f"chisq.test(matrix({vecteur(cellules)}, nrow = {lignes}, byrow = TRUE), "
                 f"correct = FALSE)")
        ou = str(e["table"])
        cas.ajoute("khi-deux (indépendance)", f"{ou} : χ²", f"{appel}$statistic", e["statistic"])
        cas.ajoute("khi-deux (indépendance)", f"{ou} : ddl", f"{appel}$parameter", e["df"])
        cas.ajoute("khi-deux (indépendance)", f"{ou} : p", f"{appel}$p.value", e["pValue"])
        for i in range(lignes):
            for j in range(colonnes):
                cas.ajoute("khi-deux (indépendance)", f"{ou} : attendu [{i + 1}, {j + 1}]",
                           f"{appel}$expected[{i + 1}, {j + 1}]", e["expected"][i][j])

    for e in d["critical"]:
        alpha, alt, nu = nombre(e["alpha"]), e["alternative"], e["df"]
        queue = f"{alpha} / 2" if alt == "two-sided" else alpha
        q = {"normal": f"qnorm({queue}, lower.tail = FALSE)",
             "student": f"qt({queue}, {nombre(nu) if nu is not None else 'NA'}, lower.tail = FALSE)",
             "chi-squared": f"qchisq({queue}, {nombre(nu) if nu is not None else 'NA'}, lower.tail = FALSE)"}[e["law"]]
        if alt == "less":
            q = f"-{q}"
        cas.ajoute("valeurs critiques", f"{e['law']}({nu}) α = {e['alpha']} {alt}", q, e["value"])

    for e in d["intervals"]["proportion"]:
        k, n, niveau = e["successes"], e["trials"], nombre(e["level"])
        f = f"({k} / {n})"
        se = f"sqrt({f} * (1 - {f}) / {n})"
        z = f"qnorm((1 - {niveau}) / 2, lower.tail = FALSE)"
        ou = f"{k}/{n} à {e['level']}"
        cas.ajoute("intervalle (proportion)", f"{ou} : z", z, e["critical"])
        cas.ajoute("intervalle (proportion)", f"{ou} : erreur type", se, e["standardError"])
        cas.ajoute("intervalle (proportion)", f"{ou} : borne basse", f"max(0, {f} - {z} * {se})", e["low"])
        cas.ajoute("intervalle (proportion)", f"{ou} : borne haute", f"min(1, {f} + {z} * {se})", e["high"])

    for e in d["intervals"]["mean"]:
        v, niveau = vecteur(e["values"]), nombre(e["level"])
        appel = f"t.test({v}, conf.level = {niveau})$conf.int"
        ou = f"{len(e['values'])} valeurs à {e['level']}"
        cas.ajoute("intervalle (moyenne)", f"{ou} : t",
                   f"qt((1 - {niveau}) / 2, {len(e['values']) - 1}, lower.tail = FALSE)", e["critical"])
        cas.ajoute("intervalle (moyenne)", f"{ou} : borne basse", f"{appel}[1]", e["low"])
        cas.ajoute("intervalle (moyenne)", f"{ou} : borne haute", f"{appel}[2]", e["high"])


# -----------------------------------------------------------------------------
# R
# -----------------------------------------------------------------------------


def script_r(expressions):
    lignes = ["options(warn = -1)",
              "v <- function(i, x) cat(i, if (is.numeric(x) && length(x) == 1) "
              "sprintf('%.17g', unname(x)) else 'ERREUR', '\\n', sep = '\\t')"]
    for i, expression in enumerate(expressions):
        lignes.append(f"v({i}, tryCatch({expression}, error = function(e) NA_character_))")
    return "\n".join(lignes) + "\n"


def lance_r(expressions):
    rscript = os.environ.get("RSCRIPT") or shutil.which("Rscript")
    if not rscript:
        sys.exit("Rscript introuvable : installer R (brew install r) ou donner son chemin par RSCRIPT=…")
    version = subprocess.run([rscript, "-e", "cat(R.version.string)"],
                             capture_output=True, text=True, check=True).stdout.strip()
    with tempfile.TemporaryDirectory() as dossier:
        fichier = Path(dossier) / "comparaison.R"
        fichier.write_text(script_r(expressions), encoding="utf-8")
        sortie = subprocess.run([rscript, "--vanilla", str(fichier)],
                                capture_output=True, text=True)
    if sortie.returncode != 0:
        sys.exit(f"R a échoué :\n{sortie.stderr}")
    valeurs = {}
    for ligne in sortie.stdout.splitlines():
        morceaux = ligne.split("\t")
        if len(morceaux) >= 2 and morceaux[0].isdigit():
            texte = morceaux[1].strip()
            valeurs[int(morceaux[0])] = None if texte == "ERREUR" else float(texte)
    return version, valeurs


# -----------------------------------------------------------------------------
# Rapport
# -----------------------------------------------------------------------------


def ecart(reference, r):
    if r is None or math.isnan(r):
        return math.inf
    if reference == r:
        return 0.0
    if math.isinf(reference) or math.isinf(r):
        return math.inf
    if abs(reference) < 1e-300:
        return abs(r - reference)
    return abs(r - reference) / abs(reference)


def main():
    analyse = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    analyse.add_argument("--seuil", type=float, default=1e-10,
                         help="écart relatif au-delà duquel une valeur est listée (1e-10)")
    analyse.add_argument("--tout", action="store_true", help="lister toutes les valeurs au-delà du seuil")
    options = analyse.parse_args()

    cas = Cas()
    lois(cas, json.loads(LOIS.read_text(encoding="utf-8")))
    tests(cas, json.loads(TESTS.read_text(encoding="utf-8")))
    expressions = [c[2] for c in cas.liste]
    for _, ref, r, _ in cas.contre:
        expressions += [ref, r]
    version, valeurs = lance_r(expressions)
    verdicts = {}
    for j, (indice, _, _, p) in enumerate(cas.contre):
        en_ref = valeurs.get(len(cas.liste) + 2 * j)
        en_r = valeurs.get(len(cas.liste) + 2 * j + 1)
        verdicts[indice] = (ecart(p, en_ref), ecart(p, en_r))

    familles = {}
    au_dela = []
    quantiles_faux = []
    for i, (famille, ou, expression, attendu, exact) in enumerate(cas.liste):
        r = valeurs.get(i)
        if exact:
            juste = r is not None and r == attendu
            stat = familles.setdefault(famille, [0, 0.0, 0])
            stat[0] += 1
            if not juste:
                stat[2] += 1
                quantiles_faux.append((famille, ou, attendu, r, expression))
            continue
        e = ecart(attendu, r)
        stat = familles.setdefault(famille, [0, 0.0, 0])
        stat[0] += 1
        stat[1] = max(stat[1], e)
        if e > options.seuil:
            stat[2] += 1
            au_dela.append((e, famille, ou, attendu, r, expression, verdicts.get(i)))

    print(f"Référence : mpmath (fichiers de tests/fixtures/lois/) — contre-vérification : {version}")
    print(f"{len(cas.liste)} valeurs comparées, seuil {options.seuil:g}\n")
    print(f"{'famille':<34} {'valeurs':>7} {'écart max':>11} {'au-delà':>8}")
    for famille, (nb, maxi, hors) in familles.items():
        print(f"{famille:<34} {nb:>7} {maxi:>11.2e} {hors:>8}")

    if quantiles_faux:
        print(f"\nQuantiles discrets différents ({len(quantiles_faux)}) :")
        for famille, ou, attendu, r, expression in quantiles_faux:
            print(f"  {famille} {ou} : mpmath {attendu:g}, R {r}   [{expression}]")

    if au_dela:
        au_dela.sort(key=lambda t: -t[0])
        montres = au_dela if options.tout else au_dela[:40]
        print(f"\nValeurs au-delà du seuil ({len(au_dela)}, les plus grands écarts d'abord) :")
        for e, famille, ou, attendu, r, expression, verdict in montres:
            print(f"  {e:.2e}  {famille} {ou} : mpmath {attendu!r}, R {r!r}")
            print(f"           {expression[:160]}")
            if verdict:
                en_ref, en_r = verdict
                qui = "mpmath" if en_ref < en_r else "R" if en_r < en_ref else "aucun des deux"
                print(f"           répartition de R → p à {en_ref:.1e} près en mpmath, "
                      f"à {en_r:.1e} près en R : {qui} a raison")
        if len(montres) < len(au_dela):
            print(f"  … {len(au_dela) - len(montres)} de plus (--tout)")
    else:
        print("\nAucune valeur au-delà du seuil.")

    tranches = [v for v in au_dela if v[6]]
    if tranches:
        pour_ref = sum(1 for v in tranches if v[6][0] < v[6][1])
        print(f"\nQuantiles au-delà du seuil tranchés par la répartition de R : {len(tranches)}, "
              f"mpmath a raison pour {pour_ref}, R pour {len(tranches) - pour_ref}.")
    autres = len(au_dela) - len(tranches)
    if autres:
        print(f"Écarts sans contre-épreuve (à regarder à la main) : {autres}.")

    # Code de sortie : 1 dès qu'un écart n'est pas expliqué (quantile discret
    # différent, écart sans contre-épreuve, ou contre-épreuve qui donne raison à R)
    inexplique = quantiles_faux or autres or any(v[6][1] <= v[6][0] for v in tranches)
    sys.exit(1 if inexplique else 0)


if __name__ == "__main__":
    main()
