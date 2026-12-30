"""Briques communes aux scripts g1.py à g5.py (objectifs des fonctions de référence, 2de).

Paquets : docs/archive/wip/objectifs-2de-fonctions-de-reference-progress.md. Un signe ou un cas = une variation, plutôt que des
`{{if:}}` imbriqués. Les briques de courbes et d'ensembles viennent du chapitre « notion de fonction ».
"""
import importlib.util
import os

_chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-2de-fonctions', 'commun.py')
_spec = importlib.util.spec_from_file_location('commun_fonctions', _chemin)
_f = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_f)

SIGNES, VIDE, case, choix, courbe, deci, distinctes, ens = _f.SIGNES, _f.VIDE, _f.case, _f.choix, _f.courbe, _f.deci, _f.distinctes, _f.ens
ensemble, err, groupe, qcm, spec, var, variation = _f.ensemble, _f.err, _f.groupe, _f.qcm, _f.spec, _f.var, _f.variation

N = ('2',)
GEN = 'Fonctions > Généralités sur les fonctions'
CARRE, ABS, INV = 'Fonctions > Fonction carré', 'Fonctions > Fonction valeur absolue', 'Fonctions > Fonction inverse'
RAC, CUBE = 'Fonctions > Fonction racine carrée', 'Fonctions > Fonction cube'
ECRIS = '(Écris $\\varnothing$ s\'il n\'y a aucune solution.)'
AX = '\\lvert x\\rvert'
IX = '\\dfrac{1}{x}'
RX = '\\sqrt{x}'


def itv(a, b, g='[', d=']'):
    return f'\\left{g}{a}\\,;{b}\\right{d}'


# --- Équations et inéquations (g3 à g5) ---------------------------------------------------------------------------------
STRICT = 'L\'inégalité est stricte : on n\'accepte pas l\'égalité, les crochets sont ouverts.'
LARGE = 'L\'inégalité est large : on accepte l\'égalité, les crochets sont fermés.'
OO = '\\infty'


def ensd(attendu, erreurs=None):
    """Case ensemble dont les nombres peuvent s'écrire en décimal."""
    return {**ens(attendu, erreurs), 'acceptDecimal': True}


def equation(membres, variables, juste, erreurs, etapes, hint, conditions=None):
    """Consigne d'exercice « Résous. », la formule seule, puis `S=?`."""
    return variation(f'$${membres}$$\n\n{ECRIS}\n\n$S=?$', variables, [ensd(juste, erreurs)], etapes, hint, conditions)


def union(morceaux):
    """`morceaux` : (crochet, borne, borne, crochet) ; liste vide = aucune solution."""
    return '\\cup'.join(f'{g}{u};{v}{d}' for g, u, v, d in morceaux) or VIDE


PAS = {'x^2': '1 ; 2', 'sqrt(x)': '2 ; 1', 'x^3': '1 ; 10'}  # à un carreau par unité, la grille devient grise


def graphique(formule, x, y, droite, morceaux, description):
    """Courbe, droite y = k en pointillés, partie de la courbe et de l'axe qui convient en vert (`droite` : None = sans)."""
    vert = ''.join(f'\n{h}(x) = {formule} sur {g}{u} ; {v}{d}   vert\n{t}(x) = 0 sur {g}{u} ; {v}{d}   vert' for h, t, (g, u, v, d) in zip('hu', 'tv', morceaux))
    return courbe(x, y, f'f(x) = {formule}   bleu   nom=C_f' + (f'\ng(x) = {droite}   rouge   pointillé' if droite else '') + vert, description, PAS.get(formule, '1 ; 1'))
