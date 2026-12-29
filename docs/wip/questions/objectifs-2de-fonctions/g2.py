"""Écrit les 12 modèles neufs du groupe « Ensemble de définition et courbe » (objectifs 6 à 10).

Usage : python3 docs/wip/questions/objectifs-2de-fonctions/g2.py scripts/questions/2de-objectifs-fonctions-courbe
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], DEF, N)

# --- Objectif 6 : lire l'ensemble de définition sur une courbe -------------------------------------------------
DISQUES = 'Un disque plein est un point de la courbe ; un disque vide est un point exclu.'
FIN6 = '\n\n' + DISQUES + '\n\nL\'ensemble de définition de $f$ est $\\mathcal{D}_f=?$.'
H6 = 'Quelles sont les abscisses des points de la courbe ? Regarde les extrémités.'
E6 = 'On lit les abscisses des points de la courbe. Disque plein : borne comprise. Disque vide : borne exclue.'
AXE = 'Tu as lu les ordonnées : l\'ensemble de définition se lit sur l\'axe des abscisses.'
CRO = 'Regarde les disques aux extrémités : plein, la borne est comprise ; vide, elle est exclue.'
SANS_FIN = 'La courbe ne s\'arrête pas au bord du repère : elle continue sans fin.'
INV = {'[': ']', ']': '['}


def un_morceau(g, d):
    corps = f'f(x) = {{{{m}}}}+{{{{h}}}}*((x-({{{{p}}}}))/({{{{w}}}}))^2 sur {g}{{{{a}}}} ; {{{{b}}}}{d}   bleu   nom=C_f'
    dessin = courbe('{{eval:a-1}} ; {{eval:b+1}}', '{{eval:min(-1,m-1)}} ; {{eval:max(1,m+h+1)}}', corps, 'Courbe d\'une fonction f en un seul morceau.')
    juste = f'{g}{{{{a}}}};{{{{b}}}}{d}'
    return variation(LA + '.\n\n' + dessin + FIN6, [var('a', '-5..-1'), var('b', '1..5'), var('m', '-3..1'), var('h', '2..4'), var('q', '0|1'), var('w', 'eval:b-a'), var('p', 'eval:a+q*w')],
                     [ens(juste, [err(f'{INV[g]}{{{{a}}}};{{{{b}}}}{INV[d]}', 'Crochets inversés', CRO), err('[{{m}};{{eval:m+h}}]', 'Ordonnées au lieu des abscisses', AXE)])],
                     [E6, f'La courbe va de l\'abscisse ${{{{a}}}}$ à l\'abscisse ${{{{b}}}}$ : $\\mathcal{{D}}_f={juste}$.'], H6, ['abs(a-m)+abs(b-m-h) != 0'])


modele('O6a-definition-un-morceau', 'Ensemble de définition lu sur la courbe : cas 1', 'Un seul morceau, bouts pleins ou vides.', '2-325',
       [un_morceau(*x) for x in ('[]', '[[', ']]', '][')], [{'a': -3, 'b': 2, 'm': -1, 'h': 3, 'q': 1}] * 4, delay=45)


def deux_morceaux(g, x, y, d):
    dessin = courbe('{{eval:a-1}} ; {{eval:s+1}}', '-4 ; 4', f'f(x) = {{{{u}}}}+0.5*(x-({{{{a}}}})) sur {g}{{{{a}}}} ; {{{{b}}}}{x}   bleu   nom=C_f\ng(x) = {{{{v}}}}-(x-({{{{c}}}}))/2 sur {y}{{{{c}}}} ; {{{{s}}}}{d}   bleu',
                    'Courbe d\'une fonction f en deux morceaux séparés.')
    juste = f'{g}{{{{a}}}};{{{{b}}}}{x}\\cup{y}{{{{c}}}};{{{{s}}}}{d}'
    return variation(LA + ', en deux morceaux.\n\n' + dessin + FIN6, [var('a', '-5..-3'), var('b', '-1..0'), var('k', '1|2'), var('c', 'eval:b+k'), var('w', '2|3'), var('s', 'eval:c+w'), var('u', '-3..1'), var('v', '-1..3')],
                     [ens(juste, [err(f'{g}{{{{a}}}};{{{{s}}}}{d}', 'Trou oublié', 'Entre les deux morceaux, la courbe n\'a aucun point : il faut deux intervalles.'),
                                  err(f'{INV[g]}{{{{a}}}};{{{{b}}}}{INV[x]}\\cup{INV[y]}{{{{c}}}};{{{{s}}}}{INV[d]}', 'Crochets inversés', CRO)])],
                     [E6, f'Un intervalle par morceau : $\\mathcal{{D}}_f={juste}$.'], 'Chaque morceau donne un intervalle ; réunis-les avec $\\cup$.')


modele('O6b-definition-deux-morceaux', 'Ensemble de définition lu sur la courbe : cas 2', 'Deux morceaux.', '2-325',
       [deux_morceaux(*x) for x in ('[]][', '[][]', '][[]', ']][[')], [{'a': -4, 'b': -1, 'k': 2, 'w': 2, 'u': -2, 'v': 1}] * 4, delay=60)


def sans_fin(g, vers):
    droite = vers == 'droite'
    corps = 'f(x) = {{m}}+({{c}})*sqrt(x-({{a}})) sur %s{{a}} ; 50]' % g if droite else 'f(x) = {{m}}+({{c}})*sqrt(({{a}})-x) sur [-50 ; {{a}}%s' % g
    dessin = courbe('{{eval:a-2}} ; {{eval:a+7}}' if droite else '{{eval:a-7}} ; {{eval:a+2}}', '{{eval:m-4}} ; {{eval:m+4}}', corps + '   bleu   nom=C_f', f'Courbe d\'une fonction f qui continue vers la {vers} au-delà du bord du repère.')
    juste = f'{g}{{{{a}}}};+\\infty[' if droite else f']-\\infty;{{{{a}}}}{g}'
    faux = f'{INV[g]}{{{{a}}}};+\\infty[' if droite else f']-\\infty;{{{{a}}}}{INV[g]}'
    bord = f'{g}{{{{a}}}};{{{{eval:a+7}}}}]' if droite else f'[{{{{eval:a-7}}}};{{{{a}}}}{g}'
    return variation(LA + f'. Elle continue sans fin vers la {vers}.\n\n' + dessin + FIN6, [var('a', '-2..2'), var('m', '-3..3'), var('c', '1|-1')],
                     [ens(juste, [err(faux, 'Crochet inversé', CRO), err(bord, 'Bord du repère pris pour une borne', SANS_FIN)])],
                     [E6, f'La courbe continue sans fin vers la {vers} : $\\mathcal{{D}}_f={juste}$.'], 'La courbe a une seule extrémité : quelle est son abscisse ? Et de l\'autre côté ?')


POLE = variation(LA + '. Elle ne coupe jamais la droite en pointillés, et ses deux branches continuent sans fin.\n\n'
                 + courbe('{{eval:a-5}} ; {{eval:a+5}}', '{{eval:m-5}} ; {{eval:m+5}}', 'f(x) = ({{c}})/(x-({{a}}))+({{m}})   bleu   nom=C_f\nasymptotes: x={{a}}', 'Courbe d\'une fonction f en deux branches, de part et d\'autre d\'une droite verticale en pointillés.')
                 + '\n\nL\'ensemble de définition de $f$ est $\\mathcal{D}_f=?$.', [var('a', '-3..3!0'), var('m', '-3..3'), var('c', '1|2;±')],
                 [ens(']-\\infty;{{a}}[\\cup]{{a}};+\\infty[', [err('\\mathbb{R}', 'Valeur exclue oubliée', 'La courbe a-t-elle un point sur la droite en pointillés ?'), err('\\mathbb{R}\\setminus\\{ {{m}} \\}', 'Ordonnées au lieu des abscisses', AXE)])],
                 ['Tous les nombres sont des abscisses de points de la courbe, sauf ${{a}}$.', '$\\mathcal{D}_f=]-\\infty;{{a}}[\\cup]{{a}};+\\infty[$, c\'est-à-dire $\\mathbb{R}\\setminus\\{ {{a}} \\}$.'], 'Quelle est la seule abscisse sans point de la courbe ?', ['a != m'])
POLE['variables'][2]['expression'] = '1|2|-1|-2'
modele('O6c-definition-sans-fin', 'Ensemble de définition lu sur la courbe : cas 3', 'Courbe qui continue sans fin.', '2-325',
       [sans_fin('[', 'droite'), sans_fin(']', 'droite'), sans_fin(']', 'gauche'), sans_fin('[', 'gauche'), POLE], [{'a': -1, 'm': 1, 'c': 1}] * 5, delay=45)

# --- Objectif 7 : ensemble de définition d'un quotient ------------------------------------------------------------
FIN7 = '\n\nDétermine l\'ensemble de définition de $f$.\n\n$\\mathcal{D}_f=?$'
H7 = 'Pour quelles valeurs de $x$ le dénominateur est-il égal à $0$ ?'
E7 = 'Un quotient existe si son dénominateur n\'est pas nul : on cherche les valeurs interdites.'
NUM = 'Regarde le dénominateur, pas le numérateur : c\'est lui qui ne doit pas être nul.'
INTER = 'Tu as donné les valeurs interdites : l\'ensemble de définition, ce sont toutes les autres.'
SIG = 'Vérifie la solution : remplace $x$ par ta valeur, le dénominateur doit donner $0$.'


def prive(*v):
    return '\\mathbb{R}\\setminus' + ensemble(*v)


def q7(haut, bas, variables, valeurs, erreurs, etape, conditions=None):
    juste = prive(*valeurs) if valeurs else '\\mathbb{R}'
    if valeurs:
        erreurs = erreurs + [err(ensemble(*valeurs), 'Valeurs interdites données', INTER)]
    return variation(DEFF % ('\\dfrac{ %s }{ %s }' % (haut, bas)) + FIN7, variables, [ens(juste, erreurs)], [E7, etape, f'$\\mathcal{{D}}_f={juste}$'], H7, conditions)


ZERO_N = err(prive('{{eval:-k}}'), 'Numérateur annulé', NUM)
modele('O7a-definition-quotient-affine', 'Valeurs interdites d\'un quotient : cas 1', 'Dénominateur ax + b.', '2-326',
       [q7('x{{k;+}}', '{{a}}x{{b;+}}', [var('a', '2..5;±'), var('r', '-6..6!0'), var('b', 'eval:-a*r'), var('k', '1..9;±')], ['{{r}}'], [ZERO_N, err(prive('{{eval:-r}}'), 'Signe', SIG)],
           '${{a}}x{{b;+}}=0$ pour $x={{r}}$.', ['r != -k', 'r != k']),
        q7('x{{k;+}}', '{{a}}x{{b;+}}', [var('a', '2..5'), var('b', '1..9;±'), var('k', '1..9;±')], ['{{eval:-b/a}}'], [ZERO_N, err(prive('{{eval:b/a}}'), 'Signe', SIG)],
           '${{a}}x{{b;+}}=0$ pour $x={{eval:-b/a}}$.', ['mod(b,a) != 0'])],
       [{'a': 3, 'r': 2, 'k': 5}, {'a': 2, 'b': 3, 'k': 5}], delay=60)
UNE = 'Un produit est nul dès que l\'un des facteurs est nul : il manque une valeur interdite.'
modele('O7b-definition-quotient-produit', 'Valeurs interdites d\'un quotient : cas 2', 'Dénominateur produit de deux facteurs.', '2-326',
       [q7('{{k}}', '(x{{p;+}})(x{{q;+}})', [var('k', '2..9'), var('p', '1..9;±'), var('q', '1..9;±')], ['{{eval:min(-p,-q)}}', '{{eval:max(-p,-q)}}'],
           [err(prive('{{p}}', '{{q}}'), 'Signes', SIG), err(prive('{{eval:-p}}'), 'Une seule valeur', UNE)], '$x{{p;+}}=0$ pour $x={{eval:-p}}$ ; $x{{q;+}}=0$ pour $x={{eval:-q}}$.', ['p != q', 'p != -q']),
        q7('x{{k;+}}', 'x(x{{q;+}})', [var('k', '1..9;±'), var('q', '1..9;±')], ['0', '{{eval:-q}}'], [err(prive('{{eval:-q}}'), 'Facteur x oublié', UNE), ZERO_N], '$x=0$, ou bien $x{{q;+}}=0$, c\'est-à-dire $x={{eval:-q}}$.', ['k != q']),
        q7('{{k}}', '({{a}}x{{b;+}})(x{{q;+}})', [var('k', '2..9'), var('a', '2..5'), var('r', '-5..5!0'), var('b', 'eval:-a*r'), var('q', '1..9;±')], ['{{eval:min(r,-q)}}', '{{eval:max(r,-q)}}'],
           [err(prive('{{eval:-r}}', '{{q}}'), 'Signes', SIG), err(prive('{{eval:-q}}'), 'Une seule valeur', UNE)], '${{a}}x{{b;+}}=0$ pour $x={{r}}$ ; $x{{q;+}}=0$ pour $x={{eval:-q}}$.', ['r != -q', 'r != q'])],
       [{'k': 3, 'p': 2, 'q': -5}, {'k': 2, 'q': -5}, {'k': 3, 'a': 2, 'r': 3, 'q': 4}], delay=75)
TOUT = 'Un carré n\'est jamais négatif : le dénominateur peut-il être nul ?'
modele('O7c-definition-quotient-carre', 'Valeurs interdites d\'un quotient : cas 3', 'Dénominateur x² − a² ou x² + c.', '2-326',
       [q7('x{{k;+}}', 'x^2-{{eval:r^2}}', [var('r', '1..10'), var('k', '1..9;±')], ['{{eval:-r}}', '{{r}}'], [err(prive('{{r}}'), 'Valeur négative oubliée', 'Un nombre et son opposé ont le même carré : il manque une valeur interdite.'),
           err('\\mathbb{R}', 'Aucune valeur interdite', 'Cherche les nombres dont le carré vaut ${{eval:r^2}}$.')], '$x^2-{{eval:r^2}}=0$ pour $x^2={{eval:r^2}}$, donc $x=-{{r}}$ ou $x={{r}}$.', ['abs(k) != r']),
        q7('x{{k;+}}', 'x^2+{{eval:r^2}}', [var('r', '1..10'), var('k', '1..9;±')], [], [err(prive('{{eval:-r}}', '{{r}}'), 'Deux valeurs exclues', TOUT), ZERO_N],
           '$x^2$ est positif ou nul, donc $x^2+{{eval:r^2}}$ n\'est jamais nul : aucune valeur interdite.', ['abs(k) != r'])],
       [{'r': 3, 'k': 5}, {'r': 3, 'k': 5}], delay=60)

# --- Objectif 8 : un point est-il sur la courbe ? ------------------------------------------------------------------
C8 = 'Coche les points de $' + CF + '$.'
H8 = 'Pour chaque point, calcule l\'image de l\'abscisse et compare-la à l\'ordonnée.'
ECH = ('Coordonnées échangées', 'La première coordonnée est l\'abscisse : c\'est elle qui remplace $x$.')


def point(x, y):
    return f'$({x}\\,;{y})$'


def f2(x):
    return f'a*({x})^2+b*({x})+c'


modele('O8a-points-second-degre', 'Repérer les points de la courbe d\'une fonction : cas 1', 'Second degré.', '2-331',
       [cocher(DEFC % '{{a}}x^2{{b;+}}x{{c;+}}' + ' ' + C8, [point('{{n}}', '{{eval:%s}}' % f2('n')), point('{{m}}', '{{eval:%s}}' % f2('m')), point('{{y}}', '{{p}}'), point('{{q}}', '{{eval:-a*q^2+b*q+c}}'), point('{{eval:-m}}', '{{eval:%s}}' % f2('m'))],
               [ECH, ('Carré négatif', 'Le carré d\'un nombre négatif est positif : recalcule cette image.'), ('Abscisses opposées', 'Deux abscisses opposées n\'ont pas toujours la même image : recalcule.')],
               [var('a', '2..3;±'), var('b', '2..5;±'), var('c', '1..6;±'), var('n', '-4..-1'), var('q', '-4..-1'), var('m', '1..4'), var('p', '1..3'), var('y', 'eval:' + f2('p'))],
               ['$f({{n}})={{eval:%s}}$ et $f({{m}})={{eval:%s}}$ : ces deux points sont sur la courbe.' % (f2('n'), f2('m')), 'Pour les autres, l\'image de l\'abscisse n\'est pas l\'ordonnée.', '$f({{y}})={{eval:%s}}$ ; $f({{q}})={{eval:%s}}$ ; $f({{eval:-m}})={{eval:%s}}$' % (f2('y'), f2('q'), f2('-m'))],
               H8, ['q != n', 'q != -m', 'n != -m', 'p != m', '%s != p' % f2('y'), 'abs(y) < 13'])],
       [{'a': 2, 'b': -3, 'c': 1, 'n': -1, 'q': -2, 'm': 3, 'p': 2}], noeud=COURBE, delay=90)
PASDEF = ('Valeur interdite', 'Pour cette abscisse, le dénominateur vaut $0$ : il n\'y a pas de point.')
modele('O8b-points-quotient', 'Repérer les points de la courbe d\'une fonction : cas 2', 'Quotient.', '2-331',
       [cocher(DEFC % '\\dfrac{ {{k}} }{x{{c;+}}}' + ' ' + C8, [point('{{eval:u-c}}', '{{eval:k/u}}'), point('{{eval:-v-c}}', '{{eval:-k/v}}'), point('{{eval:k/v}}', '{{eval:v-c}}'), point('{{w}}', '{{eval:k/w}}'), point('{{eval:-c}}', '0')],
               [ECH, ('Terme oublié', 'Au dénominateur, il y a $x{{c;+}}$ et pas seulement $x$.'), PASDEF],
               [var('k', '12|24|36'), var('c', '1..5;±'), var('u', '1|2|3|4|6'), var('v', '1|2|3|4|6'), var('w', '1|2|3|4|6')],
               ['$f({{eval:u-c}})=\\dfrac{ {{k}} }{ {{u}} }={{eval:k/u}}$', '$f({{eval:-v-c}})=\\dfrac{ {{k}} }{ {{eval:-v}} }={{eval:-k/v}}$', 'Ces deux points sont sur la courbe. Pour les autres, l\'image de l\'abscisse n\'est pas l\'ordonnée, ou n\'existe pas.'],
               H8, ['w+c != 0', '(k/v+c)*(v-c) != k', 'u != v']),
        cocher(DEFC % '\\dfrac{ {{k}} }{x}{{c;+}}' + ' ' + C8, [point('{{u}}', '{{eval:k/u+c}}'), point('{{eval:-v}}', '{{eval:c-k/v}}'), point('{{eval:k/v+c}}', '{{v}}'), point('{{w}}', '{{eval:k/w}}'), point('0', '{{c}}')],
               [ECH, ('Terme oublié', 'Après la division, il reste à ajouter ${{c}}$.'), PASDEF],
               [var('k', '12|24|36'), var('c', '1..5;±'), var('u', '1|2|3|4|6'), var('v', '1|2|3|4|6'), var('w', '1|2|3|4|6')],
               ['$f({{u}})=\\dfrac{ {{k}} }{ {{u}} }{{c;+}}={{eval:k/u+c}}$', '$f({{eval:-v}})=\\dfrac{ {{k}} }{ {{eval:-v}} }{{c;+}}={{eval:c-k/v}}$', 'Ces deux points sont sur la courbe. Pour les autres, l\'image de l\'abscisse n\'est pas l\'ordonnée, ou n\'existe pas.'],
               H8, ['k+c*(k/v+c) != v*(k/v+c)', 'u != v'])],
       [{'k': 12, 'c': 1, 'u': 2, 'v': 3, 'w': 4}, {'k': 12, 'c': 1, 'u': 2, 'v': 3, 'w': 4}], noeud=COURBE, delay=90)

# --- Objectif 9 : coordonnée manquante ------------------------------------------------------------------------------
H9 = 'Un point de la courbe vérifie : ordonnée $=f($abscisse$)$.'
SI = 'Le carré d\'un nombre négatif est positif.'
modele('O9a-ordonnee-point', 'Trouver une coordonnée d\'un point de la courbe : cas 1', 'L\'ordonnée.', '2-447',
       [variation(DEFC % '-x^2{{b;+}}x{{c;+}}' + ' Le point $A$ de $' + CF + '$ a pour abscisse ${{n}}$.\n\n$y_A=?$', [var('b', '2..5;±'), var('c', '1..9;±'), var('n', '-4..-1')],
                  [case('{{eval:-n^2+b*n+c}}', [err('{{eval:n^2+b*n+c}}', 'Signe du carré', 'Dans $-x^2$, seul $x$ est au carré : calcule le carré, puis prends son opposé.'), err('{{eval:-n^2-b*n+c}}', 'Signe du produit', 'Vérifie le signe du produit ${{b}}\\times({{n}})$.')])],
                  ['$y_A=f({{n}})=-({{n}})^2{{b;+}}\\times({{n}}){{c;+}}$', '$y_A=-{{eval:n^2}}{{eval:b*n;+}}{{c;+}}={{eval:-n^2+b*n+c}}$'], 'L\'ordonnée de $A$ est l\'image de son abscisse.', distinctes('-n^2+b*n', 'n^2+b*n', '-n^2-b*n')),
        variation(DEFC % '(x{{p;+}})({{a}}x{{q;+}})' + ' Le point $A$ de $' + CF + '$ a pour abscisse ${{n}}$.\n\n$y_A=?$', [var('p', '1..6;±'), var('a', '2|3'), var('q', '1..6;±'), var('n', '-4..-1')],
                  [case('{{eval:(n+p)*(a*n+q)}}', [err('{{eval:n+p+a*n+q}}', 'Somme au lieu du produit', 'Les deux parenthèses se multiplient.'), err('{{eval:(p-n)*(q-a*n)}}', 'Signe de l\'abscisse', 'L\'abscisse est négative : remplace $x$ par ${{n}}$, entre parenthèses.')])],
                  ['$y_A=f({{n}})=({{n}}{{p;+}})({{a}}\\times({{n}}){{q;+}})$', '$y_A={{eval:n+p;()}}\\times{{eval:a*n+q;()}}={{eval:(n+p)*(a*n+q)}}$'], 'L\'ordonnée de $A$ est l\'image de son abscisse.', distinctes('(n+p)*(a*n+q)', 'n+p+a*n+q', '(p-n)*(q-a*n)'))],
       [{'b': 3, 'c': 4, 'n': -2}, {'p': 5, 'a': 2, 'q': 1, 'n': -2}], noeud=COURBE, delay=60)
ORD = 'Tu as calculé l\'image de ${{k}}$ : ici, ${{k}}$ est l\'ordonnée.'
modele('O9b-abscisse-point', 'Trouver une coordonnée d\'un point de la courbe : cas 2', 'L\'abscisse.', '2-447',
       [variation(DEFC % '{{a}}x{{b;+}}' + ' Le point $A$ de $' + CF + '$ a pour ordonnée ${{k}}$.\n\n$x_A=?$', [var('a', '2..9;±'), var('b', '1..9;±'), var('k', '-9..9')],
                  [deci('{{eval:(k-b)/a}}', [err('{{eval:a*k+b}}', 'Image calculée', ORD), err('{{eval:(k+b)/a}}', 'Signe', 'Pour isoler le terme en $x$, fais la même opération des deux côtés.')])],
                  ['On cherche $x$ tel que $f(x)={{k}}$ : ${{a}}x{{b;+}}={{k}}$.', '${{a}}x={{eval:k-b}}$, donc $x_A={{eval:(k-b)/a}}$.'], H9, distinctes('(k-b)/a', 'a*k+b', '(k+b)/a')),
        variation(DEFC % 'x^2{{c;+}}' + ' Le point $A$ de $' + CF + '$ a pour ordonnée ${{k}}$ et son abscisse est négative.\n\n$x_A=?$', [var('r', '1..9'), var('c', '1..9;±'), var('k', 'eval:r^2+c')],
                  [case('{{eval:-r}}', [err('{{r}}', 'Signe de l\'abscisse', 'L\'abscisse cherchée est négative.'), err('{{eval:k^2+c}}', 'Image calculée', ORD)])],
                  ['On cherche $x$ tel que $f(x)={{k}}$ : $x^2{{c;+}}={{k}}$, donc $x^2={{eval:r^2}}$.', 'L\'abscisse est négative : $x_A=-{{r}}$.'], H9, distinctes('-r', 'r', 'k^2+c'))],
       [{'a': 4, 'b': 3, 'k': 1}, {'r': 3, 'c': 2}], noeud=COURBE, delay=60)
H9C = 'Sur l\'axe des ordonnées, $x=0$. Sur l\'axe des abscisses, $y=0$.'
COUPE_Y = '\n\n$' + CF + '$ coupe l\'axe des ordonnées au point $A(0\\,;?)$'
XS = ' et l\'axe des abscisses aux points dont les abscisses forment l\'ensemble $?$.'
SG = 'Vérifie : à cette abscisse, l\'image doit valoir $0$.'
modele('O9c-points-axes', 'Trouver où la courbe coupe les axes', 'Avec la formule de la fonction.', '2-447',
       [variation(DEFC % '{{a}}x{{b;+}}' + COUPE_Y + ' et l\'axe des abscisses au point $B(?\\,;0)$.', [var('a', '2..9;±'), var('b', '1..9;±')],
                  [case('{{b}}', [err('{{a}}', 'Mauvais coefficient', 'Calcule $f(0)$.')]), deci('{{eval:-b/a}}', [err('{{eval:b/a}}', 'Signe', SG)])],
                  ['$f(0)={{b}}$ : $A(0\\,;{{b}})$.', '${{a}}x{{b;+}}=0$ pour $x={{eval:-b/a}}$ : $B({{eval:-b/a}}\\,;0)$.'], H9C, ['a != b']),
        variation(DEFC % '(x{{p;+}})(x{{q;+}})' + COUPE_Y + XS, [var('p', '1..9;±'), var('q', '1..9;±')],
                  [case('{{eval:p*q}}', [err('{{eval:p+q}}', 'Somme au lieu du produit', 'Calcule $f(0)$ : les deux parenthèses se multiplient.')]), ens(ensemble('{{eval:-p}}', '{{eval:-q}}'), [err(ensemble('{{p}}', '{{q}}'), 'Signes', SG)])],
                  ['$f(0)={{p;()}}\\times{{q;()}}={{eval:p*q}}$ : $A(0\\,;{{eval:p*q}})$.', '$(x{{p;+}})(x{{q;+}})=0$ pour $x={{eval:-p}}$ ou $x={{eval:-q}}$.'], H9C, ['p != q', 'p != -q', 'p*q != p+q']),
        variation(DEFC % 'x^2-{{eval:r^2}}' + COUPE_Y + XS, [var('r', '1..10')],
                  [case('{{eval:-r^2}}', [err('{{eval:r^2}}', 'Signe', 'Calcule $f(0)$ : attention au signe.')]), ens(ensemble('{{eval:-r}}', '{{r}}'), [err(ensemble('{{r}}'), 'Valeur négative oubliée', 'Un nombre et son opposé ont le même carré : il en manque une.')])],
                  ['$f(0)=-{{eval:r^2}}$ : $A(0\\,;-{{eval:r^2}})$.', '$x^2-{{eval:r^2}}=0$ pour $x^2={{eval:r^2}}$, donc $x=-{{r}}$ ou $x={{r}}$.'], H9C)],
       [{'a': 4, 'b': 3}, {'p': 2, 'q': -5}, {'r': 3}], noeud=COURBE, delay=75)

# --- Objectif 10 : au-dessus, sur ou en dessous -----------------------------------------------------------------------
POS = ['au-dessus de $' + CF + '$', 'sur $' + CF + '$', 'en dessous de $' + CF + '$']
COMP = ['plus grande que', 'égale à', 'plus petite que']


def place(formule, calcul, valeur, variables, r):
    ecart = ['+t', '', '-t'][r]
    noms = ['Au-dessus', 'Sur', 'En dessous']
    message = ['Compare les ordonnées en faisant attention aux signes.', 'Recalcule l\'image de l\'abscisse de $M$ : est-elle égale à son ordonnée ?', 'Compare les ordonnées en faisant attention aux signes.']
    if r == 1:
        message = ['Recalcule l\'image de l\'abscisse de $M$, puis compare.'] * 3
    return qcm(DEFC % formule + '\n\nLe point $M({{n}}\\,;{{y}})$ est :', POS, r, {j: (noms[j], message[j]) for j in range(3) if j != r}, variables + [var('w', 'eval:' + valeur), var('t', '1..3'), var('y', 'eval:w' + ecart)],
               [f'Le point de la courbe d\'abscisse ${{{{n}}}}$ a pour ordonnée $f({{{{n}}}})={calcul}={{{{w}}}}$.', f'L\'ordonnée de $M$, ${{{{y}}}}$, est {COMP[r]} ${{{{w}}}}$ : $M$ est {POS[r]}.'],
               'Quel point de la courbe a la même abscisse que $M$ ? Compare les ordonnées.', ['w < -3'])


A10 = ('x^2{{b;+}}x{{c;+}}', '{{if:n<0|({{n}})|{{n}}}}^2{{b;+}}\\times{{if:n<0|({{n}})| {{n}}}}{{c;+}}', 'n^2+b*n+c', [var('b', '2..6;±'), var('c', '-12..-1'), var('n', '-4..4!0')])
B10 = ('{{c}}-x^2', '{{c}}-({{n}})^2', 'c-n^2', [var('c', '1..9'), var('n', '-6..-3')])
modele('O10a-position-point', 'Placer un point par rapport à une courbe, par le calcul', 'Courbe qui n\'est pas une droite, ordonnées négatives.', '2-331',
       [place(*x, r) for x in (A10, B10) for r in range(3)], [{'b': 2, 'c': -8, 'n': -2, 't': 2}] * 3 + [{'c': 5, 'n': -4, 't': 2}] * 3, noeud=COURBE, delay=60)
