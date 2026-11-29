"""Ajoute les variations validées à trois modèles publiés de 6e, exportés de prod dans
scripts/questions/idees-6e-volumes-publies/ (chantier idees-6e-volumes).

Phase 0 du 2026-11-29 (« oui » de David aux trois fiches, journal docs/archive/wip/idees-6e-volumes/idees-6e-volumes-progress.md) :
- F1 → 5db370fc « Connaître le centimètre cube » (6-153) : la définition du cm³ en texte à trous
  (étiquettes + intrus : l'aire, le périmètre, carré, pavé, 1 cm², 1 mm) ;
- F2 → 0464c3f6 « Comparer les volumes de deux assemblages de cubes » (6-154) : un assemblage
  irrégulier face à un pavé droit de volume proche (à 2 cubes près), « le plus petit volume » ;
- F3 → 650dcfc6 « Volume d'un assemblage de cubes » (6-155) : grand pavé 4–6 × 3–5 × 3–5
  (36 à 150 cubes), beaucoup de cubes cachés : il faut multiplier.

Bornes de 6e : cm³ seulement ; bloc ```cubes au plus 6 × 6, hauteurs ≤ 6.
Les variations s'ajoutent À LA FIN ; seuls `variations` et `testSpecs` changent. Une case choix ou
un texte à trous ne porte pas d'erreurs prévues : les erreurs typiques sont dans les specs.
Le script repart du contenu de prod (comptes dans ORIGINE) : le relancer ne double rien.

Usage : python3 docs/wip/questions/idees-6e-volumes-publies.py scripts/questions/idees-6e-volumes-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'5db370fc': (3, 6), '0464c3f6': (3, 9), '650dcfc6': (3, 9)}


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon(v, textes, k=0, debut=0):
    """`{{if:v==debut|…|…}}` : le texte numéro v - debut."""
    if k == len(textes) - 1:
        return textes[k]
    return ('{{if:' + v + '==' + str(k + debut) + '|' + textes[k] + '|'
            + selon(v, textes, k + 1, debut) + '}}')


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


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


def rangee(n, h):
    """Rangée de n piles de hauteur h : `h h h`."""
    return ' '.join([h] * n)


def pave(l, lmin, lmax, p, pmin, pmax, h):
    """Hauteurs d'un pavé plein de l colonnes, p rangées, h étages (variables l, p, h)."""
    R = selon(l, [rangee(n, '{{' + h + '}}') for n in range(lmin, lmax + 1)], debut=lmin)
    return selon(p, [' / '.join([R] * n) for n in range(pmin, pmax + 1)], debut=pmin)


def hauteurs(l, p, h):
    """Valeur tirée de H pour un pavé l × p × h (dans les specs)."""
    return ' / '.join([' '.join([str(h)] * l)] * p)


# =============================================================================================
# F1 — 5db370fc (3 variations d'origine : indice 3 ajouté). La définition du cm³, à trous.
# =============================================================================================

DEF_CM3 = ('**Centimètre cube.** Un cube de $1~\\unit{cm}$ d\'arête a un volume de $1~\\unit{cm^3}$ '
           '(un centimètre cube). Un volume se mesure en unités « cube » : $\\unit{cm^3}$.')
F1 = variation(
    'Complète la définition avec les étiquettes.\n\n'
    + bloc('trous',
           selon('k', ['$1~\\unit{cm^3}$ est [le volume] d\'un [cube] de [$1~\\unit{cm}$] d\'arête.',
                       'Le volume d\'un [cube] de $1~\\unit{cm}$ d\'arête est [$1~\\unit{cm^3}$].']),
           selon('k', ['intrus: l\'aire ; le périmètre ; carré ; pavé ; $1~\\unit{mm}$',
                       'intrus: carré ; pavé ; $1~\\unit{cm}$ ; $1~\\unit{cm^2}$'])),
    [var('k', '0..1')],
    [],
    [DEF_CM3,
     selon('k', ['$1~\\unit{cm^3}$ est $' + couleur('\\text{le volume}') + '$ d\'un $'
                 + couleur('\\text{cube}') + '$ de $' + couleur('1~\\unit{cm}') + '$ d\'arête : '
                 'pas une aire (c\'est le $\\unit{cm^2}$, pour un carré), pas une longueur.',
                 'Le volume d\'un $' + couleur('\\text{cube}') + '$ de $1~\\unit{cm}$ d\'arête est $'
                 + couleur('1~\\unit{cm^3}') + '$ : le $\\unit{cm^2}$ mesure l\'aire d\'un carré, '
                 'le $\\unit{cm}$ une longueur.'])],
    'Un volume se mesure avec des unités « cube », et on remplit l\'espace avec des cubes, pas avec des carrés.',
)
# Ordre affiché des étiquettes : positions relevées par `question:specs` (voir le journal).
SPECS_F1 = [
    # k = 0, ordre affiché : carré, l'aire, pavé, le périmètre, 1 cm, 1 mm, cube, le volume
    spec('Définition : le volume, cube, 1 cm', 3, {'k': '0'}, 'correct', ['7', '6', '4']),
    spec('Erreur : l\'aire', 3, {'k': '0'}, 'incorrect', ['1', '6', '4']),
    spec('Erreur : un carré', 3, {'k': '0'}, 'incorrect', ['7', '0', '4']),
    spec('Erreur : 1 mm', 3, {'k': '0'}, 'incorrect', ['7', '6', '5']),
    # k = 1, ordre affiché : pavé, carré, (1 cm, 1 cm²), 1 cm³, cube
    spec('Le volume d\'un cube : 1 cm³', 3, {'k': '1'}, 'correct', ['5', '4']),
    spec('Erreur : un carré', 3, {'k': '1'}, 'incorrect', ['1', '4']),
    spec('Erreur : une longueur ou une aire', 3, {'k': '1'}, 'incorrect', ['5', '3']),
]

# =============================================================================================
# F2 — 0464c3f6 (3 variations d'origine : indice 3 ajouté). Assemblage face à un pavé droit.
# =============================================================================================

SA = 'a+b+c+d+f+g'
SB = '2*l*h'
F2 = variation(
    'Les cubes sont tous identiques.\n\n**Assemblage A**\n\n'
    + bloc('cubes', 'hauteurs: {{a}} {{b}} {{c}} / {{d}} {{f}} {{g}}')
    + '\n\n**Assemblage B** (un pavé droit)\n\n'
    + bloc('cubes', 'hauteurs: {{H}}')
    + '\n\nLequel a le plus **petit** volume ?\n\n'
    + bloc('choix', 'melanger: non', "- L'assemblage A", "- L'assemblage B", '- Ils ont le même volume.'),
    [var('a', '1..3'), var('b', '1..3'), var('c', '1..3'),
     var('d', '1..{{a}}'), var('f', '1..{{b}}'), var('g', '1..{{c}}'),
     var('l', '2..4'), var('h', '1..3'),
     var('H', selon('l', [rangee(n, '{{h}}') + ' / ' + rangee(n, '{{h}}') for n in range(2, 5)], debut=2))],
    [{'expectedAnswer': '{{if:' + SA + '<' + SB + '|0|{{if:' + SA + '>' + SB + '|1|2}}}}'}],
    ['**Les cubes sont identiques** : celui qui a le moins de cubes a le plus petit volume, quelle que soit sa forme.',
     'A, pile par pile : ${{a}} + {{b}} + {{c}} + {{d}} + {{f}} + {{g}} = {{eval:' + SA + '}}$ cubes.',
     'B, étage par étage : un étage a $2$ rangées de ${{l}}$ cubes, soit ${{eval:2*l}}$ cubes ; '
     '{{if:h==1|un seul étage : ${{eval:2*l}}$ cubes.|${{h}}$ étages : ${{eval:2*l}} \\times {{h}} = {{eval:' + SB + '}}$ cubes.}}',
     '{{if:' + SA + '<' + SB + '|$' + couleur('\\text{A}') + '$ a le plus petit volume.|{{if:' + SA + '>' + SB
     + '|$' + couleur('\\text{B}') + '$ a le plus petit volume.|$' + couleur('\\text{Ils ont le même volume}')
     + '$, même si leurs formes sont différentes.}}}}'],
    'Compte les cubes de chaque assemblage : A pile par pile, B étage par étage.',
    conditions=[SA + '-' + SB + '<=2', SB + '-(' + SA + ')<=2'],
)
SPECS_F2 = [
    spec('A (10) plus petit que le pavé 3 × 2 × 2 (12)', 3,
         {'a': '3', 'b': '2', 'c': '1', 'd': '2', 'f': '1', 'g': '1', 'l': '3', 'h': '2',
          'H': hauteurs(3, 2, 2)}, 'correct', ['0']),
    spec('Erreur : B, plus gros à l\'œil', 3,
         {'a': '3', 'b': '2', 'c': '1', 'd': '2', 'f': '1', 'g': '1', 'l': '3', 'h': '2',
          'H': hauteurs(3, 2, 2)}, 'incorrect', ['1']),
    spec('Le pavé 2 × 2 × 3 (12) plus petit que A (13)', 3,
         {'a': '3', 'b': '3', 'c': '2', 'd': '2', 'f': '2', 'g': '1', 'l': '2', 'h': '3',
          'H': hauteurs(2, 2, 3)}, 'correct', ['1']),
    spec('Erreur : A, plus bas', 3,
         {'a': '3', 'b': '3', 'c': '2', 'd': '2', 'f': '2', 'g': '1', 'l': '2', 'h': '3',
          'H': hauteurs(2, 2, 3)}, 'incorrect', ['0']),
    spec('Même volume : A 8, pavé 4 × 2 × 1', 3,
         {'a': '2', 'b': '1', 'c': '1', 'd': '2', 'f': '1', 'g': '1', 'l': '4', 'h': '1',
          'H': hauteurs(4, 2, 1)}, 'correct', ['2']),
    spec('Erreur : même volume, B plus large', 3,
         {'a': '2', 'b': '1', 'c': '1', 'd': '2', 'f': '1', 'g': '1', 'l': '4', 'h': '1',
          'H': hauteurs(4, 2, 1)}, 'incorrect', ['0']),
]

# =============================================================================================
# F3 — 650dcfc6 (3 variations d'origine : indice 3 ajouté). Grand pavé : il faut multiplier.
# =============================================================================================

VISIBLES = 'l*p*h-(l-1)*(p-1)*(h-1)'
MSG_VISIBLES = 'Tu as compté seulement les cubes que tu vois : il y en a aussi, cachés, derrière et dessous.'
MSG_SOMME = 'Tu as additionné les trois dimensions : il faut compter les cubes d\'un étage, puis multiplier par le nombre d\'étages.'
MSG_ETAGE = 'Tu as compté un seul étage : il y en a ${{h}}$ empilés.'
F3 = variation(
    'Chaque cube a une arête de $1~\\unit{cm}$. Ce pavé droit est plein. Quel est son volume ?\n\n'
    + bloc('cubes', 'hauteurs: {{H}}')
    + '\n\n$$?~\\text{cm}^3$$',
    [var('l', '4..6'), var('p', '3..5'), var('h', '3..5'),
     var('H', pave('l', 4, 6, 'p', 3, 5, 'h'))],
    [{'expectedAnswer': '{{eval:l*p*h}}',
      'expectedErrors': [
          {'answer': '{{eval:' + VISIBLES + '}}', 'message': MSG_VISIBLES, 'label': 'Cubes visibles seulement'},
          {'answer': '{{eval:l+p+h}}', 'message': MSG_SOMME, 'label': 'Somme des trois dimensions'},
          {'answer': '{{eval:l*p}}', 'message': MSG_ETAGE, 'label': 'Un seul étage'},
      ]}],
    ['**Étage par étage.** Beaucoup de cubes sont cachés : on ne les compte pas un par un.',
     'Un étage a ${{p}}$ rangées de ${{l}}$ cubes : ${{l}} \\times {{p}} = {{eval:l*p}}$ cubes.',
     'Il y a ${{h}}$ étages : ${{eval:l*p}} \\times {{h}} = {{eval:l*p*h}}$ cubes.',
     'Un cube d\'arête $1~\\unit{cm}$ a un volume de $1~\\unit{cm^3}$. Le volume est $'
     + couleur('{{eval:l*p*h}}~\\unit{cm^3}') + '$.'],
    'Compte les cubes d\'un étage (le nombre de rangées et de cubes par rangée), puis le nombre d\'étages.',
)
V3 = {'l': '5', 'p': '4', 'h': '3', 'H': hauteurs(5, 4, 3)}
SPECS_F3 = [
    spec('Pavé 5 × 4 × 3 : 60 cm³', 3, V3, 'correct', ['60']),
    spec('Erreur : cubes visibles (60 − 24 = 36)', 3, V3, 'incorrect', ['36'], MSG_VISIBLES),
    spec('Erreur : 5 + 4 + 3 = 12', 3, V3, 'incorrect', ['12'], MSG_SOMME),
    spec('Erreur : un étage, 20', 3, V3, 'incorrect', ['20'], 'Tu as compté un seul étage : il y en a $3$ empilés.'),
    spec('Le plus grand : 6 × 5 × 5 = 150', 3, {'l': '6', 'p': '5', 'h': '5', 'H': hauteurs(6, 5, 5)}, 'correct', ['150']),
]

ajouter('5db370fc', [F1], SPECS_F1)
ajouter('0464c3f6', [F2], SPECS_F2)
ajouter('650dcfc6', [F3], SPECS_F3)
print('Variations ajoutées : 5db370fc +1, 0464c3f6 +1, 650dcfc6 +1')
