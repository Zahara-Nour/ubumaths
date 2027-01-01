"""Groupe « Équations produit nul » (objectif 5) : 2 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-equations/g2.py scripts/questions/3e-objectifs-equations-produit-nul
"""
import sys

from commun import PRODUIT, RESOUS, ensemble, ev, groupe, solutions, var

modele = groupe(sys.argv[1], PRODUIT)
P = '3-015'
T5 = 'Résoudre une équation en factorisant avec une identité remarquable : cas %d (3e)'
S = '\n\n$S=?$'
H5 = 'Reconnais une identité remarquable, puis factorise pour obtenir un produit nul.'
b2, a2 = ev('b^2'), ev('a^2')


def difference(formule, produit, facteurs):
    return solutions('$$%s=0$$' % formule + S, [var('a', '2..9'), var('b', '1..10')], ensemble(ev('-b/a'), ev('b/a')),
                     [(ensemble(ev('b/a')), 'Une seule solution', 'Le produit a deux facteurs : chacun donne une solution.'),
                      (ensemble(ev('-a/b'), ev('a/b')), 'Quotient renversé', 'La division est faite à l\'envers : remplace $x$ par ta valeur pour vérifier.'),
                      (ensemble(ev('-b^2/a^2'), ev('b^2/a^2')), 'Racine carrée oubliée', 'Cherche de quels nombres ces deux termes sont les carrés avant de factoriser.')],
                     ['On reconnaît une différence de deux carrés.', '$%s=0$' % produit, '$%s=0$ ou $%s=0$' % facteurs, '$S=%s$' % ensemble(ev('-b/a'), ev('b/a'))], H5, ['gcd(a,b) == 1'])


modele('O5a-difference-de-carres', T5 % 1, 'Différence de deux carrés, deux solutions opposées.', P,
       [difference('%sx^2-%s' % (a2, b2), '({{a}}x-{{b}})({{a}}x+{{b}})', ('{{a}}x-{{b}}', '{{a}}x+{{b}}')),
        difference('%s-%sx^2' % (b2, a2), '({{b}}-{{a}}x)({{b}}+{{a}}x)', ('{{b}}-{{a}}x', '{{b}}+{{a}}x'))],
       [{'a': 3, 'b': 5}, {'a': 4, 'b': 7}], consigne=RESOUS, delay=75)


def carre(signe):
    k, oppose, autre = ('{{k}}', '-{{k}}', '+') if signe == '-' else ('-{{k}}', '{{k}}', '-')
    return solutions('$$x^2%s%sx+%s=0$$' % (signe, ev('2*k'), ev('k^2')) + S, [var('k', '2..12')], ensemble(k),
                     [(ensemble(oppose), 'Erreur de signe', 'Remplace $x$ par ta valeur : la parenthèse doit être nulle.'),
                      (ensemble('-{{k}}', '{{k}}'), 'Deux solutions opposées', 'Ce n\'est pas une différence de deux carrés : les deux facteurs sont les mêmes.'),
                      (ensemble('0', ev('2*k' if signe == '-' else '-2*k')), 'Dernier terme oublié', 'Tu as factorisé sans le dernier terme : il fait partie de l\'identité remarquable.')],
                     ['On reconnaît le carré d\'une %s.' % ('différence' if signe == '-' else 'somme'), '$(x%s{{k}})^2=0$' % signe, 'Un carré est nul seulement si le nombre est nul : $x%s{{k}}=0$' % signe, '$S=%s$' % ensemble(k)], H5)


modele('O5b-carre-parfait', T5 % 2, 'Carré d\'une différence ou d\'une somme, une seule solution.', P, [carre('-'), carre('+')], [{'k': 5}, {'k': 3}], consigne=RESOUS, delay=75)
