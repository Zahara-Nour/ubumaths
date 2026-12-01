"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-proportions-publies/ (chantier automatismes-lycee-proportions :
fiches P1 à P4).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-proportions/automatismes-lycee-proportions-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i` ; lettres A, B, N, T, X, m, p, q, r, s, t, v, k, g…
- P1 (39b4823d) : trois variations, la case est un nombre suivi de son unité, décimal accepté
  (`blankDefaults` partagé). Les trois ont un taux qui n'est PAS celui de la valeur connue.
  (v2) part complémentaire : tout T = 20m (toutes les parts sont entières), v = T(100 − p)/100.
  (v3) réduction ou hausse : `k` = 100 − p (réduction) ou 100 + p (hausse) ; condition « pas de
  réduction de 50 % » : alors r × 100 / (100 − p) retomberait sur le prix avant, et l'erreur prévue
  « r pris pour le prix après » serait la bonne réponse. (v4) v = p1 % du total, p2 % : p2 = p1 × k2 / 2
  (rapport entier ou demi-entier) ; `T != 100` : sinon « v + p2 − p1 » tomberait sur la bonne réponse.
- P2 (5b3bef9f) : (v5) p % de A vaut B : `p != 50` (100 − p serait la bonne réponse). (v6) proportion
  décimale (`f` = 0, dénominateur 10) ou fractionnaire (b parmi 4, 5, 8, 10) ; `2a != b` : sinon le
  complément N − a·m tombe sur la bonne réponse. (v7) trois catégories, fraction irréductible
  exigée par `requiredForm` : motif sur la fraction réduite `{{pn}}/{{pd}}` (le modèle n'a pas
  l'option `reducedFractions`, qu'on ne change pas ici) ; trois conditions écartent les tirages où
  deux erreurs prévues auraient la même valeur.
- P3 (11f91d46) v4 : case `acceptPercent` (un pourcentage est une proportion, décision de David du
  2026-11-30) : fraction irréductible, décimal ou pourcentage, la consigne le dit.
- P3 (11f91d46) : le modèle porte `reducedFractions: strict` (option du modèle, inchangée) : une
  fraction non réduite vaut ½ point partout, la consigne le dit. (v4) deux proportions en mots,
  produit toujours décimal exact (`mod(pd,3) != 0`), pour que décimal et pourcentage puissent être
  donnés. (v5) case choix à plusieurs bonnes réponses, sans erreur prévue (une case choix n'en a pas).
- P4 (44a3062b) : les variables partagées `a`, `b`, `c` du modèle sont tirées à chaque instance :
  la variation n'utilise aucun de ces trois noms. Coefficient k = kk / 10 (0,2 ; 0,5 ; 1,5 ; 2,5),
  abscisses prises dans une liste où le tableau reste entier.
- Une erreur prévue qui tombe sur la bonne réponse d'un tirage est ignorée par le jeu ; chaque
  erreur est vérifiée sur TOUS les tirages de la simulation.
- Les messages des erreurs prévues n'ont pas de variable : le texte de la spec est celui du modèle.

Usage : python3 docs/wip/questions/automatismes-lycee-proportions-publies.py scripts/questions/automatismes-lycee-proportions-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-30)
ORIGINE = {'39b4823d': (2, 13), '5b3bef9f': (5, 18), '11f91d46': (4, 20), '44a3062b': (5, 13)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations is None and status == 'bad_form':
        violations = ['form']
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None, extra=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or [],
         'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}
    if extra:
        v.update(extra)
    return v


def si(condition, alors, sinon):
    return '{{if:' + condition + '|' + alors + '|' + sinon + '}}'


def couleur(contenu):
    return P0 + '{' + contenu + '}'


def choisir(nom, valeurs):
    """Expression `eval:` qui vaut valeurs[nom] (nom = 0, 1, 2…) : somme d'indicatrices"""
    return 'eval:' + '+'.join('(%s)*(1-min(abs(%s-%d),1))' % (v, nom, j) for j, v in enumerate(valeurs))


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


# =============================================================================================
# 39b4823d — 2-490, le tout connaissant une partie. P1.
# =============================================================================================

P1_RAPPEL = 'Partie $=$ proportion $\\times$ tout, donc tout $=\\dfrac{\\text{partie}}{\\text{proportion}}$.'
MSG_P1A_1 = ('Tu as divisé par le pourcentage donné, mais ce nombre n\'est pas celui de la quantité '
             'connue : cherche d\'abord quel pourcentage elle représente.')
MSG_P1A_2 = 'Tu as calculé un pourcentage de la quantité connue, qui n\'est pas le tout.'
MSG_P1A_3 = ('Tu as calculé la partie qui représente le pourcentage donné : la question demande le '
             'tout.')

P1_COMPLEMENT = variation(
    '{{if:g==0|${{p}}\\,\\%$ des élèves d\'un collège sont demi-pensionnaires ; les autres, soit '
    '${{v}}$ élèves, sont externes.\n\nCombien le collège compte-t-il d\'élèves ?\n\n$?$ élèves'
    '|${{p}}\\,\\%$ d\'un trajet se fait en train ; il reste ${{v}}~\\unit{km}$ à parcourir en bus.'
    '\n\nQuelle est la longueur du trajet ?\n\n$?~\\unit{km}$}}',
    [var('g', '0..1'), var('p', '60|70|75|80|90'), var('m', '2..15'), var('T', 'eval:20*(m)'),
     var('q', 'eval:100-(p)'), var('v', 'eval:(T)*(q)/100')],
    [case('{{T}}', [
        erreur('\\dfrac{ {{eval:100*(v)}} }{ {{p}} }', MSG_P1A_1, 'Divisé par le mauvais pourcentage'),
        erreur('\\dfrac{ {{eval:(v)*(p)}} }{100}', MSG_P1A_2, 'Pourcentage de la quantité connue'),
        erreur('\\dfrac{ {{eval:(v)*(p)}} }{ {{q}} }', MSG_P1A_3, 'Partie au lieu du tout'),
    ])],
    [
        '${{v}}$ {{if:g==0|élèves sont externes|~\\unit{km} restent à parcourir}} : ils ne représentent '
        'pas ${{p}}\\,\\%$ du total, mais $100-{{p}}={{q}}\\,\\%$.',
        P1_RAPPEL,
        '$\\dfrac{ {{v}} }{ {{eval:(q)/100;d}} }={{v}}\\times\\dfrac{100}{ {{q}} }=' + couleur('{{T}}') + '$.',
        'Vérification : ${{q}}\\,\\%$ de ${{T}}$ font ${{v}}$.',
    ],
    'Attention : le pourcentage donné n\'est pas celui de la quantité connue. Quel pourcentage du '
    'total cette quantité représente-t-elle ?',
)

MSG_P1B_1 = 'Tu as calculé un pourcentage du montant donné : ce montant est une partie du prix avant.'
MSG_P1B_2 = ('Tu as pris ce montant pour le prix après le changement de prix : c\'est seulement '
             'la part qui a été enlevée ou ajoutée.')
MSG_P1B_3 = 'Tu as calculé le prix après le changement de prix : la question demande le prix avant.'

P1_REDUCTION = variation(
    '{{if:s==0|Un article est soldé : la réduction de ${{p}}\\,\\%$ représente ${{r}}~\\unit{€}$.\n\n'
    'Quel était le prix de l\'article avant la réduction ?'
    '|Un abonnement augmente : la hausse de ${{p}}\\,\\%$ représente ${{r}}~\\unit{€}$.\n\n'
    'Quel était le prix de l\'abonnement avant la hausse ?}}\n\n$?~\\unit{€}$',
    [var('s', '0..1'), var('p', '10|20|25|50'), var('m', '2..15'), var('X', 'eval:20*(m)'),
     var('r', 'eval:(X)*(p)/100'), var('k', 'eval:100-(p)+2*(p)*(s)')],
    [case('{{X}}', [
        erreur('\\dfrac{ {{eval:(r)*(p)}} }{100}', MSG_P1B_1, 'Pourcentage du montant'),
        erreur('\\dfrac{ {{eval:100*(r)}} }{ {{k}} }', MSG_P1B_2, 'Montant pris pour le prix après'),
        erreur('\\dfrac{ {{eval:(r)*(k)}} }{ {{p}} }', MSG_P1B_3, 'Prix après au lieu du prix avant'),
    ])],
    [
        'Le montant de {{if:s==0|la réduction|la hausse}} est une partie du **prix avant** : il en '
        'représente ${{p}}\\,\\%$.',
        P1_RAPPEL,
        '$\\dfrac{ {{r}} }{ {{eval:(p)/100;d}} }={{r}}\\times\\dfrac{100}{ {{p}} }=' + couleur('{{X}}')
        + '~\\unit{€}$.',
        'Vérification : ${{p}}\\,\\%$ de ${{X}}$ font ${{r}}$.',
    ],
    'Le montant donné est une partie du prix avant : quel pourcentage du prix avant représente-t-il ?',
    ['min(abs(p-50),1) + s > 0'],
)

MSG_P1C_1 = 'Tu as calculé un pourcentage de la valeur donnée : cette valeur est déjà une partie.'
MSG_P1C_2 = ('Tu as ajouté l\'écart entre les deux pourcentages : les quantités sont proportionnelles '
             'aux pourcentages, on multiplie.')
MSG_P1C_3 = 'Tu as inversé le rapport des pourcentages : il faut multiplier par $\\dfrac{p_2}{p_1}$.'

P1_RAPPORT = variation(
    'Dans un collège, ${{v}}$ élèves représentent ${{p1}}\\,\\%$ des élèves.\n\nCombien d\'élèves '
    'représentent ${{p2}}\\,\\%$ des élèves du collège ?\n\n$?$ élèves',
    [var('p1', '10|20|25|30|40'), var('k2', '3|4|5|6'), var('p2', 'eval:(p1)*(k2)/2'),
     var('t', '3..30'), var('T', 'eval:20*(t)'), var('v', 'eval:(T)*(p1)/100'),
     var('R', 'eval:(T)*(p2)/100')],
    [case('{{R}}', [
        erreur('\\dfrac{ {{eval:(v)*(p2)}} }{100}', MSG_P1C_1, 'Pourcentage de la valeur donnée'),
        erreur('{{eval:(v)+(p2)-(p1)}}', MSG_P1C_2, 'Écart ajouté'),
        erreur('\\dfrac{ {{eval:(v)*(p1)}} }{ {{p2}} }', MSG_P1C_3, 'Rapport inversé'),
    ])],
    [
        '${{p2}}\\,\\%$ est {{if:k2==4|le double|$\\dfrac{ {{p2}} }{ {{p1}} }={{eval:(k2)/2;d}}$ fois}} '
        '${{p1}}\\,\\%$ : on multiplie la valeur par ce rapport.',
        '$\\dfrac{ {{p2}} }{ {{p1}} }={{eval:(k2)/2;d}}$, donc ${{v}}\\times{{eval:(k2)/2;d}}='
        + couleur('{{R}}') + '$ élèves.',
        'Autre méthode : ${{p1}}\\,\\%$ font ${{v}}$, donc $1\\,\\%$ fait $\\dfrac{ {{v}} }{ {{p1}} }$ ; '
        'on le multiplie par ${{p2}}$.',
    ],
    'Les quantités sont proportionnelles aux pourcentages : par quel nombre faut-il multiplier le '
    'premier pourcentage pour obtenir le second ?',
    ['mod(p1*k2,2) == 0', 'p2 <= 90', 'T != 100'],
)

SPECS_P1 = [
    spec('Part complémentaire : 80 % en train, 20 km restent : 100 km', 0,
         {'g': 1, 'p': 80, 'm': 5}, 'correct', ['100']),
    spec('Même réponse avec un zéro inutile : ½ point', 0, {'g': 1, 'p': 80, 'm': 5}, 'unoptimal_form', ['100{,}0'], None, ['zeros']),
    spec('Même réponse en fraction non réduite : ½ point', 0, {'g': 1, 'p': 80, 'm': 5}, 'unoptimal_form', ['\\frac{200}{2}'], None, ['reducedFractions']),
    spec('Collège : 90 % demi-pensionnaires, 6 externes : 60 élèves', 0,
         {'g': 0, 'p': 90, 'm': 3}, 'correct', ['60']),
    spec('Erreur : 20 × 100 / 80 = 25', 0, {'g': 1, 'p': 80, 'm': 5}, 'incorrect', ['25'], MSG_P1A_1),
    spec('Erreur : 80 % de 20 = 16', 0, {'g': 1, 'p': 80, 'm': 5}, 'incorrect', ['16'], MSG_P1A_2),
    spec('Erreur : partie qui représente 80 % (80)', 0, {'g': 1, 'p': 80, 'm': 5}, 'incorrect',
         ['80'], MSG_P1A_3),
    spec('Autre mauvaise réponse (120)', 0, {'g': 1, 'p': 80, 'm': 5}, 'incorrect',
         ['120']),
    spec('Réduction de 25 % = 20 € : prix avant 80 €', 1, {'s': 0, 'p': 25, 'm': 4}, 'correct',
         ['80']),
    spec('Même réponse avec un zéro inutile : ½ point', 1, {'s': 0, 'p': 25, 'm': 4}, 'unoptimal_form', ['80{,}00'], None, ['zeros']),
    spec('Hausse de 20 % = 12 € : prix avant 60 €', 1, {'s': 1, 'p': 20, 'm': 3}, 'correct', ['60']),
    spec('Hausse de 50 % = 50 € : prix avant 100 €', 1, {'s': 1, 'p': 50, 'm': 5}, 'correct',
         ['100']),
    spec('Erreur : 25 % de 20 = 5', 1, {'s': 0, 'p': 25, 'm': 4}, 'incorrect', ['5'], MSG_P1B_1),
    spec('Erreur : 20 × 100 / 75', 1, {'s': 0, 'p': 25, 'm': 4}, 'incorrect',
         ['\\frac{80}{3}'], MSG_P1B_2),
    spec('Erreur : prix après (60)', 1, {'s': 0, 'p': 25, 'm': 4}, 'incorrect', ['60'], MSG_P1B_3),
    spec('Autre mauvaise réponse (100)', 1, {'s': 0, 'p': 25, 'm': 4}, 'incorrect',
         ['100']),
    spec('20 % → 30 % : 24 élèves, 36', 2, {'p1': 20, 'k2': 3, 't': 6}, 'correct', ['36']),
    spec('Même réponse en fraction non réduite : ½ point', 2, {'p1': 20, 'k2': 3, 't': 6}, 'unoptimal_form', ['\\frac{72}{2}'], None, ['reducedFractions']),
    spec('25 % → 50 % : 15 élèves, 30', 2, {'p1': 25, 'k2': 4, 't': 3}, 'correct', ['30']),
    spec('Rapport demi-entier : 10 % → 25 % de 120 : 12 élèves, 30', 2,
         {'p1': 10, 'k2': 5, 't': 6}, 'correct', ['30']),
    spec('Erreur : 30 % de 24 = 7,2', 2, {'p1': 20, 'k2': 3, 't': 6}, 'incorrect', ['7{,}2'],
         MSG_P1C_1),
    spec('Erreur : 24 + 30 − 20 = 34', 2, {'p1': 20, 'k2': 3, 't': 6}, 'incorrect', ['34'],
         MSG_P1C_2),
    spec('Erreur : rapport inversé 24 × 20 / 30 = 16', 2, {'p1': 20, 'k2': 3, 't': 6}, 'incorrect',
         ['16'], MSG_P1C_3),
]

# =============================================================================================
# 5b3bef9f — 2-375, effectifs, proportions et pourcentages. P2.
# =============================================================================================

MSG_P2A_1 = 'Tu as donné la proportion en écriture décimale : la question demande un pourcentage.'
MSG_P2A_2 = 'Tu as calculé le pourcentage complémentaire : relis la question.'
MSG_P2A_3 = 'Tu as divisé dans le mauvais sens : le pourcentage est la partie divisée par le tout.'

P2_INCONNUE = variation(
    'On cherche le pourcentage $p$ tel que $p\\,\\%$ de ${{A}}$ vaut ${{B}}$.\n\n$p=?\\,\\%$',
    [var('A', '50|60|80|100|120|150|200|250|300|400'),
     var('p', '5|10|15|20|25|30|35|40|45|55|60|65|70|75|80|85|90|95'),
     var('B', 'eval:(A)*(p)/100')],
    [case('{{p}}', [
        erreur('{{eval:(p)/100;d}}', MSG_P2A_1, 'Proportion décimale'),
        erreur('{{eval:100-(p)}}', MSG_P2A_2, 'Pourcentage complémentaire'),
        erreur('\\dfrac{ {{eval:100*(A)}} }{ {{B}} }', MSG_P2A_3, 'Division inversée'),
    ])],
    [
        '$p\\,\\%$ de ${{A}}$, c\'est $\\dfrac{p}{100}\\times{{A}}$ : on cherche $p$ tel que '
        '$\\dfrac{p}{100}\\times{{A}}={{B}}$.',
        '$\\dfrac{p}{100}=\\dfrac{ {{B}} }{ {{A}} }={{eval:(p)/100;d}}$, donc $p=' + couleur('{{p}}')
        + '$.',
        'Vérification : ${{p}}\\,\\%$ de ${{A}}$ font ${{B}}$.',
    ],
    'La proportion est la partie divisée par le tout ; elle s\'écrit ensuite en pourcentage.',
    ['mod(A*p,100) == 0', 'p != 50'],
)

MSG_P2B_1 = 'Tu as calculé le nombre de billes qui ne sont pas vertes : relis la question.'
MSG_P2B_2 = ('Tu as divisé l\'effectif par la proportion : prendre une proportion d\'un effectif, '
             'c\'est le multiplier par cette proportion.')
MSG_P2B_3 = ('Tu as multiplié l\'effectif par un nombre trop grand : la proportion est plus petite '
             'que $1$, la partie est plus petite que le tout.')

P2_APPLIQUEE = variation(
    'Dans un sac de ${{N}}$ billes, la proportion de billes vertes est '
    '${{if:f==0|{{eval:(a)/10;d}}|\\dfrac{ {{a}} }{ {{b}} }}}$.\n\nCombien y a-t-il de billes '
    'vertes ?\n\n$?$ billes vertes',
    [var('f', '0..1'), var('bb', '4|5|8|10'), var('b', 'eval:10*(1-(f))+(bb)*(f)'),
     var('a', '1..9'), var('m', '2..50'), var('N', 'eval:(b)*(m)'), var('R', 'eval:(a)*(m)')],
    [case('{{R}}', [
        erreur('{{eval:(N)-(R)}}', MSG_P2B_1, 'Complément'),
        erreur('\\dfrac{ {{eval:(N)*(b)}} }{ {{a}} }', MSG_P2B_2, 'Division par la proportion'),
        erreur('{{eval:(N)*(a)}}', MSG_P2B_3, 'Seul le numérateur utilisé'),
    ])],
    [
        'Prendre une proportion d\'un effectif, c\'est multiplier l\'effectif par cette proportion.',
        '${{if:f==0|{{eval:(a)/10;d}}\\times{{N}}|\\dfrac{ {{a}} }{ {{b}} }\\times{{N}}=\\dfrac{ '
        '{{eval:(a)*(N)}} }{ {{b}} }}}=' + couleur('{{R}}') + '$ billes vertes.',
        'Vérification : $\\dfrac{ {{R}} }{ {{N}} }=\\dfrac{ {{a}} }{ {{b}} }$.',
    ],
    'Prendre une proportion d\'un effectif : quelle opération relie la proportion à l\'effectif ?',
    ['a < b', 'f*(gcd(a,b)-1) == 0', '2*a != b', 'N >= 20', 'N <= 400'],
)

MSG_P2C_1 = ('Tu as enlevé les techniciens seulement : retire aussi les cadres, qui ne sont pas des '
             'ouvriers.')
MSG_P2C_2 = 'Tu as enlevé les cadres seulement : retire aussi les techniciens.'
MSG_P2C_3 = ('Tu as additionné les parts des cadres et des techniciens : cela donne la part des '
             'salariés qui ne sont pas ouvriers.')

P2_TROIS = variation(
    'Une entreprise compte ${{N}}$ salariés : ${{n1}}$ sont des cadres, les $\\dfrac{ {{fa}} }{ '
    '{{fb}} }$ des salariés sont des techniciens et les autres sont des ouvriers.\n\nQuelle '
    'fraction des salariés sont des ouvriers ? Réponds par une fraction irréductible.\n\n'
    'Fraction : $?$',
    [var('m', '6..50'), var('N', 'eval:20*(m)'), var('ix', '0..3'),
     var('fa', choisir('ix', [1, 1, 2, 3])), var('fb', choisir('ix', [4, 5, 5, 10])),
     var('pf', choisir('ix', [25, 20, 40, 30])), var('p1', '5|10|15|20|25|30'),
     var('n1', 'eval:(m)*(p1)/5'), var('p3', 'eval:100-(pf)-(p1)'), var('g3', 'eval:gcd(p3,100)'),
     var('pn', 'eval:(p3)/(g3)'), var('pd', 'eval:100/(g3)')],
    [case('\\dfrac{ {{pn}} }{ {{pd}} }', [
        erreur('\\dfrac{ {{eval:100-(pf)}} }{100}', MSG_P2C_1, 'Cadres oubliés'),
        erreur('\\dfrac{ {{eval:100-(p1)}} }{100}', MSG_P2C_2, 'Techniciens oubliés'),
        erreur('\\dfrac{ {{eval:(p1)+(pf)}} }{100}', MSG_P2C_3, 'Parts additionnées'),
    ], {'requiredForm': {'pattern': '{{pn}}/{{pd}}'}})],
    [
        'Les cadres représentent $\\dfrac{ {{n1}} }{ {{N}} }=\\dfrac{ {{p1}} }{100}$ des salariés '
        'et les techniciens $\\dfrac{ {{fa}} }{ {{fb}} }=\\dfrac{ {{pf}} }{100}$.',
        'Les trois catégories font $1=\\dfrac{100}{100}$ : les ouvriers représentent '
        '$\\dfrac{100-{{p1}}-{{pf}}}{100}=\\dfrac{ {{p3}} }{100}$ des salariés.',
        'En simplifiant : $\\dfrac{ {{p3}} }{100}=' + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '$.',
    ],
    'Écris la part des cadres et celle des techniciens avec le même dénominateur ; ensemble, les '
    'trois catégories font $1$.',
    ['p3 >= 10', 'p3 != 50', 'p1 != pf', 'p1+2*pf != 100', '2*p1+pf != 100'],
)

SPECS_P2 = [
    spec('p % de 150 vaut 15 : 10', 0, {'A': 150, 'p': 10}, 'correct', ['10']),
    spec('Même réponse avec un zéro inutile : ½ point', 0, {'A': 150, 'p': 10}, 'unoptimal_form', ['10{,}0'], None, ['zeros']),
    spec('Même réponse en fraction non réduite : ½ point', 0, {'A': 150, 'p': 10}, 'unoptimal_form', ['\\frac{20}{2}'], None, ['reducedFractions']),
    spec('p % de 80 vaut 28 : 35', 0, {'A': 80, 'p': 35}, 'correct', ['35']),
    spec('Erreur : 0,1 pour 10', 0, {'A': 150, 'p': 10}, 'incorrect', ['0{,}1'], MSG_P2A_1),
    spec('Erreur : le complément (90)', 0, {'A': 150, 'p': 10}, 'incorrect', ['90'], MSG_P2A_2),
    spec('Erreur : 150 × 100 / 15 = 1000', 0, {'A': 150, 'p': 10}, 'incorrect', ['1000'], MSG_P2A_3),
    spec('Erreur : la partie elle-même (15)', 0, {'A': 150, 'p': 10}, 'incorrect', ['15']),
    spec('0,3 de 40 billes : 12', 1, {'f': 0, 'bb': 4, 'a': 3, 'm': 4}, 'correct', ['12']),
    spec('Même réponse avec un zéro inutile : ½ point', 1, {'f': 0, 'bb': 4, 'a': 3, 'm': 4}, 'unoptimal_form', ['12{,}0'], None, ['zeros']),
    spec('3/8 de 40 billes : 15', 1, {'f': 1, 'bb': 8, 'a': 3, 'm': 5}, 'correct', ['15']),
    spec('Même réponse en fraction non réduite : ½ point', 1, {'f': 1, 'bb': 8, 'a': 3, 'm': 5}, 'unoptimal_form', ['\\frac{30}{2}'], None, ['reducedFractions']),
    spec('Erreur : complément 28', 1, {'f': 0, 'bb': 4, 'a': 3, 'm': 4}, 'incorrect', ['28'],
         MSG_P2B_1),
    spec('Erreur : division par la proportion', 1, {'f': 0, 'bb': 4, 'a': 3, 'm': 4}, 'incorrect',
         ['\\frac{400}{3}'], MSG_P2B_2),
    spec('Erreur : 40 × 3 = 120', 1, {'f': 0, 'bb': 4, 'a': 3, 'm': 4}, 'incorrect', ['120'],
         MSG_P2B_3),
    spec('Erreur : complément 25 (fraction)', 1, {'f': 1, 'bb': 8, 'a': 3, 'm': 5}, 'incorrect',
         ['25'], MSG_P2B_1),
    spec('Ouvriers : 200 salariés, 30 cadres, 1/4 de techniciens : 3/5', 2,
         {'m': 10, 'ix': 0, 'p1': 15}, 'correct', ['\\frac{3}{5}']),
    spec('Même fraction, \\dfrac', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'correct', ['\\dfrac{3}{5}']),
    spec('Non simplifiée 60/100 : refusée', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'bad_form',
         ['\\frac{60}{100}']),
    spec('Non simplifiée 6/10 : refusée', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'bad_form',
         ['\\frac{6}{10}']),
    spec('Décimal 0,6 : refusé (fraction demandée)', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'bad_form',
         ['0{,}6']),
    spec('160 salariés, 16 cadres, 1/5 de techniciens : 7/10', 2, {'m': 8, 'ix': 1, 'p1': 10},
         'correct', ['\\frac{7}{10}']),
    spec('Erreur : cadres oubliés (3/4)', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'incorrect',
         ['\\frac{3}{4}'], MSG_P2C_1),
    spec('Erreur : techniciens oubliés (17/20)', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'incorrect',
         ['\\frac{17}{20}'], MSG_P2C_2),
    spec('Erreur : parts additionnées (2/5)', 2, {'m': 10, 'ix': 0, 'p1': 15}, 'incorrect',
         ['\\frac{2}{5}'], MSG_P2C_3),
    spec('Erreur : 1 − 2/5 sans retirer les cadres (3/5 pour 7/10)', 2, {'m': 8, 'ix': 1, 'p1': 10},
         'incorrect', ['\\frac{3}{5}']),
]

# =============================================================================================
# 11f91d46 — 2-364, pourcentage d'un pourcentage. P3.
# =============================================================================================

MOTS_MAJ = ['La moitié', 'Un tiers', 'Un quart', 'Trois cinquièmes', 'Un dixième']
MOTS_MIN = ['la moitié', 'un tiers', 'un quart', 'trois cinquièmes', 'un dixième']


def mot(nom, liste):
    r = liste[-1]
    for j in range(len(liste) - 2, -1, -1):
        r = si('%s==%d' % (nom, j), liste[j], r)
    return r


MSG_P3A_1 = ('Tu as additionné les deux proportions : prendre une proportion d\'une partie du tout, '
             'c\'est multiplier les deux proportions.')
MSG_P3A_2 = ('Tu as donné la première proportion seulement : la seconde est une proportion de cette '
             'partie, pas du tout.')
MSG_P3A_3 = 'Tu as donné la seconde proportion seulement : elle porte sur la partie, pas sur le tout.'

P3_MOTS = variation(
    mot('s1', MOTS_MAJ) + ' des élèves d\'un collège sont en sixième ; parmi eux, ' + mot('s2', MOTS_MIN)
    + ' font de l\'escrime.\n\nQuelle proportion des élèves du collège sont des élèves de sixième '
    'qui font de l\'escrime ? Réponds par une fraction irréductible, un nombre décimal ou un pourcentage.\n\nProportion : $?$',
    [var('s1', '0..4'), var('s2', '0..4'), var('na1', choisir('s1', [1, 1, 1, 3, 1])),
     var('da1', choisir('s1', [2, 3, 4, 5, 10])), var('na2', choisir('s2', [1, 1, 1, 3, 1])),
     var('da2', choisir('s2', [2, 3, 4, 5, 10])), var('g3', 'eval:gcd((na1)*(na2),(da1)*(da2))'),
     var('pn', 'eval:(na1)*(na2)/(g3)'), var('pd', 'eval:(da1)*(da2)/(g3)')],
    [case('\\dfrac{ {{pn}} }{ {{pd}} }', [
        erreur('\\dfrac{ {{eval:(na1)*(da2)+(na2)*(da1)}} }{ {{eval:(da1)*(da2)}} }', MSG_P3A_1,
               'Proportions additionnées'),
        erreur('\\dfrac{ {{na1}} }{ {{da1}} }', MSG_P3A_2, 'Première proportion seule'),
        erreur('\\dfrac{ {{na2}} }{ {{da2}} }', MSG_P3A_3, 'Seconde proportion seule'),
    ], {'acceptPercent': True})],
    [
        'Prendre ' + mot('s2', MOTS_MIN) + ' d\'une partie qui représente $\\dfrac{ {{na1}} }{ {{da1}} }$ '
        'du tout, c\'est multiplier les deux proportions.',
        '$\\dfrac{ {{na1}} }{ {{da1}} }\\times\\dfrac{ {{na2}} }{ {{da2}} }=\\dfrac{ '
        '{{eval:(na1)*(na2)}} }{ {{eval:(da1)*(da2)}} }{{if:g3>1|=\\dfrac{ {{pn}} }{ {{pd}} }|}}'
        '$, soit $' + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '={{eval:(pn)/(pd);d}}={{eval:100*(pn)/(pd);d}}\\,\\%$.',
    ],
    'Prendre une proportion d\'une partie du tout : quelle opération relie les deux proportions ?',
    ['s1 != s2', 'mod(pd,3) != 0'],
)

CHOIX_P3 = ('```choix\nplusieurs: oui\n'
            '- $\\dfrac{ {{p1}} }{100}\\times {{p2}}\\,\\%$\n'
            '- $\\dfrac{ {{p2}} }{100}\\times {{p1}}\\,\\%$\n'
            '- ${{eval:max(p1,p2)}}\\,\\%-{{eval:min(p1,p2)}}\\,\\%$\n'
            '- ${{p1}}\\,\\%+{{p2}}\\,\\%$\n'
            '- On ne peut pas savoir sans connaître la durée de la journée.\n```')

P3_EXPRESSIONS = variation(
    'Un élève consacre ${{p1}}\\,\\%$ de sa journée à ses devoirs, et il utilise ${{p2}}\\,\\%$ de '
    'ce temps pour préparer un exposé.\n\nQuelles expressions calculent la part de la journée '
    'consacrée à l\'exposé ? Coche toutes les bonnes réponses.\n\n' + CHOIX_P3,
    [var('p1', '20|25|30|40|50'), var('p2', '20|25|40|50|60|75|80')],
    [case('0;1')],
    [
        'Prendre ${{p2}}\\,\\%$ d\'un temps qui représente ${{p1}}\\,\\%$ de la journée, c\'est '
        'multiplier les deux proportions : la part de la journée est '
        '$\\dfrac{ {{p1}} }{100}\\times\\dfrac{ {{p2}} }{100}={{eval:(p1)*(p2)/10000;d}}$.',
        'Les deux premières expressions sont ce produit, dans un ordre ou dans l\'autre, avec un '
        'pourcentage et un nombre décimal : elles **conviennent**.',
        'Une différence ou une somme de pourcentages ne **convient pas** : elle ne dit rien de la '
        'part d\'une partie. Et on n\'a pas besoin de la durée de la journée : les proportions se '
        'multiplient quelle que soit la durée.',
    ],
    'Prendre une proportion d\'une partie du tout : quelle opération relie les deux proportions ?',
    # {p1, p2} = {20, 25} : 25 % − 20 % = 5 % = 20 % × 25 %, la différence serait juste (revue du lot)
    ['p1 != p2', 'p1*p2 != 100*abs(p1-p2)'],
)

V3_E = {'p1': 25, 'p2': 80}
SPECS_P3 = [
    spec('Un quart puis la moitié : 1/8', 0, {'s1': 2, 's2': 0}, 'correct', ['\\frac{1}{8}']),
    spec('Même proportion en décimal', 0, {'s1': 2, 's2': 0}, 'correct', ['0{,}125']),
    spec('Même proportion en pourcentage (acceptPercent)', 0, {'s1': 2, 's2': 0}, 'correct',
         ['12{,}5\\%']),
    spec('Pourcentage d\'une autre valeur : faux', 0, {'s1': 2, 's2': 0}, 'incorrect', ['1{,}25\\%']),
    spec('1/5 en pourcentage', 0, {'s1': 3, 's2': 1}, 'correct', ['20\\%']),
    spec('Trois cinquièmes d\'un tiers : 1/5', 0, {'s1': 3, 's2': 1}, 'correct', ['\\frac{1}{5}']),
    spec('1/5 en décimal', 0, {'s1': 3, 's2': 1}, 'correct', ['0{,}2']),
    spec('Fraction non réduite 2/16 : refusée', 0, {'s1': 2, 's2': 0}, 'bad_form',
         ['\\frac{2}{16}'], None, ['reducedFractions','form']),
    spec('Erreur : 1/4 + 1/2 = 3/4', 0, {'s1': 2, 's2': 0}, 'incorrect', ['\\frac{3}{4}'], MSG_P3A_1),
    spec('Erreur : la première proportion (1/4)', 0, {'s1': 2, 's2': 0}, 'incorrect',
         ['\\frac{1}{4}'], MSG_P3A_2),
    spec('Erreur : la seconde proportion (1/2)', 0, {'s1': 2, 's2': 0}, 'incorrect',
         ['\\frac{1}{2}'], MSG_P3A_3),
    spec('Choix : les deux produits cochés', 1, V3_E, 'correct', ['0;1']),
    spec('Choix : un produit seulement', 1, V3_E, 'unoptimal_form', ['0']),
    spec('Choix : la différence cochée', 1, V3_E, 'incorrect', ['2']),
    spec('Choix : les deux produits et la somme', 1, V3_E, 'incorrect', ['0;1;3']),
    spec('Choix : « on ne peut pas savoir »', 1, V3_E, 'incorrect', ['4']),
]

# =============================================================================================
# 44a3062b — 4-055, quatrième proportionnelle. P4.
# Tableau [x1 x2 / y1 y2] avec y = kk/10 × x ; la case manquante est q = 0 (x1), 1 (x2), 2 (y1), 3 (y2).
# =============================================================================================

MSG_P4_1 = ('Tu as additionné : dans un tableau de proportionnalité, on passe d\'une ligne à l\'autre '
            'en multipliant, pas en ajoutant.')
MSG_P4_2 = ('Tu as utilisé le coefficient à l\'envers : il faut multiplier pour passer de la première '
            'ligne à la seconde, et diviser dans l\'autre sens.')
MSG_P4_3 = ('Produit en croix mal posé : le nombre cherché multiplié par son opposé en diagonale '
            'est égal au produit des deux autres nombres.')


def cellule(q, j, x):
    return '{{if:q==%d|?|{{%s}}}}' % (j, x)


P4_DECIMAL = variation(
    'Ce tableau est un tableau de proportionnalité. Détermine le nombre manquant.\n\n'
    '$\\begin{array}{c|c} ' + cellule('q', 0, 'x1') + ' & ' + cellule('q', 1, 'x2') + ' \\\\ '
    + cellule('q', 2, 'y1') + ' & ' + cellule('q', 3, 'y2') + ' \\end{array}$',
    [var('kk', '2|5|15|25'), var('x1', '20|24|25|30|32|35|40|45|50'),
     var('x2', '20|24|25|30|32|35|40|45|50'), var('y1', 'eval:(x1)*(kk)/10'),
     var('y2', 'eval:(x2)*(kk)/10'), var('q', '0..3'), var('co', 'eval:mod((q),2)'),
     var('bo', 'eval:floor((q)/2)'),
     var('u', 'eval:(x1)*(co)+(x2)*(1-(co))'), var('w', 'eval:(y1)*(co)+(y2)*(1-(co))'),
     var('xh', 'eval:(x1)*(1-(co))+(x2)*(co)'), var('yh', 'eval:(y1)*(1-(co))+(y2)*(co)'),
     var('pp', 'eval:(xh)*(bo)+(yh)*(1-(bo))'), var('mm', 'eval:(yh)*(bo)+(xh)*(1-(bo))')],
    [case('{{mm}}', [
        erreur('{{eval:(pp)+(2*(bo)-1)*((w)-(u))}}', MSG_P4_1, 'Passage additif'),
        erreur('\\dfrac{ {{eval:(pp)*((u)*(bo)+(w)*(1-(bo)))}} }{ {{eval:(w)*(bo)+(u)*(1-(bo))}} }',
               MSG_P4_2, 'Coefficient à l\'envers'),
        erreur('\\dfrac{ {{eval:(u)*(w)}} }{ {{pp}} }', MSG_P4_3, 'Produit en croix inversé'),
    ])],
    [
        'Dans la colonne complète, on passe de ${{u}}$ à ${{w}}$ : le coefficient de proportionnalité '
        'de la première ligne à la seconde est $\\dfrac{ {{w}} }{ {{u}} }={{eval:(kk)/10;d}}$.',
        '{{if:bo==1|Le nombre cherché est dans la seconde ligne : $' + 'PP' + '\\times{{eval:(kk)/10;d}}=|'
        'Le nombre cherché est dans la première ligne : $PP\\div{{eval:(kk)/10;d}}=}}',
    ],
    'Dans la colonne complète, par quel nombre passe-t-on de la première ligne à la seconde ? '
    'Utilise ce coefficient, ou son inverse.',
    ['x1 != x2', 'mod(x1*kk,10) == 0', 'mod(x2*kk,10) == 0'],
)
# l'étape 2 : le nombre de départ s'écrit {{pp}} (partenaire dans la même colonne)
P4_DECIMAL['correction']['steps'][1] = (
    '{{if:bo==1|Le nombre cherché est dans la seconde ligne : on multiplie par le coefficient, '
    '${{pp}}\\times{{eval:(kk)/10;d}}=' + couleur('{{mm}}') + '$.|Le nombre cherché est dans la '
    'première ligne : on divise par le coefficient, ${{pp}}\\div{{eval:(kk)/10;d}}='
    + couleur('{{mm}}') + '$.}}')

# kk = 15 : x1 = 20, y1 = 30 ; x2 = 24, y2 = 36
V4 = {'kk': 15, 'x1': 20, 'x2': 24}
SPECS_P4 = [
    spec('Coefficient 1,5, case y2 : 36', 0, dict(V4, q=3), 'correct', ['36']),
    spec('Même réponse avec un zéro inutile : ½ point', 0, dict(V4, q=3), 'unoptimal_form', ['36{,}0'], None, ['zeros']),
    spec('Même réponse en fraction non réduite : ½ point', 0, dict(V4, q=3), 'unoptimal_form', ['\\frac{72}{2}'], None, ['reducedFractions']),
    spec('Case x1 : 20', 0, dict(V4, q=0), 'correct', ['20']),
    spec('Case x2 : 24', 0, dict(V4, q=1), 'correct', ['24']),
    spec('Case y1 : 30', 0, dict(V4, q=2), 'correct', ['30']),
    spec('Coefficient 0,2 : 25 → 5, 40 → 8, case y2', 0, {'kk': 2, 'x1': 25, 'x2': 40, 'q': 3},
         'correct', ['8']),
    spec('Coefficient 0,5 : case x2 (45 → 22,5 n\'est pas tiré ; 30 → 15, 24 → 12)', 0,
         {'kk': 5, 'x1': 30, 'x2': 24, 'q': 1}, 'correct', ['24']),
    spec('Coefficient 2,5 : 20 → 50, case y1', 0, {'kk': 25, 'x1': 20, 'x2': 24, 'q': 2},
         'correct', ['50']),
    spec('Erreur : passage additif (24 + 10 = 34)', 0, dict(V4, q=3), 'incorrect', ['34'], MSG_P4_1),
    spec('Erreur : coefficient à l\'envers (24 × 20 / 30 = 16)', 0, dict(V4, q=3), 'incorrect',
         ['16'], MSG_P4_2),
    spec('Erreur : produit en croix inversé (20 × 30 / 24 = 25)', 0, dict(V4, q=3), 'incorrect',
         ['25'], MSG_P4_3),
    spec('Erreur : passage additif sur la première ligne (30 − 12 = 18)', 0, dict(V4, q=0),
         'incorrect', ['18'], MSG_P4_1),
    spec('Erreur : la mauvaise réponse 30 pour y2', 0, dict(V4, q=3), 'incorrect', ['30']),
]

ajouter('39b4823d', [P1_COMPLEMENT, P1_REDUCTION, P1_RAPPORT], SPECS_P1)
ajouter('5b3bef9f', [P2_INCONNUE, P2_APPLIQUEE, P2_TROIS], SPECS_P2)
ajouter('11f91d46', [P3_MOTS, P3_EXPRESSIONS], SPECS_P3)
ajouter('44a3062b', [P4_DECIMAL], SPECS_P4)
