"""Écrit les 19 modèles neufs des objectifs « Graphique, variations et limite » (7 à 13) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».
Même question et mêmes choix dans tous les cas d'un objectif ; le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-suites-variations.py scripts/questions/1spe-objectifs-suites-variations
"""
import sys

from objectifs_suites_commun import GEN, case, err, groupe, qcm, spec, suite, var, variation

GRAPHE, SENS, LIMITE = GEN + ' > représentation graphique', GEN + ' > sens de variation', 'Suites > Limites de suites > définition'
modele = groupe(sys.argv[1], SENS)
ET = ' et, pour tout entier naturel $n$, '


def recurrence(u0, relation):
    return f'La suite $(u_n)$ est définie par $u_0={u0}${ET}$u_{{n+1}}={relation}$.'


# --- Objectif 7 : placer -------------------------------------------------------------------------
def placer(definition, variables, conditions, etape, hint):
    return variation(
        definition + '\n\nPlace les points $A$, $B$, $C$ et $D$ qui représentent $u_0$, $u_1$, $u_2$ et $u_3$.\n\n'
        '```courbe\nx: -1 ; 4\ny: -10 ; 10\ngrille: 1 ; 1\nplacer: A=(0 ; {{t0}}) ; B=(1 ; {{t1}}) ; C=(2 ; {{t2}}) ; D=(3 ; {{t3}})\n'
        'taille: moyenne\ndescription: Repère gradué de 1 en 1 : de −1 à 4 en abscisse, de −10 à 10 en ordonnée.\n```',
        variables, [], [etape, 'Le point d\'abscisse $n$ a pour ordonnée $u_n$ : $A(0\\,;{{t0}})$, $B(1\\,;{{t1}})$, $C(2\\,;{{t2}})$, $D(3\\,;{{t3}})$.'],
        hint, conditions + ['abs(t%d) <= 9' % i for i in range(4)])


VAL = '$u_0={{t0}}$, $u_1={{t1}}$, $u_2={{t2}}$, $u_3={{t3}}$.'
H7 = 'Calcule d\'abord les quatre termes. Le rang se lit en abscisse, le terme en ordonnée.'


def specs7(vi, donnees, t, faux):
    v = {**donnees, **{'t%d' % i: x for i, x in enumerate(t)}}
    return [spec('juste', vi, ['%d;%d' % (i, x) for i, x in enumerate(t)], 'correct', v),
            spec('un terme faux', vi, ['%d;%d' % (i, x) for i, x in enumerate(faux)], 'incorrect', v)]


modele('O7a-placer-explicite', 'Placer quatre termes d\'une suite : cas 1', 'Formule explicite.', '1SPE-221',
       [placer(suite('n^2{{b;+}}n{{c;+}}'), [var('b', '-5..2'), var('c', '-6..6')] + [var('t%d' % i, 'eval:%d+%d*b+c' % (i * i, i)) for i in range(4)],
               ['b != 0', 'c != 0'], 'On remplace $n$ par $0$, $1$, $2$, puis $3$ : ' + VAL, H7),
        placer(suite('{{c}}{{if:a>0|+|-}}2^n'), [var('a', '-1|1'), var('c', '1..8;±')] + [var('t%d' % i, 'eval:c+%d*a' % 2 ** i) for i in range(4)],
               [], 'On remplace $n$ par $0$, $1$, $2$, puis $3$, avec $2^0=1$ : ' + VAL, H7)],
       [{'b': -3, 'c': 1}, {'a': 1, 'c': -4}],
       specs7(0, {'b': -3, 'c': 1}, [1, -1, -1, 1], [1, 5, 11, 1]) + specs7(1, {'a': 1, 'c': -4}, [-3, -2, 0, 4], [-4, -2, 0, 4]), noeud=GRAPHE, delay=90)
modele('O7b-placer-recurrence', 'Placer quatre termes d\'une suite : cas 2', 'Relation de récurrence.', '1SPE-221',
       [placer(recurrence('{{a}}', '{{b}}u_n{{c;+}}'),
               [var('a', '-4..4'), var('b', '-2|-1|2'), var('c', '1..6;±'), var('t0', 'eval:a')] + [var('t%d' % i, 'eval:b*t%d+c' % (i - 1)) for i in (1, 2, 3)],
               ['t1 != t0'], 'On calcule les termes un par un, chacun à partir du précédent : ' + VAL, H7),
        placer(recurrence('{{a}}', 'u_n{{b;+}}n{{c;+}}'),
               [var('a', '-8..8'), var('b', '1..3;±'), var('c', '1..5;±'), var('t0', 'eval:a')] + [var('t%d' % i, 'eval:t%d+%d*b+c' % (i - 1, i - 1)) for i in (1, 2, 3)],
               [], 'On calcule les termes un par un, avec $n$ égal à $0$, puis $1$, puis $2$ : ' + VAL, H7)],
       [{'a': 2, 'b': 2, 'c': -3}, {'a': -5, 'b': 2, 'c': 1}],
       specs7(0, {'a': 2, 'b': 2, 'c': -3}, [2, 1, -1, -5], [2, 1, 3, 5]) + specs7(1, {'a': -5, 'b': 2, 'c': 1}, [-5, -4, -1, 4], [-5, -2, 3, 9]), noeud=GRAPHE, delay=90)


# --- Objectif 9 : nuage et formule ------------------------------------------------------------------
def nuage(definition, fenetre, desc='Nuage de points : le rang en abscisse, le terme en ordonnée.', taille='petite', retrait=''):
    lignes = ['```courbe', *fenetre.split('\n'), definition, 'taille: ' + taille, 'description: ' + desc, '```']
    return ('\n' + retrait).join(lignes)


def nuages(definitions, fenetre):
    return '````choix\n' + ''.join('- ' + nuage(d, fenetre, retrait='  ') + '\n' for d in definitions) + '````'


F1, F2 = 'x: -1 ; 4\ny: -11 ; 11\ngrille: 1 ; 1', 'x: -1 ; 4\ny: -12 ; 12\ngrille: 1 ; 2'
Q9 = '\n\nLe nuage de points qui représente ses premiers termes est :\n\n'
modele('O9a-formule-vers-nuage', 'Choisir le nuage de points d\'une suite', 'Formule → nuage.', '1SPE-221',
       [variation(suite('{{r}}n{{a;+}}') + Q9 + nuages(['u(n) = {{a}}+({{r}})*n pour n de 0 à 3   bleu', 'u(n) = {{a}}-({{r}})*n pour n de 0 à 3   bleu',
                                                       'u(n) = -({{a}})+({{r}})*n pour n de 0 à 3   bleu',
                                                       'u(n) = -({{a}})-({{r}})*n pour n de 0 à 3   bleu'], F1),
                  [var('r', '-2|-1|1|2'), var('a', '1..4;±')],
                  [case('0', [err('1', 'Sens', 'Regarde le signe du nombre devant $n$ : les termes augmentent-ils ou diminuent-ils ?'),
                              err('2', 'Premier terme', 'Vérifie le premier terme : c\'est le point d\'abscisse $0$.'),
                              err('3', 'Sens et premier terme', 'Vérifie le premier terme, puis le sens dans lequel vont les points.')])],
                  ['$u_0={{a}}$ : le premier point a pour ordonnée ${{a}}$.', 'D\'un point au suivant, on {{if:r>0|monte|descend}} de ${{eval:abs(r)}}$.'],
                  'Calcule $u_0$ et $u_1$, puis cherche-les sur les nuages.'),
        variation(suite('{{c}}{{s;+}}n^2') + Q9 + nuages(['u(n) = {{c}}+({{s}})*n^2 pour n de 0 à 3   bleu', 'u(n) = {{c}}-({{s}})*n^2 pour n de 0 à 3   bleu',
                                                          'u(n) = {{c}}+({{s}})*2*n pour n de 0 à 3   bleu', 'u(n) = {{c}}-({{s}})*2*n pour n de 0 à 3   bleu'], F2),
                  [var('s', '-1|1'), var('c', '-2|2')],
                  [case('0', [err('1', 'Signe du carré', 'Regarde le signe devant $n^2$.'),
                              err('2', 'Double au lieu du carré', 'Ces points sont alignés : le carré de $n$ n\'est pas le double de $n$.'),
                              err('3', 'Double au lieu du carré', 'Ces points sont alignés : le carré de $n$ n\'est pas le double de $n$.')])],
                  ['$u_0={{c}}$, $u_1={{eval:c+s}}$, $u_2={{eval:c+4*s}}$, $u_3={{eval:c+9*s}}$.', 'Les points s\'écartent de plus en plus : ils ne sont pas alignés.'],
                  'Calcule $u_1$, $u_2$ et $u_3$, puis cherche-les sur les nuages.')],
       [{'r': 2, 'a': -3}, {'s': 1, 'c': -2}], noeud=GRAPHE, delay=60)
Q9R = '\n\nCette suite est définie par :'
LE = 'Le nuage de points représente les premiers termes d\'une suite $(u_n)$.\n\n'
modele('O9b-nuage-vers-recurrence', 'Choisir la relation de récurrence d\'un nuage', 'Nuage → récurrence.', '1SPE-221',
       [qcm(LE + nuage('u(n) = {{a}}+({{r}})*n pour n de 0 à 4   bleu', 'x: -1 ; 5\ny: -10 ; 10\ngrille: 1 ; 1', taille='moyenne') + Q9R,
            ['$u_0={{a}}$ et $u_{n+1}=u_n{{r;+}}$', '$u_0={{a}}$ et $u_{n+1}={{r}}u_n$', '$u_0={{a}}$ et $u_{n+1}=u_n{{eval:-r;+}}$', '$u_0={{eval:a+r}}$ et $u_{n+1}=u_n{{r;+}}$'], 0,
            {1: ('Multiplication', 'Les points sont alignés : on ajoute toujours le même nombre.'), 2: ('Sens', 'Regarde si les points montent ou descendent.'),
             3: ('Premier terme', 'Le premier terme est l\'ordonnée du point d\'abscisse $0$.')},
            [var('a', '1..5;±'), var('r', '-3|-2|2|3')], ['Le point d\'abscisse $0$ donne $u_0={{a}}$.', 'D\'un point au suivant, on {{if:r>0|monte|descend}} de ${{eval:abs(r)}}$ : $u_{n+1}=u_n{{r;+}}$.'],
            'Lis $u_0$, puis regarde comment on passe d\'un point au suivant.', ['abs(a+4*r) <= 9', 'a+r != 0'], melanger=True),
        qcm(LE + nuage('u(0) = {{a}} ; u(n+1) = 2*u(n)-({{c}}) pour n de 0 à 3   bleu', 'x: -1 ; 4\ny: -1 ; 12\ngrille: 1 ; 1', taille='moyenne') + Q9R,
            ['$u_0={{a}}$ et $u_{n+1}=2u_n-{{c}}$', '$u_0={{a}}$ et $u_{n+1}=u_n+1$', '$u_0={{a}}$ et $u_{n+1}=2u_n+{{c}}$', '$u_0={{eval:a+1}}$ et $u_{n+1}=2u_n-{{c}}$'], 0,
            {1: ('Un seul écart vérifié', 'Vérifie aussi le passage de $u_1$ à $u_2$.'), 2: ('Signe', 'Calcule $u_1$ avec cette relation, puis compare avec le nuage.'),
             3: ('Premier terme', 'Le premier terme est l\'ordonnée du point d\'abscisse $0$.')},
            [var('a', '2..4'), var('c', 'eval:a-1')], ['On lit $u_0={{a}}$, $u_1={{eval:a+1}}$, $u_2={{eval:a+3}}$, $u_3={{eval:a+7}}$.', '$2\\times{{a}}-{{c}}={{eval:a+1}}$ et $2\\times{{eval:a+1}}-{{c}}={{eval:a+3}}$ : la relation est $u_{n+1}=2u_n-{{c}}$.'],
            'Lis les quatre termes, puis essaie chaque relation.', melanger=True)],
       [{'a': 4, 'r': -3}, {'a': 3}], noeud=GRAPHE, delay=60)

# --- Objectif 10 : sens de variation -----------------------------------------------------------------
SENS3 = ['croissante', 'décroissante', 'ni croissante, ni décroissante']
Q10 = '\n\nLa suite $(u_n)$ est :'
H10 = 'Choisis une méthode : le signe de $u_{n+1}-u_n$, le quotient comparé à $1$, ou une fonction.'


def sens(definition, juste, variables, etapes, conditions=None, contraire='Vérifie le signe : la suite varie dans l\'autre sens.',
         ni='Regarde le résultat pour tous les entiers $n$ : le sens ne change jamais.'):
    erreurs = {0: ('Croissante', contraire), 1: ('Décroissante', contraire), 2: ('Ni l\'une ni l\'autre', ni)}
    del erreurs[juste]
    return qcm(definition + Q10, SENS3, juste, erreurs, variables, etapes, H10, conditions)


DEP1 = 'pour tout entier $n\\geqslant1$'
T10 = 'Étudier le sens de variation d\'une suite : cas %d'
A9 = var('a', '1..9')
modele('O10a-sens-carre', T10 % 1, 'Formule avec n².', '1SPE-219',
       [sens(suite('n^2{{b;+}}n-{{c}}'), 0, [var('b', '1..9'), var('c', '10..40')], ['$u_{n+1}-u_n=2n+1{{b;+}}=2n{{eval:b+1;+}}$.', 'C\'est positif pour tout entier naturel $n$ : la suite est croissante.']),
        sens(suite('-n^2-{{b}}n+{{c}}'), 1, [var('b', '1..9'), var('c', '10..40')], ['$u_{n+1}-u_n=-2n-1-{{b}}=-2n-{{eval:b+1}}$.', 'C\'est négatif pour tout entier naturel $n$ : la suite est décroissante.'])],
       [{'b': 3, 'c': 20}, {'b': 3, 'c': 20}], delay=90, level=2)
modele('O10b-sens-recurrence', T10 % 2, 'Récurrence uₙ₊₁ = uₙ + ….', '1SPE-219',
       [sens(recurrence('-{{a}}', 'u_n+n^2+{{c}}'), 0, [A9, var('c', '1..9')], ['$u_{n+1}-u_n=n^2+{{c}}$.', 'C\'est positif pour tout entier naturel $n$ : la suite est croissante.']),
        sens(recurrence('{{a}}', 'u_n-{{b}}n-{{c}}'), 1, [A9, var('b', '2..5'), var('c', '1..9')], ['$u_{n+1}-u_n=-{{b}}n-{{c}}$.', 'C\'est négatif pour tout entier naturel $n$ : la suite est décroissante.']),
        sens(recurrence('{{a}}', 'u_n-{{q}}^n'), 1, [A9, var('q', '2..5')], ['$u_{n+1}-u_n=-{{q}}^n$.', '${{q}}^n$ est positif, donc la différence est négative : la suite est décroissante.'])],
       [{'a': 4, 'c': 2}, {'a': 4, 'b': 3, 'c': 2}, {'a': 4, 'q': 3}], delay=60)
modele('O10c-sens-puissance', T10 % 3, 'Quotient avec une puissance.', '1SPE-219',
       [sens(suite('\\dfrac{n}{ {{k}}^n}', DEP1), 1, [var('k', '3..9')], ['Tous les termes sont strictement positifs et $\\dfrac{u_{n+1}}{u_n}=\\dfrac{n+1}{ {{k}}n}$.', '$n+1\\leqslant2n<{{k}}n$ : le quotient est inférieur à $1$, la suite est décroissante.']),
        sens(suite('\\dfrac{ {{k}}^n}{n}', DEP1), 0, [var('k', '3..9')], ['Tous les termes sont strictement positifs et $\\dfrac{u_{n+1}}{u_n}=\\dfrac{ {{k}}n}{n+1}$.', '${{k}}n>2n\\geqslant n+1$ : le quotient est supérieur à $1$, la suite est croissante.'])],
       [{'k': 3}, {'k': 3}], delay=90, level=2)
modele('O10d-sens-fonction', T10 % 4, 'Fonction associée : racine carrée, inverse.', '1SPE-219',
       [sens(suite('\\sqrt{ {{a}}n+{{c}} }'), 0, [var('a', '2..9'), var('c', '1..9')], ['${{a}}n+{{c}}$ augmente avec $n$, et la fonction racine carrée est croissante.', 'La suite est croissante.']),
        sens(suite('\\dfrac{ {{k}} }{n+{{c}}}'), 1, [var('k', '2..9'), var('c', '1..9')], ['$n+{{c}}$ est positif et augmente avec $n$, et la fonction inverse est décroissante sur $]0\\,;+\\infty[$.', 'Comme ${{k}}$ est positif, la suite est décroissante.']),
        sens(suite('{{k}}-\\sqrt{n+{{c}}}'), 1, [var('k', '2..9'), var('c', '1..9')], ['La fonction racine carrée est croissante, donc $\\sqrt{n+{{c}}}$ augmente avec $n$.', 'On le retranche à ${{k}}$ : la suite est décroissante.']),
        sens(suite('{{k}}-\\dfrac{1}{n+{{c}}}'), 0, [var('k', '2..9'), var('c', '1..9')], ['La fonction inverse est décroissante sur $]0\\,;+\\infty[$, donc $\\dfrac{1}{n+{{c}}}$ diminue quand $n$ augmente.', 'On le retranche à ${{k}}$ : la suite est croissante.'])],
       [{'a': 3, 'c': 2}] + [{'k': 5, 'c': 2}] * 3, delay=60)
NI = 'Vérifie sur plusieurs termes : le sens change.'


def ni(definition, variables, etapes, conditions=None):
    return qcm(definition + Q10, SENS3, 2, {0: ('Croissante', NI), 1: ('Décroissante', NI)}, variables, etapes, H10, conditions)


modele('O10e-sens-ni-ni', T10 % 5, 'Ni croissante, ni décroissante.', '1SPE-219',
       [ni(suite('n^2-{{b}}n+{{c}}'), [var('b', '4..12'), var('c', '1..20')], ['$u_{n+1}-u_n=2n+1-{{b}}=2n{{eval:1-b;+}}$ : négatif pour $n=0$, positif quand $n$ est grand.', 'La suite n\'est ni croissante, ni décroissante.']),
        ni(suite('{{c}}{{b;+}}\\times(-1)^n'), [var('b', '2..9;±'), var('c', '10..20')], ['$u_0={{eval:c+b}}$, $u_1={{eval:c-b}}$, $u_2={{eval:c+b}}$ : les termes montent et descendent tour à tour.', 'La suite n\'est ni croissante, ni décroissante.']),
        ni(recurrence('{{c}}', 'u_n+n-{{b}}'), [var('b', '2..9'), var('c', '1..20')], ['$u_{n+1}-u_n=n-{{b}}$ : négatif pour $n<{{b}}$, positif pour $n>{{b}}$.', 'La suite n\'est ni croissante, ni décroissante.'])],
       [{'b': 6, 'c': 4}, {'b': 3, 'c': 12}, {'b': 4, 'c': 7}], delay=90, level=2)

# --- Objectif 11 : la méthode la plus rapide ------------------------------------------------------------
METHODES = ['étudier le signe de $u_{n+1}-u_n$', 'comparer $\\dfrac{u_{n+1}}{u_n}$ à $1$', 'étudier les variations d\'une fonction $f$ telle que $u_n=f(n)$']
Q11 = '\n\nPour étudier son sens de variation, la méthode la plus rapide est de :'
PAS = {0: ('Différence', 'Le signe de la différence n\'est pas simple à trouver ici.'), 1: ('Quotient', 'Le quotient ne se simplifie pas ici.'),
       2: ('Fonction', 'Tu ne connais pas les variations d\'une fonction qui donne cette suite.')}


def methode(definition, juste, variables, etape):
    return qcm(definition + Q11, METHODES, juste, {i: e for i, e in PAS.items() if i != juste}, variables, [etape],
               'La différence se lit-elle ? Le quotient se simplifie-t-il ? Reconnais-tu une fonction de référence ?')


T11 = 'Choisir la méthode pour le sens de variation : cas %d'
D11 = 'La relation donne tout de suite $u_{n+1}-u_n=%s$, dont le signe est connu.'
modele('O11a-methode-difference', T11 % 1, 'La différence.', '1SPE-219',
       [methode(recurrence('{{a}}', 'u_n+n^2+{{c}}'), 0, [A9, var('c', '1..9')], D11 % 'n^2+{{c}}'),
        methode(recurrence('{{a}}', 'u_n-{{q}}^n'), 0, [A9, var('q', '2..9')], D11 % '-{{q}}^n'),
        methode('Pour tout entier $n\\geqslant1$, $u_n=1+\\dfrac{1}{2}+\\dfrac{1}{3}+\\cdots+\\dfrac{1}{n}$.', 0, [], 'De $u_n$ à $u_{n+1}$, on ajoute un seul terme : $u_{n+1}-u_n=\\dfrac{1}{n+1}$, qui est positif.')],
       [{'a': 3, 'c': 2}, {'a': 3, 'q': 2}, {}], delay=45)
Q11E = 'Tous les termes sont strictement positifs, et les puissances se simplifient : $\\dfrac{u_{n+1}}{u_n}=%s$.'
modele('O11b-methode-quotient', T11 % 2, 'Le quotient.', '1SPE-219',
       [methode(suite('\\dfrac{n}{ {{k}}^n}', DEP1), 1, [var('k', '3..9')], Q11E % '\\dfrac{n+1}{ {{k}}n}'),
        methode(suite('n\\times{{k}}^n', DEP1), 1, [var('k', '2..9')], Q11E % '\\dfrac{ {{k}}(n+1)}{n}'),
        methode(suite('\\dfrac{ {{a}}^n}{ {{k}}^{n+1}}'), 1, [var('a', '2..5'), var('k', '7|11')], Q11E % '\\dfrac{ {{a}} }{ {{k}} }')],
       [{'k': 4}, {'k': 4}, {'a': 3, 'k': 7}], delay=45)
modele('O11c-methode-fonction', T11 % 3, 'Une fonction associée.', '1SPE-219',
       [methode(suite('\\sqrt{ {{a}}n+{{c}} }'), 2, [var('a', '2..9'), var('c', '1..9')], '$u_n=f(n)$ avec $f(x)=\\sqrt{ {{a}}x+{{c}} }$, et on connaît les variations de la fonction racine carrée.'),
        methode(suite('{{a}}+\\sqrt{n}'), 2, [A9], '$u_n=f(n)$ avec $f(x)={{a}}+\\sqrt{x}$, et on connaît les variations de la fonction racine carrée.'),
        methode(suite('{{a}}-\\dfrac{1}{n+{{c}}}'), 2, [A9, var('c', '1..9')], '$u_n=f(n)$ avec $f(x)={{a}}-\\dfrac{1}{x+{{c}}}$, et on connaît les variations de la fonction inverse.')],
       [{'a': 3, 'c': 2}, {'a': 3}, {'a': 3, 'c': 2}], delay=45)

# --- Objectif 12 : à partir d'un rang ---------------------------------------------------------------------
M12 = [('{{eval:N-1}}', 'Un rang trop tôt', 'Un rang trop tôt : vérifie le signe de la différence à ce rang.'),
       ('{{eval:N+1}}', 'Un rang trop tard', 'Un rang trop tard : essaie le rang d\'avant.')]


def rang(definition, sens_, variables, etapes, conditions=None):
    return variation(definition + f'\n\nLe plus petit entier $N$ tel que $(u_n)$ est {sens_} à partir du rang $N$ est $N=?$.',
                     variables, [case('{{N}}', [err(*e) for e in M12])], etapes,
                     'Calcule $u_{n+1}-u_n$, puis cherche à partir de quel entier son signe ne change plus.', conditions)


NV = var('N', '3..10')
modele('O12a-rang-carre', 'Trouver le rang où une suite devient monotone : cas 1', 'Formule avec n².', '1SPE-219',
       [rang(suite('{{a}}n^2-{{m}}n{{c;+}}'), 'croissante', [NV, var('a', '1..3'), var('c', '1..20;±'), var('m', 'eval:2*a*N')],
             ['$u_{n+1}-u_n={{a}}(2n+1)-{{m}}={{eval:2*a}}n-{{eval:m-a}}$.', '${{eval:2*a}}n-{{eval:m-a}}\\geqslant0\\iff n\\geqslant{{eval:N-1/2;d}}$, donc à partir de $N={{N}}$.']),
        rang(suite('-{{a}}n^2+{{m}}n{{c;+}}'), 'décroissante', [NV, var('a', '1..3'), var('c', '1..20;±'), var('m', 'eval:2*a*N')],
             ['$u_{n+1}-u_n=-{{a}}(2n+1)+{{m}}=-{{eval:2*a}}n+{{eval:m-a}}$.', '$-{{eval:2*a}}n+{{eval:m-a}}\\leqslant0\\iff n\\geqslant{{eval:N-1/2;d}}$, donc à partir de $N={{N}}$.'])],
       [{'N': 5, 'a': 2, 'c': 3}, {'N': 4, 'a': 1, 'c': -7}], delay=120, level=2)
modele('O12b-rang-recurrence', 'Trouver le rang où une suite devient monotone : cas 2', 'Relation de récurrence.', '1SPE-219',
       [rang(recurrence('{{d}}', 'u_n+{{c}}n-{{m}}'), 'croissante', [NV, var('d', '1..20'), var('c', '2..6'), var('r', '1..5'), var('m', 'eval:c*(N-1)+r')],
             ['$u_{n+1}-u_n={{c}}n-{{m}}$.', 'Pour $n={{eval:N-1}}$, la différence vaut $-{{r}}$ ; pour $n={{N}}$, elle vaut ${{eval:c-r}}$, puis elle reste positive : $N={{N}}$.'], ['r < c']),
        rang(recurrence('{{d}}', 'u_n-{{c}}n+{{m}}'), 'décroissante', [NV, var('d', '1..20'), var('c', '2..6'), var('r', '1..5'), var('m', 'eval:c*(N-1)+r')],
             ['$u_{n+1}-u_n=-{{c}}n+{{m}}$.', 'Pour $n={{eval:N-1}}$, la différence vaut ${{r}}$ ; pour $n={{N}}$, elle vaut ${{eval:r-c}}$, puis elle reste négative : $N={{N}}$.'], ['r < c'])],
       [{'N': 6, 'd': 4, 'c': 4, 'r': 1}, {'N': 6, 'd': 4, 'c': 3, 'r': 2}], delay=90, level=2)

# --- Objectif 13 : limite ----------------------------------------------------------------------------------
LIMITES = ['$+\\infty$', '$-\\infty$', '$0$', '${{l}}$', 'la suite n\'a pas de limite']
Q13 = '\n\nLa limite de la suite $(u_n)$ semble être :'
M13 = {0: ('Plus l\'infini', 'Les termes ne deviennent pas aussi grands qu\'on veut.'), 1: ('Moins l\'infini', 'Les termes ne descendent pas aussi bas qu\'on veut.'),
       2: ('Zéro', 'Les termes ne se rapprochent pas de $0$.'), 3: ('Autre nombre', 'Les termes ne se rapprochent pas de ce nombre.'),
       4: ('Pas de limite', 'Regarde les termes quand $n$ devient très grand : ils se comportent tous de la même façon.')}
H13 = 'Que font les termes quand $n$ devient très grand ? Essaie $n$ égal à $10$, $100$, $1\\,000$.'
L = var('l', '2..9')


def limite(definition, juste, variables, etape, hint=H13, conditions=None):
    return qcm(definition + Q13, LIMITES, juste, {i: e for i, e in M13.items() if i != juste}, variables, [etape], hint, conditions)


T13 = 'Conjecturer la limite d\'une suite : cas %d'
modele('O13a-limite-infinie', T13 % 1, 'Par la formule : limite infinie.', '1SPE-231',
       [limite(suite('n^2-{{l}}n'), 0, [L], 'Pour $n=100$, $u_n={{eval:10000-100*l}}$ : les termes deviennent aussi grands qu\'on veut. La limite semble être $+\\infty$.'),
        limite(suite('{{l}}-{{a}}n'), 1, [L, var('a', '2..9')], 'On retire ${{a}}$ à chaque rang : les termes descendent aussi bas qu\'on veut. La limite semble être $-\\infty$.', conditions=['a != l']),
        limite(suite('{{l}}\\times{{q;d}}^n'), 0, [L, var('q', '1.5|2|3')], 'On multiplie par ${{q;d}}$ à chaque rang : les termes deviennent aussi grands qu\'on veut. La limite semble être $+\\infty$.'),
        limite(suite('{{l}}-{{q}}^n'), 1, [L, var('q', '2|3|4')], '${{q}}^n$ devient aussi grand qu\'on veut, et on le retranche : la limite semble être $-\\infty$.')],
       [{'l': 5}, {'l': 5, 'a': 3}, {'l': 5, 'q': 2}, {'l': 5, 'q': 3}], noeud=LIMITE, delay=45)
modele('O13b-limite-finie', T13 % 2, 'Par la formule : limite finie.', '1SPE-231',
       [limite(suite('{{l}}{{b;+}}\\times0{,}5^n'), 3, [L, var('b', '2..9;±')], '$0{,}5^n$ se rapproche de $0$ : les termes se rapprochent de ${{l}}$.', conditions=['b != -l']),
        limite(suite('\\dfrac{ {{l}} }{n+{{c}}}'), 2, [L, var('c', '1..9')], 'On divise ${{l}}$ par un nombre de plus en plus grand : les termes se rapprochent de $0$.'),
        limite(suite('{{l}}-\\dfrac{ {{b}} }{n}', DEP1), 3, [L, var('b', '1..9')], '$\\dfrac{ {{b}} }{n}$ se rapproche de $0$ : les termes se rapprochent de ${{l}}$.'),
        limite(suite('{{l}}\\times0{,}{{q}}^n'), 2, [L, var('q', '1..9')], 'On multiplie par $0{,}{{q}}$ à chaque rang : les termes se rapprochent de $0$.')],
       [{'l': 5, 'b': -3}, {'l': 5, 'c': 2}, {'l': 5, 'b': 3}, {'l': 5, 'q': 8}], noeud=LIMITE, delay=45)
OSC = 'Les termes ne se rapprochent d\'aucun nombre : la suite n\'a pas de limite.'
modele('O13c-pas-de-limite', T13 % 3, 'Par la formule : pas de limite.', '1SPE-231',
       [limite(suite('{{l}}\\times(-1)^n'), 4, [L], 'Les termes valent ${{l}}$, puis $-{{l}}$, tour à tour. ' + OSC),
        limite(suite('{{l}}{{b;+}}\\times(-1)^n'), 4, [L, var('b', '2..9;±')], 'Les termes valent ${{eval:l+b}}$, puis ${{eval:l-b}}$, tour à tour. ' + OSC),
        limite(suite('{{l}}\\times(-{{q}})^n'), 4, [L, var('q', '2..5')], 'Les termes s\'éloignent de $0$ en changeant de signe à chaque rang : la suite n\'a pas de limite.')],
       [{'l': 5}, {'l': 5, 'b': 3}, {'l': 5, 'q': 2}], noeud=LIMITE, delay=45)


def tableau(valeurs):
    return 'Voici quelques termes d\'une suite $(u_n)$.\n\n| $n$ | $u_n$ |\n|---|---|\n' + '\n'.join(f'| ${n}$ | ${u}$ |' for n, u in valeurs)


R4 = [('10', 10), ('100', 100), ('1\\,000', 1000), ('10\\,000', 10000)]
H13T = 'Lis les termes de haut en bas : que font-ils quand $n$ devient très grand ?'
modele('O13d-limite-tableau', T13 % 4, 'Par un tableau de valeurs.', '1SPE-231',
       [limite(tableau([(t, '{{eval:l+b/%d;d}}' % n) for t, n in R4]), 3, [L, var('b', '1..9;±')], 'Les termes se rapprochent de ${{l}}$.', H13T),
        limite(tableau([(t, '{{eval:l*%d-%d}}' % (n, n * n)) for t, n in R4[:3]]), 1, [L], 'Les termes descendent aussi bas qu\'on veut : la limite semble être $-\\infty$.', H13T),
        limite(tableau([(t, '{{eval:l*%d+b}}' % n) for t, n in R4]), 0, [L, var('b', '1..9;±')], 'Les termes deviennent aussi grands qu\'on veut : la limite semble être $+\\infty$.', H13T),
        limite(tableau([(t, '{{eval:l/%d;d}}' % n) for t, n in R4]), 2, [L], 'Les termes se rapprochent de $0$.', H13T),
        limite(tableau([('100', '{{l}}'), ('101', '-{{l}}'), ('1\\,000', '{{l}}'), ('1\\,001', '-{{l}}')]), 4, [L], 'Les termes valent tantôt ${{l}}$, tantôt $-{{l}}$. ' + OSC, H13T)],
       [{'l': 5, 'b': -3}, {'l': 5}, {'l': 5, 'b': 2}, {'l': 5}, {'l': 5}], noeud=LIMITE, delay=45)


def dessin(definition, y):
    return LE.strip() + '\n\n' + nuage(definition, f'x: -1 ; 11\ny: {y}\ngrille: 1 ; 1', taille='moyenne')


L5, H13N = var('l', '2..5'), 'Suis les points vers la droite : vers où vont-ils ?'
modele('O13e-limite-nuage', T13 % 5, 'Par un nuage de points.', '1SPE-231',
       [limite(dessin('u(n) = {{l}}+({{b}})*0.5^n pour n de 0 à 10   bleu', '-3 ; 10'), 3, [L5, var('b', '-4|-3|3|4')], 'Les points se rapprochent de la hauteur ${{l}}$.', H13N, ['b != -l']),
        limite(dessin('u(n) = {{l}}*0.6^n pour n de 0 à 10   bleu', '-3 ; 9'), 2, [L5], 'Les points se rapprochent de l\'axe des abscisses : la limite semble être $0$.', H13N),
        limite(dessin('u(n) = {{l}}-0.1*n^2 pour n de 0 à 10   bleu', '-9 ; 7'), 1, [L5], 'Les points descendent de plus en plus vite : la limite semble être $-\\infty$.', H13N),
        limite(dessin('u(n) = 0.1*n^2-{{l}} pour n de 0 à 10   bleu', '-6 ; 9'), 0, [L5], 'Les points montent de plus en plus vite : la limite semble être $+\\infty$.', H13N),
        limite(dessin('u(n) = {{l}}+2*(-1)^n pour n de 0 à 10   bleu', '-3 ; 9'), 4, [L5], 'Les points sautent sans cesse entre deux hauteurs : la suite n\'a pas de limite.', H13N)],
       [{'l': 4, 'b': 3}] + [{'l': 4}] * 4, noeud=LIMITE, delay=45)
