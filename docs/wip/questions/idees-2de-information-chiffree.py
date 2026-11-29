"""Lot du chantier idees-2de-information-chiffree (rubrique « Informations chiffrées » de Seconde).

Phase 0 validée par David le 2026-11-29 (toutes les fiches : oui ; journal
docs/archive/wip/idees-2de-information-chiffree/idees-2de-information-chiffree-progress.md) :
- F1 → modèle NEUF « Calculer un taux d'évolution entre deux valeurs » (2de, 2-367, nœud
  Proportionnalité > Évolutions > variations en pourcentage, niveau 13, après « Variation absolue
  d'une grandeur », niveau 12 en prod le 2026-11-29). Taux SIGNÉ (Q1) : une baisse sans signe est
  une erreur prévue.
- F2 → 36abc642 « Composer deux évolutions successives » : v4, le second taux connaissant le
  premier et le taux global.
- F3 → 11f91d46 « Pourcentage d'un pourcentage » : v3 et v4, les mêmes calculs en fractions,
  fraction irréductible exigée (option `reducedFractions: strict` : les variations d'origine ne
  portent que des pourcentages entiers, elles n'en sont pas changées).
- F4 → 5b3bef9f « Effectifs, proportions et pourcentages » : v4, pourcentage arrondi à l'unité ;
  v5, la part de la troisième catégorie.

Les variations s'ajoutent À LA FIN des modèles publiés (les réponses des élèves gardent l'indice
de leur variation). Le script repart du contenu de prod (comptes dans ORIGINE) : le relancer
réécrit l'ajout sans le doubler.

Les grands nombres de l'énoncé sont groupés à la main (`groupe`) : `${{n}}$` ne met pas l'espace.

Usage : python3 docs/wip/questions/idees-2de-information-chiffree.py
"""
import json
import os

RACINE = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'scripts', 'questions')
NEUFS = os.path.join(RACINE, 'idees-2de-information-chiffree-neufs')
PUBLIES = os.path.join(RACINE, 'idees-2de-information-chiffree-publies')

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'36abc642': (3, 14), '11f91d46': (2, 6), '5b3bef9f': (3, 8)}


def couleur(contenu):
    return '\\textcolor{{{color:primary.0}}}{' + contenu + '}'


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    attendu = {'status': status}
    if message is not None:
        attendu['expectedErrorMessage'] = message
    if violations is not None:
        attendu['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(reponse, message, label):
    return {'answer': reponse, 'message': message, 'label': label}


def case(attendue, erreurs, precision=None):
    c = {'expectedAnswer': attendue}
    if precision is not None:
        c['precision'] = {'type': 'decimal', 'digits': precision}
    c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None, forme=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if forme:
        v['requiredForm'] = forme
    v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def groupe(x):
    """Nombre de 5 chiffres (10 000 à 99 999) écrit avec l'espace des milliers."""
    return ('{{eval:floor((' + x + ')/1000)}}\\,{{eval:floor(mod(' + x + ',1000)/100)}}'
            '{{eval:floor(mod(' + x + ',100)/10)}}{{eval:mod(' + x + ',10)}}')


def sel(v, valeurs):
    """Expression qui vaut valeurs[k] quand v == k (pour une variable `eval:`)."""
    return '+'.join(f'({x})*(1-min(abs({v}-{k}),1))' for k, x in enumerate(valeurs))


def frac(n, d):
    return '\\dfrac{ ' + n + ' }{ ' + d + ' }'


def ecrire(chemin, m):
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def ajouter(court, variations, specs, options=None):
    chemin = os.path.join(PUBLIES, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    if options is not None:
        m['options'] = options
    ecrire(chemin, m)


TAUX = 'Taux d\'évolution : $?\\,\\%$'
METHODE = 'Calcule $\\dfrac{V_2-V_1}{V_1}$, puis écris le résultat en pourcentage.'
MSG_ABSOLUE = ('Tu as donné la variation absolue, la différence des deux valeurs : le taux '
               'd\'évolution est cette différence divisée par la valeur de départ.')
MSG_COEF100 = ('Tu as donné l\'arrivée en pourcentage du départ : enlève $100\\,\\%$ pour obtenir '
               'le taux d\'évolution.')
MSG_DECIMAL = 'Tu as trouvé le taux en écriture décimale : écris-le en pourcentage (multiplie par $100$).'
MSG_SIGNE = 'Une baisse donne un taux d\'évolution négatif : n\'oublie pas le signe moins.'
MSG_COEF = ('Tu as donné le coefficient multiplicateur : le taux d\'évolution est ce coefficient '
            'moins $1$, écrit en pourcentage.')
MSG_ARRIVEE = 'Le taux d\'évolution se calcule en divisant par la valeur de départ, pas par celle d\'arrivée.'

# =============================================================================================
# F1 — modèle neuf « Calculer un taux d'évolution entre deux valeurs »
# =============================================================================================

# v1 : hausse d'un prix, V1 = 20k (20 à 400 €), taux de 5 à 60 % : V1 × t / 100 = k × t / 5, entier.
f1v1 = variation(
    'Le prix d\'un article passe de ${{V1}}$ € à ${{V2}}$ €.\n\n'
    'Quel est le taux d\'évolution de ce prix ?\n\n' + TAUX,
    [var('k', '1..20!5'), var('V1', 'eval:20*k'), var('t', '5|10|15|20|25|30|35|40|45|50|55|60'),
     var('V2', 'eval:V1*(100+t)/100')],
    [case('{{t}}', [
        erreur('{{eval:V2-V1}}', MSG_ABSOLUE, 'Variation absolue'),
        erreur('{{eval:100+t}}', MSG_COEF100, 'Arrivée en pourcentage du départ'),
        erreur('{{eval:t/100;d}}', MSG_DECIMAL, 'Taux en écriture décimale'),
    ])],
    ['Le taux d\'évolution est $\\dfrac{V_2-V_1}{V_1}=' + frac('{{V2}}-{{V1}}', '{{V1}}') + '='
     + frac('{{eval:V2-V1}}', '{{V1}}') + '={{eval:t/100;d}}$.',
     '${{eval:t/100;d}}=\\dfrac{ {{t}} }{100}$ : le prix a augmenté de ' + '$' + couleur('+{{t}}\\,\\%') + '$.'],
    METHODE)

# v2 : baisse de l'effectif d'un lycée, V1 = 100h (400 à 1 200), taux de −2 à −20 %.
f1v2 = variation(
    'L\'effectif d\'un lycée passe de ${{V1}}$ élèves à ${{V2}}$ élèves en un an.\n\n'
    'Quel est le taux d\'évolution de cet effectif ?\n\n' + TAUX,
    [var('h', '4..12'), var('V1', 'eval:100*h'), var('t', '2..20'), var('V2', 'eval:h*(100-t)')],
    [case('{{eval:-t}}', [
        erreur('{{t}}', MSG_SIGNE, 'Signe oublié pour une baisse'),
        erreur('{{eval:V2-V1}}', MSG_ABSOLUE, 'Variation absolue'),
        erreur('{{eval:100-t}}', MSG_COEF100, 'Arrivée en pourcentage du départ'),
    ])],
    ['Le taux d\'évolution est $\\dfrac{V_2-V_1}{V_1}=' + frac('{{V2}}-{{V1}}', '{{V1}}') + '='
     + frac('{{eval:V2-V1}}', '{{V1}}') + '={{eval:-t/100;d}}$.',
     '${{eval:-t/100;d}}=\\dfrac{ {{eval:-t}} }{100}$ : l\'effectif a baissé, le taux est négatif, '
     + '$' + couleur('{{eval:-t}}\\,\\%') + '$.'],
    METHODE)

# v3 : population de 11 000 à 89 999 habitants, taux arrondi à 0,1 % (jamais un dixième nul,
# jamais à mi-chemin de deux arrondis).
f1v3 = variation(
    'La population d\'une ville passe de $' + groupe('V1') + '$ habitants à $' + groupe('V2')
    + '$ habitants entre deux recensements.\n\n'
    'Quel est le taux d\'évolution de cette population, arrondi à $0{,}1\\,\\%$ ?\n\n'
    'Taux d\'évolution : $\\approx ?\\,\\%$',
    [var('m', '11..89'), var('r', '0..999'), var('V1', 'eval:1000*m+r'), var('s', '1|-1'),
     var('d', '150..4000'), var('V2', 'eval:V1+s*d'), var('v', 'eval:100*s*d/V1')],
    [case('{{eval:round(10*v)/10;d}}', [
        erreur('{{eval:round(1000*s*d/V2)/10;d}}', MSG_ARRIVEE, 'Division par la valeur d\'arrivée'),
        erreur('{{eval:round(10*abs(v))/10;d}}', MSG_SIGNE, 'Signe oublié pour une baisse'),
        erreur('{{eval:s*d}}', MSG_ABSOLUE, 'Variation absolue'),
    ], precision=1)],
    ['Le taux d\'évolution est $\\dfrac{V_2-V_1}{V_1}=' + frac('{{eval:s*d}}', groupe('V1'))
     + '\\approx{{eval:round(100000*s*d/V1)/100000;d}}$.',
     'En pourcentage, arrondi à $0{,}1\\,\\%$ : $' + couleur('{{eval:round(10*v)/10;d,+}}\\,\\%') + '$.'],
    METHODE + ' Arrondis à la fin seulement.',
    conditions=['abs(10*abs(v)-floor(10*abs(v))-0.5) > 0.05', 'mod(round(10*abs(v)),10) != 0',
                'abs(v) >= 0.5', 'round(1000*s*d/V2) != round(10*v)'])

# v4 : hausse de plus de 100 %, V1 = 20k (20 à 200), taux de 110 à 300 %.
f1v4 = variation(
    'Le nombre d\'inscrits à un club de théâtre passe de ${{V1}}$ à ${{V2}}$ en trois ans.\n\n'
    'Quel est le taux d\'évolution du nombre d\'inscrits ?\n\n' + TAUX,
    [var('k', '1..10!5'), var('V1', 'eval:20*k'), var('t', '110|120|125|150|175|200|250|300'),
     var('V2', 'eval:V1*(100+t)/100')],
    [case('{{t}}', [
        erreur('{{eval:100+t}}', MSG_COEF100, 'Arrivée en pourcentage du départ'),
        erreur('{{eval:1+t/100;d}}', MSG_COEF, 'Coefficient multiplicateur'),
        erreur('{{eval:V2-V1}}', MSG_ABSOLUE, 'Variation absolue'),
    ])],
    ['Le taux d\'évolution est $\\dfrac{V_2-V_1}{V_1}=' + frac('{{V2}}-{{V1}}', '{{V1}}') + '='
     + frac('{{eval:V2-V1}}', '{{V1}}') + '={{eval:t/100;d}}$.',
     '${{eval:t/100;d}}=\\dfrac{ {{t}} }{100}$ : le nombre d\'inscrits a augmenté de $'
     + couleur('+{{t}}\\,\\%') + '$. Un taux peut dépasser $100\\,\\%$ : ici, le nombre d\'inscrits '
     'a plus que doublé.'],
    METHODE)

f1_specs = [
    spec('v1 : 80 → 92 € : +15 %', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'correct', ['15']),
    spec('v1 : signe + écrit', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'correct', ['+15']),
    spec('v1 : variation absolue 12', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'incorrect', ['12'],
         MSG_ABSOLUE),
    spec('v1 : 115', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'incorrect', ['115'], MSG_COEF100),
    spec('v1 : 0,15', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'incorrect', ['0{,}15'], MSG_DECIMAL),
    spec('v1 : division par l\'arrivée (13)', 0, {'k': 4, 'V1': 80, 't': 15, 'V2': 92}, 'incorrect',
         ['13']),
    spec('v2 : 800 → 704 : −12 %', 1, {'h': 8, 'V1': 800, 't': 12, 'V2': 704}, 'correct', ['-12']),
    spec('v2 : signe oublié', 1, {'h': 8, 'V1': 800, 't': 12, 'V2': 704}, 'incorrect', ['12'], MSG_SIGNE),
    spec('v2 : variation absolue −96', 1, {'h': 8, 'V1': 800, 't': 12, 'V2': 704}, 'incorrect', ['-96'],
         MSG_ABSOLUE),
    spec('v2 : 88', 1, {'h': 8, 'V1': 800, 't': 12, 'V2': 704}, 'incorrect', ['88'], MSG_COEF100),
    # 45 230 → 47 100 : +4,134… % ≈ +4,1 % ; par l'arrivée : 3,97… ≈ 4,0 %
    spec('v3 : 45 230 → 47 100 : ≈ 4,1 %', 2,
         {'m': 45, 'r': 230, 'V1': 45230, 's': 1, 'd': 1870, 'V2': 47100, 'v': '4.134424054'},
         'correct', ['4{,}1']),
    spec('v3 : signe + écrit', 2,
         {'m': 45, 'r': 230, 'V1': 45230, 's': 1, 'd': 1870, 'V2': 47100, 'v': '4.134424054'},
         'correct', ['+4{,}1']),
    spec('v3 : division par l\'arrivée', 2,
         {'m': 45, 'r': 230, 'V1': 45230, 's': 1, 'd': 1870, 'V2': 47100, 'v': '4.134424054'},
         'incorrect', ['4'], MSG_ARRIVEE),
    spec('v3 : variation absolue', 2,
         {'m': 45, 'r': 230, 'V1': 45230, 's': 1, 'd': 1870, 'V2': 47100, 'v': '4.134424054'},
         'incorrect', ['1870'], MSG_ABSOLUE),
    spec('v3 : arrondi non fait', 2,
         {'m': 45, 'r': 230, 'V1': 45230, 's': 1, 'd': 1870, 'V2': 47100, 'v': '4.134424054'},
         'bad_form', ['4{,}13'], violations=['rounding']),
    # 62 500 → 60 000 : −4 % exactement exclu par les conditions ; 62 500 → 59 800 : −4,32 % ≈ −4,3 %
    spec('v3 : baisse 62 500 → 59 800 : ≈ −4,3 %', 2,
         {'m': 62, 'r': 500, 'V1': 62500, 's': -1, 'd': 2700, 'V2': 59800, 'v': '-4.32'},
         'correct', ['-4{,}3']),
    spec('v3 : baisse, signe oublié', 2,
         {'m': 62, 'r': 500, 'V1': 62500, 's': -1, 'd': 2700, 'V2': 59800, 'v': '-4.32'},
         'incorrect', ['4{,}3'], MSG_SIGNE),
    spec('v4 : 40 → 100 : +150 %', 3, {'k': 2, 'V1': 40, 't': 150, 'V2': 100}, 'correct', ['150']),
    spec('v4 : 250', 3, {'k': 2, 'V1': 40, 't': 150, 'V2': 100}, 'incorrect', ['250'], MSG_COEF100),
    spec('v4 : 2,5', 3, {'k': 2, 'V1': 40, 't': 150, 'V2': 100}, 'incorrect', ['2{,}5'], MSG_COEF),
    spec('v4 : 60', 3, {'k': 2, 'V1': 40, 't': 150, 'V2': 100}, 'incorrect', ['60'], MSG_ABSOLUE),
]

f1 = {
    'rangement': {'noeud': 'Proportionnalité > Évolutions > variations en pourcentage', 'point': '2-367'},
    'title': 'Calculer un taux d\'évolution entre deux valeurs',
    'description': ('Taux d\'évolution (V2 − V1) ÷ V1 en pourcentage, signé : hausse d\'un prix, baisse '
                    'd\'un effectif, population (arrondi à 0,1 %), hausse de plus de 100 % ; pièges : '
                    'variation absolue, division par l\'arrivée, signe oublié, coefficient × 100'),
    'grades': ['2'],
    'level': 13,
    'delay': 60,
    'status': 'draft',
    'options': {'constraints': {'signs': 'off'}},
    'variations': [f1v1, f1v2, f1v3, f1v4],
    'testSpecs': f1_specs,
}

# =============================================================================================
# F2 — 36abc642 « Composer deux évolutions successives » : v4 (indice 3)
# =============================================================================================

MSG_SOUSTRAIT = ('Les taux ne se soustraient pas : écris les coefficients multiplicateurs, celui de la '
                 'seconde évolution est le coefficient global divisé par celui de la première.')
MSG_COEF2 = ('Tu as donné le coefficient multiplicateur de la seconde évolution : le taux est ce '
             'coefficient moins $1$, écrit en pourcentage.')

f2v4 = variation(
    'Un prix augmente de ${{a}}\\,\\%$, puis subit une seconde évolution. Au total, il a '
    '{{if:g>0|augmenté|diminué}} de ${{eval:abs(g)}}\\,\\%$.\n\n'
    'Quel est le taux d\'évolution de la seconde évolution ?\n\n'
    'Taux de la seconde évolution : $?\\,\\%$',
    [var('a', '10|20|25|50'),
     var('b', '-50|-45|-40|-35|-30|-25|-20|-15|-10|-5|5|10|15|20|25|30|35|40|45|50'),
     var('g', 'eval:(100+a)*(100+b)/100-100')],
    [case('{{b}}', [
        erreur('{{eval:g-a}}', MSG_SOUSTRAIT, 'Taux soustraits'),
        erreur('{{eval:1+b/100;d}}', MSG_COEF2, 'Coefficient multiplicateur'),
        erreur('{{eval:abs(b)}}', MSG_SIGNE, 'Signe oublié pour une baisse'),
    ])],
    ['Le coefficient multiplicateur de la hausse est $1+\\dfrac{ {{a}} }{100}={{eval:1+a/100;d}}$, '
     'le coefficient global est $1{{if:g>0|+|-}}\\dfrac{ {{eval:abs(g)}} }{100}={{eval:1+g/100;d}}$.',
     'Le coefficient $c$ de la seconde évolution vérifie ${{eval:1+a/100;d}}\\times c={{eval:1+g/100;d}}$, '
     'donc $c=\\dfrac{ {{eval:1+g/100;d}} }{ {{eval:1+a/100;d}} }={{eval:1+b/100;d}}$.',
     '${{eval:1+b/100;d}}-1={{eval:b/100;d}}$ : le taux de la seconde évolution est $'
     + couleur('{{eval:b;+}}\\,\\%') + '$ (et non ${{eval:g-a;+}}\\,\\%$ : les taux ne se soustraient pas).'],
    'Écris les coefficients multiplicateurs : celui de la hausse, multiplié par celui de la seconde '
    'évolution, donne le coefficient global.',
    conditions=['mod((100+a)*(100+b),100) == 0', '(100+a)*(100+b) != 10000'])

f2_specs = [
    spec('v4 : +20 % puis ? = +8 % : −10 %', 3, {'a': 20, 'b': -10, 'g': 8}, 'correct', ['-10']),
    spec('v4 : soustraction 8 − 20', 3, {'a': 20, 'b': -10, 'g': 8}, 'incorrect', ['-12'], MSG_SOUSTRAIT),
    spec('v4 : coefficient 0,9', 3, {'a': 20, 'b': -10, 'g': 8}, 'incorrect', ['0{,}9'], MSG_COEF2),
    spec('v4 : signe oublié', 3, {'a': 20, 'b': -10, 'g': 8}, 'incorrect', ['10'], MSG_SIGNE),
    spec('v4 : +50 % puis ? = +80 % : +20 %', 3, {'a': 50, 'b': 20, 'g': 80}, 'correct', ['+20']),
    spec('v4 : +25 % puis ? = −25 % : −40 %', 3, {'a': 25, 'b': -40, 'g': -25}, 'correct', ['-40']),
    spec('v4 : +25 % puis ? = −25 % : soustraction', 3, {'a': 25, 'b': -40, 'g': -25}, 'incorrect',
         ['-50'], MSG_SOUSTRAIT),
]

# =============================================================================================
# F3 — 11f91d46 « Pourcentage d'un pourcentage » : v3 et v4 (indices 2 et 3), en fractions
# =============================================================================================

P1 = [(1, 2), (1, 3), (1, 4), (2, 5), (3, 4), (3, 10), (2, 3)]
P2 = [(1, 3), (2, 3), (1, 5), (3, 5), (1, 4), (3, 4), (1, 2), (2, 5)]
FRACTIONS = [
    var('g', '0|1'),
    var('ix', '0..' + str(len(P1) - 1)),
    var('jx', '0..' + str(len(P2) - 1)),
    var('a', 'eval:' + sel('ix', [n for n, _ in P1])),
    var('b', 'eval:' + sel('ix', [d for _, d in P1])),
    var('c', 'eval:' + sel('jx', [n for n, _ in P2])),
    var('h', 'eval:' + sel('jx', [d for _, d in P2])),
    var('pg', 'eval:gcd(a*c,b*h)'),
    var('pn', 'eval:a*c/pg'),
    var('pd', 'eval:b*h/pg'),
]
TOUT = '{{if:g==0|élèves du lycée|salariés de l\'entreprise}}'
PARTIE = '{{if:g==0|sont en seconde|sont des cadres}}'
SOUS = '{{if:g==0|sont demi-pensionnaires|travaillent à temps partiel}}'
LES_DEUX = '{{if:g==0|élèves de seconde demi-pensionnaires|cadres à temps partiel}}'
IRRED = 'Réponds par une fraction irréductible.'

MSG_SOMME = ('Prendre une proportion d\'une partie, c\'est multiplier les deux proportions, pas les '
             'additionner.')
MSG_DIVISE = 'Prendre une proportion d\'une partie, c\'est multiplier les deux proportions, pas les diviser.'
MSG_DENOMS = 'Pour multiplier deux fractions, on multiplie les numérateurs entre eux et les dénominateurs entre eux.'

f3v3 = variation(
    'Les $' + frac('{{a}}', '{{b}}') + '$ des ' + TOUT + ' ' + PARTIE + ' ; parmi eux, les $'
    + frac('{{c}}', '{{h}}') + '$ ' + SOUS + '.\n\n'
    'Quelle proportion des ' + TOUT + ' sont des ' + LES_DEUX + ' ? ' + IRRED + '\n\n'
    'Proportion : $?$',
    FRACTIONS,
    [case(frac('{{pn}}', '{{pd}}'), [
        erreur(frac('{{eval:a*h+b*c}}', '{{eval:b*h}}'), MSG_SOMME, 'Proportions additionnées'),
        erreur(frac('{{eval:a*h}}', '{{eval:b*c}}'), MSG_DIVISE, 'Proportions divisées'),
        erreur(frac('{{eval:a*c}}', '{{eval:b+h}}'), MSG_DENOMS, 'Dénominateurs additionnés'),
    ])],
    ['Prendre $' + frac('{{c}}', '{{h}}') + '$ d\'une partie qui représente $' + frac('{{a}}', '{{b}}')
     + '$ du tout, c\'est prendre $' + frac('{{a}}', '{{b}}') + '\\times' + frac('{{c}}', '{{h}}')
     + '$ du tout : les proportions se **multiplient**.',
     '$' + frac('{{a}}', '{{b}}') + '\\times' + frac('{{c}}', '{{h}}') + '='
     + frac('{{eval:a*c}}', '{{eval:b*h}}') + '{{if:pg>1|=' + frac('{{pn}}', '{{pd}}') + '|}}$, soit $'
     + couleur(frac('{{pn}}', '{{pd}}')) + '$ des ' + TOUT + '.'],
    'Prendre une proportion d\'une partie qui est elle-même une proportion du tout : les deux '
    'proportions se multiplient.',
    forme='fraction')

MSG_REMULT = ('La proportion du tout est le produit des deux proportions : pour retrouver la seconde, '
              'divise la proportion du tout par la première.')
MSG_INVERSEE = 'Divise la proportion du tout par la première proportion, et pas l\'inverse.'
MSG_DIFF = ('Les proportions ne se soustraient pas : la proportion du tout est le produit des deux '
            'proportions.')

f3v4 = variation(
    'Les $' + frac('{{a}}', '{{b}}') + '$ des ' + TOUT + ' ' + PARTIE + '. Les ' + LES_DEUX
    + ' représentent les $' + frac('{{pn}}', '{{pd}}') + '$ des ' + TOUT + '.\n\n'
    'Quelle proportion {{if:g==0|des élèves de seconde|des cadres}} ' + SOUS + ' ? ' + IRRED + '\n\n'
    'Proportion : $?$',
    FRACTIONS,
    [case(frac('{{c}}', '{{h}}'), [
        erreur(frac('{{eval:a*pn}}', '{{eval:b*pd}}'), MSG_REMULT, 'Proportions multipliées'),
        erreur(frac('{{eval:a*pd}}', '{{eval:b*pn}}'), MSG_INVERSEE, 'Division inversée'),
        erreur(frac('{{eval:a*pd-b*pn}}', '{{eval:b*pd}}'), MSG_DIFF, 'Proportions soustraites'),
    ])],
    ['La proportion du tout est le produit des deux proportions : $' + frac('{{a}}', '{{b}}')
     + '\\times p=' + frac('{{pn}}', '{{pd}}') + '$.',
     '$p=' + frac('{{pn}}', '{{pd}}') + '\\div' + frac('{{a}}', '{{b}}') + '='
     + frac('{{pn}}', '{{pd}}') + '\\times' + frac('{{b}}', '{{a}}') + '='
     + couleur(frac('{{c}}', '{{h}}')) + '$.'],
    'La proportion du tout est le produit des deux proportions : cherche le nombre qui, multiplié par '
    '$' + frac('{{a}}', '{{b}}') + '$, donne $' + frac('{{pn}}', '{{pd}}') + '$.',
    forme='fraction')

# 2/5 × 3/4 = 6/20 = 3/10 : i = 3, j = 5
V_F3 = {'g': 0, 'ix': 3, 'jx': 5, 'a': 2, 'b': 5, 'c': 3, 'h': 4, 'pg': 2, 'pn': 3, 'pd': 10}
# 1/3 × 3/5 = 3/15 = 1/5 : i = 1, j = 3
V_F3B = {'g': 1, 'ix': 1, 'jx': 3, 'a': 1, 'b': 3, 'c': 3, 'h': 5, 'pg': 3, 'pn': 1, 'pd': 5}
f3_specs = [
    spec('v3 : 2/5 × 3/4 = 3/10', 2, V_F3, 'correct', ['\\frac{3}{10}']),
    spec('v3 : 3/10 en écriture décimale 0,3', 2, V_F3, 'bad_form', ['0{,}3'], violations=['form']),
    spec('v3 : produit non simplifié 6/20', 2, V_F3, 'bad_form', ['\\frac{6}{20}'],
         violations=['reducedFractions']),
    spec('v3 : somme 23/20', 2, V_F3, 'incorrect', ['\\frac{23}{20}'], MSG_SOMME),
    spec('v3 : division 8/15', 2, V_F3, 'incorrect', ['\\frac{8}{15}'], MSG_DIVISE),
    spec('v3 : dénominateurs additionnés 6/9', 2, V_F3, 'incorrect', ['\\frac{6}{9}'], MSG_DENOMS),
    spec('v3 : dénominateurs additionnés, simplifié 2/3', 2, V_F3, 'incorrect', ['\\frac{2}{3}'], MSG_DENOMS),
    spec('v3 : 1/3 × 3/5 = 1/5', 2, V_F3B, 'correct', ['\\frac{1}{5}']),
    spec('v4 : 3/10 ÷ 2/5 = 3/4', 3, V_F3, 'correct', ['\\frac{3}{4}']),
    spec('v4 : non simplifié 15/20', 3, V_F3, 'bad_form', ['\\frac{15}{20}'],
         violations=['reducedFractions']),
    spec('v4 : division inversée 4/3', 3, V_F3, 'incorrect', ['\\frac{4}{3}'],
         MSG_INVERSEE),
    spec('v4 : différence 2/5 − 3/10 = 1/10', 3, V_F3, 'incorrect', ['\\frac{1}{10}'], MSG_DIFF),
    spec('v4 : produit 2/5 × 3/10 = 3/25', 3, V_F3, 'incorrect', ['\\frac{3}{25}'], MSG_REMULT),
    spec('v4 : 1/5 ÷ 1/3 = 3/5', 3, V_F3B, 'correct', ['\\frac{3}{5}']),
]

# =============================================================================================
# F4 — 5b3bef9f « Effectifs, proportions et pourcentages » : v4 et v5 (indices 3 et 4)
# =============================================================================================

MSG_TRONQUE = 'Pour arrondir à l\'unité, regarde le chiffre des dixièmes : à partir de $5$, on arrondit au-dessus.'
MSG_RESTE = 'Tu as calculé le pourcentage des spectateurs de $20$ ans ou plus : relis la question.'
MSG_INVERSE = 'Divise l\'effectif de la partie par l\'effectif total, et pas l\'inverse.'

f4v4 = variation(
    'Parmi les ${{N}}$ spectateurs d\'un match, ${{k}}$ ont moins de $20$ ans.\n\n'
    'Quel pourcentage des spectateurs ont moins de $20$ ans ? Arrondis à l\'unité.\n\n'
    '$\\approx ?\\,\\%$',
    [var('N', '400..3000'), var('k', '30..2900'), var('q', 'eval:100*k/N')],
    [case('{{eval:round(q)}}', [
        erreur('{{eval:floor(q)}}', MSG_TRONQUE, 'Valeur tronquée'),
        erreur('{{eval:100-round(q)}}', MSG_RESTE, 'Pourcentage des autres spectateurs'),
        erreur('{{eval:round(100*N/k)}}', MSG_INVERSE, 'Division inversée'),
    ], precision=0)],
    ['La proportion est $\\dfrac{\\text{effectif de la partie}}{\\text{effectif total}}='
     + frac('{{k}}', '{{N}}') + '\\approx{{eval:round(10000*k/N)/10000;d}}$.',
     'En pourcentage : $\\approx{{eval:round(10000*k/N)/100;d}}\\,\\%$, soit $' + couleur('{{eval:round(q)}}\\,\\%')
     + '$ arrondi à l\'unité.'],
    'Divise l\'effectif de la partie par l\'effectif total, écris le résultat en pourcentage, puis '
    'arrondis à l\'unité.',
    conditions=['k < N', 'q > 3', 'q < 97', 'abs(q-floor(q)-0.5) > 0.05', 'mod(100*k,N) != 0'])

FRAC_CAT = [(1, 2, 50), (3, 5, 60), (3, 4, 75), (4, 5, 80)]
MSG_OUBLI2 = ('Tu as enlevé les cadres seulement : les techniciens font aussi partie des salariés '
              'qui ne sont pas ouvriers.')
MSG_OUBLI1 = 'Tu as enlevé les techniciens seulement : enlève aussi la part des cadres.'
MSG_EFFECTIF = 'Tu as donné le nombre d\'ouvriers : la question demande leur pourcentage.'

f4v5 = variation(
    'Une entreprise compte ${{N}}$ salariés, répartis en trois catégories : ${{n1}}$ sont des cadres, '
    'les $' + frac('{{fa}}', '{{fb}}') + '$ des salariés sont des techniciens, et les autres sont des '
    'ouvriers.\n\n'
    'Quel pourcentage des salariés sont des ouvriers ?\n\n'
    '$?\\,\\%$',
    [var('m', '6..50'), var('N', 'eval:20*m'), var('ix', '0..3'),
     var('fa', 'eval:' + sel('ix', [a for a, _, _ in FRAC_CAT])),
     var('fb', 'eval:' + sel('ix', [b for _, b, _ in FRAC_CAT])),
     var('pf', 'eval:' + sel('ix', [p for _, _, p in FRAC_CAT])),
     var('p1', '5|10|15|20|25|30|35|40|45'), var('n1', 'eval:m*p1/5'),
     var('p3', 'eval:100-pf-p1')],
    [case('{{p3}}', [
        erreur('{{eval:100-p1}}', MSG_OUBLI2, 'Techniciens oubliés'),
        erreur('{{eval:100-pf}}', MSG_OUBLI1, 'Cadres oubliés'),
        erreur('{{eval:N*p3/100}}', MSG_EFFECTIF, 'Effectif au lieu du pourcentage'),
    ])],
    ['Les cadres représentent $' + frac('{{n1}}', '{{N}}') + '={{eval:p1/100;d}}$, soit ${{p1}}\\,\\%$ '
     'des salariés ; les techniciens $' + frac('{{fa}}', '{{fb}}') + '={{eval:pf/100;d}}$, soit '
     '${{pf}}\\,\\%$.',
     'Les trois catégories font $100\\,\\%$ : les ouvriers représentent $100-{{p1}}-{{pf}}='
     + couleur('{{p3}}\\,\\%') + '$ des salariés.'],
    'Écris d\'abord la part des cadres et celle des techniciens en pourcentage ; ensemble, les trois '
    'catégories font $100\\,\\%$.',
    conditions=['p3 >= 5'])

V_F4 = {'N': 1350, 'k': 367, 'q': '27.18518519'}
V_F4B = {'N': 800, 'k': 213, 'q': '26.625'}
V_F5 = {'m': 30, 'N': 600, 'ix': 1, 'fa': 3, 'fb': 5, 'pf': 60, 'p1': 15, 'n1': 90, 'p3': 25}
f4_specs = [
    spec('v4 : 367 sur 1 350 ≈ 27 %', 3, V_F4, 'correct', ['27']),
    spec('v4 : les autres, 73', 3, V_F4, 'incorrect', ['73'], MSG_RESTE),
    spec('v4 : division inversée', 3, V_F4, 'incorrect', ['368'], MSG_INVERSE),
    spec('v4 : 213 sur 800 ≈ 27 % (26,625)', 3, V_F4B, 'correct', ['27']),
    spec('v4 : 26 tronqué', 3, V_F4B, 'incorrect', ['26'], MSG_TRONQUE),
    spec('v4 : arrondi non fait 26,6', 3, V_F4B, 'bad_form', ['26{,}6'], violations=['rounding']),
    spec('v5 : 90 cadres sur 600, 3/5 techniciens : 25 %', 4, V_F5, 'correct', ['25']),
    spec('v5 : techniciens oubliés 85', 4, V_F5, 'incorrect', ['85'], MSG_OUBLI2),
    spec('v5 : cadres oubliés 40', 4, V_F5, 'incorrect', ['40'], MSG_OUBLI1),
    spec('v5 : effectif 150', 4, V_F5, 'incorrect', ['150'], MSG_EFFECTIF),
]

if __name__ == '__main__':
    os.makedirs(NEUFS, exist_ok=True)
    chemin = os.path.join(NEUFS, 'n1-taux-evolution-deux-valeurs.json')
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as fl:
            ancien = json.load(fl)
        if 'id' in ancien:
            f1 = {'id': ancien['id'], **f1}
    ecrire(chemin, f1)
    ajouter('36abc642', [f2v4], f2_specs)
    ajouter('11f91d46', [f3v3, f3v4], f3_specs, options={'constraints': {'reducedFractions': 'strict'}})
    ajouter('5b3bef9f', [f4v4, f4v5], f4_specs)
    print('écrit :', chemin, '+ 3 modèles publiés')
