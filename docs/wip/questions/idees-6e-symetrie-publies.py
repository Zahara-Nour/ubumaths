"""Ajoute les variations validées au modèle publié 59694d66 « Construire le symétrique d'une
figure » (6-180), exporté de prod dans scripts/questions/idees-6e-symetrie-publies/ (chantier
idees-6e-symetrie).

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-symetrie/idees-6e-symetrie-progress.md), fiche F1 :
- (d) papier uni, axe oblique, perpendiculaires à d par A, B, C tracées en pointillés : on reporte
  les distances au compas. `symetrique A ; B ; C par d` : seuls les côtés du triangle sont à
  transformer, pas les perpendiculaires d'aide ;
- (e) quadrillage, axe sur une diagonale du quadrillage, triangle que l'axe coupe.

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case figure ne porte pas d'erreurs prévues : les erreurs typiques sont
des specs refusées, le juge écrit son propre message.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-symetrie-publies.py scripts/questions/idees-6e-symetrie-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'59694d66': (3, 13)}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, steps, hint):
    return {'statement': statement, 'variables': variables, 'correction': {'steps': steps},
            'hint': hint}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon_k(textes):
    """{{if:k==1|t1|{{if:k==2|t2|t3}}}} (k de 1 à len(textes))."""
    texte = textes[-1]
    for i in range(len(textes) - 2, -1, -1):
        texte = '{{if:k==' + str(i + 1) + '|' + textes[i] + '|' + texte + '}}'
    return texte


def reflet(p, m, q):
    """Symétrique de p par rapport à la droite (mq)."""
    ux, uy = q[0] - m[0], q[1] - m[1]
    t = ((p[0] - m[0]) * ux + (p[1] - m[1]) * uy) / (ux * ux + uy * uy)
    hx, hy = m[0] + t * ux, m[1] + t * uy
    return (2 * hx - p[0], 2 * hy - p[1])


def pied(p, m, q):
    ux, uy = q[0] - m[0], q[1] - m[1]
    t = ((p[0] - m[0]) * ux + (p[1] - m[1]) * uy) / (ux * ux + uy * uy)
    return (m[0] + t * ux, m[1] + t * uy)


def n(x):
    """Nombre pour une réponse de spec (comme le fait l'écran : flottant brut)."""
    return repr(round(x, 12)).rstrip('0').rstrip('.') if '.' in repr(round(x, 12)) else repr(x)


def segments(points):
    """Côtés du polygone fermé passant par les points, dans l'ordre."""
    traits = []
    for i, a in enumerate(points):
        b = points[(i + 1) % len(points)]
        traits.append(f'segment({n(a[0])};{n(a[1])};{n(b[0])};{n(b[1])})')
    return traits


def dans(p, fenetre):
    x0, x1, y0, y1 = fenetre
    return x0 + 0.3 <= p[0] <= x1 - 0.3 and y0 + 0.3 <= p[1] <= y1 - 0.3


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


FENETRE = (0, 12, 0, 9)

# =============================================================================================
# (d) — papier uni, axe oblique, perpendiculaires d'aide en pointillés, report au compas
# =============================================================================================
# (m, q, étiquette de d, A, B, C, étiquettes)
CAS_D = [
    ((1, 0.5), (11, 8), (10.3, 7.9), (3, 5.5), (4.5, 8), (5, 5.5), ('gauche', 'haut', 'droite')),
    ((1, 8), (11, 3), (10.6, 3.6), (4.5, 2.5), (7.5, 1.5), (6, 4), ('gauche', 'bas', 'haut')),
    ((3, 0.5), (9, 8.5), (8.3, 8.4), (2, 4.5), (4, 7.5), (1.5, 7.5), ('bas', 'haut-droite', 'gauche')),
]
FIGURES_D = []
for m, q, lab, a, b, c, et in CAS_D:
    for p in (a, b, c):
        assert dans(reflet(p, m, q), FENETRE), (p, reflet(p, m, q))
    FIGURES_D.append('\n'.join([
        f'm = point({m[0]}, {m[1]}, visible=faux)',
        f'q = point({q[0]}, {q[1]}, visible=faux)',
        'd = droite(m, q, trait="tirets", couleur="rouge")',
        f'texte({lab[0]}, {lab[1]}, "d", dx=0, dy=0, ancre="centre")',
        f'A = point({a[0]}, {a[1]}, etiquette="{et[0]}")',
        f'B = point({b[0]}, {b[1]}, etiquette="{et[1]}")',
        f'C = point({c[0]}, {c[1]}, etiquette="{et[2]}")',
        'polygone(A, B, C)',
        'perpendiculaire(A, d, trait="pointilles", couleur="gris")',
        'perpendiculaire(B, d, trait="pointilles", couleur="gris")',
        'perpendiculaire(C, d, trait="pointilles", couleur="gris")',
    ]))

F1_D = variation(
    'Construis le symétrique du triangle $ABC$ par rapport à la droite $d$. Les perpendiculaires '
    'à $d$ qui passent par $A$, $B$ et $C$ sont déjà tracées : reporte les distances au **compas**.'
    '\n\n```figure-a-completer\nfenetre: 0 ; 12 ; 0 ; 9\noutils: segment, compas\n'
    'verifier: symetrique A ; B ; C par d\n---\n' + selon_k(FIGURES_D) + '\n```',
    [var('k', '1..3')],
    ['**Le symétrique de $A$ est sur la perpendiculaire à $d$ qui passe par $A$**, de l\'autre '
     'côté de $d$, à la même distance de $d$.',
     'On pique le compas là où cette perpendiculaire coupe $d$, on l\'ouvre jusqu\'à $A$, et le '
     'cercle recoupe la perpendiculaire en $' + couleur("A'") + '$. De même pour $B$ et $C$.',
     'On relie $A\'$, $B\'$ et $C\'$ : le triangle est retourné, pas glissé.'],
    'Où le compas doit-il être piqué pour que $A$ et son symétrique soient à la même distance de '
    '$d$ ?',
)


def trace_d(k, cercles=True, glisse=False, manque=False):
    m, q, _, a, b, c, _ = CAS_D[k - 1]
    images = [reflet(p, m, q) for p in (a, b, c)]
    if glisse:
        # la figure glissée le long de l'axe : translatée, pas retournée
        ux, uy = q[0] - m[0], q[1] - m[1]
        lg = (ux * ux + uy * uy) ** 0.5
        images = [(p[0] + 3 * ux / lg, p[1] + 3 * uy / lg) for p in (a, b, c)]
    traits = []
    if cercles:
        for p in (a, b, c):
            h = pied(p, m, q)
            traits.append(f'cercle({n(h[0])};{n(h[1])};{p[0]};{p[1]})')
    cotes = segments(images)
    if manque:
        cotes = cotes[:2]
    return '|'.join(traits + cotes)


SPECS_F1_D = [
    spec('Perpendiculaires données, cas 1 : cercles et côtés', 3, {'k': '1'}, 'correct', [trace_d(1)]),
    spec('Perpendiculaires données, cas 2 : côtés seuls', 3, {'k': '2'}, 'correct', [trace_d(2, cercles=False)]),
    spec('Perpendiculaires données, cas 3 : cercles et côtés', 3, {'k': '3'}, 'correct', [trace_d(3)]),
    spec('Erreur : triangle glissé le long de l\'axe', 3, {'k': '1'}, 'incorrect', [trace_d(1, cercles=False, glisse=True)]),
    spec('Erreur : un côté manque', 3, {'k': '2'}, 'incorrect', [trace_d(2, manque=True)]),
]

# =============================================================================================
# (e) — quadrillage, axe sur une diagonale du quadrillage, triangle coupé par l'axe
# =============================================================================================
# (m, q, étiquette de d, sommets, image d'un nœud)
CAS_E = [
    ((1, 0), (10, 9), (9.32, 7.92), [(3, 5), (7, 3), (6, 8)], lambda x, y: (y + 1, x - 1)),
    ((0, 9), (9, 0), (1.32, 7.92), [(2, 3), (5, 6), (7, 1)], lambda x, y: (9 - y, 9 - x)),
    ((0, 0), (9, 9), (8.32, 7.92), [(2, 6), (6, 4), (3, 1)], lambda x, y: (y, x)),
]
FIGURES_E = []
for m, q, lab, pts, img in CAS_E:
    for p in pts:
        assert img(*p) == tuple(round(v, 9) for v in reflet(p, m, q)), (p, img(*p))
        assert dans(img(*p), FENETRE), img(*p)
    lignes = [f'm = point({m[0]}, {m[1]}, visible=faux)', f'q = point({q[0]}, {q[1]}, visible=faux)',
              'd = droite(m, q, trait="tirets", couleur="rouge")',
              f'texte({lab[0]}, {lab[1]}, "d", dx=0, dy=0, ancre="centre")']
    for i, p in enumerate(pts):
        lignes.append(f'p{i} = point({p[0]}, {p[1]}, visible=faux)')
    for i in range(len(pts)):
        lignes.append(f'segment(p{i}, p{(i + 1) % len(pts)}, epaisseur=3)')
    FIGURES_E.append('\n'.join(lignes))

F1_E = variation(
    'Construis le symétrique de la figure par rapport à la droite $d$. La droite $d$ coupe la '
    'figure : son symétrique la coupe aussi.\n\n'
    '```figure-a-completer\nfenetre: 0 ; 12 ; 0 ; 9\ngrille: 1\nverifier: symetrique par d\n---\n'
    + selon_k(FIGURES_E) + '\n```',
    [var('k', '1..3')],
    ['**Chaque sommet a son symétrique**, même celui qui est de l\'autre côté de $d$ : on compte '
     'les carreaux **en diagonale**, perpendiculairement à $d$, et on reporte la même distance de '
     'l\'autre côté.',
     'Le point où un côté coupe $d$ est son propre symétrique : l\'image du côté passe aussi par '
     'lui. On relie les symétriques des sommets dans le même ordre : la figure est '
     '$' + couleur('\\text{retournée}') + '$ autour de $d$.'],
    'Traite les sommets un par un, de quelque côté de $d$ qu\'ils soient.',
)


def trace_e(k, glisse=False, moitie=False):
    m, q, _, pts, img = CAS_E[k - 1]
    images = [img(*p) for p in pts]
    if glisse:
        ux, uy = (q[0] - m[0]) // 9, (q[1] - m[1]) // 9
        images = [(p[0] + 2 * ux, p[1] + 2 * uy) for p in pts]
    cotes = segments(images)
    if moitie:
        cotes = cotes[:1]
    return '|'.join(cotes)


SPECS_F1_E = [
    spec('Triangle coupé par l\'axe, cas 1 : juste', 4, {'k': '1'}, 'correct', [trace_e(1)]),
    spec('Triangle coupé par l\'axe, cas 2 : juste', 4, {'k': '2'}, 'correct', [trace_e(2)]),
    spec('Triangle coupé par l\'axe, cas 3 : juste', 4, {'k': '3'}, 'correct', [trace_e(3)]),
    spec('Erreur : triangle glissé le long de l\'axe', 4, {'k': '1'}, 'incorrect', [trace_e(1, glisse=True)]),
    spec('Erreur : un seul côté tracé', 4, {'k': '2'}, 'incorrect', [trace_e(2, moitie=True)]),
]

ajouter('59694d66', [F1_D, F1_E], SPECS_F1_D + SPECS_F1_E)
print('Variations ajoutées : 59694d66 +2')
