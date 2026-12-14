"""Erreurs prévues de 8 modèles publiés repris dans les séries de « Sinus et cosinus » (Tle spé), lot a (partie 1).

Même démarche que le lot des Équations de l'espace (docs/wip/questions/series-tspe-equations-espace-erreurs-a.py) :
de vraies erreurs d'élèves par case d'écriture sans erreur, moins celles qui égaleraient la bonne réponse sur un
tirage — vérifié par `verifier()` sur TOUS les tirages (variables énumérées, valeurs comparées numériquement, une
fonction de x en plusieurs points, un intervalle par ses bornes) — et une spec `incorrect` par erreur. Rien d'autre
ne change.

Lit l'instantané de prod scripts/questions/tspe-series-trigo-publies/<id8>.json, écrit
scripts/questions/tspe-series-trigo-erreurs/<id8>.json. Les messages attendus sont recopiés tels que le juge les
réécrit (le « rendu », 5e élément d'une erreur, quand il diffère).

Une entrée : E(id8, variation (indice 0 = « variation 1 » de question:specs), variables de la spec, réponses justes
sous ces variables, {case: [(réponse du modèle, réponse sous ces variables, message, libellé[, rendu]), …]}).

Cases laissées sans erreur : aucune (toutes les cases d'écriture des variations demandées en reçoivent). Seules les
cases à choix de fe0dd759 (variations 1 et 5) n'en prennent pas, comme toute case à choix.

Dans cet en-tête, « vN » compte les variations à partir de 1, comme question:specs ; dans E() et dans les
descriptions des specs ajoutées, l'indice part de 0 (comme le générateur du lot des Équations de l'espace).
Tirages parcourus par verifier() : 267 (toutes les valeurs des variables de chaque variation).

Candidates écartées parce qu'elles égalent la bonne réponse sur un tirage :
- 7026a36a v1 « confusion cos/sin » [π/2 − a ; π] : égale [a ; π] pour a = π/4.
- 68db64b0 v1 « signe oublié » |a| + b : égale a + b pour a > 0.
- f96d3e43 v1 « a + b sans valeur absolue » (et v2 « b − a ») : égale la bonne réponse pour a > 0 (a < 0) ;
  v2 « −1, minimum de cos » : égale b − |a| quand b = |a| − 1 ; « b, ordonnée moyenne oubliée » : |a| seul égale
  |a| + b pour b = 0.
- fe0dd759 v3 « 1/sin² au lieu de 1/cos² » : égale 2 en π/4.
- 7df468d6 v3 « aπ » et « 2π » ensemble : même valeur pour a = 2 (deux erreurs prévues d'une case ne doivent pas
  coïncider) ; seule aπ est gardée.

Usage : python3 docs/wip/questions/series-tspe-trigo-erreurs-a.py
"""
import copy
import json
import math
import os

SOURCE = 'scripts/questions/tspe-series-trigo-publies'
SORTIE = 'scripts/questions/tspe-series-trigo-erreurs'

ENTREES = []
VERIFS = []

PI = math.pi


def E(id8, vi, variables, justes, cases):
    ENTREES.append((id8, vi, variables, justes, cases))


def V(id8, vi, ci, tirages, juste, erreurs):
    """Vérification : `juste` et chaque fonction de `erreurs` rendent une valeur comparable pour un tirage."""
    VERIFS.append((id8, vi, ci, tirages, juste, erreurs))


def fonction(f):
    """Une fonction de x vue par ses valeurs en quelques points."""
    return tuple(round(f(x), 9) for x in (0.3, 0.7, 1.1, 2.3, -1.7))


def intervalles(*morceaux):
    return tuple(sorted((round(a, 9), round(b, 9)) for a, b in morceaux))


def nombre(v):
    return round(v, 9)


SIGNES = [s * k for k in range(2, 7) for s in (1, -1)]

# ---------------------------------------------------------------------------------------------

# 0a2d3681 — dériver une fonction construite avec cos et sin
M_SIN_COS = 'La dérivée de $\\cos x$ est $-\\sin x$ : attention au signe.'
E('0a2d3681', 0, {'a': 3, 'b': -4}, ['3\\cos x+4\\sin x'], {0: [
    ('{{a}}\\cos x{{b;+}}\\sin x', '3\\cos x-4\\sin x', M_SIN_COS, 'Signe de la dérivée de cos'),
    ('{{eval:-a}}\\cos x{{b;+}}\\sin x', '-3\\cos x-4\\sin x', 'La dérivée de $\\sin x$ est $\\cos x$ et celle de '
     '$\\cos x$ est $-\\sin x$ : tu as échangé les signes.', 'Signes des deux dérivées échangés',
     'La dérivée de $\\sin x$ est $\\cos x$ et celle de $\\cos x$ est $-\\sin x$ : tu as échangé les signes.')]})
V('0a2d3681', 0, 0, [{'a': a, 'b': b} for a in range(2, 7) for b in SIGNES],
  lambda a, b: fonction(lambda x: a * math.cos(x) - b * math.sin(x)),
  [lambda a, b: fonction(lambda x: a * math.cos(x) + b * math.sin(x)),
   lambda a, b: fonction(lambda x: -a * math.cos(x) + b * math.sin(x))])

E('0a2d3681', 1, {'a': 5, 'b': 3}, ['5-3\\sin x'], {0: [
    ('{{a}}{{b;+}}\\sin x', '5+3\\sin x', M_SIN_COS, 'Signe de la dérivée de cos'),
    ('{{a}}x{{eval:-b;+}}\\sin x', '5x-3\\sin x', 'La dérivée de $ax$ est le nombre $a$ : le $x$ disparaît.',
     'ax non dérivé')]})
V('0a2d3681', 1, 0, [{'a': a, 'b': b} for a in range(2, 7) for b in SIGNES],
  lambda a, b: fonction(lambda x: a - b * math.sin(x)),
  [lambda a, b: fonction(lambda x: a + b * math.sin(x)),
   lambda a, b: fonction(lambda x: a * x - b * math.sin(x))])

M_PRODUIT = 'La dérivée d\'un produit n\'est pas le produit des dérivées : $(uv)\'=u\'v+uv\'$.'
E('0a2d3681', 2, {'a': 3}, ['3\\sin x+3x\\cos x'], {0: [
    ('{{a}}\\cos x', '3\\cos x', M_PRODUIT, 'Produit des dérivées'),
    ('{{a}}x\\cos x', '3x\\cos x', 'Il manque le terme $u\'v$ : la dérivée de $ax$ multiplie $\\sin x$.',
     'Terme u\'v oublié'),
    ('{{a}}\\sin x-{{a}}x\\cos x', '3\\sin x-3x\\cos x', 'La dérivée de $\\sin x$ est $\\cos x$, sans signe moins.',
     'Signe de la dérivée de sin')]})
V('0a2d3681', 2, 0, [{'a': a} for a in range(2, 6)],
  lambda a: fonction(lambda x: a * math.sin(x) + a * x * math.cos(x)),
  [lambda a: fonction(lambda x: a * math.cos(x)),
   lambda a: fonction(lambda x: a * x * math.cos(x)),
   lambda a: fonction(lambda x: a * math.sin(x) - a * x * math.cos(x))])

E('0a2d3681', 3, {}, ['2x\\cos x-x^{2}\\sin x'], {0: [
    ('-2x\\sin x', '-2x\\sin x', M_PRODUIT, 'Produit des dérivées'),
    ('2x\\cos x+x^{2}\\sin x', '2x\\cos x+x^{2}\\sin x', M_SIN_COS, 'Signe de la dérivée de cos'),
    ('-x^{2}\\sin x', '-x^{2}\\sin x', 'Il manque le terme $u\'v$ : la dérivée de $x^2$ multiplie $\\cos x$.',
     'Terme u\'v oublié')]})
V('0a2d3681', 3, 0, [{}],
  lambda: fonction(lambda x: 2 * x * math.cos(x) - x * x * math.sin(x)),
  [lambda: fonction(lambda x: -2 * x * math.sin(x)),
   lambda: fonction(lambda x: 2 * x * math.cos(x) + x * x * math.sin(x)),
   lambda: fonction(lambda x: -x * x * math.sin(x))])

# 5072030d — lire la période sur une courbe
M_DEMI = 'Entre un maximum et le minimum qui suit, il n\'y a qu\'une demi-période : lis l\'écart entre deux maximums ' \
    'consécutifs.'
M_ZEROS = 'Deux zéros consécutifs ne sont séparés que d\'une demi-période : lis l\'écart entre deux maximums ' \
    'consécutifs.'
M_2PI = 'La courbe ne se répète pas tous les $2\\pi$ : lis sur le graphique l\'écart entre deux maximums consécutifs.'
E('5072030d', 0, {'a': 4, 'c': 1}, ['\\frac{\\pi}{2}'], {0: [
    ('{{if:a==2|\\frac{\\pi}{2}|\\frac{\\pi}{4}}}', '\\frac{\\pi}{4}', M_DEMI, 'Demi-période'),
    ('2\\pi', '2\\pi', M_2PI, '2π récité')]})
V('5072030d', 0, 0, [{'a': a} for a in (2, 4)],
  lambda a: nombre(2 * PI / a), [lambda a: nombre(PI / a), lambda a: nombre(2 * PI)])
E('5072030d', 1, {'c': 1}, ['\\frac{2\\pi}{3}'], {0: [
    ('\\frac{\\pi}{3}', '\\frac{\\pi}{3}', M_ZEROS, 'Demi-période'),
    ('2\\pi', '2\\pi', M_2PI, '2π récité')]})
V('5072030d', 1, 0, [{}], lambda: nombre(2 * PI / 3), [lambda: nombre(PI / 3), lambda: nombre(2 * PI)])
E('5072030d', 2, {'c': 1}, ['4\\pi'], {0: [
    ('2\\pi', '2\\pi', M_DEMI, 'Demi-période')]})
V('5072030d', 2, 0, [{}], lambda: nombre(4 * PI), [lambda: nombre(2 * PI)])
E('5072030d', 3, {'c': 1}, ['2'], {0: [
    ('1', '1', M_ZEROS, 'Demi-période'),
    ('2\\pi', '2\\pi', 'Lis la période sur l\'axe des abscisses, gradué ici en nombres entiers : la courbe ne se '
     'répète pas tous les $2\\pi$.', '2π récité')]})
V('5072030d', 3, 0, [{}], lambda: nombre(2), [lambda: nombre(1), lambda: nombre(2 * PI)])

# 68db64b0 — lire une image sur une courbe
M_ABSCISSE = 'Tu as donné l\'abscisse : l\'image est l\'ordonnée du point de la courbe.'
E('68db64b0', 0, {'a': -2, 'b': 1}, ['-1'], {0: [
    ('{{b}}', '1', 'Repère d\'abord $\\frac{\\pi}{2}$ sur l\'axe des abscisses, entre $0$ et $\\pi$, puis lis '
     'l\'ordonnée du point de la courbe.', 'Lecture en 0'),
    ('{{eval:b-a}}', '3', 'Attention au signe de l\'abscisse : lis l\'ordonnée en $\\frac{\\pi}{2}$, à droite de '
     '$0$, pas en $-\\frac{\\pi}{2}$.', 'Lecture en −π/2'),
    ('\\frac{\\pi}{2}', '\\frac{\\pi}{2}', M_ABSCISSE, 'Abscisse donnée')]})
TIRAGES_AB = [{'a': a, 'b': b} for a in (1, 2, 3, -1, -2, -3) for b in range(-2, 3)]
V('68db64b0', 0, 0, TIRAGES_AB, lambda a, b: nombre(a + b),
  [lambda a, b: nombre(b), lambda a, b: nombre(b - a), lambda a, b: nombre(PI / 2)])
E('68db64b0', 1, {'a': -2, 'b': 1}, ['3'], {0: [
    ('{{eval:a+b}}', '-1', 'Repère d\'abord $\\pi$ sur l\'axe des abscisses, puis lis l\'ordonnée du point de la '
     'courbe : tu as lu en $0$.', 'Lecture en 0'),
    ('{{b}}', '1', 'Repère $\\pi$ sur l\'axe des abscisses : tu as lu l\'ordonnée en $\\frac{\\pi}{2}$, une '
     'graduation trop tôt.', 'Lecture en π/2'),
    ('\\pi', '\\pi', M_ABSCISSE, 'Abscisse donnée')]})
V('68db64b0', 1, 0, TIRAGES_AB, lambda a, b: nombre(b - a),
  [lambda a, b: nombre(a + b), lambda a, b: nombre(b), lambda a, b: nombre(PI)])

# 7026a36a — plus grand intervalle de croissance / décroissance (a = π/6, π/4 ou π/3)
FRACS = {'\\frac{\\pi}{6}': PI / 6, '\\frac{\\pi}{4}': PI / 4, '\\frac{\\pi}{3}': PI / 3}
M_SENS_CROIT = '$f$ est croissante là où $f\'(x)\\geqslant 0$ : vérifie le signe de $f\'$ sur l\'intervalle que tu ' \
    'donnes.'
M_SENS_DECROIT = '$f$ est décroissante là où $f\'(x)\\leqslant 0$ : vérifie le signe de $f\'$ sur l\'intervalle que ' \
    'tu donnes.'
E('7026a36a', 0, {'a': '\\frac{\\pi}{3}'}, ['[\\frac{\\pi}{3};\\pi]'], {0: [
    ('[0;{{a}}]', '[0;\\frac{\\pi}{3}]', M_SENS_CROIT, 'Sens inversé')]})
V('7026a36a', 0, 0, [{'a': v} for v in FRACS.values()], lambda a: intervalles((a, PI)),
  [lambda a: intervalles((0, a))])
E('7026a36a', 1, {'a': '\\frac{\\pi}{6}'}, ['[\\frac{\\pi}{6};\\frac{5\\pi}{6}]'], {0: [
    ('[{{a}};\\pi]', '[\\frac{\\pi}{6};\\pi]', 'Sur $\\left[0\\,;\\pi\\right]$, l\'équation $\\sin x=\\sin a$ a '
     'deux solutions, $a$ et $\\pi-a$ : $f\'$ redevient positive après $\\pi-a$.', 'Seconde solution oubliée'),
    ('[0;{{a}}]\\cup[{{if:u==1|\\frac{\\pi}{ {{w}} }|\\frac{ {{u}}\\pi}{ {{w}} }}};\\pi]',
     '[0;\\frac{\\pi}{6}]\\cup[\\frac{5\\pi}{6};\\pi]', M_SENS_DECROIT, 'Croissance donnée')]})
V('7026a36a', 1, 0, [{'a': v} for v in FRACS.values()], lambda a: intervalles((a, PI - a)),
  [lambda a: intervalles((a, PI)), lambda a: intervalles((0, a), (PI - a, PI))])
E('7026a36a', 2, {'a': '\\frac{\\pi}{3}'}, ['[0;\\frac{\\pi}{3}]'], {0: [
    ('[{{a}};\\pi]', '[\\frac{\\pi}{3};\\pi]', M_SENS_CROIT, 'Sens inversé')]})
V('7026a36a', 2, 0, [{'a': v} for v in FRACS.values()], lambda a: intervalles((0, a)),
  [lambda a: intervalles((a, PI))])

# 77b5e06d — variations de cos et sin sur [−π ; π]
M_CONF_SIN = 'Tu as donné les variations de $\\sin$ : pense au cercle trigonométrique, $\\cos x$ est l\'abscisse du ' \
    'point.'
M_CONF_COS = 'Tu as donné les variations de $\\cos$ : pense au cercle trigonométrique, $\\sin x$ est l\'ordonnée du ' \
    'point.'
M_SENS_COS = 'C\'est l\'autre sens : $\\cos$ va de $-1$ en $-\\pi$ à $1$ en $0$, puis redescend à $-1$ en $\\pi$.'
E('77b5e06d', 0, {}, ['[-\\pi;0]'], {0: [
    ('[0;\\pi]', '[0;\\pi]', M_SENS_COS, 'Sens inversé'),
    ('[-\\frac{\\pi}{2};\\frac{\\pi}{2}]', '[-\\frac{\\pi}{2};\\frac{\\pi}{2}]', M_CONF_SIN, 'Confusion avec sin')]})
V('77b5e06d', 0, 0, [{}], lambda: intervalles((-PI, 0)),
  [lambda: intervalles((0, PI)), lambda: intervalles((-PI / 2, PI / 2))])
E('77b5e06d', 1, {}, ['[0;\\pi]'], {0: [
    ('[-\\pi;0]', '[-\\pi;0]', M_SENS_COS, 'Sens inversé'),
    ('[-\\pi;-\\frac{\\pi}{2}]\\cup[\\frac{\\pi}{2};\\pi]', '[-\\pi;-\\frac{\\pi}{2}]\\cup[\\frac{\\pi}{2};\\pi]',
     M_CONF_SIN, 'Confusion avec sin')]})
V('77b5e06d', 1, 0, [{}], lambda: intervalles((0, PI)),
  [lambda: intervalles((-PI, 0)), lambda: intervalles((-PI, -PI / 2), (PI / 2, PI))])
E('77b5e06d', 2, {}, ['[-\\frac{\\pi}{2};\\frac{\\pi}{2}]'], {0: [
    ('[0;\\frac{\\pi}{2}]', '[0;\\frac{\\pi}{2}]', '$\\sin$ croît aussi sur $\\left[-\\frac{\\pi}{2}\\,;0\\right]$, '
     'de $-1$ à $0$ : prends le plus grand intervalle.', 'Moitié seulement'),
    ('[-\\pi;0]', '[-\\pi;0]', M_CONF_COS, 'Confusion avec cos')]})
V('77b5e06d', 2, 0, [{}], lambda: intervalles((-PI / 2, PI / 2)),
  [lambda: intervalles((0, PI / 2)), lambda: intervalles((-PI, 0))])
E('77b5e06d', 3, {}, ['[-\\pi;-\\frac{\\pi}{2}]\\cup[\\frac{\\pi}{2};\\pi]'], {0: [
    ('[\\frac{\\pi}{2};\\pi]', '[\\frac{\\pi}{2};\\pi]', '$\\sin$ décroît aussi sur '
     '$\\left[-\\pi\\,;-\\frac{\\pi}{2}\\right]$, de $0$ à $-1$ : donne la réunion des deux intervalles.',
     'Un seul morceau'),
    ('[-\\frac{\\pi}{2};\\frac{\\pi}{2}]', '[-\\frac{\\pi}{2};\\frac{\\pi}{2}]', 'Sur cet intervalle, $\\sin$ est '
     'croissante : elle va de $-1$ à $1$.', 'Croissance donnée'),
    ('[0;\\pi]', '[0;\\pi]', M_CONF_COS, 'Confusion avec cos')]})
V('77b5e06d', 3, 0, [{}], lambda: intervalles((-PI, -PI / 2), (PI / 2, PI)),
  [lambda: intervalles((PI / 2, PI)), lambda: intervalles((-PI / 2, PI / 2)), lambda: intervalles((0, PI))])

# 7df468d6 — période de cos(ax), sin(ax + b), cos(x/a), k sin(πx)
M_MULT = 'La période se divise par le coefficient de $x$ : $T=\\frac{2\\pi}{a}$, pas $2\\pi a$.'
M_MOITIE = 'La période de $\\cos$ et de $\\sin$ est $2\\pi$, pas $\\pi$ : $T=\\frac{2\\pi}{a}$.'
M_2PI_A = 'Le coefficient de $x$ change la période : $T=\\frac{2\\pi}{a}$.'
for vi, var in ((0, {'a': 3}), (1, {'a': 5, 'b': -2})):
    E('7df468d6', vi, var, ['\\frac{2\\pi}{3}' if vi == 0 else '\\frac{2\\pi}{5}'], {0: [
        ('2\\pi', '2\\pi', M_2PI_A, '2π récité'),
        ('{{eval:2*a}}\\pi', '6\\pi' if vi == 0 else '10\\pi', M_MULT, 'Multiplié au lieu de divisé'),
        ('\\frac{\\pi}{ {{a}} }', '\\frac{\\pi}{3}' if vi == 0 else '\\frac{\\pi}{5}', M_MOITIE, 'π au lieu de 2π')]})
    V('7df468d6', vi, 0, [{'a': a} for a in range(2, 7)], lambda a: nombre(2 * PI / a),
      [lambda a: nombre(2 * PI), lambda a: nombre(2 * PI * a), lambda a: nombre(PI / a)])
E('7df468d6', 2, {'a': 3}, ['6\\pi'], {0: [
    ('\\frac{2\\pi}{ {{a}} }', '\\frac{2\\pi}{3}', 'Ici le coefficient de $x$ est $\\frac{1}{a}$ : '
     '$T=2\\pi\\div\\frac{1}{a}=2\\pi a$.', 'Divisé au lieu de multiplié'),
    ('{{a}}\\pi', '3\\pi', 'La période de $\\cos$ est $2\\pi$, pas $\\pi$ : $T=2\\pi a$.', 'π au lieu de 2π')]})
V('7df468d6', 2, 0, [{'a': a} for a in range(2, 6)], lambda a: nombre(2 * PI * a),
  [lambda a: nombre(2 * PI / a), lambda a: nombre(PI * a)])
E('7df468d6', 3, {'k': 4}, ['2'], {0: [
    ('2\\pi', '2\\pi', 'Le coefficient de $x$ est $\\pi$ : $T=\\frac{2\\pi}{\\pi}$.', '2π récité'),
    ('2\\pi^{2}', '2\\pi^{2}', 'La période se divise par le coefficient de $x$ : $T=\\frac{2\\pi}{\\pi}$, pas '
     '$2\\pi\\times\\pi$.', 'Multiplié au lieu de divisé'),
    ('\\frac{1}{2}', '\\frac{1}{2}', 'Tu as renversé la fraction : $T=\\frac{2\\pi}{\\pi}$, pas '
     '$\\frac{\\pi}{2\\pi}$.', 'Fraction renversée')]})
V('7df468d6', 3, 0, [{'k': k} for k in range(2, 6)], lambda k: nombre(2),
  [lambda k: nombre(2 * PI), lambda k: nombre(2 * PI * PI), lambda k: nombre(0.5)])

# f96d3e43 — maximum, minimum lus sur une courbe
M_VALEUR = 'On demande une valeur de $f$, lue sur l\'axe des ordonnées, pas l\'abscisse où elle est atteinte.'
E('f96d3e43', 0, {'a': -2, 'b': 1}, ['3'], {0: [
    ('{{eval:b-abs(a)}}', '-1', 'C\'est le minimum : le maximum est l\'ordonnée du point le plus haut de la courbe.',
     'Minimum donné'),
    ('{{if:a>0|\\frac{\\pi}{2}|\\frac{3\\pi}{2}}}', '\\frac{3\\pi}{2}', M_VALEUR, 'Abscisse donnée')]})
V('f96d3e43', 0, 0, TIRAGES_AB, lambda a, b: nombre(abs(a) + b),
  [lambda a, b: nombre(b - abs(a)), lambda a, b: nombre(PI / 2 if a > 0 else 3 * PI / 2)])
E('f96d3e43', 1, {'a': 2, 'b': 1}, ['-1'], {0: [
    ('{{eval:abs(a)+b}}', '3', 'C\'est le maximum : le minimum est l\'ordonnée du point le plus bas de la courbe.',
     'Maximum donné'),
    ('{{if:a>0|\\pi|2\\pi}}', '\\pi', M_VALEUR, 'Abscisse donnée')]})
V('f96d3e43', 1, 0, TIRAGES_AB, lambda a, b: nombre(b - abs(a)),
  [lambda a, b: nombre(abs(a) + b), lambda a, b: nombre(PI if a > 0 else 2 * PI)])

# fe0dd759 — tangente (v2 : dérivée par le quotient ; v3 : nombre dérivé ; v4 : tangente en π/4)
E('fe0dd759', 1, {}, ['1'], {0: [
    ('\\cos^2(x)-\\sin^2(x)', '\\cos^2(x)-\\sin^2(x)', 'La dérivée de $\\cos$ est $-\\sin$ : le numérateur '
     '$u\'v-uv\'$ devient $\\cos^2 x+\\sin^2 x$.', 'Dérivée de cos sans signe'),
    ('\\sin^2(x)-\\cos^2(x)', '\\sin^2(x)-\\cos^2(x)', 'Garde l\'ordre de la formule $\\left(\\frac{u}{v}\\right)\'='
     '\\frac{u\'v-uv\'}{v^2}$ et la dérivée de $\\cos$, qui est $-\\sin$.', 'Ordre et signe'),
    ('-1', '-1', 'Garde l\'ordre de la formule : le numérateur est $u\'v-uv\'$, pas $uv\'-u\'v$.', 'Ordre inversé')]})
V('fe0dd759', 1, 0, [{}], lambda: fonction(lambda x: 1.0),
  [lambda: fonction(lambda x: math.cos(x) ** 2 - math.sin(x) ** 2),
   lambda: fonction(lambda x: math.sin(x) ** 2 - math.cos(x) ** 2),
   lambda: fonction(lambda x: -1.0)])

ANGLES = [PI / 6, PI / 4, PI / 3]
E('fe0dd759', 2, {'r': 0}, ['\\frac{4}{3}'], {0: [
    ('{{if:r==0|\\frac{3}{4}|{{if:r==1|\\frac{1}{2}|\\frac{1}{4}}}}}', '\\frac{3}{4}', 'Tu as calculé $\\cos^2$ : '
     'le nombre dérivé est son inverse, $\\frac{1}{\\cos^2}$.', 'cos² au lieu de 1/cos²'),
    ('{{if:r==0|\\frac{2}{\\sqrt{3}}|{{if:r==1|\\sqrt{2}|2}}}}', '\\frac{2}{\\sqrt{3}}', 'N\'oublie pas le carré : '
     'c\'est $\\frac{1}{\\cos^2}$, pas $\\frac{1}{\\cos}$.', '1/cos'),
    ('{{if:r==0|\\frac{1}{\\sqrt{3}}|{{if:r==1|1|\\sqrt{3}}}}}', '\\frac{1}{\\sqrt{3}}', 'Tu as calculé la valeur de '
     '$\\tan$ : on demande celle de sa dérivée, $\\frac{1}{\\cos^2}$.', 'tan au lieu de tan\'')]})
V('fe0dd759', 2, 0, [{'r': r} for r in range(3)], lambda r: nombre(1 / math.cos(ANGLES[r]) ** 2),
  [lambda r: nombre(math.cos(ANGLES[r]) ** 2), lambda r: nombre(1 / math.cos(ANGLES[r])),
   lambda r: nombre(math.tan(ANGLES[r]))])

E('fe0dd759', 3, {}, ['2', '1-\\frac{\\pi}{2}'], {
    0: [('1', '1', 'Le coefficient directeur est le nombre dérivé $\\tan\'\\left(\\frac{\\pi}{4}\\right)$, pas '
         '$\\tan\\left(\\frac{\\pi}{4}\\right)$.', 'tan au lieu de tan\''),
        ('\\frac{1}{2}', '\\frac{1}{2}', 'Tu as calculé $\\cos^2\\left(\\frac{\\pi}{4}\\right)$ : le coefficient '
         'directeur est son inverse.', 'cos² au lieu de 1/cos²'),
        ('\\sqrt{2}', '\\sqrt{2}', 'N\'oublie pas le carré : $\\tan\'=\\frac{1}{\\cos^2}$.', '1/cos')],
    1: [('1', '1', 'La tangente est $y=f\'(a)(x-a)+f(a)$ : en développant, $-f\'(a)\\times a$ s\'ajoute à $f(a)$.',
         'Terme −f\'(a)a oublié'),
        ('1+\\frac{\\pi}{2}', '1+\\frac{\\pi}{2}', 'Attention au signe : $f\'(a)(x-a)$ donne $-f\'(a)\\times a$.',
         'Signe'),
        ('1-\\frac{\\pi}{4}', '1-\\frac{\\pi}{4}', 'En développant $f\'(a)(x-a)$, le terme constant est '
         '$-f\'(a)\\times a$ : n\'oublie pas $f\'(a)$.', 'f\'(a) oublié dans la constante')]})
V('fe0dd759', 3, 0, [{}], lambda: nombre(2),
  [lambda: nombre(1), lambda: nombre(0.5), lambda: nombre(math.sqrt(2))])
V('fe0dd759', 3, 1, [{}], lambda: nombre(1 - PI / 2),
  [lambda: nombre(1), lambda: nombre(1 + PI / 2), lambda: nombre(1 - PI / 4)])

# Messages tels que le juge les réécrit (« obtenu » de question:specs)
RENDUS = {
    'La dérivée de $ax$ est le nombre $a$ : le $x$ disparaît.':
        'La dérivée de $a x$ est le nombre $a$ : le $x$ disparaît.',
    "Il manque le terme $u'v$ : la dérivée de $ax$ multiplie $\\sin x$.":
        "Il manque le terme $u' v$ : la dérivée de $a x$ multiplie $\\sin x$.",
    "Il manque le terme $u'v$ : la dérivée de $x^2$ multiplie $\\cos x$.":
        "Il manque le terme $u' v$ : la dérivée de $x^2$ multiplie $\\cos x$.",
    "La courbe ne se répète pas tous les $2\\pi$ : lis sur le graphique l'écart entre deux maximums consécutifs.":
        "La courbe ne se répète pas tous les $2 \\pi$ : lis sur le graphique l'écart entre deux maximums consécutifs.",
    "Lis la période sur l'axe des abscisses, gradué ici en nombres entiers : la courbe ne se répète pas tous les $2\\pi$.":
        "Lis la période sur l'axe des abscisses, gradué ici en nombres entiers : la courbe ne se répète pas tous les $2 \\pi$.",
    "Sur $\\left[0\\,;\\pi\\right]$, l'équation $\\sin x=\\sin a$ a deux solutions, $a$ et $\\pi-a$ : $f'$ redevient positive après $\\pi-a$.":
        "Sur $\\left[0\\,;\\pi\\right]$, l'équation $\\sin x=\\sin a$ a deux solutions, $a$ et $\\pi - a$ : $f'$ redevient positive après $\\pi - a$.",
    'La période se divise par le coefficient de $x$ : $T=\\frac{2\\pi}{a}$, pas $2\\pi a$.':
        'La période se divise par le coefficient de $x$ : $T=\\frac{2\\pi}{a}$, pas $2 \\pi a$.',
    'La période de $\\cos$ et de $\\sin$ est $2\\pi$, pas $\\pi$ : $T=\\frac{2\\pi}{a}$.':
        'La période de $\\cos$ et de $\\sin$ est $2 \\pi$, pas $\\pi$ : $T=\\frac{2\\pi}{a}$.',
    'La période de $\\cos$ est $2\\pi$, pas $\\pi$ : $T=2\\pi a$.':
        'La période de $\\cos$ est $2 \\pi$, pas $\\pi$ : $T = 2 \\pi a$.',
    "La dérivée de $\\cos$ est $-\\sin$ : le numérateur $u'v-uv'$ devient $\\cos^2 x+\\sin^2 x$.":
        "La dérivée de $\\cos$ est $-\\sin$ : le numérateur $u' v - u v'$ devient $\\cos^2 x+\\sin^2 x$.",
    "Garde l'ordre de la formule : le numérateur est $u'v-uv'$, pas $uv'-u'v$.":
        "Garde l'ordre de la formule : le numérateur est $u' v - u v'$, pas $u v' - u' v$.",
    "La tangente est $y=f'(a)(x-a)+f(a)$ : en développant, $-f'(a)\\times a$ s'ajoute à $f(a)$.":
        "La tangente est $y = f'\\left( a \\right) \\left( x - a \\right) + f\\left( a \\right)$ : en développant, $-f'(a)\\times a$ s'ajoute à $f\\left( a \\right)$.",
    "Attention au signe : $f'(a)(x-a)$ donne $-f'(a)\\times a$.":
        "Attention au signe : $f'\\left( a \\right) \\left( x - a \\right)$ donne $-f'(a)\\times a$.",
    "En développant $f'(a)(x-a)$, le terme constant est $-f'(a)\\times a$ : n'oublie pas $f'(a)$.":
        "En développant $f'\\left( a \\right) \\left( x - a \\right)$, le terme constant est $-f'(a)\\times a$ : n'oublie pas $f'\\left( a \\right)$.",
}

# ---------------------------------------------------------------------------------------------


def verifier():
    """Aucune erreur n'égale la bonne réponse, ni une autre erreur de la même case, sur aucun tirage."""
    tirages = 0
    vus = set()
    for id8, vi, ci, liste, juste, erreurs in VERIFS:
        vus.add((id8, vi, ci))
        n_erreurs = next(len(c[ci]) for i, v, _, _, c in ENTREES if i == id8 and v == vi)
        if n_erreurs != len(erreurs):
            raise SystemExit(f'{id8} v{vi} case {ci} : {n_erreurs} erreurs, {len(erreurs)} vérifiées')
        for t in liste:
            tirages += 1
            bon = juste(**t)
            valeurs = [f(**t) for f in erreurs]
            for k, val in enumerate(valeurs):
                if val == bon:
                    raise SystemExit(f'{id8} v{vi} case {ci} erreur {k} égale la bonne réponse sur {t}')
            if len(set(valeurs)) != len(valeurs):
                raise SystemExit(f'{id8} v{vi} case {ci} : deux erreurs de même valeur sur {t}')
    for id8, vi, _, _, cases in ENTREES:
        for ci in cases:
            if (id8, vi, ci) not in vus:
                raise SystemExit(f'{id8} v{vi} case {ci} : non vérifiée')
    return tirages


def main():
    tirages = verifier()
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
                    raise SystemExit(f'{id8} v{vi} case {ci} : erreurs déjà prévues')
                deja = blanks[ci].setdefault('expectedErrors', [])
                for tmpl, conc, msg, label, *rendu in erreurs:
                    deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} »' + (f' ({variables})' if variables else ''),
                        'variationIndex': vi,
                        'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect',
                                     'expectedErrorMessage': rendu[0] if rendu else RENDUS.get(msg, msg)}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(v) for k, v in variables.items()}, 'answers': list(justes),
                'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print(id8, sum(len(c) for _, _, _, _, cs in entrees for c in cs.values()), 'erreurs')
    print(len(par_id), 'modèles,', total, 'erreurs prévues,', tirages, 'tirages vérifiés →', SORTIE)


if __name__ == '__main__':
    main()
