"""Écrit les 7 modèles d'épures du lot 1 (chantier epures-achras, étape 2).

Usage : python3 docs/wip/questions/lot-epures-1.py scripts/questions/epures-lot1

Validé par David le 2026-12-23 (journal docs/archive/wip/epures-achras-progress.md § Étape 2) : médiatrice,
milieu, triangle équilatéral, bissectrice, perpendiculaire en 6e ; hauteur et parallèle en 5e.
Une épure = une figure à compléter avec `gestes:` et la solution de l'auteur (`tracer:`), jugée à
chaque tirage. Le nombre de gestes n'est jamais écrit dans l'énoncé ni dans le coup de pouce (D1).

Les réponses des specs sont calculées ici, sans le moteur de l'appli : elles le contrôlent.
Pièges : tout croisement de la solution reste dans la fenêtre ; dans la bissectrice, OA et OB
diffèrent (égaux, on ferait mieux que l'auteur) ; idem AB et AC quand A est sur la droite.
Réécrire un lot déjà créé garde l'`id` des fichiers.
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

DEBUT = 'À la règle et au compas, '
FIN = ', avec le moins de traits possible.'


# ---------------------------------------------------------------------------------------------
# Géométrie des réponses
# ---------------------------------------------------------------------------------------------

def nb(x):
    x = round(x, 14)
    return repr(int(x)) if x == int(x) else repr(x)


def trait(genre, *points):
    return '{}({})'.format(genre, ';'.join(nb(c) for p in points for c in p))


def cercle(c, p):
    return trait('cercle', c, p)


def droite(p, q):
    return trait('droite', p, q)


def segment(p, q):
    return trait('segment', p, q)


def report(c, a, b):
    return trait('report', c, a, b)


def point(p):
    return trait('point', p)


def croisements(c1, r1, c2, r2):
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(r1 * r1 - a * a)
    x, y = c1[0] + a * dx / d, c1[1] + a * dy / d
    return (x - h * dy / d, y + h * dx / d), (x + h * dy / d, y - h * dx / d)


def tourne(o, r, deg):
    return o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg))


def milieu(p, q):
    return (p[0] + q[0]) / 2, (p[1] + q[1]) / 2


def rep(*traits):
    return ['|'.join(traits)]


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------

def variables(**v):
    return [{'name': k, 'expression': x} for k, x in v.items()]


def figure(verifier, gestes, tracer, corps, outils=None, nommer=None):
    lignes = ['fenetre: 0 ; 10 ; 0 ; 8']
    if outils:
        lignes.append('outils: ' + outils)
    lignes += ['verifier: ' + verifier, 'gestes: {}'.format(gestes)]
    # Les points que le texte de la correction cite, nommés au corrigé (V366)
    if nommer:
        lignes.append('nommer: ' + nommer)
    lignes += ['tracer: ' + t for t in tracer]
    return '```figure-a-completer\n' + '\n'.join(lignes + ['---'] + corps) + '\n```'


def variation(consigne, bloc, tirages, steps, hint):
    return {'statement': consigne + '\n\n' + bloc, 'variables': tirages, 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def spec(description, indice, valeurs, statut, reponse):
    return {'description': description, 'variationIndex': indice,
            'variables': {k: str(v) for k, v in valeurs.items()},
            'expected': {'status': statut}, 'answers': reponse}


def modele(fichier, titre, description, grade, level, delay, variations, specs, noeud, pt):
    m = {'title': titre, 'description': description, 'grades': [grade], 'level': level,
         'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs,
         'rangement': {'noeud': noeud, 'point': pt}}
    chemin = os.path.join(DOSSIER, fichier)
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


def ev(x):
    return '{{eval:' + x + ';d}}'


PLANES = 'Géométrie > Figures planes > '
MB = PLANES + 'médiatrice et bissectrice'
TRI = PLANES + 'triangles'

CROISEMENTS = ['c1 = cercle(A, passant=B)', 'c2 = cercle(B, passant=A)',
               'P = intersection(c1, c2, 1)', 'Q = intersection(c1, c2, 2)', 'm = droite(P, Q)']

# ---------------------------------------------------------------------------------------------
# 1 et 2 — médiatrice et milieu : mêmes trois formes de segment
# ---------------------------------------------------------------------------------------------

SEGMENTS = [
    ('horizontal', dict(p='2..4', l='3..4'),
     ['A = point({{p}}, 4)', 'B = point(' + ev('p+l') + ', 4)', 's = segment(A, B)'],
     dict(p=3, l=4), lambda v: ((v['p'], 4), (v['p'] + v['l'], 4))),
    ('oblique', dict(p='2..4', l='3..4', h='1..2'),
     ['A = point({{p}}, ' + ev('4-h/2') + ', etiquette="gauche")', 'B = point(' + ev('p+l') + ', ' + ev('4+h/2') + ', etiquette="droite")',
      's = segment(A, B)'],
     dict(p=3, l=4, h=1),
     lambda v: ((v['p'], 4 - v['h'] / 2), (v['p'] + v['l'], 4 + v['h'] / 2))),
    ('côté d’un triangle', dict(p='2..4', h='1..2'),
     ['A = point({{p}}, ' + ev('4+h/2') + ', etiquette="haut")', 'B = point(' + ev('p+4') + ', ' + ev('4-h/2') + ', etiquette="droite")',
      'C = point(' + ev('p-1') + ', 1.5, etiquette="bas")', 's = segment(A, B)', 'segment(B, C)', 'segment(C, A)'],
     dict(p=3, h=2), lambda v: ((v['p'], 4 + v['h'] / 2), (v['p'] + 4, 4 - v['h'] / 2))),
]


def deux_cercles(a, b):
    r = math.hypot(b[0] - a[0], b[1] - a[1])
    p, q = croisements(a, r, b, r)
    return [cercle(a, b), cercle(b, a), droite(p, q)], p, q


def lot_segment(genre):
    est_milieu = genre == 'milieu'
    variations, specs = [], []
    for i, (nom, tirages, corps, val, pts) in enumerate(SEGMENTS):
        tri = i == 2
        seg = 'du côté $[AB]$ du triangle $ABC$' if tri else 'du segment $[AB]$'
        if est_milieu:
            consigne = DEBUT + 'construis le milieu $I$ ' + seg + FIN
            bloc = figure('point I = milieu(A, B)', 3,
                          CROISEMENTS + ['I = intersection(m, s)'], corps)
            steps = [
                '**Deux cercles de même rayon.** On trace le cercle de centre $A$ qui passe par $B$, '
                'et le cercle de centre $B$ qui passe par $A$.',
                '**La médiatrice.** Les deux points où ces cercles se coupent sont chacun à égale '
                'distance de $A$ et de $B$ : la droite qui les joint est la médiatrice de $[AB]$.',
                '**Le milieu.** La médiatrice coupe $[AB]$ en son milieu : on y place le point $I$.']
            hint = 'La médiatrice d’un segment le coupe en son milieu.'
        else:
            consigne = DEBUT + 'construis la médiatrice ' + seg + FIN
            bloc = figure('droite m = mediatrice(A, B)', 3, CROISEMENTS, corps)
            steps = [
                '**Deux cercles de même rayon.** On trace le cercle de centre $A$ qui passe par $B$, '
                'et le cercle de centre $B$ qui passe par $A$. Leur rayon est le même : $AB$.',
                '**La droite.** Les deux points où ces cercles se coupent sont chacun à égale '
                'distance de $A$ et de $B$ : ils sont sur la médiatrice. On trace la droite qui les '
                'joint.']
            hint = 'Cherche deux points qui sont chacun à égale distance de $A$ et de $B$.'
        variations.append(variation(consigne, bloc, variables(**tirages), steps, hint))
        a, b = pts(val)
        traits, p, q = deux_cercles(a, b)
        i_ = milieu(a, b)
        fin = [point(i_)] if est_milieu else []
        specs.append(spec('Segment {} : deux cercles et la droite'.format(nom), i, val, 'correct',
                          rep(*traits, *fin)))
        if i == 0:
            specs.append(spec('Un trait de trop : juste quand même', i, val, 'correct',
                              rep(*traits, droite(a, p), *fin)))
            specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
        if est_milieu:
            specs.append(spec('Segment {} : milieu placé à l’œil'.format(nom), i, val, 'incorrect',
                              rep(point(i_))))
        else:
            haut = (i_[0] - (b[1] - a[1]) / 2, i_[1] + (b[0] - a[0]) / 2)
            specs.append(spec('Segment {} : droite bien placée, mais à l’œil'.format(nom), i, val,
                              'incorrect', rep(droite(i_, haut))))
            specs.append(spec('Segment {} : droite par A et un croisement'.format(nom), i, val,
                              'incorrect', rep(*traits[:2], droite(a, p))))
    return variations, specs


v, s = lot_segment('mediatrice')
modele('01-epure-mediatrice.json', 'Médiatrice au compas, avec le moins de traits possible',
       'Épure : construire la médiatrice d’un segment (horizontal, oblique, côté d’un triangle) à la '
       'règle et au compas ; le nombre de traits est comparé à la construction la plus courte connue',
       '6', 5, 180, v, s, MB, '6-166')
v, s = lot_segment('milieu')
modele('02-epure-milieu.json', 'Milieu au compas, avec le moins de traits possible',
       'Épure : construire le milieu d’un segment par sa médiatrice, à la règle et au compas ; le '
       'nombre de traits est comparé à la construction la plus courte connue',
       '6', 4, 180, v, s, MB, '6-167')

# ---------------------------------------------------------------------------------------------
# 3 — triangle équilatéral
# ---------------------------------------------------------------------------------------------

EQUI = [
    SEGMENTS[0], SEGMENTS[1],
    ('vertical', dict(p='4..6', l='3..4'),
     ['A = point({{p}}, 2, etiquette="bas")', 'B = point({{p}}, ' + ev('2+l') + ', etiquette="haut")', 's = segment(A, B)'],
     dict(p=5, l=4), lambda v: ((v['p'], 2), (v['p'], 2 + v['l']))),
]
variations, specs = [], []
for i, (nom, tirages, corps, val, pts) in enumerate(EQUI):
    variations.append(variation(
        'Le côté $[AB]$ est tracé. ' + DEBUT + 'construis un triangle équilatéral $ABC$' + FIN,
        figure('triangle ABC : AC = AB ; BC = AB', 4,
               ['c1 = cercle(A, passant=B)', 'c2 = cercle(B, passant=A)',
                'C = intersection(c1, c2, 1)', 'a = segment(A, C)', 'b = segment(B, C)'], corps, nommer='C'),
        variables(**tirages),
        ['**Le point $C$.** On veut $AC = AB$ : $C$ est sur le cercle de centre $A$ qui passe par '
         '$B$. On veut $BC = AB$ : $C$ est aussi sur le cercle de centre $B$ qui passe par $A$. Les '
         'deux cercles se coupent en deux points : on choisit l’un ou l’autre.',
         '**Les côtés.** On trace $[AC]$ et $[BC]$ : les trois côtés ont la même longueur.'],
        'Le point $C$ est à la distance $AB$ du point $A$, et aussi du point $B$.'))
    a, b = pts(val)
    traits, p, q = deux_cercles(a, b)
    for quel, c in (('d’un côté', p), ('de l’autre côté', q)):
        specs.append(spec('[AB] {} : C {}'.format(nom, quel), i, val, 'correct',
                          rep(*traits[:2], segment(a, c), segment(b, c))))
    specs.append(spec('[AB] {} : triangle bien placé, mais à l’œil'.format(nom), i, val,
                      'incorrect', rep(segment(a, p), segment(b, p))))
    if i == 0:
        specs.append(spec('Un trait de trop (la médiatrice) : juste quand même', i, val, 'correct',
                          rep(*traits, segment(a, p), segment(b, p))))
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('03-epure-triangle-equilateral.json',
       'Triangle équilatéral, avec le moins de traits possible',
       'Épure : construire un triangle équilatéral dont un côté est tracé (horizontal, oblique, '
       'vertical), à la règle et au compas ; le nombre de traits est comparé à la construction la '
       'plus courte connue',
       '6', 2, 180, variations, specs, TRI, '6-173')

# ---------------------------------------------------------------------------------------------
# 4 — bissectrice : OA et OB différents, tout se fait à partir de A
# ---------------------------------------------------------------------------------------------


def demi_droites(ox, oy):
    return ['O = point({}, {}, etiquette="bas")'.format(ox, oy),
            'H = point({}, {}, visible=faux)'.format(ox + 3, oy),
            'K = point({}, {}, visible=faux)'.format(ox + 4.5, oy),
            'A = rotation(H, angle={{f}}, centre=O, etiquette="bas")', 'B = rotation(K, angle={{eval:f+a}}, centre=O)',
            'u = demidroite(O, A)', 'v = demidroite(O, B)']


def bissectrice_steps(o, a, b):
    return [
        f'**Deux points à égale distance de ${o}$.** Le cercle de centre ${o}$ qui passe par ${a}$ '
        f'coupe $[{o}{b})$ en un point $P$ : ${o}P = {o}{a}$.',
        f'**Deux cercles de même rayon.** On trace le cercle de centre ${a}$ et le cercle de centre '
        f'$P$ qui passent par ${o}$ : ils se recoupent en un point $R$. Le quadrilatère '
        f'${o}{a}RP$ a quatre côtés de même longueur.',
        f'**La droite.** La droite $({o}R)$ est un axe de symétrie de l’angle : elle le partage en '
        'deux angles de même mesure, c’est la bissectrice.']


def bissectrice_tracer(o, a):
    return [f'c = cercle({o}, passant={a})', 'P = intersection(c, v, 2)',
            f'c1 = cercle({a}, passant={o})', f'c2 = cercle(P, passant={o})',
            'R = intersection(c1, c2, 2)', 'S = intersection(c1, c2, 1)', 'd = droite(R, S)']


variations = [
    variation(DEBUT + 'construis la bissectrice de l’angle $\\widehat{AOB}$' + FIN,
              figure('droite d = bissectrice(A, O, B)', 4, bissectrice_tracer('O', 'A'),
                     demi_droites(ox, oy), nommer='P, R'),
              variables(a=angles, f=f), bissectrice_steps('O', 'A', 'B'),
              'Commence par un cercle de centre $O$ : il donne deux points à égale distance de $O$, '
              'un sur chaque côté.')
    for ox, oy, angles, f in ((1.5, 1, '40..80', '0..15'), (5, 1.5, '100..140', '0..20'))]
variations.append(
    variation(DEBUT + 'construis la bissectrice de l’angle $\\widehat{BAC}$ du triangle $ABC$' + FIN,
              figure('droite d = bissectrice(B, A, C)', 4, bissectrice_tracer('A', 'B'),
                     ['A = point(1.5, 1.5, etiquette="bas-gauche")', 'B = point(' + ev('5+g/2') + ', ' + ev('1.5+h/2') + ', etiquette="droite")',
                      'C = point(' + ev('3+j/2') + ', 7)', 'segment(A, B)', 'v = segment(A, C)',
                      'segment(B, C)'], nommer='P, R'),
              variables(g='0..1', h='0..2', j='0..2'), bissectrice_steps('A', 'B', 'C'),
              'Commence par un cercle de centre $A$ : il donne deux points à égale distance de $A$, '
              'un sur chaque côté.'))


def bissectrice_traits(o, a, dir_b):
    """Le cercle de centre o passant par a, les deux cercles, la droite ; dir_b : direction de l'autre côté."""
    r = math.hypot(a[0] - o[0], a[1] - o[1])
    n = math.hypot(*dir_b)
    p = (o[0] + r * dir_b[0] / n, o[1] + r * dir_b[1] / n)
    x = (a[0] + p[0] - o[0], a[1] + p[1] - o[1])
    return [cercle(o, a), cercle(a, o), cercle(p, o), droite(o, x)], x


CAS = []
for i, (o, val, nom) in enumerate((((1.5, 1), dict(a=60, f=10), 'aigu'),
                                   ((5, 1.5), dict(a=120, f=10), 'obtus'))):
    a, b = tourne(o, 3, val['f']), tourne(o, 4.5, val['f'] + val['a'])
    CAS.append((i, nom, val, o, a, b))
CAS.append((2, 'd’un triangle', dict(g=1, h=1, j=1), (1.5, 1.5), (5.5, 2), (3.5, 7)))
specs = []
for i, nom, val, o, a, b in CAS:
    traits, x = bissectrice_traits(o, a, (b[0] - o[0], b[1] - o[1]))
    specs.append(spec('Angle {} : trois cercles et la droite'.format(nom), i, val, 'correct',
                      rep(*traits)))
    specs.append(spec('Angle {} : droite bien placée, mais à l’œil'.format(nom), i, val, 'incorrect',
                      rep(droite(o, x))))
    # Confusion avec la médiatrice du segment qui joint les deux points donnés
    specs.append(spec('Angle {} : médiatrice du segment à la place'.format(nom), i, val,
                      'incorrect', rep(*deux_cercles(a, b)[0])))
    if i == 0:
        specs.append(spec('Un trait de trop : juste quand même', i, val, 'correct',
                          rep(*traits, droite(a, b))))
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('04-epure-bissectrice.json', 'Bissectrice au compas, avec le moins de traits possible',
       'Épure : construire la bissectrice d’un angle (aigu, obtus, angle d’un triangle) à la règle et '
       'au compas ; le nombre de traits est comparé à la construction la plus courte connue',
       '6', 3, 240, variations, specs, MB, '6-172')

# ---------------------------------------------------------------------------------------------
# 5 et 6 — perpendiculaire (6e) et hauteur (5e) : deux cercles centrés sur la droite, par A
# ---------------------------------------------------------------------------------------------

DEUX_PAR_A = ['c1 = cercle(B, passant=A)', 'c2 = cercle(C, passant=A)',
              # L'autre croisement est A lui-même
              'P = intersection(c1, c2, 2)', 'Q = intersection(c1, c2, 1)']


def par_a(a, b, c):
    """Cercles de centres b et c passant par a ; ils se recoupent au symétrique de a."""
    ux, uy = c[0] - b[0], c[1] - b[1]
    t = ((a[0] - b[0]) * ux + (a[1] - b[1]) * uy) / (ux * ux + uy * uy)
    pied = (b[0] + t * ux, b[1] + t * uy)
    sym = (2 * pied[0] - a[0], 2 * pied[1] - a[1])
    return [cercle(b, a), cercle(c, a), droite(a, sym)], pied


variations = [
    variation(DEBUT + 'construis la perpendiculaire à la droite $(BC)$ qui passe par $A$' + FIN,
              figure('droite p = perpendiculaire(A, BC)', 3, DEUX_PAR_A + ['p = droite(P, Q)'],
                     ['B = point({{b}}, 4, etiquette="bas")', 'C = point({{c}}, ' + ev('3+h/2') + ', etiquette="bas")',
                      'A = point({{a}}, 6.5)', 'BC = droite(B, C)'], nommer='P'),
              variables(b='1..2', c='8..9', h='0..4', a='3..6'),
              ['**Deux cercles qui passent par $A$.** On trace le cercle de centre $B$ et le cercle '
               'de centre $C$ qui passent par $A$ : ils se recoupent en un point $P$.',
               '**La droite.** $BA = BP$ et $CA = CP$ : $B$ et $C$ sont sur la médiatrice de $[AP]$. '
               'La droite $(BC)$ est donc cette médiatrice, et $(AP)$ lui est perpendiculaire.'],
              'Cherche un point $P$ pour que $(BC)$ soit la médiatrice de $[AP]$.'),
    variation('Le point $A$ est sur la droite $(BC)$. ' + DEBUT + 'construis la perpendiculaire à $(BC)$ qui passe '
              'par $A$' + FIN,
              figure('droite p = perpendiculaire(A, BC)', 4,
                     ['c = cercle(A, passant=B)', 'M = intersection(c, BC, 2)',
                      'c1 = cercle(B, passant=M)', 'c2 = cercle(M, passant=B)',
                      'P = intersection(c1, c2, 1)', 'Q = intersection(c1, c2, 2)',
                      'p = droite(P, Q)'],
                     ['B = point(' + ev('p-2') + ', ' + ev('4-h/2') + ', etiquette="bas")', 'A = point({{p}}, 4, etiquette="bas")',
                      'C = point(' + ev('p+3') + ', ' + ev('4+3*h/4') + ', etiquette="bas")', 'BC = droite(B, C)'], nommer='M'),
              variables(p='4..6', h='0..1'),
              ['**$A$ devient un milieu.** Le cercle de centre $A$ qui passe par $B$ recoupe $(BC)$ '
               'en un point $M$ : $A$ est le milieu de $[BM]$.',
               '**La médiatrice de $[BM]$.** On trace le cercle de centre $B$ qui passe par $M$, le '
               'cercle de centre $M$ qui passe par $B$, puis la droite qui joint leurs deux '
               'croisements. Elle est perpendiculaire à $(BC)$ et passe par le milieu $A$.'],
              'Construis sur $(BC)$ un segment dont $A$ est le milieu.'),
]
specs = []
val = dict(b=1, c=9, h=4, a=4)
a, b, c = (4, 6.5), (1, 4), (9, 5)
traits, pied = par_a(a, b, c)
specs += [
    spec('A hors de (BC) : deux cercles et la droite', 0, val, 'correct', rep(*traits)),
    spec('Un trait de trop : juste quand même', 0, val, 'correct', rep(*traits, droite(a, b))),
    spec('Droite bien placée, mais à l’œil', 0, val, 'incorrect', rep(droite(a, pied))),
    spec('Médiatrice de [BC] à la place', 0, val, 'incorrect', rep(*deux_cercles(b, c)[0])),
    spec('Rien de tracé', 0, val, 'empty', ['']),
]
val = dict(p=5, h=1)
a, b, c = (5, 4), (3, 3.5), (8, 4.75)
m = (7, 4.5)
traits, p, q = deux_cercles(b, m)
specs += [
    spec('A sur (BC) : trois cercles et la droite', 1, val, 'correct', rep(cercle(a, b), *traits)),
    spec('A sur (BC) : droite bien placée, mais à l’œil', 1, val, 'incorrect', rep(droite(a, p))),
    spec('A sur (BC) : médiatrice de [BC] à la place', 1, val, 'incorrect',
         rep(*deux_cercles(b, c)[0])),
]
modele('05-epure-perpendiculaire.json',
       'Perpendiculaire au compas, avec le moins de traits possible',
       'Épure : construire la perpendiculaire à une droite passant par un point, hors de la droite '
       'puis sur la droite, à la règle et au compas ; le nombre de traits est comparé à la '
       'construction la plus courte connue',
       '6', 5, 240, variations, specs, MB, '6-167')

HAUTEURS = [
    ('trois angles aigus', dict(a='3..6', l='7..8'),
     ['A = point({{a}}, 7)', 'B = point(1.5, 4, etiquette="bas-gauche")', 'C = point({{l}}, 4, etiquette="bas-droite")'],
     dict(a=4, l=8), lambda v: ((v['a'], 7), (1.5, 4), (v['l'], 4))),
    ('[BC] oblique', dict(a='3..5', h='1..2'),
     ['A = point({{a}}, 7)', 'B = point(1, ' + ev('4-h/2') + ', etiquette="bas")', 'C = point(8, ' + ev('4+h/2') + ', etiquette="droite")'],
     dict(a=4, h=2), lambda v: ((v['a'], 7), (1, 4 - v['h'] / 2), (8, 4 + v['h'] / 2))),
    ('angle obtus en B', dict(a='1..2', l='8..9'),
     ['A = point({{a}}, 6.5)', 'B = point(4, 4, etiquette="bas")', 'C = point({{l}}, 4, etiquette="bas-droite")'],
     dict(a=1, l=8), lambda v: ((v['a'], 6.5), (4, 4), (v['l'], 4))),
]
variations, specs = [], []
for i, (nom, tirages, corps, val, pts) in enumerate(HAUTEURS):
    debut = 'Le triangle $ABC$ a un angle obtus en $B$. ' if i == 2 else ''
    fin = ('Ici, elle coupe le côté $[BC]$ prolongé, en dehors du triangle.' if i == 2 else
           'Elle passe par $A$ et elle est perpendiculaire à $[BC]$ : c’est la hauteur issue de $A$.')
    variations.append(variation(
        debut + DEBUT + 'construis la hauteur issue de $A$'
        + ('' if i == 2 else ' du triangle $ABC$') + FIN,
        figure('droite h = perpendiculaire(A, BC)', 3, DEUX_PAR_A + ['h = droite(P, Q)'],
               corps + ['segment(A, B)', 'BC = segment(B, C)', 'segment(C, A)'], nommer='P'),
        variables(**tirages),
        ['**Deux cercles qui passent par $A$.** On trace le cercle de centre $B$ et le cercle de '
         'centre $C$ qui passent par $A$ : ils se recoupent en un point $P$.',
         '**La hauteur.** $BA = BP$ et $CA = CP$ : la droite $(BC)$ est la médiatrice de $[AP]$, donc '
         '$(AP)$ est perpendiculaire à $(BC)$. ' + fin],
        'Cherche un point $P$ pour que $(BC)$ soit la médiatrice de $[AP]$.'))
    a, b, c = pts(val)
    traits, pied = par_a(a, b, c)
    specs.append(spec('Triangle, {} : deux cercles et la droite'.format(nom), i, val, 'correct',
                      rep(*traits)))
    specs.append(spec('Triangle, {} : hauteur bien placée, mais à l’œil'.format(nom), i, val,
                      'incorrect', rep(droite(a, pied))))
    # Confusion avec la médiane : A et le milieu de [BC], construit
    med, _, _ = deux_cercles(b, c)
    specs.append(spec('Triangle, {} : médiane à la place'.format(nom), i, val, 'incorrect',
                      rep(*med, droite(a, milieu(b, c)))))
    if i == 0:
        specs.append(spec('Un trait de trop : juste quand même', i, val, 'correct',
                          rep(*traits, droite(b, c))))
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('06-epure-hauteur.json',
       'Hauteur d’un triangle au compas, avec le moins de traits possible',
       'Épure : construire une hauteur d’un triangle (angles aigus, côté oblique, angle obtus) à la '
       'règle et au compas, sans équerre ; le nombre de traits est comparé à la construction la plus '
       'courte connue',
       '5', 8, 240, variations, specs, TRI, '5-131')

# ---------------------------------------------------------------------------------------------
# 7 — parallèle : le 4e sommet du parallélogramme ABCP
# ---------------------------------------------------------------------------------------------

PARALLELES = [
    ('presque horizontale', dict(b='1..2', h='0..2', a='2..4'),
     ['B = point({{b}}, 2, etiquette="bas")', 'C = point(' + ev('b+4') + ', ' + ev('2+h/2') + ', etiquette="bas")',
      'A = point({{a}}, 5.5)'],
     dict(b=2, h=2, a=3), lambda v: ((v['a'], 5.5), (v['b'], 2), (v['b'] + 4, 2 + v['h'] / 2))),
    ('oblique', dict(b='1..2', a='5..7', h='1..3'),
     ['B = point({{b}}, 1.5, etiquette="gauche")', 'C = point(' + ev('b+2') + ', ' + ev('4+h/2') + ', etiquette="gauche")',
      'A = point({{a}}, 2)'],
     dict(b=2, a=6, h=2), lambda v: ((v['a'], 2), (v['b'], 1.5), (v['b'] + 2, 4 + v['h'] / 2))),
    ('côté d’un triangle', dict(a='4..6', h='0..2'),
     ['A = point({{a}}, 6.5)', 'B = point(1.5, 4, etiquette="gauche")', 'C = point(5, ' + ev('1.5+h/2') + ', etiquette="bas")'],
     dict(a=5, h=1), lambda v: ((v['a'], 6.5), (1.5, 4), (5, 1.5 + v['h'] / 2))),
]
variations, specs = [], []
for i, (nom, tirages, corps, val, pts) in enumerate(PARALLELES):
    tri = i == 2
    traces = ['segment(A, B)', 'BC = segment(B, C)', 'segment(C, A)'] if tri else ['BC = droite(B, C)']
    cible = 'au côté $[BC]$ du triangle $ABC$' if tri else 'à la droite $(BC)$'
    variations.append(variation(
        DEBUT + 'construis la parallèle ' + cible + ' qui passe par $A$' + FIN,
        figure('droite q = parallele(A, BC)', 3,
               ['c1 = cercle(A, rayon=distance(B, C))', 'c2 = cercle(C, rayon=distance(B, A))',
                'P = intersection(c1, c2, {})'.format(2 if i == 1 else 1), 'q = droite(A, P)'],
               corps + traces, outils='droite, compas, report', nommer='P'),
        variables(**tirages),
        ['**Le quatrième sommet d’un parallélogramme.** On reporte la longueur $BC$ à partir de $A$, '
         'et la longueur $BA$ à partir de $C$ : les deux cercles se coupent en un point $P$ tel que '
         '$AP = BC$ et $CP = BA$.',
         '**La droite.** Du bon côté de $(AC)$, le quadrilatère $ABCP$ a ses côtés opposés de même '
         'longueur : c’est un parallélogramme. La droite $(AP)$ est donc parallèle à $(BC)$.'],
        'Cherche un point $P$ pour que $ABCP$ soit un parallélogramme : ses côtés opposés ont la même '
        'longueur.'))
    a, b, c = pts(val)
    p = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    bc, ba = math.dist(b, c), math.dist(b, a)
    autre = max(croisements(a, bc, c, ba), key=lambda x: math.dist(x, p))
    cercles = [report(a, b, c), report(c, b, a)]
    specs.append(spec('Droite, {} : deux reports et la droite'.format(nom), i, val, 'correct',
                      rep(*cercles, droite(a, p))))
    specs.append(spec('Droite, {} : l’autre croisement'.format(nom), i, val, 'incorrect',
                      rep(*cercles, droite(a, autre))))
    specs.append(spec('Droite, {} : parallèle bien placée, mais à l’œil'.format(nom), i, val,
                      'incorrect', rep(droite(a, p))))
    if i == 0:
        # Le losange : B, puis le croisement avec (BC), sans report (un trait de plus)
        r = ba
        u = ((c[0] - b[0]) / bc, (c[1] - b[1]) / bc)
        m = (b[0] + r * u[0], b[1] + r * u[1])
        s_ = (a[0] + r * u[0], a[1] + r * u[1])
        specs.append(spec('Par le losange, sans report : juste, un trait de plus', i, val, 'correct',
                          rep(cercle(b, a), cercle(a, b), cercle(m, b), droite(a, s_))))
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('07-epure-parallele.json', 'Parallèle au compas, avec le moins de traits possible',
       'Épure : construire la parallèle à une droite (ou à un côté d’un triangle) passant par un point, '
       'à la règle et au compas, par un parallélogramme ; le nombre de traits est comparé à la '
       'construction la plus courte connue',
       '5', 8, 240, variations, specs, PLANES + 'parallélogrammes', '5-133')
