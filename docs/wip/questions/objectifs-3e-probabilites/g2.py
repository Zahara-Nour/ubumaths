"""Écrit les 9 modèles neufs du groupe « Deux épreuves à la suite » (objectifs 6 à 9), 3e. Épreuves indépendantes seulement.

Usage : python3 docs/wip/questions/objectifs-3e-probabilites/g2.py scripts/questions/3e-objectifs-probabilites-deux-epreuves
"""
import sys

from briques_probas_3e import EVENEMENTS, FORME, FREQUENCES, case, distinctes, dossier, err, f, qcm, simplifiee, var, variation

modele = dossier(sys.argv[1])
EQUI = 'Probabilités > Expériences aléatoires > équiprobabilité'

# --- Objectif 6 : nombre d'issues ---------------------------------------------------------------------------------------------
T6 = 'Trouver le nombre d\'issues de deux épreuves : cas %d'
H6 = 'Imagine un tableau : les résultats de la première épreuve en lignes, ceux de la seconde en colonnes. Combien a-t-il de cases ?'
ADD = 'Tu as additionné : chaque résultat de la première épreuve peut aller avec tous ceux de la seconde.'
PREM = 'Tu as compté les résultats d\'une seule épreuve.'


def produit(enonce, a, b, variables, etape, conditions=()):
    return variation(enonce + '\n\nLe nombre d\'issues de cette expérience est $?$.', variables,
                     [case('{{eval:%s*%s}}' % (a, b), [err('{{eval:%s+%s}}' % (a, b), 'Nombres additionnés', ADD), err('{{eval:%s}}' % b, 'Une seule épreuve', PREM)])],
                     [etape, 'Il y a donc $%s\\times %s={{eval:%s*%s}}$ issues.' % ('{{eval:%s}}' % a, '{{eval:%s}}' % b, a, b)], H6, list(conditions) + distinctes('%s*%s' % (a, b), '%s+%s' % (a, b), b))


modele('O6a-deux-objets', T6 % 1, 'Deux objets différents.', EQUI, '3-033',
       [produit('On lance une pièce, puis un dé à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. On note le côté de la pièce et le nombre du dé.', '2', 'n', [var('n', '4|6|8|10|12|20')],
                'La pièce a $2$ résultats possibles. Pour chacun, le dé en a ${{n}}$.'),
        produit('À la cantine, un plateau surprise contient une entrée choisie au hasard parmi ${{e1}}$, et un dessert choisi au hasard parmi ${{n}}$.', 'e1', 'n', [var('e1', '3..7'), var('n', '3..8')],
                'Il y a ${{e1}}$ entrées possibles. Avec chacune, il y a ${{n}}$ desserts possibles.', ['e1 != n']),
        produit('On tire une boule dans une urne qui contient ${{k}}$ boules numérotées, puis on fait tourner une roue partagée en ${{n}}$ secteurs numérotés. On note les deux numéros.', 'k', 'n', [var('k', '3..9'), var('n', '4..10')],
                'L\'urne donne ${{k}}$ numéros possibles. Pour chacun, la roue en donne ${{n}}$.', ['k != n'])],
       [{'n': 8}, {'e1': 4, 'n': 5}, {'k': 7, 'n': 4}], delay=45)

ORDRE = 'Tu as confondu des issues comme (1 ; 2) et (2 ; 1) : le premier résultat et le second sont notés dans l\'ordre.'


def carre(enonce, etape, valeurs='4..9'):
    return variation(enonce + '\n\nLe nombre d\'issues de cette expérience est $?$.', [var('n', valeurs)],
                     [case('{{eval:n*n}}', [err('{{eval:2*n}}', 'Nombres additionnés', ADD), err('{{eval:n*(n+1)/2}}', 'Ordre oublié', ORDRE), err('{{n}}', 'Une seule épreuve', PREM)])],
                     [etape, 'Il y a donc ${{n}}\\times {{n}}={{eval:n*n}}$ issues.', 'Par exemple, $(1\\,;\\,2)$ et $(2\\,;\\,1)$ sont deux issues différentes.'], H6)


modele('O6b-deux-fois-le-meme', T6 % 2, 'Deux fois le même objet.', EQUI, '3-033',
       [carre('On lance deux fois un dé à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. On note les deux nombres dans l\'ordre.', 'Le premier lancer a ${{n}}$ résultats possibles. Pour chacun, le second en a aussi ${{n}}$.', '4|6|8|10|12'),
        carre('Une urne contient ${{n}}$ boules numérotées de $1$ à ${{n}}$. On tire une boule, on note son numéro, on la remet dans l\'urne, puis on en tire une seconde et on note son numéro à la suite.',
              'Le premier tirage a ${{n}}$ résultats possibles. La boule est remise : pour chacun, le second en a aussi ${{n}}$.'),
        carre('Une roue est partagée en ${{n}}$ secteurs numérotés de $1$ à ${{n}}$. On la fait tourner deux fois et on note les deux numéros dans l\'ordre.', 'Le premier tour a ${{n}}$ résultats possibles. Pour chacun, le second en a aussi ${{n}}$.')],
       [{'n': 6}, {'n': 5}, {'n': 8}], delay=45)

# --- Objectif 7 : calculer une probabilité -----------------------------------------------------------------------------------------
T7 = 'Calculer une probabilité avec deux épreuves : cas %d'
DES = 'On lance deux dés équilibrés à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. ' + FORME + '\n\n'
H7 = 'Fais un tableau : le premier dé en lignes, le second en colonnes. Combien de cases en tout ? Combien conviennent ?'
TOTAL = 'Le nombre total d\'issues n\'est pas une somme : chaque résultat du premier va avec tous ceux du second.'
NN = 'Le tableau des deux dés a ${{n}}\\times {{n}}={{eval:n*n}}$ cases, toutes de même chance.'


def fin(haut, bas):
    return 'La probabilité est $%s%s$.' % (f(haut, bas), simplifiee(haut, bas))


modele('O7a-deux-des', T7 % 1, 'Deux dés : somme, double, écart.', EQUI, '3-033',
       [variation(DES + 'La probabilité que la somme des deux nombres soit égale à ${{s}}$ est $?$.', [var('n', '4|6|8'), var('s', '3..15'), var('m', 'eval:min(s-1,2*n+1-s)')],
                  [case('{{eval:m/(n*n)}}', [err('{{eval:1/(2*n-1)}}', 'Sommes de même chance', 'Les sommes n\'ont pas toutes la même chance : certaines s\'obtiennent de plusieurs façons.'), err('{{eval:m/(2*n)}}', 'Total additionné', TOTAL),
                                             err('{{eval:1/(n*n)}}', 'Une seule façon', 'Il y a plusieurs façons d\'obtenir cette somme : compte-les toutes.')])],
                  [NN, 'La somme est égale à ${{s}}$ quand le premier dé donne un nombre de ${{eval:max(1,s-n)}}$ à ${{eval:min(n,s-1)}}$, le second donnant ce qui manque. Cela fait ${{m}}$ cases.', fin('m', 'n*n')], H7,
                  ['s < 2*n', 'm > 1'] + distinctes('m*(2*n-1)', 'n*n')),
        variation(DES + 'La probabilité d\'obtenir deux fois le même nombre est $?$.', [var('n', '4|6|8|10|12')],
                  [case('{{eval:1/n}}', [err('{{eval:1/(n*n)}}', 'Un seul double', 'C\'est la probabilité d\'un double précis : compte tous les doubles.'), err('1/2', 'Total additionné', TOTAL), err('{{eval:2/n}}', 'Deux dés, deux chances', 'Compte les cases du tableau : il y a un seul double par ligne.')])],
                  [NN, 'Il y a un double pour chaque nombre, donc ${{n}}$ doubles.', 'La probabilité est $\\dfrac{ {{n}} }{ {{eval:n*n}} }={{eval:1/n}}$.'], H7, distinctes('2*2', 'n')),
        variation(DES + 'La probabilité que les deux nombres se suivent ($3$ et $4$, ou $4$ et $3$, par exemple) est $?$.', [var('n', '4|6|8|10')],
                  [case('{{eval:2*(n-1)/(n*n)}}', [err('{{eval:(n-1)/(n*n)}}', 'Un seul ordre', 'Tu as oublié un ordre : le plus petit nombre peut sortir sur le premier dé ou sur le second.'), err('{{eval:(n-1)/n}}', 'Total additionné', TOTAL),
                                                   err('{{eval:2/(n*n)}}', 'Une seule paire', 'Il y a d\'autres paires de nombres qui se suivent que celle de l\'exemple.')])],
                  [NN, 'Il y a ${{eval:n-1}}$ paires de nombres qui se suivent : la plus petite est $1$ et $2$, la plus grande ${{eval:n-1}}$ et ${{n}}$. Chacune peut sortir dans deux ordres, ce qui fait ${{eval:2*(n-1)}}$ cases.', fin('2*(n-1)', 'n*n')], H7)],
       [{'n': 6, 's': 5}, {'n': 6}, {'n': 6}], delay=120)


def arbre(seconds):
    """Sans la colonne des résultats (`outcomes`) : 120 px de plus, et le bout des branches sort de l'écran d'un téléphone."""
    k = len(seconds)
    return '```probtree\n' + '\n'.join('%s:1/2\n' % p + '\n'.join('  %s:1/%d' % (s, k) for s in seconds) for p in ('Pile', 'Face')) + '\n```'


COTE = '{{if:p==0|Pile|Face}}'
COUL = '{{if:c==0|rouge|{{if:c==1|verte|bleue}}}}'
URNE3 = 'On lance une pièce équilibrée, puis on tire une boule au hasard dans une urne qui contient une boule rouge (R), une boule verte (V) et une boule bleue (B). L\'arbre donne toutes les issues.\n\n' + arbre(['R', 'V', 'B']) + '\n\n' + FORME + '\n\n'
DE4 = 'On lance une pièce équilibrée, puis un dé équilibré à quatre faces, numérotées de $1$ à $4$. L\'arbre donne toutes les issues.\n\n' + arbre(['1', '2', '3', '4']) + '\n\n' + FORME + '\n\n'
HA = 'Chaque chemin de l\'arbre est une issue. Combien y a-t-il de chemins en tout ? Combien conviennent ?'
BOUTS = 'Compte les chemins de l\'arbre, un par un : le nombre total d\'issues n\'est pas une somme.'
PIECE = 'Tu as oublié la condition sur la pièce : les deux conditions doivent être vraies.'
SIX = 'L\'arbre a $6$ chemins, tous de même chance.'
modele('O7b-arbre', T7 % 2, 'Une pièce, puis une urne ou un dé : l\'arbre est donné.', EQUI, '3-033',
       [variation(URNE3 + 'La probabilité d\'obtenir ' + COTE + ' et une boule qui n\'est pas ' + COUL + ' est égale à $?$.', [var('p', '0..1'), var('c', '0..2')],
                  [case('1/3', [err('2/3', 'Pièce oubliée', PIECE), err('1/6', 'Une seule issue', 'Deux boules conviennent, pas une seule.'), err('2/5', 'Total additionné', BOUTS)])],
                  [SIX, 'Il faut ' + COTE + ', puis l\'une des deux autres couleurs : $2$ chemins conviennent.', 'La probabilité est $\\dfrac{2}{6}=\\dfrac{1}{3}$.'], HA),
        variation(DE4 + 'La probabilité d\'obtenir ' + COTE + ' et un nombre strictement plus grand que ${{m}}$ est $?$.', [var('p', '0..1'), var('m', '1..2')],
                  [case('{{eval:(4-m)/8}}', [err('{{eval:(4-m)/4}}', 'Pièce oubliée', PIECE), err('{{eval:(5-m)/8}}', 'Borne comptée', 'Tu as compté la borne : « strictement plus grand » ne la prend pas.'), err('1/8', 'Un seul chemin', 'C\'est la probabilité d\'un seul chemin : compte tous ceux qui conviennent.')])],
                  ['L\'arbre a $8$ chemins, tous de même chance.', 'Il faut ' + COTE + ', puis {{if:m==1|$2$, $3$ ou $4$|$3$ ou $4$}} : ${{eval:4-m}}$ chemins conviennent.', fin('4-m', '8')], HA),
        variation(URNE3 + 'La probabilité d\'obtenir une boule ' + COUL + ' est $?$.', [var('c', '0..2')],
                  [case('1/3', [err('1/6', 'Un seul chemin', 'Deux chemins conviennent : la pièce peut donner Pile ou Face.'), err('2/5', 'Total additionné', BOUTS), err('1/2', 'Sort ou ne sort pas', 'Il y a trois boules dans l\'urne, et elles ont toutes la même chance.')])],
                  [SIX, 'La pièce peut donner Pile ou Face : $2$ chemins mènent à la boule ' + COUL + '.', 'La probabilité est $\\dfrac{2}{6}=\\dfrac{1}{3}$.'], HA)],
       [{'p': 0, 'c': 1}, {'p': 1, 'm': 1}, {'c': 2}], delay=75)

URNE = 'Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, on la remet dans l\'urne, puis on en tire une seconde. ' + FORME + '\n\n'
VU = [var('r', '2..6'), var('v', '2..6'), var('n', 'eval:r+v')]
HU = 'Numérote les boules et imagine le tableau des deux tirages : combien de cases en tout ? Combien conviennent ?'
NU = 'Il y a ${{n}}$ boules à chaque tirage, donc ${{n}}\\times {{n}}={{eval:n*n}}$ issues de même chance.'
SANS = 'Tu as compté comme si la première boule n\'était pas remise : elle l\'est, donc elle peut ressortir.'
COULEURS = 'Les couleurs n\'ont pas la même chance : il n\'y a pas autant de boules rouges que de vertes.'
modele('O7c-urne', T7 % 3, 'Une urne avec plusieurs boules de la même couleur, avec remise.', EQUI, '3-033',
       [variation(URNE + 'La probabilité de tirer deux boules rouges est $?$.', VU,
                  [case('{{eval:r*r/(n*n)}}', [err('{{eval:r/n}}', 'Un seul tirage', 'C\'est la probabilité d\'une boule rouge à un seul tirage : il en faut deux.'), err('1/4', 'Couleurs de même chance', COULEURS), err('{{eval:r*(r-1)/(n*(n-1))}}', 'Sans remise', SANS)])],
                  [NU, 'Pour deux boules rouges, il y a ${{r}}\\times {{r}}={{eval:r*r}}$ issues.', fin('r*r', 'n*n')], HU, ['r != v'] + distinctes('4*r*(r-1)', 'n*(n-1)')),
        variation(URNE + 'La probabilité de tirer une boule de chaque couleur est $?$.', VU,
                  [case('{{eval:2*r*v/(n*n)}}', [err('{{eval:r*v/(n*n)}}', 'Un seul ordre', 'Tu as oublié un ordre : rouge puis verte, ou verte puis rouge.'), err('1/2', 'Couleurs de même chance', COULEURS), err('{{eval:2*r*v/(n*(n-1))}}', 'Sans remise', SANS)])],
                  [NU, 'Rouge puis verte, il y a ${{r}}\\times {{v}}={{eval:r*v}}$ issues. Verte puis rouge, il y en a autant.', 'Cela fait $2\\times {{eval:r*v}}={{eval:2*r*v}}$ issues.', fin('2*r*v', 'n*n')], HU, ['r != v'] + distinctes('4*r*v', 'n*(n-1)')),
        variation(URNE + 'La probabilité de tirer deux boules de la même couleur est $?$.', VU,
                  [case('{{eval:(r*r+v*v)/(n*n)}}', [err('{{eval:r*r/(n*n)}}', 'Rouges seulement', 'Tu as compté deux rouges : deux vertes conviennent aussi.'), err('1/2', 'Couleurs de même chance', COULEURS), err('{{eval:(r*(r-1)+v*(v-1))/(n*(n-1))}}', 'Sans remise', SANS)])],
                  [NU, 'Deux rouges, il y a ${{r}}\\times {{r}}={{eval:r*r}}$ issues. Deux vertes, il y en a ${{v}}\\times {{v}}={{eval:v*v}}$.', 'Cela fait ${{eval:r*r}}+{{eval:v*v}}={{eval:r*r+v*v}}$ issues.', fin('r*r+v*v', 'n*n')], HU,
                  ['r != v', '2*r*r != n*n'] + distinctes('2*(r*(r-1)+v*(v-1))', 'n*(n-1)') + ['r*r*(n-1) - n*(r*(r-1)+v*(v-1)) != 0'])],
       [{'r': 3, 'v': 2}, {'r': 3, 'v': 5}, {'r': 4, 'v': 2}], delay=120)

# --- Objectif 8 : au moins un ---------------------------------------------------------------------------------------------------------
T8 = 'Calculer la probabilité d\'obtenir « au moins un » en deux épreuves : cas %d'
H8 = '« Au moins un » veut dire : un seul, ou les deux. Le contraire est « aucun » : c\'est souvent plus facile à compter.'
SOMME = 'Tu as additionné les deux probabilités : le cas où cela arrive deux fois est compté deux fois.'
EXACT = 'Tu as compté « exactement une fois » : « au moins une fois » compte aussi les deux fois.'
DEUX = 'C\'est la probabilité que cela arrive les deux fois : une seule fois suffit.'


def au_moins(enonce, g, n, variables, total, aucun, conditions=(), autres=()):
    """g résultats favorables sur n à chaque épreuve."""
    p = '(%s)-(%s)' % (n, g)
    sont = [err('{{eval:2*(%s)/(%s)}}' % (g, n), 'Probabilités additionnées', SOMME), err('{{eval:2*(%s)*(%s)/((%s)*(%s))}}' % (g, p, n, n), 'Exactement une fois', EXACT),
            err('{{eval:(%s)*(%s)/((%s)*(%s))}}' % (g, g, n, n), 'Les deux fois', DEUX)]
    rate, tout = '((%s)*(%s))' % (p, p), '(%s)*(%s)' % (n, n)
    return variation(enonce + ' est $?$.', variables, [case('{{eval:(%s-%s)/(%s)}}' % (tout, rate, tout), list(autres) + sont)],
                     [total, aucun, 'Il reste ${{eval:%s}}-{{eval:%s}}={{eval:%s-%s}}$ issues qui conviennent.' % (tout, rate, tout, rate), fin('%s-%s' % (tout, rate), tout)], H8,
                     list(conditions) + ['2*(%s) != (%s)' % (p, g), '2*(%s) != (%s)' % (g, n)])


modele('O8a-des-et-pieces', T8 % 1, 'Deux dés ou deux pièces.', EVENEMENTS, '3-033',
       [au_moins(DES + 'La probabilité d\'obtenir au moins un ${{k}}$', '1', 'n', [var('n', '4|6|8|10'), var('k', '1..10')], NN,
                 'Aucun dé ne donne ${{k}}$ dans ${{eval:n-1}}\\times {{eval:n-1}}={{eval:(n-1)*(n-1)}}$ cases.', ['k <= n']),
        au_moins(DES + 'La probabilité d\'obtenir au moins un nombre strictement plus grand que ${{m}}$', 'n-m', 'n', [var('n', '4|6|8|10'), var('m', '2..8')], NN,
                 'Aucun nombre ne dépasse ${{m}}$ dans ${{m}}\\times {{m}}={{eval:m*m}}$ cases.', ['m < n']),
        variation('On lance deux pièces équilibrées. ' + FORME + '\n\nLa probabilité d\'obtenir au moins une fois ' + COTE + ' est $?$.', [var('p', '0..1')],
                  [case('3/4', [err('1', 'Probabilités additionnées', SOMME), err('1/2', 'Exactement une fois', EXACT), err('1/4', 'Les deux fois', DEUX),
                                err('2/3', 'Trois issues', 'Il y a quatre issues, pas trois : Pile puis Face, et Face puis Pile, sont deux issues différentes.')])],
                  ['Il y a $2\\times 2=4$ issues de même chance.', 'Une seule ne convient pas : deux fois {{if:p==0|Face|Pile}}. Il reste $3$ issues.', 'La probabilité est $\\dfrac{3}{4}$.'], H8)],
       [{'n': 6, 'k': 6}, {'n': 6, 'm': 4}, {'p': 0}], delay=120)

modele('O8b-avec-remise', T8 % 2, 'Deux tirages avec remise, ou deux tours de roue.', EVENEMENTS, '3-033',
       [au_moins(URNE + 'La probabilité de tirer au moins une boule rouge', 'r', 'n', VU, NU, 'Aucune boule n\'est rouge dans ${{v}}\\times {{v}}={{eval:v*v}}$ issues.', ['r != v']),
        au_moins('Une roue a ${{n}}$ secteurs égaux, dont ${{g}}$ sont gagnants. On la fait tourner deux fois. ' + FORME + '\n\nLa probabilité de gagner au moins une fois', 'g', 'n', [var('n', '5|8|10|12'), var('g', '2..5')],
                 'Il y a ${{n}}$ secteurs à chaque tour, donc ${{n}}\\times {{n}}={{eval:n*n}}$ issues de même chance.', 'On perd deux fois dans ${{eval:n-g}}\\times {{eval:n-g}}={{eval:(n-g)*(n-g)}}$ issues.', ['g < n-1']),
        au_moins('Un sac contient ${{r}}$ jetons rouges, ${{v}}$ verts et ${{b}}$ bleus. On tire un jeton au hasard, on le remet dans le sac, puis on en tire un second. ' + FORME + '\n\nLa probabilité de tirer au moins un jeton rouge', 'r', 'n',
                 [var('r', '2..4'), var('v', '2..4'), var('b', '2..4'), var('n', 'eval:r+v+b')], 'Il y a ${{n}}$ jetons à chaque tirage, donc ${{n}}\\times {{n}}={{eval:n*n}}$ issues de même chance.',
                 'Aucun jeton n\'est rouge dans ${{eval:v+b}}\\times {{eval:v+b}}={{eval:(v+b)*(v+b)}}$ issues.')],
       [{'r': 2, 'v': 3}, {'n': 8, 'g': 3}, {'r': 3, 'v': 2, 'b': 4}], delay=120)

# --- Objectif 9 : épreuves indépendantes --------------------------------------------------------------------------------------------------
T9 = 'Dire si deux épreuves sont indépendantes : cas %d'
H9 = 'Le résultat de la première épreuve change-t-il les chances de la seconde ?'
REGLE = 'Deux épreuves sont indépendantes quand le résultat de la première ne change pas les chances de la seconde.'
CHANGE = 'Ici, la première épreuve change ce qui reste pour la seconde.'
PAREIL = 'Ici, la seconde épreuve se fait dans les mêmes conditions, quel que soit le résultat de la première.'
SAC = 'Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, %s, puis on en tire une seconde.\n\nCes deux tirages sont…'
modele('O9a-avec-ou-sans-remise', T9 % 1, 'Avec ou sans remise, même objet ou objets différents.', FREQUENCES, '3-034',
       [qcm('Dans une seule de ces expériences, les deux épreuves **ne sont pas** indépendantes. Laquelle ?',
            ['On tire une boule, on la garde, puis on en tire une autre dans la même urne.', 'On lance une pièce, puis un dé.', 'On lance deux fois le même dé.', 'On tire une boule, on la remet, puis on en tire une autre dans la même urne.'], 0,
            {1: 'La pièce ne change rien au dé.', 2: 'Le dé n\'a pas de mémoire : le premier lancer ne change rien au second.', 3: PAREIL}, [REGLE, 'Quand on garde la première boule, l\'urne n\'est plus la même au second tirage : les deux tirages ne sont pas indépendants.'], H9, melanger=True),
        qcm('Dans une seule de ces expériences, les deux épreuves sont indépendantes. Laquelle ?',
            ['On tire une carte, on la remet, on mélange, puis on en tire une autre.', 'On tire une carte, on la garde, puis on en tire une autre.', 'On mange un bonbon pris au hasard dans un sachet, puis on en prend un autre.', 'On choisit au hasard un délégué dans la classe, puis un suppléant parmi les autres élèves.'], 0,
            {1: CHANGE, 2: CHANGE, 3: CHANGE}, [REGLE, 'Quand on remet la carte et qu\'on mélange, le paquet est le même aux deux tirages : ils sont indépendants.'], H9, melanger=True),
        qcm(SAC % 'on la garde', ['pas indépendants, car le contenu de l\'urne a changé', 'indépendants, car on tire au hasard à chaque fois', 'indépendants, car c\'est la même urne'], 0,
            {1: 'Le hasard ne suffit pas : il reste une boule de moins au second tirage.', 2: 'C\'est la même urne, mais il y manque une boule au second tirage.'},
            [REGLE, 'Après le premier tirage, il reste ${{eval:r+v-1}}$ boules, et leurs couleurs dépendent de la boule gardée. Les tirages ne sont pas indépendants.'], H9, [var('r', '3..9'), var('v', '3..9')], melanger=True),
        qcm(SAC % 'on la remet dans l\'urne', ['indépendants, car le contenu de l\'urne est le même aux deux tirages', 'pas indépendants, car la première boule peut ressortir', 'pas indépendants, car on tire dans la même urne'], 0,
            {1: 'Elle peut ressortir, avec les mêmes chances que les autres : le premier tirage n\'a rien changé.', 2: 'C\'est la même urne, avec le même contenu : le premier tirage n\'a rien changé.'},
            [REGLE, 'La boule est remise : au second tirage, il y a encore ${{r}}$ rouges et ${{v}}$ vertes. Les tirages sont indépendants.'], H9, [var('r', '3..9'), var('v', '3..9')], melanger=True)],
       [{}, {}, {'r': 4, 'v': 5}, {'r': 4, 'v': 5}], delay=45)

MEMOIRE = 'La pièce ou le dé se souvient-il des lancers passés ?'
modele('O9b-apres-une-serie', T9 % 2, 'La probabilité au lancer suivant, après une série de résultats.', FREQUENCES, '3-034',
       [variation('Une pièce équilibrée vient de tomber ${{k}}$ fois de suite sur ' + COTE + '. ' + FORME + '\n\nLa probabilité d\'obtenir ' + COTE + ' au prochain lancer est $?$.', [var('k', '4..8'), var('p', '0..1')],
                  [case('1/2', [err('{{eval:1/2^(k+1)}}', 'Toute la série', 'C\'est la probabilité de toute la série, avant de commencer : ici, les premiers lancers sont déjà faits.'), err('0', 'La pièce se rattrape', 'La pièce n\'a pas de mémoire : elle ne se rattrape pas.'),
                                err('1', 'La série continue', 'La pièce n\'a pas de mémoire : une série ne se poursuit pas toute seule.')])],
                  ['Les lancers sont indépendants : la pièce ne se souvient pas des lancers passés.', 'Au prochain lancer, Pile et Face ont toujours la même chance : la probabilité est $\\dfrac{1}{2}$.'], MEMOIRE),
        variation('On lance un dé équilibré à six faces. Le ${{m}}$ n\'est pas sorti depuis ${{k}}$ lancers. ' + FORME + '\n\nLa probabilité d\'obtenir ${{m}}$ au prochain lancer est $?$.', [var('m', '1..6'), var('k', '10..30')],
                  [case('1/6', [err('1', 'Le dé se rattrape', 'Le dé n\'a pas de mémoire : ce nombre n\'est pas obligé de sortir.'), err('0', 'Il ne sort plus', 'Le dé n\'a pas de mémoire : ce nombre peut sortir comme les autres.'), err('1/2', 'Sort ou ne sort pas', 'Le dé a six faces de même chance, pas deux.')])],
                  ['Les lancers sont indépendants : le dé ne se souvient pas des lancers passés.', 'Au prochain lancer, les six faces ont toujours la même chance : la probabilité est $\\dfrac{1}{6}$.'], MEMOIRE),
        variation('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, on la remet, et on recommence. Les ${{k}}$ premières boules tirées étaient rouges. ' + FORME + '\n\nLa probabilité que la boule suivante soit rouge est $?$.',
                  [var('r', '5..9'), var('v', '3..9'), var('k', '2..4'), var('n', 'eval:r+v')],
                  [case('{{eval:r/n}}', [err('{{eval:(r-k)/(n-k)}}', 'Sans remise', 'Tu as enlevé les boules déjà tirées : elles ont été remises dans l\'urne.'), err('{{eval:v/n}}', 'Une verte', 'C\'est la probabilité de tirer une boule verte.'), err('0', 'Les rouges se rattrapent', 'Le hasard ne se rattrape pas : il y a toujours des boules rouges dans l\'urne.')])],
                  ['Chaque boule est remise : l\'urne contient toujours ${{r}}$ rouges et ${{v}}$ vertes.', 'Les tirages passés ne changent rien.', fin('r', 'n')], 'Que contient l\'urne au moment du prochain tirage ?', ['r != v'] + distinctes('v*(n-k)', 'n*(r-k)'))],
       [{'k': 5, 'p': 0}, {'m': 6, 'k': 20}, {'r': 6, 'v': 4, 'k': 3}], delay=45)
