"""Écrit les 8 modèles « Place les nombres, puis calcule » dans scripts/questions/operation-placer/.

Chantier `questions-operation-placer` (journal docs/archive/wip/questions-operation-placer-progress.md,
phase 0 validée par David le 2026-12-10, P1 à P5).

- Le bloc ```operation avec `placer: oui` (outil 119, #3838) pose chaque nombre collé à gauche ;
  l'élève le décale avec ◀ ▶ puis calcule et, avec des décimaux, pose la virgule du résultat.
- La case de l'opération vaut le résultat seul quand tous les nombres sont bien placés, sinon le
  résultat suivi des décalages (`1332@0;-2`) : toujours faux. Pas d'erreurs prévues (case geste).
- Plages : les nombres n'ont jamais la même forme (autant de chiffres avant ET après la virgule),
  sinon ils arriveraient déjà bien placés ; les `mod(…, 10) != 0` gardent le dernier chiffre
  décimal (12,50 s'écrirait 12,5).
- Soustraction : méthode par cassage (P3). Niveau 2 (P4).
- Le champ `rangement` sert à `migration-rangement.ts` (nœud + tag, après la création en prod).
"""
import json
import os
import sys
from decimal import Decimal

DOSSIER = sys.argv[1]

# --- Briques -----------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


SIGNE = {'+': '+', '-': '−'}
TEX = {'+': '+', '-': '-'}
MOT = {'+': 'addition', '-': 'soustraction'}

HINT_ENTIERS = ('Avant de calculer, place les nombres : unités sous unités, dizaines sous '
                'dizaines… Le dernier chiffre de chaque nombre va dans la même colonne.')
HINT_DECIMAUX = ('Avant de calculer, place les nombres : unités sous unités, les virgules '
                 'l’une sous l’autre. Un nombre entier a sa virgule juste après son chiffre des '
                 'unités.')


def bloc(calcul, op, placer, indent=''):
    lignes = ['```operation', 'calcul: ' + calcul]
    if placer:
        lignes.append('placer: oui')
    lignes.append('retenues: oui' if op == '+' else 'méthode: cassage')
    if not placer:
        lignes.append('cases: aucune')
    lignes.append('```')
    return ('\n' + indent).join(lignes)


def fr(x):
    """Écriture française d'un Decimal (virgule, sans zéro final)."""
    s = format(x.normalize(), 'f')
    return s.replace('.', ',')


# Un terme : (variables, conditions, écriture dans le bloc, écriture LaTeX, valeur(vals) → Decimal)
# Une forme : liste de termes + exemple de spec.


def ent(nom, plage):
    return ([var(nom, plage)], [], '{{' + nom + '}}', lambda v, n=nom: Decimal(v[n]))


def dec(nom, plage, k):
    return ([var(nom, plage)], ['mod(' + nom + ',10) != 0'],
            '{{eval:' + nom + '/' + str(10 ** k) + ';d}}',
            lambda v, n=nom, k=k: Decimal(v[n]) / (10 ** k))


def variation(op, termes, conditions_en_plus, decimaux, vars_en_plus=None):
    variables = (vars_en_plus or []) + [x for t in termes for x in t[0]]
    conditions = [c for t in termes for c in t[1]] + conditions_en_plus
    calcul = (' ' + SIGNE[op] + ' ').join(t[2] for t in termes)
    calcul_tex = (' ' + TEX[op] + ' ').join(t[2] for t in termes)
    total = ('eval:' + (' ' + TEX[op] + ' ').join('(' + t[2][7:-4] + ')' if t[2].startswith('{{eval:')
                                                   else t[2][2:-2] for t in termes))
    placer = ('On place les nombres : unités sous unités'
              + (', les virgules l’une sous l’autre.' if decimaux
                 else ', dizaines sous dizaines… Le dernier chiffre de chaque nombre va dans '
                 'la colonne des unités.'))
    if decimaux and any(not t[2].startswith('{{eval:') for t in termes):
        placer += (' Un nombre entier a sa virgule, qu’on n’écrit pas, juste après son chiffre '
                   'des unités.')
    calculer = ('On calcule colonne par colonne, en partant de la droite'
                + (' ; la virgule du résultat se pose sous les autres virgules.' if decimaux
                   else '.'))
    steps = [
        placer,
        calculer,
        bloc(calcul, op, placer=False),
        '$$' + calcul_tex + ' = \\textcolor{{{color:primary.0}}}{{{' + total
        + (';d' if decimaux else '') + '}}}$$',
    ]
    return {'statement': 'Place les nombres, puis calcule.\n\n' + bloc(calcul, op, placer=True),
            'variables': variables, 'conditions': conditions, 'blanks': [],
            'hint': HINT_DECIMAUX if decimaux else HINT_ENTIERS,
            'correction': {'steps': steps}}


def specs(op, i, termes, vals, decimaux):
    valeurs = [t[3](vals) for t in termes]
    total = valeurs[0]
    for x in valeurs[1:]:
        total = total + x if op == '+' else total - x
    juste = fr(total)
    nom = (' ' + SIGNE[op] + ' ').join(fr(x) for x in valeurs)
    decalage = '@' + ';'.join(['0'] * (len(termes) - 1) + ['-1'])
    faux = fr(total + (Decimal(1) if op == '+' else Decimal(10)))
    out = [
        spec(nom + ' = ' + juste + ', bien placés', i, vals, 'correct', [juste]),
        spec(nom + ' : résultat juste, dernier nombre mal placé', i, vals, 'incorrect',
             [juste + decalage]),
        spec(nom + ' : bien placés, résultat faux (' + faux + ')', i, vals, 'incorrect', [faux]),
    ]
    if decimaux:
        sans_virgule = juste.replace(',', '')
        out.append(spec(nom + ' : virgule oubliée (' + sans_virgule + ')', i, vals, 'incorrect',
                        [sans_virgule]))
    return out


def modele(grade, title, description, op, formes, decimaux, noeud, point):
    variations, tests = [], []
    for i, (termes, cond, vals, extra) in enumerate(formes):
        variations.append(variation(op, termes, cond, decimaux, extra))
        tests += specs(op, i, termes, vals, decimaux)
    return {'title': title, 'description': description, 'grades': [grade], 'level': 2,
            'delay': 180, 'status': 'draft', 'variations': variations, 'testSpecs': tests,
            'rangement': {'noeud': noeud, 'point': point}}


# --- Formes ------------------------------------------------------------------------------
# (termes, conditions, valeurs de la spec, variables en plus)

CE1_ADD = [
    # 345 + 27
    ([ent('a', '101..999'), ent('b', '11..99')], ['a + b <= 999'], {'a': '345', 'b': '27'}, None),
    # 408 + 6
    ([ent('a', '101..999'), ent('b', '1..9')], ['a + b <= 999'], {'a': '408', 'b': '6'}, None),
    # 125 + 46 + 8
    ([ent('a', '101..999'), ent('b', '11..99'), ent('c', '1..9')], ['a + b + c <= 999'],
     {'a': '125', 'b': '46', 'c': '8'}, None),
]
CE1_SUB = [
    # 345 − 27 (un échange)
    ([ent('a', '101..999'), ent('b', '11..99')], ['mod(b,10) > mod(a,10)', 'mod(a,100) >= 10'],
     {'a': '345', 'b': '27'}, None),
    # 582 − 9
    ([ent('a', '101..999'), ent('b', '1..9')], ['b > mod(a,10)', 'mod(a,100) >= 10'],
     {'a': '582', 'b': '9'}, None),
    # 604 − 38 (zéro au milieu)
    ([ent('a', 'eval:100*a1 + a3'), ent('b', '11..99')], ['mod(b,10) > a3'],
     {'a1': '6', 'a3': '4', 'a': '604', 'b': '38'}, [var('a1', '1..9'), var('a3', '0..8')]),
]
CE2_ADD = [
    # 1 245 + 87
    ([ent('a', '1001..9999'), ent('b', '11..99')], ['a + b <= 9999'],
     {'a': '1245', 'b': '87'}, None),
    # 3 062 + 415
    ([ent('a', '1001..9999'), ent('b', '101..999')], ['a + b <= 9999'],
     {'a': '3062', 'b': '415'}, None),
    # 1 245 + 387 + 56
    ([ent('a', '1001..9999'), ent('b', '101..999'), ent('c', '11..99')], ['a + b + c <= 9999'],
     {'a': '1245', 'b': '387', 'c': '56'}, None),
]
CE2_SUB = [
    # 1 245 − 87
    ([ent('a', '1001..9999'), ent('b', '11..99')], ['mod(b,10) > mod(a,10)'],
     {'a': '1245', 'b': '87'}, None),
    # 2 031 − 456
    ([ent('a', '1001..9999'), ent('b', '101..999')], ['mod(b,10) > mod(a,10)'],
     {'a': '2031', 'b': '456'}, None),
    # 5 004 − 38 (zéros au milieu)
    ([ent('a', 'eval:1000*a1 + a4'), ent('b', '11..99')], ['mod(b,10) > a4'],
     {'a1': '5', 'a4': '4', 'a': '5004', 'b': '38'}, [var('a1', '1..9'), var('a4', '0..8')]),
]


def decimaux(op):
    return [
        # 125,4 ± 3,75
        ([dec('A', '1001..9999', 1), dec('B', '101..999', 2)], [], {'A': '1254', 'B': '375'},
         None),
        # 25,06 ± 7,3
        ([dec('A', '1001..9999', 2), dec('B', '11..99', 1)], [], {'A': '2506', 'B': '73'}, None),
        # 47 ± 3,85
        ([ent('n', '11..99'), dec('B', '101..999', 2)], [], {'n': '47', 'B': '385'}, None),
    ]


SIXIEME_ADD = decimaux('+') + [
    # 12,345 + 6,7
    ([dec('A', '10001..99999', 3), dec('B', '11..99', 1)], [], {'A': '12345', 'B': '67'}, None),
    # 15,8 + 4,25 + 0,7
    ([dec('A', '101..999', 1), dec('B', '101..999', 2), dec('C', '1..9', 1)], [],
     {'A': '158', 'B': '425', 'C': '7'}, None),
]
SIXIEME_SUB = decimaux('-') + [
    # 12,345 − 6,7
    ([dec('A', '10001..99999', 3), dec('B', '11..99', 1)], [], {'A': '12345', 'B': '67'}, None),
    # 30 − 4,85 (entier rond)
    ([ent('n', '10..90'), dec('B', '101..999', 2)], ['mod(n,10) == 0'],
     {'n': '30', 'B': '485'}, None),
]

# --- Les huit modèles --------------------------------------------------------------------

NOEUD_ENTIERS = 'Nombres et calculs > Entiers : addition et soustraction > calcul posé'
NOEUD_DECIMAUX = {'+': 'Nombres et calculs > Décimaux : calculs > addition',
                  '-': 'Nombres et calculs > Décimaux : calculs > soustraction'}

MODELES = {
    '01-ce1-addition-placer': modele(
        'CE1', 'Place les nombres et calcule une addition',
        'Addition posée où l’élève place lui-même les nombres : 345 + 27 ; 408 + 6 ; 125 + 46 + 8',
        '+', CE1_ADD, False, NOEUD_ENTIERS, 'CE1-022'),
    '02-ce1-soustraction-placer': modele(
        'CE1', 'Place les nombres et calcule une soustraction',
        'Soustraction posée (cassage) où l’élève place lui-même les nombres : 345 − 27 ; 582 − 9 ; '
        '604 − 38',
        '-', CE1_SUB, False, NOEUD_ENTIERS, 'CE1-100'),
    '03-ce2-addition-placer': modele(
        'CE2', 'Place les nombres et calcule une addition (jusqu’à 10 000)',
        'Addition posée où l’élève place lui-même les nombres : 1 245 + 87 ; 3 062 + 415 ; '
        '1 245 + 387 + 56',
        '+', CE2_ADD, False, NOEUD_ENTIERS, 'CE2-016'),
    '04-ce2-soustraction-placer': modele(
        'CE2', 'Place les nombres et calcule une soustraction (jusqu’à 10 000)',
        'Soustraction posée (cassage) où l’élève place lui-même les nombres : 1 245 − 87 ; '
        '2 031 − 456 ; 5 004 − 38',
        '-', CE2_SUB, False, NOEUD_ENTIERS, 'CE2-090'),
    '05-cm1-addition-decimaux-placer': modele(
        'CM1', 'Place les nombres et calcule une addition de décimaux',
        'Addition posée de décimaux où l’élève place les nombres et la virgule : 125,4 + 3,75 ; '
        '25,06 + 7,3 ; 47 + 3,85',
        '+', decimaux('+'), True, NOEUD_DECIMAUX['+'], 'CM1-050'),
    '06-cm1-soustraction-decimaux-placer': modele(
        'CM1', 'Place les nombres et calcule une soustraction de décimaux',
        'Soustraction posée de décimaux (cassage) où l’élève place les nombres et la virgule : '
        '125,4 − 3,75 ; 25,06 − 7,3 ; 47 − 3,85',
        '-', decimaux('-'), True, NOEUD_DECIMAUX['-'], 'CM1-165'),
    '07-6-addition-decimaux-placer': modele(
        '6', 'Place les nombres et calcule une addition de décimaux (jusqu’aux millièmes)',
        'Addition posée de décimaux où l’élève place les nombres et la virgule : 125,4 + 3,75 ; '
        '25,06 + 7,3 ; 47 + 3,85 ; 12,345 + 6,7 ; 15,8 + 4,25 + 0,7',
        '+', SIXIEME_ADD, True, NOEUD_DECIMAUX['+'], '6-114'),
    '08-6-soustraction-decimaux-placer': modele(
        '6', 'Place les nombres et calcule une soustraction de décimaux (jusqu’aux millièmes)',
        'Soustraction posée de décimaux (cassage) où l’élève place les nombres et la virgule : '
        '125,4 − 3,75 ; 25,06 − 7,3 ; 47 − 3,85 ; 12,345 − 6,7 ; 30 − 4,85',
        '-', SIXIEME_SUB, True, NOEUD_DECIMAUX['-'], '6-198'),
}

os.makedirs(DOSSIER, exist_ok=True)
for nom, m in MODELES.items():
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Réécrire un lot déjà créé : garder l'`id` posé par create-questions --publier
    if os.path.exists(chemin):
        ancien = json.load(open(chemin))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(MODELES), 'modèles écrits dans', DOSSIER)
