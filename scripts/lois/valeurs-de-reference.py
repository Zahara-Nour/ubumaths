"""Valeurs de référence des lois (chantier lois-post-bac, PR L1a).

Nos tests comparent `src/lib/statistics/` à ces valeurs, écart relatif toléré
1e-10. Ni SciPy ni mpmath ne sont des dépendances du projet : ils vivent dans
un venv à part, hors du dépôt, et ne servent qu'à produire le fichier.

    python3 -m venv ~/.venvs/scipy && ~/.venvs/scipy/bin/pip install scipy mpmath
    ~/.venvs/scipy/bin/python -I scripts/lois/valeurs-de-reference.py

Toutes les valeurs sont calculées par **mpmath à 50 chiffres** :
- densités et probabilités ponctuelles : formule fermée ;
- queues des petits paramètres (⩽ 2000) : fonctions gamma et bêta incomplètes
  de mpmath ; des grands (trop lentes là) : sommes directes des P(X = k)
  (Poisson, binomiale, khi-deux à ν pair, qui est une loi de Poisson :
  P(K ⩽ x) = P(Y ⩾ ν/2) pour Y ~ P(x/2)) ou intégrale de la densité normalisée (Student, cf. `student`) ;
- quantiles : dichotomie (petits paramètres), ou Newton en mpmath depuis le
  quantile de SciPy (grands paramètres).

SciPy sert de point de départ et de **contre-vérification** (les plus grands
écarts sont affichés) : il n'est pas une référence à 1e-10. Mesuré le
2026-12-06 : P(X = k) de Poisson et densité du khi-deux par une différence de
ln Γ (~ 10⁻⁹ pour λ = 10⁶), queues de Poisson et du khi-deux à 10⁶ fausses à
~ 10⁻⁸ (P(X > 1 008 000) pour P(10⁶)), quantiles extrêmes de T(0,5) faux.

Écrit `tests/fixtures/lois/scipy-reference.json`. Les valeurs nulles, infinies
ou sous 1e-300 sont écartées (sous-dépassement : rien à comparer).

Quantiles discrets : le plus petit k tel que P(X ⩽ k) ⩾ p (`lower`), ou tel
que P(X > k) ⩽ p (`upper`).
"""

import json
import math
from pathlib import Path

import mpmath as mp
import scipy
from scipy import stats

mp.mp.dps = 50

SORTIE = Path(__file__).resolve().parents[2] / "tests/fixtures/lois/scipy-reference.json"

PROBABILITES_CONTINUES = [1e-300, 1e-100, 1e-10, 0.001, 0.025, 0.05, 0.5, 0.95, 0.975]
PROBABILITES_DISCRETES = [1e-10, 0.001, 0.025, 0.05, 0.5, 0.95, 0.975, 0.999]

# Au-delà, mpmath est trop lent sur les fonctions incomplètes : SciPy
PETITS_PARAMETRES = 2000

# Écarts relatifs avec SciPy, pour la contre-vérification : (écart, où)
ECARTS = []


def garde(valeur):
    """Une valeur comparable : finie, et pas dans le sous-dépassement."""
    if valeur is None:
        return None
    valeur = float(valeur)
    if not math.isfinite(valeur) or abs(valeur) < 1e-300:
        return None
    return valeur


def compare(reference, scipy_valeur, ou):
    """Contre-vérification : retient l'écart relatif avec SciPy."""
    reference = garde(reference)
    scipy_valeur = garde(scipy_valeur)
    if reference is None or scipy_valeur is None:
        return
    ECARTS.append((abs(reference - scipy_valeur) / abs(reference), ou))


def bissection(f, bas, haut, pas=250):
    """Racine de f croissante entre bas et haut (signes contraires), en mpmath."""
    for _ in range(pas):
        milieu = (bas + haut) / 2
        if f(milieu) < 0:
            bas = milieu
        else:
            haut = milieu
    return (bas + haut) / 2


def quantile_continu(queues, queue, p, positif, borne=3000):
    """
    x tel que P(X ⩽ x) = p (lower) ou P(X > x) = p (upper), en mpmath : la
    dichotomie se fait sur ln|x| (de e^(−borne) à e^borne), du bon côté de 0 pour une
    loi sur ℝ symétrique (Student, normale centrée).
    """
    cible = mp.log(p)

    def h(x):
        bas, haut = queues(x)
        valeur = mp.log(bas) - cible if queue == "lower" else cible - mp.log(haut)
        return valeur

    if positif:
        return mp.exp(bissection(lambda s: h(mp.exp(s)), mp.mpf(-borne), mp.mpf(borne)))
    # Loi symétrique en 0 : signe d'après la queue
    negatif = (queue == "lower") == (p < 0.5)
    if p == 0.5:
        return mp.mpf(0)
    if negatif:
        return -mp.exp(bissection(lambda s: -h(-mp.exp(s)), mp.mpf(-borne), mp.mpf(borne)))
    return mp.exp(bissection(lambda s: h(mp.exp(s)), mp.mpf(-borne), mp.mpf(borne)))


def quantile_discret(queues, queue, p, haut):
    """Le plus petit k de [0 ; haut] qui vérifie la condition (dichotomie)."""

    def condition(k):
        bas, au_dela = queues(k)
        return bas >= p if queue == "lower" else au_dela <= p

    if condition(0):
        return 0
    while not condition(haut):
        haut *= 2
    bas = 0
    while haut - bas > 1:
        milieu = (bas + haut) // 2
        if condition(milieu):
            haut = milieu
        else:
            bas = milieu
    return haut


def autour(centre, ecart, facteurs, plancher=0):
    """Des entiers autour du centre, à quelques écarts types, sans doublon."""
    return sorted({max(plancher, int(math.floor(centre + f * ecart))) for f in facteurs})


# --- Sommes directes (grands paramètres) -------------------------------------


def somme_termes(premier, suivant, debut, fin):
    """
    Σ des termes de debut à fin (fin peut être inférieur : on descend), par la
    récurrence suivant(j, t) = terme voisin ; arrêt quand les termes ne comptent
    plus (après le mode, ils décroissent).
    """
    pas = 1 if fin >= debut else -1
    t = premier
    total = t
    j = debut
    while j != fin:
        t = suivant(j, t, pas)
        j += pas
        total += t
        if t < total * mp.mpf(10) ** -55:
            break
    return total


def poisson_queues_mp(k, lam):
    """P(X ⩽ k) et P(X > k) pour X ~ P(λ), λ mpf, par sommes directes."""
    if k < 0:
        return (mp.mpf(0), mp.mpf(1))

    def masse(j):
        return mp.exp(j * mp.log(lam) - lam - mp.loggamma(j + 1))

    def suivant(j, t, pas):
        return t * lam / (j + 1) if pas > 0 else t * j / lam

    bas = somme_termes(masse(k), suivant, k, 0)
    # Vers le haut : pas de fin, s'arrête quand les termes ne comptent plus
    haut = somme_termes(masse(k + 1), suivant, k + 1, 10**12)
    return (bas, haut)


def binomiale_queues_mp(k, n, p):
    """P(X ⩽ k) et P(X > k) pour X ~ B(n ; p), p mpf, par sommes directes."""
    if k < 0:
        return (mp.mpf(0), mp.mpf(1))
    if k >= n:
        return (mp.mpf(1), mp.mpf(0))
    q = 1 - p

    def masse(j):
        return mp.exp(
            mp.loggamma(n + 1) - mp.loggamma(j + 1) - mp.loggamma(n - j + 1) + j * mp.log(p) + (n - j) * mp.log(q)
        )

    def suivant(j, t, pas):
        if pas > 0:
            return t * (n - j) / (j + 1) * p / q
        return t * j / (n - j + 1) * q / p

    return (somme_termes(masse(k), suivant, k, 0), somme_termes(masse(k + 1), suivant, k + 1, n))


def newton_mp(queues, densite, queue, p, depart):
    """Affine en mpmath un quantile de SciPy : Newton sur la queue, 6 pas."""
    x = mp.mpf(depart)
    for _ in range(6):
        bas, haut = queues(x)
        if queue == "lower":
            x = x - (bas - p) / densite(x)
        else:
            x = x + (haut - p) / densite(x)
    return x


def ajuste_discret(queues, queue, p, depart):
    """Le plus petit k qui vérifie la condition, cherché pas à pas depuis SciPy."""

    def condition(k):
        bas, au_dela = queues(k)
        return bas >= p if queue == "lower" else au_dela <= p

    k = int(depart)
    while k > 0 and condition(k - 1):
        k -= 1
    while not condition(k):
        k += 1
    return k


# --- Loi de Poisson ----------------------------------------------------------


def poisson():
    cas = []
    for lam in [0.5, 3, 4, 30, 1000, 1e6]:
        loi = stats.poisson(lam)
        m_lam = mp.mpf(lam)
        petit = lam <= PETITS_PARAMETRES

        def masse(k):
            return mp.exp(k * mp.log(m_lam) - m_lam - mp.loggamma(k + 1))

        def queues(k, petit=petit, m_lam=m_lam):
            if k < 0:
                return (0, 1)
            if petit:
                return (
                    mp.gammainc(k + 1, m_lam, mp.inf, regularized=True),
                    mp.gammainc(k + 1, 0, m_lam, regularized=True),
                )
            return poisson_queues_mp(k, m_lam)

        ecart = math.sqrt(lam)
        ks = sorted(set([0, 1, 2] + autour(lam, ecart, [-8, -3, -1, 0, 1, 3, 8, 20])))
        points = []
        for k in ks:
            bas, haut = queues(k)
            points.append({"k": k, "mass": garde(masse(k)), "lower": garde(bas), "upper": garde(haut)})
            compare(masse(k), loi.pmf(k), f"P({lam}) masse en {k}")
            compare(bas, loi.cdf(k), f"P({lam}) P(X ⩽ {k})")
            compare(haut, loi.sf(k), f"P({lam}) P(X > {k})")
        quantiles = [
            {
                "tail": q,
                "p": p,
                "k": quantile_discret(queues, q, p, int(lam + 40 * ecart + 10))
                if petit
                else ajuste_discret(queues, q, p, loi.ppf(p) if q == "lower" else loi.isf(p)),
            }
            for p in PROBABILITES_DISCRETES
            for q in ("lower", "upper")
        ]
        cas.append({"lambda": lam, "points": points, "quantiles": quantiles})
    return cas


# --- Loi binomiale (n > 1000 : toujours SciPy pour les queues) ---------------


def binomiale():
    cas = []
    for n, p in [(1500, 0.3), (10_000, 0.5), (1_000_000, 0.001), (1_000_000, 0.5), (2000, 0.999)]:
        loi = stats.binom(n, p)
        m_p = mp.mpf(p)

        def masse(k, n=n, m_p=m_p):
            return mp.exp(
                mp.loggamma(n + 1)
                - mp.loggamma(k + 1)
                - mp.loggamma(n - k + 1)
                + k * mp.log(m_p)
                + (n - k) * mp.log(1 - m_p)
            )

        def queues(k, n=n, m_p=m_p):
            return binomiale_queues_mp(k, n, m_p)

        moyenne = n * p
        ecart = math.sqrt(n * p * (1 - p))
        ks = sorted(
            {k for k in [0, 1, n - 1, n] + autour(moyenne, ecart, [-8, -3, -1, 0, 1, 3, 8]) if 0 <= k <= n}
        )
        points = []
        for k in ks:
            bas, haut = queues(k)
            points.append({"k": k, "mass": garde(masse(k)), "lower": garde(bas), "upper": garde(haut)})
            compare(masse(k), loi.pmf(k), f"B({n} ; {p}) masse en {k}")
            compare(bas, loi.cdf(k), f"B({n} ; {p}) P(X ⩽ {k})")
            compare(haut, loi.sf(k), f"B({n} ; {p}) P(X > {k})")
        quantiles = [
            {"tail": q, "p": pr, "k": ajuste_discret(queues, q, pr, loi.ppf(pr) if q == "lower" else loi.isf(pr))}
            for pr in PROBABILITES_DISCRETES
            for q in ("lower", "upper")
        ]
        cas.append({"n": n, "p": p, "points": points, "quantiles": quantiles})
    return cas


# --- Lois à densité ----------------------------------------------------------


def continue_(nom, loi, densite, queues_mp, xs, positif, petit):
    """Points et quantiles d'une loi à densité, queues en mpmath (`queues_mp`)."""

    def queues(x):
        return queues_mp(mp.mpf(x))

    points = []
    for x in xs:
        bas, haut = queues(x)
        d = densite(mp.mpf(x))
        points.append({"x": x, "density": garde(d), "lower": garde(bas), "upper": garde(haut)})
        compare(d, loi.pdf(x), f"{nom} densité en {x}")
        compare(bas, loi.cdf(x), f"{nom} P(X ⩽ {x})")
        compare(haut, loi.sf(x), f"{nom} P(X > {x})")
    quantiles = []
    for p in PROBABILITES_CONTINUES:
        for q in ("lower", "upper"):
            depart = loi.ppf(p) if q == "lower" else loi.isf(p)
            if petit:
                x = quantile_continu(queues_mp, q, mp.mpf(p), positif)
            else:
                x = newton_mp(queues_mp, densite, q, mp.mpf(p), depart)
            compare(x, depart, f"{nom} quantile {q} {p}")
            x = garde(x)
            if x is not None:
                quantiles.append({"tail": q, "p": p, "x": x})
    return points, quantiles


def student():
    cas = []
    for nu in [0.5, 1, 2, 2.5, 5, 12.4, 30, 1e4, 1e6]:
        m_nu = mp.mpf(nu)

        def densite(t, m_nu=m_nu):
            return mp.exp(
                mp.loggamma((m_nu + 1) / 2) - mp.loggamma(m_nu / 2) - ((m_nu + 1) / 2) * mp.log1p(t * t / m_nu)
            ) / mp.sqrt(m_nu * mp.pi)

        def queues_mp(t, m_nu=m_nu, petit=nu <= PETITS_PARAMETRES, densite=densite):
            if t == 0:
                return (mp.mpf(0.5), mp.mpf(0.5))
            if petit:
                au_dela = mp.betainc(m_nu / 2, mp.mpf(0.5), 0, m_nu / (m_nu + t * t), regularized=True) / 2
            else:
                # mp.quad juge sa convergence sur une erreur ABSOLUE (~ 10⁻⁵⁰) :
                # sur un intégrande de 10⁻³⁰⁰ il s'arrête au premier pas (faux à
                # 10⁻⁸). On intègre donc f(a + u·h)/f(a), d'ordre 1, avec
                # h = 1/|(ln f)'(a)| l'échelle de décroissance. Vérifié contre
                # mp.betainc : accord à 10⁻⁴⁵ pour ν = 10⁴ et 10⁶.
                a = abs(t)
                d_a = densite(a)
                h = (m_nu + a * a) / ((m_nu + 1) * a)
                au_dela = mp.quad(lambda u: densite(a + u * h) / d_a, [0, 1, 4, 16, 64, mp.inf]) * d_a * h
            return (1 - au_dela, au_dela) if t > 0 else (au_dela, 1 - au_dela)

        ts = [-40, -3, -1, 0, 0.5, 1.96, 3, 10, 100, 1e10]
        points, quantiles = continue_(
            f"T({nu})", stats.t(nu), densite, queues_mp, ts, False, nu <= PETITS_PARAMETRES
        )
        cas.append({"nu": nu, "points": points, "quantiles": quantiles})
    return cas


def khi_deux():
    cas = []
    for nu in [0.5, 1, 2, 3, 4, 10, 100, 1e4, 1e6]:
        m_nu = mp.mpf(nu)

        def densite(x, m_nu=m_nu):
            return mp.exp((m_nu / 2 - 1) * mp.log(x) - x / 2 - (m_nu / 2) * mp.log(2) - mp.loggamma(m_nu / 2))

        def queues_mp(x, m_nu=m_nu, nu=nu):
            if nu <= PETITS_PARAMETRES:
                return (
                    mp.gammainc(m_nu / 2, 0, x / 2, regularized=True),
                    mp.gammainc(m_nu / 2, x / 2, mp.inf, regularized=True),
                )
            # ν pair : P(K ⩽ x) = P(Y ⩾ ν/2), P(K > x) = P(Y ⩽ ν/2 − 1), Y ~ P(x/2)
            assert nu % 2 == 0
            bas_y, haut_y = poisson_queues_mp(int(nu) // 2 - 1, x / 2)
            return (haut_y, bas_y)

        ecart = math.sqrt(2 * nu)
        xs = sorted(
            {x for x in [1e-10, 0.01, 0.5, 1, nu, nu - 5 * ecart, nu + 5 * ecart, 3 * nu, 10 * nu] if x > 0}
        )
        points, quantiles = continue_(
            f"χ²({nu})", stats.chi2(nu), densite, queues_mp, xs, True, nu <= PETITS_PARAMETRES
        )
        cas.append({"nu": nu, "points": points, "quantiles": quantiles})
    return cas


def normale():
    cas = []
    for mu, sigma in [(0, 1), (100, 15), (-2.5, 0.01)]:
        loi = stats.norm(mu, sigma)

        def queues_z(z):
            return (mp.ncdf(z), mp.ncdf(-z))

        quantiles = []
        for p in PROBABILITES_CONTINUES:
            for q in ("lower", "upper"):
                z = quantile_continu(queues_z, q, mp.mpf(p), False, borne=5)
                x = mp.mpf(mu) + mp.mpf(sigma) * z
                compare(x, loi.ppf(p) if q == "lower" else loi.isf(p), f"N({mu} ; {sigma}²) {q} {p}")
                x = garde(x)
                if x is not None:
                    quantiles.append({"tail": q, "p": p, "x": x})
        cas.append({"mu": mu, "sigma": sigma, "quantiles": quantiles})
    return cas


def exponentielle():
    cas = []
    for lam in [0.5, 2, 1e-3]:
        loi = stats.expon(scale=1 / lam)
        quantiles = []
        for p in PROBABILITES_CONTINUES:
            m_p = mp.mpf(p)
            for q, x in (("lower", -mp.log1p(-m_p) / lam), ("upper", -mp.log(m_p) / lam)):
                compare(x, loi.ppf(p) if q == "lower" else loi.isf(p), f"E({lam}) {q} {p}")
                x = garde(x)
                if x is not None:
                    quantiles.append({"tail": q, "p": p, "x": x})
        cas.append({"lambda": lam, "quantiles": quantiles})
    return cas


def main():
    donnees = {
        "source": f"mpmath {mp.__version__} (50 chiffres) et SciPy {scipy.__version__}",
        "poisson": poisson(),
        "binomial": binomiale(),
        "student": student(),
        "chiSquared": khi_deux(),
        "normal": normale(),
        "exponential": exponentielle(),
    }
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps(donnees, ensure_ascii=False, indent=1) + "\n")
    print(f"{SORTIE} écrit ({donnees['source']})")
    print("Plus grands écarts avec SciPy :")
    for ecart, ou in sorted(ECARTS, reverse=True)[:8]:
        print(f"  {ecart:.2e}  {ou}")


if __name__ == "__main__":
    main()
