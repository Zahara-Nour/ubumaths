"""Écrit les 16 modèles neufs du groupe « Racines carrées » (objectifs 8 à 14).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g2.py scripts/questions/2de-objectifs-calcul-algebrique-racines
"""
import sys

from commun import CALCULE, G, calcul, cocher, distinctes, ev, frac, groupe, var

RACINES = 'Nombres et calculs > Racines carrées : calculs > '
PROPRIETES, TECHNIQUES = RACINES + 'propriétés', RACINES + 'techniques de calcul'
modele = groupe(sys.argv[1], TECHNIQUES, G)
SANS_CARRE = '2|3|5|6|7|10|11|13|14|15'
PETITS = '2|3|5|6|7'
REDUITE, SANS_RACINE = 'exactReduced', 'exactNoRadicalDenominator'


def rac(x):
    return '\\sqrt{ %s }' % x


# --- Objectif 8 : la racine carrée existe-t-elle ---------------------------------------------------------------------------
H8 = 'La racine carrée d\'un nombre existe si ce nombre est positif ou nul. Quel est le signe du nombre sous la racine ?'
NEG = ('Nombre négatif', 'Le nombre sous la racine est négatif : sa racine carrée n\'existe pas.')
OPP = ('Opposé d\'un carré', 'Sans parenthèses, l\'exposant ne porte pas sur le signe moins : le nombre sous la racine est négatif.')
PI = ('Différence négative', 'Pi est plus grand que trois : la différence sous la racine est négative.')
DIFF = ('Différence négative', 'Compare les deux nombres sous la racine : la différence est négative.')
AB = [var('a', '2..9'), var('b', '2..9')]
modele('O8-cocher-existe', 'Dire si la racine carrée d\'un nombre existe', 'Cocher les nombres qui existent.', '2-261',
       [cocher('Coche les nombres qui existent.', ['$\\sqrt{(-{{a}})^2}$', '$-%s$' % rac('{{b}}'), '$\\sqrt{-{{b}}}$', '$\\sqrt{-{{a}}^2}$', '$\\sqrt{ {{c}}-\\pi}$'], [NEG, OPP, PI], AB + [var('c', '2|3')],
               ['$(-{{a}})^2=%s$ est positif : sa racine carrée existe.' % ev('a^2'), '$-%s$ est l\'opposé d\'une racine carrée qui existe.' % rac('{{b}}'), 'Dans les trois autres cas, le nombre sous la racine est négatif.'], H8),
        cocher('Coche les nombres qui existent.', ['$\\sqrt{ {{k}}-\\pi}$', '$-%s$' % rac('{{a}}'), '$\\sqrt{-{{b}}^2}$', '$\\sqrt{-{{a}}}$', '$\\sqrt{ {{c}}-\\pi}$'], [OPP, NEG, PI], AB + [var('k', '4..6'), var('c', '2|3')],
               ['${{k}}-\\pi$ est positif, car $\\pi\\approx3.14$ : sa racine carrée existe.', '$-%s$ est l\'opposé d\'une racine carrée qui existe.' % rac('{{a}}'), 'Dans les trois autres cas, le nombre sous la racine est négatif.'], H8),
        cocher('Coche les nombres qui existent.', ['$\\sqrt{(-{{a}})^2}$', '$\\sqrt{ {{k}}-%s}$' % rac('{{m}}'), '$\\sqrt{ {{k}}-%s}$' % rac('{{n}}'), '$\\sqrt{-{{b}}}$', '$\\sqrt{-{{a}}^2}$'], [DIFF, NEG, OPP], AB + [var('k', '2..4'), var('m', 'eval:k^2-1'), var('n', 'eval:k^2+1')],
               ['$(-{{a}})^2=%s$ est positif : sa racine carrée existe.' % ev('a^2'), '${{k}}=%s$, donc ${{k}}-%s$ est positif et ${{k}}-%s$ est négatif.' % (rac(ev('k^2')), rac('{{m}}'), rac('{{n}}')), 'Dans les deux autres cas, le nombre sous la racine est négatif.'], H8)],
       [{'a': 5, 'b': 3, 'c': 3}, {'a': 5, 'b': 3, 'k': 4, 'c': 3}, {'a': 5, 'b': 3, 'k': 2}], delay=60, noeud=PROPRIETES)

# --- Objectif 9 : produit, quotient, carré ------------------------------------------------------------------------------------
T9 = 'Calculer avec des racines carrées : cas %d'
B = var('b', PETITS)
H9A = 'Élever un produit au carré, c\'est élever chaque facteur au carré.'
NOMBRE = 'L\'exposant porte aussi sur le nombre devant la racine.'
modele('O9a-carre', T9 % 1, 'Carré d\'un produit.', '2-261',
       [calcul('\\left(%s{{a}}%s\\right)^2' % (s, rac('{{b}}')), ev('a^2*b'), [(ev(faux1), nom1, m1), (ev('(a*b)^2'), 'Racine non simplifiée', 'Le carré d\'une racine carrée est le nombre sous la racine, pas son carré.'), (ev('2*a*b'), 'Double au lieu du carré', 'Élever au carré, ce n\'est pas multiplier par deux.')],
               [var('a', '3..9'), var('b', SANS_CARRE)], ['$\\left(%s{{a}}%s\\right)^2=%s^2\\times\\left(%s\\right)^2$.' % (s, rac('{{b}}'), p, rac('{{b}}')), '$%s\\times{{b}}=%s$.' % (ev('a^2'), ev('a^2*b'))], H9A)
        for s, p, faux1, nom1, m1 in [('', '{{a}}', 'a*b', 'Nombre non élevé au carré', NOMBRE), ('-', '(-{{a}})', '-a^2*b', 'Erreur de signe', 'Le carré d\'un nombre négatif est positif.')]],
       [{'a': 3, 'b': 5}] * 2, consigne=CALCULE, delay=40, noeud=PROPRIETES)

H9B = 'Le produit de deux racines carrées est la racine carrée du produit. Reconnais-tu un carré parfait ?'
modele('O9b-produit', T9 % 2, 'Produit de deux racines carrées.', '2-261',
       [calcul('%s\\times%s' % (rac('{{b}}'), rac(ev('b*k^2'))), ev('b*k'), [(ev('b^2*k^2'), 'Racine oubliée', 'Tu as multiplié les nombres sous les racines : il reste à prendre la racine carrée.'), (rac(ev('b+b*k^2')), 'Nombres ajoutés', 'Pour un produit de racines carrées, on multiplie les nombres sous les racines.')],
               [B, var('k', '2..5')], ['$%s\\times%s=%s$.' % (rac('{{b}}'), rac(ev('b*k^2')), rac(ev('b^2*k^2'))), '$%s=%s$, car $%s^2=%s$.' % (rac(ev('b^2*k^2')), ev('b*k'), ev('b*k'), ev('b^2*k^2'))], H9B, ['b*k <= 20'], REDUITE),
        calcul('{{a}}%s\\times%s' % (rac('{{b}}'), rac(ev('b*k^2'))), ev('a*b*k'), [(ev('a*b^2*k^2'), 'Racine oubliée', 'Tu as multiplié les nombres sous les racines : il reste à prendre la racine carrée.'), (ev('b*k'), 'Premier nombre oublié', 'Il manque la multiplication par ${{a}}$.')],
               [var('a', '2..5'), B, var('k', '2..4')], ['$%s\\times%s=%s=%s$.' % (rac('{{b}}'), rac(ev('b*k^2')), rac(ev('b^2*k^2')), ev('b*k')), '${{a}}\\times%s=%s$.' % (ev('b*k'), ev('a*b*k'))], H9B, ['b*k <= 15'], REDUITE)],
       [{'b': 2, 'k': 3}, {'a': 5, 'b': 2, 'k': 3}], consigne=CALCULE, delay=45, noeud=PROPRIETES)

H9C = 'Le quotient de deux racines carrées est la racine carrée du quotient.'
modele('O9c-quotient', T9 % 3, 'Quotient de deux racines carrées.', '2-261',
       [calcul(frac(rac(ev('b*k^2')), rac('{{b}}'), True), '{{k}}', [(ev('k^2'), 'Racine oubliée', 'Tu as divisé les nombres sous les racines : il reste à prendre la racine carrée.'), (rac(ev('b*k^2-b')), 'Nombres soustraits', 'Pour un quotient de racines carrées, on divise les nombres sous les racines.')],
               [B, var('k', '2..9')], ['$\\dfrac{ %s }{ %s }=%s$, car $%s\\div{{b}}=%s$.' % (rac(ev('b*k^2')), rac('{{b}}'), rac(ev('k^2')), ev('b*k^2'), ev('k^2')), '$%s={{k}}$.' % rac(ev('k^2'))], H9C, ['b*k^2 <= 250'], REDUITE),
        calcul(frac(ev('c*d') + rac(ev('b*k^2')), '{{d}}' + rac('{{b}}'), True), ev('c*k'), [(ev('c*k^2'), 'Racine oubliée', 'Tu as divisé les nombres sous les racines : il reste à prendre la racine carrée.'), ('{{k}}', 'Premiers nombres oubliés', 'Divise aussi les nombres placés devant les racines.')],
               [B, var('k', '2..5'), var('c', '2..5'), var('d', '2..5')], ['Devant les racines : $%s\\div{{d}}={{c}}$.' % ev('c*d'), '$\\dfrac{ %s }{ %s }=%s={{k}}$.' % (rac(ev('b*k^2')), rac('{{b}}'), rac(ev('k^2'))), '${{c}}\\times{{k}}=%s$.' % ev('c*k')], H9C, None, REDUITE)],
       [{'b': 2, 'k': 5}, {'b': 2, 'k': 5, 'c': 2, 'd': 3}], consigne=CALCULE, delay=45, noeud=PROPRIETES)

# --- Objectif 10 : racine carrée d'un carré --------------------------------------------------------------------------------------
T10 = 'Simplifier la racine carrée d\'un carré : cas %d'
POSITIVE = 'Une racine carrée est toujours positive.'
H10 = 'Une racine carrée est toujours positive : cherche le signe du nombre entre parenthèses.'
modele('O10a-nombre-entier', T10 % 1, 'Carré d\'un entier négatif.', '2-423',
       [calcul('\\sqrt{(-{{k}})^2}', '{{k}}', [('-{{k}}', 'Racine négative', POSITIVE), (ev('k^2'), 'Racine oubliée', 'Tu as calculé le carré : il reste à prendre la racine carrée.')], [var('k', '2..15')],
               ['$(-{{k}})^2=%s$.' % ev('k^2'), '$%s={{k}}$.' % rac(ev('k^2'))], H10),
        calcul('-\\sqrt{(-{{k}})^2}', '-{{k}}', [('{{k}}', 'Signe devant la racine', 'Il y a un signe moins devant la racine : on prend l\'opposé.'), (ev('-k^2'), 'Racine oubliée', 'Tu as calculé le carré : il reste à prendre la racine carrée.')], [var('k', '2..15')],
               ['$(-{{k}})^2=%s$, donc $\\sqrt{(-{{k}})^2}={{k}}$.' % ev('k^2'), 'On prend l\'opposé : $-{{k}}$.'], H10)],
       [{'k': 7}] * 2, consigne=CALCULE, delay=30, noeud=PROPRIETES)

SIMPLE = 'Écris ce nombre le plus simplement possible.\n\n'
R = rac('{{b}}')
modele('O10b-difference-avec-racine', T10 % 2, 'Carré d\'une différence qui contient une racine carrée.', '2-423',
       [calcul('\\sqrt{\\left(%s\\right)^2}' % dedans, juste, [(faux, 'Racine négative', POSITIVE + ' Vérifie le signe de ta réponse.'), ('{{a}}+' + R, 'Signe changé', 'Cherche le signe de la différence, puis garde-la ou prends son opposé.')], [var('a', '1..5'), var('b', SANS_CARRE)],
               ['On compare les carrés : ${{a}}^2=%s$ et $\\left(%s\\right)^2={{b}}$, donc $%s$ est %s.' % (ev('a^2'), R, dedans, signe), 'Une racine carrée est positive : le résultat est $%s$.' % juste], H10, [cond], None, SIMPLE)
        for dedans, juste, faux, signe, cond in [('{{a}}-' + R, R + '-{{a}}', '{{a}}-' + R, 'négatif', 'b > a^2'), (R + '-{{a}}', '{{a}}-' + R, R + '-{{a}}', 'négatif', 'b < a^2'), ('{{a}}-' + R, '{{a}}-' + R, R + '-{{a}}', 'positif', 'b < a^2')]],
       [{'a': 1, 'b': 2}, {'a': 3, 'b': 5}, {'a': 3, 'b': 5}], delay=45, noeud=PROPRIETES)

modele('O10c-avec-une-lettre', T10 % 3, 'Carré d\'une expression, signe donné par une condition.', '2-423',
       [calcul('\\sqrt{(%s)^2}' % dedans, juste, [(faux, 'Racine négative', 'Avec cette condition, ta réponse est négative, alors qu\'une racine carrée est positive.')], [var('k', '2..9')],
               ['Si $x%s$, alors $%s$ est %s.' % (cond, dedans, signe), 'Une racine carrée est positive : le résultat est $%s$.' % juste], H10, None, {'pattern': 'u'}, 'On sait que $x%s$. Écris l\'expression sans racine carrée.\n\n' % cond)
        for dedans, juste, faux, signe, cond in [('x-{{k}}', '{{k}}-x', 'x-{{k}}', 'négatif', '<{{k}}'), ('{{k}}-x', 'x-{{k}}', '{{k}}-x', 'négatif', '>{{k}}'), ('x+{{k}}', '-x-{{k}}', 'x+{{k}}', 'négatif', '<-{{k}}')]],
       [{'k': 3}] * 3, delay=45, noeud=PROPRIETES)

# --- Objectif 11 : le plus petit nombre possible sous la racine ------------------------------------------------------------------------
T11 = 'Écrire une racine carrée avec le plus petit nombre possible sous la racine : cas %d'
S11 = 'Écris sous la forme $a\\sqrt{b}$, avec $b$ entier le plus petit possible.\n\n'
CARRE = 'Quand un carré sort de la racine, c\'est sa racine carrée qu\'on écrit devant.'
M = rac('{{m}}')
modele('O11a-plusieurs-carres', T11 % 1, 'Nombre divisible par plusieurs carrés.', '2-271',
       [calcul(rac(ev('c^2*m')), '{{c}}' + M, [(ev('c^2') + M, 'Carré sorti tel quel', CARRE), ('{{m}}' + rac('{{c}}'), 'Nombres échangés', 'Le nombre qui sort de la racine est celui dont on a reconnu le carré.')], [var('c', '4|6|8|9|10|12'), var('m', PETITS)],
               ['Le plus grand carré qui divise $%s$ est $%s$ : $%s=%s\\times{{m}}$.' % (ev('c^2*m'), ev('c^2'), ev('c^2*m'), ev('c^2')), '$%s=%s\\times%s={{c}}%s$.' % (rac(ev('c^2*m')), rac(ev('c^2')), M, M)], 'Cherche le plus grand carré qui divise le nombre sous la racine : $4$, $9$, $16$, $25$, $36$…', ['c^2*m <= 300'], REDUITE, S11)],
       [{'c': 6, 'm': 2}], delay=60)
modele('O11b-nombre-devant', T11 % 2, 'Nombre déjà placé devant la racine.', '2-271',
       [calcul('{{k}}' + rac(ev('c^2*m')), ev('k*c') + M, [(ev('k+c') + M, 'Nombres ajoutés', 'Le nombre qui sort de la racine multiplie celui qui est déjà devant.'), (ev('k*c^2') + M, 'Carré sorti tel quel', CARRE), ('{{c}}' + M, 'Premier nombre oublié', 'N\'oublie pas le nombre qui était déjà devant la racine.')], [var('k', '2..9'), var('c', '2..5'), var('m', PETITS)],
               ['$%s={{c}}%s$, car $%s=%s\\times{{m}}$.' % (rac(ev('c^2*m')), M, ev('c^2*m'), ev('c^2')), '${{k}}\\times{{c}}%s=%s%s$.' % (M, ev('k*c'), M)], 'Réduis d\'abord la racine carrée, puis multiplie par le nombre qui est devant.', ['k*c != k+c', 'c^2*m <= 150'], REDUITE, S11)],
       [{'k': 5, 'c': 2, 'm': 3}], delay=60)

# --- Objectif 12 : réduire une somme -------------------------------------------------------------------------------------------------------
T12 = 'Réduire une somme de racines carrées : cas %d'
H12 = 'Écris d\'abord chaque racine carrée avec le plus petit nombre possible sous la racine.'
SOUS = 'On n\'ajoute pas et on ne soustrait pas les nombres sous les racines : écris d\'abord les deux racines avec le même nombre.'
modele('O12a-racines-a-reduire', T12 % 1, 'Racines à écrire d\'abord plus simplement.', '2-271',
       [calcul('{{p}}%s%s%s' % (rac(ev('c^2*m')), s, rac(ev('d^2*m'))), ev(r) + M, [(ev('p*c^2%sd^2' % s) + M, 'Carrés sortis tels quels', CARRE), (ev('c%sd' % s) + M, 'Premier nombre oublié', 'N\'oublie pas le nombre qui était déjà devant la première racine.')], [var('p', '2..5'), var('c', '2..5'), var('d', '2..5'), var('m', '2|3|5')],
               ['${{p}}%s={{p}}\\times{{c}}%s=%s%s$.' % (rac(ev('c^2*m')), M, ev('p*c'), M), '$%s={{d}}%s$.' % (rac(ev('d^2*m')), M), '$%s%s%s{{d}}%s=%s%s$.' % (ev('p*c'), M, s, M, ev(r), M)], H12,
               ['c != d', 'c%sd > 1' % s, r + ' > 1'] + distinctes(r, 'p*c^2%sd^2' % s, 'c%sd' % s), REDUITE)
        for s, r in (('-', 'p*c-d'), ('+', 'p*c+d'))],
       [{'p': 3, 'c': 4, 'd': 2, 'm': 2}, {'p': 3, 'c': 2, 'd': 5, 'm': 2}], consigne='Réduis.', delay=75)

ENSEMBLE = 'Un nombre sans racine carrée ne se regroupe pas avec les racines carrées.'
modele('O12b-terme-sans-racine', T12 % 2, 'Un terme ne se regroupe pas.', '2-271',
       [calcul('{{a}}%s+{{k}}-{{b}}%s' % (M, M), '{{k}}+%s%s' % (ev('a-b'), M), [(ev('a-b+k') + M, 'Tout regroupé', ENSEMBLE), ('{{k}}+%s%s' % (ev('a+b'), M), 'Erreur de signe', 'Attention au signe devant la seconde racine carrée.')], [var('a', '4..9'), var('b', '2..7'), var('k', '2..9'), var('m', PETITS)],
               ['On regroupe les racines : ${{a}}%s-{{b}}%s=%s%s$.' % (M, M, ev('a-b'), M), 'Le résultat est ${{k}}+%s%s$.' % (ev('a-b'), M)], 'Quels termes contiennent la même racine carrée ?', ['a-b >= 2'], REDUITE),
        calcul('{{k}}+{{a}}%s-{{l}}+{{b}}%s' % (M, M), '%s+%s%s' % (ev('k-l'), ev('a+b'), M), [(ev('k-l+a+b') + M, 'Tout regroupé', ENSEMBLE), ('%s+%s%s' % (ev('k+l'), ev('a+b'), M), 'Erreur de signe', 'Attention au signe devant le second nombre sans racine carrée.')], [var('a', '2..6'), var('b', '2..6'), var('k', '4..9'), var('l', '2..7'), var('m', PETITS)],
               ['Les nombres : ${{k}}-{{l}}=%s$.' % ev('k-l'), 'Les racines : ${{a}}%s+{{b}}%s=%s%s$.' % (M, M, ev('a+b'), M), 'Le résultat est $%s+%s%s$.' % (ev('k-l'), ev('a+b'), M)], 'Regroupe d\'un côté les nombres, de l\'autre les racines carrées.', ['k > l'], REDUITE)],
       [{'a': 4, 'b': 2, 'k': 3, 'm': 5}, {'a': 4, 'b': 2, 'k': 7, 'l': 3, 'm': 5}], consigne='Réduis.', delay=60)

# Forme par défaut aux objectifs 10 et 13 : `exactReduced` accepterait l'énoncé recopié.
# --- Objectif 13 : développer -----------------------------------------------------------------------------------------------------------------
T13 = 'Développer une expression avec des racines carrées : cas %d'
DEV = 'Développe et réduis.'
PAREIL = 'Une racine carrée multipliée par elle-même donne le nombre sous la racine.'
modele('O13a-simple', T13 % 1, 'Une racine carrée en facteur.', '2-271',
       [calcul('%s\\left({{a}}+%s\\right)' % (M, M), '{{m}}+{{a}}' + M, [(ev('a+1') + M, 'Second produit mal calculé', PAREIL), ('{{a}}%s+%s' % (M, ev('m^2')), 'Carré au lieu du nombre', PAREIL)], [var('a', '2..9'), var('m', PETITS)],
               ['$%s\\times{{a}}={{a}}%s$ et $%s\\times%s={{m}}$.' % (M, M, M, M), 'Le résultat est ${{m}}+{{a}}%s$.' % M], 'Multiplie chaque terme entre parenthèses par la racine carrée.', None),
        calcul('{{k}}%s\\left({{a}}-%s\\right)' % (M, M), '%s%s-%s' % (ev('k*a'), M, ev('k*m')), [('%s%s-{{m}}' % (ev('k*a'), M), 'Nombre oublié', 'Le nombre devant la racine multiplie aussi le second terme.'), ('%s%s+%s' % (ev('k*a'), M, ev('k*m')), 'Erreur de signe', 'Attention au signe du second terme.')], [var('k', '2..5'), var('a', '2..7'), var('m', PETITS)],
               ['${{k}}%s\\times{{a}}=%s%s$ et ${{k}}%s\\times%s=%s$.' % (M, ev('k*a'), M, M, M, ev('k*m')), 'Le résultat est $%s%s-%s$.' % (ev('k*a'), M, ev('k*m'))], 'Multiplie chaque terme entre parenthèses par le nombre et la racine carrée.', None)],
       [{'a': 2, 'm': 3}, {'k': 2, 'a': 5, 'm': 3}], consigne=DEV, delay=60)

DOUBLE = 'Le carré d\'une somme ou d\'une différence contient aussi le double produit.'
modele('O13b-carre', T13 % 2, 'Carré d\'une somme ou d\'une différence.', '2-271',
       [calcul('\\left({{a}}%s%s\\right)^2' % (s, R), '%s%s%s%s' % (ev('a^2+b'), s, ev('2*a'), R), [(ev('a^2+b'), 'Double produit oublié', DOUBLE), ('%s%s{{a}}%s' % (ev('a^2+b'), s, R), 'Double produit sans le double', 'Le produit des deux termes apparaît deux fois.'), ('%s%s%s%s' % (ev('a^2%sb' % autre), s2, ev('2*a'), R), 'Erreur de signe', m)], [var('a', '2..7'), var('b', SANS_CARRE)],
               ['Les carrés : ${{a}}^2=%s$ et $\\left(%s\\right)^2={{b}}$. Le double produit : $2\\times{{a}}\\times%s=%s%s$.' % (ev('a^2'), R, R, ev('2*a'), R), '$%s+{{b}}=%s$, donc le résultat est $%s%s%s%s$.' % (ev('a^2'), ev('a^2+b'), ev('a^2+b'), s, ev('2*a'), R)], 'Quelle identité remarquable reconnais-tu ? N\'oublie pas le double produit.', None)
        for s, s2, autre, m in [('-', '-', '-', 'Le carré du second terme est positif : on l\'ajoute.'), ('+', '-', '+', 'Tous les termes sont positifs : le double produit s\'ajoute.')]]
       + [calcul('\\left({{a}}-{{k}}%s\\right)^2' % R, '%s-%s%s' % (ev('a^2+k^2*b'), ev('2*a*k'), R), [(ev('a^2+k^2*b'), 'Double produit oublié', DOUBLE), ('%s-%s%s' % (ev('a^2+k*b'), ev('2*a*k'), R), 'Nombre non élevé au carré', NOMBRE)], [var('a', '2..5'), var('k', '2|3'), var('b', PETITS)],
                 ['Les carrés : ${{a}}^2=%s$ et $\\left({{k}}%s\\right)^2=%s$. Le double produit : $2\\times{{a}}\\times{{k}}%s=%s%s$.' % (ev('a^2'), R, ev('k^2*b'), R, ev('2*a*k'), R), '$%s+%s=%s$, donc le résultat est $%s-%s%s$.' % (ev('a^2'), ev('k^2*b'), ev('a^2+k^2*b'), ev('a^2+k^2*b'), ev('2*a*k'), R)], 'Quelle identité remarquable reconnais-tu ? N\'oublie pas le double produit.', None)],
       [{'a': 3, 'b': 5}, {'a': 3, 'b': 5}, {'a': 3, 'k': 2, 'b': 5}], consigne=DEV, delay=75)

modele('O13c-deux-parentheses', T13 % 3, 'Produit de deux parenthèses.', '2-271',
       [calcul('\\left({{a}}+%s\\right)\\left({{c}}-%s\\right)' % (R, R), '%s%s%s' % (ev('a*c-b'), ev('c-a', '+'), R), [('%s%s%s' % (ev('a*c+b'), ev('c-a', '+'), R), 'Erreur de signe', 'Le dernier produit est celui de deux racines carrées, dont une est précédée d\'un signe moins.'), (ev('a*c-b'), 'Produits croisés oubliés', 'Il y a quatre produits à calculer : chaque terme de la première parenthèse avec chaque terme de la seconde.')], [var('a', '1..6'), var('c', '1..6'), var('b', SANS_CARRE)],
               ['Les quatre produits : ${{a}}\\times{{c}}=%s$, $-{{a}}%s$, ${{c}}%s$ et $-{{b}}$.' % (ev('a*c'), R, R), '$%s-{{b}}=%s$, donc le résultat est $%s%s%s$.' % (ev('a*c'), ev('a*c-b'), ev('a*c-b'), ev('c-a', '+'), R)], 'Multiplie chaque terme de la première parenthèse par chaque terme de la seconde.', ['abs(c-a) >= 2', 'a >= 2', 'a*c-b != 0']),
        calcul('\\left(%s-{{a}}\\right)\\left(%s+{{a}}\\right)' % (R, R), ev('b-a^2'), [(ev('b^2-a^2'), 'Racine élevée deux fois au carré', 'Le carré d\'une racine carrée est le nombre sous la racine.'), (ev('b+a^2'), 'Erreur de signe', 'C\'est une différence de deux carrés : on soustrait le second.'), (ev('a^2-b'), 'Différence à l\'envers', 'Regarde quel terme est suivi du signe moins.')], [var('a', '2..6'), var('b', SANS_CARRE)],
               ['C\'est une différence de deux carrés : $\\left(%s\\right)^2-{{a}}^2$.' % R, '${{b}}-%s=%s$.' % (ev('a^2'), ev('b-a^2'))], 'Quelle identité remarquable reconnais-tu ?', None)],
       [{'a': 2, 'c': 4, 'b': 3}, {'a': 2, 'b': 7}], consigne=DEV, delay=75)

# --- Objectif 14 : sans racine carrée au dénominateur --------------------------------------------------------------------------------------------
T14 = 'Écrire un quotient sans racine carrée au dénominateur : cas %d'
S14 = 'Écris ce nombre sans racine carrée au dénominateur, le plus simplement possible.\n\n'
H14 = 'Multiplie le numérateur et le dénominateur par la racine carrée du dénominateur.'
BAS = 'Tu as multiplié le numérateur : le dénominateur change aussi.'
modele('O14a-avec-simplification', T14 % 1, 'Quotient à simplifier.', '2-271',
       [calcul(frac('{{a}}', M, True), '{{k}}' + M, [('{{a}}' + M, 'Dénominateur oublié', BAS), (frac(M, '{{k}}'), 'Quotient à l\'envers', 'Le nombre obtenu en simplifiant reste au numérateur.')], [var('k', '2..7'), var('m', PETITS), var('a', 'eval:k*m')],
               ['$\\dfrac{ {{a}} }{ %s }=\\dfrac{ {{a}}%s }{ {{m}} }$.' % (M, M), 'On simplifie par ${{m}}$ : le résultat est ${{k}}%s$.' % M], H14 + ' Simplifie ensuite.', None, SANS_RACINE),
        calcul(frac('{{a}}', M, True), frac('{{p}}' + M, '{{q}}'), [('{{a}}' + M, 'Dénominateur oublié', BAS), (frac(M, '{{q}}'), 'Numérateur oublié', 'Le nombre du numérateur ne disparaît pas en entier quand on simplifie.')], [var('m', '6|10|14|15'), var('d', '2|3|5'), var('p', '2..7'), var('a', 'eval:p*d'), var('q', 'eval:m/d')],
               ['$\\dfrac{ {{a}} }{ %s }=\\dfrac{ {{a}}%s }{ {{m}} }$.' % (M, M), 'On simplifie par ${{d}}$ : le résultat est $\\dfrac{ {{p}}%s }{ {{q}} }$.' % M], H14 + ' Simplifie ensuite.', ['mod(m,d) == 0', 'gcd(p,q) == 1'], SANS_RACINE)],
       [{'k': 2, 'm': 3}, {'m': 6, 'd': 2, 'p': 5}], delay=60)
modele('O14b-nombre-au-denominateur', T14 % 2, 'Nombre devant la racine carrée du dénominateur.', '2-271',
       [calcul(frac('{{a}}', '{{c}}' + M, True), frac('{{a}}' + M, ev('c*m')), [(frac('{{a}}' + M, '{{c}}'), 'Dénominateur incomplet', BAS), (frac('{{a}}' + M, '{{m}}'), 'Nombre du dénominateur oublié', 'Le nombre devant la racine reste au dénominateur.'), (frac('{{a}}' + M, ev('c*m^2')), 'Racine élevée deux fois au carré', PAREIL)], [var('a', '2..9'), var('c', '2..5'), var('m', PETITS)],
               ['On multiplie le numérateur et le dénominateur par $%s$.' % M, 'Au dénominateur : ${{c}}%s\\times%s={{c}}\\times{{m}}=%s$.' % (M, M, ev('c*m')), 'Le résultat est $\\dfrac{ {{a}}%s }{ %s }$.' % (M, ev('c*m'))], H14, ['gcd(a,c*m) == 1', 'c != m'], SANS_RACINE),
        calcul(frac(rac('{{p}}'), '{{c}}' + M, True), frac(rac(ev('p*m')), ev('c*m')), [(frac(rac(ev('p*m')), '{{c}}'), 'Dénominateur incomplet', BAS), (frac(rac(ev('p*m')), '{{m}}'), 'Nombre du dénominateur oublié', 'Le nombre devant la racine reste au dénominateur.'), (frac(rac(ev('p+m')), ev('c*m')), 'Nombres ajoutés', 'Pour un produit de racines carrées, on multiplie les nombres sous les racines.')], [var('p', '2|3|5|7'), var('c', '2..5'), var('m', '2|3|5|7')],
               ['On multiplie le numérateur et le dénominateur par $%s$.' % M, 'Au numérateur : $%s\\times%s=%s$. Au dénominateur : ${{c}}\\times{{m}}=%s$.' % (rac('{{p}}'), M, rac(ev('p*m')), ev('c*m')), 'Le résultat est $\\dfrac{ %s }{ %s }$.' % (rac(ev('p*m')), ev('c*m'))], H14, ['p != m', 'c != m'], SANS_RACINE)],
       [{'a': 5, 'c': 2, 'm': 3}, {'p': 2, 'c': 3, 'm': 5}], delay=60)
