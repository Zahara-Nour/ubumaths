"""Briques communes aux scripts g1.py à g5.py (objectifs de « Équations et inéquations », 3e).

Paquets validés : docs/archive/wip/objectifs-3e-equations-progress.md, étape 2. À lancer depuis la racine du dépôt.
"""
import importlib.util
import os

ICI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('commun3racine', os.path.join(ICI, '..', 'objectifs-3e-racine-carree', 'commun.py'))
r3 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(r3)
case, cocher, distinctes, err, ev, groupe, qcm, spec, var, variation, ALGO = (
    r3.case, r3.cocher, r3.distinctes, r3.err, r3.ev, r3.groupe, r3.qcm, r3.spec, r3.var, r3.variation, r3.ALGO)

PREMIER = 'Algèbre > Équations : premier degré'
AXB, CXD = PREMIER + ' > ax + b = c', PREMIER + ' > ax + b = cx + d'
PRODUIT = 'Algèbre > Équations : produit et quotient > produit nul'
INEQ = 'Algèbre > Inéquations : premier degré > ax + b < c'
CONDITION = 'Algorithmique > Variables et instructions > instructions conditionnelles'
RESOUS = 'Résous.'


def selon(variable, *valeurs):
    """Texte choisi par la valeur 0, 1, 2… d'une variable."""
    if len(valeurs) == 1:
        return valeurs[0]
    return '{{if:%s==%d|%s|%s}}' % (variable, len(valeurs) - 2, valeurs[-2], valeurs[-1]) if len(valeurs) == 2 else _selon(variable, valeurs, 0)


def _selon(variable, valeurs, i):
    return valeurs[i] if i == len(valeurs) - 1 else '{{if:%s==%d|%s|%s}}' % (variable, i, valeurs[i], _selon(variable, valeurs, i + 1))


PP, PPE, PG, PGE = '<', '\\leqslant ', '>', '\\geqslant '
MEME, CONTRAIRE = selon('s', PP, PPE, PG, PGE), selon('s', PG, PGE, PP, PPE)
# Stricte et large échangées, sens gardé, puis sens changé.
MEME_BORD, CONTRAIRE_BORD = selon('s', PPE, PP, PGE, PG), selon('s', PGE, PG, PPE, PP)
STRICTE = ('Stricte et large confondues', 'Relis le symbole de l\'inéquation : la borne est-elle une solution ?')


def ensemble(*xs):
    return '\\{ %s \\}' % ' ; '.join(xs) if xs else '\\varnothing'


def solutions(enonce, variables, attendu, erreurs, etapes, hint, conditions=None):
    """Case « S = ? » ; `erreurs` : (ensemble, nom, message)."""
    return variation(enonce, variables, [case(attendu, [err(*e) for e in erreurs], answerKind='intervalles')], etapes, hint, conditions)
