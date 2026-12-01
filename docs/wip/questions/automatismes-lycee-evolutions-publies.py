"""Ajoute les variations validées à 6 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-evolutions-publies/ (chantier automatismes-lycee-evolutions :
fiches P1 à P6).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-evolutions/automatismes-lycee-evolutions-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Aucun des modèles n'a de variable `shared` (seul 7a763528
  porte `shared.blankDefaults.acceptDecimal`, qu'on ne touche pas).
- Chaque variation a trois erreurs prévues par case ; leur message n'a pas de variable ; le script
  énumère TOUS les tirages (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux
  erreurs qui se confondent.
- P1 (ccb51039 v8) : t = 200, 250, 300, 350, 400 ; erreurs 3 pour + 300 % (le 1 oublié), 1,3
  (virgule déplacée : 1 + t/1000) et 0,3 (t/1000).
- P2 (c4372fd8 v3) : voiture de 10 000 à 20 000 € (multiples de 500), t de 1 à 5 %, hausse ou baisse
  tirée. Erreurs : t € ajoutés ou retirés, 1 % pris pour 10 %, mauvais sens.
- P3 (1c443c35 v3) : quatre situations (visiteurs, licenciés, électricité en kWh, habitants), t de
  20, 25 ou 50 %, valeur avant X = 20 m, × 10 pour le musée et l'électricité (600 à 8 000), × 1 pour le club et le village (valeurs vraisemblables). ÉCART À LA FICHE : « t % retirés de la valeur finale »
  est la même opération que « l'évolution contraire appliquée » (R × (1 − t/100)) ; la troisième
  erreur est donc « t retiré (ou ajouté) comme un nombre » (R ∓ t). Conditions : X != 100 (pour X = 100,
  R ∓ t tomberait sur la bonne réponse) et R != 100 (R ∓ t et l'évolution contraire se confondraient).
- P4 (60fbf773 v5 et v6) : signe exigé pour une baisse, comme les v2 et v3 existantes (le modèle a
  `signs: off`, la valeur signée fait la différence : « 50 » pour une baisse est faux).
  (v5) « doublé, triplé, quadruplé, divisé par 2, 4, 5, 10 ». ÉCART À LA FICHE : l'erreur
  « divisé par 4 = − 25 % » vaut la BONNE réponse pour « divisé par 2 » (− 50 %) ; elle devient
  donc, partout, la valeur finale en pourcentage du départ, sans signe (50, 25, 20, 10), toujours fausse.
  Les deux autres erreurs sont celles du modèle (coefficient multiplicateur ; taux décimal).
  (v6) coefficient k/100, k de 5 à 300 (sans 100) ; erreurs : coefficient pris pour le taux
  (0,85 → − 85 %), taux en écriture décimale, signe contraire. Pas de k = 50 (− 50 % serait aussi
  « − k »).
- P5 (36abc642 v5) : « diminue de a % puis encore de b % », a et b comme les v1 à v3 (5 à 50,
  `mod(a*b,10) != 5`). Deux cases comme les v1 à v3 : coefficient, puis taux global écrit avec son
  signe ; la consigne porte `$?\\,\\%$` (comme 60fbf773) : l'élève ne tape pas le `%`. Erreurs du coefficient : 1 − (a+b)/100, somme des coefficients, taux décimal ;
  erreurs du taux : − (a+b) %, moyenne des taux, coefficient donné pour le taux (sans `%`).
- P6 (7a763528 v3) : coefficients 1,05 à 1,95 et 0,15 à 0,95, inverse jamais décimal ; fraction
  irréductible 20/23… exigée par `requiredForm` (motif sur la fraction réduite) ; erreurs : coefficient
  non inversé, inverse du taux, évolution contraire.
- Une erreur prévue qui tombe sur la bonne réponse d'un tirage est ignorée par le jeu ; ici aucune
  ne le fait.

Usage : python3 docs/wip/questions/automatismes-lycee-evolutions-publies.py scripts/questions/automatismes-lycee-evolutions-publies
"""
import itertools
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'ccb51039': (7, 72), 'c4372fd8': (2, 10), '1c443c35': (2, 10),
           '60fbf773': (4, 21), '36abc642': (4, 21), '7a763528': (2, 8)}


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


def couleur(contenu):
    return P0 + '{' + contenu + '}'


def choisir(nom, valeurs):
    """Expression `eval:` qui vaut valeurs[nom] (nom = 0, 1, 2…) : somme d'indicatrices"""
    return 'eval:' + '+'.join('(%s)*(1-min(abs(%s-%d),1))' % (v, nom, j) for j, v in enumerate(valeurs))


# ---------------------------------------------------------------------------------------------
# Vérification : énumère tous les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


def _pool(expression):
    """Valeurs d'une variable tirée au hasard : `a|b|c` ou `a..b` (None si c'est un `eval:`)"""
    if expression.startswith('eval:'):
        return None
    if '..' in expression:
        a, b = expression.split('..')
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in expression.split('|')]


ENV_FONCTIONS = {'floor': math.floor, 'abs': abs, 'min': min, 'max': max, 'gcd': math.gcd,
                 'mod': _mod, 'round': round}


def _evaluer(expression, valeurs):
    expression = expression.split(';')[0]
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


def _nombre(modele, valeurs):
    """Valeur numérique d'une réponse écrite avec des `{{…}}` (fractions `\\dfrac`, `%`)."""
    def remplacer(m):
        contenu = m.group(1).strip()
        if contenu.startswith('eval:'):
            return '(%r)' % _evaluer(contenu[5:], valeurs)
        return '(%r)' % valeurs[contenu]
    texte = re.sub(r'\{\{(.*?)\}\}', remplacer, modele)
    texte = texte.replace('\\%', '').replace('%', '').replace('{,}', '.')
    texte = re.sub(r'\\dfrac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    return float(eval(texte, {'__builtins__': {}}, {}))


def verifier(nom, v, entiere=False):
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    total = 0
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if not all(_evaluer(c, valeurs) for c in v['conditions']):
            continue
        total += 1
        for i, b in enumerate(v['blanks']):
            bonne = _nombre(b['expectedAnswer'], valeurs)
            if entiere and abs(bonne - round(bonne)) > 1e-9:
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for e in b.get('expectedErrors', []):
                val = _nombre(e['answer'], valeurs)
                if abs(val - bonne) < 1e-9:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {e["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if any(abs(val - w) < 1e-9 for w in vus):
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


def ajouter(court, variations, specs, entieres=()):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j + 1}', v, entiere=j in entieres)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


# =============================================================================================
# ccb51039 — 4-057, 3-036, augmentation et coefficient. P1.
# =============================================================================================

MSG_P1_1 = ('Multiplier par ce nombre ne donne que la part ajoutée, pas la quantité augmentée : '
            'il faut encore ajouter $1$.')
MSG_P1_2 = ('Tu as placé la virgule au mauvais endroit : un pourcentage se divise par $100$, '
            'on ne l\'écrit pas derrière la virgule.')
MSG_P1_3 = ('Tu as oublié le $1$ et mal placé la virgule : divise le pourcentage par $100$, '
            'puis ajoute $1$.')

P1_GRANDE_HAUSSE = variation(
    'Augmenter une quantité de ${{t}}~\\%$, c\'est la multiplier par :\n\n$$?$$',
    [var('t', '200|250|300|350|400')],
    [case('{{eval:1+t/100;d}}', [
        erreur('{{eval:t/100;d}}', MSG_P1_1, 'Le 1 oublié'),
        erreur('{{eval:1+t/1000;d}}', MSG_P1_2, 'Virgule déplacée'),
        erreur('{{eval:t/1000;d}}', MSG_P1_3, 'Le 1 oublié et virgule déplacée'),
    ])],
    [
        '**Coefficient multiplicateur.** Augmenter de $t~\\%$, c\'est multiplier par '
        '$1 + \\dfrac{t}{100}$.',
        '$$1 + \\frac{ {{t}} }{100} = 1 + {{eval:t/100;d}} = ' + couleur('{{eval:1+t/100;d}}') + '$$',
        'Une hausse de plus de $100~\\%$ ajoute plus que la quantité de départ : le coefficient '
        'dépasse $2$.',
    ],
    'Écris d\'abord $\\dfrac{t}{100}$ sous forme décimale ; la quantité de départ, elle, reste là.',
)

SPECS_P1 = [
    spec('+ 300 % → × 4', 0, {'t': 300}, 'correct', ['4']),
    spec('+ 300 % → × 4 saisi 4,0 : ½ point', 0, {'t': 300}, 'unoptimal_form', ['4{,}0'], None, ['zeros']),
    spec('+ 250 % → × 3,5 (virgule)', 0, {'t': 250}, 'correct', ['3{,}5']),
    spec('+ 250 % → × 3,5 (point)', 0, {'t': 250}, 'correct', ['3.5']),
    spec('+ 250 % → × 3,5 : fraction refusée dans une case décimale', 0, {'t': 250}, 'bad_form',
         ['\\frac{7}{2}']),
    spec('+ 400 % → × 5', 0, {'t': 400}, 'correct', ['5']),
    spec('Erreur : + 300 % → 3 (le 1 oublié)', 0, {'t': 300}, 'incorrect', ['3'], MSG_P1_1),
    spec('Erreur : + 250 % → 2,5 (le 1 oublié)', 0, {'t': 250}, 'incorrect', ['2{,}5'], MSG_P1_1),
    spec('Erreur : + 300 % → 1,3 (virgule déplacée)', 0, {'t': 300}, 'incorrect', ['1{,}3'], MSG_P1_2),
    spec('Erreur : + 350 % → 1,35 (virgule déplacée)', 0, {'t': 350}, 'incorrect', ['1{,}35'], MSG_P1_2),
    spec('Erreur : + 300 % → 0,3', 0, {'t': 300}, 'incorrect', ['0{,}3'], MSG_P1_3),
    spec('Erreur : + 300 % → 301 (pourcentage non converti)', 0, {'t': 300}, 'incorrect', ['301']),
    spec('Erreur : + 300 % → 300', 0, {'t': 300}, 'incorrect', ['300']),
]

# =============================================================================================
# c4372fd8 — 2-377, appliquer une évolution. P2.
# =============================================================================================

MSG_P2_1 = ('Tu as appliqué le taux comme un nombre d\'euros : un pourcentage se calcule sur le '
            'prix, il ne s\'ajoute pas tel quel.')
MSG_P2_2 = ('Tu as pris $1\\,\\%$ pour $10\\,\\%$ : $1\\,\\%$ d\'un prix, c\'est ce prix divisé par '
            '$100$.')
MSG_P2_3 = 'Tu as appliqué l\'évolution dans le mauvais sens : relis s\'il s\'agit d\'une hausse ou d\'une baisse.'

P2_VOITURE = variation(
    'Une voiture coûte ${{eval:floor(V/1000)}}\\,{{if:mod(V,1000)==0|000|500}}$ €. Son prix '
    '{{if:s==0|augmente|baisse}} de ${{t}}\\,\\%$.\n\nQuel est le nouveau prix de la voiture ?\n\n'
    'Le nouveau prix est $?$ €.',
    [var('s', '0..1'), var('m', '20..40'), var('V', 'eval:500*(m)'), var('t', '1..5'),
     var('sg', 'eval:1-2*(s)'), var('R', 'eval:(V)*(100+(sg)*(t))/100')],
    [case('{{R}}', [
        erreur('{{eval:(V)+(sg)*(t)}}', MSG_P2_1, 'Taux ajouté comme des euros'),
        erreur('{{eval:(V)*(10+(sg)*(t))/10;d}}', MSG_P2_2, '1 % pris pour 10 %'),
        erreur('{{eval:(V)*(100-(sg)*(t))/100;d}}', MSG_P2_3, 'Mauvais sens'),
    ])],
    [
        '$1\\,\\%$ de ${{V}}$ font ${{V}}\\div100={{eval:(V)/100;d}}$, donc ${{t}}\\,\\%$ font '
        '${{eval:(V)*(t)/100;d}}$ €.',
        'Le coefficient multiplicateur associé à {{if:s==0|une hausse|une baisse}} de ${{t}}\\,\\%$ est '
        '$1{{if:s==0|+|-}}\\dfrac{ {{t}} }{100}={{eval:(100+(sg)*(t))/100;d}}$.',
        'Le nouveau prix est ${{V}}\\times{{eval:(100+(sg)*(t))/100;d}}=' + couleur('{{R}}') + '$ €.',
    ],
    'Calcule d\'abord ce que représente $1\\,\\%$ du prix, puis le montant de l\'évolution.',
)

SPECS_P2 = [
    spec('15 000 € + 3 % = 15 450 €', 0, {'s': 0, 'm': 30, 't': 3}, 'correct', ['15\\,450']),
    spec('15 450 € sans espace des milliers : ½ point', 0, {'s': 0, 'm': 30, 't': 3},
         'unoptimal_form', ['15450'], None, ['spaces']),
    spec('12 500 € − 4 % = 12 000 €', 0, {'s': 1, 'm': 25, 't': 4}, 'correct', ['12\\,000']),
    spec('10 000 € + 1 % = 10 100 €', 0, {'s': 0, 'm': 20, 't': 1}, 'correct', ['10\\,100']),
    spec('20 000 € − 5 % = 19 000 €', 0, {'s': 1, 'm': 40, 't': 5}, 'correct', ['19\\,000']),
    spec('Erreur : 3 € ajoutés (15 003)', 0, {'s': 0, 'm': 30, 't': 3}, 'incorrect', ['15003'], MSG_P2_1),
    spec('Erreur : 4 € retirés (12 496)', 0, {'s': 1, 'm': 25, 't': 4}, 'incorrect', ['12496'], MSG_P2_1),
    spec('Erreur : 1 % pris pour 10 % (19 500)', 0, {'s': 0, 'm': 30, 't': 3}, 'incorrect',
         ['19500'], MSG_P2_2),
    spec('Erreur : baisse prise pour 10 % (15 000 × 0,6 = 9 000)', 0, {'s': 1, 'm': 30, 't': 4},
         'incorrect', ['9000'], MSG_P2_2),
    spec('Erreur : mauvais sens, hausse lue comme baisse (14 550)', 0, {'s': 0, 'm': 30, 't': 3},
         'incorrect', ['14550'], MSG_P2_3),
    spec('Erreur : mauvais sens, baisse lue comme hausse (13 000)', 0, {'s': 1, 'm': 25, 't': 4},
         'incorrect', ['13000'], MSG_P2_3),
    spec('Erreur : le montant de l\'évolution seul (450)', 0, {'s': 0, 'm': 30, 't': 3}, 'incorrect',
         ['450']),
]

# =============================================================================================
# 1c443c35 — 2-377, valeur initiale. P3.
# =============================================================================================

MSG_P3_1 = ('Tu as appliqué l\'évolution contraire à la valeur finale : un pourcentage se calcule '
            'sur la valeur de départ, qu\'on cherche, pas sur la valeur finale.')
MSG_P3_2 = ('Tu as appliqué à nouveau l\'évolution à la valeur finale : on cherche la valeur avant '
            'l\'évolution, pas après une seconde évolution.')
MSG_P3_3 = ('Tu as ajouté ou retiré le nombre du pourcentage sans le calculer : un pourcentage '
            'est une proportion de la valeur de départ.')

_P3_QUESTION = [
    ('un musée a reçu ${{R}}$ visiteurs ce mois-ci.\n\nCombien en avait-il reçu le mois '
     'précédent ?\n\n$?$ visiteurs'),
    ('un club compte ${{R}}$ licenciés.\n\nCombien de licenciés comptait-il avant cette '
     'évolution ?\n\n$?$ licenciés'),
    ('la consommation d\'électricité d\'un foyer est de ${{R}}~\\unit{kWh}$ sur un trimestre.\n\n'
     'Quelle était cette consommation avant l\'évolution ?\n\n$?~\\unit{kWh}$'),
    ('un village compte ${{R}}$ habitants.\n\nCombien d\'habitants comptait-il avant cette '
     'évolution ?\n\n$?$ habitants'),
]

P3_EFFECTIF = variation(
    'Après {{if:s==0|une hausse|une baisse}} de ${{t}}\\,\\%$, '
    + ''.join('{{if:g==%d|%s|}}' % (j, q) for j, q in enumerate(_P3_QUESTION)),
    [var('g', '0..3'), var('s', '0..1'), var('t', '20|25|50'), var('m', '3..40'),
     var('sc', choisir('g', [10, 1, 10, 1])), var('X', 'eval:20*(m)*(sc)'),
     var('sg', 'eval:1-2*(s)'), var('R', 'eval:(X)*(100+(sg)*(t))/100')],
    [case('{{X}}', [
        erreur('{{eval:(R)*(100-(sg)*(t))/100;d}}', MSG_P3_1, 'Évolution contraire appliquée'),
        erreur('{{eval:(R)*(100+(sg)*(t))/100;d}}', MSG_P3_2, 'Évolution réappliquée'),
        erreur('{{eval:(R)-(sg)*(t)}}', MSG_P3_3, 'Pourcentage retiré comme un nombre'),
    ])],
    [
        'Le coefficient multiplicateur associé à {{if:s==0|une hausse|une baisse}} de ${{t}}\\,\\%$ est '
        '$1{{if:s==0|+|-}}\\dfrac{ {{t}} }{100}={{eval:(100+(sg)*(t))/100;d}}$.',
        'Valeur avant $\\times{{eval:(100+(sg)*(t))/100;d}}={{R}}$ : pour retrouver la valeur avant, '
        'on divise par le coefficient multiplicateur.',
        '$\\dfrac{ {{R}} }{ {{eval:(100+(sg)*(t))/100;d}} }=' + couleur('{{X}}') + '$.',
    ],
    'La valeur avant, multipliée par le coefficient multiplicateur, donne la valeur après : quelle '
    'opération permet de remonter à la valeur avant ?',
    ['X != 100', 'R != 100'],
)

# g = 0 (musée), 2 (kWh) ; X = 20 m
SPECS_P3 = [
    spec('Musée : hausse de 20 %, 5 760 visiteurs → 4 800', 0, {'g': 0, 's': 0, 't': 20, 'm': 24},
         'correct', ['4800']),
    spec('Club : baisse de 25 %, 375 licenciés → 500', 0, {'g': 1, 's': 1, 't': 25, 'm': 25},
         'correct', ['500']),
    spec('Électricité : hausse de 50 %, 900 kWh → 600', 0, {'g': 2, 's': 0, 't': 50, 'm': 3},
         'correct', ['600']),
    spec('Village : baisse de 50 %, 200 habitants → 400', 0, {'g': 3, 's': 1, 't': 50, 'm': 20},
         'correct', ['400']),
    spec('Quotient non calculé : 5 760 / 1,2 : juste mais perfectible', 0,
         {'g': 0, 's': 0, 't': 20, 'm': 24}, 'unoptimal_form', ['\\frac{5760}{1{,}2}'], None,
         ['reducedFractions']),
    spec('Erreur : évolution contraire, 5 760 × 0,8 = 4 608', 0, {'g': 0, 's': 0, 't': 20, 'm': 24},
         'incorrect', ['4608'], MSG_P3_1),
    spec('Erreur : évolution contraire, 375 × 1,25 = 468,75', 0, {'g': 1, 's': 1, 't': 25, 'm': 25},
         'incorrect', ['468{,}75'], MSG_P3_1),
    spec('Erreur : évolution réappliquée, 5 760 × 1,2 = 6 912', 0, {'g': 0, 's': 0, 't': 20, 'm': 24},
         'incorrect', ['6912'], MSG_P3_2),
    spec('Erreur : 20 retiré de 5 760 = 5 740', 0, {'g': 0, 's': 0, 't': 20, 'm': 24}, 'incorrect',
         ['5740'], MSG_P3_3),
    spec('Erreur : valeur finale recopiée (5 760)', 0, {'g': 0, 's': 0, 't': 20, 'm': 24},
         'incorrect', ['5760']),
]

# =============================================================================================
# 60fbf773 — 2-367, taux d'évolution. P4.
# =============================================================================================

MSG_P4_1 = ('Tu as écrit la valeur finale en pourcentage de la valeur de départ : le taux '
            'd\'évolution est l\'écart entre ce pourcentage et $100\\,\\%$.')
MSG_P4_2 = ('Tu as donné le coefficient multiplicateur : le taux d\'évolution est ce coefficient '
            'moins $1$, écrit en pourcentage.')
MSG_P4_3 = 'Tu as trouvé le taux en écriture décimale : écris-le en pourcentage (multiplie par $100$).'

# ix : 0 doublé, 1 triplé, 2 quadruplé, 3 ÷ 2, 4 ÷ 4, 5 ÷ 5, 6 ÷ 10
P4_MOTS = variation(
    'Le prix d\'un article {{if:ix==0|a doublé|}}{{if:ix==1|a triplé|}}{{if:ix==2|a quadruplé|}}'
    '{{if:ix>2|a été divisé par ${{c}}$|}}.\n\nQuel est le taux d\'évolution de ce prix ?\n\n'
    'Taux d\'évolution : $?\\,\\%$',
    [var('ix', '0..6'), var('c', choisir('ix', [2, 3, 4, 2, 4, 5, 10])),
     var('r', choisir('ix', [100, 200, 300, -50, -75, -80, -90])),
     var('e1', choisir('ix', [200, 300, 400, 50, 25, 20, 10])),
     var('co', choisir('ix', [2, 3, 4, 0.5, 0.25, 0.2, 0.1]))],
    [case('{{r}}', [
        erreur('{{e1}}', MSG_P4_1, 'Valeur finale en pourcentage du départ'),
        erreur('{{eval:(co);d}}', MSG_P4_2, 'Coefficient multiplicateur'),
        erreur('{{eval:(r)/100;d}}', MSG_P4_3, 'Taux en écriture décimale'),
    ])],
    [
        '{{if:ix<3|Le prix est multiplié par ${{c}}$|Le prix est divisé par ${{c}}$, donc multiplié '
        'par $\\dfrac{1}{ {{c}} }={{eval:1/(c);d}}$}} : le coefficient multiplicateur est '
        '${{eval:(co);d}}$.',
        'Le taux d\'évolution est le coefficient moins $1$ : ${{eval:(co)-1;d}}='
        '\\dfrac{ {{r}} }{100}$.',
        '{{if:ix<3|Le prix a augmenté de |Le prix a baissé, le taux est négatif : }}$'
        + couleur('{{r}}\\,\\%') + '$.',
    ],
    'Écris le coefficient multiplicateur de l\'évolution, puis déduis-en le taux d\'évolution.',
)

MSG_P4_4 = ('Tu as pris le coefficient multiplicateur pour le taux : le taux d\'évolution est ce '
            'coefficient moins $1$, écrit en pourcentage.')
MSG_P4_5 = ('Le signe du taux est celui du sens de l\'évolution : un coefficient plus grand que $1$ '
            'donne une hausse (taux positif), plus petit que $1$ une baisse (taux négatif).')

P4_COEFFICIENT = variation(
    'Une grandeur est multipliée par ${{x}}$.\n\nQuel est son taux d\'évolution ?\n\n'
    'Taux d\'évolution : $?\\,\\%$',
    [var('k', '5|15|25|35|45|55|65|75|85|95|105|115|125|135|150|175|200|250|300'),
     var('x', 'eval:(k)/100;d'), var('r', 'eval:(k)-100'),
     var('u', 'eval:(2*min(floor((k)/100),1)-1)*(k)')],
    [case('{{r}}', [
        erreur('{{u}}', MSG_P4_4, 'Coefficient pris pour le taux'),
        erreur('{{eval:(r)/100;d}}', MSG_P4_3, 'Taux en écriture décimale'),
        erreur('{{eval:100-(k)}}', MSG_P4_5, 'Signe contraire'),
    ])],
    [
        'Le coefficient multiplicateur est ${{x}}={{if:k>100|1+{{eval:((k)-100)/100;d}}|'
        '1-{{eval:(100-(k))/100;d}}}}$.',
        'Le taux d\'évolution est le coefficient moins $1$ : ${{eval:((k)-100)/100;d}}='
        '\\dfrac{ {{r}} }{100}$.',
        '{{if:k>100|C\'est une hausse de |C\'est une baisse, le taux est négatif : }}$'
        + couleur('{{r}}\\,\\%') + '$.',
    ],
    'Un coefficient multiplicateur s\'écrit $1+$ ou $1-$ le taux en écriture décimale.',
)

SPECS_P4 = [
    spec('Doublé : + 100 %', 0, {'ix': 0}, 'correct', ['100']),
    spec('Doublé : + 100 % saisi avec le signe', 0, {'ix': 0}, 'correct', ['+100']),
    spec('Triplé : + 200 %', 0, {'ix': 1}, 'correct', ['200']),
    spec('Quadruplé : + 300 %', 0, {'ix': 2}, 'correct', ['300']),
    spec('Divisé par 2 : − 50 %', 0, {'ix': 3}, 'correct', ['-50']),
    spec('Divisé par 4 : − 75 %', 0, {'ix': 4}, 'correct', ['-75']),
    spec('Divisé par 10 : − 90 %', 0, {'ix': 6}, 'correct', ['-90']),
    spec('Divisé par 4 : signe moins oublié (75)', 0, {'ix': 4}, 'incorrect', ['75']),
    spec('Erreur : doublé = + 200 %', 0, {'ix': 0}, 'incorrect', ['200'], MSG_P4_1),
    spec('Erreur : divisé par 4, 25 (valeur finale en % du départ)', 0, {'ix': 4}, 'incorrect', ['25'], MSG_P4_1),
    spec('Erreur : divisé par 2 = 50', 0, {'ix': 3}, 'incorrect', ['50'], MSG_P4_1),
    spec('Erreur : doublé → coefficient 2', 0, {'ix': 0}, 'incorrect', ['2'], MSG_P4_2),
    spec('Erreur : divisé par 4 → coefficient 0,25', 0, {'ix': 4}, 'incorrect', ['0{,}25'], MSG_P4_2),
    spec('Erreur : doublé → taux décimal 1', 0, {'ix': 0}, 'incorrect', ['1'], MSG_P4_3),
    spec('Erreur : divisé par 5 → taux décimal − 0,8', 0, {'ix': 5}, 'incorrect', ['-0{,}8'], MSG_P4_3),
    spec('× 0,85 : − 15 %', 1, {'k': 85}, 'correct', ['-15']),
    spec('× 0,05 : − 95 %', 1, {'k': 5}, 'correct', ['-95']),
    spec('× 1,35 : + 35 %', 1, {'k': 135}, 'correct', ['35']),
    spec('× 1,35 : + 35 % saisi avec le signe', 1, {'k': 135}, 'correct', ['+35']),
    spec('× 3 : + 200 %', 1, {'k': 300}, 'correct', ['200']),
    spec('× 0,85 : signe moins oublié (15)', 1, {'k': 85}, 'incorrect', ['15'], MSG_P4_5),
    spec('× 1,35 : signe contraire (− 35)', 1, {'k': 135}, 'incorrect', ['-35'], MSG_P4_5),
    spec('Erreur : 0,85 → − 85 %', 1, {'k': 85}, 'incorrect', ['-85'], MSG_P4_4),
    spec('Erreur : 1,35 → + 135 %', 1, {'k': 135}, 'incorrect', ['135'], MSG_P4_4),
    spec('Erreur : 0,85 → taux décimal − 0,15', 1, {'k': 85}, 'incorrect', ['-0{,}15'], MSG_P4_3),
    spec('Erreur : 1,35 → taux décimal 0,35', 1, {'k': 135}, 'incorrect', ['0{,}35'], MSG_P4_3),
]

# =============================================================================================
# 36abc642 — 2-378, composer deux évolutions. P5.
# =============================================================================================

MSG_P5_1 = ('Tu as additionné les taux : on ne peut pas, il faut multiplier les deux coefficients '
            'multiplicateurs.')
MSG_P5_2 = ('Tu as additionné les coefficients multiplicateurs : on multiplie les coefficients des '
            'deux évolutions, on ne les additionne pas.')
MSG_P5_3 = ('Tu as donné le taux d\'évolution dans la case du coefficient : le coefficient global '
            'est le produit des deux coefficients, le taux est ce coefficient moins $1$.')
MSG_P5_4 = ('Tu as additionné les taux : les taux ne s\'additionnent pas, passe par le coefficient '
            'global.')
MSG_P5_5 = ('Tu as fait la moyenne des deux taux : les taux ne s\'additionnent pas, le taux global '
            'se déduit du coefficient global.')
MSG_P5_6 = ('Tu as donné le coefficient multiplicateur global : le taux d\'évolution est ce '
            'coefficient moins $1$, écrit en pourcentage.')

COEF_G = '(1-(a)/100)*(1-(b)/100)'
TAUX_G = '(100-(a))*(100-(b))/100-100'

P5_DEUX_BAISSES = variation(
    'Une grandeur diminue de ${{a}}\\,\\%$ puis encore de ${{b}}\\,\\%$. Donne le coefficient '
    'multiplicateur global, puis le taux d\'évolution global.\n\nLe coefficient multiplicateur '
    'global est $?$.\n\nLe taux d\'évolution global est $?\\,\\%$.',
    [var('a', '5|10|15|20|25|30|40|50'), var('b', '5|10|15|20|25|30|40|50')],
    [
        case('{{eval:%s;d}}' % COEF_G, [
            erreur('{{eval:1-((a)+(b))/100;d}}', MSG_P5_1, 'Taux additionnés'),
            erreur('{{eval:(1-(a)/100)+(1-(b)/100);d}}', MSG_P5_2, 'Coefficients additionnés'),
            erreur('{{eval:(%s)/100;d}}' % TAUX_G, MSG_P5_3, 'Taux donné pour le coefficient'),
        ]),
        case('{{eval:%s;d}}' % TAUX_G, [
            erreur('{{eval:-((a)+(b))}}', MSG_P5_4, 'Taux additionnés'),
            erreur('{{eval:-((a)+(b))/2;d}}', MSG_P5_5, 'Moyenne des taux'),
            erreur('{{eval:%s;d}}' % COEF_G, MSG_P5_6, 'Coefficient donné pour le taux'),
        ]),
    ],
    [
        'Les coefficients multiplicateurs sont $1-\\dfrac{ {{a}} }{100}={{eval:1-(a)/100;d}}$ et '
        '$1-\\dfrac{ {{b}} }{100}={{eval:1-(b)/100;d}}$.',
        'Le coefficient multiplicateur global est leur produit : ${{eval:1-(a)/100;d}}\\times'
        '{{eval:1-(b)/100;d}}={{eval:%s;d}}$.' % COEF_G,
        '${{eval:%s;d}}-1={{eval:%s-1;d}}$, donc le taux d\'évolution global est '
        '${{eval:%s;d,+}}\\,\\%%$ (et non ${{eval:-((a)+(b));+}}\\,\\%%$ : les taux ne s\'additionnent '
        'pas).' % (COEF_G, COEF_G, TAUX_G),
    ],
    'Écris le coefficient multiplicateur de chaque baisse : le coefficient global est leur produit.',
    ['mod((a)*(b),10)!=5'],
)

SPECS_P5 = [
    spec('− 20 % puis − 20 % : 0,64 et − 36 %', 0, {'a': 20, 'b': 20}, 'correct', ['0{,}64', '-36']),
    spec('− 20 % puis − 20 % : saisie au point', 0, {'a': 20, 'b': 20}, 'correct', ['0.64', '-36']),
    spec('− 10 % puis − 30 % : 0,63 et − 37 %', 0, {'a': 10, 'b': 30}, 'correct', ['0{,}63', '-37']),
    spec('− 50 % puis − 50 % : 0,25 et − 75 %', 0, {'a': 50, 'b': 50}, 'correct', ['0{,}25', '-75']),
    spec('− 10 % puis − 15 % : 0,765 et − 23,5 %', 0, {'a': 10, 'b': 15}, 'correct', ['0{,}765', '-23{,}5']),
    spec('Erreur : taux global sans signe (36 %)', 0, {'a': 20, 'b': 20}, 'incorrect', ['0{,}64', '36']),
    spec('Erreur : coefficient juste, taux additionnés − 40 %', 0, {'a': 20, 'b': 20}, 'incorrect',
         ['0{,}64', '-40'], MSG_P5_4),
    spec('Erreur : coefficient juste, moyenne des taux − 20 %', 0, {'a': 20, 'b': 20}, 'incorrect',
         ['0{,}64', '-20'], MSG_P5_5),
    spec('Erreur : coefficient juste, taux = 0,64', 0, {'a': 20, 'b': 20}, 'incorrect',
         ['0{,}64', '0{,}64'], MSG_P5_6),
    spec('Erreur : coefficient 0,6 (taux additionnés)', 0, {'a': 20, 'b': 20}, 'incorrect',
         ['0{,}6', '-36'], MSG_P5_1),
    spec('Erreur : coefficient 1,6 (coefficients additionnés)', 0, {'a': 20, 'b': 20}, 'incorrect',
         ['1{,}6', '-36'], MSG_P5_2),
    spec('Erreur : coefficient − 0,36 (taux donné pour le coefficient)', 0, {'a': 20, 'b': 20},
         'incorrect', ['-0{,}36', '-36'], MSG_P5_3),
]

# =============================================================================================
# 7a763528 — 2-478, coefficient réciproque. P6.
# =============================================================================================

MSG_P6_1 = ('Tu as donné le coefficient de l\'évolution elle-même : pour revenir au départ, il '
            'faut multiplier par son inverse.')
MSG_P6_2 = ('Tu as pris l\'inverse du taux : il faut l\'inverse du coefficient multiplicateur, '
            '$1$ plus ou moins le taux.')
MSG_P6_3 = ('Tu as inversé le coefficient de l\'évolution contraire : l\'inverse de ce coefficient '
            'ne fait pas revenir au départ.')

P6_FRACTION = variation(
    'Une grandeur est multipliée par ${{eval:1+(t)/100;d}}$.\n\nPar quel nombre faut-il multiplier la '
    'nouvelle valeur pour retrouver la valeur de départ ? Réponds par une fraction irréductible.\n\n'
    'Coefficient réciproque : $?$',
    [var('t', '5|15|35|45|55|65|85|95|-5|-15|-35|-45|-55|-65|-85'),
     var('g', 'eval:gcd(100,abs(t))'), var('pn', 'eval:100/(g)'), var('pd', 'eval:(100+(t))/(g)')],
    [case('\\dfrac{ {{pn}} }{ {{pd}} }', [
        erreur('{{eval:(100+(t))/100;d}}', MSG_P6_1, 'Coefficient non inversé'),
        erreur('\\dfrac{100}{ {{eval:abs(t)}} }', MSG_P6_2, 'Inverse du taux'),
        erreur('\\dfrac{100}{ {{eval:100-(t)}} }', MSG_P6_3, 'Inverse de l\'évolution contraire'),
    ], {'requiredForm': {'pattern': '{{pn}}/{{pd}}'}})],
    [
        'Pour revenir à la valeur de départ, on multiplie par l\'**inverse** du coefficient '
        'multiplicateur.',
        '$\\dfrac{1}{ {{eval:1+(t)/100;d}} }=\\dfrac{100}{ {{eval:100+(t)}} }='
        + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '$ après simplification par ${{g}}$.',
        'Ce n\'est pas un nombre décimal : on garde la fraction irréductible.',
    ],
    'Écris l\'inverse du coefficient multiplicateur, d\'abord sous la forme $\\dfrac{100}{\\ldots}$, '
    'puis simplifie.',
)

SPECS_P6 = [
    spec('× 1,15 → × 20/23', 0, {'t': 15}, 'correct', ['\\dfrac{20}{23}']),
    spec('× 1,15 → 20/23 saisi en ligne', 0, {'t': 15}, 'correct', ['20/23']),
    spec('× 0,85 → × 20/17', 0, {'t': -15}, 'correct', ['\\dfrac{20}{17}']),
    spec('× 1,35 → × 20/27', 0, {'t': 35}, 'correct', ['\\dfrac{20}{27}']),
    spec('× 0,65 → × 20/13', 0, {'t': -35}, 'correct', ['\\dfrac{20}{13}']),
    spec('× 1,05 → × 20/21', 0, {'t': 5}, 'correct', ['\\dfrac{20}{21}']),
    spec('× 0,95 → × 20/19', 0, {'t': -5}, 'correct', ['\\dfrac{20}{19}']),
    spec('× 1,45 → × 20/29', 0, {'t': 45}, 'correct', ['\\dfrac{20}{29}']),
    spec('× 0,55 → × 20/11', 0, {'t': -45}, 'correct', ['\\dfrac{20}{11}']),
    spec('Fraction non réduite : 100/115 refusée (irréductible exigée)', 0, {'t': 15}, 'bad_form',
         ['\\dfrac{100}{115}']),
    spec('Fraction non réduite : 40/46 refusée (irréductible exigée)', 0, {'t': 15}, 'bad_form',
         ['\\dfrac{40}{46}']),
    spec('Valeur approchée 0,87 refusée', 0, {'t': 15}, 'incorrect', ['0{,}87']),
    spec('Erreur : × 1,15 → 23/20 (non inversé)', 0, {'t': 15}, 'incorrect', ['\\dfrac{23}{20}'], MSG_P6_1),
    spec('Erreur : × 1,15 → 1,15 en décimal', 0, {'t': 15}, 'incorrect', ['1{,}15'], MSG_P6_1),
    spec('Erreur : × 1,15 → 1/0,15 = 20/3', 0, {'t': 15}, 'incorrect', ['\\dfrac{20}{3}'], MSG_P6_2),
    spec('Erreur : × 1,15 → 20/17 (sens contraire)', 0, {'t': 15}, 'incorrect', ['\\dfrac{20}{17}'], MSG_P6_3),
    spec('Erreur : × 0,85 → 20/23 (sens contraire)', 0, {'t': -15}, 'incorrect', ['\\dfrac{20}{23}'], MSG_P6_3),
]

ajouter('ccb51039', [P1_GRANDE_HAUSSE], SPECS_P1)
ajouter('c4372fd8', [P2_VOITURE], SPECS_P2, entieres=(0,))
ajouter('1c443c35', [P3_EFFECTIF], SPECS_P3, entieres=(0,))
ajouter('60fbf773', [P4_MOTS, P4_COEFFICIENT], SPECS_P4)
ajouter('36abc642', [P5_DEUX_BAISSES], SPECS_P5)


def corriger_36abc642_v1_v3():
    """36abc642 v1 à v3 (publiées) : la case du taux attendait « -12 % » sous une consigne « $?$ » qui
    ne demandait pas le symbole, et « -12 » était refusé sans message. Validé par David le 2026-12-01
    (« je te suis », sur la recommandation) : consigne « $?\\,\\%$ » comme la v5, le % sort de la case.
    Idempotent : relancer le script ne change plus rien."""
    chemin = os.path.join(DOSSIER, '36abc642.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    avant = "Le taux d'évolution global est $?$."
    apres = "Le taux d'évolution global est $?\\,\\%$."
    for vi in (0, 1, 2):
        v = m['variations'][vi]
        if avant in v['statement']:
            v['statement'] = v['statement'].replace(avant, apres)
        assert apres in v['statement'], vi
        case_taux = v['blanks'][1]
        case_taux['expectedAnswer'] = case_taux['expectedAnswer'].removesuffix('%')
    for sp in m['testSpecs']:
        if sp.get('variationIndex') in (0, 1, 2):
            sp['answers'][1] = sp['answers'][1].removesuffix('\\%')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print('36abc642 : v1 à v3, taux suivi du symbole %')


corriger_36abc642_v1_v3()
ajouter('7a763528', [P6_FRACTION], SPECS_P6)
