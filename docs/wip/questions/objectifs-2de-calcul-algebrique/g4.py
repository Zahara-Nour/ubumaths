"""Écrit les 16 modèles neufs du groupe « Développer et factoriser » (objectifs 21 à 25).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g4.py scripts/questions/2de-objectifs-calcul-algebrique-developper
"""
import sys

from commun import G, calcul, case, distinctes, err, ev, groupe, qcm, var, variation

LITTERAL = 'Algèbre > Calcul littéral'
IDENTITES = LITTERAL + ' > identités remarquables'
modele = groupe(sys.argv[1], LITTERAL, G)
DEV = 'Développe et réduis.'

# --- Objectif 21 : opposé sans parenthèses ----------------------------------------------------------------------------------------
H21 = 'Le signe moins devant la parenthèse change le signe de chaque terme.'
UN = 'Seul le premier terme a changé de signe : tous doivent changer.'
modele('O21-oppose', 'Écrire l\'opposé d\'une expression sans parenthèses', 'Deux ou trois termes.', '2-262',
       [calcul('-({{b}}-{{a}}x)', '{{a}}x-{{b}}', [('-{{b}}-{{a}}x', 'Un seul signe changé', UN), ('{{b}}-{{a}}x', 'Aucun signe changé', H21)], [var('a', '2..9'), var('b', '1..9')], ['Chaque terme change de signe : ${{b}}$ devient $-{{b}}$ et $-{{a}}x$ devient $+{{a}}x$.', '$-({{b}}-{{a}}x)=-{{b}}+{{a}}x$.'], H21, avant='Écris sans parenthèses.\n\n'),
        calcul('-({{a}}x^2-{{b}}x+{{c}})', '-{{a}}x^2+{{b}}x-{{c}}', [('-{{a}}x^2-{{b}}x+{{c}}', 'Un seul signe changé', UN), ('-{{a}}x^2+{{b}}x+{{c}}', 'Dernier signe oublié', 'Le dernier terme doit changer de signe lui aussi.')], [var('a', '2..5'), var('b', '2..9'), var('c', '1..9')], ['Chaque terme change de signe.', '$-({{a}}x^2-{{b}}x+{{c}})=-{{a}}x^2+{{b}}x-{{c}}$.'], H21, avant='Écris sans parenthèses.\n\n')],
       [{'a': 3, 'b': 5}, {'a': 2, 'b': 3, 'c': 1}], delay=30, noeud=LITTERAL + ' > opposé d\'une expression')

# --- Objectif 22 : carré d'une somme ou d'une différence -----------------------------------------------------------------------------
T22 = 'Développer le carré d\'une somme ou d\'une différence : cas %d'
DOUBLE = 'Il manque le double produit.'
H22 = 'Le résultat a trois termes : les deux carrés et le double produit.'


def carre(s):
    f = '({{a}}x%s{{b}})^2' % s
    r = '%sx^2%s%sx+%s' % (ev('a^2'), s, ev('2*a*b'), ev('b^2'))
    faux = [('%sx^2+%s' % (ev('a^2'), ev('b^2')), 'Double produit oublié', DOUBLE), ('{{a}}x^2%s%sx+%s' % (s, ev('2*a*b'), ev('b^2')), 'Coefficient non élevé au carré', 'Le premier carré porte aussi sur le nombre devant la lettre.')]
    faux.append(('%sx^2%s%sx+%s' % (ev('a^2'), s, ev('a*b'), ev('b^2')), 'Double produit sans le double', 'Le produit des deux termes apparaît deux fois.') if s == '+' else ('%sx^2-%sx-%s' % (ev('a^2'), ev('2*a*b'), ev('b^2')), 'Erreur de signe', 'Un carré est positif : le dernier terme s\'ajoute.'))
    return calcul(f, r, faux, [var('a', '2..6'), var('b', '2..9')], ['Les carrés : $({{a}}x)^2=%sx^2$ et ${{b}}^2=%s$.' % (ev('a^2'), ev('b^2')), 'Le double produit : $2\\times{{a}}x\\times{{b}}=%sx$.' % ev('2*a*b'), '$%s=%s$.' % (f, r)], H22)


modele('O22a-somme', T22 % 1, 'Carré d\'une somme.', '2-262', [carre('+')], [{'a': 3, 'b': 2}], consigne=DEV, delay=60, noeud=IDENTITES)
modele('O22b-difference', T22 % 2, 'Carré d\'une différence.', '2-262', [carre('-')], [{'a': 2, 'b': 5}], consigne=DEV, delay=60, noeud=IDENTITES)


def carre_fraction(s):
    f = '\\left(\\dfrac{x}{ {{k}} }%s{{b}}\\right)^2' % s
    r = lambda c, m, d: '\\frac{x^2}{ %s }%s%sx+%s' % (c, s, m, d)  # noqa: E731
    return calcul(f, r(ev('k^2'), ev('2*b/k'), ev('b^2')), [('\\frac{x^2}{ %s }+%s' % (ev('k^2'), ev('b^2')), 'Double produit oublié', DOUBLE), (r('{{k}}', ev('2*b/k'), ev('b^2')), 'Dénominateur non élevé au carré', 'Le premier carré porte aussi sur le dénominateur.'), (r(ev('k^2'), ev('b/k'), ev('b^2')), 'Double produit sans le double', 'Le produit des deux termes apparaît deux fois.')],
                  [var('k', '2..5'), var('b', '1..7')], ['Les carrés : $\\left(\\dfrac{x}{ {{k}} }\\right)^2=\\dfrac{x^2}{ %s }$ et ${{b}}^2=%s$.' % (ev('k^2'), ev('b^2')), 'Le double produit : $2\\times\\dfrac{x}{ {{k}} }\\times{{b}}=%sx$.' % ev('2*b/k'), 'Le résultat est $\\dfrac{x^2}{ %s }%s%sx+%s$.' % (ev('k^2'), s, ev('2*b/k'), ev('b^2'))], H22, ['2*b != k', 'b != k'], avant='N\'utilise pas de nombre décimal.\n\n')


modele('O22c-coefficient-en-fraction', T22 % 3, 'Coefficient en fraction.', '2-262', [carre_fraction('-'), carre_fraction('+')], [{'k': 2, 'b': 3}, {'k': 3, 'b': 2}], consigne=DEV, delay=75, noeud=IDENTITES)

# --- Objectif 23 : développer et réduire ------------------------------------------------------------------------------------------------
T23 = 'Développer et réduire une expression : cas %d'


def tri(a, b, c):
    """ax² + bx + c, coefficients calculés ; les conditions écartent les coefficients nuls."""
    return '%sx^2%sx%s' % (ev(a), ev(b, '+'), ev(c, '+'))


def developper(formule, r, faux, variables, etapes, hint, conditions=()):
    return calcul(formule, tri(*r), [(tri(*t), nom, m) for t, nom, m in faux], variables, etapes + ['Le résultat est $%s$.' % tri(*r)], hint, ['(%s) != 0' % x for x in r] + ['abs(%s) != 1' % x for x in r[:2]] + list(conditions))


modele('O23a-double-distributivite', T23 % 1, 'Produit de deux parenthèses, puis un terme.', '2-262',
       [developper('(x+{{a}})({{b}}x-{{c}})%s{{d}}x' % s, ('b', 'a*b-c%sd' % s, '-a*c'), [(('b', 'a*b-c%sd' % s, 'a*c'), 'Erreur de signe', 'Le dernier produit est négatif : regarde le signe du second facteur.'), (('b', 'a*b+c%sd' % s, '-a*c'), 'Signe du produit croisé', 'Le terme soustrait dans la seconde parenthèse donne un produit négatif.')],
                   [var('a', '2..7'), var('b', '2..5'), var('c', '1..9'), var('d', '2..9')], ['$(x+{{a}})({{b}}x-{{c}})={{b}}x^2-{{c}}x+%sx-%s$.' % (ev('a*b'), ev('a*c')), 'On regroupe les termes en $x$ : $-{{c}}+%s%s{{d}}=%s$.' % (ev('a*b'), s, ev('a*b-c%sd' % s))], 'Multiplie chaque terme de la première parenthèse par chaque terme de la seconde, puis regroupe.')
        for s in '+-'], [{'a': 3, 'b': 2, 'c': 5, 'd': 4}] * 2, consigne=DEV, delay=90)
modele('O23b-moins-devant-un-carre', T23 % 2, 'Signe moins devant un carré.', '2-262',
       [developper('{{c}}-({{a}}x%s{{b}})^2' % s, ('-a^2', t + '2*a*b', 'c-b^2'), [(('-a^2', o + '2*a*b', 'c+b^2'), 'Un seul signe changé', 'Le signe moins porte sur les trois termes du carré : développe-le entre parenthèses.'), (('-a^2', o + '2*a*b', 'c-b^2'), 'Signe du double produit', 'Le double produit change lui aussi de signe.')],
                   [var('a', '2..5'), var('b', '1..7'), var('c', '2..9')], ['On garde des parenthèses : ${{c}}-(%sx^2%s%sx+%s)$.' % (ev('a^2'), s, ev('2*a*b'), ev('b^2')), 'Chaque terme change de signe : ${{c}}-%sx^2%s%sx-%s$.' % (ev('a^2'), '-' if s == '+' else '+', ev('2*a*b'), ev('b^2'))], 'Développe d\'abord le carré en gardant des parenthèses, puis change tous les signes.')
        for s, t, o in (('-', '', '-'), ('+', '-', ''))], [{'a': 2, 'b': 1, 'c': 5}, {'a': 2, 'b': 3, 'c': 5}], consigne=DEV, delay=90)
modele('O23c-deux-identites', T23 % 3, 'Deux identités remarquables.', '2-262',
       [calcul('(x%s{{a}})^2-(x-{{b}})(x+{{b}})' % s, '%s%sx+%s' % (m, ev('2*a'), ev('a^2+b^2')), [('%s%sx%s' % (m, ev('2*a'), ev('a^2-b^2', '+')), 'Signe du second carré', 'Le signe moins porte sur toute la différence de deux carrés : le second carré s\'ajoute.'), (ev('a^2+b^2'), 'Double produit oublié', DOUBLE)], [var('a', '2..9'), var('b', '2..9')],
               ['$(x%s{{a}})^2=x^2%s%sx+%s$ et $(x-{{b}})(x+{{b}})=x^2-%s$.' % (s, s, ev('2*a'), ev('a^2'), ev('b^2')), '$x^2%s%sx+%s-x^2+%s=%s%sx+%s$.' % (s, ev('2*a'), ev('a^2'), ev('b^2'), m, ev('2*a'), ev('a^2+b^2'))], 'Reconnais deux identités remarquables. Garde des parenthèses après le signe moins.', ['a != b'])
        for s, m in (('+', ''), ('-', '-'))], [{'a': 2, 'b': 3}, {'a': 4, 'b': 3}], consigne=DEV, delay=90)

# --- Objectif 24 : factoriser (même énoncé partout, le titre ne dit pas le cas) ----------------------------------------------------------------
T24 = 'Factoriser le plus possible : cas %d'
PAS = 'pas factorisable'
S24 = 'Factorise le plus possible, si c\'est possible.\n\n'
H24 = 'Cherche d\'abord un facteur commun. Sinon, compare avec les identités remarquables.'


def factoriser(formule, r, faux, variables, etapes, conditions=(), forme=None, longue=False):
    c = {**case(r, [err(*e) for e in faux], forme), 'impossibleLabel': PAS}
    # Une expression longue touche les bords de la carte sur téléphone : elle est nommée, la case vient dessous
    question = '$$A=%s$$\n\n$$A=?$$' if longue else '$$%s=?$$'
    return variation(S24 + question % formule, variables, [c], etapes, H24, list(conditions))


M24 = {'delay': 60, 'noeud': IDENTITES}
modele('O24a-factoriser', T24 % 1, 'Facteur commun : un nombre et la lettre.', '2-262',
       [factoriser('%sx^2%s%sx' % (ev('g*a'), s, ev('g*b')), '%sx({{a}}x%s{{b}})' % ('{{g}}', s), [('{{g}}x({{a}}x%s%s)' % (s, ev('g*b')), 'Second terme non divisé', 'Chaque terme doit être divisé par le facteur commun.'), ('{{g}}x({{a}}x%s{{b}})' % o, 'Erreur de signe', 'Développe ta réponse pour vérifier le signe.')], [var('g', '2..7'), var('a', '2..5'), var('b', '2..9')],
                   ['Le facteur commun est ${{g}}x$ : $%sx^2={{g}}x\\times{{a}}x$ et $%sx={{g}}x\\times{{b}}$.' % (ev('g*a'), ev('g*b')), 'Le résultat est ${{g}}x({{a}}x%s{{b}})$.' % s], ['gcd(a,b) == 1']) for s, o in ('-+', '+-')], [{'g': 2, 'a': 3, 'b': 2}] * 2, **M24)
modele('O24b-factoriser', T24 % 2, 'Facteur commun : une parenthèse.', '2-262',
       [factoriser('(x+{{a}})({{b}}x-{{c}})%s(x+{{a}})(x+{{d}})' % s, '(x+{{a}})(%sx%s)' % (ev('b%s1' % s), ev('-c%sd' % s, '+')), [('(x+{{a}})(%sx%s)' % (ev('b%s1' % s), ev(faux, '+')), nom, m)], [var('a', '1..9'), var('b', '3..6'), var('c', '1..9'), var('d', '1..9')],
                   ['Le facteur commun est $x+{{a}}$ : il reste $({{b}}x-{{c}})%s(x+{{d}})$.' % s, '$({{b}}x-{{c}})%s(x+{{d}})=%sx%s$.' % (s, ev('b%s1' % s), ev('-c%sd' % s, '+')), 'Le résultat est $(x+{{a}})(%sx%s)$.' % (ev('b%s1' % s), ev('-c%sd' % s, '+'))], ['a != d', 'gcd(b%s1,abs(-c%sd)) == 1' % (s, s), '-c%sd != 0' % s] + distinctes('-c%sd' % s, faux), longue=True)
        for s, faux, nom, m in (('-', '-c+d', 'Parenthèses oubliées', 'Le signe moins porte sur toute la seconde parenthèse : garde les parenthèses.'), ('+', 'c+d', 'Erreur de signe', 'Attention au signe dans la première parenthèse.'))], [{'a': 1, 'b': 3, 'c': 3, 'd': 4}, {'a': 1, 'b': 3, 'c': 3, 'd': 4}], delay=75, noeud=IDENTITES)
modele('O24c-factoriser', T24 % 3, 'Différence de deux carrés.', '2-262',
       [factoriser('%sx^2-%s' % (ev('a^2'), ev('b^2')), '({{a}}x-{{b}})({{a}}x+{{b}})', [('({{a}}x-{{b}})^2', 'Carré d\'une différence', 'Il n\'y a pas de double produit : c\'est une différence de deux carrés.'), ('(%sx-{{b}})(%sx+{{b}})' % (ev('a^2'), ev('a^2')), 'Racine du coefficient oubliée', 'Le premier terme est le carré de quelle expression ?')], [var('a', '2..7'), var('b', '2..9')],
                   ['$%sx^2-%s=({{a}}x)^2-{{b}}^2$ : c\'est une différence de deux carrés.' % (ev('a^2'), ev('b^2')), 'Le résultat est $({{a}}x-{{b}})({{a}}x+{{b}})$.'], ['gcd(a,b) == 1'])], [{'a': 3, 'b': 5}], **M24)
CARRE = {'pattern': 'u^2', 'acceptable': 'u*v'}
modele('O24d-factoriser', T24 % 4, 'Carré d\'une somme ou d\'une différence.', '2-262',
       [factoriser('x^2%s%sx+%s' % (s, ev('2*a'), ev('a^2')), '(x%s{{a}})^2' % s, [('(x%s{{a}})^2' % o, 'Erreur de signe', 'Regarde le signe du double produit.'), ('(x-{{a}})(x+{{a}})', 'Différence de deux carrés', 'Il y a un double produit : c\'est le carré d\'une somme ou d\'une différence.')], [var('a', '2..9')], ['$%s={{a}}^2$ et $%sx=2\\times x\\times{{a}}$ : on reconnaît un carré.' % (ev('a^2'), ev('2*a')), 'Le résultat est $(x%s{{a}})^2$.' % s], (), CARRE) for s, o in ('-+', '+-')]
       + [factoriser('%sx^2-%sx+%s' % (ev('k^2'), ev('2*k*a'), ev('a^2')), '({{k}}x-{{a}})^2', [('({{k}}x+{{a}})^2', 'Erreur de signe', 'Regarde le signe du double produit.'), ('({{k}}x-{{a}})({{k}}x+{{a}})', 'Différence de deux carrés', 'Il y a un double produit : c\'est le carré d\'une somme ou d\'une différence.')], [var('k', '2..4'), var('a', '1..7')], ['$%sx^2=({{k}}x)^2$, $%s={{a}}^2$ et $%sx=2\\times{{k}}x\\times{{a}}$ : on reconnaît un carré.' % (ev('k^2'), ev('a^2'), ev('2*k*a')), 'Le résultat est $({{k}}x-{{a}})^2$.'], ['gcd(k,a) == 1'], CARRE)],
       [{'a': 5}, {'a': 5}, {'k': 2, 'a': 3}], **M24)
PIEGE = 'C\'est une somme de deux carrés, pas %s : développe ta réponse pour vérifier.'
modele('O24e-factoriser', T24 % 5, 'Somme de deux carrés : pas factorisable.', '2-262',
       [factoriser(f, 'impossible', [('(%s+{{a}})^2' % x, 'Carré d\'une somme', PIEGE % 'le carré d\'une somme'), ('(%s-{{a}})(%s+{{a}})' % (x, x), 'Différence de deux carrés', PIEGE % 'une différence')], v, ['Il n\'y a pas de facteur commun, et c\'est une **somme** de deux carrés : aucune identité ne convient.', 'Un carré est positif ou nul, donc l\'expression ne s\'annule jamais : elle n\'est pas factorisable.'], c)
        for f, x, v, c in (('x^2+%s' % ev('a^2'), 'x', [var('a', '1..9')], ()), ('%sx^2+%s' % (ev('k^2'), ev('a^2')), '{{k}}x', [var('k', '2..5'), var('a', '1..9')], ['gcd(k,a) == 1']))], [{'a': 3}, {'k': 2, 'a': 3}], delay=45, noeud=IDENTITES)

# --- Objectif 25 : choisir la méthode (mêmes quatre choix partout) ---------------------------------------------------------------------------------
T25 = 'Choisir la méthode pour factoriser : cas %d'
CHOIX = ['mettre en évidence un facteur commun', 'reconnaître une différence de deux carrés', 'reconnaître le carré d\'une somme ou d\'une différence', 'aucune des trois : elle ne se factorise pas ainsi']
NOMS = ['Facteur commun', 'Différence de deux carrés', 'Carré d\'une somme ou d\'une différence', 'Aucune des trois']
H25 = 'Compte les termes. Ont-ils un facteur commun ? Y a-t-il des carrés, un double produit ?'


def methode(expression, juste, variables, etape, messages, conditions=()):
    return qcm('On veut factoriser $%s$. Quelle méthode convient ?' % expression, CHOIX, juste, {i: (NOMS[i], m) for i, m in messages.items()}, variables, [etape], H25, list(conditions))


PAS_COMMUN = 'Les termes n\'ont pas de facteur commun.'
PAS_DIFF = 'Il ne s\'agit pas d\'une différence de deux carrés.'
PAS_CARRE = 'Pour le carré d\'une somme ou d\'une différence, il faut deux carrés et leur double produit.'
SI = 'Une de ces méthodes convient : cherche un facteur commun, puis une identité remarquable.'
A, B2 = var('a', '2..9'), var('b', '2..9')
CM = {1: PAS_DIFF, 2: PAS_CARRE, 3: SI}
modele('O25a-choisir-methode', T25 % 1, 'Facteur commun.', '2-262',
       [methode('%sx^2-%sx' % (ev('a*b'), ev('a*c')), 0, [var('a', '2..5'), var('b', '2..5'), var('c', '2..9')], 'Le facteur commun est $%sx$.' % ev('a*gcd(b,c)'), CM, ['b != c']),
        methode('(x+{{a}})(x-{{b}})+{{c}}x(x+{{a}})', 0, [A, B2, var('c', '2..5')], 'Le facteur commun est $x+{{a}}$.', CM, ['a != b']),
        methode('x^2+%sx' % ev('a^2'), 0, [A], 'Le facteur commun est $x$.', CM)], [{'a': 2, 'b': 3, 'c': 5}, {'a': 2, 'b': 3, 'c': 4}, {'a': 3}], delay=30)
DM = {0: PAS_COMMUN, 2: PAS_CARRE, 3: SI}
modele('O25b-choisir-methode', T25 % 2, 'Différence de deux carrés.', '2-262',
       [methode('%sx^2-%s' % (ev('a^2'), ev('b^2')), 1, [var('a', '2..7'), B2], 'C\'est $({{a}}x)^2-{{b}}^2$ : une différence de deux carrés.', DM, ['gcd(a,b) == 1']),
        methode('(x+{{a}})^2-%s' % ev('b^2'), 1, [A, B2], 'C\'est $(x+{{a}})^2-{{b}}^2$ : une différence de deux carrés.', DM, ['a != b']),
        methode('%s-x^2' % ev('b^2'), 1, [B2], 'C\'est ${{b}}^2-x^2$ : une différence de deux carrés.', DM)], [{'a': 2, 'b': 3}, {'a': 2, 'b': 3}, {'b': 5}], delay=30)
KM = {0: PAS_COMMUN, 1: 'Il y a trois termes, dont un double produit : ce n\'est pas une différence de deux carrés.', 3: SI}
modele('O25c-choisir-methode', T25 % 3, 'Carré d\'une somme ou d\'une différence.', '2-262',
       [methode('x^2%s%sx+%s' % (s, ev('2*a'), ev('a^2')), 2, [A], 'C\'est $(x%s{{a}})^2$ : les deux carrés sont $x^2$ et $%s$, le double produit est $%sx$.' % (s, ev('a^2'), ev('2*a')), KM) for s in '-+']
       + [methode('%sx^2+%sx+%s' % (ev('k^2'), ev('2*k*a'), ev('a^2')), 2, [var('k', '2..4'), var('a', '1..7')], 'C\'est $({{k}}x+{{a}})^2$ : le double produit est $2\\times{{k}}x\\times{{a}}=%sx$.' % ev('2*k*a'), KM, ['gcd(k,a) == 1'])], [{'a': 5}, {'a': 5}, {'k': 2, 'a': 3}], delay=30)
AM = {0: PAS_COMMUN, 1: 'C\'est une somme, pas une différence.', 2: PAS_CARRE}
modele('O25d-choisir-methode', T25 % 4, 'Aucune des trois méthodes.', '2-262',
       [methode('x^2+%s' % ev('a^2'), 3, [A], 'C\'est une somme de deux carrés, sans facteur commun ni double produit.', AM),
        methode('%sx^2+%s' % (ev('k^2'), ev('a^2')), 3, [var('k', '2..5'), var('a', '1..9')], 'C\'est une somme de deux carrés, sans facteur commun ni double produit.', AM, ['gcd(k,a) == 1']),
        methode('x^2+{{a}}x+%s' % ev('a^2'), 3, [A], 'Le double produit serait $%sx$, pas ${{a}}x$ : ce n\'est pas un carré.' % ev('2*a'), {**AM, 1: 'Il y a trois termes : ce n\'est pas une différence de deux carrés.', 2: 'Vérifie le terme du milieu : le double produit n\'est pas le bon.'})], [{'a': 3}, {'k': 2, 'a': 3}, {'a': 4}], delay=30)
