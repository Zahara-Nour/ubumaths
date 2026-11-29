"""Ajoute les variations validées à deux modèles publiés, exportés de prod dans
scripts/questions/idees-6e-probabilites-publies/ (chantier idees-6e-probabilites).

Phase 0 du 2026-11-29 (« je valide », journal docs/archive/wip/idees-6e-probabilites/idees-6e-probabilites-progress.md) :
- F1 → 78dcb478 « Une probabilité est comprise entre 0 et 1 » (6-186) : placer des évènements sur
  l'échelle de 0 à 1, par zones (associer) puis à la valeur exacte (droite graduée, `placer:`) ;
- F2 → 101cd4bd « Probabilité simple » (6-187) : la même probabilité en fraction, en écriture
  décimale et en pourcentage, trois cases.

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent : ni les options (`reducedFractions: off`) ni `shared` (`acceptDecimal`)
de 101cd4bd ne bougent. Un geste (associer, placer) ne porte pas d'erreurs prévues
(couvrir-un-niveau.md § 5) : les erreurs typiques sont dans les specs (refusées).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-probabilites-publies.py scripts/questions/idees-6e-probabilites-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'78dcb478': (2, 8), '101cd4bd': (4, 17)}


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if status == 'bad_form':
        attendu['constraintViolations'] = ['form']
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': attendu, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None, forme=None):
    c = {'expectedAnswer': attendue}
    if forme is not None:
        c['requiredForm'] = forme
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


def selon(v, textes, k=0):
    """`{{if:v==0|…|{{if:v==1|…|…}}}}` : le texte numéro v."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def pl(v, singulier, pluriel):
    """Accord au nombre de la variable v."""
    return '{{if:' + v + '==1|' + singulier + '|' + pluriel + '}}'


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


RAPPEL = ('**Probabilité.** La probabilité d\'un évènement est un nombre compris entre $0$ et $1$ : '
          '$0$ pour un évènement impossible, $1$ pour un évènement certain, $\\dfrac{1}{2}$ pour une '
          'chance sur deux.')

# =============================================================================================
# F1 (a) — 78dcb478, indice 2. Associer chaque évènement à sa zone de l'échelle.
# Cinq zones, quatre évènements : la zone z n'a pas d'évènement (intrus). k choisit l'évènement de
# chaque zone (trois par zone). Évènements dont la zone se justifie par un calcul ou par
# « impossible / certain » seulement (pas d'opinion : relevé, § Évènements laissés).
# =============================================================================================

ZONES = ['égale à $0$', 'entre $0$ et $\\frac{1}{2}$', 'égale à $\\frac{1}{2}$',
         'entre $\\frac{1}{2}$ et $1$', 'égale à $1$']
# (texte de l'évènement, justification dans le corrigé), trois par zone
EVENEMENTS = [
    [('obtenir $7$ avec un dé à $6$ faces', 'aucune face ne porte $7$ : impossible, $0$'),
     ('tirer une boule verte dans un sac de boules rouges et bleues',
      'il n\'y a aucune boule verte : impossible, $0$'),
     ('obtenir un nombre plus grand que $6$ avec un dé à $6$ faces',
      'aucune face ne dépasse $6$ : impossible, $0$')],
    [('obtenir $6$ avec un dé à $6$ faces', '$1$ chance sur $6$ : $\\dfrac{1}{6}$'),
     ('tirer un as dans un jeu de $52$ cartes', '$4$ chances sur $52$ : $\\dfrac{4}{52}$'),
     ('tirer la boule rouge d\'un sac de $1$ boule rouge et $3$ boules vertes',
      '$1$ chance sur $4$ : $\\dfrac{1}{4}$')],
    [('obtenir pile en lançant une pièce', '$1$ chance sur $2$ : $\\dfrac{1}{2}$'),
     ('tirer une carte rouge dans un jeu de $52$ cartes',
      '$26$ chances sur $52$ : $\\dfrac{1}{2}$'),
     ('obtenir un nombre pair avec un dé à $6$ faces', '$3$ chances sur $6$ : $\\dfrac{1}{2}$')],
    [('obtenir au moins $2$ avec un dé à $6$ faces', '$5$ chances sur $6$ : $\\dfrac{5}{6}$'),
     ('tirer une boule verte dans un sac de $1$ boule rouge et $3$ boules vertes',
      '$3$ chances sur $4$ : $\\dfrac{3}{4}$'),
     ('tirer une carte qui n\'est pas un as dans un jeu de $52$ cartes',
      '$48$ chances sur $52$ : $\\dfrac{48}{52}$')],
    [('obtenir un nombre plus petit que $7$ avec un dé à $6$ faces',
      'toutes les faces conviennent : certain, $1$'),
     ('tirer une carte rouge ou noire dans un jeu de $52$ cartes',
      'toutes les cartes conviennent : certain, $1$'),
     ('le point $M$ placé à $4~\\text{cm}$ du point $A$ est sur le cercle de centre $A$ et de rayon '
      '$4~\\text{cm}$', 'c\'est la définition du cercle : certain, $1$')],
]


def ligne_zone(i):
    elem = selon('k', [e for e, _ in EVENEMENTS[i]])
    return '{{if:z==' + str(i) + '|- -> ' + ZONES[i] + '|- ' + elem + ' -> ' + ZONES[i] + '}}'


def corrige_zone(i):
    texte = selon('k', [e[0].upper() + e[1:] + ' : ' + j + '.' for e, j in EVENEMENTS[i]])
    return '{{if:z==' + str(i) + '|Aucun évènement n\'est ' + ZONES[i] + '.|' + texte + '}}'


# Les éléments s'affichent dans l'ordre écrit : trois ordres (p), jamais celui de l'échelle
ORDRES = [[2, 0, 4, 1, 3], [3, 1, 0, 4, 2], [1, 4, 2, 0, 3]]

F1_ZONES = variation(
    'Une probabilité est un nombre de $0$ à $1$. Relie chaque évènement à sa probabilité. Une '
    'étiquette ne sert pas.\n\n````associer\n'
    + '\n'.join(selon('p', [ligne_zone(o[j]) for o in ORDRES]) for j in range(5)) + '\n````',
    [var('z', '0..4'), var('k', '0..2'), var('p', '0..2')],
    [],
    [RAPPEL, ' '.join(corrige_zone(i) for i in range(5))],
    '$0$ : ça ne peut pas arriver. $1$ : ça arrive à coup sûr. $\\dfrac{1}{2}$ : une chance sur deux.',
)

# =============================================================================================
# F1 (b) — 78dcb478, indice 3. Placer la probabilité exacte sur la droite de 0 à 1.
# n boules, r rouges (2r ≠ n : la probabilité de la verte n'est pas la même).
# =============================================================================================

F1_PLACER = variation(
    'Un sac contient ${{n}}$ boules : ${{r}}$ ' + pl('r', 'rouge', 'rouges') + ' et ${{v}}$ ' + pl('v', 'verte', 'vertes') + '. On tire une boule au hasard.\n\n'
    'Place sur la droite graduée la probabilité de tirer une boule rouge.\n\n'
    '```line\nstart: 0\nend: 1\nstep: 1/{{n}}\nmajor: {{n}}\nplacer: {{r}}/{{n}}\n```',
    [var('n', '4|5|8|10'), var('r', '1..{{eval:n-1}}'), var('v', 'eval:n-r')],
    [],
    [RAPPEL,
     'Il y a ${{r}}$ ' + pl('r', 'boule rouge', 'boules rouges') + ' sur ${{n}}$ : ${{r}}$ ' + pl('r', 'chance', 'chances') + ' sur ${{n}}$. La probabilité est '
     '$' + couleur('\\dfrac{{{r}}}{{{n}}}') + '$.',
     'La droite est partagée en ${{n}}$ parts égales de $0$ à $1$ : on compte ${{r}}$ '
     + pl('r', 'petit intervalle', 'petits intervalles') + ' à partir de $0$.'],
    'La probabilité, c\'est le nombre de boules rouges sur le nombre total de boules. Sur la droite, '
    'chaque petit intervalle vaut $\\dfrac{1}{{{n}}}$.',
    ['2*r != n'],
)

# Réponses d'un geste placer : la graduation en point décimal (couvrir-un-niveau.md, cm1-3a).
V_P = {'n': 8, 'r': 3, 'v': 5}
V_P5 = {'n': 5, 'r': 4, 'v': 1}
V_Z1 = {'z': 1, 'k': 0, 'p': 0}
V_Z4 = {'z': 4, 'k': 2, 'p': 1}
V_Z2 = {'z': 2, 'k': 1, 'p': 2}
SPECS_F1 = [
    # Associer : réponse = position AFFICHÉE de l'étiquette (lue au tirage de la spec)
    spec('Zones : pile ½, 7 → 0, < 7 → 1, au moins 2 entre ½ et 1', 2, V_Z1, 'correct', ['4', '0', '1', '3']),
    spec('Erreur : pile mis sous ½', 2, V_Z1, 'incorrect', ['2', '0', '1', '3']),
    spec('Erreur : « au moins 2 » jugé certain', 2, V_Z1, 'incorrect', ['4', '0', '1', '1']),
    spec('Zones : pas un as, boule rouge sur 4, plus grand que 6, pair', 2, V_Z4, 'correct', ['4', '0', '1', '3']),
    spec('Erreur : « pas un as » jugé certain', 2, V_Z4, 'incorrect', ['2', '0', '1', '3']),
    spec('Zones : as, rouge ou noire, verte absente, verte 3 sur 4', 2, V_Z2, 'correct', ['4', '0', '2', '3']),
    spec('Erreur : as et verte 3 sur 4 échangés', 2, V_Z2, 'incorrect', ['3', '0', '2', '4']),
    spec('Placer 3/8', 3, V_P, 'correct', ['0.375']),
    spec('Erreur : la verte 5/8', 3, V_P, 'incorrect', ['0.625']),
    spec('Erreur : 3 graduations de 1/10 (0,3)', 3, V_P, 'incorrect', ['0.3']),
    spec('Placer 4/5', 3, V_P5, 'correct', ['0.8']),
    spec('Erreur : la verte 1/5', 3, V_P5, 'incorrect', ['0.2']),
]

# =============================================================================================
# F2 — 101cd4bd, indice 4. La même probabilité sous trois écritures.
# T divise 100 (écriture décimale exacte, pourcentage entier). 2r ≠ T : la bleue diffère.
# Case 1 : fraction exigée (`requiredForm: fraction`), non réduite acceptée (option du modèle).
# Case 2 : écriture décimale exigée (motif `a:number` : une fraction y est refusée, spec bad_form).
# Case 3 : le pourcentage, `$?~\%$`.
# =============================================================================================

MSG_RB = 'Tu as divisé par le nombre de boules bleues : il faut diviser par le nombre **total** de boules.'
MSG_BLEUE = 'C\'est la probabilité de tirer une boule **bleue**.'
MSG_UNE = 'C\'est la probabilité de tirer **une** boule précise. Combien de boules sont rouges ?'
MSG_VIRGULE = ('Le trait de fraction n\'est pas une virgule : $\\dfrac{a}{b}$, c\'est $a \\div b$.')
MSG_POURCENT_DANS_DEC = 'Tu as écrit le pourcentage. En écriture décimale, une probabilité est entre $0$ et $1$.'
MSG_DEC_DANS_POURCENT = 'Tu as écrit l\'écriture décimale. Un pourcentage compte sur $100$ : $0{,}5$, c\'est $50~\\%$.'
MSG_NOMBRE = 'Tu as écrit le nombre de boules rouges, pas un pourcentage.'

F2 = variation(
    'Un sac contient ${{r}}$ ' + pl('r', 'boule rouge', 'boules rouges') + ' et ${{b}}$ ' + pl('b', 'boule bleue', 'boules bleues') + '. On tire une boule au hasard.\n\n'
    'Écris la probabilité de tirer une boule rouge de trois façons.\n\n'
    '- En fraction : $?$\n- En écriture décimale : $?$\n- En pourcentage : $?~\\%$',
    [var('t', '4|5|10|20'), var('r', '1..{{eval:t-1}}'), var('b', 'eval:t-r')],
    [case('\\dfrac{{{r}}}{{{t}}}',
          [('\\dfrac{{{r}}}{{{b}}}', MSG_RB, 'Divisé par les bleues'),
           ('\\dfrac{{{b}}}{{{t}}}', MSG_BLEUE, 'Probabilité de la bleue'),
           ('\\dfrac{1}{{{t}}}', MSG_UNE, 'Une seule boule')],
          'fraction'),
     case('{{eval:r/t;d}}',
          [('0.{{r}}{{t}}', MSG_VIRGULE, 'Fraction lue comme une virgule'),
           ('{{eval:b/t;d}}', MSG_BLEUE, 'Probabilité de la bleue'),
           ('{{eval:100*r/t}}', MSG_POURCENT_DANS_DEC, 'Pourcentage dans la case décimale')],
          {'pattern': 'a:number', 'message': 'Écris la probabilité en écriture décimale, avec une virgule.'}),
     case('{{eval:100*r/t}}',
          [('{{eval:r/t;d}}', MSG_DEC_DANS_POURCENT, 'Écriture décimale dans la case pourcentage'),
           ('{{eval:100*b/t}}', MSG_BLEUE, 'Probabilité de la bleue'),
           ('{{r}}', MSG_NOMBRE, 'Nombre de boules rouges')])],
    ['Il y a ${{t}}$ boules, dont ${{r}}$ ' + pl('r', 'rouge', 'rouges') + ' : ${{r}}$ ' + pl('r', 'chance', 'chances') + ' sur ${{t}}$. En fraction, la '
     'probabilité est $' + couleur('\\dfrac{{{r}}}{{{t}}}') + '$.',
     'En écriture décimale : ${{r}} \\div {{t}} = ' + couleur('{{eval:r/t;d}}') + '$.',
     'En pourcentage : $\\dfrac{{{r}}}{{{t}}} = \\dfrac{{{eval:100*r/t}}}{100}$, c\'est-à-dire $'
     + couleur('{{eval:100*r/t}}~\\%') + '$.'],
    'La probabilité, c\'est le nombre de boules rouges sur le nombre total de boules. Pour le '
    'pourcentage, cherche la fraction égale de dénominateur $100$.',
    ['2*r != t'],
)

V_34 = {'t': 4, 'r': 3, 'b': 1}
V_320 = {'t': 20, 'r': 3, 'b': 17}
SPECS_F2 = [
    spec('3 sur 4 : 3/4, 0,75, 75 %', 4, V_34, 'correct', ['\\frac{3}{4}', '0{,}75', '75']),
    spec('3 sur 20 : 3/20, 0,15, 15 %', 4, V_320, 'correct', ['\\frac{3}{20}', '0{,}15', '15']),
    spec('Fraction égale 15/20 acceptée', 4, V_34, 'correct', ['\\frac{15}{20}', '0{,}75', '75']),
    spec('Décimal dans la case fraction : forme refusée', 4, V_34, 'bad_form',
         ['0{,}75', '0{,}75', '75']),
    spec('Fraction dans la case décimale : forme refusée', 4, V_34, 'bad_form',
         ['\\frac{3}{4}', '\\frac{3}{4}', '75']),
    spec('Erreur prévue : 3/1 (divisé par les bleues)', 4, V_34, 'incorrect',
         ['\\frac{3}{1}', '0{,}75', '75'], MSG_RB),
    spec('Erreur prévue : 0,34 (fraction lue comme une virgule)', 4, V_34, 'incorrect',
         ['\\frac{3}{4}', '0{,}34', '75'], MSG_VIRGULE),
    spec('Erreur prévue : 0,75 dans la case pourcentage', 4, V_34, 'incorrect',
         ['\\frac{3}{4}', '0{,}75', '0{,}75'], MSG_DEC_DANS_POURCENT),
    spec('Erreur prévue : la bleue 17/20', 4, V_320, 'incorrect',
         ['\\frac{17}{20}', '0{,}15', '15'], MSG_BLEUE),
    spec('Erreur prévue : 15 dans la case décimale', 4, V_320, 'incorrect',
         ['\\frac{3}{20}', '15', '15'], MSG_POURCENT_DANS_DEC),
    spec('Erreur prévue : 3 % (nombre de boules)', 4, V_320, 'incorrect',
         ['\\frac{3}{20}', '0{,}15', '3'], MSG_NOMBRE),
]

ajouter('78dcb478', [F1_ZONES, F1_PLACER], [] + SPECS_F1)
ajouter('101cd4bd', [F2], SPECS_F2)
print('2 modèles écrits dans', DOSSIER)
