"""Briques communes aux scripts g1.py à g5.py (objectifs « équations et inéquations », 2de).

Paquets validés : docs/wip/objectifs-2de-equations-inequations-progress.md, étape 2. Même énoncé pour tous les cas d'un
objectif, un symbole ou un cas = une variation. Contrôle : objectifs-2de-calcul-algebrique/verifier.ts.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_second_degre_commun import case as _case  # noqa: E402
from objectifs_suites_commun import case, choix, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

_valeur0 = _suites._valeur
_suites._valeur = lambda expression, valeurs: _valeur0(expression.partition(';')[0], valeurs)  # `eval:i/10;d` : format ôté

N = ('2',)
DEG1 = 'Algèbre > Équations : premier degré'
AXB, AXCX = DEG1 + ' > ax + b = c', DEG1 + ' > ax + b = cx + d'
PRODUIT = 'Algèbre > Équations : produit et quotient > produit nul'
CARRE = 'Algèbre > Équations : produit et quotient > x² = a'
REGLES = 'Algèbre > Inégalités > règles de calcul'
INEQ = 'Algèbre > Inéquations : premier degré'
INEQ_B = INEQ + ' > ax + b < c'
LOGIQUE = 'Logique > Implication et équivalence'
RESOUS = 'Résous.'
VIDE, REELS = '\\varnothing', '\\mathbb{R}'
SI_VIDE = ' (Écris $\\varnothing$ s\'il n\'y a aucune solution.)'
SIGNES = ['< ', '\\leqslant ', '> ', '\\geqslant ']


def ev(expression, fmt=''):
    return '{{eval:%s%s}}' % (expression, ';' + fmt if fmt else '')


def ensemble(*valeurs):
    return '\\{ ' + ' ; '.join(valeurs) + ' \\}'


def ens(attendu, erreurs=None):
    """Case ensemble : `{a ; b}`, intervalle, ∅, ℝ."""
    return {**_case(attendu, erreurs), 'answerKind': 'intervalles'}


def resoudre(formule, attendu, erreurs, variables, etapes, hint, conditions=None, vide=False):
    """« formule, S = ? » ; `attendu` et la réponse d'une erreur : liste de solutions, ou ensemble déjà écrit."""
    def ecrire(r):
        return ensemble(*r) if isinstance(r, list) else r
    juste = ecrire(attendu)
    fin = '$S=%s$.' % juste
    return variation('$$%s$$\n\n$S=?$' % formule + (SI_VIDE if vide else ''), variables,
                     [ens(juste, [err(ecrire(r), n, m) for r, n, m in erreurs])], etapes + [fin], hint, conditions)


def cocher(enonce, justes, fausses, variables, etapes, hint, conditions=None):
    """`justes` : textes ; `fausses` : (texte, nom, message). Les options sont mélangées à l'écran."""
    j = len(justes)
    return variation(enonce + '\n\n' + choix(justes + [f[0] for f in fausses], plusieurs=True), variables,
                     [case(';'.join(str(i) for i in range(j)), [err(str(j + i), n, m) for i, (_, n, m) in enumerate(fausses)])],
                     etapes, hint, conditions)


def intervalle(s, borne, beau=False):
    """Solutions de `x s borne` (s : indice dans SIGNES)."""
    if beau:
        return ['\\left]-\\infty\\,;%s\\right[', '\\left]-\\infty\\,;%s\\right]', '\\left]%s\\,;+\\infty\\right[', '\\left[%s\\,;+\\infty\\right['][s] % borne
    return [']-\\infty;%s[', ']-\\infty;%s]', ']%s;+\\infty[', '[%s;+\\infty['][s] % borne


def retourne(s):
    return (s + 2) % 4


M_SENS = {False: 'Tu as changé le sens de l\'inégalité : on ne le change que si on multiplie ou divise par un nombre négatif.',
          True: 'Tu as divisé ou multiplié par un nombre négatif : le sens de l\'inégalité change.'}
M_CROCHET = 'Regarde si l\'inégalité est stricte ou large : la borne est-elle solution ?'


def inequation(gauche, s, droite, borne, negatif, par, variables, etapes, hint, autres=(), conditions=None, vide=False):
    """`gauche s droite` ; `negatif` : on divise par un nombre négatif, donc le sens change. `par` : « divise par $…$ ». `autres` : (borne fausse, nom, message)."""
    f = retourne(s) if negatif else s
    erreurs = [err(intervalle(retourne(f), borne), 'Sens de l\'inégalité', M_SENS[negatif]), err(intervalle(f ^ 1, borne), 'Crochet', M_CROCHET)]
    erreurs += [err(intervalle(f, b), n, m) for b, n, m in autres]
    fin = f'On {par}, {"négatif : le sens change" if negatif else "positif : le sens ne change pas"}. $x{SIGNES[f]}{borne}$.'
    return variation('$$%s%s%s$$\n\n$S=?$' % (gauche, SIGNES[s], droite) + (SI_VIDE if vide else ''), variables,
                     [ens(intervalle(f, borne), erreurs)], etapes + [fin, f'$S={intervalle(f, borne, True)}$.'], hint, conditions)
