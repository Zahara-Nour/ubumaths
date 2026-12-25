"""Écrit les 3 modèles d'épures du lot 2 (chantier epures-achras).

Usage : python3 docs/wip/questions/lot-epures-2.py scripts/questions/epures-lot2

Validé par David le 2026-12-24 (journal docs/archive/wip/epures-achras-progress.md § Lot 2) : centre d'un
cercle nu en 6e (5 gestes) ; tangente en A en 4e, centre donné (4 gestes) puis inconnu (3 gestes).
Comme au lot 1, le nombre de gestes n'est jamais écrit dans l'énoncé ni dans le coup de pouce.

Les réponses des specs sont calculées ici, sans le moteur de l'appli : elles le contrôlent.
Pièges : le centre cherché n'a pas de coordonnées rondes (il se viserait à l'œil) ; pour le centre,
le cercle est circonscrit à trois points, jamais tracé d'un centre caché (« déjà dans la figure ») ;
tout point dont la solution se sert reste dans la fenêtre ; pas de `vecteur(...)` auxiliaire : il se
dessine, même passé en argument.
Réécrire un lot déjà créé garde l'`id` des fichiers.
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]
os.makedirs(DOSSIER, exist_ok=True)

DEBUT = 'À la règle et au compas, '
FIN = ', avec le moins de traits possible.'
PLANES = 'Géométrie > Figures planes > '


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


def point(p):
    return trait('point', p)


def rep(*traits):
    return ['|'.join(traits)]


def croisements(c1, r1, c2, r2):
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(r1 * r1 - a * a)
    x, y = c1[0] + a * dx / d, c1[1] + a * dy / d
    return (x - h * dy / d, y + h * dx / d), (x + h * dy / d, y - h * dx / d)


def tourne(o, r, deg):
    return o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg))


def mediatrice(p, q):
    """Deux cercles de même rayon et la droite de leurs croisements."""
    r = math.dist(p, q)
    return [cercle(p, q), cercle(q, p), droite(*croisements(p, r, q, r))]


def centre_circonscrit(a, b, c):
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    s = [p[0] ** 2 + p[1] ** 2 for p in (a, b, c)]
    return ((s[0] * (b[1] - c[1]) + s[1] * (c[1] - a[1]) + s[2] * (a[1] - b[1])) / d,
            (s[0] * (c[0] - b[0]) + s[1] * (a[0] - c[0]) + s[2] * (b[0] - a[0])) / d)


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------

def ev(x):
    return '{{eval:' + x + ';d}}'


def figure(verifier, gestes, tracer, corps, nommer):
    lignes = ['fenetre: 0 ; 10 ; 0 ; 8', 'verifier: ' + verifier, 'gestes: {}'.format(gestes),
              # Les points que le texte de la correction cite, nommés au corrigé (V366)
              'nommer: ' + nommer]
    lignes += ['tracer: ' + t for t in tracer]
    return '```figure-a-completer\n' + '\n'.join(lignes + ['---'] + corps) + '\n```'


def variation(consigne, bloc, tirages, steps, hint):
    return {'statement': consigne + '\n\n' + bloc,
            'variables': [{'name': k, 'expression': x} for k, x in tirages.items()],
            'conditions': [], 'correction': {'steps': steps}, 'hint': hint}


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


# ---------------------------------------------------------------------------------------------
# 1 — centre d'un cercle : deux médiatrices qui partagent un cercle
# ---------------------------------------------------------------------------------------------

CENTRE_TRACER = ['c1 = cercle(A, passant=B)', 'c2 = cercle(B, passant=A)',
                 'P = intersection(c1, c2, 1)', 'Q = intersection(c1, c2, 2)', 'm = droite(P, Q)',
                 'E = intersection(c2, c, 1)', 'c3 = cercle(E, passant=B)',
                 'S = intersection(c2, c3, 1)', 'T = intersection(c2, c3, 2)', 'n = droite(S, T)']

CENTRES = [
    ('cercle nu', dict(p='0..2', h='0..2'),
     ['A = point(' + ev('2+p/2') + ', 3.2, visible=faux)',
      'B = point(' + ev('2+p/2') + ', ' + ev('4.7+h/10') + ', visible=faux)',
      'C = point(' + ev('7+p/2') + ', 5.3, visible=faux)', 'c = cercle_circonscrit(A, B, C)'],
     dict(p=1, h=1), lambda v: ((2 + v['p'] / 2, 3.2), (2 + v['p'] / 2, 4.7 + v['h'] / 10),
                                (7 + v['p'] / 2, 5.3))),
    ('cercle circonscrit', dict(p='0..2', h='0..2'),
     ['A = point(' + ev('2.4+p/2') + ', 2.7, etiquette="bas-gauche")',
      'B = point(' + ev('2+p/2') + ', ' + ev('4.3+h/10') + ', etiquette="gauche")',
      'C = point(' + ev('7+p/2') + ', 5.4, etiquette="droite")',
      'c = cercle_circonscrit(A, B, C)', 'segment(A, B)', 'segment(B, C)', 'segment(C, A)'],
     dict(p=1, h=1), lambda v: ((2.4 + v['p'] / 2, 2.7), (2 + v['p'] / 2, 4.3 + v['h'] / 10),
                                (7 + v['p'] / 2, 5.4))),
]
variations, specs = [], []
for i, (nom, tirages, corps, val, pts) in enumerate(CENTRES):
    if i == 0:
        consigne = 'Le centre de ce cercle a été effacé. ' + DEBUT + 'retrouve ce centre $I$' + FIN
        debut = 'On choisit deux points $A$ et $B$ sur le cercle, assez proches. On trace'
    else:
        consigne = ('Le cercle circonscrit au triangle $ABC$ est tracé, mais son centre a été effacé. '
                    + DEBUT + 'retrouve ce centre $I$' + FIN)
        debut = 'On trace'
    variations.append(variation(
        consigne,
        figure('point I = intersection(mediatrice(A, B), mediatrice(B, C))', 5,
               CENTRE_TRACER, corps, 'A, B, E' if i == 0 else 'E'),
        tirages,
        ['**Une première médiatrice.** ' + debut + ' le cercle de centre $A$ qui passe par $B$, le '
         'cercle de centre $B$ qui passe par $A$, puis la droite qui joint leurs deux croisements : '
         'c’est la médiatrice de $[AB]$. Le point $I$ est à égale distance de $A$ et de $B$ : il est '
         'sur cette droite.',
         '**Une deuxième, avec un cercle de moins.** Le cercle de centre $B$ recoupe le cercle de '
         'départ en un point $E$ : $BE = BA$. Il suffit donc de tracer le cercle de centre $E$ qui '
         'passe par $B$, puis la droite qui joint ses croisements avec le cercle de centre $B$ : '
         'c’est la médiatrice de $[BE]$.',
         '**Le centre.** $I$ est à égale distance de $A$, de $B$ et de $E$ : il est sur les deux '
         'médiatrices. On le place à leur croisement.'],
        'Le centre est à égale distance de tous les points du cercle : il est sur la médiatrice de '
        'toutes les cordes.'))
    a, b, c = pts(val)
    o = centre_circonscrit(a, b, c)
    r = math.dist(o, a)
    e = max(croisements(b, math.dist(a, b), o, r), key=lambda p: math.dist(p, a))
    premiere, seconde = mediatrice(a, b), mediatrice(e, b)
    # Trois points quelconques du cercle, sans rien partager : six traits
    u, v, w = (tourne(o, r, t) for t in (20, 95, 230))
    if i == 0:
        specs.append(spec('Cercle nu : trois cercles et deux droites', i, val, 'correct',
                          rep(*premiere, seconde[0], seconde[2], point(o))))
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
    else:
        specs.append(spec('Triangle : trois cercles et deux droites', i, val, 'correct',
                          rep(*premiere, seconde[0], seconde[2], point(o))))
        specs.append(spec('Triangle : médiatrices de [AB] et [BC], un trait de trop, juste quand même',
                          i, val, 'correct', rep(*premiere, *mediatrice(b, c), point(o))))
    specs.append(spec('{} : trois points au hasard, un trait de trop, juste quand même'.format(
        nom.capitalize()), i, val, 'correct', rep(*mediatrice(u, v), *mediatrice(v, w), point(o))))
    specs.append(spec('{} : centre bien placé, mais à l’œil'.format(nom.capitalize()), i, val,
                      'incorrect', rep(point(o))))
    # Une seule médiatrice, le centre posé dessus à l'œil
    specs.append(spec('{} : une seule médiatrice, centre à l’œil dessus'.format(nom.capitalize()), i,
                      val, 'incorrect', rep(*premiere, point(o))))
    # Confusion : le milieu d'une corde pris pour le centre
    specs.append(spec('{} : milieu d’une corde à la place'.format(nom.capitalize()), i, val,
                      'incorrect', rep(droite(u, w), *mediatrice(u, w),
                                       point(((u[0] + w[0]) / 2, (u[1] + w[1]) / 2)))))
modele('01-epure-centre-cercle.json', 'Centre d’un cercle, avec le moins de traits possible',
       'Épure : retrouver le centre d’un cercle déjà tracé (cercle nu, cercle circonscrit à un '
       'triangle) par deux médiatrices, à la règle et au compas ; le nombre de traits est comparé à '
       'la construction la plus courte connue',
       '6', 8, 300, variations, specs, PLANES + 'triangles', '6-207')

# ---------------------------------------------------------------------------------------------
# 2 et 3 — tangente en A : P est un point du cercle choisi au hasard, caché dans la figure
# ---------------------------------------------------------------------------------------------

CONSIGNE = 'construis la droite qui passe par $A$ et qui est perpendiculaire au rayon $[OA]$' + FIN
MOT = ' Cette droite s’appelle la tangente au cercle en $A$.'


def loin(points, de):
    return max(points, key=lambda p: math.dist(p, de))


def tangente(o, r, f, delta):
    """La construction en trois gestes, d'un point p du cercle à `delta` degrés de a."""
    a, p, b = tourne(o, r, f), tourne(o, r, f + delta), tourne(o, r, f + 2 * delta)
    c = loin(croisements(p, math.dist(p, a), a, math.dist(a, b)), b)
    return [cercle(p, a), cercle(a, b), droite(a, c)]


def specs_tangente(i, nom, val, o, r, f):
    a = tourne(o, r, f)
    t = tourne(a, 2, f + 90)
    return [
        spec('{} : droite bien placée, mais à l’œil'.format(nom), i, val, 'incorrect',
             rep(droite(a, t))),
        # Confusion : une corde de A, par deux points du cercle
        spec('{} : une corde à la place'.format(nom), i, val, 'incorrect',
             rep(*tangente(o, r, f, 50)[:2], droite(a, tourne(o, r, f + 100)))),
    ]


DONNES = [
    ('A à droite', dict(o='3..4', f='5..25'), '{{o}}', '4', -40,
     dict(o=4, f=15), lambda v: ((v['o'], 4), v['f'])),
    ('A en bas', dict(o='4..6', f='250..285'), '{{o}}', '5', 40,
     dict(o=5, f=262), lambda v: ((v['o'], 5), v['f'])),
]
variations, specs = [], []
for i, (nom, tirages, ox, oy, delta, val, pts) in enumerate(DONNES):
    variations.append(variation(
        'Le cercle a pour centre $O$. ' + DEBUT + CONSIGNE + MOT,
        figure('droite t = perpendiculaire(A, droite(O, A))', 4,
               ['c1 = cercle(P, passant=A)', 'r = droite(O, A)', 'M = intersection(r, c1, 1)',
                'k = droite(M, P)', 'N = intersection(k, c1, 2)', 't = droite(A, N)'],
               ['O = point({}, {}, etiquette="{}")'.format(ox, oy, 'gauche' if i == 0 else 'haut'),
                'H = point(' + ev('o+2.4') + ', {}, visible=faux)'.format(oy),
                'A = rotation(H, angle={{f}}, centre=O, etiquette="%s")' % ('droite' if i == 0 else 'bas'),
                'P = rotation(H, angle={{eval:f+' + '{}'.format(delta) + '}}, centre=O, visible=faux)',
                'c = cercle(O, passant=A)'], 'P, M, N'),
        tirages,
        ['**Un cercle qui passe par $A$.** On choisit un point $P$ sur le cercle, et on trace le cercle '
         'de centre $P$ qui passe par $A$. La droite $(OA)$ le recoupe en un point $M$.',
         '**Un diamètre.** La droite $(MP)$ passe par le centre $P$ : elle recoupe ce cercle en un '
         'point $N$, et $[MN]$ est un diamètre.',
         '**L’angle droit.** $A$ est sur le cercle de diamètre $[MN]$ : le triangle $MAN$ est '
         'rectangle en $A$. La droite $(AN)$ est donc perpendiculaire à $(OA)$.'],
        'Un triangle inscrit dans un cercle, dont un côté est un diamètre, est rectangle. Trace un '
        'cercle qui passe par $A$.'))
    o, f = pts(val)
    r = 2.4
    a, p = tourne(o, r, f), tourne(o, r, f + delta)
    s = 2 * ((p[0] - a[0]) * (o[0] - a[0]) + (p[1] - a[1]) * (o[1] - a[1])) / r
    m = (a[0] + s * (o[0] - a[0]) / r, a[1] + s * (o[1] - a[1]) / r)
    n = (2 * p[0] - m[0], 2 * p[1] - m[1])
    specs.append(spec('{} : le cercle, deux droites, la tangente'.format(nom), i, val, 'correct',
                      rep(cercle(p, a), droite(o, a), droite(m, p), droite(a, n))))
    # A devient le milieu de [OO'], puis la médiatrice : cinq traits
    o2 = (2 * a[0] - o[0], 2 * a[1] - o[1])
    specs.append(spec('{} : médiatrice, un trait de trop, juste quand même'.format(nom), i, val,
                      'correct', rep(droite(o, a), cercle(a, o), *mediatrice(o, o2))))
    specs.append(spec('{} : deux cercles et la droite, sans le centre'.format(nom), i, val, 'correct',
                      rep(*tangente(o, r, f, 50))))
    specs += specs_tangente(i, nom, val, o, r, f)
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('02-epure-tangente-centre-donne.json',
       'Tangente à un cercle de centre donné, avec le moins de traits possible',
       'Épure : construire la perpendiculaire au rayon [OA] en A (la tangente), le centre O étant '
       'marqué, à la règle et au compas, par un triangle rectangle inscrit dans un cercle ; le nombre '
       'de traits est comparé à celui de cette construction',
       '4', 8, 300, variations, specs, PLANES + 'triangles', '4-036')

INCONNUS = [
    ('A à droite', dict(g='10..30', f='5..25'), (3, 4), -42,
     dict(g=20, f=15)),
    ('A en bas', dict(g='100..130', f='255..280'), (5, 4.6), 42,
     dict(g=110, f=262)),
]
variations, specs = [], []
for i, (nom, tirages, base, delta, val) in enumerate(INCONNUS):
    k = 2 if delta < 0 else 1
    variations.append(variation(
        'Le centre $O$ de ce cercle n’est pas marqué. ' + DEBUT + CONSIGNE + MOT,
        figure('droite t = perpendiculaire(A, droite(O, A))', 3,
               ['c1 = cercle(P, passant=A)', 'B = intersection(c, c1, {})'.format(k),
                'c2 = cercle(A, passant=B)', 'C = intersection(c1, c2, {})'.format(k),
                't = droite(A, C)'],
               ['G = point({}, {}, visible=faux)'.format(*base),
                'K = point({}, {}, visible=faux)'.format(base[0] + 0.5, base[1]),
                'O = rotation(K, angle={{g}}, centre=G, visible=faux)',
                'L = point({}, {}, visible=faux)'.format(base[0] + 2.9, base[1]),
                'H = rotation(L, angle={{g}}, centre=G, visible=faux)',
                'A = rotation(H, angle={{eval:f-g}}, centre=O, etiquette="%s")' % ('droite' if i == 0 else 'bas'),
                'P = rotation(H, angle={{eval:f-g+' + '{}'.format(delta) + '}}, centre=O, visible=faux)',
                'c = cercle(O, passant=A)'], 'P, B, C, O'),
        tirages,
        ['**Un premier cercle.** On choisit un point $P$ sur le cercle, et on trace le cercle de centre '
         '$P$ qui passe par $A$. Il recoupe le cercle de départ en un point $B$.',
         '**Un deuxième, et la droite.** Le cercle de centre $A$ qui passe par $B$ recoupe le cercle de '
         'centre $P$ en un point $C$. On trace la droite $(AC)$.',
         '**Pourquoi l’angle est droit.** $PB = PA = PC$ et $AB = AC$ : les triangles $PAB$ et $PAC$ '
         'ont les mêmes côtés, donc $\\widehat{PAC} = \\widehat{PAB}$. Comme $OA = OB$ et $PA = PB$, '
         'la droite $(OP)$ est la médiatrice de $[AB]$ : elle le coupe à angle droit, donc '
         '$\\widehat{PAB} + \\widehat{OPA} = 90°$. Le triangle $OAP$ est isocèle en $O$ : '
         '$\\widehat{OPA} = \\widehat{OAP}$. Ainsi $\\widehat{OAP} + \\widehat{PAC} = 90°$ : $(AC)$ est '
         'perpendiculaire à $(OA)$.'],
        'Inutile de chercher le centre $O$ : prends un point au hasard sur le cercle, et sers-t’en '
        'comme centre d’un cercle qui passe par $A$.'))
    o = tourne(base, 0.5, val['g'])
    r, f = 2.4, val['f']
    specs.append(spec('{} : deux cercles et la droite'.format(nom), i, val, 'correct',
                      rep(*tangente(o, r, f, delta))))
    specs.append(spec('{} : un autre point du cercle, de l’autre côté'.format(nom), i, val, 'correct',
                      rep(*tangente(o, r, f, -delta * 0.8))))
    a = tourne(o, r, f)
    # Le centre d'abord : un cercle de rayon commun, deux médiatrices, puis la perpendiculaire
    b, d = tourne(o, r, f + 50), tourne(o, r, f - 50)
    o2 = (2 * a[0] - o[0], 2 * a[1] - o[1])
    specs.append(spec('{} : en cherchant d’abord le centre, juste mais bien plus long'.format(nom), i,
                      val, 'correct', rep(*mediatrice(a, b), *mediatrice(a, d), droite(o, a),
                                          cercle(a, o), *mediatrice(o, o2))))
    specs += specs_tangente(i, nom, val, o, r, f)
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('03-epure-tangente-centre-inconnu.json',
       'Tangente à un cercle de centre inconnu, avec le moins de traits possible',
       'Épure : construire la perpendiculaire au rayon [OA] en A (la tangente) sans que le centre O '
       'soit marqué, à la règle et au compas, par deux cercles ; le nombre de traits est comparé à la '
       'construction la plus courte connue',
       '4', 9, 300, variations, specs, PLANES + 'cercle', None)
