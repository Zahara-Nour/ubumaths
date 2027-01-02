"""Écrit les 9 modèles neufs du groupe « Chiffres et rangs » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-6e-nombres-decimaux/g1.py scripts/questions/6-objectifs-nombres-decimaux-rangs
"""
import sys

from commun_6dec import COMPLETE, DECIMALE, DECIMAUX, ENTIERS, RANG, RANGS, chiffre, d, distinctes, ev, groupe, nombre, qcm, selon, var

modele = groupe(sys.argv[1], ENTIERS + ' > décomposition')
A, B = '6-101', '6-102'
DEC = DECIMAUX + ' > décomposition'

# --- Objectif 1 : chiffre d'un rang ------------------------------------------------------------------------------
T1 = 'Donner le chiffre d\'un rang : cas %d'
H1 = 'Repère la virgule. Juste à gauche, ce sont les unités ; juste à droite, les dixièmes.'
COTE = 'Tu as confondu les deux côtés de la virgule : les dizaines et les centaines sont avant, les dixièmes et les centièmes après.'
N1 = [var('N', '100000..999999')]
X1 = d('N/1000')


def rang(valeurs, autres, etape):
    """`autres` : (rang lu, nom, message)."""
    return nombre('Dans $%s$, le chiffre des %s est $?$.' % (X1, selon('t', {v: RANGS[v] for v in valeurs})), chiffre('N', 't'),
                  [(chiffre('N', r), nom, m) for r, nom, m in autres], N1 + [var('t', '|'.join(map(str, valeurs)))],
                  [etape, 'Le chiffre des %s de $%s$ est $%s$.' % (selon('t', {v: RANGS[v] for v in valeurs}), X1, ev(chiffre('N', 't')))], H1, ['mod(N,10) != 0'])


APRES = 'Après la virgule, on lit dans l\'ordre : dixièmes, centièmes, millièmes.'
AVANT = 'Avant la virgule, on lit de droite à gauche : unités, dizaines, centaines.'
modele('O1a-nombre-decimal', T1 % 1, 'Nombre décimal, des centaines aux millièmes.', A,
       [rang([2, 1], [('6-t', 'Côté de la virgule', COTE), ('t-1', 'Rang de droite', 'Tu as pris le chiffre juste à droite. ' + APRES), ('t+1', 'Rang de gauche', 'Tu as pris le chiffre juste à gauche. ' + APRES)], APRES),
        rang([4, 5], [('6-t', 'Côté de la virgule', COTE), ('t-1', 'Rang de droite', 'Tu as pris le chiffre juste à droite. ' + AVANT)], AVANT),
        rang([0, 3], [('t+1', 'Rang de gauche', 'Tu as pris le chiffre juste à gauche. Les unités sont juste avant la virgule, les millièmes sont le troisième chiffre après.')], selon('t', {0: APRES, 3: AVANT}))],
       [[{'N': 352147, 't': 2}, {'N': 352147, 't': 1}], [{'N': 352147, 't': 4}, {'N': 352147, 't': 5}], [{'N': 352147, 't': 0}, {'N': 352147, 't': 3}]], delay=30)

H1B = 'Chaque groupe de trois chiffres est une classe. De droite à gauche : unités, mille, millions, milliards.'
V1B = [var('G', '100..999'), var('M', '100..999'), var('K', '100..999'), var('U', '100..999'), var('W', 'eval:G*10^9+M*10^6+K*1000+U')]
GRAND = '${{G}}\\,{{M}}\\,{{K}}\\,{{U}}$'


def classe(k, r, nom, autres):
    return nombre('Dans %s, le chiffre des %s de %s est $?$.' % (GRAND, selon('p', ['unités', 'dizaines', 'centaines']), nom), chiffre('W', '%d+p' % r),
                  [(chiffre('W', '%d+p' % x), 'Mauvaise classe', m) for x, m in autres], V1B + [var('p', '0..2')],
                  ['La classe des %s est formée des chiffres ${{%s}}$.' % (nom, k), 'Le chiffre des %s de %s est $%s$.' % (selon('p', ['unités', 'dizaines', 'centaines']), nom, ev(chiffre('W', '%d+p' % r)))], H1B)


LU = 'Tu as lu dans la classe des %s.'
modele('O1b-grand-nombre', T1 % 2, 'Grand nombre entier, jusqu\'aux milliards.', A,
       [classe('K', 3, 'mille', [(6, LU % 'millions'), (0, LU % 'unités')]),
        classe('M', 6, 'millions', [(3, LU % 'mille'), (9, LU % 'milliards')]),
        classe('G', 9, 'milliards', [(6, LU % 'millions'), (3, LU % 'mille')])],
       [[{'G': 482, 'M': 657, 'K': 913, 'U': 264, 'p': 1}]] * 3, delay=30)

# --- Objectif 2 : combien de dizaines, de dixièmes… ----------------------------------------------------------------
T2 = 'Trouver le nombre de dizaines, de dixièmes… : cas %d'
SEUL = 'Tu as donné un seul chiffre : il faut compter aussi tous ceux qui sont à sa gauche.'
LOIN = 'Tu es allé un rang trop loin : arrête-toi au rang demandé.'
TOT = 'Tu t\'es arrêté un rang trop tôt : va jusqu\'au rang demandé.'
H2 = 'Garde tous les chiffres depuis la gauche jusqu\'au rang demandé.'
GROS = ['', 'dizaines', 'centaines', 'milliers']
E2 = [('mod(floor(({n})/10^k),10)', 'Chiffre seul', SEUL), ('floor(({n})/10^(k-1))', 'Un rang trop loin', LOIN), ('floor(({n})/10^(k+1))', 'Un rang trop tôt', TOT)]


def paquets(ecrit, n, variables):
    k = selon('k', {1: GROS[1], 2: GROS[2], 3: GROS[3]})
    return nombre('Dans %s, le nombre de %s est $?$.' % (ecrit, k), 'floor((%s)/10^k)' % n, [(x.format(n=n), nom, m) for x, nom, m in E2], variables + [var('k', '1..3')],
                  ['On garde tous les chiffres jusqu\'à celui des %s.' % k, 'Dans %s, il y a $%s$ %s.' % (ecrit, ev('floor((%s)/10^k)' % n), k)], H2)


modele('O2a-dizaines-centaines-milliers', T2 % 1, 'Dizaines, centaines ou milliers.', A,
       [paquets('${{a}}\\,{{b}}{,}{{c}}$', '1000*a+b', [var('a', '11..99'), var('b', '100..999'), var('c', '11..99')]),
        paquets('${{a}}\\,{{b}}$', '1000*a+b', [var('a', '101..999'), var('b', '100..999')])],
       [[{'a': 45, 'b': 273, 'c': 18, 'k': 2}, {'a': 45, 'b': 273, 'c': 18, 'k': 3}], {'a': 638, 'b': 251, 'k': 2}], delay=40)

PART = 'Tu n\'as compté que les chiffres après la virgule : chaque unité contient aussi des %s.'
H2B = 'Une unité, c\'est dix dixièmes ou cent centièmes. Compte aussi ceux des unités.'
V2 = [var('u', '2..99'), var('c', '101..999')]
Y = d('(1000*u+c)/1000')
modele('O2b-dixiemes-centiemes', T2 % 2, 'Dixièmes ou centièmes.', A,
       [nombre('Dans $%s$, le nombre de dixièmes est $?$.' % Y, 'floor((1000*u+c)/100)', [('floor(c/100)', 'Partie décimale seule', PART % 'dixièmes'), ('floor((1000*u+c)/10)', 'Un rang trop loin', LOIN), ('u', 'Un rang trop tôt', TOT)], V2,
               ['${{u}}$ unités, c\'est $%s$ dixièmes, et il y en a encore $%s$ après la virgule.' % (ev('10*u'), ev('floor(c/100)')), 'Dans $%s$, il y a $%s$ dixièmes.' % (Y, ev('floor((1000*u+c)/100)'))], H2B, ['mod(c,10) != 0']),
        nombre('Dans $%s$, le nombre de centièmes est $?$.' % Y, 'floor((1000*u+c)/10)', [('floor(c/10)', 'Partie décimale seule', PART % 'centièmes'), ('mod(floor(c/10),10)', 'Chiffre seul', SEUL), ('floor((1000*u+c)/100)', 'Un rang trop tôt', TOT)], V2,
               ['${{u}}$ unités, c\'est $%s$ centièmes, et il y en a encore $%s$ après la virgule.' % (ev('100*u'), ev('floor(c/10)')), 'Dans $%s$, il y a $%s$ centièmes.' % (Y, ev('floor((1000*u+c)/10)'))], H2B, ['mod(c,10) != 0']),
        nombre('Dans ${{u}}{,}{{c}}$, le nombre de centièmes est $?$.', '100*u+10*c', [('10*u+c', 'Un rang trop tôt', TOT), ('10*c', 'Partie décimale seule', PART % 'centièmes'), ('c', 'Chiffre après la virgule', 'Ce chiffre compte des dixièmes, et chaque unité contient aussi des centièmes.')], [var('u', '2..99'), var('c', '1..9')],
               ['${{u}}$ unités, c\'est $%s$ centièmes. ${{c}}$ dixième{{if:c>1|s}}, c\'est $%s$ centièmes.' % (ev('100*u'), ev('10*c')), 'Dans ${{u}}{,}{{c}}$, il y a $%s$ centièmes.' % ev('100*u+10*c')], H2B)],
       [{'u': 12, 'c': 347}, {'u': 12, 'c': 347}, {'u': 3, 'c': 4}], delay=40)

# --- Objectif 3 : d'une unité à une autre --------------------------------------------------------------------------
T3 = 'Passer d\'une unité de numération à une autre : cas %d'
H3 = 'Écris les rangs dans l\'ordre et compte combien de rangs séparent les deux unités. D\'un rang au suivant, le nombre change de dix fois.'
ZERO = 'Compte les rangs qui séparent les deux unités : tu as %s.'
TROP, MOINS = ZERO % 'un zéro de trop', ZERO % 'un zéro de moins'


def texte(x):
    return '\\text{%s}' % x


def petite(k):
    return nombre('$$%s~%s=?~%s$$' % ('{{k}}', texte(selon('u', RANGS)), texte(selon('w', RANGS[:6]))), 'k*10^(u-w)',
                  [('k*10^(u-w+1)', 'Un zéro de trop', TROP), ('k*10^(u-w-1)', 'Un zéro de moins', MOINS), ('k/10^(u-w)', 'Division', 'Une grande unité en contient plusieurs petites : le nombre doit grandir.')],
                  [var('k', k), var('u', '1..6'), var('w', '0..5')],
                  ['$1$ %s, c\'est $%s$ %s.' % (selon('u', RANG), ev('10^(u-w)'), selon('w', RANGS[:6])), '${{k}}\\times%s=%s$.' % (ev('10^(u-w)'), ev('k*10^(u-w)'))], H3, ['u-w >= 1', 'u-w <= 3', 'mod(k,10) != 0'])


modele('O3a-vers-plus-petite', T3 % 1, 'Vers une unité plus petite.', B,
       [petite('2..9'), petite('11..99')], [[{'k': 3, 'u': 4, 'w': 2}, {'k': 7, 'u': 5, 'w': 4}], {'k': 24, 'u': 3, 'w': 1}], consigne=COMPLETE, delay=40, noeud=DEC)

GRANDIR = 'Une grande unité en contient plusieurs petites : il en faut moins, le nombre doit diminuer.'
RG = [('Un rang de trop', 'Compte les rangs qui séparent les deux unités : tu en as compté un de trop.'), ('Un rang de moins', 'Compte les rangs qui séparent les deux unités : tu en as oublié un.')]


def grande(ecrit, n, variables, u, w, nom_w, conditions):
    return nombre('$$%s~%s=?~%s$$' % (ecrit, texte(selon('u', u)), texte(nom_w)), '(%s)/10^(%s-u)' % (n, w),
                  [('(%s)*10^(%s-u)' % (n, w), 'Multiplication', GRANDIR), ('(%s)/10^(%s-u+1)' % (n, w), *RG[0]), ('(%s)/10^(%s-u-1)' % (n, w), *RG[1])], variables,
                  ['Il faut $%s$ %s pour faire $1$ %s.' % (ev('10^(%s-u)' % w), selon('u', u), selon('w', RANG) if w == 'w' else 'unité'), '$%s\\div%s=%s$.' % (ecrit, ev('10^(%s-u)' % w), d('(%s)/10^(%s-u)' % (n, w)))], H3, conditions)


PLUS = {1: 'centièmes', 2: 'dixièmes', 3: 'unités', 4: 'dizaines', 0: 'millièmes'}
modele('O3b-vers-plus-grande', T3 % 2, 'Vers une unité plus grande, résultat entier ou décimal.', B,
       [grande(ev('k*10^(w-u)'), 'k*10^(w-u)', [var('k', '2..9'), var('u', '0..4'), var('w', '1..6')], PLUS, 'w', selon('w', RANGS), ['w-u >= 1', 'w-u <= 3']),
        grande('{{n}}', 'n', [var('n', '11..99'), var('u', '0..2')], {0: 'millièmes', 1: 'centièmes', 2: 'dixièmes'}, '3', '{{if:n>=2*10^(3-u)|unités|unité}}', ['mod(n,10) != 0']),
        grande('{{n}}', 'n', [var('n', '2..9'), var('u', '1..5'), var('w', '2..6')], {1: 'centièmes', 2: 'dixièmes', 3: 'unités', 4: 'dizaines', 5: 'centaines'}, 'w', selon('w', RANG), ['w-u >= 1', 'w-u <= 2'])],
       [{'k': 6, 'u': 2, 'w': 4}, {'n': 45, 'u': 1}, {'n': 7, 'u': 3, 'w': 4}], consigne=DECIMALE, delay=45, noeud=DEC)

# --- Objectif 4 : changer le rang d'un chiffre ----------------------------------------------------------------------
H4 = 'Le chiffre doit-il valoir plus ou moins ? Compte ensuite les rangs à franchir.'
V4 = [var('a', '1..9'), var('b', '1..9'), var('c', '1..9'), var('f', '1..9'), var('t', ''), var('p', '1..3')]
AUTRE = '10^(p+1-2*floor(p/3))'
D4 = ['a != b', 'a != c', 'a != f', 'b != c', 'b != f', 'c != f']


def deplacer(signe, juste, contraire, mouvement, effet, sens, valeurs):
    n = '(1000*a+100*b+10*c+f)'
    arrivee = '(t%sp)' % signe
    noms = selon(arrivee, RANGS)
    return qcm('On veut que le chiffre $%s$ de ${{a}}{{b}}{,}{{c}}{{f}}$ devienne le chiffre des %s. Il faut :' % (ev(chiffre(n, 't-1')), noms),
               ['%s par $%s$' % (juste, ev('10^p')), '%s par $%s$' % (contraire, ev('10^p')), '%s par $%s$' % (juste, ev(AUTRE)), '%s par $%s$' % (contraire, ev(AUTRE))], 0,
               {1: ('Mauvaise opération', effet), 2: ('Mauvais nombre de rangs', 'L\'opération est la bonne, mais recompte les rangs à franchir.'), 3: ('Opération et rang', effet)},
               [x if x['name'] != 't' else var('t', valeurs) for x in V4],
               ['Ce chiffre est celui des %s. Pour devenir celui des %s, il doit %s de ${{p}}$ rang{{if:p>1|s}}.' % (selon('t', RANGS), noms, mouvement), 'À chaque rang, on %s par $10$ : il faut %s par $%s$.' % (sens, juste, ev('10^p'))], H4, D4 + ['t+p <= 6' if signe == '+' else 't-p >= 0'], melanger=True)


modele('O4a-multiplier-ou-diviser', 'Changer le rang d\'un chiffre : multiplier ou diviser', 'Choisir l\'opération et le nombre, 10, 100 ou 1 000.', B,
       [deplacer('+', 'multiplier', 'diviser', 'monter', 'Le chiffre doit valoir plus : il faut multiplier.', 'multiplie', '1..4'),
        deplacer('-', 'diviser', 'multiplier', 'descendre', 'Le chiffre doit valoir moins : il faut diviser.', 'divise', '2..4')],
       [{'a': 4, 'b': 7, 'c': 2, 'f': 5, 't': 2, 'p': 2}, {'a': 4, 'b': 7, 'c': 2, 'f': 5, 't': 4, 'p': 2}], delay=45, noeud=DEC)

# --- Objectif 5 : recomposer ------------------------------------------------------------------------------------------
T5 = 'Recomposer un nombre décimal : cas %d'
VIDE = 'Un rang sans chiffre s\'écrit avec un zéro : tu en as oublié %s.'
H5 = 'Place chaque chiffre à son rang, puis écris un zéro dans les rangs vides.'
ECRIT = 'Le nombre formé de %s s\'écrit, en écriture décimale, $?$.'
AB = [var('a', '2..9'), var('b', '2..9')]
ABC = AB + [var('c', '2..9')]
modele('O5a-rang-vide', T5 % 1, 'Unités de numération dans le désordre, avec un rang vide.', A,
       [nombre(ECRIT % ('${{b}}$ %s et ${{a}}$ %s' % (selon('l', RANGS[:2]), selon('h', {4: 'dizaines', 5: 'centaines'}))), 'a*10^(h-3)+b/10^(3-l)',
               [('a*10^(h-3)+b/10', 'Zéro oublié après la virgule', VIDE % 'après la virgule'), ('a+b/10^(3-l)', 'Zéro oublié avant la virgule', VIDE % 'avant la virgule'), ('a+b/10', 'Tous les zéros oubliés', VIDE % 'avant et après la virgule')],
               AB + [var('h', '4|5'), var('l', '0|1')],
               ['${{a}}$ %s, c\'est $%s$. ${{b}}$ %s, c\'est $%s$.' % (selon('h', {4: 'dizaines', 5: 'centaines'}), ev('a*10^(h-3)'), selon('l', RANGS[:2]), d('b/10^(3-l)')), '$%s+%s=%s$.' % (ev('a*10^(h-3)'), d('b/10^(3-l)'), d('a*10^(h-3)+b/10^(3-l)'))], H5),
        nombre(ECRIT % '${{b}}$ dixièmes, ${{a}}$ centaines et ${{c}}$ millièmes', 'a*100+b/10+c/1000',
               [('a*100+b/10+c/100', 'Zéro oublié après la virgule', VIDE % 'après la virgule'), ('a+b/10+c/1000', 'Zéros oubliés avant la virgule', VIDE % 'avant la virgule'), ('a+b/10+c/100', 'Tous les zéros oubliés', VIDE % 'avant et après la virgule')], ABC,
               ['Il n\'y a ni dizaine, ni unité, ni centième : on écrit $0$ à ces rangs.', '$%s+%s+%s=%s$.' % (ev('100*a'), d('b/10'), d('c/1000'), d('a*100+b/10+c/1000'))], H5),
        nombre(ECRIT % '${{c}}$ millièmes, ${{b}}$ unités et ${{a}}$ dizaines', '10*a+b+c/1000',
               [('10*a+b+c/10', 'Zéros oubliés après la virgule', VIDE % 'après la virgule'), ('10*a+b+c/100', 'Un zéro oublié après la virgule', VIDE % 'un après la virgule'), ('10*b+a+c/1000', 'Dizaines et unités échangées', 'Les dizaines s\'écrivent à gauche des unités, même si elles sont données après.')], ABC,
               ['Il n\'y a ni dixième ni centième : on écrit $0$ à ces rangs.', '$%s+{{b}}+%s=%s$.' % (ev('10*a'), d('c/1000'), d('10*a+b+c/1000'))], H5)],
       [{'a': 3, 'b': 5, 'h': 4, 'l': 1}, {'a': 2, 'b': 7, 'c': 4}, {'a': 3, 'b': 5, 'c': 7}], delay=45)

H5B = 'Dix dixièmes font une unité, cent centièmes aussi. Écris chaque groupe comme un nombre décimal, puis ajoute.'
APRESV = 'Tu as écrit tout le premier groupe après la virgule : il contient déjà des unités.'
UNI = 'Tu as compté le premier groupe comme des unités.'
modele('O5b-groupes', T5 % 2, 'Plus de dix dixièmes, plus de cent centièmes.', A,
       [nombre(ECRIT % '${{n}}$ dixièmes et ${{b}}$ millièmes', 'n/10+b/1000', [('n/100+b/1000', 'Tout après la virgule', APRESV), ('n+b/1000', 'Groupe compté en unités', UNI), ('n/10+b/100', 'Rang vide oublié', 'Il n\'y a pas de centième : ce rang s\'écrit avec un zéro.')], [var('n', '11..99'), var('b', '2..9')],
               ['${{n}}$ dixièmes, c\'est $%s$. ${{b}}$ millièmes, c\'est $%s$.' % (d('n/10'), d('b/1000')), '$%s+%s=%s$.' % (d('n/10'), d('b/1000'), d('n/10+b/1000'))], H5B, ['mod(n,10) != 0']),
        nombre(ECRIT % '${{n}}$ dixièmes et ${{b}}$ centièmes', 'n/10+b/100', [('n/100+b/1000', 'Tout après la virgule', APRESV), ('n+b/100', 'Groupe compté en unités', UNI), ('(n+b)/10', 'Centièmes comptés en dixièmes', 'Un centième est dix fois plus petit qu\'un dixième.')], [var('n', '11..99'), var('b', '2..9')],
               ['${{n}}$ dixièmes, c\'est $%s$. ${{b}}$ centièmes, c\'est $%s$.' % (d('n/10'), d('b/100')), '$%s+%s=%s$.' % (d('n/10'), d('b/100'), d('n/10+b/100'))], H5B, ['mod(n,10) != 0']),
        nombre(ECRIT % '${{n}}$ centièmes et ${{b}}$ millièmes', 'n/100+b/1000', [('n/1000+b/10000', 'Tout après la virgule', APRESV), ('n+b/1000', 'Groupe compté en unités', UNI), ('(n+b)/100', 'Millièmes comptés en centièmes', 'Un millième est dix fois plus petit qu\'un centième.')], [var('n', '101..999'), var('b', '2..9')],
               ['${{n}}$ centièmes, c\'est $%s$. ${{b}}$ millièmes, c\'est $%s$.' % (d('n/100'), d('b/1000')), '$%s+%s=%s$.' % (d('n/100'), d('b/1000'), d('n/100+b/1000'))], H5B, ['mod(n,10) != 0'])],
       [{'n': 34, 'b': 5}, {'n': 34, 'b': 5}, {'n': 327, 'b': 5}], delay=45)
