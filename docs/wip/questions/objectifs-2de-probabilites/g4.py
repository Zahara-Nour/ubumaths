"""Écrit les 7 modèles neufs du groupe « Arbres pondérés » (objectifs 21 à 25), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-probabilites/g4.py scripts/questions/2de-objectifs-probabilites-arbres
"""
import sys

from commun import DECIMAL, FORME, case, dossier, err, qcm, var, variation

modele = dossier(sys.argv[1])
ARBRES = 'Probabilités > Probabilités conditionnelles > arbres pondérés'


def arbre(racines):
    """`racines` : [(nom, poids, [(nom, poids), …]), …]."""
    return '```probtree\n' + ''.join('%s:%s\n' % (n, p) + ''.join('  %s:%s\n' % f for f in fils) for n, p, fils in racines) + '```'


def dix(x):
    """Un nombre de dixièmes, sur une branche."""
    return '0.{{%s}}' % x if x.isalpha() else '0.{{eval:%s}}' % x


ABC = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
CLUB = ('Dans un club, on choisit un adhérent au hasard. On note $F$ l\'évènement « c\'est une fille », $G$ « c\'est un garçon » et $C$ « l\'adhérent fait de la compétition ».\n\n'
        + arbre([('F', dix('a'), [('C', dix('b')), ('\\overline{C}', dix('10-b'))]), ('G', dix('10-a'), [('C', dix('c')), ('\\overline{C}', dix('10-c'))])]))

# --- Objectif 21 : quelle probabilité est écrite sur une branche ------------------------------------------------------------
H21 = 'D\'où part la branche ? Ce que l\'on a déjà parcouru est ce que l\'on sait déjà.'
ET = 'La branche part d\'un groupe déjà choisi : son nombre est une part de ce groupe, pas de tous les adhérents.'
INVERSE = 'Tu as inversé : le groupe de départ est celui d\'où part la branche.'
TOUS = 'Ce nombre concerne un seul groupe, celui d\'où part la branche.'


def branche(x, depart, arrivee, phrases, erreurs, etape, conditions=()):
    return qcm(CLUB + '\n\nQue signifie le nombre $0{,}{{%s}}$ écrit sur la branche qui va de %s à %s ?' % (x, depart, arrivee) if x.isalpha() else
               CLUB + '\n\nQue signifie le nombre $0{,}{{eval:%s}}$ écrit sur la branche qui va de %s à %s ?' % (x, depart, arrivee), phrases, 0, erreurs, [etape], H21, ABC, conditions, melanger=True)


modele('O21b-en-situation', 'Dire quelle probabilité est écrite sur une branche : cas 2', 'Choisir la phrase juste, en situation.', ARBRES, '2-398',
       [branche('b', '$F$', '$C$', ['${{b}}0\\,\\%$ des filles font de la compétition.', '${{b}}0\\,\\%$ des adhérents sont des filles qui font de la compétition.', '${{b}}0\\,\\%$ des adhérents en compétition sont des filles.', '${{b}}0\\,\\%$ des adhérents font de la compétition.'], {1: ET, 2: INVERSE, 3: TOUS},
                'La branche part de $F$ : parmi les filles, ${{b}}0\\,\\%$ font de la compétition. La branche porte donc $P_{F}(C)$, soit ${{eval:b/10;d}}$ ici.'),
        branche('10-c', '$G$', '$\\overline{C}$', ['${{eval:100-10*c}}\\,\\%$ des garçons ne font pas de compétition.', '${{eval:100-10*c}}\\,\\%$ des adhérents sont des garçons sans compétition.', '${{eval:100-10*c}}\\,\\%$ des adhérents sans compétition sont des garçons.', '${{eval:100-10*c}}\\,\\%$ des garçons font de la compétition.'],
                {1: ET, 2: INVERSE, 3: 'La barre désigne le contraire : ces garçons ne font pas de compétition.'},
                'La branche part de $G$ : parmi les garçons, ${{eval:100-10*c}}\\,\\%$ ne font pas de compétition. C\'est $P_G(\\overline{C})$.', ['c != 5']),
        branche('a', 'la racine', '$F$', ['${{a}}0\\,\\%$ des adhérents sont des filles.', '${{a}}0\\,\\%$ des filles font de la compétition.', '${{a}}0\\,\\%$ des adhérents en compétition sont des filles.', '${{a}}0\\,\\%$ des adhérents sont des filles qui font de la compétition.'],
                {1: 'Cette part se lit sur une branche qui part de F.', 2: 'La branche part de la racine : elle concerne tous les adhérents.', 3: 'La branche s\'arrête à F : elle ne dit rien de la compétition.'},
                'La branche part de la racine : parmi tous les adhérents, ${{a}}0\\,\\%$ sont des filles. C\'est $P(F)$.')],
       [{'a': 4, 'b': 3, 'c': 6}] * 3, delay=60)

# --- Objectif 22 : la probabilité qui manque --------------------------------------------------------------------------------------
H22 = 'Combien vaut la somme des probabilités des branches qui partent d\'un même point ?'
SOMME = 'C\'est la somme des autres branches : retire-la de 1.'
UNE = 'Trois branches partent de ce point : tu en as oublié une.'
modele('O22b-trois-branches', 'Trouver la probabilité qui manque sur une branche : cas 2', 'Un nœud à trois branches.', ARBRES, '2-398',
       [variation('Un magasin vend des vélos de trois marques, $A$, $B$ et $C$. Certains ont un défaut ($D$).\n\n' + arbre([('A', '0.{{a}}', [('D', '0.0{{r}}'), ('\\overline{D}', '0.9{{eval:10-r}}')]), ('B', '0.{{b}}', [('D', '0.0{{s}}'), ('\\overline{D}', '0.9{{eval:10-s}}')]), ('C', '?', [('D', '0.0{{t}}'), ('\\overline{D}', '0.9{{eval:10-t}}')])])
                  + '\n\n' + DECIMAL + '\n\n$P(C)=?$', [var('a', '11..49'), var('b', '11..39'), var('r', '1..9'), var('s', '1..9'), var('t', '1..9')],
                  [case('{{eval:(100-a-b)/100;d}}', [err('{{eval:(a+b)/100;d}}', 'Somme donnée', SOMME), err('{{eval:(100-b)/100;d}}', 'Une branche oubliée', UNE), err('1/3', 'Une marque sur trois', 'Les trois marques n\'ont pas la même probabilité : l\'arbre le montre.')])],
                  ['Trois branches partent de la racine : la somme de leurs probabilités est égale à $1$.', '$P(C)=1-{{eval:a/100;d}}-{{eval:b/100;d}}={{eval:(100-a-b)/100;d}}$.'], H22, ['a+b != 50', 'mod(a,10) != 0', 'mod(b,10) != 0']),
        variation('On choisit un lycéen au hasard. On note $S$ « il est en Seconde », $M$ « il vient à pied », $B$ « il vient en bus » et $V$ « il vient à vélo ».\n\n' + arbre([('S', '0.{{a}}', [('M', '0.{{b}}'), ('B', '?'), ('V', '0.{{c}}')]), ('\\overline{S}', '0.{{eval:10-a}}', [('M', '0.{{g}}'), ('B', '0.{{h}}'), ('V', '0.{{eval:10-g-h}}')])])
                  + '\n\n' + DECIMAL + '\n\n$P_S(B)=?$', [var('a', '3..7'), var('b', '1..5'), var('c', '1..4'), var('g', '1..5'), var('h', '1..4')],
                  [case('{{eval:(10-b-c)/10;d}}', [err('{{eval:(b+c)/10;d}}', 'Somme donnée', SOMME), err('{{eval:(10-b)/10;d}}', 'Une branche oubliée', UNE), err('{{eval:h/10;d}}', 'Autre groupe', 'Tu as recopié la probabilité du bus pour les élèves qui ne sont pas en Seconde.')])],
                  ['Trois branches partent de $S$ : la somme de leurs probabilités est égale à $1$.', '$P_S(B)=1-0{,}{{b}}-0{,}{{c}}={{eval:(10-b-c)/10;d}}$.'], H22, ['b+c != 5', 'h != 10-b-c', 'h != b+c', 'h != 10-b'])],
       [{'a': 45, 'b': 32, 'r': 3, 's': 5, 't': 2}, {'a': 4, 'b': 3, 'c': 1, 'g': 4, 'h': 3}], delay=45)

# --- Objectif 23 : probabilité d'un chemin ------------------------------------------------------------------------------------------
H23 = 'Quel chemin de l\'arbre correspond à la phrase ? Que fait-on des probabilités de ses branches ?'
ADD = 'Tu as additionné : le long d\'un chemin, les probabilités se multiplient.'
SECONDE = 'Tu as gardé seulement la deuxième branche : le chemin en a deux.'
CHEMIN = 'Tu as pris un autre chemin : relis la phrase.'


def chemin(phrase, x, y, x2, y2, trajet, conditions):
    p = '({x})*({y})/100'.format(x=x, y=y)
    return variation(CLUB + '\n\n' + FORME + '\n\nLa probabilité que ce soit %s est $?$.' % phrase, ABC,
                     [case('{{eval:%s}}' % p, [err('{{eval:((%s)+(%s))/10}}' % (x, y), 'Somme au lieu du produit', ADD), err('{{eval:(%s)/10}}' % y, 'Deuxième branche seule', SECONDE), err('{{eval:(%s)*(%s)/100}}' % (x2, y2), 'Autre chemin', CHEMIN)])],
                     ['Le chemin est %s. On multiplie les probabilités de ses branches.' % trajet, '${{eval:(%s)/10;d}}\\times{{eval:(%s)/10;d}}={{eval:%s;d}}$.' % (x, y, p)], H23,
                     ['(%s)*(%s) - (%s)*(%s) != 0' % (x, y, x2, y2), '(%s)*(%s) - 10*(%s) != 0' % (x2, y2, y), '(%s)*(%s) - 10*((%s)+(%s)) != 0' % (x2, y2, x, y)] + conditions)


modele('O23b-en-situation', 'Calculer la probabilité d\'un chemin : cas 2', 'La question est posée par une phrase, sans notation.', ARBRES, '2-399',
       [chemin('une fille qui fait de la compétition', 'a', 'b', '10-a', 'c', '$F$ puis $C$', []),
        chemin('un garçon qui fait de la compétition', '10-a', 'c', 'a', 'b', '$G$ puis $C$', []),
        chemin('une fille qui ne fait pas de compétition', 'a', '10-b', 'a', 'b', '$F$ puis $\\overline{C}$', ['b != 5'])],
       [{'a': 4, 'b': 3, 'c': 6}] * 3, delay=60)

# --- Objectif 24 : retrouver la probabilité d'une branche ----------------------------------------------------------------------------
H24 = 'La probabilité du chemin est le produit de ses deux branches. L\'une est connue : comment trouver l\'autre ?'
PRODUIT = 'Tu as multiplié : le produit des deux branches est déjà donné, c\'est la probabilité du chemin.'
RECOPIE = 'C\'est la probabilité de tout le chemin, pas celle de la branche.'
MOINS = 'Tu as soustrait : le long d\'un chemin, les probabilités se multiplient.'


def retrouver(texte, connue, cherchee, etape, conditions=()):
    """Branches en dixièmes : `connue` × `cherchee` = le chemin."""
    k, x = connue, cherchee
    return variation(texte, ABC, [case('{{eval:%s/10;d}}' % x, [err('{{eval:%s*%s*%s/1000;d}}' % (k, k, x), 'Multiplication', PRODUIT), err('{{eval:%s*%s/100;d}}' % (k, x), 'Probabilité du chemin', RECOPIE), err('{{eval:(10*%s-%s*%s)/100;d}}' % (k, k, x), 'Soustraction', MOINS)])],
                     [etape, 'On divise : ${{eval:%s*%s/100;d}}\\div0{,}{{%s}}={{eval:%s/10;d}}$.' % (k, x, k, x)], H24, ['10*%s-2*%s*%s != 0' % (k, k, x), '10*%s-%s*%s-10*%s != 0' % (k, k, x, x)] + list(conditions))


def simple(p, q):
    return arbre([('A', p, [('B', q), ('\\overline{B}', '')]), ('\\overline{A}', '', [('B', ''), ('\\overline{B}', '')])]).replace(':\n', ':?\n')


modele('O24a-second-niveau', 'Retrouver la probabilité d\'une branche : cas 1', 'La branche cherchée est au second niveau.', ARBRES, '2-397',
       [retrouver('On considère cet arbre pondéré, où des probabilités sont effacées.\n\n' + simple('0.{{a}}', '?') + '\n\nOn sait que $P(A\\cap B)={{eval:a*b/100;d}}$. ' + DECIMAL + '\n\n$P_A(B)=?$', 'a', 'b', '$P(A\\cap B)=P(A)\\times P_A(B)$, donc ${{eval:a*b/100;d}}=0{,}{{a}}\\times P_A(B)$.'),
        retrouver('Dans une ville, la probabilité qu\'un foyer ait un chien est $0{,}{{a}}$. La probabilité qu\'il ait un chien et un jardin est ${{eval:a*b/100;d}}$. On note $C$ l\'évènement « le foyer a un chien » et $J$ l\'évènement « le foyer a un jardin ».\n\n' + simple('0.{{a}}', '?').replace('\\overline{A}', '\\overline{C}').replace('\nA:', '\nC:').replace('\\overline{B}', '\\overline{J}').replace('  B:', '  J:') + '\n\n' + DECIMAL + '\n\n$P_C(J)=?$', 'a', 'b',
                  'Le chemin passe par $C$ puis $J$ : ${{eval:a*b/100;d}}=0{,}{{a}}\\times P_C(J)$.')],
       [{'a': 4, 'b': 3, 'c': 6}] * 2, delay=75)
modele('O24b-premier-niveau', 'Retrouver la probabilité d\'une branche : cas 2', 'La branche cherchée est au premier niveau.', ARBRES, '2-397',
       [retrouver('On considère cet arbre pondéré, où des probabilités sont effacées.\n\n' + simple('?', '0.{{b}}') + '\n\nOn sait que $P(A\\cap B)={{eval:a*b/100;d}}$. ' + DECIMAL + '\n\n$P(A)=?$', 'b', 'a', '$P(A\\cap B)=P(A)\\times P_A(B)$, donc ${{eval:a*b/100;d}}=P(A)\\times0{,}{{b}}$.'),
        retrouver('Un jeu a deux niveaux. Un joueur qui réussit le niveau $1$ réussit ensuite le niveau $2$ avec la probabilité $0{,}{{b}}$. La probabilité de réussir les deux niveaux est ${{eval:a*b/100;d}}$. On note $A$ l\'évènement « réussir le niveau $1$ » et $B$ l\'évènement « réussir le niveau $2$ ».\n\n' + simple('?', '0.{{b}}') + '\n\n' + DECIMAL + '\n\n$P(A)=?$', 'b', 'a',
                  'Le chemin passe par $A$ puis $B$ : ${{eval:a*b/100;d}}=P(A)\\times0{,}{{b}}$.')],
       [{'a': 4, 'b': 3, 'c': 6}] * 2, delay=75)

# --- Objectif 25 : deux tirages à la suite ---------------------------------------------------------------------------------------------
RV = [var('r', '2..7'), var('v', '2..7'), var('n', 'eval:r+v')]
UN = 'C\'est la probabilité d\'un seul tirage : il y en a deux.'
PLUS = 'Tu as additionné : pour deux tirages à la suite, les probabilités se multiplient.'
H25A = 'Le premier jeton n\'est pas remis : que contient le sac au second tirage ?'
H25B = 'La boule est remise : que contient l\'urne au second tirage ?'
modele('O25b-sans-remise', 'Calculer une probabilité quand on fait deux tirages à la suite : cas 1', 'Sans remise, un seul chemin.', ARBRES, '2-391',
       [variation('Un sac contient ${{r}}$ jetons rouges et ${{v}}$ jetons verts. On tire un jeton au hasard, on le garde, puis on en tire un second. ' + FORME + '\n\nLa probabilité de tirer deux jetons rouges est $?$.', RV,
                  [case('{{eval:r*(r-1)/(n*(n-1))}}', [err('{{eval:r*r/(n*n)}}', 'Avec remise', 'Le premier jeton n\'est pas remis : au second tirage, le sac a changé.'), err('{{eval:r/n}}', 'Un seul tirage', UN), err('{{eval:r*(r-1)/(n*n)}}', 'Total inchangé', 'Il manque aussi un jeton dans le total au second tirage.')])],
                  ['Premier tirage : ${{r}}$ rouges sur ${{n}}$. Second tirage : il reste ${{eval:r-1}}$ rouge{{if:r>2|s|}} sur ${{eval:n-1}}$ jetons.', '$\\dfrac{ {{r}} }{ {{n}} }\\times\\dfrac{ {{eval:r-1}} }{ {{eval:n-1}} }={{eval:r*(r-1)/(n*(n-1))}}$.'], H25A),
        variation('Un sac contient ${{r}}$ jetons rouges et ${{v}}$ jetons verts. On tire un jeton au hasard, on le garde, puis on en tire un second. ' + FORME + '\n\nLa probabilité de tirer un rouge, puis un vert, est $?$.', RV,
                  [case('{{eval:r*v/(n*(n-1))}}', [err('{{eval:r*v/(n*n)}}', 'Avec remise', 'Le premier jeton n\'est pas remis : au second tirage, il en reste un de moins.'), err('{{eval:r*(v-1)/(n*(n-1))}}', 'Mauvaise couleur retirée', 'Le jeton retiré est rouge : le nombre de verts n\'a pas changé.'), err('{{eval:r/n}}', 'Un seul tirage', UN)])],
                  ['Premier tirage : ${{r}}$ rouges sur ${{n}}$. Second tirage : ${{v}}$ verts sur ${{eval:n-1}}$ jetons.', '$\\dfrac{ {{r}} }{ {{n}} }\\times\\dfrac{ {{v}} }{ {{eval:n-1}} }={{eval:r*v/(n*(n-1))}}$.'], H25A)],
       [{'r': 5, 'v': 3}, {'r': 4, 'v': 3}], delay=90)
modele('O25c-avec-remise', 'Calculer une probabilité quand on fait deux tirages à la suite : cas 2', 'Avec remise, un seul chemin.', ARBRES, '2-391',
       [variation('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, on la remet, puis on en tire une seconde. ' + FORME + '\n\nLa probabilité de tirer une rouge, puis une verte, est $?$.', RV,
                  [case('{{eval:r*v/(n*n)}}', [err('{{eval:r*v/(n*(n-1))}}', 'Sans remise', 'La première boule est remise : au second tirage, l\'urne n\'a pas changé.'), err('1', 'Somme', PLUS), err('{{eval:r/n}}', 'Un seul tirage', UN)])],
                  ['La boule est remise : l\'urne est la même aux deux tirages.', '$\\dfrac{ {{r}} }{ {{n}} }\\times\\dfrac{ {{v}} }{ {{n}} }={{eval:r*v/(n*n)}}$.'], H25B),
        variation('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, on la remet, puis on en tire une seconde. ' + FORME + '\n\nLa probabilité de tirer deux boules rouges est $?$.', RV,
                  [case('{{eval:r*r/(n*n)}}', [err('{{eval:r*(r-1)/(n*(n-1))}}', 'Sans remise', 'La première boule est remise : au second tirage, l\'urne n\'a pas changé.'), err('{{eval:2*r/n}}', 'Somme', PLUS), err('{{eval:r/n}}', 'Un seul tirage', UN)])],
                  ['La boule est remise : l\'urne est la même aux deux tirages.', '$\\dfrac{ {{r}} }{ {{n}} }\\times\\dfrac{ {{r}} }{ {{n}} }={{eval:r*r/(n*n)}}$.'], H25B),
        variation('On lance deux fois un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. ' + FORME + '\n\nLa probabilité d\'obtenir $1$ au premier lancer, puis un autre nombre au second, est $?$.', [var('n', '4|6|8|10')],
                  [case('{{eval:(n-1)/(n*n)}}', [err('{{eval:1/n}}', 'Un seul lancer', 'C\'est la probabilité du premier lancer seulement : il y en a deux.'), err('{{eval:1/(n*n)}}', 'Deux fois 1', 'C\'est la probabilité d\'obtenir un aux deux lancers.'), err('1', 'Somme', PLUS.replace('tirages', 'lancers'))])],
                  ['Premier lancer : $\\dfrac{1}{ {{n}} }$. Second lancer : $\\dfrac{ {{eval:n-1}} }{ {{n}} }$.', '$\\dfrac{1}{ {{n}} }\\times\\dfrac{ {{eval:n-1}} }{ {{n}} }={{eval:(n-1)/(n*n)}}$.'], 'Le premier lancer change-t-il quelque chose au second ?')],
       [{'r': 5, 'v': 3}, {'r': 4, 'v': 3}, {'n': 6}], delay=75)
