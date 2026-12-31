"""Écrit les 8 modèles neufs du groupe « Colinéarité, alignement, parallélisme » (objectifs 21 à 25).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g5.py scripts/questions/2de-objectifs-vecteurs-colinearite
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], COLIN, N)
U, W, AB, AC, CD = v('u'), v('v'), v('AB'), v('AC'), v('CD')


def pose(nom, x, y):
    return point(nom, E(x), E(y))


# --- Objectif 21 : calculer le déterminant --------------------------------------------------------------------
def determinant(donnees, p, q, x1, y1, x2, y2, variables, avant, conditions=()):
    bon, somme, envers, ligne = (f'({x1})*({y2})-({y1})*({x2})', f'({x1})*({y2})+({y1})*({x2})', f'({y1})*({x2})-({x1})*({y2})', f'({x1})*({x2})-({y1})*({y2})')
    det = f'\\det({p},{q})'
    return variation(ORTHO + donnees + f'\n\nCalcule ${det}$.\n\n$${det}=?$$', variables,
                     [case(E(bon), [err(E(somme), 'Somme des produits', 'Le déterminant est une différence de deux produits, pas leur somme.'),
                                    err(E(envers), 'Ordre inversé', 'On commence par la première coordonnée du premier vecteur : les deux produits sont échangés.'),
                                    err(E(ligne), 'Produits sur une ligne', 'On multiplie en croix : la première coordonnée de l\'un par la seconde de l\'autre.')])],
                     avant + [f'${det}={E(x1, "()")}\\times{E(y2, "()")}-{E(y1, "()")}\\times{E(x2, "()")}$.', f'${det}={E(f"({x1})*({y2})")}-{E(f"({y1})*({x2})", "()")}={E(bon)}$.'],
                     'Multiplie en croix, puis fais la différence ; attention aux signes « − ».', list(conditions) + distinctes(bon, somme, envers, ligne))


UV = [var(n, '1..9;±') for n in 'abcd']
SIX = [var(n, '-6..6') for n in ('ax', 'ay', 'bx', 'by', 'cx', 'cy')]
modele('O21a-determinant-coordonnees', 'Calculer le déterminant de deux vecteurs : cas 1', 'Vecteurs donnés par leurs coordonnées.', '2-295',
       [determinant(f'les vecteurs ${U}{col("{{a}}", "{{b}}")}$ et ${W}{col("{{c}}", "{{d}}")}$.', U, W, 'a', 'b', 'c', 'd', UV, [], ['min(min(a,b),min(c,d)) < 0'])],
       [[{'a': 3, 'b': -5, 'c': -2, 'd': 4}, {'a': -7, 'b': 2, 'c': 3, 'd': -4}]], delay=60)
modele('O21b-determinant-points', 'Calculer le déterminant de deux vecteurs : cas 2', 'Vecteurs donnés par des points.', '2-295',
       [determinant(f'les points ${pose("A", "ax", "ay")}$, ${pose("B", "bx", "by")}$ et ${pose("C", "cx", "cy")}$ du plan.', AB, AC, 'bx-ax', 'by-ay', 'cx-ax', 'cy-ay', SIX,
                    [f'${AB}{col(E("bx-ax"), E("by-ay"))}$ et ${AC}{col(E("cx-ax"), E("cy-ay"))}$.'], ['bx != ax', 'by != ay', 'cx != ax', 'cy != ay']),
        determinant(f'les points ${pose("A", "ax", "ay")}$, ${pose("B", "bx", "by")}$, ${pose("C", "cx", "cy")}$ et ${pose("D", "dx", "dy")}$.', AB, CD, 'bx-ax', 'by-ay', 'dx-cx', 'dy-cy',
                    SIX + [var('dx', '-6..6'), var('dy', '-6..6')], [f'${AB}{col(E("bx-ax"), E("by-ay"))}$ et ${CD}{col(E("dx-cx"), E("dy-cy"))}$.'], ['bx != ax', 'by != ay', 'dx != cx', 'dy != cy'])],
       [{'ax': 1, 'ay': -2, 'bx': 4, 'by': 3, 'cx': -3, 'cy': 3}, {'ax': 1, 'ay': -2, 'bx': 4, 'by': 3, 'cx': -3, 'cy': 2, 'dx': 2, 'dy': 6}], delay=90)

# --- Objectif 22 : vecteurs colinéaires -----------------------------------------------------------------------
LET = 'vwstz'
SIGNE = 'Signe', 'Une seule coordonnée change de signe : on ne multiplie pas les deux par le même nombre.'
ECHANGE = 'Coordonnées échangées', 'Les coordonnées sont échangées : calcule le déterminant, il n\'est pas nul.'
AJOUTE = 'Même nombre ajouté', 'On a ajouté le même nombre aux deux coordonnées ; il faut les multiplier par le même nombre.'
DIFF = 'Deux multiplicateurs', 'Les deux coordonnées ne sont pas multipliées par le même nombre.'
HCOL = 'Par quel nombre multiplie-t-on chaque coordonnée de $\\vec{u}$ ? Ou calcule le déterminant : est-il nul ?'


def colineaires(ux, uy, options, variables, etapes, conditions=()):
    """`options` : [(x, y, None ou erreur)] ; x et y sont déjà écrits."""
    justes = [i for i, o in enumerate(options) if o[2] is None]
    noms = [f'${v(LET[i])}$' for i in justes]
    return cocher(ORTHO + f'le vecteur ${U}{col(ux, uy)}$.\n\nCoche **tous** les vecteurs qui sont colinéaires à ${U}$.', [f'${v(LET[i])}{col(o[0], o[1])}$' for i, o in enumerate(options)],
                  justes, {i: o[2] for i, o in enumerate(options) if o[2]}, variables, etapes + ['Donc ' + ', '.join(noms[:-1]) + ' et ' + noms[-1] + ' sont colinéaires à $\\vec{u}$.'], HCOL, conditions, melanger=False)


R = [var('p', '1..4;±'), var('q', '1..4;±'), var('d', '1|2')]
fois = lambda k: (E(f'{k}*p'), E(f'{k}*q'), None)
MIR, ECH, ADD, NUL = (E('3*p'), E('-3*q'), SIGNE), (E('3*q'), E('3*p'), ECHANGE), (E('d*p+2'), E('d*q+2'), AJOUTE), ('0', '0', None)
ENT = ['Deux vecteurs sont colinéaires quand on passe de l\'un à l\'autre en multipliant les **deux** coordonnées par le même nombre.']
ZERO = ['Le vecteur nul est colinéaire à tous les vecteurs.']
JR = {'p': 2, 'q': -3, 'd': 2}
modele('O22a-colineaires-entiers', 'Dire si deux vecteurs sont colinéaires avec leurs coordonnées : cas 1', 'Coordonnées entières.', '2-435',
       [colineaires(E('d*p'), E('d*q'), o, R, ENT + z, ['abs(p) != abs(q)']) for o, z in
        [([ECH, fois(3), MIR, fois(-4), ADD], []), ([MIR, NUL, ADD, fois(-3), ECH], ZERO), ([fois(-1), ADD, fois(5), ECH, NUL], ZERO)]],
       [JR, {**JR, 'd': 1}, JR], delay=90)
D_ = lambda x: E(x, 'd')
# Une seule fraction par vecteur : deux l'une sur l'autre se chevauchent à l'écran
PQ = [var('p', '1|2|4|5|7;±'), var('t', '1..3;±')]
q3 = '{{eval:3*t}}'
modele('O22b-colineaires-fractions-decimaux', 'Dire si deux vecteurs sont colinéaires avec leurs coordonnées : cas 2', 'Fractions ou décimaux.', '2-435',
       [colineaires('{{p}}', q3, [(D_('p+0.5'), D_('3*t+0.5'), AJOUTE), (D_('1.5*p'), D_('4.5*t'), None), (E('p/3'), '{{t}}', None), (E('-p/3'), '{{t}}', SIGNE), (D_('0.5*p'), D_('4.5*t'), DIFF)], PQ,
                    ['On multiplie par $1{,}5$ ou par $\\dfrac{1}{3}$ les deux coordonnées à la fois.'], []),
        colineaires(E('p/3'), '{{t}}', [('{{p}}', q3, None), ('{{p}}', '{{t}}', DIFF), (q3, '{{p}}', ECHANGE), (E('-2*p'), E('-6*t'), None), (E('2*p'), E('-6*t'), SIGNE)], PQ,
                    ['On multiplie par $3$ ou par $-6$ les deux coordonnées à la fois.'], []),
        colineaires(D_('0.5*p'), D_('0.2*q'), [(E('2*p'), E('5*q'), ('Mauvais multiplicateurs', 'Vérifie : on ne multiplie pas les deux coordonnées par le même nombre.')), (E('5*p'), E('-2*q'), SIGNE), (E('5*p'), E('2*q'), None), ('{{p}}', '{{q}}', DIFF), (D_('-2.5*p'), E('-q'), None)],
                    [var('p', '1..5;±'), var('q', '1..4;±')], ['On multiplie par $10$ ou par $-5$ les deux coordonnées à la fois.'])],
       [{'p': 2, 't': -2}, {'p': 4, 't': -1}, {'p': 3, 'q': -2}], delay=120)

# --- Objectif 23 : points alignés -----------------------------------------------------------------------------
VECT = 'Coordonnées de A oubliées', 'Ce sont les coordonnées d\'un vecteur colinéaire, pas celles d\'un point : il faut partir de $A$.'
PRES = 'Presque aligné', 'Ce point est tout près de la droite, mais le déterminant n\'est pas nul.'
SGN = 'Signe', 'L\'un des deux écarts part du mauvais côté : vérifie le signe des coordonnées du vecteur.'
sur = lambda k: (f'ax+{k}*p', f'ay+{k}*q', None)
FM, FO, FP = ('ax+2*p', 'ay-2*q', SGN), ('2*p', '2*q', VECT), ('ax+3*p', 'ay+3*q+s', PRES)


def alignes(options, d):
    justes = [i for i, o in enumerate(options) if o[2] is None]
    n = 'CDEFG'
    noms = [f'${n[i]}$' for i in justes]
    return cocher(ORTHO + f'les points ${pose("A", "ax", "ay")}$ et ${pose("B", f"ax+{d}*p", f"ay+{d}*q")}$.\n\nCoche **tous** les points alignés avec $A$ et $B$.',
                  [f'${pose(n[i], o[0], o[1])}$' for i, o in enumerate(options)], justes, {i: o[2] for i, o in enumerate(options) if o[2]},
                  [var('ax', '-4..4'), var('ay', '-4..4'), var('p', '1..3;±'), var('q', '1..3;±'), var('s', '1|-1')],
                  [f'${AB}{col(E(f"{d}*p"), E(f"{d}*q"))}$. Un point $M$ est aligné avec $A$ et $B$ quand ${v("AM")}$ est colinéaire à ${AB}$.']
                  + [f'${v("A" + n[i])}{col(E(options[i][0] + "-ax"), E(options[i][1] + "-ay"))}$ : colinéaire à ${AB}$.' for i in justes] + ['Pour les autres points, le déterminant n\'est pas nul.'],
                  'Pour chaque point, calcule le vecteur qui part de $A$, et compare-le au vecteur $\\overrightarrow{AB}$.',
                  ['ax != 0', 'ay != 0', 'ax*q-ay*p != 0', 'ax != -p || ay != -q-s', 'mod(p,q) != 0 || abs(p) != abs(q) || abs(p) == 1'], melanger=False)


JA = {'ax': 1, 'ay': -2, 'p': 2, 'q': 3, 's': 1}
modele('O23a-points-alignes', 'Dire si trois points sont alignés', None, '2-303',
       [alignes([FO, sur(3), FM, sur(-2), FP], 1), alignes([sur(-1), FP, FO, FM, sur(4)], 2), alignes([FP, FM, sur(-1), FO, sur(2)], 1)], [JA] * 3, delay=120)

# --- Objectif 24 : droites parallèles -------------------------------------------------------------------------
PAIRES = [('AB', 'CD'), ('AC', 'BD'), ('AD', 'BC')]
FAUX = 'Droites non parallèles', 'Calcule les coordonnées des deux vecteurs : leur déterminant n\'est pas nul.'
OUBLI = 'Aucune', 'Au moins une des trois premières affirmations est vraie : cherche un déterminant nul.'
XY = {'A': ('ax', 'ay'), 'B': ('bx', 'by'), 'C': ('cx', 'cy'), 'D': ('dx', 'dy')}


def paralleles(dx, dy, justes, k, conditions=()):
    ec = lambda s, i: f'{XY[s[1]][i]}-{XY[s[0]][i]}'
    dets = [var(f'd{i + 1}', f'eval:({ec(m, 0)})*({ec(n, 1)})-({ec(m, 1)})*({ec(n, 0)})') for i, (m, n) in enumerate(PAIRES)]
    variables = ([var('ax', '-4..4'), var('ay', '-4..4'), var('a', '1..4;±'), var('b', '1..4;±'), var('g', '-4..4'), var('h', '-4..4'), var('k', k),
                  var('bx', 'eval:ax+a'), var('by', 'eval:ay+b'), var('cx', 'eval:ax+g'), var('cy', 'eval:ay+h'), var('dx', 'eval:' + dx), var('dy', 'eval:' + dy)] + dets)
    return cocher(ORTHO + 'les points ' + f'${pose("A", "ax", "ay")}$, ${pose("B", "bx", "by")}$, ${pose("C", "cx", "cy")}$ et ${pose("D", "dx", "dy")}$.\n\nCoche **toutes** les affirmations vraies.',
                  [f'$({m})$ et $({n})$ sont parallèles' for m, n in PAIRES] + ['aucune de ces droites n\'est parallèle à une autre'], justes, {i: (OUBLI if i == 3 else FAUX) for i in range(4) if i not in justes}, variables,
                  [f'${v(m)}{col(E(ec(m, 0)), E(ec(m, 1)))}$ et ${v(n)}{col(E(ec(n, 0)), E(ec(n, 1)))}$ : droites {{{{if:d{i + 1}==0|parallèles|non parallèles}}}} (déterminant ${{{{d{i + 1}}}}}$).' for i, (m, n) in enumerate(PAIRES)],
                  'Deux droites sont parallèles quand leurs vecteurs sont colinéaires : calcule un déterminant pour chaque paire.', ['abs(a*h-b*g) >= 3', 'abs(dx) <= 12', 'abs(dy) <= 12', *conditions], melanger=False)


JP = {'ax': 1, 'ay': -2, 'a': 3, 'b': 1, 'g': -1, 'h': 4}
modele('O24a-droites-paralleles', 'Dire si deux droites sont parallèles', None, '2-437',
       [paralleles('cx+k*a', 'cy+k*b', [0], '2|3|-2'), paralleles('ax+k*(cx-bx)', 'ay+k*(cy-by)', [2], '2|-2'), paralleles('cx+k*a', 'cy+k*b', [0, 1], '1'),
        paralleles('cx+k*a', 'cy+k*b+1', [3], '1|2|-1|-2', ['d1 != 0', 'd2 != 0', 'd3 != 0'])],
       [{**JP, 'k': 2}, {**JP, 'k': 2}, {**JP, 'k': 1}, {**JP, 'k': 2}], delay=150)

# --- Objectif 25 : trouver une coordonnée ---------------------------------------------------------------------
OUV = ', où $m$ est un nombre réel.\n\nDétermine $m$ pour que '


def coordonnee(donnees, but, bon, erreurs, variables, etapes, hint, conditions=()):
    return variation(ORTHO + donnees + OUV + but + '.\n\n$$m=?$$', variables, [nombre(E(bon), [err(E(a), *e) for a, e in erreurs])], etapes, hint, list(conditions) + distinctes(bon, *[a for a, _ in erreurs]))


ABC = [var('a', '1..6;±'), var('b', '1..6;±'), var('c', '1..9;±')]
INV = 'Mauvaise division', 'On isole $m$ en divisant par le nombre qui le multiplie.'
MOINS = 'Signe', 'Le déterminant est nul : les deux produits sont égaux, pas opposés.'
ECART = 'Écart ajouté', 'On passe d\'un vecteur à l\'autre en multipliant, pas en ajoutant.'
HM = 'Les deux vecteurs sont colinéaires quand leur déterminant est nul : écris-le avec $m$, puis résous l\'équation.'
CONDM = ['abs(a) != 1', 'abs(b) != 1', 'abs(a) != abs(b)', 'abs(c) != 1']
modele('O25a-coordonnee-colineaires', 'Trouver une coordonnée : cas 1', 'Pour que deux vecteurs soient colinéaires.', '2-435',
       [coordonnee(f'les vecteurs ${U}{col("{{a}}", "{{b}}")}$ et ${W}{col("{{c}}", "m")}$', f'${U}$ et ${W}$ soient colinéaires', 'b*c/a', [('a*c/b', INV), ('-b*c/a', MOINS), ('b+c-a', ECART)], ABC,
                   ['Le déterminant est nul : ${{a}}\\times m-{{b;()}}\\times{{c;()}}=0$.', 'Donc ${{a}}m={{eval:b*c}}$, et $m={{eval:b*c/a}}$.'], HM, CONDM),
        coordonnee(f'les vecteurs ${U}{col("{{a}}", "{{b}}")}$ et ${W}{col("m", "{{c}}")}$', f'${U}$ et ${W}$ soient colinéaires', 'a*c/b', [('b*c/a', INV), ('-a*c/b', MOINS), ('a+c-b', ECART)], ABC,
                   ['Le déterminant est nul : ${{a}}\\times{{c;()}}-{{b;()}}\\times m=0$.', 'Donc ${{b}}m={{eval:a*c}}$, et $m={{eval:a*c/b}}$.'], HM, CONDM)],
       [{'a': 3, 'b': -2, 'c': 5}, {'a': 3, 'b': -2, 'c': 5}], delay=90)
OUB = 'Point de départ oublié', 'Tu as donné la coordonnée du vecteur : ajoute celle de son origine.'
RET = 'Déplacement retranché', 'On ajoute le déplacement à la coordonnée de l\'origine, on ne le retranche pas.'
COEF = 'Coefficient oublié', 'Compare l\'autre coordonnée des deux vecteurs : par quel nombre est-elle multipliée ?'
PAB = [var('ax', '-5..5'), var('ay', '-5..5'), var('p', '2..4;±'), var('q', '2..4;±'), var('k', '2|3|-1|-2')]
B_ = pose('B', 'ax+p', 'ay+q')
modele('O25b-coordonnee-alignes-paralleles', 'Trouver une coordonnée : cas 2', 'Pour que des points soient alignés ou des droites parallèles.', '2-303',
       [coordonnee(f'les points ${pose("A", "ax", "ay")}$, ${B_}$ et ${point("C", E("ax+k*p"), "m")}$', 'les points $A$, $B$ et $C$ soient alignés', 'ay+k*q', [('k*q', OUB), ('ay-k*q', RET), ('ay+q', COEF)], PAB,
                   [f'${AB}{col("{{p}}", "{{q}}")}$ et ${AC}{col(E("k*p"), "m-{{ay;()}}")}$.', 'Les vecteurs sont colinéaires : on multiplie par ${{k}}$, donc $m-{{ay;()}}={{eval:k*q}}$.', 'On trouve $m={{eval:ay+k*q}}$.'],
                   f'Compare les vecteurs ${AB}$ et ${AC}$ : par quel nombre multiplie-t-on la première coordonnée ?', ['ax != 0', 'ay != 0', 'abs(p) != abs(q)']),
        coordonnee(f'les points ${pose("A", "ax", "ay")}$, ${B_}$, ${pose("C", "cx", "cy")}$ et ${point("D", "m", E("cy+k*q"))}$', 'les droites $(AB)$ et $(CD)$ soient parallèles', 'cx+k*p', [('k*p', OUB), ('cx-k*p', RET), ('cx+p', COEF)],
                   PAB + [var('cx', '-5..5'), var('cy', '-5..5')],
                   [f'${AB}{col("{{p}}", "{{q}}")}$ et ${CD}{col("m-{{cx;()}}", E("k*q"))}$.', 'Les vecteurs sont colinéaires : on multiplie par ${{k}}$, donc $m-{{cx;()}}={{eval:k*p}}$.', 'On trouve $m={{eval:cx+k*p}}$.'],
                   f'Compare les vecteurs ${AB}$ et ${CD}$ : par quel nombre multiplie-t-on la seconde coordonnée ?', ['cx != 0', 'ax != 0', 'ay != 0', 'cy != 0', 'abs(p) != abs(q)', 'p*(cy-ay)-q*(cx-ax) != 0'])],
       [{'ax': 1, 'ay': -2, 'p': 2, 'q': 3, 'k': -2}, {'ax': 1, 'ay': -2, 'p': 2, 'q': 3, 'k': -2, 'cx': 4, 'cy': 1}], delay=120)
