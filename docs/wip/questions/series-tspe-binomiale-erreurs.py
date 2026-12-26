"""Erreurs prévues de 13 modèles publiés repris dans les séries de la Loi binomiale (Tle spé).

Même démarche que le lot du Produit scalaire (docs/archive/wip/series-tspe-produit-scalaire-progress.md) : trois
vraies erreurs d'élèves par case d'écriture sans erreur, moins là où une erreur égalerait la bonne réponse sur un
tirage, et une spec `incorrect` par erreur. Rien d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-binomiale-publies/<id8>.json, écrit
scripts/questions/tspe-series-binomiale-erreurs/<id8>.json. Les messages attendus sont recopiés tels que le juge les
réécrit (`RENDUS`, quand il diffère du message écrit).

Une entrée : E(id8, variation (depuis 0), variables de la spec, {case: [(réponse, message, libellé[, rendu]), …]}).
Les réponses justes et la valeur de chaque erreur sous les variables de la spec sont calculées en fractions exactes.
`--verifier` parcourt TOUS les tirages de chaque variation (énumération complète des variables et des conditions) et
s'arrête si une erreur prévue égale la bonne réponse sur l'un d'eux.

Cases à moins de trois erreurs (les autres candidates égalent la bonne réponse sur un tirage) :
- 883c9922 v2, case 2 (gagner après une défaite, h/10) : deux erreurs. « 1 − h » égale h quand h = 5 ;
  « 1 − g » quand g + h = 10 ; « P(G₁) » quand a = h ; « P(Ḡ₁) » quand a + h = 10.
- 5925e666 v3 (au moins une blanche) : « 1 − P(BBB) » égale la réponse quand r = b, écartée.
- 8d03f8c1 v3, case 1 (λ² / 2) : deux erreurs. « λ » égale λ²/2 quand λ = 2, « 2λ » quand λ = 4.
- 7d3632bb (sans mémoire) : deux erreurs. « 1 − P(X > j) » égale la réponse quand q = 2 et j = 1 ;
  « P(X > m) » quand m = j = 3 ; « P(X = j) » et « pⁿ » quand q = 2.
- 76b4061b (nombre moyen de tentatives) : deux erreurs. « (1 − p)/p² » et « 1/(1 − p) » égalent 1/p quand p = 0,5 ;
  « 100 × p » quand p = 0,1.
- 570f91d5 v2 (P(X < x₃)) : deux erreurs. « contraire » et « sens inversé » égalent la réponse quand a + b = 10 ou
  a + b = d + g.
- ea48f760 v2 : « P_Ā(B) au lieu du complément » égale la réponse quand P_Ā(B) = 0,5, écartée (trois autres gardées).
- a4b9281f v2 (chemins à k succès) : « ordre compté » n!/(n − k)! et « n » égalent C(n, k) quand k = 1, écartées
  (trois autres gardées).
- 13e2d419 v1 : « p et 1 − p échangés » égale la réponse quand q = 2 ou k = 2, écartée (trois autres gardées).

Usage : python3 docs/wip/questions/series-tspe-binomiale-erreurs.py [--verifier]
"""
import copy
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction

SOURCE = 'scripts/questions/tspe-series-binomiale-publies'
SORTIE = 'scripts/questions/tspe-series-binomiale-erreurs'

ENTREES = []


def E(id8, vi, variables, cases):
    ENTREES.append((id8, vi, variables, cases))


# ---------------------------------------------------------------------------------------------
# eb12ac14 — arbre d'une succession : chemins et branches (v1)
M_MULT = "Chaque branche d'un niveau se divise en autant de branches que l'épreuve suivante a d'issues : " \
    "les nombres d'issues se multiplient."
E('eb12ac14', 0, {'a': 2, 'b': 3, 'c': 4}, {
    0: [('{{eval:a+b+c}}', M_MULT, 'Issues additionnées'),
        ('{{eval:a+a*b+a*b*c}}', "C'est le nombre de branches de tout l'arbre. Un chemin va de la racine au bout "
         "de l'arbre : on compte les extrémités du dernier niveau.", 'Branches comptées'),
        ('{{eval:a*b}}', 'Le chemin traverse les trois épreuves : multiplie aussi par le nombre d\'issues de la '
         'troisième.', 'Troisième épreuve oubliée')],
    1: [('{{eval:a*b*c}}', "C'est le nombre de branches du dernier niveau seulement : ajoute celles des deux "
         "premiers niveaux.", 'Branches = chemins'),
        ('{{eval:a+b+c}}', M_MULT + ' Compte les branches niveau par niveau, puis additionne.',
         'Issues additionnées'),
        ('{{eval:a*b+a*b*c}}', 'Les branches qui partent de la racine comptent aussi.', 'Premier niveau oublié')]})

# 883c9922 — compléter l'arbre de trois épreuves (v1, v2)
M_CONTRAIRE_F = "La branche $\\overline{F}$ porte la probabilité de l'événement contraire : $1-P(F)$."
M_ENVERS = 'Une probabilité est comprise entre $0$ et $1$ : on calcule $1-p$, pas $p-1$.'
M_EQUI = "Les deux branches issues d'un nœud ne sont pas équiprobables : leurs probabilités ont pour somme $1$."
E('883c9922', 0, {'a': 8, 'b': 3, 'c': 6}, {
    0: [('{{eval:a/10}}', M_CONTRAIRE_F, 'Contraire oublié'),
        ('{{eval:a/10-1}}', M_ENVERS, 'Soustraction à l\'envers'),
        ('\\frac{1}{2}', M_EQUI, 'Une chance sur deux')],
    1: [('{{eval:1-b/10}}', 'Sous $\\overline{F}$, la branche $L$ porte la probabilité de réussir le lancer '
         'franc : les épreuves sont indépendantes, elle vaut $P(L)$, pas $1-P(L)$.', 'Complément pris'),
        ('{{eval:(10-a)*b/100}}', 'Sur une branche, on écrit une probabilité conditionnelle, pas la probabilité du '
         'chemin : ici $P_{\\overline{F}}(L)=P(L)$.', 'Probabilité du chemin'),
        ('{{eval:a/10}}', 'La branche $L$ porte la probabilité de réussir le lancer franc, pas le penalty.',
         'Confusion avec F')],
    2: [('{{eval:c/10}}', 'La branche $\\overline{C}$ porte la probabilité de manquer le centre : $1-P(C)$.',
         'Contraire oublié'),
        ('{{eval:1-b/10}}', "C'est la probabilité de $\\overline{L}$ : la branche $\\overline{C}$ porte "
         '$1-P(C)$.', 'Mauvais événement'),
        ('{{eval:c/10-1}}', M_ENVERS, 'Soustraction à l\'envers')]})
M_CONTRAIRE_G = "La branche $\\overline{G_1}$ porte la probabilité de l'événement contraire : $1-P(G_1)$."
E('883c9922', 1, {'a': 6, 'g': 8, 'h': 3}, {
    0: [('{{eval:a/10}}', M_CONTRAIRE_G, 'Contraire oublié'),
        ('{{eval:a/10-1}}', M_ENVERS, 'Soustraction à l\'envers'),
        ('\\frac{1}{2}', M_EQUI, 'Une chance sur deux')],
    1: [('{{eval:g/10}}', "C'est la probabilité de gagner après une victoire. Après une défaite, Noé gagne avec "
         'une autre probabilité.', 'Après une victoire'),
        ('{{eval:(10-a)*h/100}}', 'Sur une branche, on écrit une probabilité conditionnelle, pas la probabilité du '
         'chemin : ici $P_{\\overline{G_1}}(G_2)$.', 'Probabilité du chemin')],
    2: [('{{eval:1-h/10}}', "C'est la probabilité de perdre après une défaite. Après une victoire, Noé perd avec "
         'la probabilité $1-P_{G_1}(G_2)$.', 'Après une défaite'),
        ('{{eval:a*(10-g)/100}}', 'Sur une branche, on écrit une probabilité conditionnelle, pas la probabilité du '
         'chemin : ici $P_{G_1}(\\overline{G_2})$.', 'Probabilité du chemin'),
        ('{{eval:g/10-1}}', M_ENVERS, 'Soustraction à l\'envers')]})

# 5925e666 — tirages sans remise (v1 à v3)
M_REMISE = 'Sans remise, la composition de l\'urne change : après chaque tirage, il y a une boule de moins.'
E('5925e666', 0, {'r': 4, 'b': 3}, {0: [
    ('{{eval:r*r*b/(r+b)^3}}', M_REMISE, 'Avec remise'),
    ('{{eval:3*r*(r-1)*b/((r+b)*((r+b)-1)*((r+b)-2))}}', "L'issue $(R\\,;R\\,;B)$ est un seul chemin, dans cet "
     'ordre : on ne multiplie pas par le nombre d\'ordres possibles.', 'Ordre oublié'),
    ('{{eval:r*r*b/((r+b)*((r+b)-1)*((r+b)-2))}}', 'Après le premier tirage d\'une rouge, il reste aussi une '
     'rouge de moins : le deuxième numérateur diminue.', 'Rouges non diminuées')]})
E('5925e666', 1, {'r': 4, 'b': 3}, {0: [
    ('{{eval:(r^2+b^2)/(r+b)^2}}', M_REMISE, 'Avec remise'),
    ('{{eval:r*(r-1)/((r+b)*((r+b)-1))}}', '« Même couleur » : deux rouges, ou deux blanches. Ajoute le chemin '
     '$(B\\,;B)$.', 'Rouges seules'),
    ('{{eval:r*(r-1)*b*(b-1)/((r+b)*((r+b)-1))^2}}', 'Les deux chemins sont incompatibles : on additionne leurs '
     'probabilités.', 'Chemins multipliés')]})
E('5925e666', 2, {'r': 4, 'b': 3}, {0: [
    ('{{eval:1-r^3/(r+b)^3}}', M_REMISE, 'Avec remise'),
    ('{{eval:r*(r-1)*(r-2)/((r+b)*((r+b)-1)*((r+b)-2))}}', "C'est la probabilité de l'événement contraire, "
     '« trois rouges » : il reste à la retrancher de $1$.', 'Contraire'),
    ('{{eval:3*r*(r-1)*b/((r+b)*((r+b)-1)*((r+b)-2))}}', "C'est la probabilité d'obtenir exactement une blanche. "
     '« Au moins une » compte aussi deux ou trois blanches : passe par le contraire.', 'Exactement une')]})

# ea48f760 — probabilités conditionnelles (v1 à v3)
M_CHEMIN = 'La probabilité d\'un chemin est le produit des probabilités de ses branches.'
E('ea48f760', 0, {'a': 6, 'b': 3, 'c': 7}, {0: [
    ('{{eval:b/10}}', "C'est $P_A(B)$ : $P(A\\cap B)=P(A)\\times P_A(B)$.", 'P_A(B) seul'),
    ('{{eval:(a+b)/10}}', M_CHEMIN, 'Somme'),
    ('{{eval:a*c/100}}', "$P_{\\overline{A}}(B)$ est la branche qui suit $\\overline{A}$ : sur le chemin $A$ "
     'puis $B$, on prend $P_A(B)$.', 'Mauvaise branche'),
    ('{{eval:(a*b+(10-a)*c)/100}}', "C'est $P(B)$, la somme des deux chemins qui mènent à $B$. "
     '$P(A\\cap B)$ ne compte que le chemin $A$ puis $B$.', 'P(B)')]})
E('ea48f760', 1, {'a': 6, 'b': 3, 'c': 7}, {0: [
    ('{{eval:(10-a)*(10-b)/100}}', 'Sous $\\overline{A}$, la branche $\\overline{B}$ porte '
     '$P_{\\overline{A}}(\\overline{B})=1-P_{\\overline{A}}(B)$, pas $1-P_A(B)$.', 'Branche sous A'),
    ('{{eval:1-c/10}}', "C'est $P_{\\overline{A}}(\\overline{B})$ : multiplie par $P(\\overline{A})$.",
     'Branche seule'),
    ('{{eval:(20-a-c)/10}}', M_CHEMIN, 'Somme')]})
E('ea48f760', 2, {'a': 6, 'b': 3, 'c': 7}, {0: [
    ('{{eval:1-b/10}}', "C'est $P_A(\\overline{B})$ : multiplie par $P(A)$.", 'Branche seule'),
    ('{{eval:a*(10-c)/100}}', 'Sous $A$, la branche $\\overline{B}$ porte $P_A(\\overline{B})=1-P_A(B)$, pas '
     '$1-P_{\\overline{A}}(B)$.', 'Branche sous Ā'),
    ('{{eval:(a+10-b)/10}}', M_CHEMIN, 'Somme')]})

# ecf4d46b — probabilités totales (v1, v2)
E('ecf4d46b', 0, {'v': 5, 'w': 3, 'd': 2, 't': 3, 'u': 5}, {0: [
    ('{{eval:(d+t+u)/100}}', 'Chaque taux ne concerne que les pièces de sa machine : on le pondère par la part '
     'de cette machine, puis on additionne.', 'Taux additionnés'),
    ('{{eval:(v*d+w*t)/1000}}', 'Les pièces de $A_3$ comptent aussi : $A_1$, $A_2$ et $A_3$ forment une '
     'partition.', 'A₃ oubliée'),
    ('{{eval:(v*d+w*t+(10-v-w)*u)/100}}', 'Les parts de production sont des pourcentages : $P(A_1)$ s\'écrit '
     'en décimal, entre $0$ et $1$.', 'Pourcentage mal converti')]})
E('ecf4d46b', 1, {'a': 6, 'g': 7, 'h': 4}, {0: [
    ('{{eval:a*g*g/1000}}', 'Plusieurs chemins mènent à $G_3$ : on additionne les probabilités des quatre.',
     'Un seul chemin'),
    ('{{eval:(a*g*g+a*(10-g)*h)/1000}}', 'Noé peut aussi gagner la troisième partie après avoir perdu la '
     'première : ajoute les chemins qui commencent par $\\overline{G_1}$.', 'Chemins de G₁ seuls'),
    ('{{eval:(a*g*g+a*(10-g)*h+(10-a)*h*g)/1000}}', 'Le chemin $\\overline{G_1}\\,\\overline{G_2}\\,G_3$ mène '
     'aussi à $G_3$ : quatre chemins en tout.', 'Un chemin oublié')]})

# a4b9281f — démontrer P(X = k) : nombre de chemins (v2)
E('a4b9281f', 1, {'n': 5, 'k': 2}, {0: [
    ('{{eval:2^n}}', "C'est le nombre de tous les chemins de l'arbre. On ne garde que ceux qui ont exactement "
     '${{k}}$ succès.', 'Tous les chemins'),
    ('{{eval:n+1}}', "C'est le nombre de valeurs possibles de $X$. On compte ici les chemins à ${{k}}$ succès : "
     'il faut choisir les positions des succès.', 'Valeurs de X'),
    ('{{eval:factorial(n)}}', '$n!$ compte les façons d\'ordonner $n$ objets tous différents. Les succès sont '
     'interchangeables : on choisit seulement leurs positions.', 'n!')]})

# 13e2d419 — loi géométrique (v1 à v3)
E('13e2d419', 0, {'q': 4, 'k': 3, 'h': 2}, {0: [
    ('{{eval:(1-1/q)^k/q}}', 'Avant le premier succès au rang ${{k}}$, il y a ${{eval:k-1}}$ échecs : '
     "l'exposant est $k-1$.", 'Exposant k'),
    ('{{eval:(1-1/q)^h}}', 'Les échecs sont suivis du premier succès : multiplie aussi par $p$.',
     'Succès oublié'),
    ('{{eval:k*(1-1/q)^h/q}}', 'Ce n\'est pas une loi binomiale : un seul chemin, les échecs puis le succès, sans '
     'facteur ${{k}}$.', 'Facteur k')]})
E('13e2d419', 1, {'q': 3, 'k': 2}, {0: [
    ('{{eval:(1-1/q)^k}}', "C'est $P(X>{{k}})$ : $P(X\\leqslant {{k}})=1-P(X>{{k}})$.", 'P(X > k)'),
    ('{{eval:(1-1/q)^(k-1)/q}}', "C'est $P(X={{k}})$ seulement : $\\{X\\leqslant {{k}}\\}$ compte aussi les "
     'valeurs plus petites.', 'P(X = k)'),
    ('{{eval:1-(1-1/q)^(k-1)}}', 'Inégalité large : la valeur ${{k}}$ est comprise, $P(X\\leqslant {{k}})='
     '1-(1-p)^{ {{k}} }$.', 'Inégalité stricte')]})
E('13e2d419', 2, {'t': 2, 'k': 3}, {0: [
    ('{{eval:1-(1-t/10)^k}}', "C'est $P(X\\leqslant {{k}})$, la probabilité de l'événement contraire.",
     'Contraire'),
    ('{{eval:(1-t/10)^(k-1)}}', "C'est $P(X\\geqslant {{k}})$ : $X>{{k}}$ signifie que les ${{k}}$ premières "
     'épreuves sont des échecs.', 'Inégalité large'),
    ('{{eval:(1-t/10)^(k+1)}}', '$X>{{k}}$ : seules les ${{k}}$ premières épreuves sont forcément des échecs.',
     'Exposant k + 1')]})

# 7d3632bb — absence de mémoire (v1)
E('7d3632bb', 0, {'q': 4, 'm': 5, 'j': 2}, {0: [
    ('{{eval:(1-1/q)^(m+j)}}', "C'est $P(X>{{eval:m+j}})$. On sait déjà que $X>{{m}}$ : la loi géométrique est "
     'sans mémoire, $P_{(X>m)}(X>m+n)=P(X>n)$.', 'Sans mémoire oubliée'),
    ('{{eval:(1-1/q)^(m+j)*(1-1/q)^m}}', 'Une probabilité conditionnelle se calcule en divisant : '
     '$P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$.', 'Multiplié au lieu de divisé')]})

# 76b4061b — loi géométrique : nombre moyen de tentatives (v1)
E('76b4061b', 0, {'t': 5}, {0: [
    ('{{eval:t/100}}', "C'est la probabilité de réussir une tentative. Le nombre moyen de tentatives est "
     "l'espérance $E(X)=\\dfrac{1}{p}$.", 'Espérance = p'),
    ('{{eval:100/t-1}}', "C'est le nombre moyen d'échecs. On compte aussi la tentative réussie : "
     '$E(X)=\\dfrac{1}{p}$.', 'Échecs seuls')]})

# 8d03f8c1 — loi de Poisson, limite de lois binomiales (v1 à v3)
E('8d03f8c1', 0, {'a': 3}, {0: [
    ('{{eval:a}}', 'On applique la limite admise avec $x=-{{eval:a}}$ : $1-\\dfrac{ {{eval:a}} }{n}=1+'
     '\\dfrac{-{{eval:a}}}{n}$.', 'Signe'),
    ('0', '$1-\\dfrac{ {{eval:a}} }{n}$ tend vers $1$, mais l\'exposant $n$ grandit aussi : on ne peut pas '
     'conclure « $1^n=1$ ». Utilise la limite admise.', 'Limite 1ⁿ'),
    ('-1', 'On applique la limite admise avec $x=-{{eval:a}}$, pas $x=-1$.', 'Coefficient oublié')]})
E('8d03f8c1', 1, {'a': 3}, {0: [
    ('1', '$P(X_n=1)=n\\times\\dfrac{ {{eval:a}} }{n}\\left(1-\\dfrac{ {{eval:a}} }{n}\\right)^{n-1}$ : le '
     'facteur $n\\times\\dfrac{ {{eval:a}} }{n}$ vaut ${{eval:a}}$.', 'Facteur oublié'),
    ('0', '$\\dfrac{ {{eval:a}} }{n}$ tend vers $0$, mais il est multiplié par $n$ (le nombre de chemins à un '
     'succès) : le produit vaut ${{eval:a}}$.', 'Limite nulle'),
    ('{{eval:-a}}', 'Le signe moins est déjà dans l\'exponentielle : le coefficient devant est positif.',
     'Signe')]})
E('8d03f8c1', 2, {'L': 4, 'j': 1}, {
    0: [('{{eval:L^2}}', 'La formule divise par $k!$ : ici par $2!$, qui vaut $2$.', 'Sans 2!'),
        ('{{eval:2*L^2}}', 'On divise par $2!$, on ne multiplie pas.', 'Multiplié par 2!')],
    1: [('{{eval:-L}}', 'Le signe moins est déjà écrit dans l\'exposant : complète avec $\\lambda$.', 'Signe'),
        ('{{eval:1000*2^j}}', '$\\lambda$ n\'est pas $n$ : $\\lambda=np$, l\'espérance de $X$.', 'λ = n'),
        ('{{eval:L/(1000*2^j)}}', '$\\lambda$ n\'est pas $p$ : $\\lambda=np$, l\'espérance de $X$.', 'λ = p')]})

# a362079f — événements {X ⩽ k} pour trois pièces (v3)
M_EGAL = "C'est l'événement $\\{X={{eval:k}}\\}$ : « au plus » compte aussi les valeurs plus petites."
M_STRICT = 'Inégalité large : les issues à ${{eval:k}}$ {{if:k == 1|pile|piles}} comptent aussi.'
M_SENS = "C'est l'événement $\\{X\\geqslant {{eval:k}}\\}$ : « au plus » compte les valeurs plus petites."
E('a362079f', 2, {'k': 1}, {
    0: [('{{eval:binom(3,k)}}', M_EGAL, 'X = k'),
        ('{{eval:3*k-2}}', M_STRICT, 'Inégalité stricte'),
        ('{{eval:10-3*k}}', M_SENS, 'Sens inversé')],
    1: [('{{eval:binom(3,k)/8}}', M_EGAL, 'X = k'),
        ('{{eval:(3*k-2)/8}}', M_STRICT, 'Inégalité stricte'),
        ('{{eval:(10-3*k)/8}}', M_SENS, 'Sens inversé')]})

# d683e906 — loi de X à partir d'un arbre (v2, v4)
E('d683e906', 1, {'r': 2, 'n': 3, 'w': 1}, {
    0: [('{{eval:r*n/(r+n)^2}}', 'Une seule boule rouge : au premier ou au second tirage. Deux chemins, on '
         'additionne.', 'Un seul chemin'),
        ('{{eval:2*r*n/((r+n)*(r+n-1))}}', 'La boule est remise : la composition de l\'urne ne change pas, les '
         'dénominateurs restent ${{eval:r+n}}$.', 'Sans remise'),
        ('{{eval:r/(r+n)}}', "C'est la probabilité d'une rouge en un tirage. Ici il y a deux tirages : suis les "
         'chemins de l\'arbre.', 'Un seul tirage')],
    1: [('{{eval:((2-w)*n^2+(w-1)*r^2)/(r+n)^2}}', "C'est la probabilité de l'événement contraire : il reste à "
         'la retrancher de $1$.', 'Contraire'),
        ('{{eval:((2-w)*r^2+(w-1)*n^2)/(r+n)^2}}', 'Inégalité large : la valeur $1$ est comprise.',
         'Inégalité stricte'),
        ('{{eval:1-((2-w)*r^2+(w-1)*n^2)/(r+n)^2}}', 'Regarde le sens de l\'inégalité : le contraire porte sur '
         'l\'autre valeur extrême.', 'Mauvais contraire'),
        ('{{eval:2*r*n/(r+n)^2}}', "C'est $P(X=1)$ seulement : une autre valeur de $X$ convient aussi.",
         'P(X = 1) seul')]})
E('d683e906', 3, {'a': 6, 'b': 3}, {0: [
    ('{{eval:a*(10-b)/100}}', 'Un seul feu vert : le premier ou le second. Deux chemins, on additionne.',
     'Un seul chemin'),
    ('{{eval:(a+b)/10}}', M_CHEMIN, 'Probabilités additionnées'),
    ('{{eval:a*b/100}}', "C'est la probabilité de deux feux verts. $X=1$ : un vert et un rouge.",
     'Deux feux verts')]})

# 570f91d5 — P(X ⩾ a), P(X < a), P(a ⩽ X ⩽ b) (v1 à v4)
V570 = {'u': -1, 's': 2, 't': 1, 'w': 3, 'z': 1, 'a': 3, 'b': 5, 'c': 4, 'd': 5, 'g': 3}
M_LARGE = 'Inégalité large : la valeur ${{eval:u+s+t}}$ est comprise.'
E('570f91d5', 0, V570, {0: [
    ('{{eval:(d+g)/20}}', M_LARGE, 'Valeur exclue'),
    ('{{eval:c/20}}', "C'est $P(X={{eval:u+s+t}})$ seulement : les valeurs plus grandes comptent aussi.",
     'Une seule valeur'),
    ('{{eval:(b+c+d+g)/20}}', 'La valeur ${{eval:u+s}}$ est plus petite que ${{eval:u+s+t}}$ : elle ne compte '
     'pas.', 'Valeur en trop')]})
E('570f91d5', 1, V570, {0: [
    ('{{eval:(a+b+c)/20}}', 'Inégalité stricte : la valeur ${{eval:u+s+t}}$ est exclue.', 'Valeur incluse'),
    ('{{eval:b/20}}', "C'est $P(X={{eval:u+s}})$ seulement : toutes les valeurs plus petites que "
     '${{eval:u+s+t}}$ comptent.', 'Une seule valeur')]})
E('570f91d5', 2, dict(V570, b=6, g=2), {0: [
    ('{{eval:c/20}}', 'Les deux inégalités sont larges : les deux bornes sont comprises.', 'Bornes exclues'),
    ('{{eval:(c+d)/20}}', 'Inégalité large : la borne ${{eval:u+s}}$ est comprise.', 'Borne inférieure exclue'),
    ('{{eval:(b+c)/20}}', 'Inégalité large : la borne ${{eval:u+s+t+w}}$ est comprise.',
     'Borne supérieure exclue')]})
E('570f91d5', 3, {'a': 6, 'b': 5, 'c': 4, 'd': 3, 'g': 2}, {
    0: [('{{eval:(a+b)/20}}', '« Au plus deux » : deux pannes, c\'est permis ; $X=2$ compte.', 'Inégalité stricte'),
        ('{{eval:c/20}}', "C'est $P(X=2)$ seulement : « au plus deux », c'est $0$, $1$ ou $2$ pannes.",
         'Une seule valeur'),
        ('{{eval:(b+c)/20}}', 'Aucune panne, c\'est aussi « au plus deux » : $X=0$ compte.', 'Zéro oublié')],
    1: [('{{eval:b/20}}', "C'est $P(X=1)$ seulement : « au moins une », c'est une panne ou plus.",
         'Une seule valeur'),
        ('{{eval:(20-a-b)/20}}', '« Au moins une » : une seule panne, c\'est permis ; $X=1$ compte.',
         'Inégalité stricte'),
        ('{{eval:a/20}}', "C'est $P(X=0)$, la probabilité de l'événement contraire : il reste à la retrancher "
         'de $1$.', 'Contraire')]})


# Messages tels que le juge les réécrit sous les variables de la spec (recopiés de `pnpm question:specs`)
RENDUS = {
    ('13e2d419', 0, "Avant le premier succès au rang ${{k}}$, il y a ${{eval:k-1}}$ échecs : l'exposant est $k-1$."):
        "Avant le premier succès au rang $3$, il y a $2$ échecs : l'exposant est $k - 1$.",
    ('13e2d419', 0, "Ce n'est pas une loi binomiale : un seul chemin, les échecs puis le succès, sans facteur ${{k}}$."):
        "Ce n'est pas une loi binomiale : un seul chemin, les échecs puis le succès, sans facteur $3$.",
    ('13e2d419', 1, "C'est $P(X>{{k}})$ : $P(X\\leqslant {{k}})=1-P(X>{{k}})$."):
        "C'est $P \\left( X > 2 \\right)$ : $P(X\\leqslant 2)=1-P(X>2)$.",
    ('13e2d419', 1, "C'est $P(X={{k}})$ seulement : $\\{X\\leqslant {{k}}\\}$ compte aussi les valeurs plus petites."):
        "C'est $P \\left( X = 2 \\right)$ seulement : $\\{X\\leqslant 2\\}$ compte aussi les valeurs plus petites.",
    ('13e2d419', 1, 'Inégalité large : la valeur ${{k}}$ est comprise, $P(X\\leqslant {{k}})=1-(1-p)^{ {{k}} }$.'):
        'Inégalité large : la valeur $2$ est comprise, $P(X\\leqslant 2)=1-(1-p)^{ 2 }$.',
    ('13e2d419', 2, "C'est $P(X\\leqslant {{k}})$, la probabilité de l'événement contraire."):
        "C'est $P(X\\leqslant 3)$, la probabilité de l'événement contraire.",
    ('13e2d419', 2, "C'est $P(X\\geqslant {{k}})$ : $X>{{k}}$ signifie que les ${{k}}$ premières épreuves sont des échecs."):
        "C'est $P(X\\geqslant 3)$ : $X > 3$ signifie que les $3$ premières épreuves sont des échecs.",
    ('13e2d419', 2, '$X>{{k}}$ : seules les ${{k}}$ premières épreuves sont forcément des échecs.'):
        '$X > 3$ : seules les $3$ premières épreuves sont forcément des échecs.',
    ('570f91d5', 0, 'Inégalité large : la valeur ${{eval:u+s+t}}$ est comprise.'):
        'Inégalité large : la valeur $2$ est comprise.',
    ('570f91d5', 0, "C'est $P(X={{eval:u+s+t}})$ seulement : les valeurs plus grandes comptent aussi."):
        "C'est $P \\left( X = 2 \\right)$ seulement : les valeurs plus grandes comptent aussi.",
    ('570f91d5', 0, 'La valeur ${{eval:u+s}}$ est plus petite que ${{eval:u+s+t}}$ : elle ne compte pas.'):
        'La valeur $1$ est plus petite que $2$ : elle ne compte pas.',
    ('570f91d5', 1, 'Inégalité stricte : la valeur ${{eval:u+s+t}}$ est exclue.'):
        'Inégalité stricte : la valeur $2$ est exclue.',
    ('570f91d5', 1, "C'est $P(X={{eval:u+s}})$ seulement : toutes les valeurs plus petites que ${{eval:u+s+t}}$ comptent."):
        "C'est $P \\left( X = 1 \\right)$ seulement : toutes les valeurs plus petites que $2$ comptent.",
    ('570f91d5', 2, 'Inégalité large : la borne ${{eval:u+s}}$ est comprise.'):
        'Inégalité large : la borne $1$ est comprise.',
    ('570f91d5', 2, 'Inégalité large : la borne ${{eval:u+s+t+w}}$ est comprise.'):
        'Inégalité large : la borne $5$ est comprise.',
    ('570f91d5', 3, "« Au plus deux » : deux pannes, c'est permis ; $X=2$ compte."):
        "« Au plus deux » : deux pannes, c'est permis ; $X = 2$ compte.",
    ('570f91d5', 3, "C'est $P(X=2)$ seulement : « au plus deux », c'est $0$, $1$ ou $2$ pannes."):
        "C'est $P \\left( X = 2 \\right)$ seulement : « au plus deux », c'est $0$, $1$ ou $2$ pannes.",
    ('570f91d5', 3, "Aucune panne, c'est aussi « au plus deux » : $X=0$ compte."):
        "Aucune panne, c'est aussi « au plus deux » : $X = 0$ compte.",
    ('570f91d5', 3, "C'est $P(X=1)$ seulement : « au moins une », c'est une panne ou plus."):
        "C'est $P \\left( X = 1 \\right)$ seulement : « au moins une », c'est une panne ou plus.",
    ('570f91d5', 3, "« Au moins une » : une seule panne, c'est permis ; $X=1$ compte."):
        "« Au moins une » : une seule panne, c'est permis ; $X = 1$ compte.",
    ('570f91d5', 3, "C'est $P(X=0)$, la probabilité de l'événement contraire : il reste à la retrancher de $1$."):
        "C'est $P \\left( X = 0 \\right)$, la probabilité de l'événement contraire : il reste à la retrancher de $1$.",
    ('7d3632bb', 0, "C'est $P(X>{{eval:m+j}})$. On sait déjà que $X>{{m}}$ : la loi géométrique est sans mémoire, $P_{(X>m)}(X>m+n)=P(X>n)$."):
        "C'est $P \\left( X > 7 \\right)$. On sait déjà que $X > 5$ : la loi géométrique est sans mémoire, $P_{\\left( X > m \\right)} \\left( X > m + n \\right) = P \\left( X > n \\right)$.",
    ('883c9922', 0, "La branche $\\overline{F}$ porte la probabilité de l'événement contraire : $1-P(F)$."):
        "La branche $\\overline{F}$ porte la probabilité de l'événement contraire : $1 - P \\left( F \\right)$.",
    ('883c9922', 0, 'Une probabilité est comprise entre $0$ et $1$ : on calcule $1-p$, pas $p-1$.'):
        'Une probabilité est comprise entre $0$ et $1$ : on calcule $1 - p$, pas $p - 1$.',
    ('883c9922', 0, 'Sous $\\overline{F}$, la branche $L$ porte la probabilité de réussir le lancer franc : les épreuves sont indépendantes, elle vaut $P(L)$, pas $1-P(L)$.'):
        'Sous $\\overline{F}$, la branche $L$ porte la probabilité de réussir le lancer franc : les épreuves sont indépendantes, elle vaut $P \\left( L \\right)$, pas $1 - P \\left( L \\right)$.',
    ('883c9922', 0, 'La branche $\\overline{C}$ porte la probabilité de manquer le centre : $1-P(C)$.'):
        'La branche $\\overline{C}$ porte la probabilité de manquer le centre : $1 - P \\left( C \\right)$.',
    ('883c9922', 0, "C'est la probabilité de $\\overline{L}$ : la branche $\\overline{C}$ porte $1-P(C)$."):
        "C'est la probabilité de $\\overline{L}$ : la branche $\\overline{C}$ porte $1 - P \\left( C \\right)$.",
    ('883c9922', 1, "La branche $\\overline{G_1}$ porte la probabilité de l'événement contraire : $1-P(G_1)$."):
        "La branche $\\overline{G_1}$ porte la probabilité de l'événement contraire : $1 - P \\left( G_1 \\right)$.",
    ('883c9922', 1, 'Une probabilité est comprise entre $0$ et $1$ : on calcule $1-p$, pas $p-1$.'):
        'Une probabilité est comprise entre $0$ et $1$ : on calcule $1 - p$, pas $p - 1$.',
    ('883c9922', 1, "C'est la probabilité de perdre après une défaite. Après une victoire, Noé perd avec la probabilité $1-P_{G_1}(G_2)$."):
        "C'est la probabilité de perdre après une défaite. Après une victoire, Noé perd avec la probabilité $1 - P_{G_1} \\left( G_2 \\right)$.",
    ('8d03f8c1', 0, 'On applique la limite admise avec $x=-{{eval:a}}$ : $1-\\dfrac{ {{eval:a}} }{n}=1+\\dfrac{-{{eval:a}}}{n}$.'):
        'On applique la limite admise avec $x = -3$ : $1-\\dfrac{ 3 }{n}=1+\\dfrac{-3}{n}$.',
    ('8d03f8c1', 0, "$1-\\dfrac{ {{eval:a}} }{n}$ tend vers $1$, mais l'exposant $n$ grandit aussi : on ne peut pas conclure « $1^n=1$ ». Utilise la limite admise."):
        "$1-\\dfrac{ 3 }{n}$ tend vers $1$, mais l'exposant $n$ grandit aussi : on ne peut pas conclure « $1^n = 1$ ». Utilise la limite admise.",
    ('8d03f8c1', 0, 'On applique la limite admise avec $x=-{{eval:a}}$, pas $x=-1$.'):
        'On applique la limite admise avec $x = -3$, pas $x = -1$.',
    ('8d03f8c1', 1, '$P(X_n=1)=n\\times\\dfrac{ {{eval:a}} }{n}\\left(1-\\dfrac{ {{eval:a}} }{n}\\right)^{n-1}$ : le facteur $n\\times\\dfrac{ {{eval:a}} }{n}$ vaut ${{eval:a}}$.'):
        '$P(X_n=1)=n\\times\\dfrac{ 3 }{n}\\left(1-\\dfrac{ 3 }{n}\\right)^{n-1}$ : le facteur $n\\times\\dfrac{ 3 }{n}$ vaut $3$.',
    ('8d03f8c1', 1, '$\\dfrac{ {{eval:a}} }{n}$ tend vers $0$, mais il est multiplié par $n$ (le nombre de chemins à un succès) : le produit vaut ${{eval:a}}$.'):
        '$\\dfrac{ 3 }{n}$ tend vers $0$, mais il est multiplié par $n$ (le nombre de chemins à un succès) : le produit vaut $3$.',
    ('8d03f8c1', 2, "$\\lambda$ n'est pas $n$ : $\\lambda=np$, l'espérance de $X$."):
        "$\\lambda$ n'est pas $n$ : $\\lambda = n p$, l'espérance de $X$.",
    ('8d03f8c1', 2, "$\\lambda$ n'est pas $p$ : $\\lambda=np$, l'espérance de $X$."):
        "$\\lambda$ n'est pas $p$ : $\\lambda = n p$, l'espérance de $X$.",
    ('a362079f', 2, "C'est l'événement $\\{X={{eval:k}}\\}$ : « au plus » compte aussi les valeurs plus petites."):
        "C'est l'événement $\\{X=1\\}$ : « au plus » compte aussi les valeurs plus petites.",
    ('a362079f', 2, 'Inégalité large : les issues à ${{eval:k}}$ {{if:k == 1|pile|piles}} comptent aussi.'):
        'Inégalité large : les issues à $1$ pile comptent aussi.',
    ('a362079f', 2, "C'est l'événement $\\{X\\geqslant {{eval:k}}\\}$ : « au plus » compte les valeurs plus petites."):
        "C'est l'événement $\\{X\\geqslant 1\\}$ : « au plus » compte les valeurs plus petites.",
    ('a4b9281f', 1, "C'est le nombre de tous les chemins de l'arbre. On ne garde que ceux qui ont exactement ${{k}}$ succès."):
        "C'est le nombre de tous les chemins de l'arbre. On ne garde que ceux qui ont exactement $2$ succès.",
    ('a4b9281f', 1, "C'est le nombre de valeurs possibles de $X$. On compte ici les chemins à ${{k}}$ succès : il faut choisir les positions des succès."):
        "C'est le nombre de valeurs possibles de $X$. On compte ici les chemins à $2$ succès : il faut choisir les positions des succès.",
    ('d683e906', 1, "La boule est remise : la composition de l'urne ne change pas, les dénominateurs restent ${{eval:r+n}}$."):
        "La boule est remise : la composition de l'urne ne change pas, les dénominateurs restent $5$.",
    ('d683e906', 1, "C'est $P(X=1)$ seulement : une autre valeur de $X$ convient aussi."):
        "C'est $P \\left( X = 1 \\right)$ seulement : une autre valeur de $X$ convient aussi.",
    ('d683e906', 3, "C'est la probabilité de deux feux verts. $X=1$ : un vert et un rouge."):
        "C'est la probabilité de deux feux verts. $X = 1$ : un vert et un rouge.",
    ('ea48f760', 0, "C'est $P_A(B)$ : $P(A\\cap B)=P(A)\\times P_A(B)$."):
        "C'est $P_A \\left( B \\right)$ : $P(A\\cap B)=P(A)\\times P_A(B)$.",
    ('ea48f760', 0, '$P_{\\overline{A}}(B)$ est la branche qui suit $\\overline{A}$ : sur le chemin $A$ puis $B$, on prend $P_A(B)$.'):
        '$P_{\\overline{A}}(B)$ est la branche qui suit $\\overline{A}$ : sur le chemin $A$ puis $B$, on prend $P_A \\left( B \\right)$.',
    ('ea48f760', 0, "C'est $P(B)$, la somme des deux chemins qui mènent à $B$. $P(A\\cap B)$ ne compte que le chemin $A$ puis $B$."):
        "C'est $P \\left( B \\right)$, la somme des deux chemins qui mènent à $B$. $P(A\\cap B)$ ne compte que le chemin $A$ puis $B$.",
    ('ea48f760', 1, 'Sous $\\overline{A}$, la branche $\\overline{B}$ porte $P_{\\overline{A}}(\\overline{B})=1-P_{\\overline{A}}(B)$, pas $1-P_A(B)$.'):
        'Sous $\\overline{A}$, la branche $\\overline{B}$ porte $P_{\\overline{A}}(\\overline{B})=1-P_{\\overline{A}}(B)$, pas $1 - P_A \\left( B \\right)$.',
    ('ea48f760', 2, "C'est $P_A(\\overline{B})$ : multiplie par $P(A)$."):
        "C'est $P_A(\\overline{B})$ : multiplie par $P \\left( A \\right)$.",
    ('ecf4d46b', 0, "Les parts de production sont des pourcentages : $P(A_1)$ s'écrit en décimal, entre $0$ et $1$."):
        "Les parts de production sont des pourcentages : $P \\left( A_1 \\right)$ s'écrit en décimal, entre $0$ et $1$.",
}


# ---------------------------------------------------------------------------------------------
# Calcul exact (fractions) des réponses et des erreurs, tirages

def ev(expr, env):
    """Évalue une expression d'`eval:` en fractions exactes."""
    e = expr.replace('^', '**')

    e = re.sub(r'(?<![\w.])(\d+)(?![\w.])', r'F(\1)', e)
    ns = {'F': Fraction, 'binom': lambda n, k: Fraction(math.comb(int(n), int(k))),
          'factorial': lambda n: Fraction(math.factorial(int(n))), 'gcd': lambda x, y: math.gcd(int(x), int(y))}
    ns.update({k: Fraction(v) for k, v in env.items()})
    return Fraction(eval(e, ns))


def valeur(tmpl, env):
    """Valeur d'une réponse écrite (`{{eval:…}}`, nombre ou fraction LaTeX)."""
    m = re.fullmatch(r'\{\{eval:(.*?)(;d)?\}\}', tmpl)
    if m:
        return ev(m.group(1), env)
    m = re.fullmatch(r'\\frac\{(-?\d+)\}\{(\d+)\}', tmpl)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    return Fraction(tmpl)


def latex(x, decimal=False):
    if decimal:  # case à réponse décimale (`;d`) : nombre décimal exact, virgule
        millioniemes = abs(x) * 10 ** 6
        assert millioniemes.denominator == 1, x
        chiffres = str(millioniemes.numerator).rjust(7, '0')
        entier, dec = chiffres[:-6].lstrip('0') or '0', chiffres[-6:].rstrip('0')
        return ('-' if x < 0 else '') + entier + ('{,}' + dec if dec else '')
    if x.denominator == 1:
        return str(x.numerator)
    s = '-' if x < 0 else ''
    return f'{s}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def domaine(expr, env):
    expr = re.sub(r'\{\{eval:(.*?)\}\}', lambda m: str(ev(m.group(1), env)), expr)
    if expr.startswith('eval:'):
        return [ev(expr[5:], env)]
    if '..' in expr:
        lo, hi = expr.split('..')
        return [Fraction(i) for i in range(int(ev(lo, env)), int(ev(hi, env)) + 1)]
    if '|' in expr:
        return [Fraction(x) for x in expr.split('|')]
    return [ev(expr, env)]


def condition(c, env):
    c = re.sub(r'(?<![<>!=])=(?!=)', '==', c)
    return bool(ev_bool(c, env))


def ev_bool(c, env):
    e = c.replace('^', '**')
    ns = {'gcd': lambda x, y: math.gcd(int(x), int(y))}
    ns.update({k: Fraction(v) for k, v in env.items()})
    return eval(e, ns)


def tirages(variation):
    noms = variation['variables']

    def rec(i, env):
        if i == len(noms):
            if all(condition(c, env) for c in variation.get('conditions', [])):
                yield dict(env)
            return
        for x in domaine(noms[i]['expression'], env):
            env[noms[i]['name']] = x
            yield from rec(i + 1, env)
        env.pop(noms[i]['name'], None)

    yield from rec(0, {})


def verifier(modeles):
    total = 0
    for id8, vi, _, cases in ENTREES:
        v = modeles[id8]['variations'][vi]
        n = 0
        for env in tirages(v):
            n += 1
            for ci, erreurs in cases.items():
                juste = valeur(v['blanks'][ci]['expectedAnswer'], env)
                for tmpl, _, label, *_ in erreurs:
                    if valeur(tmpl, env) == juste:
                        raise SystemExit(f'{id8} v{vi + 1} case {ci + 1} « {label} » égale la réponse sur {env}')
        total += n
        print(f'{id8} v{vi + 1} : {n} tirages, aucune erreur égale à la réponse')
    print(total, 'tirages parcourus')


def main():
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    modeles = {}
    for id8 in par_id:
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            modeles[id8] = json.load(f)
    if '--verifier' in sys.argv:
        verifier(modeles)
        return
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        m = modeles[id8]
        source = copy.deepcopy(m)
        for _, vi, variables, cases in entrees:
            v = m['variations'][vi]
            env = {k: Fraction(x) for k, x in variables.items()}
            dec = [';d}}' in b['expectedAnswer'] for b in v['blanks']]
            justes = [latex(valeur(b['expectedAnswer'], env), d) for b, d in zip(v['blanks'], dec)]
            for ci, erreurs in cases.items():
                if source['variations'][vi]['blanks'][ci].get('expectedErrors'):
                    raise SystemExit(f'{id8} v{vi + 1} case {ci + 1} : erreurs déjà prévues')
                vals = [valeur(b['expectedAnswer'], env) for b in v['blanks']][ci:ci + 1]
                deja = v['blanks'][ci].setdefault('expectedErrors', [])
                for tmpl, msg, label, *rendu in erreurs:
                    x = valeur(tmpl, env)
                    if x in vals:
                        raise SystemExit(f'{id8} v{vi + 1} « {label} » : valeur déjà prise sous les variables '
                                         'de la spec')
                    vals.append(x)
                    deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = latex(x, dec[ci])
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} » ({variables})', 'variationIndex': vi,
                        'variables': {k: str(x) for k, x in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect',
                                     'expectedErrorMessage': rendu[0] if rendu else RENDUS.get((id8, vi, msg), msg)}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(x) for k, x in variables.items()}, 'answers': justes,
                'expected': {'status': 'correct'}})
        texte = json.dumps(m, ensure_ascii=False, indent=2).replace("\\'", "'")
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            f.write(texte + '\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


if __name__ == '__main__':
    main()
