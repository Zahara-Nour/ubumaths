"""Groupe « Une grandeur en fonction d'une autre » : O16a.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions/g4.py scripts/questions/3e-objectifs-fonctions-grandeurs
"""
import sys

from base3 import *  # noqa: F403

modele = groupe(sys.argv[1], GEN3, N3)

# --- O16a : aire d'un rectangle lue sur sa courbe -------------------------------------------------------------
FEN = ('-1 ; {{eval:s+1}}', '-2 ; {{eval:s*s/4+2}}')
AXES = 'x = Largeur (cm) ; y = Aire (cm²)'
CONTEXTE = 'On forme des rectangles de périmètre ${{eval:2*s}}~\\unit{cm}$. La courbe donne leur aire $A(x)$, en $\\unit{cm^2}$, en fonction de la longueur $x$ d\'un côté, en $\\unit{cm}$.'
FORMULE = 'f(x) = x*({{s}}-x) sur [0 ; {{s}}]   bleu'


def dessin(corps, description):
    return courbe(*FEN, corps, description, '1 ; 2', 'grande', AXES.replace('Largeur', 'Côté'))


ARCHE = dessin(FORMULE, 'Courbe en forme d\'arche : l\'aire augmente, puis diminue.')
modele('O16a-aire-courbe', 'Problème : aire d\'un rectangle lue sur sa courbe', 'Trouver toutes les longueurs possibles, puis la plus grande aire.', '3-039',
       [variation(CONTEXTE + '\n\n' + ARCHE + '\n\nL\'ensemble des valeurs de $x$ pour lesquelles l\'aire est de ${{v}}~\\unit{cm^2}$ est $?$.', [var('s', '6|8|10'), var('p', '1..4'), var('v', 'eval:p*(s-p)')],
                  [ens(ensemble('{{p}}', '{{eval:s-p}}'), [err('\\{ {{p}} \\}', 'Une seule valeur', 'La courbe passe deux fois à cette hauteur : il manque une valeur.'), err('\\{ {{eval:s-p}} \\}', 'Une seule valeur', 'La courbe passe deux fois à cette hauteur : il manque une valeur.'),
                                                             err('\\{ {{eval:s/2}} \\}', 'Sommet de la courbe', 'Tu as lu le côté qui donne la plus grande aire, pas l\'aire demandée.')])],
                  ['On cherche les points de la courbe à la hauteur ${{v}}$ : il y en a deux.', dessin(FORMULE + '\ng(x) = {{v}}   rouge   pointillé\npoints: B({{p}} ; {{v}}), C({{eval:s-p}} ; {{v}})', 'Courbe de l\'aire et droite horizontale à la hauteur {{v}}.'),
                   'L\'aire est de ${{v}}~\\unit{cm^2}$ pour $x={{p}}$ et pour $x={{eval:s-p}}$.'],
                  'Repère ${{v}}$ sur l\'axe des aires : quels points de la courbe sont à cette hauteur ?', ['p < s/2', 'mod(v,2) == 0']),
        variation(CONTEXTE + '\n\n' + ARCHE + '\n\nL\'aire la plus grande est obtenue pour $x=?~\\unit{cm}$. Elle est de $?~\\unit{cm^2}$.', [var('s', '4|8|12')],
                  [case('{{eval:s/2}}', [err('{{eval:s*s/4}}', 'Aire au lieu du côté', 'Tu as donné l\'aire : ici, on attend la longueur $x$, lue sur l\'axe horizontal.'), err('{{s}}', 'Bout de la courbe', 'Au bout de la courbe, l\'aire est nulle : cherche le point le plus haut.')]),
                   case('{{eval:s*s/4}}', [err('{{eval:s/2}}', 'Côté au lieu de l\'aire', 'Tu as donné la longueur $x$ : ici, on attend l\'aire, lue sur l\'axe vertical.')])],
                  ['Le point le plus haut de la courbe a pour abscisse ${{eval:s/2}}$ et pour ordonnée ${{eval:s*s/4}}$.', 'La plus grande aire est de ${{eval:s*s/4}}~\\unit{cm^2}$, pour $x={{eval:s/2}}~\\unit{cm}$.'],
                  'Cherche le point le plus haut de la courbe, puis lis ses deux coordonnées.')],
       [{'s': 10, 'p': 2}, {'s': 8}], delay=75)
