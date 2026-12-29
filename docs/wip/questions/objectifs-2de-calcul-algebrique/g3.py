"""Écrit les 16 modèles neufs du groupe « Fractions et quotients » (objectifs 15 à 20).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g3.py scripts/questions/2de-objectifs-calcul-algebrique-fractions
"""
import sys

from commun import G, IRREDUCTIBLE, calcul, case, cocher, distinctes, err, ev, frac, groupe, var, variation

LITTERAL = 'Algèbre > Calcul littéral'
modele = groupe(sys.argv[1], LITTERAL + ' > expressions fractionnaires', G)
F = 'reducedFraction'


def fr(a, b):
    return frac('{{%s}}' % a, '{{%s}}' % b, True)


AB, CD = fr('a', 'b'), fr('c', 'd')
IRR = ['gcd(a,b) == 1', 'gcd(c,d) == 1']

# --- Objectif 15 : additionner et soustraire ------------------------------------------------------------------------------------
T15 = 'Additionner et soustraire des fractions : cas %d'
H15 = 'Il faut d\'abord le même dénominateur : cherche un multiple commun des deux dénominateurs.'
MEME = 'On ne peut pas %s les dénominateurs : écris d\'abord les deux fractions avec le même dénominateur.'
NUM = 'En changeant le dénominateur, il faut aussi multiplier le numérateur.'
COMMUN = [var('b', '4|6|8|9|10|12|15'), var('d', '4|6|8|9|10|12|15'), var('a', '1..11'), var('c', '1..11'), var('m', 'eval:b*d/gcd(b,d)')]
modele('O15a-denominateurs-differents', T15 % 1, 'Dénominateurs différents, aucun multiple de l\'autre.', '2-272',
       [calcul(AB + s + CD, ev(r), [(frac(ev('a%sc' % s), ev('b%sd' % s)), 'Opération sur les dénominateurs', MEME % verbe), (ev('(a%sc)/m' % s), 'Numérateurs non multipliés', NUM)], COMMUN,
               ['Un dénominateur commun est ${{m}}$ : $%s=\\dfrac{ %s }{ {{m}} }$ et $%s=\\dfrac{ %s }{ {{m}} }$.' % (AB, ev('a*m/b'), CD, ev('c*m/d')), '$\\dfrac{ %s%s%s }{ {{m}} }=%s$.' % (ev('a*m/b'), s, ev('c*m/d'), ev(r))], H15,
               IRR + ['b != d', 'gcd(b,d) > 1', 'mod(b,d) != 0', 'mod(d,b) != 0', 'a%sc != 0' % s, 'a < 2*b', 'c < 2*d', 'm <= 60'] + distinctes(r, '(a%sc)/(b%sd)' % (s, s), '(a%sc)/m' % s) + ([r + ' != 0'] if s == '-' else []), F)
        for s, r, verbe in (('-', 'a/b-c/d', 'soustraire'), ('+', 'a/b+c/d', 'ajouter'))],
       [{'a': 5, 'b': 6, 'c': 1, 'd': 4}, {'a': 5, 'b': 6, 'c': 3, 'd': 4}], consigne=IRREDUCTIBLE, delay=60)

H15B = 'Écris l\'entier comme une fraction qui a le même dénominateur que l\'autre.'
ENTIER = 'L\'entier n\'a pas le même dénominateur que la fraction : écris-le d\'abord comme une fraction.'
modele('O15b-entier-et-fraction', T15 % 2, 'Un entier et une fraction.', '2-272',
       [calcul(f, ev(r), [(ev(faux), 'Entier non transformé', ENTIER), (ev(autre), 'Erreur de signe', signe)], [var('n', '2..6'), var('b', '3..9'), var('a', '1..13')],
               ['${{n}}=\\dfrac{ %s }{ {{b}} }$.' % ev('n*b'), '$%s=\\dfrac{ %s }{ {{b}} }=%s$.' % (f, detail, ev(r))], H15B, ['gcd(a,b) == 1'] + cond + distinctes(r, faux, autre), F)
        for f, r, faux, autre, signe, detail, cond in [
            ('{{n}}-' + AB, 'n-a/b', '(n-a)/b', 'a/b-n', 'Regarde l\'ordre de la soustraction : quel nombre est le plus grand ?', ev('n*b') + '-{{a}}', []),
            (AB + '-{{n}}', 'a/b-n', '(a-n)/b', 'n-a/b', 'Regarde l\'ordre de la soustraction : quel nombre est le plus grand ?', '{{a}}-' + ev('n*b'), []),
            ('{{n}}+' + AB, 'n+a/b', '(n+a)/b', 'n-a/b', 'Il s\'agit d\'une addition, pas d\'une soustraction.', ev('n*b') + '+{{a}}', [])]],
       [{'n': 2, 'a': 5, 'b': 7}] * 3, consigne=IRREDUCTIBLE, delay=45)

# --- Objectif 16 : multiplier et diviser ------------------------------------------------------------------------------------------------
T16 = 'Multiplier et diviser des fractions : cas %d'
modele('O16a-produit-a-simplifier', T16 % 1, 'Produit à simplifier avant de calculer.', '2-272',
       [calcul('%s\\times%s' % (AB, CD), ev('a*c/(b*d)'), [(ev('a*d/(b*c)'), 'Seconde fraction inversée', 'On n\'inverse la seconde fraction que pour une division.'), (ev('(a+c)/(b+d)'), 'Nombres ajoutés', 'Pour un produit, on multiplie les numérateurs entre eux et les dénominateurs entre eux.')],
               [var('p', '1..5'), var('q', '1..5'), var('r', '1..5'), var('s', '1..5'), var('u', '2..7'), var('v', '2..7'), var('a', 'eval:p*u'), var('b', 'eval:q*v'), var('c', 'eval:r*v'), var('d', 'eval:s*u')],
               ['On simplifie avant de multiplier : ${{a}}$ et ${{d}}$ par $%s$, ${{c}}$ et ${{b}}$ par $%s$.' % (ev('gcd(a,d)'), ev('gcd(b,c)')), 'Il reste $\\dfrac{ %s\\times%s }{ %s\\times%s }=%s$.' % (ev('a/gcd(a,d)'), ev('c/gcd(b,c)'), ev('b/gcd(b,c)'), ev('d/gcd(a,d)'), ev('a*c/(b*d)'))],
               'Avant de multiplier, cherche un diviseur commun entre un numérateur et le dénominateur de l\'autre fraction.', IRR + ['u != v', 'b >= 4', 'd >= 4', 'a*c != b*d', 'gcd(p*r,q*s) == 1', 'q*s != 1'] + distinctes('a*c/(b*d)', 'a*d/(b*c)', '(a+c)/(b+d)'), F)],
       [{'p': 2, 'q': 3, 'r': 5, 's': 3, 'u': 7, 'v': 5}], consigne=IRREDUCTIBLE, delay=60)

H16 = 'Diviser par une fraction, c\'est multiplier par son inverse.'
PRODUIT = 'C\'est une division : il faut multiplier par l\'inverse de la seconde fraction.'
PREMIERE = 'C\'est la fraction par laquelle on divise qu\'il faut inverser, pas la première.'
modele('O16b-quotient-de-fractions', T16 % 2, 'Quotient de deux fractions.', '2-272',
       [calcul(f, ev('a*d/(b*c)'), [(ev('a*c/(b*d)'), 'Produit au lieu du quotient', PRODUIT), (ev('b*c/(a*d)'), 'Mauvaise fraction inversée', PREMIERE)], [var('a', '1..9'), var('b', '2..9'), var('c', '1..9'), var('d', '2..9')],
               ['L\'inverse de $%s$ est $%s$.' % (CD, fr('d', 'c')), '$%s\\times%s=%s$.' % (AB, fr('d', 'c'), ev('a*d/(b*c)'))], H16, IRR + ['c >= 2', 'b != d', 'mod(a*d,b*c) != 0'] + distinctes('a*d/(b*c)', 'a*c/(b*d)', 'b*c/(a*d)'), F)
        for f in (AB + '\\div' + CD, '\\dfrac{\\,%s\\,}{\\,%s\\,}' % (AB, CD))],
       [{'a': 3, 'b': 4, 'c': 2, 'd': 5}] * 2, consigne=IRREDUCTIBLE, delay=45)

modele('O16c-quotient-avec-entier', T16 % 3, 'Quotient d\'une fraction et d\'un entier.', '2-272',
       [calcul(AB + '\\div{{n}}', ev('a/(b*n)'), [(ev('a*n/b'), 'Produit au lieu du quotient', 'Diviser par un entier, c\'est multiplier par son inverse.'), (ev('b*n/a'), 'Résultat inversé', PREMIERE)], [var('a', '2..9'), var('b', '2..9'), var('n', '2..7')],
               ['L\'inverse de ${{n}}$ est $\\dfrac{1}{ {{n}} }$.', '$%s\\times\\dfrac{1}{ {{n}} }=%s$.' % (AB, ev('a/(b*n)'))], 'Diviser par un entier, c\'est multiplier par son inverse.', ['gcd(a,b) == 1'] + distinctes('a/(b*n)', 'a*n/b', 'b*n/a'), F),
        calcul('{{n}}\\div' + AB, ev('n*b/a'), [(ev('n*a/b'), 'Produit au lieu du quotient', PRODUIT), (ev('a/(b*n)'), 'Résultat inversé', 'C\'est la fraction qu\'il faut inverser, pas l\'entier.')], [var('a', '2..9'), var('b', '2..9'), var('n', '2..9')],
               ['L\'inverse de $%s$ est $%s$.' % (AB, fr('b', 'a')), '${{n}}\\times%s=%s$.' % (fr('b', 'a'), ev('n*b/a'))], H16, ['gcd(a,b) == 1', 'mod(n*b,a) != 0'] + distinctes('n*b/a', 'n*a/b', 'a/(b*n)'), F)],
       [{'a': 3, 'b': 4, 'n': 5}, {'n': 6, 'a': 4, 'b': 5}], consigne=IRREDUCTIBLE, delay=45)

# --- Objectif 17 : priorités ------------------------------------------------------------------------------------------------------------
T17 = 'Calculer une expression avec des fractions en respectant les priorités : cas %d'
GH = fr('g', 'h')
PETITES = [var('a', '1..5'), var('b', '2..6'), var('c', '1..5'), var('d', '2..6'), var('g', '1..5'), var('h', '2..6')]
IRR3 = IRR + ['gcd(g,h) == 1']
modele('O17a-produit-prioritaire', T17 % 1, 'La multiplication passe d\'abord.', '2-272',
       [calcul('%s%s%s\\times%s' % (AB, s, CD, GH), ev(r), [(ev('(a/b%sc/d)*g/h' % s), 'Calcul de gauche à droite', 'La multiplication passe avant l\'addition et la soustraction.'), (ev('a/b%sc*h/(d*g)' % s), 'Seconde fraction inversée', 'On n\'inverse une fraction que pour une division.')], PETITES,
               ['La multiplication d\'abord : $%s\\times%s=%s$.' % (CD, GH, ev('c*g/(d*h)')), '$%s%s%s=%s$.' % (AB, s, ev('c*g/(d*h)'), ev(r))], 'Quelle opération faut-il faire en premier ?', IRR3 + ['b*d*h <= 100', r + ' != 0', 'c*g != d*h', 'mod(c*g,d*h) != 0', 'mod(a*d*h%sc*g*b,b*d*h) != 0' % s] + distinctes(r, '(a/b%sc/d)*g/h' % s, 'a/b%sc*h/(d*g)' % s), F)
        for s, r in (('-', 'a/b-c*g/(d*h)'), ('+', 'a/b+c*g/(d*h)'))],
       [{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'g': 2, 'h': 5}] * 2, consigne=IRREDUCTIBLE, delay=75)

modele('O17b-parentheses', T17 % 2, 'Parenthèses, puis division.', '2-272',
       [calcul('\\left(%s%s%s\\right)\\div%s' % (AB, s, CD, GH), ev(r), [(ev('(a/b%sc/d)*g/h' % s), 'Produit au lieu du quotient', PRODUIT), (ev('a/b%sc*h/(d*g)' % s), 'Parenthèses oubliées', 'Le calcul entre parenthèses se fait en premier.')], [var('a', grand)] + PETITES[1:],
               ['Les parenthèses d\'abord : $%s%s%s=%s$.' % (AB, s, CD, ev('a/b%sc/d' % s)), '$%s\\times%s=%s$.' % (ev('a/b%sc/d' % s), fr('h', 'g'), ev(r))], 'Commence par les parenthèses. Diviser par une fraction, c\'est multiplier par son inverse.', IRR3 + ['b != d', 'g >= 2', 'a/b%sc/d > 0' % s, 'b*d*g <= 100', 'mod(a*d%sc*b,b*d) != 0' % s, 'mod((a*d%sc*b)*h,b*d*g) != 0' % s] + distinctes(r, '(a/b%sc/d)*g/h' % s, 'a/b%sc*h/(d*g)' % s), F)
        for s, r, grand in (('+', '(a/b+c/d)*h/g', '1..5'), ('-', '(a/b-c/d)*h/g', '3..9'))],
       [{'a': 1, 'b': 2, 'c': 1, 'd': 3, 'g': 5, 'h': 4}, {'a': 5, 'b': 2, 'c': 1, 'd': 3, 'g': 5, 'h': 4}], consigne=IRREDUCTIBLE, delay=75)

ETAGES = 'Calcule d\'abord le numérateur et le dénominateur, chacun de son côté.'
modele('O17c-fraction-a-etages', T17 % 3, 'Fraction à étages.', '2-272',
       [calcul('\\dfrac{\\,{{n}}+%s\\,}{\\,%s\\,}' % (AB, CD), ev('(n+a/b)*d/c'), [(ev('(n+a/b)*c/d'), 'Produit au lieu du quotient', PRODUIT), (ev('n+a*d/(b*c)'), 'Seul le second terme divisé', 'La grande barre de fraction porte sur toute la somme du numérateur.')], [var('n', '1..4'), var('a', '1..5'), var('b', '2..6'), var('c', '1..5'), var('d', '2..6')],
               ['Le numérateur : ${{n}}+%s=%s$.' % (AB, ev('n+a/b')), '$%s\\times%s=%s$.' % (ev('n+a/b'), fr('d', 'c'), ev('(n+a/b)*d/c'))], ETAGES, IRR + ['c >= 2', 'mod((n*b+a)*d,b*c) != 0'] + distinctes('(n+a/b)*d/c', '(n+a/b)*c/d', 'n+a*d/(b*c)'), F),
        calcul('\\dfrac{\\,%s\\,}{\\,{{n}}-%s\\,}' % (AB, CD), ev('a/(b*(n-c/d))'), [(ev('a/b*(n-c/d)'), 'Produit au lieu du quotient', PRODUIT), (ev('a/(b*n)-c/d'), 'Dénominateur coupé en deux', 'Tout le dénominateur se calcule d\'abord : on ne divise pas par un seul de ses termes.')], [var('n', '1..4'), var('a', '1..5'), var('b', '2..6'), var('c', '1..5'), var('d', '2..6')],
               ['Le dénominateur : ${{n}}-%s=%s$.' % (CD, ev('n-c/d')), '$%s\\times%s=%s$.' % (AB, ev('1/(n-c/d)'), ev('a/(b*(n-c/d))'))], ETAGES, IRR + ['n-c/d > 0', 'n*d-c >= 2', 'mod(a*d,b*(n*d-c)) != 0'] + distinctes('a/(b*(n-c/d))', 'a/b*(n-c/d)', 'a/(b*n)-c/d'), F)],
       [{'n': 2, 'a': 1, 'b': 3, 'c': 5, 'd': 4}, {'n': 2, 'a': 1, 'b': 3, 'c': 3, 'd': 4}], consigne=IRREDUCTIBLE, delay=75)

# --- Objectif 18 : deux écritures d'un même quotient ----------------------------------------------------------------------------------------
T18 = 'Reconnaître deux écritures d\'un même quotient : cas %d'
H18 = 'En cas de doute, remplace $x$ par un nombre simple, dans l\'énoncé et dans la proposition.'
BASX = ('Lettre au dénominateur', 'Dans l\'expression de l\'énoncé, la lettre est au numérateur, pas au dénominateur.')
DEUXFOIS = ('Division faite deux fois', 'Ici les deux facteurs sont divisés : on divise deux fois au lieu d\'une.')
R18 = {'noeud': LITTERAL + ' > réduction', 'delay': 60}
V18 = [var('a', '2..9'), var('b', '3..9')]
C18 = ['gcd(a,b) == 1']
modele('O18a-produit-et-quotient', T18 % 1, 'Quotient d\'un produit.', '2-489',
       [cocher('Coche les écritures égales à $\\dfrac{ {{a}}x }{ {{b}} }$, pour $x\\neq0$.', ['$%s\\times x$' % AB, '${{a}}\\times\\dfrac{x}{ {{b}} }$', '$\\dfrac{ {{a}} }{ {{b}}x }$', '$%s\\times\\dfrac{x}{ {{b}} }$' % AB, '$\\dfrac{ {{b}}x }{ {{a}} }$'], [BASX, DEUXFOIS, ('Fraction inversée', 'Le numérateur et le dénominateur sont échangés.')], V18,
               ['$\\dfrac{ {{a}}x }{ {{b}} }$ se lit « ${{a}}x$ divisé par ${{b}}$ » : on ne divise qu\'une fois par ${{b}}$.', 'Les écritures égales sont $%s\\times x$ et ${{a}}\\times\\dfrac{x}{ {{b}} }$.' % AB], H18, C18),
        cocher('Coche les écritures égales à $\\dfrac{ {{a}}x }{ {{b}} }$, pour $x\\neq0$.', ['$\\dfrac{1}{ {{b}} }\\times{{a}}x$', '$\\dfrac{ %sx }{ %s }$' % (ev('k*a'), ev('k*b')), '$\\dfrac{ {{a}} }{ {{b}}x }$', '$\\dfrac{ {{a}}x+{{k}} }{ {{b}}+{{k}} }$', '$\\dfrac{ %sx }{ {{b}} }$' % ev('k*a')], [BASX, ('Nombre ajouté en haut et en bas', 'On ne change pas un quotient en multipliant en haut et en bas, mais on le change en ajoutant.'), ('Numérateur seul multiplié', 'Seul le numérateur a été multiplié : le quotient a changé.')], V18 + [var('k', '2..4')],
               ['Diviser par ${{b}}$, c\'est multiplier par $\\dfrac{1}{ {{b}} }$.', 'En multipliant le numérateur et le dénominateur par ${{k}}$, on ne change pas le quotient : $\\dfrac{ %sx }{ %s }$.' % (ev('k*a'), ev('k*b'))], H18, C18)],
       [{'a': 3, 'b': 4}, {'a': 3, 'b': 4, 'k': 2}], **R18)
SIGNE18 = 'Un quotient est négatif si un seul de ses deux termes change de signe.'
modele('O18b-place-du-signe', T18 % 2, 'Place du signe moins.', '2-489',
       [cocher('Coche les écritures égales à $-\\dfrac{x}{ {{a}} }$, pour $x\\neq0$.', ['$%s$' % o for o in o18], [(n, m) for n, m in m18], [var('a', '2..9')], ['Le signe moins peut se placer au numérateur, au dénominateur ou devant la barre de fraction.', etape], H18)
        for o18, m18, etape in [
            (['\\dfrac{-x}{ {{a}} }', '\\dfrac{x}{-{{a}} }', '\\dfrac{-x}{-{{a}} }', '-\\dfrac{x}{-{{a}} }', '-\\dfrac{ {{a}} }{x}'], [('Deux signes moins', 'Il y a deux signes moins : ils se compensent.')] * 2 + [('Fraction inversée', 'Le numérateur et le dénominateur sont échangés.')], 'Avec deux signes moins, le quotient devient $\\dfrac{x}{ {{a}} }$.'),
            (['-\\dfrac{1}{ {{a}} }\\times x', '\\dfrac{x}{-{{a}} }', '-\\dfrac{-x}{ {{a}} }', 'x-\\dfrac{1}{ {{a}} }', '\\dfrac{-x}{-{{a}} }'], [('Deux signes moins', 'Il y a deux signes moins : ils se compensent.'), ('Soustraction', 'Ici on soustrait une fraction, on ne multiplie pas.'), ('Deux signes moins', 'Il y a deux signes moins : ils se compensent.')], 'Diviser par ${{a}}$, c\'est multiplier par $\\dfrac{1}{ {{a}} }$.')]],
       [{'a': 5}] * 2, **R18)
H18C = 'Diviser par un nombre, c\'est multiplier par son inverse. Regarde bien quelle barre de fraction est la plus longue.'
X_A, A_B = '\\dfrac{x}{ {{a}} }', AB
modele('O18c-quotient-a-etages', T18 % 3, 'Quotient à étages.', '2-489',
       [cocher('Coche les écritures égales à $\\dfrac{\\,%s\\,}{ {{b}} }$, pour $x\\neq0$.' % X_A, ['$\\dfrac{x}{ %s }$' % ev('a*b'), '$%s\\times\\dfrac{1}{ {{b}} }$' % X_A, '$\\dfrac{x}{ %s }$' % ev('a+b'), '$\\dfrac{ {{b}}x }{ {{a}} }$', '$\\dfrac{ {{a}}x }{ {{b}} }$'],
               [('Nombres ajoutés', 'Diviser par un nombre, puis par un autre, c\'est diviser par leur produit.'), ('Produit au lieu du quotient', 'On divise par le second nombre, on ne multiplie pas.'), ('Mauvaise barre', 'Regarde la barre la plus longue : elle dit quelle division se fait en dernier.')], V18,
               ['On divise par ${{a}}$, puis par ${{b}}$ : $%s\\times\\dfrac{1}{ {{b}} }=\\dfrac{x}{ %s }$.' % (X_A, ev('a*b'))], H18C, C18),
        cocher('Coche les écritures égales à $\\dfrac{x}{\\,%s\\,}$, pour $x\\neq0$.' % A_B, ['$\\dfrac{ {{b}}x }{ {{a}} }$', '$x\\times\\dfrac{ {{b}} }{ {{a}} }$', '$\\dfrac{ {{a}}x }{ {{b}} }$', '$\\dfrac{x}{ %s }$' % ev('a*b'), '$\\dfrac{ {{b}} }{ {{a}}x }$'],
               [('Produit au lieu du quotient', 'On divise par la fraction : il faut multiplier par son inverse.'), ('Mauvaise barre', 'Regarde la barre la plus longue : elle dit quelle division se fait en dernier.'), ('Lettre au dénominateur', 'La lettre est au numérateur de l\'expression : elle y reste.')], V18,
               ['L\'inverse de $%s$ est $%s$ : $x\\times%s=\\dfrac{ {{b}}x }{ {{a}} }$.' % (AB, fr('b', 'a'), fr('b', 'a'))], H18C, C18)],
       [{'a': 3, 'b': 4}] * 2, **R18)

# --- Objectif 19 : un seul quotient --------------------------------------------------------------------------------------------------------------
T19 = 'Écrire une expression littérale en un seul quotient : cas %d'
UNSEUL = {'pattern': 'u/v', 'acceptable': '-(u/v)', 'message': 'C\'est égal, mais on demande un seul quotient : une seule barre de fraction.'}
H19 = 'Écris les deux termes avec le même dénominateur.'


def quotient(n, *conditions):
    return 'Écris sous la forme d\'un seul quotient, pour %s.\n\n' % ' et '.join('$x\\neq%s$' % c for c in conditions)


modele('O19a-nombre-et-quotient', T19 % 1, 'Un nombre et un quotient.', '2-262',
       [calcul('{{k}}%s\\dfrac{ {{a}} }{ x+{{b}} }' % s, frac('{{k}}x' + ev('k*b%sa' % s, '+'), 'x+{{b}}'), [(frac(ev('k%sa' % s), 'x+{{b}}'), 'Nombre non transformé', 'Le nombre seul n\'a pas de dénominateur : écris-le d\'abord avec le même dénominateur.'), (frac('{{k}}x' + ev('b%sa' % s, '+'), 'x+{{b}}'), 'Parenthèses oubliées', 'Le nombre multiplie tout le dénominateur : pense aux parenthèses.')], [var('k', '2..7'), var('a', '1..9'), var('b', '1..7')],
               ['${{k}}=\\dfrac{ {{k}}(x+{{b}}) }{ x+{{b}} }=\\dfrac{ {{k}}x+%s }{ x+{{b}} }$.' % ev('k*b'), 'Le résultat est $\\dfrac{ {{k}}x%s }{ x+{{b}} }$.' % ev('k*b%sa' % s, '+')], H19, ['k*b%sa != 0' % s, 'b%sa != 0' % s, 'k%sa != 0' % s], UNSEUL, quotient(1, '-{{b}}'))
        for s in '+-'], [{'k': 3, 'a': 2, 'b': 1}, {'k': 3, 'a': 2, 'b': 4}], delay=75)
modele('O19b-deux-quotients', T19 % 2, 'Somme ou différence de deux quotients.', '2-262',
       [calcul('\\dfrac{ {{a}} }{ x }%s\\dfrac{ {{b}} }{ x+{{c}} }' % s, frac('%sx+%s' % (ev('a%sb' % s), ev('a*c')), 'x(x+{{c}})'), [(frac(ev('a%sb' % s), 'x(x+{{c}})'), 'Numérateurs non multipliés', NUM), (frac('%sx+{{c}}' % ev('a%sb' % s), 'x(x+{{c}})'), 'Parenthèses oubliées', 'Le premier numérateur multiplie toute la parenthèse.')], [var('a', '2..9'), var('b', '2..9'), var('c', '1..7')],
               ['Le dénominateur commun est $x(x+{{c}})$ : le numérateur est ${{a}}(x+{{c}})%s{{b}}x$.' % s, '${{a}}(x+{{c}})%s{{b}}x={{a}}x+%s%s{{b}}x=%sx+%s$.' % (s, ev('a*c'), s, ev('a%sb' % s), ev('a*c')), 'Le résultat est $\\dfrac{ %sx+%s }{ x(x+{{c}}) }$.' % (ev('a%sb' % s), ev('a*c'))], 'Un dénominateur commun est le produit des deux dénominateurs.', ['a-b >= 2'], UNSEUL, quotient(2, '0', '-{{c}}'))
        for s in '-+'], [{'a': 5, 'b': 2, 'c': 1}, {'a': 5, 'b': 2, 'c': 3}], delay=90)
S19 = 'Écris sous la forme d\'un seul quotient, le plus simple possible, pour $x\\neq0$.\n\n'
modele('O19c-quotient-de-quotients', T19 % 3, 'Quotient de deux quotients.', '2-262',
       [calcul('\\dfrac{ {{a}} }{ x }\\div\\dfrac{ {{b}} }{ x^2 }', frac('x', '{{k}}'), [(frac('{{k}}', 'x'), 'Mauvais quotient inversé', PREMIERE), (frac(ev('a*b'), 'x^3'), 'Produit au lieu du quotient', PRODUIT)], [var('a', '2..6'), var('k', '2..6'), var('b', 'eval:a*k')],
               ['$\\dfrac{ {{a}} }{ x }\\times\\dfrac{ x^2 }{ {{b}} }=\\dfrac{ {{a}}x^2 }{ {{b}}x }$.', 'On simplifie par ${{a}}x$ : le résultat est $\\dfrac{ x }{ {{k}} }$.'], H16 + ' Simplifie ensuite.', avant=S19),
        calcul('\\dfrac{ {{a}} }{ x^2 }\\div\\dfrac{ {{b}} }{ x }', frac('1', '{{k}}x'), [('{{k}}x', 'Mauvais quotient inversé', PREMIERE), (frac(ev('a*b'), 'x^3'), 'Produit au lieu du quotient', PRODUIT)], [var('a', '2..6'), var('k', '2..6'), var('b', 'eval:a*k')],
               ['$\\dfrac{ {{a}} }{ x^2 }\\times\\dfrac{ x }{ {{b}} }=\\dfrac{ {{a}}x }{ {{b}}x^2 }$.', 'On simplifie par ${{a}}x$ : le résultat est $\\dfrac{ 1 }{ {{k}}x }$.'], H16 + ' Simplifie ensuite.', avant=S19)],
       [{'a': 2, 'k': 3}] * 2, delay=60)

# --- Objectif 20 : problème --------------------------------------------------------------------------------------------------------------------------
T20 = 'Résoudre un problème avec des fractions : cas %d'
RESTE = ' (fraction irréductible).'
P = [var('a', '1..3'), var('b', '3..8'), var('c', '1..3'), var('d', '3..8')]


def parts(texte, fin):
    r = '1-a/b-c/d'
    return variation(texte + '\n\n' + fin + RESTE, P, [case(ev(r), [err(ev('a/b+c/d'), 'Reste oublié', 'C\'est la part déjà prise : il faut encore la soustraire du tout.'), err(ev('(1-a/b)*(1-c/d)'), 'Part du reste', 'Les deux parts sont prises sur le même tout : la seconde n\'est pas une part de ce qui reste.')], F)],
                     ['Les deux parts du même tout s\'ajoutent : $%s+%s=%s$.' % (AB, CD, ev('a/b+c/d')), 'Il reste $1-%s=%s$.' % (ev('a/b+c/d'), ev(r))], 'De quel tout chaque fraction est-elle une part ?', IRR + ['b != d', 'a/b+c/d < 1'] + distinctes(r, 'a/b+c/d', '(1-a/b)*(1-c/d)'))


modele('O20a-deux-parts-du-meme-tout', T20 % 1, 'Deux parts du même tout.', '2-272',
       [parts('Dans un jardin, les tomates occupent $%s$ de la surface et les courgettes $%s$ de la surface. Le reste est en pelouse.' % (AB, CD), 'La fraction du jardin occupée par la pelouse est $?$'),
        parts('Une association dépense $%s$ de son budget pour le matériel et $%s$ de son budget pour les déplacements. Elle garde le reste.' % (AB, CD), 'La fraction du budget qu\'elle garde est $?$')],
       [{'a': 1, 'b': 4, 'c': 2, 'd': 5}] * 2, delay=90)


def restes(texte, fin):
    r = '(1-a/b)*(1-c/d)'
    return variation(texte + '\n\n' + fin + RESTE, P, [case(ev(r), [err(ev('1-a/b-c/d'), 'Part du tout', 'La seconde fraction est une part de ce qui reste, pas du tout.'), err(ev('(1-a/b)*c/d'), 'Seconde part au lieu du reste', 'C\'est la seconde part : on demande ce qui reste après elle.')], F)],
                     ['Après la première étape, il reste $1-%s=%s$ du tout.' % (AB, ev('1-a/b')), 'On prend $%s$ de ce reste : il en reste $1-%s=%s$.' % (CD, CD, ev('1-c/d')), '$%s\\times%s=%s$.' % (ev('1-c/d'), ev('1-a/b'), ev(r))], 'La seconde fraction est une part de quoi ? Calcule d\'abord ce qui reste après la première étape.', IRR + ['b != d'] + distinctes(r, '1-a/b-c/d', '(1-a/b)*c/d'))


modele('O20b-part-de-ce-qui-reste', T20 % 2, 'Une part de ce qui reste.', '2-272',
       [restes('Un entrepôt doit envoyer des colis. Il en envoie $%s$ le lundi, puis $%s$ de ce qui reste le mardi.' % (AB, CD), 'La fraction des colis qui reste à envoyer est $?$'),
        restes('Une citerne est pleine. On utilise $%s$ de l\'eau pour arroser, puis $%s$ de l\'eau restante pour nettoyer.' % (AB, CD), 'La fraction de l\'eau de départ qui reste dans la citerne est $?$')],
       [{'a': 2, 'b': 5, 'c': 1, 'd': 4}] * 2, delay=90)
