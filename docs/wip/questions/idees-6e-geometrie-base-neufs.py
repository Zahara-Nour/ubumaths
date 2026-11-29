"""Modèles neufs de la rubrique « Géométrie de base » de 6e (chantier idees-6e-geometrie-base).

Phase 0 du 2026-11-29 (validée par David, « je valide », journal
docs/wip/idees-6e-geometrie-base-progress.md). Aucune idée n'a de point de 6e : ce sont des modèles
du CM2, niveaux CM2 et 6e, tagués du point du CM2.
- N1 (F1) « Tracer une droite, un segment, une demi-droite » (CM2-095, Figures planes >
  constructions) : figure à compléter sur quadrillage (outil 85) ;
- N2 (F2) « Compléter un programme de construction » (CM2-096, même nœud) : texte à trous ;
- N3 (F6) « Nommer un polygone par ses sommets » (CM2-088, Figures planes > propriétés) ;
- N4 (F7) « Coder une figure d'après l'énoncé » (CM2-088, même nœud) : noms et codes à poser
  (outil 86).

Le BO du CM2 : les consignes explicitent toujours les symboles (« trace le segment [AB] »).
Une case choix ne porte pas d'erreurs prévues (questions.md § 4) ; les messages des figures à
compléter sont ceux des juges (outils 85, 86). Les erreurs typiques sont dans les specs.

Toutes les coordonnées sont écrites ici ; le tirage choisit une variante (`selon`).

Usage : python3 docs/wip/questions/idees-6e-geometrie-base-neufs.py scripts/questions/idees-6e-geometrie-base-neufs
  puis : pnpm tsx scripts/questions/trous-attendus.ts scripts/questions/idees-6e-geometrie-base-neufs/n2-completer-un-programme-de-construction.json
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
PROPRIETES = 'Géométrie > Figures planes > propriétés'
CONSTRUCTIONS = 'Géométrie > Figures planes > constructions'
ETIQUETTES = ['droite', 'haut-droite', 'haut', 'haut-gauche', 'gauche', 'bas-gauche', 'bas',
              'bas-droite']


def modele(title, description, grades, level, delay, variations, specs, rangement):
    return {'rangement': rangement, 'title': title, 'description': description,
            'grades': grades, 'level': level, 'delay': delay, 'status': 'draft',
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue):
    return {'expectedAnswer': attendue}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or []}
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def maths_couleur(contenu):
    return '$' + couleur(contenu) + '$'


def selon(v, textes, k=0):
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, plusieurs=False, melanger=True):
    tete = []
    if plusieurs:
        tete.append('plusieurs: oui')
    if not melanger:
        tete.append('melanger: non')
    return bloc('choix', *tete, *['- ' + o for o in options])


def fmt(x):
    x = round(x, 3)
    if x == 0:
        x = 0.0
    return '%g' % x


def etiquette(dx, dy):
    a = math.degrees(math.atan2(dy, dx))
    return ETIQUETTES[int(round(a / 45)) % 8]


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# Traits : (genre, P, Q) ; demi-droite d'origine P passant par Q
# =============================================================================================

def notation(t):
    g, p, q = t
    return {'droite': f'({p}{q})', 'segment': f'[{p}{q}]', 'demidroite': f'[{p}{q})'}[g]


def nom_trait(t):
    g = t[0]
    return {'droite': 'la droite', 'segment': 'le segment', 'demidroite': 'la demi-droite'}[g] \
        + ' $' + notation(t) + '$'


def verifier_trait(t):
    g, p, q = t
    if g == 'droite':
        return f'verifier: droite_par {p} ; {q}'
    return f'verifier: {g} {notation(t)}'


def dessin_trait(t):
    g, p, q = t
    return f'{g}({p}, {q}, couleur="bleu", epaisseur=2)'


def reponse_trait(t, pos):
    g, p, q = t
    (x1, y1), (x2, y2) = pos[p], pos[q]
    return f'{g}({fmt(x1)};{fmt(y1)};{fmt(x2)};{fmt(y2)})'


def points_dsl(pos, centre, visibles=True):
    lignes = []
    for n, (x, y) in pos.items():
        e = etiquette(x - centre[0], y - centre[1])
        lignes.append(f'{n} = point({fmt(x)}, {fmt(y)}, etiquette="{e}")')
    return lignes


def centre_de(pos):
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    return (sum(xs) / len(xs), sum(ys) / len(ys))


# Trois points non alignés, sur les nœuds du quadrillage (fenêtre 0..10 × 0..8)
POS3 = [
    {'A': (2, 2), 'B': (6, 6), 'C': (8, 2)},
    {'A': (2, 5), 'B': (5, 1), 'C': (8, 6)},
    {'A': (3, 1), 'B': (1, 6), 'C': (8, 4)},
]
# Les trois traits, un de chaque genre ; la demi-droite part tantôt du 1er point, tantôt du 2e
TRAITS3 = [
    [('droite', 'A', 'B'), ('segment', 'B', 'C'), ('demidroite', 'C', 'A')],
    [('segment', 'A', 'B'), ('demidroite', 'B', 'C'), ('droite', 'A', 'C')],
    [('demidroite', 'B', 'A'), ('droite', 'B', 'C'), ('segment', 'A', 'C')],
]


def inverse(t):
    return (t[0], t[2], t[1])


def autre_genre(t):
    g = {'droite': 'segment', 'segment': 'droite', 'demidroite': 'segment'}[t[0]]
    return (g, t[1], t[2])


def liste_fr(xs):
    return ', '.join(xs[:-1]) + ' et ' + xs[-1]


# =============================================================================================
# N1 (F1) — CM2-095 : tracer une droite, un segment, une demi-droite
# =============================================================================================

def figure_n1a(k, o):
    tete = ['fenetre: 0 ; 10 ; 0 ; 8', 'grille: 1', 'outils: droite, segment, demidroite',
            *[verifier_trait(t) for t in TRAITS3[k]], '---']
    pos = POS3[o]
    return '\n'.join(tete + points_dsl(pos, centre_de(pos)))


N1_A = variation(
    'Trace ' + selon('k', [liste_fr([nom_trait(t) for t in TRAITS3[k]]) for k in range(3)]) + '.\n\n'
    + '```figure-a-completer\n'
    + selon('k', [selon('o', [figure_n1a(k, o) for o in range(3)]) for k in range(3)])
    + '\n```',
    [var('k', '0..2'), var('o', '0..2')],
    None,
    ['La **droite** $(AB)$ passe par les deux points et continue des deux côtés. Le **segment** '
     '$[AB]$ s\'arrête aux deux points. La **demi-droite** $[AB)$ part de $A$ (le crochet), passe '
     'par $B$ et continue après $B$ (la parenthèse).',
     selon('k', ['On trace ' + liste_fr([nom_trait(t) for t in TRAITS3[k]]) + ' : '
                 + liste_fr([f'{"elle" if t[0] != "segment" else "il"} '
                             + {'droite': 'déborde des deux côtés',
                                'segment': f'va de ${t[1]}$ à ${t[2]}$',
                                'demidroite': f'part de ${t[1]}$ et continue après ${t[2]}$'}[t[0]]
                             for t in TRAITS3[k]]) + '.' for k in range(3)])],
    'Pour chaque trait, regarde les signes autour des lettres : deux parenthèses, deux crochets, '
    'ou un crochet du côté où le trait commence.',
)


def reponse_n1a(k, o, remplace=None):
    traits = list(TRAITS3[k])
    if remplace:
        i, t = remplace
        traits[i] = t
    return '|'.join(reponse_trait(t, POS3[o]) for t in traits)


SPECS_N1_A = []
for k in range(3):
    o = k
    vs = {'k': str(k), 'o': str(o)}
    SPECS_N1_A.append(spec(f'Configuration {k} : les trois traits', 0, vs, 'correct', [reponse_n1a(k, o)]))
    i_demi = next(i for i, t in enumerate(TRAITS3[k]) if t[0] == 'demidroite')
    i_seg = next(i for i, t in enumerate(TRAITS3[k]) if t[0] == 'segment')
    i_dr = next(i for i, t in enumerate(TRAITS3[k]) if t[0] == 'droite')
    SPECS_N1_A.append(spec(f'Erreur (config {k}) : la demi-droite dans l\'autre sens', 0, vs, 'incorrect',
                           [reponse_n1a(k, o, (i_demi, inverse(TRAITS3[k][i_demi])))]))
    SPECS_N1_A.append(spec(f'Erreur (config {k}) : une droite à la place du segment', 0, vs, 'incorrect',
                           [reponse_n1a(k, o, (i_seg, ('droite',) + TRAITS3[k][i_seg][1:]))]))
    SPECS_N1_A.append(spec(f'Erreur (config {k}) : un segment à la place de la droite', 0, vs, 'incorrect',
                           [reponse_n1a(k, o, (i_dr, ('segment',) + TRAITS3[k][i_dr][1:]))]))

# (b) la droite (AB), la demi-droite [CD), un point F de (AB) hors de [AB]
POS4 = [
    {'A': (2, 2), 'B': (4, 2), 'C': (6, 7), 'D': (7, 5)},
    {'A': (2, 6), 'B': (4, 5), 'C': (5, 1), 'D': (7, 2)},
    {'A': (3, 1), 'B': (4, 3), 'C': (8, 7), 'D': (7, 5)},
]
F_JUSTE = [(6, 2), (8, 3), (5, 5)]       # sur (AB), hors de [AB], sur un nœud
F_FAUX = [(3, 2), (6, 5), (6, 3)]        # (0) entre A et B ; (1), (2) hors de la droite


def figure_n1b(o):
    tete = ['fenetre: 0 ; 10 ; 0 ; 8', 'grille: 1', 'outils: droite, demidroite, point',
            'verifier: droite_par A ; B', 'verifier: demidroite [CD)',
            'verifier: point F sur (AB) hors de [AB]', '---']
    pos = POS4[o]
    return '\n'.join(tete + points_dsl(pos, centre_de(pos)))


N1_B = variation(
    'Trace la droite $(AB)$ et la demi-droite $[CD)$. Place ensuite un point $F$ sur la droite '
    '$(AB)$, mais **pas** sur le segment $[AB]$.\n\n'
    + '```figure-a-completer\n' + selon('o', [figure_n1b(o) for o in range(3)]) + '\n```',
    [var('o', '0..2')],
    None,
    ['La droite $(AB)$ continue au-delà de $A$ et au-delà de $B$. La demi-droite $[CD)$ part de '
     '$C$, passe par $D$ et continue après $D$.',
     'Le segment $[AB]$ est la partie de la droite qui va de $A$ à $B$. On place donc $F$ sur la '
     'droite, ' + couleur('\\text{au-delà de } A \\text{ ou au-delà de } B').join(['$', '$'])
     + ', jamais entre les deux.'],
    'Une droite continue des deux côtés ; un segment s\'arrête à ses deux bouts. Où peut-on être '
    'sur l\'un sans être sur l\'autre ?',
)


def reponse_n1b(o, demi=('demidroite', 'C', 'D'), f=None):
    pos = POS4[o]
    fx, fy = f or F_JUSTE[o]
    return '|'.join([reponse_trait(('droite', 'A', 'B'), pos), reponse_trait(demi, pos),
                     f'point({fmt(fx)};{fmt(fy)})'])


SPECS_N1_B = []
for o in range(3):
    vs = {'o': str(o)}
    SPECS_N1_B.append(spec(f'Disposition {o} : droite, demi-droite, F au-delà', 1, vs, 'correct',
                           [reponse_n1b(o)]))
    SPECS_N1_B.append(spec(f'Erreur (disposition {o}) : [DC) au lieu de [CD)', 1, vs, 'incorrect',
                           [reponse_n1b(o, demi=('demidroite', 'D', 'C'))]))
    SPECS_N1_B.append(spec(f'Erreur (disposition {o}) : F mal placé', 1, vs, 'incorrect',
                           [reponse_n1b(o, f=F_FAUX[o])]))
SPECS_N1_B.append(spec('Erreur : un segment [CD] au lieu de la demi-droite', 1, {'o': '1'}, 'incorrect',
                       [reponse_n1b(1, demi=('segment', 'C', 'D'))]))

N1 = modele(
    'Tracer une droite, un segment, une demi-droite',
    'Tracer sur quadrillage la droite, le segment et la demi-droite que nomme la consigne, puis '
    'placer un point de la droite (AB) qui n\'est pas sur le segment [AB] ; pièges : la '
    'demi-droite dans l\'autre sens, une droite pour un segment, un point entre A et B',
    ['CM2', '6'], 2, 120, [N1_A, N1_B], SPECS_N1_A + SPECS_N1_B,
    {'noeud': CONSTRUCTIONS, 'point': 'CM2-095'})


# =============================================================================================
# N2 (F2) — CM2-096 : compléter un programme de construction (texte à trous)
# =============================================================================================

def figure_affichee(pos, traits, description):
    return bloc('figure', 'fenetre: 0 ; 10 ; 0 ; 8', 'description: ' + description, '---',
                *points_dsl(pos, centre_de(pos)), *[dessin_trait(t) for t in traits])


def ligne_trou(t):
    a, b = sorted(t[1:])
    return f'Avec ${a}$ et ${b}$, trace [{nom_trait(t)}].'


def trous_programme(points, traits, intrus):
    lignes = ['Place les points ' + liste_fr([f'${p}$' for p in points]) + ', sans que trois d\'entre eux '
              'soient alignés.' if len(points) > 3 else 'Place trois points $A$, $B$ et $C$ non alignés.']
    lignes += [ligne_trou(t) for t in traits]
    lignes.append('intrus: ' + ' ; '.join(nom_trait(t) for t in intrus))
    return bloc('trous', *lignes)


def intrus_de(traits):
    out = []
    for t in traits:
        out.append(inverse(t) if t[0] == 'demidroite' else autre_genre(t))
    # une deuxième erreur pour la demi-droite : le segment de mêmes bouts
    for t in traits:
        if t[0] == 'demidroite':
            s = ('segment', *sorted(t[1:]))
            if s not in out and s not in traits:
                out.append(s)
    return out


def enonce_n2(points, pos, traits):
    return ('Voici une figure. Complète son programme de construction avec les étiquettes.\n\n'
            + figure_affichee(pos, traits, 'Des points reliés par des droites, des segments ou des '
                              'demi-droites. Pour savoir lesquels, il faut observer la figure.')
            + '\n\n' + trous_programme(points, traits, intrus_de(traits)))


def reponses_trous(traits):
    """Bonne étiquette de chaque trou, écrite « =étiquette » : scripts/questions/trous-attendus.ts la
    remplace par sa position dans la réserve affichée (ordre tiré)."""
    return ['=' + nom_trait(t) for t in traits]


N2_A = variation(
    selon('k', [selon('o', [enonce_n2('ABC', POS3[o], TRAITS3[k]) for o in range(3)])
                for k in range(3)]),
    [var('k', '0..2'), var('o', '0..2')],
    [],
    ['On regarde chaque trait : s\'arrête-t-il aux deux points (segment), à un seul (demi-droite) '
     'ou à aucun (droite) ?',
     selon('k', ['Le programme : ' + liste_fr([nom_trait(t) for t in TRAITS3[k]]) + '.'
                 for k in range(3)]),
     'Pour une demi-droite, la première lettre est son origine : là où elle commence.'],
    'Pour chaque paire de points, regarde où le trait s\'arrête : aux deux points, à un seul, ou '
    'nulle part.',
)


def specs_trous(vi, k_o, traits, nom):
    vs = {'k': str(k_o[0]), 'o': str(k_o[1])}
    bon = reponses_trous(traits)
    out = [spec(f'{nom} : le programme juste', vi, vs, 'correct', bon)]
    i_demi = next(i for i, t in enumerate(traits) if t[0] == 'demidroite')
    faux = list(bon)
    faux[i_demi] = '=' + nom_trait(inverse(traits[i_demi]))
    out.append(spec(f'Erreur ({nom}) : la demi-droite dans l\'autre sens', vi, vs, 'incorrect', faux))
    i_autre = next(i for i, t in enumerate(traits) if t[0] != 'demidroite')
    faux2 = list(bon)
    faux2[i_autre] = '=' + nom_trait(autre_genre(traits[i_autre]))
    out.append(spec(f'Erreur ({nom}) : une droite et un segment confondus', vi, vs, 'incorrect', faux2))
    return out


SPECS_N2_A = []
for k in range(3):
    SPECS_N2_A += specs_trous(0, (k, k), TRAITS3[k], f'config {k}')

# (b) quatre points, quatre traits (trois côtés et une diagonale)
POS4B = [
    {'A': (1, 2), 'B': (5, 1), 'C': (8, 4), 'D': (3, 7)},
    {'A': (2, 6), 'B': (1, 2), 'C': (6, 1), 'D': (8, 6)},
]
TRAITS4 = [
    [('segment', 'A', 'B'), ('droite', 'B', 'C'), ('demidroite', 'C', 'D'), ('segment', 'A', 'C')],
    [('droite', 'A', 'B'), ('segment', 'B', 'C'), ('demidroite', 'D', 'C'), ('demidroite', 'B', 'D')],
]

N2_B = variation(
    selon('k', [selon('o', [enonce_n2('ABCD', POS4B[o], TRAITS4[k]) for o in range(2)])
                for k in range(2)]),
    [var('k', '0..1'), var('o', '0..1')],
    [],
    ['On regarde chaque trait : s\'arrête-t-il aux deux points (segment), à un seul (demi-droite) '
     'ou à aucun (droite) ?',
     selon('k', ['Le programme : ' + liste_fr([nom_trait(t) for t in TRAITS4[k]]) + '.'
                 for k in range(2)]),
     'Pour une demi-droite, la première lettre est son origine : là où elle commence.'],
    'Pour chaque paire de points, regarde où le trait s\'arrête : aux deux points, à un seul, ou '
    'nulle part.',
)
SPECS_N2_B = []
for k in range(2):
    SPECS_N2_B += specs_trous(1, (k, k), TRAITS4[k], f'quatre points, config {k}')

N2 = modele(
    'Compléter un programme de construction',
    'Compléter, avec des étiquettes, le programme de construction d\'une figure faite de droites, '
    'de segments et de demi-droites ; pièges : la demi-droite dans l\'autre sens, une droite pour '
    'un segment',
    ['CM2', '6'], 2, 90, [N2_A, N2_B], SPECS_N2_A + SPECS_N2_B,
    {'noeud': CONSTRUCTIONS, 'point': 'CM2-096'})


# =============================================================================================
# N3 (F6) — CM2-088 : nommer un polygone par ses sommets ; côté ou diagonale
# =============================================================================================

POLYGONES = ['LMNP', 'ABCDE', 'RSTUV', 'KLMNPQ', 'DEFG', 'EFGHK']
DEPARTS = [2, 3, 1, 4, 1, 2]       # sommet de départ du nom direct
DEPARTS_INV = [1, 2, 4, 2, 3, 0]   # sommet de départ du nom dans l'autre sens


def sommets(p):
    n = len(POLYGONES[p])
    pts = []
    for i in range(n):
        a = math.radians(100 + 360 * i / n + (9 if i % 2 else -7))
        r = 2.6 if i % 2 else 2.9
        pts.append((5 + 1.35 * r * math.cos(a), 3.6 + r * math.sin(a)))
    return pts


def nom_direct(p, d):
    s = POLYGONES[p]
    return ''.join(s[(d + i) % len(s)] for i in range(len(s)))


def nom_inverse(p, d):
    s = POLYGONES[p]
    return ''.join(s[(d - i) % len(s)] for i in range(len(s)))


def echange(nom, i):
    l = list(nom)
    l[i], l[i + 1] = l[i + 1], l[i]
    return ''.join(l)


def est_un_nom(p, nom):
    s = POLYGONES[p]
    n = len(s)
    tours = {nom_direct(p, d) for d in range(n)} | {nom_inverse(p, d) for d in range(n)}
    return nom in tours


def options_n3a(p):
    a = nom_direct(p, DEPARTS[p])
    b = nom_inverse(p, DEPARTS_INV[p])
    c = echange(a, 1)
    d = echange(b, 2)
    assert est_un_nom(p, a) and est_un_nom(p, b), p
    assert not est_un_nom(p, c) and not est_un_nom(p, d), (p, c, d)
    assert len({a, b, c, d}) == 4, p
    return [a, b, c, d]


def figure_polygone(p):
    pts = sommets(p)
    noms = POLYGONES[p]
    c = (5, 3.6)
    lignes = [f'{n} = point({fmt(x)}, {fmt(y)}, etiquette="{etiquette(x - c[0], y - c[1])}")'
              for n, (x, y) in zip(noms, pts)]
    lignes.append('polygone(' + ', '.join(noms) + ', couleur="bleu", epaisseur=2)')
    return '\n'.join(lignes)


def bloc_polygone(v):
    return bloc('figure', 'fenetre: 0 ; 10 ; 0 ; 7.2',
                'description: Un polygone dont les sommets sont nommés. Pour savoir dans quel ordre, '
                'il faut observer la figure.', '---',
                selon(v, [figure_polygone(p) for p in range(len(POLYGONES))]))


N3_A = variation(
    'Coche **tous** les noms possibles de ce polygone.\n\n' + bloc_polygone('p') + '\n\n'
    + '```choix\nplusieurs: oui\n'
    + '\n'.join('- $' + selon('p', [options_n3a(p)[i] for p in range(len(POLYGONES))]) + '$'
                for i in range(4)) + '\n```',
    [var('p', f'0..{len(POLYGONES) - 1}')],
    [case('0;1')],
    ['Pour nommer un polygone, on part d\'un sommet (n\'importe lequel) et on écrit les sommets '
     '**dans l\'ordre où on les rencontre** en faisant le tour de la figure, dans un sens ou dans '
     'l\'autre.',
     'Les noms justes : ' + selon('p', [maths_couleur(options_n3a(p)[0]) + ' et '
                                        + maths_couleur(options_n3a(p)[1]) for p in range(len(POLYGONES))])
     + '.',
     'Dans ' + selon('p', [f'${options_n3a(p)[2]}$ et ${options_n3a(p)[3]}$' for p in range(len(POLYGONES))])
     + ', deux lettres sont échangées : en suivant ces noms, on ne fait pas le tour de la figure.'],
    'Pose ton doigt sur la première lettre du nom, puis suis les côtés : rencontres-tu les lettres '
    'dans l\'ordre du nom ?',
)
SPECS_N3_A = [
    spec('Quadrilatère LMNP : les deux noms justes', 0, {'p': '0'}, 'correct', ['0;1']),
    spec('Erreur : un nom à deux lettres échangées coché', 0, {'p': '0'}, 'incorrect', ['0;1;2']),
    spec('Erreur : un seul nom juste coché', 0, {'p': '0'}, 'unoptimal_form', ['0']),
    spec('Hexagone : les deux noms justes', 0, {'p': '3'}, 'correct', ['0;1']),
    spec('Erreur : les deux leurres', 0, {'p': '3'}, 'incorrect', ['2;3']),
    spec('Pentagone EFGHK : les deux noms justes', 0, {'p': '5'}, 'correct', ['0;1']),
]

# (b) un point, un côté (deux sommets qui se suivent, le dernier et le premier compris), une diagonale


def objet_n3b(p, q):
    s = POLYGONES[p]
    n = len(s)
    i = DEPARTS[p] % n
    if q == 0:
        return 'Le point $' + s[i] + '$ est'
    if q == 1:
        return '$[' + s[i] + s[(i + 1) % n] + ']$ est'
    if q == 2:
        return '$[' + s[0] + s[n - 1] + ']$ est'
    return '$[' + s[i] + s[(i + 2) % n] + ']$ est'


GENRES_N3B = ['un sommet', 'un côté', 'un côté', 'une diagonale']
N3_B = variation(
    selon('q', [selon('p', [objet_n3b(p, q) for p in range(len(POLYGONES))]) for q in range(4)])
    + ' … du polygone $' + selon('p', POLYGONES) + '$.\n\n' + bloc_polygone('p') + '\n\n'
    + choix(['un sommet', 'un côté', 'une diagonale'], melanger=False),
    [var('p', f'0..{len(POLYGONES) - 1}'), var('q', '0..3')],
    [case(selon('q', ['0', '1', '1', '2']))],
    ['Les **sommets** sont les points du polygone. Les **côtés** sont les segments qui forment son '
     'tour : ils relient deux sommets **qui se suivent** (le dernier et le premier compris). Une '
     '**diagonale** relie deux sommets qui ne se suivent pas.',
     selon('q', ['C\'est un point du polygone : ' + texte for texte in [
         couleur('\\text{un sommet}').join(['$', '$']) + '.']] + [
         'Ses deux bouts se suivent dans le tour du polygone : c\'est '
         + couleur('\\text{un côté}').join(['$', '$']) + '.',
         'La dernière lettre du nom et la première se suivent aussi (le tour se referme) : c\'est '
         + couleur('\\text{un côté}').join(['$', '$']) + '.',
         'Ses deux bouts ne se suivent pas : c\'est ' + couleur('\\text{une diagonale}').join(['$', '$'])
         + '.'])],
    'Suis le tour du polygone : les deux lettres sont-elles l\'une juste après l\'autre ?',
)
SPECS_N3_B = [
    spec('Un sommet', 1, {'p': '1', 'q': '0'}, 'correct', ['0']),
    spec('Un côté', 1, {'p': '1', 'q': '1'}, 'correct', ['1']),
    spec('Erreur : un côté pris pour une diagonale', 1, {'p': '1', 'q': '1'}, 'incorrect', ['2']),
    spec('Côté qui referme le tour', 1, {'p': '2', 'q': '2'}, 'correct', ['1']),
    spec('Erreur : le côté du dernier au premier sommet pris pour une diagonale', 1, {'p': '2', 'q': '2'},
         'incorrect', ['2']),
    spec('Une diagonale', 1, {'p': '3', 'q': '3'}, 'correct', ['2']),
    spec('Erreur : une diagonale prise pour un côté', 1, {'p': '3', 'q': '3'}, 'incorrect', ['1']),
]

N3 = modele(
    'Nommer un polygone par ses sommets',
    'Reconnaître les noms possibles d\'un polygone (tour de la figure dans un sens ou dans l\'autre) '
    'et dire si un segment est un côté ou une diagonale ; pièges : deux lettres échangées, le côté '
    'qui relie le dernier et le premier sommet',
    ['CM2', '6'], 1, 60, [N3_A, N3_B], SPECS_N3_A + SPECS_N3_B,
    {'noeud': PROPRIETES, 'point': 'CM2-088'})


# =============================================================================================
# N4 (F7) — CM2-088 : coder une figure d'après l'énoncé (noms et codes à poser)
# =============================================================================================

E3 = 3 * math.sqrt(3)
TRIANGLES = [   # (énoncé, codes, [disposition 0, disposition 1] : A, B, C)
    ('isocèle en $A$', 'AB = AC', [[(5, 6), (2, 1), (8, 1)], [(1.5, 3.5), (8, 6.5), (8, 0.5)]]),
    ('équilatéral', 'AB = AC = BC', [[(5, 1 + E3), (2, 1), (8, 1)], [(2, 3.5), (2 + E3, 0.5), (2 + E3, 6.5)]]),
    ('rectangle en $A$', 'angle droit A', [[(2, 1), (8, 1), (2, 5.5)], [(7, 6), (2, 6), (7, 1.5)]]),
    ('rectangle et isocèle en $A$', 'AB = AC ; angle droit A',
     [[(2, 1), (7.5, 1), (2, 6.5)], [(5, 6), (1, 2), (9, 2)]]),
]
QUADS = [
    ('un carré', 'AB = BC = CD = AD ; angle droit A ; angle droit B ; angle droit C ; angle droit D',
     [[(2, 1), (7, 1), (7, 6), (2, 6)], [(5, 0.5), (8, 3.5), (5, 6.5), (2, 3.5)]]),
    ('un rectangle', 'angle droit A ; angle droit B ; angle droit C ; angle droit D',
     [[(1.5, 1.5), (8.5, 1.5), (8.5, 5.5), (1.5, 5.5)], [(2, 1), (8, 4), (6.7, 6.6), (0.7, 3.6)]]),
    ('un losange', 'AB = BC = CD = AD',
     [[(5, 0.5), (7.5, 3.5), (5, 6.5), (2.5, 3.5)], [(1, 3.5), (5, 5.5), (9, 3.5), (5, 1.5)]]),
]


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def angle_droit(p, a, b):
    return abs((a[0] - p[0]) * (b[0] - p[0]) + (a[1] - p[1]) * (b[1] - p[1])) < 1e-6


def verifier_codes(codes, pts, noms):
    """Chaque fait de l'énoncé est vrai sur le dessin (sinon le script s'arrête)."""
    pos = dict(zip(noms, pts))
    for fait in codes.split(' ; '):
        if fait.startswith('angle droit'):
            s = fait.split()[-1]
            i = noms.index(s)
            n = len(noms)
            assert angle_droit(pos[s], pos[noms[(i - 1) % n]], pos[noms[(i + 1) % n]]), (codes, pts)
        else:
            cotes = [c.strip() for c in fait.split('=')]
            ls = [dist(pos[c[0]], pos[c[1]]) for c in cotes]
            assert max(ls) - min(ls) < 1e-6, (codes, pts, ls)


def figure_codes(pts, noms, codes):
    verifier_codes(codes, pts, noms)
    lignes = ['fenetre: 0 ; 10 ; 0 ; 7', 'outils: noms, codes', 'verifier: codes ' + codes, '---']
    lignes += [f'{n} = point({fmt(x)}, {fmt(y)})' for n, (x, y) in zip(noms, pts)]
    lignes.append('polygone(' + ', '.join(noms) + ')')
    return '\n'.join(lignes)


def reponse_codes(pts, noms, traits, droits, noms_poses=None):
    pos = dict(zip(noms, pts))
    out = [f'nom({n};{fmt(x)};{fmt(y)})' for n, (x, y) in zip(noms_poses or noms, pts)]
    for (a, b, c) in traits:
        out.append(f'trait({fmt(pos[a][0])};{fmt(pos[a][1])};{fmt(pos[b][0])};{fmt(pos[b][1])};{c})')
    for s in droits:
        out.append(f'droit({fmt(pos[s][0])};{fmt(pos[s][1])})')
    return '|'.join(out)


CONSIGNE_CODES = ('Écris le nom de chaque sommet, puis code la figure : ses côtés de même longueur '
                  'et ses angles droits.')

N4_A = variation(
    '$ABC$ est un triangle ' + selon('t', [x[0] for x in TRIANGLES]) + '. ' + CONSIGNE_CODES + '\n\n'
    + '```figure-a-completer\n'
    + selon('t', [selon('o', [figure_codes(TRIANGLES[t][2][o], 'ABC', TRIANGLES[t][1]) for o in range(2)])
                  for t in range(4)])
    + '\n```',
    [var('t', '0..3'), var('o', '0..1')],
    None,
    ['On place d\'abord les noms : chaque fait de l\'énoncé doit être vrai sur le dessin.',
     selon('t', ['Isocèle en $A$ : les côtés $[AB]$ et $[AC]$ ont la même longueur, on les '
                 + couleur('\\text{code de la même façon}').join(['$', '$']) + ' (un petit trait chacun).',
                 'Équilatéral : ses trois côtés ont la même longueur, on les '
                 + couleur('\\text{code tous les trois}').join(['$', '$']) + ' de la même façon.',
                 'Rectangle en $A$ : l\'angle en $A$ est droit, on le code par un '
                 + couleur('\\text{petit carré}').join(['$', '$']) + '.',
                 'Rectangle et isocèle en $A$ : un ' + couleur('\\text{petit carré}').join(['$', '$'])
                 + ' en $A$, et $[AB]$, $[AC]$ codés de la même façon.'])],
    'Lis l\'énoncé mot par mot : quels côtés ont la même longueur ? quel angle est droit ? Place '
    'les noms pour que ce soit vrai sur le dessin.',
)


def specs_triangle(t, o, vi=0):
    pts = TRIANGLES[t][2][o]
    vs = {'t': str(t), 'o': str(o)}
    traits = {0: [('A', 'B', 1), ('A', 'C', 1)], 1: [('A', 'B', 1), ('A', 'C', 1), ('B', 'C', 1)],
              2: [], 3: [('A', 'B', 1), ('A', 'C', 1)]}[t]
    droits = ['A'] if t in (2, 3) else []
    return pts, vs, traits, droits


SPECS_N4_A = []
for t in range(4):
    o = t % 2
    pts, vs, traits, droits = specs_triangle(t, o)
    SPECS_N4_A.append(spec(f'Triangle {TRIANGLES[t][0]} : noms et codes', 0, vs, 'correct',
                           [reponse_codes(pts, 'ABC', traits, droits)]))
pts, vs, traits, droits = specs_triangle(0, 0)
SPECS_N4_A.append(spec('Limite : isocèle, B et C échangés', 0, vs, 'correct',
                       [reponse_codes(pts, 'ABC', traits, droits, noms_poses='ACB')]))
SPECS_N4_A.append(spec('Erreur : isocèle, A posé au mauvais sommet', 0, vs, 'incorrect',
                       [reponse_codes(pts, 'ABC', traits, droits, noms_poses='BAC')]))
SPECS_N4_A.append(spec('Erreur : isocèle, un seul côté codé', 0, vs, 'incorrect',
                       [reponse_codes(pts, 'ABC', traits[:1], droits)]))
pts, vs, traits, droits = specs_triangle(2, 0)
SPECS_N4_A.append(spec('Erreur : rectangle, l\'angle droit oublié', 0, vs, 'incorrect',
                       [reponse_codes(pts, 'ABC', [], [])]))
SPECS_N4_A.append(spec('Erreur : rectangle, angle droit codé en B', 0, vs, 'incorrect',
                       [reponse_codes(pts, 'ABC', [], ['B'])]))

N4_B = variation(
    '$ABCD$ est ' + selon('t', [x[0] for x in QUADS]) + '. ' + CONSIGNE_CODES + '\n\n'
    + '```figure-a-completer\n'
    + selon('t', [selon('o', [figure_codes(QUADS[t][2][o], 'ABCD', QUADS[t][1]) for o in range(2)])
                  for t in range(3)])
    + '\n```',
    [var('t', '0..2'), var('o', '0..1')],
    None,
    ['On nomme les sommets dans l\'ordre, en faisant le tour de la figure.',
     selon('t', ['Un carré a ses quatre côtés de même longueur et ses quatre angles droits : quatre '
                 'côtés ' + couleur('\\text{codés pareil}').join(['$', '$']) + ' et quatre '
                 + couleur('\\text{petits carrés}').join(['$', '$']) + '.',
                 'Un rectangle a ses quatre angles droits : quatre '
                 + couleur('\\text{petits carrés}').join(['$', '$']) + '.',
                 'Un losange a ses quatre côtés de même longueur : quatre côtés '
                 + couleur('\\text{codés pareil}').join(['$', '$']) + ', et aucun angle droit.'])],
    'Que sais-tu des côtés et des angles de cette figure ? Code seulement ce qui est vrai.',
)
SPECS_N4_B = []
Q_TRAITS = [[('A', 'B', 1), ('B', 'C', 1), ('C', 'D', 1), ('D', 'A', 1)], [],
            [('A', 'B', 1), ('B', 'C', 1), ('C', 'D', 1), ('D', 'A', 1)]]
Q_DROITS = [['A', 'B', 'C', 'D'], ['A', 'B', 'C', 'D'], []]
for t in range(3):
    o = (t + 1) % 2
    vs = {'t': str(t), 'o': str(o)}
    pts = QUADS[t][2][o]
    SPECS_N4_B.append(spec(f'{QUADS[t][0]} : noms et codes', 1, vs, 'correct',
                           [reponse_codes(pts, 'ABCD', Q_TRAITS[t], Q_DROITS[t])]))
vs = {'t': '2', 'o': '0'}
pts = QUADS[2][2][0]
SPECS_N4_B.append(spec('Erreur : losange, un angle codé droit', 1, vs, 'incorrect',
                       [reponse_codes(pts, 'ABCD', Q_TRAITS[2], ['A'])]))
SPECS_N4_B.append(spec('Erreur : losange, noms dans le désordre', 1, vs, 'incorrect',
                       [reponse_codes(pts, 'ABCD', Q_TRAITS[2], [], noms_poses='ACBD')]))
vs = {'t': '0', 'o': '0'}
pts = QUADS[0][2][0]
SPECS_N4_B.append(spec('Erreur : carré, côtés codés mais pas les angles droits', 1, vs, 'incorrect',
                       [reponse_codes(pts, 'ABCD', Q_TRAITS[0], [])]))

N4 = modele(
    'Coder une figure d\'après l\'énoncé',
    'Nommer les sommets d\'un triangle ou d\'un quadrilatère tracé et poser ses codes (côtés de même '
    'longueur, angles droits) d\'après l\'énoncé : isocèle, équilatéral, rectangle, carré, losange ; '
    'pièges : un angle droit codé à tort, un côté oublié, le sommet principal mal placé',
    ['CM2', '6'], 2, 120, [N4_A, N4_B], SPECS_N4_A + SPECS_N4_B,
    {'noeud': PROPRIETES, 'point': 'CM2-088'})


ecrire('n1-tracer-droite-segment-demi-droite', N1)
ecrire('n2-completer-un-programme-de-construction', N2)
ecrire('n3-nommer-un-polygone-par-ses-sommets', N3)
ecrire('n4-coder-une-figure', N4)
print('4 modèles écrits dans', DOSSIER)
