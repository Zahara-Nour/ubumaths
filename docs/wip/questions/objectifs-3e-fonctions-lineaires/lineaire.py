"""Briques communes aux scripts g1.py à g4.py (objectifs des fonctions linéaires, 3e).

Paquets validés : docs/archive/wip/objectifs-3e-fonctions-lineaires-progress.md, étape 2. Reprend les briques de la notion de fonction.
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', 'objectifs-3e-fonctions'))

import base3 as _b  # noqa: E402
from base3 import case, choix, courbe, differents, err, spec, tableau, var, variation  # noqa: E402,F401

LIN = 'Fonctions > Fonctions affines > fonction linéaire'
EVO = 'Proportionnalité > Évolutions > variations en pourcentage'
CAR = 'Proportionnalité > Situations de proportionnalité > caractérisation'
DEF = 'La fonction $f$ est définie par $f(x)=%s$.'
LINEAIRE = 'La fonction $f$ est linéaire et $f(%s)=%s$.'
LIBRE = {'pattern': 'u'}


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


def frac(p='{{p}}', q='{{q}}'):
    """Fraction d'énoncé ; les accolades doubles sont écartées de celles de `\\dfrac`."""
    return '\\dfrac{ %s }{ %s }' % (p, q)


def expression(attendu, erreurs):
    """Expression en x : toute écriture égale est juste (fraction ou décimal, x + 0,15x)."""
    return case(attendu, erreurs, LIBRE)


def nombre(attendu, erreurs):
    """Nombre sans forme demandée : le décimal exact vaut la fraction."""
    return case(attendu, erreurs, acceptDecimal=True)


def cocher(enonce, options, justes, erreurs, variables, etapes, hint, conditions=None, melanger=True):
    """Choix à plusieurs réponses ; `justes` : indices ; `erreurs` : {indice: (nom, message)}."""
    assert set(justes) | set(erreurs) == set(range(len(options)))
    return variation(enonce + '\n\n' + choix(options, plusieurs=True, melanger=melanger), variables,
                     [case(';'.join(map(str, justes)), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)
