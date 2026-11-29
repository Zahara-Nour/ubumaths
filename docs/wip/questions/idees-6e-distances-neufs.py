"""Modèles neufs de la rubrique « Distances » de 6e (chantier idees-6e-distances).

Phase 0 du 2026-11-29 (« je te suis », journal docs/wip/idees-6e-distances-progress.md) :
- N1 « Choisir la figure bien codée » (CM2-088, nœud Figures planes > propriétés, CM2 et 6e) :
  choix entre quatre figures, une seule nommée et codée comme le dit l'énoncé ;
- N2 « Droite, segment, demi-droite » (CM2-088, même nœud) : notation d'un tracé, points de la
  droite hors du segment, intersection d'une droite et d'une demi-droite ;
- N3 « Reconnaître deux figures symétriques » (6-180, notion Symétrie axiale, 6e) : choix entre
  quatre figures, ou une phrase qui dit pourquoi elles ne sont pas symétriques.

Une case choix ne porte pas d'erreurs prévues (questions.md § 4) : les erreurs typiques sont dans
les specs (refusées) et dans le corrigé.

Toutes les coordonnées sont calculées ici (rotations, réflexions, translations, agrandissements) :
le tirage choisit seulement une variante écrite d'avance (`selon`), le hasard ne recalcule rien.
Les leurres sont vérifiés à l'écriture (`verifier_n3`, `verifier_n2c`) : un script qui écrirait un
leurre juste s'arrête.

Usage : python3 docs/wip/questions/idees-6e-distances-neufs.py scripts/questions/idees-6e-distances-neufs
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
PROPRIETES = 'Géométrie > Figures planes > propriétés'
SYMETRIE = 'Géométrie > Symétrie axiale'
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


def texte_couleur(contenu):
    return '$' + couleur('\\text{' + contenu + '}') + '$'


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


def choix_de_figures(figures, melanger=True):
    """Case choix dont chaque choix est un bloc ```figure (clôture ```` du choix)."""
    tete = '' if melanger else 'melanger: non\n'
    return '````choix\n' + tete + '\n'.join('- ' + f for f in figures) + '\n````'


def figure_option(entete, corps):
    """Bloc ```figure écrit dans un choix : chaque ligne en retrait de 2 espaces."""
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


def centrer(pts):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(p[0] - cx, p[1] - cy) for p in pts]


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# Polygone nommé et codé (N1)
# =============================================================================================
# Les sommets sont donnés dans l'ordre du dessin (sens direct) ; `noms[i]` est le nom du sommet i
# (un nom hors de l'ordre du tour fait un leurre « mal nommé »). Les codes se donnent par
# position : ('s', i, j, traits) pour un segment codé, ('c', i) pour un angle droit en i.

def polygone_code(forme, noms, codes, rot):
    pts = [tourner(p, rot) for p in centrer(forme)]
    n = len(pts)
    lignes = []
    for i, (x, y) in enumerate(pts):
        lignes.append(f'{noms[i]} = point({fmt(x)}, {fmt(y)}, etiquette="{etiquette(x, y)}")')
    lignes.append('polygone(' + ', '.join(noms) + ', couleur="bleu", epaisseur=2)')
    for code in codes:
        if code[0] == 's':
            _, i, j, traits = code
            suite = '' if traits == 1 else f', traits={traits}'
            lignes.append(f'marque_segment({noms[i]}, {noms[j]}{suite})')
        else:
            i = code[1]
            lignes.append(f'angle({noms[(i - 1) % n]}, {noms[i]}, {noms[(i + 1) % n]}, '
                          'marque="carre", couleur="noir")')
    return lignes


def s(i, j, traits=1):
    return ('s', i, j, traits)


def c(i):
    return ('c', i)


# =============================================================================================
# N1 — CM2-088 : choisir la figure bien nommée et bien codée
# =============================================================================================

ISO = [(0, 2.7), (-1.5, -1.3), (1.5, -1.3)]
EQUI = [(0, 2.08), (-1.8, -1.04), (1.8, -1.04)]
RECT = [(0, 0), (3.8, 0), (0, 2.3)]
RECT_ISO = [(0, 0), (3.1, 0), (0, 3.1)]
ABC, BCA, CAB = ['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'A', 'B']
ROT_TRI = [8, 100, 196, 282]

# Pour chaque nature : 4 figures (forme, noms, codes), la 1re juste.
TRIANGLES = [
    # isocèle en A
    [(ISO, ABC, [s(0, 1), s(0, 2)]),
     (ISO, ABC, [s(0, 1), s(1, 2)]),          # traits sur [AB] et [BC] : isocèle en B
     (ISO, BCA, [s(0, 1), s(0, 2)]),          # sommet principal nommé B
     (ISO, ABC, [s(0, 1), s(0, 2, 2)])],      # un trait et deux traits : rien d'égal
    # équilatéral
    [(EQUI, ABC, [s(0, 1), s(1, 2), s(2, 0)]),
     (ISO, ABC, [s(0, 1), s(0, 2)]),          # seulement isocèle
     (EQUI, ABC, []),                         # aucun code
     (EQUI, ABC, [s(0, 1), s(1, 2), s(2, 0, 2)])],
    # rectangle en A
    [(RECT, ABC, [c(0)]),
     (RECT, BCA, [c(0)]),                     # rectangle en B
     (RECT, ABC, []),                         # angle droit non codé
     (RECT, CAB, [c(0)])],                    # rectangle en C
    # rectangle isocèle en A
    [(RECT_ISO, ABC, [c(0), s(0, 1), s(0, 2)]),
     (RECT_ISO, ABC, [c(0)]),                 # seulement rectangle
     (RECT_ISO, ABC, [s(0, 1), s(0, 2)]),     # seulement isocèle
     (RECT_ISO, BCA, [c(0), s(0, 1), s(0, 2)])],  # rectangle isocèle en B
]
NATURES_TRI = ['isocèle en $A$', 'équilatéral', 'rectangle en $A$', 'rectangle isocèle en $A$']
ENTETE_TRI = ['fenetre: -3.4 ; 3.4 ; -3.2 ; 3.2', 'taille: petite',
              'description: Un triangle ABC avec des codes.']


def figures_n1(table, rots, entete):
    """Pour chaque choix i : figure selon la nature t puis l'orientation o."""
    options = []
    for i in range(4):
        par_nature = []
        for t in range(len(table)):
            forme, noms, codes = table[t][i]
            par_o = ['\n  '.join(polygone_code(forme, noms, codes, rots[(o + i) % 4]))
                     for o in range(4)]
            par_nature.append(selon('o', par_o))
        options.append(figure_option(entete, selon('t', par_nature)))
    return options


N1_A = variation(
    '$ABC$ est un triangle ' + selon('t', NATURES_TRI) + '. Quelle figure le représente, '
    'bien nommée et bien codée ?\n\n' + choix_de_figures(figures_n1(TRIANGLES, ROT_TRI, ENTETE_TRI)),
    [var('t', '0..3'), var('o', '0..3')],
    [case('0')],
    ['On lit les **codes**, pas le dessin à l\'œil : les petits traits marquent les côtés de même '
     'longueur (même nombre de traits), le petit carré marque l\'angle droit.',
     selon('t', [
         'Isocèle en $A$ : les deux côtés qui partent de $A$, $[AB]$ et $[AC]$, portent '
         + texte_couleur('le même code') + '.',
         'Équilatéral : ' + texte_couleur('les trois côtés') + ' portent le même code.',
         'Rectangle en $A$ : ' + texte_couleur('le petit carré est en A') + '.',
         'Rectangle isocèle en $A$ : ' + texte_couleur('le petit carré en A')
         + ' **et** le même code sur $[AB]$ et $[AC]$.']),
     selon('t', [
         'Les autres figures ne conviennent pas : des traits sur $[AB]$ et $[BC]$ disent '
         '« isocèle en $B$ » ; un triangle dont le sommet principal s\'appelle $B$ aussi ; un trait '
         'et deux traits disent que les côtés ne sont pas codés égaux.',
         'Les autres figures ne conviennent pas : deux côtés codés seulement, c\'est isocèle ; sans '
         'code, on ne sait rien des longueurs ; un côté à deux traits n\'est pas égal aux autres.',
         'Les autres figures ne conviennent pas : un petit carré en $B$ ou en $C$ dit « rectangle '
         'en $B$ » ou « en $C$ » ; sans petit carré, l\'angle droit n\'est pas codé.',
         'Les autres figures ne conviennent pas : le carré seul dit « rectangle », les traits seuls '
         'disent « isocèle » ; un petit carré en $B$ dit « rectangle isocèle en $B$ ».'])],
    'Pour chaque figure, demande-toi ce que disent ses codes (petits traits, petit carré) et en '
    'quel sommet : est-ce exactement ce que dit l\'énoncé ?',
)
SPECS_N1_A = [
    spec('Isocèle en A : la figure codée [AB] et [AC]', 0, {'t': '0', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : traits sur [AB] et [BC]', 0, {'t': '0', 'o': '0'}, 'incorrect', ['1']),
    spec('Erreur : sommet principal nommé B', 0, {'t': '0', 'o': '2'}, 'incorrect', ['2']),
    spec('Équilatéral : trois côtés codés', 0, {'t': '1', 'o': '1'}, 'correct', ['0']),
    spec('Erreur : équilatéral pris à l\'œil, sans codes', 0, {'t': '1', 'o': '1'}, 'incorrect', ['2']),
    spec('Rectangle en A : carré en A', 0, {'t': '2', 'o': '3'}, 'correct', ['0']),
    spec('Erreur : angle droit codé en B', 0, {'t': '2', 'o': '3'}, 'incorrect', ['1']),
    spec('Rectangle isocèle en A', 0, {'t': '3', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : seulement l\'angle droit codé', 0, {'t': '3', 'o': '0'}, 'incorrect', ['1']),
]

# (b) quadrilatères : carré, rectangle, losange (sommets dans le sens direct)
CARRE = [(-1.7, -1.7), (1.7, -1.7), (1.7, 1.7), (-1.7, 1.7)]
RECTANGLE = [(-2.2, -1.3), (2.2, -1.3), (2.2, 1.3), (-2.2, 1.3)]
LOSANGE = [(-2.3, 0), (0, -1.4), (2.3, 0), (0, 1.4)]
ABCD, ACBD, ABDC, ADCB = ['A', 'B', 'C', 'D'], ['A', 'C', 'B', 'D'], ['A', 'B', 'D', 'C'], ['A', 'D', 'C', 'B']
QUATRE_ANGLES = [c(0), c(1), c(2), c(3)]
QUATRE_COTES = [s(0, 1), s(1, 2), s(2, 3), s(3, 0)]
OPPOSES = [s(0, 1), s(2, 3), s(1, 2, 2), s(3, 0, 2)]
ROT_QUAD = [12, 104, 197, 290]
QUADRILATERES = [
    # carré
    [(CARRE, ABCD, QUATRE_ANGLES + QUATRE_COTES),
     (CARRE, ABCD, QUATRE_ANGLES + OPPOSES),   # codé comme un rectangle
     (CARRE, ABCD, QUATRE_COTES),              # codé comme un losange
     (CARRE, ACBD, QUATRE_ANGLES + QUATRE_COTES)],  # sommets pas dans l'ordre du tour
    # rectangle
    [(RECTANGLE, ABCD, QUATRE_ANGLES),
     (RECTANGLE, ABCD, [c(0), c(1)]),          # deux angles droits seulement
     (RECTANGLE, ABDC, QUATRE_ANGLES),         # sommets pas dans l'ordre du tour
     (RECTANGLE, ABCD, OPPOSES)],              # côtés opposés égaux, aucun angle droit
    # losange
    [(LOSANGE, ABCD, QUATRE_COTES),
     (LOSANGE, ABCD, [s(0, 1), s(1, 2)]),      # deux côtés codés seulement
     (LOSANGE, ABCD, OPPOSES),                 # côtés opposés seulement
     (LOSANGE, ACBD, QUATRE_COTES)],           # sommets pas dans l'ordre du tour
]
ENTETE_QUAD = ['fenetre: -3.5 ; 3.5 ; -3.3 ; 3.3', 'taille: petite',
               'description: Un quadrilatère ABCD avec des codes.']

N1_B = variation(
    '$ABCD$ est ' + selon('t', ['un carré', 'un rectangle', 'un losange']) + '. Quelle figure le '
    'représente, bien nommée et bien codée ?\n\n'
    + choix_de_figures(figures_n1(QUADRILATERES, ROT_QUAD, ENTETE_QUAD)),
    [var('t', '0..2'), var('o', '0..3')],
    [case('0')],
    ['Dans $ABCD$, les sommets se suivent **dans l\'ordre du tour** : $A$, puis $B$, puis $C$, '
     'puis $D$. Les codes disent les côtés égaux (petits traits) et les angles droits (petits carrés).',
     selon('t', [
         'Un carré a ' + texte_couleur('quatre angles droits et quatre côtés égaux') + ' : il faut '
         'les quatre petits carrés et le même code sur les quatre côtés.',
         'Un rectangle a ' + texte_couleur('quatre angles droits') + ' : un petit carré dans '
         'chaque coin.',
         'Un losange a ' + texte_couleur('quatre côtés égaux') + ' : le même code sur les quatre '
         'côtés.']),
     selon('t', [
         'Les autres ne conviennent pas : un trait et deux traits sur les côtés opposés, c\'est un '
         'rectangle ; sans angle droit, c\'est un losange ; et si les noms ne suivent pas le tour, '
         'la figure ne s\'appelle pas $ABCD$.',
         'Les autres ne conviennent pas : deux angles droits ne suffisent pas ; des côtés opposés '
         'égaux sans angle droit, c\'est un parallélogramme ; et si les noms ne suivent pas le tour, '
         'la figure ne s\'appelle pas $ABCD$.',
         'Les autres ne conviennent pas : deux côtés codés, ou les côtés opposés seulement, ne '
         'disent pas que les quatre côtés sont égaux ; et si les noms ne suivent pas le tour, la '
         'figure ne s\'appelle pas $ABCD$.'])],
    'Fais le tour de chaque figure : les noms se suivent-ils dans l\'ordre $A$, $B$, $C$, $D$ ? '
    'Les codes disent-ils tout ce que demande l\'énoncé ?',
)
SPECS_N1_B = [
    spec('Carré : quatre angles droits, quatre côtés codés', 1, {'t': '0', 'o': '1'}, 'correct', ['0']),
    spec('Erreur : carré codé comme un rectangle', 1, {'t': '0', 'o': '1'}, 'incorrect', ['1']),
    spec('Erreur : carré mal nommé (ACBD)', 1, {'t': '0', 'o': '1'}, 'incorrect', ['3']),
    spec('Rectangle : quatre angles droits', 1, {'t': '1', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : deux angles droits seulement', 1, {'t': '1', 'o': '0'}, 'incorrect', ['1']),
    spec('Losange : quatre côtés codés', 1, {'t': '2', 'o': '2'}, 'correct', ['0']),
    spec('Erreur : losange sans ses quatre codes', 1, {'t': '2', 'o': '2'}, 'incorrect', ['1']),
]

# (c) rectangle ABCD de longueur AB : ordre du tour et grand côté
RECT_LONGUEUR = [
    [(RECTANGLE, ABCD, QUATRE_ANGLES),
     (RECTANGLE, ADCB, QUATRE_ANGLES),         # [AB] est un petit côté
     (RECTANGLE, ACBD, QUATRE_ANGLES),         # [AB] est une diagonale
     (RECTANGLE, ABDC, QUATRE_ANGLES)],        # [AB] grand côté, mais le tour est A, B, D, C
]
N1_C = variation(
    '$ABCD$ est un rectangle de **longueur** $AB$. Quelle figure le représente ?\n\n'
    + choix_de_figures(figures_n1(RECT_LONGUEUR, ROT_QUAD, ENTETE_QUAD)),
    [var('o', '0..3')],
    [case('0')],
    ['Dans un rectangle $ABCD$, les sommets se suivent dans l\'ordre du tour : $[AB]$, $[BC]$, '
     '$[CD]$ et $[DA]$ sont ses côtés.',
     'La **longueur** est le grand côté : il faut que $[AB]$ soit un '
     + texte_couleur('grand côté') + ', et que l\'on rencontre $C$ puis $D$ en continuant le tour.',
     'Les autres ne conviennent pas : dans l\'une $[AB]$ est un petit côté (la largeur) ; dans une '
     'autre $A$ et $B$ sont opposés, $[AB]$ est une diagonale ; dans la dernière le tour est $A$, '
     '$B$, $D$, $C$ : ce rectangle s\'appelle $ABDC$.'],
    'Fais le tour de chaque rectangle en partant de $A$ : rencontres-tu $B$, $C$, $D$ dans cet '
    'ordre ? Et $[AB]$ est-il un grand côté ?',
)
SPECS_N1_C = [
    spec('Tour ABCD, [AB] grand côté', 2, {'o': '0'}, 'correct', ['0']),
    spec('Tour ABCD, [AB] grand côté (autre orientation)', 2, {'o': '3'}, 'correct', ['0']),
    spec('Erreur : [AB] petit côté', 2, {'o': '0'}, 'incorrect', ['1']),
    spec('Erreur : [AB] diagonale (ACBD)', 2, {'o': '1'}, 'incorrect', ['2']),
    spec('Erreur : tour ABDC', 2, {'o': '2'}, 'incorrect', ['3']),
]

N1 = modele(
    'Choisir la figure bien codée',
    'Choisir parmi quatre figures celle qui est nommée et codée comme le dit l\'énoncé (triangle '
    'isocèle, équilatéral, rectangle, rectangle isocèle ; carré, rectangle, losange ; rectangle de '
    'longueur AB) ; pièges : traits sur les mauvais côtés, angle droit au mauvais sommet, codes '
    'manquants, sommets qui ne suivent pas l\'ordre du tour, [AB] petit côté ou diagonale',
    ['CM2', '6'], 3, 90, [N1_A, N1_B, N1_C], SPECS_N1_A + SPECS_N1_B + SPECS_N1_C,
    {'noeud': PROPRIETES, 'point': 'CM2-088'})


# =============================================================================================
# N2 — CM2-088 : droite, segment, demi-droite
# =============================================================================================

# (a) le tracé passe par C et D : droite (k = 0), segment (1), demi-droite [CD) (2), [DC) (3)
POS_CD = [((-1.8, -0.6), (1.4, 0.5)), ((1.7, -0.9), (-1.5, 0.7)), ((-1.2, 1.0), (1.9, -0.8))]
TRACES = ['droite(C, D, couleur="bleu", epaisseur=2)', 'segment(C, D, couleur="bleu", epaisseur=2)',
          'demidroite(C, D, couleur="bleu", epaisseur=2)', 'demidroite(D, C, couleur="bleu", epaisseur=2)']


def corps_n2a(k, o):
    (cx, cy), (dx, dy) = POS_CD[o]
    return '\n'.join([f'C = point({fmt(cx)}, {fmt(cy)}, etiquette="haut")',
                      f'D = point({fmt(dx)}, {fmt(dy)}, etiquette="haut")', TRACES[k]])


N2_A = variation(
    'Quelle écriture désigne ce que l\'on a tracé ?\n\n'
    + bloc('figure', 'fenetre: -4 ; 4 ; -2.4 ; 2.4',
           'description: Un tracé bleu qui passe par deux points C et D.',
           '---',
           selon('k', [selon('o', [corps_n2a(k, o) for o in range(3)]) for k in range(4)]))
    + '\n\n' + choix(['$(CD)$', '$[CD]$', '$[CD)$', '$[DC)$'], melanger=False),
    [var('k', '0..3'), var('o', '0..2')],
    [case('{{k}}')],
    ['$(CD)$ est la **droite** : elle continue des deux côtés. $[CD]$ est le **segment** : il '
     's\'arrête en $C$ et en $D$. $[CD)$ est la **demi-droite** d\'origine $C$ qui passe par $D$ : '
     'le crochet est du côté de l\'origine, la parenthèse du côté où elle continue.',
     selon('k', [
         'Le tracé continue au-delà de $C$ et au-delà de $D$ : c\'est la droite '
         + maths_couleur('(CD)') + '.',
         'Le tracé s\'arrête en $C$ et en $D$ : c\'est le segment ' + maths_couleur('[CD]') + '.',
         'Le tracé s\'arrête en $C$ et continue après $D$ : c\'est la demi-droite '
         + maths_couleur('[CD)') + ', pas $[DC)$.',
         'Le tracé s\'arrête en $D$ et continue après $C$ : c\'est la demi-droite '
         + maths_couleur('[DC)') + ', pas $[CD)$.'])],
    'Regarde où le tracé s\'arrête : en $C$, en $D$, aux deux, ou nulle part ? Le crochet se met '
    'du côté où il s\'arrête.',
)
SPECS_N2_A = [
    spec('Droite (CD)', 0, {'k': '0', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : la droite prise pour un segment', 0, {'k': '0', 'o': '0'}, 'incorrect', ['1']),
    spec('Segment [CD]', 0, {'k': '1', 'o': '1'}, 'correct', ['1']),
    spec('Erreur : le segment pris pour la droite', 0, {'k': '1', 'o': '1'}, 'incorrect', ['0']),
    spec('Demi-droite [CD)', 0, {'k': '2', 'o': '2'}, 'correct', ['2']),
    spec('Erreur : [DC) pour [CD)', 0, {'k': '2', 'o': '2'}, 'incorrect', ['3']),
    spec('Demi-droite [DC)', 0, {'k': '3', 'o': '0'}, 'correct', ['3']),
    spec('Erreur : [CD) pour [DC)', 0, {'k': '3', 'o': '0'}, 'incorrect', ['2']),
]

# (b) cinq points sur une droite ; ordre tiré (A et B jamais aux deux bouts, au moins un point
# entre A et B). Choix : A, B, M, N, P (indices 0 à 4).
ORDRES = ['MANBP', 'AMBNP', 'NAPMB', 'PMANB', 'MANPB', 'BPNAM']
PENTES = [4, -10, 12, -6, 9, -13]
NOMS_N2B = 'ABMNP'


def reponse_n2b(ordre):
    ia, ib = sorted((ordre.index('A'), ordre.index('B')))
    assert not (ia == 0 and ib == 4), ordre
    dehors = [x for k, x in enumerate(ordre) if x in 'MNP' and not ia < k < ib]
    dedans = [x for k, x in enumerate(ordre) if x in 'MNP' and ia < k < ib]
    assert dehors and dedans, ordre
    return ';'.join(str(NOMS_N2B.index(x)) for x in sorted(dehors, key=NOMS_N2B.index))


def corps_n2b(p):
    ordre, pente = ORDRES[p], PENTES[p]
    lignes = []
    for k, x in enumerate(ordre):
        px, py = tourner((-3 + 1.5 * k, 0), pente)
        lignes.append(f'{x} = point({fmt(px)}, {fmt(py)}, etiquette="haut")')
    lignes.append('droite(A, B, couleur="bleu", epaisseur=2)')
    return '\n'.join(lignes)


REPONSES_N2B = [reponse_n2b(o) for o in ORDRES]
N2_B = variation(
    'Coche **tous** les points qui sont sur la droite $(AB)$ mais **pas** sur le segment $[AB]$.\n\n'
    + bloc('figure', 'fenetre: -4.2 ; 4.2 ; -1.6 ; 1.6',
           'description: Une droite et cinq points nommés posés dessus.',
           '---', selon('p', [corps_n2b(p) for p in range(6)]))
    + '\n\n' + choix(['$A$', '$B$', '$M$', '$N$', '$P$'], plusieurs=True, melanger=False),
    [var('p', '0..5')],
    [case(selon('p', REPONSES_N2B))],
    ['Tous ces points sont sur la droite $(AB)$. Le segment $[AB]$ est la partie de la droite '
     'qui va de $A$ à $B$ : $A$, $B$ et les points **entre** $A$ et $B$.',
     'Les points de la droite qui ne sont pas entre $A$ et $B$ : '
     + selon('p', ['$' + couleur(', '.join(NOMS_N2B[int(i)] for i in r.split(';'))) + '$'
                   for r in REPONSES_N2B]) + '.',
     '$A$ et $B$ sont les bouts du segment : ils sont sur $[AB]$.'],
    'Repère $A$ et $B$ sur la droite : quels points sont entre eux, et lesquels sont au-delà ?',
)
SPECS_N2_B = [
    spec('Ordre M A N B P : M et P', 1, {'p': '0'}, 'correct', ['2;4']),
    spec('Erreur : tous les points de la droite cochés', 1, {'p': '0'}, 'incorrect', ['0;1;2;3;4']),
    spec('Erreur : le point entre A et B coché', 1, {'p': '0'}, 'incorrect', ['3']),
    spec('Ordre N A P M B : N seulement', 1, {'p': '2'}, 'correct', ['3']),
    spec('Erreur : les points entre A et B', 1, {'p': '2'}, 'incorrect', ['2;4']),
    spec('Ordre B P N A M : M seulement', 1, {'p': '5'}, 'correct', ['2']),
]

# (c) droite (AB) et demi-droite [CD) ; X = point où la DROITE (CD) coupe (AB), Y = un autre point
# de (AB). Cas c : 0 → [CD) va vers (AB), X s'appelle E ; 1 → idem, X s'appelle F ; 2 → [CD)
# s'éloigne de (AB) : X (derrière C) n'est pas sur la demi-droite, elles ne se coupent pas.
# Configurations o : (tA, tB, tX, tY, direction de [XC) en degrés) le long de (AB).
CONFIG_N2C = [(-3.8, -1.6, 1.0, 3.3, 118), (1.8, 3.9, -1.0, -3.4, 62), (-3.7, 3.7, -1.2, 1.4, 100)]
ORIGINE, PENTE_AB = (0, -1.3), 7


def sur_ab(t):
    u = tourner((1, 0), PENTE_AB)
    return (ORIGINE[0] + t * u[0], ORIGINE[1] + t * u[1])


def points_n2c(cas, o):
    ta, tb, tx, ty, ang = CONFIG_N2C[o]
    x, y = sur_ab(tx), sur_ab(ty)
    u = tourner((1, 0), ang)
    if cas < 2:   # C loin, D plus près : [CD) traverse (AB) en X
        dc, dd = 3.4, 1.7
    else:         # C près, D plus loin : [CD) s'éloigne de (AB)
        dc, dd = 1.5, 3.2
    pc = (x[0] + dc * u[0], x[1] + dc * u[1])
    pd = (x[0] + dd * u[0], x[1] + dd * u[1])
    nom_x = 'E' if (cas == 0 or (cas == 2 and o != 1)) else 'F'
    nom_y = 'F' if nom_x == 'E' else 'E'
    return {'A': sur_ab(ta), 'B': sur_ab(tb), 'C': pc, 'D': pd, nom_x: x, nom_y: y}, nom_x


def verifier_n2c(cas, o):
    """Le point d'intersection n'est sur [CD) que dans les cas 0 et 1 ; l'autre jamais."""
    pts, nom_x = points_n2c(cas, o)
    cx, cy = pts['C']
    dx, dy = pts['D'][0] - cx, pts['D'][1] - cy
    for nom in 'EF':
        px, py = pts[nom]
        t = ((px - cx) * dx + (py - cy) * dy) / (dx * dx + dy * dy)
        colineaire = abs((px - cx) * dy - (py - cy) * dx) < 1e-9
        sur_demi = colineaire and t >= 0
        attendu = nom == nom_x and cas < 2
        assert sur_demi == attendu, (cas, o, nom)
        if nom == nom_x:
            assert colineaire  # X est bien sur la droite (CD)


def corps_n2c(cas, o):
    verifier_n2c(cas, o)
    pts, nom_x = points_n2c(cas, o)
    # le nom du point d'intersection se pose du côté où la demi-droite ne passe pas
    cote_x = 'bas-gauche' if math.cos(math.radians(CONFIG_N2C[o][4])) < 0 else 'bas-droite'
    lignes = []
    for nom in 'ABCDEF':
        x, y = pts[nom]
        pos = cote_x if nom == nom_x else ('bas' if nom in 'ABEF' else 'droite')
        lignes.append(f'{nom} = point({fmt(x)}, {fmt(y)}, etiquette="{pos}")')
    lignes += ['droite(A, B, couleur="bleu", epaisseur=2)',
               'demidroite(C, D, couleur="rouge", epaisseur=2)']
    return '\n'.join(lignes)


N2_C = variation(
    'On a tracé la droite $(AB)$ et la demi-droite $[CD)$. Quel est le point d\'intersection de '
    'la droite $(AB)$ et de la demi-droite $[CD)$ ?\n\n'
    + bloc('figure', 'fenetre: -5 ; 5 ; -3.2 ; 3.4',
           'description: Une droite (AB) en bleu, une demi-droite [CD) en rouge, deux points E et F '
           'sur la droite (AB).',
           '---', selon('c', [selon('o', [corps_n2c(cas, o) for o in range(3)]) for cas in range(3)]))
    + '\n\n' + choix(['$E$', '$F$', 'elles ne se coupent pas'], melanger=False),
    [var('c', '0..2'), var('o', '0..2')],
    [case('{{c}}')],
    ['La demi-droite $[CD)$ **commence en $C$**, passe par $D$, et ne continue qu\'au-delà de $D$.',
     selon('c', [
         'En la suivant depuis $C$, elle traverse la droite $(AB)$ en ' + maths_couleur('E')
         + '. $F$ est sur $(AB)$, mais pas sur $[CD)$.',
         'En la suivant depuis $C$, elle traverse la droite $(AB)$ en ' + maths_couleur('F')
         + '. $E$ est sur $(AB)$, mais pas sur $[CD)$.',
         'Elle part de $C$ en s\'éloignant de $(AB)$ : ' + texte_couleur('elles ne se coupent pas')
         + '. La **droite** $(CD)$ couperait $(AB)$ derrière $C$, mais ce point n\'est pas sur la '
         'demi-droite.'])],
    'Pose ton doigt sur $C$, l\'origine, et suis la demi-droite en passant par $D$ : '
    'rencontre-t-elle la droite $(AB)$ ?',
)
SPECS_N2_C = [
    spec('La demi-droite traverse (AB) en E', 2, {'c': '0', 'o': '0'}, 'correct', ['0']),
    spec('Erreur : l\'autre point de (AB)', 2, {'c': '0', 'o': '0'}, 'incorrect', ['1']),
    spec('La demi-droite traverse (AB) en F', 2, {'c': '1', 'o': '2'}, 'correct', ['1']),
    spec('Elles ne se coupent pas', 2, {'c': '2', 'o': '1'}, 'correct', ['2']),
    spec('Erreur : le point derrière C (sur la droite (CD) seulement)', 2, {'c': '2', 'o': '1'},
         'incorrect', ['0']),
    spec('Erreur : le point derrière C, autre tirage', 2, {'c': '2', 'o': '0'}, 'incorrect', ['0']),
]

N2 = modele(
    'Droite, segment, demi-droite',
    'Écrire la notation d\'un tracé ((CD), [CD], [CD), [DC)), cocher les points de la droite (AB) '
    'qui ne sont pas sur le segment [AB], trouver l\'intersection d\'une droite et d\'une '
    'demi-droite ; pièges : [DC) pour [CD), un point de la droite pris pour un point du segment, '
    'le point où couperait la droite (CD) derrière l\'origine',
    ['CM2', '6'], 2, 60, [N2_A, N2_B, N2_C], SPECS_N2_A + SPECS_N2_B + SPECS_N2_C,
    {'noeud': PROPRIETES, 'point': 'CM2-088'})


# =============================================================================================
# N3 — 6-180 : reconnaître deux figures symétriques
# =============================================================================================

FORMES_N3 = [
    [(0, 0), (2.2, 0), (2.6, 1.4), (1.0, 1.0), (0.4, 2.4)],
    [(0, 0), (2.6, 0), (2.6, 0.7), (0.9, 1.0), (0.9, 2.8), (0, 2.8)],          # botte
    [(0, 0), (1.6, 0.4), (2.6, 0), (1.8, 1.0), (0.4, 2.4)],
    [(0, 0), (0.6, 0), (0.6, 1.4), (2.2, 2.0), (0.6, 2.6), (0, 2.6)],          # drapeau
]
AXES = [(0, 1), (1, 0), (math.sqrt(0.5), math.sqrt(0.5))]   # vertical, horizontal, oblique
RAYON, DISTANCE, AGRANDI = 1.35, 2.4, 1.5
NOMS_IMAGES = ['symetrique', 'glissee', 'tournee', 'agrandie']


def forme_placee(f, a):
    """F centrée sur son centre, de rayon RAYON, tournée un peu, posée à DISTANCE de l'axe."""
    pts = centrer(FORMES_N3[f])
    r = max(math.hypot(*p) for p in pts)
    pts = [tourner((p[0] * RAYON / r, p[1] * RAYON / r), 25 * f) for p in pts]
    u = AXES[a]
    n = (-u[1], u[0])
    cote = 1 if (f + a) % 2 == 0 else -1
    g = (cote * DISTANCE * n[0] + 0.4 * u[0], cote * DISTANCE * n[1] + 0.4 * u[1])
    return [(p[0] + g[0], p[1] + g[1]) for p in pts], g


def reflet(p, u):
    k = 2 * (p[0] * u[0] + p[1] * u[1])
    return (k * u[0] - p[0], k * u[1] - p[1])


def images(f, a):
    pts, g = forme_placee(f, a)
    u = AXES[a]
    sym = [reflet(p, u) for p in pts]
    gs = reflet(g, u)
    glissee = [(p[0] + gs[0] - g[0], p[1] + gs[1] - g[1]) for p in pts]
    h = ((g[0] * u[0] + g[1] * u[1]) * u[0], (g[0] * u[0] + g[1] * u[1]) * u[1])
    tournee = [(2 * h[0] - p[0], 2 * h[1] - p[1]) for p in pts]
    agrandie = [(gs[0] + AGRANDI * (p[0] - gs[0]), gs[1] + AGRANDI * (p[1] - gs[1])) for p in sym]
    return pts, {'symetrique': sym, 'glissee': glissee, 'tournee': tournee, 'agrandie': agrandie}


def bord(pts, n=20):
    """Points pris le long du bord du polygone."""
    out = []
    for i, a in enumerate(pts):
        b = pts[(i + 1) % len(pts)]
        out += [(a[0] + k / n * (b[0] - a[0]), a[1] + k / n * (b[1] - a[1])) for k in range(n)]
    return out


def ecart(e1, e2):
    """Distance de Hausdorff entre les bords de deux polygones : 0 s'ils se superposent."""
    b1, b2 = bord(e1), bord(e2)

    def un_sens(x, y):
        return max(min(math.dist(p, q) for q in y) for p in x)

    return max(un_sens(b1, b2), un_sens(b2, b1))


def verifier_n3():
    for f in range(len(FORMES_N3)):
        for a in range(len(AXES)):
            pts, ims = images(f, a)
            u = AXES[a]
            # l'image juste : même distance à l'axe, de l'autre côté
            for p, q in zip(pts, ims['symetrique']):
                m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                assert abs(m[0] * -u[1] + m[1] * u[0]) < 1e-9
            # les leurres sont vraiment différents de l'image juste (et entre eux)
            for i, n1 in enumerate(NOMS_IMAGES):
                for n2 in NOMS_IMAGES[i + 1:]:
                    assert ecart(ims[n1], ims[n2]) > 0.45, (f, a, n1, n2)
            # aucune figure ne touche l'axe
            for e in [pts] + list(ims.values()):
                d = [p[0] * -u[1] + p[1] * u[0] for p in e]
                assert min(d) > 0.2 or max(d) < -0.2, (f, a)
            for e in [pts] + list(ims.values()):
                for p in e:
                    assert abs(p[0]) < FENETRE_N3 - 0.3 and abs(p[1]) < FENETRE_N3 - 0.3, (f, a, p)


FENETRE_N3 = 4.9


def lignes_polygone(prefixe, pts, coul):
    lignes = [f'{prefixe}{i} = point({fmt(x)}, {fmt(y)}, visible=faux)' for i, (x, y) in enumerate(pts)]
    lignes.append('polygone(' + ', '.join(f'{prefixe}{i}' for i in range(len(pts)))
                  + f', couleur="{coul}", epaisseur=2, remplissage="{coul}")')
    return lignes


def lignes_axe(a):
    u = AXES[a]
    l = FENETRE_N3 - 0.6
    n = (-u[1], u[0])
    tx, ty = (l * u[0] + 0.35 * n[0], l * u[1] + 0.35 * n[1])
    if a == 1:
        tx, ty = l - 0.2, 0.35
    return [f'd1 = point({fmt(-3 * u[0])}, {fmt(-3 * u[1])}, visible=faux)',
            f'd2 = point({fmt(3 * u[0])}, {fmt(3 * u[1])}, visible=faux)',
            'droite(d1, d2, couleur="noir", epaisseur=2)',
            f'texte({fmt(tx)}, {fmt(ty)}, "(d)")']


def corps_n3(f, a, image):
    pts, ims = images(f, a)
    return (lignes_axe(a) + lignes_polygone('p', pts, 'bleu')
            + lignes_polygone('q', ims[image], 'orange'))


ENTETE_N3 = [f'fenetre: -{FENETRE_N3} ; {FENETRE_N3} ; -{FENETRE_N3} ; {FENETRE_N3}', 'taille: petite',
             'description: Une figure bleue, une figure orange et une droite (d).']
verifier_n3()


def corps_selon_fa(image, sep):
    return selon('f', [selon('a', [sep.join(corps_n3(f, a, image)) for a in range(3)])
                       for f in range(len(FORMES_N3))])


N3_A = variation(
    'Dans quelle figure la figure orange est-elle la **symétrique** de la figure bleue par rapport '
    'à la droite $(d)$ ?\n\n'
    + choix_de_figures([figure_option(ENTETE_N3, corps_selon_fa(im, '\n  ')) for im in NOMS_IMAGES]),
    [var('f', '0..3'), var('a', '0..2')],
    [case('0')],
    ['La symétrique d\'une figure par rapport à $(d)$ est la figure obtenue en **pliant** la '
     'feuille le long de $(d)$ : elle est ' + texte_couleur('retournée') + ', de même taille, et '
     'chaque sommet et son image sont à la même distance de $(d)$.',
     'Les autres ne conviennent pas : la figure **glissée** n\'est pas retournée (elle garde le même '
     'sens) ; la figure **tournée** a fait un demi-tour, ce n\'est pas un pliage ; la figure '
     '**agrandie** n\'a pas la même taille.'],
    'Imagine que tu plies la feuille le long de $(d)$ : la figure bleue doit tomber exactement sur '
    'la figure orange.',
)
SPECS_N3_A = [
    spec('Axe vertical : la symétrique', 0, {'f': '0', 'a': '0'}, 'correct', ['0']),
    spec('Erreur : la copie glissée', 0, {'f': '0', 'a': '0'}, 'incorrect', ['1']),
    spec('Axe oblique : la symétrique', 0, {'f': '2', 'a': '2'}, 'correct', ['0']),
    spec('Erreur : la copie tournée (demi-tour)', 0, {'f': '2', 'a': '2'}, 'incorrect', ['2']),
    spec('Axe horizontal : la symétrique', 0, {'f': '3', 'a': '1'}, 'correct', ['0']),
    spec('Erreur : la copie agrandie', 0, {'f': '3', 'a': '1'}, 'incorrect', ['3']),
]

# (b) une figure orange : symétrique (r = 0), glissée (1), tournée (2), agrandie (3)
N3_B = variation(
    'Ces deux figures sont-elles symétriques par rapport à la droite $(d)$ ?\n\n'
    + bloc('figure', *ENTETE_N3[:1], 'description: Une figure bleue, une figure orange et une '
           'droite (d).', '---',
           selon('r', [corps_selon_fa(im, '\n') for im in NOMS_IMAGES]))
    + '\n\n' + choix(['Oui, elles sont symétriques par rapport à $(d)$.',
                      'Non, la figure orange est seulement glissée.',
                      'Non, la figure orange est tournée.',
                      'Non, la figure orange n\'a pas la même taille.'], melanger=False),
    [var('r', '0..3'), var('f', '0..3'), var('a', '0..2')],
    [case('{{r}}')],
    ['Deux figures sont symétriques par rapport à $(d)$ si elles se superposent quand on **plie** '
     'la feuille le long de $(d)$ : même taille, figure retournée, chaque sommet et son image à '
     'la même distance de $(d)$.',
     selon('r', [
         'Ici le pliage les superpose : ' + texte_couleur('elles sont symétriques') + '.',
         'Ici la figure orange a le même sens que la bleue, elle n\'est pas retournée : elle est '
         + texte_couleur('seulement glissée') + '.',
         'Ici la figure orange a fait un demi-tour, la tête en bas : elle est '
         + texte_couleur('tournée') + ', pas pliée.',
         'Ici la figure orange est retournée, mais plus grande : elle '
         + texte_couleur('n\'a pas la même taille') + '.'])],
    'Imagine le pliage le long de $(d)$ : la figure bleue tomberait-elle exactement sur la figure '
    'orange ? Sinon, qu\'est-ce qui change : le sens, la position, la taille ?',
)
SPECS_N3_B = [
    spec('Symétriques', 1, {'r': '0', 'f': '1', 'a': '0'}, 'correct', ['0']),
    spec('Erreur : symétriques prises pour glissées', 1, {'r': '0', 'f': '1', 'a': '0'}, 'incorrect', ['1']),
    spec('Glissée', 1, {'r': '1', 'f': '0', 'a': '1'}, 'correct', ['1']),
    spec('Erreur : la copie glissée prise pour la symétrique', 1, {'r': '1', 'f': '0', 'a': '1'},
         'incorrect', ['0']),
    spec('Tournée', 1, {'r': '2', 'f': '2', 'a': '2'}, 'correct', ['2']),
    spec('Erreur : le demi-tour pris pour la symétrie', 1, {'r': '2', 'f': '2', 'a': '2'}, 'incorrect', ['0']),
    spec('Agrandie', 1, {'r': '3', 'f': '3', 'a': '0'}, 'correct', ['3']),
    spec('Erreur : l\'agrandie prise pour la symétrique', 1, {'r': '3', 'f': '3', 'a': '0'}, 'incorrect', ['0']),
]

N3 = modele(
    'Reconnaître deux figures symétriques',
    'Reconnaître la symétrique d\'une figure par rapport à une droite verticale, horizontale ou '
    'oblique, et dire pourquoi deux figures ne le sont pas ; pièges : la copie glissée (pas '
    'retournée), la copie tournée d\'un demi-tour, la copie retournée mais agrandie',
    ['6'], 3, 90, [N3_A, N3_B], SPECS_N3_A + SPECS_N3_B,
    {'noeud': SYMETRIE, 'point': '6-180'})


ecrire('n1-choisir-la-figure-bien-codee', N1)
ecrire('n2-droite-segment-demi-droite', N2)
ecrire('n3-reconnaitre-deux-figures-symetriques', N3)
print('3 modèles écrits dans', DOSSIER)
