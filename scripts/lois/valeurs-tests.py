"""Valeurs de référence des tests et des intervalles de confiance (chantier
lois-post-bac, PR L2a).

Nos tests comparent `src/lib/statistics/hypothesis-tests.ts`, `confidence.ts`
et `sample.ts` à ces valeurs, écart relatif toléré 1e-10. Ni SciPy ni mpmath ne
sont des dépendances du projet : ils vivent dans un venv à part, hors du dépôt
(cf. `valeurs-de-reference.py`).

    ~/.venvs/scipy/bin/python -I scripts/lois/valeurs-tests.py

Statistiques, p-valeurs, valeurs critiques et bornes sont calculées par
**mpmath à 50 chiffres**, depuis les formules :
- Student : P(T > t) = ½ I_(ν/(ν + t²))(ν/2, ½) pour t > 0 ;
- khi-deux : P(K > x) = Q(ν/2, x/2) (gamma incomplète régularisée) ;
- binomiale exacte bilatérale : 1 moins la somme des P(X = j) > P(X = k) (1 + 10⁻⁷),
  fenêtre autour du mode parcourue pas à pas (le code, lui, cherche par dichotomie).

SciPy (`ttest_1samp`, `ttest_ind`, `ttest_rel`, `chisquare`,
`chi2_contingency` sans correction, `binomtest`) sert de contre-vérification :
les plus grands écarts relatifs sont affichés, et au-delà de 10⁻⁸ le script
s'arrête sans rien écrire.

Écrit `tests/fixtures/lois/tests-reference.json`.
"""

import json
from pathlib import Path

import mpmath as mp
import scipy
from scipy import stats

mp.mp.dps = 50

SORTIE = Path(__file__).resolve().parents[2] / "tests/fixtures/lois/tests-reference.json"

ECARTS = []


def controle(ou, notre, scipy_valeur):
    notre = float(notre)
    scipy_valeur = float(scipy_valeur)
    if notre == 0:
        return
    ECARTS.append((abs(notre - scipy_valeur) / abs(notre), ou))


# -----------------------------------------------------------------------------
# Lois sous H₀ (mpmath)
# -----------------------------------------------------------------------------


def normale_haute(z):
    return mp.ncdf(-z)


def normale_basse(z):
    return mp.ncdf(z)


def student_haute(nu, t):
    nu = mp.mpf(nu)
    t = mp.mpf(t)
    if t == 0:
        return mp.mpf("0.5")
    queue = mp.betainc(nu / 2, mp.mpf("0.5"), 0, nu / (nu + t * t), regularized=True) / 2
    return queue if t > 0 else 1 - queue


def student_basse(nu, t):
    return student_haute(nu, -t)


def khideux_haute(nu, x):
    return mp.gammainc(mp.mpf(nu) / 2, mp.mpf(x) / 2, mp.inf, regularized=True)


def p_valeur(loi, nu, alternative, s):
    haute = {"normal": lambda x: normale_haute(x), "student": lambda x: student_haute(nu, x)}
    basse = {"normal": lambda x: normale_basse(x), "student": lambda x: student_basse(nu, x)}
    if loi == "chi-squared":
        return khideux_haute(nu, s)
    if alternative == "greater":
        return haute[loi](s)
    if alternative == "less":
        return basse[loi](s)
    return min(mp.mpf(1), 2 * haute[loi](abs(s)))


def dichotomie(f, cible, bas, haut):
    """x tel que f(x) = cible, f décroissante sur [bas ; haut]"""
    for _ in range(400):
        milieu = (bas + haut) / 2
        if f(milieu) > cible:
            bas = milieu
        else:
            haut = milieu
    return (bas + haut) / 2


def quantile_haut(loi, nu, queue):
    """c tel que P(S > c) = queue"""
    queue = mp.mpf(queue)
    if loi == "normal":
        return dichotomie(normale_haute, queue, mp.mpf(-50), mp.mpf(50))
    if loi == "student":
        return dichotomie(lambda t: student_haute(nu, t), queue, mp.mpf(-1e6), mp.mpf(1e6))
    return dichotomie(lambda x: khideux_haute(nu, x), queue, mp.mpf(0), mp.mpf(1e6))


# -----------------------------------------------------------------------------
# Échantillons
# -----------------------------------------------------------------------------


def resume(valeurs):
    # Les flottants que reçoit le code, exactement (pas leur écriture décimale)
    v = [mp.mpf(x) for x in valeurs]
    n = len(v)
    m = sum(v) / n
    s = mp.sqrt(sum((x - m) ** 2 for x in v) / (n - 1))
    return n, m, s


L1 = [12.1, 11.4, 13.2, 12.8, 12.5, 11.9, 13.4, 12.2, 12.7, 13.1, 11.8, 12.4, 12.9, 13.6, 12.0,
      11.7, 12.6, 13.0, 12.3, 12.8, 11.5, 13.3, 12.9, 12.1, 12.6, 13.5, 11.6, 12.4, 12.7, 13.0]
L2 = [5.1, 4.8, 6.2, 5.5, 4.9, 5.7, 6.0, 5.3]
L3 = [5.9, 6.4, 6.1, 7.0, 6.6, 5.8, 6.9, 6.3, 6.7, 7.2, 6.0]
L4 = [1000000000.1, 1000000000.2, 1000000000.4, 1000000000.3, 1000000000.7]
AVANT = [72, 80, 65, 91, 77, 84, 69, 75, 88, 70]
APRES = [70, 76, 66, 85, 74, 79, 69, 71, 83, 68]
# Écart énorme : p-valeur ~ 10⁻¹⁵
L5 = [100.2, 100.1, 100.3, 100.25, 100.15, 100.2, 100.22, 100.18, 100.21, 100.19,
      100.23, 100.17, 100.2, 100.24, 100.16, 100.2, 100.21, 100.19, 100.22, 100.18]

ALTERNATIVES = ["two-sided", "greater", "less"]


def echantillons():
    sortie = []
    for valeurs in [L1, L2, L3, L4, AVANT, L5]:
        n, m, s = resume(valeurs)
        sortie.append({"values": valeurs, "count": n, "mean": float(m), "deviation": float(s)})
        controle(f"s {valeurs[:2]}", s, stats.tstd(valeurs))
    return sortie


def student_un():
    sortie = []
    for valeurs, mu0 in [(L1, 12), (L1, 12.6), (L2, 5), (L3, 7), (L5, 100)]:
        n, m, s = resume(valeurs)
        t = (m - mp.mpf(str(mu0))) / (s / mp.sqrt(n))
        for alt in ALTERNATIVES:
            p = p_valeur("student", n - 1, alt, t)
            sortie.append({"values": valeurs, "mu0": mu0, "alternative": alt,
                           "statistic": float(t), "df": n - 1, "pValue": float(p),
                           "standardError": float(s / mp.sqrt(n))})
            sp = stats.ttest_1samp(valeurs, mu0, alternative=alt)
            controle(f"t1 {mu0} {alt}", p, sp.pvalue)
    return sortie


def student_apparie():
    sortie = []
    d = [a - b for a, b in zip(AVANT, APRES)]
    n, m, s = resume(d)
    t = m / (s / mp.sqrt(n))
    for alt in ALTERNATIVES:
        p = p_valeur("student", n - 1, alt, t)
        sortie.append({"first": AVANT, "second": APRES, "alternative": alt,
                       "statistic": float(t), "df": n - 1, "pValue": float(p)})
        controle(f"apparié {alt}", p, stats.ttest_rel(AVANT, APRES, alternative=alt).pvalue)
    return sortie


def student_deux():
    sortie = []
    for x, y in [(L2, L3), (L3, L2), (AVANT, APRES)]:
        n1, m1, s1 = resume(x)
        n2, m2, s2 = resume(y)
        for egales in [False, True]:
            if egales:
                nu = n1 + n2 - 2
                sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / nu
                se = mp.sqrt(sp2 * (mp.mpf(1) / n1 + mp.mpf(1) / n2))
            else:
                v1 = s1 ** 2 / n1
                v2 = s2 ** 2 / n2
                se = mp.sqrt(v1 + v2)
                nu = (v1 + v2) ** 2 / (v1 ** 2 / (n1 - 1) + v2 ** 2 / (n2 - 1))
            t = (m1 - m2) / se
            for alt in ALTERNATIVES:
                p = p_valeur("student", nu, alt, t)
                sortie.append({"first": x, "second": y, "equalVariances": egales,
                               "alternative": alt, "statistic": float(t), "df": float(nu),
                               "pValue": float(p), "standardError": float(se)})
                sp = stats.ttest_ind(x, y, equal_var=egales, alternative=alt)
                controle(f"t2 {egales} {alt}", p, sp.pvalue)
    return sortie


def moyenne_z():
    sortie = []
    for n, m, sigma, mu0 in [(30, 12.43, 1.2, 12), (100, 49.1, 3, 50), (25, 7.2, 0.5, 7)]:
        se = mp.mpf(str(sigma)) / mp.sqrt(n)
        z = (mp.mpf(str(m)) - mp.mpf(str(mu0))) / se
        for alt in ALTERNATIVES:
            p = p_valeur("normal", None, alt, z)
            sortie.append({"count": n, "mean": m, "sigma": sigma, "mu0": mu0, "alternative": alt,
                           "statistic": float(z), "pValue": float(p)})
    return sortie


def binomiale_masse(n, p, k):
    return mp.binomial(n, k) * p ** k * (1 - p) ** (n - k)


def binomiale_exacte(k, n, p0, alt):
    """Par la définition, sans dichotomie : une queue (sommée de son côté court),
    ou en bilatéral 1 moins la somme des P(X = j) > P(X = k)(1 + 10⁻⁷) — ces j
    forment une fenêtre autour du mode, parcourue pas à pas."""
    p = mp.mpf(p0)
    masse = lambda j: binomiale_masse(n, p, j)
    if alt == "greater":
        return sum(masse(j) for j in range(k, n + 1)) if n - k < k else 1 - sum(masse(j) for j in range(k))
    if alt == "less":
        return sum(masse(j) for j in range(k + 1)) if k < n - k else 1 - sum(masse(j) for j in range(k + 1, n + 1))
    limite = masse(k) * (1 + mp.mpf("1e-7"))
    mode = int(mp.floor((n + 1) * p))
    mode = min(mode, n)
    if masse(mode) <= limite:
        return mp.mpf(1)
    dedans = masse(mode)
    j = mode - 1
    while j >= 0 and masse(j) > limite:
        dedans += masse(j)
        j -= 1
    j = mode + 1
    while j <= n and masse(j) > limite:
        dedans += masse(j)
        j += 1
    return min(mp.mpf(1), 1 - dedans)


def proportion():
    sortie = []
    cas = [(58, 100, 0.5), (3, 20, 0.1), (45, 200, 0.3), (4, 9, 0.5), (5, 9, 0.5),
           (0, 50, 0.2), (50, 50, 0.9), (512, 1000, 0.5), (1, 400, 0.05), (130, 400, 0.25),
           # Au-delà de n = 1000 : la dichotomie du code face à la fenêtre du script (revue de L2a)
           (3, 100000, 1e-4), (25, 100000, 1e-4), (99990, 100000, 0.9999), (2, 1000000, 1e-6),
           (501500, 1000000, 0.5)]
    for k, n, p0 in cas:
        p0m = mp.mpf(str(p0))
        se = mp.sqrt(p0m * (1 - p0m) / n)
        z = (mp.mpf(k) / n - p0m) / se
        for alt in ALTERNATIVES:
            p = p_valeur("normal", None, alt, z)
            exacte = binomiale_exacte(k, n, p0, alt)
            sortie.append({"successes": k, "trials": n, "p0": p0, "alternative": alt,
                           "statistic": float(z), "pValue": float(p),
                           "exactPValue": float(exacte), "standardError": float(se)})
            controle(f"binom {k}/{n} {p0} {alt}", exacte,
                     stats.binomtest(k, n, p0, alternative=alt).pvalue)
    return sortie


def deux_proportions():
    sortie = []
    for k1, n1, k2, n2 in [(58, 100, 45, 110), (12, 80, 25, 90), (300, 1000, 280, 1000)]:
        f = mp.mpf(k1 + k2) / (n1 + n2)
        se = mp.sqrt(f * (1 - f) * (mp.mpf(1) / n1 + mp.mpf(1) / n2))
        z = (mp.mpf(k1) / n1 - mp.mpf(k2) / n2) / se
        for alt in ALTERNATIVES:
            p = p_valeur("normal", None, alt, z)
            sortie.append({"first": [k1, n1], "second": [k2, n2], "alternative": alt,
                           "statistic": float(z), "pValue": float(p), "pooled": float(f)})
    return sortie


def adequation():
    sortie = []
    cas = [
        ([18, 22, 16, 25, 19, 20], [1 / 6] * 6),
        ([30, 52, 18], [0.25, 0.5, 0.25]),
        ([3, 8, 9], [0.2, 0.4, 0.4]),
        ([80, 10, 10], [0.25, 0.5, 0.25]),
    ]
    for observes, probas in cas:
        total = sum(observes)
        attendus = [total * mp.mpf(str(p)) if p != 1 / 6 else total / mp.mpf(6) for p in probas]
        chi = sum((mp.mpf(o) - e) ** 2 / e for o, e in zip(observes, attendus))
        nu = len(observes) - 1
        p = khideux_haute(nu, chi)
        sortie.append({"observed": observes, "probabilities": probas, "statistic": float(chi),
                       "df": nu, "pValue": float(p), "expected": [float(e) for e in attendus]})
        sp = stats.chisquare(observes, [total * q for q in probas])
        controle(f"adéquation {observes}", p, sp.pvalue)
    return sortie


def independance():
    sortie = []
    for tableau in [[[20, 30], [25, 25]], [[12, 5, 9], [7, 14, 3], [10, 8, 12]], [[90, 10], [40, 60]]]:
        lignes = [sum(r) for r in tableau]
        colonnes = [sum(r[j] for r in tableau) for j in range(len(tableau[0]))]
        total = sum(lignes)
        attendus = [[mp.mpf(lt) * ct / total for ct in colonnes] for lt in lignes]
        chi = sum((mp.mpf(tableau[i][j]) - attendus[i][j]) ** 2 / attendus[i][j]
                  for i in range(len(tableau)) for j in range(len(tableau[0])))
        nu = (len(tableau) - 1) * (len(tableau[0]) - 1)
        p = khideux_haute(nu, chi)
        sortie.append({"table": tableau, "statistic": float(chi), "df": nu, "pValue": float(p),
                       "expected": [[float(e) for e in r] for r in attendus]})
        sp = stats.chi2_contingency(tableau, correction=False)
        controle(f"indépendance {tableau}", p, sp.pvalue)
    return sortie


def critiques():
    sortie = []
    for loi, nu in [("normal", None), ("student", 29), ("student", 4.5), ("student", 1),
                    ("chi-squared", 4), ("chi-squared", 1)]:
        for alpha in [0.1, 0.05, 0.01, 0.001]:
            alts = ["greater"] if loi == "chi-squared" else ALTERNATIVES
            for alt in alts:
                queue = mp.mpf(str(alpha)) / 2 if alt == "two-sided" else mp.mpf(str(alpha))
                c = quantile_haut(loi, nu, queue)
                if alt == "less":
                    c = -c
                sortie.append({"law": loi, "df": nu, "alternative": alt, "alpha": alpha,
                               "value": float(c)})
    return sortie


def intervalles():
    proportions = []
    for k, n, niveau in [(58, 100, 0.95), (58, 100, 0.99), (3, 40, 0.95), (1, 10, 0.95),
                         (397, 400, 0.9)]:
        f = mp.mpf(k) / n
        se = mp.sqrt(f * (1 - f) / n)
        z = quantile_haut("normal", None, (1 - mp.mpf(str(niveau))) / 2)
        proportions.append({"successes": k, "trials": n, "level": niveau,
                            "low": float(max(0, f - z * se)), "high": float(min(1, f + z * se)),
                            "critical": float(z), "standardError": float(se)})
    moyennes = []
    for valeurs, niveau in [(L1, 0.95), (L2, 0.99), (L3, 0.9)]:
        n, m, s = resume(valeurs)
        t = quantile_haut("student", n - 1, (1 - mp.mpf(str(niveau))) / 2)
        moyennes.append({"values": valeurs, "level": niveau, "low": float(m - t * s / mp.sqrt(n)),
                         "high": float(m + t * s / mp.sqrt(n)), "critical": float(t)})
        bas, haut = stats.t.interval(niveau, n - 1, loc=float(m), scale=float(s / mp.sqrt(n)))
        controle(f"IC moyenne {niveau}", m - t * s / mp.sqrt(n), bas)
    return {"proportion": proportions, "mean": moyennes}


def main():
    donnees = {
        "source": f"mpmath {mp.__version__} (50 chiffres) et SciPy {scipy.__version__}",
        "samples": echantillons(),
        "proportion": proportion(),
        "twoProportions": deux_proportions(),
        "meanZ": moyenne_z(),
        "student": student_un(),
        "paired": student_apparie(),
        "twoSample": student_deux(),
        "goodnessOfFit": adequation(),
        "independence": independance(),
        "critical": critiques(),
        "intervals": intervalles(),
    }
    ECARTS.sort(reverse=True)
    # Un désaccord avec SciPy au-delà de 10⁻⁸ : la référence est suspecte, on n'écrit rien
    if ECARTS and ECARTS[0][0] > 1e-8:
        raise SystemExit(f"Écart avec SciPy trop grand : {ECARTS[0][0]:.2e} ({ECARTS[0][1]})")
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps(donnees, ensure_ascii=False, indent="\t") + "\n")
    print(f"Écrit {SORTIE}")
    print("Plus grands écarts relatifs avec SciPy :")
    for ecart, ou in ECARTS[:8]:
        print(f"  {ecart:.2e}  {ou}")


main()
