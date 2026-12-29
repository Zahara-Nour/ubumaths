"""Briques communes aux scripts `objectifs-1spe-repere-<groupe>.py` (géométrie repérée, 1re spé).

Un point, un vecteur = (x, y) ; une droite = (a, b, c) pour ax + by + c = 0 ; un cercle = (centre, r²). Tout ce qui est
écrit (équations, réponses, corrections, erreurs prévues) est calculé à partir de ces nombres.
"""
from math import gcd

from objectifs_equations_commun import case_aff, lineaire, vect
from objectifs_espace_commun import COULEUR, F, fr, variation, vec
from objectifs_prodscal_commun import au_choix, carres, dot, moins, par, racine, reponse, vides
from objectifs_prodscal_commun import produits as _produits
from objectifs_suites_commun import case, choix, cocher, err, groupe

REP = 'Géométrie > Géométrie repérée'
NORMAL, PROJETE, CERCLE = REP + ' > vecteur normal et équation de droite', REP + ' > projeté orthogonal', REP + ' > équation de cercle'
REPERE = 'Dans un repère orthonormé, on considère '
U, N, D, C = '\\vec{u}', '\\vec{n}', '\\Delta', '\\mathcal{C}'
OPTIONS = {'constraints': {'products': 'off', 'spaces': 'off'}}


def plus(p, v, k=1):
    return tuple(F(a) + F(k) * F(b) for a, b in zip(p, v))


def couple(x):
    return f'({fr(x[0])}\\,;\\,{fr(x[1])})'


def pt(nom, x):
    return f'${nom}{couple(x)}$'


def col(x):
    return '\\begin{pmatrix}%s\\\\%s\\end{pmatrix}' % tuple(t if isinstance(t, str) else fr(t) for t in x)


def ve(nom, x):
    return f'${nom}{col(x)}$'


def produits(u, v):
    return _produits(u, v).replace('(-\\dfrac{1}{2})', '\\left(-\\dfrac{1}{2}\\right)')


def det(u, v):
    return F(u[0]) * v[1] - F(u[1]) * v[0]


def entiers(v):
    """Le même vecteur, à une constante près, en entiers."""
    m = 1
    for x in v:
        m = m * F(x).denominator // gcd(m, F(x).denominator)
    return tuple(int(F(x) * m) for x in v)


def tourne(v):
    """Un vecteur orthogonal : directeur ↔ normal."""
    return (-v[1], v[0])


def eq(d):
    c = F(d[2])
    return lineaire(d[:2], 'xy') + ('' if not c else ('-' if c < 0 else '+') + fr(abs(c))) + '=0'


def par_point(n, a):
    """La droite de vecteur normal n passant par a."""
    return (*n, -dot(n, a))


def valeur(d, m):
    return dot(d[:2], m) + d[2]


def remplace(d, m):
    """« 2×1-1×(-3)+4 » : les coordonnées de m dans le membre de gauche."""
    t = ''
    for k, x in zip(d[:2], m):
        k = F(k)
        if k:
            t += ('-' if k < 0 else '+' if t else '') + ((par(x) if t or k < 0 else fr(x)) if abs(k) == 1 else f'{fr(abs(k))}\\times{par(x)}')
    c = F(d[2])
    return t + ('' if not c else ('-' if c < 0 else '+') + fr(abs(c)))


def memes(p, q):
    return all(F(p[i]) * q[j] == F(p[j]) * q[i] for i in range(3) for j in range(3))


def case_droite(d, *erreurs):
    """Toute équation proportionnelle est acceptée ; `erreurs` : (droite, nom, message)."""
    es, vus = [], [d]
    for q, *m in erreurs:
        if any(q[:2]) and not any(memes(q, x) for x in vus):
            vus.append(q)
            es.append(err(eq(q), *m))
    return case(eq(d), es, answerKind='equation')


def case_normal(v, *erreurs):
    """Tout vecteur colinéaire non nul est accepté."""
    es = []
    for w, *m in erreurs:
        w = entiers(w)
        if any(w) and det(v, w) and vect(w) not in [e['answer'] for e in es]:
            es.append(err(vect(w), *m))
    return case(vect(entiers(v)), es, answerKind='vecteur', vectorMode='colineaire')


CONSTANTE = 'Remplace $x$ et $y$ par les coordonnées du point : le membre de gauche doit donner $0$.'
OUBLI = 'Vérifie que les coordonnées du point donnent bien $0$ : il manque la constante.'


def erreurs_constante(n, a):
    d = par_point(n, a)
    return [((*n, -d[2]), 'Signe de la constante', CONSTANTE), ((*n, 0), 'Constante oubliée', OUBLI)]


def fin(nom, n, a, lettre):
    """Les dernières lignes : forme de l'équation, constante, conclusion."""
    d = par_point(n, a)
    return [f'${nom}$ a donc une équation de la forme ${lineaire(n, "xy")}+c=0$.', f'${lettre}$ est sur ${nom}$ : ${remplace((*n, 0), a)}+c=0$, donc $c={fr(d[2])}$.',
            f'Une équation de ${nom}$ est ${COULEUR % eq(d)}$. Toute équation proportionnelle convient aussi.']


# Cercles

def aff(x, k=1, p='k'):
    """« 3-2k »."""
    x, k = F(x), F(k)
    if not k:
        return fr(x)
    m = ('' if abs(k) == 1 else fr(abs(k))) + p
    return (('-' if k < 0 else '') + m) if not x else fr(x) + ('-' if k < 0 else '+') + m


def carre(lettre, a):
    a = F(a)
    return f'{lettre}^2' if not a else f'({lettre}{"-" if a > 0 else "+"}{fr(abs(a))})^2'


def cercle(o, r2):
    return f'{carre("x", o[0])}+{carre("y", o[1])}={r2 if isinstance(r2, str) else fr(r2)}'


def developpe(o, r2):
    """(α, β, γ) de x² + y² + αx + βy + γ = 0."""
    return (-2 * F(o[0]), -2 * F(o[1]), dot(o, o) - F(r2))


def eq_dev(o, r2):
    t = 'x^2+y^2'
    for k, n in zip(developpe(o, r2), ('x', 'y', '')):
        if k:
            t += ('-' if k < 0 else '+') + (fr(abs(k)) if not n or abs(k) != 1 else '') + n
    return t + '=0'


def case_cercle(o, r2, *erreurs):
    """`erreurs` : (centre, r² ou texte, nom, message)."""
    es, vus = [], {cercle(o, r2)}
    for o2, r, *m in erreurs:
        t = cercle(o2, r)
        if t not in vus:
            vus.add(t)
            es.append(err(t, *m))
    return case(cercle(o, r2), es, answerKind='equation')


def tape(n):
    """√n simplifié, tapé."""
    return racine(n).replace('\\dfrac', '\\frac')


# Projeté orthogonal

def cas(h, n, t):
    """M = H − t n."""
    return tuple(map(int, plus(h, n, -t))), par_point(n, h)


def pas_projete(p, d, h=None):
    n = d[:2]
    k = -F(valeur(d, p)) / dot(n, n)
    h2 = plus(p, n, k)
    assert valeur(d, h2) == 0 and (h is None or h2 == tuple(map(F, h)))
    return [f'{ve(N, n)} est normal à $d$, donc ${vec("MH")}=k{N}$ : $H\\left({aff(p[0], n[0])}\\,;\\,{aff(p[1], n[1])}\\right)$.', f'$H$ est sur $d$ : on remplace dans l\'équation, et on obtient ${aff(valeur(d, p), dot(n, n)) if valeur(d, p) else fr(dot(n, n)) + "k"}=0$, donc $k={fr(k)}$.']
