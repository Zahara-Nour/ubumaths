"""Écrit les 10 modèles neufs du groupe « Exposants négatifs » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-3e-puissances/g1.py scripts/questions/3e-objectifs-puissances-exposants
"""
import sys

from commun import CALCULE, COMPLETE, DECIMALE, DEFINITION, FINIE, FOIS, INVERSE, OFF, SEULE, calcul, case, cocher, distinctes, err, ev, frac, groupe, pw, var, variation

modele = groupe(sys.argv[1], DEFINITION)
P = '3-004'
RESTE = 'Tu as calculé la puissance d\'exposant positif : il reste à prendre l\'inverse.'

# --- Objectif 1 : exposant négatif ou nul ----------------------------------------------------------------------
T1 = 'Calculer une puissance d\'exposant négatif ou nul : cas %d'
H1 = 'Calcule d\'abord la puissance avec l\'exposant positif, puis prends l\'inverse du résultat.'
modele('O1a-nombre-positif', T1 % 1, 'Nombre positif, exposant négatif.', P,
       [calcul('{{a}}^{ -{{n}} }', frac('1', ev('a^n')),
               [(ev('-a^n'), 'Opposé au lieu d\'inverse', INVERSE), (ev('-a*n'), 'Produit par l\'exposant', FOIS), (frac('1', ev('a*n')), 'Produit au lieu de puissance', FOIS), (ev('a^n'), 'Signe de l\'exposant oublié', RESTE)],
               [var('a', '2..10'), var('n', '2..4')],
               ['${{a}}^{ -{{n}} }$ est l\'inverse de ${{a}}^{ {{n}} }$ : ${{a}}^{ -{{n}} }=\\dfrac{1}{ {{a}}^{ {{n}} } }$.', '${{a}}^{ {{n}} }=%s$, donc ${{a}}^{ -{{n}} }=\\dfrac{1}{ %s }$.' % (ev('a^n'), ev('a^n'))],
               H1, ['a^n <= 125', 'a^n != a*n'], decimal=True)],
       [[{'a': 2, 'n': 3}, {'a': 7, 'n': 2}]], consigne=CALCULE, delay=45)

H1B = H1 + ' Les parenthèses montrent que le signe moins est répété avec le nombre.'
modele('O1b-nombre-negatif', T1 % 2, 'Nombre négatif, exposant négatif.', P,
       [calcul('(-{{a}})^{ -%d }' % n, s + frac('1', ev('a^%d' % n)),
               [(o + frac('1', ev('a^%d' % n)), 'Erreur de signe', 'Compte les facteurs négatifs : il y en a %s, le résultat est %s.' % (mot, signe)), (ev('%sa^%d' % (s, n)), 'Inverse oublié', RESTE), (ev('%sa^%d' % (o, n)), 'Signe et inverse', INVERSE)],
               [var('a', aa)], ['$(-{{a}})^{ -%d }$ est l\'inverse de $(-{{a}})^%d$.' % (n, n), '$(-{{a}})^%d=%s$, donc $(-{{a}})^{ -%d }=%s\\dfrac{1}{ %s }$.' % (n, ev('%sa^%d' % (s, n)), n, s, ev('a^%d' % n))], H1B, decimal=True)
        for n, s, o, mot, signe, aa in [(3, '-', '', 'trois', 'négatif', '2..5'), (2, '', '-', 'deux', 'positif', '3..10')]],
       [{'a': 2}, {'a': 3}], consigne=CALCULE, delay=45)

ZERO = 'Une puissance d\'exposant zéro ne vaut pas zéro.'
UN = 'L\'exposant est zéro, pas un.'
H1C = 'Calcule de deux façons le quotient d\'une puissance par elle-même : en simplifiant, puis en soustrayant les exposants.'
E1C = 'Tout nombre non nul à la puissance zéro vaut $1$%s.'
modele('O1c-exposant-zero', T1 % 3, 'Exposant zéro.', P,
       [calcul('{{a}}^0', '1', [('0', 'Zéro', ZERO), ('{{a}}', 'Exposant ignoré', UN)], [var('a', '2..15')], [E1C % '', '${{a}}^0=1$.'], H1C),
        calcul('(-{{a}})^0', '1', [('0', 'Zéro', ZERO), ('-{{a}}', 'Exposant ignoré', UN), ('-1', 'Erreur de signe', 'Le signe moins est entre parenthèses : l\'exposant porte aussi sur lui.')], [var('a', '2..15')], [E1C % ', même un nombre négatif', '$(-{{a}})^0=1$.'], H1C)],
       [{'a': 7}, {'a': 7}], consigne=CALCULE, delay=30)

# --- Objectif 2 : exposant −1 ----------------------------------------------------------------------------------
T2 = 'Calculer une puissance d\'exposant −1 : cas %d'
OPP = 'L\'exposant moins un donne l\'inverse, pas l\'opposé.'
H2 = 'Un nombre à la puissance $-1$ est son inverse : par quoi le multiplier pour obtenir $1$ ?'
modele('O2a-nombre-entier', T2 % 1, 'Inverse d\'un nombre entier.', P,
       [calcul('{{a}}^{ -1 }', frac('1', '{{a}}'), [('-{{a}}', 'Opposé au lieu d\'inverse', OPP), ('{{a}}', 'Exposant ignoré', 'L\'exposant est négatif : il faut prendre l\'inverse.')], [var('a', '2..15')], ['${{a}}^{ -1 }$ est l\'inverse de ${{a}}$.', '${{a}}\\times\\dfrac{1}{ {{a}} }=1$, donc ${{a}}^{ -1 }=\\dfrac{1}{ {{a}} }$.'], H2, decimal=True),
        calcul('(-{{a}})^{ -1 }', '-' + frac('1', '{{a}}'), [('{{a}}', 'Opposé au lieu d\'inverse', OPP), (frac('1', '{{a}}'), 'Erreur de signe', 'Un nombre et son inverse ont le même signe.'), ('-{{a}}', 'Exposant ignoré', 'L\'exposant est négatif : il faut prendre l\'inverse.')], [var('a', '2..12')], ['$(-{{a}})^{ -1 }$ est l\'inverse de $-{{a}}$ : il est négatif.', '$(-{{a}})^{ -1 }=-\\dfrac{1}{ {{a}} }$.'], H2, decimal=True)],
       [{'a': 5}, {'a': 4}], consigne=CALCULE, delay=30)
modele('O2b-fraction', T2 % 2, 'Inverse d\'une fraction.', P,
       [calcul('\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^{ -1 }', frac('{{q}}', '{{p}}'), [('-' + frac('{{p}}', '{{q}}'), 'Opposé au lieu d\'inverse', OPP), (frac('{{p}}', '{{q}}'), 'Exposant ignoré', 'L\'exposant est négatif : il faut prendre l\'inverse.'), ('-' + frac('{{q}}', '{{p}}'), 'Inverse et opposé', 'Un nombre et son inverse ont le même signe.')],
               [var('p', '2..9'), var('q', '2..9')], ['L\'inverse d\'une fraction s\'obtient en échangeant le numérateur et le dénominateur.', '$\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^{ -1 }=\\dfrac{ {{q}} }{ {{p}} }$.'], H2, ['gcd(p,q) == 1'], decimal=True),
        calcul('\\left(\\dfrac{ 1 }{ {{q}} }\\right)^{ -1 }', '{{q}}', [('-' + frac('1', '{{q}}'), 'Opposé au lieu d\'inverse', OPP), (frac('1', '{{q}}'), 'Exposant ignoré', 'L\'exposant est négatif : il faut prendre l\'inverse.'), ('-{{q}}', 'Inverse et opposé', 'Un nombre et son inverse ont le même signe.')],
               [var('q', '2..15')], ['$\\dfrac{ 1 }{ {{q}} }\\times{{q}}=1$, donc l\'inverse de $\\dfrac{ 1 }{ {{q}} }$ est ${{q}}$.', '$\\left(\\dfrac{ 1 }{ {{q}} }\\right)^{ -1 }={{q}}$.'], H2)],
       [{'p': 2, 'q': 3}, {'q': 4}], consigne=CALCULE, delay=30)

# --- Objectif 3 : de la fraction à la puissance ------------------------------------------------------------------
T3 = 'Écrire une fraction comme une puissance d\'exposant négatif : cas %d'
H3 = 'Écris le dénominateur comme une puissance. L\'inverse de $a^n$ s\'écrit $a^{-n}$.'
BAS = 'La puissance est au dénominateur : l\'exposant est négatif.'
DEVANT = 'Le signe moins va sur l\'exposant, pas devant le nombre : cette fraction est positive.'
A = var('a', '2|3|5|6|7|10')


def inverse(bas, n, variables, etape):
    return calcul(frac('1', bas, True), pw('{{a}}', '-' + n), [(pw('{{a}}', n), 'Signe moins oublié', BAS), ('-' + pw('{{a}}', n), 'Moins devant la puissance', DEVANT)], variables, [etape, '$%s=%s$.' % (frac('1', bas, True), pw('{{a}}', '-' + n))], H3, None, FINIE)


modele('O3a-puissance-ou-produit', T3 % 1, 'Dénominateur écrit comme une puissance ou un produit.', P,
       [inverse('{{a}}^{ {{n}} }', '{{n}}', [A, var('n', '2..9')], 'C\'est l\'inverse de ${{a}}^{ {{n}} }$ : on change le signe de l\'exposant.'),
        inverse('{{a}}\\times{{a}}\\times{{a}}', '3', [A], 'Le dénominateur a trois facteurs égaux : c\'est ${{a}}^3$.'),
        inverse('{{a}}\\times{{a}}\\times{{a}}\\times{{a}}', '4', [A], 'Le dénominateur a quatre facteurs égaux : c\'est ${{a}}^4$.')],
       [{'a': 5, 'n': 3}, {'a': 5}, {'a': 2}], consigne=SEULE, delay=30)
modele('O3b-denominateur-calcule', T3 % 2, 'Dénominateur calculé, exposant à trouver.', P,
       [variation('$$\\dfrac{ 1 }{ %s }={{a}}^{?}$$' % ev('a^n'), [var('a', '2|3|4|5|10'), var('n', '2..6')],
                  [case('-{{n}}', [err('{{n}}', 'Signe moins oublié', BAS), err(ev('-a^(n-1)'), 'Division par le nombre', 'L\'exposant compte les facteurs du dénominateur : ne divise pas, décompose en produit.')])],
                  ['$%s={{a}}^{ {{n}} }$.' % ev('a^n'), '$\\dfrac{ 1 }{ %s }=\\dfrac{ 1 }{ {{a}}^{ {{n}} } }={{a}}^{ -{{n}} }$.' % ev('a^n')], 'Multiplie ${{a}}$ par lui-même jusqu\'à trouver $%s$, et compte les facteurs.' % ev('a^n'),
                  ['a^n <= 125', 'a^(n-1) != n'])],
       [[{'a': 2, 'n': 3}, {'a': 3, 'n': 4}]], consigne=COMPLETE, delay=45)

# --- Objectif 4 : puissance de 10 et écriture décimale -------------------------------------------------------------
T4 = 'Puissance de 10 d\'exposant négatif et écriture décimale : cas %d'
RANG = 'Recompte les chiffres après la virgule : il y en a autant que l\'indique l\'exposant.'
modele('O4a-vers-decimal', T4 % 1, 'De la puissance de 10 à l\'écriture décimale.', P,
       [calcul('10^{ -{{n}} }', ev('10^(-n)', 'd'), [(ev('10^(-n-1)', 'd'), 'Un zéro de trop', RANG), (ev('10^(1-n)', 'd'), 'Un zéro de moins', RANG), (ev('-10^n'), 'Opposé au lieu d\'inverse', INVERSE), (ev('10^n'), 'Signe de l\'exposant oublié', RESTE)],
               [var('n', '2..6')], ['$10^{ -{{n}} }=\\dfrac{ 1 }{ 10^{ {{n}} } }$.', 'Le chiffre $1$ est à la ${{n}}$ᵉ place après la virgule : $10^{ -{{n}} }=%s$.' % ev('10^(-n)', 'd')], 'Écris $10^{ -{{n}} }$ comme une fraction, puis place le chiffre $1$ après la virgule.')],
       [[{'n': 4}, {'n': 2}]], consigne=DECIMALE, options=OFF, delay=30)
modele('O4b-vers-puissance', T4 % 2, 'De l\'écriture décimale à la puissance de 10.', P,
       [variation('$$%s=10^{?}$$' % ev('10^(-n)', 'd'), [var('n', '2..6')], [case('-{{n}}', [err('{{n}}', 'Signe moins oublié', 'Ce nombre est plus petit que un : l\'exposant est négatif.'), err(ev('-n-1'), 'Un rang de trop', RANG), err(ev('1-n'), 'Un rang de moins', RANG)])],
                  ['Le chiffre $1$ est à la ${{n}}$ᵉ place après la virgule.', '$%s=\\dfrac{ 1 }{ 10^{ {{n}} } }=10^{ -{{n}} }$.' % ev('10^(-n)', 'd')], 'À quelle place après la virgule se trouve le chiffre $1$ ?')],
       [[{'n': 4}, {'n': 3}]], consigne=COMPLETE, delay=30)

# --- Objectif 5 : signe --------------------------------------------------------------------------------------------
H5 = 'Un exposant négatif donne l\'inverse, qui a le même signe que le nombre. Regarde ensuite sur quoi porte l\'exposant et s\'il est pair.'
EXPNEG = ('Exposant négatif', 'Un exposant négatif donne l\'inverse : il ne change pas le signe.')
PAIR = ('Exposant pair', 'L\'exposant est pair et porte sur le nombre négatif : le résultat est positif.')
V5 = [var('a', '2..9'), var('b', '2..9'), var('p', '2|4|6'), var('q', '3|5|7')]
modele('O5-cocher-negatifs', 'Cocher les puissances qui sont des nombres négatifs', 'Quatre puissances, exposants positifs et négatifs.', P,
       [cocher('Coche les nombres négatifs.', ['$(-{{a}})^{ -{{q}} }$', '$-{{b}}^{ {{p}} }$', '${{b}}^{ -{{q}} }$', '$(-{{a}})^{ -{{p}} }$'], [EXPNEG, PAIR], V5,
               ['$(-{{a}})^{ -{{q}} }$ est l\'inverse de $(-{{a}})^{ {{q}} }$, qui a un nombre impair de facteurs négatifs : il est négatif.', '$-{{b}}^{ {{p}} }$ est l\'opposé d\'un nombre positif : il est négatif.', 'Les deux autres nombres sont positifs.'], H5),
        cocher('Coche les nombres négatifs.', ['$-{{a}}^{ -{{p}} }$', '$(-{{b}})^{ {{q}} }$', '${{a}}^{ -{{p}} }$', '$(-{{b}})^{ {{p}} }$'], [EXPNEG, PAIR], V5,
               ['$-{{a}}^{ -{{p}} }$ est l\'opposé de ${{a}}^{ -{{p}} }$, qui est positif : il est négatif.', '$(-{{b}})^{ {{q}} }$ a un nombre impair de facteurs négatifs : il est négatif.', 'Les deux autres nombres sont positifs.'], H5)],
       [{'a': 3, 'b': 5, 'p': 2, 'q': 3}] * 2, delay=45)
