"""Écrit les 7 modèles neufs du groupe « Suites arithmétiques » (objectifs 1, 4, 6 et 7).

Usage : python3 docs/wip/questions/objectifs-1gen-lineaire/g1.py scripts/questions/1gen-objectifs-lineaire-suites
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], AR, G)

# --- Objectif 1 : reconnaître ------------------------------------------------------------------------
C1 = 'Coche les suites arithmétiques.'
H1 = 'Une suite est arithmétique quand on ajoute toujours le même nombre pour passer d\'un terme au suivant.'
A, B, C = var('a', '2..9'), var('b', '2..9'), var('c', '2..5')
modele('O1a-reconnaitre-formules', 'Repérer les suites arithmétiques : cas 1', 'Formules explicites, notation u(n).', '1GEN-013',
       [cocher(C1, ['$u(n)={{a}}-{{b}}n$', '$u(n)={{c}}n+{{b}}$', '$u(n)=n^2+{{b}}$', '$u(n)=\\dfrac{ {{b}} }{n+1}$', '$u(n)={{c}}^n$'],
               [('Carré', 'Avec $n^2$, l\'écart entre deux termes change.'), ('n au dénominateur', 'Avec $n$ au dénominateur, l\'écart entre deux termes change.'),
                ('Puissance', 'Calcule trois termes : l\'écart change.')], [A, B, C],
               ['$u(n)={{a}}-{{b}}n$ : quand $n$ augmente de $1$, on ajoute $-{{b}}$. $u(n)={{c}}n+{{b}}$ : on ajoute ${{c}}$.', 'Pour les autres, l\'écart entre deux termes qui se suivent change.'], H1),
        cocher(C1, ['$u(n)=\\dfrac{n}{ {{c}} }+{{a}}$', '$u(n)={{b}}(n+{{a}})$', '$u(n)=n(n+{{a}})$', '$u(n)={{a}}+{{c}}^n$', '$u(n)={{b}}-n^2$'],
               [('Produit', 'Développe : il y a un terme en $n^2$.'), ('Puissance', 'Calcule trois termes : l\'écart change.'), ('Carré', 'Avec $n^2$, l\'écart entre deux termes change.')], [A, B, C],
               ['$u(n)=\\dfrac{n}{ {{c}} }+{{a}}$ : on ajoute $\\dfrac{1}{ {{c}} }$ à chaque fois.', '$u(n)={{b}}(n+{{a}})={{b}}n+{{eval:a*b}}$ : on ajoute ${{b}}$ à chaque fois.', 'Pour les autres, l\'écart entre deux termes qui se suivent change.'], H1)],
       [{'a': 7, 'b': 3, 'c': 2}] * 2, noeud=DEF, delay=60)
modele('O1b-reconnaitre-recurrences', 'Repérer les suites arithmétiques : cas 2', 'Relations de récurrence, notation u(n).', '1GEN-013',
       [cocher(C1, ['$u(0)={{b}}$ et $u(n+1)=u(n)-{{a}}$', '$u(0)={{a}}$ et $u(n+1)=u(n)+0{,}5$', '$u(0)={{a}}$ et $u(n+1)=u(n)+n$', '$u(0)={{b}}$ et $u(n+1)={{c}}u(n)$', '$u(0)={{b}}$ et $u(n+1)={{c}}u(n)+{{a}}$'],
               [('Ajout variable', 'Le nombre ajouté, $n$, change à chaque étape.'), ('Multiplication', 'Ici, on multiplie : l\'écart entre deux termes change.'), ('Multiplication et ajout', 'Le terme est aussi multiplié : l\'écart change.')], [A, B, C],
               ['$u(n+1)=u(n)-{{a}}$ : raison $-{{a}}$. $u(n+1)=u(n)+0{,}5$ : raison $0{,}5$.', 'Dans les autres, ce qu\'on ajoute au terme change à chaque étape.'], H1),
        cocher(C1, ['$u(0)={{a}}$ et $u(n+1)-u(n)={{b}}$', '$u(0)={{b}}$ et $u(n+1)={{c}}+u(n)$', '$u(0)={{b}}$ et $u(n+1)={{a}}-u(n)$', '$u(0)={{a}}$ et $u(n+1)=u(n)+n^2$', '$u(0)={{b}}$ et $u(n+1)=\\dfrac{u(n)}{ {{c}} }$'],
               [('Signe devant le terme', 'Le terme est précédé du signe moins : calcule les premiers termes.'), ('Ajout variable', 'Le nombre ajouté change à chaque étape.'), ('Division', 'Ici, on divise : l\'écart entre deux termes change.')], [A, B, C],
               ['$u(n+1)-u(n)={{b}}$ : raison ${{b}}$. $u(n+1)={{c}}+u(n)$ : raison ${{c}}$.', 'Dans les autres, l\'écart entre deux termes change.'], H1, ['a != 2*b'])],
       [{'a': 7, 'b': 3, 'c': 2}] * 2, noeud=DEF, delay=60)

# --- Objectif 4 : n'importe quel terme ---------------------------------------------------------------
R4 = '\n\n$u({{k}})=?$'
H4 = 'Remplace $n$ par ${{k}}$ dans la formule.'


def explicite(formule, calcul, conditions=()):
    return variation(suite(formule) + R4, [var('b', '2..40'), var('r', '2..9;±'), var('k', '12..40')],
                     [case('{{eval:b+k*r}}', [err('{{eval:b-k*r}}', 'Signe', 'Garde le signe du nombre qui multiplie $n$.'),
                                              err('{{eval:(b+r)*k}}', 'Priorité', 'La multiplication se fait avant l\'addition.'),
                                              err('{{eval:k*r}}', 'Nombre seul oublié', 'Tu as oublié le nombre ${{b}}$ de la formule.')])],
                     [calcul], H4, ['b+k*r != 0', 'b != r', 'b+r != 0', '(b+r)*k != b-k*r', '2*b != 0', 'abs(b) != abs(2*k*r)'] + list(conditions))


modele('O4a-terme-par-la-formule', 'Trouver un terme éloigné : cas 1', 'Par la formule explicite.', '1GEN-018',
       [explicite('{{b}}{{r;+}}n', '$u({{k}})={{b}}{{r;+}}\\times{{k}}={{eval:b+k*r}}$.'),
        explicite('{{r}}n+{{b}}', '$u({{k}})={{r}}\\times{{k}}+{{b}}={{eval:b+k*r}}$.')],
       [{'b': 7, 'r': -3, 'k': 20}, {'b': 5, 'r': 4, 'k': 15}], delay=45)


def par_recurrence(rang, pas, etape, manque):
    return variation(recurrence('{{a}}', 'u(n){{r;+}}', rang) + R4, [var('a', '1..30;±'), var('r', '2..9;±'), var('k', '15..40')],
                     [case('{{eval:a+%s*r}}' % pas, [err('{{eval:a+(%s)*r}}' % manque, 'Nombre de pas', 'De $u(%d)$ à $u({{k}})$, combien de fois ajoute-t-on la raison ?' % rang),
                                                     err('{{eval:%s*r}}' % pas, 'Premier terme oublié', 'Tu as oublié de partir de $u(%d)$.' % rang),
                                                     err('{{eval:a-%s*r}}' % pas, 'Signe', 'Garde le signe du nombre ajouté.')])],
                     ['La suite est arithmétique de raison ${{r}}$. De $u(%d)$ à $u({{k}})$, on ajoute ${{eval:%s}}$ fois la raison.' % (rang, pas), etape],
                     'Combien de fois ajoute-t-on ${{r}}$ pour passer de $u(%d)$ à $u({{k}})$ ?' % rang,
                     distinctes('a+(%s)*r' % manque, '%s*r' % pas, 'a-%s*r' % pas, 'a+%s*r' % pas))


modele('O4b-terme-par-recurrence', 'Trouver un terme éloigné : cas 2', 'Par la relation de récurrence, rang éloigné.', '1GEN-049',
       [par_recurrence(0, 'k', '$u({{k}})={{a}}+{{k}}\\times{{r;()}}={{eval:a+k*r}}$.', 'k-1'),
        par_recurrence(1, '(k-1)', '$u({{k}})={{a}}+{{eval:k-1}}\\times{{r;()}}={{eval:a+(k-1)*r}}$.', 'k')],
       [{'a': 7, 'r': -3, 'k': 20}, {'a': 12, 'r': 4, 'k': 16}], delay=60)

# --- Objectif 6 : placer --------------------------------------------------------------------------------
LETTRES = 'ABCD'


def placer(definition, variables, etape, depart=0, conditions=()):
    rangs = [depart + i for i in range(4)]
    noms = ' ; '.join('%s=(%d ; {{t%d}})' % (LETTRES[i], n, i) for i, n in enumerate(rangs))
    return variation(
        definition + '\n\nPlace les points $A$, $B$, $C$ et $D$ qui représentent $u(%d)$, $u(%d)$, $u(%d)$ et $u(%d)$.\n\n' % tuple(rangs)
        + courbe(('-1 ; 5', '-10 ; 10'), 'placer: ' + noms, 'Repère gradué de 1 en 1 : de −1 à 5 en abscisse, de −10 à 10 en ordonnée.'),
        variables, [], [etape + ' : ' + ', '.join('$u(%d)={{t%d}}$' % (n, i) for i, n in enumerate(rangs)) + '.',
                        'Le point d\'abscisse $n$ a pour ordonnée $u(n)$ : ' + ', '.join('$%s(%d\\,;{{t%d}})$' % (LETTRES[i], n, i) for i, n in enumerate(rangs)) + '. Les points sont alignés.'],
        'Calcule d\'abord les quatre termes. Le rang se lit en abscisse, le terme en ordonnée.', ['abs(t%d) <= 9' % i for i in range(4)] + list(conditions))


def specs6(vi, donnees, t, depart=0, faux=None):
    v = {**donnees, **{'t%d' % i: x for i, x in enumerate(t)}}
    p = ['%d;%d' % (depart + i, x) for i, x in enumerate(t)]
    decale = ['%d;%d' % (depart + i, x + t[1] - t[0]) for i, x in enumerate(t)]
    return [spec('juste', vi, p, 'correct', v), spec('décalage d\'un rang', vi, decale, 'incorrect', v),
            spec('abscisse et ordonnée échangées', vi, p[:3] + ['%d;%d' % (t[3], depart + 3)], 'incorrect', v)]


T = [var('t%d' % i, 'eval:a+%d*r' % i) for i in range(4)]
AR6 = [var('a', '1..8;±'), var('r', '2..4;±')]
modele('O6a-placer-formule', 'Représenter quatre termes d\'une suite : cas 1', 'Formule explicite.', '1GEN-019',
       [placer(suite('{{a}}{{r;+}}n'), AR6 + T, 'On remplace $n$ par $0$, $1$, $2$, puis $3$'),
        placer(suite('{{r}}(n{{c;+}})'), [var('r', '2..3;±'), var('c', '1..4;±')] + [var('t%d' % i, 'eval:r*(c+%d)' % i) for i in range(4)],
               'On remplace $n$ par $0$, $1$, $2$, puis $3$')],
       [{'a': 7, 'r': -3}, {'r': 2, 'c': -4}],
       specs6(0, {'a': 7, 'r': -3}, [7, 4, 1, -2]) + specs6(1, {'r': 2, 'c': -4}, [-8, -6, -4, -2]), noeud=GRAPHE, delay=90)
modele('O6b-placer-recurrence', 'Représenter quatre termes d\'une suite : cas 2', 'Relation de récurrence.', '1GEN-019',
       [placer(recurrence('{{a}}', 'u(n){{r;+}}'), AR6 + T, 'On ajoute ${{r}}$ à chaque fois'),
        placer(recurrence('{{a}}', 'u(n){{r;+}}', 1), AR6 + T, 'On ajoute ${{r}}$ à chaque fois', 1)],
       [{'a': -5, 'r': 3}, {'a': 6, 'r': -4}],
       specs6(0, {'a': -5, 'r': 3}, [-5, -2, 1, 4]) + specs6(1, {'a': 6, 'r': -4}, [6, 2, -2, -6], 1), noeud=GRAPHE, delay=90)

# --- Objectif 7 : du nuage à la formule ---------------------------------------------------------------------
NUAGE = courbe(('-1 ; 6', '-7 ; 11'), 'u(n) = {{b}}+({{r}})*n pour n de 1 à 5   bleu',
               'Nuage de cinq points alignés, d\'abscisses 1 à 5 ; le premier est (1 ; {{t}}), le deuxième (2 ; {{eval:t+r}}).')
modele('O7a-nuage-vers-formule', 'Écrire la formule d\'une suite à partir de son nuage de points', 'Nuage qui commence au rang 1.', '1GEN-050',
       [variation('La suite arithmétique $u$ commence au rang $1$. Voici ses premiers termes : le point d\'abscisse $n$ a pour ordonnée $u(n)$.\n\n' + NUAGE + '\n\nEn fonction de $n$ : $u(n)=?$',
                  [var('t', '-6..10'), var('r', '2..3;±'), var('b', 'eval:t-r')],
                  [case('{{b}}{{r;+}}n', [err('{{t}}{{r;+}}n', 'u(1) pris pour u(0)', 'Le premier point a pour abscisse $1$, pas $0$ : vérifie ta formule avec lui.'),
                                          err('{{r}}{{b;+}}n', 'Nombres échangés', 'C\'est la raison qui multiplie $n$.'),
                                          err('{{eval:t+r}}{{eval:-r;+}}n', 'Sens', 'Regarde si les points montent ou descendent.')])],
                  ['On lit $u(1)={{t}}$ et $u(2)={{eval:t+r}}$ : la raison est ${{r}}$.', 'On revient d\'un rang : ${{t}}-{{r;()}}={{b}}$, donc $u(n)={{b}}{{r;+}}n$.'],
                  'Lis la raison, puis cherche ce que vaudrait $u(0)$.',
                  ['t+4*r >= -6', 't+4*r <= 10', 'b != 0', 't != 0', 't+r != 0', 'b != r', 't != r', 'b != -r'])],
       [[{'t': 1, 'r': 2}, {'t': 9, 'r': -3}]], [spec('forme non développée', 0, ['9-3(n-1)'], 'correct', {'t': 9, 'r': -3, 'b': 12})], noeud=GRAPHE, delay=75)
