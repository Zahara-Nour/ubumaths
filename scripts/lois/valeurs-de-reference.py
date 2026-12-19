"""Valeurs de référence des lois (chantier lois-post-bac, PR L1a).

Nos tests comparent `src/lib/statistics/` à ces valeurs, écart relatif toléré
1e-10. Ni SciPy ni mpmath ne sont des dépendances du projet : ils vivent dans
un venv à part, hors du dépôt, et ne servent qu'à produire le fichier.

    python3 -m venv ~/.venvs/scipy && ~/.venvs/scipy/bin/pip install scipy mpmath
    ~/.venvs/scipy/bin/python -I scripts/lois/valeurs-de-reference.py [lois…]

Sans argument, toutes les lois ; avec des noms (`fisher gamma beta`), celles-là
seules : les autres sont reprises telles quelles du fichier.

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
import sys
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


# --- Lot 4 : Fisher, gamma, bêta, hypergéométrique (PR L4a) -------------------
#
# Grands paramètres ENTIERS seulement (mpmath trop lent sur les fonctions
# incomplètes au-delà de PETITS_PARAMETRES) : sommes directes, par
#   Γ(k ; λ), k entier : P(G ⩽ x) = P(Y ⩾ k), Y ~ P(λx) ;
#   Bêta(a ; b), a et b entiers : I_x(a, b) = P(Y ⩾ a), Y ~ B(a + b − 1 ; x) ;
#   F(d₁ ; d₂), d₁ et d₂ pairs : la bêta de la cote d₁x/d₂.


def beta_queues_mp(x, a, b, petit, y=None):
    """
    P(Y ⩽ x) et P(Y > x) pour Y ~ Bêta(a ; b), x mpf ; y = 1 − x donné à part
    quand x est trop proche de 1 pour l'écrire (Fisher, x immense).
    """
    if y is None:
        y = 1 - x
    if x <= 0:
        return (mp.mpf(0), mp.mpf(1))
    if y <= 0:
        return (mp.mpf(1), mp.mpf(0))
    if petit:
        # La queue du côté de x directement, toujours depuis 0 : betainc(x, 1)
        # est une DIFFÉRENCE chez mpmath, fausse (voire négative) quand elle est
        # petite ; P(Y > x) = I_(1 − x)(b, a), 1 − x exact en mpf. L'autre queue
        # en complément : 50 chiffres, rien de perdu à 1e-10
        if x < a / (a + b):
            bas = mp.betainc(a, b, 0, x, regularized=True)
            return (bas, 1 - bas)
        haut = mp.betainc(b, a, 0, y, regularized=True)
        return (1 - haut, haut)
    assert a == int(a) and b == int(b)
    # Y ⩽ x ⟺ au moins a succès sur a + b − 1 ⟺ au plus b − 1 échecs, de probabilité y
    bas_y, haut_y = binomiale_queues_mp(int(b) - 1, int(a + b) - 1, y)
    return (bas_y, haut_y)


def log_beta(a, b):
    return mp.loggamma(a) + mp.loggamma(b) - mp.loggamma(a + b)


def fisher():
    cas = []
    for d1, d2 in [(1, 1), (1, 10), (2, 10), (3, 20), (5, 2), (0.5, 3), (12.4, 7.5), (100, 1000), (20_000, 20_000), (2_000_000, 2_000_000)]:
        m1, m2 = mp.mpf(d1), mp.mpf(d2)
        a, b = m1 / 2, m2 / 2
        petit = max(d1, d2) / 2 <= PETITS_PARAMETRES

        def densite(x, m1=m1, m2=m2, a=a, b=b):
            return mp.exp(
                a * mp.log(m1) + b * mp.log(m2) + (a - 1) * mp.log(x) - (a + b) * mp.log(m1 * x + m2) - log_beta(a, b)
            )

        def queues_mp(x, m1=m1, m2=m2, a=a, b=b, petit=petit):
            if x <= 0:
                return (mp.mpf(0), mp.mpf(1))
            return beta_queues_mp(m1 * x / (m1 * x + m2), a, b, petit, y=m2 / (m1 * x + m2))

        ecart = math.sqrt(2 / d1 + 2 / d2)
        xs = sorted({x for x in [1e-10, 0.01, 0.5, 1, 2, 3.1, 10, 100, 1e10, 1 - 5 * ecart, 1 - ecart, 1 + ecart, 1 + 5 * ecart] if x > 0})
        points, quantiles = continue_(f"F({d1} ; {d2})", stats.f(d1, d2), densite, queues_mp, xs, True, petit)
        cas.append({"d1": d1, "d2": d2, "points": points, "quantiles": quantiles})
    return cas


def gamma():
    cas = []
    for k, lam in [(0.5, 1), (1, 3), (2, 3), (4.5, 0.01), (10, 1000), (100, 2), (10_000, 1), (1_000_000, 0.5)]:
        m_k, m_lam = mp.mpf(k), mp.mpf(lam)
        petit = k <= PETITS_PARAMETRES

        def densite(x, m_k=m_k, m_lam=m_lam):
            return mp.exp(m_k * mp.log(m_lam) + (m_k - 1) * mp.log(x) - m_lam * x - mp.loggamma(m_k))

        def queues_mp(x, m_k=m_k, m_lam=m_lam, k=k, petit=petit):
            if x <= 0:
                return (mp.mpf(0), mp.mpf(1))
            if petit:
                return (
                    mp.gammainc(m_k, 0, m_lam * x, regularized=True),
                    mp.gammainc(m_k, m_lam * x, mp.inf, regularized=True),
                )
            assert k == int(k)
            bas_y, haut_y = poisson_queues_mp(int(k) - 1, m_lam * x)
            return (haut_y, bas_y)

        moyenne = k / lam
        ecart = math.sqrt(k) / lam
        xs = sorted(
            {
                x
                for x in [moyenne * 1e-10, moyenne * 0.01, moyenne * 0.5, moyenne, moyenne - 5 * ecart, moyenne - ecart, moyenne + ecart, moyenne + 5 * ecart, moyenne + 20 * ecart, 10 * moyenne]
                if x > 0
            }
        )
        points, quantiles = continue_(f"Γ({k} ; {lam})", stats.gamma(k, scale=1 / lam), densite, queues_mp, xs, True, petit)
        cas.append({"k": k, "lambda": lam, "points": points, "quantiles": quantiles})
    return cas


def beta():
    cas = []
    for a, b in [(0.5, 0.5), (1, 1), (2, 5), (0.3, 4), (5, 0.2), (30, 70), (10_000, 20_000), (1_000_000, 1_000_000)]:
        m_a, m_b = mp.mpf(a), mp.mpf(b)
        petit = max(a, b) <= PETITS_PARAMETRES

        def densite(x, m_a=m_a, m_b=m_b):
            return mp.exp((m_a - 1) * mp.log(x) + (m_b - 1) * mp.log(1 - x) - log_beta(m_a, m_b))

        def queues_mp(x, m_a=m_a, m_b=m_b, petit=petit):
            return beta_queues_mp(x, m_a, m_b, petit)

        moyenne = a / (a + b)
        ecart = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
        xs = sorted(
            {
                x
                for x in [1e-10, 0.01, 0.1, 0.5, 0.9, 0.99, 1 - 1e-10, moyenne - 5 * ecart, moyenne - ecart, moyenne, moyenne + ecart, moyenne + 5 * ecart]
                if 0 < x < 1
            }
        )
        points, quantiles = continue_(f"Bêta({a} ; {b})", stats.beta(a, b), densite, queues_mp, xs, True, petit)
        cas.append({"a": a, "b": b, "points": points, "quantiles": quantiles})
    return cas


def hypergeometrique():
    """Valeurs EXACTES (fractions de Python), numérateur et dénominateur réduits en chaînes."""
    from fractions import Fraction

    def chaine(f):
        return {"num": str(f.numerator), "den": str(f.denominator)}

    cas = []
    for n_pop, k_succes, n_tirages in [(32, 4, 5), (10, 8, 5), (52, 13, 5), (1, 1, 1), (20, 7, 0), (50, 50, 7), (1000, 0, 10), (1000, 300, 200), (1000, 500, 1000)]:
        bas = max(0, n_tirages - (n_pop - k_succes))
        haut = min(n_tirages, k_succes)
        total = math.comb(n_pop, n_tirages)
        masses = {k: Fraction(math.comb(k_succes, k) * math.comb(n_pop - k_succes, n_tirages - k), total) for k in range(bas, haut + 1)}
        assert sum(masses.values()) == 1
        esperance = sum(k * m for k, m in masses.items())
        variance = sum(k * k * m for k, m in masses.items()) - esperance**2
        loi = stats.hypergeom(n_pop, k_succes, n_tirages)
        ks = sorted({bas, haut, (bas + haut) // 2, bas + 1, haut - 1} & set(masses))
        for k in ks:
            compare(mp.mpf(masses[k].numerator) / masses[k].denominator, loi.pmf(k), f"H({n_pop} ; {k_succes} ; {n_tirages}) masse en {k}")
        cas.append(
            {
                "N": n_pop,
                "K": k_succes,
                "n": n_tirages,
                "lowest": bas,
                "highest": haut,
                "masses": [{"k": k, **chaine(masses[k])} for k in ks],
                "expectation": chaine(esperance),
                "variance": chaine(variance),
            }
        )
    return cas


LOIS = {
    "poisson": poisson,
    "binomial": binomiale,
    "student": student,
    "chiSquared": khi_deux,
    "normal": normale,
    "exponential": exponentielle,
    "fisher": fisher,
    "gamma": gamma,
    "beta": beta,
    "hypergeometric": hypergeometrique,
}


def main():
    """Sans argument : toutes les lois. Avec des noms (`fisher gamma`) : celles-là
    seules, les autres reprises du fichier existant."""
    choisies = sys.argv[1:] or list(LOIS)
    inconnues = [nom for nom in choisies if nom not in LOIS]
    if inconnues:
        sys.exit(f"Lois inconnues : {inconnues} ; connues : {list(LOIS)}")
    anciennes = json.loads(SORTIE.read_text()) if SORTIE.exists() else {}
    donnees = {"source": f"mpmath {mp.__version__} (50 chiffres) et SciPy {scipy.__version__}"}
    for nom, calcul in LOIS.items():
        if nom in choisies:
            donnees[nom] = calcul()
        elif nom in anciennes:
            donnees[nom] = anciennes[nom]
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps(donnees, ensure_ascii=False, indent=1) + "\n")
    print(f"{SORTIE} écrit ({donnees['source']})")
    print("Plus grands écarts avec SciPy :")
    for ecart, ou in sorted(ECARTS, reverse=True)[:8]:
        print(f"  {ecart:.2e}  {ou}")


if __name__ == "__main__":
    main()
