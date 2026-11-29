"""Ajoute les variations validées à quatre modèles publiés, exportés de prod dans
scripts/questions/idees-6e-triangles-publies/ (chantier idees-6e-triangles) :

- f06e45e8 « Construire un triangle » (6-173) : F1 (a, b, c) triangle isocèle, équilatéral,
  rectangle d'après un croquis codé ; F2 (d) un côté et deux angles adjacents dont un obtus ;
- e4b77481 « Les angles des triangles particuliers » (6-174) : F3 la nature d'après deux angles ;
  F4 (e) l'angle de 45° du triangle rectangle isocèle, (f) la somme des angles aigus ;
- 7a3e2bc9 « Calculer un angle d'un triangle » (6-176) : F5 (d) un angle obtus donné, (e) un
  angle aigu multiple de l'autre dans un triangle rectangle ;
- 4a86db27 « Distance entre deux points » (6-160) : F6 le plus court chemin (égal, détour, recul).

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-triangles/idees-6e-triangles-progress.md).

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case figure ou choix ne porte pas d'erreurs prévues : les erreurs
typiques sont des specs refusées (le juge de la figure écrit son propre message).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-triangles-publies.py scripts/questions/idees-6e-triangles-publies
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'f06e45e8': (8, 41), 'e4b77481': (4, 10), '7a3e2bc9': (3, 8), '4a86db27': (3, 7)}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, steps, hint, blanks=None, conditions=None):
    v = {}
    if blanks is not None:
        v['blanks'] = blanks
    v['statement'] = statement
    v['variables'] = variables
    if conditions:
        v['conditions'] = conditions
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon(nom, textes):
    """{{if:nom==1|t1|{{if:nom==2|t2|t3}}}} (nom de 1 à len(textes))."""
    texte = textes[-1]
    for i in range(len(textes) - 2, -1, -1):
        texte = '{{if:' + nom + '==' + str(i + 1) + '|' + textes[i] + '|' + texte + '}}'
    return texte


def choisir(nom, valeurs):
    """Expression eval qui vaut valeurs[i] quand nom == i + 1."""
    termes = [f'({v})*(1-min(abs({nom}-{i + 1}),1))' for i, v in enumerate(valeurs)]
    return 'eval:' + '+'.join(termes)


def n(x):
    """Nombre pour une réponse de spec (comme le fait l'écran : flottant brut)."""
    x = round(x, 12)
    if x == int(x):
        return str(int(x))
    return repr(x)


def trace(*objets):
    return '|'.join(objets)


def seg(p, q):
    return f'segment({n(p[0])};{n(p[1])};{n(q[0])};{n(q[1])})'


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns
    debut = nv
    for s in specs:
        s['variationIndex'] += debut
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


A = (3.5, 2.5)
B5 = (8.5, 2.5)
ENTETE = 'fenetre: 0 ; 12 ; 0 ; 9'
COTE_AB = 'A = point(3.5, 2.5, etiquette="bas")\nB = point(8.5, 2.5, etiquette="bas")\nsegment(A, B)'

# =============================================================================================
# f06e45e8 — F1 (a, b, c) et F2 (d)
# =============================================================================================


def croquis(description, corps):
    return ('```figure\nfenetre: -2 ; 7 ; -1 ; 4.5\nrendu: croquis\ndescription: ' + description + '\n---\n'
            + corps + '\n```')


# --- (a) isocèle en C ---------------------------------------------------------------------
CROQUIS_A = croquis(
    'Croquis à main levée d\'un triangle ABC isocèle en C : [CA] et [CB] codés égaux ; '
    'AB = 5 cm et BC = {{b}} cm sont écrits.',
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(6, 0, etiquette="bas-droite")\n'
    'C = point(2.8, 3.4, etiquette="haut")\n'
    'polygone(A, B, C, couleur="noir", epaisseur=2, rendu="croquis")\n'
    'marque_segment(A, C)\nmarque_segment(B, C)\n'
    'texte(3, -0.6, "5 cm", ancre="centre")\ntexte(5.2, 1.9, "{{b}} cm", ancre="centre")')

F1_A = variation(
    'Voici un croquis à main levée du triangle $ABC$, **isocèle en $C$**. Il n\'est pas à la '
    'bonne taille.\n\n' + CROQUIS_A + '\n\nConstruis le vrai triangle $ABC$ : le côté $[AB]$, de '
    '$5\\,\\text{cm}$, est tracé. Prends les longueurs sur la règle graduée avec le compas.\n\n'
    '```figure-a-completer\n' + ENTETE + '\nverifier: triangle ABC : AC = {{b}} cm ; BC = {{b}} cm\n'
    '---\n' + COTE_AB + '\n```',
    [var('b', '4..6')],
    ['**Isocèle en $C$** : les deux côtés qui partent de $C$ ont la même longueur, donc '
     '$AC = BC = {{b}}\\,\\text{cm}$.',
     '**Au compas** : ouvert à ${{b}}\\,\\text{cm}$ sur la règle, un arc de centre $A$, puis un arc '
     'de centre $B$. Ils se coupent en $' + couleur('C') + '$ ; on trace $[AC]$ et $[BC]$.'],
    'Sur le croquis, les petits traits disent quels côtés ont la même longueur. Laquelle '
    'connais-tu déjà ?')

SPECS_F1 = []


def cercles(c1, c2):
    """Deux arcs : compas en A ouvert à c1 cm (règle vers le haut), en B à c2 cm (règle vers A)."""
    return [f'regle(3.5;2.5;3.5;8.5;1)', f'cercle(3.5;2.5;3.5;{n(2.5 + c1)})',
            f'regle(8.5;2.5;3.5;2.5;1)', f'cercle(8.5;2.5;{n(8.5 - c2)};2.5)']


def sommet(ab, ac, bc, dessous=False, origine=A):
    x = (ab * ab + ac * ac - bc * bc) / (2 * ab)
    y = math.sqrt(ac * ac - x * x)
    return (origine[0] + x, origine[1] - y if dessous else origine[1] + y)


for b in (4, 5, 6):
    c = sommet(5, b, b)
    SPECS_F1.append(spec(f'Isocèle en C : AC = BC = {b} cm', 0, {'b': b}, 'correct',
                         [trace(*cercles(b, b), seg(A, c), seg(B5, c))]))
c = sommet(5, 5, 5, dessous=True)
SPECS_F1.append(spec('Isocèle en C : 5 cm, C au-dessous', 0, {'b': 5}, 'correct',
                     [trace(*cercles(5, 5), seg(A, c), seg(B5, c))]))
c = sommet(5, 5, 4)
SPECS_F1.append(spec('Erreur : AC = AB = 5 cm au lieu de 4 cm', 0, {'b': 4}, 'incorrect',
                     [trace(*cercles(5, 4), seg(A, c), seg(B5, c))]))
c = sommet(5, 6, 6)
SPECS_F1.append(spec('Erreur : C placé à l\'œil', 0, {'b': 6}, 'incorrect',
                     [trace(seg(A, (c[0] + 0.3, c[1] + 0.3)), seg(B5, (c[0] + 0.3, c[1] + 0.3)))]))

# --- (b) équilatéral -----------------------------------------------------------------------
CROQUIS_B = croquis(
    'Croquis à main levée d\'un triangle ABC équilatéral : ses trois côtés codés égaux ; '
    'AB = {{a}} cm est écrit.',
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(5.6, 0, etiquette="bas-droite")\n'
    'C = point(3, 3.9, etiquette="haut")\n'
    'polygone(A, B, C, couleur="noir", epaisseur=2, rendu="croquis")\n'
    'marque_segment(A, B)\nmarque_segment(A, C)\nmarque_segment(B, C)\n'
    'texte(2.8, -0.6, "{{a}} cm", ancre="centre")')

F1_B = variation(
    'Voici un croquis à main levée du triangle $ABC$, **équilatéral**. Il n\'est pas à la bonne '
    'taille.\n\n' + CROQUIS_B + '\n\nConstruis le vrai triangle $ABC$ : le côté $[AB]$, de '
    '${{a}}\\,\\text{cm}$, est tracé. Prends les longueurs sur la règle graduée avec le compas.\n\n'
    '```figure-a-completer\n' + ENTETE + '\nverifier: triangle ABC : AC = {{a}} cm ; BC = {{a}} cm\n'
    '---\nA = point(3.5, 2.5, etiquette="bas")\nB = point({{eval:3.5+a;d}}, 2.5, etiquette="bas")\n'
    'segment(A, B)\n```',
    [var('a', '4..7')],
    ['**Équilatéral** : ses trois côtés ont la même longueur, donc '
     '$AC = BC = AB = {{a}}\\,\\text{cm}$.',
     '**Au compas** : ouvert à ${{a}}\\,\\text{cm}$ sur la règle, un arc de centre $A$, puis un arc '
     'de centre $B$. Ils se coupent en $' + couleur('C') + '$ ; on trace $[AC]$ et $[BC]$.'],
    'Dans un triangle équilatéral, que sais-tu des longueurs des trois côtés ?')


def cercles_ab(ab, c1, c2):
    bx = 3.5 + ab
    return [f'regle(3.5;2.5;3.5;8.5;1)', f'cercle(3.5;2.5;3.5;{n(2.5 + c1)})',
            f'regle({n(bx)};2.5;3.5;2.5;1)', f'cercle({n(bx)};2.5;{n(bx - c2)};2.5)']


for a in (4, 7):
    b_ = (3.5 + a, 2.5)
    c = sommet(a, a, a)
    SPECS_F1.append(spec(f'Équilatéral de {a} cm', 1, {'a': a}, 'correct',
                         [trace(*cercles_ab(a, a, a), seg(A, c), seg(b_, c))]))
b_ = (9, 2.5)
c = sommet(5.5, 5.5, 5.5, dessous=True) if False else sommet(5, 5, 5, dessous=True)
b_ = (8.5, 2.5)
SPECS_F1.append(spec('Équilatéral de 5 cm, C au-dessous', 1, {'a': 5}, 'correct',
                     [trace(*cercles_ab(5, 5, 5), seg(A, c), seg(b_, c))]))
c = sommet(6, 6, 5)
b_ = (9.5, 2.5)
SPECS_F1.append(spec('Erreur : BC = 5 cm au lieu de 6 cm', 1, {'a': 6}, 'incorrect',
                     [trace(*cercles_ab(6, 6, 5), seg(A, c), seg(b_, c))]))
c = sommet(5, 4, 4)
SPECS_F1.append(spec('Erreur : 4 cm au lieu de 5 cm (isocèle, pas équilatéral)', 1, {'a': 5},
                     'incorrect', [trace(*cercles_ab(5, 4, 4), seg(A, c), seg(B5, c))]))

# --- (c) rectangle en A --------------------------------------------------------------------
CROQUIS_C = croquis(
    'Croquis à main levée d\'un triangle ABC rectangle en A : l\'angle droit est codé en A ; '
    'AB = 5 cm et AC = {{l}} cm sont écrits.',
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(6, 0, etiquette="bas-droite")\n'
    'C = point(0.2, 3.6, etiquette="haut")\n'
    'polygone(A, B, C, couleur="noir", epaisseur=2, rendu="croquis")\n'
    'angle(B, A, C, marque="carre")\n'
    'texte(3, -0.6, "5 cm", ancre="centre")\ntexte(-0.9, 1.8, "{{l}} cm", ancre="centre")')

F1_C = variation(
    'Voici un croquis à main levée du triangle $ABC$. Il n\'est pas à la bonne taille.\n\n'
    + CROQUIS_C + '\n\nConstruis le vrai triangle $ABC$ : le côté $[AB]$, de $5\\,\\text{cm}$, '
    'est tracé. Trace l\'angle droit à l\'équerre.\n\n'
    '```figure-a-completer\n' + ENTETE + '\nverifier: triangle ABC : CAB = 90 ; AC = {{l}} cm\n'
    '---\n' + COTE_AB + '\n```',
    [var('l', '3..6')],
    ['**Le codage** : le petit carré en $A$ dit que le triangle est **rectangle en $A$** : '
     '$(AC)$ est perpendiculaire à $(AB)$.',
     '**L\'angle droit** : l\'équerre le long de $[AB]$, son angle droit en $A$ ; on trace la '
     'perpendiculaire.',
     '**La longueur** : la règle posée le $0$ en $A$ le long de la perpendiculaire ; '
     + '$' + couleur('C') + '$ est sur la graduation ${{l}}\\,\\text{cm}$. On trace $[AC]$ et $[BC]$.'],
    'Que veut dire le petit carré dessiné en $A$ sur le croquis ? Quel instrument trace un angle '
    'droit ?')

EQUERRE_A = 'droite(3.5;2.5;3.5;7.5)'
for l, dessous in ((3, False), (6, False), (5, False)):
    cy = 2.5 - l if dessous else 2.5 + l
    if dessous:
        objets = ['droite(3.5;2.5;3.5;-2.5)', 'regle(3.5;2.5;3.5;-3.5;1)']
    else:
        objets = [EQUERRE_A, 'regle(3.5;2.5;3.5;8.5;1)']
    SPECS_F1.append(spec(f'Rectangle en A, AC = {l} cm' + (', C au-dessous' if dessous else ''), 2,
                         {'l': l}, 'correct',
                         [trace(*objets, seg(A, (3.5, cy)), seg(B5, (3.5, cy)))]))
SPECS_F1.append(spec('Erreur : l\'angle droit en B', 2, {'l': 4}, 'incorrect',
                     [trace('droite(8.5;2.5;8.5;7.5)', 'regle(8.5;2.5;8.5;8.5;1)',
                            seg(A, (8.5, 6.5)), seg(B5, (8.5, 6.5)))]))
SPECS_F1.append(spec('Erreur : AC = 5 cm au lieu de 4 cm', 2, {'l': 4}, 'incorrect',
                     [trace(EQUERRE_A, 'regle(3.5;2.5;3.5;8.5;1)',
                            seg(A, (3.5, 7.5)), seg(B5, (3.5, 7.5)))]))

# --- (d) un côté et deux angles adjacents, dont un obtus ------------------------------------
F2_D = variation(
    'Construis le triangle $ABC$ : le côté $[AB]$ est tracé. L\'angle $\\widehat{CAB}$ doit '
    'mesurer ${{a}}^\\circ$ et l\'angle $\\widehat{ABC}$ doit mesurer ${{b}}^\\circ$.\n\n'
    '```figure-a-completer\n' + ENTETE + '\nverifier: triangle ABC : CAB = {{a}} ; ABC = {{b}}\n'
    '---\n' + COTE_AB + '\n```',
    [var('k', '1..2'), var('o', '95..120'), var('g', '20..35'),
     var('a', choisir('k', ['o', 'g'])), var('b', choisir('k', ['g', 'o']))],
    ['**L\'angle en $A$** : rapporteur centré en $A$, base sur $[AB]$, repère à ${{a}}^\\circ$ '
     '(en partant du $0$ qui est sur $[AB]$), demi-droite de $A$ au repère.',
     '**L\'angle en $B$**, du même côté de $[AB]$ : rapporteur centré en $B$, base sur $[BA]$, '
     'repère à ${{b}}^\\circ$, demi-droite de $B$ au repère. {{if:k==1|L\'angle en $A$ est '
     'obtus : sa demi-droite part vers la gauche.|L\'angle en $B$ est obtus : sa demi-droite part '
     'vers la droite.}}',
     'Les deux demi-droites se coupent en $' + couleur('C') + '$.'],
    'Un angle obtus mesure plus de $90^\\circ$ : sur le rapporteur, son repère est après la '
    'graduation du milieu. Pars bien du $0$ qui est sur $[AB]$.',
    conditions=['o+g <= 145'])

SPECS_F2 = []


def angles(a, b, dessous=False):
    s = -1 if dessous else 1
    ra, rb = math.radians(a), math.radians(b)
    pa = (3.5 + 3.15 * math.cos(ra), 2.5 + s * 3.15 * math.sin(ra))
    pb = (8.5 - 3.15 * math.cos(rb), 2.5 + s * 3.15 * math.sin(rb))
    t = 5 * math.sin(rb) / math.sin(ra + rb)
    c = (3.5 + t * math.cos(ra), 2.5 + s * t * math.sin(ra))
    return [f'repere(3.5;2.5;8.5;2.5;3.15;{a};{s})', f'droite(3.5;2.5;{n(pa[0])};{n(pa[1])})',
            f'repere(8.5;2.5;3.5;2.5;3.15;{b};{-s})', f'droite(8.5;2.5;{n(pb[0])};{n(pb[1])})',
            seg(A, c), seg(B5, c)], c


for k, o, g in ((1, 120, 25), (1, 95, 35), (2, 110, 35), (2, 115, 30)):
    a, b = (o, g) if k == 1 else (g, o)
    objets, c = angles(a, b)
    assert 0 < c[0] < 12 and 0 < c[1] < 9, c
    SPECS_F2.append(spec(f'Obtus : {a}° et {b}°', 0, {'k': k, 'o': o, 'g': g, 'a': a, 'b': b},
                         'correct', [trace(*objets)]))
objets, c = angles(70, 30)
SPECS_F2.append(spec('Erreur : 70° au lieu de 110° (mauvaise graduation)', 0,
                     {'k': 1, 'o': 110, 'g': 30, 'a': 110, 'b': 30}, 'incorrect',
                     [trace(*objets)]))
objets, c = angles(110, 30)
SPECS_F2.append(spec('Erreur : C placé à l\'œil', 0, {'k': 1, 'o': 110, 'g': 30, 'a': 110, 'b': 30},
                     'incorrect', [trace(seg(A, (c[0] + 0.4, c[1])), seg(B5, (c[0] + 0.4, c[1])))]))

ajouter('f06e45e8', [F1_A, F1_B, F1_C, F2_D], SPECS_F1 + [
    {**s, 'variationIndex': s['variationIndex'] + 3} for s in SPECS_F2])

# =============================================================================================
# e4b77481 — F3 la nature d'après deux angles ; F4 (e) 45°, (f) somme des angles aigus
# =============================================================================================
NATURES = ['quelconque', 'rectangle', 'isocèle', 'rectangle et isocèle', 'équilatéral']
# k : 1 rectangle, 2 isocèle, 3 équilatéral, 4 rectangle isocèle, 5 quelconque
F3 = variation(
    'Dans le triangle $ABC$, $\\widehat{BAC} = {{p}}^\\circ$ et $\\widehat{ABC} = {{q}}^\\circ$.\n\n'
    'Quelle est la nature du triangle $ABC$ ? Choisis le nom le plus précis.\n\n'
    '```choix\nmelanger: non\n' + '\n'.join('- ' + t for t in NATURES) + '\n```',
    [var('k', '1..5'), var('x', '30..75'), var('u', '35..55'), var('v', '30..50'),
     var('y', '65..100'),
     var('p', choisir('k', ['90', '180-2*x', '60', '90', 'y'])),
     var('q', choisir('k', ['u', 'x', '60', '45', 'v'])),
     var('r', 'eval:180-p-q'),
     var('j', choisir('k', ['1', '2', '4', '3', '0']))],
    ['**Le troisième angle** : la somme des trois angles vaut $180^\\circ$, donc '
     '$\\widehat{ACB} = 180 - {{p}} - {{q}} = {{r}}^\\circ$.',
     '**Les trois angles** : ${{p}}^\\circ$, ${{q}}^\\circ$ et ${{r}}^\\circ$. '
     + selon('k', [
         'Un angle droit, et deux angles différents : le triangle est '
         + '$' + couleur('\\text{rectangle}') + '$' + ' en $A$.',
         'Deux angles égaux ($\\widehat{ABC} = \\widehat{ACB}$) : le triangle est '
         + '$' + couleur('\\text{isocèle}') + '$' + ' en $A$.',
         'Trois angles égaux : le triangle est ' + '$' + couleur('\\text{équilatéral}') + '$' + '.',
         'Un angle droit et deux angles égaux : le triangle est '
         + '$' + couleur('\\text{rectangle et isocèle}') + '$' + ' en $A$.',
         'Ni angle droit, ni angles égaux : le triangle est ' + '$' + couleur('\\text{quelconque}') + '$'
         + '.'])],
    'Calcule d\'abord le troisième angle. Puis regarde : y a-t-il un angle droit ? des angles '
    'égaux ?',
    blanks=[{'expectedAnswer': '{{j}}'}],
    conditions=['u!=45', 'x!=45 && x!=60',
                'y!=90 && 180-v-y!=v && 180-v-y!=y && 180-v-y!=90'])

SPECS_F3 = []
CAS_F3 = [
    (1, 35, 70, 90, 35, 1, 'Rectangle : 90° et 35°'),
    (2, 50, 70, 80, 50, 2, 'Isocèle : 80° et 50°, le troisième vaut 50°'),
    (3, 40, 70, 60, 60, 4, 'Équilatéral : 60° et 60°'),
    (4, 40, 70, 90, 45, 3, 'Rectangle isocèle : 90° et 45°'),
    (5, 40, 75, 75, 40, 0, 'Quelconque : 75° et 40°, le troisième vaut 65°'),
]
for k, x, y, p, q, j, desc in CAS_F3:
    vs = {'k': k, 'x': x, 'u': q if k == 1 else 40, 'v': q if k == 5 else 40, 'y': y, 'p': p,
          'q': q, 'r': 180 - p - q, 'j': j}
    SPECS_F3.append(spec(desc, 0, vs, 'correct', [str(j)]))
SPECS_F3.append(spec('Erreur : quelconque, sans calculer le troisième angle (isocèle)', 0,
                     {'k': 2, 'x': 50, 'u': 40, 'v': 40, 'y': 70, 'p': 80, 'q': 50, 'r': 50, 'j': 2}, 'incorrect',
                     ['0']))
SPECS_F3.append(spec('Erreur : rectangle seul pour un rectangle isocèle', 0,
                     {'k': 4, 'x': 40, 'u': 40, 'v': 40, 'y': 70, 'p': 90, 'q': 45, 'r': 45, 'j': 3}, 'incorrect',
                     ['1']))
SPECS_F3.append(spec('Erreur : isocèle pour un équilatéral', 0,
                     {'k': 3, 'x': 40, 'u': 40, 'v': 40, 'y': 70, 'p': 60, 'q': 60, 'r': 60, 'j': 4}, 'incorrect',
                     ['2']))

F4_E = variation(
    'Le triangle $ABC$ est rectangle et isocèle en $A$.\n\n'
    '```figure\nfenetre: -1.2 ; 6.2 ; -1 ; 6.2\n'
    'description: Un triangle ABC rectangle en A, [AB] et [AC] codés égaux ; l\'angle en '
    '{{if:k==1|B|C}} est marqué d\'un point d\'interrogation.\n---\n'
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(5, 0, etiquette="bas-droite")\n'
    'C = point(0, 5, etiquette="haut")\n'
    'polygone(A, B, C, couleur="noir", epaisseur=2)\n'
    'angle(B, A, C, marque="carre")\nmarque_segment(A, B)\nmarque_segment(A, C)\n'
    '{{if:k==1|angle(A, B, C)\ntexte(3.9, 0.45, "?", ancre="centre")|angle(B, C, A)\n'
    'texte(0.45, 3.9, "?", ancre="centre")}}\n```\n\n'
    'Combien mesure l\'angle {{if:k==1|$\\widehat{ABC}$|$\\widehat{ACB}$}} ?\n\n'
    '{{if:k==1|$\\widehat{ABC} = ?^\\circ$|$\\widehat{ACB} = ?^\\circ$}}',
    [var('k', '1..2')],
    ['**Rectangle en $A$** : $\\widehat{BAC} = 90^\\circ$, donc les deux autres angles ont pour '
     'somme $180 - 90 = 90^\\circ$.',
     '**Isocèle en $A$** : les angles en $B$ et en $C$ sont égaux. Chacun mesure '
     '$90 \\div 2 = ' + couleur('45^\\circ') + '$.'],
    'L\'angle droit prend $90^\\circ$ sur les $180^\\circ$ du triangle. Comment se partage ce '
    'qui reste ?',
    blanks=[{'expectedAnswer': '45', 'expectedErrors': [
        {'answer': '90', 'label': 'Angle droit au mauvais sommet',
         'message': 'L\'angle droit est en $A$ (le petit carré), pas en {{if:k==1|$B$|$C$}}. '
                    'Ici, les deux angles égaux se partagent ce qui reste.'},
        {'answer': '60', 'label': 'Confusion avec l\'équilatéral',
         'message': '$60^\\circ$, c\'est l\'angle du triangle équilatéral. Ici, il y a un angle '
                    'droit.'},
        {'answer': '135', 'label': 'Partage oublié',
         'message': '$180 - 45 = 135$ : tu as retiré un seul angle. Retire l\'angle droit, puis '
                    'partage ce qui reste entre les deux angles égaux.'}]}])
SPECS_F4 = [
    spec('Rectangle isocèle : 45°', 1, {'k': 1}, 'correct', ['45']),
    spec('Rectangle isocèle, en C : 45°', 1, {'k': 2}, 'correct', ['45']),
    spec('Erreur : 90', 1, {'k': 1}, 'incorrect', ['90']),
    spec('Erreur : 60', 1, {'k': 2}, 'incorrect', ['60']),
    spec('Erreur : 135', 1, {'k': 1}, 'incorrect', ['135']),
]

F4_F = variation(
    'Dans un triangle rectangle, combien vaut la somme des mesures des deux angles aigus ?\n\n'
    '```choix\n- $90^\\circ$\n- $180^\\circ$\n- $45^\\circ$\n- ça dépend du triangle\n```',
    [],
    ['**La somme des trois angles** vaut $180^\\circ$, et l\'angle droit en prend $90^\\circ$.',
     'Les deux angles aigus se partagent le reste : leur somme vaut '
     '$180 - 90 = ' + couleur('90^\\circ') + '$, quel que soit le triangle rectangle.'],
    'Combien vaut la somme des trois angles d\'un triangle ? Combien en prend l\'angle droit ?',
    blanks=[{'expectedAnswer': '0'}])
SPECS_F4 += [
    spec('90°', 2, {}, 'correct', ['0']),
    spec('Erreur : 180° (la somme des trois angles)', 2, {}, 'incorrect', ['1']),
    spec('Erreur : ça dépend du triangle', 2, {}, 'incorrect', ['3']),
]

ajouter('e4b77481', [F3, F4_E, F4_F], SPECS_F3 + SPECS_F4)

# =============================================================================================
# 7a3e2bc9 — F5 (d) un angle obtus donné, (e) un angle aigu multiple de l'autre
# =============================================================================================
RAD = '*\\pi/180'
T_A = f'7*sin((c){RAD})/sin((b+c){RAD})'
XA = f'{T_A}*cos((b){RAD})'
YA = f'{T_A}*sin((b){RAD})'
F5_D = variation(
    'Dans le triangle $ABC$, $\\widehat{ABC} = {{b}}^\\circ$ et $\\widehat{ACB} = {{c}}^\\circ$.\n\n'
    '```figure\nfenetre: {{eval:floor(10*(' + XA + '-1.3))/10;d}} ; 8.5 ; -1 ; '
    '{{eval:floor(10*(' + YA + '+1.3))/10;d}}\n'
    'description: Un triangle ABC à main levée ; l\'angle en B, obtus, mesure {{b}} degrés, '
    'l\'angle en C {{c}} degrés, l\'angle en A est marqué d\'un point d\'interrogation.\n---\n'
    'B = point(0, 0, etiquette="bas")\nC = point(7, 0, etiquette="bas-droite")\n'
    'P = rotation(C, angle={{eval:b}}, centre=B, visible=faux)\n'
    'Q = rotation(B, angle={{eval:-(c)}}, centre=C, visible=faux)\n'
    'd1 = droite(B, P, visible=faux)\nd2 = droite(C, Q, visible=faux)\n'
    'A = intersection(d1, d2, etiquette="haut")\n'
    'polygone(A, B, C, couleur="noir", epaisseur=2, rendu="croquis")\n'
    'HB = point(0.9, 0, visible=faux)\nHC = point(5.6, 0, visible=faux)\n'
    'angle(C, B, A)\n'
    'TB = rotation(HB, angle={{eval:(b)/2;d}}, centre=B, visible=faux)\n'
    'texte(TB, "{{b}}°", dx=0, dy=0, ancre="centre")\n'
    'angle(A, C, B)\n'
    'TC = rotation(HC, angle={{eval:-(c)/2;d}}, centre=C, visible=faux)\n'
    'texte(TC, "{{c}}°", dx=0, dy=0, ancre="centre")\n'
    'angle(B, A, C)\n'
    'HA = point(A, longueur=1.7, direction=C, visible=faux)\n'
    'TA = rotation(HA, angle={{eval:-(180-(b)-(c))/2;d}}, centre=A, visible=faux)\n'
    'texte(TA, "?", dx=0, dy=0, ancre="centre")\n```\n\n'
    'Combien mesure l\'angle $\\widehat{BAC}$ ?\n\n$\\widehat{BAC} = ?^\\circ$',
    [var('b', '95..130'), var('c', '15..35')],
    ['**La somme des angles** d\'un triangle vaut $180^\\circ$, même quand un angle est obtus.',
     '$\\widehat{BAC} = 180 - {{b}} - {{c}} = ' + couleur('{{eval:180-b-c}}^\\circ') + '$.'],
    'Les trois angles d\'un triangle ont toujours la même somme. Laquelle ?',
    blanks=[{'expectedAnswer': '{{eval:180-b-c}}', 'expectedErrors': [
        {'answer': '{{eval:180-b}}', 'label': 'Un angle oublié',
         'message': 'Tu as retiré seulement $\\widehat{ABC}$. Retire aussi $\\widehat{ACB}$ : '
                    '$180 - {{b}} - {{c}}$.'},
        {'answer': '{{eval:b+c}}', 'label': 'Somme des angles connus',
         'message': '${{b}} + {{c}}$, c\'est la somme des deux angles connus. Retire-la de '
                    '$180^\\circ$.'},
        {'answer': '{{eval:360-b-c}}', 'label': '360° au lieu de 180°',
         'message': 'La somme des angles d\'un triangle vaut $180^\\circ$, pas $360^\\circ$.'}]}],
    conditions=['b+c<=160'])
SPECS_F5 = [
    spec('Obtus : 180 − 110 − 25 = 45', 0, {'b': 110, 'c': 25}, 'correct', ['45']),
    spec('Obtus : 180 − 130 − 30 = 20', 0, {'b': 130, 'c': 30}, 'correct', ['20']),
    spec('Erreur : 70 (180 − 110)', 0, {'b': 110, 'c': 25}, 'incorrect', ['70']),
    spec('Erreur : 135 (110 + 25)', 0, {'b': 110, 'c': 25}, 'incorrect', ['135']),
    spec('Erreur : 225 (360 − 135)', 0, {'b': 110, 'c': 25}, 'incorrect', ['225']),
]

MOTS = ['double', 'quadruple', 'quintuple']
F5_E = variation(
    'Le triangle $ABC$ est rectangle en $A$. L\'angle $\\widehat{ABC}$ est le '
    + selon('m', MOTS) + ' de l\'angle $\\widehat{ACB}$.\n\n'
    'Combien mesure l\'angle $\\widehat{ACB}$ ?\n\n$\\widehat{ACB} = ?^\\circ$',
    [var('m', '1..3'), var('k', choisir('m', ['2', '4', '5'])), var('u', 'eval:90/(k+1)')],
    ['**Les deux angles aigus** : l\'angle droit en $A$ prend $90^\\circ$, donc '
     '$\\widehat{ABC} + \\widehat{ACB} = 90^\\circ$.',
     '**En parts égales** : $\\widehat{ACB}$ fait $1$ part et $\\widehat{ABC}$ en fait ${{k}}$ : '
     'en tout ${{eval:k+1}}$ parts pour $90^\\circ$. Une part : $90 \\div {{eval:k+1}} = {{u}}$.',
     '$\\widehat{ACB} = ' + couleur('{{u}}^\\circ') + '$ (et $\\widehat{ABC} = {{k}} \\times '
     '{{u}} = {{eval:k*u}}^\\circ$).'],
    'Les deux angles aigus d\'un triangle rectangle ont pour somme $90^\\circ$. Si '
    '$\\widehat{ACB}$ fait une part, combien de parts fait $\\widehat{ABC}$ ?',
    blanks=[{'expectedAnswer': '{{u}}', 'expectedErrors': [
        {'answer': '{{eval:90/k;d}}', 'label': 'Une part oubliée',
         'message': 'Tu as partagé $90^\\circ$ en ${{k}}$ parts. Compte aussi la part de '
                    '$\\widehat{ACB}$ : il y en a ${{eval:k+1}}$.'},
        {'answer': '{{eval:k*u}}', 'label': 'L\'autre angle',
         'message': '${{eval:k*u}}^\\circ$, c\'est $\\widehat{ABC}$. On demande '
                    '$\\widehat{ACB}$, le plus petit.'},
        {'answer': '{{if:m==1|90|{{eval:180/(k+1);d}}}}', 'label': '180° au lieu de 90°',
         'message': '{{if:m==1|$90^\\circ$, c\'est l\'angle droit en $A$.|Tu as partagé '
                    '$180^\\circ$.}} Les deux angles aigus se partagent $90^\\circ$ : l\'angle '
                    'droit prend le reste.'}]}])
SPECS_F5 += [
    spec('Double : 30', 1, {'m': 1, 'k': 2, 'u': 30}, 'correct', ['30']),
    spec('Quadruple : 18', 1, {'m': 2, 'k': 4, 'u': 18}, 'correct', ['18']),
    spec('Quintuple : 15', 1, {'m': 3, 'k': 5, 'u': 15}, 'correct', ['15']),
    spec('Erreur : 45 (90 ÷ 2)', 1, {'m': 1, 'k': 2, 'u': 30}, 'incorrect', ['45']),
    spec('Erreur : 72 (l\'autre angle)', 1, {'m': 2, 'k': 4, 'u': 18}, 'incorrect', ['72']),
    spec('Erreur : 30 (180 ÷ 6)', 1, {'m': 3, 'k': 5, 'u': 15}, 'incorrect', ['30']),
]

ajouter('7a3e2bc9', [F5_D, F5_E], SPECS_F5)

# =============================================================================================
# 4a86db27 — F6 le plus court chemin
# =============================================================================================
# Points alignés A, B, C, D (dans cet ordre) et E au-dessus, entre B et C.
# k : 1 Y entre X et Z (=) ; 2 Y hors de la droite (>) ; 3 Y aligné, pas entre X et Z (>)
# s : deux triplets par cas
TRIPLETS = {
    (1, 1): ('A', 'B', 'C'), (1, 2): ('B', 'C', 'D'),
    (2, 1): ('A', 'E', 'D'), (2, 2): ('B', 'E', 'C'),
    (3, 1): ('A', 'C', 'B'), (3, 2): ('B', 'D', 'C'),
}


def lettre(pos):
    return selon('s', [selon('k', [TRIPLETS[(k, s)][pos] for k in (1, 2, 3)]) for s in (1, 2)])


X, Y, Z = lettre(0), lettre(1), lettre(2)
SOMME = f'{X}{Y} + {Y}{Z}'
DIRECT = f'{X}{Z}'
F6 = variation(
    'Les points $A$, $B$, $C$ et $D$ sont alignés, dans cet ordre. Le point $E$ n\'est pas sur '
    'la droite.\n\n'
    '```figure\nfenetre: -0.8 ; {{eval:(d1+d2+d3)/10+0.8;d}} ; -1 ; {{eval:h/10+1;d}}\n'
    'description: Quatre points A, B, C, D alignés dans cet ordre sur une droite ; le point E est '
    'au-dessus de la droite, entre B et C, relié à B et à C.\n---\n'
    'A = point(0, 0, etiquette="bas")\n'
    'B = point({{eval:d1/10;d}}, 0, etiquette="bas")\n'
    'C = point({{eval:(d1+d2)/10;d}}, 0, etiquette="bas")\n'
    'D = point({{eval:(d1+d2+d3)/10;d}}, 0, etiquette="bas")\n'
    'E = point({{eval:(d1+w*d2/10)/10;d}}, {{eval:h/10;d}}, etiquette="haut")\n'
    'droite(A, D)\nsegment(B, E)\nsegment(E, C)\n```\n\n'
    'Compare les deux longueurs $' + SOMME + '$ et $' + DIRECT + '$.\n\n'
    '```choix\nmelanger: non\n- $' + SOMME + ' < ' + DIRECT + '$\n- $' + SOMME + ' = ' + DIRECT
    + '$\n- $' + SOMME + ' > ' + DIRECT + '$\n```',
    [var('k', '1..3'), var('s', '1..2'), var('d1', '18..32'), var('d2', '18..32'),
     var('d3', '18..32'), var('w', '3..7'), var('h', '16..24'), var('j', choisir('k', ['1', '2', '2']))],
    ['**Le trajet** de $' + X + '$ à $' + Z + '$ en passant par $' + Y + '$ mesure $' + SOMME
     + '$ ; le trajet direct mesure $' + DIRECT + '$.',
     selon('k', [
         '$' + Y + '$ est **sur le segment** $[' + X + Z + ']$ : passer par $' + Y + '$ ne fait '
         'aucun détour, donc $' + couleur(SOMME + ' = ' + DIRECT) + '$.',
         '$' + Y + '$ n\'est **pas sur la droite** : passer par $' + Y + '$ fait un détour. Le '
         'plus court chemin est le segment, donc $' + couleur(SOMME + ' > ' + DIRECT) + '$.',
         '$' + Y + '$ est sur la droite, mais **pas entre** $' + X + '$ et $' + Z + '$ : on va '
         'trop loin, puis on revient en arrière. Donc $' + couleur(SOMME + ' > ' + DIRECT)
         + '$.'])],
    'Le plus court chemin entre deux points est le segment qui les joint. Le point $' + Y + '$ '
    'est-il sur le segment $[' + X + Z + ']$ ?',
    blanks=[{'expectedAnswer': '{{j}}'}])


def vs6(k, s):
    return {'k': k, 's': s, 'd1': 25, 'd2': 25, 'd3': 25, 'w': 5, 'h': 20,
            'j': 1 if k == 1 else 2}


SPECS_F6 = [
    spec('Y entre X et Z : AB + BC = AC', 0, vs6(1, 1), 'correct', ['1']),
    spec('Y hors de la droite : BE + EC > BC', 0, vs6(2, 2), 'correct', ['2']),
    spec('Recul : AC + CB > AB', 0, vs6(3, 1), 'correct', ['2']),
    spec('Recul : BD + DC > BC', 0, vs6(3, 2), 'correct', ['2']),
    spec('Erreur : égal quand on revient en arrière (points alignés)', 0, vs6(3, 1), 'incorrect',
         ['1']),
    spec('Erreur : plus petit pour un détour', 0, vs6(2, 1), 'incorrect', ['0']),
    spec('Erreur : plus grand quand B est sur [AC]', 0, vs6(1, 1), 'incorrect', ['2']),
]

ajouter('4a86db27', [F6], SPECS_F6)

print('ok')
