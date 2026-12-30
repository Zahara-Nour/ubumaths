"""Briques communes aux scripts g1.py à g6.py (objectifs des vecteurs, 2de).

Paquets : docs/wip/objectifs-2de-vecteurs-progress.md. Un cas = une variation, plutôt que des `{{if:}}` imbriqués.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_second_degre_commun import IMPOSSIBLE, case as cas_impossible  # noqa: E402,F401
from objectifs_suites_commun import case, choix, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

# Le bouton « impossible » envoie une marque réservée, pas le mot
_rendre = _suites.rendre
_suites.rendre = lambda g, valeurs: IMPOSSIBLE if g == 'impossible' else _rendre(g, valeurs)

N = ('2',)
VEC = 'Géométrie > Vecteurs'
EGAL = VEC + ' > égalité de vecteurs'
SOMME = VEC + ' > somme et relation de Chasles'
PRODUIT = VEC + ' > produit par un réel'
COLIN = VEC + ' > colinéarité'
COMBI = VEC + ' > combinaison linéaire'
COORD = VEC + ' > coordonnées'


def v(nom):
    """`AB` → flèche longue ; `u` → flèche courte."""
    return f'\\vec{{{nom}}}' if len(nom) == 1 else f'\\overrightarrow{{{nom}}}'


def figure(fenetre, corps, description, grille=True):
    return (f'```figure\nfenetre: {fenetre}\naxes: non\n' + ('grille: 1\n' if grille else '')
            + f'taille: moyenne\ndescription: {description}\n---\n{corps}\n```')


def fleche(dx, dy, ox, oy, nom, style=''):
    """Flèche (dx ; dy) partant de (ox ; oy), son nom à gauche du sens de la flèche."""
    n = f'sqrt(({dx})^2+({dy})^2)'
    return (f'vecteur({{{{eval:{dx}}}}}, {{{{eval:{dy}}}}}, ancre=({{{{eval:{ox}}}}}, {{{{eval:{oy}}}}}){style})\n'
            f'texte({{{{eval:round(100*(({ox})+({dx})/2-0.6*({dy})/{n}))/100;d}}}}, '
            f'{{{{eval:round(100*(({oy})+({dy})/2+0.6*({dx})/{n}))/100;d}}}}, "{nom}⃗")')


def centree(dx, dy, cx, cy, nom):
    """Flèche dont le milieu est près de (cx ; cy), origine sur un nœud."""
    return fleche(dx, dy, f'{cx}-floor(({dx})/2)', f'{cy}-floor(({dy})/2)', nom)


def repere(points, geste, description, vecteurs=None):
    return ('```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\npoints: ' + ', '.join(points) + '\n'
            + (f'vecteurs: {vecteurs}\n' if vecteurs else '') + geste
            + f'\ntaille: moyenne\ndescription: {description}\n```')


def pt(nom, x, y):
    return f'{nom}({{{{eval:{x}}}}} ; {{{{eval:{y}}}}})'


def dedans(*expressions, borne=5):
    return [f'abs({e}) <= {borne}' for e in expressions]


def cocher(enonce, options, justes, erreurs, variables, etapes, hint, conditions=None, melanger=True):
    """Plusieurs bonnes réponses, dans n'importe quel ordre ; `erreurs` : {indice: (nom, message)}."""
    assert set(justes) | set(erreurs) == set(range(len(options)))
    return variation(enonce + '\n\n' + choix(options, plusieurs=True, melanger=melanger), variables,
                     [case(';'.join(map(str, justes)), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def nombre(attendu, erreurs):
    """Coefficient à trouver : 0,5 vaut 1/2 (le décimal exact est accepté)."""
    return case(attendu, erreurs, acceptDecimal=True)


def alphabet(*jeux):
    """`L('AB')` : les lettres de `jeux[0]`, remplacées selon la variable j par celles des autres jeux ; `V('AB')` : le vecteur."""
    def L(mot):
        return ''.join(''.join(f'{{{{if:j=={i}|{jeu[jeux[0].index(c)]}|}}}}' for i, jeu in enumerate(jeux)) for c in mot)
    return L, lambda mot: f'\\overrightarrow{{ {L(mot)} }}', var('j', f'0..{len(jeux) - 1}')


NORME = VEC + ' > norme'
DISTANCE = 'Géométrie > Géométrie repérée > milieu et distance'
REPERE = 'Dans un repère $(O\\,;\\vec{i},\\vec{j})$, on considère '
ORTHO = 'Dans un repère orthonormé $(O\\,;\\vec{i},\\vec{j})$, on considère '


def E(x, fmt=''):
    return f'{{{{eval:{x}{";" + fmt if fmt else ""}}}}}'


def col(x, y):
    return f'\\begin{{pmatrix}}{x}\\\\{y}\\end{{pmatrix}}'


def point(nom, x, y):
    return f'{nom}({x}\\,;\\,{y})'


def couple(x, y, erreurs):
    """Deux cases (abscisse, ordonnée) ; `erreurs` : [(abscisse, ordonnée, nom, message)]. Rend (cases, conditions).

    Une erreur `None` sur une coordonnée n'y est pas prévue. Les conditions gardent chaque erreur différente de la réponse et des autres.
    """
    cases, conditions = [], []
    for i, bon in enumerate((x, y)):
        prevues = [(e[i], e[2], e[3]) for e in erreurs if e[i] is not None]
        cases.append(nombre(E(bon), [err(E(a), n, m) for a, n, m in prevues]))
        conditions += distinctes(bon, *[p[0] for p in prevues])
    return cases, conditions
