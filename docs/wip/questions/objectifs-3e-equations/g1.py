"""Groupe « Équations du premier degré » (objectifs 2 et 3) : 5 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-equations/g1.py scripts/questions/3e-objectifs-equations-premier-degre
"""
import sys

from commun import AXB, CXD, RESOUS, case, distinctes, err, ev, groupe, var, variation

modele = groupe(sys.argv[1], AXB)
SIGNE = ('Signe du nombre déplacé', 'Le nombre qui change de membre doit changer de signe : on fait la même opération des deux côtés.')
SIGNEX = ('Signe du terme en x', 'Le terme en $x$ qui change de membre doit changer de signe : on fait la même opération des deux côtés.')
DIVISE = ('Division oubliée', 'Il reste à diviser par le nombre qui multiplie $x$')
NEG = ('Signe devant x oublié', 'Le nombre qui multiplie $x$ est négatif : il faut diviser par ce nombre, avec son signe.')
REGROUPE = 'On regroupe les termes en $x$ à gauche et les nombres à droite.'
DISTRIB = ('Parenthèse mal développée', 'Le nombre placé devant la parenthèse multiplie les deux termes de la parenthèse.')


def equation(formule, haut, bas, erreurs, variables, etapes, hint, conditions, entiere):
    """`haut`/`bas` : la solution ; `erreurs` : (expression, (nom, message)). Solution entière ou fraction irréductible."""
    x = '(%s)/(%s)' % (haut, bas)
    fin = ['On divise les deux membres par $%s$' % ev(bas), '$x=\\dfrac{ %s }{ %s }=%s$' % (ev(haut), ev(bas), ev(x)) if entiere else '$x=%s$' % ev(x)]
    return variation('$$%s$$\n\n$x=?$' % formule, variables, [case(ev(x), [err(ev(e), *m) for e, m in erreurs], acceptDecimal=True)], etapes + fin, hint,
                     distinctes(x, *(e for e, _ in erreurs)) + ([] if entiere else ['gcd(abs(%s),abs(%s)) == 1' % (haut, bas)]) + conditions)


# --- Objectif 2 --------------------------------------------------------------------------------------------------
T2 = 'Résoudre une équation du type ax + b = c : cas %d (3e)'
H2 = 'Isole d\'abord le terme en $x$, puis divise par le nombre qui multiplie $x$'


def deux(entiere, nul=()):
    vs = [var('a', '2..9'), var('b', '1..12;±')]
    vs += [var('k', '2..9;±'), var('c', 'eval:a*k+b')] if entiere else [var('c', '1..20;±')]
    return equation('{{a}}x{{b;+}}={{c}}', 'c-b', 'a', [('(c+b)/a', SIGNE), ('c-b', DIVISE)], vs, ['On regroupe les nombres à droite : ${{a}}x={{c}}%s$' % ev('-b', '+'), '${{a}}x=%s$' % ev('c-b')], H2, ['c != 0', 'c != b'], entiere)


modele('O2a-ax-plus-b', T2 % 1, 'Nombre positif devant x ; solution entière ou en fraction.', None, [deux(True), deux(False)],
       [{'a': 3, 'b': -5, 'k': 4}, {'a': 3, 'b': -5, 'c': 11 - 9}], consigne=RESOUS, delay=45)


def moins(entiere):
    vs = [var('a', '2..9'), var('b', '1..12;±')]
    vs += [var('k', '2..9;±'), var('c', 'eval:b-a*k')] if entiere else [var('c', '1..20;±')]
    return equation('{{b}}-{{a}}x={{c}}', 'c-b', '-a', [('(c-b)/a', NEG), ('(c+b)/(-a)', SIGNE), ('c-b', DIVISE)], vs, ['On regroupe les nombres à droite : $-{{a}}x={{c}}%s$' % ev('-b', '+'), '$-{{a}}x=%s$' % ev('c-b')],
                    'Isole le terme en $x$ en gardant le signe « moins » qui est devant, puis divise.', ['c != 0', 'c != b'], entiere)


modele('O2b-b-moins-ax', T2 % 2, 'Un signe moins devant x ; solution entière ou en fraction.', None, [moins(True), moins(False)],
       [{'a': 2, 'b': 7, 'k': -4}, {'a': 3, 'b': 7, 'c': 12}], consigne=RESOUS, delay=45)

# --- Objectif 3 --------------------------------------------------------------------------------------------------
T3 = 'Résoudre une équation du type ax + b = cx + d : cas %d (3e)'
H3 = 'Regroupe les termes en $x$ dans un membre et les nombres dans l\'autre.'


def trois(entiere):
    vs = [var('a', '4..9'), var('c', '2..7'), var('b', '1..12;±')]
    vs += [var('k', '2..9;±'), var('d', 'eval:(a-c)*k+b')] if entiere else [var('d', '1..12;±')]
    return equation('{{a}}x{{b;+}}={{c}}x{{d;+}}', 'd-b', 'a-c', [('(d-b)/(a+c)', SIGNEX), ('(d+b)/(a-c)', SIGNE), ('d-b', DIVISE)], vs,
                    [REGROUPE, '${{a}}x-{{c}}x={{d}}%s$' % ev('-b', '+'), '$%sx=%s$' % (ev('a-c'), ev('d-b'))], H3, ['a-c >= 2', 'd != 0', 'd != b'], entiere)


modele('O3a-x-des-deux-cotes', T3 % 1, 'Nombres positifs devant x dans les deux membres.', None, [trois(True), trois(False)],
       [{'a': 5, 'c': 3, 'b': 2, 'k': -5}, {'a': 7, 'c': 4, 'b': 2, 'd': -5}], noeud=CXD, consigne=RESOUS, delay=60)


def contraires(entiere):
    vs = [var('a', '2..7'), var('c', '2..6'), var('b', '1..12;±')]
    vs += [var('k', '1..6;±'), var('d', 'eval:(a+c)*k+b')] if entiere else [var('d', '1..12;±')]
    return equation('{{a}}x{{b;+}}={{d}}-{{c}}x', 'd-b', 'a+c', [('(d-b)/(a-c)', SIGNEX), ('(d+b)/(a+c)', SIGNE), ('d-b', DIVISE)], vs,
                    [REGROUPE, '${{a}}x+{{c}}x={{d}}%s$' % ev('-b', '+'), '$%sx=%s$' % (ev('a+c'), ev('d-b'))], H3, ['a != c', 'd != 0', 'd != b'], entiere)


modele('O3b-signes-contraires', T3 % 2, 'Un nombre positif et un nombre négatif devant x.', None, [contraires(True), contraires(False)],
       [{'a': 2, 'c': 4, 'b': -3, 'k': 2}, {'a': 2, 'c': 5, 'b': -3, 'd': 8}], noeud=CXD, consigne=RESOUS, delay=60)


def parentheses(seul):
    """`seul` : x sans nombre devant, à droite ; sinon cx."""
    c, cx = ('1', 'x') if seul else ('c', '{{c}}x')
    vs = [var('a', '3..6'), var('b', '1..6;±')] + ([] if seul else [var('c', '2..8')]) + [var('k', '2..8;±'), var('d', 'eval:(a-%s)*k+a*b' % c)]
    return equation('{{a}}(x{{b;+}})=%s{{d;+}}' % cx, 'd-a*b', 'a-' + c, [('(d-b)/(a-%s)' % c, DISTRIB), ('(d+a*b)/(a-%s)' % c, SIGNE), ('d-a*b', DIVISE)], vs,
                    ['On développe : ${{a}}x%s=%s{{d;+}}$' % (ev('a*b', '+'), cx), REGROUPE, '${{a}}x-%s={{d}}%s$' % (cx, ev('-a*b', '+')), '$%sx=%s$' % (ev('a-' + c), ev('d-a*b'))],
                    'Développe d\'abord la parenthèse, puis regroupe les termes en $x$ dans un membre.', ['d != 0', 'abs(d) <= 30'] + ([] if seul else ['abs(a-c) >= 2']), True)


modele('O3c-parentheses', T3 % 3, 'Une parenthèse à développer d\'abord.', None, [parentheses(True), parentheses(False)],
       [{'a': 3, 'b': -2, 'k': 5}, {'a': 5, 'b': 2, 'c': 3, 'k': -4}], noeud=CXD, consigne=RESOUS, delay=90)
