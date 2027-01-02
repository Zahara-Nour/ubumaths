"""Briques communes aux scripts g1.py à g4.py (objectifs « Couper un solide : la sphère et les sections », 3e).

Paquets : docs/wip/objectifs-3e-espace-progress.md. Le calcul des tirages, des arrondis et des specs vient du lot de trigonométrie.
Aucune formule n'est suivie d'une ponctuation en fin de ligne : la phrase finit par un mot, ou la formule est seule sur sa ligne.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../objectifs-3e-trigonometrie'))

from commun import E, arrondi, bloc, case, conditions, err, groupe, puces, q, qcm, reponse, var, variation  # noqa: E402,F401
from commun import ecrire_modeles as _ecrire_modeles  # noqa: E402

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
    # Un plan qui contient l'axe passe par O et O' : le bord de la section barrerait les deux lettres
    lettres = [] if coupe == 'parallele 0' else ["sommets: O O'"]
    return solide(f'forme: cylindre {r} {h}', *lettres, f'section: {coupe}')


def pave(l, p, h, face, k):
    return solide(f'forme: pave {l} {p} {h}', 'sommets: A B C D E F G H', f'section: parallele {face} {k}')


def profil(R, d, texte, bas=False):
    """Coupe plane : cercle de centre O, corde à la distance d, triangle OHM rectangle en H."""
    y = E(f'round(100*(3.3+2.7*({d})/({R})))/100')
    demi = f'2.7*sqrt(({R})^2-({d})^2)/({R})'
    return bloc([f'O = point(5, 3.3, etiquette="{"haut" if bas else "bas"}")', f'H = point(5, {y}, etiquette="{"haut" if bas else "bas"}-gauche")', f'M = point({E(f"round(100*(5+{demi}))/100")}, {y}, etiquette="droite")',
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


def decimales(v):
    """Une variable non entière s'affiche en fraction (« 3/2 cm ») : on écrit sa valeur décimale partout dans les textes."""
    noms = []
    for x in v['variables']:
        e = x['expression']
        calcul = e.startswith('eval:')
        # Calculée à partir d'une décimale (« eval:2*r »), elle en est une aussi
        if (calcul and ('/' in e or any(re.search(rf'(?<![A-Za-z]){n}(?![A-Za-z])', e[5:]) for n in noms))) or re.search(r'\d\.\d', e):
            noms.append(x['name'])

    def f(t):
        for n in noms:
            t = t.replace('{{' + n + '}}', '{{eval:' + n + ';d}}')
        return t
    v['statement'], v['correction']['steps'] = f(v['statement']), [f(e) for e in v['correction']['steps']]


def ecrire_modeles(modele):
    suite = _ecrire_modeles(modele)

    def m(nom, titre, description, point, variations, *reste, **autres):
        for v in variations:
            decimales(v)
        return suite(nom, titre, description, point, variations, *reste, **autres)
    return m
