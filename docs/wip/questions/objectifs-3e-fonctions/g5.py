"""Groupe « Blocs personnalisés en Scratch » : O17a, O17b, O18a, O18b.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions/g5.py scripts/questions/3e-objectifs-fonctions-blocs
"""
import sys

from base3 import *  # noqa: F403

modele = groupe(sys.argv[1], BLOCS, N3)
ALGO = {'intent': 'algorithm'}
DRAPEAU = 'quand le drapeau vert pressé\n'


def scratch(*lignes):
    return '```scratch\n' + '\n'.join(lignes) + '\n```'


UTILISE = 'Ce programme utilise un bloc personnalisé « %s ».\n\n'
H17 = 'À chaque appel du bloc, le nombre donné remplace le paramètre dans la définition.'
DIT = '\n\nLe lutin dit $?$.'
NONAPP = err('{{k}}', 'Bloc non appliqué', 'Tu as recopié le nombre donné au bloc : le lutin dit le résultat du calcul.')
modele('O17a-bloc-calcule', 'Prévoir ce que fait un bloc personnalisé : cas 1', 'Le bloc calcule un nombre.', '3-050',
       [variation(UTILISE % 'prix' + scratch('définir prix (n)', 'mettre [p v] à ((({{a}}) * (n)) + ({{b}}))', '', DRAPEAU + 'prix ({{k}})', 'dire (p)') + DIT, [var('a', '2..9'), var('b', '2..9'), var('k', '3..9')],
                  [case('{{eval:a*k+b}}', [err('{{eval:a*(k+b)}}', 'Priorités', 'Le bloc calcule d\'abord le produit, puis il ajoute ${{b}}$.'), err('{{eval:a*k}}', 'Ajout oublié', 'Le bloc ajoute aussi ${{b}}$ après la multiplication.'), NONAPP])],
                  ['« prix ({{k}}) » remplace $n$ par ${{k}}$ dans la définition du bloc.', 'Le bloc calcule ${{a}}\\times{{k}}+{{b}}={{eval:a*k+b}}$, et le lutin dit ${{eval:a*k+b}}$.'], H17, differents('a*k+b', 'a*(k+b)', 'a*k', 'k')),
        variation(UTILISE % 'f' + scratch('définir f (x)', 'mettre [r v] à (((x) * (x)) - ({{c}}))', '', DRAPEAU + 'f ({{k}})', 'dire (r)') + DIT, [var('c', '1..9'), var('k', '3..9')],
                  [case('{{eval:k*k-c}}', [err('{{eval:2*k-c}}', 'Double au lieu du carré', 'Le bloc multiplie le nombre par lui-même : c\'est son carré, pas son double.'), err('{{eval:k*k}}', 'Soustraction oubliée', 'Le bloc soustrait encore ${{c}}$ après la multiplication.'), NONAPP])],
                  ['« f ({{k}}) » remplace $x$ par ${{k}}$ dans la définition du bloc.', 'Le bloc calcule ${{k}}\\times{{k}}-{{c}}={{eval:k*k-c}}$, et le lutin dit ${{eval:k*k-c}}$.'], H17, differents('k*k-c', '2*k-c', 'k*k', 'k')),
        variation(UTILISE % 'gagne' + scratch('définir gagne (n)', 'ajouter ((2) * (n)) à [score v]', '', DRAPEAU + 'mettre [score v] à ({{s}})', 'gagne ({{k}})', 'gagne ({{m}})', 'dire (score)') + DIT, [var('s', '5..20'), var('k', '3..9'), var('m', '3..9')],
                  [case('{{eval:s+2*k+2*m}}', [err('{{eval:s+k+m}}', 'Double oublié', 'Le bloc ajoute le double du nombre donné, pas le nombre lui-même.'), err('{{eval:2*k+2*m}}', 'Score de départ oublié', 'Le score ne part pas de zéro : regarde la première instruction du programme.'), err('{{eval:s+2*m}}', 'Un seul appel', 'Le bloc est appelé deux fois : le premier appel compte aussi.')])],
                  ['Au départ, le score est ${{s}}$.', 'Le premier appel ajoute $2\\times{{k}}={{eval:2*k}}$, le second ajoute $2\\times{{m}}={{eval:2*m}}$.', 'Le lutin dit ${{s}}+{{eval:2*k}}+{{eval:2*m}}={{eval:s+2*k+2*m}}$.'],
                  H17, ['k != m'] + differents('s+2*k+2*m', 's+k+m', '2*k+2*m', 's+2*m'))],
       [{'a': 3, 'b': 4, 'k': 6}, {'c': 3, 'k': 4}, {'s': 10, 'k': 3, 'm': 5}], options=ALGO, delay=60)

TRACE = '\n\nLe stylo trace en tout $?$ pas.'
H17B = 'Calcule d\'abord la longueur tracée par un seul appel du bloc.'
STYLO = 'stylo en position d\'écriture'
modele('O17b-bloc-dessine', 'Prévoir ce que fait un bloc personnalisé : cas 2', 'Le bloc dessine une figure.', '3-050',
       [variation(UTILISE % 'triangle' + scratch('définir triangle (côté)', 'répéter (3) fois', 'avancer de (côté) pas', 'tourner ↻ de (120) degrés', 'fin', '', DRAPEAU + STYLO, 'triangle ({{a}})', 'triangle ({{b}})') + TRACE,
                  [var('u', '2..6'), var('w', '2..6'), var('a', 'eval:10*u'), var('b', 'eval:10*w')],
                  [case('{{eval:3*a+3*b}}', [err('{{eval:a+b}}', 'Un côté par triangle', 'Tu as compté un seul côté par triangle : le bloc en trace trois.'), err('{{eval:3*a}}', 'Premier triangle seul', 'Le bloc est appelé deux fois : compte les deux triangles.'), err('{{eval:3*b}}', 'Second triangle seul', 'Le bloc est appelé deux fois : compte les deux triangles.')])],
                  ['Le premier triangle mesure $3\\times{{a}}={{eval:3*a}}$ pas de tour, le second mesure $3\\times{{b}}={{eval:3*b}}$ pas.', 'En tout, le stylo trace ${{eval:3*a}}+{{eval:3*b}}={{eval:3*a+3*b}}$ pas.'], H17B, differents('3*a+3*b', 'a+b', '3*a', '3*b')),
        variation(UTILISE % 'marche' + scratch('définir marche (h)', 'avancer de (h) pas', 'tourner ↻ de (90) degrés', 'avancer de ({{l}}) pas', 'tourner ↺ de (90) degrés', '', DRAPEAU + STYLO, 'répéter ({{n}}) fois', 'marche ({{h}})', 'fin') + TRACE,
                  [var('n', '3..8'), var('u', '1..4'), var('w', '1..5'), var('h', 'eval:10*u'), var('l', 'eval:10*w')],
                  [case('{{eval:n*(h+l)}}', [err('{{eval:h+l}}', 'Une seule marche', 'C\'est la longueur d\'une seule marche : la boucle appelle le bloc ${{n}}$ fois.'), err('{{eval:n*h}}', 'Moitié de la marche', 'Dans le bloc, le lutin avance deux fois : compte les deux longueurs.'), err('{{eval:n*h+l}}', 'Seconde longueur comptée une fois', 'Les deux longueurs du bloc sont tracées à chaque appel.')])],
                  ['Un appel de « marche » trace ${{h}}+{{l}}={{eval:h+l}}$ pas.', 'La boucle appelle le bloc ${{n}}$ fois : ${{n}}\\times{{eval:h+l}}={{eval:n*(h+l)}}$ pas.'], H17B, ['h != l'] + differents('n*(h+l)', 'h+l', 'n*h', 'n*h+l')),
        variation(UTILISE % 'carré' + scratch('définir carré (côté)', 'répéter (4) fois', 'avancer de (côté) pas', 'tourner ↻ de (90) degrés', 'fin', '', DRAPEAU + STYLO, 'carré ({{a}})', 'carré (({{a}}) + ({{b}}))') + TRACE,
                  [var('u', '2..6'), var('a', 'eval:10*u'), var('b', '5|10|15')],
                  [case('{{eval:8*a+4*b}}', [err('{{eval:2*a+b}}', 'Un côté par carré', 'Tu as compté un seul côté par carré : le bloc en trace quatre.'), err('{{eval:4*a+4*b}}', 'Second carré seul', 'Le bloc est appelé deux fois : compte les deux carrés.'), err('{{eval:8*a}}', 'Même côté pour les deux', 'Le second carré est plus grand : son côté est ${{a}}+{{b}}$ pas.')])],
                  ['Le premier carré a un côté de ${{a}}$ pas : il mesure $4\\times{{a}}={{eval:4*a}}$ pas de tour.', 'Le second a un côté de ${{a}}+{{b}}={{eval:a+b}}$ pas : il mesure $4\\times{{eval:a+b}}={{eval:4*(a+b)}}$ pas de tour.', 'En tout, le stylo trace ${{eval:4*a}}+{{eval:4*(a+b)}}={{eval:8*a+4*b}}$ pas.'], H17B, differents('8*a+4*b', '2*a+b', '4*a+4*b', '8*a'))],
       [{'u': 3, 'w': 5}, {'n': 5, 'u': 2, 'w': 3}, {'u': 3, 'b': 10}], options=ALGO, delay=75)

# --- O18 : compléter un bloc ------------------------------------------------------------------------------------
AB = '\n\nIl faut remplacer $a$ et $b$ par : $a=?$ et $b=?$'
H18 = 'Fais le calcul à la main pour un nombre simple, puis compare avec le bloc.'


def ech(autre, message):
    return err('{{%s}}' % autre, 'Nombres échangés', message)


modele('O18a-completer-bloc-calcul', 'Compléter un bloc personnalisé : cas 1', 'Le bloc calcule une grandeur.', '3-050',
       [variation('Une place de cinéma coûte ${{p}}$ €, et on paie ${{c}}$ € de frais une seule fois. Le bloc « prix » doit calculer le prix, en euros, de $n$ places.\n\n' + scratch('définir prix (n)', 'mettre [total v] à (((a) * (n)) + (b))') + AB, [var('p', '6..12'), var('c', '2..5')],
                  [case('{{p}}', [ech('c', 'Les frais se paient une seule fois : ils ne sont pas multipliés par $n$.'), err('{{eval:p+c}}', 'Frais à chaque place', 'Les frais se paient une seule fois : ils ne s\'ajoutent pas au prix de chaque place.')]), case('{{c}}', [ech('p', 'Le prix d\'une place se multiplie par le nombre de places : il ne s\'ajoute pas une seule fois.')])],
                  ['On paie ${{p}}$ € par place : ce nombre multiplie $n$, donc $a={{p}}$.', 'On ajoute les frais une seule fois, donc $b={{c}}$.'], H18, differents('p', 'c', 'p+c')),
        variation('Un réservoir contient ${{v}}$ litres d\'eau et perd ${{r}}$ litres par minute. Le bloc « reste » doit calculer le volume d\'eau, en litres, au bout de $t$ minutes.\n\n' + scratch('définir reste (t)', 'mettre [volume v] à ((a) - ((b) * (t)))') + AB, [var('m', '5..20'), var('v', 'eval:10*m'), var('r', '2..9')],
                  [case('{{v}}', [ech('r', 'On part du volume de départ, puis on retire l\'eau perdue.')]), case('{{r}}', [ech('v', 'Ce qui se multiplie par le temps, c\'est l\'eau perdue chaque minute.')])],
                  ['On part de ${{v}}$ litres, donc $a={{v}}$.', 'On retire ${{r}}$ litres par minute : ce nombre multiplie $t$, donc $b={{r}}$.'], H18, differents('v', 'r')),
        variation('Un programme de calcul demande d\'ajouter ${{c}}$ au nombre choisi, puis de multiplier le résultat par ${{p}}$. Le bloc « calcul » doit faire ce programme.\n\n' + scratch('définir calcul (x)', 'mettre [r v] à ((a) * ((x) + (b)))') + AB, [var('c', '2..9'), var('p', '2..9')],
                  [case('{{p}}', [ech('c', 'Dans le bloc, $a$ multiplie toute la somme : relis l\'ordre des calculs.')]), case('{{c}}', [ech('p', 'Dans le bloc, $b$ s\'ajoute au nombre choisi : relis l\'ordre des calculs.')])],
                  ['On ajoute d\'abord ${{c}}$ au nombre choisi, donc $b={{c}}$.', 'On multiplie ensuite toute la somme par ${{p}}$, donc $a={{p}}$.'], H18, differents('c', 'p'))],
       [{'p': 7, 'c': 2}, {'m': 12, 'r': 4}, {'c': 5, 'p': 3}], options=ALGO, delay=60)

H18B = 'Quand le lutin a fait tout le tour de la figure, il a tourné de $360$ degrés en tout.'


def polygone(phrase, nom, n, tour, variables, conditions=None):
    """`n` : nombre de côtés ; `tour` : angle dont le lutin tourne à chaque sommet."""
    return variation(phrase + '\n\n' + scratch('définir %s (côté)' % nom, 'répéter (a) fois', 'avancer de (côté) pas', 'tourner ↻ de (b) degrés', 'fin') + AB, variables,
                     [case(n, [err(tour, 'Angle au lieu du nombre de tours', 'Le nombre $a$ compte les répétitions : une par côté.'), err('360', 'Tour complet au lieu du nombre de tours', 'Le nombre $a$ compte les répétitions : une par côté.')]),
                      case(tour, [err('{{eval:180-%s}}' % tour.strip('{}').replace('eval:', ''), 'Angle de la figure', 'C\'est l\'angle à l\'intérieur de la figure : le lutin tourne de l\'angle extérieur.'), err('360', 'Tour complet', 'C\'est l\'angle du tour complet : il se partage entre tous les sommets.')])],
                     ['La figure a $%s$ côtés, donc $a=%s$.' % (n, n), 'En tout, le lutin tourne de $360$ degrés, en $%s$ fois : $360\\div%s=%s$, donc $b=%s$.' % (n, n, tour, tour)], H18B, conditions)


modele('O18b-completer-bloc-polygone', 'Compléter un bloc personnalisé : cas 2', 'Le bloc dessine un polygone régulier.', '3-050',
       [polygone('Le bloc « polygone » doit tracer un polygone régulier à ${{n}}$ côtés.', 'polygone', '{{n}}', '{{eval:360/n}}', [var('n', '5|6|8|9|10|12')]),
        polygone('Le bloc « triangle » doit tracer un triangle équilatéral.', 'triangle', '3', '{{t}}', [var('t', 'eval:120')])],
       [{'n': 6}, {}], options=ALGO, delay=60)
