"""Briques communes aux scripts g1.py à g4.py (objectifs des fonctions affines, 3e).

Paquets validés : docs/archive/wip/objectifs-3e-fonctions-affines-progress.md. Briques de calcul des specs : lot de la notion de
fonction (base3.py), espaces insécables : lot des puissances.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-3e-fonctions'))

import base3 as _b  # noqa: E402
from base3 import case, choix, courbe, differents, err, lier, qcm, spec, var, variation  # noqa: E402,F401

AFFINES = 'Fonctions > Fonctions affines'
DROITE = AFFINES + ' > expression et droite'
COEF = AFFINES + ' > coefficient directeur et ordonnée à l\'origine'
DEFA = 'La fonction affine $f$ est définie par $f(x)=%s$.'
LIBRE = {'pattern': 'u'}
CF = '\\mathcal{C}_f'


def insecable(x):
    """Espace insécable devant « : », sinon il passe seul à la ligne sur téléphone."""
    if isinstance(x, str):
        return x.replace(' :', '\u00a0:')
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(v) for k, v in x.items()} if isinstance(x, dict) else x


def groupe(chemin, noeud):
    ecrire = _b.groupe(chemin, noeud, ('3',))

    def modele(nom, *args, **kw):
        ecrire(nom, *args, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: v if k in ('title', 'rangement') else insecable(v) for k, v in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


def expression(attendu, erreurs):
    """Case « f(x) = … » : aucune forme demandée, toute écriture juste est acceptée."""
    return case(attendu, erreurs, LIBRE)


def nombre(attendu, erreurs, decimal=False):
    return {**case(attendu, erreurs), **({'acceptDecimal': True} if decimal else {})}


def coches(enonce, options, justes, erreurs, variables, etapes, hint, conditions=None, melanger=True):
    """Cases à cocher ; `justes` : indices ; `erreurs` : {indice: (nom, message)}."""
    assert sorted([*justes, *erreurs]) == list(range(len(options)))
    return variation(enonce + '\n\n' + choix(options, plusieurs=True, melanger=melanger), variables,
                     [case(';'.join(map(str, justes)), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def droite(a, b, x='-6 ; 6', y='-6 ; 6', grille='1 ; 1', points='', description='Droite représentant f.'):
    return courbe(x, y, f'f(x) = {a}*x+({b})   bleu   nom={CF}' + (f'\npoints: {points}' if points else ''), description, grille)
