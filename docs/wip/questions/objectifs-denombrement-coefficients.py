"""Écrit les modèles neufs des objectifs 12 à 15 (coefficients binomiaux), Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-denombrement-progress.md.

Usage : python3 docs/wip/questions/objectifs-denombrement-coefficients.py scripts/questions/tspe-objectifs-denombrement-coefficients
"""
import sys

from objectifs_denombrement_commun import COMB, PRINCIPES, E, M, case, groupe

modele = groupe(sys.argv[1])
COEF, PASCAL, PARTIES = COMB + 'coefficients binomiaux', COMB + 'triangle de Pascal', PRINCIPES + "parties d'un ensemble"
LIBRE = {'requiredForm': {'pattern': 'u'}}


def b(n, k):
    return '\\dbinom{ %s }{ %s }' % (n, k)


# --- Objectif 12 ------------------------------------------------------------------------------
M_DIV = "Il manque la division par la factorielle du nombre du bas : tu as compté l'ordre."
M_D3 = "Au dénominateur, il faut la factorielle du nombre du bas, pas ce nombre."
M_PR = "Tu as multiplié les deux nombres : un coefficient binomial compte des parties."
H12 = 'Écris au numérateur un produit de facteurs qui diminuent de $1$, et au dénominateur une factorielle.'
modele('O12a-calculer-un-coefficient', 'Calculer un coefficient binomial : cas 1', 'Nombre du bas égal à 2 ou 3.', COEF, 'TSPE-313',
       [M('$$%s=?$$' % b('{{n}}', 2), 'n=7..20', [case('{{eval:binom(n,2)}}', E('{{eval:n*(n-1)}}', 'Division oubliée', M_DIV), E('{{eval:2*n}}', 'Produit', M_PR))],
          ['$%s=\\dfrac{ {{n}}\\times{{eval:n-1}} }{2!}=\\dfrac{ {{eval:n*(n-1)}} }{2}={{eval:binom(n,2)}}$' % b('{{n}}', 2)], H12, 'n=9', ['36']),
        M('$$%s=?$$' % b('{{n}}', 3), 'n=6..12',
          [case('{{eval:binom(n,3)}}', E('{{eval:n*(n-1)*(n-2)}}', 'Division oubliée', M_DIV), E('{{eval:n*(n-1)*(n-2)/3}}', 'Division par 3', M_D3),
                E('{{eval:3*n}}', 'Produit', M_PR))],
          ['$%s=\\dfrac{ {{n}}\\times{{eval:n-1}}\\times{{eval:n-2}} }{3!}=\\dfrac{ {{eval:n*(n-1)*(n-2)}} }{6}={{eval:binom(n,3)}}$' % b('{{n}}', 3)],
          H12, 'n=7', ['35'])], consigne='Calcule.')
M_0 = "Il y a une partie sans aucun élément : l'ensemble vide."
M_0N = "C'est le nombre de parties à un seul élément : ici, on n'en prend aucun."
M_N1 = "Prendre tous les éléments sauf un, c'est choisir celui qu'on laisse."
M_NN = "Il y a une seule façon de prendre tous les éléments."
M_1 = "Il y a autant de parties à un élément que d'éléments."
modele('O12b-calculer-un-coefficient', 'Calculer un coefficient binomial : cas 2', 'Grand nombre du haut, nombre du bas très petit ou très proche.', COEF, 'TSPE-314',
       [M('$$%s=?$$\n\n$$%s=?$$\n\n$$%s=?$$\n\n$$%s=?$$' % (b('{{n}}', 0), b('{{n}}', 1), b('{{n}}', '{{eval:n-1}}'), b('{{n}}', '{{n}}')), 'n=60..300',
          [case(1, E(0, 'Zéro', M_0), E('{{n}}', 'Un élément', M_0N)), case('{{n}}', E(1, 'Une seule', M_1)),
           case('{{n}}', E('{{eval:n-1}}', 'Nombre du bas recopié', M_N1), E(1, 'Une seule', M_N1)), case(1, E('{{n}}', 'Nombre du haut', M_NN), E(0, 'Zéro', M_NN))],
          ["$%s=1$ : la seule partie sans élément est l'ensemble vide. $%s=1$ : la seule partie qui a tous les éléments est l'ensemble entier." % (
              b('{{n}}', 0), b('{{n}}', '{{n}}')),
           '$%s={{n}}$ : on choisit un élément. $%s={{n}}$ : on choisit celui qu\'on laisse.' % (b('{{n}}', 1), b('{{n}}', '{{eval:n-1}}'))],
          'Pense à des parties d\'un ensemble : combien y a-t-il de façons de prendre ce nombre d\'éléments ?', 'n=100', ['1', '100', '100', '1'])],
       consigne='Calcule.', delay=90)
M_FN = "Il manque la division par deux : chaque paire est comptée deux fois."
M_N2 = "Un facteur manque au numérateur : il y en a deux, qui diminuent de un."
M_PL = "Le second facteur est plus petit que le premier, pas plus grand."
M_AJ = "Il reste à ajouter le premier coefficient."
ENL = 'Soit $n$ un entier supérieur ou égal à $2$. En fonction de $n$, $%s$ est égal à $?$ (sans factorielle).'
modele('O12c-calculer-un-coefficient', 'Calculer un coefficient binomial : cas 3', 'Résultat écrit en fonction de n.', COEF, 'TSPE-314',
       [M(ENL % '\\dbinom{n}{2}', '', [case('\\frac{n(n-1)}{2}', E('n(n-1)', 'Division oubliée', M_FN), E('\\frac{n}{2}', 'Un facteur oublié', M_N2),
                                           E('\\frac{n(n+1)}{2}', 'Mauvais facteur', M_PL), **LIBRE)],
          ['$\\dbinom{n}{2}=\\dfrac{n!}{2!\\,(n-2)!}=\\dfrac{n(n-1)}{2}$'], H12, '', ['\\frac{n(n-1)}{2}'],
          autres=[('développée', ['\\frac{n^2-n}{2}'], 'correct')]),
        M(ENL % '\\dbinom{n}{n-2}', '', [case('\\frac{n(n-1)}{2}', E('n(n-1)', 'Division oubliée', M_FN), E('\\frac{n}{2}', 'Un facteur oublié', M_N2),
                                             E('\\frac{n(n+1)}{2}', 'Mauvais facteur', M_PL), **LIBRE)],
          ['Par symétrie, $\\dbinom{n}{n-2}=\\dbinom{n}{2}$.', '$\\dbinom{n}{2}=\\dfrac{n(n-1)}{2}$'], 'Prendre tous les éléments sauf deux, c\'est choisir quoi ?', '',
          ['\\frac{n(n-1)}{2}']),
        M(ENL % '\\dbinom{n}{1}+\\dbinom{n}{2}', '', [case('\\frac{n(n+1)}{2}', E('\\frac{n(n-1)}{2}', 'Premier terme oublié', M_AJ),
                                                         E('n+n(n-1)', 'Division oubliée', M_FN), **LIBRE)],
          ['$\\dbinom{n}{1}=n$ et $\\dbinom{n}{2}=\\dfrac{n(n-1)}{2}$.', 'La somme est $\\dfrac{2n+n(n-1)}{2}=\\dfrac{n(n+1)}{2}$.'],
          'Calcule chaque coefficient en fonction de $n$, puis mets au même dénominateur.', '', ['\\frac{n(n+1)}{2}'],
          autres=[('non réduite', ['n+\\frac{n(n-1)}{2}'], 'correct')])], level=3, delay=90)

# --- Objectif 13 ------------------------------------------------------------------------------
M_ID = "C'est le même coefficient : on te demande un autre nombre."
M_HAUT = "Ce coefficient vaut un : il n'est pas égal au premier."
modele('O13-symetrie', 'Trouver un coefficient binomial égal à un autre', 'Compléter le nombre du bas.', COEF, 'TSPE-315',
       [M('Complète par un autre nombre que ${{k}}$.\n\n$$%s=%s$$' % (b('{{n}}', '{{k}}'), b('{{n}}', '?')), 'n=12..40 k=2..15',
          [case('{{eval:n-k}}', E('{{k}}', 'Même nombre', M_ID), E('{{n}}', 'Nombre du haut', M_HAUT))],
          ['Choisir les ${{k}}$ éléments que l\'on prend, c\'est choisir les ${{eval:n-k}}$ éléments que l\'on laisse.',
           '${{n}}-{{k}}={{eval:n-k}}$, donc $%s=%s$.' % (b('{{n}}', '{{k}}'), b('{{n}}', '{{eval:n-k}}'))],
          'Quand on prend ${{k}}$ éléments parmi ${{n}}$, combien en laisse-t-on ?', 'n=20 k=7', ['13'], ['2*k != n', 'k < n-1'])], delay=45)

# --- Objectif 14 ------------------------------------------------------------------------------
M_LIG = "Tu as recopié un nombre de la ligne donnée : il faut passer à la ligne suivante."
M_MUL = "On additionne les deux nombres placés au-dessus, on ne les multiplie pas."
LIGNE = ' ; '.join(['$1$', '${{n}}$', '${{eval:binom(n,2)}}$', '${{eval:binom(n,3)}}$'])
H14 = 'Chaque nombre du triangle est la somme de deux nombres de la ligne précédente.'


def ligne(variables, vals, justes, fin, colonnes):
    cases = []
    for k in colonnes:
        cases.append(case('{{eval:binom(n+1,%d)}}' % k, E('{{eval:binom(n,%d)}}' % k, 'Ligne recopiée', M_LIG),
                          E('{{eval:binom(n,%d)*binom(n,%d)}}' % (k, k - 1), 'Produit', M_MUL)))
    return M('Voici la ligne $n={{n}}$ du triangle de Pascal :\n\n' + LIGNE + fin + '\n\nComplète des coefficients de la ligne suivante.\n\n'
             + '\n\n'.join('$$%s=?$$' % b('{{eval:n+1}}', k) for k in colonnes), variables, cases,
             ['Relation de Pascal : on additionne le nombre juste au-dessus et celui qui le précède.']
             + ['$%s={{eval:binom(n,%d)}}+{{eval:binom(n,%d)}}={{eval:binom(n+1,%d)}}$' % (b('{{eval:n+1}}', k), k - 1, k, k) for k in colonnes],
             H14, vals, justes)


modele('O14a-triangle-de-pascal', 'Compléter le triangle de Pascal : cas 1', 'D\'une ligne à la suivante.', PASCAL, 'TSPE-547',
       [ligne('n=5|5', 'n=5', ['15', '20', '15'], ' ; $5$ ; $1$', (2, 3, 4)), ligne('n=6|6', 'n=6', ['21', '35', '35'], ' ; $15$ ; $6$ ; $1$', (2, 3, 4)),
        ligne('n=7|7', 'n=7', ['28', '56', '70'], ' ; $35$ ; $21$ ; $7$ ; $1$', (2, 3, 4)),
        ligne('n=8|8', 'n=8', ['36', '84', '126'], ' ; $70$ ; $56$ ; $28$ ; $8$ ; $1$', (2, 3, 4))], delay=90)
M_PLUS = "Tu as additionné : le nombre donné sur la ligne du dessous est déjà la somme."
M_REC = "Tu as recopié un des nombres donnés : celui que tu cherches est ce qu'il faut ajouter à l'autre."


def manque(donne, cherche):
    d, c = 'binom(n,%s)' % donne, 'binom(n,%s)' % cherche
    return M('On donne $%s={{eval:binom(n+1,k+1)}}$ et $%s={{eval:%s}}$.\n\n$$%s=?$$' % (
        b('{{eval:n+1}}', '{{eval:k+1}}'), b('{{n}}', '{{eval:%s}}' % donne), d, b('{{n}}', '{{eval:%s}}' % cherche)), 'n=7..14 k=2..4',
        [case('{{eval:%s}}' % c, E('{{eval:binom(n+1,k+1)+%s}}' % d, 'Addition', M_PLUS), E('{{eval:%s}}' % d, 'Nombre recopié', M_REC))],
        ['Relation de Pascal : $%s+%s=%s$.' % (b('{{n}}', '{{k}}'), b('{{n}}', '{{eval:k+1}}'), b('{{eval:n+1}}', '{{eval:k+1}}')),
         'On soustrait : ${{eval:binom(n+1,k+1)}}-{{eval:%s}}={{eval:%s}}$.' % (d, c)],
        'Écris la relation de Pascal qui relie ces trois coefficients.', 'n=9 k=3', ['126' if cherche == 'k+1' else '84'], ['n != 2*k+1'])


modele('O14b-triangle-de-pascal', 'Compléter le triangle de Pascal : cas 2', 'Un nombre manque sur la ligne du dessus.', PASCAL, 'TSPE-316',
       [manque('k', 'k+1'), manque('k+1', 'k')], level=2, delay=90)
UN = {'validationRules': [{'type': 'ensemble', 'ensemble': '\\{ {{eval:k+1}} ; {{eval:n-k}} \\}'}], 'rulesSuffice': True}
modele('O14c-triangle-de-pascal', 'Compléter le triangle de Pascal : cas 3', 'Somme de deux coefficients voisins.', PASCAL, 'TSPE-316',
       [M('$$%s+%s=%s$$' % (b('{{n}}', '{{k}}'), b('{{n}}', '{{eval:k+1}}'), b('?', '?')), 'n=9..30 k=2..7',
          [case('{{eval:n+1}}', E('{{n}}', 'Même ligne', "La somme de deux voisins se lit sur la ligne suivante."),
                E('{{eval:2*n}}', 'Nombres du haut ajoutés', "Les nombres du haut ne s'additionnent pas : on passe à la ligne suivante.")),
           case('{{eval:k+1}}', **UN)],
          ['Relation de Pascal : deux coefficients voisins d\'une ligne ont pour somme le coefficient de la ligne suivante placé sous celui de droite.',
           '$%s+%s=%s$' % (b('{{n}}', '{{k}}'), b('{{n}}', '{{eval:k+1}}'), b('{{eval:n+1}}', '{{eval:k+1}}'))],
          'Dans le triangle de Pascal, où se lit la somme de deux nombres voisins ?', 'n=10 k=3', ['11', '4'], ['2*k != n-1', '2*k != n'],
          autres=[('symétrique', ['11', '7'], 'correct'), ('colonne de gauche', ['11', '3'], 'incorrect'), ('nombres du bas ajoutés', ['11', '8'], 'incorrect')])],
       consigne='Complète.', level=2)

# --- Objectif 15 ------------------------------------------------------------------------------
M_EXP = "Le nombre du haut est l'exposant : à chaque élément, on a deux possibilités, dedans ou dehors."
M_VID = "Regarde le premier et le dernier terme : aucun ne manque dans cette somme."
M_TTE = "C'est la somme complète : il manque ici un ou plusieurs termes."
M_TRP = "Compte bien les termes qui manquent, et combien vaut chacun."
H15 = "Que compte cette somme, pour un ensemble à ${{n}}$ éléments ?"
SOM = '$$\\sum_{k=%s}^{ %s }\\dbinom{ {{n}} }{k}=?$$'
E15 = [E('{{eval:n^2}}', 'Carré', M_EXP), E('{{eval:2^n-1}}', 'Terme retiré', M_VID)]
modele('O15a-somme-de-coefficients', 'Calculer une somme de coefficients binomiaux : cas 1', 'Somme complète.', PARTIES, 'TSPE-308',
       [M(SOM % ('0', '{{n}}'), 'n=5..12', [case('{{eval:2^n}}', *E15)],
          ['La somme compte les parties à $0$, $1$, …, ${{n}}$ éléments d\'un ensemble à ${{n}}$ éléments : toutes ses parties.', 'Elle vaut $2^{ {{n}} }={{eval:2^n}}$.'],
          H15, 'n=6', ['64']),
        M('$$\\dbinom{ {{n}} }{0}+\\dbinom{ {{n}} }{1}+\\dbinom{ {{n}} }{2}+\\cdots+\\dbinom{ {{n}} }{ {{n}} }=?$$', 'n=6..12', [case('{{eval:2^n}}', *E15)],
          ['La somme compte les parties à $0$, $1$, …, ${{n}}$ éléments d\'un ensemble à ${{n}}$ éléments : toutes ses parties.', 'Elle vaut $2^{ {{n}} }={{eval:2^n}}$.'],
          H15, 'n=8', ['256'])], consigne='Calcule.', level=2)


def trou(debut, fin, retire, vals, juste, quoi, autre):
    return M(SOM % (debut, fin), 'n=5..10', [case('{{eval:2^n-%s}}' % retire, E('{{eval:2^n}}', 'Somme complète', M_TTE), E('{{eval:2^n-%s}}' % autre, 'Mauvais compte', M_TRP))],
             ['La somme complète, de $k=0$ à $k={{n}}$, vaut $2^{ {{n}} }={{eval:2^n}}$.', quoi, '${{eval:2^n}}-%s={{eval:2^n-%s}}$' % (
                 {'1': '1', '2': '2', '(n+1)': '{{eval:n+1}}'}[retire], retire)], H15 + ' Quels termes manquent ?', vals, [juste])


modele('O15b-somme-de-coefficients', 'Calculer une somme de coefficients binomiaux : cas 2', 'Des termes manquent au début ou à la fin.', PARTIES, 'TSPE-308',
       [trou('1', '{{n}}', '1', 'n=5', '31', 'Il manque le terme $\\dbinom{ {{n}} }{0}=1$.', 'n'),
        trou('0', '{{eval:n-1}}', '1', 'n=6', '63', 'Il manque le terme $\\dbinom{ {{n}} }{ {{n}} }=1$.', 'n'),
        trou('1', '{{eval:n-1}}', '2', 'n=7', '126', 'Il manque les termes $\\dbinom{ {{n}} }{0}=1$ et $\\dbinom{ {{n}} }{ {{n}} }=1$.', '1'),
        trou('2', '{{n}}', '(n+1)', 'n=5', '26', 'Il manque les termes $\\dbinom{ {{n}} }{0}=1$ et $\\dbinom{ {{n}} }{1}={{n}}$.', '2')], consigne='Calcule.', level=3,
       delay=90)
