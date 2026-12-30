"""Écrit les 11 modèles neufs du groupe « Vecteur directeur et pente » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g1.py scripts/questions/2de-objectifs-droites-pente
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], DIR, N)
AB = f'Dans un repère, on considère les points ${point("A", "{{ax}}", "{{ay}}")}$ et ${point("B", "{{bx}}", "{{by}}")}$.\n\n'
VAB = '\\overrightarrow{AB}'

# --- Objectif 1 : reconnaître les vecteurs directeurs ---------------------------------------------------------
COCHE = AB + 'Coche tous les vecteurs directeurs de la droite $(AB)$.'
H1 = f'Calcule les coordonnées de ${VAB}$ : un vecteur directeur de $(AB)$ est un vecteur non nul colinéaire à ${VAB}$.'
B_POINT = 'Coordonnées de B', 'Ce sont les coordonnées du point B : un vecteur directeur donne un déplacement de A à B, pas la position de B.'
ECH = 'Coordonnées échangées', 'Les coordonnées sont échangées : la première est le déplacement horizontal, la seconde le déplacement vertical.'
SIGNE = 'Un signe changé', 'Un seul signe est changé : ce vecteur n\'a pas la direction de la droite.'
SOMME = 'Coordonnées ajoutées', 'Les coordonnées de A et de B ont été ajoutées : il faut faire une différence.'


def reconnaitre(justes, faux, variables, conditions):
    options = [f'${col(E(x), E(y))}$' for x, y in justes + [f[:2] for f in faux]]
    return cocher(COCHE, options, [f[2] for f in faux], variables,
                  [f'${VAB}{col("{{bx}}-{{ax;()}}", "{{by}}-{{ay;()}}")}$, donc ${VAB}{col(E("bx-ax"), E("by-ay"))}$.',
                   f'Les vecteurs directeurs de $(AB)$ sont les vecteurs non nuls colinéaires à ${VAB}$ : ici ${col(*map(E, justes[0]))}$ et ${col(*map(E, justes[1]))}$.'],
                  H1, conditions)


PTS = [var('ax', '-5..5'), var('ay', '-5..5'), var('k', '2|3'), var('u', '1..3;±'), var('v', '1..3;±')]
ABUV = [*PTS, var('bx', 'eval:ax+k*u'), var('by', 'eval:ay+k*v')]
CUV = ['abs(u) != abs(v)', 'gcd(abs(u),abs(v)) == 1', 'ax != 0', 'ay != 0', 'bx != 0', 'by != 0']
modele('O1a-cocher-directeurs', 'Reconnaître les vecteurs directeurs d\'une droite : cas 1', 'Droite oblique.', '2-311',
       [reconnaitre([('u', 'v'), ('-k*u', '-k*v')], [('bx', 'by', B_POINT), ('k*v', 'k*u', ECH), ('k*u', '-k*v', SIGNE)], ABUV,
                    CUV + ['bx*v - by*u != 0', '(bx - k*v)*(bx - k*v) + (by - k*u)*(by - k*u) != 0', '(bx - k*u)*(bx - k*u) + (by + k*v)*(by + k*v) != 0']),
        reconnaitre([('1', 'v/u'), ('2*k*u', '2*k*v')], [('ax+bx', 'ay+by', SOMME), ('v', 'u', ECH), ('-u', 'v', SIGNE)], ABUV,
                    CUV + ['abs(u) != 1', '(ax+bx)*v - (ay+by)*u != 0', '(ax+bx-v)*(ax+bx-v) + (ay+by-u)*(ay+by-u) != 0', '(ax+bx+u)*(ax+bx+u) + (ay+by-v)*(ay+by-v) != 0',
                           '(ax+bx)*(ax+bx) + (ay+by)*(ay+by) != 0'])],
       [{'ax': -3, 'ay': 4, 'k': 2, 'u': 3, 'v': -1}, {'ax': 1, 'ay': -5, 'k': 2, 'u': 3, 'v': 2}], delay=60)


def parallele_axe(horizontal):
    justes = [('1', '0'), ('-d', '0')] if horizontal else [('0', '1'), ('0', '-d')]
    autre = ('0', '1') if horizontal else ('1', '0')
    axe = 'Mauvais axe', ('Ce vecteur est vertical : ici, on se déplace sans monter ni descendre.' if horizontal else 'Ce vecteur est horizontal : ici, on monte ou on descend sans avancer.')
    return reconnaitre(justes, [(*autre, axe), ('bx', 'by', B_POINT), ('1', '1', ('Aucune coordonnée nulle', 'La droite est parallèle à un axe : une des coordonnées doit être nulle.'))],
                       [var('ax', '-5..5'), var('ay', '-5..5'), var('d', '2..6;±'), var('bx', 'eval:ax' + ('+d' if horizontal else '')), var('by', 'eval:ay' + ('' if horizontal else '+d'))],
                       ['ax != 0', 'ay != 0', 'bx != 0', 'by != 0', '(bx-1)*(bx-1)+(by-1)*(by-1) != 0'])


modele('O1b-cocher-directeurs-axe', 'Reconnaître les vecteurs directeurs d\'une droite : cas 2', 'Droite parallèle à un axe.', '2-311',
       [parallele_axe(True), parallele_axe(False)], [{'ax': -2, 'ay': 3, 'd': 5}, {'ax': 4, 'ay': -1, 'd': -3}], delay=60)

# --- Objectif 2 : lire un vecteur directeur -------------------------------------------------------------------
LIRE2 = f'\n\nUn vecteur directeur de la droite $d$ est ${U}\\ ?$'
H2 = 'Choisis deux points de la droite placés sur des croisements du quadrillage : de combien avances-tu, de combien montes-tu ?'
LSIGNE = 'Signe', 'Vérifie le signe : en avançant vers la droite, est-ce que la droite monte ou descend ?'
LECH = 'Coordonnées échangées', 'Tu as échangé les coordonnées : la première est le déplacement horizontal, la seconde le déplacement vertical.'
DROITE = 'f(x) = ({{n}})/({{q}})*(x-({{xa}}))+({{ya}})   bleu   nom=d'
OBL = [var('q', '1'), var('n', '1..3;±'), var('xa', '-4..4'), var('ya', '-4..4')]
OBLF = [var('q', '2|3|4'), var('n', '1..5;±'), var('xa', '-4..4'), var('ya', '-4..4')]
VISIBLE = dedans('xa+q', 'ya+n') + ['xa != 0']
CFRAC = ['gcd(abs(n),q) == 1']
AVEC = courbe(DROITE + '\npoints: ' + pt('A', 'xa', 'ya') + ', ' + pt('B', 'xa+q', 'ya+n'), 'Droite d et deux de ses points, A et B.')
TRAJET = 'De ${}$ à ${}$, on avance de ${{{{q}}}}$ et on {{{{if:n>0|monte|descend}}}} de ${{{{eval:abs(n)}}}}$'.format(point('A', '{{xa}}', '{{ya}}'), point('B', E('xa+q'), E('ya+n')))


def lire_directeur(variables, conditions):
    return variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe(DROITE) + LIRE2, variables,
                     [directeur('{{q}}', '{{n}}', [err('({{q}};{{eval:-n}})', *LSIGNE), err('({{n}};{{q}})', *LECH)])],
                     [AVEC, TRAJET + f', donc ${U}={VAB}{col("{{q}}", "{{n}}")}$. Tout vecteur non nul colinéaire convient aussi.'], H2, conditions)


modele('O2a-lire-directeur-oblique', 'Lire un vecteur directeur sur un graphique : cas 1', 'Droite oblique, aucun point marqué.', '2-444',
       [lire_directeur(OBL, VISIBLE + ['abs(n) != 1']), lire_directeur(OBLF, VISIBLE + CFRAC)],
       [{'q': 1, 'n': -2, 'xa': 2, 'ya': 1}, {'q': 3, 'n': 2, 'xa': -1, 'ya': -2}], delay=60)

VERT = 'asymptotes: x={{k}}'
HORI = 'f(x) = {{k}}   bleu   nom=d'
modele('O2b-lire-directeur-axe', 'Lire un vecteur directeur sur un graphique : cas 2', 'Droite horizontale ou verticale.', '2-444',
       [variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe(HORI) + LIRE2, [var('k', '1..5;±')],
                  [directeur('1', '0', [err('(0;1)', 'Vecteur vertical', 'Ce vecteur est vertical : sur cette droite, on avance sans monter ni descendre.'),
                                        err('(1;{{k}})', 'Coordonnées d\'un point', 'Tu as donné un point de la droite : un vecteur directeur est un déplacement le long de la droite.')])],
                  [f'La droite est horizontale : quand on avance de $1$, on ne monte pas et on ne descend pas. Donc ${U}{col("1", "0")}$ convient, comme tout vecteur non nul colinéaire.'], H2),
        variation('La droite $d$ est tracée en pointillés ci-dessous.\n\n' + courbe(VERT) + LIRE2, [var('k', '1..5;±')],
                  [directeur('0', '1', [err('(1;0)', 'Vecteur horizontal', 'Ce vecteur est horizontal : sur cette droite, on monte ou on descend sans avancer.'),
                                        err('({{k}};1)', 'Coordonnées d\'un point', 'Tu as donné un point de la droite : un vecteur directeur est un déplacement le long de la droite.')])],
                  [f'La droite est verticale : on peut monter de $1$ sans avancer ni reculer. Donc ${U}{col("0", "1")}$ convient, comme tout vecteur non nul colinéaire.'], H2)],
       [{'k': 3}, {'k': -2}], delay=45)

# --- Objectif 3 : pente avec deux points ----------------------------------------------------------------------
INV = 'Quotient renversé', 'Tu as renversé le quotient : la pente est l\'écart des ordonnées divisé par l\'écart des abscisses.'
ORDRE = 'Différences dans deux ordres', 'Vérifie le signe : garde le même ordre pour les ordonnées et pour les abscisses.'
H3 = 'La pente est l\'écart des ordonnées divisé par l\'écart des abscisses, dans le même ordre.'


def pente(variables, conditions):
    return variation(AB + 'La pente de la droite $(AB)$ est $m=?$', variables,
                     [nombre(E('dy/dx'), [err(E('dx/dy'), *INV), err(E('-dy/dx'), *ORDRE)])],
                     ['$m=\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{by}}-{{ay;()}} }{ {{bx}}-{{ax;()}} }=\\dfrac{ {{dy}} }{ {{dx}} }=' + E('dy/dx') + '$.'], H3, conditions)


XY = [var('ax', '-6..6'), var('ay', '-6..6')]
FIN = [var('bx', 'eval:ax+dx'), var('by', 'eval:ay+dy')]
modele('O3a-pente-deux-points', 'Calculer la pente d\'une droite passant par deux points : cas 1', 'Pente entière ou fraction.', '2-313',
       [pente([*XY, var('dx', '2..4;±'), var('k', '2..4;±'), var('dy', 'eval:k*dx'), *FIN], ['ax != 0', 'ay != 0']),
        pente([*XY, var('dx', '2..6;±'), var('dy', '1..7;±'), *FIN], ['mod(abs(dy),abs(dx)) != 0', 'ax != 0', 'ay != 0'])],
       [{'ax': 1, 'ay': -4, 'dx': -2, 'k': 3}, {'ax': -3, 'ay': 5, 'dx': 6, 'dy': -4}], noeud=PENTE, delay=60)

TROIS = ['a une pente égale à $0$', 'n\'a pas de pente', 'a une pente différente de $0$']


def existe(juste, bx, by, erreurs, conclusion, conditions, extra=()):
    return qcm(AB + 'La droite $(AB)$ :', TROIS, juste, erreurs, [*XY, var('d', '2..6;±'), *extra, var('bx', 'eval:' + bx), var('by', 'eval:' + by)],
               [conclusion], 'Compare les abscisses des deux points, puis leurs ordonnées.', conditions)


MEME_X = 'Droite verticale', 'Les deux points n\'ont pas la même abscisse : la droite n\'est pas verticale, elle a une pente.'
modele('O3b-pente-nulle-ou-absente', 'Calculer la pente d\'une droite passant par deux points : cas 2', 'Pente nulle, pas de pente, ou pente non nulle.', '2-313',
       [existe(0, 'ax+d', 'ay', {1: MEME_X, 2: ('Pente non nulle', 'Les deux points ont la même ordonnée : quand on avance, on ne monte pas.')},
               'Les deux points ont la même ordonnée, ${{ay}}$ : l\'écart des ordonnées est $0$, donc la pente est $0$. La droite est horizontale.', ['ax != ay', 'ay != 0']),
        existe(1, 'ax', 'ay+d', {0: ('Pente nulle', 'Une pente égale à 0, c\'est une droite horizontale : ici, les deux points ont la même abscisse.'),
                                 2: ('Pente non nulle', 'L\'écart des abscisses est 0 : on ne peut pas diviser par 0.')},
               'Les deux points ont la même abscisse, ${{ax}}$ : l\'écart des abscisses est $0$ et on ne peut pas diviser par $0$. La droite est verticale, elle n\'a pas de pente.', ['ax != ay', 'ax != 0']),
        existe(2, 'ax+d', 'ax', {0: ('Pente nulle', 'Les ordonnées des deux points sont différentes : la droite n\'est pas horizontale.'), 1: MEME_X},
               'Les abscisses ${{ax}}$ et ${{bx}}$ sont différentes, donc la droite a une pente. Les ordonnées ${{ay}}$ et ${{by}}$ sont différentes, donc cette pente n\'est pas $0$.', ['ax != ay', 'bx != ay'])],
       [{'ax': -2, 'ay': 5, 'd': 4}, {'ax': 3, 'ay': -1, 'd': 5}, {'ax': 2, 'ay': 6, 'd': -5}], noeud=PENTE, delay=30)

# --- Objectif 4 : lire la pente -------------------------------------------------------------------------------
LIRE4 = '\n\nLa pente de la droite $d$ est $m=?$'
H4 = 'Choisis deux points de la droite placés sur des croisements du quadrillage, puis compare le déplacement vertical au déplacement horizontal.'


def lire_pente(variables, conditions, erreurs):
    return variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe(DROITE) + LIRE4, variables, [nombre(E('n/q'), erreurs)],
                     [AVEC, TRAJET + ', donc $m=' + E('n/q') + '$.'], H4, conditions)


PS = 'Signe', 'Vérifie le signe : une droite qui descend a une pente négative.'
PI = 'Quotient renversé', 'Tu as renversé le quotient : la pente est le déplacement vertical divisé par le déplacement horizontal.'
modele('O4a-lire-pente-entiere', 'Lire la pente d\'une droite sur un graphique : cas 1', 'Pente entière.', '2-315',
       [lire_pente(OBL, VISIBLE + ['abs(n) != 1'], [err(E('-n'), *PS), err(E('1/n'), *PI)])], [[{'q': 1, 'n': -3, 'xa': 1, 'ya': 2}, {'q': 1, 'n': 2, 'xa': -2, 'ya': -1}]], delay=45)
modele('O4b-lire-pente-fraction', 'Lire la pente d\'une droite sur un graphique : cas 2', 'Pente en fraction.', '2-315',
       [lire_pente(OBLF, VISIBLE + CFRAC, [err(E('-n/q'), *PS), err(E('q/n'), *PI)])], [[{'q': 3, 'n': -2, 'xa': -1, 'ya': 1}, {'q': 2, 'n': 3, 'xa': -3, 'ya': -2}]], delay=60)


def autre_echelle(sx, sy, variables, conditions, jeu_desc):
    """Axes gradués de sx en sx et de sy en sy ; (n ; q) compte les carreaux."""
    corps = f'f(x) = ({sy}*({{{{n}}}}))/({sx}*({{{{q}}}}))*(x-({sx}*({{{{xa}}}})))+({sy}*({{{{ya}}}}))   bleu   nom=d'
    fen = {'x': f'{-6 * sx} ; {6 * sx}', 'y': f'{-6 * sy} ; {6 * sy}', 'grille': f'{sx} ; {sy}'}
    a, b = (f'{sx}*xa', f'{sy}*ya'), (f'{sx}*(xa+q)', f'{sy}*(ya+n)')
    m = f'({sy}*n)/({sx}*q)'
    return variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe(corps, jeu_desc, **fen) + LIRE4, variables,
                     [nombre(E(m), [err(E('n/q'), 'Carreaux comptés', 'Tu as compté les carreaux : regarde les graduations, un carreau ne vaut pas 1 sur les deux axes.'), err(E('-' + m), *PS)])],
                     [courbe(corps + '\npoints: ' + pt('A', *a) + ', ' + pt('B', *b), 'Droite d et deux de ses points, A et B.', **fen),
                      f'De ${point("A", *map(E, a))}$ à ${point("B", *map(E, b))}$, on avance de ${E(f"{sx}*q")}$ et on {{{{if:n>0|monte|descend}}}} de ${E(f"{sy}*abs(n)")}$, donc $m={E(m)}$.'],
                     'Lis les graduations des deux axes avant de compter : combien vaut un carreau ?', conditions)


modele('O4c-lire-pente-autre-echelle', 'Lire la pente d\'une droite sur un graphique : cas 3', 'Axes gradués autrement que de 1 en 1.', '2-315',
       [autre_echelle(1, 5, [var('q', '1|2'), var('n', '1..3;±'), *OBL[2:]], VISIBLE + CFRAC, 'Axe des abscisses gradué de 1 en 1, axe des ordonnées gradué de 5 en 5 ; la droite d est tracée.'),
        autre_echelle(2, 1, [var('q', '1|2'), var('n', '1..3;±'), *OBL[2:]], VISIBLE + CFRAC, 'Axe des abscisses gradué de 2 en 2, axe des ordonnées gradué de 1 en 1 ; la droite d est tracée.')],
       [{'q': 2, 'n': 1, 'xa': -3, 'ya': -1}, {'q': 1, 'n': -2, 'xa': 1, 'ya': 2}], delay=60)

# --- Objectif 5 : vecteur directeur et pente ------------------------------------------------------------------
modele('O5a-du-vecteur-a-la-pente', 'Passer d\'un vecteur directeur à la pente, et inversement : cas 1', 'Du vecteur à la pente.', '2-313',
       [variation(f'Dans un repère, la droite $d$ a pour vecteur directeur ${U}{col("{{a}}", "{{b}}")}$.\n\nSa pente est $m=?$', [var('a', '2..6;±'), var('b', '1..9;±')],
                  [nombre(E('b/a'), [err(E('a/b'), *PI), err(E('-b/a'), 'Signe', 'Vérifie le signe du quotient.')])],
                  ['Le vecteur donne un déplacement horizontal de ${{a}}$ et un déplacement vertical de ${{b}}$.', '$m=\\dfrac{ {{b}} }{ {{a}} }=' + E('b/a') + '$.'],
                  'La pente est le déplacement vertical divisé par le déplacement horizontal.', ['abs(a) != abs(b)'])],
       [[{'a': -3, 'b': 6}, {'a': 4, 'b': -6}, {'a': -5, 'b': -2}]], noeud=PENTE, delay=30)
VERS = f'\n\nUn vecteur directeur de $d$ est ${U}\\ ?$'
modele('O5b-de-la-pente-au-vecteur', 'Passer d\'un vecteur directeur à la pente, et inversement : cas 2', 'De la pente à un vecteur directeur.', '2-311',
       [variation('Dans un repère, la droite $d$ a pour pente ${{m}}$.' + VERS, [var('m', '2..7;±')],
                  [directeur('1', '{{m}}', [err('({{m}};1)', *LECH), err('(1;{{eval:-m}})', 'Signe', 'Vérifie le signe : quand on avance de 1, on se déplace verticalement de la pente, avec son signe.')])],
                  ['Quand on avance de $1$, on {{if:m>0|monte|descend}} de ${{eval:abs(m)}}$.', f'Donc ${U}{col("1", "{{m}}")}$ convient, comme tout vecteur non nul colinéaire.'],
                  'Quand on avance de $1$ sur la droite, de combien monte-t-on ou descend-on ?'),
        variation(f'Dans un repère, la droite $d$ a pour pente ${frac("n", "q")}$.' + VERS, [var('q', '2..5'), var('n', '1..7;±')],
                  [directeur('{{q}}', '{{n}}', [err('({{n}};{{q}})', *LECH), err('(1;{{n}})', 'Dénominateur oublié', 'Tu as oublié le dénominateur : c\'est en avançant du dénominateur qu\'on se déplace verticalement du numérateur.')])],
                  ['Quand on avance de ${{q}}$, on {{if:n>0|monte|descend}} de ${{eval:abs(n)}}$.', f'Donc ${U}{col("{{q}}", "{{n}}")}$ convient, comme tout vecteur non nul colinéaire.'],
                  'Quand on avance du dénominateur, de combien monte-t-on ou descend-on ?', CFRAC)],
       [{'m': -4}, {'q': 3, 'n': -2}], delay=30)
