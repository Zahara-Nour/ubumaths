"""Écrit les 8 modèles neufs du groupe « Lire et écrire les nombres » (objectifs 6 à 9).

Usage : python3 docs/wip/questions/objectifs-6e-nombres-decimaux/g2.py scripts/questions/6-objectifs-nombres-decimaux-ecritures
"""
import sys

from commun_6dec import COMPLETE, DECIMALE, DECIMAUX, ENTIERS, cocher, d, ev, groupe, liste, mots, nombre, qcm, selon, var

modele = groupe(sys.argv[1], DECIMAUX)
FRACTIONS = {'constraints': {'spacesFromFourDigits': True, 'spaces': 'off', 'reducedFractions': 'off'}}
EN = 'En chiffres, « %s » s\'écrit $?$.'

# --- Objectif 6 : nombre décimal donné en lettres -------------------------------------------------------------------
T6 = 'Écrire en chiffres un nombre décimal donné en lettres : cas %d'
H6 = 'Écris d\'abord la partie entière. Demande-toi ensuite à quel rang, après la virgule, doit arriver le dernier chiffre.'
UNITS = [7, 12, 15, 24, 36, 48, 75, 92]
CENTAINES = [104, 109, 206, 308, 405, 607]
PARTIES = [13, 25, 34, 47, 62, 78, 96]
PETITS = list(range(2, 10))
L = selon('l', ['millièmes', 'centièmes'])
DER = 'Le dernier chiffre doit arriver au rang des %s.'
RANGFAUX = 'Tu as confondu les centièmes et les millièmes : compte les rangs après la virgule.'
COLLE = 'Il manque la virgule : elle sépare les unités des dixièmes.'
modele('O6a-unites-et-centiemes', T6 % 1, 'Unités et centièmes ou millièmes, avec un rang vide.', '6-101',
       [nombre(EN % ('%s unités et %s %s' % (mots('u', UNITS), mots('b', PETITS), L)), 'u+b/10^(3-l)',
               [('u+b/10', 'Rang vide oublié', 'Ce chiffre ne compte pas des dixièmes : écris un zéro dans chaque rang vide.'), ('u+b/10^(2+l)', 'Centièmes et millièmes confondus', RANGFAUX), ('10*u+b', 'Virgule oubliée', COLLE)],
               [var('u', liste(UNITS)), var('b', '2..9'), var('l', '0|1')], ['La partie entière est ${{u}}$. ' + DER % L, 'Le nombre s\'écrit $%s$.' % d('u+b/10^(3-l)')], H6),
        nombre(EN % ('%s unités et %s millièmes' % (mots('u', UNITS), mots('b', PARTIES))), 'u+b/1000',
               [('u+b/100', 'Rang vide oublié', 'Ces deux chiffres s\'arrêtent aux centièmes : il manque un zéro au rang des dixièmes.'), ('u+b/10000', 'Un zéro de trop', 'Il y a un zéro de trop : le dernier chiffre est au rang des millièmes.'), ('100*u+b', 'Virgule oubliée', COLLE)],
               [var('u', liste(UNITS)), var('b', liste(PARTIES))], ['La partie entière est ${{u}}$. ' + DER % 'millièmes', 'Il n\'y a pas de dixième : on écrit $0$ à ce rang. Le nombre s\'écrit $%s$.' % d('u+b/1000')], H6),
        nombre(EN % ('%s unités et %s %s' % (mots('u', CENTAINES), mots('b', PETITS), L)), 'u+b/10^(3-l)',
               [('u+b/10', 'Rang vide oublié', 'Ce chiffre ne compte pas des dixièmes : écris un zéro dans chaque rang vide.'), ('10*floor(u/100)+mod(u,10)+b/10^(3-l)', 'Zéro des dizaines oublié', 'Il manque le zéro des dizaines dans la partie entière.'), ('u+b/10^(2+l)', 'Centièmes et millièmes confondus', RANGFAUX)],
               [var('u', liste(CENTAINES)), var('b', '2..9'), var('l', '0|1')], ['La partie entière est ${{u}}$ : il n\'y a pas de dizaine. ' + DER % L, 'Le nombre s\'écrit $%s$.' % d('u+b/10^(3-l)')], H6)],
       [[{'u': 12, 'b': 5, 'l': 1}, {'u': 12, 'b': 5, 'l': 0}], {'u': 24, 'b': 47}, {'u': 104, 'b': 9, 'l': 1}], delay=45, noeud=ENTIERS + ' > décomposition')

MILLE = [2, 3, 4, 5, 6, 8, 9]
RESTE = [12, 15, 30, 40, 50, 60]
DIXMILLE = [12, 20, 34, 40, 56, 60]
H6B = 'Après le mot « mille », il faut toujours trois chiffres avant la virgule.'
ENT = 'Après les milliers, il faut trois chiffres avant la virgule : complète avec des zéros.'
APV = 'Écris après la virgule tous les zéros que tu entends.'
modele('O6b-mille-virgule', T6 % 2, 'Nombre avec « mille », lu avec le mot « virgule ».', '6-101',
       [nombre(EN % ('%s-mille-%s virgule zéro %s' % (mots('m', MILLE), mots('c', RESTE), mots('b', PETITS))), '1000*m+c+b/100',
               [('100*m+c+b/100', 'Zéro de la partie entière oublié', ENT), ('1000*m+c+b/10', 'Zéro oublié après la virgule', APV), ('100*m+c+b/10', 'Tous les zéros oubliés', ENT + ' ' + APV)],
               [var('m', liste(MILLE)), var('c', liste(RESTE)), var('b', '2..9')], ['${{m}}$ milliers et ${{c}}$ unités : il n\'y a pas de centaine, la partie entière est $%s$.' % ev('1000*m+c'), 'On ajoute la partie décimale : $%s$.' % d('1000*m+c+b/100')], H6B),
        nombre(EN % ('%s-mille-%s virgule zéro zéro %s' % (mots('m', MILLE), mots('c', PETITS), mots('b', PETITS))), '1000*m+c+b/1000',
               [('10*m+c+b/1000', 'Zéros de la partie entière oubliés', ENT), ('100*m+c+b/1000', 'Un zéro oublié dans la partie entière', ENT), ('1000*m+c+b/100', 'Un zéro oublié après la virgule', APV)],
               [var('m', liste(MILLE)), var('c', '2..9'), var('b', '2..9')], ['${{m}}$ milliers et ${{c}}$ unités : ni centaine, ni dizaine, la partie entière est $%s$.' % ev('1000*m+c'), 'On ajoute la partie décimale : $%s$.' % d('1000*m+c+b/1000')], H6B),
        nombre(EN % ('%s-mille-%s-cents virgule %s' % (mots('m', DIXMILLE, False), mots('c', PETITS), mots('b', PETITS))), '1000*m+100*c+b/10',
               [('1000*m+c+b/10', 'Centaines lues comme des unités', 'Le mot « cents » donne des centaines, pas des unités.'), ('1000000*m+100*c+b/10', 'Mille écrit avec ses trois zéros', 'Tu as écrit trois zéros pour « mille », puis la suite. Ces trois places sont celles des centaines, des dizaines et des unités.'), ('1000*m+100*c+b/100', 'Zéro ajouté après la virgule', 'On n\'entend pas de zéro après la virgule : ce chiffre est au rang des dixièmes.')],
               [var('m', liste(DIXMILLE)), var('c', '2..9'), var('b', '2..9')], ['${{m}}$ milliers et ${{c}}$ centaines : la partie entière est $%s$.' % ev('1000*m+100*c'), 'On ajoute la partie décimale : $%s$.' % d('1000*m+100*c+b/10')], H6B)],
       [{'m': 3, 'c': 40, 'b': 7}, {'m': 2, 'c': 5, 'b': 4}, {'m': 40, 'c': 6, 'b': 5}], delay=60, noeud=ENTIERS + ' > décomposition')

# --- Objectif 7 : grands nombres ---------------------------------------------------------------------------------------
T7 = 'Grands nombres en chiffres et en lettres : cas %d'
H7 = 'Écris les classes dans l\'ordre : milliards, millions, mille, unités. Chacune a trois chiffres, même vide ; seule la première peut en avoir moins.'
VIDE = 'Une classe absente s\'écrit avec trois zéros.'
COMPL = 'Une classe de moins de trois chiffres se complète par des zéros à gauche.'
DIX = [12, 25, 34, 46, 58, 63]
modele('O7a-des-lettres-aux-chiffres', T7 % 1, 'Des lettres aux chiffres, avec une classe vide ou incomplète.', '6-103',
       [nombre(EN % ('%s millions %s' % (mots('M', DIX), mots('U', DIX))), '1000000*M+U',
               [('1000*M+U', 'Classe vide oubliée', 'Il manque la classe des mille. ' + VIDE), ('100000*M+U', 'Classe incomplète', COMPL), ('1000000*M+1000*U', 'Mauvaise classe', 'Tu as écrit les unités dans la classe des mille.')],
               [var('M', liste(DIX)), var('U', liste(DIX))], ['Classe des millions : ${{M}}$ ; classe des mille : $000$ ; classe des unités : $0{{U}}$.', 'Le nombre s\'écrit $%s$.' % ev('1000000*M+U')], H7),
        nombre(EN % ('%s milliards %s-mille' % (mots('G', PETITS), mots('K', DIX, False))), '1000000000*G+1000*K',
               [('1000000*G+1000*K', 'Classe vide oubliée', 'Il manque la classe des millions. ' + VIDE), ('1000000000*G+1000000*K', 'Mauvaise classe', 'Tu as écrit les mille dans la classe des millions.'), ('1000000000*G+K', 'Mille oublié', 'Ce nombre se termine par « mille » : il reste une classe à écrire.')],
               [var('G', '2..9'), var('K', liste(DIX))], ['Classe des milliards : ${{G}}$ ; classe des millions : $000$ ; classe des mille : $0{{K}}$ ; classe des unités : $000$.', 'Le nombre s\'écrit $%s$.' % ev('1000000000*G+1000*K')], H7),
        nombre(EN % ('%s millions %s-mille-%s' % (mots('M', DIX), mots('K', PETITS, False), mots('U', DIX))), '1000000*M+1000*K+U',
               [('10000*M+1000*K+U', 'Classe des mille incomplète', 'Regarde la classe des mille. ' + COMPL), ('100000*M+100*K+U', 'Classe des unités incomplète', 'Regarde la classe des unités. ' + COMPL), ('1000*M+100*K+U', 'Deux classes incomplètes', COMPL)],
               [var('M', liste(DIX)), var('K', '2..9'), var('U', liste(DIX))], ['Classe des millions : ${{M}}$ ; classe des mille : $00{{K}}$ ; classe des unités : $0{{U}}$.', 'Le nombre s\'écrit $%s$.' % ev('1000000*M+1000*K+U')], H7)],
       [{'M': 25, 'U': 12}, {'G': 4, 'K': 34}, {'M': 25, 'K': 3, 'U': 46}], delay=60, noeud=ENTIERS + ' > écritures')

H7B = 'Coupe le nombre en groupes de trois chiffres depuis la droite et nomme chaque groupe.'
GR, PT = 'Tu as décalé les classes : de droite à gauche, unités, mille, millions, milliards.', 'Tu as lu un zéro au mauvais endroit : il est devant ces deux chiffres, pas derrière.'


def dix_fois(nom, valeurs, fin=True):
    from commun_6dec import lettres
    return selon(nom, {v: lettres(10 * v, fin) for v in valeurs})


modele('O7b-des-chiffres-aux-lettres', T7 % 2, 'Des chiffres aux lettres, choisir la bonne écriture.', '6-103',
       [qcm('Le nombre ${{G}}\\,0{{M}}\\,000\\,0{{U}}$ se lit :',
            ['%s milliards %s millions %s' % (mots('G', PETITS), mots('M', DIX), mots('U', DIX)), '%s millions %s-mille-%s' % (mots('G', PETITS), mots('M', DIX, False), mots('U', DIX)),
             '%s milliards %s-mille-%s' % (mots('G', PETITS), mots('M', DIX, False), mots('U', DIX)), '%s milliards %s millions %s' % (mots('G', PETITS), dix_fois('M', DIX), mots('U', DIX))], 0,
            {1: ('Classe vide oubliée', GR), 2: ('Millions et mille confondus', GR), 3: ('Zéro mal lu', PT)}, [var('G', '2..9'), var('M', liste(DIX)), var('U', liste(DIX))],
            ['Classe des milliards : ${{G}}$ ; des millions : ${{M}}$ ; des mille : rien ; des unités : ${{U}}$.', 'On lit : %s milliards %s millions %s.' % (mots('G', PETITS), mots('M', DIX), mots('U', DIX))], H7B, melanger=True),
        qcm('Le nombre ${{M}}\\,0{{K}}\\,{{c}}00$ se lit :',
            ['%s millions %s-mille-%s-cents' % (mots('M', PETITS), mots('K', DIX, False), mots('c', PETITS)), '%s milliards %s millions %s-cents' % (mots('M', PETITS), mots('K', DIX), mots('c', PETITS)),
             '%s millions %s-mille-%s-cents' % (mots('M', PETITS), dix_fois('K', DIX, False), mots('c', PETITS)), '%s millions %s-mille-%s' % (mots('M', PETITS), mots('K', DIX, False), mots('c', PETITS))], 0,
            {1: ('Classes décalées', GR), 2: ('Zéro mal lu', PT), 3: ('Centaines lues comme des unités', 'Le premier chiffre de la classe des unités compte des centaines.')}, [var('M', '2..9'), var('K', liste(DIX)), var('c', '2..9')],
            ['Classe des millions : ${{M}}$ ; des mille : ${{K}}$ ; des unités : ${{c}}00$.', 'On lit : %s millions %s-mille-%s-cents.' % (mots('M', PETITS), mots('K', DIX, False), mots('c', PETITS))], H7B, melanger=True)],
       [{'G': 4, 'M': 25, 'U': 12}, {'M': 7, 'K': 46, 'c': 3}], delay=45, noeud=ENTIERS + ' > écritures')

# --- Objectif 8 : fractions décimales -------------------------------------------------------------------------------------
T8 = 'Fraction décimale et écriture à virgule : cas %d'
NF = DECIMAUX + ' > forme fractionnaire'
H8 = 'Le dénominateur donne le rang du dernier chiffre du numérateur : dixièmes, centièmes ou millièmes.'
RG = 'Le dernier chiffre n\'est pas au bon rang : compte les zéros du dénominateur.'
BARRE = 'Tu as remplacé le trait de fraction par une virgule : il indique un partage.'


def quotient(variables, valeurs_p, conditions):
    return nombre('$$\\frac{{{n}}}{%s}=?$$' % ev('10^p'), 'n/10^p', [('n/10^(p-1)', 'Un rang trop à gauche', RG), ('n/10^(p+1)', 'Un rang trop à droite', RG), ('n+1/10', 'Trait remplacé par une virgule', BARRE)],
                  variables + [var('p', valeurs_p)], ['Le dernier chiffre de ${{n}}$ va au rang des %s.' % selon('p', {1: 'dixièmes', 2: 'centièmes', 3: 'millièmes'}), 'L\'écriture décimale est $%s$.' % d('n/10^p')], H8, conditions)


modele('O8a-de-la-fraction-a-la-virgule', T8 % 1, 'De la fraction décimale à l\'écriture à virgule.', '6-106',
       [quotient([var('n', '101..999')], '1..2', ['mod(n,10) != 0']), quotient([var('n', '2..9')], '2..3', []), quotient([var('n', '1001..9999')], '2..3', ['mod(n,10) != 0']), quotient([var('n', '11..99')], '3', ['mod(n,10) != 0'])],
       [{'n': 407, 'p': 2}, {'n': 7, 'p': 2}, {'n': 2053, 'p': 3}, {'n': 45, 'p': 3}], consigne=DECIMALE, delay=30, noeud=NF, options=FRACTIONS)

H8B = 'Quel est le rang du dernier chiffre demandé par le dénominateur ? Compte tout le nombre à ce rang, partie entière comprise.'
PD = 'Tu n\'as compté que les chiffres après la virgule : la partie entière compte aussi.'
TROPP, PASA = 'Ce nombre est trop petit : compte les zéros du dénominateur.', 'Ce nombre est trop grand : compte les zéros du dénominateur.'


def numerateur(ecrit, p, attendu, erreurs, variables, conditions=()):
    return nombre('$$%s=\\frac{?}{%d}$$' % (ecrit, 10 ** p), attendu, erreurs, variables,
                  ['On compte en %s : dans $%s$, il y en a $%s$.' % ({2: 'centièmes', 3: 'millièmes'}[p], ecrit, ev(attendu)), 'Le numérateur est $%s$.' % ev(attendu)], H8B, conditions)


modele('O8b-de-la-virgule-a-la-fraction', T8 % 2, 'De l\'écriture à virgule à la fraction décimale.', '6-106',
       [numerateur('{{u}}{,}0{{b}}', 2, '100*u+b', [('10*u+b', 'Zéro oublié', 'Tu as oublié le zéro des dixièmes : il compte.'), ('b', 'Partie décimale seule', PD), ('1000*u+10*b', 'Un zéro de trop', PASA)], [var('u', '2..9'), var('b', '1..9')]),
        numerateur('{{u}}{,}{{b}}', 2, '100*u+10*b', [('10*u+b', 'Dixièmes au lieu de centièmes', 'Tu as compté des dixièmes : le dénominateur demande des centièmes.'), ('100*u+b', 'Dixièmes comptés comme des centièmes', 'Le chiffre après la virgule compte des dixièmes : un dixième, c\'est dix centièmes.'), ('10*b', 'Partie décimale seule', PD)], [var('u', '2..9'), var('b', '1..9')]),
        numerateur('{{u}}{,}0{{b}}', 3, '1000*u+10*b', [('100*u+b', 'Centièmes au lieu de millièmes', TROPP), ('1000*u+b', 'Centièmes comptés comme des millièmes', 'Le dernier chiffre compte des centièmes : un centième, c\'est dix millièmes.'), ('10*b', 'Partie décimale seule', PD)], [var('u', '2..9'), var('b', '1..9')])],
       [{'u': 4, 'b': 7}, {'u': 4, 'b': 7}, {'u': 4, 'b': 7}], consigne=COMPLETE, delay=40, noeud=NF, options=FRACTIONS)

H8C = 'Chaque fraction donne un chiffre et son rang. Y a-t-il un rang vide ?'
RV = 'Un rang est vide : il s\'écrit avec un zéro.'
DEC = 'Chaque chiffre est écrit un rang trop à droite : les dixièmes sont juste après la virgule.'


def fr(c, den):
    return '\\frac{%s}{%d}' % (c, den)


abc = [var('a', '2..9'), var('b', '1..9'), var('c', '1..9')]
modele('O8c-somme-de-fractions', T8 % 3, 'Somme d\'un entier et de fractions décimales.', '6-106',
       [nombre('$${{a}}+%s+%s=?$$' % (fr('{{b}}', 10), fr('{{c}}', 1000)), 'a+b/10+c/1000', [('a+b/10+c/100', 'Rang vide oublié', RV), ('a+b/100+c/1000', 'Mauvais rang', 'Regarde le premier dénominateur : ce chiffre est juste après la virgule.'), ('a+(b+c)/10', 'Numérateurs ajoutés', 'Ces deux chiffres ne sont pas au même rang : on ne les ajoute pas.')], abc,
               ['${{b}}$ va au rang des dixièmes et ${{c}}$ au rang des millièmes. Il n\'y a pas de centième : on écrit $0$.', 'L\'écriture décimale est $%s$.' % d('a+b/10+c/1000')], H8C),
        nombre('$${{a}}+%s+%s=?$$' % (fr('{{b}}', 100), fr('{{c}}', 1000)), 'a+b/100+c/1000', [('a+b/10+c/100', 'Rang vide oublié', RV), ('a+b/10+c/1000', 'Mauvais rang', 'Regarde le premier dénominateur : ce chiffre n\'est pas au rang des dixièmes.'), ('a+(b+c)/100', 'Numérateurs ajoutés', 'Ces deux chiffres ne sont pas au même rang : on ne les ajoute pas.')], abc,
               ['${{b}}$ va au rang des centièmes et ${{c}}$ au rang des millièmes. Il n\'y a pas de dixième : on écrit $0$.', 'L\'écriture décimale est $%s$.' % d('a+b/100+c/1000')], H8C),
        nombre('$${{a}}+%s=?$$' % fr('{{b}}', 100), 'a+b/100', [('a+b/10', 'Rang vide oublié', RV), ('a+b/1000', 'Un zéro de trop', DEC), ('a+b', 'Dénominateur oublié', 'Tu as ajouté le numérateur : regarde le dénominateur.')], abc[:2],
               ['${{b}}$ va au rang des centièmes. Il n\'y a pas de dixième : on écrit $0$.', 'L\'écriture décimale est $%s$.' % d('a+b/100')], H8C)],
       [{'a': 4, 'b': 1, 'c': 7}, {'a': 4, 'b': 1, 'c': 7}, {'a': 4, 'b': 3}], consigne=DECIMALE, delay=40, noeud=NF, options=FRACTIONS)

# --- Objectif 9 : reconnaître un nombre décimal --------------------------------------------------------------------------
Q9 = 'Parmi ces nombres, lesquels sont des nombres décimaux ?'
H9 = 'Peut-on l\'écrire comme une fraction de dénominateur $1$, $10$, $100$… ? Un nombre entier le peut aussi.'
INF = 'En posant la division, on ne s\'arrête jamais : ce nombre n\'a pas d\'écriture décimale exacte.'
BASE = 'Un nombre décimal peut s\'écrire comme une fraction de dénominateur $1$, $10$, $100$… Les nombres entiers sont donc des nombres décimaux.'
modele('O9a-cocher-les-decimaux', 'Cocher les nombres décimaux', 'Entiers, écritures à virgule et fractions.', '6-104',
       [cocher(Q9, ['${{n}}$', '$\\frac{{{a}}}{100}$', '$\\frac{7}{20}$'], [('$\\frac{{{b}}}{3}$', 'Tiers', INF)], [var('n', '11..99'), var('a', '3|7|9|13|27'), var('b', '1|2|4|5')],
               [BASE, '$\\frac{7}{20}=\\frac{35}{100}$ : c\'est un nombre décimal.', 'Le nombre $\\frac{{{b}}}{3}$ n\'est pas un nombre décimal : la division ne s\'arrête jamais.'], H9),
        cocher(Q9, ['${{u}}{,}0{{c}}$', '$\\frac{{{a}}}{4}$'], [('$\\frac{{{b}}}{9}$', 'Neuvièmes', INF), ('$\\frac{{{k}}}{7}$', 'Septièmes', INF)], [var('u', '2..9'), var('c', '1..9'), var('a', '1|3|5|7'), var('b', '1|2|4|5'), var('k', '1..6')],
               [BASE, '$\\frac{{{a}}}{4}=\\frac{%s}{100}$ : c\'est un nombre décimal.' % ev('25*a'), 'Les divisions par $9$ et par $7$ ne s\'arrêtent pas : les deux autres fractions ne sont pas des nombres décimaux.'], H9),
        cocher(Q9, ['${{n}}$', '$\\frac{{{a}}}{5}$', '${{u}}{,}{{c}}$'], [('$\\frac{{{b}}}{6}$', 'Sixièmes', INF)], [var('n', '100|250|400|1000'), var('a', '1|2|3|4'), var('u', '11..99'), var('c', '1..9'), var('b', '1|5|7')],
               [BASE, '$\\frac{{{a}}}{5}=\\frac{%s}{10}$ : c\'est un nombre décimal.' % ev('2*a'), 'Le nombre $\\frac{{{b}}}{6}$ n\'est pas un nombre décimal : la division ne s\'arrête jamais.'], H9)],
       [{'n': 12, 'a': 3, 'b': 1}, {'u': 4, 'c': 7, 'a': 3, 'b': 2, 'k': 3}, {'n': 250, 'a': 3, 'u': 12, 'c': 5, 'b': 5}], delay=45, options=FRACTIONS)
