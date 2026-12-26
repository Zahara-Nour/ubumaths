"""Ajoute les variations validées à quatre modèles publiés, exportés de prod dans
scripts/questions/idees-6e-donnees-publies/, et le niveau 6 à quatre modèles de CM2
(chantier idees-6e-donnees).

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-donnees/idees-6e-donnees-progress.md) :
- F0 → c382e240, 9d601156, d8a1484c, 4e196673 (automatisme de 6e rangé sur CM2-107, CM2-123,
  CM2-124, CM2-125) : `rangement: { niveauxAjoutes: ['6'] }`, contenu inchangé (sauf 9d601156) ;
- F1 → 9d601156 « Lis le diagramme en barres » (CM2-123) : encadrer entre deux graduations la
  valeur d'une barre qui ne tombe pas sur un trait ;
- F2 → ebd55761 « Que dit le diagramme circulaire ? » (CM2-158) : plus, moins ou exactement la
  moitié, en trois choix ;
- F4 → b371908d « Filtrer les données d'un tableau » (6-185) : un même critère sur trois colonnes ;
- F5 → 6cabd2db « Construire un tableau pour présenter des données » (6-184) : compléter un tableau
  d'après des relations (écart, somme, total).

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case choix ne porte pas d'erreurs prévues (questions.md) : les erreurs
typiques sont dans les specs (refusées) et dans le corrigé.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-donnees-publies.py scripts/questions/idees-6e-donnees-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'9d601156': (4, 8), 'ebd55761': (4, 8), 'b371908d': (3, 8), '6cabd2db': (3, 6),
           'c382e240': (4, 9), 'd8a1484c': (3, 10), '4e196673': (4, 8)}
NIVEAU_6 = ['c382e240', '9d601156', 'd8a1484c', '4e196673']


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = [{'answer': a, 'message': m, 'label': l} for a, m, l in erreurs]
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or []}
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


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    if court in NIVEAU_6:
        m = {'id': m['id'], 'rangement': {'niveauxAjoutes': ['6']},
             **{k: v for k, v in m.items() if k not in ('id', 'rangement')}}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# F1 — 9d601156 (4 variations d'origine : indice 4 ajouté). Encadrer une barre.
# =============================================================================================

MOIS = ['janvier', 'février', 'mars', 'avril', 'mai']
VARS_F1 = ([var(f'u{i}', '1..9') for i in range(1, 6)] + [var(f'r{i}', '3..7') for i in range(1, 6)]
           + [var('k', '0..4')]
           + [var(f'a{i}', f'eval:100*u{i}+10*r{i}') for i in range(1, 6)]
           + [var('uk', 'eval:' + sel('k', [f'u{i}' for i in range(1, 6)]))])
BAS, HAUT = '{{eval:100*uk}}', '{{eval:100*uk+100}}'
MSG_DESSUS = ('La première case attend le trait **juste en dessous** du haut de la barre. Celui-ci est '
              'le trait juste au-dessus.')
MSG_TROP_BAS = 'Le haut de la barre est plus haut : prends le trait **juste en dessous** de lui, pas plus bas.'
MSG_NUMERO = ('Tu as écrit le numéro du trait. L\'axe est gradué de $100$ en $100$ : le trait n° $3$ '
              'vaut $300$.')
MSG_DESSOUS = ('La deuxième case attend le trait **juste au-dessus** du haut de la barre. Celui-ci est '
               'le trait juste en dessous.')
MSG_TROP_HAUT = 'Le haut de la barre est plus bas : prends le trait **juste au-dessus** de lui, pas plus haut.'

F1 = variation(
    'Ce diagramme donne le nombre de visiteurs d\'un musée, chaque mois.\n\n'
    + bloc('barres', 'titre: Visiteurs du musée', 'axes: Mois ; Visiteurs',
           *[f'{m.capitalize()} = {{{{a{i}}}}}' for i, m in enumerate(MOIS, 1)],
           'axe: 0 à 1000, de 100 en 100')
    + '\n\nLe haut de la barre de ' + selon('k', MOIS) + ' ne tombe pas sur un trait. Entre quels '
    'traits de l\'axe se trouve le nombre de visiteurs de ' + selon('k', MOIS) + ' ?\n\n'
    'Entre $?$ et $?$ visiteurs.',
    VARS_F1,
    [case(BAS, [(HAUT, MSG_DESSUS, 'Trait du dessus'),
                ('{{eval:100*uk-100}}', MSG_TROP_BAS, 'Un trait trop bas'),
                ('{{uk}}', MSG_NUMERO, 'Numéro du trait')]),
     case(HAUT, [(BAS, MSG_DESSOUS, 'Trait du dessous'),
                 ('{{eval:100*uk+200}}', MSG_TROP_HAUT, 'Un trait trop haut'),
                 ('{{eval:uk+1}}', MSG_NUMERO, 'Numéro du trait')])],
    ['L\'axe est gradué de $100$ en $100$. Le haut de la barre de ' + selon('k', MOIS)
     + ' est entre le trait $' + BAS + '$ et le trait $' + HAUT + '$.',
     'Le musée a reçu entre $' + couleur(BAS) + '$ et $' + couleur(HAUT) + '$ visiteurs en '
     + selon('k', MOIS) + '.'],
    'Repère le trait de l\'axe juste en dessous du haut de la barre, puis celui juste au-dessus.',
)
V_F1 = {'u1': 3, 'u2': 6, 'u3': 8, 'u4': 2, 'u5': 5, 'r1': 7, 'r2': 4, 'r3': 4, 'r4': 5, 'r5': 3,
        'k': 0, 'a1': 370, 'a2': 640, 'a3': 840, 'a4': 250, 'a5': 530, 'uk': 3}
V_F1_B = {**V_F1, 'k': 2, 'uk': 8}
SPECS_F1 = [
    spec('Janvier 370 : entre 300 et 400', 4, V_F1, 'correct', ['300', '400']),
    spec('Erreur : traits du dessus (400 et 500)', 4, V_F1, 'incorrect', ['400', '500']),
    spec('Erreur : numéros des traits (3 et 4)', 4, V_F1, 'incorrect', ['3', '4']),
    spec('Erreur : valeur estimée à la place du trait', 4, V_F1, 'incorrect', ['370', '400']),
    spec('Erreur : bornes inversées', 4, V_F1, 'incorrect', ['400', '300']),
    spec('Mars 840 : entre 800 et 900', 4, V_F1_B, 'correct', ['800', '900']),
]

# =============================================================================================
# F2 — ebd55761 (4 variations d'origine : indice 4 ajouté). Plus, moins, exactement la moitié.
# =============================================================================================

F2 = variation(
    'Ce diagramme montre comment les élèves d\'une classe viennent au collège le matin. Le disque '
    'entier représente tous les élèves de la classe.\n\n'
    + bloc('circulaire', 'titre: Venir au collège', 'À pied = {{a}}', 'Vélo = {{b}}', 'Bus = {{c}}',
           'Voiture = {{d}}', 'étiquettes: aucune')
    + '\n\nLes élèves qui viennent en bus sont-ils plus de la moitié, moins de la moitié, ou '
    'exactement la moitié de la classe ?\n\n'
    + choix(['Plus de la moitié', 'Moins de la moitié', 'Exactement la moitié'], melanger=False),
    [var('q', '0..2'), var('o', '13..15'), var('l', '6..8'), var('a', '1..5'), var('b', '1..5'),
     var('c', 'eval:' + sel('q', ['o', 'l', '10'])), var('d', 'eval:20-a-b-c')],
    [case('{{q}}')],
    ['La moitié de la classe, c\'est un **demi-disque** : ses deux bords forment une ligne droite '
     'qui passe par le centre.',
     selon('q', ['Le secteur « Bus » dépasse le demi-disque : ' + texte_couleur('plus de la moitié') + '.',
                 'Le secteur « Bus » est le plus grand, mais il n\'atteint pas le demi-disque : '
                 + texte_couleur('moins de la moitié') + '.',
                 'Les deux bords du secteur « Bus » forment une ligne droite : c\'est un demi-disque, '
                 + texte_couleur('exactement la moitié') + '.'])],
    'Compare le secteur « Bus » à un demi-disque : ses deux bords forment-ils une ligne droite ?',
    ['d >= 1', 'c > a', 'c > b', 'c > d'],
)
V_F2_PLUS = {'q': 0, 'o': 14, 'l': 7, 'a': 2, 'b': 3, 'c': 14, 'd': 1}
V_F2_MOINS = {'q': 1, 'o': 14, 'l': 7, 'a': 4, 'b': 5, 'c': 7, 'd': 4}
V_F2_EXACT = {'q': 2, 'o': 14, 'l': 7, 'a': 3, 'b': 4, 'c': 10, 'd': 3}
SPECS_F2 = [
    spec('Bus 14 sur 20 : plus de la moitié', 4, V_F2_PLUS, 'correct', ['0']),
    spec('Bus 7 sur 20, la plus grande part : moins de la moitié', 4, V_F2_MOINS, 'correct', ['1']),
    spec('Erreur : la plus grande part prise pour plus de la moitié', 4, V_F2_MOINS, 'incorrect', ['0']),
    spec('Bus 10 sur 20 : exactement la moitié', 4, V_F2_EXACT, 'correct', ['2']),
    spec('Erreur : moins de la moitié pour un demi-disque', 4, V_F2_EXACT, 'incorrect', ['1']),
]

# =============================================================================================
# F4 — b371908d (3 variations d'origine : indice 3 ajouté). Un critère sur trois colonnes.
# =============================================================================================

EQUIPES = ['Les Aigles', 'Les Loups', 'Les Renards', 'Les Lynx']
VARS_F4 = ([var(f'x{i}{j}', '2..14') for i in range(1, 5) for j in range(1, 4)]
           + [var('N', '5..9'), var('Nm', 'eval:N-1'), var('g', '0..3')]
           + [var(f'm{i}', f'eval:min(min(x{i}1,x{i}2),x{i}3)') for i in range(1, 5)]
           + [var('mg', 'eval:' + sel('g', [f'm{i}' for i in range(1, 5)]))])
LIGNES_F4 = '\n'.join(f'| {e} | ${{{{x{i}1}}}}$ | ${{{{x{i}2}}}}$ | ${{{{x{i}3}}}}$ |'
                      for i, e in enumerate(EQUIPES, 1))
F4 = variation(
    'Ce tableau donne le nombre de buts marqués par quatre équipes de handball lors des trois matchs '
    'd\'un tournoi.\n\n| Équipe | Match 1 | Match 2 | Match 3 |\n|---|---|---|---|\n' + LIGNES_F4
    + '\n\nQuelles équipes ont marqué au moins ${{N}}$ buts **à chaque match** ?\n\n'
    + choix(EQUIPES, plusieurs=True, melanger=False),
    VARS_F4,
    [case('{{g}};' + ';'.join(f'{{{{if:m{i}>Nm|{i - 1}|{{{{g}}}}}}}}' for i in range(1, 5)))],
    ['**Le critère.** Une équipe est gardée si ses trois scores sont tous au moins égaux à ${{N}}$ : '
     'on regarde son plus petit score.',
     ' ; '.join(f'{e} : ${{{{x{i}1}}}}$, ${{{{x{i}2}}}}$, ${{{{x{i}3}}}}$'
                f'{{{{if:m{i}>Nm| (oui)| (non)}}}}'
                for i, e in enumerate(EQUIPES, 1)) + '.',
     'Un grand total ne suffit pas : une équipe qui a marqué moins de ${{N}}$ buts à un seul match '
     'n\'est pas gardée.'],
    'Pour chaque équipe, cherche son plus petit score des trois matchs : est-il au moins égal à ${{N}}$ ?',
    ['mg >= N', 'm1 < N || m2 < N || m3 < N || m4 < N'],
)


def v_f4(scores, N, g):
    v = {f'x{i}{j}': scores[i - 1][j - 1] for i in range(1, 5) for j in range(1, 4)}
    m = [min(s) for s in scores]
    v.update({'N': N, 'Nm': N - 1, 'g': g, **{f'm{i}': m[i - 1] for i in range(1, 5)}, 'mg': m[g]})
    return v


# Les Aigles 8, 9, 7 (oui) ; Les Loups 14, 13, 4 (non, total 31) ; Les Renards 6, 12, 10 (oui) ;
# Les Lynx 5, 6, 3 (non) ; au moins 6 buts.
V_F4 = v_f4([[8, 9, 7], [14, 13, 4], [6, 12, 10], [5, 6, 3]], 6, 0)
SPECS_F4 = [
    spec('Au moins 6 à chaque match : Aigles, Renards', 3, V_F4, 'correct', ['0;2']),
    spec('Erreur : les Loups (grand total, 4 au match 3)', 3, V_F4, 'incorrect', ['0;1;2']),
    spec('Oubli des Renards : partiel', 3, V_F4, 'unoptimal_form', ['0']),
    spec('Erreur : les Lynx', 3, V_F4, 'incorrect', ['0;2;3']),
]

# =============================================================================================
# F5 — 6cabd2db (3 variations d'origine : indices 3 et 4 ajoutés). Compléter d'après des relations.
# =============================================================================================

KG = '~\\unit{kg}'
F5_DECHETS = variation(
    'Le collège pèse les déchets triés par les élèves pendant une semaine.\n\n'
    'Le papier pèse ${{p}}' + KG + '$. Le plastique pèse ${{ec}}' + KG + '$ de plus que le papier. '
    'Le papier et le verre pèsent ${{s}}' + KG + '$ ensemble. Le métal pèse ${{f}}' + KG + '$ de moins '
    'que le plastique.\n\nComplète le tableau.\n\n| Déchet | Masse (kg) |\n|---|---|\n'
    '| Papier | ${{p}}$ |\n| Plastique | $?$ |\n| Verre | $?$ |\n| Métal | $?$ |\n| Total | $?$ |\n',
    [var('p', '8..20'), var('ec', '3..9'), var('v', '5..20'), var('f', '2..6'),
     var('pl', 'eval:p+ec'), var('s', 'eval:p+v'), var('me', 'eval:p+ec-f'),
     var('t', 'eval:p+(p+ec)+v+(p+ec-f)')],
    [case('{{pl}}', [('{{eval:p-ec}}', '« De plus que le papier » : on **ajoute** l\'écart à la masse du papier.',
                      'Écart soustrait'),
                     ('{{ec}}', '${{ec}}~\\unit{kg}$, c\'est l\'écart avec le papier, pas la masse du plastique.',
                      'Écart recopié'),
                     ('{{p}}', 'C\'est la masse du papier. Le plastique pèse un peu plus.', 'Masse du papier')]),
     case('{{v}}', [('{{s}}', '${{s}}~\\unit{kg}$, c\'est le papier **et** le verre ensemble : retire la masse du papier.',
                     'Somme recopiée'),
                    ('{{eval:s+p}}', 'Le verre pèse moins que le papier et le verre ensemble : on **retire** la masse du papier.',
                     'Papier ajouté'),
                    ('{{eval:s-p-ec}}', 'On retire la masse du papier, pas celle du plastique.', 'Plastique retiré')]),
     case('{{me}}', [('{{eval:p+ec+f}}', '« De moins que le plastique » : on **retire** l\'écart à la masse du plastique.',
                      'Écart ajouté'),
                     ('{{eval:p-f}}', 'Le métal se compare au **plastique**, pas au papier.', 'Comparé au papier'),
                     ('{{f}}', '${{f}}~\\unit{kg}$, c\'est l\'écart avec le plastique, pas la masse du métal.',
                      'Écart recopié')]),
     case('{{t}}', [('{{eval:t-(p+ec-f)}}', 'Le total additionne les **quatre** déchets : il manque le métal.',
                     'Métal oublié'),
                    ('{{eval:t-p}}', 'Le total additionne les **quatre** déchets : il manque le papier.',
                     'Papier oublié'),
                    ('{{eval:t-v+s}}', 'Additionne la masse du verre, pas celle du papier et du verre ensemble.',
                     'Somme au lieu du verre')])],
    ['**Plastique** : ${{ec}}' + KG + '$ de plus que le papier, ${{p}} + {{ec}} = ' + couleur('{{pl}}') + '$.',
     '**Verre** : on retire le papier de la somme, ${{s}} - {{p}} = ' + couleur('{{v}}') + '$.',
     '**Métal** : ${{f}}' + KG + '$ de moins que le plastique, ${{pl}} - {{f}} = ' + couleur('{{me}}') + '$.',
     '**Total** : ${{p}} + {{pl}} + {{v}} + {{me}} = ' + couleur('{{t}}') + '$.'],
    'Chaque phrase relie un déchet à un autre dont tu connais déjà la masse : commence par le plastique.',
    ['p + ec != 2 * f'],
)
V_F5_D = {'p': 12, 'ec': 5, 'v': 18, 'f': 3, 'pl': 17, 's': 30, 'me': 14, 't': 61}
SPECS_F5_D = [
    spec('Papier 12, plastique 17, verre 18, métal 14, total 61', 3, V_F5_D, 'correct',
         ['17', '18', '14', '61']),
    spec('Erreur : « de plus » lu « de moins » (7)', 3, V_F5_D, 'incorrect', ['7', '18', '14', '61']),
    spec('Erreur : la somme recopiée pour le verre (30)', 3, V_F5_D, 'incorrect', ['17', '30', '14', '73']),
    spec('Erreur : « de moins » lu « de plus » (20)', 3, V_F5_D, 'incorrect', ['17', '18', '20', '67']),
    spec('Erreur : total sans le métal (47)', 3, V_F5_D, 'incorrect', ['17', '18', '14', '47']),
]

DEG = '~\\unit{°C}'
JOURS = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi']
F5_TEMP = variation(
    'Léa a relevé la température à midi, chaque jour de la semaine.\n\n'
    'Lundi, il a fait ${{t}}' + DEG + '$. Mardi, il a fait ${{a}}' + DEG + '$ de plus que lundi. '
    'Mercredi, il a fait ${{b}}' + DEG + '$ de moins que mardi. Jeudi, il a fait ${{c}}' + DEG + '$ de '
    'moins que lundi. Vendredi, il a fait ${{d}}' + DEG + '$ de plus que mercredi.\n\n'
    'Complète le tableau.\n\n| Jour | Température (°C) |\n|---|---|\n| Lundi | ${{t}}$ |\n'
    '| Mardi | $?$ |\n| Mercredi | $?$ |\n| Jeudi | $?$ |\n| Vendredi | $?$ |\n',
    [var('t', '10..16'), var('a', '1..5'), var('b', '1..6'), var('c', '1..4'), var('d', '1..4'),
     var('ma', 'eval:t+a'), var('me', 'eval:t+a-b'), var('je', 'eval:t-c'), var('ve', 'eval:t+a-b+d')],
    [case('{{ma}}', [('{{eval:t-a}}', '« De plus que lundi » : on **ajoute** l\'écart à la température de lundi.',
                      'Écart soustrait'),
                     ('{{a}}', 'C\'est l\'écart avec lundi, pas la température de mardi.', 'Écart recopié'),
                     ('{{t}}', 'C\'est la température de lundi. Mardi, il a fait plus chaud.', 'Lundi recopié')]),
     case('{{me}}', [('{{eval:t+a+b}}', '« De moins que mardi » : on **retire** l\'écart à la température de mardi.',
                      'Écart ajouté'),
                     ('{{eval:t-b}}', 'Mercredi se compare à **mardi**, pas à lundi.', 'Comparé à lundi'),
                     ('{{b}}', 'C\'est l\'écart avec mardi, pas la température de mercredi.', 'Écart recopié')]),
     case('{{je}}', [('{{eval:t+c}}', '« De moins que lundi » : on **retire** l\'écart à la température de lundi.',
                      'Écart ajouté'),
                     ('{{eval:t+a-c}}', 'Jeudi se compare à **lundi**, pas à mardi.', 'Comparé à mardi'),
                     ('{{c}}', 'C\'est l\'écart avec lundi, pas la température de jeudi.', 'Écart recopié')]),
     case('{{ve}}', [('{{eval:t+a-b-d}}', '« De plus que mercredi » : on **ajoute** l\'écart à la température de mercredi.',
                      'Écart soustrait'),
                     ('{{eval:t+d}}', 'Vendredi se compare à **mercredi**, pas à lundi.', 'Comparé à lundi'),
                     ('{{eval:t-c+d}}', 'Vendredi se compare à **mercredi**, pas à jeudi.', 'Comparé à jeudi')])],
    ['**Mardi** : ${{t}} + {{a}} = ' + couleur('{{ma}}') + '$.',
     '**Mercredi** : on part de mardi, ${{ma}} - {{b}} = ' + couleur('{{me}}') + '$.',
     '**Jeudi** : on part de lundi, ${{t}} - {{c}} = ' + couleur('{{je}}') + '$.',
     '**Vendredi** : on part de mercredi, ${{me}} + {{d}} = ' + couleur('{{ve}}') + '$.'],
    'Chaque jour se compare à un jour déjà connu : lis bien lequel, et si c\'est « de plus » ou « de moins ».',
    ['t + a - b >= 6', 't + a - b + d <= 24', 'a != b', 'a - b + c != 0', 't + a != 2 * b'],
)
V_F5_T = {'t': 12, 'a': 4, 'b': 6, 'c': 3, 'd': 2, 'ma': 16, 'me': 10, 'je': 9, 've': 12}
SPECS_F5_T = [
    spec('Lundi 12 : 16, 10, 9, 12', 4, V_F5_T, 'correct', ['16', '10', '9', '12']),
    spec('Erreur : mercredi comparé à lundi (6)', 4, V_F5_T, 'incorrect', ['16', '6', '9', '8']),
    spec('Erreur : « de moins » lu « de plus » pour jeudi (15)', 4, V_F5_T, 'incorrect', ['16', '10', '15', '12']),
    spec('Erreur : écarts recopiés', 4, V_F5_T, 'incorrect', ['4', '6', '3', '2']),
]

ajouter('9d601156', [F1], SPECS_F1)
ajouter('ebd55761', [F2], SPECS_F2)
ajouter('b371908d', [F4], SPECS_F4)
ajouter('6cabd2db', [F5_DECHETS, F5_TEMP], SPECS_F5_D + SPECS_F5_T)
for court in ('c382e240', 'd8a1484c', '4e196673'):
    ajouter(court, [], [])
print('7 modèles écrits dans', DOSSIER)
