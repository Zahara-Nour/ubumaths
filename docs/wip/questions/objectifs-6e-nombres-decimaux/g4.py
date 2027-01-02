"""Écrit les 10 modèles neufs du groupe « Comparer, encadrer, arrondir » (objectifs 15 à 21).

Usage : python3 docs/wip/questions/objectifs-6e-nombres-decimaux/g4.py scripts/questions/6-objectifs-nombres-decimaux-comparer
"""
import sys

from commun_6dec import DECIMAUX, SIGNE, case, choix, cocher, d, distinctes, err, ev, groupe, nombre, positions, qcm, selon, spec, var, variation

DOSSIER = sys.argv[1]
modele = groupe(DOSSIER, DECIMAUX + ' > ordre')
ARR, ENC = DECIMAUX + ' > arrondis et ordres de grandeur', DECIMAUX + ' > encadrement'
# « 6,0 » est une bonne écriture d'un résultat au dixième
ZEROS = {'constraints': {'spacesFromFourDigits': True, 'spaces': 'off', 'zeros': 'off'}}

# --- Objectif 15 : comparer ---------------------------------------------------------------------------------------------
T15 = 'Comparer deux nombres décimaux : cas %d'
H15 = 'Compare les parties entières, puis les dixièmes, puis les centièmes… Arrête-toi au premier rang différent.'
SIGNES = ['$<$', '$=$', '$>$']


def comparer(x, y, juste, erreurs, variables, etapes, conditions=()):
    return variation('$$%s~\\ldots~%s$$\n\n%s' % (x, y, choix(SIGNES, melanger=False)), variables, [case(str(juste), [err(str(i), *e) for i, e in erreurs.items()])],
                     etapes + ['$%s%s%s$.' % (x, ['<', '=', '>'][juste], y)], H15, conditions)


LONG = ('Le plus long cru le plus grand', 'Le nombre de chiffres après la virgule ne dit pas lequel est le plus grand : compare les dixièmes.')
COURT = ('Le plus court cru le plus grand', 'Le nombre de chiffres après la virgule ne dit pas lequel est le plus grand : compare les dixièmes.')
ABC = [var('u', '0..19'), var('a', '1..9'), var('b', '1..9'), var('c', '1..9')]
DIX = 'Les parties entières sont égales. On compare les dixièmes : ${{a}}%s{{b}}$.'
U = '{{u}}{,}'
modele('O15a-nombres-de-longueurs-differentes', T15 % 1, 'Pas le même nombre de chiffres après la virgule.', '6-109',
       [comparer(U + '{{a}}', U + '{{b}}{{c}}', 2, {0: LONG}, ABC, [DIX % '>'], ['a > b']),
        comparer(U + '{{a}}{{c}}{{k}}', U + '{{b}}', 0, {2: LONG}, ABC + [var('k', '1..9')], [DIX % '<'], ['a < b']),
        comparer(U + '{{a}}', U + '{{b}}{{c}}', 0, {2: COURT}, ABC, [DIX % '<'], ['a < b'])],
       [{'u': 4, 'a': 7, 'b': 2, 'c': 5}, {'u': 4, 'a': 1, 'b': 3, 'c': 2, 'k': 5}, {'u': 4, 'a': 3, 'b': 5, 'c': 6}], consigne=SIGNE, delay=20)

UA = [var('u', '1..19'), var('a', '1..9')]
FIN = 'Un zéro à la fin de la partie décimale ne change pas le nombre : compare les dixièmes.'
MIL = 'Ce zéro est entre la virgule et le chiffre : il compte, il dit qu\'il n\'y a pas de dixième.'
modele('O15b-avec-des-zeros', T15 % 2, 'Zéros à la fin ou juste après la virgule.', '6-109',
       [comparer(U + '{{a}}', U + '{{a}}0', 1, {0: ('Zéro final compté', FIN), 2: ('Le plus court cru le plus grand', FIN)}, UA, ['${{a}}$ dixièmes, c\'est ${{a}}0$ centièmes : le zéro final ne change rien.'], ['a > 1']),
        comparer(U + '{{a}}', U + '0{{a}}', 2, {0: LONG, 1: ('Zéro ignoré', MIL)}, UA, ['Les parties entières sont égales. On compare les dixièmes : ${{a}}>0$.']),
        comparer(U + '0{{a}}', U + '{{a}}0', 0, {1: ('Zéro ignoré', MIL), 2: ('Zéros échangés', MIL)}, UA, ['Les parties entières sont égales. On compare les dixièmes : $0<{{a}}$.'])],
       [{'u': 3, 'a': 5}] * 3, consigne=SIGNE, delay=20)

# --- Objectif 17 : problèmes ----------------------------------------------------------------------------------------------
T17 = 'Comparer pour répondre à un problème : cas %d'
H17 = 'Compare les parties entières, puis les dixièmes, et seulement ensuite les centièmes.'
PLUSLONG = 'Ce nombre a plus de chiffres après la virgule, mais ce n\'est pas ce qui compte : regarde les dixièmes.'
PLUSCOURT = 'Ce nombre a moins de chiffres après la virgule, mais ce n\'est pas ce qui compte : regarde les dixièmes.'


def tour(i, noms):
    """Le i-ème nom après un décalage tiré (variable `r`) : la bonne réponse change de nom à chaque tirage."""
    return selon('mod(r+%d,%d)' % (i, len(noms)), noms)


ELEVES = ['Léa', 'Tom', 'Inès']
LIEUX = ['au marché', 'à l\'épicerie', 'au supermarché']
LIEU = ['Au marché', 'À l\'épicerie', 'Au supermarché']
E0, E1, E2 = (tour(i, ELEVES) for i in range(3))
L0, L1, L2 = (tour(i, LIEUX) for i in range(3))
S = [var('r', '0..2'), var('u', '2..4'), var('a', '3..9'), var('b', '1..9'), var('c', '1..9')]
modele('O17a-le-plus-grand-ou-le-plus-petit', T17 % 1, 'Trouver le saut le plus long, le prix le plus bas.', '6-109',
       [qcm('Au saut en longueur, %s a sauté ${{u}}{,}{{a}}$ mètres, %s ${{u}}{,}%s{{b}}$ mètres et %s ${{u}}{,}0{{b}}{{c}}$ mètres. Qui a sauté le plus loin ?' % (E0, E1, ev('a-1'), E2), [E0, E1, E2], 0,
            {1: ('Deux chiffres plus grands qu\'un', PLUSLONG), 2: ('Le plus long cru le plus grand', PLUSLONG)}, S,
            ['Les parties entières sont égales. On compare les dixièmes : ${{a}}$ pour %s, $%s$ pour %s et $0$ pour %s.' % (E0, ev('a-1'), E1, E2), E0 + ' a sauté le plus loin.'], H17, melanger=True),
        qcm('Un kilogramme de pommes coûte ${{u}}{,}{{a}}$ euros %s, ${{u}}{,}%s{{b}}$ euros %s et ${{u}}{,}0{{c}}$ euros %s. Où est-il le moins cher ?' % (L0, ev('a-1'), L1, L2), [tour(i, LIEU) for i in range(3)], 2,
            {0: ('Le plus court cru le plus petit', PLUSCOURT), 1: ('Dixièmes mal comparés', 'Compare les dixièmes des trois prix : l\'un d\'eux n\'en a aucun.')}, S,
            ['Les parties entières sont égales. On compare les dixièmes : ${{a}}$ %s, $%s$ %s et $0$ %s.' % (L0, ev('a-1'), L1, L2), 'Le prix le plus bas se trouve %s.' % L2], H17, melanger=True)],
       [[{'r': 0, 'u': 3, 'a': 4, 'b': 2, 'c': 5}, {'r': 1, 'u': 3, 'a': 4, 'b': 2, 'c': 5}]] * 2, delay=45)

COUREURS = ['Léa', 'Tom', 'Inès', 'Noé']


def classer(enonce, unite, valeurs, variables, etapes, hint, conditions):
    lignes = ''.join('- %s : $%s$ %s\n' % (p, v, unite) for p, v in zip([tour(i, COUREURS) for i in range(4)], valeurs))
    return variation(enonce + '\n\n```ranger\nsigne: aucun\n' + lignes + '```', variables, [], etapes, hint, conditions)


ORDRE = ', '.join(tour(i, COUREURS) for i in range(4))
R = [var('r', '0..3'), var('u', '12..18'), var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
modele('O17b-classer', T17 % 2, 'Classer les résultats d\'une course ou d\'un lancer.', '6-109',
       [classer('Voici les temps de quatre élèves à la course. Range les élèves du premier arrivé au dernier.', 'secondes', ['{{u}}{,}0{{b}}', '{{u}}{,}{{a}}', '{{u}}{,}{{a}}{{c}}', '{{eval:u+1}}{,}1'], R,
                ['Le premier arrivé a mis le moins de temps : on range les temps du plus petit au plus grand.', '${{u}}{,}0{{b}}<{{u}}{,}{{a}}<{{u}}{,}{{a}}{{c}}<{{eval:u+1}}{,}1$.', 'L\'ordre d\'arrivée est %s.' % ORDRE], 'Le premier arrivé a-t-il mis le plus de temps ou le moins de temps ?', []),
        classer('Voici les lancers de quatre élèves. Range les élèves du lancer le plus long au plus court.', 'mètres', ['{{eval:u+1}}{,}1', '{{u}}{,}{{a}}{{c}}', '{{u}}{,}{{a}}', '{{u}}{,}0{{b}}'], R,
                ['On range les longueurs de la plus grande à la plus petite.', '${{eval:u+1}}{,}1>{{u}}{,}{{a}}{{c}}>{{u}}{,}{{a}}>{{u}}{,}0{{b}}$.', 'L\'ordre est %s.' % ORDRE], 'Compare d\'abord les parties entières, puis les dixièmes.', [])],
       [{'r': 1, 'u': 14, 'a': 3, 'b': 9, 'c': 5}] * 2, delay=75)
positions(DOSSIER, 'O17b-classer', [{'r': 1, 'u': 14, 'a': 3, 'b': 9, 'c': 5}] * 2)

# --- Objectif 18 : encadrer --------------------------------------------------------------------------------------------------
T18 = 'Encadrer un nombre décimal au rang demandé : cas %d'
AU = selon('k', ['à l\'unité', 'au dixième', 'au centième'])
NOM = selon('k', ['unité', 'dixième', 'centième'])
H18 = 'Coupe le nombre au rang demandé, puis ajoute un à ce rang.'
XN = 'N/1000'
LO = 'floor(N/10^(3-k))/10^k'
RAUTRE = 'Ce n\'est pas le rang demandé : relis la consigne.'


def encadrer(enonce, x, lo, hi, elo, ehi, variables, etapes, conditions=()):
    """`elo`, `ehi` : (expression, nom, message) pour chaque borne."""
    return variation(enonce + '\n\n$$?<%s<?$$' % d(x), variables, [case(d(lo), [err(d(e), n, m) for e, n, m in elo]), case(d(hi), [err(d(e), n, m) for e, n, m in ehi])], etapes, H18,
                     distinctes(lo, *(e[0] for e in elo)) + distinctes(hi, *(e[0] for e in ehi)) + list(conditions))


def libre(valeurs_k, autre):
    la = 'floor(N/10^(3-%s))/10^%s' % (autre, autre)
    return encadrer('Encadre $%s$ %s près.' % (d(XN), AU), XN, LO, LO + '+1/10^k',
                    [(la, 'Mauvais rang', RAUTRE), (XN + '-1/10^k', 'Un enlevé sans couper', 'Tu as enlevé un au rang demandé, mais il faut couper le nombre à ce rang.')],
                    [(la + '+1/10^' + autre, 'Mauvais rang', RAUTRE), (XN + '+1/10^k', 'Un ajouté sans couper', 'Tu as ajouté un au rang demandé, mais il faut d\'abord couper le nombre à ce rang.')],
                    [var('N', '1101..29899'), var('k', valeurs_k)], ['On coupe $%s$ %s : $%s$.' % (d(XN), AU, d(LO)), 'On ajoute $1$ %s : $%s$.' % (NOM, d(LO + '+1/10^k'))],
                    ['mod(N,10) != 0', 'mod(floor(N/10),10) != 0', 'mod(floor(N/10),10) != 9', 'mod(floor(N/100),10) != 0', 'mod(floor(N/100),10) != 9', 'mod(floor(N/1000),10) != 9'])


modele('O18a-sans-retenue', T18 % 1, 'À l\'unité, au dixième ou au centième, sans retenue.', '6-113', [libre('0|1', '(k+1)'), libre('2', '1')],
       [[{'N': 3478, 'k': 0}, {'N': 3478, 'k': 1}], {'N': 3478, 'k': 2}], delay=45, noeud=ENC)

RET = 'Après neuf, on passe à dix : il faut ajouter un au rang de gauche.'
RET2 = 'Tu as enlevé un au rang demandé, mais il suffit de couper le nombre à ce rang.'
SUITE = ['On coupe au rang demandé : $%s$.', 'On ajoute $1$ %s. Comme il y en a déjà $9$, on passe au rang de gauche : $%s$.']
modele('O18b-avec-un-neuf', T18 % 2, 'Avec un 9 au rang demandé.', '6-113',
       [encadrer('Encadre $%s$ au dixième près.' % d('u+9/10+c/100'), 'u+9/10+c/100', 'u+9/10', 'u+1', [('u+8/10', 'Un enlevé', RET2), ('u', 'Mauvais rang', RAUTRE)],
                 [('u+1/10', 'Retenue oubliée', RET), ('u+1+c/100', 'Un ajouté sans couper', 'Coupe d\'abord le nombre au rang demandé.')], [var('u', '1..28'), var('c', '1..9')], [SUITE[0] % d('u+9/10'), SUITE[1] % ('dixième', d('u+1'))]),
        encadrer('Encadre $%s$ au centième près.' % d('u+a/10+9/100+c/1000'), 'u+a/10+9/100+c/1000', 'u+a/10+9/100', 'u+(a+1)/10', [('u+a/10+8/100', 'Un enlevé', RET2), ('u+a/10', 'Mauvais rang', RAUTRE)],
                 [('u+a/10+1/100', 'Retenue oubliée', RET), ('u+(a+1)/10+c/1000', 'Un ajouté sans couper', 'Coupe d\'abord le nombre au rang demandé.')], [var('u', '1..28'), var('a', '1..8'), var('c', '1..9')], [SUITE[0] % d('u+a/10+9/100'), SUITE[1] % ('centième', d('u+(a+1)/10'))]),
        encadrer('Encadre $%s$ à l\'unité près.' % d('10*t+9+c/10'), '10*t+9+c/10', '10*t+9', '10*t+10', [('10*t+8', 'Un enlevé', RET2), ('10*t', 'Encadré à la dizaine', RAUTRE)],
                 [('10*t', 'Retenue oubliée', RET), ('10*t+10+c/10', 'Un ajouté sans couper', 'Coupe d\'abord le nombre au rang demandé.')], [var('t', '1..18'), var('c', '1..9')], [SUITE[0] % ev('10*t+9'), SUITE[1] % ('unité', ev('10*t+10'))])],
       [{'u': 5, 'c': 7}, {'u': 5, 'a': 3, 'c': 7}, {'t': 3, 'c': 6}], delay=45, noeud=ENC, options=ZEROS)

# --- Objectif 20 : arrondir ----------------------------------------------------------------------------------------------------
T20 = 'Arrondir au rang demandé : cas %d'
H20 = 'Regarde le chiffre juste après le rang demandé : est-il plus petit que cinq ?'
SUIV = 'mod(floor(N/10^(2-k)),10)'
COUPE, PLUS = 'floor(N/10^(3-k))/10^k', '(floor(N/10^(3-k))+1)/10^k'
TRONQ = 'Tu as seulement coupé le nombre : regarde le chiffre suivant.'


def arrondir(haut):
    juste, faux = (PLUS, COUPE) if haut else (COUPE, PLUS)
    autre = 'floor(N/10^(3-(mod(k+1,3)))+1/2)/10^(mod(k+1,3))'
    erreur = ('Nombre coupé', TRONQ) if haut else ('Valeur du dessus', 'Tu as pris la valeur du dessus : le chiffre suivant est plus petit que cinq.')
    return nombre('L\'arrondi de $%s$ %s est $?$.' % (d(XN), AU), juste, [(faux, *erreur), (autre, 'Mauvais rang', RAUTRE), ('N/1000+1/10^k' if haut else 'N/1000-1/10^k', 'Nombre non coupé', 'Un arrondi s\'arrête au rang demandé : rien après.')], [var('N', '1101..29899'), var('k', '0..2')],
                  ['Après le rang demandé, le chiffre $%s$ est %s.' % (ev(SUIV), 'supérieur ou égal à $5$, on prend la valeur du dessus' if haut else 'plus petit que $5$, on garde la valeur du dessous'), 'L\'arrondi est $%s$.' % d(juste)], H20,
                  ['mod(N,10) != 0', SUIV + (' >= 5' if haut else ' < 5'), 'mod(floor(N/10),10) != 0', 'mod(floor(N/10),10) != 9', 'mod(floor(N/100),10) != 0', 'mod(floor(N/100),10) != 9', 'mod(floor(N/1000),10) != 9'])


modele('O20a-unite-dixieme-centieme', T20 % 1, 'À l\'unité, au dixième ou au centième.', '6-111', [arrondir(True), arrondir(False)],
       [[{'N': 3678, 'k': 0}, {'N': 3478, 'k': 1}, {'N': 3478, 'k': 2}], [{'N': 3478, 'k': 0}, {'N': 3628, 'k': 1}, {'N': 3673, 'k': 2}]], delay=30, noeud=ARR)

AR20 = 'L\'arrondi de $%s$ %s est $?$.'
ET20 = 'Après le rang demandé, le chiffre ${{c}}$ est supérieur ou égal à $5$, on prend la valeur du dessus. Comme il y a déjà $9$ au rang demandé, on passe au rang de gauche.'
modele('O20b-avec-un-neuf', T20 % 2, 'Avec un 9 au rang demandé.', '6-111',
       [nombre(AR20 % (d('u+9/10+c/100'), 'au dixième'), 'u+1', [('u+1/10', 'Retenue oubliée', RET), ('u+9/10', 'Nombre coupé', TRONQ), ('u', 'Neuf devenu zéro', RET)], [var('u', '1..28'), var('c', '5..9')], [ET20, 'L\'arrondi est $%s$, qu\'on peut écrire $%s{,}0$.' % (ev('u+1'), ev('u+1'))], H20),
        nombre(AR20 % (d('u+a/10+9/100+c/1000'), 'au centième'), 'u+(a+1)/10', [('u+a/10+1/100', 'Retenue oubliée', RET), ('u+a/10+9/100', 'Nombre coupé', TRONQ), ('u+a/10', 'Neuf devenu zéro', RET)], [var('u', '1..28'), var('a', '1..8'), var('c', '5..9')], [ET20, 'L\'arrondi est $%s$, qu\'on peut écrire $%s0$.' % (d('u+(a+1)/10'), d('u+(a+1)/10'))], H20),
        nombre(AR20 % (d('10*t+9+c/10'), 'à l\'unité'), '10*t+10', [('10*t', 'Retenue oubliée', RET), ('10*t+9', 'Nombre coupé', TRONQ), ('10*t+10+c/10', 'Nombre non coupé', 'Un arrondi à l\'unité est un nombre entier.')], [var('t', '1..18'), var('c', '5..9')], [ET20, 'L\'arrondi est $%s$.' % ev('10*t+10')], H20)],
       [{'u': 5, 'c': 7}, {'u': 5, 'a': 3, 'c': 7}, {'t': 3, 'c': 6}], [spec('écrit avec son zéro', 0, ['6,0'], 'correct', {'u': '5', 'c': '7'}), spec('écrit avec son zéro', 1, ['5,40'], 'correct', {'u': '5', 'a': '3', 'c': '7'})], delay=30, noeud=ARR, options=ZEROS)

# --- Objectif 21 : à partir de l'arrondi --------------------------------------------------------------------------------------------
H21 = 'Entre quels nombres se trouvent tous ceux qui donnent cet arrondi ? Il y en a aussi en dessous.'
UA2 = [var('u', '1..28'), var('a', '1..8')]
V21 = UA2 + [var('b', '1..4'), var('c', '5..9'), var('f', '5..9'), var('g', '1..4')]
Q21 = 'Parmi ces nombres, lesquels ont pour arrondi %s %s ?'
DESSUS, DESSOUS = 'Ce nombre commence bien, mais son arrondi est la valeur du dessus.', 'Ce nombre est trop petit : son arrondi est la valeur du dessous.'
modele('O21a-cocher-les-nombres', 'Retrouver un nombre à partir de son arrondi : cas 1', 'Cocher les nombres qui ont l\'arrondi donné.', '6-111',
       [cocher(Q21 % ('au dixième', '${{u}}{,}{{a}}$'), ['$%s$' % d('u+a/10+b/100'), '$%s$' % d('u+(a-1)/10+c/100')], [('$%s$' % d('u+a/10+f/100'), 'Nombre coupé', DESSUS), ('$%s$' % d('u+(a-1)/10+g/100'), 'Trop petit', DESSOUS)], V21,
               ['Les nombres qui ont cet arrondi vont de $%s$ compris à $%s$ non compris.' % (d('u+a/10-5/100'), d('u+a/10+5/100')), 'Ce sont $%s$ et $%s$.' % (d('u+a/10+b/100'), d('u+(a-1)/10+c/100'))], H21),
        cocher(Q21 % ('à l\'unité', '${{u}}$'), ['$%s$' % d('u+b/10'), '$%s$' % d('u-1+c/10')], [('$%s$' % d('u+f/10'), 'Nombre coupé', DESSUS), ('$%s$' % d('u-1+g/10'), 'Trop petit', DESSOUS)], [x for x in V21 if x['name'] != 'a'],
               ['Les nombres qui ont cet arrondi vont de $%s$ compris à $%s$ non compris.' % (d('u-5/10'), d('u+5/10')), 'Ce sont $%s$ et $%s$.' % (d('u+b/10'), d('u-1+c/10'))], H21, ['u > 1'])],
       [{'u': 3, 'a': 5, 'b': 2, 'c': 7, 'f': 8, 'g': 3}, {'u': 7, 'b': 2, 'c': 6, 'f': 8, 'g': 3}], delay=45, noeud=ARR)


def trouver(v, demi, exemple, ou, variables, pareil):
    c = case(d(exemple))  # case jugée par sa règle seule : pas d'erreur prévue possible
    c.update(rulesSuffice=True, validationRules=[{'type': 'ensemble', 'ensemble': '[%s;%s[ \\setminus \\{%s\\}' % (d('%s-%s' % (v, demi)), d('%s+%s' % (v, demi)), d(v)), 'description': 'L\'arrondi de ce nombre n\'est pas celui demandé.'}])
    return variation('Un nombre différent de $%s$ et dont l\'arrondi %s est $%s$ : $?$' % (d(v), ou, d(v)), variables, [c],
                     ['Tous les nombres de $%s$ compris à $%s$ non compris ont cet arrondi.' % (d('%s-%s' % (v, demi)), d('%s+%s' % (v, demi))), 'Par exemple, $%s$ convient, et $%s$ aussi.' % (d(exemple), d(pareil))], H21)


F = {'u': '3', 'a': '5'}
modele('O21b-ecrire-un-nombre', 'Retrouver un nombre à partir de son arrondi : cas 2', 'Écrire un nombre qui a l\'arrondi donné ; toute réponse juste est acceptée.', '6-111',
       [trouver('u+a/10', '5/100', 'u+a/10+2/100', 'au dixième', UA2, 'u+a/10-3/100'),
        trouver('u', '5/10', 'u+2/10', 'à l\'unité', [var('u', '2..28')], 'u-3/10')],
       [F, {'u': 7}],
       [spec('juste : ' + r, 0, [r], 'correct', F) for r in ('3,45', '3,47', '3,54', '3,549')] + [spec('faux : ' + r, 0, [r], 'incorrect', F) for r in ('3,44', '3,5', '3,55', '3,6')]
       + [spec('juste : ' + r, 1, [r], 'correct', {'u': '7'}) for r in ('6,5', '7,49')] + [spec('faux : ' + r, 1, [r], 'incorrect', {'u': '7'}) for r in ('6,4', '7', '7,5')], delay=45, noeud=ARR)
