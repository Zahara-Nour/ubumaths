"""Ajoute les variations validées à trois modèles publiés, exportés de prod dans
scripts/questions/idees-6e-distances-publies/ (chantier idees-6e-distances).

Phase 0 du 2026-11-29 (validée par David, journal docs/wip/idees-6e-distances-progress.md) :
- F1 → f06e45e8 « Construire un triangle » (6e, 6-173) : coche les paires (KJ ; LJ) qui permettent
  de placer J ; peut-on placer J (oui / KL, KJ ou LJ trop long). En 6e la correction raisonne avec
  les deux arcs de cercle (compas) ; l'inégalité triangulaire comme règle est de 5e (remarque
  seulement). Jamais de cas d'égalité tiré.
- F2 → 5f2c283f « Nommer une figure : du triangle à l'hexagone » (CM2, CM2-092) : nature d'un
  triangle d'après ses longueurs écrites (cm, entiers ou au dixième ; ou deux longueurs et un angle
  droit en B) ; puis longueurs en mm, cm et dm à convertir. Jamais de triangle rectangle isocèle, ni
  de « quelconque » qui serait rectangle (triplets de Pythagore refusés).
- F3 → f521ccf8 « Les axes de symétrie des figures usuelles » (CM1, CM1-106) : lettres capitales et
  chiffres DESSINÉS en traits (segments, arcs, cercles), exactement symétriques ; nombre d'axes
  (saisie d'un entier, trois erreurs prévues) ; la lettre sans axe parmi quatre figures.

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case choix ne porte pas d'erreurs prévues (questions.md) : les erreurs
typiques sont dans les specs (refusées) et dans le corrigé.

Le hasard est construit, pas filtré, quand c'est possible : une condition refusée retire TOUTES les
variables (genre du tirage compris), elle déséquilibrerait les genres.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-distances-publies.py scripts/questions/idees-6e-distances-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'f06e45e8': (6, 26), '5f2c283f': (3, 11), 'f521ccf8': (3, 9)}


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if message is not None:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def erreur(reponse, message, label):
    return {'answer': reponse, 'message': message, 'label': label}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def texte_couleur(contenu):
    return '$' + couleur('\\text{' + contenu + '}') + '$'


def selon(v, textes, k=0):
    """`{{if:v==0|…|{{if:v==1|…|…}}}}` : le texte numéro v."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def sel(v, valeurs):
    """Expression qui vaut valeurs[k] quand v == k (pour une variable `eval:`)."""
    return '+'.join(f'({x})*(1-min(abs({v}-{k}),1))' for k, x in enumerate(valeurs))


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, plusieurs=False, melanger=True):
    tete = []
    if plusieurs:
        tete.append('plusieurs: oui')
    if not melanger:
        tete.append('melanger: non')
    return bloc('choix', *tete, *['- ' + o for o in options])


def cm(x):
    return '{{' + x + '}}~\\unit{cm}'


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# F1 — f06e45e8 (6 variations d'origine : indices 6 et 7 ajoutés)
# =============================================================================================

METHODE_ARCS = ('$J$ doit être à la fois sur l\'arc de centre $K$ de rayon $KJ$ et sur l\'arc de '
                'centre $L$ de rayon $LJ$ (tracés au compas) : on peut placer $J$ seulement si ces '
                'deux arcs se coupent, c\'est-à-dire si le plus long des trois segments $KL$, $KJ$ '
                'et $LJ$ est plus court que les deux autres mis bout à bout.')
REMARQUE_5E = ('À retenir (tu le reverras en 5e) : on peut construire un triangle quand son plus long '
               'côté est plus court que la somme des deux autres.')


def figure_arcs(n, a, b, possible):
    """Le segment [KL] et les cercles de centres K et L ; J marqué s'ils se coupent.

    `possible` : texte d'une condition `{{if:…}}` (ex. `k1==0`) ou None (jamais), True (toujours).
    """
    lignes = [
        'fenetre: {{eval:min(-' + a + ', ' + n + '-' + b + ')-1}} ; {{eval:max(' + a + ', ' + n + '+' + b
        + ')+1}} ; {{eval:-max(' + a + ', ' + b + ')-1}} ; {{eval:max(' + a + ', ' + b + ')+1}}',
        'taille: petite',
        'description: Le segment [KL], le cercle de centre K de rayon KJ et le cercle de centre L de rayon LJ.',
        '---',
        'K = point(0, 0, etiquette="bas-gauche")',
        'L = point({{' + n + '}}, 0, etiquette="bas-droite")',
        'segment(K, L, epaisseur=2)',
        'c1 = cercle(K, rayon={{' + a + '}}, couleur="bleu", trait="tirets")',
        'c2 = cercle(L, rayon={{' + b + '}}, couleur="rouge", trait="tirets")',
    ]
    marque = 'J = intersection(c1, c2, 1, etiquette="haut", couleur="vert")'
    if possible is True:
        lignes.append(marque)
    elif possible:
        lignes.append('{{if:' + possible + '|' + marque + '|}}')
    return bloc('figure', *lignes)


# (6) quatre paires (KJ ; LJ) : cocher celles qui permettent de placer J (1 à 3 justes)
#   genre k_i : 0 = possible ; 1 = KJ + LJ trop court de 2 à 4 cm ; 2 = l'un dépasse l'autre + KL
#   de 2 à 4 cm (s_i : lequel). KL de 6 à 8 cm pour que les deux genres impossibles tiennent dans
#   2..12 cm ; longueurs entières de 2 à 12 cm, jamais d'égalité.
PAIRES = ['1', '2', '3', '4']
F1_VARS = [var('n', '6..8')]
for i in PAIRES:
    F1_VARS += [
        var('k' + i, '0..2'),
        var('d' + i, '2..{{eval:min(4, n-4)}}'),
        var('x' + i, '2..{{eval:n-d' + i + '-2}}'),
        var('e' + i, '2..{{eval:min(4, 10-n)}}'),
        var('y' + i, '2..{{eval:12-n-e' + i + '}}'),
        var('s' + i, '0..1'),
        var('u' + i, '2..12'),
        var('w' + i, '{{eval:max(2, abs(n-u' + i + ')+1)}}..{{eval:min(12, n+u' + i + '-1)}}'),
        var('A' + i, 'eval:' + sel('k' + i, ['u' + i, 'x' + i,
                                              f'(1-s{i})*(y{i}+n+e{i})+s{i}*y{i}'])),
        var('B' + i, 'eval:' + sel('k' + i, ['w' + i, f'n-d{i}-x{i}',
                                              f's{i}*(y{i}+n+e{i})+(1-s{i})*y{i}'])),
        var('M' + i, f'eval:max(n, A{i}, B{i})'),
        var('S' + i, f'eval:n+A{i}+B{i}-M{i}'),
        var('z' + i, f'eval:1-min(k{i}, 1)'),
    ]
# f : rang de la première paire possible ; c_i : i si la paire est possible, sinon f (répété, il
# compte une fois dans la réponse calculée)
F1_VARS.append(var('f', 'eval:(1-z1)*(z2+(1-z2)*(2*z3+3*(1-z3)))'))
for j, i in enumerate(PAIRES):
    F1_VARS.append(var('c' + i, f'eval:z{i}*{j}+(1-z{i})*f'))
F1_CONDITIONS = ['k1*k2*k3*k4 == 0', 'k1+k2+k3+k4 > 0']
for p in range(4):
    for q in range(p + 1, 4):
        a, b = PAIRES[p], PAIRES[q]
        F1_CONDITIONS.append(f'A{a} != A{b} || B{a} != B{b}')


def paire(i):
    return '$KJ = ' + cm('A' + i) + '$ et $LJ = ' + cm('B' + i) + '$'


def etape_paire(i):
    texte = selon('k' + i, [
        'le plus long des trois segments mesure $' + cm('M' + i) + '$, les deux autres ensemble $'
        + cm('S' + i) + '$ : c\'est plus. Les deux arcs se coupent, ' + texte_couleur('on peut placer J') + '.',
        '$KJ + LJ = ' + cm('S' + i) + '$, moins que $KL = ' + cm('n') + '$ : les deux arcs sont trop '
        'courts pour se rejoindre, ' + texte_couleur('on ne peut pas placer J') + '.',
        'le plus long, $' + selon('s' + i, ['KJ', 'LJ']) + ' = ' + cm('M' + i) + '$, dépasse les deux '
        'autres mis bout à bout ($' + cm('S' + i) + '$) : un cercle reste à l\'intérieur de l\'autre, '
        + texte_couleur('on ne peut pas placer J') + '.',
    ])
    return ('**' + paire(i) + '** : ' + texte + '\n\n'
            + figure_arcs('n', 'A' + i, 'B' + i, 'k' + i + '==0'))


F1_A = variation(
    'On a placé deux points $K$ et $L$ tels que $KL = ' + cm('n') + '$. Coche les paires de longueurs '
    'qui permettent de placer un point $J$.\n\n'
    + choix([paire(i) for i in PAIRES], plusieurs=True, melanger=False),
    F1_VARS,
    [case('{{c1}};{{c2}};{{c3}};{{c4}}')],
    [METHODE_ARCS] + [etape_paire(i) for i in PAIRES] + [REMARQUE_5E],
    'Pour chaque paire, imagine les deux arcs tracés au compas depuis $K$ et depuis $L$ : '
    'peuvent-ils se rencontrer ?',
    conditions=F1_CONDITIONS,
)


def vars_paires(n, paires_):
    """Variables fixées d'une spec : KL et les quatre paires (genre, KJ, LJ)."""
    v = {'n': str(n)}
    for i, (k, a, b) in zip(PAIRES, paires_):
        v['k' + i] = str(k)
        v['A' + i] = str(a)
        v['B' + i] = str(b)
    return v


# KL = 7 : (5 ; 4) possible, (2 ; 3) trop court, (11 ; 2) KJ trop long, (6 ; 8) possible
V_F1_A1 = vars_paires(7, [(0, 5, 4), (1, 2, 3), (2, 11, 2), (0, 6, 8)])
# KL = 8 : (2 ; 4) trop court, (9 ; 3) possible, (2 ; 12) LJ trop long, (3 ; 3) trop court
V_F1_A2 = vars_paires(8, [(1, 2, 4), (0, 9, 3), (2, 2, 12), (1, 3, 3)])
SPECS_F1_A = [
    spec('KL = 7 : les paires 1 et 4', 6, V_F1_A1, 'correct', ['0;3']),
    spec('Une seule des deux paires possibles : la moitié', 6, V_F1_A1, 'unoptimal_form', ['3']),
    spec('Erreur : KL comparé au seul KJ = 11 cm (la paire 3 cochée)', 6, V_F1_A1, 'incorrect', ['0;2;3']),
    spec('Erreur : on peut toujours placer J (tout coché)', 6, V_F1_A1, 'incorrect', ['0;1;2;3']),
    spec('KL = 8 : la seule paire 2', 6, V_F1_A2, 'correct', ['1']),
    spec('Erreur : KL comparé au seul LJ = 12 cm (la paire 3 cochée)', 6, V_F1_A2, 'incorrect', ['1;2']),
]

# (7) peut-on placer J ? k : 0 oui (équilibré avec les trois « trop long ») ; 1 KL, 2 KJ, 3 LJ trop
#   long, de 1 à 3 cm de plus que les deux autres ensemble. Longueurs entières de 3 à 12 cm.
F1_B = variation(
    'On a placé deux points $K$ et $L$ tels que $KL = ' + cm('n') + '$. Peut-on placer un point $J$ '
    'tel que $KJ = ' + cm('a') + '$ et $LJ = ' + cm('b') + '$ ?\n\n'
    + choix(['Oui, les deux arcs de cercle se coupent.', 'Non, $KL$ est trop long.',
             'Non, $KJ$ est trop long.', 'Non, $LJ$ est trop long.'], melanger=False),
    [var('k', '0..3'), var('d', '1..3'), var('x', '3..{{eval:9-d}}'), var('y', '3..{{eval:12-d-x}}'),
     var('m', '3..12'), var('u', '3..12'),
     var('w', '{{eval:max(3, abs(m-u)+1)}}..{{eval:min(12, m+u-1)}}'),
     var('g', 'eval:x+y+d'),
     var('n', 'eval:' + sel('k', ['m', 'g', 'x', 'x'])),
     var('a', 'eval:' + sel('k', ['u', 'x', 'g', 'y'])),
     var('b', 'eval:' + sel('k', ['w', 'y', 'y', 'g'])),
     var('M', 'eval:max(n, a, b)'), var('S', 'eval:n+a+b-M')],
    [case('{{k}}')],
    [METHODE_ARCS,
     'Le plus long des trois est ' + selon('k', [
         '$' + cm('M') + '$, et les deux autres ensemble font $' + cm('S') + '$ : c\'est plus. Les '
         'deux arcs se coupent : ' + texte_couleur('oui') + ', on peut placer $J$ (il y a deux places, '
         'une de chaque côté de $(KL)$).',
         '$KL = ' + cm('n') + '$ ; or $KJ + LJ = ' + cm('a') + ' + ' + cm('b') + ' = ' + cm('S') + '$ : '
         'mis bout à bout, $KJ$ et $LJ$ ne vont pas de $K$ à $L$ : les deux arcs ne se rejoignent pas. ' + texte_couleur('KL est trop long') + '.',
         '$KJ = ' + cm('a') + '$ ; or $KL + LJ = ' + cm('n') + ' + ' + cm('b') + ' = ' + cm('S') + '$ : '
         'le cercle de centre $L$ reste à l\'intérieur de celui de centre $K$. '
         + texte_couleur('KJ est trop long') + '.',
         '$LJ = ' + cm('b') + '$ ; or $KL + KJ = ' + cm('n') + ' + ' + cm('a') + ' = ' + cm('S') + '$ : '
         'le cercle de centre $K$ reste à l\'intérieur de celui de centre $L$. '
         + texte_couleur('LJ est trop long') + '.',
     ]) + '\n\n' + figure_arcs('n', 'a', 'b', 'k==0'),
     REMARQUE_5E],
    'Imagine les deux arcs tracés au compas, l\'un depuis $K$, l\'autre depuis $L$ : peuvent-ils se '
    'rencontrer ? Compare le plus long des trois segments aux deux autres.',
)
SPECS_F1_B = [
    spec('KL = 6, KJ = 4, LJ = 5 : oui', 7, {'k': '0', 'n': '6', 'a': '4', 'b': '5'}, 'correct', ['0']),
    spec('KL = 10, KJ = 4, LJ = 9 : oui (KL plus long que KJ, sans être trop long)', 7,
         {'k': '0', 'n': '10', 'a': '4', 'b': '9'}, 'correct', ['0']),
    spec('Erreur : KL comparé au seul KJ (KL dit trop long)', 7,
         {'k': '0', 'n': '10', 'a': '4', 'b': '9'}, 'incorrect', ['1']),
    spec('KL = 11, KJ = 3, LJ = 5 : KL trop long', 7, {'k': '1', 'n': '11', 'a': '3', 'b': '5'}, 'correct', ['1']),
    spec('Erreur : on peut toujours placer J', 7, {'k': '1', 'n': '11', 'a': '3', 'b': '5'}, 'incorrect', ['0']),
    spec('KL = 4, KJ = 10, LJ = 3 : KJ trop long', 7, {'k': '2', 'n': '4', 'a': '10', 'b': '3'}, 'correct', ['2']),
    spec('Erreur : KL désigné au lieu de KJ', 7, {'k': '2', 'n': '4', 'a': '10', 'b': '3'}, 'incorrect', ['1']),
    spec('KL = 3, KJ = 5, LJ = 12 : LJ trop long', 7, {'k': '3', 'n': '3', 'a': '5', 'b': '12'}, 'correct', ['3']),
    spec('Erreur : KJ désigné au lieu de LJ', 7, {'k': '3', 'n': '3', 'a': '5', 'b': '12'}, 'incorrect', ['2']),
]
ajouter('f06e45e8', [F1_A, F1_B], SPECS_F1_A + SPECS_F1_B)


# =============================================================================================
# F2 — 5f2c283f (3 variations d'origine : indices 3 et 4 ajoutés)
# =============================================================================================

NATURES = ['un triangle quelconque', 'un triangle isocèle en $A$', 'un triangle isocèle en $B$',
           'un triangle isocèle en $C$', 'un triangle équilatéral', 'un triangle rectangle en $B$']
QUESTION_F2 = 'Quelle est la nature du triangle $ABC$ ? Choisis le nom le plus précis.'
RAPPEL_F2 = ('Deux côtés de même longueur : le triangle est **isocèle** ; son sommet principal est le '
             'sommet commun à ces deux côtés. Trois côtés de même longueur : il est **équilatéral** (c\'est '
             'plus précis qu\'isocèle). Trois longueurs différentes et pas d\'angle droit : il est '
             '**quelconque**.')
# sommet principal s (0 A, 1 B, 2 C) ; jambes de longueur v1, base v2
ISO_AB = sel('s', ['v1', 'v1', 'v2'])
ISO_BC = sel('s', ['v2', 'v1', 'v1'])
ISO_AC = sel('s', ['v1', 'v2', 'v1'])


def conditions_quelconque(t0):
    """Trois longueurs v1, v2, v3 distinctes, qui font un triangle qui n'est pas rectangle."""
    g = f't != {t0} || '
    return [g + 'v1 != v2', g + 'v2 != v3', g + 'v1 != v3',
            g + 'v1 < v2+v3', g + 'v2 < v1+v3', g + 'v3 < v1+v2',
            g + 'v1*v1+v2*v2 != v3*v3', g + 'v1*v1+v3*v3 != v2*v2', g + 'v2*v2+v3*v3 != v1*v1']


CONCLUSION_F2 = [
    'Les trois longueurs sont différentes : ' + texte_couleur('quelconque') + '.',
    '$AB = AC$ : deux côtés égaux qui partent de $A$, le triangle est '
    + texte_couleur('isocèle en A') + '.',
    '$BA = BC$ : deux côtés égaux qui partent de $B$, le triangle est '
    + texte_couleur('isocèle en B') + '.',
    '$CA = CB$ : deux côtés égaux qui partent de $C$, le triangle est '
    + texte_couleur('isocèle en C') + '.',
    'Les trois côtés ont la même longueur : ' + texte_couleur('équilatéral') + ' (il est aussi isocèle, '
    'mais « équilatéral » est plus précis).',
]

# (3) longueurs en cm (de 3 à 12, entières ou au dixième, en dixièmes de cm dans v1, v2, v3)
#   t : 0 quelconque, 1 isocèle (sommet s), 2 équilatéral, 3 rectangle en B (AB et BC seulement)
DIXIEMES = ['AB', 'BC', 'AC']
F2_A = variation(
    selon('t', ['$ABC$ est un triangle tel que $AB = {{eval:AB/10;d}}~\\unit{cm}$, '
                '$BC = {{eval:BC/10;d}}~\\unit{cm}$ et $AC = {{eval:AC/10;d}}~\\unit{cm}$.'] * 3
          + ['$ABC$ est un triangle tel que $AB = {{eval:AB/10;d}}~\\unit{cm}$ et '
             '$BC = {{eval:BC/10;d}}~\\unit{cm}$ ; il a un angle droit en $B$.'])
    + '\n\n' + QUESTION_F2 + '\n\n' + choix(NATURES, melanger=False),
    [var('t', '0..3'), var('s', '0..2'), var('h', '0..1'),
     var('i1', '3..11'), var('i2', '3..11'),
     var('j1', '1..9'), var('j2', '1..9'), var('j3', '1..9'),
     var('v1', 'eval:10*i1+h*j1'), var('v2', 'eval:10*i2+h*j2'),
     # v3 tiré entre |v1 - v2| et v1 + v2 (exclus) : le triangle existe sans nouvel essai
     var('i3', '{{eval:max(3, floor(abs(v1-v2)/10)+1)}}..{{eval:min(11, floor((v1+v2)/10)-1)}}'),
     var('v3', 'eval:10*i3+h*j3'),
     var('AB', 'eval:' + sel('t', ['v1', ISO_AB, 'v1', 'v1'])),
     var('BC', 'eval:' + sel('t', ['v2', ISO_BC, 'v1', 'v2'])),
     var('AC', 'eval:' + sel('t', ['v3', ISO_AC, 'v1', '0'])),
     var('r', 'eval:' + sel('t', ['0', '1+s', '4', '5']))],
    [case('{{r}}')],
    [RAPPEL_F2,
     selon('t', [CONCLUSION_F2[0], selon('s', CONCLUSION_F2[1:4]), CONCLUSION_F2[4],
                 'L\'énoncé dit qu\'il a un angle droit en $B$ : il est '
                 + texte_couleur('rectangle en B') + ' ($AB$ et $BC$ n\'ont pas la même longueur : '
                 'il n\'est pas isocèle).'])],
    'Cherche d\'abord les côtés de même longueur : combien y en a-t-il, et quel sommet ont-ils en commun ?',
    conditions=conditions_quelconque(0) + ['t != 1 || v1 != v2', 't != 1 || v2 < 2*v1',
                                           't != 3 || v1 != v2'],
)
SPECS_F2_A = [
    spec('5 cm, 7 cm, 9 cm : quelconque', 3, {'t': '0', 's': '0', 'AB': '50', 'BC': '70', 'AC': '90'},
         'correct', ['0']),
    spec('AB = AC = 6,5 cm, BC = 4 cm : isocèle en A', 3,
         {'t': '1', 's': '0', 'AB': '65', 'BC': '40', 'AC': '65'}, 'correct', ['1']),
    spec('Erreur : le mauvais sommet (isocèle en B)', 3,
         {'t': '1', 's': '0', 'AB': '65', 'BC': '40', 'AC': '65'}, 'incorrect', ['2']),
    spec('CA = CB = 8 cm, AB = 11 cm : isocèle en C', 3,
         {'t': '1', 's': '2', 'AB': '110', 'BC': '80', 'AC': '80'}, 'correct', ['3']),
    spec('Erreur : isocèle en A (le sommet d\'en face)', 3,
         {'t': '1', 's': '2', 'AB': '110', 'BC': '80', 'AC': '80'}, 'incorrect', ['1']),
    spec('Trois côtés de 7,2 cm : équilatéral', 3, {'t': '2', 's': '1', 'AB': '72', 'BC': '72', 'AC': '72'},
         'correct', ['4']),
    spec('Erreur : isocèle pour un équilatéral', 3, {'t': '2', 's': '1', 'AB': '72', 'BC': '72', 'AC': '72'},
         'incorrect', ['2']),
    spec('Angle droit en B : rectangle en B', 3, {'t': '3', 's': '0', 'AB': '40', 'BC': '90', 'AC': '0'},
         'correct', ['5']),
    spec('Erreur : rectangle dit quelconque (l\'angle droit oublié)', 3,
         {'t': '3', 's': '0', 'AB': '40', 'BC': '90', 'AC': '0'}, 'incorrect', ['0']),
]

# (4) longueurs en mm, cm et dm à convertir (en mm dans v1, v2, v3 ; de 30 à 120 mm)
#   t : 0 quelconque, 1 isocèle (sommet s), 2 équilatéral. Jambes v1 multiples de 10 mm (le dm
#   s'écrit alors au dixième) ; unités : une permutation p de (mm, cm, dm), les côtés égaux ont
#   toujours des unités différentes ; un côté en dm qui n'est pas un multiple de 10 mm passe en cm
#   (pas de centième de dm en CM2).
PERMS = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
COTES = ['AB', 'BC', 'AC']
F2_B_VARS = [var('t', '0..2'), var('s', '0..2'), var('p', '0..5'),
             var('i1', '3..12'), var('i2', '6..24'),
             var('q1', '6..24'), var('q2', '6..24'),
             # q3 entre |q1 - q2| et q1 + q2 (exclus) : le triangle existe sans nouvel essai
             var('q3', '{{eval:max(6, abs(q1-q2)+1)}}..{{eval:min(24, q1+q2-1)}}'),
             var('v1', 'eval:' + sel('t', ['5*q1', '10*i1', '10*i1'])),
             var('v2', 'eval:' + sel('t', ['5*q2', '5*i2', '10*i1'])),
             var('v3', 'eval:5*q3'),
             var('AB', 'eval:' + sel('t', ['v1', ISO_AB, 'v1'])),
             var('BC', 'eval:' + sel('t', ['v2', ISO_BC, 'v1'])),
             var('AC', 'eval:' + sel('t', ['v3', ISO_AC, 'v1']))]
for c, cote in enumerate(COTES):
    F2_B_VARS.append(var('o' + cote, 'eval:' + sel('p', [str(pp[c]) for pp in PERMS])))
    F2_B_VARS.append(var('u' + cote, f'eval:o{cote}-floor(o{cote}/2)*min(mod({cote}, 10), 1)'))
F2_B_VARS.append(var('r', 'eval:' + sel('t', ['0', '1+s', '4'])))


def longueur_unite(cote):
    return selon('u' + cote, ['{{' + cote + '}}~\\unit{mm}', '{{eval:' + cote + '/10;d}}~\\unit{cm}',
                              '{{eval:' + cote + '/100;d}}~\\unit{dm}'])


def conversion(cote):
    return selon('u' + cote, [
        '$' + cote + ' = {{' + cote + '}}~\\unit{mm}$',
        '$' + cote + ' = {{eval:' + cote + '/10;d}}~\\unit{cm} = {{' + cote + '}}~\\unit{mm}$',
        '$' + cote + ' = {{eval:' + cote + '/100;d}}~\\unit{dm} = {{' + cote + '}}~\\unit{mm}$'])


F2_B = variation(
    '$ABC$ est un triangle tel que $AB = ' + longueur_unite('AB') + '$, $BC = ' + longueur_unite('BC')
    + '$ et $AC = ' + longueur_unite('AC') + '$.\n\n' + QUESTION_F2 + '\n\n' + choix(NATURES, melanger=False),
    F2_B_VARS,
    [case('{{r}}')],
    ['On écrit les trois longueurs dans la même unité, en millimètres : $1~\\unit{cm} = 10~\\unit{mm}$ '
     'et $1~\\unit{dm} = 100~\\unit{mm}$.',
     conversion('AB') + ' ; ' + conversion('BC') + ' ; ' + conversion('AC') + '.',
     RAPPEL_F2 + ' ' + selon('t', [CONCLUSION_F2[0], selon('s', CONCLUSION_F2[1:4]), CONCLUSION_F2[4]])],
    'Les longueurs ne sont pas dans la même unité : écris-les d\'abord toutes en millimètres.',
    conditions=conditions_quelconque(0) + ['t != 1 || v1 != v2', 't != 1 || v2 < 2*v1'],
)
# 60 mm, 6 cm et 0,6 dm (équilatéral) ; 45 mm, 4,5 cm et 3 cm (isocèle)
V_EQUI = {'t': '2', 's': '0', 'p': '0', 'AB': '60', 'BC': '60', 'AC': '60',
          'uAB': '0', 'uBC': '1', 'uAC': '2'}
V_ISO_B = {'t': '1', 's': '1', 'p': '0', 'AB': '50', 'BC': '50', 'AC': '35',
           'uAB': '0', 'uBC': '2', 'uAC': '1'}
V_QUELC = {'t': '0', 's': '0', 'p': '3', 'AB': '45', 'BC': '70', 'AC': '90',
           'uAB': '1', 'uBC': '2', 'uAC': '0'}
SPECS_F2_B = [
    spec('60 mm, 6 cm, 0,6 dm : équilatéral', 4, V_EQUI, 'correct', ['4']),
    spec('Erreur : quelconque (la conversion oubliée)', 4, V_EQUI, 'incorrect', ['0']),
    spec('Erreur : isocèle pour un équilatéral', 4, V_EQUI, 'incorrect', ['1']),
    spec('AB = 50 mm, BC = 0,5 dm, AC = 3,5 cm : isocèle en B', 4, V_ISO_B, 'correct', ['2']),
    spec('Erreur : le mauvais sommet (isocèle en A)', 4, V_ISO_B, 'incorrect', ['1']),
    spec('Erreur : quelconque (la conversion oubliée)', 4, V_ISO_B, 'incorrect', ['0']),
    spec('4,5 cm, 0,7 dm, 90 mm : quelconque', 4, V_QUELC, 'correct', ['0']),
]
ajouter('5f2c283f', [F2_A, F2_B], SPECS_F2_A + SPECS_F2_B)


# =============================================================================================
# F3 — f521ccf8 (3 variations d'origine : indices 3 et 4 ajoutés)
# =============================================================================================

# Une lettre dans le cadre 0..4 × 0..6 (centre (2 ; 3)), en traits exactement symétriques.
#   ('p', (x, y), …) ligne brisée ; ('a', cx, cy, r, début, fin) arc (sens trigonométrique) ;
#   ('c', cx, cy, r) cercle. axes : 'v' (x = 2), 'h' (y = 3).
LETTRES = [
    # un axe vertical
    ('A', 'v', [('p', (0, 0), (2, 6), (4, 0)), ('p', (1, 3), (3, 3))]),
    ('T', 'v', [('p', (0, 6), (4, 6)), ('p', (2, 6), (2, 0))]),
    ('V', 'v', [('p', (0, 6), (2, 0), (4, 6))]),
    ('M', 'v', [('p', (0, 0), (0, 6), (2, 2), (4, 6), (4, 0))]),
    ('Y', 'v', [('p', (0, 6), (2, 3), (4, 6)), ('p', (2, 3), (2, 0))]),
    ('U', 'v', [('p', (0, 6), (0, 2)), ('a', 2, 2, 2, 180, 360), ('p', (4, 2), (4, 6))]),
    # un axe horizontal
    ('B', 'h', [('p', (2, 0), (0, 0), (0, 6), (2, 6)), ('a', 2, 4.5, 1.5, 270, 450),
                ('p', (0, 3), (2, 3)), ('a', 2, 1.5, 1.5, 270, 450)]),
    ('C', 'h', [('a', 2.5, 3, 2.5, 45, 315)]),
    ('D', 'h', [('p', (1, 0), (0, 0), (0, 6), (1, 6)), ('a', 1, 3, 3, 270, 450)]),
    ('E', 'h', [('p', (4, 6), (0, 6), (0, 0), (4, 0)), ('p', (0, 3), (3, 3))]),
    ('K', 'h', [('p', (0, 0), (0, 6)), ('p', (4, 6), (0, 3), (4, 0))]),
    ('3', 'h', [('a', 2, 4.5, 1.5, 270, 510), ('a', 2, 1.5, 1.5, 210, 450)]),
    # deux axes
    ('H', 'vh', [('p', (0, 0), (0, 6)), ('p', (4, 0), (4, 6)), ('p', (0, 3), (4, 3))]),
    ('I', 'vh', [('p', (2, 0), (2, 6)), ('p', (1, 6), (3, 6)), ('p', (1, 0), (3, 0))]),
    ('X', 'vh', [('p', (0, 0), (4, 6)), ('p', (0, 6), (4, 0))]),
    ('8', 'vh', [('c', 2, 4.5, 1.5), ('c', 2, 1.5, 1.5)]),
    # aucun axe (N, S, Z reviennent en place après un demi-tour : ce n'est pas un pliage)
    ('F', '', [('p', (0, 0), (0, 6), (4, 6)), ('p', (0, 3), (3, 3))]),
    ('L', '', [('p', (0, 6), (0, 0), (3.5, 0))]),
    ('N', '', [('p', (0, 0), (0, 6), (4, 0), (4, 6))]),
    ('P', '', [('p', (0, 0), (0, 6), (2, 6)), ('a', 2, 4.5, 1.5, 270, 450), ('p', (2, 3), (0, 3))]),
    ('R', '', [('p', (0, 0), (0, 6), (2, 6)), ('a', 2, 4.5, 1.5, 270, 450), ('p', (2, 3), (0, 3)),
               ('p', (1.5, 3), (4, 0))]),
    ('S', '', [('a', 2, 4.5, 1.5, 30, 270), ('a', 2, 1.5, 1.5, 210, 450)]),
    ('Z', '', [('p', (0, 6), (4, 6), (0, 0), (4, 0))]),
]
# la lettre sans axe parmi quatre : des lettres seulement (pas les chiffres 3 et 8)
AVEC_AXE = [x for x in LETTRES if x[1] and not x[0].isdigit()]
SANS_AXE = [x for x in LETTRES if not x[1]]
DEMI_TOUR = {'N', 'S', 'Z'}
FENETRE_LETTRE = 'fenetre: -1.5 ; 5.5 ; -1 ; 7'
TRAIT = 'couleur="bleu", epaisseur=6'


def nb(x):
    return str(x)


def pt(x, y):
    return f'point({nb(x)}, {nb(y)}, visible=faux)'


def dessin(traits):
    lignes = []
    for tr in traits:
        if tr[0] == 'p':
            for (x1, y1), (x2, y2) in zip(tr[1:], tr[2:]):
                lignes.append(f'segment({pt(x1, y1)}, {pt(x2, y2)}, {TRAIT})')
        elif tr[0] == 'a':
            _, cx, cy, r, d, f = tr
            lignes.append(f'arc({pt(cx, cy)}, rayon={nb(r)}, debut={d}, fin={f}, {TRAIT})')
        else:
            _, cx, cy, r = tr
            lignes.append(f'cercle({pt(cx, cy)}, rayon={nb(r)}, {TRAIT})')
    return lignes


def axes(code):
    lignes = []
    if 'v' in code:
        lignes.append(f'droite({pt(2, 0)}, {pt(2, 6)}, trait="tirets", couleur="rouge", epaisseur=2)')
    if 'h' in code:
        lignes.append(f'droite({pt(0, 3)}, {pt(4, 3)}, trait="tirets", couleur="rouge", epaisseur=2)')
    return lignes


def nombre_axes(code):
    return len(code)


def nom(lettre):
    return ('le chiffre ' if lettre[0].isdigit() else 'la lettre ') + lettre[0]


def figure_lettre(v, lettres, avec_axes=False, retrait='', taille=None):
    """Bloc figure de la lettre numéro v de `lettres` (axes en tirets rouges si demandé)."""
    def corps(l):
        return ('\n' + retrait).join(dessin(l[2]) + (axes(l[1]) if avec_axes else []))
    tete = [FENETRE_LETTRE] + ([f'taille: {taille}'] if taille else [])
    tete += [
        'description: ' + selon(v, [nom(l)[0].upper() + nom(l)[1:] + ', dessiné en traits.'
                                    if l[0].isdigit() else
                                    nom(l)[0].upper() + nom(l)[1:] + ', dessinée en traits.'
                                    for l in lettres])
        + (' Ses axes de symétrie sont en tirets rouges.' if avec_axes else ''),
        '---',
        selon(v, [corps(l) for l in lettres]),
    ]
    return ('```figure\n' + '\n'.join(retrait + x for x in tete) + '\n' + retrait + '```')


def decrit(l):
    return decrit_genre(l).replace('pliée', 'plié') if l[0].isdigit() else decrit_genre(l)


def decrit_genre(l):
    if l[1] == 'v':
        return 'un axe, vertical : pliée à la verticale en son milieu, ses deux moitiés se superposent'
    if l[1] == 'h':
        return 'un axe, horizontal : pliée à l\'horizontale en son milieu, ses deux moitiés se superposent'
    if l[1] == 'vh':
        return ('deux axes, un vertical et un horizontal' +
                (' (ses traits obliques ne sont pas des axes : le cadre de la lettre n\'est pas un '
                 'carré, pliée en biais elle ne se superpose pas)' if l[0] == 'X' else ''))
    return ('aucun axe : pliée dans n\'importe quel sens, ses deux moitiés ne se superposent pas'
            + (' (elle revient en place après un demi-tour, mais un demi-tour n\'est pas un pliage)'
               if l[0] in DEMI_TOUR else ''))


COURT = {'v': 'un axe, vertical', 'h': 'un axe, horizontal', 'vh': 'deux axes, un vertical et un horizontal'}


# messages des erreurs prévues de (3), selon le nombre d'axes z (résolus comme le corrigé)
MSG_PLUS = ('Tu as compté un axe de trop : plie la figure le long de chaque droite que tu as trouvée, '
            'les deux moitiés doivent se superposer exactement.')
MOINS = [
    'Cette figure n\'a aucun axe : pliée à la verticale, à l\'horizontale ou en biais, ses deux '
    'moitiés ne se superposent pas. Revenir en place après un demi-tour, ce n\'est pas un pliage.',
    'Tu n\'as pas vu son axe : essaie de plier la figure à la verticale, puis à l\'horizontale.',
    'Tu as oublié un axe : essaie de plier la figure à la verticale, puis à l\'horizontale.']
DEUX = [
    'Cette figure n\'a aucun axe : plie-la le long de chaque droite que tu as comptée, ses deux '
    'moitiés ne se superposent jamais exactement.',
    'Tu as compté trop de droites : plie la figure le long de chacune, seules celles qui '
    'superposent exactement les deux moitiés sont des axes.',
    'Tu as compté les diagonales : pliée en biais, la figure ne se superpose pas, ce ne sont pas '
    'des axes. Plie pour vérifier.']
MSG_MOINS, MSG_DEUX = selon('z', MOINS), selon('z', DEUX)


# (3) une lettre ou un chiffre dessiné : combien d'axes ?
F3_A = variation(
    'Combien d\'axes de symétrie a ' + selon('l', [('ce chiffre' if x[0].isdigit() else 'cette lettre')
                                                     for x in LETTRES]) + ' ?\n\n'
    + figure_lettre('l', LETTRES) + '\n\nNombre d\'axes : $?$',
    [var('l', f'0..{len(LETTRES) - 1}'),
     var('z', 'eval:' + sel('l', [str(nombre_axes(x[1])) for x in LETTRES])),
     # erreurs prévues selon le nombre d'axes z : jamais de « −1 », trois réponses distinctes
     #   z = 0 : 1 (un axe vu à tort), 2 (le demi-tour de N, S, Z pris pour deux axes), 3
     #   z = 1 : 2 (un axe de trop), 0 (l'axe pas vu), 3
     #   z = 2 : 3 (un axe de trop), 1 (un axe oublié), 4 (les diagonales comptées)
     var('zp', 'eval:z+1'), var('zm', 'eval:' + sel('z', ['2', '0', '1'])),
     var('zd', 'eval:' + sel('z', ['3', '3', '4']))],
    [case('{{z}}', [
        erreur('{{zp}}', MSG_PLUS, 'Un axe de trop'),
        erreur('{{zm}}', MSG_MOINS, 'Un axe oublié, ou le demi-tour pris pour des axes'),
        erreur('{{zd}}', MSG_DEUX, 'Diagonales ou droites en trop comptées'),
    ])],
    ['Une droite est un axe de symétrie quand, en pliant la figure le long de cette droite, les deux '
     'moitiés se superposent exactement.',
     selon('l', [nom(x)[0].upper() + nom(x)[1:] + (' a ' if x[1] else ' n\'a ') + decrit(x) + '.'
                 for x in LETTRES])
     + '\n\n' + figure_lettre('l', LETTRES, avec_axes=True),
     'Nombre d\'axes : $' + couleur('{{z}}') + '$.'],
    'Imagine que tu plies la figure : à la verticale, à l\'horizontale, en biais. Les deux moitiés se '
    'superposent-elles exactement ?',
)
I_LETTRE = {x[0]: k for k, x in enumerate(LETTRES)}
SPECS_F3_A = [
    spec('A : 1', 3, {'l': str(I_LETTRE['A'])}, 'correct', ['1']),
    spec('Erreur : A, 2 (un axe de trop)', 3, {'l': str(I_LETTRE['A'])}, 'incorrect', ['2'], MSG_PLUS),
    spec('K : 1 (horizontal)', 3, {'l': str(I_LETTRE['K'])}, 'correct', ['1']),
    spec('Erreur : K, 0 (l\'axe horizontal pas vu)', 3, {'l': str(I_LETTRE['K'])}, 'incorrect', ['0'],
         MOINS[1]),
    spec('H : 2', 3, {'l': str(I_LETTRE['H'])}, 'correct', ['2']),
    spec('Erreur : H, 1 (le second axe oublié)', 3, {'l': str(I_LETTRE['H'])}, 'incorrect', ['1'], MOINS[2]),
    spec('N : 0', 3, {'l': str(I_LETTRE['N'])}, 'correct', ['0']),
    spec('Erreur : N, 2 (le demi-tour pris pour des axes)', 3, {'l': str(I_LETTRE['N'])}, 'incorrect', ['2'],
         MOINS[0]),
    spec('Erreur : S, 1 (un axe vu à tort)', 3, {'l': str(I_LETTRE['S'])}, 'incorrect', ['1'], MSG_PLUS),
    spec('Erreur : F, 3', 3, {'l': str(I_LETTRE['F'])}, 'incorrect', ['3'], DEUX[0]),
    spec('X : 2', 3, {'l': str(I_LETTRE['X'])}, 'correct', ['2']),
    spec('Erreur : X, 4 (les diagonales prises pour des axes)', 3, {'l': str(I_LETTRE['X'])}, 'incorrect',
         ['4'], DEUX[2]),
    spec('8 : 2', 3, {'l': str(I_LETTRE['8'])}, 'correct', ['2']),
]

# (4) la lettre sans axe parmi quatre (trois lettres à un axe au moins, deux à deux différentes)
F3_B = variation(
    'Quelle lettre n\'a aucun axe de symétrie ?\n\n````choix\n'
    + '\n'.join('- ' + figure_lettre(v, lettres, retrait='  ', taille='grande').lstrip()
                for v, lettres in [('w', SANS_AXE), ('a1', AVEC_AXE), ('a2', AVEC_AXE), ('a3', AVEC_AXE)])
    + '\n````',
    [var('w', f'0..{len(SANS_AXE) - 1}'), var('a1', f'0..{len(AVEC_AXE) - 1}'),
     var('a2', f'0..{len(AVEC_AXE) - 1}'), var('a3', f'0..{len(AVEC_AXE) - 1}')],
    [case('0')],
    ['On cherche, pour chaque lettre, une droite de pliage qui superpose ses deux moitiés.',
     ' ; '.join(selon(v, ['**' + x[0] + '** : ' + COURT[x[1]] for x in AVEC_AXE]) for v in ['a1', 'a2', 'a3'])
     + '.',
     selon('w', ['La lettre **' + x[0] + '** n\'a ' + texte_couleur('aucun axe') + ' : '
                 + decrit(x).split(' : ', 1)[1] + '.' for x in SANS_AXE])],
    'Pour chaque lettre, cherche une droite de pliage : à la verticale, puis à l\'horizontale.',
    conditions=['a1 != a2', 'a1 != a3', 'a2 != a3'],
)
I_AXE = {x[0]: k for k, x in enumerate(AVEC_AXE)}
I_SANS = {x[0]: k for k, x in enumerate(SANS_AXE)}
V_F3_B1 = {'w': str(I_SANS['N']), 'a1': str(I_AXE['K']), 'a2': str(I_AXE['A']), 'a3': str(I_AXE['H'])}
V_F3_B2 = {'w': str(I_SANS['R']), 'a1': str(I_AXE['X']), 'a2': str(I_AXE['C']), 'a3': str(I_AXE['U'])}
SPECS_F3_B = [
    spec('N parmi K, A, H : N', 4, V_F3_B1, 'correct', ['0']),
    spec('Erreur : K (son axe horizontal pas vu)', 4, V_F3_B1, 'incorrect', ['1']),
    spec('R parmi X, C, U : R', 4, V_F3_B2, 'correct', ['0']),
    spec('Erreur : X (ses axes pas vus)', 4, V_F3_B2, 'incorrect', ['1']),
]
ajouter('f521ccf8', [F3_A, F3_B], SPECS_F3_A + SPECS_F3_B)

print('Variations ajoutées : f06e45e8 +2, 5f2c283f +2, f521ccf8 +2')
