"""Briques communes aux scripts g1.py à g4.py (objectifs « Couper un solide : la sphère et les sections », 3e).

Paquets : docs/wip/objectifs-3e-espace-progress.md. Le calcul des tirages, des arrondis et des specs vient du lot de trigonométrie.
Aucune formule n'est suivie d'une ponctuation en fin de ligne : la phrase finit par un mot, ou la formule est seule sur sa ligne.
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../objectifs-3e-trigonometrie'))

from commun import E, arrondi, bloc, case, conditions, ecrire_modeles, err, groupe, puces, q, qcm, reponse, var, variation  # noqa: E402,F401

G = ('3',)
PROP, SECT, VOL = 'Géométrie > Solides > propriétés', 'Géométrie > Solides > sections planes', 'Grandeurs et mesures > Volumes > boule'


def cm(x, unite='cm'):
    """Longueur écrite dans une phrase."""
    return f'${x}~\\unit{{{unite}}}$'


def trou(nom, unite='cm', environ=False):
    return f'{nom} ${chr(92) + "approx" if environ else "="} ?~\\unit{{{unite}}}$'


def solide(*lignes):
    return '```solide\n' + '\n'.join(lignes) + '\n```'


def boule(R, d):
    return solide(f'forme: boule {R}', 'sommets: O', f'section: {d}')


def cylindre(r, h, coupe):
    return solide(f'forme: cylindre {r} {h}', "sommets: O O'", f'section: {coupe}')


def pave(l, p, h, face, k):
    return solide(f'forme: pave {l} {p} {h}', 'sommets: A B C D E F G H', f'section: parallele {face} {k}')


def profil(R, d, texte):
    """Coupe plane : cercle de centre O, corde à la distance d, triangle OHM rectangle en H."""
    y = E(f'round(100*(3.3+2.7*({d})/({R})))/100')
    demi = f'2.7*sqrt(({R})^2-({d})^2)/({R})'
    return bloc(['O = point(5, 3.3, etiquette="bas")', f'H = point(5, {y}, etiquette="haut-gauche")', f'M = point({E(f"round(100*(5+{demi}))/100")}, {y}, etiquette="droite")',
                 f'N = point({E(f"round(100*(5-{demi}))/100")}, {y}, visible=faux)', 'cercle(O, 2.7)', 'segment(N, M)', 'segment(O, H)', 'segment(O, M)', 'angle(O, H, M, marque="carre")'], texte, '6.6')


def differents(x, *faux):
    """Réponse et erreurs deux à deux différentes, pour des valeurs exactes."""
    tout = [x, *faux]
    return [f'abs(({u})-({v})) > 0.04' for i, u in enumerate(tout) for v in tout[i + 1:]]


def exacte(x, erreurs, fmt='d'):
    """Case à valeur exacte ; `erreurs` : (valeur, nom, message)."""
    return case(E(x, fmt), [err(E(e, fmt), n, m) for e, n, m in erreurs])


def en_pi(x, erreurs):
    """Réponse de la forme nombre × π, en valeur exacte."""
    return case(E(x, '') + '\\pi', [err(E(e, '') + '\\pi', n, m) for e, n, m in erreurs])


# Triangles rectangles à côtés entiers : R hypoténuse, d et c les deux autres côtés
TRIPLET = [var('R', '5|10|13|15|17|20'), var('d', '3|4|5|6|8|9|12|15|16')]
T_COND = ['d < R', 'abs(sqrt(abs(R^2-d^2))-round(sqrt(abs(R^2-d^2)))) < 0.0001']
C = var('c', 'eval:round(sqrt(abs(R^2-d^2)))')
