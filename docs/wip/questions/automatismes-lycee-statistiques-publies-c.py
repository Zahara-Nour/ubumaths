"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-statistiques-publies/ (chantier automatismes-lycee-statistiques :
fiches P9 à P12, lot C).

Phase 0 : fiches P9 à P12 de docs/archive/wip/automatismes-lycee-statistiques/automatismes-lycee-statistiques-fiches.md (validées par le
prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur
variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message (écriture ordinaire, sans variable
  ni formule). Le script énumère TOUS les tirages (verifier) : il refuse une erreur qui vaut la bonne
  réponse, deux erreurs qui se confondent, et (QCM) un tirage où il n'y a pas exactement une phrase
  vraie ; les conditions écartent ces tirages. Il affiche aussi la part de tirages retenus (le
  générateur essaie 100 fois).
- Aucun de ces quatre modèles n'a de `shared` qui porte statement, conditions ou correction : chaque
  variation écrit les siens. b73677c8 et 7a56029d ont `shared.blankDefaults.acceptDecimal`.
- P9 (1bd7378d, 3e) : v6 écart interquartile Q3 - Q1 (durées en multiples de 5, axe de 5 en 5) ;
  v7 deux repères tirés parmi minimum, Q1, médiane, Q3, maximum : environ quel pourcentage des
  valeurs entre les deux (de 1 à 3 parts de 25 %, jamais minimum-maximum : 100 % trivial).
  Erreurs v6 : étendue, Q3 seul, Q3 - médiane. Erreurs v7 : repères comptés au lieu des parts
  (« 50 % entre Q1 et la médiane » de la fiche), écart lu sur l'axe (minutes), part « de l'autre
  côté » (100 - réponse ; 100 si cela vaut la réponse, pour ne pas la confondre).
- P10 (b73677c8, 2de) : v4 deux boîtes, quatre phrases, une seule vraie, tirée par les données.
  Phrases : 75 % de A sous la médiane de B ; une valeur de B plus petite que toutes celles de A
  (minimums) ; une valeur de A plus grande que toutes celles de B (maximums) ; 75 % de B au-dessus de
  la médiane de A. Le tirage est retenu quand exactement une phrase est vraie (conditions) ; la
  bonne réponse est son indice. Pas de cases nombre : pas d'erreurs prévues (les trois autres
  phrases sont les distracteurs : Q1 pour la médiane, 75 % pour 25 %, minimums à l'envers).
- P11 (7a56029d, 2de) : v4 barres des fréquences cumulées croissantes (valeurs 0 à 8, par pas de
  5 %, dernière barre à 100 %), Q1, médiane ou Q3 tiré ; convention du programme : plus petite valeur
  dont la fréquence cumulée atteint 25, 50 ou 75 %. Quartiles écartés d'au moins 2 valeurs (erreur
  « valeur d'après » distincte de « autre quartile »). Erreurs : valeur d'après, autre repère,
  hauteur de la barre (fréquence) au lieu de la valeur. ÉCART À LA FICHE : « Q1 donné » devient
  « un autre repère » (Q1 pour Q3, Q3 pour la médiane...) pour que l'erreur existe pour les trois
  repères tirés ; « ratée de un » est la valeur d'après.
- P12 (6f3c6c5f, 5e) : v2 températures de 0 h à 20 h toutes les 2 h (11 points), minimum de -4 à 8,
  amplitude de 8 à 16, minimum et maximum à au moins 6 h d'écart, points intérieurs entre les deux (courbe
  adoucie : pas de saut de 8 °C ou plus en 2 h ; ordonnées sur une grille de 1 en 1). Erreurs : maximum + minimum (signe perdu), maximum seul, écart des heures.
  Condition minimum != 0 (sinon max + min et max valent l'amplitude). ÉCART À LA FICHE : la case est
  un nombre sans unité, l'unité °C est donnée dans la consigne (comme v0 du modèle).

Usage : python3 docs/wip/questions/automatismes-lycee-statistiques-publies-c.py scripts/questions/automatismes-lycee-statistiques-publies
"""
import itertools
import json
import math
import os
import random
import re
import sys

DOSSIER = sys.argv[1]

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'1bd7378d': (5, 15), 'b73677c8': (4, 12), '7a56029d': (4, 17), '6f3c6c5f': (2, 4)}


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


def couleur(contenu, k=0):
    return '\\textcolor{{{color:primary.%d}}}{' % k + contenu + '}'


def indic(expr, k):
    """Indicatrice (1 si expr == k, sinon 0) écrite sans comparaison"""
    return '(1-min(abs((%s)-%d),1))' % (expr, k)


def choisir(expr, valeurs):
    """Valeur de `valeurs[expr]` (noms de variables) écrite en indicatrices"""
    return '+'.join('%s*%s' % (n, indic(expr, k)) for k, n in enumerate(valeurs))


# ---------------------------------------------------------------------------------------------
# Moteur de vérification : énumère les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


ENV = {'floor': math.floor, 'ceil': math.ceil, 'abs': abs, 'min': min, 'max': max,
       'gcd': math.gcd, 'mod': _mod, 'round': round}


GLOBAL = {'__builtins__': {}}


def _compiler(expression):
    return compile(expression.replace('^', '**'), '<expr>', 'eval')


def _pool(expression):
    """Valeurs d'une variable tirée : `a|b|c` ou `a..b`"""
    if '..' in expression:
        a, b = expression.split('..')
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in expression.split('|')]


def tirages(v, fixes=None, limite=300000, graine=1):
    """Génère (valeurs tirées, toutes les valeurs) des tirages qui respectent les conditions"""
    fixes = fixes or {}
    pools, evals = [], []
    for x in v['variables']:
        if x['expression'].startswith('eval:'):
            evals.append((x['name'], _compiler(x['expression'][5:])))
        elif x['name'] in fixes:
            pools.append((x['name'], [fixes[x['name']]]))
        else:
            pools.append((x['name'], _pool(x['expression'])))
    conditions = [_compiler(c) for c in v['conditions']]
    taille = 1
    for _, p in pools:
        taille *= len(p)
    if taille > limite:
        hasard = random.Random(graine)
        combinaisons = (tuple(hasard.choice(p) for _, p in pools) for _ in range(limite))
    else:
        combinaisons = itertools.product(*[p for _, p in pools])
    noms = [n for n, _ in pools]
    for combinaison in combinaisons:
        tirees = dict(zip(noms, combinaison))
        env = dict(ENV)
        env.update(tirees)
        for nom, code in evals:
            env[nom] = eval(code, GLOBAL, env)
        if all(eval(c, GLOBAL, env) for c in conditions):
            yield tirees, {k: x for k, x in env.items() if k not in ENV}


def taille_pool(v, fixes=None):
    fixes = fixes or {}
    t = 1
    for x in v['variables']:
        if not x['expression'].startswith('eval:') and x['name'] not in fixes:
            t *= len(_pool(x['expression']))
    return t


def calculer(v, tirees, fixes=None):
    """Toutes les valeurs d'un tirage donné ; refuse un tirage qui viole une condition"""
    fixes = dict(fixes or {})
    fixes.update(tirees)
    for _, valeurs in tirages(v, fixes):
        return valeurs
    raise SystemExit('tirage refusé par les conditions : %r' % (tirees,))


def _nombre(modele, valeurs):
    """Valeur numérique d'une réponse écrite avec des `{{…}}`"""
    def remplacer(m):
        contenu = m.group(1).strip()
        if contenu.startswith('eval:'):
            val = eval(_compiler(contenu[5:]), {'__builtins__': {}}, dict(ENV, **valeurs))
        else:
            val = valeurs[contenu]
        return '(%r)' % val
    return float(eval(re.sub(r'\{\{(.*?)\}\}', remplacer, modele), {'__builtins__': {}}, {}))


def verifier(nom, v, fixes=None, controle=None, entiere=True):
    total = 0
    for tirees, valeurs in tirages(v, fixes):
        total += 1
        if controle:
            controle(valeurs)
        for i, b in enumerate(v['blanks']):
            bonne = _nombre(b['expectedAnswer'], valeurs)
            if entiere and abs(bonne - round(bonne)) > 1e-9:
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for er in b.get('expectedErrors', []):
                val = _nombre(er['answer'], valeurs)
                if val == bonne:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {er["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {tirees}')
                if val in vus:
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {tirees}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    part = total / taille_pool(v, fixes)
    print(f'  vérifié : {nom}, {total} tirages retenus ({100 * part:.0f} % des tirages possibles)')
    if part < 0.05:
        raise SystemExit(f'{nom} : trop peu de tirages retenus (le générateur essaie 100 fois)')


def ajouter(court, variations, specs, verifs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifs[j](f'{court} v{nv + j + 1}', v)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


def reindexer(specs, vi):
    for s in specs:
        s['variationIndex'] = vi
    return specs


def premier(v, predicat, fixes=None, n=1, sauter=0):
    """Les n premiers tirages (valeurs tirées, toutes les valeurs) qui vérifient le prédicat"""
    out = []
    for tirees, valeurs in tirages(v, fixes):
        if predicat(valeurs):
            if sauter:
                sauter -= 1
                continue
            out.append((tirees, valeurs))
            if len(out) == n:
                break
    assert len(out) == n, 'pas assez de tirages'
    return out


# =============================================================================================
# 1bd7378d — 3-062, lire une boîte à moustaches. P9.
# =============================================================================================

REPERES = ['lo', 'qa', 'me', 'qb', 'hi']
VARS_BOITE5 = [var('u', '1..4'), var('g1', '1..4'), var('g2', '1..3'), var('g3', '1..4'),
               var('g4', '1..4'), var('lo', 'eval:5*u'), var('qa', 'eval:lo+5*g1'),
               var('me', 'eval:qa+5*g2'), var('qb', 'eval:me+5*g3'), var('hi', 'eval:qb+5*g4')]
BOITE_P9 = ('```boite-a-moustaches\naxe: 0 à 100, de 5 en 5\ntitre: Durée (min)\n'
            'Durées = {{lo}} ; {{qa}} ; {{me}} ; {{qb}} ; {{hi}}\n'
            'description: Boîte à moustaches des durées, en minutes.\n```')

# --- v6 : écart interquartile -------------------------------------------------------------------

MSG_IQ_ETENDUE = ('Tu as calculé l\'étendue, la longueur totale du minimum au maximum. L\'écart '
                  'interquartile ne concerne que la boîte : on soustrait le premier quartile au '
                  'troisième.')
MSG_IQ_Q3 = ('Tu as donné le troisième quartile. L\'écart interquartile est la différence entre le '
             'troisième et le premier quartile.')
MSG_IQ_MED = ('Tu as pris la médiane comme bord de la boîte. L\'écart interquartile se calcule entre '
              'les deux bords de la boîte, pas avec le trait du milieu.')

P9_IQ = variation(
    'La boîte à moustaches résume la durée, en minutes, des séances d\'entraînement d\'un club de '
    'natation.\n\n' + BOITE_P9 + '\n\nQuel est l\'écart interquartile de ces durées ?\n\n'
    'Écart interquartile : $?$ minutes',
    VARS_BOITE5 + [var('iq', 'eval:qb-qa')],
    [case('{{iq}}', [
        erreur('{{eval:hi-lo}}', MSG_IQ_ETENDUE, 'Étendue'),
        erreur('{{qb}}', MSG_IQ_Q3, 'Troisième quartile seul'),
        erreur('{{eval:qb-me}}', MSG_IQ_MED, 'Troisième quartile moins médiane'),
    ])],
    [
        'L\'écart interquartile est la différence entre le troisième quartile $Q_3$ et le premier '
        'quartile $Q_1$ : c\'est la longueur de la boîte.',
        'Bord gauche de la boîte : $Q_1={{qa}}$ ; bord droit : $Q_3={{qb}}$ (axe gradué de $5$ en $5$).',
        '$Q_3-Q_1={{qb}}-{{qa}}=' + couleur('{{iq}}') + '$ minutes.',
    ],
    'L\'écart interquartile est la longueur de la boîte : repère ses deux bords sur l\'axe.',
    ['g4 != u'],
)


def specs_p9_iq():
    out = []
    for tirees, w in [premier(P9_IQ, lambda w: True)[0],
                      premier(P9_IQ, lambda w: w['u'] == 3 and w['g1'] == 2)[0],
                      premier(P9_IQ, lambda w: w['hi'] >= 80)[0]]:
        nom = 'Durées %d, %d, %d, %d, %d' % (w['lo'], w['qa'], w['me'], w['qb'], w['hi'])
        iq = w['iq']
        out += [
            spec('Écart interquartile : %s : %d' % (nom, iq), 0, tirees, 'correct', [str(iq)]),
            spec('Écart interquartile : %s : erreur étendue' % nom, 0, tirees, 'incorrect',
                 [str(w['hi'] - w['lo'])], MSG_IQ_ETENDUE),
            spec('Écart interquartile : %s : erreur Q3 seul' % nom, 0, tirees, 'incorrect',
                 [str(w['qb'])], MSG_IQ_Q3),
            spec('Écart interquartile : %s : erreur Q3 moins médiane' % nom, 0, tirees, 'incorrect',
                 [str(w['qb'] - w['me'])], MSG_IQ_MED),
        ]
    tirees, w = premier(P9_IQ, lambda w: w['qa'] != w['iq'])[0]
    out += [
        spec('Écart interquartile : la longueur de la boîte n\'est pas un nombre à virgule', 0, tirees,
             'incorrect', [str(w['iq']) + '.5']),
        spec('Écart interquartile : un bord de la boîte (Q1) est refusé', 0, tirees, 'incorrect',
             [str(w['qa'])]),
        spec('Écart interquartile : %d saisi %d,0 : forme non optimale' % (w['iq'], w['iq']), 0,
             tirees, 'unoptimal_form', ['%d{,}0' % w['iq']], None, ['zeros']),
    ]
    return out


# --- v7 : part des valeurs entre deux repères -----------------------------------------------------

MSG_PART_COMPTE = ('Tu as compté les repères au lieu des parts qui les séparent. Entre deux repères '
                   'voisins, il y a toujours la même part des valeurs : compte combien de parts '
                   'séparent tes deux repères.')
MSG_PART_AXE = ('Tu as donné un écart lu sur l\'axe, en minutes. On demande une part des valeurs, un '
                'pourcentage, pas une durée.')
MSG_PART_RESTE = ('Compte les parts de la série qui séparent tes deux repères : chaque morceau de la '
                  'boîte ou d\'une moustache contient la même part des valeurs.')


def nom_repere(nom_var):
    return ('{{if:%s==0|le minimum|{{if:%s==1|le premier quartile $Q_1$|{{if:%s==2|la médiane|'
            '{{if:%s==3|le troisième quartile $Q_3$|le maximum}}}}}}}}' % ((nom_var,) * 4))


P9_PART = variation(
    'La boîte à moustaches résume la durée, en minutes, des séances d\'entraînement d\'un club de '
    'natation.\n\n' + BOITE_P9 + '\n\nEnviron quel pourcentage des séances ont une durée comprise '
    'entre ' + nom_repere('s') + ' et ' + nom_repere('t') + ' ?\n\n$?\\,\\%$',
    VARS_BOITE5 + [var('s', '0..3'), var('d', '1..3'), var('t', 'eval:s+d'),
                   var('vs', 'eval:' + choisir('s', REPERES)),
                   var('vt', 'eval:' + choisir('t', REPERES)),
                   var('pct', 'eval:25*d'), var('compte', 'eval:25*(d+1)'),
                   var('reste', 'eval:100-25*d+50*' + indic('d', 2)), var('ecart', 'eval:vt-vs')],
    [case('{{pct}}', [
        erreur('{{compte}}', MSG_PART_COMPTE, 'Repères comptés au lieu des parts'),
        erreur('{{ecart}}', MSG_PART_AXE, 'Écart lu sur l\'axe'),
        erreur('{{reste}}', MSG_PART_RESTE, 'Part de l\'autre côté'),
    ])],
    [
        'Les cinq repères (minimum, $Q_1$, médiane, $Q_3$, maximum) partagent la série en quatre '
        'parts : chacune contient environ $25\\,\\%$ des valeurs.',
        'Entre ' + nom_repere('s') + ' et ' + nom_repere('t') + ', il y a ${{d}}$ part{{if:d>1|s}}.',
        '${{d}}\\times 25\\,\\%=' + couleur('{{pct}}\\,\\%') + '$.',
    ],
    'Entre deux repères voisins, quelle part des valeurs trouve-t-on ? Compte ensuite combien de '
    'morceaux séparent tes deux repères.',
    ['s + d <= 4', 'ecart != pct', 'ecart != compte', 'ecart != reste', 'g4 != u'],
)


def specs_p9_part():
    out = []
    choix = [premier(P9_PART, lambda w: w['s'] == 1 and w['d'] == 1)[0],
             premier(P9_PART, lambda w: w['s'] == 0 and w['d'] == 2)[0],
             premier(P9_PART, lambda w: w['s'] == 1 and w['d'] == 3)[0],
             premier(P9_PART, lambda w: w['s'] == 2 and w['d'] == 2, sauter=40)[0]]
    for tirees, w in choix:
        nom = 'repères %d à %d, durées %d, %d, %d, %d, %d' % (w['s'], w['t'], w['lo'], w['qa'],
                                                             w['me'], w['qb'], w['hi'])
        out += [
            spec('Part entre deux repères : %s : %d %%' % (nom, w['pct']), 0, tirees, 'correct',
                 [str(w['pct'])]),
            spec('Part entre deux repères : %s : erreur repères comptés' % nom, 0, tirees,
                 'incorrect', [str(w['compte'])], MSG_PART_COMPTE),
            spec('Part entre deux repères : %s : erreur écart lu sur l\'axe' % nom, 0, tirees,
                 'incorrect', [str(w['ecart'])], MSG_PART_AXE),
            spec('Part entre deux repères : %s : erreur part de l\'autre côté' % nom, 0, tirees,
                 'incorrect', [str(w['reste'])], MSG_PART_RESTE),
        ]
    tirees, w = choix[0]
    out += [
        spec('Part entre deux repères : %d saisi %d,0 : forme non optimale' % (w['pct'], w['pct']), 0,
             tirees, 'unoptimal_form', ['%d{,}0' % w['pct']], None, ['zeros']),
        spec('Part entre deux repères : une fraction (1/4) au lieu d\'un pourcentage', 0, tirees,
             'incorrect', ['\\frac{1}{4}']),
        spec('Part entre deux repères : 0,25 refusé (un pourcentage est demandé)', 0, tirees,
             'incorrect', ['0.25']),
    ]
    return out


def verifier_p9_iq(nom, v):
    verifier(nom, v)


def verifier_p9_part(nom, v):
    verifier(nom, v)


# =============================================================================================
# b73677c8 — 2-484, comparer deux boîtes à moustaches. P10.
# =============================================================================================
# Quatre phrases fixes (choix mélangés ; la réponse est l'indice d'origine de la bonne) ; chacune est « sûre »
# au sens du quartile (plus petite valeur dont la fréquence cumulée atteint 25, 50, 75 %) :
#   0 : au moins 75 % de A sont <= la médiane de B           vraie si q3a <= meb
#   1 : une valeur de B est plus petite que toutes celles de A    vraie si m0b < m0a
#   2 : une valeur de A est plus grande que toutes celles de B    vraie si mxa > mxb
#   3 : au moins 75 % de B sont >= la médiane de A           vraie si q1b >= mea

P10_VARS = [
    var('m0a', '10|15|20'), var('g1a', '1..3'), var('g2a', '1..3'), var('g3a', '1..3'),
    var('g4a', '1..3'),
    var('q1a', 'eval:(m0a)+5*(g1a)'), var('mea', 'eval:(q1a)+5*(g2a)'),
    var('q3a', 'eval:(mea)+5*(g3a)'), var('mxa', 'eval:(q3a)+5*(g4a)'),
    var('m0b', '0|5|10|15|20|25|30'), var('g1b', '1..3'), var('g2b', '1..3'), var('g3b', '1..3'),
    var('g4b', '1..3'),
    var('q1b', 'eval:(m0b)+5*(g1b)'), var('meb', 'eval:(q1b)+5*(g2b)'),
    var('q3b', 'eval:(meb)+5*(g3b)'), var('mxb', 'eval:(q3b)+5*(g4b)'),
    var('TA', 'eval:max(0,min(1,(meb)-(q3a)+1))'),
    var('TB', 'eval:max(0,min(1,(m0a)-(m0b)))'),
    var('TC', 'eval:max(0,min(1,(mxa)-(mxb)))'),
    var('TD', 'eval:max(0,min(1,(q1b)-(mea)+1))'),
    var('bonne', 'eval:TB+2*TC+3*TD'),
]

PHRASES_P10 = [
    'Au moins $75\\,\\%$ des notes de la classe A sont inférieures ou égales à la médiane de la classe B.',
    'Au moins une note de la classe B est plus petite que toutes les notes de la classe A.',
    'Au moins une note de la classe A est plus grande que toutes les notes de la classe B.',
    'Au moins $75\\,\\%$ des notes de la classe B sont supérieures ou égales à la médiane de la classe A.',
]


def verdict(indic_var, vrai, faux):
    return '{{if:%s>0|%s|%s}}' % (indic_var, vrai, faux)


P10_PHRASES = variation(
    'Les boîtes à moustaches ci-dessous résument les notes (sur $100$) de deux classes à un '
    'concours.\n\n```boite-a-moustaches\naxe: 0 à 100, de 5 en 5\ntitre: Note sur 100\n'
    'Classe A = {{m0a}} ; {{q1a}} ; {{mea}} ; {{q3a}} ; {{mxa}}\n'
    'Classe B = {{m0b}} ; {{q1b}} ; {{meb}} ; {{q3b}} ; {{mxb}}\n'
    'description: Deux boîtes à moustaches, classes A et B.\n```\n\n'
    'Quelle phrase est juste ?\n\n```choix\n'
    + '\n'.join('- ' + p for p in PHRASES_P10) + '\n```',
    P10_VARS,
    [case('{{bonne}}')],
    [
        'Classe A : minimum ${{m0a}}$, $Q_1={{q1a}}$, médiane ${{mea}}$, $Q_3={{q3a}}$, maximum '
        '${{mxa}}$. Classe B : minimum ${{m0b}}$, $Q_1={{q1b}}$, médiane ${{meb}}$, $Q_3={{q3b}}$, '
        'maximum ${{mxb}}$.',
        'Phrase « $75\\,\\%$ de A sous la médiane de B » : le troisième quartile de A (${{q3a}}$) ' + verdict('TA', 'ne dépasse pas', 'dépasse')
        + ' la médiane de B (${{meb}}$) : ' + verdict('TA', 'vraie', 'fausse') + '. '
        'Phrase sur les minimums : le minimum de B (${{m0b}}$) ' + verdict('TB', 'est plus petit que', 'n\'est pas plus petit que')
        + ' celui de A (${{m0a}}$) : ' + verdict('TB', 'vraie', 'fausse') + '. '
        'Phrase sur les maximums : le maximum de A (${{mxa}}$) ' + verdict('TC', 'est plus grand que', 'n\'est pas plus grand que')
        + ' celui de B (${{mxb}}$) : ' + verdict('TC', 'vraie', 'fausse') + '. '
        'Phrase « $75\\,\\%$ de B au-dessus de la médiane de A » : le premier quartile de B (${{q1b}}$) ' + verdict('TD', 'est supérieur ou égal à', 'est inférieur à')
        + ' la médiane de A (${{mea}}$) : ' + verdict('TD', 'vraie', 'fausse') + '.',
        'La seule phrase juste est : « {{if:TA>0|' + PHRASES_P10[0] + '|{{if:TB>0|' + PHRASES_P10[1]
        + '|{{if:TC>0|' + PHRASES_P10[2] + '|' + PHRASES_P10[3] + '}}}}}} »',
    ],
    'Pour chaque phrase, repère sur les deux boîtes les deux valeurs qu\'elle compare, puis vérifie-les '
    'une à une.',
    ['TA+TB+TC+TD >= 1', 'TA+TB+TC+TD <= 1'],
)


def verifier_p10(nom, v):
    comptes = {0: 0, 1: 0, 2: 0, 3: 0}

    def controle(w):
        vraies = [w['q3a'] <= w['meb'], w['m0b'] < w['m0a'], w['mxa'] > w['mxb'],
                  w['q1b'] >= w['mea']]
        assert sum(vraies) == 1, 'pas exactement une phrase vraie : %r' % (w,)
        assert vraies.index(True) == w['bonne'], 'mauvais indice : %r' % (w,)
        assert w['mxa'] <= 100 and w['mxb'] <= 100
        comptes[w['bonne']] += 1
    verifier(nom, v, controle=controle)
    print('    phrase vraie (indice 0 à 3) :', comptes)


def specs_p10():
    out = []
    noms = ['75 % de A sous la médiane de B', 'minimum de B plus petit', 'maximum de A plus grand',
            '75 % de B au-dessus de la médiane de A']
    for t in range(4):
        (tirees, w), = premier(P10_PHRASES, lambda w, t=t: w['bonne'] == t, sauter=7 * t)
        nom = '%s (A : %d, %d, %d, %d, %d ; B : %d, %d, %d, %d, %d)' % (
            noms[t], w['m0a'], w['q1a'], w['mea'], w['q3a'], w['mxa'],
            w['m0b'], w['q1b'], w['meb'], w['q3b'], w['mxb'])
        out.append(spec('Deux boîtes : %s : phrase %d' % (nom, t + 1), 0, tirees, 'correct', [str(t)]))
        for autre in range(4):
            if autre != t:
                out.append(spec('Deux boîtes : %s : la phrase %d est fausse' % (noms[t], autre + 1), 0,
                                tirees, 'incorrect', [str(autre)]))
    return out


# =============================================================================================
# 7a56029d — 2-480, polygone des fréquences cumulées. P11.
# =============================================================================================

# a0 à a7 : hausses de 0, 5, 10 ou 15 % ; a8 : ce qu'il faut pour finir à 100 % ; f0 à f8 : barres
P11_VARS = ([var('a%d' % k, '0|5|10|15') for k in range(8)]
            + [var('a8', 'eval:100-(%s)' % '+'.join('a%d' % k for k in range(8)))]
            + [var('f0', 'eval:a0')]
            + [var('f%d' % k, 'eval:f%d+a%d' % (k - 1, k)) for k in range(1, 9)]
            + [var('t', '0..2'), var('p', 'eval:25+25*t'),
               var('pile', 'eval:' + '+'.join(indic('f%d-50' % k, 0) for k in range(9)))]
            + [var(n, 'eval:' + '+'.join('max(0,min(1,%d-f%d))' % (seuil, k) for k in range(9)))
               for n, seuil in [('qa', 25), ('qb', 50), ('qc', 75)]]
            + [var('rep', 'eval:' + choisir('t', ['qa', 'qb', 'qc'])),
               var('autre', 'eval:' + choisir('t', ['qb', 'qc', 'qb'])),
               var('fv', 'eval:' + choisir('rep', ['f%d' % k for k in range(9)])),
               var('fprec', 'eval:' + '+'.join('f%d*%s' % (k, indic('rep-1', k)) for k in range(9))),
               var('suivant', 'eval:rep+1')])

MSG_Q_SUIVANT = ('Tu as pris la valeur d\'après. Le repère cherché est la première valeur dont la '
                 'barre atteint le pourcentage demandé : une barre qui l\'atteint pile convient '
                 'pour un quartile.')
MSG_Q_AUTRE = ('Tu as lu un autre repère (un autre quartile ou la médiane). Relis le pourcentage '
               'qui correspond à celui qu\'on te demande.')
MSG_Q_FREQ = ('Tu as donné la hauteur de la barre, une fréquence cumulée en pourcentage. On demande '
              'la valeur de la série, lue sous la barre.')


def nom_quartile(avec_symbole=True):
    if avec_symbole:
        return '{{if:t==0|$Q_1$|{{if:t==1|la médiane|$Q_3$}}}}'
    return '{{if:t==0|le premier quartile $Q_1$|{{if:t==1|la médiane|le troisième quartile $Q_3$}}}}'


P11_BARRES = variation(
    'On a demandé aux élèves d\'un lycée combien de livres ils ont lus pendant les vacances '
    '(de $0$ à $8$). Le diagramme donne, pour chaque nombre de livres, le pourcentage des élèves qui '
    'en ont lu **au plus** ce nombre (fréquences cumulées croissantes).\n\n```barres\n'
    'titre: Fréquences cumulées croissantes\naxes: Nombre de livres ; Pourcentage d\'élèves (%)\n'
    + '\n'.join('%d = {{f%d}}' % (k, k) for k in range(9))
    + '\naxe: 0 à 100, de 5 en 5\n'
    'description: Diagramme en barres des fréquences cumulées croissantes, de 0 à 8 livres.\n```\n\n'
    'Lis ' + nom_quartile(False) + ' de cette série.\n\n' + nom_quartile() + ' : $?$ livres',
    P11_VARS,
    [case('{{rep}}', [
        erreur('{{suivant}}', MSG_Q_SUIVANT, 'Valeur d\'après'),
        erreur('{{fv}}', MSG_Q_FREQ, 'Hauteur de la barre au lieu de la valeur'),
        erreur('{{autre}}', MSG_Q_AUTRE, 'Un autre repère'),
    ])],
    [
        'Le repère cherché est la plus petite valeur de la série dont la fréquence cumulée '
        'atteint ${{p}}\\,\\%$.',
        'On repère ${{p}}\\,\\%$ sur l\'axe vertical, puis on cherche, en partant de la gauche, la '
        'première barre qui atteint ou dépasse ce niveau.',
        'La barre de ${{rep}}$ livre{{if:rep>1|s}} est à ${{fv}}\\,\\%$'
        '{{if:rep>0|, celle d\'avant est à ${{fprec}}\\,\\%$ (pas assez)}} : '
        + 'Donc ' + nom_quartile(False) + ' vaut $' + couleur('{{rep}}') + '$.',
    ],
    'Repère le pourcentage demandé sur l\'axe vertical, puis cherche, en partant de la gauche, la '
    'première barre qui l\'atteint.',
    ['a8 >= 0', 'pile*' + indic('t', 1) + ' < 1', 'qb-qa >= 2', 'qc-qb >= 2', 'qc <= 7'],
)


def verifier_p11(nom, v):
    def controle(w):
        f = [w['f%d' % k] for k in range(9)]
        assert f[8] == 100 and all(f[k] <= f[k + 1] for k in range(8)), f
        for seuil, cle in [(25, 'qa'), (50, 'qb'), (75, 'qc')]:
            premier_k = next(k for k in range(9) if f[k] >= seuil)
            assert premier_k == w[cle], (f, seuil, w[cle])
        assert w['rep'] == [w['qa'], w['qb'], w['qc']][w['t']]
        assert not (w['t'] == 1 and 50 in f), 'barre pile à 50 % pour la médiane : %r' % (f,)
    verifier(nom, v, controle=controle)


def specs_p11():
    out = []
    # (tirage choisi, description de la situation)
    cas = [premier(P11_BARRES, lambda w: w['t'] == 0 and w['fv'] == 25)[0],
           premier(P11_BARRES, lambda w: w['t'] == 0 and w['fv'] > 25 and w['rep'] >= 1)[0],
           premier(P11_BARRES, lambda w: w['t'] == 1 and w['fv'] > 50, sauter=3)[0],
           premier(P11_BARRES, lambda w: w['t'] == 1 and w['fv'] > 50, sauter=30)[0],
           premier(P11_BARRES, lambda w: w['t'] == 2 and w['fv'] == 75, sauter=10)[0],
           premier(P11_BARRES, lambda w: w['t'] == 2 and w['fv'] > 75, sauter=200)[0]]
    repere = ['Q1', 'médiane', 'Q3']
    for tirees, w in cas:
        barres = ' '.join(str(w['f%d' % k]) for k in range(9))
        nom = '%s, barres %s' % (repere[w['t']], barres)
        sens = 'barre pile à %d %%' % w['p'] if w['fv'] == w['p'] else 'barre au-dessus de %d %%' % w['p']
        out += [
            spec('Fréquences cumulées : %s (%s) : %d' % (nom, sens, w['rep']), 0, tirees, 'correct',
                 [str(w['rep'])]),
            spec('Fréquences cumulées : %s : erreur valeur d\'après' % nom, 0, tirees, 'incorrect',
                 [str(w['suivant'])], MSG_Q_SUIVANT),
            spec('Fréquences cumulées : %s : erreur hauteur de la barre' % nom, 0, tirees,
                 'incorrect', [str(w['fv'])], MSG_Q_FREQ),
            spec('Fréquences cumulées : %s : erreur autre repère' % nom, 0, tirees, 'incorrect',
                 [str(w['autre'])], MSG_Q_AUTRE),
        ]
    tirees, w = cas[0]
    out += [
        spec('Fréquences cumulées : %d saisi %d,0 : forme non optimale' % (w['rep'], w['rep']), 0,
             tirees, 'unoptimal_form', ['%d{,}0' % w['rep']], None, ['zeros']),
        spec('Fréquences cumulées : une valeur entre deux barres (%d,5) refusée' % w['rep'], 0,
             tirees, 'incorrect', ['%d.5' % w['rep']]),
    ]
    return out


# =============================================================================================
# 6f3c6c5f — 5-096, lire un graphique cartésien. P12.
# =============================================================================================

# a : heure du minimum (indice 0 à 10, toutes les 2 h), b : heure du maximum ; r0 à r10 : hasard
# des points intérieurs, strictement entre le minimum et le maximum
P12_VARS = ([var('mn', '-4..8'), var('amp', '8..16'), var('a', '0..10'), var('b', '0..10'),
             var('L', 'eval:max(1,abs(b-a))')]
            + [var('r%d' % k, '0..59') for k in range(11)]
            + [var('y%d' % k,
                   'eval:mn+amp*%s+(1-%s)*(1-%s)*max(1,min(amp-1,floor((amp*max(0,L-abs(%d-b)))/L)+mod(r%d,3)-1))'
                   % (indic('b-%d' % k, 0), indic('a-%d' % k, 0), indic('b-%d' % k, 0), k, k))
               for k in range(11)]
            + [var('mx', 'eval:mn+amp'), var('somme', 'eval:mx+mn'), var('ha', 'eval:2*a'),
               var('hb', 'eval:2*b'), var('heures', 'eval:2*L')])

MSG_AMP_SOMME = ('Tu as additionné les deux températures. L\'amplitude est un écart : il faut '
                 'soustraire la température minimale à la maximale (attention au signe si elle est '
                 'négative).')
MSG_AMP_MAX = ('Tu as donné la température maximale. L\'amplitude est l\'écart entre la température '
               'maximale et la température minimale.')
MSG_AMP_HEURES = ('Tu as lu des heures sur l\'axe horizontal. Les températures se lisent sur l\'axe '
                  'vertical.')

P12_TEMPERATURES = variation(
    'Le graphique donne la température, en degrés Celsius, relevée toutes les deux heures au cours '
    'd\'une journée.\n\n```courbe\nx: -2 ; 22\ny: -6 ; 26\ngrille: 2 ; 1\n'
    'axes: x = Heure (h) ; y = Température (°C)\n'
    'données: ' + ' ; '.join('(%d ; {{y%d}})' % (2 * k, k) for k in range(11)) + '\n'
    'taille: grande\ndescription: Courbe des températures relevées de 0 h à 20 h, toutes les deux '
    'heures.\n```\n\n'
    'L\'amplitude thermique est l\'écart entre la température maximale et la température minimale. '
    'Quelle est l\'amplitude thermique de cette journée ?\n\n$?~\\unit{°C}$',
    P12_VARS,
    [case('{{amp}}', [
        erreur('{{somme}}', MSG_AMP_SOMME, 'Maximum plus minimum'),
        erreur('{{mx}}', MSG_AMP_MAX, 'Maximum seul'),
        erreur('{{heures}}', MSG_AMP_HEURES, 'Écart des heures'),
    ])],
    [
        'L\'amplitude thermique est l\'écart entre la température maximale et la température '
        'minimale : maximum $-$ minimum.',
        'Le point le plus haut est à ${{mx}}~\\unit{°C}$ (vers ${{hb}}$ h) ; le plus bas est à '
        '${{mn}}~\\unit{°C}$ (vers ${{ha}}$ h).',
        '${{mx}}-({{mn}})=' + couleur('{{amp}}') + '$ : l\'amplitude est de $' + couleur('{{amp}}')
        + '~\\unit{°C}$.{{if:mn<0| Soustraire un nombre négatif revient à ajouter son opposé.}}',
    ],
    'Repère le point le plus haut et le point le plus bas de la courbe, et lis leur température sur '
    'l\'axe vertical : l\'une d\'elles peut être négative.',
    ['L >= 3', 'mn != 0', 'heures != amp', 'heures != somme', 'heures != mx'],
)

P12_FIXES = {'r%d' % k: 7 * k + 3 for k in range(11)}
# bruit des points intérieurs (mod 3) : tout à -1, tout à +1, alterné, pour borner les sauts
P12_BRUITS = [{'r%d' % k: 0 for k in range(11)}, {'r%d' % k: 2 for k in range(11)},
              {'r%d' % k: k % 3 for k in range(11)}]


def verifier_p12(nom, v):
    def controle(w):
        ys = [w['y%d' % k] for k in range(11)]
        assert min(ys) == w['mn'] and max(ys) == w['mx'], ys
        assert ys.index(max(ys)) == w['b'], ys
        assert ys.count(max(ys)) == 1 and ys[w['a']] == min(ys), ys
        assert -4 <= min(ys) and max(ys) <= 24
        assert max(abs(ys[k] - ys[k + 1]) for k in range(10)) <= 7, ('saut trop grand', ys)
    for fixes in [P12_FIXES] + P12_BRUITS:
        verifier(nom, v, fixes=fixes, controle=controle)


def specs_p12():
    out = []
    cas = [premier(P12_TEMPERATURES, lambda w: w['mn'] < -1 and w['amp'] == 12, P12_FIXES)[0],
           premier(P12_TEMPERATURES, lambda w: w['mn'] > 3 and w['amp'] == 9, P12_FIXES)[0],
           premier(P12_TEMPERATURES, lambda w: w['mn'] == -4 and w['amp'] == 16 and w['a'] < w['b'],
                   P12_FIXES)[0],
           premier(P12_TEMPERATURES, lambda w: w['mn'] == -1 and w['amp'] == 8 and w['a'] > w['b'],
                   P12_FIXES)[0]]
    for tirees, w in cas:
        nom = 'minimum %d °C, maximum %d °C' % (w['mn'], w['mx'])
        out += [
            spec('Amplitude thermique : %s : %d' % (nom, w['amp']), 0, tirees, 'correct',
                 [str(w['amp'])]),
            spec('Amplitude thermique : %s : erreur maximum plus minimum' % nom, 0, tirees,
                 'incorrect', [str(w['somme'])], MSG_AMP_SOMME),
            spec('Amplitude thermique : %s : erreur maximum seul' % nom, 0, tirees, 'incorrect',
                 [str(w['mx'])], MSG_AMP_MAX),
            spec('Amplitude thermique : %s : erreur écart des heures' % nom, 0, tirees, 'incorrect',
                 [str(w['heures'])], MSG_AMP_HEURES),
        ]
    tirees, w = cas[0]
    out += [
        spec('Amplitude thermique : %d saisi %d,0 : forme non optimale' % (w['amp'], w['amp']), 0,
             tirees, 'unoptimal_form', ['%d{,}0' % w['amp']], None, ['zeros']),
        spec('Amplitude thermique : le minimum seul (%d) est refusé' % w['mn'], 0, tirees,
             'incorrect', [str(w['mn'])]),
        spec('Amplitude thermique : l\'opposé de l\'amplitude est refusé', 0, tirees, 'incorrect',
             [str(-w['amp'])]),
    ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('1bd7378d', [P9_IQ, P9_PART],
        reindexer(specs_p9_iq(), 0) + reindexer(specs_p9_part(), 1),
        [verifier_p9_iq, verifier_p9_part])
ajouter('b73677c8', [P10_PHRASES], specs_p10(), [verifier_p10])
ajouter('7a56029d', [P11_BARRES], specs_p11(), [verifier_p11])
ajouter('6f3c6c5f', [P12_TEMPERATURES], specs_p12(), [verifier_p12])
