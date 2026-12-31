"""Briques communes aux scripts g1.py à g4.py (objectifs du théorème de Thalès, 3e).

Paquets : docs/archive/wip/objectifs-3e-thales-progress.md. Un cas = une variation, avec ses lettres et sa figure écrites en clair.
Lettres d'une figure : (sommet commun, B, C, M, N), M sur (AB) et N sur (AC).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('3',)
LONG = 'Géométrie > Théorème de Thalès > calcul de longueurs'
RECI = 'Géométrie > Théorème de Thalès > réciproque'
L1, L2, L3, L4 = tuple('ABCMN'), tuple('RSTUV'), tuple('OKLFG'), tuple('DACHJ')

# Positions du sommet commun, de B et de C : quatre orientations par configuration
EMB = [((1, 1), (9, 1.6), (6.2, 5.6)), ((1, 5.6), (9, 5), (6.2, 1)), ((5, 5.8), (1.2, 1), (8.8, 1.6)), ((9, 1.2), (1, 1.6), (3.6, 5.8))]
PAP = [((5, 3.3), (9.2, 1.2), (8.4, 5.8)), ((5, 3.3), (1.4, 1), (2, 5.4)), ((5, 3.4), (2.2, 0.8), (7.4, 1)), ((5, 3.2), (3, 5.8), (7.6, 5.6))]


def E(x, fmt=''):
    return f'{{{{eval:{x}{";" + fmt if fmt else ""}}}}}'


def _cote(x, y):
    """Place d'une étiquette du côté du vecteur (x ; y)."""
    n = math.hypot(x, y) or 1
    v = 'haut' if y / n > 0.38 else 'bas' if y / n < -0.38 else ''
    h = 'droite' if x / n > 0.38 else 'gauche' if x / n < -0.38 else ''
    return '-'.join(t for t in (v, h) if t)


def figure(noms, positions, k='0.6', papillon=False, description=None, plus=(), kn=None):
    """Triangles emboîtés ou papillon ; `k` : AM/AB (et AN/AC, sauf si `kn` le donne), nombre ou expression entre accolades de gabarit."""
    a, b, c, m, n = noms
    A, B, C = positions
    s = '-' if papillon else '+'
    G3 = [(A[i] + B[i] + C[i]) / 3 for i in (0, 1)]
    if papillon:
        ub = [(B[i] - A[i]) / math.dist(A, B) for i in (0, 1)]
        uc = [(C[i] - A[i]) / math.dist(A, C) for i in (0, 1)]
        bis = [ub[0] + uc[0], ub[1] + uc[1]]
        places = {a: _cote(-bis[1], bis[0]) if abs(bis[0]) > abs(bis[1]) else 'droite',
                  b: _cote(*ub), c: _cote(*uc), m: _cote(-ub[0], -ub[1]), n: _cote(-uc[0], -uc[1])}
        texte = f'Papillon : droites ({b}{m}) et ({c}{n}) sécantes en {a}, segments [{b}{c}] et [{m}{n}].'
    else:
        def dehors(P):
            milieu = [(A[i] + P[i]) / 2 - G3[i] for i in (0, 1)]
            d = [P[1] - A[1], A[0] - P[0]]
            return _cote(*(d if d[0] * milieu[0] + d[1] * milieu[1] > 0 else [-d[0], -d[1]]))
        places = {a: _cote(A[0] - G3[0], A[1] - G3[1]), b: _cote(B[0] - G3[0], B[1] - G3[1]), c: _cote(C[0] - G3[0], C[1] - G3[1]),
                  m: dehors(B), n: dehors(C)}
        texte = f'Triangle {a}{b}{c}, {m} sur [{a}{b}], {n} sur [{a}{c}], segment [{m}{n}].'
    lignes = [f'{p} = point({x}, {y}, etiquette="{places[p]}")' for p, (x, y) in ((a, A), (b, B), (c, C))]
    for p, (x, y), r in ((m, B, k), (n, C, kn or k)):
        lignes.append(f'{p} = point({A[0]} {s} ({r})*({round(x - A[0], 3)}), {A[1]} {s} ({r})*({round(y - A[1], 3)}), etiquette="{places[p]}")')
    lignes += [f'segment({b}, {m})', f'segment({c}, {n})'] if papillon else [f'segment({a}, {b})', f'segment({a}, {c})']
    lignes += [f'segment({b}, {c})', f'segment({m}, {n})', *plus]
    return f'```figure\nfenetre: 0 ; 10 ; 0 ; 6.6\ndescription: {description or texte}\n---\n' + '\n'.join(lignes) + '\n```'


def situation(noms, papillon=False):
    """Finit par un mot : un point collé à une formule passe seul à la ligne sur téléphone (V443)."""
    a, b, c, m, n = noms
    if papillon:
        return f'Les droites $({b}{m})$ et $({c}{n})$ ont le point ${a}$ en commun.'
    return f'Les points ${m}$ et ${n}$ sont sur les segments $[{a}{b}]$ et $[{a}{c}]$ tracés ci-dessous.'


def paralleles(noms):
    _, b, c, m, n = noms
    return f'Les droites $({m}{n})$ et $({b}{c})$ sont parallèles.'


def q(haut, bas):
    return f'\\dfrac{{{haut}}}{{{bas}}}'


def vert(x):
    return f'\\textcolor{{{{{{color:primary.2}}}}}}{{{x}}}'


def cm(nom, valeur, unite='cm'):
    return f'${nom}={valeur}~\\unit{{{unite}}}$'


def donnees(*l, unite='cm'):
    """Longueurs par deux, en liste : une virgule collée à une formule passe seule à la ligne sur téléphone (V443)."""
    return 'On connaît ces longueurs :\n\n' + '\n'.join('- ' + ' et '.join(cm(*x, unite) for x in l[i:i + 2]) for i in range(0, len(l), 2))
