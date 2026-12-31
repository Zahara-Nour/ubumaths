"""Écrit les 11 modèles neufs du groupe « Calculer avec des puissances » (objectifs 6 à 11).

Usage : python3 docs/wip/questions/objectifs-3e-puissances/g2.py scripts/questions/3e-objectifs-puissances-calculer
"""
import sys

from commun import CALCULE, CALCULS, FINIE, FOIS, OFF, PRODUIT, QUOTIENT, SEULE, calcul, case, distinctes, echange, err, ev, frac, geste, groupe, positions, pw, une, var, variation

modele = groupe(sys.argv[1], PRODUIT)
MUL, DIV = '3-005', '3-052'
AJOUTE = 'Pour un produit de puissances d\'un même nombre, on ajoute les exposants.'
SOUSTRAIT = 'Pour un quotient de puissances d\'un même nombre, on soustrait les exposants.'
SIGNE = 'Attention au signe de l\'exposant négatif.'
GARDE = 'Le nombre ne change pas : on ne touche qu\'aux exposants.'
A = var('a', '2|3|5|6|7')
M, N = var('m', '2..7'), var('n', '2..7')

# --- Objectif 6 : multiplier -------------------------------------------------------------------------------------
T6 = 'Multiplier des puissances d\'un même nombre : cas %d'
H6 = 'Pour un produit, on ajoute les exposants, avec leur signe.'


def base_changee(x):
    return [(pw(ev('a^2'), ev(x)), 'Nombres multipliés', GARDE)]


modele('O6a-exposant-negatif', T6 % 1, 'Produit avec un ou deux exposants négatifs.', MUL,
       [une('{{a}}^{ {{m}} }\\times{{a}}^{ -{{n}} }', 'm-n', [('m+n', 'Signe oublié', SIGNE), ('-m*n', 'Exposants multipliés', AJOUTE)], [A, M, N], ['On ajoute les exposants : ${{m}}+(-{{n}})=%s$.' % ev('m-n')], H6, ['2*(m-n) != -m*n', '2*(m-n) != m+n'], autres=base_changee('m-n')),
        une('{{a}}^{ -{{m}} }\\times{{a}}^{ {{n}} }', 'n-m', [('m+n', 'Signe oublié', SIGNE), ('-m*n', 'Exposants multipliés', AJOUTE)], [A, M, N], ['On ajoute les exposants : $-{{m}}+{{n}}=%s$.' % ev('n-m')], H6, ['2*(n-m) != -m*n', '2*(n-m) != m+n'], autres=base_changee('n-m')),
        une('{{a}}^{ -{{m}} }\\times{{a}}^{ -{{n}} }', '-m-n', [('m+n', 'Signe oublié', SIGNE), ('m*n', 'Exposants multipliés', AJOUTE)], [A, var('m', '2..5'), var('n', '2..5')], ['On ajoute les exposants : $-{{m}}+(-{{n}})=%s$.' % ev('-m-n')], H6, ['m+n != m*n'], autres=base_changee('-m-n'))],
       [{'a': 3, 'm': 5, 'n': 2}, {'a': 5, 'm': 6, 'n': 2}, {'a': 2, 'm': 3, 'n': 4}], consigne=SEULE, delay=40)

SEUL = 'Le nombre écrit seul compte pour un facteur : son exposant est un.'
H6B = 'Quel est l\'exposant du nombre écrit seul ? Ajoute ensuite les exposants.'
modele('O6b-facteur-seul', T6 % 2, 'Un facteur écrit sans exposant.', MUL,
       [une('{{a}}\\times{{a}}^{ -{{n}} }', '1-n', [('-n', 'Facteur seul oublié', SEUL), ('n+1', 'Signe oublié', SIGNE)], [A, var('n', '3..9')], ['${{a}}={{a}}^1$, donc on ajoute $1$ à l\'exposant : $1+(-{{n}})=%s$.' % ev('1-n')], H6B, autres=[(pw(ev('a^2'), '-{{n}}'), 'Nombres multipliés', GARDE)], conditions=['2*n != n-1']),
        une('{{a}}^{ -{{n}} }\\times{{a}}', '1-n', [('-n', 'Facteur seul oublié', SEUL), ('-n-1', 'Exposant diminué', 'On ajoute un à l\'exposant : il augmente.')], [A, var('n', '3..9')], ['${{a}}={{a}}^1$, donc on ajoute $1$ à l\'exposant : $-{{n}}+1=%s$.' % ev('1-n')], H6B, autres=[(pw(ev('a^2'), '-{{n}}'), 'Nombres multipliés', GARDE)])],
       [{'a': 5, 'n': 3}, {'a': 2, 'n': 6}], consigne=SEULE, delay=40)

# --- Objectif 7 : diviser ------------------------------------------------------------------------------------------
T7 = 'Diviser des puissances d\'un même nombre : cas %d'
H7 = 'Pour un quotient, on soustrait l\'exposant du dénominateur à celui du numérateur.'


def fr(m, n):
    return frac('{{a}}^{ %s }' % m, '{{a}}^{ %s }' % n, True)


modele('O7a-exposants-positifs', T7 % 1, 'Quotient de puissances d\'exposants positifs.', DIV,
       [une(fr('{{m}}', '{{n}}'), 'm-n', [('n-m', 'Soustraction dans le mauvais sens', 'C\'est l\'exposant du dénominateur que l\'on soustrait.'), ('m+n', 'Exposants ajoutés', SOUSTRAIT)], [A, var('m', mm), var('n', nn)], ['On soustrait les exposants : ${{m}}-{{n}}=%s$.' % ev('m-n')], H7, [c], autres=[(ev('m-n'), 'Exposant donné seul', 'Tu as calculé l\'exposant : écris la puissance entière.')])
        for mm, nn, c in [('2..6', '4..9', 'm < n'), ('4..9', '2..6', 'm > n')]],
       [{'a': 2, 'm': 3, 'n': 7}, {'a': 5, 'm': 8, 'n': 3}], consigne=SEULE, delay=40, noeud=QUOTIENT)
H7B = 'Soustraire un nombre négatif, c\'est ajouter son opposé.'
modele('O7b-exposant-negatif', T7 % 2, 'Quotient avec un exposant négatif au dénominateur.', DIV,
       [une(fr('{{m}}', '-{{n}}'), 'm+n', [('m-n', 'Signe oublié', H7B), ('-m*n', 'Exposants multipliés', SOUSTRAIT)], [A, var('m', '2..6'), var('n', '2..6')], ['On soustrait les exposants : ${{m}}-(-{{n}})={{m}}+{{n}}=%s$.' % ev('m+n')], H7 + ' ' + H7B),
        une(fr('-{{m}}', '-{{n}}'), 'n-m', [('-m-n', 'Exposants ajoutés', H7B), ('m-n', 'Soustraction dans le mauvais sens', 'C\'est l\'exposant du dénominateur que l\'on soustrait.')], [A, var('m', '2..7'), var('n', '2..7')], ['On soustrait les exposants : $-{{m}}-(-{{n}})=-{{m}}+{{n}}=%s$.' % ev('n-m')], H7 + ' ' + H7B)],
       [{'a': 3, 'm': 4, 'n': 2}, {'a': 7, 'm': 5, 'n': 2}], consigne=SEULE, delay=45, noeud=QUOTIENT)

# --- Objectif 8 : même exposant ---------------------------------------------------------------------------------------
T8 = 'Multiplier des puissances de même exposant : cas %d'
H8 = 'Les nombres sont différents, mais les exposants sont les mêmes : regroupe les facteurs deux par deux.'
MEME = 'Les exposants sont les mêmes : on multiplie les nombres et on garde l\'exposant.'
modele('O8a-une-seule-puissance', T8 % 1, 'Nombres différents, même exposant.', MUL,
       [calcul('{{p}}^{ %s }\\times{{q}}^{ %s }' % (n, n), pw(ev('p*q'), n), [(pw(ev('p*q'), ev(d)), 'Exposants ajoutés', MEME), (pw(ev('p+q'), n), 'Nombres ajoutés', 'Pour un produit, on multiplie les nombres, on ne les ajoute pas.')],
               [var('p', '2..7'), var('q', '2..9'), var('n', nn)], ['Les exposants sont les mêmes : on multiplie les nombres, ${{p}}\\times{{q}}=%s$.' % ev('p*q'), '${{p}}^{ %s }\\times{{q}}^{ %s }=%s$.' % (n, n, pw(ev('p*q'), n))], H8, ['p != q', 'p*q != p+q', 'gcd(p,q) == 1'], FINIE)
        for n, d, nn in [('{{n}}', '2*n', '3..9'), ('-{{n}}', '-2*n', '2..6')]],
       [{'p': 2, 'q': 3, 'n': 5}, {'p': 2, 'q': 5, 'n': 3}], consigne=SEULE, delay=40)

ZEROS = ('Exposants ajoutés', MEME)


def zeros(r):
    """Le résultat avec ses espaces : aucun format ne groupe les chiffres d'un grand nombre."""
    return {10: '{{if:n==3|1\\,000|{{if:n==4|10\\,000|{{if:n==5|100\\,000|1\\,000\\,000}}}}}}', 100: '{{if:n==2|10\\,000|1\\,000\\,000}}', 1000: '1\\,000\\,000'}[r]


def astuce(p, q, r, nn, n):
    f = '%d^{ {{n}} }\\times%d^{ {{n}} }' % (p, q)
    return calcul(f, ev('%d^n' % r), [(ev('%d^(2*n)' % r), *ZEROS), (ev('%d*n' % r), 'Produit au lieu de puissance', FOIS), (ev('%d^n' % (p + q)), 'Nombres ajoutés', 'Pour un produit, on multiplie les nombres, on ne les ajoute pas.')],
                  [var('n', nn)], ['$%s=(%d\\times%d)^{ {{n}} }=%d^{ {{n}} }$.' % (f, p, q, r), '$%s=%s$.' % (f, zeros(r))], H8, avant='Écris le résultat sans puissance.\n\n')


modele('O8b-sans-calculatrice', T8 % 2, 'Produit qui donne une puissance de 10, de 100 ou de 1 000.', MUL,
       [astuce(2, 5, 10, '3..6', 4), astuce(4, 25, 100, '2..3', 3), astuce(20, 5, 100, '2..3', 2), astuce(8, 125, 1000, '2|2', 2)],
       [{'n': 4}, {'n': 3}, {'n': 2}, {'n': 2}], consigne='Calcule astucieusement.', options=OFF, delay=45)

# --- Objectif 9 : calcul plus long --------------------------------------------------------------------------------------
T9 = 'Écrire un calcul plus long sous la forme d\'une seule puissance : cas %d'
H9 = 'Calcule d\'abord l\'exposant du numérateur et celui du dénominateur, puis soustrais.'
P = var('p', '2..6')
modele('O9a-produit-et-quotient', T9 % 1, 'Produit et quotient de puissances d\'un même nombre.', DIV,
       [une(frac('{{a}}^{ {{m}} }\\times{{a}}^{ -{{n}} }', '{{a}}^{ {{p}} }', True), 'm-n-p', [('m-n+p', 'Exposant du dénominateur ajouté', SOUSTRAIT), ('m+n-p', 'Signe oublié', SIGNE)], [A, M, N, P], ['Au numérateur, on ajoute les exposants : ${{m}}+(-{{n}})=%s$.' % ev('m-n'), 'On soustrait l\'exposant du dénominateur : $%s-{{p}}=%s$.' % (ev('m-n'), ev('m-n-p'))], H9, ['m != n']),
        une(frac('{{a}}^{ {{m}} }', '{{a}}^{ {{n}} }\\times{{a}}^{ {{p}} }', True), 'm-n-p', [('m-n+p', 'Un seul exposant soustrait', 'Tout le dénominateur se soustrait : calcule d\'abord son exposant.'), ('m+n+p', 'Exposants ajoutés', SOUSTRAIT)], [A, var('m', '2..9'), var('n', '2..6'), P], ['Au dénominateur, on ajoute les exposants : ${{n}}+{{p}}=%s$.' % ev('n+p'), 'On soustrait : ${{m}}-%s=%s$.' % (ev('n+p'), ev('m-n-p'))], H9, ['m != n', 'n != p', 'm != p'])],
       [{'a': 3, 'm': 5, 'n': 2, 'p': 4}, {'a': 2, 'm': 8, 'n': 3, 'p': 2}], consigne=SEULE, delay=60, noeud=QUOTIENT)

H9B = 'Écris d\'abord $%s$ comme une puissance de ${{a}}$.' % ev('a^k')
FORME9 = {'pattern': '{{a}}^n:integer', 'message': 'C\'est égal, mais on demande une puissance de ${{a}}$.'}


def cache(formule, x, un, signe, variables, etapes, msg):
    return calcul(formule, pw('{{a}}', ev(x)), [(pw('{{a}}', ev(un)), 'Exposant un pour le nombre calculé', 'Le nombre sans exposant est lui-même une puissance : décompose-le.'), (pw('{{a}}', ev(signe)), 'Mauvaise opération', msg)],
                  [var('a', '2|3|5|10'), var('k', '2..3')] + variables, ['$%s={{a}}^{ {{k}} }$.' % ev('a^k')] + etapes + ['$%s=%s$.' % (formule, pw('{{a}}', ev(x)))], H9B,
                  ['(%s) != %d' % (x, i) for i in (0, 1)] + distinctes(x, un, signe) + ['a^k <= 1000'], FORME9, 'Écris sous la forme d\'une puissance de ${{a}}$.\n\n')


modele('O9b-nombre-a-decomposer', T9 % 2, 'Un nombre à écrire d\'abord comme une puissance.', DIV,
       [cache(frac('{{a}}^{ {{m}} }\\times%s' % ev('a^k'), '{{a}}^{ {{p}} }', True), 'm+k-p', 'm+1-p', 'm+k+p', [M, P], ['Au numérateur : ${{m}}+{{k}}=%s$. On soustrait : $%s-{{p}}=%s$.' % (ev('m+k'), ev('m+k'), ev('m+k-p'))], SOUSTRAIT),
        cache(frac('{{a}}^{ {{m}} }', ev('a^k'), True), 'm-k', 'm-1', 'm+k', [var('m', '4..9')], ['On soustrait les exposants : ${{m}}-{{k}}=%s$.' % ev('m-k')], SOUSTRAIT),
        cache('%s\\times{{a}}^{ -{{m}} }' % ev('a^k'), 'k-m', '1-m', 'k+m', [var('m', '2..8')], ['On ajoute les exposants : ${{k}}+(-{{m}})=%s$.' % ev('k-m')], SIGNE)],
       [{'a': 2, 'k': 3, 'm': 5, 'p': 4}, {'a': 3, 'k': 2, 'm': 6}, {'a': 5, 'k': 2, 'm': 6}], delay=60, noeud=QUOTIENT)

# --- Objectif 10 : choisir la règle ------------------------------------------------------------------------------------------
R = {'+': 'ajouter les exposants', '-': 'soustraire les exposants', 'x': 'multiplier les nombres, garder l\'exposant', '0': 'aucune règle'}
H10 = 'Regarde d\'abord l\'opération, puis si le nombre est le même ou si l\'exposant est le même.'
V10 = [var('a', '2|3|5|7'), var('b', '2|3|5|7'), var('m', '2..7'), var('n', '2..7')]
C10 = ['a != b', 'm != n']


def regles(paires, en_trop, etapes):
    return geste('Associe chaque calcul à la règle qui permet de l\'écrire sous la forme d\'une seule puissance.', 'associer', ['$%s$ -> %s' % (f, R[r]) for f, r in paires] + ['-> %s' % R[r] for r in en_trop], V10, etapes, H10, C10, 'geste: étiquettes\n')


modele('O10-choisir-la-regle', 'Associer chaque calcul de puissances à sa règle', 'Quatre calculs, dont des calculs sans règle.', MUL,
       [regles([('{{a}}^{ {{m}} }\\times{{a}}^{ -{{n}} }', '+'), ('{{b}}^{ {{m}} }\\div{{b}}^{ {{n}} }', '-'), ('{{a}}^{ {{n}} }\\times{{b}}^{ {{n}} }', 'x'), ('{{a}}^{ {{m}} }+{{a}}^{ {{n}} }', '0')], '',
               ['Même nombre : pour un produit on ajoute les exposants, pour un quotient on les soustrait.', 'Même exposant : pour un produit, on multiplie les nombres et on garde l\'exposant.', 'Pour une somme, il n\'y a aucune règle : on calcule chaque puissance.']),
        regles([('{{a}}^{ {{m}} }\\times{{b}}^{ {{n}} }', '0'), ('{{a}}\\times{{a}}^{ {{m}} }', '+'), ('{{a}}^{ {{m}} }\\times{{b}}^{ {{m}} }', 'x'), ('{{b}}^{ {{m}} }+{{b}}^{ {{n}} }', '0')], '-',
               ['${{a}}\\times{{a}}^{ {{m}} }$ : c\'est le même nombre, on ajoute les exposants.', '${{a}}^{ {{m}} }\\times{{b}}^{ {{m}} }$ : c\'est le même exposant, on multiplie les nombres.', '${{a}}^{ {{m}} }\\times{{b}}^{ {{n}} }$ : ni le même nombre, ni le même exposant, donc aucune règle. Pour une somme non plus.']),
        regles([('{{a}}^{ {{m}} }\\div{{a}}^{ -{{n}} }', '-'), ('{{a}}^{ {{m}} }\\times{{b}}^{ {{n}} }', '0'), ('{{b}}^{ -{{m}} }\\times{{b}}^{ {{n}} }', '+'), ('{{b}}^{ {{m}} }-{{b}}^{ {{n}} }', '0')], 'x',
               ['Même nombre : pour un produit on ajoute les exposants, pour un quotient on les soustrait.', '${{a}}^{ {{m}} }\\times{{b}}^{ {{n}} }$ : ni le même nombre, ni le même exposant, donc aucune règle.', 'Pour une différence, il n\'y a aucune règle : on calcule chaque puissance.'])],
       [{'a': 2, 'b': 3, 'm': 5, 'n': 4}] * 3, delay=60, noeud=CALCULS)
positions(sys.argv[1], 'O10-choisir-la-regle', [{'a': 2, 'b': 3, 'm': 5, 'n': 4}] * 3, [('deux calculs échangés', echange(0, 1))])

# --- Objectif 11 : puissances et autres opérations -----------------------------------------------------------------------------
T11 = 'Calculer une expression avec des puissances et d\'autres opérations : cas %d'
H11 = 'La puissance se calcule d\'abord, puis la multiplication, puis l\'addition ou la soustraction.'
GAUCHE = 'La multiplication passe avant l\'addition et la soustraction.'
PORTE = 'L\'exposant ne porte que sur le nombre juste à sa gauche, pas sur le produit.'
modele('O11a-priorites', T11 % 1, 'Priorités, exposants positifs.', MUL,
       [calcul('{{a}}+{{b}}\\times(-{{c}})^2', ev('a+b*c^2'), [(ev('a+(b*c)^2'), 'Exposant porté sur le produit', PORTE), (ev('(a+b)*c^2'), 'Calcul de gauche à droite', GAUCHE), (ev('a-b*c^2'), 'Erreur de signe', 'Le carré d\'un nombre négatif est positif.')],
               [var('a', '2..9'), var('b', '2..5'), var('c', '2..5')], ['$(-{{c}})^2=%s$.' % ev('c^2'), '${{b}}\\times%s=%s$.' % (ev('c^2'), ev('b*c^2')), '${{a}}+%s=%s$.' % (ev('b*c^2'), ev('a+b*c^2'))], H11, distinctes('a+b*c^2', 'a+(b*c)^2', '(a+b)*c^2', 'a-b*c^2')),
        calcul('{{b}}\\times{{c}}^3-{{a}}', ev('b*c^3-a'), [(ev('(b*c)^3-a'), 'Exposant porté sur le produit', PORTE), (ev('b*3*c-a'), 'Produit au lieu de puissance', FOIS), (ev('b*(c^3-a)'), 'Soustraction trop tôt', GAUCHE)],
               [var('a', '2..9'), var('b', '2..5'), var('c', '2..4')], ['${{c}}^3=%s$.' % ev('c^3'), '${{b}}\\times%s=%s$.' % (ev('c^3'), ev('b*c^3')), '$%s-{{a}}=%s$.' % (ev('b*c^3'), ev('b*c^3-a'))], H11, distinctes('b*c^3-a', '(b*c)^3-a', 'b*3*c-a', 'b*(c^3-a)') + ['b != c']),
        calcul('{{a}}-{{c}}^2\\times{{b}}', ev('a-b*c^2'), [(ev('(a-c^2)*b'), 'Calcul de gauche à droite', GAUCHE), (ev('(a-c)^2*b'), 'Soustraction trop tôt', 'L\'exposant ne porte que sur un nombre : la puissance se calcule d\'abord.'), (ev('a-2*c*b'), 'Produit au lieu de puissance', FOIS)],
               [var('a', '2..9'), var('b', '2..5'), var('c', '3..5')], ['${{c}}^2=%s$.' % ev('c^2'), '$%s\\times{{b}}=%s$.' % (ev('c^2'), ev('b*c^2')), '${{a}}-%s=%s$.' % (ev('b*c^2'), ev('a-b*c^2'))], H11, distinctes('a-b*c^2', '(a-c^2)*b', '(a-c)^2*b', 'a-2*c*b') + ['a != c'])],
       [{'a': 3, 'b': 2, 'c': 3}, {'a': 7, 'b': 5, 'c': 2}, {'a': 8, 'b': 2, 'c': 3}], consigne=CALCULE, options=OFF, delay=60, noeud=CALCULS)

H11B = 'Remplace d\'abord chaque puissance d\'exposant négatif ou nul par sa valeur.'
ZERO = 'Une puissance d\'exposant zéro vaut un, pas zéro.'
modele('O11b-exposant-negatif-ou-nul', T11 % 2, 'Exposants négatifs et nuls.', MUL,
       [calcul('%s\\times{{b}}^{ -1 }+{{c}}^0' % ev('k*b'), ev('k+1'), [('{{k}}', 'Puissance d\'exposant zéro', ZERO), (ev('k+c'), 'Exposant zéro ignoré', 'L\'exposant est zéro, pas un.'), (ev('1-k*b^2'), 'Opposé au lieu d\'inverse', 'L\'exposant moins un donne l\'inverse, pas l\'opposé.')],
               [var('k', '2..9'), var('b', '2..6'), var('c', '2..9')], ['${{b}}^{ -1 }=\\dfrac{ 1 }{ {{b}} }$ et ${{c}}^0=1$.', '$%s\\times\\dfrac{ 1 }{ {{b}} }={{k}}$.' % ev('k*b'), '${{k}}+1=%s$.' % ev('k+1')], H11B),
        calcul('{{c}}+%s\\times{{b}}^{ -2 }' % ev('k*b^2'), ev('c+k'), [(ev('c-k*b^4'), 'Opposé au lieu d\'inverse', 'Un exposant négatif donne l\'inverse, pas l\'opposé.'), (ev('c+k*b^4'), 'Signe de l\'exposant oublié', 'L\'exposant est négatif : on multiplie par l\'inverse du carré, donc on divise.'), (ev('c-2*k*b^3'), 'Produit par l\'exposant', FOIS)],
               [var('k', '2..5'), var('b', '3..5'), var('c', '2..9')], ['${{b}}^{ -2 }=\\dfrac{ 1 }{ {{b}}^2 }=\\dfrac{ 1 }{ %s }$.' % ev('b^2'), '$%s\\times\\dfrac{ 1 }{ %s }={{k}}$.' % (ev('k*b^2'), ev('b^2')), '${{c}}+{{k}}=%s$.' % ev('c+k')], H11B),
        calcul('{{b}}^0-%s\\times10^{ -1 }' % ev('10*k'), ev('1-k'), [(ev('-k'), 'Puissance d\'exposant zéro', ZERO), (ev('b-k'), 'Exposant zéro ignoré', 'L\'exposant est zéro, pas un.'), (ev('1+100*k'), 'Opposé au lieu d\'inverse', 'L\'exposant moins un donne l\'inverse, pas l\'opposé.')],
               [var('k', '2..9'), var('b', '2..9')], ['${{b}}^0=1$ et $10^{ -1 }=\\dfrac{ 1 }{ 10 }$.', '$%s\\times\\dfrac{ 1 }{ 10 }={{k}}$.' % ev('10*k'), '$1-{{k}}=%s$.' % ev('1-k')], H11B)],
       [{'k': 3, 'b': 2, 'c': 5}, {'k': 3, 'b': 3, 'c': 7}, {'k': 4, 'b': 5}], consigne=CALCULE, options=OFF, delay=60, noeud=CALCULS)
