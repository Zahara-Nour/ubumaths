"""Écrit les 14 modèles neufs du groupe « Multiplier » (objectifs 6 à 12).

Usage : python3 docs/wip/questions/objectifs-6e-operations/g2.py scripts/questions/6e-objectifs-operations-multiplier
"""
import sys

from operations6e import CALCULE, CALCULS, COMPLETE, ESPACES, MULTIPLICATION, ZEROS, c, cocher, d, distinctes, ev, groupe, mille, pb, vs


def point(code, noeud=MULTIPLICATION):
    return groupe(sys.argv[1], noeud, code)


PETIT = d('1/10^k')  # 0,1 ; 0,01 ; 0,001
GRAND = '{{if:k==3|1\\,000|{{eval:10^k}}}}'
RANGS = '{{k}}$ rang{{if:k>1|s|}}'

# --- Objectif 6 : multiplier par 0,1, 0,01, 0,001 ---------------------------------------------------------------------------------
m6 = point('6-115')
T6 = 'Multiplier par 0,1, par 0,01 ou par 0,001 : cas %d'
H6 = 'Multiplier par $%s$, c\'est prendre un %s du nombre.' % (PETIT, '{{if:k==1|dixième|{{if:k==2|centième|millième}}}}')


def par_petit(x, valeur, erreurs, variables, conditions, fin=()):
    """`valeur` : le nombre de départ ; le résultat est `valeur`/10^k."""
    r = d('(%s)/10^k' % valeur)
    return pb('$$%s\\times%s=?$$' % (x, PETIT), [(r, erreurs)], variables, ['Multiplier par $%s$, c\'est diviser par $%s$.' % (PETIT, GRAND), 'Chaque chiffre glisse de $' + RANGS + ' vers la droite.', *fin, '$%s\\times%s=%s$' % (x, PETIT, r)], H6, conditions)


def sens(valeur):
    return (d('(%s)*10^k' % valeur), 'Multiplication par 10, 100 ou 1 000', 'Ton résultat est plus grand que le nombre de départ : multiplier par $%s$, c\'est diviser par $%s$.' % (PETIT, GRAND))


m6('O6a-cas-1', T6 % 1, 'Aucun zéro à écrire au début du résultat.',
   [par_petit(d('n/10'), 'n/10', [sens('n/10'), (d('n/10/10^(k-1)'), 'Un rang de moins', 'Les chiffres n\'ont pas assez glissé : ${{k}}$ rang{{if:k>1|s|}} vers la droite.'), (d('n/10/10^(k+1)'), 'Un rang de trop', 'Les chiffres ont trop glissé : ${{k}}$ rang{{if:k>1|s|}} seulement.')],
              vs(n='1001..9999!m(10)', k='2..2'), []),
    par_petit('{{n}}', 'n', [sens('n'), (d('n/10^(k+1)'), 'Un rang de trop', 'Les chiffres ont trop glissé : ${{k}}$ rang{{if:k>1|s|}} seulement.')], vs(n='101..999!m(10)', k='1..2'), [])], consigne=CALCULE, delay=30, options=ESPACES)
ZERO = 'Il manque un zéro après la virgule : compte les rangs, ${{k}}$ vers la droite.'
m6('O6b-cas-2', T6 % 2, 'Des zéros à écrire au début du résultat.',
   [par_petit(d('n/10'), 'n/10', [(d('n/10/10^(k-1)'), 'Zéro oublié', ZERO), (d('n/10/10^(k+1)'), 'Zéro de trop', 'Il y a un zéro de trop : compte les rangs, ${{k}}$ vers la droite.'), sens('n/10')], vs(n='11..99!m(10)', k='2..3'), [], ['On écrit les zéros qui manquent entre la virgule et le premier chiffre.']),
    par_petit('{{n}}', 'n', [(d('n/10^(k-1)'), 'Zéro oublié', ZERO), (d('n/10^(k+1)'), 'Zéro de trop', 'Il y a un zéro de trop : compte les rangs, ${{k}}$ vers la droite.'), sens('n')], vs(n='2..99!m(10)', k='2..3'), ['n < 10^(k-1)'], ['On écrit les zéros qui manquent entre la virgule et le premier chiffre.'])],
   consigne=CALCULE, delay=30, options=ESPACES)

# --- Objectif 7 : multiplication et division ------------------------------------------------------------------------------------------
m7 = point('6-116', CALCULS)
T7 = 'Passer d\'une multiplication à une division : cas %d'
H7 = 'Un dixième, c\'est une part quand on partage en $10$. Et un centième ? Un millième ?'
V7 = dict(n='101..999!m(10)', k='1..3')
NB = d('n/10')
m7('O7a-cas-1', T7 % 1, 'Trouver le diviseur.',
   [pb('$$%s\\times%s=%s\\div?$$' % (NB, PETIT, NB), [(ev('10^k'), [(PETIT, 'Même nombre recopié', 'Diviser par $%s$ agrandit le nombre : ici, il devient plus petit.' % PETIT), (ev('10^(k+1)'), 'Un zéro de trop', 'Il y a un zéro de trop : regarde le rang du $1$ dans $%s$.' % PETIT)])],
       vs(**V7), ['$%s$, c\'est un %s.' % (PETIT, '{{if:k==1|dixième|{{if:k==2|centième|millième}}}}'), 'En prendre un, c\'est diviser par $%s$.' % GRAND, '$%s\\times%s=%s\\div%s$' % (NB, PETIT, NB, GRAND)], H7)], consigne=COMPLETE, delay=30, options=ESPACES)
m7('O7b-cas-2', T7 % 2, 'Trouver le facteur.',
   [pb('$$%s\\div%s=%s\\times?$$' % (NB, GRAND, NB), [(PETIT, [(ev('10^k'), 'Même nombre recopié', 'Multiplier par $%s$ agrandit le nombre : ici, il devient plus petit.' % GRAND), (d('1/10^(k+1)'), 'Un zéro de trop', 'Il y a un zéro de trop : compte les zéros de $%s$.' % GRAND)])],
       vs(**V7), ['Diviser par $%s$, c\'est prendre un %s.' % (GRAND, '{{if:k==1|dixième|{{if:k==2|centième|millième}}}}'), '$%s\\div%s=%s\\times%s$' % (NB, GRAND, NB, PETIT)], H7)], consigne=COMPLETE, delay=30, options=ESPACES)

# --- Objectif 8 : nombre manquant --------------------------------------------------------------------------------------------------------
T8 = 'Trouver le nombre qui manque dans une multiplication par 0,1, 0,01 ou 0,001 : cas %d'
R8 = d('n/100')
GROS8 = '{{if:k==3|%s|%s}}' % (mille('10*n'), d('n/100*10^k'))
m6('O8a-cas-1', T8 % 1, 'Trouver le nombre de départ.',
   [pb('$$?\\times%s=%s$$' % (PETIT, R8), [(d('n/100*10^k'), [(d('n/100/10^k'), 'Mauvais sens', 'Multiplier par $%s$ rend plus petit : le nombre cherché est plus grand que $%s$.' % (PETIT, R8)), (d('n/100*10^(k+1)'), 'Un rang de trop', 'Les chiffres ont trop glissé : vérifie en multipliant ton nombre par $%s$.' % PETIT)])],
       vs(n='101..999!m(10)', k='1..3'), ['Multiplier par $%s$, c\'est diviser par $%s$. Pour revenir en arrière, on multiplie par $%s$.' % (PETIT, GRAND, GRAND), '$%s\\times%s=%s$' % (R8, GRAND, GROS8), 'On vérifie. $%s\\times%s=%s$' % (GROS8, PETIT, R8)],
       'Le nombre cherché est-il plus grand ou plus petit que $%s$ ?' % R8)], consigne=COMPLETE, delay=45, options=ESPACES)
X8 = d('n/10')
m6('O8b-cas-2', T8 % 2, 'Trouver 0,1, 0,01 ou 0,001.',
   [pb('$$%s\\times?=%s$$' % (X8, d('n/10/10^k')), [(PETIT, [(ev('10^k'), 'Mauvais sens', 'Multiplier par $%s$ agrandit le nombre : ici, il devient plus petit.' % GRAND), (d('1/10^(k+1)'), 'Un zéro de trop', 'Il y a un zéro de trop : compte de combien de rangs les chiffres ont glissé.')])],
       vs(n='101..999!m(10)', k='1..3'), ['De $%s$ à $%s$, chaque chiffre glisse de $%s vers la droite.' % (X8, d('n/10/10^k'), RANGS), 'On a donc divisé par $%s$, c\'est-à-dire multiplié par $%s$.' % (GRAND, PETIT)], 'De combien de rangs les chiffres ont-ils glissé, et de quel côté ?')],
   consigne=COMPLETE, delay=45, options=ESPACES)

# --- Objectif 9 : aire ------------------------------------------------------------------------------------------------------------------------
m9 = point('6-117')
T9 = 'Calculer l\'aire d\'un rectangle aux côtés décimaux : cas %d'


def aire(quoi, a, b, conditions, virgule, fin=()):
    x, y = d('a/10'), d('b/10')
    return pb('%s mesure $%s~\\unit{m}$ sur $%s~\\unit{m}$.\n\nSon aire est $?~\\unit{m^2}$.' % (quoi, x, y),
              [(c('a*b'), [(c('20*a+20*b'), 'Périmètre', 'Tu as calculé le périmètre : l\'aire est le produit des deux côtés.'), (c('10*a+10*b'), 'Côtés additionnés', 'Tu as additionné les côtés : l\'aire est leur produit.'), (c('10*a*b'), 'Virgule mal placée', virgule)])],
              vs(a=a, b=b), ['L\'aire d\'un rectangle est le produit de ses deux côtés.', '$%s\\times%s=%s$' % (x, y, c('a*b')), *fin], 'Comment calcules-tu l\'aire d\'un rectangle de $3~\\unit{m}$ sur $2~\\unit{m}$ ?', ['a > b', 'mod(a*b,10) != 0', *conditions])


V9 = 'Ta virgule est mal placée : chaque côté a un chiffre après la virgule, donc l\'aire en a deux.'
m9('O9a-cas-1', T9 % 1, 'Les côtés mesurent plus d\'un mètre.', [aire(q, '13..49!m(10)', '12..39!m(10)', ['a < 3*b'], V9) for q in ('Un tapis rectangulaire', 'Une chambre rectangulaire', 'Un potager rectangulaire')], delay=120)
m9('O9b-cas-2', T9 % 2, 'Les côtés mesurent moins d\'un mètre.', [aire(q, '4..9', '3..8', ['a*b > 10'], V9, ['L\'aire est plus petite que $1~\\unit{m^2}$, car les côtés mesurent moins de $1~\\unit{m}$.']) for q in ('Une vitre rectangulaire', 'Une table rectangulaire', 'Une affiche rectangulaire')], delay=60)

# --- Objectif 10 : placer la virgule ----------------------------------------------------------------------------------------------------------------
m10 = point('6-118')
T10 = 'Placer la virgule dans un produit : cas %d'
H10 = 'Combien de fois $%s$ est-il plus petit que ${{a}}$ ? Et $%s$, que ${{b}}$ ?'


def virgule(u, v, a, b, erreurs, conditions, fin):
    """a/10^u × b/10^v, connaissant a × b."""
    x, y, r = d('a/10^%d' % u), d('b/10^%d' % v), d('a*b/10^%d' % (u + v))
    return pb('On sait que ${{a}}\\times{{b}}=%s$.\n\n$$%s\\times%s=?$$' % (mille('a*b'), x, y), [(r, erreurs)], vs(a=a, b=b),
              ['$%s$ est $%d$ fois plus petit que ${{a}}$, et $%s$ est $%d$ fois plus petit que ${{b}}$.' % (x, 10**u, y, 10**v), 'Le produit est donc $%s$ fois plus petit que $%s$.' % (str(10**(u + v)).replace('1000', '1\\,000'), mille('a*b')), *fin, '$%s\\times%s=%s$' % (x, y, r)], H10 % (x, y), conditions)


SEUL = 'Tu n\'as tenu compte que d\'un seul des deux nombres : les deux sont plus petits.'
RECOPIE = 'Tu as recopié le produit des nombres entiers : les deux nombres sont plus petits, le produit aussi.'
GROS = ['mod(a*b,10) != 0', 'a*b >= 200']
m10('O10a-cas-1', T10 % 1, 'Aucun zéro à écrire, aucun zéro à la fin.',
    [virgule(1, 1, '12..49!m(10)', '12..39!m(10)', [(d('a*b/10'), 'Un seul nombre compté', SEUL), (ev('a*b'), 'Produit recopié', RECOPIE)], GROS, []),
     virgule(1, 2, '102..149!m(10)', '12..39!m(10)', [(d('a*b/10'), 'Un seul nombre compté', SEUL), (d('a*b/100'), 'Un seul nombre compté', SEUL), (ev('a*b'), 'Produit recopié', RECOPIE)], GROS, [])], delay=60)
m10('O10b-cas-2', T10 % 2, 'Des zéros à écrire au début du résultat.',
    [virgule(1, 2, '2..8', '11..39!m(10)', [(d('a*b/100'), 'Zéro oublié', 'Il manque un zéro après la virgule : le produit est $1\\,000$ fois plus petit.'), (d('a*b/10'), 'Un seul nombre compté', SEUL), (d('a*b/10000'), 'Zéro de trop', 'Il y a un zéro de trop après la virgule.')],
             ['mod(a*b,10) != 0', 'a*b < 100'], ['On écrit les zéros qui manquent.'])], delay=60)
m10('O10c-cas-3', T10 % 3, 'Le produit des nombres entiers finit par un zéro.',
    [virgule(1, 1, '15|25|35|45', '12|14|16|18|22|24|26|28', [(d('a*b/1000'), 'Zéro effacé trop tôt', 'Place la virgule avant d\'enlever le zéro : il compte dans les chiffres de $%s$.' % ev('a*b')), (ev('a*b/10'), 'Un seul nombre compté', SEUL)], ['mod(a*b,100) != 0', 'mod(a*b,10) == 0'],
             ['On place la virgule dans $%s$, puis on enlève le zéro de la fin s\'il est inutile.' % ev('a*b')])], delay=60, options=ZEROS)

# --- Objectif 11 : calculer un produit ------------------------------------------------------------------------------------------------------------------
T11 = 'Calculer le produit de deux nombres décimaux : cas %d'


def tables(u, v):
    x, y, r = d('a/10^%d' % u), d('b/10^%d' % v), d('a*b/10^%d' % (u + v))
    return pb('$$%s\\times%s=?$$' % (x, y), [(r, [(d('a*b/10^%d' % (u + v - 1)), 'Un rang de moins', 'Ta virgule est mal placée : compare chaque nombre à ${{a}}$ et à ${{b}}$.'), (d('a*b/10^%d' % (u + v + 1)), 'Un rang de trop', 'Il y a un zéro de trop après la virgule.')])], vs(a='2..9', b='2..9'),
              ['On calcule d\'abord ${{a}}\\times{{b}}=%s$.' % ev('a*b'), 'On compte ensuite les chiffres après la virgule : $%d+%d=%d$.' % (u, v, u + v), '$%s\\times%s=%s$' % (x, y, r)], 'Calcule d\'abord ${{a}}\\times{{b}}$.', ['a*b >= 10', 'mod(a*b,10) != 0'])


m10('O11a-cas-1', T11 % 1, 'Avec les tables de multiplication.', [tables(1, 1), tables(1, 2), tables(2, 1)], consigne=CALCULE, delay=45)
A, B = '10*a+p', '10*b+q'
P = '(10*a+p)*(10*b+q)'
m10('O11b-cas-2', T11 % 2, 'À poser.',
    [pb('$$%s\\times%s=?$$' % (d('(%s)/10' % A), d('(%s)/10' % B)), [(c(P), [(c('100*a*b+p*q'), 'Parties entières et décimales à part', 'Tu as multiplié les unités entre elles et les dixièmes entre eux : il manque des produits.'), (c('10*(%s)' % P), 'Virgule mal placée', 'Le produit est proche de ${{a}}\\times{{b}}$ : vérifie la place de la virgule.'),
                                                                                (c('%s*q+(%s)*b' % ('(%s)' % A, A)), 'Décalage oublié', 'Dans la multiplication posée, la deuxième ligne doit être décalée d\'un rang.')])], vs(a='2..8', p='2..9', b='1..4', q='2..9'),
        ['On calcule sans les virgules. $%s\\times%s=%s$' % (ev(A), ev(B), mille(P)), 'On compte les chiffres après la virgule : $1+1=2$.', '$%s\\times%s=%s$' % (d('(%s)/10' % A), d('(%s)/10' % B), c(P))], 'Pose la multiplication sans les virgules, puis place la virgule dans le résultat.', ['mod(%s,10) != 0' % P])], consigne=CALCULE, delay=150)

# --- Objectif 12 : regrouper --------------------------------------------------------------------------------------------------------------------------------
# j : 0,25 × 4 = 1 ; 2,5 × 4 = 10 ; 0,5 × 2 = 1 ; 1,25 × 8 = 10 ; 0,2 × 5 = 1
X12 = '{{if:j==0|0.25|{{if:j==1|2.5|{{if:j==2|0.5|{{if:j==3|1.25|0.2}}}}}}}}'
Y12 = '{{if:j==0|4|{{if:j==1|4|{{if:j==2|2|{{if:j==3|8|5}}}}}}}}'
S12 = '{{if:j==1|10|{{if:j==3|10|1}}}}'
Z12 = d('n/10')


def produit(ordre):
    f = {'x': X12, 'y': Y12, 'z': Z12}
    return cocher('On veut calculer vite $%s$. Coche les deux nombres à multiplier en premier.' % '\\times'.join(f[o] for o in ordre), ['$%s$' % f[o] for o in 'xyz'], [('Nombre qui n\'aide pas', 'Avec $%s$, le produit n\'est pas un nombre simple comme $1$ ou $10$.' % Z12)], vs(j='0..4', n='23..98!m(10)'),
                  ['$%s\\times%s=%s$' % (X12, Y12, S12) + ', un nombre simple : on multiplie d\'abord ces deux nombres.', 'Il reste un calcul facile à faire de tête, $%s\\times%s=%s$.' % (S12, Z12, '{{if:j==1|{{n}}|{{if:j==3|{{n}}|%s}}}}' % Z12)], 'Quels sont les deux nombres dont le produit est $1$ ou $10$ ?', ['mod(n,5) != 0'])


m10('O12a-regrouper', 'Choisir les nombres à multiplier en premier', 'Deux facteurs dont le produit est 1 ou 10.', [produit(o) for o in ('xzy', 'zxy', 'yzx')], delay=45)
