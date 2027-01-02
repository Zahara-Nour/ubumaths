"""Écrit les 13 modèles neufs du groupe « Décrire et tracer un cercle » (objectifs 7 à 12).

Usage : python3 docs/wip/questions/objectifs-6e-cercle/g2.py scripts/questions/6e-objectifs-cercle-tracer
⚠️ Une fois les `id` écrits dans les JSON, ne plus relancer : corriger les JSON.
"""
import sys

from cercle_commun import *  # noqa: F403

modele = groupe(sys.argv[1])
V = '6-162'


def cm(x):
    return E(f'({x})/10', 'd') + CM


def r2(x):
    return round(x, 3)


# --- Objectif 7 : vocabulaire sur une figure ----------------------------------------------------------------
T7 = 'Reconnaître un rayon, un diamètre, une corde sur une figure : cas '
ANGLES = {'A': 60, 'B': 330, 'C': 20, 'D': 200, 'E': 125, 'F': 175, 'G': 290, 'H': 94}


def cercle_segments(tour, miroir):
    """Deux rayons, un diamètre, deux cordes (dont une près du centre), un segment trop court."""
    def a(t):
        return (-t if miroir else t) + tour
    l = ['O = point(0, 0, etiquette="aucune")', 'cercle(O, rayon=3, epaisseur=2)']
    for p, t in ANGLES.items():
        x, y = polaire(0, 0, 3, a(t))
        u, w = polaire(0, 0, 3.5, a(t))
        l += [f'{p} = point({r2(x)}, {r2(y)}, etiquette="aucune")', f'texte({r2(u)}, {r2(w)}, "{p}")']
    x, y = polaire(0, 0, 1.9, a(250))
    u, w = polaire(0, 0, 2.4, a(250))
    o = polaire(0, 0, .5, a(140))
    l += [f'K = point({r2(x)}, {r2(y)}, etiquette="aucune")', f'texte({r2(u)}, {r2(w)}, "K")', f'texte({r2(o[0])}, {r2(o[1])}, "O")']
    l += [f'segment({s[0]}, {s[1]}, couleur="bleu")' for s in ('OA', 'OB', 'CD', 'EF', 'GH', 'OK')]
    return figure('-4.2 ; 4.2 ; -4.1 ; 4.1', '\n'.join(l), 'Un cercle de centre O et six segments : OA, OB, CD, EF, GH et OK.')


def lesquels(quoi, justes, erreurs, etapes, hint):
    options = ['OA', 'OB', 'CD', 'EF', 'GH', 'OK']
    def un(tour, miroir):
        return cocher('Voici un cercle de centre $O$.\n\n' + cercle_segments(tour, miroir) + f'\n\nCoche **tous** les segments qui sont {quoi} de ce cercle.',
                      [f'$[{o}]$' for o in options], [options.index(j) for j in justes], {options.index(k): e for k, e in erreurs.items()}, [], etapes, hint)
    return [un(0, False), un(130, False), un(50, True)]


RAY = ('Rayon', 'Un rayon part du centre : il n\'a qu\'une extrémité sur le cercle.')
COURT = ('Segment qui n\'atteint pas le cercle', 'Un de tes segments part du centre mais s\'arrête avant le cercle.')
modele('O7a-des-rayons', T7 + '1', 'Tous les rayons ; piège : un segment qui part du centre sans atteindre le cercle.', V,
       lesquels('des **rayons**', ['OA', 'OB'], {'CD': ('Diamètre', 'Un de tes segments traverse tout le cercle : c\'est un diamètre, pas un rayon.'),
                                                 'EF': ('Corde', 'Un rayon a pour extrémité le centre du cercle.'), 'GH': ('Corde', 'Un rayon a pour extrémité le centre du cercle.'), 'OK': COURT},
                ['Un rayon joint le centre $O$ à un point du cercle.', 'Ce sont les segments $[OA]$ et $[OB]$. Le point $K$ n\'est pas sur le cercle.'],
                'Un rayon joint deux points particuliers : lesquels ?'), [{}] * 3, delay=45)
modele('O7b-des-diametres', T7 + '2', 'Le diamètre ; piège : une corde qui passe près du centre.', V,
       lesquels('des **diamètres**', ['CD'], {'OA': ('Rayon', 'Un diamètre a ses deux extrémités sur le cercle.'), 'OB': ('Rayon', 'Un diamètre a ses deux extrémités sur le cercle.'),
                                              'EF': ('Corde', 'Un diamètre passe par le centre du cercle.'),
                                              'GH': ('Corde proche du centre', 'Regarde bien : ce segment passe près du centre, mais pas par le centre.'), 'OK': COURT},
                ['Un diamètre joint deux points du cercle en passant par le centre $O$.', 'Un seul segment convient : $[CD]$. Le segment $[GH]$ passe à côté de $O$.'],
                'Un diamètre a ses deux extrémités sur le cercle. Par quel point passe-t-il ?'), [{}] * 3, delay=45)
modele('O7c-des-cordes', T7 + '3', 'Toutes les cordes ; piège : oublier le diamètre.', V,
       lesquels('des **cordes**', ['CD', 'EF', 'GH'], {'OA': RAY, 'OB': RAY, 'OK': ('Segment intérieur', 'Une corde a ses deux extrémités sur le cercle.')},
                ['Une corde joint deux points du cercle.', 'Ce sont les segments $[EF]$, $[GH]$ et $[CD]$. Un diamètre est une corde qui passe par le centre.'],
                'Une corde a ses deux extrémités sur le cercle. A-t-elle le droit de passer par le centre ?'), [{}] * 3, delay=45)

# --- Objectif 8 : rayon et diamètre -------------------------------------------------------------------------
T8 = 'Calculer le diamètre quand on connaît le rayon, et inversement : cas '
DOUBLE = 'Le diamètre est le double du rayon.'


def diametre(phrase):
    return variation(phrase, [var('h', '25..69')],
                     [case(E('2*h/10', 'd'), [err(E('h/20', 'd'), 'Moitié au lieu du double', 'Tu as pris la moitié : le diamètre est plus grand que le rayon.'),
                                              err(E('h/10', 'd'), 'Rayon', 'C\'est le rayon : le diamètre traverse tout le cercle.'),
                                              err(E('2*floor(h/10)+2*mod(h,10)/100', 'd'), 'Retenue oubliée', 'Tu as doublé séparément avant et après la virgule : dix dixièmes font une unité.')])],
                     [DOUBLE, f'$2\\times{E("h/10", "d")}={E("2*h/10", "d")}$, donc le diamètre mesure ${E("2*h/10", "d")}{CM}$'],
                     'Combien de rayons faut-il mettre bout à bout pour faire un diamètre ?', ['mod(h,10) >= 6', 'mod(h,2) == 1'])


def rayon(phrase):
    return variation(phrase, [var('h', '25..69')],
                     [case(E('h/10', 'd'), [err(E('4*h/10', 'd'), 'Double au lieu de la moitié', 'Tu as doublé : le rayon est plus petit que le diamètre.'),
                                            err(E('2*h/10', 'd'), 'Diamètre', 'C\'est le diamètre : le rayon va seulement du centre au cercle.'),
                                            err(E('(h-5)/10', 'd'), 'Moitié d\'une unité oubliée', 'Pour prendre la moitié d\'un nombre impair d\'unités, n\'oublie pas la demi-unité : cinq dixièmes.')])],
                     ['Le rayon est la moitié du diamètre.', f'${E("2*h/10", "d")}\\div2={E("h/10", "d")}$, donc le rayon mesure ${E("h/10", "d")}{CM}$'],
                     'Le diamètre est formé de deux rayons mis bout à bout.', ['mod(floor(h/5),2) == 1', 'mod(h,5) != 0'])


modele('O8a-rayon-donne', T8 + '1', 'Le rayon est donné, sans figure.', V,
       [diametre(f'Un cercle a pour rayon ${cm("h")}$. Son diamètre mesure $?{CM}$.'),
        diametre(f'Un cercle de centre $O$ passe par le point $A$, et $OA={cm("h")}$. Le diamètre de ce cercle mesure $?{CM}$.')], [{'h': 37}] * 2, delay=30)
modele('O8b-diametre-donne', T8 + '2', 'Le diamètre est donné, sans figure.', V,
       [rayon(f'Un cercle a pour diamètre ${cm("2*h")}$. Son rayon mesure $?{CM}$.'),
        rayon(f'Le segment $[AB]$ est un diamètre d\'un cercle de centre $O$, et $AB={cm("2*h")}$.\n\n$OA=?{CM}$')], [{'h': 37}] * 2, delay=30)

# --- Objectif 9 : tracer, centre donné ----------------------------------------------------------------------
T9 = 'Tracer un cercle dont on connaît le centre et le rayon ou le diamètre : cas '


def tracer_centre(phrase, variables, r, etapes, hint, conditions=None):
    return variation(phrase + '\n\n' + construire('0 ; 14 ; 0 ; 14', f'outils: regle, compas\nverifier: cercle c = cercle(O, rayon={r} cm)', 'O = point(7, 7)'), variables, [], etapes, hint, conditions)


def rond(r):
    return f'regle(7;7;8;7;1)|cercle(7;7;{7 + r!r};7)'


OUVRE = 'On pose le zéro de la règle graduée sur $O$, on pique le compas en $O$ et on l\'ouvre jusqu\'à '
H9 = 'De combien faut-il ouvrir le compas : du rayon ou du diamètre ?'
modele('O9a-rayon-donne', T9 + '1', 'Le rayon est donné, au millimètre près.', V,
       [tracer_centre(f'Trace le cercle de centre $O$ et de rayon ${cm("x")}$.', [var('x', '26..56')], E('x/10', 'd'), [OUVRE + f'${cm("x")}$', 'On trace le cercle en tournant.'], H9, ['mod(x,10) != 0']),
        tracer_centre('Trace le cercle de centre $O$ et de rayon ${{x}}~\\unit{mm}$.', [var('x', '26..56')], E('x/10', 'd'), ['${{x}}~\\unit{mm}=' + cm('x') + '$', OUVRE + f'${cm("x")}$'], 'Dix millimètres font un centimètre. De combien faut-il ouvrir le compas ?', ['mod(x,10) != 0'])],
       [{'x': 37}] * 2, delay=90, en_plus=[s for i in (0, 1) for s in gestes(i, {'x': 37}, rond(3.7), {
           'Erreur : un demi-centimètre de trop': rond(4.2), 'Erreur : rayon pris pour le diamètre': rond(1.85), 'Erreur : compas ouvert sans la règle': rond(3.7).split('|')[1]})])
modele('O9b-diametre-donne', T9 + '2', 'Le diamètre est donné ; piège : ouvrir le compas du diamètre.', V,
       [tracer_centre('Trace le cercle de centre $O$ et de **diamètre** ${{d}}~\\unit{cm}$.', [var('d', '5|7|9|11')], E('d/2', 'd'), ['Le rayon est la moitié du diamètre : ${{d}}\\div2=' + E('d/2', 'd') + CM + '$', OUVRE + f'${E("d/2", "d")}{CM}$'], H9),
        tracer_centre(f'Trace le cercle de centre $O$ et de **diamètre** ${cm("2*h")}$.', [var('h', '26..54')], E('h/10', 'd'), [f'Le rayon est la moitié du diamètre : ${E("2*h/10", "d")}\\div2={cm("h")}$', OUVRE + f'${cm("h")}$'], H9, ['mod(h,5) != 0'])],
       [{'d': 7}, {'h': 32}], delay=90, en_plus=gestes(0, {'d': 7}, rond(3.5), {'Erreur : compas ouvert du diamètre': rond(7)}) + gestes(1, {'h': 32}, rond(3.2), {'Erreur : compas ouvert du diamètre': rond(6.4)}))

# --- Objectif 10 : diamètre [AB] ----------------------------------------------------------------------------
# Sans règle graduée : règle posée, un cercle piqué ailleurs qu'au 0 s'accroche au millimètre et non au point touché, et
# ‹ 1 mm › ne le règle pas (écart du site). D'où le quadrillage, et deux points marqués dont un seul est le centre.
def sur_diametre(sens, centre, autre):
    """[AB] fait quatre pas de (p ; q) autour de (7 ; 7) ; `centre` et `autre` : noms du milieu et du point à un quart (C) ou trois quarts (D)."""
    sg = '+' if sens == 1 else '-'
    cote = 'haut-gauche' if sens == 1 else 'haut-droite'

    def point(nom, k):  # k pas depuis le milieu
        y = f'7{sg}{k}*q' if k >= 0 else f'7{"-" if sens == 1 else "+"}{-k}*q'
        return f'{nom} = point({E(f"7+{k}*p" if k >= 0 else f"7-{-k}*p")}, {E(y)}, etiquette="{cote}")'
    return variation('Trace le cercle de diamètre $[AB]$. Son centre est l\'un des points marqués sur le segment.\n\n'
                     + construire('0 ; 14 ; 0 ; 14', f'outils: compas\nverifier: cercle c = cercle({centre}, passant=A)',
                                  '\n'.join([point('A', -2), point('B', 2), point(centre, 0), point(autre, -1 if autre == 'C' else 1), 'segment(A, B)']), True),
                     [var('p', '1..3'), var('q', '1..3')], [],
                     ['Le centre d\'un cercle de diamètre $[AB]$ est le milieu de $[AB]$.', f'En comptant les carreaux, on voit que ${centre}$ est à la même distance de $A$ et de $B$.',
                      f'On pique le compas en ${centre}$ et on l\'ouvre jusqu\'à $A$. Le cercle passe aussi par $B$.'],
                     'Où est le centre d\'un cercle dont $[AB]$ est un diamètre ?', ['p*p+q*q <= 10'])


def specs_diametre(vi, sens, centre, autre):
    P = lambda k: f'{7 + 2 * k};{7 + sens * k}'  # p = 2, q = 1
    a = P(-1 if autre == 'C' else 1)
    return gestes(vi, {'p': 2, 'q': 1}, f'cercle({P(0)};{P(-2)})', {'Erreur : compas piqué en A': f'cercle({P(-2)};{P(2)})', 'Erreur : compas piqué sur l\'autre point': f'cercle({a};{P(-2)})',
                                                                   'Erreur : compas pas assez ouvert': f'cercle({P(0)};{a})'})


R10 = [(1, 'C', 'D'), (-1, 'D', 'C'), (1, 'D', 'C')]
modele('O10a-diametre-trace', 'Tracer un cercle dont un segment donné est un diamètre', 'Segment en biais ; piège : piquer le compas sur une extrémité.', V,
       [sur_diametre(*r) for r in R10], [{'p': 2, 'q': 1}] * 3, delay=90, en_plus=[x for i, r in enumerate(R10) for x in specs_diametre(i, *r)])

# --- Objectif 11 : décrire un cercle tracé ------------------------------------------------------------------
T11 = 'Retrouver la description d\'un cercle déjà tracé : cas '
DEC = 'Coche **toutes** les phrases qui décrivent ce cercle.'
CAD = '-4.3 ; 4.3 ; -4 ; 4'


def sur_cercle(nom, angle):
    x, y = polaire(0, 0, 3, angle)
    u, w = polaire(0, 0, 3.55, angle)
    return f'{nom} = point({r2(x)}, {r2(y)}, etiquette="aucune")\ntexte({r2(u)}, {r2(w)}, "{nom}")'


def decrire(debut, corps, desc, justes, faux, etapes, hint, variables=()):
    return cocher(debut + figure(CAD, corps, desc) + '\n\n' + DEC, justes + [f[0] for f in faux], list(range(len(justes))), {len(justes) + i: f[1:] for i, f in enumerate(faux)}, list(variables), etapes, hint)


CENTRE = ('Centre mal placé', 'Regarde où est le centre du cercle : c\'est là qu\'on pique le compas.')
PASDIAM = ('Diamètre mal choisi', 'Un diamètre joint deux points du cercle en passant par son centre.')
HD = 'Où est le centre de ce cercle ? Par quels points passe-t-il ?'
modele('O11a-points', T11 + '1', 'Cercle décrit par son centre et un point, ou par un diamètre.', V,
       [decrire('', '\n'.join(['A = point(0, 0, etiquette="bas")', 'cercle(A, rayon=3, couleur="bleu", epaisseur=2)', sur_cercle('B', 20), sur_cercle('C', 130), 'segment(A, B)']),
                'Un cercle de centre A qui passe par B et par C ; le segment AB est tracé.', ['le cercle de centre $A$ qui passe par $B$', 'le cercle de centre $A$ qui passe par $C$'],
                [('le cercle de centre $B$ qui passe par $A$', *CENTRE), ('le cercle de diamètre $[AB]$', *PASDIAM)],
                ['Le centre du cercle est $A$.', 'Le cercle passe par $B$ et par $C$. Le segment $[AB]$ est un rayon, pas un diamètre.'], HD),
        decrire('Le point $I$ est le milieu du segment $[AB]$.\n\n', '\n'.join(['I = point(0, 0, etiquette="bas")', 'cercle(I, rayon=3, couleur="bleu", epaisseur=2)', sur_cercle('A', 200), sur_cercle('B', 20), sur_cercle('C', 110), 'segment(A, B)']),
                'Un cercle de centre I ; le segment AB passe par I, le point C est sur le cercle.', ['le cercle de diamètre $[AB]$', 'le cercle de centre $I$ qui passe par $C$'],
                [('le cercle de centre $A$ qui passe par $B$', *CENTRE), ('le cercle de diamètre $[IB]$', *PASDIAM)],
                ['Le segment $[AB]$ joint deux points du cercle en passant par son centre $I$ : c\'est un diamètre.', 'Le cercle a pour centre $I$ et il passe par $A$, par $B$ et par $C$.'], HD),
        decrire('', '\n'.join(['O = point(0, 0, etiquette="bas-droite")', 'cercle(O, rayon=3, couleur="bleu", epaisseur=2)', sur_cercle('E', 160), sur_cercle('F', 340), sur_cercle('G', 60), 'segment(E, F)', 'segment(E, G)']),
                'Un cercle de centre O ; le segment EF passe par O, le segment EG non.', ['le cercle de diamètre $[EF]$', 'le cercle de centre $O$ qui passe par $G$'],
                [('le cercle de diamètre $[EG]$', *PASDIAM), ('le cercle de centre $E$ qui passe par $F$', *CENTRE)],
                ['Le segment $[EF]$ est un diamètre, car il passe par le centre $O$. Le segment $[EG]$ est une corde qui ne passe pas par $O$.', 'Le cercle a pour centre $O$ et il passe par $G$.'], HD)],
       [{}] * 3, delay=60)


def longueur_ecrite(k, bout, texte, etape, variables):
    """`k` : le rayon ; `bout` : un rayon ou un diamètre est tracé."""
    corps = ['O = point(0, 0, etiquette="bas")', 'cercle(O, rayon=3, couleur="bleu", epaisseur=2)', sur_cercle('A', 0)]
    corps += [sur_cercle('B', 180), 'segment(A, B)', f'texte(-1.5, 0.45, "{texte} cm")'] if bout == 'diametre' else ['segment(O, A)', f'texte(1.5, 0.45, "{texte} cm")']
    r, d = E(k, 'd') + CM, E(f'2*({k})', 'd') + CM
    INV = ('Rayon et diamètre échangés', 'Regarde le segment tracé : va-t-il du centre au cercle, ou traverse-t-il tout le cercle ?')
    return decrire('', '\n'.join(corps), 'Un cercle de centre O et un segment dont la longueur est écrite.', [f'le cercle de centre $O$ et de rayon ${r}$', f'le cercle de centre $O$ et de diamètre ${d}$'],
                   [(f'le cercle de centre $O$ et de diamètre ${r}$', *INV), (f'le cercle de centre $O$ et de rayon ${d}$', *INV)], [etape.format(r=r, d=d), 'Le diamètre est le double du rayon.' if bout == 'rayon' else 'Le rayon est la moitié du diamètre.'],
                   'La longueur écrite est-elle celle d\'un rayon ou celle d\'un diamètre ? Calcule l\'autre.', variables)


modele('O11b-longueur-ecrite', T11 + '2', 'Une longueur est écrite sur la figure ; piège : rayon et diamètre échangés.', V,
       [longueur_ecrite('k', 'rayon', '{{k}}', 'La longueur écrite est celle d\'un rayon : le rayon est ${r}$, et le diamètre ${d}$', [var('k', '2..9')]),
        longueur_ecrite('k', 'diametre', '{{eval:2*k}}', 'La longueur écrite est celle d\'un diamètre : le diamètre est ${d}$, et le rayon ${r}$', [var('k', '2..9')]),
        longueur_ecrite('k/2', 'diametre', '{{k}}', 'La longueur écrite est celle d\'un diamètre : le diamètre est ${d}$, et le rayon ${r}$', [var('k', '5|7|9|11|13')])],
       [{'k': 4}, {'k': 4}, {'k': 7}], delay=60)

# --- Objectif 12 : programme de construction ----------------------------------------------------------------
T12 = 'Suivre un programme de construction avec plusieurs cercles : cas '
DEUXC = 'Pour chaque cercle, repère deux choses : où piquer le compas, et jusqu\'où l\'ouvrir.'


def programme(lignes, outils, verifs, variables, etapes, xa, conditions=()):
    """`xa` : abscisse de A. L'élève trace [AB] (rayon en cm et « passant par » ne se mêlent que dans une figure composée)."""
    return variation('Suis ce programme de construction.\n\n' + '\n'.join(f'{i + 1}. {x}' for i, x in enumerate(lignes)) + '\n\n'
                     + construire('0 ; 14 ; 0 ; 12', f'outils: {outils}\n' + '\n'.join('verifier: ' + x for x in verifs), f'A = point({xa}, 6, etiquette="bas")'),
                     variables, [], etapes, DEUXC, list(conditions))


NR = [var('n', '4..5'), var('r', '2..3')]  # figure de 14 cm de large : plus grande, un millimètre ne se vise plus sur téléphone
RC = 'segment, regle, compas'
S1 = 'Trace le segment $[AB]$ de ${{n}}~\\unit{cm}$.'
E1 = 'On trace $[AB]$ à la règle graduée, le zéro posé sur $A$.'
VS = 'segment AB = {{n}} cm'
modele('O12a-deux-cercles', T12 + '1', 'Un segment et deux cercles, de rayon ou de diamètre donné, ou passant par un point.', V,
       [programme([S1, 'Trace le cercle de centre $A$ qui passe par $B$.', 'Trace le cercle de centre $B$ et de rayon ${{r}}~\\unit{cm}$.'], RC, [VS, 'cercle c1 = cercle(A, passant=B)', 'cercle c2 = cercle(B, rayon={{r}} cm)'], NR,
                  [E1, 'Premier cercle : compas piqué en $A$, ouvert jusqu\'à $B$.', 'Second cercle : on repose la règle, le zéro sur $B$. Compas piqué en $B$, ouvert de ${{r}}~\\unit{cm}$.'], 5.5),
        programme([S1, 'Trace le cercle de centre $A$ qui passe par $B$.', 'Trace le cercle de centre $A$ et de diamètre ${{eval:2*r}}~\\unit{cm}$.'], RC, [VS, 'cercle c1 = cercle(A, passant=B)', 'cercle c2 = cercle(A, rayon={{r}} cm)'], NR,
                  [E1, 'Premier cercle : compas piqué en $A$, ouvert jusqu\'à $B$.', 'Second cercle : son rayon est la moitié du diamètre, ${{eval:2*r}}\\div2={{r}}~\\unit{cm}$. Compas piqué en $A$.'], 6, ['n != 2*r'])],
       [{'n': 5, 'r': 3}, {'n': 5, 'r': 2}], delay=150,
       en_plus=gestes(0, {'n': 5, 'r': 3}, 'regle(5.5;6;10.5;6;1)|segment(5.5;6;10.5;6)|cercle(5.5;6;10.5;6)|regle(10.5;6;5.5;6;1)|cercle(10.5;6;7.5;6)', {
           'Erreur : second cercle de centre A': 'regle(5.5;6;10.5;6;1)|segment(5.5;6;10.5;6)|cercle(5.5;6;10.5;6)|cercle(5.5;6;8.5;6)', 'Erreur : second cercle oublié': 'regle(5.5;6;10.5;6;1)|segment(5.5;6;10.5;6)|cercle(5.5;6;10.5;6)'})
       + gestes(1, {'n': 5, 'r': 2}, 'regle(6;6;11;6;1)|segment(6;6;11;6)|cercle(6;6;11;6)|cercle(6;6;8;6)', {
           'Erreur : diamètre pris pour le rayon': 'regle(6;6;11;6;1)|segment(6;6;11;6)|cercle(6;6;11;6)|cercle(6;6;10;6)', 'Erreur : premier cercle de centre B': 'regle(6;6;11;6;1)|segment(6;6;11;6)|cercle(11;6;6;6)|cercle(6;6;8;6)'}))
# Le milieu est donné et la règle absente : voir l'objectif 10
NN = [var('n', '4..6')]
IDIAM = 'Cercle de diamètre $[AB]$ : compas piqué en $I$, ouvert jusqu\'à $A$.'


def depuis_milieu(xa, dernier, verif, etape):
    return variation('Le point $I$ est le milieu du segment $[AB]$. Suis ce programme de construction.\n\n1. Trace le cercle de diamètre $[AB]$.\n2. ' + dernier + '\n\n'
                     + construire('0 ; 14 ; 0 ; 14', f'outils: compas\nverifier: cercle c1 = cercle(I, passant=A)\nverifier: cercle c2 = {verif}',
                                  f'A = point({xa}, 7, etiquette="bas-gauche")\nB = point({E(f"{xa}+n")}, 7, etiquette="bas-droite")\nI = point({E(f"{xa}+n/2", "d").replace(",", ".")}, 7, etiquette="bas")\nsegment(A, B)'),
                     NN, [], [IDIAM, etape], DEUXC)


modele('O12b-diametre-puis-cercle', T12 + '2', 'Le cercle de diamètre [AB], puis un second cercle.', V,
       [depuis_milieu(3, 'Trace le cercle de centre $B$ qui passe par $I$.', 'cercle(B, passant=I)', 'Second cercle : compas piqué en $B$, ouvert jusqu\'à $I$.'),
        depuis_milieu(7, 'Trace le cercle de centre $A$ qui passe par $B$.', 'cercle(A, passant=B)', 'Second cercle : compas piqué en $A$, ouvert jusqu\'à $B$.')],
       [{'n': 5}] * 2, delay=120,
       en_plus=gestes(0, {'n': 5}, 'cercle(5.5;7;3;7)|cercle(8;7;5.5;7)', {'Erreur : second cercle passant par A': 'cercle(5.5;7;3;7)|cercle(8;7;3;7)', 'Erreur : diamètre pris pour un rayon': 'cercle(3;7;8;7)|cercle(8;7;5.5;7)'})
       + gestes(1, {'n': 5}, 'cercle(9.5;7;7;7)|cercle(7;7;12;7)', {'Erreur : second cercle passant par I': 'cercle(9.5;7;7;7)|cercle(7;7;9.5;7)', 'Erreur : cercle de diamètre oublié': 'cercle(7;7;12;7)'}))

# Cercles d'une petite figure : centre (abscisse depuis A) et rayon, pour AB = 1.6
CERC = {'AB': (0, 1.6), 'BA': (1.6, 1.6), 'D': (.8, .8), 'AI': (0, .8), 'BI': (1.6, .8)}


def petites(paires):
    l = []
    for i, p in enumerate(paires):
        x, y = 2.2 + 6.4 * (i % 2), 7.6 - 5.2 * (i // 2)
        l += [f'texte({x + .8}, {y + 2.3}, "Figure {i + 1}")', f'A{i} = point({x}, {y}, etiquette="aucune")', f'B{i} = point({r2(x + 1.6)}, {y}, etiquette="aucune")', f'segment(A{i}, B{i})',
              f'texte({r2(x - .35)}, {y - .05}, "A")', f'texte({r2(x + 1.95)}, {y - .05}, "B")']
        for j, c in enumerate(p):
            dx, r = CERC[c]
            l += [f'C{i}{j} = point({r2(x + dx)}, {y}, visible=faux)', f'cercle(C{i}{j}, rayon={r}, couleur="bleu")']
    return figure('0 ; 12.6 ; 0 ; 10.6', '\n'.join(l), 'Quatre figures numérotées : un segment AB et deux cercles.')


def choisir(lignes, paires, juste, etapes):
    faux = ('Cercle mal placé', 'Vérifie chaque cercle de la figure choisie : son centre et un point par lequel il passe.')
    return qcm('On suit ce programme de construction.\n\n' + '\n'.join(f'{i + 1}. {x}' for i, x in enumerate(['Trace un segment $[AB]$.', *lignes])) + '\n\n' + petites(paires) + '\n\nQuelle figure obtient-on ?',
               [f'Figure {i + 1}' for i in range(4)], juste, {i: faux for i in range(4) if i != juste}, [], etapes, 'Prends les cercles un par un : où est le centre, et par quel point passe le cercle ?')


modele('O12c-choisir-la-figure', T12 + '3', 'Choisir, parmi quatre figures, celle qui suit le programme.', V,
       [choisir(['Trace le cercle de centre $A$ qui passe par $B$.', 'Trace le cercle de diamètre $[AB]$.'], [('BA', 'D'), ('AB', 'BA'), ('AB', 'D'), ('AI', 'D')], 2,
                ['Le premier cercle a pour centre $A$ et passe par $B$ : figures 2 et 3.', 'Le second a pour centre le milieu de $[AB]$ et passe par $A$ et $B$ : c\'est la figure 3.']),
        choisir(['Trace le cercle de centre $A$ qui passe par $B$.', 'Trace le cercle de centre $B$ qui passe par $A$.'], [('AB', 'BA'), ('AI', 'BI'), ('BA', 'D'), ('AB', 'D')], 0,
                ['Les deux cercles ont le même rayon, $AB$, et chacun passe par le centre de l\'autre.', 'C\'est la figure 1.']),
        choisir(['Trace le cercle de diamètre $[AB]$.', 'Trace le cercle de centre $B$ qui passe par le milieu de $[AB]$.'], [('AI', 'D'), ('BA', 'D'), ('AI', 'BI'), ('D', 'BI')], 3,
                ['Le premier cercle passe par $A$ et $B$, son centre est le milieu de $[AB]$ : figures 1, 2 et 4.', 'Le second a pour centre $B$ et passe par le milieu de $[AB]$ : c\'est la figure 4.'])],
       [{}] * 3, delay=60)
