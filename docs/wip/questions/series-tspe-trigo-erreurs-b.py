"""Erreurs prévues de 12 modèles publiés repris dans les séries de « Sinus et cosinus » (Tle spé), lot b.

Partie 2 du chapitre (équations, inéquations, optimum) et Préparation de 1re spé. Même démarche que
docs/wip/questions/series-tspe-equations-espace-erreurs-a.py : de vraies erreurs d'élèves par case d'écriture
sans erreur, une spec `incorrect` par erreur, rien d'autre ne change. Aucune erreur n'égale la bonne réponse
(ni une écriture équivalente) : vérifié sur TOUS les tirages par énumération des variables (chaque erreur
rejouée doit être jugée « incorrect » et déclencher son propre message).

Les réponses en ensemble (`\\{a;b\\}`) ou en intervalle (`answerKind: intervalles`) prennent des erreurs
prévues : le juge compare l'ensemble de l'erreur à celui de l'élève (même juge que la bonne réponse, ordre
des éléments libre). Essayé sur 463f483e v1 avant d'écrire le lot.

Lit l'instantané de prod scripts/questions/tspe-series-trigo-publies/<id8>.json, écrit
scripts/questions/tspe-series-trigo-erreurs/<id8>.json. Les messages attendus sont recopiés tels que le juge
les réécrit (5e élément du tuple quand la réécriture change le message).

Une entrée : E(id8, variation NUMÉROTÉE DÈS 1 (comme `pnpm question:specs`), variables de la spec,
réponses justes sous ces variables, {case (dès 0) : [(réponse du modèle, réponse sous ces variables, message,
libellé[, rendu]), …]}).

Cases laissées sans erreur (raison) :
- 5a89b292 v3 (cos et sin de π/4) : seule erreur réelle, cosinus et sinus échangés, donne la bonne réponse
  (√2/2 dans les deux cases) ; « 1/2 » et « √3/2 » (valeurs de π/6, π/3) sont prévues à la place.
- 679a2e3e v3 : « sinus à la place » égale la bonne réponse pour −3π/4 et 5π/4 (cos = sin) ; seule l'erreur
  de signe est prévue dans chaque case.
- aad6c700 v4 (point d'un quart de tour) : r peut valoir 0 ou π ; le symétrique (−r) égale 0, la mesure
  dans [0 ; 2π[ égale r pour r ⩾ 0, le symétrique par l'axe des ordonnées (π − r) égale π/2 : seul « point
  opposé » est prévu.
- cac2d6ed v1 : « π/2 − α » (cos et sin confondus) égale α pour α = π/4 : écartée.
- 99c772c0, afd9b3ff v4-v5, fece187e v3, 42f091c1 v3 : peu d'erreurs réelles sur une valeur fixe, une ou
  deux seulement, pas de valeur inventée pour atteindre trois.

Recouvrement admis : 679a2e3e v1, v2 pour 3π/4, −5π/4, −π/4, 7π/4 : « signe » et « sinus (cosinus) à la place »
ont la même valeur (−cos = sin) ; la première écrite, « signe », l'emporte (règle du juge, comme la v4 publiée).

Aucune case ne garde l'avertissement « aucune erreur prévue ».

Usage : python3 docs/wip/questions/series-tspe-trigo-erreurs-b.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tspe-series-trigo-publies'
SORTIE = 'scripts/questions/tspe-series-trigo-erreurs'

ENTREES = []


def E(id8, num, variables, justes, cases):
    ENTREES.append((id8, num - 1, variables, justes, cases))


# Arc solution d'une inéquation
INTERVALLE = '$\\left[-\\pi\\,;\\pi\\right]$'
M_LARGE_COS = 'L\'inégalité est large : les bornes, où $\\cos x$ vaut exactement la valeur, sont solutions.'
M_STRICT_COS = 'L\'inégalité est stricte : les bornes, où $\\cos x$ vaut exactement la valeur, ne sont pas ' \
    'solutions.'
M_LARGE_SIN = 'L\'inégalité est large : les bornes, où $\\sin x$ vaut exactement la valeur, sont solutions.'
M_STRICT_SIN = 'L\'inégalité est stricte : les bornes, où $\\sin x$ vaut exactement la valeur, ne sont pas ' \
    'solutions.'
M_COS_PLUS_PETIT = 'Ce sont les réels où $\\cos x$ est plus petit : les points d\'abscisse plus grande sont du ' \
    'côté de $I$, autour de $0$.'
M_COS_PLUS_GRAND = 'Ce sont les réels où $\\cos x$ est plus grand : les points d\'abscisse plus petite sont du ' \
    'côté de $\\pi$.'
M_SIN_PLUS_PETIT = 'Ce sont les réels où $\\sin x$ est plus petit : cherche les points situés au-dessus de la ' \
    'droite horizontale.'
M_SIN_PLUS_GRAND = 'Ce sont les réels où $\\sin x$ est plus grand : cherche les points situés au-dessous de la ' \
    'droite horizontale.'
M_NEGATIFS = 'L\'arc solution est symétrique par rapport à l\'axe des abscisses : il contient aussi des réels ' \
    'négatifs.'
M_PAR_PI = 'L\'arc passe par $\\pi$ : dans ' + INTERVALLE + ', il donne aussi un intervalle qui part de $-\\pi$.'
M_HORS = 'Ce réel dépasse $\\pi$ : dans ' + INTERVALLE + ', l\'arc se coupe en deux intervalles.'
M_HORS_TOUR = 'Ces réels dépassent $\\pi$ : retire un tour pour écrire l\'intervalle dans ' + INTERVALLE + '.'
M_ABSCISSE = 'Tu as raisonné sur l\'abscisse : le sinus est l\'ordonnée du point.'
M_MOINS_PI = '$-\\pi$ est dans ' + INTERVALLE + ' et $\\sin\\left(-\\pi\\right) = 0$ : il est solution.'

# Équations sur un tour
M_SIN_FORMULE = 'Le point de même sinus est le symétrique par rapport à l\'axe des ordonnées : $\\pi - \\alpha$, ' \
    'pas $\\pi + \\alpha$.'
M_COS_FORMULE = '$\\pi - \\alpha$ a le même sinus que $\\alpha$, pas le même cosinus : cherche le symétrique par ' \
    'rapport à l\'axe des abscisses.'
M_DIVISE = 'Ce sont les valeurs de $2 x$ : divise-les par $2$ pour trouver $x$.'

# Cosinus et sinus d'un point
M_SINUS_DONNE = 'Tu as donné le sinus : le cosinus est l\'abscisse du point.'
M_COSINUS_DONNE = 'Tu as donné le cosinus : le sinus est l\'ordonnée du point.'
M_SIGNE = 'Attention au signe : regarde dans quel quart du cercle se trouve le point.'

# ---------------------------------------------------------------------------------------------

# 42f091c1 — cos(2x) = a, sin(2x) = a
SOL_COS2 = '\\{-{{if:u==1|\\frac{\\pi}{ {{w}} }|\\frac{ {{u}}\\pi}{ {{w}} }}};-{{h}};{{h}};' \
    '{{if:u==1|\\frac{\\pi}{ {{w}} }|\\frac{ {{u}}\\pi}{ {{w}} }}}\\}'
E('42f091c1', 1, {'h': '\\frac{\\pi}{6}'}, ['\\{-\\frac{5\\pi}{6};-\\frac{\\pi}{6};\\frac{\\pi}{6};\\frac{5\\pi}{6}\\}'],
  {0: [('\\{-{{h}};{{h}}\\}', '\\{-\\frac{\\pi}{6};\\frac{\\pi}{6}\\}', 'Divise aussi la période par $2$ : '
        '$2x = \\pm X + 2k\\pi$ donne $x = \\pm\\frac{X}{2} + k\\pi$, et $k \\pi$ ajoute deux solutions dans '
        'l\'intervalle.', 'Deux solutions au lieu de quatre'),
       ('\\{{{eval:-n*\\pi/6}};{{eval:n*\\pi/6}}\\}', '\\{-\\frac{\\pi}{3};\\frac{\\pi}{3}\\}', M_DIVISE,
        '2x oublié')]})
E('42f091c1', 2, {'h': '\\frac{\\pi}{12}'},
  ['\\{\\frac{\\pi}{12};\\frac{5\\pi}{12};\\frac{13\\pi}{12};\\frac{17\\pi}{12}\\}'],
  {0: [('\\{{{h}};{{if:p==1|\\frac{\\pi}{ {{q}} }|\\frac{ {{p}}\\pi}{ {{q}} }}}\\}',
        '\\{\\frac{\\pi}{12};\\frac{5\\pi}{12}\\}', 'Les solutions sont de période $\\pi$ : $k = 1$ donne deux '
        'autres solutions dans $\\left[0\\,;2\\pi\\right[$.', 'Un seul tour (k = 0)'),
       ('\\{{{h}};{{eval:(12-n)*\\pi/12}};{{eval:(12+n)*\\pi/12}};{{eval:(24-n)*\\pi/12}}\\}',
        '\\{\\frac{\\pi}{12};\\frac{11\\pi}{12};\\frac{13\\pi}{12};\\frac{23\\pi}{12}\\}', 'L\'autre famille vient '
        'de $2 x = \\pi - X + 2 k \\pi$ : divise aussi $\\pi$ par $2$.', 'π − h au lieu de π/2 − h'),
       ('\\{{{eval:n*\\pi/6}};{{eval:(6-n)*\\pi/6}}\\}', '\\{\\frac{\\pi}{6};\\frac{5\\pi}{6}\\}', M_DIVISE,
        '2x oublié')]})
E('42f091c1', 3, {}, ['\\{-\\frac{\\pi}{2};\\frac{\\pi}{2}\\}'], {0: [
    ('\\{\\frac{\\pi}{2}\\}', '\\{\\frac{\\pi}{2}\\}', 'Il manque une solution : $x = \\frac{\\pi}{2} + k\\pi$, et '
     '$k = -1$ donne aussi une solution dans l\'intervalle.', 'k = 0 seul'),
    ('\\{\\pi\\}', '\\{\\pi\\}', 'C\'est $2 x$ qui vaut $\\pi$ : divise par $2$ pour trouver $x$.', '2x oublié')]})

# 463f483e — cos x ⩾ a, cos x < a
for num, a, ja in ((1, '\\frac{\\pi}{3}', '\\frac{\\pi}{3}'), (2, '\\frac{2\\pi}{3}', '\\frac{2\\pi}{3}')):
    E('463f483e', num, {'a': a}, [f'[-{ja};{ja}]'], {0: [
        (']-{{a}};{{a}}[', f']-{ja};{ja}[', M_LARGE_COS, 'Bornes exclues'),
        ('[-\\pi;-{{a}}[\\cup]{{a}};\\pi]', f'[-\\pi;-{ja}[\\cup]{ja};\\pi]', M_COS_PLUS_PETIT, 'Arc complémentaire'),
        ('[0;{{a}}]', f'[0;{ja}]', M_NEGATIFS, 'Borne négative oubliée')]})
for num, a, hors in ((3, '\\frac{\\pi}{3}', '\\frac{5\\pi}{3}'), (4, '\\frac{2\\pi}{3}', '\\frac{4\\pi}{3}')):
    E('463f483e', num, {'a': a}, [f'[-\\pi;-{a}[\\cup]{a};\\pi]'], {0: [
        ('[-\\pi;-{{a}}]\\cup[{{a}};\\pi]', f'[-\\pi;-{a}]\\cup[{a};\\pi]', M_STRICT_COS, 'Bornes incluses'),
        (']{{a}};\\pi]', f']{a};\\pi]', M_PAR_PI, 'Un seul des deux intervalles'),
        (']{{a}};{{eval:(24-n)*\\pi/12}}[', f']{a};{hors}[', M_HORS, 'Arc écrit hors de [−π ; π]')]})

# 9c7fb7cf — cos x ⩽ a, cos x > a, sin x ⩾ a, sin x < −a (bornes comprises)
U_W = '{{if:u==1|\\frac{\\pi}{ {{w}} }|\\frac{ {{u}}\\pi}{ {{w}} }}}'
E('9c7fb7cf', 1, {'a': '\\frac{\\pi}{3}'}, ['[-\\pi;-\\frac{\\pi}{3}]\\cup[\\frac{\\pi}{3};\\pi]'], {0: [
    ('[-{{a}};{{a}}]', '[-\\frac{\\pi}{3};\\frac{\\pi}{3}]', M_COS_PLUS_GRAND, 'Sens inversé'),
    ('[-\\pi;-{{a}}[\\cup]{{a}};\\pi]', '[-\\pi;-\\frac{\\pi}{3}[\\cup]\\frac{\\pi}{3};\\pi]', M_LARGE_COS,
     'Bornes ±α exclues'),
    ('[{{a}};\\pi]', '[\\frac{\\pi}{3};\\pi]', M_PAR_PI, 'Moitié positive seulement')]})
E('9c7fb7cf', 2, {'a': '\\frac{\\pi}{3}'}, [']-\\frac{\\pi}{3};\\frac{\\pi}{3}['], {0: [
    ('[-{{a}};{{a}}]', '[-\\frac{\\pi}{3};\\frac{\\pi}{3}]', M_STRICT_COS, 'Bornes incluses'),
    ('[-\\pi;-{{a}}[\\cup]{{a}};\\pi]', '[-\\pi;-\\frac{\\pi}{3}[\\cup]\\frac{\\pi}{3};\\pi]', M_COS_PLUS_PETIT,
     'Arc complémentaire'),
    (']0;{{a}}[', ']0;\\frac{\\pi}{3}[', M_NEGATIFS, 'Borne négative oubliée')]})
E('9c7fb7cf', 3, {'a': '\\frac{\\pi}{6}'}, ['[\\frac{\\pi}{6};\\frac{5\\pi}{6}]'], {0: [
    ('[-{{a}};{{a}}]', '[-\\frac{\\pi}{6};\\frac{\\pi}{6}]', M_ABSCISSE, 'Confusion avec le cosinus'),
    ('[{{a}};\\pi]', '[\\frac{\\pi}{6};\\pi]', 'Au-delà du second point de même sinus, $\\sin x$ repasse sous la '
     'valeur : l\'arc ne va pas jusqu\'à $\\pi$.', 'π − α oublié'),
    (']{{a}};' + U_W + '[', ']\\frac{\\pi}{6};\\frac{5\\pi}{6}[', M_LARGE_SIN, 'Bornes exclues')]})
E('9c7fb7cf', 4, {'a': '\\frac{\\pi}{4}'}, [']-\\frac{3\\pi}{4};-\\frac{\\pi}{4}['], {0: [
    (']{{eval:(12+n)*\\pi/12}};{{eval:(24-n)*\\pi/12}}[', ']\\frac{5\\pi}{4};\\frac{7\\pi}{4}[', M_HORS_TOUR,
     'Mesures hors de [−π ; π]'),
    ('[-\\pi;-' + U_W + '[\\cup]-{{a}};\\pi]', '[-\\pi;-\\frac{3\\pi}{4}[\\cup]-\\frac{\\pi}{4};\\pi]',
     M_SIN_PLUS_GRAND, 'Sens inversé'),
    ('[-' + U_W + ';-{{a}}]', '[-\\frac{3\\pi}{4};-\\frac{\\pi}{4}]', M_STRICT_SIN, 'Bornes incluses')]})

# fccd570b — sin x > a
E('fccd570b', 1, {'a': '\\frac{\\pi}{6}'}, [']\\frac{\\pi}{6};\\frac{5\\pi}{6}['], {0: [
    ('[{{a}};\\frac{ {{u}}\\pi}{ {{w}} }]', '[\\frac{\\pi}{6};\\frac{5\\pi}{6}]', M_STRICT_SIN, 'Bornes incluses'),
    ('[-\\pi;{{a}}]\\cup[\\frac{ {{u}}\\pi}{ {{w}} };\\pi]', '[-\\pi;\\frac{\\pi}{6}]\\cup[\\frac{5\\pi}{6};\\pi]',
     M_SIN_PLUS_PETIT, 'Arc complémentaire'),
    (']-{{a}};{{a}}[', ']-\\frac{\\pi}{6};\\frac{\\pi}{6}[', M_ABSCISSE, 'Confusion avec le cosinus')]})
E('fccd570b', 2, {'a': '\\frac{\\pi}{6}'}, ['[-\\pi;-\\frac{5\\pi}{6}[\\cup]-\\frac{\\pi}{6};\\pi]'], {0: [
    (']-{{a}};\\pi]', ']-\\frac{\\pi}{6};\\pi]', M_PAR_PI, 'Un seul des deux intervalles'),
    (']-{{a}};{{eval:(12+n)*\\pi/12}}[', ']-\\frac{\\pi}{6};\\frac{7\\pi}{6}[', M_HORS, 'Arc écrit hors de [−π ; π]'),
    (']-\\pi;-\\frac{ {{u}}\\pi}{ {{w}} }[\\cup]-{{a}};\\pi]', ']-\\pi;-\\frac{5\\pi}{6}[\\cup]-\\frac{\\pi}{6};\\pi]',
     M_MOINS_PI, '−π exclu')]})
E('fccd570b', 3, {}, [']0;\\pi['], {0: [
    ('[0;\\pi]', '[0;\\pi]', 'L\'inégalité est stricte : les bornes, où $\\sin x = 0$, ne sont pas solutions.',
     'Bornes incluses'),
    (']-\\pi;0[', ']-\\pi;0[', 'Ce sont les réels où $\\sin x < 0$ : cherche les points au-dessus de l\'axe des '
     'abscisses.', 'Arc complémentaire'),
    (']-\\frac{\\pi}{2};\\frac{\\pi}{2}[', ']-\\frac{\\pi}{2};\\frac{\\pi}{2}[', M_ABSCISSE,
     'Confusion avec le cosinus')]})

# 99c772c0 — équation sans solution
M_VIDE = 'L\'ensemble $\\left\\{0\\right\\}$ contient le réel $0$ : l\'ensemble vide s\'écrit $\\varnothing$.'
E('99c772c0', 1, {'k': '2'}, ['\\varnothing'], {0: [
    ('\\{0\\}', '\\{0\\}', M_VIDE, '{0} au lieu de ∅'),
    (']-\\pi;\\pi]', ']-\\pi;\\pi]', 'Un cosinus est toujours compris entre $-1$ et $1$ : aucun réel ne vérifie '
     'l\'équation.', 'Tout l\'intervalle')]})
E('99c772c0', 2, {'p': '-3'}, ['\\varnothing'], {0: [
    ('\\{0\\}', '\\{0\\}', M_VIDE, '{0} au lieu de ∅'),
    ('[0;2\\pi[', '[0;2\\pi[', 'Un sinus est toujours compris entre $-1$ et $1$ : aucun réel ne vérifie '
     'l\'équation.', 'Tout l\'intervalle'),
    ('{{if:p>0|\\{\\frac{\\pi}{2}\\}|\\{\\frac{3\\pi}{2}\\}}}', '\\{\\frac{3\\pi}{2}\\}', 'Ce réel a pour sinus '
     '$1$ ou $-1$, pas la valeur de l\'équation : un sinus reste entre $-1$ et $1$.', 'Sinus égal à ±1')]})

# afd9b3ff — sin x = a sur [0 ; 2π[
M_MANQUE_SIN = 'Il manque une solution : le point symétrique par rapport à l\'axe des ordonnées a le même sinus.'
M_AJOUTE_TOUR = 'Ce réel n\'est pas dans $\\left[0\\,;2\\pi\\right[$ : ajoute un tour.'
E('afd9b3ff', 1, {'a': '\\frac{\\pi}{6}'}, ['\\{\\frac{\\pi}{6};\\frac{5\\pi}{6}\\}'], {0: [
    ('\\{{{a}}\\}', '\\{\\frac{\\pi}{6}\\}', M_MANQUE_SIN, 'Une seule solution'),
    ('\\{-{{a}};{{a}}\\}', '\\{-\\frac{\\pi}{6};\\frac{\\pi}{6}\\}', 'Ce sont les solutions d\'une équation en '
     'cosinus : pour le sinus, l\'autre solution est $\\pi - \\alpha$.', 'Confusion avec le cosinus (±α)'),
    ('\\{{{a}};{{eval:(12+n)*\\pi/12}}\\}', '\\{\\frac{\\pi}{6};\\frac{7\\pi}{6}\\}', M_SIN_FORMULE,
     'π + α au lieu de π − α')]})
E('afd9b3ff', 2, {'a': '\\frac{\\pi}{6}'}, ['\\{\\frac{7\\pi}{6};\\frac{11\\pi}{6}\\}'], {0: [
    ('\\{\\frac{ {{u}}\\pi}{ {{w}} }\\}', '\\{\\frac{7\\pi}{6}\\}', M_MANQUE_SIN, 'Une seule solution'),
    ('\\{-{{a}};\\frac{ {{u}}\\pi}{ {{w}} }\\}', '\\{-\\frac{\\pi}{6};\\frac{7\\pi}{6}\\}', M_AJOUTE_TOUR,
     'Solution négative gardée'),
    ('\\{{{a}};{{eval:(12-n)*\\pi/12}}\\}', '\\{\\frac{\\pi}{6};\\frac{5\\pi}{6}\\}', 'Ce sont les solutions avec '
     'le signe opposé : le sinus cherché est négatif, les points sont sous l\'axe des abscisses.', 'Signe oublié')]})
E('afd9b3ff', 3, {}, ['\\{0;\\pi\\}'], {0: [
    ('\\{0\\}', '\\{0\\}', 'Il manque une solution : un autre point du cercle a une ordonnée nulle.',
     'Une seule solution'),
    ('\\{0;\\pi;2\\pi\\}', '\\{0;\\pi;2\\pi\\}', '$2 \\pi$ n\'est pas dans $\\left[0\\,;2\\pi\\right[$ : il repère '
     'le même point que $0$.', '2π hors intervalle'),
    ('\\{\\frac{\\pi}{2};\\frac{3\\pi}{2}\\}', '\\{\\frac{\\pi}{2};\\frac{3\\pi}{2}\\}', 'Ce sont les solutions de '
     '$\\cos x = 0$ : le sinus est l\'ordonnée du point.', 'Confusion avec cos x = 0')]})
E('afd9b3ff', 4, {}, ['\\{\\frac{\\pi}{2}\\}'], {0: [
    ('\\{0\\}', '\\{0\\}', 'C\'est la solution de $\\cos x = 1$ : le sinus est l\'ordonnée du point.',
     'Confusion avec cos x = 1')]})
E('afd9b3ff', 5, {}, ['\\{\\frac{3\\pi}{2}\\}'], {0: [
    ('\\{-\\frac{\\pi}{2}\\}', '\\{-\\frac{\\pi}{2}\\}', M_AJOUTE_TOUR, '−π/2 hors intervalle'),
    ('\\{\\pi\\}', '\\{\\pi\\}', 'C\'est la solution de $\\cos x = -1$ : le sinus est l\'ordonnée du point.',
     'Confusion avec cos x = −1')]})

# fece187e — cos x = a sur ]−π ; π]
M_MANQUE_COS = 'Il manque une solution : le point symétrique par rapport à l\'axe des abscisses a le même cosinus.'
M_RETIRE_TOUR = 'Ce réel n\'est pas dans $\\left]-\\pi\\,;\\pi\\right]$ : retire un tour.'
E('fece187e', 1, {'a': '\\frac{\\pi}{3}'}, ['\\{-\\frac{\\pi}{3};\\frac{\\pi}{3}\\}'], {0: [
    ('\\{{{a}}\\}', '\\{\\frac{\\pi}{3}\\}', M_MANQUE_COS, 'Une seule solution'),
    ('\\{{{a}};{{eval:(24-n)*\\pi/12}}\\}', '\\{\\frac{\\pi}{3};\\frac{5\\pi}{3}\\}', M_RETIRE_TOUR,
     'Solution hors intervalle (2π − α)'),
    ('\\{{{a}};{{eval:(12-n)*\\pi/12}}\\}', '\\{\\frac{\\pi}{3};\\frac{2\\pi}{3}\\}', M_COS_FORMULE,
     'π − α (formule du sinus)')]})
E('fece187e', 2, {'a': '\\frac{2\\pi}{3}'}, ['\\{-\\frac{2\\pi}{3};\\frac{2\\pi}{3}\\}'], {0: [
    ('\\{{{a}}\\}', '\\{\\frac{2\\pi}{3}\\}', M_MANQUE_COS, 'Une seule solution'),
    ('\\{{{a}};{{eval:(24-n)*\\pi/12}}\\}', '\\{\\frac{2\\pi}{3};\\frac{4\\pi}{3}\\}', M_RETIRE_TOUR,
     'Solution hors intervalle (2π − α)'),
    ('[-{{a}};{{a}}]', '[-\\frac{2\\pi}{3};\\frac{2\\pi}{3}]', 'Une équation a des solutions isolées : écris '
     'l\'ensemble entre accolades, pas un intervalle.', 'Intervalle au lieu de l\'ensemble')]})
E('fece187e', 3, {}, ['\\{0\\}'], {0: [
    ('\\{0;2\\pi\\}', '\\{0;2\\pi\\}', '$2 \\pi$ n\'est pas dans $\\left]-\\pi\\,;\\pi\\right]$ : il repère le même '
     'point que $0$.', '2π hors intervalle'),
    ('\\{\\frac{\\pi}{2}\\}', '\\{\\frac{\\pi}{2}\\}', 'C\'est la solution de $\\sin x = 1$ : le cosinus est '
     'l\'abscisse du point.', 'Confusion avec sin x = 1')]})
E('fece187e', 4, {}, ['\\{\\pi\\}'], {0: [
    ('\\{-\\pi;\\pi\\}', '\\{-\\pi;\\pi\\}', '$-\\pi$ n\'est pas dans $\\left]-\\pi\\,;\\pi\\right]$ : il repère '
     'le même point que $\\pi$.', '−π en plus'),
    ('\\{-\\pi\\}', '\\{-\\pi\\}', '$-\\pi$ n\'est pas dans $\\left]-\\pi\\,;\\pi\\right]$ : le même point y est '
     'repéré par un autre réel.', '−π seul'),
    ('\\{-\\frac{\\pi}{2}\\}', '\\{-\\frac{\\pi}{2}\\}', 'C\'est la solution de $\\sin x = -1$ : le cosinus est '
     'l\'abscisse du point.', 'Confusion avec sin x = −1')]})

# cac2d6ed — optimum (v1 : « π/2 − α » écartée, cf. en-tête)
M_PI_MOINS = 'Sur $\\left[0\\,;\\pi\\right]$, $\\cos x = \\cos\\alpha$ n\'a qu\'une solution : $\\pi - \\alpha$ ' \
    'a le même sinus, pas le même cosinus.'
E('cac2d6ed', 1, {'a': '\\frac{\\pi}{3}'}, ['\\frac{\\pi}{3}'], {0: [
    ('0', '0', 'La fonction décroît puis croît sur $\\left[0\\,;\\pi\\right]$ : le minimum est là où la dérivée '
     's\'annule, pas en $0$.', 'Borne 0'),
    ('{{eval:(12-n)*\\pi/12}}', '\\frac{2\\pi}{3}', M_PI_MOINS, 'π − α')]})
E('cac2d6ed', 2, {'a': '\\frac{\\pi}{4}'}, ['\\frac{\\pi}{4}'], {0: [
    ('{{eval:(12-n)*\\pi/12}}', '\\frac{3\\pi}{4}', M_PI_MOINS, 'π − α'),
    ('\\frac{\\pi}{2}', '\\frac{\\pi}{2}', '$\\sin x$ est maximal en $\\frac{\\pi}{2}$, mais la fonction contient '
     'aussi un terme en $x$ : cherche où la dérivée s\'annule.', 'Maximum de sin x')]})
E('cac2d6ed', 3, {}, ['\\frac{\\pi}{3}-\\sqrt{3}'], {0: [
    ('\\frac{\\pi}{3}', '\\frac{\\pi}{3}', 'Tu as donné l\'abscisse du minimum : la question demande la valeur de '
     'la fonction en ce point.', 'Abscisse au lieu de la valeur'),
    ('\\frac{\\pi}{3}-1', '\\frac{\\pi}{3}-1', '$\\sin\\frac{\\pi}{3}$ vaut $\\frac{\\sqrt{3}}{2}$, pas '
     '$\\frac{1}{2}$.', 'sin(π/3) = 1/2'),
    ('\\frac{\\pi}{6}-1', '\\frac{\\pi}{6}-1', 'La dérivée $1 - 2\\cos x$ s\'annule quand $\\cos x$ vaut '
     '$\\frac{1}{2}$ : c\'est en $\\frac{\\pi}{3}$, pas en $\\frac{\\pi}{6}$.', 'Minimum en π/6')]})

# 5a89b292 — cos et sin des angles remarquables (v3 : échange écarté, cf. en-tête)
E('5a89b292', 1, {}, ['1', '0'], {0: [('0', '0', M_SINUS_DONNE, 'Sinus à la place')],
                                  1: [('1', '1', M_COSINUS_DONNE, 'Cosinus à la place')]})
M_PI4 = 'Cette valeur est celle de $\\frac{\\pi}{4}$.'
E('5a89b292', 2, {}, ['\\frac{\\sqrt{3}}{2}', '\\frac{1}{2}'], {
    0: [('\\frac{1}{2}', '\\frac{1}{2}', M_SINUS_DONNE, 'Sinus à la place'),
        ('\\frac{\\sqrt{2}}{2}', '\\frac{\\sqrt{2}}{2}', M_PI4, 'Valeur de π/4')],
    1: [('\\frac{\\sqrt{3}}{2}', '\\frac{\\sqrt{3}}{2}', M_COSINUS_DONNE, 'Cosinus à la place'),
        ('\\frac{\\sqrt{2}}{2}', '\\frac{\\sqrt{2}}{2}', M_PI4, 'Valeur de π/4')]})
M_BISSECTRICE = 'Cette valeur est celle de $\\frac{\\pi}{6}$ ou de $\\frac{\\pi}{3}$ : pour $\\frac{\\pi}{4}$, ' \
    'le point est sur la bissectrice, son cosinus et son sinus sont égaux.'
E('5a89b292', 3, {}, ['\\frac{\\sqrt{2}}{2}', '\\frac{\\sqrt{2}}{2}'], {
    i: [('\\frac{1}{2}', '\\frac{1}{2}', M_BISSECTRICE, 'Valeur de π/6 ou π/3 (1/2)'),
        ('\\frac{\\sqrt{3}}{2}', '\\frac{\\sqrt{3}}{2}', M_BISSECTRICE, 'Valeur de π/6 ou π/3 (√3/2)')]
    for i in (0, 1)})
E('5a89b292', 4, {}, ['\\frac{1}{2}', '\\frac{\\sqrt{3}}{2}'], {
    0: [('\\frac{\\sqrt{3}}{2}', '\\frac{\\sqrt{3}}{2}', M_SINUS_DONNE, 'Sinus à la place'),
        ('\\frac{\\sqrt{2}}{2}', '\\frac{\\sqrt{2}}{2}', M_PI4, 'Valeur de π/4')],
    1: [('\\frac{1}{2}', '\\frac{1}{2}', M_COSINUS_DONNE, 'Cosinus à la place'),
        ('\\frac{\\sqrt{2}}{2}', '\\frac{\\sqrt{2}}{2}', M_PI4, 'Valeur de π/4')]})
E('5a89b292', 5, {}, ['0', '1'], {0: [('1', '1', M_SINUS_DONNE, 'Sinus à la place')],
                                  1: [('0', '0', M_COSINUS_DONNE, 'Cosinus à la place')]})

# 679a2e3e — angles associés (v3 : « sinus à la place » écarté, cf. en-tête)
for num, r, cos_r, sin_r in ((1, '\\frac{5\\pi}{6}', '-\\frac{\\sqrt{3}}{2}', '\\frac{1}{2}'),
                             (2, '-\\frac{\\pi}{3}', '\\frac{1}{2}', '-\\frac{\\sqrt{3}}{2}')):
    E('679a2e3e', num, {'r': r}, [cos_r, sin_r], {
        0: [('{{eval:-cos(n*\\pi/12)}}', cos_r[1:] if cos_r.startswith('-') else '-' + cos_r, M_SIGNE,
             'Signe du cosinus'),
            ('{{eval:sin(n*\\pi/12)}}', sin_r, M_SINUS_DONNE, 'Sinus à la place')],
        1: [('{{eval:-sin(n*\\pi/12)}}', sin_r[1:] if sin_r.startswith('-') else '-' + sin_r, M_SIGNE,
             'Signe du sinus'),
            ('{{eval:cos(n*\\pi/12)}}', cos_r, M_COSINUS_DONNE, 'Cosinus à la place')]})
E('679a2e3e', 3, {'r': '\\frac{7\\pi}{6}'}, ['-\\frac{\\sqrt{3}}{2}', '-\\frac{1}{2}'], {
    0: [('{{eval:-cos(n*\\pi/12)}}', '\\frac{\\sqrt{3}}{2}', M_SIGNE, 'Signe du cosinus')],
    1: [('{{eval:-sin(n*\\pi/12)}}', '\\frac{1}{2}', M_SIGNE, 'Signe du sinus')]})

# aad6c700 — lire le réel associé à un point (v4 : « point opposé » seul, cf. en-tête)
M_SYM_ABSCISSES = 'Ce réel est celui du point symétrique par rapport à l\'axe des abscisses : regarde si $M$ est ' \
    'au-dessus ou au-dessous de l\'axe.'
M_SYM_ORDONNEES = 'Ce réel est celui du point symétrique par rapport à l\'axe des ordonnées : regarde si $M$ est ' \
    'à droite ou à gauche de l\'axe.'
M_OPPOSE = 'Ce réel est celui du point diamétralement opposé : compte les crans depuis $I$.'


def lecture(var, d):
    """Erreurs d'une case qui lit `{{var}}` = p·π/d (demi-tour = d) : symétriques et point opposé."""
    return [
        (f'{{{{eval:-{var}*\\pi/{d}}}}}', M_SYM_ABSCISSES, 'Symétrique (axe des abscisses)'),
        (f'{{{{if:{var}>0|{{{{eval:({d}-{var})*\\pi/{d}}}}}|{{{{eval:(-{d}-{var})*\\pi/{d}}}}}}}}}', M_SYM_ORDONNEES,
         'Symétrique (axe des ordonnées)'),
        (f'{{{{if:{var}>0|{{{{eval:({var}-{d})*\\pi/{d}}}}}|{{{{eval:({var}+{d})*\\pi/{d}}}}}}}}}', M_OPPOSE,
         'Point opposé')]


def avec(erreurs, concretes):
    return [(t, c, m, lab) for (t, m, lab), c in zip(erreurs, concretes)]


E('aad6c700', 1, {'r': '\\frac{\\pi}{6}'}, ['\\frac{\\pi}{6}'], {0: avec(lecture('p', 6), [
    '-\\frac{\\pi}{6}', '\\frac{5\\pi}{6}', '-\\frac{5\\pi}{6}'])})
E('aad6c700', 2, {'r': '-\\frac{3\\pi}{4}'}, ['-\\frac{3\\pi}{4}'], {0: avec(lecture('p', 4), [
    '\\frac{3\\pi}{4}', '-\\frac{\\pi}{4}', '\\frac{\\pi}{4}'])})
E('aad6c700', 3, {'r': '\\frac{2\\pi}{3}'}, ['\\frac{2\\pi}{3}'], {0: avec(lecture('p', 3), [
    '-\\frac{2\\pi}{3}', '\\frac{\\pi}{3}', '-\\frac{\\pi}{3}'])})
E('aad6c700', 4, {'r': '\\frac{\\pi}{2}'}, ['\\frac{\\pi}{2}'], {0: [
    ('{{if:p>0|{{eval:(p-2)*\\pi/2}}|{{eval:(p+2)*\\pi/2}}}}', '-\\frac{\\pi}{2}', M_OPPOSE, 'Point opposé')]})
E('aad6c700', 5, {'r': '-\\frac{5\\pi}{6}', 's': '\\frac{\\pi}{4}'}, ['-\\frac{5\\pi}{6}', '\\frac{\\pi}{4}'], {
    0: avec(lecture('p', 6), ['\\frac{5\\pi}{6}', '-\\frac{\\pi}{6}', '\\frac{\\pi}{6}']),
    1: avec(lecture('q', 4), ['-\\frac{\\pi}{4}', '\\frac{3\\pi}{4}', '-\\frac{3\\pi}{4}'])})
E('aad6c700', 6, {'r': '-\\frac{\\pi}{3}', 's': '\\frac{3\\pi}{4}'}, ['-\\frac{\\pi}{3}', '\\frac{3\\pi}{4}'], {
    0: avec(lecture('p', 3), ['\\frac{\\pi}{3}', '-\\frac{2\\pi}{3}', '\\frac{2\\pi}{3}']),
    1: avec(lecture('q', 4), ['-\\frac{3\\pi}{4}', '\\frac{\\pi}{4}', '-\\frac{\\pi}{4}'])})

# f7194c9d — ramener un réel dans ]−π ; π] (mêmes erreurs que la v7, publiée)
M_SYMETRIQUE = 'Ce réel est celui du point symétrique : ajouter ou retirer des tours ne change pas le point, ' \
    'changer de signe le change.'


def ramener(d, negatif):
    """Erreurs de r = p·π/d (tour = 2d) ; `negatif` : le réel de l'énoncé est négatif (on ajoute des tours)."""
    plus = ('Tu as ajouté un tour de trop : ce réel est plus grand que $\\pi$.' if negatif
            else 'Ce réel est plus grand que $\\pi$ : retire encore un tour.')
    moins = ('Ce réel est plus petit que $-\\pi$ : ajoute encore un tour.' if negatif
             else 'Tu as retiré un tour de trop : ce réel est plus petit que $-\\pi$.')
    return [
        (f'{{{{eval:-p*\\pi/{d}}}}}', M_SYMETRIQUE, 'Symétrique'),
        (f'{{{{eval:(p+{2 * d})*\\pi/{d}}}}}', plus, 'Un tour de trop ajouté' if negatif else 'Un tour de moins'),
        (f'{{{{eval:(p-{2 * d})*\\pi/{d}}}}}', moins, 'Un tour de moins' if negatif else 'Un tour de trop')]


E('f7194c9d', 1, {'r': '\\frac{5\\pi}{6}', 'k': '1'}, ['\\frac{5\\pi}{6}'], {0: avec(ramener(6, False), [
    '-\\frac{5\\pi}{6}', '\\frac{17\\pi}{6}', '-\\frac{7\\pi}{6}'])})
E('f7194c9d', 2, {'r': '\\frac{\\pi}{4}', 'k': '2'}, ['\\frac{\\pi}{4}'], {0: avec(ramener(4, True), [
    '-\\frac{\\pi}{4}', '\\frac{9\\pi}{4}', '-\\frac{7\\pi}{4}'])})
E('f7194c9d', 3, {'r': '-\\frac{\\pi}{3}', 'k': '2'}, ['-\\frac{\\pi}{3}'], {0: avec(ramener(3, False), [
    '\\frac{\\pi}{3}', '\\frac{5\\pi}{3}', '-\\frac{7\\pi}{3}'])})
E('f7194c9d', 4, {'r': '-\\frac{5\\pi}{6}', 'k': '1'}, ['-\\frac{5\\pi}{6}'], {0: avec(ramener(6, True), [
    '\\frac{5\\pi}{6}', '\\frac{7\\pi}{6}', '-\\frac{17\\pi}{6}'])})
E('f7194c9d', 5, {'r': '\\frac{3\\pi}{4}', 'k': '1'}, ['\\frac{3\\pi}{4}'], {0: avec(ramener(4, False), [
    '-\\frac{3\\pi}{4}', '\\frac{11\\pi}{4}', '-\\frac{5\\pi}{4}'])})
E('f7194c9d', 6, {'r': '\\frac{2\\pi}{3}', 'k': '3'}, ['\\frac{2\\pi}{3}'], {0: avec(ramener(3, True), [
    '-\\frac{2\\pi}{3}', '\\frac{8\\pi}{3}', '-\\frac{4\\pi}{3}'])})

# ---------------------------------------------------------------------------------------------


def main():
    os.makedirs(SORTIE, exist_ok=True)
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        source = copy.deepcopy(m)
        for _, vi, variables, justes, cases in entrees:
            blanks = m['variations'][vi]['blanks']
            for ci, erreurs in cases.items():
                if source['variations'][vi]['blanks'][ci].get('expectedErrors'):
                    raise SystemExit(f'{id8} v{vi + 1} case {ci + 1} : erreurs déjà prévues')
                deja = blanks[ci].setdefault('expectedErrors', [])
                for tmpl, conc, msg, label, *rendu in erreurs:
                    deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi + 1} : erreur prévue « {label} »' + (f' ({variables})' if variables else ''),
                        'variationIndex': vi, 'variables': dict(variables), 'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': rendu[0] if rendu else msg}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi + 1} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': dict(variables), 'answers': list(justes), 'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


if __name__ == '__main__':
    main()
