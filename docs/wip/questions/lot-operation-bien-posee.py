"""Écrit les 6 modèles « Quelle opération est bien posée ? » dans scripts/questions/operation-bien-posee/.

Chantier `operation-alignement`, PR 2 (journal docs/wip/operation-alignement-progress.md,
« Lot de modèles : phase 0 », décisions de David du 2026-12-10, L1 à L4).

- Le bloc ```operation en `cases: termes` pose les nombres seuls ; `alignement: gauche | droite`
  les pose mal exprès (PR 1, #3824). Chaque grille est un choix d'un bloc ````choix (clôture de
  quatre accents graves : un choix contient un bloc).
- Décimaux : trois grilles (bien posée, gauche, droite). Conditions : jamais autant de chiffres
  avant la virgule (sinon `gauche` = la bonne grille), jamais autant après (sinon `droite` = la
  bonne), jamais autant de chiffres en tout (sinon `gauche` = `droite` : 12,5 et 3,75, vu par
  `sonde-operations.ts` ; la forme 12,5 + 3,75 de la phase 0 est remplacée par 124,75 + 8,3). Les plages ci-dessous le garantissent par construction ; les `mod(…, 10) != 0` gardent
  le dernier chiffre décimal (sinon 12,50 s'écrit 12,5 et perd une décimale).
- Entiers (CE2) : `droite` est refusé par le bloc (des entiers calés à droite sont bien posés) ;
  une seule mauvaise grille → L1 : deux calculs, chacun bien posé et calé à gauche, quatre choix,
  « Coche les … bien posées. » (deux à cocher). Les longueurs diffèrent par construction.
- Réponse d'une case choix = indices d'origine cochés, triés, séparés par `;`.
- Le champ `rangement` sert à `migration-rangement.ts` (nœud + tag, après la création en prod).
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

# --- Briques -----------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


def grille(calcul, alignement=None, indent='  '):
    lignes = ['```operation', 'calcul: ' + calcul, 'cases: termes']
    if alignement:
        lignes.append('alignement: ' + alignement)
    lignes.append('```')
    return ('\n' + indent).join(lignes)


def choix(grilles, plusieurs=False):
    tete = ['````choix'] + (['plusieurs: oui'] if plusieurs else [])
    return '\n'.join(tete + ['- ' + g for g in grilles] + ['````'])


def modele(grade, title, description, variations, specs, noeud, point):
    return {'title': title, 'description': description, 'grades': [grade], 'level': 1,
            'delay': 60, 'status': 'draft', 'variations': variations, 'testSpecs': specs,
            'rangement': {'noeud': noeud, 'point': point}}


def variation(statement, variables, conditions, attendu, steps, hint):
    return {'statement': statement, 'variables': variables, 'conditions': conditions,
            'blanks': [{'expectedAnswer': attendu}], 'hint': hint,
            'correction': {'steps': steps}}


SIGNE = {'+': '+', '-': '-'}
MOT = {'+': 'addition', '-': 'soustraction'}
MOTS = {'+': 'additions', '-': 'soustractions'}
TEX = {'+': '+', '-': '-'}

# --- Décimaux (CM1, 6e) ------------------------------------------------------------------
# Chaque forme : (variables, conditions, écriture de A, écriture de B, avant/après de A et B)
# A est toujours le plus grand (plus de chiffres avant la virgule) : la soustraction est posée
# le premier terme en haut.

FORMES_DECIMAUX = {
    # 125,4 et 3,75
    'centaines-dixiemes': (
        [var('A', '1001..9999'), var('B', '101..999')],
        ['mod(A,10) != 0', 'mod(B,10) != 0'],
        '{{eval:A/10;d}}', '{{eval:B/100;d}}',
        ('dixièmes', 'centièmes'),
        ({'A': '1254', 'B': '375'}, '125,4', '3,75'),
    ),
    # 25,06 et 7,3
    'centiemes-dixiemes': (
        [var('A', '1001..9999'), var('B', '11..99')],
        ['mod(A,10) != 0', 'mod(B,10) != 0'],
        '{{eval:A/100;d}}', '{{eval:B/10;d}}',
        ('centièmes', 'dixièmes'),
        ({'A': '2506', 'B': '73'}, '25,06', '7,3'),
    ),
    # 124,75 et 8,3
    'centaines-centiemes': (
        [var('A', '10001..99999'), var('B', '11..99')],
        ['mod(A,10) != 0', 'mod(B,10) != 0'],
        '{{eval:A/100;d}}', '{{eval:B/10;d}}',
        ('centièmes', 'dixièmes'),
        ({'A': '12475', 'B': '83'}, '124,75', '8,3'),
    ),
    # 47 et 3,85 (6e)
    'entier-centiemes': (
        [var('A', '11..99'), var('B', '101..999')],
        ['mod(B,10) != 0'],
        '{{A}}', '{{eval:B/100;d}}',
        (None, 'centièmes'),
        ({'A': '47', 'B': '385'}, '47', '3,85'),
    ),
    # 12,345 et 6,7 (6e)
    'milliemes-dixiemes': (
        [var('A', '10001..99999'), var('B', '11..99')],
        ['mod(A,10) != 0', 'mod(B,10) != 0'],
        '{{eval:A/1000;d}}', '{{eval:B/10;d}}',
        ('millièmes', 'dixièmes'),
        ({'A': '12345', 'B': '67'}, '12,345', '6,7'),
    ),
}

HINT_DECIMAUX = ('Pour poser, on met les unités sous les unités : les virgules sont alors '
                 'l’une sous l’autre.')


def variation_decimaux(op, forme):
    variables, conditions, a, b, (fin_a, fin_b), _ = FORMES_DECIMAUX[forme]
    calcul = a + ' ' + SIGNE[op] + ' ' + b
    enonce = ('Quelle ' + MOT[op] + ' est bien posée ?\n\n'
              + choix([grille(calcul), grille(calcul, 'gauche'), grille(calcul, 'droite')]))
    a_tex, b_tex = '$' + a + '$', '$' + b + '$'
    if fin_a is None:
        droite = (a_tex + ' est un nombre entier : sa virgule, qu’on n’écrit pas, est juste '
                  'après son chiffre des unités. Calée à droite, son chiffre des unités est sous '
                  'les ' + fin_b + ' de ' + b_tex + ' : la grille est fausse.')
    else:
        droite = ('Calée à droite, les derniers chiffres sont l’un sous l’autre, mais ' + a_tex
                  + ' s’arrête aux ' + fin_a + ' et ' + b_tex + ' aux ' + fin_b
                  + ' : les virgules ne sont pas alignées, la grille est fausse.')
    steps = [
        'Pour poser une ' + MOT[op] + ', on met les unités sous les unités, les dixièmes sous '
        'les dixièmes… : les virgules sont l’une sous l’autre.',
        'Calée à gauche, le premier chiffre de ' + b_tex + ' est sous le premier chiffre de '
        + a_tex + ', mais ' + a_tex + ' a plus de chiffres avant la virgule : les unités ne sont '
        'pas l’une sous l’autre, la grille est fausse.',
        droite,
        '$\\textcolor{{{color:primary.0}}}{\\text{L’' + MOT[op] + ' bien posée}}$ :\n\n'
        + grille(calcul, indent=''),
    ]
    return variation(enonce, variables, conditions, '0', steps, HINT_DECIMAUX)


def specs_decimaux(op, formes):
    out = []
    for i, forme in enumerate(formes):
        vals, sa, sb = FORMES_DECIMAUX[forme][5]
        nom = sa + ' ' + SIGNE[op] + ' ' + sb
        out.append(spec(nom + ' : la grille bien posée', i, vals, 'correct', ['0']))
        out.append(spec(nom + ' : erreur, calée à gauche', i, vals, 'incorrect', ['1']))
        out.append(spec(nom + ' : erreur, calée à droite', i, vals, 'incorrect', ['2']))
    return out


# --- Entiers (CE2) -----------------------------------------------------------------------
# Deux calculs de même forme (lettres a, b, c puis p, q, r) ; quatre choix : calcul 1 bien posé,
# calcul 1 calé à gauche, calcul 2 bien posé, calcul 2 calé à gauche → réponse « 0;2 ».

FORMES_ENTIERS = {
    '+': [
        # 345 + 27
        ([('a', '101..999'), ('b', '11..99')], {'a': '345', 'b': '27', 'p': '512', 'q': '64'}),
        # 1 245 + 87 (ou 1 245 + 387)
        ([('a', '1001..9999'), ('b', '11..999')],
         {'a': '1245', 'b': '87', 'p': '3062', 'q': '415'}),
        # 1 245 + 387 + 56
        ([('a', '1001..9999'), ('b', '101..999'), ('c', '11..99')],
         {'a': '1245', 'b': '387', 'c': '56', 'p': '2318', 'q': '604', 'r': '73'}),
    ],
    '-': [
        # 345 − 27
        ([('a', '101..999'), ('b', '11..99')], {'a': '345', 'b': '27', 'p': '512', 'q': '64'}),
        # 1 245 − 87
        ([('a', '1001..9999'), ('b', '11..99')],
         {'a': '1245', 'b': '87', 'p': '3062', 'q': '45'}),
        # 2 031 − 456
        ([('a', '1001..9999'), ('b', '101..999')],
         {'a': '2031', 'b': '456', 'p': '5120', 'q': '738'}),
    ],
}
SECOND = {'a': 'p', 'b': 'q', 'c': 'r'}

HINT_ENTIERS = ('Pour poser, on met les unités sous les unités, les dizaines sous les dizaines… '
                'en partant de la droite.')


def variation_entiers(op, lettres):
    noms = [n for n, _ in lettres]
    variables = [var(n, e) for n, e in lettres] + [var(SECOND[n], e) for n, e in lettres]
    calcul1 = (' ' + SIGNE[op] + ' ').join('{{' + n + '}}' for n in noms)
    calcul2 = (' ' + SIGNE[op] + ' ').join('{{' + SECOND[n] + '}}' for n in noms)
    conditions = ['a != p']
    enonce = ('Coche les ' + MOTS[op] + ' bien posées.\n\n'
              + choix([grille(calcul1), grille(calcul1, 'gauche'),
                       grille(calcul2), grille(calcul2, 'gauche')], plusieurs=True))
    dernier = '${{' + noms[-1] + '}}$'
    steps = [
        'Pour poser une ' + MOT[op] + ', on met les unités sous les unités, les dizaines sous '
        'les dizaines… : les nombres sont calés à droite.',
        'Calée à gauche, les nombres commencent dans la même colonne. Le premier chiffre de '
        + dernier + ' est alors sous les ' + ('milliers' if lettres[0][1].startswith('1001')
                                             else 'centaines')
        + ' de ${{a}}$ : il ne vaut plus ce qu’il vaut. Les grilles calées à gauche sont fausses.',
        '$\\textcolor{{{color:primary.0}}}{\\text{Les ' + MOTS[op] + ' bien posées}}$ :\n\n'
        + grille(calcul1, indent='') + '\n\n' + grille(calcul2, indent=''),
    ]
    return variation(enonce, variables, conditions, '0;2', steps, HINT_ENTIERS)


def specs_entiers(op):
    out = []
    for i, (lettres, vals) in enumerate(FORMES_ENTIERS[op]):
        nom = (' ' + SIGNE[op] + ' ').join(vals[n] for n, _ in lettres)
        out.append(spec(nom + ' : les deux grilles bien posées', i, vals, 'correct', ['0;2']))
        out.append(spec(nom + ' : erreur, les deux grilles calées à gauche', i, vals,
                        'incorrect', ['1;3']))
        out.append(spec(nom + ' : erreur, une bonne et une calée à gauche', i, vals,
                        'incorrect', ['0;1']))
        out.append(spec(nom + ' : une seule des deux bonnes', i, vals, 'unoptimal_form', ['0']))
    return out


# --- Les six modèles ---------------------------------------------------------------------

NOEUD_ENTIERS = 'Nombres et calculs > Entiers : addition et soustraction > calcul posé'
NOEUD_DECIMAUX = {'+': 'Nombres et calculs > Décimaux : calculs > addition',
                  '-': 'Nombres et calculs > Décimaux : calculs > soustraction'}

FORMES_CM1 = ['centiemes-dixiemes', 'centaines-dixiemes', 'centaines-centiemes']
FORMES_6 = FORMES_CM1 + ['entier-centiemes', 'milliemes-dixiemes']

MODELES = {
    '01-ce2-addition-bien-posee': modele(
        'CE2', 'Reconnaître une addition bien posée',
        'QCM à quatre grilles, deux additions bien posées et calées à gauche : 345 + 27 ; '
        '1 245 + 87 ; 1 245 + 387 + 56',
        [variation_entiers('+', l) for l, _ in FORMES_ENTIERS['+']], specs_entiers('+'),
        NOEUD_ENTIERS, 'CE2-016'),
    '02-ce2-soustraction-bien-posee': modele(
        'CE2', 'Reconnaître une soustraction bien posée',
        'QCM à quatre grilles, deux soustractions bien posées et calées à gauche : 345 − 27 ; '
        '1 245 − 87 ; 2 031 − 456',
        [variation_entiers('-', l) for l, _ in FORMES_ENTIERS['-']], specs_entiers('-'),
        NOEUD_ENTIERS, 'CE2-090'),
    '03-cm1-addition-decimaux-bien-posee': modele(
        'CM1', 'Reconnaître une addition de décimaux bien posée',
        'QCM à trois grilles (bien posée, calée à gauche, calée à droite) : 25,06 + 7,3 ; '
        '125,4 + 3,75 ; 124,75 + 8,3',
        [variation_decimaux('+', f) for f in FORMES_CM1], specs_decimaux('+', FORMES_CM1),
        NOEUD_DECIMAUX['+'], 'CM1-050'),
    '04-cm1-soustraction-decimaux-bien-posee': modele(
        'CM1', 'Reconnaître une soustraction de décimaux bien posée',
        'QCM à trois grilles (bien posée, calée à gauche, calée à droite) : 25,06 − 7,3 ; '
        '125,4 − 3,75 ; 124,75 − 8,3',
        [variation_decimaux('-', f) for f in FORMES_CM1], specs_decimaux('-', FORMES_CM1),
        NOEUD_DECIMAUX['-'], 'CM1-165'),
    '05-6-addition-decimaux-bien-posee': modele(
        '6', 'Reconnaître une addition de décimaux bien posée',
        'QCM à trois grilles (bien posée, calée à gauche, calée à droite) : 25,06 + 7,3 ; '
        '125,4 + 3,75 ; 124,75 + 8,3 ; 47 + 3,85 ; 12,345 + 6,7',
        [variation_decimaux('+', f) for f in FORMES_6], specs_decimaux('+', FORMES_6),
        NOEUD_DECIMAUX['+'], '6-114'),
    '06-6-soustraction-decimaux-bien-posee': modele(
        '6', 'Reconnaître une soustraction de décimaux bien posée',
        'QCM à trois grilles (bien posée, calée à gauche, calée à droite) : 25,06 − 7,3 ; '
        '125,4 − 3,75 ; 124,75 − 8,3 ; 47 − 3,85 ; 12,345 − 6,7',
        [variation_decimaux('-', f) for f in FORMES_6], specs_decimaux('-', FORMES_6),
        NOEUD_DECIMAUX['-'], '6-198'),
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
