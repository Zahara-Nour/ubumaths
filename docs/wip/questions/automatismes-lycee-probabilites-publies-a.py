"""Ajoute les variations validées à 3 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-probabilites-publies/ (chantier automatismes-lycee-probabilites :
fiches P1 à P3, lot A).

Phase 0 : section « Variations de modèles publiés » de docs/wip/automatismes-lycee-probabilites-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. 78dcb478 n'a pas de `shared` : chaque variation écrit tout. 247fddd1 et 1b8ae7a8
ont `shared.blankDefaults.acceptDecimal` : les variations n'écrivent aucun `blankDefaults` (il
remplacerait celui de `shared` en bloc).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère les tirages
  (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se confondent ; les
  conditions écartent les tirages où cela arrive. Messages sans variable ni formule (écriture
  ordinaire). Quand l'espace des tirages dépasse LIMITE_ENUM, `verifier` tire 40 000 tirages au
  hasard (graine fixe) au lieu de tout énumérer. Une case d'intervalle est comparée comme un texte.
- P1 (78dcb478, 6e et 2de, point 2-497) : v5 QCM « lequel peut être une probabilité ? » (un bon
  nombre décimal, fraction ou pourcentage ; trois faux de trois familles parmi : décimal > 1,
  fraction > 1, pourcentage > 100 %, second décimal > 1). v6 six nombres tirés parmi 24 écritures (6 familles
  × 4), 2 à 4 convenables (pas 3), au moins une valeur de bord (0 ou 1) et un pourcentage > 100 % ;
  erreurs : le complément, 0 et 1 écartés, pourcentage > 100 % accepté. v7 énoncé « dfrac{?}{d} » (d de 3 à 9) : l'élève
  donne le numérateur, entier de 1 à d − 1, jugé par règles seules (`rulesSuffice` : `predicate`
  isInteger et `ensemble` ]0 ; d[) ; pas d'erreur prévue (refusée sur une case `rulesSuffice`), un
  message de règle dit « strictement entre 0 et 1 ». Specs : 0, d, d + 1 et un décimal refusés.
  ÉCART À LA FICHE : numérateur demandé, la fraction réductible perdait un demi-point
  (`reducedFractions` du modèle, intouchable) ; « trois erreurs prévues » impossible sur cette case.
  ÉCART À LA FICHE : la variation (a + b)/d (intervalle) est retirée (décision du prof : le modèle
  est aussi en 6e, une variation ne peut pas être réservée à la 2de).
- P2 (247fddd1, 2-498) : v7 quatre épreuves (archer, pièce, contrôle, météo), sens tiré (au moins
  une réussite donnée, aucune cherchée, ou l'inverse), p entre 0,11 et 0,89 sans dernier chiffre nul.
  ÉCART À LA FICHE : « aucun pris pour exactement un » n'est pas calculable sans puissance ni
  dénombrement ; il est remplacé par « pourcentage au lieu d'une probabilité » (100 − a). « 1 − p
  d'une seule épreuve » est écrit « probabilité partagée entre les quatre tirages » (1 − p/4).
- P3 (1b8ae7a8, 2-499) : v4 dé à 4 faces, deux probabilités en fractions (dénominateur 4, 5 ou
  10, différents, numérateur de 1 à 3, fraction irréductible), une en décimal (0,05 à 0,35), la
  face 4 cherchée ; la place du décimal est tirée (trois lignes). Erreurs : une seule probabilité
  retirée de 1 (la dernière du tableau), somme des trois, numérateurs lus comme des centièmes.

Usage : python3 docs/wip/questions/automatismes-lycee-probabilites-publies-a.py scripts/questions/automatismes-lycee-probabilites-publies
"""
import itertools
import json
import math
import os
import random
import re
import sys

DOSSIER = sys.argv[1]
LIMITE_ENUM = 400000
ECHANTILLON = 40000

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'78dcb478': (4, 20), '247fddd1': (6, 33), '1b8ae7a8': (3, 21)}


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


def selon(cle, paires, defaut):
    """`{{if:cle==a|…|{{if:cle==b|…|défaut}}}}` pour des paires (valeur, texte)"""
    if not paires:
        return defaut
    (a, texte), reste = paires[0], paires[1:]
    return '{{if:%s==%s|%s|%s}}' % (cle, a, texte, selon(cle, reste, defaut))


def choisir(cle, debut, fin, prefixe):
    """Texte `{{prefixe<cle>}}` : la variable `prefixe<n>` pour n = valeur de `cle` (debut..fin)"""
    paires = [(n, '{{%s%d}}' % (prefixe, n)) for n in range(debut, fin)]
    return selon(cle, paires, '{{%s%d}}' % (prefixe, fin))


# ---------------------------------------------------------------------------------------------
# Vérification : énumère les tirages d'une variation (variables, conditions) et compare chaque
# erreur prévue à la bonne réponse de sa case. Les `{{…}}` des variables et des réponses sont
# résolus ici à la main, pas par le moteur : c'est un second calcul, indépendant de lui.
# ---------------------------------------------------------------------------------------------

def _pool(expression):
    """Valeurs d'une variable tirée : `a|b|c` ou `a..b`"""
    if '..' in expression:
        a, b = expression.split('..')
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in expression.split('|')]


ENV_FONCTIONS = {'floor': math.floor, 'ceil': math.ceil, 'abs': abs, 'min': min, 'max': max,
                 'gcd': math.gcd, 'mod': lambda a, b: a % b, 'round': round}

INTERIEUR = re.compile(r'\{\{((?:(?!\{\{|\}\}).)*)\}\}', re.S)


def _evaluer(expression, valeurs):
    expression = (expression.replace('^', '**').replace('&&', ' and ').replace('||', ' or '))
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


def _texte(nombre):
    if isinstance(nombre, bool):
        return str(int(nombre))
    if isinstance(nombre, float):
        nombre = round(nombre, 9)
        return str(int(nombre)) if nombre == int(nombre) else repr(nombre)
    return str(nombre)


def _resoudre(texte, valeurs):
    """Résout les `{{…}}` d'un texte, le plus intérieur d'abord : `{{if:c|a|b}}`, `{{eval:x}}`,
    `{{nom}}` (avec un éventuel `;d`, ignoré)"""
    def un(m):
        c = m.group(1)
        if c.startswith('if:'):
            cond, _, reste = c[3:].partition('|')
            alors, _, sinon = reste.partition('|')
            return alors if _evaluer(cond, valeurs) else sinon
        c = c.partition(';')[0]
        if c.startswith('eval:'):
            return _texte(_evaluer(c[5:], valeurs))
        return _texte(valeurs[c.strip()])
    while True:
        nouveau = INTERIEUR.sub(un, texte)
        if nouveau == texte:
            return texte
        texte = nouveau


def _nombre(modele, valeurs):
    """Valeur numérique d'une réponse écrite avec des `{{…}}` et des `\\frac`"""
    texte = _resoudre(modele, valeurs).replace('{,}', '.')
    texte = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    return round(float(eval(texte, {'__builtins__': {}}, {})), 9)


def _entier(x):
    return int(x) if x == int(x) else x


def _tirages(v):
    """Itère les dictionnaires de valeurs (variables tirées et dérivées) conformes aux conditions"""
    tirees = [x for x in v['variables'] if not x['expression'].startswith('eval:')
              and '{{' not in x['expression']]
    pools = [_pool(x['expression']) for x in tirees]
    taille = 1
    for p in pools:
        taille *= len(p)
    if taille <= LIMITE_ENUM:
        sources = itertools.product(*pools)
        mode = 'tous les tirages'
    else:
        hasard = random.Random(20261201)
        sources = (tuple(hasard.choice(p) for p in pools) for _ in range(ECHANTILLON))
        mode = 'échantillon de %d tirages sur %d' % (ECHANTILLON, taille)
    for combinaison in sources:
        valeurs = {x['name']: c for x, c in zip(tirees, combinaison)}
        for x in v['variables']:
            ex = x['expression']
            if ex.startswith('eval:'):
                valeurs[x['name']] = _evaluer(ex[5:], valeurs)
            elif '{{' in ex:
                valeurs[x['name']] = _entier(float(_resoudre(ex, valeurs).replace('{,}', '.')))
        if all(_evaluer(c, valeurs) for c in v['conditions']):
            yield valeurs, mode


def controle_tirage(nom, v, donnees):
    """Un tirage de spec doit être un tirage possible : variables dans leur plage, conditions vraies"""
    valeurs = {}
    for x in v['variables']:
        ex = x['expression']
        if ex.startswith('eval:'):
            valeurs[x['name']] = _evaluer(ex[5:], valeurs)
        elif '{{' in ex:
            valeurs[x['name']] = _entier(float(_resoudre(ex, valeurs).replace('{,}', '.')))
        else:
            if x['name'] not in donnees:
                raise SystemExit(f'{nom} : variable {x["name"]} absente du tirage {donnees}')
            if int(donnees[x['name']]) not in _pool(ex):
                raise SystemExit(f'{nom} : {x["name"]} = {donnees[x["name"]]} hors de {ex}')
            valeurs[x['name']] = int(donnees[x['name']])
    for c in v['conditions']:
        if not _evaluer(c, valeurs):
            raise SystemExit(f'{nom} : condition « {c} » fausse pour {donnees}')


def verifier(nom, v):
    total = 0
    mode = ''
    for valeurs, mode in _tirages(v):
        total += 1
        for i, b in enumerate(v['blanks']):
            if 'expectedErrors' not in b and not b['expectedAnswer'].startswith('{{'):
                continue
            texte = b.get('answerKind') == 'intervalles'
            lire = (lambda m: _resoudre(m, valeurs).replace(' ', '')) if texte \
                else (lambda m: _nombre(m, valeurs))
            bonne = lire(b['expectedAnswer'])
            vus = []
            for er in b.get('expectedErrors', []):
                val = lire(er['answer'])
                if val == bonne:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {er["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if val in vus:
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages ({mode})')


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j + 1}', v)
    for s in specs:
        controle_tirage(f'{court} spec « {s["description"]} »', variations[s['variationIndex']],
                        s['variables'])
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


# =============================================================================================
# 78dcb478 — 2-497, une probabilité est entre 0 et 1. P1 : quatre variations.
# =============================================================================================

ETAPE_PROBA = ('**Probabilité.** La probabilité d\'un évènement est un nombre compris entre $0$ et '
               '$1$ : $0$ pour un évènement impossible, $1$ pour un évènement certain.')


def chaine(cle, textes):
    """`{{if:cle==0|…|{{if:cle==1|…|dernier}}}}` pour une liste de textes (indice = valeur de `cle`)"""
    return selon(cle, list(enumerate(textes[:-1])), textes[-1])


def mt(latex):
    return '$' + latex + '$'


# (famille, tirage) → écriture LaTeX. Les valeurs de bord (0 et 1) sont en dernière position.
VALIDES = [
    ['0{,}35', '0{,}8', '0', '1'],                              # 0 décimaux
    ['\\dfrac{3}{8}', '\\dfrac{7}{10}', '\\dfrac{5}{5}', '\\dfrac{0}{7}'],  # 1 fractions
    ['35\\,\\%', '80\\,\\%', '0\\,\\%', '100\\,\\%'],              # 2 pourcentages
]
INVALIDES = [
    ['1{,}2', '1{,}05', '2{,}5', '1{,}5'],                       # 0 décimaux plus grands que 1
    ['\\dfrac{3}{2}', '\\dfrac{7}{5}', '\\dfrac{9}{8}', '\\dfrac{5}{3}'],  # 1 fractions plus grandes que 1
    ['120\\,\\%', '150\\,\\%', '105\\,\\%', '200\\,\\%'],         # 2 pourcentages au-delà de 100
    ['1{,}8', '3{,}2', '1{,}25', '2{,}1'],                       # 3 autres décimaux plus grands que 1
]
def texte_qcm_valide():
    """Le bon nombre du QCM : famille `f`, tirage `p` (les 4 tirages hors valeurs de bord)"""
    pools = [['0{,}35', '0{,}8', '0{,}05', '0{,}6'],
             ['\\dfrac{3}{8}', '\\dfrac{7}{10}', '\\dfrac{1}{6}', '\\dfrac{5}{9}'],
             ['35\\,\\%', '80\\,\\%', '5\\,\\%', '60\\,\\%']]
    return selon('f', [(f, chaine('p', [mt(t) for t in pools[f]])) for f in range(2)],
                 chaine('p', [mt(t) for t in pools[2]]))


def texte_qcm_faux(g, q):
    return selon(g, [(f, chaine(q, [mt(t) for t in INVALIDES[f]])) for f in range(3)],
                 chaine(q, [mt(t) for t in INVALIDES[3]]))


P1_QCM = variation(
    'Lequel de ces nombres peut être une probabilité ?\n\n```choix\n- ' + texte_qcm_valide()
    + '\n- ' + texte_qcm_faux('g1', 'q1') + '\n- ' + texte_qcm_faux('g2', 'q2')
    + '\n- ' + texte_qcm_faux('g3', 'q3') + '\n```',
    [var('f', '0..2'), var('p', '0..3'), var('x', '0..3'), var('q1', '0..3'), var('q2', '0..3'),
     var('q3', '0..3'), var('g1', 'eval:mod(x+1,4)'), var('g2', 'eval:mod(x+2,4)'),
     var('g3', 'eval:mod(x+3,4)')],
    [case('0')],
    [
        ETAPE_PROBA,
        'Un pourcentage se compare à $100\\,\\%$ : $100\\,\\%$ correspond à $1$. Un seul nombre est '
        'compris entre $0$ et $1$ : ' + texte_qcm_valide() + '.',
        'Les trois autres sont plus grands que $1$ (ou que $100\\,\\%$) : ils ne '
        'peuvent pas être une probabilité.',
    ],
    'Compare chaque nombre à $0$ et à $1$ (un pourcentage se compare à $100\\,\\%$). Une probabilité '
    'ne peut pas être plus grande que $1$.',
)


def specs_p1_qcm():
    out = []
    for f, p, x, qs in [(0, 1, 3, (0, 1, 2)), (1, 2, 0, (3, 0, 1)), (2, 0, 2, (2, 2, 3)),
                        (0, 3, 1, (1, 3, 0))]:
        v = {'f': f, 'p': p, 'x': x, 'q1': qs[0], 'q2': qs[1], 'q3': qs[2]}
        nom = 'QCM, famille %d, tirage %d' % (f, p)
        out.append(spec('%s : le bon nombre' % nom, 0, v, 'correct', ['0']))
        for k in (1, 2, 3):
            out.append(spec('%s : nombre hors de [0 ; 1], choix %d' % (nom, k), 0, v, 'incorrect',
                            [str(k)]))
    return out


# Six nombres : la case 3-1 de la famille `k` (0 à 2 valides, 3 à 5 non) et le tirage `p`.
FAMILLES6 = [VALIDES[0], VALIDES[1], VALIDES[2],
             ['1{,}2', '3{,}2', '2{,}5', '1{,}05'],
             ['\\dfrac{3}{2}', '\\dfrac{11}{10}', '\\dfrac{7}{5}', '\\dfrac{9}{8}'],
             ['120\\,\\%', '150\\,\\%', '105\\,\\%', '200\\,\\%']]


def texte6(i):
    return selon('k%d' % i, [(k, chaine('p%d' % i, [mt(t) for t in FAMILLES6[k]]))
                             for k in range(5)],
                 chaine('p%d' % i, [mt(t) for t in FAMILLES6[5]]))


MSG_P1_COMPLEMENT = ('Tu as compté les nombres qui ne peuvent pas être une probabilité : on demande '
                     'ceux qui le peuvent.')
MSG_P1_BORNES = ('Tu n\'as pas compté 0 ni 1 : une probabilité peut valoir 0 (évènement impossible) '
                 'ou 1 (évènement certain).')
MSG_P1_POURCENT = ('Un pourcentage au-delà de 100 % n\'est pas une probabilité : 100 % correspond à '
                   '1, le maximum.')

VARS6 = ([var('c%d' % i, '0..23') for i in range(1, 7)]
         + [var('k%d' % i, 'eval:floor(c%d/4)' % i) for i in range(1, 7)]
         + [var('p%d' % i, 'eval:mod(c%d,4)' % i) for i in range(1, 7)]
         + [var('v%d' % i, '{{if:k%d<=2|1|0}}' % i) for i in range(1, 7)]
         + [var('b%d' % i, '{{if:k%d<=2|{{if:p%d>=2|1|0}}|0}}' % (i, i)) for i in range(1, 7)]
         + [var('z%d' % i, '{{if:k%d==5|1|0}}' % i) for i in range(1, 7)]
         + [var('cnt', 'eval:v1+v2+v3+v4+v5+v6'), var('bdc', 'eval:b1+b2+b3+b4+b5+b6'),
            var('zc', 'eval:z1+z2+z3+z4+z5+z6')])
COND6 = (['c%d != c%d' % (i, j) for i in range(1, 7) for j in range(i + 1, 7)]
         + ['cnt >= 2', 'cnt <= 4', 'cnt != 3', 'bdc >= 1', 'zc >= 1', 'cnt - bdc >= 1',
            'cnt - bdc != 6 - cnt', 'cnt + zc != 6 - cnt', 'cnt - bdc != cnt + zc'])

P1_SIX = variation(
    'Parmi ces six nombres, combien peuvent être la probabilité d\'un évènement ?\n\n'
    + ' ; '.join(texte6(i) for i in range(1, 7)) + '\n\n$?$ nombres',
    VARS6,
    [case('{{cnt}}', [
        erreur('{{eval:6-cnt}}', MSG_P1_COMPLEMENT, 'Les nombres qui ne conviennent pas'),
        erreur('{{eval:cnt-bdc}}', MSG_P1_BORNES, '0 et 1 écartés'),
        erreur('{{eval:cnt+zc}}', MSG_P1_POURCENT, 'Pourcentage supérieur à 100 accepté'),
    ])],
    [
        ETAPE_PROBA,
        'Un pourcentage se compare à $100\\,\\%$ ($100\\,\\%$ correspond à $1$). On regarde chaque '
        'nombre : ' + ' ; '.join('%s : {{if:v%d==1|oui|non}}' % (texte6(i), i) for i in range(1, 7))
        + '.',
        'Il y en a ${{cnt}}$ qui sont compris entre $0$ et $1$ (bornes comprises) : '
        '$' + couleur('{{cnt}}') + '$ nombres.',
    ],
    'Compare chaque nombre à $0$ et à $1$ (un pourcentage se compare à $100\\,\\%$). Les nombres $0$ '
    'et $1$ eux-mêmes peuvent-ils être des probabilités ?',
    COND6,
)


def specs_p1_six():
    out = []
    # (k, p) de chaque nombre, c = 4k + p
    for slots in [[(5, 1), (5, 0), (1, 2), (1, 1), (5, 3), (3, 0)],
                  [(5, 3), (2, 3), (3, 0), (0, 0), (4, 1), (3, 1)],
                  [(5, 2), (1, 1), (4, 3), (1, 2), (0, 3), (1, 3)],
                  [(1, 1), (3, 1), (2, 3), (1, 0), (0, 1), (5, 2)]]:
        v = {}
        cnt = bdc = zc = 0
        for i, (k, p) in enumerate(slots, 1):
            v['c%d' % i] = 4 * k + p
            cnt += k <= 2
            bdc += (k <= 2 and p >= 2)
            zc += k == 5
        nom = 'six nombres, %d convenables' % cnt
        out.append(spec('%s : %d' % (nom, cnt), 0, v, 'correct', [str(cnt)]))
        out += [
            spec('%s : erreur nombres qui ne conviennent pas' % nom, 0, v, 'incorrect',
                 [str(6 - cnt)], MSG_P1_COMPLEMENT),
            spec('%s : erreur 0 et 1 écartés' % nom, 0, v, 'incorrect', [str(cnt - bdc)],
                 MSG_P1_BORNES),
            spec('%s : erreur pourcentage au-delà de 100' % nom, 0, v, 'incorrect',
                 [str(cnt + zc)], MSG_P1_POURCENT),
        ]
    return out


MSG_P1_ENTRE = ('Un évènement ni certain ni impossible a une probabilité strictement comprise entre '
                '0 et 1 : ni 0, ni 1, ni plus que 1.')

P1_FRACTION = variation(
    'Complète pour que cette fraction puisse être la probabilité d\'un évènement ni certain ni '
    'impossible : donne le numérateur.\n\n$$\\dfrac{?}{ {{d}} }$$',
    [var('d', '3..9')],
    [case('1', None,
          {'rulesSuffice': True,
           'validationRules': [
               {'type': 'predicate', 'predicate': 'isInteger'},
               {'type': 'ensemble', 'ensemble': ']0;{{d}}[', 'description': MSG_P1_ENTRE}]})],
    [
        ETAPE_PROBA,
        'L\'évènement n\'est ni certain ni impossible : sa probabilité n\'est ni $0$ ni $1$. La '
        'fraction doit donc être strictement comprise entre $0$ et $1$ : le numérateur est '
        'strictement compris entre $0$ et ${{d}}$.',
        'Par exemple $' + couleur('1') + '$. Tout entier de $1$ à ${{eval:d-1}}$ convient.',
    ],
    'Une probabilité est entre $0$ et $1$. Ici l\'évènement ne peut être ni impossible ni certain : '
    'quelles valeurs du numérateur éviter, des deux côtés ?',
)


def specs_p1_fraction():
    out = []
    for d in (3, 4, 7, 9):
        v = {'d': d}
        nom = 'dénominateur %d' % d
        for n in sorted({1, 2, d - 1}):
            out.append(spec('Numérateur, %s : %d accepté' % (nom, n), 0, v, 'correct', [str(n)]))
        for n, lib in [(0, '0 (impossible)'), (d, '%d (certain)' % d), (d + 1, '%d (plus grand que 1)' % (d + 1))]:
            out.append(spec('Numérateur, %s : %s refusé' % (nom, lib), 0, v, 'incorrect', [str(n)]))
        out.append(spec('Numérateur, %s : décimal refusé' % nom, 0, v, 'incorrect', ['1{,}5']))
    return out


# =============================================================================================
# 247fddd1 — 2-498, évènement contraire. P2 : « au moins une réussite » et « aucune ».
# =============================================================================================

MSG_P2_RECOPIE = ('Tu as recopié la probabilité donnée : on demande celle de l\'évènement '
                  'contraire.')
MSG_P2_PARTAGE = ('La probabilité donnée concerne déjà les quatre épreuves ensemble : il ne faut '
                  'pas la partager entre les quatre.')
MSG_P2_POURCENT = ('Une probabilité est un nombre entre 0 et 1 : écris-la comme un nombre entre 0 '
                   'et 1, pas en pourcentage.')

CONTEXTES_P2 = ['Un archer tire quatre flèches sur une cible.',
                'On lance quatre fois une pièce truquée.',
                'Un contrôle examine quatre pièces prises au hasard.',
                'On observe la météo pendant quatre jours de suite.']
AU_MOINS = ['que l\'archer atteigne la cible au moins une fois',
            'qu\'on obtienne au moins une fois pile',
            'qu\'au moins une des quatre pièces soit défectueuse',
            'qu\'il pleuve au moins un jour']
AUCUN = ['que l\'archer n\'atteigne jamais la cible',
         'qu\'on n\'obtienne jamais pile',
         'qu\'aucune des quatre pièces ne soit défectueuse',
         'qu\'il ne pleuve aucun jour']

P2_AUCUNE = variation(
    chaine('t', CONTEXTES_P2) + '\n\nLa probabilité {{if:s==0|' + chaine('t', AU_MOINS) + '|'
    + chaine('t', AUCUN) + '}} est ${{eval:a/100;d}}$.\n\nQuelle est la probabilité {{if:s==0|'
    + chaine('t', AUCUN) + '|' + chaine('t', AU_MOINS) + '}} ? Donne le résultat sous la forme d\'une fraction irréductible ou d\'un nombre décimal.'
    '\n\n$$?$$',
    [var('t', '0..3'), var('s', '0..1'), var('a', '11..89')],
    [case('{{eval:1-a/100}}', [
        erreur('{{eval:a/100;d}}', MSG_P2_RECOPIE, 'Probabilité donnée recopiée'),
        erreur('{{eval:1-a/400;d}}', MSG_P2_PARTAGE, 'Probabilité partagée entre les quatre tirages'),
        erreur('{{eval:100-a}}', MSG_P2_POURCENT, 'Pourcentage au lieu d\'une probabilité'),
    ])],
    [
        '**Évènement contraire.** $P(\\text{non } A) = 1 - P(A)$ : un évènement et son contraire ont '
        'des probabilités de somme $1$.',
        'Le contraire de « au moins une fois » est « aucune fois » (et inversement) : les deux '
        'évènements ne peuvent pas se produire ensemble et, à eux deux, ils couvrent tous les cas. '
        'On n\'a pas à étudier chaque tirage un par un.',
        '$1 - {{eval:a/100;d}} = ' + couleur('{{eval:1-a/100;d}}') + '$.',
    ],
    'Quel est l\'évènement contraire de celui dont on te donne la probabilité ? Les quatre épreuves '
    'ne se traitent pas une par une.',
    ['mod(a,10) != 0'],
)


def specs_p2():
    out = []
    for t, s, a in [(0, 0, 37), (1, 1, 64), (2, 0, 82), (3, 1, 19), (2, 1, 55)]:
        v = {'t': t, 's': s, 'a': a}
        bonne = (100 - a) / 100
        nom = 'contexte %d, sens %d, p = %d %%' % (t, s, a)
        dec = ('%.2f' % bonne).rstrip('0').rstrip('.').replace('.', '{,}')
        out.append(spec('Au moins une / aucune, %s : %s' % (nom, dec), 0, v, 'correct', [dec]))
        out.append(spec('Au moins une / aucune, %s : virgule simple' % nom, 0, v, 'correct',
                        [dec.replace('{,}', ',')]))
        g = math.gcd(100 - a, 100)
        out.append(spec('Au moins une / aucune, %s : fraction irréductible' % nom, 0, v, 'correct',
                        ['\\frac{%d}{%d}' % ((100 - a) // g, 100 // g)]))
        if g > 1:
            out.append(spec('Au moins une / aucune, %s : fraction non réduite, demi-point' % nom, 0,
                            v, 'unoptimal_form', ['\\frac{%d}{100}' % (100 - a)], None,
                            ['reducedFractions']))
        d2 = lambda x: ('%.4f' % x).rstrip('0').rstrip('.').replace('.', '{,}')
        out += [
            spec('Au moins une / aucune, %s : erreur recopie' % nom, 0, v, 'incorrect',
                 [d2(a / 100)], MSG_P2_RECOPIE),
            spec('Au moins une / aucune, %s : erreur partage' % nom, 0, v, 'incorrect',
                 [d2(1 - a / 400)], MSG_P2_PARTAGE),
            spec('Au moins une / aucune, %s : erreur pourcentage' % nom, 0, v, 'incorrect',
                 [str(100 - a)], MSG_P2_POURCENT),
        ]
    return out


# =============================================================================================
# 1b8ae7a8 — 2-499, loi d'un dé truqué. P3 : dé à quatre faces, fractions et décimal mêlés.
# =============================================================================================

MSG_P3_UNE = ('Tu as retiré de 1 une seule probabilité : il faut retirer les trois probabilités '
              'connues.')
MSG_P3_SOMME = ('Tu as donné la somme des trois probabilités connues : la probabilité cherchée est '
                'ce qu\'il manque pour arriver à 1.')
MSG_P3_CONVERSION = ('Tu as pris les numérateurs des fractions pour des centièmes : convertis '
                     'd\'abord chaque fraction en décimal.')

FA = '\\dfrac{ {{n1}} }{ {{dd1}} }'
FB = '\\dfrac{ {{n2}} }{ {{dd2}} }'
FC = '{{eval:c/100;d}}'

P3_QUATRE = variation(
    'On lance un dé truqué à quatre faces. Le tableau donne la probabilité d\'obtenir chacune des '
    'trois premières faces ; celle de la face $4$ est effacée.\n\n| Face | Probabilité |\n|---|---|\n'
    '| $1$ | {{if:o==0|$' + FC + '$|$' + FA + '$}} |\n'
    '| $2$ | {{if:o==0|$' + FA + '$|{{if:o==1|$' + FC + '$|$' + FB + '$}}}} |\n'
    '| $3$ | {{if:o==2|$' + FC + '$|$' + FB + '$}} |\n'
    '| $4$ | … |\n\n'
    'Quelle est la probabilité d\'obtenir la face $4$ ? Donne le résultat sous la forme d\'une '
    'fraction irréductible ou d\'un nombre décimal.\n\n$$?$$',
    [var('o', '0..2'), var('dd1', '4|5|10'), var('dd2', '4|5|10'), var('n1', '1..3'),
     var('n2', '1..3'), var('cj', '1..7'), var('c', 'eval:5*cj'),
     var('fA', 'eval:n1*100/dd1'), var('fB', 'eval:n2*100/dd2'), var('S', 'eval:fA+fB+c'),
     var('R', 'eval:100-S'), var('dern', '{{if:o==2|{{c}}|{{fB}}}}')],
    [case('{{eval:R/100}}', [
        erreur('{{eval:1-dern/100;d}}', MSG_P3_UNE, 'Une seule probabilité retirée'),
        erreur('{{eval:S/100;d}}', MSG_P3_SOMME, 'Somme des trois donnée'),
        erreur('{{eval:1-(n1+n2+c)/100;d}}', MSG_P3_CONVERSION,
               'Numérateurs lus comme des centièmes'),
    ])],
    [
        '**Somme des issues.** Les probabilités de toutes les issues d\'une expérience ont pour '
        'somme $1$.',
        'On écrit les trois probabilités connues en décimaux : $\\dfrac{ {{n1}} }{ {{dd1}} }='
        '{{eval:fA/100;d}}$, $\\dfrac{ {{n2}} }{ {{dd2}} }={{eval:fB/100;d}}$ et ${{eval:c/100;d}}$. '
        'Leur somme est ${{eval:S/100;d}}$.',
        '$P(\\text{face } 4)=1-{{eval:S/100;d}}=' + couleur('{{eval:R/100;d}}') + '$.',
    ],
    'La somme des probabilités des quatre faces vaut $1$. Commence par écrire les trois '
    'probabilités connues sous la même forme (par exemple en décimaux).',
    ['gcd(n1,dd1) == 1', 'gcd(n2,dd2) == 1', 'dd1 != dd2', 'S >= 40', 'S <= 90', 'S != 50',
     'dern != S', '(n1+n2+c) != S', '(n1+n2+c) != 100-dern', 'S != 100-dern',
     '1-(n1+n2+c)/100 != 1-dern/100'],
)


def specs_p3():
    out = []
    for o, d1, d2, n1, n2, cj in [(0, 4, 5, 1, 1, 2), (1, 5, 10, 2, 1, 7), (2, 5, 10, 2, 1, 3),
                                  (1, 5, 4, 1, 1, 4), (2, 4, 10, 3, 1, 1)]:
        v = {'o': o, 'dd1': d1, 'dd2': d2, 'n1': n1, 'n2': n2, 'cj': cj}
        fA, fB, c = n1 * 100 // d1, n2 * 100 // d2, 5 * cj
        S = fA + fB + c
        R = 100 - S
        dern = c if o == 2 else fB
        g = math.gcd(R, 100)
        dec = lambda x: ('%.4f' % (x / 100)).rstrip('0').rstrip('.').replace('.', '{,}')
        nom = 'dé à 4 faces, %d/%d, %d/%d, %s' % (n1, d1, n2, d2, dec(c))
        out.append(spec('%s : %s' % (nom, dec(R)), 0, v, 'correct', [dec(R)]))
        out.append(spec('%s : fraction irréductible %d/%d' % (nom, R // g, 100 // g), 0, v,
                        'correct', ['\\frac{%d}{%d}' % (R // g, 100 // g)]))
        out += [
            spec('%s : erreur une seule probabilité retirée' % nom, 0, v, 'incorrect',
                 [dec(100 - dern)], MSG_P3_UNE),
            spec('%s : erreur somme des trois' % nom, 0, v, 'incorrect', [dec(S)], MSG_P3_SOMME),
            spec('%s : erreur numérateurs lus comme des centièmes' % nom, 0, v, 'incorrect',
                 [dec(100 - (n1 + n2 + c))], MSG_P3_CONVERSION),
        ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('78dcb478', [P1_QCM, P1_SIX, P1_FRACTION],
        reindexer(specs_p1_qcm(), 0) + reindexer(specs_p1_six(), 1)
        + reindexer(specs_p1_fraction(), 2))
ajouter('247fddd1', [P2_AUCUNE], specs_p2())
ajouter('1b8ae7a8', [P3_QUATRE], specs_p3())
