"""Écrit les 21 modèles neufs du groupe « Puissances » (objectifs 1 à 7).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g1.py scripts/questions/2de-objectifs-calcul-algebrique-puissances
"""
import sys

from commun import CALCULE, G, IRREDUCTIBLE, SEULE, case, cocher, distinctes, err, ev, frac, groupe, puissance as pw, qcm, var, variation

modele = groupe(sys.argv[1], 'Nombres et calculs > Puissances : calculs', G)
REGLE, CALCUL = '2-260', '2-270'


def calcul(formule, attendu, erreurs, variables, etapes, hint, conditions=None, forme=None, avant=''):
    return variation(avant + '$$%s=?$$' % formule, variables, [case(attendu, [err(*e) for e in erreurs], forme)], etapes, hint, conditions)


# --- Objectif 1 : valeur d'une puissance ---------------------------------------------------------------------------------
T1 = 'Calculer la valeur d\'une puissance : cas %d'
FOIS = 'Une puissance n\'est pas un produit par l\'exposant : c\'est le nombre multiplié par lui-même.'
H1A = 'Avec des parenthèses, le signe moins est répété avec le nombre. Sans parenthèses, l\'exposant ne porte que sur le nombre.'


def negative(avec, exposants, signe):
    f = pw('(-{{a}})' if avec else '-{{a}}', '{{n}}')
    r = ('-' if signe < 0 else '') + 'a^n'
    oppose = ('' if signe < 0 else '-') + 'a^n'
    if not avec:
        etapes = ['Sans parenthèses, l\'exposant ne porte que sur ${{a}}$ : on calcule ${{a}}^{ {{n}} }=%s$, puis on prend l\'opposé.' % ev('a^n')]
        m = 'Sans parenthèses, l\'exposant ne porte pas sur le signe moins : le résultat est négatif.'
    else:
        etapes = ['Le produit a ${{n}}$ facteurs négatifs, un nombre %s : il est %s.' % (('pair', 'positif') if signe > 0 else ('impair', 'négatif'))]
        m = 'Compte les facteurs négatifs : un nombre %s de facteurs négatifs donne un produit %s.' % (('pair', 'positif') if signe > 0 else ('impair', 'négatif'))
    return calcul(f, ev(r), [(ev(oppose), 'Erreur de signe', m), (ev('-a*n' if signe < 0 else 'a*n'), 'Produit au lieu de puissance', FOIS)],
                  [var('a', '2..5'), var('n', exposants)], etapes + ['$%s=%s$.' % (f, ev(r))], H1A, ['a^n <= 256', 'a^n != a*n'])


modele('O1a-base-negative', T1 % 1, 'Base négative, avec ou sans parenthèses.', CALCUL,
       [negative(True, '2|4', 1), negative(False, '2|4', -1), negative(True, '3|5', -1)],
       [{'a': 3, 'n': 4}, {'a': 3, 'n': 4}, {'a': 2, 'n': 5}], consigne=CALCULE, delay=45)

H1B = 'Un exposant négatif donne l\'inverse de la puissance d\'exposant positif.'
INVERSE = 'Un exposant négatif ne rend pas le nombre négatif : il donne l\'inverse de la puissance.'
modele('O1b-exposant-negatif', T1 % 2, 'Exposant négatif.', CALCUL,
       [calcul(pw('{{a}}', '-{{n}}'), frac('1', ev('a^n')), [(ev('-a^n'), 'Opposé au lieu d\'inverse', INVERSE), (frac('1', ev('a*n')), 'Produit au lieu de puissance', FOIS), (ev('a^n'), 'Signe de l\'exposant oublié', 'Tu as calculé la puissance d\'exposant positif : il reste à prendre l\'inverse.')],
               [var('a', '2..9'), var('n', '2..3')], ['${{a}}^{ -{{n}} }=\\dfrac{1}{ {{a}}^{ {{n}} } }$.', '${{a}}^{ {{n}} }=%s$, donc ${{a}}^{ -{{n}} }=\\dfrac{1}{ %s }$.' % (ev('a^n'), ev('a^n'))], H1B, ['a^n <= 125', 'a^n != a*n']),
        calcul(pw('(-{{a}})', '-3'), '-' + frac('1', ev('a^3')), [(ev('a^3'), 'Opposé au lieu d\'inverse', INVERSE), (frac('1', ev('a^3')), 'Erreur de signe', 'Le produit a trois facteurs négatifs : il est négatif.'), (ev('-a^3'), 'Signe de l\'exposant oublié', 'Tu as calculé la puissance d\'exposant positif : il reste à prendre l\'inverse.')],
               [var('a', '2..5')], ['$(-{{a}})^{ -3 }=\\dfrac{1}{ (-{{a}})^3 }$.', '$(-{{a}})^3=%s$, donc $(-{{a}})^{ -3 }=-\\dfrac{1}{ %s }$.' % (ev('-a^3'), ev('a^3'))], H1B)],
       [{'a': 5, 'n': 2}, {'a': 2}], consigne=IRREDUCTIBLE, delay=45)

ZERO = 'Une puissance d\'exposant zéro ne vaut pas zéro.'
H1C = 'Que vaut un nombre non nul à la puissance zéro ? Regarde ensuite sur quoi porte l\'exposant.'
modele('O1c-exposant-zero', T1 % 3, 'Exposant zéro.', CALCUL,
       [calcul(f, r, [('0', 'Zéro', ZERO), (base, 'Exposant ignoré', 'L\'exposant est zéro, pas un.'), (faux, 'Erreur de signe', m)], [var('a', '2..15')], [etape, '$%s=%s$.' % (f, r)], H1C)
        for f, r, base, faux, m, etape in [
            ('(-{{a}})^0', '1', '-{{a}}', '-1', 'Le signe moins est entre parenthèses : l\'exposant porte aussi sur lui.', 'Tout nombre non nul à la puissance zéro vaut $1$, même un nombre négatif.'),
            ('-{{a}}^0', '-1', '-{{a}}', '1', 'Sans parenthèses, l\'exposant ne porte pas sur le signe moins.', 'Sans parenthèses, l\'exposant ne porte que sur ${{a}}$ : ${{a}}^0=1$, puis on prend l\'opposé.')]]
       + [calcul('{{b}}\\times{{a}}^0', '{{b}}', [('0', 'Zéro', ZERO), (ev('a*b'), 'Exposant ignoré', 'L\'exposant est zéro, pas un.'), ('1', 'Exposant porté sur le produit', 'L\'exposant ne porte que sur le second facteur.')],
                 [var('a', '2..9'), var('b', '2..9')], ['${{a}}^0=1$.', '${{b}}\\times{{a}}^0={{b}}\\times1={{b}}$.'], H1C, ['a != b'])],
       [{'a': 7}, {'a': 7}, {'a': 4, 'b': 5}], consigne=CALCULE, delay=30)

H1D = 'La puissance se calcule avant la multiplication, et la multiplication avant l\'addition ou la soustraction.'
GAUCHE = 'La multiplication passe avant l\'addition et la soustraction.'
PORTE = 'L\'exposant ne porte que sur le nombre entre parenthèses, pas sur le produit.'
modele('O1d-priorites', T1 % 4, 'Calcul avec des priorités.', CALCUL,
       [calcul('{{a}}-{{b}}\\times(-{{c}})^2', ev('a-b*c^2'), [(ev('(a-b)*c^2'), 'Calcul de gauche à droite', GAUCHE), (ev('a+b*c^2'), 'Erreur de signe', 'Le carré d\'un nombre négatif est positif : on soustrait un nombre positif.'), (ev('a-(b*c)^2'), 'Exposant porté sur le produit', PORTE)],
               [var('a', '2..9'), var('b', '2..5'), var('c', '2..5')], ['$(-{{c}})^2=%s$.' % ev('c^2'), '${{b}}\\times%s=%s$.' % (ev('c^2'), ev('b*c^2')), '${{a}}-%s=%s$.' % (ev('b*c^2'), ev('a-b*c^2'))], H1D, distinctes('a-b*c^2', '(a-b)*c^2', 'a+b*c^2', 'a-(b*c)^2')),
        calcul('{{a}}+{{b}}\\times(-{{c}})^3', ev('a-b*c^3'), [(ev('-(a+b)*c^3'), 'Calcul de gauche à droite', GAUCHE), (ev('a+b*c^3'), 'Erreur de signe', 'Le cube d\'un nombre négatif est négatif.'), (ev('a-(b*c)^3'), 'Exposant porté sur le produit', PORTE)],
               [var('a', '2..9'), var('b', '2..4'), var('c', '2..3')], ['$(-{{c}})^3=%s$.' % ev('-c^3'), '${{b}}\\times(%s)=%s$.' % (ev('-c^3'), ev('-b*c^3')), '${{a}}-%s=%s$.' % (ev('b*c^3'), ev('a-b*c^3'))], H1D, distinctes('a-b*c^3', '-(a+b)*c^3', 'a+b*c^3', 'a-(b*c)^3')),
        calcul('-{{c}}^2+{{a}}\\times{{b}}', ev('a*b-c^2'), [(ev('a*b+c^2'), 'Erreur de signe', 'Sans parenthèses, l\'exposant ne porte pas sur le signe moins.'), (ev('(a-c^2)*b'), 'Calcul de gauche à droite', GAUCHE), (ev('a*b-2*c'), 'Produit au lieu de puissance', FOIS)],
               [var('a', '2..9'), var('b', '2..9'), var('c', '3..9')], ['$-{{c}}^2=%s$ : l\'exposant ne porte que sur ${{c}}$.' % ev('-c^2'), '${{a}}\\times{{b}}=%s$.' % ev('a*b'), '$%s+%s=%s$.' % (ev('-c^2'), ev('a*b'), ev('a*b-c^2'))], H1D, distinctes('a*b-c^2', 'a*b+c^2', '(a-c^2)*b', 'a*b-2*c') + ['a*b-c^2 != 0'])],
       [{'a': 5, 'b': 2, 'c': 3}, {'a': 5, 'b': 2, 'c': 3}, {'a': 4, 'b': 5, 'c': 3}], consigne=CALCULE, delay=60)

# --- Objectif 2 : signe -----------------------------------------------------------------------------------------------------
H2 = 'Repère d\'abord sur quoi porte l\'exposant, puis regarde s\'il est pair ou impair. Un exposant négatif donne l\'inverse, qui a le même signe.'
PAIR = ('Exposant pair', 'L\'exposant est pair et porte sur le nombre négatif : le résultat est positif.')
OPPOSE = ('Opposé d\'un nombre négatif', 'La puissance est négative, et on en prend l\'opposé : le résultat est positif.')
EXPNEG = ('Exposant négatif', 'Un exposant négatif donne l\'inverse : il ne change pas le signe.')
V2 = [var('a', '2..9'), var('b', '2..9'), var('p', '2|4|6|8'), var('q', '3|5|7|9')]
modele('O2-cocher-negatifs', 'Donner le signe d\'une puissance', 'Cocher les nombres négatifs, avec ou sans parenthèses.', CALCUL,
       [cocher('Coche les nombres négatifs.', ['$-{{a}}^{ {{p}} }$', '$(-{{b}})^{ {{q}} }$', '$(-{{a}})^{ {{p}} }$', '$-(-{{b}})^{ {{q}} }$', '${{b}}^{ -{{q}} }$'], [PAIR, OPPOSE, EXPNEG], V2,
               ['$-{{a}}^{ {{p}} }$ est l\'opposé d\'un nombre positif : il est négatif.', '$(-{{b}})^{ {{q}} }$ a un nombre impair de facteurs négatifs : il est négatif.', 'Les trois autres nombres sont positifs.'], H2),
        cocher('Coche les nombres négatifs.', ['$(-{{a}})^{ -{{q}} }$', '$-{{b}}^{ {{p}} }$', '$(-{{a}})^{ -{{p}} }$', '${{b}}^{ -{{q}} }$', '$(-{{b}})^{ {{p}} }$'], [PAIR, EXPNEG, PAIR], V2,
               ['$(-{{a}})^{ -{{q}} }$ est l\'inverse de $(-{{a}})^{ {{q}} }$, qui est négatif.', '$-{{b}}^{ {{p}} }$ est l\'opposé d\'un nombre positif : il est négatif.', 'Les trois autres nombres sont positifs.'], H2),
        cocher('Coche les nombres négatifs.', ['$-(-{{a}})^{ {{p}} }$', '$(-{{b}})^{ -{{q}} }$', '${{a}}^{ -{{q}} }$', '$-(-{{a}})^{ {{q}} }$', '$(-{{b}})^{ -{{p}} }$'], [EXPNEG, OPPOSE, PAIR], V2,
               ['$(-{{a}})^{ {{p}} }$ est positif, donc son opposé $-(-{{a}})^{ {{p}} }$ est négatif.', '$(-{{b}})^{ -{{q}} }$ est l\'inverse de $(-{{b}})^{ {{q}} }$, qui est négatif.', 'Les trois autres nombres sont positifs.'], H2)],
       [{'a': 3, 'b': 5, 'p': 4, 'q': 7}] * 3, delay=60)

# --- Objectif 3 : une seule puissance ------------------------------------------------------------------------------------------
T3 = 'Écrire un calcul sous la forme d\'une seule puissance : cas %d'
H3A = 'Produit : on ajoute les exposants. Quotient : on les soustrait. Attention au signe des exposants.'
SIGNE3 = 'Attention au signe de l\'exposant négatif.'
# `power` accepterait 5^{3-7} et (2 × 5)^4 : calcul pas fini.
FINIE = {'pattern': 'b:integer^n:integer', 'message': 'C\'est égal, mais on demande une seule puissance, avec le nombre et l\'exposant calculés.'}
A3 = var('a', '2|3|5|6|7')


def une(formule, exposant, faux, variables, etape, hint, conditions=(), base='{{a}}'):
    return calcul(formule, pw(base, ev(exposant)), [(pw(base, ev(x)), nom, m) for x, nom, m in faux], variables,
                  [etape, '$%s=%s$.' % (formule, pw(base, ev(exposant)))], hint, [c for x in (0, 1) for c in ['(%s) != %d' % (exposant, x)]] + distinctes(exposant, *(x for x, _, _ in faux)) + list(conditions), FINIE)


modele('O3a-exposant-negatif', T3 % 1, 'Produit ou quotient avec un exposant négatif.', REGLE,
       [une('{{a}}^{ {{m}} }\\times{{a}}^{ -{{n}} }', 'm-n', [('m+n', 'Signe oublié', SIGNE3), ('-m*n', 'Exposants multipliés', 'Pour un produit de puissances, on ajoute les exposants.')], [A3, var('m', '2..9'), var('n', '2..9')], 'On ajoute les exposants : ${{m}}+(-{{n}})=%s$.' % ev('m-n'), H3A),
        une(frac('{{a}}^{ {{m}} }', '{{a}}^{ -{{n}} }', True), 'm+n', [('m-n', 'Signe oublié', 'Soustraire un exposant négatif revient à ajouter son opposé.'), ('-m*n', 'Exposants multipliés', 'Pour un quotient de puissances, on soustrait les exposants.')], [A3, var('m', '2..7'), var('n', '2..7')], 'On soustrait les exposants : ${{m}}-(-{{n}})={{m}}+{{n}}=%s$.' % ev('m+n'), H3A),
        une(frac('{{a}}^{ -{{m}} }', '{{a}}^{ {{n}} }', True), '-m-n', [('n-m', 'Signe oublié', 'Pour un quotient, on soustrait l\'exposant du dénominateur.'), ('m+n', 'Signe du résultat', SIGNE3)], [A3, var('m', '2..6'), var('n', '2..6')], 'On soustrait les exposants : $-{{m}}-{{n}}=%s$.' % ev('-m-n'), H3A)],
       [{'a': 5, 'm': 3, 'n': 7}, {'a': 5, 'm': 3, 'n': 7}, {'a': 2, 'm': 3, 'n': 5}], consigne=SEULE, delay=45)

H3B = 'Pour une puissance de puissance, que fait-on des exposants ? Pense à la règle des signes.'
AJOUT = 'Pour une puissance de puissance, on multiplie les exposants.'
SIGNES = 'Vérifie le signe du produit des exposants.'
modele('O3b-puissance-de-puissance', T3 % 2, 'Puissance d\'une puissance.', REGLE,
       [une('\\left({{a}}^{ %s{{m}} }\\right)^{ %s{{n}} }' % (s, t), r, [(ajout, 'Exposants ajoutés', AJOUT), (oppose, 'Erreur de signe', SIGNES)], [A3, var('m', '2..5'), var('n', '2..5')],
            'On multiplie les exposants : $%s=%s$.' % (produit, ev(r)), H3B)
        for s, t, r, ajout, oppose, produit in [('', '-', '-m*n', 'm-n', 'm*n', '{{m}}\\times(-{{n}})'), ('-', '', '-m*n', 'n-m', 'm*n', '-{{m}}\\times{{n}}'), ('-', '-', 'm*n', '-m-n', '-m*n', '-{{m}}\\times(-{{n}})')]],
       [{'a': 3, 'm': 4, 'n': 2}, {'a': 3, 'm': 4, 'n': 3}, {'a': 7, 'm': 2, 'n': 5}], consigne=SEULE, delay=40)

H3C = 'Les nombres sont différents, mais les exposants sont les mêmes : quelle règle peut-on utiliser ?'
modele('O3c-meme-exposant', T3 % 3, 'Même exposant et nombres différents.', REGLE,
       [calcul('{{p}}^{ {{n}} }\\times{{q}}^{ {{n}} }', pw(ev('p*q'), '{{n}}'), [(pw(ev('p*q'), ev('2*n')), 'Exposants ajoutés', 'Les exposants sont les mêmes : on multiplie les nombres et on garde l\'exposant.'), (pw(ev('p+q'), '{{n}}'), 'Nombres ajoutés', 'Pour un produit, on multiplie les nombres, on ne les ajoute pas.')],
               [var('p', '2..7'), var('q', '2..9'), var('n', '3..9')], ['Les exposants sont les mêmes : on multiplie les nombres, ${{p}}\\times{{q}}=%s$.' % ev('p*q'), '${{p}}^{ {{n}} }\\times{{q}}^{ {{n}} }=%s$.' % pw(ev('p*q'), '{{n}}')], H3C, ['p < q', 'p*q != p+q', 'q != p^2', 'q != p^3'], FINIE),
        calcul(frac(pw(ev('k*q'), '{{n}}'), '{{q}}^{ {{n}} }', True), pw('{{k}}', '{{n}}'), [(pw('{{k}}', '0'), 'Exposants soustraits', 'Les exposants sont les mêmes : on divise les nombres et on garde l\'exposant.'), (pw(ev('k*q-q'), '{{n}}'), 'Nombres soustraits', 'Pour un quotient, on divise les nombres, on ne les soustrait pas.')],
               [var('k', '2..7'), var('q', '2..9'), var('n', '3..9')], ['Les exposants sont les mêmes : on divise les nombres, $%s\\div{{q}}={{k}}$.' % ev('k*q'), '$\\dfrac{ %s }{ {{q}}^{ {{n}} } }={{k}}^{ {{n}} }$.' % pw(ev('k*q'), '{{n}}')], H3C, ['k != q', 'k != k*q-q'], FINIE)],
       [{'p': 2, 'q': 5, 'n': 4}, {'k': 3, 'q': 4, 'n': 5}], consigne=SEULE, delay=45)

H3D = 'Écris d\'abord chaque nombre comme une puissance de ${{b}}$.'
CACHE = 'Les nombres élevés à une puissance sont différents : écris-les d\'abord comme des puissances du même nombre.'


def cachee(formule, exposant, faux, signe_faux, etapes, conditions=()):
    return calcul(formule, pw('{{b}}', ev(exposant)), [(pw('{{b}}', ev(faux)), 'Exposants calculés trop tôt', CACHE), (pw('{{b}}', ev(signe_faux)), 'Mauvaise opération', 'Produit : on ajoute les exposants. Quotient : on les soustrait.')],
                  [var('b', '2|3|5'), var('m', '2..5'), var('n', '2..5')], etapes + ['$%s=%s$.' % (formule, pw('{{b}}', ev(exposant)))], H3D,
                  ['(%s) != %d' % (exposant, x) for x in (0, 1)] + distinctes(exposant, faux, signe_faux) + list(conditions),
                  {'pattern': '{{b}}^n:integer', 'message': 'C\'est égal, mais on demande une puissance de ${{b}}$.'}, 'Écris sous la forme d\'une puissance de ${{b}}$.\n\n')


CARRE, CUBE = '$%s={{b}}^2$, donc $%s^{ {{%%s}} }={{b}}^{ %%s }$.' % (ev('b^2'), ev('b^2')), '$%s={{b}}^3$, donc $%s^{ {{%%s}} }={{b}}^{ %%s }$.' % (ev('b^3'), ev('b^3'))
modele('O3d-base-cachee', T3 % 4, 'Nombres à écrire comme des puissances d\'un même nombre.', REGLE,
       [cachee('%s\\times%s' % (pw(ev('b^3'), '{{m}}'), pw(ev('b^2'), '{{n}}')), '3*m+2*n', 'm+n', '3*m-2*n', [CUBE % ('m', ev('3*m')), CARRE % ('n', ev('2*n'))]),
        cachee(frac(pw(ev('b^2'), '{{m}}'), pw('{{b}}', '{{n}}'), True), '2*m-n', 'm-n', '2*m+n', [CARRE % ('m', ev('2*m')), 'On soustrait les exposants : $%s-{{n}}=%s$.' % (ev('2*m'), ev('2*m-n'))]),
        cachee(frac(pw(ev('b^3'), '{{m}}'), pw(ev('b^2'), '{{n}}'), True), '3*m-2*n', 'm-n', '3*m+2*n', [CUBE % ('m', ev('3*m')), CARRE % ('n', ev('2*n'))])],
       [{'b': 2, 'm': 2, 'n': 3}, {'b': 5, 'm': 4, 'n': 3}, {'b': 3, 'm': 4, 'n': 3}], delay=75)

# --- Objectif 4 : puissance d'un produit ou d'un quotient ----------------------------------------------------------------------------
T4 = 'Calculer la puissance d\'un produit ou d\'un quotient : cas %d'
SANS = 'Écris sans parenthèses, sous la forme la plus simple.\n\n'
H4 = 'L\'exposant porte sur chaque facteur entre parenthèses, signe compris.'
L = var('L', 'x|y|t|z')
OUBLI = 'L\'exposant porte aussi sur le nombre.'
modele('O4a-produit-signe', T4 % 1, 'Produit avec un signe moins.', REGLE,
       [calcul('\\left(-{{k}}{{L}}\\right)^2', ev('k^2') + '{{L}}^2', [(ev('-k^2') + '{{L}}^2', 'Erreur de signe', 'Le carré d\'un nombre négatif est positif.'), ('-{{k}}{{L}}^2', 'Nombre non élevé à la puissance', OUBLI + ' Il porte aussi sur le signe moins.'), (ev('2*k') + '{{L}}^2', 'Produit au lieu de puissance', FOIS)],
               [L, var('k', '3..9')], ['On élève chaque facteur au carré : $\\left(-{{k}}{{L}}\\right)^2=(-{{k}})^2\\times {{L}}^2$.', '$\\left(-{{k}}{{L}}\\right)^2=%s{{L}}^2$.' % ev('k^2')], H4, avant=SANS),
        calcul('\\left(-{{k}}{{L}}\\right)^3', ev('-k^3') + '{{L}}^3', [(ev('k^3') + '{{L}}^3', 'Erreur de signe', 'Le cube d\'un nombre négatif est négatif.'), ('-{{k}}{{L}}^3', 'Nombre non élevé à la puissance', OUBLI), (ev('-3*k') + '{{L}}^3', 'Produit au lieu de puissance', FOIS)],
               [L, var('k', '2..5')], ['On élève chaque facteur au cube : $\\left(-{{k}}{{L}}\\right)^3=(-{{k}})^3\\times {{L}}^3$.', '$\\left(-{{k}}{{L}}\\right)^3=%s{{L}}^3$.' % ev('-k^3')], H4, avant=SANS)],
       [{'L': 'x', 'k': 3}, {'L': 'x', 'k': 2}], delay=45)

modele('O4b-produit-puissance', T4 % 2, 'Produit qui contient déjà une puissance.', REGLE,
       [calcul('\\left(%s{{k}}{{L}}^{ {{m}} }\\right)^%d' % (s, n), ev(r) + pw('{{L}}', ev('%d*m' % n)),
               [(ev(r) + pw('{{L}}', ev('m+%d' % n)), 'Exposants ajoutés', AJOUT), ('%s{{k}}' % s + pw('{{L}}', ev('%d*m' % n)), 'Nombre non élevé à la puissance', OUBLI), (ev('%s%d*k' % (s, n)) + pw('{{L}}', ev('%d*m' % n)), 'Produit au lieu de puissance', FOIS)],
               [L, var('k', ks), var('m', '3..6')], ['On élève chaque facteur à la puissance : $(%s{{k}})^%d=%s$ et $\\left({{L}}^{ {{m}} }\\right)^%d=%s$.' % (s, n, ev(r), n, pw('{{L}}', ev('%d*m' % n))), 'Le résultat est $%s%s$.' % (ev(r), pw('{{L}}', ev('%d*m' % n)))], 'L\'exposant porte sur chaque facteur. Pour la lettre, c\'est une puissance de puissance.', avant=SANS)
        for s, n, r, ks in [('', 2, 'k^2', '3..9'), ('', 3, 'k^3', '2..5'), ('-', 2, 'k^2', '3..9')]],
       [{'L': 'x', 'k': 5, 'm': 3}, {'L': 'x', 'k': 2, 'm': 4}, {'L': 't', 'k': 4, 'm': 3}], delay=45)

H4C = 'L\'exposant porte sur le numérateur et sur le dénominateur.'
modele('O4c-quotient', T4 % 3, 'Quotient d\'une lettre et d\'un nombre.', REGLE,
       [calcul('\\left(\\dfrac{ {{L}} }{ {{k}} }\\right)^{ {{n}} }', frac('{{L}}^{ {{n}} }', ev('k^n')), [(frac('{{L}}^{ {{n}} }', '{{k}}'), 'Dénominateur oublié', 'L\'exposant porte aussi sur le dénominateur.'), (frac('{{L}}^{ {{n}} }', ev('k*n')), 'Produit au lieu de puissance', FOIS), (frac('{{L}}', ev('k^n')), 'Numérateur oublié', 'L\'exposant porte aussi sur le numérateur.')],
               [L, var('k', '3..9'), var('n', '2..3')], ['On élève le numérateur et le dénominateur à la puissance ${{n}}$ : ${{k}}^{ {{n}} }=%s$.' % ev('k^n'), 'Le résultat est $\\dfrac{ {{L}}^{ {{n}} } }{ %s }$.' % ev('k^n')], H4C, ['k^n <= 125'], avant=SANS),
        calcul('\\left(\\dfrac{ {{p}}{{L}} }{ {{q}} }\\right)^2', frac(ev('p^2') + '{{L}}^2', ev('q^2')), [(frac('{{p}}{{L}}^2', ev('q^2')), 'Nombre du numérateur oublié', 'L\'exposant porte sur chaque facteur du numérateur.'), (frac(ev('p^2') + '{{L}}^2', '{{q}}'), 'Dénominateur oublié', 'L\'exposant porte aussi sur le dénominateur.'), (frac(ev('2*p') + '{{L}}^2', ev('2*q')), 'Produit au lieu de puissance', FOIS)],
               [L, var('p', '3..7'), var('q', '3..9')], ['On élève le numérateur et le dénominateur au carré : $\\left({{p}}{{L}}\\right)^2=%s{{L}}^2$ et ${{q}}^2=%s$.' % (ev('p^2'), ev('q^2')), 'Le résultat est $\\dfrac{ %s{{L}}^2 }{ %s }$.' % (ev('p^2'), ev('q^2'))], H4C, ['gcd(p,q) == 1'], avant=SANS)],
       [{'L': 'x', 'k': 3, 'n': 2}, {'L': 'x', 'p': 3, 'q': 5}], delay=45)

H4D = 'Un exposant négatif donne l\'inverse : que devient la fraction ?'
modele('O4d-fraction-exposant-negatif', T4 % 4, 'Fraction avec un exposant négatif.', REGLE,
       [calcul('\\left(%s\\dfrac{ {{p}} }{ {{q}} }\\right)^{ -%s }' % (s, n), sr + frac(ev('q^' + n), ev('p^' + n)), [(sr + frac(ev('p^' + n), ev('q^' + n)), 'Inverse oublié', 'Avec un exposant négatif, il faut prendre l\'inverse de la fraction.'), (so + frac(ev('q^' + n), ev('p^' + n)), 'Erreur de signe', ms), (so + frac(ev('p^' + n), ev('q^' + n)), 'Opposé au lieu d\'inverse', INVERSE)],
               [var('p', '2..7'), var('q', '2..7')], ['L\'inverse de la fraction est $%s\\dfrac{ {{q}} }{ {{p}} }$ : on l\'élève à la puissance $%s$.' % (s, n), 'Le résultat est $%s\\dfrac{ %s }{ %s }$.' % (sr, ev('q^' + n), ev('p^' + n))], H4D, ['gcd(p,q) == 1', 'p^%s <= 125' % n, 'q^%s <= 125' % n])
        for s, n, sr, so, ms in [('', '2', '', '-', 'Le résultat est positif : l\'exposant négatif ne change pas le signe.'), ('', '3', '', '-', 'Le résultat est positif : l\'exposant négatif ne change pas le signe.'), ('-', '2', '', '-', 'Le carré d\'un nombre négatif est positif.')]],
       [{'p': 2, 'q': 3}, {'p': 2, 'q': 3}, {'p': 2, 'q': 5}], consigne=IRREDUCTIBLE, delay=45)

# --- Objectif 5 : réduire une expression littérale --------------------------------------------------------------------------------
T5 = 'Réduire une expression littérale avec des puissances : cas %d'
H5A = 'Commence par la puissance du produit. Regroupe ensuite les nombres d\'un côté et les puissances de la lettre de l\'autre.'


def produit(n, ks, inverse):
    p, s = '\\left({{k}}{{L}}^{ {{a}} }\\right)^%d' % n, '{{m}}{{L}}^{ -{{b}} }'
    f = '%s\\times%s' % ((s, p) if inverse else (p, s))
    x, c = '%d*a-b' % n, 'k^%d*m' % n
    return calcul(f, ev(c) + pw('{{L}}', ev(x)), [(ev('k*m') + pw('{{L}}', ev(x)), 'Nombre non élevé à la puissance', 'L\'exposant de la parenthèse porte aussi sur le nombre.'), (ev(c) + pw('{{L}}', ev('%d*a+b' % n)), 'Signe oublié', SIGNE3), (ev(c) + pw('{{L}}', ev('a+%d-b' % n)), 'Exposants ajoutés', AJOUT)],
                  [L, var('k', ks), var('a', '2..5'), var('m', '2..5'), var('b', '1..4')],
                  ['$%s=%s$.' % (p, ev('k^%d' % n) + pw('{{L}}', ev('%d*a' % n))), 'Les nombres : $%s\\times{{m}}=%s$. Les exposants : $%s-{{b}}=%s$.' % (ev('k^%d' % n), ev(c), ev('%d*a' % n), ev(x)), 'Le résultat est $%s%s$.' % (ev(c), pw('{{L}}', ev(x)))], H5A,
                  ['%s >= 2' % x, 'a+%d-b != 0' % n, 'a+%d-b != 1' % n, 'a+%d != %d*a' % (n, n)], avant='Réduis l\'expression (${{L}}\\neq0$).\n\n')


modele('O5a-produit', T5 % 1, 'Produit avec un exposant négatif.', CALCUL, [produit(2, '2..5', False), produit(3, '2|3', True)],
       [{'L': 'x', 'k': 3, 'a': 3, 'm': 2, 'b': 1}, {'L': 'x', 'k': 2, 'a': 2, 'm': 5, 'b': 1}], delay=75)

H5B = 'Traite séparément les nombres, puis chaque lettre : pour un quotient, on soustrait les exposants.'
S5 = 'Écris l\'expression sous la forme d\'un seul quotient, le plus simple possible, sans exposant négatif ($x\\neq0$ et $y\\neq0$).\n\n'
modele('O5b-quotient-deux-lettres', T5 % 2, 'Quotient avec deux lettres.', CALCUL,
       [calcul(frac(ev('c*q') + 'x^{ {{a}} }y', '{{q}}xy^{ {{b}} }', True), frac('{{c}}' + pw('x', ev('a-1')), pw('y', ev('b-1'))),
               [(frac('{{c}}' + pw('x', '{{a}}'), pw('y', '{{b}}')), 'Exposant 1 oublié', 'Une lettre sans exposant a pour exposant un : ne l\'oublie pas.'), (frac('{{c}}' + pw('x', ev('a+1')), pw('y', ev('b+1'))), 'Exposants ajoutés', 'Pour un quotient, on soustrait les exposants.'), ('{{c}}' + pw('x', ev('a-1')) + pw('y', ev('b-1')), 'Lettre mal placée', 'La plus grande puissance de $y$ est au dénominateur : ce qui reste y est aussi.')],
               [var('c', '2..7'), var('q', '2..5'), var('a', '3..6'), var('b', '3..6')], ['Les nombres : $\\dfrac{ %s }{ {{q}} }={{c}}$.' % ev('c*q'), '$\\dfrac{ x^{ {{a}} } }{ x }=%s$ et $\\dfrac{ y }{ y^{ {{b}} } }=\\dfrac{ 1 }{ %s }$.' % (pw('x', ev('a-1')), pw('y', ev('b-1'))), 'Le résultat est $\\dfrac{ {{c}}%s }{ %s }$.' % (pw('x', ev('a-1')), pw('y', ev('b-1')))], H5B, avant=S5),
        calcul(frac('{{p}}x^{ {{a}} }y^{ {{b}} }', ev('p*c') + 'x^{ {{d}} }y', True), frac(pw('y', ev('b-1')), '{{c}}' + pw('x', ev('d-a'))),
               [(frac(pw('y', '{{b}}'), '{{c}}' + pw('x', ev('d-a'))), 'Exposant 1 oublié', 'Une lettre sans exposant a pour exposant un : ne l\'oublie pas.'), (frac('{{c}}' + pw('y', ev('b-1')), pw('x', ev('d-a'))), 'Nombre mal placé', 'Le plus grand des deux nombres est au dénominateur : ce qui reste y est aussi.'), (frac(pw('x', ev('d-a')) + pw('y', ev('b-1')), '{{c}}'), 'Lettre mal placée', 'La plus grande puissance de $x$ est au dénominateur : ce qui reste y est aussi.')],
               [var('p', '2..5'), var('c', '2..5'), var('a', '2..4'), var('b', '3..6'), var('d', '4..8')], ['Les nombres : $\\dfrac{ {{p}} }{ %s }=\\dfrac{ 1 }{ {{c}} }$.' % ev('p*c'), '$\\dfrac{ x^{ {{a}} } }{ x^{ {{d}} } }=\\dfrac{ 1 }{ %s }$ et $\\dfrac{ y^{ {{b}} } }{ y }=%s$.' % (pw('x', ev('d-a')), pw('y', ev('b-1'))), 'Le résultat est $\\dfrac{ %s }{ {{c}}%s }$.' % (pw('y', ev('b-1')), pw('x', ev('d-a')))], H5B, ['d-a >= 2'], avant=S5)],
       [{'c': 3, 'q': 2, 'a': 4, 'b': 3}, {'p': 2, 'c': 3, 'a': 2, 'b': 4, 'd': 5}], delay=75)

H5C = 'Les règles sont les mêmes avec des lettres dans l\'exposant. Mets des parenthèses autour de l\'exposant que tu soustrais.'
modele('O5c-exposants-avec-n', T5 % 3, 'Exposants qui contiennent n.', CALCUL,
       [variation('Pour tout entier $n$ :\n\n$$\\dfrac{ {{a}}^{ n+{{p}} } }{ {{a}}^{ n-{{q}} } }={{a}}^{?}$$', [var('a', '2|3|5|7'), var('p', '2..7'), var('q', '1..6')],
                  [case(ev('p+q'), [err(ev('p-q'), 'Parenthèses oubliées', 'On soustrait tout l\'exposant du dénominateur : attention au signe du second terme.'), err('2n' + ev('p-q', '+'), 'Exposants ajoutés', 'Pour un quotient, on soustrait les exposants.')])],
                  ['On soustrait les exposants : $(n+{{p}})-(n-{{q}})=n+{{p}}-n+{{q}}=%s$.' % ev('p+q'), 'Le quotient est égal à ${{a}}^{ %s }$.' % ev('p+q')], H5C, ['p != q']),
        variation('Pour tout entier $n$ :\n\n$${{a}}^{ 2n+{{p}} }\\times{{a}}^{ {{q}}-n }={{a}}^{?}$$', [var('a', '2|3|5|7'), var('p', '1..6'), var('q', '1..6')],
                  [case('n+' + ev('p+q'), [err('3n+' + ev('p+q'), 'Signe oublié', 'Le second exposant contient l\'opposé de $n$ : attention à son signe.'), err('n+' + ev('p*q'), 'Nombres multipliés', 'Pour un produit, on ajoute les exposants.')])],
                  ['On ajoute les exposants : $2n+{{p}}+{{q}}-n=n+%s$.' % ev('p+q'), 'Le produit est égal à ${{a}}^{ n+%s }$.' % ev('p+q')], H5C, ['p*q != p+q']),
        variation('Pour tout entier $n$ :\n\n$$\\dfrac{ {{a}}^{ 3n+{{p}} } }{ {{a}}^{ n+{{q}} } }={{a}}^{?}$$', [var('a', '2|3|5|7'), var('p', '3..9'), var('q', '1..6')],
                  [case('2n+' + ev('p-q'), [err('2n+' + ev('p+q'), 'Parenthèses oubliées', 'On soustrait tout l\'exposant du dénominateur : attention au signe du second terme.'), err('4n+' + ev('p+q'), 'Exposants ajoutés', 'Pour un quotient, on soustrait les exposants.')])],
                  ['On soustrait les exposants : $(3n+{{p}})-(n+{{q}})=3n+{{p}}-n-{{q}}=2n+%s$.' % ev('p-q'), 'Le quotient est égal à ${{a}}^{ 2n+%s }$.' % ev('p-q')], H5C, ['p > q'])],
       [{'a': 2, 'p': 3, 'q': 1}, {'a': 3, 'p': 4, 'q': 2}, {'a': 5, 'p': 7, 'q': 2}], delay=60)

# --- Objectif 6 : puissances de 10 et écriture scientifique ---------------------------------------------------------------------------
T6 = 'Donner un résultat en écriture scientifique : cas %d'
OFF = {'constraints': {'spaces': 'off'}}
SCIENT = {'pattern': 'm:number & gte(1) & lt(10) * 10^n:integer', 'message': 'C\'est égal, mais ce n\'est pas l\'écriture scientifique : le premier nombre doit être plus grand que $1$ et plus petit que $10$.'}
S6 = 'Donne l\'écriture scientifique du résultat.\n\n'


def sci(m, x):
    return m + '\\times10^{ %s }' % ev(x)


def scientifique(formule, m, x, faux, variables, etapes, hint, conditions=(), avant=S6):
    return calcul(formule, sci(m, x), [(sci(m, y), nom, msg) for y, nom, msg in faux], variables, etapes, hint, list(conditions) + distinctes(x, *(y for y, _, _ in faux)) + ['(%s) != 0' % x, '(%s) != 1' % x], SCIENT, avant)


def nombre(p, sens, grand):
    decale = ('gauche' if grand else 'droite')
    # aucun format ne groupe les chiffres d'un grand nombre : espaces écrites ici, selon p
    groupe_ = '{{if:p==4|{{a}}{{b}}\\,{{c}}00|{{if:p==5|{{a}}{{b}}{{c}}\\,000|{{if:p==6|{{a}}\\,{{b}}{{c}}0\\,000|{{if:p==7|{{a}}{{b}}\\,{{c}}00\\,000|{{a}}{{b}}{{c}}\\,000\\,000}}}}}}}}'
    return scientifique(groupe_ if grand else ev('M*10^(p-2)', 'd'), ev('M/100', 'd'), 'p', [('-p', 'Signe de l\'exposant', 'Le nombre est %s : l\'exposant de dix est %s.' % (('plus grand que dix', 'positif') if grand else ('plus petit que un', 'négatif'))), ('p+1', 'Décalage d\'un rang', 'Recompte de combien de rangs la virgule se déplace.'), ('p-1', 'Décalage d\'un rang', 'Recompte de combien de rangs la virgule se déplace.')],
                        [var('a', '1..9'), var('b', '0..9'), var('c', '1..9'), var('M', 'eval:100*a+10*b+c'), var('p', p)], ['Le premier nombre est $%s$, entre $1$ et $10$.' % ev('M/100', 'd'), 'La virgule se déplace de $%s$ rangs vers la %s : l\'exposant est ${{p}}$.' % (ev('abs(p)'), decale), 'L\'écriture scientifique est $%s$.' % sci(ev('M/100', 'd'), 'p')],
                        'Place la virgule juste après le premier chiffre différent de zéro. De combien de rangs s\'est-elle déplacée ?', avant='Donne l\'écriture scientifique de ce nombre.\n\n')


modele('O6a-ecriture-scientifique', T6 % 1, 'Nombre décimal, grand ou petit.', CALCUL, [nombre('4..8', 1, True), nombre('-5|-4|-3|-2', -1, False)],
       [{'a': 5, 'b': 2, 'c': 3, 'p': 6}, {'a': 4, 'b': 0, 'c': 7, 'p': -4}], options=OFF, delay=45)

RAMENE = 'Le premier nombre a été divisé par dix : l\'exposant augmente de un.'
RAMENE2 = 'Le premier nombre a été multiplié par dix : l\'exposant diminue de un.'
modele('O6b-produit', T6 % 2, 'Produit, premier nombre à ramener sous 10.', CALCUL,
       [scientifique('({{a}}\\times10^{ {{m}} })\\times({{b}}\\times10^{ {{n}} })', ev('a*b/10', 'd'), 'm+n+1', [('m+n', 'Exposant non corrigé', RAMENE), ('m+n-1', 'Exposant corrigé à l\'envers', RAMENE), ('m*n+1', 'Exposants multipliés', 'Pour un produit de puissances de dix, on ajoute les exposants.')],
                     [var('a', aa), var('b', '3..9'), var('m', '2..9'), var('n', '-9..-2')],
                     ['${{a}}\\times{{b}}=%s$ et $10^{ {{m}} }\\times10^{ {{n}} }=10^{ %s }$.' % (ev('a*b', 'd'), ev('m+n')), '$%s=%s\\times10$, donc l\'exposant augmente de $1$.' % (ev('a*b', 'd'), ev('a*b/10', 'd')), 'Le résultat est $%s$.' % sci(ev('a*b/10', 'd'), 'm+n+1')],
                     'Multiplie les premiers nombres entre eux, puis les puissances de $10$. Le premier nombre est-il plus petit que $10$ ?', ['a*b > 10', 'mod(a*b,10) != 0'])
        for aa in ('2..9', '1.5|2.5|3.5|4.5|6.5')],
       [{'a': 3, 'b': 5, 'm': 7, 'n': -3}, {'a': '2.5', 'b': 6, 'm': 2, 'n': -8}], options=OFF, delay=75)

modele('O6c-quotient', T6 % 3, 'Quotient, premier nombre à ramener au-dessus de 1.', CALCUL,
       [scientifique('\\dfrac{ {{a;d}}\\times10^{ {{m}} } }{ {{b}}\\times10^{ {{n}} } }', '{{c;d}}', 'm-n-1', [('m-n', 'Exposant non corrigé', RAMENE2), ('m-n+1', 'Exposant corrigé à l\'envers', RAMENE2), ('m+n-1', 'Exposants ajoutés', 'Pour un quotient de puissances de dix, on soustrait les exposants.')],
                     [var('b', '2..9'), var('c', cc), var('a', 'eval:b*c/10'), var('m', '2..9'), var('n', '-6..-2' if i else '2..9')],
                     ['$\\dfrac{ {{a;d}} }{ {{b}} }=%s$ et $\\dfrac{ 10^{ {{m}} } }{ 10^{ {{n}} } }=10^{ %s }$.' % (ev('c/10', 'd'), ev('m-n')), '$%s={{c;d}}\\times10^{ -1 }$, donc l\'exposant diminue de $1$.' % ev('c/10', 'd'), 'Le résultat est $%s$.' % sci('{{c;d}}', 'm-n-1')],
                     'Divise les premiers nombres entre eux, puis les puissances de $10$. Le premier nombre est-il plus grand que $1$ ?', ['b*c >= 10'])
        for i, cc in enumerate(('2..9', '2.5|3.5|4.5|7.5'))],
       [{'b': 6, 'c': 3, 'm': 7, 'n': 3}, {'b': 4, 'c': '2.5', 'm': 3, 'n': -4}], options=OFF, delay=75)

# --- Objectif 7 : préfixes ---------------------------------------------------------------------------------------------------------
PREFIXES = [('kilo', 'k', 3, 6), ('méga', 'M', 6, 3), ('giga', 'G', 9, 6), ('milli', 'm', -3, -6), ('micro', 'μ', -6, -3), ('nano', 'n', -9, -6)]
T7 = 'Traduire un préfixe par une puissance de 10 : cas %d'
H7 = 'Kilo, méga et giga agrandissent l\'unité ; milli, micro et nano la rapetissent. D\'un préfixe au suivant, l\'exposant change de $3$.'
UNITE = {'kilo': ('W', 'watts'), 'méga': ('W', 'watts'), 'giga': ('W', 'watts'), 'milli': ('m', 'mètres'), 'micro': ('m', 'mètres'), 'nano': ('m', 'mètres')}


def vers_puissance(nom, lettre, x, voisin):
    u, mot = UNITE[nom]
    r = lambda n: '{{c}}\\times10^{ %d }' % n  # noqa: E731
    return variation('Écris cette grandeur en %s, sous la forme $c\\times10^n$.\n\n$${{c}}~\\unit{%s%s}=?~\\unit{%s}$$' % (mot, lettre, u, u), [var('c', '2..9')],
                     [case(r(x), [err(r(-x), 'Signe de l\'exposant', 'Le préfixe %s %s l\'unité : regarde le signe de l\'exposant.' % (nom, 'agrandit' if x > 0 else 'rapetisse')), err(r(voisin), 'Préfixe voisin', 'Tu as pris un autre préfixe pour %s.' % nom)],
                           {'pattern': '{{c}}*10^n:integer', 'message': 'C\'est égal, mais on demande la forme $c\\times10^n$ avec le même nombre $c$.'})],
                     ['Le préfixe %s correspond à $10^{ %d }$.' % (nom, x), '${{c}}~\\unit{%s%s}=%s~\\unit{%s}$.' % (lettre, u, r(x), u)], H7)


modele('O7a-prefixe-vers-puissance', T7 % 1, 'Du préfixe à la puissance de 10.', CALCUL, [vers_puissance(*p) for p in PREFIXES], [{'c': 4}] * 6, options=OFF, delay=30)


def vers_prefixe(juste):
    nom, lettre, x, _ = PREFIXES[juste]
    u, mot = UNITE[nom]
    return qcm('Quel préfixe complète l\'égalité ?\n\n$${{c}}\\times10^{ %d }~\\unit{%s}={{c}}~\\ldots\\text{%s}$$' % (x, u, mot), ['%s (%s)' % (n, s) for n, s, _, _ in PREFIXES], juste,
               {i: (n.capitalize(), 'Le préfixe %s correspond à $10^%s$.' % (n, y if y > 0 else '{%d}' % y)) for i, (n, _, y, _) in enumerate(PREFIXES) if i != juste}, [var('c', '2..9')],
               ['$10^{ %d }$ correspond au préfixe %s.' % (x, nom), '${{c}}\\times10^{ %d }~\\unit{%s}={{c}}~\\unit{%s%s}$.' % (x, u, lettre, u)], H7)


modele('O7b-puissance-vers-prefixe', T7 % 2, 'De la puissance de 10 au préfixe.', CALCUL, [vers_prefixe(i) for i in range(6)], [{'c': 4}] * 6, delay=30)
