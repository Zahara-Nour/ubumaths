"""Ajoute les variations validées à quatre modèles publiés, exportés de prod dans
scripts/questions/idees-6e-geometrie-base-publies/ (chantier idees-6e-geometrie-base).

Phase 0 du 2026-11-29 (validée par David, « je valide », journal
docs/wip/idees-6e-geometrie-base-progress.md) :
- F3, F4 → 7685b599 « Droite, segment, demi-droite » (CM2, 6 ; CM2-088) : la phrase qui décrit le
  tracé ; la figure que décrit une phrase ;
- F5 → 464b1661 « Les symboles ⊥, //, ∈, ∉ » (CM2) : ∈ / ∉ avec un segment, une demi-droite, une
  droite, sur six points alignés puis dans une figure à plusieurs traits ;
- F8 → 5834743b « Les codes : angles et longueurs égaux » (CM2) : lire les codes d'une figure
  composée (le dessin suggère des faits qui ne sont pas codés) ;
- F10 → 82351474 « Construire un rectangle ou un carré de dimensions données » (CM1, CM2) :
  d'après un schéma codé, pas en vraie grandeur.

Les variations s'ajoutent À LA FIN ; seuls `variations` et `testSpecs` changent. Le script repart
du contenu de prod (comptes dans ORIGINE) : le relancer réécrit l'ajout sans le doubler. Les
vérités des écritures ∈ / ∉ sont calculées ici sur les coordonnées (un leurre juste arrête tout).

Usage : python3 docs/wip/questions/idees-6e-geometrie-base-publies.py scripts/questions/idees-6e-geometrie-base-publies
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
ORIGINE = {'7685b599': (3, 20), '464b1661': (3, 12), '5834743b': (3, 11), '82351474': (2, 10)}
ETIQUETTES = ['droite', 'haut-droite', 'haut', 'haut-gauche', 'gauche', 'bas-gauche', 'bas',
              'bas-droite']


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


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


def figure_option(entete, corps):
    lignes = ['```figure', *entete, '---', corps, '```']
    return '\n  '.join(lignes)


def fmt(x):
    x = round(x, 2)
    if x == 0:
        x = 0.0
    return '%g' % x


def etiquette(dx, dy):
    a = math.degrees(math.atan2(dy, dx))
    return ETIQUETTES[int(round(a / 45)) % 8]


def tourner(p, deg):
    t = math.radians(deg)
    return (p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t))


def lire(court):
    with open(os.path.join(DOSSIER, court + '.json'), encoding='utf-8') as f:
        return json.load(f)


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    m = lire(court)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# F3, F4 — 7685b599 (3 variations d'origine : indices 3 et 4 ajoutés)
# =============================================================================================

POS_CD = [((-1.8, -0.6), (1.4, 0.5)), ((1.7, -0.9), (-1.5, 0.7)), ((-1.2, 1.0), (1.9, -0.8))]
TRACES = ['droite(C, D, couleur="bleu", epaisseur=2)', 'segment(C, D, couleur="bleu", epaisseur=2)',
          'demidroite(C, D, couleur="bleu", epaisseur=2)', 'demidroite(D, C, couleur="bleu", epaisseur=2)']
PHRASES = ['la droite qui passe par $C$ et $D$', 'le segment d\'extrémités $C$ et $D$',
           'la demi-droite d\'origine $C$ qui passe par $D$',
           'la demi-droite d\'origine $D$ qui passe par $C$']
NOTATIONS = ['(CD)', '[CD]', '[CD)', '[DC)']


def corps_cd(k, o):
    (cx, cy), (dx, dy) = POS_CD[o]
    return '\n'.join([f'C = point({fmt(cx)}, {fmt(cy)}, etiquette="haut")',
                      f'D = point({fmt(dx)}, {fmt(dy)}, etiquette="haut")', TRACES[k]])


EXPLICATION_CD = ('Une **droite** continue des deux côtés ; un **segment** s\'arrête à ses deux '
                  'extrémités ; une **demi-droite** commence à son **origine** et continue de '
                  'l\'autre côté, sans fin.')

F3 = variation(
    'Quelle phrase décrit ce que l\'on a tracé ?\n\n'
    + bloc('figure', 'fenetre: -4 ; 4 ; -2.4 ; 2.4',
           'description: Un tracé bleu qui passe par deux points C et D.', '---',
           selon('k', [selon('o', [corps_cd(k, o) for o in range(3)]) for k in range(4)]))
    + '\n\n' + choix([p[0].upper() + p[1:] + '.' for p in PHRASES], melanger=False),
    [var('k', '0..3'), var('o', '0..2')],
    [case('{{k}}')],
    [EXPLICATION_CD,
     selon('k', ['Le tracé continue au-delà de $C$ et au-delà de $D$ : c\'est '
                 + couleur('\\text{la droite qui passe par } C \\text{ et } D').join(['$', '$']) + '.',
                 'Le tracé s\'arrête en $C$ et en $D$ : c\'est '
                 + couleur('\\text{le segment d\'extrémités } C \\text{ et } D').join(['$', '$']) + '.',
                 'Le tracé commence en $C$ et continue après $D$ : c\'est '
                 + couleur('\\text{la demi-droite d\'origine } C').join(['$', '$'])
                 + ' qui passe par $D$.',
                 'Le tracé commence en $D$ et continue après $C$ : c\'est '
                 + couleur('\\text{la demi-droite d\'origine } D').join(['$', '$'])
                 + ' qui passe par $C$.'])],
    'Le tracé s\'arrête-t-il en $C$ ? en $D$ ? Là où une demi-droite s\'arrête, c\'est son origine.',
)
SPECS_F3 = [
    spec('Phrase : la droite', 3, {'k': '0', 'o': '1'}, 'correct', ['0']),
    spec('Erreur : la droite décrite comme un segment', 3, {'k': '0', 'o': '1'}, 'incorrect', ['1']),
    spec('Phrase : le segment', 3, {'k': '1', 'o': '0'}, 'correct', ['1']),
    spec('Erreur : le segment décrit comme une droite', 3, {'k': '1', 'o': '0'}, 'incorrect', ['0']),
    spec('Phrase : demi-droite d\'origine C', 3, {'k': '2', 'o': '2'}, 'correct', ['2']),
    spec('Erreur : origine D au lieu de C', 3, {'k': '2', 'o': '2'}, 'incorrect', ['3']),
    spec('Phrase : demi-droite d\'origine D', 3, {'k': '3', 'o': '1'}, 'correct', ['3']),
    spec('Erreur : origine C au lieu de D', 3, {'k': '3', 'o': '1'}, 'incorrect', ['2']),
]

ENTETE_PETITE = ['fenetre: -3.4 ; 3.4 ; -2 ; 2', 'taille: petite',
                 'description: Un tracé qui passe par deux points C et D.']
F4 = variation(
    'Quelle figure représente ' + selon('k', PHRASES) + ' ?\n\n````choix\n'
    + '\n'.join('- ' + figure_option(ENTETE_PETITE, selon('o', [corps_cd(j, o) for o in range(3)]))
                for j in range(4))
    + '\n````',
    [var('k', '0..3'), var('o', '0..2')],
    [case('{{k}}')],
    [EXPLICATION_CD,
     selon('k', ['La droite déborde ' + couleur('\\text{au-delà de } C \\text{ et de } D').join(['$', '$'])
                 + ' : c\'est la figure où le trait ne s\'arrête nulle part.',
                 'Le segment ' + couleur('\\text{s\'arrête en } C \\text{ et en } D').join(['$', '$']) + '.',
                 'La demi-droite ' + couleur('\\text{commence en } C').join(['$', '$'])
                 + ' et continue après $D$, jamais derrière $C$.',
                 'La demi-droite ' + couleur('\\text{commence en } D').join(['$', '$'])
                 + ' et continue après $C$, jamais derrière $D$.'])],
    'Dans chaque figure, regarde où le trait s\'arrête : en $C$, en $D$, aux deux, ou nulle part.',
)
SPECS_F4 = [
    spec('La droite', 4, {'k': '0', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : le segment pour la droite', 4, {'k': '0', 'o': '0'}, 'incorrect', ['1']),
    spec('Le segment', 4, {'k': '1', 'o': '2'}, 'correct', ['1']),
    spec('La demi-droite d\'origine C', 4, {'k': '2', 'o': '1'}, 'correct', ['2']),
    spec('Erreur : la demi-droite dans l\'autre sens', 4, {'k': '2', 'o': '1'}, 'incorrect', ['3']),
    spec('Erreur : la droite pour la demi-droite', 4, {'k': '2', 'o': '1'}, 'incorrect', ['0']),
    spec('La demi-droite d\'origine D', 4, {'k': '3', 'o': '0'}, 'correct', ['3']),
]
ajouter('7685b599', [F3, F4], SPECS_F3 + SPECS_F4)


# =============================================================================================
# F5 — 464b1661 (3 variations d'origine : indices 3 et 4 ajoutés)
# =============================================================================================

def sur_droite(x, p, q):
    return abs((q[0] - p[0]) * (x[1] - p[1]) - (q[1] - p[1]) * (x[0] - p[0])) < 1e-6


def parametre(x, p, q):
    d = (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2
    return ((x[0] - p[0]) * (q[0] - p[0]) + (x[1] - p[1]) * (q[1] - p[1])) / d


def appartient(x, genre, p, q):
    if not sur_droite(x, p, q):
        return False
    t = parametre(x, p, q)
    if genre == 'droite':
        return True
    if genre == 'segment':
        return -1e-9 <= t <= 1 + 1e-9
    return t >= -1e-9          # demi-droite d'origine p


def ecriture(x, genre, p, q, symbole):
    n = {'droite': f'({p}{q})', 'segment': f'[{p}{q}]', 'demidroite': f'[{p}{q})'}[genre]
    s = '\\in' if symbole else '\\notin'
    return f'${x} {s} {n}$'


def options_et_reponse(pos, gabarits):
    """gabarits : (x, genre, p, q, symbole) ; renvoie les écritures et les rangs des vraies."""
    opts, vraies = [], []
    for i, (x, g, p, q, sym) in enumerate(gabarits):
        vrai = appartient(pos[x], g, pos[p], pos[q]) == sym
        opts.append(ecriture(x, g, p, q, sym))
        if vrai:
            vraies.append(str(i))
    assert 2 <= len(vraies) <= len(gabarits) - 2, (gabarits, vraies)
    return opts, ';'.join(vraies)


# (4) six points alignés, dans un ordre tiré, et deux points G, H hors de la droite
ORDRES = ['ADBECF', 'CAFDBE', 'BEADFC', 'DCAEBF']
PENTES = [8, -12, 15, -5]


def positions_f5a(o):
    ordre, pente = ORDRES[o], PENTES[o]
    pos = {x: tourner((-3.4 + 1.36 * k, 0), pente) for k, x in enumerate(ordre)}
    pos['G'] = tourner((-1.0, 1.3), pente)
    pos['H'] = tourner((1.8, -1.3), pente)
    return pos


def gabarits_f5a(o):
    r = ORDRES[o]   # r[k] : le k-ième point sur la droite
    return [
        (r[2], 'segment', r[1], r[4], True),        # entre : vrai
        (r[5], 'segment', r[1], r[4], True),        # au-delà de [..] : faux
        (r[0], 'demidroite', r[2], r[4], False),    # derrière l'origine : vrai (∉)
        (r[5], 'demidroite', r[4], r[2], True),     # demi-droite dans l'autre sens : faux
        (r[0], 'droite', r[3], r[4], True),         # sur la droite : vrai
        ('G', 'droite', r[0], r[5], True),          # hors de la droite : faux
    ]


def figure_f5a(o):
    pos = positions_f5a(o)
    ordre = ORDRES[o]
    lignes = []
    for x in ordre:
        lignes.append(f'{x} = point({fmt(pos[x][0])}, {fmt(pos[x][1])}, etiquette="haut")')
    for x, e in (('G', 'haut'), ('H', 'bas')):
        lignes.append(f'{x} = point({fmt(pos[x][0])}, {fmt(pos[x][1])}, etiquette="{e}")')
    lignes.append(f'droite({ordre[0]}, {ordre[5]}, couleur="bleu", epaisseur=2)')
    return '\n'.join(lignes)


OPTS_F5A = [options_et_reponse(positions_f5a(o), gabarits_f5a(o)) for o in range(4)]
F5_A = variation(
    'Coche **toutes** les écritures vraies.\n\n'
    + bloc('figure', 'fenetre: -4.6 ; 4.6 ; -2.6 ; 2.6',
           'description: Six points posés sur une droite et deux points hors de la droite. Pour '
           'savoir dans quel ordre, il faut observer la figure.', '---',
           selon('o', [figure_f5a(o) for o in range(4)]))
    + '\n\n```choix\nplusieurs: oui\nmelanger: non\n'
    + '\n'.join('- ' + selon('o', [OPTS_F5A[o][0][i] for o in range(4)]) for i in range(6)) + '\n```',
    [var('o', '0..3')],
    [case(selon('o', [OPTS_F5A[o][1] for o in range(4)]))],
    ['$\\in$ se lit « appartient à » : le point est sur la figure. $\\notin$ : il n\'y est pas.',
     'Le segment $[XY]$ ne contient que les points **entre** $X$ et $Y$ (et $X$, $Y$). La '
     'demi-droite $[XY)$ part de $X$ et va du côté de $Y$ : un point **derrière** $X$ n\'y est '
     'pas. La droite $(XY)$ contient tous les points alignés avec $X$ et $Y$.',
     'Les écritures vraies : '
     + selon('o', [', '.join(OPTS_F5A[o][0][int(i)] for i in OPTS_F5A[o][1].split(';')) for o in range(4)])
     + '.'],
    'Pour chaque écriture, repère les deux lettres entre les signes, puis regarde où se trouve le '
    'point : entre elles, au-delà, ou derrière l\'origine ?',
)
SPECS_F5_A = []
for o in range(4):
    bon = OPTS_F5A[o][1]
    SPECS_F5_A.append(spec(f'Ordre {ORDRES[o]} : les écritures vraies', 3, {'o': str(o)}, 'correct', [bon]))
SPECS_F5_A.append(spec('Erreur : le point au-delà pris dans le segment', 3, {'o': '0'}, 'incorrect',
                       [';'.join(sorted(set(OPTS_F5A[0][1].split(';')) | {'1'}))]))
SPECS_F5_A.append(spec('Erreur : la demi-droite lue dans l\'autre sens', 3, {'o': '1'}, 'incorrect',
                       [';'.join(sorted(set(OPTS_F5A[1][1].split(';')) | {'3'}))]))
SPECS_F5_A.append(spec('Partiel : l\'écriture ∉ du point derrière l\'origine oubliée', 3, {'o': '2'},
                       'unoptimal_form', [';'.join(sorted(set(OPTS_F5A[2][1].split(';')) - {'2'}))]))
SPECS_F5_A.append(spec('Erreur : un point hors de la droite pris sur la droite', 3, {'o': '3'}, 'incorrect',
                       [';'.join(sorted(set(OPTS_F5A[3][1].split(';')) | {'5'}))]))

# (5) triangle ABC, E sur [AC], demi-droite [BE) qui passe ensuite par F, demi-droite [CB) qui
# passe ensuite par G
TRI = [[(1.2, 1.0), (8.8, 1.6), (6.2, 6.6)], [(8.8, 1.2), (1.4, 2.2), (4.2, 6.8)]]


def positions_f5b(o):
    a, b, c = TRI[o]
    e = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
    f = (b[0] + 1.45 * (e[0] - b[0]), b[1] + 1.45 * (e[1] - b[1]))
    g = (c[0] + 1.3 * (b[0] - c[0]), c[1] + 1.3 * (b[1] - c[1]))
    return {'A': a, 'B': b, 'C': c, 'E': e, 'F': f, 'G': g}


GABARITS_F5B = [
    [('E', 'segment', 'A', 'C', True), ('F', 'segment', 'B', 'E', True), ('F', 'demidroite', 'B', 'E', True),
     ('E', 'demidroite', 'F', 'B', True), ('G', 'segment', 'B', 'C', True), ('A', 'droite', 'B', 'E', False)],
    [('F', 'demidroite', 'E', 'B', True), ('G', 'demidroite', 'C', 'B', True), ('E', 'segment', 'B', 'F', True),
     ('G', 'segment', 'B', 'C', False), ('C', 'demidroite', 'G', 'B', True), ('A', 'segment', 'E', 'C', True)],
]


def figure_f5b(o):
    pos = positions_f5b(o)
    cx = sum(p[0] for p in TRI[o]) / 3
    cy = sum(p[1] for p in TRI[o]) / 3
    lignes = [f'{n} = point({fmt(x)}, {fmt(y)}, etiquette="{etiquette(x - cx, y - cy)}")'
              for n, (x, y) in pos.items()]
    lignes += ['polygone(A, B, C, couleur="bleu", epaisseur=2)',
               'demidroite(B, E, couleur="rouge", epaisseur=2)',
               'demidroite(C, B, couleur="vert", epaisseur=2)']
    return '\n'.join(lignes)


OPTS_F5B = [[options_et_reponse(positions_f5b(o), GABARITS_F5B[p]) for o in range(2)] for p in range(2)]
for p in range(2):
    assert OPTS_F5B[p][0][1] == OPTS_F5B[p][1][1], p   # mêmes vérités dans les deux dispositions
F5_B = variation(
    'Coche **toutes** les écritures vraies.\n\n'
    + bloc('figure', 'fenetre: -0.5 ; 10.5 ; -0.8 ; 8.4',
           'description: Un triangle ABC, un point E sur un côté, deux demi-droites qui passent par '
           'les points F et G. Pour savoir lesquels, il faut observer la figure.', '---',
           selon('o', [figure_f5b(o) for o in range(2)]))
    + '\n\n```choix\nplusieurs: oui\nmelanger: non\n'
    + '\n'.join('- ' + selon('p', [OPTS_F5B[p][0][0][i] for p in range(2)]) for i in range(6)) + '\n```',
    [var('p', '0..1'), var('o', '0..1')],
    [case(selon('p', [OPTS_F5B[p][0][1] for p in range(2)]))],
    ['$\\in$ se lit « appartient à », $\\notin$ « n\'appartient pas à ». Pour $[XY)$, $X$ est '
     'l\'origine : la demi-droite va de $X$ vers $Y$ et au-delà.',
     'La demi-droite rouge est $[BE)$ : elle part de $B$, passe par $E$ puis par $F$. La verte est '
     '$[CB)$ : elle part de $C$, passe par $B$ puis par $G$.',
     'Les écritures vraies : '
     + selon('p', [', '.join(OPTS_F5B[p][0][0][int(i)] for i in OPTS_F5B[p][0][1].split(';'))
                   for p in range(2)]) + '.'],
    'Repère chaque trait sur la figure : où commence-t-il, où s\'arrête-t-il ? Puis cherche le point.',
)
SPECS_F5_B = []
for p in range(2):
    for o in range(2):
        SPECS_F5_B.append(spec(f'Figure {o}, écritures {p} : les vraies', 4, {'p': str(p), 'o': str(o)},
                               'correct', [OPTS_F5B[p][o][1]]))
SPECS_F5_B.append(spec('Erreur : F pris sur le segment [BE]', 4, {'p': '0', 'o': '0'}, 'incorrect',
                       [';'.join(sorted(set(OPTS_F5B[0][0][1].split(';')) | {'1'}))]))
SPECS_F5_B.append(spec('Erreur : [EB) lu comme [BE)', 4, {'p': '1', 'o': '1'}, 'incorrect',
                       [';'.join(sorted(set(OPTS_F5B[1][1][1].split(';')) | {'0'}))]))
ajouter('464b1661', [F5_A, F5_B], SPECS_F5_A + SPECS_F5_B)


# =============================================================================================
# F8 — 5834743b (3 variations d'origine : indice 3 ajouté)
# =============================================================================================
# [AB] et son point I ; ABC rectangle en B (codé) ; ACD isocèle en C (CA = CD codés, deux traits).
# p = 0 : I codé milieu de [AB] ; p = 1 : I au milieu sur le dessin, mais rien ne le code.
# AB et BC proches sur le dessin sans être codés (leurre « isocèle en B »).

def points_f8(o):
    a, b, c = (1.5, 1.2), (6.5, 1.2), (6.5, 5.0)
    ca = math.hypot(c[0] - a[0], c[1] - a[1])
    dx = -6.0
    d = (c[0] + dx, c[1] + math.sqrt(ca ** 2 - dx ** 2))
    i = ((a[0] + b[0]) / 2, a[1])
    pts = {'A': a, 'B': b, 'C': c, 'D': d, 'I': i}
    if o == 1:
        pts = {n: (10 - x, y) for n, (x, y) in pts.items()}
    assert abs(math.hypot(pts['C'][0] - pts['D'][0], pts['C'][1] - pts['D'][1]) - ca) < 1e-6
    return pts


def figure_f8(p, o):
    pts = points_f8(o)
    cx = sum(x for x, _ in pts.values()) / 5
    cy = sum(y for _, y in pts.values()) / 5
    lignes = [f'{n} = point({fmt(x)}, {fmt(y)}, etiquette="{etiquette(x - cx, y - cy)}")'
              for n, (x, y) in pts.items()]
    lignes += ['polygone(A, B, C, couleur="bleu", epaisseur=2)',
               'polygone(A, C, D, couleur="bleu", epaisseur=2)',
               'angle(A, B, C, marque="carre", couleur="noir")',
               'marque_segment(C, A, traits=2)', 'marque_segment(C, D, traits=2)']
    if p == 0:
        lignes += ['marque_segment(A, I)', 'marque_segment(I, B)']
    return '\n'.join(lignes)


PHRASES_F8 = ['$I$ est le milieu de $[AB]$.', 'Le triangle $ABC$ est rectangle en $B$.',
              'Le triangle $ACD$ est isocèle en $C$.', 'Le triangle $ACD$ est isocèle en $D$.',
              'Le triangle $ABC$ est isocèle en $B$.', '$I$ est le milieu de $[AC]$.']
REPONSE_F8 = ['0;1;2', '1;2']
F8 = variation(
    'La figure n\'est pas en vraie grandeur. Coche **toutes** les phrases que disent ses codes.\n\n'
    + bloc('figure', 'fenetre: -0.3 ; 10.3 ; 0 ; 7.6',
           'description: Deux triangles ABC et ACD accolés le long de [AC], un point I sur [AB], '
           'avec des codes.', '---',
           selon('p', [selon('o', [figure_f8(p, o) for o in range(2)]) for p in range(2)]))
    + '\n\n' + choix(PHRASES_F8, plusieurs=True, melanger=False),
    [var('p', '0..1'), var('o', '0..1')],
    [case(selon('p', REPONSE_F8))],
    ['On ne croit pas le dessin : on lit seulement les codes. Petit carré : angle droit ; mêmes '
     'traits : même longueur.',
     'Petit carré en $B$ : $ABC$ est ' + couleur('\\text{rectangle en } B').join(['$', '$'])
     + '. Deux traits sur $[CA]$ et sur $[CD]$ : $ACD$ est '
     + couleur('\\text{isocèle en } C').join(['$', '$']) + '.',
     selon('p', ['Un trait sur $[AI]$ et sur $[IB]$ : $I$ est '
                 + couleur('\\text{le milieu de } [AB]').join(['$', '$']) + '.',
                 '$I$ semble au milieu de $[AB]$, mais ' + couleur('\\text{aucun code}').join(['$', '$'])
                 + ' ne le dit : on ne peut pas l\'affirmer.'])
     + ' Rien ne code $AB = BC$ : on ne sait pas si $ABC$ est isocèle.'],
    'Pour chaque phrase, cherche le code qui la dit sur la figure. Pas de code, pas de phrase.',
)
SPECS_F8 = [
    spec('I codé : milieu, rectangle, isocèle en C', 3, {'p': '0', 'o': '0'}, 'correct', ['0;1;2']),
    spec('I codé, figure retournée', 3, {'p': '0', 'o': '1'}, 'correct', ['0;1;2']),
    spec('Erreur : isocèle en D au lieu de C', 3, {'p': '0', 'o': '0'}, 'incorrect', ['0;1;3']),
    spec('I non codé : rectangle, isocèle en C', 3, {'p': '1', 'o': '0'}, 'correct', ['1;2']),
    spec('Erreur : croire le dessin (I milieu sans code)', 3, {'p': '1', 'o': '1'}, 'incorrect', ['0;1;2']),
    spec('Erreur : ABC isocèle en B (non codé)', 3, {'p': '1', 'o': '0'}, 'incorrect', ['1;2;4']),
]
ajouter('5834743b', [F8], SPECS_F8)


# =============================================================================================
# F10 — 82351474 (2 variations d'origine : indice 2 ajouté)
# =============================================================================================

def schema(t):
    if t == 0:
        lignes = ['A = point(0.4, 0.5, etiquette="bas-gauche")', 'B = point(6.3, 0.7, etiquette="bas-droite")',
                  'C = point(6.1, 3.2, etiquette="haut-droite")', 'D = point(0.5, 3.0, etiquette="haut-gauche")',
                  'polygone(A, B, C, D, couleur="bleu", epaisseur=2)',
                  'angle(D, A, B, marque="carre", couleur="noir")', 'angle(A, B, C, marque="carre", couleur="noir")',
                  'angle(B, C, D, marque="carre", couleur="noir")', 'angle(C, D, A, marque="carre", couleur="noir")',
                  'texte(3.35, 0.1, "{{l}} cm")', 'texte(7.1, 1.95, "{{h}} cm")']
    else:
        lignes = ['A = point(1.2, 0.4, etiquette="bas-gauche")', 'B = point(4.6, 0.6, etiquette="bas-droite")',
                  'C = point(4.5, 3.8, etiquette="haut-droite")', 'D = point(1.1, 3.6, etiquette="haut-gauche")',
                  'polygone(A, B, C, D, couleur="bleu", epaisseur=2)',
                  'marque_segment(A, B)', 'marque_segment(B, C)', 'marque_segment(C, D)', 'marque_segment(D, A)',
                  'angle(D, A, B, marque="carre", couleur="noir")', 'angle(A, B, C, marque="carre", couleur="noir")',
                  'angle(B, C, D, marque="carre", couleur="noir")', 'angle(C, D, A, marque="carre", couleur="noir")',
                  'texte(2.9, -0.1, "{{c}} cm")']
    return bloc('figure', 'fenetre: -0.4 ; 8 ; -0.6 ; 4.2', 'taille: petite',
                'description: Un schéma codé, qui n\'est pas en vraie grandeur.', '---', *lignes)


A_CONSTRUIRE = ('```figure-a-completer\nfenetre: 0 ; 12 ; 0 ; 9\n'
                + 'verifier: ' + selon('t', ['rectangle A ; B ; C ; D : BC = {{h}} cm', 'carre A ; B ; C ; D'])
                + '\n---\nA = point(2, 1, etiquette="bas")\n'
                + 'B = point(' + selon('t', ['{{eval:2+l}}', '{{eval:2+c}}']) + ', 1, etiquette="bas")\n'
                + 's = segment(A, B)\n```')


F10 = variation(
    'Voici le schéma ' + selon('t', ['du rectangle $ABCD$', 'du carré $ABCD$'])
    + '. Il n\'est pas en vraie grandeur : lis ses codes et ses longueurs.\n\n'
    + selon('t', [schema(0), schema(1)]) + '\n\n'
    + 'Le côté $[AB]$ est tracé. Construis ' + selon('t', ['le rectangle', 'le carré'])
    + ' $ABCD$ en vraie grandeur : les angles droits avec l\'équerre, les longueurs sur la règle '
    'graduée.\n\n' + A_CONSTRUIRE,
    [var('t', '0..1'), var('l', '6..9'), var('h', '2..5'), var('c', '4..7')],
    None,
    [selon('t', ['Le schéma dit : quatre angles droits (petits carrés), $AB = {{l}}\\,\\text{cm}$ et '
                 '$BC = {{h}}\\,\\text{cm}$. Ce sont les mesures à prendre, pas celles du dessin.',
                 'Le schéma dit : quatre côtés de même longueur (mêmes traits), quatre angles droits, '
                 'et $AB = {{c}}\\,\\text{cm}$ : tous les côtés mesurent ${{c}}\\,\\text{cm}$.']),
     '**En $B$** : l\'équerre le long de $[AB]$, l\'angle droit en $B$ ; on trace la perpendiculaire. '
     'La règle posée avec son $0$ sur $B$ : ' + couleur('C').join(['$', '$']) + ' est à '
     + selon('t', ['${{h}}\\,\\text{cm}$', '${{c}}\\,\\text{cm}$']) + '.',
     '**En $A$** : de même, ' + couleur('D').join(['$', '$'])
     + ' sur la perpendiculaire en $A$, à la même distance. On trace $[BC]$, $[AD]$ et $[CD]$.'],
    'Lis sur le schéma la longueur de $[BC]$ : ' + selon('t', ['elle est écrite à côté du côté.',
                                                              'les traits disent qu\'il mesure comme $[AB]$.']),
)
REP_RECT = ('droite(9;1;9;8)|regle(9;1;9;2;1)|segment(9;1;9;4)|droite(2;1;2;8)|regle(2;1;2;2;1)|'
            'segment(2;1;2;4)|segment(9;4;2;4)')
REP_CARRE = ('droite(8;1;8;7)|regle(8;1;8;2;1)|segment(8;1;8;7)|droite(2;1;2;7)|regle(2;1;2;2;1)|'
             'segment(2;1;2;7)|segment(8;7;2;7)')
V_RECT = {'t': '0', 'l': '7', 'h': '3', 'c': '5'}
V_CARRE = {'t': '1', 'l': '7', 'h': '3', 'c': '6'}
SPECS_F10 = [
    spec('Rectangle 7 × 3 d\'après le schéma', 2, V_RECT, 'correct', [REP_RECT]),
    spec('Erreur : BC pris égal à AB (7 cm)', 2, V_RECT, 'incorrect',
         ['droite(9;1;9;8)|regle(9;1;9;2;1)|segment(9;1;9;8)|droite(2;1;2;8)|regle(2;1;2;2;1)|'
          'segment(2;1;2;8)|segment(9;8;2;8)']),
    spec('Erreur : BC = 3,5 cm au lieu de 3 cm', 2, V_RECT, 'incorrect',
         ['droite(9;1;9;8)|regle(9;1;9;2;1)|segment(9;1;9;4.5)|droite(2;1;2;8)|regle(2;1;2;2;1)|'
          'segment(2;1;2;4.5)|segment(9;4.5;2;4.5)']),
    spec('Carré de 6 cm d\'après le schéma', 2, V_CARRE, 'correct', [REP_CARRE]),
    spec('Erreur : le carré construit comme un rectangle (côtés de 5 cm)', 2, V_CARRE, 'incorrect',
         ['droite(8;1;8;7)|regle(8;1;8;2;1)|segment(8;1;8;6)|droite(2;1;2;7)|regle(2;1;2;2;1)|'
          'segment(2;1;2;6)|segment(8;6;2;6)']),
]
ajouter('82351474', [F10], SPECS_F10)

print('Variations ajoutées : 7685b599 +2, 464b1661 +2, 5834743b +1, 82351474 +1')
