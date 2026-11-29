"""Modèles neufs de la rubrique « Symétrie axiale » de 6e (chantier idees-6e-symetrie), écrits dans
scripts/questions/idees-6e-symetrie-neufs/.

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-symetrie/idees-6e-symetrie-progress.md), tous au
point 6-180, nœud « Géométrie > Symétrie axiale » :
- N1 « Placer les symétriques de points » : case figure (`verifier: point A' = symetrie(A, axe=d)`),
  quadrillage (axe horizontal ou vertical, axe sur une diagonale, ensemble à compléter) ou papier
  uni (perpendiculaires données, cercles donnés, rien) ; sur papier uni, le juge refuse un point
  placé à l'œil ;
- N2 « Propriétés de la symétrie axiale » : longueur, côté d'un triangle, angle (cases nombre et
  erreurs prévues), alignement (case choix qui donne la raison, pas de Oui / Non nu) ;
- N3 « Nommer l'image d'une figure par une symétrie axiale » : bloc associer (objets → images, un
  intrus), noms des images sans primes ;
- N4 « Retrouver l'image d'une figure dans un pavage » : case nombre (numéro de la pièce).

Une case choix, figure ou associer ne porte pas d'erreurs prévues (questions.md) : les erreurs
typiques y sont des specs refusées, et le juge de la figure écrit son propre message.

Usage : python3 docs/wip/questions/idees-6e-symetrie-neufs.py scripts/questions/idees-6e-symetrie-neufs
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idees_3e_thales_outils import (  # noqa: E402
    case, couleur, erreur, spec, tous_distincts, var, variation)

DOSSIER = sys.argv[1]
NOEUD = 'Géométrie > Symétrie axiale'


def modele(title, description, level, delay, variations, specs):
    return {'rangement': {'noeud': NOEUD, 'point': '6-180'}, 'title': title,
            'description': description, 'grades': ['6'], 'level': level, 'delay': delay,
            'status': 'draft', 'variations': variations, 'testSpecs': specs}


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
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


def coul(contenu):
    return '$' + couleur(contenu) + '$'


def texte_couleur(contenu):
    return '$' + couleur('\\text{' + contenu + '}') + '$'


def selon_k(textes):
    """{{if:k==1|t1|{{if:k==2|t2|t3}}}} (k de 1 à len(textes))."""
    texte = str(textes[-1])
    for i in range(len(textes) - 2, -1, -1):
        texte = '{{if:k==' + str(i + 1) + '|' + str(textes[i]) + '|' + texte + '}}'
    return texte


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, plusieurs=False, melanger=True):
    tete = []
    if plusieurs:
        tete.append('plusieurs: oui')
    if not melanger:
        tete.append('melanger: non')
    return bloc('choix', *tete, *['- ' + o for o in options])


def reflet(p, m, q):
    ux, uy = q[0] - m[0], q[1] - m[1]
    t = ((p[0] - m[0]) * ux + (p[1] - m[1]) * uy) / (ux * ux + uy * uy)
    hx, hy = m[0] + t * ux, m[1] + t * uy
    return (2 * hx - p[0], 2 * hy - p[1])


def pied(p, m, q):
    ux, uy = q[0] - m[0], q[1] - m[1]
    t = ((p[0] - m[0]) * ux + (p[1] - m[1]) * uy) / (ux * ux + uy * uy)
    return (m[0] + t * ux, m[1] + t * uy)


def nb(x):
    """Nombre d'une réponse de spec : entier tel quel, sinon flottant arrondi au 1e-9."""
    x = round(x, 9)
    return str(int(x)) if x == int(x) else repr(x)


def pt(x, y):
    return f'point({nb(x)};{nb(y)})'


def axe(m, q, etiquette):
    return [f'm = point({m[0]}, {m[1]}, visible=faux)', f'q = point({q[0]}, {q[1]}, visible=faux)',
            'd = droite(m, q, trait="tirets", couleur="rouge")',
            f'texte({etiquette[0]}, {etiquette[1]}, "d", dx=0, dy=0, ancre="centre")']


def a_completer(fenetre, entete, verifier, lignes):
    tete = f'```figure-a-completer\nfenetre: {fenetre}\n' + ''.join(e + '\n' for e in entete)
    tete += ''.join(f'verifier: {v}\n' for v in verifier)
    return tete + '---\n' + '\n'.join(lignes) + '\n```'


PRIMES = ["A'", "B'", "C'"]
VERIF = [f"point {p} = symetrie({p[0]}, axe=d)" for p in PRIMES]

# =============================================================================================
# N1 — Placer les symétriques de points
# =============================================================================================

# --- (a) quadrillage, axe vertical (o = 0, x = 6) ou horizontal (o = 1, y = 5) ; A et C d'un côté,
# B de l'autre ; a, b, c : distance à l'axe en carreaux ; ta, tb, tc : position le long de l'axe.
def coord(dist, t, signe):
    x = f'{{{{eval:(1-o)*(6{signe}{dist})+o*{t}}}}}'
    y = f'{{{{eval:(1-o)*{t}+o*(5{signe}{dist})}}}}'
    return x, y


LIGNES_A = [
    'm = point({{eval:6*(1-o)}}, {{eval:5*o}}, visible=faux)',
    'q = point({{eval:6*(1-o)+12*o}}, {{eval:10*(1-o)+5*o}}, visible=faux)',
    'd = droite(m, q, trait="tirets", couleur="rouge")',
    'texte({{eval:6.4*(1-o)+11.6*o}}, {{eval:9.6*(1-o)+5.4*o}}, "d", dx=0, dy=0, ancre="centre")',
]
for nom, dist, t, signe in (('A', 'a', 'ta', '-'), ('B', 'b', 'tb', '+'), ('C', 'c', 'tc', '-')):
    x, y = coord(dist, t, signe)
    LIGNES_A.append(f'{nom} = point({x}, {y}, etiquette="haut")')

N1_A = variation(
    "Place les points $A'$, $B'$ et $C'$, symétriques des points $A$, $B$ et $C$ par rapport à la "
    'droite $d$.\n\n' + a_completer('0 ; 12 ; 0 ; 10', ['grille: 1', 'outils: point'], VERIF, LIGNES_A),
    [var('o', '0..1'), var('a', '1..4'), var('b', '1..4'), var('c', '1..4'),
     var('ta', '1..9'), var('tb', '1..9'), var('tc', '1..9')],
    [],
    ['**Le symétrique d\'un point** est de l\'autre côté de $d$, sur la perpendiculaire à $d$ qui '
     'passe par ce point, **à la même distance** de $d$.',
     'On compte les carreaux entre le point et $d$, {{if:o==0|à l\'horizontale|à la verticale}}, '
     'et on en compte autant de l\'autre côté : $A$ est à ${{a}}$ carreau{{if:a==1||x}} de $d$, '
     + coul("A'") + ' aussi, sur la même ligne du quadrillage. De même pour $B$ et $C$.'],
    'Compte les carreaux entre chaque point et la droite $d$, puis reporte-les de l\'autre côté, '
    'sur la même ligne du quadrillage.',
    ['abs(a-c) + abs(ta-tc) > 0', 'abs(a-b) + abs(ta-tb) > 0', 'abs(c-b) + abs(tc-tb) > 0'],
)
VA = {'o': 0, 'a': 2, 'b': 3, 'c': 4, 'ta': 3, 'tb': 7, 'tc': 6}
# A(4;3) B(9;7) C(2;6) → A'(8;3) B'(3;7) C'(10;6)
VA_H = {'o': 1, 'a': 1, 'b': 2, 'c': 3, 'ta': 2, 'tb': 8, 'tc': 5}
# A(2;4) B(8;7) C(5;2) → A'(2;6) B'(8;3) C'(5;8)
S_N1 = [
    spec('(a) axe vertical : trois points justes', 0, VA, 'correct', [pt(8, 3) + '|' + pt(3, 7) + '|' + pt(10, 6)]),
    spec('(a) axe horizontal : trois points justes', 0, VA_H, 'correct', [pt(2, 6) + '|' + pt(8, 3) + '|' + pt(5, 8)]),
    spec("(a) erreur : A' décalé le long de l'axe", 0, VA, 'incorrect', [pt(8, 4) + '|' + pt(3, 7) + '|' + pt(10, 6)]),
    spec("(a) erreur : A' un carreau trop près de l'axe", 0, VA, 'incorrect', [pt(7, 3) + '|' + pt(3, 7) + '|' + pt(10, 6)]),
    spec("(a) erreur : C' oublié", 0, VA, 'incorrect', [pt(8, 3) + '|' + pt(3, 7)]),
]

# --- (b) quadrillage, axe sur une diagonale : y = x (o = 0) ou y = 10 − x (o = 1)
NOMS = ('A', 'B', 'C')


def img_b(n):
    x, y = 'x' + n.lower(), 'y' + n.lower()
    return f'((1-o)*{y}+o*(10-{y}))', f'((1-o)*{x}+o*(10-{x}))'


COND_B = []
for n in NOMS:
    x, y = 'x' + n.lower(), 'y' + n.lower()
    COND_B.append(f'(1-o)*abs({x}-{y}) + o*abs({x}+{y}-10) > 0')  # pas sur l'axe
for i, n1 in enumerate(NOMS):
    for n2 in NOMS[i + 1:]:
        a1, b1 = 'x' + n1.lower(), 'y' + n1.lower()
        a2, b2 = 'x' + n2.lower(), 'y' + n2.lower()
        COND_B.append(f'abs({a1}-{a2}) + abs({b1}-{b2}) > 0')
        ix, iy = img_b(n1)
        COND_B.append(f'abs({ix}-{a2}) + abs({iy}-{b2}) > 0')
LIGNES_B = [
    'm = point(0, {{eval:10*o}}, visible=faux)',
    'q = point(10, {{eval:10*(1-o)}}, visible=faux)',
    'd = droite(m, q, trait="tirets", couleur="rouge")',
    'texte({{eval:9.2*(1-o)+0.8*o}}, 9.6, "d", dx=0, dy=0, ancre="centre")',
] + [f'{n} = point({{{{x{n.lower()}}}}}, {{{{y{n.lower()}}}}}, etiquette="droite")' for n in NOMS]

N1_B = variation(
    "Place les points $A'$, $B'$ et $C'$, symétriques des points $A$, $B$ et $C$ par rapport à la "
    'droite $d$.\n\n' + a_completer('0 ; 10 ; 0 ; 10', ['grille: 1', 'outils: point'], VERIF, LIGNES_B),
    [var('o', '0..1')] + [var(c + n.lower(), '1..9') for n in NOMS for c in 'xy'],
    [],
    ['**$d$ suit les diagonales des carreaux** : la perpendiculaire à $d$ qui passe par un point '
     'suit l\'autre diagonale des carreaux.',
     'On compte les diagonales de carreau entre le point et $d$, puis autant de l\'autre côté : '
     'c\'est son symétrique. De même pour les trois points ' + coul("A'") + ', ' + coul("B'")
     + ' et ' + coul("C'") + '.'],
    'Ici, la perpendiculaire à $d$ suit l\'autre diagonale des carreaux : avance en diagonale, '
    'carreau par carreau.',
    COND_B,
)
VB = {'o': 0, 'xa': 2, 'ya': 6, 'xb': 7, 'yb': 3, 'xc': 4, 'yc': 8}
# y = x : A'(6;2) B'(3;7) C'(8;4)
VB_D = {'o': 1, 'xa': 2, 'ya': 3, 'xb': 6, 'yb': 7, 'xc': 1, 'yc': 6}
# y = 10 − x : (x ; y) → (10 − y ; 10 − x) : A'(7;8) B'(3;4) C'(4;9)
S_N1 += [
    spec('(b) axe y = x : trois points justes', 1, VB, 'correct', [pt(6, 2) + '|' + pt(3, 7) + '|' + pt(8, 4)]),
    spec('(b) axe descendant : trois points justes', 1, VB_D, 'correct', [pt(7, 8) + '|' + pt(3, 4) + '|' + pt(4, 9)]),
    spec("(b) erreur : symétrique par une droite verticale (axe oblique pris pour vertical)", 1, VB, 'incorrect',
         [pt(8, 6) + '|' + pt(3, 3) + '|' + pt(6, 8)]),
    spec("(b) erreur : A' compté à l'horizontale", 1, VB, 'incorrect', [pt(10, 6) + '|' + pt(3, 7) + '|' + pt(8, 4)]),
]

# --- (c), (d), (e) papier uni, axe oblique, deux points A et B (configurations fixes)
FEN_U = (0, 12, 0, 9)
CAS_U = [
    # m, q, étiquette de d, A, B, étiquettes
    ((1, 0.5), (11, 8), (10.3, 7.9), (2.5, 5), (6, 7), ('gauche', 'haut')),
    ((1, 8), (11, 3), (10.6, 3.6), (4.5, 2.5), (7, 2), ('gauche', 'bas')),
    ((3, 0.5), (9, 8.5), (8.3, 8.4), (2, 5), (4.5, 7.5), ('gauche', 'haut')),
]
for m, q, _, a, b, _ in CAS_U:
    for p in (a, b):
        x, y = reflet(p, m, q)
        assert FEN_U[0] + 0.4 <= x <= FEN_U[1] - 0.4 and FEN_U[2] + 0.4 <= y <= FEN_U[3] - 0.4, (p, x, y)


def figure_u(k, aide):
    m, q, lab, a, b, et = CAS_U[k]
    lignes = axe(m, q, lab) + [f'A = point({a[0]}, {a[1]}, etiquette="{et[0]}")',
                               f'B = point({b[0]}, {b[1]}, etiquette="{et[1]}")']
    if aide == 'perpendiculaires':
        lignes += ['perpendiculaire(A, d, trait="pointilles", couleur="gris")',
                   'perpendiculaire(B, d, trait="pointilles", couleur="gris")']
    elif aide == 'cercles':
        for i, (nom, p) in enumerate((('A', a), ('B', b))):
            o = centre_cercle(k, p)
            lignes += [f'o{i} = point({nb(o[0])}, {nb(o[1])}, visible=faux)',
                       f'cercle(o{i}, passant={nom}, trait="pointilles", couleur="gris")']
    return '\n'.join(lignes)


def centre_cercle(k, p):
    """Centre du cercle d'aide : sur d, à 1,2 unité du pied de la perpendiculaire, côté q
    (cercle assez petit pour tenir dans la fenêtre)."""
    m, q, _, _, _, _ = CAS_U[k]
    h = pied(p, m, q)
    ux, uy = q[0] - m[0], q[1] - m[1]
    lg = math.hypot(ux, uy)
    return (h[0] + 1.2 * ux / lg, h[1] + 1.2 * uy / lg)


def variation_u(consigne, aide, outils, steps, hint):
    verif = VERIF[:2]
    blocs = [a_completer('0 ; 12 ; 0 ; 9', [f'outils: {outils}'], verif,
                         [figure_u(k, aide)]) for k in range(3)]
    corps = blocs[0].split('---\n')[0] + '---\n' + selon_k(
        [b.split('---\n')[1][:-len('\n```')] for b in blocs]) + '\n```'
    return variation(
        "Place les points $A'$ et $B'$, symétriques des points $A$ et $B$ par rapport à la droite "
        '$d$, ' + consigne + '\n\n' + corps,
        [var('k', '1..3')], [], steps, hint)


def images_u(k):
    m, q, _, a, b, _ = CAS_U[k - 1]
    return [reflet(p, m, q) for p in (a, b)], (a, b), m, q


def trace_compas(k, avec_points=True, oeil=False):
    imgs, src, m, q = images_u(k)
    traits = []
    for p, i in zip(src, imgs):
        h = pied(p, m, q)
        if not oeil:
            traits.append(f'cercle({nb(h[0])};{nb(h[1])};{nb(p[0])};{nb(p[1])})')
        if avec_points:
            traits.append(pt(*i))
    return '|'.join(traits)


def trace_equerre(k, compas=False, oeil=False):
    imgs, src, m, q = images_u(k)
    traits = []
    ux, uy = q[0] - m[0], q[1] - m[1]
    for p, i in zip(src, imgs):
        h = pied(p, m, q)
        if not oeil:
            # l'équerre posée le long de d et glissée jusqu'au point (perpendicularThrough)
            traits.append(f'droite({nb(p[0])};{nb(p[1])};{nb(p[0] - uy)};{nb(p[1] + ux)})')
            if compas:
                traits.append(f'cercle({nb(h[0])};{nb(h[1])};{nb(p[0])};{nb(p[1])})')
        traits.append(pt(*i))
    return '|'.join(traits)


N1_C = variation_u(
    'avec le **compas**. Les perpendiculaires à $d$ qui passent par $A$ et par $B$ sont déjà tracées.',
    'perpendiculaires', 'compas, point',
    ['**$A\'$ est sur la perpendiculaire à $d$ qui passe par $A$**, de l\'autre côté de $d$, à la '
     'même distance de $d$.',
     'On pique le compas là où cette perpendiculaire coupe $d$, on l\'ouvre jusqu\'à $A$, et le '
     'cercle recoupe la perpendiculaire en ' + coul("A'") + '. De même pour ' + coul("B'") + '.'],
    'Pique le compas sur $d$, au bon endroit, pour que les deux points soient à la même distance '
    'de $d$.')
S_N1 += [
    spec('(c) cas 1 : compas piqué au pied, points justes', 2, {'k': '1'}, 'correct', [trace_compas(1)]),
    spec('(c) cas 2 : compas piqué au pied, points justes', 2, {'k': '2'}, 'correct', [trace_compas(2)]),
    spec('(c) cas 3 : compas piqué au pied, points justes', 2, {'k': '3'}, 'correct', [trace_compas(3)]),
    spec('(c) erreur : points posés sans compas (à l\'œil)', 2, {'k': '1'}, 'incorrect', [trace_compas(1, oeil=True)]),
    spec('(c) erreur : cercles tracés, points oubliés', 2, {'k': '2'}, 'incorrect', [trace_compas(2, avec_points=False)]),
]

N1_D = variation_u(
    'avec l\'**équerre**. Les cercles tracés en pointillés ont leur centre sur $d$ ; l\'un passe '
    'par $A$, l\'autre par $B$.',
    'cercles', 'equerre, point',
    ['**Un cercle dont le centre est sur $d$ est son propre symétrique** : s\'il passe par $A$, il '
     'passe aussi par $A\'$.',
     'L\'équerre trace la perpendiculaire à $d$ qui passe par $A$ ; elle recoupe le cercle en '
     + coul("A'") + '. De même pour ' + coul("B'") + '.'],
    'Le symétrique de $A$ est à la fois sur ce cercle et sur la perpendiculaire à $d$ qui passe '
    'par $A$.')
S_N1 += [
    spec('(d) cas 1 : perpendiculaires à l\'équerre, points justes', 3, {'k': '1'}, 'correct', [trace_equerre(1)]),
    spec('(d) cas 2 : perpendiculaires à l\'équerre, points justes', 3, {'k': '2'}, 'correct', [trace_equerre(2)]),
    spec('(d) cas 3 : perpendiculaires à l\'équerre, points justes', 3, {'k': '3'}, 'correct', [trace_equerre(3)]),
    spec('(d) erreur : points posés sans l\'équerre (à l\'œil)', 3, {'k': '1'}, 'incorrect', [trace_equerre(1, oeil=True)]),
]

N1_E = variation_u(
    'avec l\'**équerre** et le **compas**.',
    None, 'equerre, compas, point',
    ['**L\'équerre** trace la perpendiculaire à $d$ qui passe par $A$ ; elle coupe $d$ en un point '
     '$H$.',
     '**Le compas**, piqué en $H$ et ouvert jusqu\'à $A$, reporte la même distance de l\'autre côté '
     'de $d$, sur la perpendiculaire : c\'est ' + coul("A'") + '. De même pour ' + coul("B'") + '.'],
    'Deux conditions : sur la perpendiculaire à $d$ qui passe par le point, et à la même distance '
    'de $d$. Quel instrument donne chacune ?')
S_N1 += [
    spec('(e) cas 1 : équerre puis compas, points justes', 4, {'k': '1'}, 'correct', [trace_equerre(1, compas=True)]),
    spec('(e) cas 2 : équerre puis compas, points justes', 4, {'k': '2'}, 'correct', [trace_equerre(2, compas=True)]),
    spec('(e) cas 3 : équerre puis compas, points justes', 4, {'k': '3'}, 'correct', [trace_equerre(3, compas=True)]),
    spec('(e) erreur : perpendiculaires seules, points posés à l\'œil au bon endroit', 4, {'k': '1'}, 'incorrect', [trace_equerre(1)]),
    spec('(e) erreur : points posés sans instrument', 4, {'k': '2'}, 'incorrect', [trace_equerre(2, oeil=True)]),
]

# --- (f) quadrillage : compléter un ensemble de points pour que d en soit un axe de symétrie.
# Cas : (fenêtre, m, q, étiquette de d, points [(nom, x, y)], noms des points sans symétrique,
# fonction image)
CAS_F = [
    ('0 ; 12 ; 0 ; 10', (6, 0), (6, 10), (6.4, 9.6),
     [('A', 3, 8), ('B', 9, 8), ('C', 6, 5), ('D', 4, 3), ('E', 10, 2), ('F', 1, 6)],
     ['D', 'E', 'F'], lambda x, y: (12 - x, y)),
    ('0 ; 12 ; 0 ; 10', (0, 5), (12, 5), (11.6, 5.4),
     [('A', 2, 7), ('B', 2, 3), ('C', 6, 5), ('D', 4, 8), ('E', 9, 1), ('F', 11, 6)],
     ['D', 'E', 'F'], lambda x, y: (x, 10 - y)),
    ('0 ; 12 ; 0 ; 10', (0, 0), (10, 10), (9.2, 9.6),
     [('A', 2, 7), ('B', 7, 2), ('C', 5, 5), ('D', 1, 4), ('E', 8, 10), ('F', 3, 8)],
     ['D', 'E', 'F'], lambda x, y: (y, x)),
]
FIG_F, VERIF_F = [], []
for fen, m, q, lab, pts, seuls, img in CAS_F:
    occupes = {(x, y) for _, x, y in pts}
    for nom, x, y in pts:
        i = img(x, y)
        assert (i in occupes) == (nom not in seuls), (nom, i)
    lignes = axe(m, q, lab) + [f'{nom} = point({x}, {y}, etiquette="haut")' for nom, x, y in pts]
    FIG_F.append((fen, '\n'.join(lignes), [f"point {s}' = symetrie({s}, axe=d)" for s in seuls]))

# Même fenêtre et mêmes points à placer (D', E', F') dans les trois cas : un seul en-tête
BLOC_F = a_completer('0 ; 12 ; 0 ; 10', ['grille: 1', 'outils: point'], FIG_F[0][2],
                     [selon_k([lignes for _, lignes, _ in FIG_F])])
assert all(v == FIG_F[0][2] and f == FIG_F[0][0] for f, _, v in FIG_F)
N1_F = variation(
    'Place les points qui manquent pour que la droite $d$ soit un **axe de symétrie** de cette '
    'figure : chaque point doit avoir son symétrique par rapport à $d$.\n\n' + BLOC_F,
    [var('k', '1..3')],
    [],
    ['**Un point et son symétrique** : de part et d\'autre de $d$, sur une perpendiculaire à $d$, '
     'à la même distance de $d$. On cherche, pour chaque point, si son symétrique est déjà là.',
     selon_k(['$A$ et $B$ sont symétriques ; $C$ est sur $d$, il est son propre symétrique. Il '
              'manque ' + texte_couleur('les symétriques de D, E et F') + '.',
              '$A$ et $B$ sont symétriques ; $C$ est sur $d$, il est son propre symétrique. Il '
              'manque ' + texte_couleur('les symétriques de D, E et F') + '.',
              '$A$ et $B$ sont symétriques ; $C$ est sur $d$, il est son propre symétrique. Il '
              'manque ' + texte_couleur('les symétriques de D, E et F') + '.'])],
    'Pour chaque point, cherche son symétrique de l\'autre côté de $d$ : s\'il n\'y est pas, '
    'place-le. Un point posé sur $d$ est son propre symétrique.',
)


def rep_f(k, retire=0, en_trop=None):
    _, _, _, _, pts, seuls, img = CAS_F[k - 1]
    pos = {nom: (x, y) for nom, x, y in pts}
    rep = [pt(*img(*pos[s])) for s in seuls]
    rep = rep[:len(rep) - retire]
    if en_trop:
        rep.append(pt(*en_trop))
    return '|'.join(rep)


S_N1 += [
    spec('(f) axe vertical : trois points justes', 5, {'k': '1'}, 'correct', [rep_f(1)]),
    spec('(f) axe horizontal : trois points justes', 5, {'k': '2'}, 'correct', [rep_f(2)]),
    spec('(f) axe sur une diagonale : trois points justes', 5, {'k': '3'}, 'correct', [rep_f(3)]),
    spec('(f) erreur : un point oublié', 5, {'k': '2'}, 'incorrect', [rep_f(2, retire=1)]),
    spec('(f) erreur : un point en trop, à côté de C', 5, {'k': '1'},
         'incorrect', [rep_f(1, en_trop=(7, 5))]),
]

N1 = modele(
    'Placer les symétriques de points',
    'Placer les symétriques de points par rapport à une droite : sur quadrillage (axe horizontal, '
    'vertical ou sur une diagonale, figure à compléter pour qu\'elle ait un axe de symétrie), puis '
    'sur papier uni au compas, à l\'équerre ou avec les deux ; pièges : le point décalé le long de '
    'l\'axe, la distance mal comptée, l\'axe oblique pris pour un axe vertical, le point placé à l\'œil',
    2, 240, [N1_A, N1_B, N1_C, N1_D, N1_E, N1_F], S_N1)


# =============================================================================================
# N2 — Propriétés de la symétrie axiale
# =============================================================================================
N2_A = variation(
    'Le segment $[A\'B\']$ est le symétrique du segment $[AB]$ par rapport à une droite $d$. '
    'On sait que $AB = {{eval:x/10;d}}~\\unit{cm}$.\n\nQuelle est la longueur du segment '
    '$[A\'B\']$ ?\n\n$A\'B\' = ?~\\unit{cm}$',
    [var('x', '20..90')],
    [case('{{eval:x/10;d}}',
          [erreur('{{eval:2*x/10;d}}', 'Le symétrique d\'un segment n\'est pas deux fois plus long : '
                  'la symétrie axiale conserve les longueurs.', 'Le double'),
           erreur('{{eval:x/20;d}}', 'Le symétrique d\'un segment n\'est pas deux fois plus court : '
                  'la symétrie axiale conserve les longueurs.', 'La moitié')])],
    ['**La symétrie axiale conserve les longueurs** : un segment et son symétrique ont la même '
     'longueur.',
     '$A\'B\' = AB = ' + couleur('{{eval:x/10;d}}~\\unit{cm}') + '$.'],
    'Plie la feuille le long de $d$ : $[AB]$ vient se poser exactement sur $[A\'B\']$.',
    ['x != 40'],
)
S_N2 = [
    spec('(a) AB = 4,7 cm', 0, {'x': 47}, 'correct', ['4{,}7']),
    spec('(a) AB = 6 cm', 0, {'x': 60}, 'correct', ['6']),
    spec('(a) erreur : le double', 0, {'x': 47}, 'incorrect', ['9{,}4'],
         'Le symétrique d\'un segment n\'est pas deux fois plus long : la symétrie axiale conserve '
         'les longueurs.'),
    spec('(a) erreur : la moitié', 0, {'x': 60}, 'incorrect', ['3']),
]

N2_B = variation(
    'Le triangle $DEF$ est le symétrique du triangle $ABC$ par rapport à une droite $d$ : $D$ est '
    'le symétrique de $A$, $E$ celui de $B$ et $F$ celui de $C$.\n\nOn sait que '
    '$AB = {{p}}~\\unit{cm}$, $BC = {{q}}~\\unit{cm}$ et $AC = {{r}}~\\unit{cm}$.\n\nQuelle est la '
    'longueur du côté $[EF]$ ?\n\n$EF = ?~\\unit{cm}$',
    [var('p', '3..9'), var('q', '3..9'), var('r', '3..9')],
    [case('{{q}}',
          [erreur('{{p}}', 'Tu as donné la longueur $AB$ : $E$ est le symétrique de $B$ et $F$ '
                  'celui de $C$, donc le côté $EF$ est le symétrique du côté $BC$.', 'Le côté [AB]'),
           erreur('{{r}}', 'Tu as donné la longueur $AC$ : $E$ est le symétrique de $B$ et $F$ '
                  'celui de $C$, donc le côté $EF$ est le symétrique du côté $BC$.', 'Le côté [AC]')])],
    ['$E$ est le symétrique de $B$ et $F$ celui de $C$ : **$[EF]$ est le symétrique de $[BC]$**.',
     'La symétrie axiale conserve les longueurs : $EF = BC = ' + couleur('{{q}}~\\unit{cm}') + '$.'],
    'Cherche de quels points $E$ et $F$ sont les symétriques : $[EF]$ est le symétrique de quel côté '
    'de $ABC$ ?',
    tous_distincts(['p', 'q', 'r']) + ['p < q + r', 'q < p + r', 'r < p + q'],
)
S_N2 += [
    spec('(b) EF = BC = 7', 1, {'p': 5, 'q': 7, 'r': 4}, 'correct', ['7']),
    spec('(b) erreur : AB', 1, {'p': 5, 'q': 7, 'r': 4}, 'incorrect', ['5'],
         'Tu as donné la longueur $AB$ : $E$ est le symétrique de $B$ et $F$ celui de $C$, '
         'donc le côté $EF$ est le symétrique du côté $BC$.'),
    spec('(b) erreur : AC', 1, {'p': 5, 'q': 7, 'r': 4}, 'incorrect', ['4']),
]

N2_C = variation(
    'Les points $D$, $E$ et $F$ sont les symétriques des points $A$, $B$ et $C$ par rapport à une '
    'droite $d$. On sait que $\\widehat{ABC} = {{g}}^{\\circ}$.\n\nQuelle est la mesure de l\'angle '
    '$\\widehat{DEF}$ ?\n\n$\\widehat{DEF} = ?^{\\circ}$',
    [var('g', '25..155')],
    [case('{{g}}',
          [erreur('{{eval:180-g}}', 'Un angle et son symétrique ne sont pas supplémentaires : la '
                  'symétrie axiale conserve les angles.', '180 − g')])],
    ['$\\widehat{DEF}$ est le symétrique de $\\widehat{ABC}$ : $D$, $E$, $F$ sont les symétriques '
     'de $A$, $B$, $C$, et le sommet $E$ celui du sommet $B$.',
     '**La symétrie axiale conserve les angles** : $\\widehat{DEF} = \\widehat{ABC} = '
     + couleur('{{g}}^{\\circ}') + '$.'],
    'Plie la feuille le long de $d$ : l\'angle $\\widehat{ABC}$ vient se poser sur lequel ?',
    ['g != 90'],
)
S_N2 += [
    spec('(c) angle de 38°', 2, {'g': 38}, 'correct', ['38']),
    spec('(c) erreur : 180 − g', 2, {'g': 38}, 'incorrect', ['142'],
         'Un angle et son symétrique ne sont pas supplémentaires : la symétrie axiale conserve les '
         'angles.'),
    spec('(c) angle de 125°', 2, {'g': 125}, 'correct', ['125']),
]

OPTIONS_D = [
    'Oui : la symétrie axiale conserve l\'alignement.',
    'Non : $A$, $B$ et $C$ ne sont pas alignés, et la symétrie axiale conserve l\'alignement.',
    'Non : la symétrie axiale retourne la figure.',
    'On ne peut pas savoir sans la figure.',
]
N2_D = variation(
    'Les points $A$, $B$ et $C$ {{if:k==0|sont alignés|ne sont pas alignés}}. Les points $D$, $E$ et '
    '$F$ sont leurs symétriques par rapport à une droite $d$.\n\nLes points $D$, $E$ et $F$ '
    'sont-ils alignés ?\n\n' + choix(OPTIONS_D, melanger=False),
    [var('k', '0..1')],
    [case('{{k}}')],
    ['**La symétrie axiale conserve l\'alignement** : le symétrique d\'une droite est une droite.',
     '{{if:k==0|$A$, $B$, $C$ sont sur une même droite, donc $D$, $E$, $F$ sont sur sa symétrique : '
     + texte_couleur('ils sont alignés') + '.|Si $D$, $E$, $F$ étaient alignés, leurs symétriques '
     '$A$, $B$, $C$ le seraient aussi : ' + texte_couleur('ils ne sont pas alignés') + '.}}'],
    'Le symétrique d\'une droite est-il une droite ?',
)
S_N2 += [
    spec('(d) alignés : oui', 3, {'k': 0}, 'correct', ['0']),
    spec('(d) erreur : alignés, on ne peut pas savoir', 3, {'k': 0}, 'incorrect', ['3']),
    spec('(d) pas alignés : non, avec la raison', 3, {'k': 1}, 'correct', ['1']),
    spec('(d) erreur : pas alignés, « la symétrie retourne la figure »', 3, {'k': 1}, 'incorrect', ['2']),
]

N2 = modele(
    'Propriétés de la symétrie axiale',
    'Utiliser la conservation des longueurs, des angles et de l\'alignement par une symétrie axiale : '
    'longueur d\'un segment image, côté d\'un triangle image, mesure d\'un angle image, alignement '
    'des images ; pièges : la mauvaise correspondance des sommets, le double, 180° − l\'angle',
    5, 60, [N2_A, N2_B, N2_C, N2_D], S_N2)


# =============================================================================================
# N3 — Nommer l'image d'un segment, d'une droite, d'un angle (bloc associer)
# =============================================================================================
# Axe vertical x = 0 ; A, B, C à gauche ; leurs images à droite, nommées sans primes. Deux jeux de
# noms (k) : k = 1 : A → G, B → E, C → F ; k = 2 : A → F, B → G, C → E.
POS = {'A': (-4, 3), 'B': (-1.5, 1), 'C': (-3, -2)}
JEUX = [{'A': 'G', 'B': 'E', 'C': 'F'}, {'A': 'F', 'B': 'G', 'C': 'E'}]
ET_G = {'A': 'haut-gauche', 'B': 'haut', 'C': 'bas-gauche'}
ET_D = {'A': 'haut-droite', 'B': 'haut', 'C': 'bas-droite'}


def figure_n3(jeu):
    lignes = ['m = point(0, -4, visible=faux)', 'q = point(0, 4, visible=faux)',
              'd = droite(m, q, trait="tirets", couleur="rouge")',
              'texte(0.35, 3.7, "d", dx=0, dy=0, ancre="centre")']
    for nom, (x, y) in POS.items():
        lignes.append(f'{nom} = point({x}, {y}, etiquette="{ET_G[nom]}")')
    for nom, (x, y) in POS.items():
        lignes.append(f'{jeu[nom]} = point({-x}, {y}, etiquette="{ET_D[nom]}")')
    lignes += ['polygone(A, B, C)', f'polygone({jeu["A"]}, {jeu["B"]}, {jeu["C"]})']
    return bloc('figure', 'fenetre: -5 ; 5 ; -3.5 ; 4.2',
                'description: Une droite d verticale ; à gauche le triangle ABC, à droite son '
                'symétrique, dont les sommets sont nommés par d\'autres lettres.', '---', *lignes)


def associer(lignes):
    return '````associer\n' + '\n'.join(lignes) + '\n````'


def selon_jeu(f):
    """Texte qui dépend du jeu de noms : f(jeu) pour k = 1 et k = 2."""
    return selon_k([f(j) for j in JEUX])


def nom(lettres, jeu):
    return ''.join(jeu[c] for c in lettres)


def variation_n3(consigne, paires, intrus, steps, hint):
    lignes = [f'- {e} -> {selon_jeu(lambda j, i=i: i(j))}' for e, i in paires]
    lignes.append(f'- -> {selon_jeu(intrus)}')
    return variation(
        'Les points ' + selon_jeu(lambda j: f'${j["A"]}$, ${j["B"]}$ et ${j["C"]}$') + ' sont les '
        'symétriques des points $A$, $B$ et $C$ par rapport à la droite $d$.\n\n'
        + selon_k([figure_n3(j) for j in JEUX]) + '\n\n' + consigne + '\n\n' + associer(lignes),
        [var('k', '1..2')], [], steps, hint)


N3_A = variation_n3(
    'Relie chaque segment et chaque droite à son symétrique. Une étiquette ne sert pas.',
    [('$[AB]$', lambda j: f'$[{nom("AB", j)}]$'), ('$(AB)$', lambda j: f'$({nom("AB", j)})$'),
     ('$(BC)$', lambda j: f'$({nom("BC", j)})$'), ('$[AC]$', lambda j: f'$[{nom("AC", j)}]$')],
    lambda j: f'$[{nom("BC", j)}]$',
    ['**Le symétrique d\'un segment est un segment, celui d\'une droite est une droite** : on garde '
     'les crochets ou les parenthèses, et on remplace chaque point par son symétrique.',
     selon_jeu(lambda j: f'$[AB]$ a pour symétrique $[{nom("AB", j)}]$, $(AB)$ la droite '
               f'$({nom("AB", j)})$, $(BC)$ la droite $({nom("BC", j)})$, $[AC]$ le segment '
               f'$[{nom("AC", j)}]$. Le segment $[{nom("BC", j)}]$ ne sert pas : on demandait la '
               f'droite $(BC)$.')],
    'Remplace chaque point par son symétrique, sans changer les crochets ni les parenthèses.',
)
N3_B = variation_n3(
    'Relie chaque demi-droite et l\'angle à son symétrique. Une étiquette ne sert pas.',
    [('$[AB)$', lambda j: f'$[{nom("AB", j)})$'), ('$[BA)$', lambda j: f'$[{nom("BA", j)})$'),
     ('$[BC)$', lambda j: f'$[{nom("BC", j)})$'),
     ('$\\widehat{ABC}$', lambda j: f'$\\widehat{{{nom("ABC", j)}}}$')],
    lambda j: f'$[{nom("CB", j)})$',
    ['**Pour une demi-droite, l\'ordre compte** : $[AB)$ part de $A$ ; son symétrique part du '
     'symétrique de $A$. Pour un angle, la lettre du milieu est le sommet.',
     selon_jeu(lambda j: f'$[AB)$ → $[{nom("AB", j)})$, $[BA)$ → $[{nom("BA", j)})$, $[BC)$ → '
               f'$[{nom("BC", j)})$, $\\widehat{{ABC}}$ → $\\widehat{{{nom("ABC", j)}}}$ (sommet '
               f'${j["B"]}$). La demi-droite $[{nom("CB", j)})$ part de ${j["C"]}$ : elle ne sert pas.')],
    'Une demi-droite part du point écrit à côté du crochet : par quel point part son symétrique ?',
)
N3_C = variation_n3(
    'Relie le triangle et chaque angle à son symétrique. Une étiquette ne sert pas.',
    [('le triangle $ABC$', lambda j: f'le triangle ${nom("ABC", j)}$'),
     ('$\\widehat{BAC}$', lambda j: f'$\\widehat{{{nom("BAC", j)}}}$'),
     ('$\\widehat{ACB}$', lambda j: f'$\\widehat{{{nom("ACB", j)}}}$')],
    # intrus : l'angle de sommet le symétrique de B (sommet faux pour BAC et ACB)
    lambda j: f'$\\widehat{{{nom("ABC", j)}}}$',
    ['**Le symétrique d\'un angle a pour sommet le symétrique du sommet** : la lettre du milieu.',
     selon_jeu(lambda j: f'Le triangle $ABC$ a pour symétrique le triangle ${nom("ABC", j)}$ ; '
               f'$\\widehat{{BAC}}$ (sommet $A$) → $\\widehat{{{nom("BAC", j)}}}$ (sommet ${j["A"]}$) ; '
               f'$\\widehat{{ACB}}$ (sommet $C$) → $\\widehat{{{nom("ACB", j)}}}$ (sommet ${j["C"]}$).')],
    'Commence par le sommet de chaque angle : de quel point est-il le symétrique ?',
)
# Les réponses d'un associer sont les positions AFFICHÉES des étiquettes (mélangées au tirage,
# le même ordre pour des variables fixées) : relevées sur l'instance de la spec
# (generateInstanceWithFixedVariables), le 2026-11-29.
S_N3 = []
for k in ('1', '2'):
    S_N3 += [
        spec(f'(a) k = {k} : segments et droites', 0, {'k': k}, 'correct', ['4', '0', '1', '2']),
        spec(f'(b) k = {k} : demi-droites et angle', 1, {'k': k}, 'correct', ['4', '0', '1', '2']),
        spec(f'(c) k = {k} : triangle et angles', 2, {'k': k}, 'correct', ['3', '0', '1']),
    ]
S_N3 += [
    spec('(a) erreur : segment et droite échangés', 0, {'k': '1'}, 'incorrect', ['0', '4', '1', '2']),
    spec('(a) erreur : le segment [EF] pour la droite (BC)', 0, {'k': '1'}, 'incorrect', ['4', '0', '3', '2']),
    spec('(b) erreur : ordre des lettres inversé', 1, {'k': '1'}, 'incorrect', ['0', '4', '1', '2']),
    spec('(b) erreur : l\'intrus [FE) pour [BC)', 1, {'k': '1'}, 'incorrect', ['4', '0', '3', '2']),
    spec('(c) erreur : sommet faux pour l\'angle BAC', 2, {'k': '1'}, 'incorrect', ['3', '2', '1']),
]

N3 = modele(
    'Nommer l\'image d\'une figure par une symétrie axiale',
    'Associer un segment, une droite, une demi-droite, un angle ou un triangle à son symétrique par '
    'rapport à une droite, les images étant nommées par d\'autres lettres ; pièges : crochets et '
    'parenthèses, ordre des lettres d\'une demi-droite, sommet d\'un angle',
    4, 120, [N3_A, N3_B, N3_C], S_N3)


# =============================================================================================
# N4 — Retrouver l'image d'une figure dans un pavage
# =============================================================================================

def grille_carres(axes, haut=False):
    """Carrés 4 × 4 de côté 2, numérotés de 1 (en haut à gauche) à 16, et les axes demandés.
    `haut` : numéro en haut de la pièce (les diagonales passent par le centre des pièces)."""
    lignes = []
    for t in range(5):
        lignes += [f'h{t}a = point(0, {2*t}, visible=faux)', f'h{t}b = point(8, {2*t}, visible=faux)',
                   f'segment(h{t}a, h{t}b)',
                   f'v{t}a = point({2*t}, 0, visible=faux)', f'v{t}b = point({2*t}, 8, visible=faux)',
                   f'segment(v{t}a, v{t}b)']
    for q in range(4):
        for p in range(4):
            lignes.append(f'texte({2*p+1}, {2*q+(1.55 if haut else 1)}, "{4*(3-q)+p+1}", dx=0, dy=0, ancre="centre")')
    for i, (m, q, lab, txt) in enumerate(axes):
        lignes += [f'a{i}m = point({m[0]}, {m[1]}, visible=faux)', f'a{i}q = point({q[0]}, {q[1]}, visible=faux)',
                   f'droite(a{i}m, a{i}q, trait="tirets", couleur="rouge", epaisseur=2)',
                   f'texte({lab[0]}, {lab[1]}, "{txt}", dx=0, dy=0, ancre="centre")']
    return lignes


NUM = '4*(3-q)+p+1'


def num(pp, qq):
    return f'4*(3-({qq}))+({pp})+1'


def dans(pp, qq):
    return [f'{pp} >= 0', f'{pp} <= 3', f'{qq} >= 0', f'{qq} <= 3']


def n_py(p, q):
    return 4 * (3 - q) + p + 1


# --- (a) axe vertical d (x = 2cx) et horizontal d' (y = 2cy) ; on demande l'image par l'un (a)
AXES_A = [('{{eval:2*cx}}, -0.6', '{{eval:2*cx}}, 8.6', '{{eval:2*cx+0.3}}, 8.8', 'd'),
          ('-0.6, {{eval:2*cy}}', '8.6, {{eval:2*cy}}', '8.8, {{eval:2*cy+0.3}}', "d'")]


def grille_axes_txt(axes, haut=False):
    """Comme grille_carres, mais les coordonnées des axes sont des textes à variables."""
    lignes = grille_carres([], haut)
    for i, (m, q, lab, txt) in enumerate(axes):
        lignes += [f'a{i}m = point({m}, visible=faux)', f'a{i}q = point({q}, visible=faux)',
                   f'droite(a{i}m, a{i}q, trait="tirets", couleur="rouge", epaisseur=2)',
                   f'texte({lab}, "{txt}", dx=0, dy=0, ancre="centre")']
    return lignes


def figure_txt(axes, description, haut=False):
    return bloc('figure', 'fenetre: -1 ; 9.4 ; -1 ; 9.4',
                'description: Pavage de 16 carrés numérotés de 1 à 16, ligne par ligne depuis le haut '
                'à gauche ; ' + description, '---', *grille_axes_txt(axes, haut))


IMG_V = num('2*cx-1-p', 'q')
IMG_H = num('p', '2*cy-1-q')
# glissée : la pièce translatée de l'autre côté de l'axe, de cx colonnes (ou cy lignes)
GL_V = num('p+cx*(1-2*floor(p/cx))', 'q')
GL_H = num('p', 'q+cy*(1-2*floor(q/cy))')
REP_A = f'(1-a)*({IMG_V})+a*({IMG_H})'
AUTRE_A = f'(1-a)*({IMG_H})+a*({IMG_V})'
GL_A = f'(1-a)*({GL_V})+a*({GL_H})'
E_AUTRE = ('Tu as pris le symétrique par rapport à l\'autre droite : relis le nom de l\'axe.',
           'L\'autre axe')
E_GLISSE = ('Tu as fait glisser la pièce de l\'autre côté de l\'axe : son symétrique est à la même '
            'distance de l\'axe, la pièce la plus proche de l\'axe reste la plus proche.', 'Pièce glissée')

N4_A = variation(
    'Quelle pièce est le symétrique de la pièce n° ${{eval:' + NUM + '}}$ par rapport à la droite '
    '${{if:a==0|d|d\'}}$ ?\n\n'
    + figure_txt(AXES_A, 'une droite verticale d et une droite horizontale d\', sur des lignes du '
                 'pavage.') + '\n\nPièce n° $?$',
    [var('a', '0..1'), var('cx', '1..3'), var('cy', '1..3'), var('p', '0..3'), var('q', '0..3')],
    [case('{{eval:' + REP_A + '}}', [erreur('{{eval:' + AUTRE_A + '}}', *E_AUTRE),
                                     erreur('{{eval:' + GL_A + '}}', *E_GLISSE)])],
    ['La droite ${{if:a==0|d|d\'}}$ est {{if:a==0|verticale|horizontale}} : le symétrique de la pièce '
     'est sur la même {{if:a==0|ligne|colonne}}, de l\'autre côté de la droite, **à la même distance**.',
     'C\'est la pièce n° ' + coul('{{eval:' + REP_A + '}}') + '.'],
    'Compte les pièces entre la pièce et la droite : son symétrique en a autant de l\'autre côté.',
    dans('2*cx-1-p', 'q') + dans('p', '2*cy-1-q') + dans('p+cx*(1-2*floor(p/cx))', 'q')
    + dans('p', 'q+cy*(1-2*floor(q/cy))')
    + tous_distincts([f'({REP_A})', f'({AUTRE_A})', f'({GL_A})']),
)
# cx = 2, cy = 2 : d : x = 4, d' : y = 4. Pièce p = 0, q = 3 (n° 1).
# Par d : p' = 3 → n° 4 ; par d' : q' = 0 → n° 13 ; glissée par d : p = 2 → n° 3.
VA4 = {'a': 0, 'cx': 2, 'cy': 2, 'p': 0, 'q': 3}
assert (n_py(0, 3), n_py(3, 3), n_py(0, 0), n_py(2, 3)) == (1, 4, 13, 3)
S_N4 = [
    spec('(a) par d : pièce 1 → 4', 0, VA4, 'correct', ['4']),
    spec('(a) erreur : par d\' (13)', 0, VA4, 'incorrect', ['13'], E_AUTRE[0]),
    spec('(a) erreur : glissée (3)', 0, VA4, 'incorrect', ['3'], E_GLISSE[0]),
    spec('(a) par d\' : pièce 1 → 13', 0, {**VA4, 'a': 1}, 'correct', ['13']),
]

# --- (b) axes sur les diagonales : d : y = x, d' : y = 8 − x
IMG_D1 = num('q', 'p')
IMG_D2 = num('3-q', '3-p')
VERT = num('3-p', 'q')
REP_B = f'(1-a)*({IMG_D1})+a*({IMG_D2})'
AUTRE_B = f'(1-a)*({IMG_D2})+a*({IMG_D1})'
AXES_B = [('-0.6, -0.6', '8.6, 8.6', '8.9, 8.5', 'd'), ('-0.6, 8.6', '8.6, -0.6', '-0.3, 9.1', "d'")]
E_VERT = ('Tu as pris le symétrique par rapport à une droite verticale : ici, l\'axe est une '
          'diagonale du pavage.', 'Axe vertical')
N4_B = variation(
    'Quelle pièce est le symétrique de la pièce n° ${{eval:' + NUM + '}}$ par rapport à la droite '
    '${{if:a==0|d|d\'}}$ ?\n\n'
    + figure_txt(AXES_B, 'les deux diagonales du grand carré, d qui monte et d\' qui descend.',
                 haut=True)
    + '\n\nPièce n° $?$',
    [var('a', '0..1'), var('p', '0..3'), var('q', '0..3')],
    [case('{{eval:' + REP_B + '}}', [erreur('{{eval:' + AUTRE_B + '}}', *E_AUTRE),
                                     erreur('{{eval:' + VERT + '}}', *E_VERT)])],
    ['La droite ${{if:a==0|d|d\'}}$ suit une diagonale : le symétrique d\'une pièce carrée est la '
     'pièce carrée de l\'autre côté de la diagonale, à la même distance, en suivant l\'autre '
     'diagonale.',
     'C\'est la pièce n° ' + coul('{{eval:' + REP_B + '}}') + '.'],
    'Plie le pavage le long de la diagonale : sur quelle pièce la pièce vient-elle se poser ?',
    tous_distincts([f'({REP_B})', f'({AUTRE_B})', f'({VERT})', f'({NUM})']),
)
# p = 0, q = 2 (n° 5) : par d → (2 ; 0) n° 15 ; par d' → (1 ; 3) n° 2 ; verticale → (3 ; 2) n° 8
assert (n_py(0, 2), n_py(2, 0), n_py(1, 3), n_py(3, 2)) == (5, 15, 2, 8)
VB4 = {'a': 0, 'p': 0, 'q': 2}
S_N4 += [
    spec('(b) par d : pièce 5 → 15', 1, VB4, 'correct', ['15']),
    spec('(b) erreur : par d\' (2)', 1, VB4, 'incorrect', ['2'], E_AUTRE[0]),
    spec('(b) erreur : axe vertical (8)', 1, VB4, 'incorrect', ['8'], E_VERT[0]),
    spec('(b) par d\' : pièce 5 → 2', 1, {**VB4, 'a': 1}, 'correct', ['2']),
]


# --- (c) pavage de triangles équilatéraux (hexagone de 24 triangles), axe sur une ligne du pavage
def triangles_hexagone():
    h = math.sqrt(3)

    def sommet(a, b):
        return (2 * a + b, b * h)

    def dans_hex(p):
        x, y = p
        return abs(y) <= 2 * h + 1e-9 and abs(h * x) + abs(y) <= 4 * h + 1e-9

    tris = []
    for a in range(-5, 6):
        for b in range(-3, 4):
            for t in (((a, b), (a + 1, b), (a, b + 1)), ((a + 1, b), (a + 1, b + 1), (a, b + 1))):
                pts = [sommet(*u) for u in t]
                if all(dans_hex(p) for p in pts):
                    tris.append(pts)
    centres = [(sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3) for t in tris]
    ordre = sorted(range(len(tris)), key=lambda k: (-math.floor(centres[k][1] / h), round(centres[k][0], 3)))
    return [tris[k] for k in ordre], [centres[k] for k in ordre]


TRIS, CENTRES = triangles_hexagone()
assert len(TRIS) == 24


def cherche(x, y):
    for k, (u, v) in enumerate(CENTRES):
        if abs(u - x) < 1e-6 and abs(v - y) < 1e-6:
            return k + 1
    raise ValueError((x, y))


def image_reflet(n_, theta):
    x, y = CENTRES[n_ - 1]
    c, s = math.cos(math.radians(2 * theta)), math.sin(math.radians(2 * theta))
    return cherche(x * c + y * s, x * s - y * c)


def image_centrale(n_):
    x, y = CENTRES[n_ - 1]
    return cherche(-x, -y)


def figure_triangles(theta):
    aretes = set()
    for t in TRIS:
        for p, q in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            aretes.add(tuple(sorted([(round(p[0], 4), round(p[1], 4)), (round(q[0], 4), round(q[1], 4))])))
    lignes = []
    for i, (p, q) in enumerate(sorted(aretes)):
        lignes += [f'e{i}a = point({p[0]}, {p[1]}, visible=faux)', f'e{i}b = point({q[0]}, {q[1]}, visible=faux)',
                   f'segment(e{i}a, e{i}b)']
    for k, (x, y) in enumerate(CENTRES):
        lignes.append(f'texte({round(x, 3)}, {round(y, 3)}, "{k + 1}", dx=0, dy=0, ancre="centre")')
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    lignes += [f'am = point({round(-4.4 * c, 4)}, {round(-4.4 * s, 4)}, visible=faux)',
               f'aq = point({round(4.4 * c, 4)}, {round(4.4 * s, 4)}, visible=faux)',
               'droite(am, aq, trait="tirets", couleur="rouge", epaisseur=2)',
               f'texte({round(4.4 * c + 0.3, 3)}, {round(4.4 * s + 0.15, 3)}, "d", dx=0, dy=0, ancre="centre")']
    return bloc('figure', 'fenetre: -4.9 ; 4.9 ; -4.6 ; 4.6',
                'description: Hexagone régulier découpé en 24 triangles équilatéraux numérotés de 1 à '
                '24, rangée par rangée depuis le haut, de gauche à droite ; une droite d suit une ligne '
                'du pavage et passe par le centre.', '---', *lignes)


# (pièce, angle de l'axe en degrés) : l'axe suit une ligne du pavage passant par le centre
CONFIGS_C = [(2, 0), (9, 60), (3, 120), (18, 0), (14, 60), (22, 120)]
PIECES_C = [p for p, _ in CONFIGS_C]
IMAGES_C = [image_reflet(p, t) for p, t in CONFIGS_C]
CENTRALES_C = [image_centrale(p) for p, _ in CONFIGS_C]
for p, i, c in zip(PIECES_C, IMAGES_C, CENTRALES_C):
    assert len({p, i, c}) == 3, (p, i, c)
E_CENTRE = ('Tu as fait un demi-tour autour du centre de l\'hexagone : le symétrique par rapport à '
            '$d$ est de l\'autre côté de $d$, en face, à la même distance.', 'Demi-tour')
N4_C = variation(
    'Quelle pièce est le symétrique de la pièce n° $' + selon_k(PIECES_C) + '$ par rapport à la '
    'droite $d$ ?\n\n' + selon_k([figure_triangles(t) for _, t in CONFIGS_C]) + '\n\nPièce n° $?$',
    [var('k', '1..6')],
    [case(selon_k(IMAGES_C), [erreur(selon_k(CENTRALES_C), *E_CENTRE)])],
    ['Le symétrique de la pièce est de l\'autre côté de $d$, à la même distance de $d$ : on plie le '
     'pavage le long de $d$, la pièce vient se poser sur son symétrique.',
     'C\'est la pièce n° ' + coul(selon_k(IMAGES_C)) + '.'],
    'Plie le pavage le long de $d$ : sur quel triangle la pièce vient-elle se poser ?',
)
S_N4 += [spec(f'(c) k = {k + 1} : pièce {PIECES_C[k]} → {IMAGES_C[k]}', 2, {'k': k + 1}, 'correct',
              [str(IMAGES_C[k])]) for k in range(6)]
S_N4 += [spec(f'(c) erreur : demi-tour ({CENTRALES_C[0]})', 2, {'k': 1}, 'incorrect', [str(CENTRALES_C[0])],
              E_CENTRE[0])]

# --- (d) deux symétries de suite : par d (verticale, x = 2cx), puis par d' (horizontale, y = 2cy)
DEUX = num('2*cx-1-p', '2*cy-1-q')
E_PREMIERE = ('Tu t\'es arrêté après la première symétrie : il faut ensuite prendre le symétrique de '
              'cette pièce par rapport à $d\'$.', 'Une seule symétrie')
E_SECONDE = ('Tu as fait seulement la symétrie par rapport à $d\'$ : commence par celle par rapport '
             'à $d$.', 'Seconde seule')
N4_D = variation(
    'On prend le symétrique de la pièce n° ${{eval:' + NUM + '}}$ par rapport à la droite $d$, puis '
    'le symétrique de la pièce obtenue par rapport à la droite $d\'$.\n\nSur quelle pièce '
    'arrive-t-on ?\n\n'
    + figure_txt(AXES_A, 'une droite verticale d et une droite horizontale d\', sur des lignes du '
                 'pavage.') + '\n\nPièce n° $?$',
    [var('cx', '1..3'), var('cy', '1..3'), var('p', '0..3'), var('q', '0..3')],
    [case('{{eval:' + DEUX + '}}', [erreur('{{eval:' + IMG_V + '}}', *E_PREMIERE),
                                    erreur('{{eval:' + IMG_H + '}}', *E_SECONDE)])],
    ['**Par rapport à $d$** : la pièce n° ${{eval:' + NUM + '}}$ a pour symétrique la pièce n° '
     '${{eval:' + IMG_V + '}}$, sur la même ligne, de l\'autre côté de $d$.',
     '**Par rapport à $d\'$** : la pièce n° ${{eval:' + IMG_V + '}}$ a pour symétrique la pièce n° '
     + coul('{{eval:' + DEUX + '}}') + ', sur la même colonne, de l\'autre côté de $d\'$.'],
    'Fais les deux symétries l\'une après l\'autre : note la pièce obtenue après la première.',
    dans('2*cx-1-p', '2*cy-1-q') + dans('2*cx-1-p', 'q') + dans('p', '2*cy-1-q')
    + tous_distincts([f'({DEUX})', f'({IMG_V})', f'({IMG_H})']),
)
# cx = 2, cy = 2, pièce p = 0, q = 3 (n° 1) : par d → n° 4, puis par d' → (3 ; 0) n° 16 ; d' seule → 13
VD4 = {'cx': 2, 'cy': 2, 'p': 0, 'q': 3}
assert n_py(3, 0) == 16
S_N4 += [
    spec('(d) pièce 1 → 4 → 16', 3, VD4, 'correct', ['16']),
    spec('(d) erreur : première symétrie seulement (4)', 3, VD4, 'incorrect', ['4'], E_PREMIERE[0]),
    spec('(d) erreur : seconde seule (13)', 3, VD4, 'incorrect', ['13'], E_SECONDE[0]),
]

N4 = modele(
    'Retrouver l\'image d\'une figure dans un pavage',
    'Dans un pavage aux pièces numérotées (carrés, triangles équilatéraux), trouver le symétrique '
    'd\'une pièce par rapport à une droite du pavage, horizontale, verticale ou sur une diagonale, '
    'ou après deux symétries de suite ; pièges : la pièce glissée, l\'autre axe, une seule symétrie',
    4, 90, [N4_A, N4_B, N4_C, N4_D], S_N4)


ecrire('n1-placer-les-symetriques-de-points', N1)
ecrire('n2-proprietes-de-la-symetrie-axiale', N2)
ecrire('n3-nommer-l-image-d-une-figure', N3)
ecrire('n4-image-d-une-figure-dans-un-pavage', N4)
