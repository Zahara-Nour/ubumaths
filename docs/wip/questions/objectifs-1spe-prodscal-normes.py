"""Écrit les 8 modèles neufs des objectifs « Règles de calcul et normes » (7 à 9), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-normes.py scripts/questions/1spe-objectifs-produit-scalaire-normes
"""
import sys

import objectifs_1spe_prodscal_commun as commun
from objectifs_1spe_prodscal_commun import (ANGLES, COULEUR, PROPRIETES, U, V, case, distinctes, e, err, figure, groupe, ps, reprendre, var, variation, vec, vides)

modele = groupe(sys.argv[1], PROPRIETES)
noms = {**vars(commun)}
(H3, PQ3, NM, CN, fois, tete, suite, lineaire, double, norme4, TRI, CTRI, normes5, triangle5) = reprendre(
    'objectifs-tspe-prodscal-calculer.py',
    ['H3', 'PQ3', 'NM', 'CN', 'fois', 'tete', 'suite', 'lineaire', 'double', 'norme4', 'TRI', 'CTRI', 'normes5', 'triangle5'], noms)

# --- Objectif 7 : avec les règles de calcul ------------------------------------------------------------------------------
T7 = 'Calculer un produit scalaire dans le plan avec les règles de calcul : cas %d'
W = commun.W
V7A = [lineaire(U, f'\\left({{{{a}}}}{V}+{{{{b}}}}{W}\\right)', 'a*p+b*q', 'a*p+q', 'a*p-b*q', '{{a}}\\times{{p;()}}+{{b}}\\times{{q;()}}'),
       lineaire(U, f'\\left({{{{a}}}}{V}-{{{{b}}}}{W}\\right)', 'a*p-b*q', 'a*p-q', 'a*p+b*q', '{{a}}\\times{{p;()}}-{{b}}\\times{{q;()}}'),
       lineaire(f'\\left({V}-{{{{b}}}}{W}\\right)', f'\\left({{{{a}}}}{U}\\right)', 'a*p-a*b*q', 'a*p-b*q', 'a*p+a*b*q', '{{a}}\\times{{p;()}}-{{b}}\\times{{a}}\\times{{q;()}}', True)]
J7 = [{'p': '3', 'q': '-5', 'a': '2', 'b': '3'}, {'p': '-4', 'q': '7', 'a': '5', 'b': '2'}]
modele('O7a-combinaison', T7 % 1, 'Produit d\'un vecteur par une combinaison de deux vecteurs.', '1SPE-312', V7A, [J7] * 3, delay=75)
V7B = [double(f'{{{{a}}}}{U}+{V}', f'{U}-{{{{a}}}}{V}', 'a', '1-a*a', '-a'), double(f'{{{{a}}}}{U}+{V}', f'{U}+{V}', 'a', 'a+1', '1'),
       double(f'{U}-{{{{a}}}}{V}', f'{U}+{V}', '1', '1-a', '-a'), double(f'{{{{a}}}}{U}-{V}', f'{U}-{V}', 'a', '-a-1', '1')]
J7B = [{'n': '3', 'm': '2', 'p': '-4', 'a': '2'}, {'n': '4', 'm': '5', 'p': '7', 'a': '3'}]
modele('O7b-double-produit', T7 % 2, 'Produit de deux combinaisons, avec des normes à élever au carré.', '1SPE-312', V7B, [J7B] * 4, level=2, delay=120)

H7 = 'Avec la relation de Chasles, fais apparaître des vecteurs dont on connaît le produit scalaire.'
TRIANGLE = {'A': (0, 0), 'B': (5, 0), 'C': (1.8, 3.2)}
PARA = {'A': (0, 0), 'B': (5, 0), 'C': (6.3, 2.8), 'D': (1.3, 2.8)}


def chasles(points, traits, donnees, dessin, pq, rs, juste, erreurs, etapes, variables, conditions):
    fig = figure(points, traits, dessin, centre=(2.3, 1.2) if 'D' not in points else (3.15, 1.4))
    return variation(f'{donnees}\n\n{fig}\n\n${ps(pq, rs)}=?$', variables, [case(e(juste), [err(e(x), n, m) for x, n, m in erreurs])],
                     [*etapes, f'${ps(pq, rs)}={COULEUR % e(juste)}$.'], H7, [*conditions, *distinctes(juste, *(x for x, _, _ in erreurs))])


ABP = [var('a', '4..8'), var('p', '3..20')]
P_AC = f'$ABC$ est un triangle tel que $AB={{{{a}}}}$ et ${ps("AB", "AC")}={{{{p}}}}$.'
P_AD = f'$ABCD$ est un parallélogramme tel que $AB={{{{a}}}}$ et ${ps("AB", "AD")}={{{{p}}}}$.'
SIGNE = lambda x: (x, 'Signe', 'Vérifie les signes dans la relation de Chasles.')
CARRE = lambda x: (x, 'Carré oublié', f'Le produit scalaire d\'un vecteur par lui-même est le carré de sa norme.')
T_ABC, T_ABCD = 'polygone(A, B, C)', 'polygone(A, B, C, D)'
MIL = {**TRIANGLE, 'I': (3.4, 1.6)}
V7C = [
    chasles(TRIANGLE, [T_ABC], P_AC, 'Triangle ABC.', 'AB', 'BC', 'p-a^2', [SIGNE('a^2-p'), CARRE('p-a')],
            [f'${vec("BC")}={vec("BA")}+{vec("AC")}=-{vec("AB")}+{vec("AC")}$.', f'${ps("AB", "BC")}=-AB^2+{ps("AB", "AC")}=-{{{{a}}}}^2+{{{{p}}}}$.'], ABP, []),
    chasles(TRIANGLE, [T_ABC], P_AC, 'Triangle ABC.', 'BA', 'BC', 'a^2-p', [SIGNE('p-a^2'), CARRE('a-p')],
            [f'${vec("BC")}={vec("BA")}+{vec("AC")}$.', f'${ps("BA", "BC")}=BA^2+{ps("BA", "AC")}={{{{a}}}}^2-{{{{p}}}}$, car ${vec("BA")}=-{vec("AB")}$.'], ABP, []),
    chasles(MIL, [T_ABC, 'segment(A, I)', 'marque_segment(B, I, traits=2)', 'marque_segment(I, C, traits=2)'], P_AC[:-1] + ', et $I$ est le milieu de $[BC]$.', 'Triangle ABC ; I est le milieu du côté BC.', 'AB', 'AI', '(a^2+p)/2',
            [('a^2+p', 'Moitié oubliée', f'${vec("AB")}+{vec("AC")}$ est le double de ${vec("AI")}$.'), CARRE('(a+p)/2')],
            [f'$I$ est le milieu de $[BC]$ : ${vec("AI")}=\\dfrac{{1}}{{2}}\\left({vec("AB")}+{vec("AC")}\\right)$.', f'${ps("AB", "AI")}=\\dfrac{{1}}{{2}}\\left(AB^2+{ps("AB", "AC")}\\right)$.', f'${ps("AB", "AI")}=\\dfrac{{1}}{{2}}\\left({{{{a}}}}^2+{{{{p}}}}\\right)$.'], ABP, ['mod(a+p, 2) == 0']),
    chasles(PARA, [T_ABCD, 'segment(A, C)'], P_AD, 'Parallélogramme ABCD et sa diagonale AC.', 'AB', 'AC', 'a^2+p', [CARRE('a+p'), ('p-a^2', 'Signe', 'Vérifie les signes dans la relation de Chasles.')],
            [f'${vec("AC")}={vec("AB")}+{vec("BC")}={vec("AB")}+{vec("AD")}$.', f'${ps("AB", "AC")}=AB^2+{ps("AB", "AD")}={{{{a}}}}^2+{{{{p}}}}$.'], ABP, []),
    chasles(PARA, [T_ABCD, 'segment(B, D)'], P_AD, 'Parallélogramme ABCD et sa diagonale BD.', 'CD', 'BD', 'a^2-p', [SIGNE('p-a^2'), ('a^2+p', 'Un seul signe changé', f'Écris chaque vecteur avec ${vec("AB")}$ et ${vec("AD")}$, sans oublier les signes.')],
            [f'${vec("CD")}=-{vec("AB")}$ et ${vec("BD")}=-{vec("AB")}+{vec("AD")}$.', f'${ps("CD", "BD")}=AB^2-{ps("AB", "AD")}={{{{a}}}}^2-{{{{p}}}}$.'], ABP, []),
]
J7C = [{'a': '4', 'p': '6'}, {'a': '5', 'p': '9'}]
modele('O7c-relation-de-chasles', T7 % 3, 'Dans une figure, avec la relation de Chasles.', '1SPE-312', V7C, [J7C] * 5, level=2, delay=120)

# --- Objectif 8 : norme d'une somme ou d'une différence ---------------------------------------------------------------------
T8 = 'Calculer la norme d\'une somme ou d\'une différence de vecteurs du plan : cas %d'
V8A = [norme4(2, 3, -1, 1, 1), norme4(3, 5, 4, 1, -1), norme4(6, 8, None, 1, 1), norme4(4, 2, 6, 1, 1), norme4(3, 3, -5, 1, -1), norme4(5, 2, None, 1, -1), norme4(4, 5, 12, 1, -1)]
modele('O8a-somme-ou-difference', T8 % 1, 'Norme de u + v ou de u − v.', '1SPE-315', V8A, vides(V8A), delay=90, noeud=ANGLES)
V8B = [norme4(2, 3, 2, 2, 1), norme4(1, 2, -1, 3, -2), norme4(2, 1, 1, 1, -3), norme4(3, 1, -2, 1, 2), norme4(1, 2, None, 3, -1)]
modele('O8b-avec-coefficients', T8 % 2, 'Norme d\'une combinaison linéaire de u et de v.', '1SPE-315', V8B, vides(V8B), level=2, delay=120, noeud=ANGLES)

# --- Objectif 9 : à partir de normes ----------------------------------------------------------------------------------------------
T9 = 'Calculer un produit scalaire dans le plan à partir de normes : cas %d'
J9 = [{'a': '4', 'b': '5', 'c': '7'}, {'a': '6', 'b': '3', 'c': '5'}]
J9C = [{'a': '4', 'b': '5', 'c': '51'}, {'a': '6', 'b': '3', 'c': '22'}]
modele('O9a-norme-de-la-somme', T9 % 1, 'On donne la norme de u + v.', '1SPE-315', [normes5(1), normes5(1, True)], [J9, J9C], delay=90, noeud=ANGLES)
modele('O9b-norme-de-la-difference', T9 % 2, 'On donne la norme de u − v.', '1SPE-416', [normes5(-1), normes5(-1, True)], [J9, J9C], delay=90, noeud=ANGLES)
modele('O9c-triangle', T9 % 3, 'On donne les trois longueurs d\'un triangle.', '1SPE-416', [triangle5('A', 'B', 'C'), triangle5('B', 'A', 'C'), triangle5('C', 'A', 'B'), triangle5('B', 'A', 'C', True)], [J9] * 4, level=2, delay=120, noeud=ANGLES)
