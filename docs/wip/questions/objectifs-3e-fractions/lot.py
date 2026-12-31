"""Écrit les 16 modèles neufs du chapitre « fractions » de 3e (paquets validés : docs/archive/wip/objectifs-3e-fractions-progress.md).

Usage : python3 docs/wip/questions/objectifs-3e-fractions/lot.py scripts/questions
Un dossier par groupe : 3e-objectifs-fractions-{premiers,simplifier,calculer,problemes}. Un `id` déjà écrit est gardé.
« les a/b » : toujours a >= 2 dans un énoncé en français.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-2de-calcul-algebrique'))

from commun import IRREDUCTIBLE, calcul, case, distinctes, err, ev, frac, groupe, qcm, spec, var, variation  # noqa: E402

RACINE = sys.argv[1]
G = ('3',)
F = 'reducedFraction'
FRACTIONS = 'Nombres et calculs > Fractions : sens et écritures'
CALCULS = 'Nombres et calculs > Fractions : calculs'
DEC = {'acceptDecimal': True}


def lot(nom, noeud):
    return groupe(os.path.join(RACINE, '3e-objectifs-fractions-' + nom), noeud, G)


def fr(a, b):
    return frac('{{%s}}' % a, '{{%s}}' % b, True)


def fe(a, b):
    return frac(ev(a), ev(b), True)


AB, CD = fr('a', 'b'), fr('c', 'd')
IRR = ['gcd(a,b) == 1', 'gcd(c,d) == 1']

# === Nombres premiers ===================================================================================================
modele = lot('premiers', 'Arithmétique > Divisibilité > critères de divisibilité')
NON2 = ('Critère de 2', 'Le chiffre des unités est impair : le nombre n\'est pas divisible par 2.')
NON3 = ('Critère de 3', 'La somme des chiffres n\'est pas un multiple de 3.')
NON5 = ('Critère de 5', 'Le chiffre des unités n\'est ni 0 ni 5.')
NON9 = ('Critère de 9', 'La somme des chiffres n\'est pas un multiple de 9.')
NOMS = ['2', '3', '5', '9']


def criteres(pas, bornes, justes, erreurs, conditions):
    chiffres = [var('u', 'eval:mod(n,10)'), var('d', 'eval:mod((n-u)/10,10)'), var('c', 'eval:(n-10*d-u)/100'), var('s', 'eval:c+d+u')]
    noms = ['$%s$' % NOMS[i] for i in justes]
    return variation('Coche tous les nombres par lesquels ${{n}}$ est divisible.\n\n```choix\nplusieurs: oui\nmelanger: non\n- $2$\n- $3$\n- $5$\n- $9$\n```',
                     [var('k', bornes), var('n', 'eval:%d*k' % pas)] + chiffres, [case(';'.join(map(str, justes)), [err(str(i), *e) for i, e in erreurs.items()])],
                     ['**Par $2$ et par $5$** : le chiffre des unités est ${{u}}$.', '**Par $3$ et par $9$** : la somme des chiffres ${{c}}$, ${{d}}$ et ${{u}}$ est ${{s}}$.',
                      '${{n}}$ est divisible par ' + ', '.join(noms[:-1]) + ' et ' + noms[-1] + '.'],
                     'Pour $2$ et $5$, regarde le dernier chiffre ; pour $3$ et $9$, la somme des chiffres.', conditions)


modele('O1a-cocher-criteres', 'Critères de divisibilité par 2, 3, 5 et 9', 'Cocher parmi 2, 3, 5 et 9.', None,
       [criteres(6, '17..166', [0, 1], {2: NON5, 3: NON9}, ['mod(n,5) != 0', 'mod(n,9) != 0']),
        criteres(45, '3..22', [1, 2, 3], {0: NON2}, ['mod(n,2) != 0']),
        criteres(10, '11..99', [0, 2], {1: NON3, 3: NON9}, ['mod(n,3) != 0']),
        criteres(18, '6..55', [0, 1, 3], {2: NON5}, ['mod(n,5) != 0']),
        criteres(15, '7..66', [1, 2], {0: NON2, 3: NON9}, ['mod(n,2) != 0', 'mod(n,9) != 0'])],
       [{'k': 19}, {'k': 5}, {'k': 14}, {'k': 8}, {'k': 11}])

# === Simplifier et comparer ==============================================================================================
modele = lot('simplifier', FRACTIONS + ' > simplification')
RENV = ('Fraction renversée', 'Tu as renversé la fraction : le numérateur reste au numérateur.')
NUMSEUL = ('Numérateur seul divisé', 'Tu as divisé le numérateur, mais pas le dénominateur : on divise les deux par le même nombre.')
DENSEUL = ('Dénominateur seul divisé', 'Tu as divisé le dénominateur, mais pas le numérateur : on divise les deux par le même nombre.')
H7 = 'Cherche un nombre qui divise à la fois le numérateur et le dénominateur, puis recommence tant que c\'est possible.'
T7 = 'Écrire une fraction irréductible : cas %d'


def simplifier(facteurs):
    r = 'p/q'
    faux = ['q/p', 'p/(g*q)', 'g*p/q']
    return calcul(fe('g*p', 'g*q'), ev(r), [(ev(f), *e) for f, e in zip(faux, (RENV, NUMSEUL, DENSEUL))], [var('g', facteurs), var('p', '2..9'), var('q', '2..9')],
                  ['${{g}}$ divise les deux nombres, car ${{eval:g*p}}={{g}}\\times{{p}}$ et ${{eval:g*q}}={{g}}\\times{{q}}$.', '$%s=%s$.' % (fe('g*p', 'g*q'), fr('p', 'q'))],
                  H7, ['gcd(p,q) == 1', 'g*p <= 99', 'g*q <= 99'] + distinctes(r, *faux), F)


modele('O7a-petits-nombres', T7 % 1, 'Petits nombres : un seul diviseur commun premier, ou plusieurs divisions possibles.', '3-001',
       [simplifier('3|5|7'), simplifier('4|6|8|9|10|12')], [{'g': 7, 'p': 9, 'q': 2}, {'g': 12, 'p': 2, 'q': 3}], consigne=IRREDUCTIBLE, delay=45)

SIGNE = ('Signe faux', 'Vérifie le signe : le quotient de deux nombres de signes contraires est négatif, celui de deux nombres de même signe est positif.')


def signes(haut, bas, moins):
    r = '-p/q' if moins else 'p/q'
    faux = ['p/q' if moins else '-p/q', '-q/p' if moins else 'q/p']
    regle = 'Un seul signe moins : le quotient est négatif.' if moins else 'Deux signes moins : le quotient est positif.'
    enonce = '\\dfrac{ %s }{ %s }' % (haut, bas)
    return calcul(enonce, ev(r), [(ev(f), *e) for f, e in zip(faux, (SIGNE, RENV))], [var('g', '3..9'), var('p', '2..9'), var('q', '2..9')],
                  [regle, 'On divise ${{eval:g*p}}$ et ${{eval:g*q}}$ par ${{g}}$, ce qui donne $%s=%s%s$.' % (enonce, '-' if moins else '', fr('p', 'q'))],
                  'Trouve d\'abord le signe du quotient, puis simplifie.', ['gcd(p,q) == 1', 'g*p <= 72', 'g*q <= 72'] + distinctes(r, *faux), F)


modele('O7b-signes-moins', T7 % 2, 'Avec un ou deux signes moins.', '3-001',
       [signes('-' + ev('g*p'), ev('g*q'), True), signes(ev('g*p'), '-' + ev('g*q'), True), signes('-' + ev('g*p'), '-' + ev('g*q'), False)],
       [{'g': 6, 'p': 3, 'q': 5}] * 3, consigne=IRREDUCTIBLE, delay=45)

# --- Objectif 9 -----------------------------------------------------------------------------------------------------------
GARDE = ('Numérateur inchangé', 'Quand on multiplie le dénominateur, il faut multiplier aussi le numérateur par le même nombre.')
TROPGRAND = ('Produit des dénominateurs', 'C\'est bien un dénominateur commun, mais il y en a un plus petit.')
SOMME = ('Somme des dénominateurs', 'Tu as ajouté les dénominateurs : cherche plutôt un multiple commun.')


def communs(variables, conditions, etape, inchange):
    bas = [err('{{eval:b*d}}', *TROPGRAND), err('{{eval:b+d}}', *SOMME)]
    return variation('Écris ces deux fractions avec le plus petit dénominateur commun possible.\n\n$$%s=\\dfrac{?}{?}\\qquad%s=\\dfrac{?}{?}$$' % (AB, CD),
                     [var('b', variables[0]), var('d', variables[1]), var('a', '1..11'), var('c', '1..14'), var('m', 'eval:b*d/gcd(b,d)')],
                     [case(ev('a*m/b'), [err('{{a}}', *GARDE)]), case('{{m}}', bas), case(ev('c*m/d'), [] if inchange else [err('{{c}}', *GARDE)]), case('{{m}}', bas)],
                     [etape, '$%s=\\dfrac{ %s }{ {{m}} }$.' % (AB, ev('a*m/b')), '$%s=\\dfrac{ %s }{ {{m}} }$.' % (CD, ev('c*m/d'))],
                     'Récite la table du plus grand dénominateur jusqu\'à trouver un multiple de l\'autre.', IRR + conditions + ['a < 2*b', 'c < 2*d', 'm <= 60'])


modele('O9a-plus-petit-denominateur-commun', 'Écrire deux fractions avec le plus petit dénominateur commun', 'L\'élève trouve lui-même le dénominateur commun.', None,
       [communs(('4|6|8|9|10|12|15', '4|6|8|9|10|12|15'), ['b != d', 'gcd(b,d) > 1', 'mod(b,d) != 0', 'mod(d,b) != 0'], 'Le plus petit multiple commun à ${{b}}$ et ${{d}}$ est ${{m}}$.', False),
        communs(('3..8', '6..24'), ['d > b', 'mod(d,b) == 0'], '${{d}}$ est un multiple de ${{b}}$ : le plus petit dénominateur commun est ${{m}}$.', True)],
       [{'b': 6, 'd': 8, 'a': 5, 'c': 3}, {'b': 6, 'd': 18, 'a': 5, 'c': 7}], noeud=FRACTIONS + ' > ordre', delay=75)

# --- Objectif 10 ----------------------------------------------------------------------------------------------------------


def simple(x):
    return fe('%s/gcd(%s,D)' % (x, x), 'D/gcd(%s,D)' % x)


def ranger(D, valeurs):
    termes = ['-' + simple('x'), '-' + simple('y'), simple('z'), simple('w')]
    return variation('Range ces nombres dans l\'ordre croissant.\n\n```ranger\nsigne: <\n' + ''.join('- $%s$\n' % t for t in termes) + '```',
                     [var('D', str(D))] + [var(n, valeurs) for n in 'xyzw'], [],
                     ['On écrit tout avec le dénominateur ${{D}}$, puis on compare les numérateurs : $-{{x}} < -{{y}} < {{z}} < {{w}}$.',
                      'Entre deux nombres négatifs, le plus petit est celui qui est le plus loin de zéro.',
                      '$%s$.' % ' < '.join(termes[:2]), '$%s$.' % ' < '.join(termes[2:])],
                     'Les nombres négatifs sont les plus petits. Compare ensuite les fractions deux par deux, avec le même dénominateur.',
                     ['x > y', 'z < w', 'gcd(x,D) != gcd(y,D)', 'gcd(z,D) != gcd(w,D)', 'x != z', 'x != w', 'y != z', 'y != w'])


# Positions affichées (graine des specs), lues par `positions-ranger.ts` ; à relire si l'énoncé ou `JEUX10` change
POS = {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']}
JEUX10 = [{'D': 12, 'x': 9, 'y': 8, 'z': 3, 'w': 10}, {'D': 20, 'x': 15, 'y': 14, 'z': 8, 'w': 10}]


def specs10():
    s = []
    for vi, jeu in enumerate(JEUX10):
        p = POS[vi]
        s.append(spec('Dans l\'ordre', vi, p, 'correct', jeu))
        s.append(spec('Négatifs rangés comme des positifs', vi, [p[1], p[0], p[2], p[3]], 'incorrect', jeu))
        s.append(spec('Ordre décroissant', vi, p[::-1], 'incorrect', jeu))
    return s


modele('O10a-ranger-avec-negatifs', 'Ranger des fractions positives et négatives', 'Deux fractions négatives, deux positives.', None,
       [ranger(12, '2|3|4|6|8|9|10|14|15|16'), ranger(20, '4|5|8|10|12|14|15|16|18|24|25')], JEUX10, en_plus=specs10(), noeud=FRACTIONS + ' > ordre', delay=75)

# === Calculer ============================================================================================================
modele = lot('calculer', CALCULS + ' > multiplication')
T12 = 'Multiplier des fractions : cas %d'
P12 = [var('a', '1..9'), var('b', '2..9'), var('c', '1..9'), var('d', '2..9')]
CROIX = ('Produit en croix', 'Pour multiplier, on multiplie les numérateurs entre eux et les dénominateurs entre eux, sans renverser de fraction.')


def produit(formule, moins):
    s = '-' if moins else ''
    r, faux = s + 'a*c/(b*d)', ['a*c/(b*d)' if moins else '-a*c/(b*d)', s + 'a*d/(b*c)']
    regle = 'Un seul facteur est négatif : le produit est négatif.' if moins else 'Les deux facteurs sont négatifs : le produit est positif.'
    return calcul(formule, ev(r), [(ev(f), *e) for f, e in zip(faux, (('Signe faux', regle.split(' : ')[0] + ' : vérifie le signe du produit.'), CROIX))], P12,
                  [regle, 'On multiplie les numérateurs, puis les dénominateurs : $\\dfrac{ {{a}}\\times{{c}} }{ {{b}}\\times{{d}} }=%s$.' % ev('a*c/(b*d)'), 'Le résultat est $%s$.' % ev(r)],
                  'Trouve d\'abord le signe du produit, puis simplifie si tu peux.', IRR + ['b != d', 'mod(a*c,b*d) != 0'] + distinctes(r, *faux), F)


modele('O12a-signes-moins', T12 % 1, 'Avec un ou deux signes moins.', None,
       [produit('-%s\\times%s' % (AB, CD), True), produit('%s\\times\\left(-%s\\right)' % (AB, CD), True), produit('\\left(-%s\\right)\\times\\left(-%s\\right)' % (AB, CD), False)],
       [{'a': 3, 'b': 4, 'c': 2, 'd': 5}] * 3, consigne=IRREDUCTIBLE, delay=60)

DEUX = ('Dénominateur multiplié aussi', 'Tu as multiplié le numérateur et le dénominateur : la fraction n\'a pas changé. Seul le numérateur est multiplié.')
BAS = ('Dénominateur multiplié', 'Tu as multiplié le dénominateur : c\'est le numérateur qu\'il faut multiplier.')
PLUS = ('Addition au lieu du produit', 'Tu as additionné : ici, on multiplie.')
modele('O12b-entier-par-fraction', T12 % 2, 'Un entier par une fraction.', None,
       [calcul(f, ev('n*a/b'), [(ev('a/b'), *DEUX), (ev('a/(n*b)'), *BAS), (ev('n+a/b'), *PLUS)], [var('n', '2..9'), var('a', '1..9'), var('b', '3..9')],
               ['${{n}}=\\dfrac{ {{n}} }{1}$ : on multiplie le numérateur par ${{n}}$, le dénominateur ne change pas.', '$\\dfrac{ {{n}}\\times{{a}} }{ {{b}} }=%s$.' % ev('n*a/b')],
               'Un entier est une fraction de dénominateur $1$.', ['gcd(a,b) == 1', 'mod(n*a,b) != 0'] + distinctes('n*a/b', 'a/b', 'a/(n*b)', 'n+a/b'), F)
        for f in ('{{n}}\\times' + AB, AB + '\\times{{n}}')],
       [{'n': 3, 'a': 2, 'b': 7}] * 2, consigne=IRREDUCTIBLE, delay=45)

# === Problèmes ===========================================================================================================
modele = lot('problemes', CALCULS)
P3 = '3-003'
T16 = 'Choisir le calcul d\'un problème de fractions : cas %d'
PART = [var('a', '2..5'), var('b', '3..9')]
CPART = ['gcd(a,b) == 1', 'a < b']


def quel(enonce, options, erreurs, variables, etapes, hint, conditions):
    return qcm(enonce, ['$%s$' % o for o in options], 0, {i + 1: e for i, e in enumerate(erreurs)}, variables, etapes, hint, conditions, melanger=True)


N = '{{N}}'
RENVERSE = ('Division dans le mauvais sens', 'C\'est la bonne opération, mais dans le mauvais sens.')
SOUS = ('Soustraction', 'Une fraction du tout ne se soustrait pas à une quantité en litres ou en kilomètres.')
modele('O16a-multiplier-ou-diviser', T16 % 1, 'Multiplier ou diviser : on cherche la partie, le tout ou le nombre de parts.', P3,
       [quel('Une cuve contient ${{N}}$ litres d\'eau. On utilise les $%s$ de cette eau.\n\nQuel calcul donne le nombre de litres utilisés ?' % AB,
             [N + '\\times' + AB, N + '\\div' + AB, N + '-' + AB, AB + '\\div' + N],
             [('Division au lieu du produit', 'On connaît le tout et on cherche une partie : on multiplie le tout par la fraction.'), SOUS, ('Division au lieu du produit', 'On connaît le tout et on cherche une partie : on multiplie le tout par la fraction.')],
             PART + [var('k', '5..20'), var('N', 'eval:k*b')], ['Les ${{N}}$ litres sont le tout, et on cherche une partie de ce tout.', 'On multiplie : ${{N}}\\times%s$.' % AB],
             'Les ${{N}}$ litres sont-ils le tout, ou une partie du tout ?', CPART),
        quel('Les $%s$ d\'un trajet mesurent ${{N}}$ kilomètres.\n\nQuel calcul donne la longueur du trajet entier, en kilomètres ?' % AB,
             [N + '\\div' + AB, N + '\\times' + AB, N + '+' + AB, AB + '\\div' + N],
             [('Produit au lieu de la division', 'Ce calcul donne une partie de ${{N}}$ kilomètres, alors que le trajet entier est plus long.'), ('Addition', 'On n\'ajoute pas une fraction du trajet à une longueur en kilomètres.'), RENVERSE],
             PART + [var('k', '5..20'), var('N', 'eval:k*a')], ['En notant $L$ la longueur du trajet, $%s\\times L={{N}}$.' % AB, 'On divise : $L={{N}}\\div%s$.' % AB],
             'Les ${{N}}$ kilomètres sont-ils le tout, ou une partie du tout ?', CPART),
        quel('Une bouteille contient $%s$ de litre de sirop. On remplit des flacons de $\\dfrac{1}{ {{d}} }$ de litre.\n\nQuel calcul donne le nombre de flacons remplis ?' % AB,
             [AB + '\\div\\dfrac{1}{ {{d}} }', AB + '\\times\\dfrac{1}{ {{d}} }', AB + '-\\dfrac{1}{ {{d}} }', '\\dfrac{1}{ {{d}} }\\div' + AB],
             [('Produit au lieu de la division', 'Ce produit est plus petit que $1$ : ce n\'est pas un nombre de flacons.'), ('Soustraction', 'Ce calcul donne ce qui reste après un seul flacon.'), RENVERSE],
             PART + [var('k', '2..4'), var('d', 'eval:k*b')], ['On cherche combien de fois $\\dfrac{1}{ {{d}} }$ tient dans $%s$.' % AB, 'On divise : $%s\\div\\dfrac{1}{ {{d}} }$.' % AB],
             'Combien de fois un flacon tient-il dans la bouteille ?', CPART)],
       [{'a': 2, 'b': 5, 'k': 10}, {'a': 2, 'b': 5, 'k': 9}, {'a': 3, 'b': 4, 'k': 2}], delay=60)

QUATRE = [var('a', '2..5'), var('b', '3..9'), var('c', '2..5'), var('d', '3..9')]
CQUATRE = IRR + ['a < b', 'c < d', 'b != d']
RESTAB = '\\left(1-%s\\right)\\times%s' % (AB, CD)
DEUXPARTS = '1-%s-%s' % (AB, CD)
DUTOUT = ('Part du tout au lieu du reste', 'La seconde fraction est une part de ce qui reste, pas du tout.')
modele('O16b-reste-ou-part-du-reste', T16 % 2, 'Ce qui reste, une fraction du reste ou une fraction d\'une partie.', P3,
       [quel('Dans un champ, les $%s$ de la surface sont en blé et les $%s$ de la surface sont en maïs. Le reste est en herbe.\n\nQuel calcul donne la fraction du champ qui est en herbe ?' % (AB, CD),
             [DEUXPARTS, RESTAB, AB + '+' + CD, '1-%s\\times%s' % (AB, CD)],
             [('Part du reste', 'Les deux fractions sont des parts du champ entier : la seconde n\'est pas une part du reste.'), ('Somme', 'Cette somme donne la part en blé ou en maïs, pas celle en herbe.'), ('Produit des deux parts', 'Les deux parts sont prises sur le même champ : on les soustrait toutes les deux.')],
             QUATRE, ['Les deux fractions sont des parts du même champ, qui vaut $1$.', 'On enlève les deux parts : $%s$.' % DEUXPARTS], 'De quoi chaque fraction est-elle une part ?', CQUATRE + ['a/b+c/d < 1']),
        quel('Malik dépense les $%s$ de son argent pour un jeu, puis les $%s$ de ce qui lui reste pour un livre.\n\nQuel calcul donne la fraction de son argent dépensée pour le livre ?' % (AB, CD),
             [RESTAB, '%s\\times%s' % (AB, CD), DEUXPARTS, AB + '+' + CD],
             [('Part de la première dépense', 'Le livre est payé avec ce qui reste, pas avec l\'argent du jeu.'), ('Ce qui reste, avec deux parts du tout', 'La seconde fraction est une part de ce qui reste, et on cherche le prix du livre, pas le reste.'), DUTOUT],
             QUATRE, ['Après le jeu, il reste $1-%s$ de son argent.' % AB, 'On prend les $%s$ de ce reste : $%s$.' % (CD, RESTAB)], 'Quelle fraction de son argent lui reste-t-il après le jeu ?', CQUATRE),
        quel('Les $%s$ des élèves d\'un collège mangent à la cantine. Parmi eux, les $%s$ prennent un dessert.\n\nQuel calcul donne la fraction des élèves du collège qui mangent à la cantine et prennent un dessert ?' % (AB, CD),
             ['%s\\times%s' % (CD, AB), AB + '+' + CD, RESTAB, AB + '-' + CD],
             [('Somme', 'La seconde fraction est une part de la première : on n\'ajoute pas.'), ('Part du reste', 'Les élèves cherchés mangent à la cantine : ils ne sont pas dans le reste.'), ('Différence', 'La seconde fraction est une part de la première : on ne soustrait pas.')],
             QUATRE, ['La seconde fraction est une part de ceux qui mangent à la cantine.', 'Prendre les $%s$ de $%s$, c\'est multiplier : $%s\\times%s$.' % (CD, AB, CD, AB)], 'La seconde fraction est une part de quoi ?', CQUATRE)],
       [{'a': 2, 'b': 5, 'c': 2, 'd': 7}, {'a': 2, 'b': 5, 'c': 3, 'd': 4}, {'a': 2, 'b': 3, 'c': 3, 'd': 5}], delay=75)

# --- Objectif 17 ----------------------------------------------------------------------------------------------------------
T17 = 'Calculer une fraction d\'une quantité ou d\'une fraction : cas %d'
UNEPART = ('Une seule part', 'C\'est la valeur d\'une seule part : il en faut ${{a}}$.')
RESTE = ('Reste', 'C\'est ce qui reste, pas la partie demandée.')


def quantite(texte, fin):
    r = 'k*a'
    return variation((texte % AB) + '\n\n' + fin, PART + [var('k', '4..15'), var('N', 'eval:k*b')],
                     [case(ev(r), [err('{{k}}', *UNEPART), err(ev('N-k*a'), *RESTE), err(ev('N*b/a'), 'Division par la fraction', 'Tu as divisé par la fraction : le résultat est plus grand que le tout.')])],
                     ['On partage ${{N}}$ en ${{b}}$ parts égales : ${{N}}\\div{{b}}={{k}}$.', 'On prend ${{a}}$ parts : ${{a}}\\times{{k}}=%s$.' % ev(r)],
                     'Prendre une fraction d\'une quantité, c\'est multiplier la quantité par la fraction.', CPART + distinctes(r, 'k', 'N-k*a', 'N*b/a'))


modele('O17a-d-une-quantite', T17 % 1, 'Fraction d\'une quantité.', P3,
       [quantite('Un collège compte ${{N}}$ élèves de troisième. Les $%s$ d\'entre eux viennent à vélo.', 'Le nombre d\'élèves de troisième qui viennent à vélo est $?$.'),
        quantite('Un film dure ${{N}}$ minutes. Awa en a déjà regardé les $%s$.', 'Awa a déjà regardé $?$ minutes du film.')],
       [{'a': 2, 'b': 5, 'k': 12}, {'a': 3, 'b': 8, 'k': 15}], delay=60, noeud=CALCULS + ' > fraction d\'une quantité')


def fraction(texte, fin):
    r = 'a*c/(b*d)'
    return variation((texte % (AB, CD)) + '\n\n' + fin + ' est $?$.', QUATRE,
                     [case(ev(r), [err(ev('a/b+c/d'), 'Somme des fractions', 'La seconde fraction est une part de la première : on multiplie, on n\'ajoute pas.'), err(ev('(1-a/b)*c/d'), 'Part du reste', 'La seconde fraction est une part de la première partie, pas de ce qui reste.'),
                                   err(ev('a*d/(b*c)'), 'Division', 'Prendre une fraction d\'une fraction, c\'est multiplier, pas diviser.')], F)],
                     ['On prend les $%s$ de $%s$ : on multiplie.' % (CD, AB), '$%s\\times%s=%s$.' % (CD, AB, ev(r))], 'La seconde fraction est une part de quoi ?', CQUATRE + distinctes(r, 'a/b+c/d', '(1-a/b)*c/d', 'a*d/(b*c)'))


modele('O17b-d-une-fraction', T17 % 2, 'Fraction d\'une fraction.', P3,
       [fraction('Les $%s$ d\'un terrain sont cultivés.\n\nLes $%s$ de la partie cultivée sont plantés de pommes de terre.', 'La fraction du terrain plantée de pommes de terre'),
        fraction('Les $%s$ des livres d\'une médiathèque sont des romans.\n\nLes $%s$ de ces romans sont des romans policiers.', 'La fraction des livres de la médiathèque qui sont des romans policiers')],
       [{'a': 2, 'b': 3, 'c': 3, 'd': 5}, {'a': 3, 'b': 4, 'c': 2, 'd': 5}], consigne=IRREDUCTIBLE, delay=75, noeud=CALCULS + ' > fraction d\'une quantité')

# --- Objectif 20 ----------------------------------------------------------------------------------------------------------
T20 = 'Retrouver une quantité quand on en connaît une fraction : cas %d'
MULT = ('Produit au lieu de la division', 'Tu as pris une fraction de la quantité donnée : la quantité cherchée est plus grande.')


def tout(texte, fin):
    return variation((texte % AB) + '\n\n' + fin, PART + [var('k', '3..15'), var('N', 'eval:k*a')], [case(ev('k*b'), [err(ev('N*a/b'), *MULT), err('{{k}}', 'Une seule part', 'C\'est la valeur d\'une seule part : le tout en compte ${{b}}$.')])],
                     ['${{a}}$ parts valent ${{N}}$, donc une part vaut ${{N}}\\div{{a}}={{k}}$.', 'Le tout compte ${{b}}$ parts : ${{b}}\\times{{k}}=%s$.' % ev('k*b')],
                     'Cherche d\'abord la valeur d\'une seule part.', CPART + distinctes('k*b', 'N*a/b', 'k'))


modele('O20a-partie-connue', T20 % 1, 'On connaît la partie.', P3,
       [tout('Les $%s$ d\'une corde mesurent ${{N}}$ mètres.', 'La corde entière mesure $?$ mètres.'), tout('Lou a lu ${{N}}$ pages : ce sont les $%s$ de son livre.', 'Le livre compte $?$ pages.')],
       [{'a': 2, 'b': 5, 'k': 6}, {'a': 3, 'b': 8, 'k': 14}], delay=75)


def restant(texte, fin):
    return variation((texte % AB) + '\n\n' + fin, PART + [var('k', '3..12'), var('q', 'eval:b-a'), var('R', 'eval:k*q')],
                     [case(ev('k*b'), [err(ev('R*b/a'), 'Partie confondue avec le reste', 'La quantité donnée est ce qui reste : ce n\'est pas la partie déjà prise.'), err(ev('R*q/b'), *MULT), err('{{k}}', 'Une seule part', 'C\'est la valeur d\'une seule part : le tout en compte ${{b}}$.')])],
                     ['Il reste $1-%s=%s$ du tout.' % (AB, fr('q', 'b')), '${{q}}$ parts valent ${{R}}$, donc une part vaut ${{R}}\\div{{q}}={{k}}$.', 'Le tout compte ${{b}}$ parts : ${{b}}\\times{{k}}=%s$.' % ev('k*b')],
                     'Quelle fraction du tout reste-t-il ?', CPART + ['q >= 2', 'q != a'] + distinctes('k*b', 'R*b/a', 'R*q/b', 'k'))


modele('O20b-reste-connu', T20 % 2, 'On connaît ce qui reste.', P3,
       [restant('Inès dépense les $%s$ de son argent. Il lui reste ${{R}}$ €.', 'Au départ, Inès avait $?$ €.'), restant('Un cycliste a déjà parcouru les $%s$ de son trajet. Il lui reste ${{R}}$ kilomètres à parcourir.', 'Le trajet entier mesure $?$ kilomètres.')],
       [{'a': 2, 'b': 5, 'k': 6}, {'a': 3, 'b': 8, 'k': 7}], delay=90)

modele('O20c-etapes', 'Méthode : les étapes pour retrouver une quantité', 'Une part, puis le tout ; ou la fraction qui reste, puis le tout.', P3,
       [variation('Les $%s$ d\'un trajet mesurent ${{N}}$ kilomètres.\n\nUne seule part, soit $\\dfrac{1}{ {{b}} }$ du trajet, mesure $?$ kilomètres.\n\nLe trajet entier mesure $?$ kilomètres.' % AB, PART + [var('k', '3..15'), var('N', 'eval:k*a')],
                  [case('{{k}}', [err(ev('N/b'), 'Division par le dénominateur', 'Les ${{N}}$ kilomètres représentent ${{a}}$ parts, pas ${{b}}$.')]), case(ev('k*b'), [err(ev('N*b'), 'Toutes les parts comptées comme le tout', 'C\'est une seule part qu\'il faut multiplier par ${{b}}$, pas les ${{N}}$ kilomètres.')])],
                  ['${{a}}$ parts mesurent ${{N}}$ kilomètres : une part mesure ${{N}}\\div{{a}}={{k}}$ kilomètres.', 'Le trajet entier compte ${{b}}$ parts : ${{b}}\\times{{k}}=%s$ kilomètres.' % ev('k*b')], 'Combien de parts les ${{N}}$ kilomètres représentent-ils ?', CPART),
        variation('Zoé a lu les $%s$ d\'un livre. Il lui reste ${{R}}$ pages à lire.\n\nLa fraction du livre qui lui reste à lire est $?$.\n\nLe livre entier compte $?$ pages.' % AB, PART + [var('k', '5..20'), var('q', 'eval:b-a'), var('R', 'eval:k*q')],
                  [{**case(fr('q', 'b').replace('dfrac', 'frac'), [err(fr('a', 'b').replace('dfrac', 'frac'), 'Fraction déjà lue', 'C\'est la fraction déjà lue : on cherche celle qui reste.')]), **DEC}, case(ev('k*b'), [err(ev('R*b/a'), 'Partie confondue avec le reste', 'Les ${{R}}$ pages sont celles qui restent, pas celles déjà lues.')])],
                  ['Il reste $1-%s=%s$ du livre.' % (AB, fr('q', 'b')), '${{q}}$ parts font ${{R}}$ pages : une part fait ${{R}}\\div{{q}}={{k}}$ pages.', 'Le livre entier compte ${{b}}$ parts : ${{b}}\\times{{k}}=%s$ pages.' % ev('k*b')], 'Le livre entier vaut $1$.', CPART + ['q >= 2', 'q != a'])],
       [{'a': 2, 'b': 5, 'k': 6}, {'a': 2, 'b': 5, 'k': 15}], delay=90)

# --- Objectif 21 ----------------------------------------------------------------------------------------------------------
PRODUIT = ('Produit au lieu de la division', 'Tu as multiplié : on cherche combien de fois une part tient dans la quantité, donc on divise.')
modele('O21a-nombre-de-parts', 'Trouver combien de parts on peut faire', 'Quantité entière, puis quantité en fraction.', P3,
       [variation('On verse ${{N}}$ litres de jus dans des bouteilles de $%s$ de litre.\n\nOn remplit exactement $?$ bouteilles.' % AB, PART + [var('k', '2..8'), var('N', 'eval:k*a')], [case(ev('k*b'), [err(ev('N*a/b'), *PRODUIT)])],
                  ['On divise : ${{N}}\\div%s={{N}}\\times%s$.' % (AB, fr('b', 'a')), 'On obtient $%s$ bouteilles.' % ev('k*b')], 'Combien de fois une bouteille tient-elle dans ${{N}}$ litres ?', CPART + distinctes('k*b', 'N*a/b')),
        variation('Une carafe contient $%s$ de litre de sirop. On remplit des verres de $%s$ de litre.\n\nOn remplit exactement $?$ verres.' % (fr('p', 'q'), CD),
                  [var('c', '2|3'), var('d', '8|10|12|15|16|20|24'), var('m', '3..12'), var('p', 'eval:m*c/gcd(m*c,d)'), var('q', 'eval:d/gcd(m*c,d)')], [case('{{m}}', [err(ev('p*c/(q*d)'), *PRODUIT), err(ev('1/m'), 'Division dans le mauvais sens', 'Tu as divisé dans le mauvais sens : c\'est la carafe que l\'on partage en verres.')])],
                  ['On divise : $%s\\div%s=%s\\times%s$.' % (fr('p', 'q'), CD, fr('p', 'q'), fr('d', 'c')), 'On obtient ${{m}}$ verres.'], 'Combien de fois un verre tient-il dans la carafe ?', ['gcd(c,d) == 1', 'p < q', 'q <= 10', 'q != d'])],
       [{'a': 3, 'b': 4, 'k': 2}, {'c': 3, 'd': 20, 'm': 5}], delay=75)

INVERSE = ('Fraction non inversée', 'Diviser par une fraction, c\'est multiplier par son inverse.')


def division(texte, quant, fin, variables, resultat, conditions, faux):
    return variation(texte + '\n\nComplète le calcul du nombre de %s.\n\n$$%s\\div\\,?=%s\\times\\,?$$\n\nOn obtient $?$ %s.' % (fin, quant, quant, fin), variables,
                     [{**case(frac('{{a}}', '{{b}}'), [err(frac('{{b}}', '{{a}}'), 'Diviseur renversé', 'Ici, on divise par la longueur d\'un morceau, telle qu\'elle est donnée.')]), **DEC},
                      {**case(frac('{{b}}', '{{a}}'), [err(frac('{{a}}', '{{b}}'), *INVERSE)]), **DEC}, case(resultat, [err(faux, *PRODUIT)])],
                     ['On cherche combien de fois $%s$ tient dans $%s$ : on divise.' % (AB, quant), 'Diviser par $%s$, c\'est multiplier par $%s$.' % (AB, fr('b', 'a')), 'On obtient $%s$ %s.' % (resultat, fin)],
                     'Diviser par une fraction, c\'est multiplier par son inverse.', conditions)


modele('O21b-ecrire-la-division', 'Écrire la division qui donne le nombre de parts', 'La division, le produit par l\'inverse, le résultat.', P3,
       [division('On coupe une corde de ${{N}}$ mètres en morceaux de $%s$ de mètre.' % AB, N, 'morceaux', PART + [var('k', '2..8'), var('N', 'eval:k*a')], ev('k*b'), CPART + distinctes('k*b', 'N*a/b'), ev('N*a/b')),
        division('On coupe un ruban de $%s$ de mètre en morceaux de $%s$ de mètre.' % (fr('p', 'q'), AB), fr('p', 'q'), 'morceaux',
                 [var('a', '2|3'), var('b', '8|10|15|16|20'), var('m', '3..9'), var('p', 'eval:m*a/gcd(m*a,b)'), var('q', 'eval:b/gcd(m*a,b)')], '{{m}}', ['gcd(a,b) == 1', 'p < q', 'q != b'], ev('p*a/(q*b)'))],
       [{'a': 3, 'b': 4, 'k': 2}, {'a': 3, 'b': 20, 'm': 5}], delay=90)
