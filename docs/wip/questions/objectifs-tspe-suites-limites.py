"""Écrit les 20 modèles neufs des objectifs « Calculer une limite » (8 à 13) des suites de Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-suites-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-suites-limites.py scripts/questions/tspe-objectifs-suites-limites
"""
import sys

from objectifs_suites_commun import cocher, distinctes, groupe, qcm, suite, var
from objectifs_tspe_suites_limites import LIMITES, MINF, N1, PINF, limite

OPE, GEO = LIMITES + ' > opérations', LIMITES + ' > suites géométriques'
modele = groupe(sys.argv[1], OPE, ('T_SPE',))
A, B, C = var('a', '2..9'), var('b', '2..9'), var('c', '2..9')
P, M = '$+\\infty$', '$-\\infty$'
SIGNE = 'Vérifie le signe devant l\'infini.'

# --- Objectif 8 : opérations -------------------------------------------------------------------------------
T8, H8 = 'Trouver la limite d\'une suite par opérations : cas %d', 'Cherche d\'abord la limite de chaque terme.'
INVERSE = 'Un nombre divisé par $n$ tend vers $0$.'
modele('O8a-operations-somme', T8 % 1, 'Somme.', 'TSPE-382',
       [limite('{{a}}n^2+{{b}}n-{{c}}', PINF, [(MINF, 'Signe', SIGNE), ('-{{c}}', 'Termes en n oubliés', 'Les termes en $n$ ne tendent pas vers $0$.')], [A, B, C],
               ['${{a}}n^2$ et ${{b}}n$ tendent vers ' + P + ' ; $-{{c}}$ ne change pas.', 'Par somme, $u_n$ tend vers ' + P + '.'], H8),
        limite('{{c}}-{{a}}n-\\dfrac{ {{b}} }{n}', MINF, [(PINF, 'Signe', SIGNE), ('{{c}}', 'Terme en n oublié', 'Le terme en $n$ ne tend pas vers $0$.')], [A, B, C],
               ['$-{{a}}n$ tend vers ' + M + ' et $\\dfrac{ {{b}} }{n}$ tend vers $0$.', 'Par somme, $u_n$ tend vers ' + M + '.'], H8, debut=N1),
        limite('{{c}}+\\dfrac{ {{a}} }{n}-\\dfrac{ {{b}} }{n^2}', '{{c}}', [('0', 'Constante oubliée', 'Le nombre seul ne tend pas vers $0$ : il ne change pas.'), (PINF, 'Limite de 1/n', INVERSE), ('{{eval:c+a-b}}', 'n remplacé par 1', 'C\'est $u_1$ : ici, $n$ devient très grand.')], [A, B, C],
               ['$\\dfrac{ {{a}} }{n}$ et $\\dfrac{ {{b}} }{n^2}$ tendent vers $0$.', 'Par somme, $u_n$ tend vers ${{c}}$.'], H8, distinctes('c+a-b', 'c', '0'), debut=N1)],
       [{'a': 3, 'b': 5, 'c': 4}, {'a': 3, 'b': 5, 'c': 4}, {'a': 3, 'b': 5, 'c': 4}], delay=45)
RS = 'Applique la règle des signes aux deux facteurs.'
modele('O8b-operations-produit', T8 % 2, 'Produit : règle des signes.', 'TSPE-382',
       [limite('({{a}}-n)(n^2+{{b}})', MINF, [(PINF, 'Règle des signes', RS), ('{{eval:a*b}}', 'Termes en n oubliés', 'Aucun des deux facteurs n\'a une limite finie.')], [A, B],
               ['${{a}}-n$ tend vers ' + M + ' et $n^2+{{b}}$ vers ' + P + '.', 'Par produit, $u_n$ tend vers ' + M + '.'], 'Cherche la limite de chaque facteur.'),
        limite('({{a}}-\\sqrt{n})({{b}}-n^2)', PINF, [(MINF, 'Règle des signes', RS), ('{{eval:a*b}}', 'Termes en n oubliés', 'Aucun des deux facteurs n\'a une limite finie.')], [A, B],
               ['${{a}}-\\sqrt{n}$ et ${{b}}-n^2$ tendent tous les deux vers ' + M + '.', 'Par produit, $u_n$ tend vers ' + P + '.'], 'Cherche la limite de chaque facteur.'),
        limite('\\left(\\dfrac{ {{a}} }{n}-{{b}}\\right)\\sqrt{n}', MINF, [(PINF, 'Règle des signes', RS), ('0', 'Limite du premier facteur', 'Le premier facteur ne tend pas vers $0$ : regarde le nombre retranché.'), ('-{{b}}', 'Second facteur oublié', 'Le second facteur, $\\sqrt{n}$, a une limite infinie.')], [A, B],
               ['$\\dfrac{ {{a}} }{n}-{{b}}$ tend vers $-{{b}}$, qui est négatif, et $\\sqrt{n}$ tend vers ' + P + '.', 'Par produit, $u_n$ tend vers ' + M + '.'], 'Cherche la limite de chaque facteur.', debut=N1)],
       [{'a': 3, 'b': 5}] * 3, delay=45)
modele('O8c-operations-quotient', T8 % 3, 'Quotient.', 'TSPE-382',
       [limite('\\dfrac{ {{a}}-\\frac{1}{n} }{ {{b}}+\\frac{ {{c}} }{n^2} }', '{{eval:a/b}}', [('{{a}}', 'Dénominateur oublié', 'Le dénominateur a aussi une limite.'), ('0', 'Constantes oubliées', 'Seuls les termes divisés par $n$ ou $n^2$ tendent vers $0$.')], [A, B, C],
               ['Le numérateur tend vers ${{a}}$ et le dénominateur vers ${{b}}$.', 'Par quotient, $u_n$ tend vers ${{eval:a/b}}$.'], 'Cherche la limite du numérateur, puis celle du dénominateur.', debut=N1),
        limite('\\dfrac{ {{a}} }{n^2+{{b}}}', '0', [(PINF, 'Limite du dénominateur', 'C\'est le dénominateur qui a une limite infinie, pas le quotient.'), ('{{eval:a/b}}', 'n remplacé par 0', 'C\'est $u_0$ : ici, $n$ devient très grand.')], [A, B],
               ['Le dénominateur tend vers ' + P + ' et le numérateur est constant.', 'Par quotient, $u_n$ tend vers $0$.'], 'Cherche la limite du numérateur, puis celle du dénominateur.'),
        limite('\\dfrac{ {{b}}-n}{ {{a}}+\\frac{1}{n} }', MINF, [(PINF, 'Signe', SIGNE), ('0', 'Quotient inversé', 'C\'est le numérateur qui a une limite infinie.'), ('{{eval:b/a}}', 'Terme en n oublié', 'Le terme en $n$ ne tend pas vers $0$.')], [A, B],
               ['Le numérateur tend vers ' + M + ' et le dénominateur vers ${{a}}$, qui est positif.', 'Par quotient, $u_n$ tend vers ' + M + '.'], 'Cherche la limite du numérateur, puis celle du dénominateur.', debut=N1),
        limite('\\dfrac{ {{a}}+\\frac{1}{n} }{\\frac{ {{b}} }{\\sqrt{n} } }', PINF, [('0', 'Division par un nombre proche de 0', 'Diviser par un nombre très petit donne un résultat très grand.'), (MINF, 'Signe', 'Le numérateur et le dénominateur sont positifs.')], [A, B],
               ['Le numérateur tend vers ${{a}}$ ; le dénominateur tend vers $0$ en restant positif.', 'Par quotient, $u_n$ tend vers ' + P + '.'], 'Cherche la limite du numérateur, puis celle du dénominateur et son signe.', debut=N1)],
       [{'a': 3, 'b': 5, 'c': 4}, {'a': 3, 'b': 5}, {'a': 3, 'b': 5}, {'a': 3, 'b': 5}], delay=60)

# --- Objectif 9 : reconnaître une forme indéterminée -------------------------------------------------------------
Q9 = 'Chaque expression définit une suite, pour $n\\geqslant1$. Coche celles qui présentent une forme indéterminée quand $n$ tend vers $+\\infty$.'
H9 = 'Cherche la limite de chaque morceau. Quatre cas sont indéterminés : $\\infty-\\infty$, $0\\times\\infty$, $\\dfrac{\\infty}{\\infty}$ et $\\dfrac{0}{0}$.'
modele('O9a-indeterminee-somme-produit', 'Reconnaître une forme indéterminée : cas 1', 'Sommes et produits.', 'TSPE-382',
       [cocher(Q9, ['$n^2-{{a}}n$', '$\\dfrac{1}{n}\\times(n^2+{{b}})$', '$-n^2-{{a}}n$', '$\\dfrac{1}{n}-{{c}}n^2$', '$n^2({{b}}-n)$'],
               [('Deux infinis de même signe', 'Dans $-n^2-{{a}}n$, les deux termes tendent vers ' + M + ' : on sait conclure.'), ('Zéro et un infini ajoutés', 'Une somme avec un terme qui tend vers $0$ n\'est pas indéterminée.'),
                ('Produit de deux infinis', 'Le produit de deux infinis n\'est jamais indéterminé : on applique la règle des signes.')], [A, B, C],
               ['$n^2-{{a}}n$ : différence de deux termes qui tendent vers ' + P + '. $\\dfrac{1}{n}\\times(n^2+{{b}})$ : produit de la forme $0\\times\\infty$.', 'Les autres se calculent par opérations : elles tendent toutes vers ' + M + '.'], H9),
        cocher(Q9, ['$\\sqrt{n}-{{a}}n$', '$\\dfrac{ {{b}} }{n}\\times\\sqrt{n}$', '${{a}}n+\\sqrt{n}$', '$\\dfrac{1}{n}-\\sqrt{n}$', '$\\left({{b}}+\\dfrac{1}{n}\\right)\\times n$'],
               [('Deux infinis de même signe', 'Dans ${{a}}n+\\sqrt{n}$, les deux termes tendent vers ' + P + ' : on sait conclure.'), ('Zéro et un infini ajoutés', 'Une somme avec un terme qui tend vers $0$ n\'est pas indéterminée.'),
                ('Facteur qui ne tend pas vers 0', 'La parenthèse tend vers ${{b}}$, pas vers $0$ : on sait conclure.')], [A, B],
               ['$\\sqrt{n}-{{a}}n$ : différence de deux termes qui tendent vers ' + P + '. $\\dfrac{ {{b}} }{n}\\times\\sqrt{n}$ : produit de la forme $0\\times\\infty$.', 'Les autres se calculent par opérations.'], H9)],
       [{'a': 3, 'b': 5, 'c': 4}, {'a': 3, 'b': 5}], delay=75)
modele('O9b-indeterminee-quotient', 'Reconnaître une forme indéterminée : cas 2', 'Quotients.', 'TSPE-382',
       [cocher(Q9, ['$\\dfrac{ {{a}}n+1}{n^2+{{b}}}$', '$\\dfrac{1}{n}\\div\\dfrac{ {{c}} }{n^2}$', '$\\dfrac{ {{a}} }{n^2+{{b}}}$', '$(n+{{b}})\\div\\dfrac{1}{n}$', '$\\dfrac{1}{n}\\div(n+{{c}})$'],
               [('Numérateur constant', 'Un nombre divisé par une quantité qui tend vers l\'infini : la limite est $0$.'), ('Infini divisé par zéro', 'Une quantité très grande divisée par une quantité très petite : la limite est infinie.'),
                ('Zéro divisé par infini', 'Une quantité très petite divisée par une quantité très grande : la limite est $0$.')], [A, B, C],
               ['$\\dfrac{ {{a}}n+1}{n^2+{{b}}}$ est de la forme $\\dfrac{\\infty}{\\infty}$ ; $\\dfrac{1}{n}\\div\\dfrac{ {{c}} }{n^2}$ est de la forme $\\dfrac{0}{0}$.', 'Les autres se calculent par opérations.'], H9),
        cocher(Q9, ['$\\dfrac{\\sqrt{n} }{n+{{b}}}$', '$\\dfrac{ {{c}} }{n}\\div\\dfrac{1}{\\sqrt{n} }$', '$(n^2+{{b}})\\div\\left({{a}}+\\dfrac{1}{n}\\right)$', '$\\left({{a}}+\\dfrac{1}{n}\\right)\\div\\dfrac{1}{n^2}$', '$\\dfrac{1}{n}\\div\\sqrt{n}$'],
               [('Dénominateur de limite finie', 'Le diviseur tend vers ${{a}}$ : on sait conclure.'), ('Dividende de limite non nulle', 'Le dividende tend vers ${{a}}$, pas vers $0$ : on sait conclure.'),
                ('Zéro divisé par infini', 'Une quantité très petite divisée par une quantité très grande : la limite est $0$.')], [A, B, C],
               ['$\\dfrac{\\sqrt{n} }{n+{{b}}}$ est de la forme $\\dfrac{\\infty}{\\infty}$ ; $\\dfrac{ {{c}} }{n}\\div\\dfrac{1}{\\sqrt{n} }$ est de la forme $\\dfrac{0}{0}$.', 'Les autres se calculent par opérations.'], H9)],
       [{'a': 3, 'b': 5, 'c': 4}] * 2, delay=75)

# --- Objectif 10 : lever une forme indéterminée ------------------------------------------------------------------------
T10, H10 = 'Trouver la limite d\'une suite, forme indéterminée : cas %d', 'Mets en facteur le terme qui grandit le plus vite.'
ZERO = ('0', 'Infinis qui se compensent', 'Deux infinis ne se compensent pas : mets en facteur le terme le plus fort.')
FORT = 'Cherche quel terme l\'emporte quand $n$ est très grand.'
modele('O10a-indeterminee-polynome', T10 % 1, 'Polynôme.', 'TSPE-579',
       [limite('{{a}}n^2-{{b}}n{{c;+}}', PINF, [(MINF, 'Mauvais terme dominant', FORT), ZERO], [A, var('b', '10..40'), var('c', '1..9;±')],
               ['$u_n=n^2\\left({{a}}-\\dfrac{ {{b}} }{n}{{c;+}}\\times\\dfrac{1}{n^2}\\right)$.', 'La parenthèse tend vers ${{a}}$, qui est positif : $u_n$ tend vers ' + P + '.'], H10, debut=N1),
        limite('{{b}}n-{{a}}n^3', MINF, [(PINF, 'Mauvais terme dominant', FORT), ZERO], [A, var('b', '10..40')],
               ['$u_n=n^3\\left(\\dfrac{ {{b}} }{n^2}-{{a}}\\right)$.', 'La parenthèse tend vers $-{{a}}$, qui est négatif : $u_n$ tend vers ' + M + '.'], H10, debut=N1),
        limite('-{{a}}n^3+{{b}}n^2+{{c}}', MINF, [(PINF, 'Mauvais terme dominant', FORT), ZERO, ('{{c}}', 'Termes en n oubliés', 'Les termes en $n$ ne tendent pas vers $0$.')], [A, var('b', '10..40'), var('c', '1..9')],
               ['$u_n=n^3\\left(-{{a}}+\\dfrac{ {{b}} }{n}+\\dfrac{ {{c}} }{n^3}\\right)$.', 'La parenthèse tend vers $-{{a}}$, qui est négatif : $u_n$ tend vers ' + M + '.'], H10, debut=N1)],
       [{'a': 3, 'b': 20, 'c': 4}, {'a': 3, 'b': 20}, {'a': 3, 'b': 20, 'c': 4}], delay=60, noeud=LIMITES)
modele('O10b-indeterminee-racine', T10 % 2, 'n et √n.', 'TSPE-579',
       [limite('{{b}}n-{{a}}\\sqrt{n}', PINF, [(MINF, 'Mauvais terme dominant', FORT), ZERO], [A, var('b', '1..5')],
               ['$n=\\sqrt{n}\\times\\sqrt{n}$, donc $u_n=\\sqrt{n}\\left({{b}}\\sqrt{n}-{{a}}\\right)$.', 'Les deux facteurs tendent vers ' + P + ' : $u_n$ aussi.'], '$n=\\sqrt{n}\\times\\sqrt{n}$ : mets $\\sqrt{n}$ en facteur.'),
        limite('{{a}}\\sqrt{n}-{{b}}n', MINF, [(PINF, 'Mauvais terme dominant', FORT), ZERO], [var('a', '5..20'), var('b', '1..5')],
               ['$n=\\sqrt{n}\\times\\sqrt{n}$, donc $u_n=\\sqrt{n}\\left({{a}}-{{b}}\\sqrt{n}\\right)$.', '$\\sqrt{n}$ tend vers ' + P + ' et la parenthèse vers ' + M + ' : $u_n$ tend vers ' + M + '.'], '$n=\\sqrt{n}\\times\\sqrt{n}$ : mets $\\sqrt{n}$ en facteur.')],
       [{'a': 3, 'b': 2}, {'a': 8, 'b': 2}], delay=60, noeud=LIMITES)
H10Q = 'Mets en facteur la plus grande puissance de $n$, en haut et en bas, puis simplifie.'
modele('O10c-indeterminee-quotient-memes-degres', T10 % 3, 'Quotient, mêmes degrés.', 'TSPE-579',
       [limite('\\dfrac{ {{a}}n^2+{{b}}n}{ {{c}}n^2+{{d}}}', '{{eval:a/c}}', [('1', 'Infini sur infini', 'Un infini divisé par un infini ne donne pas toujours $1$.'), (PINF, 'Limite du numérateur', 'Le dénominateur a lui aussi une limite infinie.'), ('0', 'Limite du dénominateur', 'Le numérateur a lui aussi une limite infinie.')], [var('a', '2..9;±'), B, C, var('d', '1..9')],
               ['$u_n=\\dfrac{n^2\\left({{a}}+\\frac{ {{b}} }{n}\\right)}{n^2\\left({{c}}+\\frac{ {{d}} }{n^2}\\right)}=\\dfrac{ {{a}}+\\frac{ {{b}} }{n} }{ {{c}}+\\frac{ {{d}} }{n^2} }$ pour $n\\geqslant1$.', '$u_n$ tend vers ${{eval:a/c}}$.'], H10Q, ['a != c']),
        limite('\\dfrac{ {{a}}-{{b}}n}{ {{c}}n+{{d}}}', '{{eval:-b/c}}', [('{{eval:b/c}}', 'Signe', 'Garde le signe du coefficient de $n$.'), ('{{eval:a/d}}', 'Rapport des constantes', 'C\'est $u_0$ : ici, $n$ devient très grand.'), ('{{eval:a/c}}', 'Premiers nombres lus', 'Repère les coefficients de $n$, en haut et en bas.')], [A, B, C, var('d', '1..9')],
               ['$u_n=\\dfrac{n\\left(\\frac{ {{a}} }{n}-{{b}}\\right)}{n\\left({{c}}+\\frac{ {{d}} }{n}\\right)}=\\dfrac{\\frac{ {{a}} }{n}-{{b}}}{ {{c}}+\\frac{ {{d}} }{n} }$ pour $n\\geqslant1$.', '$u_n$ tend vers ${{eval:-b/c}}$.'], H10Q, distinctes('b/c', 'a/d', 'a/c'))],
       [{'a': 3, 'b': 5, 'c': 4, 'd': 7}, {'a': 3, 'b': 5, 'c': 4, 'd': 7}], delay=60, noeud=LIMITES)
modele('O10d-indeterminee-quotient-degres-differents', T10 % 4, 'Quotient, degrés différents.', 'TSPE-579',
       [limite('\\dfrac{ {{a}}n+{{b}}}{n^2+{{c}}}', '0', [('{{a}}', 'Rapport des coefficients', 'Les degrés sont différents : simplifie aussi les puissances de $n$.'), (PINF, 'Mauvais terme dominant', 'Le dénominateur grandit plus vite que le numérateur.')], [A, B, C],
               ['$u_n=\\dfrac{n\\left({{a}}+\\frac{ {{b}} }{n}\\right)}{n^2\\left(1+\\frac{ {{c}} }{n^2}\\right)}=\\dfrac{1}{n}\\times\\dfrac{ {{a}}+\\frac{ {{b}} }{n} }{1+\\frac{ {{c}} }{n^2} }$ pour $n\\geqslant1$.', 'Le premier facteur tend vers $0$, le second vers ${{a}}$ : $u_n$ tend vers $0$.'], H10Q),
        limite('\\dfrac{ {{b}}-{{a}}n^2}{n+{{c}}}', MINF, [(PINF, 'Signe', 'Regarde le signe du terme en $n^2$.'), ('0', 'Mauvais terme dominant', 'Le numérateur grandit plus vite que le dénominateur.'), ('-{{a}}', 'Rapport des coefficients', 'Les degrés sont différents : simplifie aussi les puissances de $n$.')], [A, B, C],
               ['$u_n=\\dfrac{n^2\\left(\\frac{ {{b}} }{n^2}-{{a}}\\right)}{n\\left(1+\\frac{ {{c}} }{n}\\right)}=n\\times\\dfrac{\\frac{ {{b}} }{n^2}-{{a}}}{1+\\frac{ {{c}} }{n} }$ pour $n\\geqslant1$.', 'Le premier facteur tend vers ' + P + ', le second vers $-{{a}}$ : $u_n$ tend vers ' + M + '.'], H10Q),
        limite('\\dfrac{ {{a}}n^3+n}{ {{c}}n^2+{{b}}}', PINF, [('0', 'Mauvais terme dominant', 'Le numérateur grandit plus vite que le dénominateur.'), ('{{eval:a/c}}', 'Rapport des coefficients', 'Les degrés sont différents : simplifie aussi les puissances de $n$.')], [A, B, C],
               ['$u_n=\\dfrac{n^3\\left({{a}}+\\frac{1}{n^2}\\right)}{n^2\\left({{c}}+\\frac{ {{b}} }{n^2}\\right)}=n\\times\\dfrac{ {{a}}+\\frac{1}{n^2} }{ {{c}}+\\frac{ {{b}} }{n^2} }$ pour $n\\geqslant1$.', 'Le premier facteur tend vers ' + P + ', le second vers ${{eval:a/c}}$ : $u_n$ tend vers ' + P + '.'], H10Q)],
       [{'a': 3, 'b': 5, 'c': 4}] * 3, delay=60, noeud=LIMITES)

# --- Objectif 11 : limite de q puissance n ------------------------------------------------------------------------------
CINQ = ['tend vers $+\\infty$', 'tend vers $-\\infty$', 'tend vers $0$', 'tend vers $1$', 'n\'a pas de limite']
H11 = 'Repère la raison et compare-la à $-1$, $0$ et $1$. Tu peux calculer les premiers termes.'


def puissance(raison, juste, messages, variables, etapes, conditions=None):
    noms = ['Vers +∞', 'Vers −∞', 'Vers 0', 'Vers 1', 'Pas de limite']
    return qcm(suite(raison + '^n') + '\n\nQuand $n$ tend vers $+\\infty$, la suite $(u_n)$ :', CINQ, juste, {i: (noms[i], m) for i, m in messages.items()}, variables, etapes, H11, conditions)


T11 = 'Trouver la limite de qⁿ : cas %d'
E1 = {1: 'Tous les termes sont positifs.', 2: 'La raison est plus grande que $1$ : les termes augmentent.', 3: 'La raison n\'est pas $1$ : même proche de $1$, elle fait grandir les termes.', 4: 'Les termes sont positifs et augmentent : ils ont une limite.'}
S1 = ['La raison est plus grande que $1$ : les termes augmentent et deviennent aussi grands qu\'on veut.', 'La suite tend vers ' + P + '.']
J = var('j', '2..9')
FRAC, FRACI = '\\left(\\dfrac{ {{j}} }{ {{eval:j+1}} }\\right)', '\\left(\\dfrac{ {{eval:j+1}} }{ {{j}} }\\right)'
modele('O11a-puissance-plus-grande-que-un', T11 % 1, 'q > 1.', 'TSPE-383',
       [puissance('{{q}}', 0, E1, [var('q', '2..9')], S1), puissance('{{eval:1+t/100;d}}', 0, E1, [var('t', '1..15')], S1), puissance(FRACI, 0, E1, [J], S1)],
       [{'q': 3}, {'t': 2}, {'j': 4}], noeud=GEO, delay=30)
E2 = {0: 'La raison est plus petite que $1$ : les termes diminuent.', 1: 'Tous les termes sont positifs.', 3: 'Même proche de $1$, la raison fait diminuer les termes à chaque rang.', 4: 'Les termes sont positifs et diminuent : ils ont une limite.'}
S2 = ['La raison est entre $0$ et $1$ : les termes diminuent et deviennent aussi proches de $0$ qu\'on veut.', 'La suite tend vers $0$.']
modele('O11b-puissance-entre-zero-et-un', T11 % 2, '0 < q < 1.', 'TSPE-383',
       [puissance('{{eval:k/10;d}}', 2, E2, [var('k', '1..9')], S2), puissance('{{eval:1-t/100;d}}', 2, E2, [var('t', '1..9')], S2), puissance(FRAC, 2, E2, [J], S2)],
       [{'k': 7}, {'t': 2}, {'j': 4}], noeud=GEO, delay=30)
E3 = {0: 'La distance à $0$ diminue à chaque rang.', 1: 'Un terme sur deux est positif, et la distance à $0$ diminue.', 3: 'La distance à $0$ diminue à chaque rang.', 4: 'Le signe change, mais les termes sont de plus en plus proches d\'un même nombre.'}
S3 = ['La raison est entre $-1$ et $0$ : le signe change à chaque rang, mais la distance à $0$ devient aussi petite qu\'on veut.', 'La suite tend vers $0$.']
modele('O11c-puissance-entre-moins-un-et-zero', T11 % 3, '−1 < q < 0.', 'TSPE-383',
       [puissance('(-{{eval:k/10;d}})', 2, E3, [var('k', '1..9')], S3), puissance('\\left(-\\dfrac{ {{j}} }{ {{eval:j+1}} }\\right)', 2, E3, [J], S3), puissance('(-{{eval:1-t/100;d}})', 2, E3, [var('t', '1..9')], S3)],
       [{'k': 7}, {'j': 4}, {'t': 2}], noeud=GEO, delay=30)
E4 = {0: 'Un terme sur deux est négatif.', 1: 'Un terme sur deux est positif.', 2: 'La distance à $0$ ne diminue pas.', 3: 'Un terme sur deux est négatif.'}
modele('O11d-puissance-moins-un-et-au-dela', T11 % 4, 'q ⩽ −1.', 'TSPE-383',
       [puissance('(-{{q}})', 4, E4, [var('q', '2..9')], ['Un terme sur deux est positif, l\'autre est négatif, et la distance à $0$ augmente.', 'La suite n\'a pas de limite.']),
        puissance('(-1)', 4, E4, [], ['Les termes valent $1$, puis $-1$, puis $1$…', 'La suite n\'a pas de limite.']),
        puissance('(-{{eval:1+k/10;d}})', 4, E4, [var('k', '1..9')], ['Un terme sur deux est positif, l\'autre est négatif, et la distance à $0$ augmente.', 'La suite n\'a pas de limite.'])],
       [{'q': 3}, {}, {'k': 2}], noeud=GEO, delay=30)

# --- Objectif 12 : formule avec des puissances ------------------------------------------------------------------------------
T12, H12 = 'Trouver la limite d\'une suite qui contient des puissances : cas %d', 'Cherche d\'abord la limite de la puissance, d\'après sa raison.'
AS, BS = var('a', '2..9;±'), var('b', '1..9;±')
OUB = ('0', 'Constante oubliée', 'La puissance tend vers $0$, mais il reste un nombre.')
UN = ('{{eval:a+b}}', 'Puissance remplacée par 1', 'C\'est $u_0$ : ici, $n$ devient très grand.')
modele('O12a-puissance-raison-petite', T12 % 1, 'a × qⁿ + b, raison entre −1 et 1.', 'TSPE-383',
       [limite('{{a}}\\times{{eval:k/10;d}}^n{{b;+}}', '{{b}}', [OUB, UN, ('{{if:a>0|+\\infty|-\\infty}}', 'Raison mal comparée', 'La raison est entre $0$ et $1$ : que devient la puissance ?')], [AS, var('k', '1..9'), BS],
               ['La raison est entre $0$ et $1$ : la puissance tend vers $0$.', 'Donc $u_n$ tend vers ${{b}}$.'], H12, ['a+b != 0']),
        limite('{{b}}{{a;+}}\\times\\left(-\\dfrac{ {{j}} }{ {{eval:j+1}} }\\right)^n', '{{b}}', [OUB, UN], [AS, J, BS],
               ['La raison est entre $-1$ et $0$ : la puissance tend vers $0$.', 'Donc $u_n$ tend vers ${{b}}$.'], H12, ['a+b != 0'])],
       [{'a': -3, 'k': 7, 'b': 5}, {'a': 4, 'j': 2, 'b': -7}], noeud=GEO, delay=45)
MOINS = (PINF, 'Signe', 'La puissance est multipliée par un nombre négatif.')
PETITE = ('{{b}}', 'Raison mal comparée', 'La raison est plus grande que $1$ : la puissance ne tend pas vers $0$.')
S12B = ['La raison est plus grande que $1$ : la puissance tend vers ' + P + '.', 'Elle est multipliée par $-{{a}}$, qui est négatif : $u_n$ tend vers ' + M + '.']
modele('O12b-puissance-raison-grande', T12 % 2, 'a × qⁿ + b, raison plus grande que 1 et a négatif.', 'TSPE-383',
       [limite('{{b}}-{{a}}\\times{{q}}^n', MINF, [MOINS, PETITE], [A, var('b', '10..99'), var('q', '2..5')], S12B, H12),
        limite('-{{a}}\\times{{eval:1+t/100;d}}^n+{{b}}', MINF, [MOINS, PETITE], [A, var('b', '10..99'), var('t', '1..15')], S12B, H12)],
       [{'a': 4, 'b': 50, 'q': 3}, {'a': 4, 'b': 50, 't': 5}], noeud=GEO, delay=45)
H12C = 'C\'est une forme indéterminée : mets en facteur la puissance qui grandit le plus vite.'
INFT = 'Compare les raisons : quelle puissance grandit le plus vite ?'
modele('O12c-difference-de-puissances', T12 % 3, 'Différence de deux puissances.', 'TSPE-383',
       [limite('{{a}}^n-{{b}}^n', PINF, [(MINF, 'Mauvais terme dominant', INFT), ZERO], [var('b', '2..6'), var('d', '1..3'), var('a', 'eval:b+d')],
               ['$u_n={{a}}^n\\left(1-\\left(\\dfrac{ {{b}} }{ {{a}} }\\right)^n\\right)$.', 'La parenthèse tend vers $1$ et ${{a}}^n$ vers ' + P + ' : $u_n$ tend vers ' + P + '.'], H12C, ['gcd(a,b) == 1']),
        limite('{{b}}^n-{{a}}^n', MINF, [(PINF, 'Mauvais terme dominant', INFT), ZERO], [var('b', '2..6'), var('d', '1..3'), var('a', 'eval:b+d')],
               ['$u_n={{a}}^n\\left(\\left(\\dfrac{ {{b}} }{ {{a}} }\\right)^n-1\\right)$.', 'La parenthèse tend vers $-1$ et ${{a}}^n$ vers ' + P + ' : $u_n$ tend vers ' + M + '.'], H12C, ['gcd(a,b) == 1']),
        limite('{{a}}^n-{{m}}\\times{{b}}^n', PINF, [(MINF, 'Coefficient comparé', 'Le nombre qui multiplie ne compte pas : compare les raisons.'), ZERO], [var('b', '2..6'), var('d', '1..3'), var('a', 'eval:b+d'), var('m', '5..20')],
               ['$u_n={{a}}^n\\left(1-{{m}}\\times\\left(\\dfrac{ {{b}} }{ {{a}} }\\right)^n\\right)$.', 'La parenthèse tend vers $1$ et ${{a}}^n$ vers ' + P + ' : $u_n$ tend vers ' + P + '.'], H12C, ['gcd(a,b) == 1'])],
       [{'b': 2, 'd': 1}, {'b': 2, 'd': 1}, {'b': 2, 'd': 1, 'm': 8}], noeud=GEO, delay=60, level=2)
H12D = 'Écris le quotient avec une seule puissance, ou mets en facteur la plus grande.'
modele('O12d-quotient-de-puissances', T12 % 4, 'Quotient de puissances.', 'TSPE-383',
       [limite('\\dfrac{ {{b}}^n}{ {{a}}^n}', '0', [(PINF, 'Mauvais terme dominant', INFT), ('1', 'Infini sur infini', 'Un infini divisé par un infini ne donne pas toujours $1$.'), ('{{eval:b/a}}', 'Exposant oublié', 'Le quotient lui-même est élevé à la puissance $n$.')], [var('b', '2..6'), var('d', '1..3'), var('a', 'eval:b+d')],
               ['$u_n=\\left(\\dfrac{ {{b}} }{ {{a}} }\\right)^n$, et cette raison est entre $0$ et $1$.', 'La suite tend vers $0$.'], H12D, ['gcd(a,b) == 1']),
        limite('\\dfrac{ {{c}}\\times{{a}}^n+{{m}}}{ {{a}}^n}', '{{c}}', [('{{eval:c+m}}', 'n remplacé par 0', 'C\'est $u_0$ : ici, $n$ devient très grand.'), (PINF, 'Limite du numérateur', 'Le dénominateur a lui aussi une limite infinie.'), ('0', 'Limite du dénominateur', 'Le numérateur a lui aussi une limite infinie.')], [var('a', '2..5'), C, var('m', '1..20')],
               ['$u_n={{c}}+\\dfrac{ {{m}} }{ {{a}}^n}$.', '${{a}}^n$ tend vers ' + P + ', donc $u_n$ tend vers ${{c}}$.'], H12D),
        limite('\\dfrac{ {{a}}^n-{{b}}^n}{ {{a}}^n+{{b}}^n}', '1', [('0', 'n remplacé par 0', 'C\'est $u_0$ : ici, $n$ devient très grand.'), ('-1', 'Mauvais terme dominant', INFT), (PINF, 'Limite du numérateur', 'Le dénominateur a lui aussi une limite infinie.')], [var('b', '2..6'), var('d', '1..3'), var('a', 'eval:b+d')],
               ['On met ${{a}}^n$ en facteur, en haut et en bas : $u_n=\\dfrac{1-\\left(\\frac{ {{b}} }{ {{a}} }\\right)^n}{1+\\left(\\frac{ {{b}} }{ {{a}} }\\right)^n}$.', '$\\left(\\dfrac{ {{b}} }{ {{a}} }\\right)^n$ tend vers $0$, donc $u_n$ tend vers $1$.'], H12D, ['gcd(a,b) == 1'])],
       [{'b': 2, 'd': 1}, {'a': 3, 'c': 4, 'm': 7}, {'b': 2, 'd': 1}], noeud=GEO, delay=60, level=2)

# --- Objectif 13 : somme géométrique -----------------------------------------------------------------------------------------
T13 = 'Trouver la limite d\'une somme de termes d\'une suite géométrique : cas %d'
H13 = 'Écris la somme avec la formule $u_0\\times\\dfrac{1-q^{n+1}}{1-q}$, puis cherche la limite de $q^{n+1}$.'
GEOM = '$(u_n)$ est la suite géométrique de premier terme $u_0=%s$ et de raison $q=%s$. Pour tout entier naturel $n$, on pose $S_n=u_0+u_1+\\cdots+u_n$.'
ECRITE = 'Pour tout entier naturel $n$, on pose $S_n=%s$.'
TERME = ('0', 'Limite des termes', 'Ce sont les termes ajoutés qui tendent vers $0$, pas leur somme.')
DIVERGE = (PINF, 'Somme de plus en plus longue', 'On ajoute des termes de plus en plus petits : la raison est entre $-1$ et $1$.')
modele('O13a-somme-raison-positive', T13 % 1, 'Raison entre 0 et 1, premier terme différent de 1.', 'TSPE-383',
       [limite('', '{{eval:10*a/(10-k)}}', [('{{eval:10/(10-k)}}', 'Premier terme oublié', 'Multiplie par le premier terme.'), TERME, DIVERGE], [A, var('k', '1..9')],
               ['$S_n={{a}}\\times\\dfrac{1-{{eval:k/10;d}}^{n+1}}{1-{{eval:k/10;d}}}$ et ${{eval:k/10;d}}^{n+1}$ tend vers $0$.', 'La limite est $\\dfrac{ {{a}} }{ {{eval:1-k/10;d}} }={{eval:10*a/(10-k)}}$.'], H13, enonce=GEOM % ('{{a}}', '{{eval:k/10;d}}'), nom='S'),
        limite('', '{{eval:a*r/(r-1)}}', [('{{eval:r/(r-1)}}', 'Premier terme oublié', 'Multiplie par le premier terme.'), TERME, DIVERGE], [A, var('r', '2..9')],
               ['Premier terme ${{a}}$, raison $\\dfrac{1}{ {{r}} }$ : $S_n={{a}}\\times\\dfrac{1-\\left(\\frac{1}{ {{r}} }\\right)^{n+1}}{1-\\frac{1}{ {{r}} } }$.', 'La puissance tend vers $0$ : la limite est ${{a}}\\times\\dfrac{ {{r}} }{ {{eval:r-1}} }={{eval:a*r/(r-1)}}$.'], H13,
               enonce=ECRITE % '{{a}}+\\dfrac{ {{a}} }{ {{r}} }+\\dfrac{ {{a}} }{ {{r}}^2}+\\cdots+\\dfrac{ {{a}} }{ {{r}}^n}', nom='S')],
       [{'a': 4, 'k': 7}, {'a': 4, 'r': 3}], noeud=GEO, delay=75, level=2)
SGN = 'La raison est négative : au dénominateur, $1-q$ est plus grand que $1$.'
modele('O13b-somme-raison-negative', T13 % 2, 'Raison entre −1 et 0.', 'TSPE-383',
       [limite('', '{{eval:10*a/(10+k)}}', [('{{eval:10*a/(10-k)}}', 'Signe de la raison', SGN), TERME, DIVERGE], [A, var('k', '1..9')],
               ['$S_n={{a}}\\times\\dfrac{1-(-{{eval:k/10;d}})^{n+1}}{1+{{eval:k/10;d}}}$ et la puissance tend vers $0$.', 'La limite est $\\dfrac{ {{a}} }{ {{eval:1+k/10;d}} }={{eval:10*a/(10+k)}}$.'], H13, enonce=GEOM % ('{{a}}', '-{{eval:k/10;d}}'), nom='S'),
        limite('', '{{eval:a*r/(r+1)}}', [('{{eval:a*r/(r-1)}}', 'Signe de la raison', SGN), TERME, DIVERGE], [A, var('r', '2..9')],
               ['Premier terme ${{a}}$, raison $-\\dfrac{1}{ {{r}} }$ : $S_n={{a}}\\times\\dfrac{1-\\left(-\\frac{1}{ {{r}} }\\right)^{n+1}}{1+\\frac{1}{ {{r}} } }$.', 'La puissance tend vers $0$ : la limite est ${{a}}\\times\\dfrac{ {{r}} }{ {{eval:r+1}} }={{eval:a*r/(r+1)}}$.'], H13,
               enonce=ECRITE % '{{a}}-\\dfrac{ {{a}} }{ {{r}} }+\\dfrac{ {{a}} }{ {{r}}^2}+\\cdots+{{a}}\\times\\left(-\\dfrac{1}{ {{r}} }\\right)^n', nom='S')],
       [{'a': 4, 'k': 7}, {'a': 4, 'r': 3}], noeud=GEO, delay=75, level=2)
HORS = 'La raison est plus grande que $1$ : la puissance ne tend pas vers $0$.'
modele('O13c-somme-raison-grande', T13 % 3, 'Raison plus grande que 1.', 'TSPE-383',
       [limite('', PINF, [('{{eval:a/(1-q)}}', 'Formule hors de son domaine', HORS), (MINF, 'Signe', 'On ajoute des termes positifs.')], [A, var('q', '2..5')],
               ['$S_n={{a}}\\times\\dfrac{1-{{q}}^{n+1}}{1-{{q}}}={{a}}\\times\\dfrac{ {{q}}^{n+1}-1}{ {{eval:q-1}} }$.', '${{q}}^{n+1}$ tend vers ' + P + ', donc $S_n$ aussi.'], H13, enonce=GEOM % ('{{a}}', '{{q}}'), nom='S'),
        limite('', MINF, [('{{eval:a/(q-1)}}', 'Formule hors de son domaine', HORS), (PINF, 'Signe', 'On ajoute des termes négatifs.')], [A, var('q', '2..5')],
               ['$S_n=-{{a}}\\times\\dfrac{ {{q}}^{n+1}-1}{ {{eval:q-1}} }$.', '${{q}}^{n+1}$ tend vers ' + P + ', multiplié par un nombre négatif : $S_n$ tend vers ' + M + '.'], H13, enonce=GEOM % ('-{{a}}', '{{q}}'), nom='S')],
       [{'a': 4, 'q': 3}] * 2, noeud=GEO, delay=60, level=2)
