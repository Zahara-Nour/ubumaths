"""Modèle neuf de la rubrique « Organisation et gestion de données » de 6e (chantier idees-6e-donnees).

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-donnees/idees-6e-donnees-progress.md) :
- F3 « Lire un emploi du temps » (niveaux CM2 et 6, point CM2-107, nœud tableaux) : un tableau à
  cases de texte (6 créneaux × 5 jours, tiret = pas de cours), deux emplois du temps tirés au sort.
  (a) matière d'un créneau, (b) jour et heure d'une matière qui n'a lieu qu'une fois, (c) nombre
  d'heures d'une matière, (d) jour le plus chargé.

Les cas de (a), (b) et (c) sont calculés ici, sur les deux grilles : les distracteurs sont la case
de la ligne voisine et celle de la colonne voisine (les erreurs typiques de lecture), et le script
vérifie qu'ils diffèrent de la bonne réponse. Une case choix ne porte pas d'erreurs prévues
(questions.md) : les erreurs typiques sont dans les specs.

Usage : python3 docs/wip/questions/idees-6e-donnees-neufs.py scripts/questions/idees-6e-donnees-neufs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
TABLEAUX = 'Statistiques > Représenter des données > tableaux'
VIDE = '—'

JOURS = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi']
# en-têtes du tableau, courts : à 6 colonnes, il doit tenir sur un téléphone
COURTS = ['Lun.', 'Mar.', 'Mer.', 'Jeu.', 'Ven.']
# l'heure de début seule : chaque cours dure une heure (dit dans l'énoncé)
HORAIRES = [h.replace(' ', '\u00a0') for h in ['8 h', '9 h', '10 h 15', '11 h 15', '13 h 45', '14 h 45']]
# « de $8$ h à $9$ h » : les nombres en mode maths, comme les autres modèles de lecture
EN_PHRASE = ['de $8$ h à $9$ h', 'de $9$ h à $10$ h', 'de $10$ h $15$ à $11$ h $15$',
             'de $11$ h $15$ à $12$ h $15$', 'de $13$ h $45$ à $14$ h $45$', 'de $14$ h $45$ à $15$ h $45$']

# GRILLES[g][jour][créneau] ; 24 heures de cours chacune, mercredi après-midi libre
GRILLES = [
    [['Maths', 'Français', 'Anglais', 'Histoire-géo', 'EPS', 'EPS'],
     ['Français', 'Maths', 'SVT', 'Musique', 'Anglais', VIDE],
     ['Maths', 'Histoire-géo', 'Français', 'Technologie', VIDE, VIDE],
     [VIDE, 'Anglais', 'Histoire-géo', 'Français', 'Maths', 'Arts plastiques'],
     ['Français', 'SVT', 'Maths', 'EPS', VIDE, VIDE]],
    [['Anglais', 'Maths', 'Français', 'SVT', 'Histoire-géo', VIDE],
     ['Maths', 'Français', 'EPS', 'EPS', 'Arts plastiques', 'Anglais'],
     ['Français', 'Maths', 'Histoire-géo', 'Musique', VIDE, VIDE],
     ['Maths', 'Anglais', 'Français', 'Technologie', 'SVT', VIDE],
     [VIDE, 'Histoire-géo', 'Français', VIDE, 'EPS', 'Maths']],
]
MATIERES = ['Maths', 'Français', 'Anglais', 'Histoire-géo', 'SVT', 'EPS', 'Technologie', 'Arts plastiques',
            'Musique']
UNIQUES = ['Musique', 'Technologie', 'Arts plastiques']
COMPTEES = ['Maths', 'Anglais', 'Histoire-géo', 'EPS']
# « a-t-elle maths », « a-t-il cours d'arts plastiques »
EN_COURS = {'Maths': 'maths', 'Français': 'français', 'Anglais': 'anglais', 'Histoire-géo': 'histoire-géo',
            'SVT': 'SVT', 'EPS': 'EPS', 'Technologie': 'technologie', 'Arts plastiques': 'arts plastiques',
            'Musique': 'musique'}
ELEVES = [('Inès', 'elle'), ('Noah', 'il'), ('Lina', 'elle'), ('Adam', 'il')]

for grille in GRILLES:
    cours = [m for jour in grille for m in jour if m != VIDE]
    assert len(cours) == 24, len(cours)
    assert all(cours.count(m) == 1 for m in UNIQUES)
    par_jour = [sum(m != VIDE for m in jour) for jour in grille]
    assert par_jour.count(max(par_jour)) == 1, par_jour
JOUR_CHARGE = [max(range(5), key=lambda j: sum(m != VIDE for m in g[j])) for g in GRILLES]
assert JOUR_CHARGE == [0, 1]


def modele(title, description, level, delay, variations, specs, rangement):
    return {'rangement': rangement, 'title': title, 'description': description,
            'grades': ['CM2', '6'], 'level': level, 'delay': delay, 'status': 'draft',
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = [{'answer': a, 'message': m, 'label': l} for a, m, l in erreurs]
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': [str(a) for a in answers]}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def texte_couleur(contenu):
    return '$' + couleur('\\text{' + contenu + '}') + '$'


def selon(v, textes, k=0):
    if k == len(textes) - 1:
        return textes[k]
    if all(t == textes[k] for t in textes[k:]):
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def sel(v, valeurs):
    return '+'.join(f'({x})*(1-min(abs({v}-{k}),1))' for k, x in enumerate(valeurs))


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, melanger=True):
    tete = [] if melanger else ['melanger: non']
    return bloc('choix', *tete, *['- ' + o for o in options])


def tableau(g):
    """Le tableau de la grille `g` (une variable : 0 ou 1, ou une expression `{{…}}`)."""
    lignes = ['| Début | ' + ' | '.join(COURTS) + ' |', '|---|' + '---|' * 5]
    for s, h in enumerate(HORAIRES):
        cellules = [selon(g, [GRILLES[0][j][s], GRILLES[1][j][s]]) for j in range(5)]
        lignes.append(f'| {h} | ' + ' | '.join(cellules) + ' |')
    return '\n'.join(lignes)


def intro():
    return ('Voici l\'emploi du temps de ' + selon('p', [e for e, _ in ELEVES]) + ', élève de 6e. '
            'Chaque cours dure une heure ; la première colonne donne l\'heure où il commence. Un tiret (—) '
            'signifie qu\'il n\'y a pas cours.\n\n' + tableau('g'))


PRENOM = selon('p', [e for e, _ in ELEVES])
PRONOM = selon('p', [p for _, p in ELEVES])


def creneau(j, s):
    return JOURS[j] + ', ' + EN_PHRASE[s]


# =============================================================================================
# (a) Matière d'un créneau : distracteurs = case de la ligne voisine, de la colonne voisine
# =============================================================================================

CAS_A = []
for g, grille in enumerate(GRILLES):
    for j in range(5):
        for s in range(6):
            t = grille[j][s]
            if t == VIDE:
                continue
            ligne = next((grille[j][s2] for s2 in (s + 1, s - 1) if 0 <= s2 < 6
                          and grille[j][s2] not in (VIDE, t)), None)
            colonne = next((grille[j2][s] for j2 in (j + 1, j - 1) if 0 <= j2 < 5
                            and grille[j2][s] not in (VIDE, t, ligne)), None)
            if ligne is None or colonne is None:
                continue
            autre = next(m for m in MATIERES if m not in (t, ligne, colonne))
            CAS_A.append((g, j, s, t, ligne, colonne, autre))
# un cas sur trois, pour garder les chaînes {{if}} courtes, en gardant les deux grilles
CAS_A = CAS_A[::3]
assert {c[0] for c in CAS_A} == {0, 1}
NA = len(CAS_A)

A = variation(
    intro() + '\n\nQuelle matière ' + PRENOM + ' a-t-' + PRONOM + ' le '
    + selon('c', [JOURS[c[1]].lower() for c in CAS_A]) + ' ' + selon('c', [EN_PHRASE[c[2]] for c in CAS_A])
    + ' ?\n\n' + choix([selon('c', [c[k] for c in CAS_A]) for k in (3, 4, 5, 6)]),
    [var('c', f'0..{NA - 1}'), var('g', 'eval:' + sel('c', [c[0] for c in CAS_A])), var('p', '0..3')],
    [case('0')],
    ['On cherche la ligne « ' + selon('c', [HORAIRES[c[2]] for c in CAS_A]) + ' » et la colonne « '
     + selon('c', [COURTS[c[1]] for c in CAS_A]) + ' » : la matière est dans la case où elles se croisent.',
     'C\'est ' + selon('c', [texte_couleur(c[3]) for c in CAS_A]) + '.'],
    'Cherche la ligne de l\'horaire, puis la colonne du jour : la matière est dans la case où elles se croisent.',
)
SPECS_A = []
for i in (0, NA - 1):
    g = CAS_A[i][0]
    v = {'c': i, 'g': g, 'p': i % 4}
    SPECS_A += [spec(f'{creneau(CAS_A[i][1], CAS_A[i][2]).replace("$", "")} : {CAS_A[i][3]}', 0, v, 'correct', ['0']),
                spec(f'Erreur : la ligne voisine ({CAS_A[i][4]})', 0, v, 'incorrect', ['1']),
                spec(f'Erreur : la colonne voisine ({CAS_A[i][5]})', 0, v, 'incorrect', ['2'])]

# =============================================================================================
# (b) Jour et heure d'une matière qui n'a lieu qu'une fois
# =============================================================================================


def position(grille, m):
    return next((j, s) for j in range(5) for s in range(6) if grille[j][s] == m)


CAS_B = []
for g, grille in enumerate(GRILLES):
    for m in UNIQUES:
        j, s = position(grille, m)
        ligne = next((j, s2) for s2 in (s + 1, s - 1) if 0 <= s2 < 6)
        colonne = next((j2, s) for j2 in (j + 1, j - 1) if 0 <= j2 < 5)
        autre = next(position(grille, m2) for m2 in UNIQUES if m2 != m
                     and position(grille, m2) not in ((j, s), ligne, colonne))
        options = [(j, s), ligne, colonne, autre]
        assert len(set(options)) == 4
        CAS_B.append((g, m, options))
NB = len(CAS_B)

B = variation(
    intro() + '\n\nQuel jour et à quelle heure ' + PRENOM + ' a-t-' + PRONOM + ' cours de '
    + selon('c', [EN_COURS[c[1]] for c in CAS_B]) + ' ?\n\n'
    + choix([selon('c', [creneau(*c[2][k]) for c in CAS_B]) for k in range(4)]),
    [var('c', f'0..{NB - 1}'), var('g', 'eval:' + sel('c', [c[0] for c in CAS_B])), var('p', '0..3')],
    [case('0')],
    [selon('c', [c[1] for c in CAS_B]) + ' n\'apparaît qu\'une fois dans le tableau. Sa colonne donne le '
     'jour, sa ligne donne l\'horaire.',
     'C\'est le ' + selon('c', [texte_couleur(JOURS[c[2][0][0]].lower() + ', ' + EN_PHRASE[c[2][0][1]].replace('$', ''))
                                  for c in CAS_B]) + '.'],
    'Cherche la case de cette matière dans le tableau, puis lis sa colonne (le jour) et sa ligne (l\'horaire).',
)
SPECS_B = []
for i in (0, NB - 1):
    v = {'c': i, 'g': CAS_B[i][0], 'p': (i + 1) % 4}
    SPECS_B += [spec(f'{CAS_B[i][1]} : {creneau(*CAS_B[i][2][0]).replace("$", "")}', 1, v, 'correct', ['0']),
                spec('Erreur : la ligne voisine', 1, v, 'incorrect', ['1']),
                spec('Erreur : la colonne voisine', 1, v, 'incorrect', ['2'])]

# =============================================================================================
# (c) Nombre d'heures d'une matière dans la semaine
# =============================================================================================

CAS_C = []
for g, grille in enumerate(GRILLES):
    for m in COMPTEES:
        matin = sum(grille[j][s] == m for j in range(5) for s in range(4))
        aprem = sum(grille[j][s] == m for j in range(5) for s in range(4, 6))
        if matin and aprem and matin != aprem:
            CAS_C.append((g, m, matin + aprem, matin, aprem))
NC = len(CAS_C)
assert NC >= 6, CAS_C

MSG_MATIN = 'Tu n\'as compté que les cours du matin : regarde aussi les deux lignes de l\'après-midi.'
MSG_APREM = 'Tu n\'as compté que les cours de l\'après-midi : regarde aussi les quatre lignes du matin.'
C = variation(
    intro() + '\n\nCombien d\'heures de ' + selon('c', [EN_COURS[c[1]] for c in CAS_C]) + ' '
    + PRENOM + ' a-t-' + PRONOM + ' dans la semaine ?\n\n$?$ heures',
    [var('c', f'0..{NC - 1}'), var('g', 'eval:' + sel('c', [c[0] for c in CAS_C])), var('p', '0..3'),
     var('n', 'eval:' + sel('c', [c[2] for c in CAS_C])), var('am', 'eval:' + sel('c', [c[3] for c in CAS_C])),
     var('pm', 'eval:' + sel('c', [c[4] for c in CAS_C]))],
    [case('{{n}}', [('{{am}}', MSG_MATIN, 'Matins seulement'), ('{{pm}}', MSG_APREM, 'Après-midi seulement')])],
    ['Chaque case dure une heure. On compte les cases « ' + selon('c', [c[1] for c in CAS_C]) + ' » de tout '
     'le tableau : ${{am}}$ le matin et ${{pm}}$ l\'après-midi.',
     '${{am}} + {{pm}} = ' + couleur('{{n}}') + '$ heures.'],
    'Parcours tout le tableau, le matin et l\'après-midi, et compte chaque case de cette matière.',
)
SPECS_C = []
for i in (0, NC - 1):
    g, m, n, am, pm = CAS_C[i]
    v = {'c': i, 'g': g, 'p': i % 4, 'n': n, 'am': am, 'pm': pm}
    SPECS_C += [spec(f'{m} : {n} heures', 2, v, 'correct', [n]),
                spec(f'Erreur : les matins seulement ({am})', 2, v, 'incorrect', [am]),
                spec(f'Erreur : les après-midi seulement ({pm})', 2, v, 'incorrect', [pm])]

# =============================================================================================
# (d) Jour le plus chargé
# =============================================================================================

HEURES = [[sum(m != VIDE for m in g[j]) for j in range(5)] for g in GRILLES]
D = variation(
    intro() + '\n\nQuel jour ' + PRENOM + ' a-t-' + PRONOM + ' le plus d\'heures de cours ?\n\n'
    + choix(JOURS, melanger=False),
    [var('g', '0..1'), var('p', '0..3')],
    [case('{{g}}')],
    ['On compte les cases de cours de chaque colonne (un tiret n\'est pas un cours) : '
     + selon('g', [' ; '.join(f'{JOURS[j].lower()} ${h}$' for j, h in enumerate(hs)) for hs in HEURES]) + '.',
     'Le jour le plus chargé est le ' + selon('g', [texte_couleur(JOURS[j].lower()) for j in JOUR_CHARGE]) + '.'],
    'Compte les cases de cours de chaque colonne ; un tiret n\'est pas un cours.',
)
SPECS_D = [spec('Grille 1 : lundi (6 heures)', 3, {'g': 0, 'p': 0}, 'correct', ['0']),
           spec('Grille 2 : mardi (6 heures)', 3, {'g': 1, 'p': 1}, 'correct', ['1']),
           spec('Erreur : mercredi (le jour le plus court)', 3, {'g': 1, 'p': 1}, 'incorrect', ['2'])]

F3 = modele(
    'Lire un emploi du temps',
    'Lire un tableau à double entrée dont les cases sont des mots : matière d\'un créneau, jour et heure '
    'd\'une matière, nombre d\'heures d\'une matière, jour le plus chargé ; pièges : ligne ou colonne '
    'voisine, matins seulement, tiret compté comme un cours',
    2, 120, [A, B, C, D], SPECS_A + SPECS_B + SPECS_C + SPECS_D,
    {'noeud': TABLEAUX, 'point': 'CM2-107'})

os.makedirs(DOSSIER, exist_ok=True)
with open(os.path.join(DOSSIER, 'lire-un-emploi-du-temps.json'), 'w', encoding='utf-8') as f:
    json.dump(F3, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('1 modèle écrit dans', DOSSIER, f'— cas : a {NA}, b {NB}, c {NC}')
