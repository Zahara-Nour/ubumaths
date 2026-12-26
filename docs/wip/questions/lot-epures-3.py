"""Écrit les 4 modèles d'épures du lot 3 (chantier epures-achras) : les figures longues.

Usage : python3 docs/wip/questions/lot-epures-3.py scripts/questions/epures-lot3

Validé par David le 2026-12-24 (journal docs/archive/wip/epures-achras-progress.md § Lot 3) : hexagone
inscrit en 6e (9 gestes) ; triangle équilatéral inscrit (5), carré inscrit (8) et carré de côté
[AB] (8) en 5e. Les côtés comptent dans les gestes et se tracent en segments. Le nombre de gestes
n'est jamais écrit dans l'énoncé ni dans le coup de pouce.

Les réponses des specs sont calculées ici, sans le moteur de l'appli : elles le contrôlent.
Pièges : pas de coordonnées rondes pour les sommets cherchés ; les cercles de centres A et C du
carré inscrit se coupent à 1,73 diamètre l'un de l'autre, et doivent rester dans la fenêtre.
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


def segment(p, q):
    return trait('segment', p, q)


def rep(*traits):
    return ['|'.join(traits)]


def cotes(sommets, outil=segment):
    return [outil(p, q) for p, q in zip(sommets, sommets[1:] + sommets[:1])]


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


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------

def ev(x):
    return '{{eval:' + x + ';d}}'


def figure(verifier, tracer, corps, nommer):
    gestes = sum('intersection(' not in t for t in tracer)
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
# 1 à 3 — figures inscrites : le cercle, son centre O, le sommet A
# ---------------------------------------------------------------------------------------------

R = 2.05
# Le centre n'a pas de coordonnées rondes ; A à droite, puis A en haut à gauche
INSCRITES = [
    ('A à droite', dict(o='0..9', f='8..28'), ('4.63+o/10', 4.03), 'bas', 'droite', dict(o=4, f=17)),
    ('A en haut', dict(o='0..9', f='112..128'), ('4.67+o/10', 3.96), 'bas', 'haut',
     dict(o=5, f=121)),
]


def corps_inscrit(ox, oy, cote_o, cote_a):
    return ['O = point({}, {}, etiquette="{}")'.format(ev(ox), oy, cote_o),
            'H = point({}, {}, visible=faux)'.format(ev(ox.replace(ox[:4], '%.2f' % (float(ox[:4]) + R))), oy),
            'A = rotation(H, angle={{f}}, centre=O, etiquette="%s")' % cote_a,
            'c = cercle(O, passant=A)']


def base(i, val):
    (ox, oy) = INSCRITES[i][2]
    o = (float(ox[:4]) + val['o'] / 10, oy)
    return o, val['f'], lambda deg: tourne(o, R, val['f'] + deg)


def segments(noms):
    """Les lignes tracer: des côtés, dans l'ordre des sommets."""
    return ['s{} = segment({}, {})'.format(k + 1, p, q)
            for k, (p, q) in enumerate(zip(noms, noms[1:] + noms[:1]))]


def fautes(i, nom, val, n, construction, sommets):
    """Les erreurs communes : côtés en droites, un côté oublié, sommets à l'œil."""
    return [
        spec('{} : les côtés tracés en droites'.format(nom), i, val, 'incorrect',
             rep(*construction, *cotes(sommets, droite))),
        spec('{} : un côté oublié'.format(nom), i, val, 'incorrect',
             rep(*construction, *cotes(sommets)[:-1])),
        spec('{} : sommets bien placés, mais à l’œil'.format(nom), i, val, 'incorrect',
             rep(*cotes(sommets))),
    ]


def rosace(o, p):
    """Le rayon reporté de proche en proche depuis A : les six sommets."""
    s = [p(60 * k) for k in range(6)]
    return [cercle(s[k], o) for k in range(5)], s


# 1 — hexagone (6e) ---------------------------------------------------------------------------
variations, specs = [], []
for i, (nom, tirages, (ox, oy), eo, ea, val) in enumerate(INSCRITES):
    variations.append(variation(
        'Le cercle a pour centre $O$. ' + DEBUT + 'construis l’hexagone régulier inscrit dans ce '
        'cercle, dont $A$ est un sommet' + FIN,
        figure('regulier 6 dans O ; A',
               ['d = droite(O, A)', 'D = intersection(d, c, 1)', 'c1 = cercle(A, passant=O)',
                'c2 = cercle(D, passant=O)', 'B = intersection(c, c1, 1)',
                'F = intersection(c, c1, 2)', 'C = intersection(c, c2, 2)',
                'E = intersection(c, c2, 1)', *segments(['A', 'B', 'C', 'D', 'E', 'F'])],
               corps_inscrit(ox, oy, eo, ea), 'B, C, D, E, F'),
        tirages,
        ['**Le sommet opposé.** On trace la droite $(OA)$ : elle recoupe le cercle en $D$.',
         '**Les quatre autres sommets.** Le cercle de centre $A$ qui passe par $O$ coupe le cercle '
         'de départ en $B$ et $F$. Le cercle de centre $D$ qui passe par $O$ le coupe en $C$ et $E$.',
         '**Les côtés.** On trace les six côtés de $ABCDEF$.',
         '**Pourquoi il est régulier.** $OA = OB = AB$ : le triangle $OAB$ est équilatéral, ses '
         'angles mesurent $60°$. De même pour $OAF$, $ODC$ et $ODE$. L’angle $\\widehat{AOD}$ est '
         'plat, donc $\\widehat{BOC} = 180° - 60° - 60° = 60°$ : comme $OB = OC$, le triangle $OBC$ '
         'est équilatéral lui aussi, et $OEF$ de même. Les six côtés sont égaux '
         'au rayon, et chaque angle mesure $60° + 60° = 120°$.'],
        'Un hexagone régulier se découpe en six triangles équilatéraux autour de son centre : ses '
        'côtés sont égaux au rayon du cercle.'))
    o, f, p = base(i, val)
    s = [p(60 * k) for k in range(6)]
    construction = [droite(o, s[0]), cercle(s[0], o), cercle(s[3], o)]
    arcs, tour = rosace(o, p)
    specs.append(spec('{} : le diamètre et deux cercles'.format(nom), i, val, 'correct',
                      rep(*construction, *cotes(s))))
    specs.append(spec('{} : le rayon reporté tout autour, plus long, juste quand même'.format(nom), i,
                      val, 'correct', rep(*arcs, *cotes(tour))))
    specs += fautes(i, nom, val, 6, construction, s)
    # Confusion : le triangle équilatéral, un sommet sur deux
    specs.append(spec('{} : un sommet sur deux, le triangle'.format(nom), i, val, 'incorrect',
                      rep(*construction, *cotes([s[0], s[2], s[4]]))))
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('01-epure-hexagone-inscrit.json',
       'Hexagone régulier dans un cercle, avec le moins de traits possible',
       'Épure : construire l’hexagone régulier inscrit dans un cercle de centre donné, un sommet '
       'étant donné, à la règle et au compas ; le nombre de traits, côtés compris, est comparé à '
       'celui de la construction la plus courte connue',
       '6', 8, 360, variations, specs, PLANES + 'triangles', '6-173')

# 2 — triangle équilatéral (5e) ---------------------------------------------------------------
variations, specs = [], []
for i, (nom, tirages, (ox, oy), eo, ea, val) in enumerate(INSCRITES):
    variations.append(variation(
        'Le cercle a pour centre $O$. ' + DEBUT + 'construis le triangle équilatéral inscrit dans ce '
        'cercle, dont $A$ est un sommet' + FIN,
        figure('regulier 3 dans O ; A',
               ['d = droite(O, A)', 'D = intersection(d, c, 1)', 'c1 = cercle(D, passant=O)',
                'B = intersection(c, c1, 1)', 'C = intersection(c, c1, 2)',
                *segments(['A', 'B', 'C'])],
               corps_inscrit(ox, oy, eo, ea), 'B, C, D'),
        tirages,
        ['**Le point opposé à $A$.** On trace la droite $(OA)$ : elle recoupe le cercle en $D$.',
         '**Les deux autres sommets.** Le cercle de centre $D$ qui passe par $O$ coupe le cercle de '
         'départ en $B$ et $C$. On trace les trois côtés de $ABC$.',
         '**Pourquoi il est équilatéral.** $OD = OB = DB$ et $OD = OC = DC$ : les triangles $ODB$ et '
         '$ODC$ sont équilatéraux, donc $\\widehat{BOC} = 60° + 60° = 120°$. L’angle '
         '$\\widehat{AOD}$ est plat, donc $\\widehat{AOB} = \\widehat{AOC} = 180° - 60° = 120°$. Les '
         'triangles $AOB$, $BOC$ et $COA$ ont deux côtés égaux au rayon et le même angle entre eux : '
         'leurs troisièmes côtés sont égaux, $AB = BC = CA$.'],
        'Vus du centre $O$, les trois côtés sont sous le même angle : $360° \\div 3 = 120°$. Un angle '
        'de $60°$ se construit avec un triangle équilatéral.'))
    o, f, p = base(i, val)
    s = [p(120 * k) for k in range(3)]
    d = p(180)
    construction = [droite(o, s[0]), cercle(d, o)]
    arcs, tour = rosace(o, p)
    specs.append(spec('{} : le diamètre et un cercle'.format(nom), i, val, 'correct',
                      rep(*construction, *cotes(s))))
    specs.append(spec('{} : un sommet sur deux de l’hexagone, plus long, juste quand même'.format(nom),
                      i, val, 'correct', rep(*arcs[:4], *cotes(tour[::2]))))
    specs += fautes(i, nom, val, 3, construction, s)
    # Confusion : le cercle centré en A au lieu du point opposé, triangle isocèle
    b, c = p(60), p(-60)
    specs.append(spec('{} : cercle centré en A, triangle isocèle'.format(nom), i, val, 'incorrect',
                      rep(droite(o, s[0]), cercle(s[0], o), *cotes([s[0], b, c]))))
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('02-epure-triangle-inscrit.json',
       'Triangle équilatéral dans un cercle, avec le moins de traits possible',
       'Épure : construire le triangle équilatéral inscrit dans un cercle de centre donné, un sommet '
       'étant donné, à la règle et au compas ; le nombre de traits, côtés compris, est comparé à '
       'celui de la construction la plus courte connue',
       '5', 6, 300, variations, specs, PLANES + 'triangles', '5-060')

# 3 — carré inscrit (5e) ----------------------------------------------------------------------
variations, specs = [], []
for i, (nom, tirages, (ox, oy), eo, ea, val) in enumerate(INSCRITES):
    variations.append(variation(
        'Le cercle a pour centre $O$. ' + DEBUT + 'construis le carré inscrit dans ce cercle, dont '
        '$A$ est un sommet' + FIN,
        figure('regulier 4 dans O ; A',
               ['d = droite(O, A)', 'C = intersection(d, c, 1)', 'c1 = cercle(A, passant=C)',
                'c2 = cercle(C, passant=A)', 'P = intersection(c1, c2, 1)',
                'Q = intersection(c1, c2, 2)', 'm = droite(P, Q)', 'B = intersection(m, c, 1)',
                'D = intersection(m, c, 2)', *segments(['A', 'B', 'C', 'D'])],
               corps_inscrit(ox, oy, eo, ea), 'P, Q, B, C, D'),
        tirages,
        ['**Une diagonale.** On trace la droite $(OA)$ : elle recoupe le cercle en $C$, et $[AC]$ est '
         'un diamètre.',
         '**L’autre diagonale.** On trace le cercle de centre $A$ qui passe par $C$, le cercle de '
         'centre $C$ qui passe par $A$, puis la droite $(PQ)$ qui joint leurs croisements : c’est la '
         'médiatrice de $[AC]$. Elle passe par $O$ et coupe le cercle en $B$ et $D$.',
         '**Les côtés.** On trace les quatre côtés de $ABCD$.',
         '**Pourquoi c’est un carré.** $[AC]$ et $[BD]$ sont deux diamètres : ils ont le même milieu '
         '$O$ et la même longueur, donc $ABCD$ est un rectangle. Ils sont perpendiculaires, donc '
         '$ABCD$ est aussi un losange : c’est un carré.'],
        'Les diagonales d’un carré ont le même milieu, la même longueur, et sont perpendiculaires. '
        'Ici, ce sont deux diamètres du cercle.'))
    o, f, p = base(i, val)
    s = [p(90 * k) for k in range(4)]
    construction = [droite(o, s[0]), *mediatrice(s[0], s[2])]
    specs.append(spec('{} : un diamètre et sa médiatrice'.format(nom), i, val, 'correct',
                      rep(*construction, *cotes(s))))
    # Compas ouvert au hasard, le même des deux côtés
    a, c, r = s[0], s[2], 2.9
    x, y = croisements(a, r, c, r)
    specs.append(spec('{} : compas ouvert au hasard, le même deux fois'.format(nom), i, val, 'correct',
                      rep(construction[0], cercle(a, (a[0] + r, a[1])), cercle(c, (c[0] + r, c[1])),
                          droite(x, y), *cotes(s))))
    # Les bissectrices des angles de 60° et 120° de la rosace : plus long
    specs += fautes(i, nom, val, 4, construction, s)
    # Confusion : le rectangle des croisements des cercles de rayon OA
    rect = [p(60), p(120), p(240), p(300)]
    specs.append(spec('{} : un rectangle inscrit'.format(nom), i, val, 'incorrect',
                      rep(droite(o, a), cercle(a, o), cercle(c, o), *cotes(rect))))
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('03-epure-carre-inscrit.json', 'Carré dans un cercle, avec le moins de traits possible',
       'Épure : construire le carré inscrit dans un cercle de centre donné, un sommet étant donné, à '
       'la règle et au compas ; le nombre de traits, côtés compris, est comparé à celui de la '
       'construction la plus courte connue',
       '5', 8, 360, variations, specs, PLANES + 'parallélogrammes', '5-072')

# ---------------------------------------------------------------------------------------------
# 4 — carré de côté [AB] (5e) : quatre cercles de même rayon et une droite
# ---------------------------------------------------------------------------------------------

L = 2.4
COTES = [
    ('presque horizontal', dict(p='0..9', f='3..14'), ('3.42+p/10', 3.07), ('bas', 'bas'),
     dict(p=4, f=9)),
    ('oblique', dict(p='0..9', f='25..40'), ('3.52+p/10', 2.83), ('gauche', 'bas'), dict(p=5, f=33)),
]
variations, specs = [], []
for i, (nom, tirages, (ax, ay), (ea, eb), val) in enumerate(COTES):
    hx = '%.2f' % (float(ax[:4]) + L) + ax[4:]
    variations.append(variation(
        'Le côté $[AB]$ est tracé. ' + DEBUT + 'construis un carré de côté $[AB]$' + FIN,
        figure('regulier 4 sur A ; B',
               ['c1 = cercle(A, passant=B)', 'c2 = cercle(B, passant=A)',
                'P = intersection(c1, c2, 1)', 'Q = intersection(c1, c2, 2)', 'm = droite(P, Q)',
                'c3 = cercle(Q, passant=A)', 'K = intersection(m, c3, 1)', 'c4 = cercle(K, passant=Q)',
                'D = intersection(c1, c4, 1)', 'C = intersection(c2, c4, 2)',
                's1 = segment(B, C)', 's2 = segment(C, D)', 's3 = segment(D, A)'],
               ['A = point({}, {}, etiquette="{}")'.format(ev(ax), ay, ea),
                'H = point({}, {}, visible=faux)'.format(ev(hx), ay),
                'B = rotation(H, angle={{f}}, centre=A, etiquette="%s")' % eb,
                's = segment(A, B)'], 'P, Q, K, C, D'),
        tirages,
        ['**La médiatrice.** On trace le cercle de centre $A$ qui passe par $B$, le cercle de centre '
         '$B$ qui passe par $A$, puis la droite $(PQ)$ qui joint leurs croisements : c’est la '
         'médiatrice de $[AB]$.',
         '**Deux cercles de même rayon.** Le cercle de centre $Q$ qui passe par $A$ coupe la '
         'médiatrice en $K$, entre $P$ et $Q$. Le cercle de centre $K$ qui passe par $Q$ recoupe les '
         'deux premiers cercles en $D$ et $C$. On trace les côtés $[BC]$, $[CD]$ et $[DA]$.',
         '**Pourquoi l’angle est droit.** Les quatre cercles ont pour rayon $AB$, donc '
         '$AQ = QK = KD = DA$ : $AQKD$ est un losange, et $(AD)$ est parallèle à $(QK)$, la médiatrice '
         'de $[AB]$. Donc $(AD)$ est perpendiculaire à $(AB)$. De même avec le losange $BQKC$ pour '
         '$(BC)$.',
         '**Un carré.** $(AD)$ et $(BC)$ sont parallèles, du même côté de $(AB)$, et $AD = BC = AB$ : '
         '$ABCD$ est un parallélogramme, avec un angle droit et deux côtés consécutifs égaux. C’est un '
         'carré.'],
        'Garde toujours le même écartement de compas, la longueur $AB$ : un quadrilatère dont les '
        'quatre côtés sont égaux est un losange, et ses côtés opposés sont parallèles.'))
    a = (float(ax[:4]) + val['p'] / 10, ay)
    f = val['f']
    b = tourne(a, L, f)
    haut = [a, b, tourne(b, L, f + 90), tourne(a, L, f + 90)]
    x, y = croisements(a, L, b, L)
    q = min((x, y), key=lambda t: math.dist(t, tourne(a, L, f - 60)))
    k = tourne(q, L, f + 90)
    construction = [*mediatrice(a, b), cercle(q, a), cercle(k, q)]
    autres = lambda s: cotes(s)[1:]
    specs.append(spec('{} : quatre cercles et la médiatrice'.format(nom.capitalize()), i, val,
                      'correct', rep(*construction, *autres(haut))))
    # L'autre côté de (AB) : la même construction, retournée
    bas = [a, b, tourne(b, L, f - 90), tourne(a, L, f - 90)]
    q2 = tourne(a, L, f + 60)
    k2 = tourne(q2, L, f - 90)
    specs.append(spec('{} : de l’autre côté de [AB]'.format(nom.capitalize()), i, val, 'correct',
                      rep(*mediatrice(a, b), cercle(q2, a), cercle(k2, q2), *autres(bas))))
    # La méthode de l'école : perpendiculaire en A, puis deux reports du côté ; plus long
    a2 = tourne(a, L, f + 180)
    d = haut[3]
    specs.append(spec('{} : perpendiculaire en A puis reports, plus long, juste quand même'.format(
        nom.capitalize()), i, val, 'correct',
        rep(droite(a, b), cercle(a, b), *mediatrice(a2, b), cercle(b, a), cercle(d, a),
            *autres(haut))))
    specs.append(spec('{} : les côtés tracés en droites'.format(nom.capitalize()), i, val, 'incorrect',
                      rep(*construction, *cotes(haut, droite)[1:])))
    specs.append(spec('{} : un côté oublié'.format(nom.capitalize()), i, val, 'incorrect',
                      rep(*construction, *autres(haut)[:-1])))
    specs.append(spec('{} : carré bien placé, mais à l’œil'.format(nom.capitalize()), i, val,
                      'incorrect', rep(*autres(haut))))
    # Confusion : le losange des triangles équilatéraux, quatre côtés égaux sans angle droit
    p1 = tourne(a, L, f + 60)
    p2 = tourne(b, L, f + 60)
    specs.append(spec('{} : un losange, sans angle droit'.format(nom.capitalize()), i, val,
                      'incorrect', rep(cercle(a, b), cercle(b, a), cercle(p1, a),
                                       *autres([a, b, p2, p1]))))
    if i == 0:
        specs.append(spec('Rien de tracé', i, val, 'empty', ['']))
modele('04-epure-carre-sur-cote.json', 'Carré de côté donné, avec le moins de traits possible',
       'Épure : construire un carré dont un côté est tracé, à la règle et au compas, avec quatre '
       'cercles de même rayon et une droite ; le nombre de traits, côtés compris, est comparé à celui '
       'de la construction la plus courte connue',
       '5', 9, 420, variations, specs, PLANES + 'parallélogrammes', '5-072')
