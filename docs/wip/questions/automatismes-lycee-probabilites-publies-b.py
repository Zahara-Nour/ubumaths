"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-probabilites-publies/ (chantier automatismes-lycee-probabilites :
fiches P4 à P7, lot B).

Phase 0 : section « Variations de modèles publiés » de docs/wip/automatismes-lycee-probabilites-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. Les quatre exports ont un `shared` (acceptDecimal) que les variations n'écrasent pas.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère les tirages
  (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se confondent ; les
  conditions écartent les tirages où cela arrive. Messages en écriture ordinaire (ni variable ni formule ;
  un `{{if:…}}` seulement quand la nature de l'erreur change avec le tirage).
- Les urnes aux numéros listés (52796a6c v3, 5ba712bc v4) viennent de tables construites ici, avec une
  graine fixe, puis écrites en `{{if:t==…}}` : le script choisit des urnes qui piègent, les contrôle, et le
  moteur n'a qu'à lire la table. Les numéros listés sont écrits en maths (`$2 \\; ; \\; 5$`).
- Une fraction est écrite réduite ; la forme non réduite est acceptée au demi-point (`reducedFractions`),
  un décimal exact est accepté (`acceptDecimal` du `shared`).
- P4 (52796a6c, 2de) : v3 deux urnes de tailles différentes (5 à 12 boules, numéros de 1 à 20), évènement
  tiré (≥ s, impair, multiple de 3, premier) ; 24 urnes construites (6 par évènement) : 2 pièges où l'urne
  qui a le plus de boules favorables est la moins probable, dans chaque sens, 1 égalité, et 1 cas sans
  piège. Choix E / F / autant (la bonne réponse est le premier choix, le moteur les mélange). v4 N cartes
  (13 à 20), A pair ou multiple de 3, B « ≥ s » ou « < s », « A ou B » ou « A et B » (tiré), fraction.
  ÉCART À LA FICHE : trois erreurs communes aux deux sens : A + B additionnés (« ou » compté deux fois),
  l'autre question (« et » donné pour « ou » et l'inverse), B seul (la fiche ne prévoyait que les deux
  premières ; la troisième remplit la case).
- P5 (b28ed4fa, 4e) : v9 deux dés à quatre faces, somme s de 2 à 8, 16 issues. Erreurs : 1/7 (sept sommes
  prises pour des issues), k/8 (dénominateur 4 + 4), puis 1/16 pour toute somme.
  ÉCART À LA FICHE : pour s = 2 et s = 8, 1/16 est la bonne réponse ; la 3e erreur y devient 1/4 (le
  dénominateur 4, nombre de faces).
- P6 (5ba712bc, 1re spé) : v4 deux urnes de 4 à 7 boules (numéros de 1 à 12), pile ou face choisit l'urne,
  évènement tiré (pair, impair, multiple de 3, premier) ; 20 couples d'urnes construits. Erreurs :
  toutes les boules ensemble, probabilités additionnées sans moyenne, puis « 1 compté parmi les premiers »
  (évènement premier : un 1 est toujours dans une urne) ou « urne A seule » (autres évènements).
  ÉCART À LA FICHE : la 3e erreur de la fiche (1 compté premier) n'existe que pour « premier » ; pour les
  trois autres évènements elle est remplacée par « urne A seule ».
- P7 (0bcf9fae, 1re spé) : v4 arbre A / Ā, C / C̄ avec la branche Ā → C notée x (et Ā → C̄ notée 1 − x),
  P(A) = 0,a, P_A(C) = 0,b, P(C) donnée ; x = k/10. Erreurs : x non divisé par P(Ā), branche vers C̄
  donnée, P(C) divisé par P(Ā). v5 énoncé en pourcentages (médiathèque : E enfant, F livre numérique),
  P(E) = 10 a %, P_E(F) = 10 b %, P_Ē(F) = 10 c % (l'une des deux dernières parfois donnée par son
  contraire) ; quatre égalités sur P(E ∩ F), P(E ∩ F̄), P_Ē(F), P(F), une seule vraie (tirée), les
  fausses étant les erreurs de la fiche (P_E(F) pris pour l'intersection, contraire pris pour la
  branche, complément oublié, P(E ∩ F) + P_Ē(F) sans pondérer). Toutes les valeurs sont des pourcentages
  entiers.

Usage : python3 docs/wip/questions/automatismes-lycee-probabilites-publies-b.py scripts/questions/automatismes-lycee-probabilites-publies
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
ORIGINE = {'9852d62c': (2, 7), '86e43598': (2, 4), '98db0948': (3, 6), 'acaa7317': (3, 7)}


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
            bonne = _nombre(b['expectedAnswer'], valeurs)
            vus = []
            for er in b.get('expectedErrors', []):
                val = _nombre(er['answer'], valeurs)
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



from fractions import Fraction  # noqa: E402

# id court → (variations, specs) d'origine en prod (export du 2026-12-02)
ORIGINE = {'52796a6c': (2, 26), 'b28ed4fa': (8, 58), '5ba712bc': (3, 16), '0bcf9fae': (3, 18)}

PREMIERS = {2, 3, 5, 7, 11, 13, 17, 19, 23}


def pioche(rng, valeurs):
    valeurs = list(valeurs)
    return valeurs[int(rng.random() * len(valeurs))]


def urne(rng, taille, vmax):
    """`taille` numéros distincts de 1 à vmax, rangés (mélange de Fisher-Yates avec random())"""
    pool = list(range(1, vmax + 1))
    for k in range(len(pool) - 1, 0, -1):
        j = int(rng.random() * (k + 1))
        pool[k], pool[j] = pool[j], pool[k]
    return sorted(pool[:taille])


def convient(c, s, x):
    """c : 0 supérieur ou égal à s, 1 impair, 2 multiple de 3, 3 premier"""
    if c == 0:
        return x >= s
    if c == 1:
        return x % 2 == 1
    if c == 2:
        return x % 3 == 0
    return x in PREMIERS


def convient_pf(c, x):
    """c : 0 pair, 1 impair, 2 multiple de 3, 3 premier"""
    if c == 0:
        return x % 2 == 0
    return convient(c, 0, x)


def liste_texte(nombres):
    return '$' + ' \\; ; \\; '.join(str(x) for x in nombres) + '$'


def table_nombre(valeurs):
    """Texte `{{if:t==0|…}}` d'une liste de nombres (un par tirage t)"""
    return selon('t', [(t, str(v)) for t, v in enumerate(valeurs[:-1])], str(valeurs[-1]))


def table_texte(textes):
    return selon('t', [(t, v) for t, v in enumerate(textes[:-1])], textes[-1])


# =============================================================================================
# 52796a6c — 2-500, urne numérotée. P4 v3 : comparer deux urnes.
# =============================================================================================

MODES_URNES = ['t0', 't1', 'eg', 't0', 't1', 'n']


def configs_urnes():
    rng = random.Random(527960)
    sortie = []
    for c in range(4):
        for rang, mode in enumerate(MODES_URNES):
            for _ in range(2000000):
                s = pioche(rng, range(8, 16)) if c == 0 else 0
                nE, nF = pioche(rng, range(5, 13)), pioche(rng, range(5, 13))
                if abs(nE - nF) < 2:
                    continue
                LE, LF = urne(rng, nE, 20), urne(rng, nF, 20)
                VE = [x for x in LE if convient(c, s, x)]
                VF = [x for x in LF if convient(c, s, x)]
                fE, fF = len(VE), len(VF)
                if not (2 <= fE <= nE - 1 and 2 <= fF <= nF - 1):
                    continue
                pE, pF = fE * nF, fF * nE
                if mode == 't0':
                    ok = pE > pF and fF > fE
                elif mode == 't1':
                    ok = pF > pE and fE > fF
                elif mode == 'eg':
                    ok = pE == pF
                else:
                    ok = pE > pF and fE >= fF if c % 2 == 0 else pF > pE and fF >= fE
                if ok and all((x['LE'], x['LF']) != (LE, LF) for x in sortie):
                    w = 0 if pE > pF else 1 if pF > pE else 2
                    sortie.append(dict(c=c, s=s, w=w, nE=nE, nF=nF, fE=fE, fF=fF, LE=LE, LF=LF,
                                       VE=VE, VF=VF))
                    break
            else:
                raise SystemExit('urnes : aucun tirage pour c=%d mode %s' % (c, mode))
    return sortie


URNES = configs_urnes()
NB_URNES = len(URNES)

EV_URNES = ('{{if:c==0|supérieur ou égal à ${{s}}$|{{if:c==1|impair|'
            '{{if:c==2|un multiple de $3$|un nombre premier}}}}}}')

P4_URNES = variation(
    'Deux urnes contiennent des boules indiscernables au toucher, chacune portant un numéro.\n\n'
    'L\'urne $E$ contient ${{nE}}$ boules, numérotées : '
    + table_texte([liste_texte(u['LE']) for u in URNES]) + '.\n\n'
    'L\'urne $F$ contient ${{nF}}$ boules, numérotées : '
    + table_texte([liste_texte(u['LF']) for u in URNES]) + '.\n\n'
    'On tire une boule au hasard dans chaque urne. Dans quelle urne est-il le plus probable que le '
    'numéro tiré soit ' + EV_URNES + ' ?\n\n'
    '```choix\n'
    '- {{if:w==0|dans l\'urne $E$|{{if:w==1|dans l\'urne $F$|autant dans l\'une que dans l\'autre}}}}\n'
    '- {{if:w==0|dans l\'urne $F$|dans l\'urne $E$}}\n'
    '- {{if:w==2|dans l\'urne $F$|autant dans l\'une que dans l\'autre}}\n'
    '```',
    [var('t', '0..%d' % (NB_URNES - 1)),
     var('c', table_nombre([u['c'] for u in URNES])),
     var('s', table_nombre([u['s'] for u in URNES])),
     var('w', table_nombre([u['w'] for u in URNES])),
     var('nE', table_nombre([u['nE'] for u in URNES])),
     var('fE', table_nombre([u['fE'] for u in URNES])),
     var('nF', table_nombre([u['nF'] for u in URNES])),
     var('fF', table_nombre([u['fF'] for u in URNES]))],
    [case('0')],
    [
        'Les deux urnes n\'ont pas le même nombre de boules : on compare des **probabilités** '
        '$\\dfrac{\\text{boules qui conviennent}}{\\text{boules de l\'urne}}$, pas des nombres de '
        'boules qui conviennent.',
        'Urne $E$ : les numéros qui conviennent sont ' + table_texte([liste_texte(u['VE']) for u in URNES])
        + ', soit ${{fE}}$ boules sur ${{nE}}$ : $P_E=\\dfrac{ {{fE}} }{ {{nE}} }$. Urne $F$ : '
        + table_texte([liste_texte(u['VF']) for u in URNES]) + ', soit ${{fF}}$ boules sur ${{nF}}$ : '
        '$P_F=\\dfrac{ {{fF}} }{ {{nF}} }$.',
        'Au même dénominateur ${{eval:nE*nF}}$ : $P_E=\\dfrac{ {{eval:fE*nF}} }{ {{eval:nE*nF}} }$ et '
        '$P_F=\\dfrac{ {{eval:fF*nE}} }{ {{eval:nE*nF}} }$. {{if:w==0|La probabilité est plus grande '
        'dans l\'urne $E$.|{{if:w==1|La probabilité est plus grande dans l\'urne $F$.|Les deux '
        'probabilités sont égales : c\'est autant dans l\'une que dans l\'autre.}}}}',
    ],
    'Les deux urnes n\'ont pas la même taille : écris, pour chacune, la probabilité de l\'évènement '
    '(une fraction), puis compare ces deux fractions.',
)


def specs_p4_urnes():
    out = []
    for t in [0, 1, 2, 4, 6, 8, 9, 12, 14, 16, 18, 20, 22]:
        u = URNES[t]
        v = {'t': t}
        nom = 'urnes %d (évènement %d, sens %d)' % (t, u['c'], u['w'])
        out.append(spec('Choix d\'urne, %s : le bon' % nom, 0, v, 'correct', ['0']))
        out.append(spec('Choix d\'urne, %s : une autre réponse (1)' % nom, 0, v, 'incorrect', ['1']))
        out.append(spec('Choix d\'urne, %s : une autre réponse (2)' % nom, 0, v, 'incorrect', ['2']))
    return out


# =============================================================================================
# 52796a6c — P4 v4 : « A ou B », « A et B » sur N cartes.
# =============================================================================================

MSG_P4_SOMME = ('Tu as additionné le nombre de cartes de A et celui de B : relis la question, et compte '
                'chaque carte concernée une seule fois.')
MSG_P4_AUTRE = ('Tu as répondu à l\'autre question : « ou » (au moins une des deux conditions) et « et » '
                '(les deux conditions à la fois) ne comptent pas les mêmes cartes.')
MSG_P4_B = 'Tu n\'as compté que les cartes de B : l\'évènement fait aussi intervenir A.'

P4_CARTES = variation(
    'Une urne contient ${{N}}$ cartes numérotées de $1$ à ${{N}}$, indiscernables au toucher. On tire '
    'une carte au hasard.\n\nOn note $A$ l\'évènement « le numéro tiré est {{if:d==2|pair|un multiple '
    'de $3$}} » et $B$ l\'évènement « le numéro tiré est {{if:b==0|supérieur ou égal à ${{s}}$|'
    'strictement inférieur à ${{s}}$}} ».\n\nQuelle est la probabilité de l\'évènement « {{if:op==0|'
    '$A$ ou $B$|$A$ et $B$}} » ? Donne le résultat sous la forme d\'une fraction irréductible ou d\'un '
    'nombre décimal.\n\n$$?$$',
    [var('N', '13..20'), var('d', '2|3'), var('b', '0|1'), var('s', '4..13'), var('op', '0|1'),
     var('cA', 'eval:floor(N/d)'),
     var('cB', '{{if:b==0|{{eval:N-s+1}}|{{eval:s-1}}}}'),
     var('cI', '{{if:b==0|{{eval:floor(N/d)-floor((s-1)/d)}}|{{eval:floor((s-1)/d)}}}}'),
     var('cU', 'eval:cA+cB-cI'),
     var('R', '{{if:op==0|{{cU}}|{{cI}}}}'),
     var('E1', 'eval:cA+cB'),
     var('E2', '{{if:op==0|{{cI}}|{{cU}}}}'),
     var('E3', 'eval:cB'),
     var('g', 'eval:gcd(R,N)'), var('Rn', 'eval:R/g'), var('Nd', 'eval:N/g')],
    [case('\\frac{ {{Rn}} }{ {{Nd}} }', [
        erreur('\\frac{ {{E1}} }{ {{N}} }', MSG_P4_SOMME, 'Cartes de A et de B additionnées'),
        erreur('\\frac{ {{E2}} }{ {{N}} }', MSG_P4_AUTRE, 'Ou et et confondus'),
        erreur('\\frac{ {{E3}} }{ {{N}} }', MSG_P4_B, 'Cartes de B seules'),
    ])],
    [
        'Il y a ${{N}}$ cartes équiprobables : $P=\\dfrac{\\text{nombre de cartes qui conviennent}}{ {{N}} }$.',
        '$A$ : les {{if:d==2|nombres pairs|multiples de $3$}} de $1$ à ${{N}}$, il y en a ${{cA}}$. $B$ : '
        '{{if:b==0|les numéros de ${{s}}$ à ${{N}}$|les numéros de $1$ à ${{eval:s-1}}$}}, soit ${{cB}}$ '
        '{{if:cB==1|carte|cartes}}. Les cartes qui sont dans $A$ et dans $B$ à la fois : ${{cI}}$.',
        '{{if:op==0|« $A$ ou $B$ » : une carte qui est dans les deux ne compte qu\'une fois, donc '
        '${{cA}}+{{cB}}-{{cI}}={{cU}}$ {{if:cU==1|carte|cartes}}.|« $A$ et $B$ » : les cartes qui sont dans les deux, soit '
        '${{cI}}$ {{if:cI==1|carte|cartes}}.}}',
        '$P=\\dfrac{ {{R}} }{ {{N}} }{{if:g>1|=\\dfrac{ {{Rn}} }{ {{Nd}} } }}$, soit $'
        + couleur(' \\dfrac{ {{Rn}} }{ {{Nd}} } ') + '$.',
    ],
    'Écris les numéros de $A$, ceux de $B$, puis ceux qui sont dans les deux listes. Relis ensuite si '
    'la question demande « ou » ou « et ».',
    ['s <= N - 3', 'cI >= 1', 'R <= N - 2', 'R != E1', 'R != E2', 'R != E3', 'E1 != E2', 'E1 != E3',
     'E2 != E3'],
)


def decimal_exact(num, den):
    """Écriture décimale à point de num/den si elle est exacte (dénominateur en 2 et 5), sinon None"""
    reste = den // math.gcd(num, den)
    for p in (2, 5):
        while reste % p == 0:
            reste //= p
    if reste != 1:
        return None
    return ('%.6f' % (num / den)).rstrip('0').rstrip('.')


def specs_fraction(nom, vi, v, num, den, erreurs):
    """Specs d'une case fraction : juste réduite, décimale, non réduite, puis les erreurs (réponse, message)"""
    g = math.gcd(num, den)
    out = [spec('%s : %d/%d' % (nom, num // g, den // g), vi, v, 'correct',
                ['\\frac{%d}{%d}' % (num // g, den // g)])]
    dec = decimal_exact(num, den)
    if dec is not None and (den // g) != 1:
        out.append(spec('%s : écriture décimale %s' % (nom, dec), vi, v, 'correct', [dec]))
    if g > 1:
        out.append(spec('%s : fraction non réduite' % nom, vi, v, 'unoptimal_form',
                        ['\\frac{%d}{%d}' % (num, den)], None, ['reducedFractions']))
    for libelle, reponse, message in erreurs:
        out.append(spec('%s : erreur %s' % (nom, libelle), vi, v, 'incorrect', [reponse], message))
    return out


def compte_cartes(N, d, b, s):
    cA = N // d
    cB = N - s + 1 if b == 0 else s - 1
    cI = cA - (s - 1) // d if b == 0 else (s - 1) // d
    return cA, cB, cI, cA + cB - cI


def specs_p4_cartes():
    out = []
    for N, d, b, s, op in [(13, 2, 0, 9, 0), (14, 3, 1, 8, 0), (16, 2, 1, 10, 1), (17, 3, 0, 11, 1),
                           (18, 2, 0, 12, 0), (20, 3, 1, 7, 1), (15, 3, 0, 5, 0), (19, 2, 1, 6, 1)]:
        v = {'N': N, 'd': d, 'b': b, 's': s, 'op': op}
        cA, cB, cI, cU = compte_cartes(N, d, b, s)
        R = cU if op == 0 else cI
        E2 = cI if op == 0 else cU
        nom = 'Cartes, %d cartes, %s, %s, %s' % (N, 'pair' if d == 2 else 'multiple de 3',
                                               ('≥ %d' if b == 0 else '< %d') % s,
                                               'ou' if op == 0 else 'et')
        out += specs_fraction(nom, 0, v, R, N, [
            ('A + B additionnés', '\\frac{%d}{%d}' % (cA + cB, N), MSG_P4_SOMME),
            ('ou et et confondus', '\\frac{%d}{%d}' % (E2, N), MSG_P4_AUTRE),
            ('B seul', '\\frac{%d}{%d}' % (cB, N), MSG_P4_B),
        ])
    return out


# =============================================================================================
# b28ed4fa — 4-049, deux épreuves. P5 v9 : deux dés à quatre faces, la somme.
# =============================================================================================

MSG_P5_SOMMES = ('Les sommes possibles (de 2 à 8) ne sont pas équiprobables : ce sont les couples de '
                 'faces qui le sont. Dresse le tableau de tous les couples.')
MSG_P5_HUIT = 'Il y a 4 × 4 = 16 issues possibles, pas 4 + 4 = 8.'
MSG_P5_UNE = ('Plusieurs couples de faces donnent cette somme, et deux couples dans un ordre différent '
              'sont deux issues différentes : compte-les tous.')
MSG_P5_QUATRE = 'Il y a 16 couples de faces, pas 4 : chaque dé a 4 faces et on lance les deux dés.'

P5_SOMME = variation(
    'On lance deux dés équilibrés à quatre faces (numérotées de $1$ à $4$) et on additionne les deux '
    'nombres obtenus.\n\nQuelle est la probabilité d\'obtenir une somme égale à ${{s}}$ ? Donne le '
    'résultat sous la forme d\'une fraction irréductible ou d\'un nombre décimal.\n\n$$?$$',
    [var('s', '2..8'), var('k', 'eval:min(s-1,9-s)'), var('g', 'eval:gcd(k,16)'),
     var('Rn', 'eval:k/g'), var('Td', 'eval:16/g'), var('E3d', '{{if:k==1|4|16}}')],
    [case('\\frac{ {{Rn}} }{ {{Td}} }', [
        erreur('\\frac{1}{7}', MSG_P5_SOMMES, 'Sept sommes prises pour des issues'),
        erreur('\\frac{ {{k}} }{8}', MSG_P5_HUIT, 'Dénominateur 4 + 4'),
        erreur('\\frac{1}{ {{E3d}} }',
               '{{if:k==1|' + MSG_P5_QUATRE + '|' + MSG_P5_UNE + '}}', 'Une seule issue, ou dénominateur 4'),
    ])],
    [
        '**Deux épreuves.** On écrit toutes les issues (tableau ou arbre) : elles sont équiprobables, '
        'puis on compte celles qui réalisent l\'évènement.',
        'Chaque dé a $4$ faces : le tableau a $4 \\times 4 = 16$ cases, donc $16$ issues équiprobables. '
        'Dans la case de la ligne $x$ et de la colonne $y$, on écrit $x+y$.',
        'La somme ${{s}}$ apparaît ${{k}}$ fois : $P=\\dfrac{ {{k}} }{16}'
        '{{if:g>1|=\\dfrac{ {{Rn}} }{ {{Td}} } }}$, soit $' + couleur(' \\dfrac{ {{Rn}} }{ {{Td}} } ') + '$.',
    ],
    'Dresse le tableau des $16$ issues : un dé en lignes, l\'autre en colonnes, la somme dans chaque '
    'case. Compte ensuite les cases où elle vaut la somme demandée.',
)


def specs_p5():
    out = []
    for s in [2, 3, 5, 6, 8]:
        k = min(s - 1, 9 - s)
        v = {'s': s}
        if k == 1:
            e3 = '\\frac{1}{4}'
            m3 = MSG_P5_QUATRE
        else:
            e3 = '\\frac{1}{16}'
            m3 = MSG_P5_UNE
        out += specs_fraction('Deux dés à 4 faces, somme %d' % s, 0, v, k, 16, [
            ('sept sommes', '\\frac{1}{7}', MSG_P5_SOMMES),
            ('dénominateur 8', '\\frac{%d}{8}' % k, MSG_P5_HUIT),
            ('une seule issue ou dénominateur 4', e3, m3),
        ])
    return out


# =============================================================================================
# 5ba712bc — 1SPE-340, formule des probabilités totales. P6 v4 : deux urnes, pile ou face.
# =============================================================================================

MSG_P6_ENSEMBLE = ('Tu as mis toutes les boules des deux urnes ensemble : on ne tire pas dans une urne '
                   'unique, la pièce désigne d\'abord l\'urne.')
MSG_P6_SOMME = ('Tu as additionné les deux probabilités : chaque urne n\'est choisie qu\'une fois sur '
                'deux, il faut en faire la moyenne.')
MSG_P6_UN = 'Un n\'est pas un nombre premier : il n\'a qu\'un seul diviseur.'
MSG_P6_URNE_A = 'Tu n\'as regardé que l\'urne A : la pièce peut aussi désigner l\'urne B.'


def configs_couples():
    rng = random.Random(5712)
    sortie = []
    for c in range(4):
        for rang in range(5):
            for _ in range(2000000):
                nA, nB = pioche(rng, range(4, 8)), pioche(rng, range(4, 8))
                if nA == nB:
                    continue
                LA, LB = urne(rng, nA, 12), urne(rng, nB, 12)
                VA = [x for x in LA if convient_pf(c, x)]
                VB = [x for x in LB if convient_pf(c, x)]
                fA, fB = len(VA), len(VB)
                oA, oB = (1 if 1 in LA else 0), (1 if 1 in LB else 0)
                if c != 3:
                    oA = oB = 0
                if c == 3 and oA + oB == 0:
                    continue
                if not (1 <= fA <= nA - 1 and 1 <= fB <= nB - 1):
                    continue
                pA, pB = Fraction(fA, nA), Fraction(fB, nB)
                R = (pA + pB) / 2
                e1 = Fraction(fA + fB, nA + nB)
                e2 = pA + pB
                e3 = (Fraction(fA + oA, nA) + Fraction(fB + oB, nB)) / 2 if c == 3 else pA
                if len({R, e1, e2, e3}) < 4:
                    continue
                if any(x['LA'] == LA and x['LB'] == LB for x in sortie):
                    continue
                sortie.append(dict(c=c, nA=nA, nB=nB, fA=fA, fB=fB, oA=oA, oB=oB, LA=LA, LB=LB,
                                   VA=VA, VB=VB))
                break
            else:
                raise SystemExit('couples : aucun tirage pour c=%d' % c)
    return sortie


COUPLES = configs_couples()
NB_COUPLES = len(COUPLES)

EV_COUPLES = '{{if:c==0|pair|{{if:c==1|impair|{{if:c==2|un multiple de $3$|un nombre premier}}}}}}'

P6_COUPLES = variation(
    'Deux urnes contiennent des boules indiscernables au toucher, chacune portant un numéro.\n\n'
    'L\'urne $A$ contient ${{nA}}$ boules, numérotées : '
    + table_texte([liste_texte(u['LA']) for u in COUPLES]) + '.\n\n'
    'L\'urne $B$ contient ${{nB}}$ boules, numérotées : '
    + table_texte([liste_texte(u['LB']) for u in COUPLES]) + '.\n\n'
    'On lance une pièce équilibrée : sur Pile, on tire une boule au hasard dans l\'urne $A$ ; sur Face, '
    'dans l\'urne $B$.\n\nQuelle est la probabilité que le numéro de la boule tirée soit ' + EV_COUPLES
    + ' ? Donne le résultat en fraction irréductible.\n\n$$?$$',
    [var('t', '0..%d' % (NB_COUPLES - 1)),
     var('c', table_nombre([u['c'] for u in COUPLES])),
     var('nA', table_nombre([u['nA'] for u in COUPLES])),
     var('fA', table_nombre([u['fA'] for u in COUPLES])),
     var('nB', table_nombre([u['nB'] for u in COUPLES])),
     var('fB', table_nombre([u['fB'] for u in COUPLES])),
     var('oA', table_nombre([u['oA'] for u in COUPLES])),
     var('oB', table_nombre([u['oB'] for u in COUPLES])),
     var('Num', 'eval:fA*nB+fB*nA'), var('Den', 'eval:2*nA*nB'),
     var('g', 'eval:gcd(Num,Den)'), var('Rn', 'eval:Num/g'), var('Td', 'eval:Den/g'),
     var('X3n', '{{if:c==3|{{eval:(fA+oA)*nB+(fB+oB)*nA}}|{{eval:fA}}}}'),
     var('X3d', '{{if:c==3|{{eval:2*nA*nB}}|{{eval:nA}}}}')],
    [case('\\frac{ {{Rn}} }{ {{Td}} }', [
        erreur('\\frac{ {{eval:fA+fB}} }{ {{eval:nA+nB}} }', MSG_P6_ENSEMBLE, 'Boules mises ensemble'),
        erreur('\\frac{ {{Num}} }{ {{eval:nA*nB}} }', MSG_P6_SOMME, 'Probabilités additionnées'),
        erreur('\\frac{ {{X3n}} }{ {{X3d}} }',
               '{{if:c==3|' + MSG_P6_UN + '|' + MSG_P6_URNE_A + '}}', 'Un compté premier, ou urne A seule'),
    ])],
    [
        'Pile et Face forment une partition de l\'univers : d\'après la formule des probabilités '
        'totales, $P(N)=\\dfrac{1}{2}\\times P_A(N)+\\dfrac{1}{2}\\times P_B(N)$, où $N$ est '
        'l\'évènement « le numéro tiré est ' + EV_COUPLES + ' ».',
        'Urne $A$ : {{if:fA==1|le numéro qui convient est|les numéros qui conviennent sont}} ' + table_texte([liste_texte(u['VA']) for u in COUPLES])
        + ', soit ${{fA}}$ {{if:fA==1|boule|boules}} sur ${{nA}}$ : $P_A(N)=\\dfrac{ {{fA}} }{ {{nA}} }$. Urne $B$ : {{if:fB==1|le numéro qui convient est|les numéros qui conviennent sont}} '
        + table_texte([liste_texte(u['VB']) for u in COUPLES]) + ', soit ${{fB}}$ {{if:fB==1|boule|boules}} sur ${{nB}}$ : '
        '$P_B(N)=\\dfrac{ {{fB}} }{ {{nB}} }$.{{if:c==3| (Le numéro $1$ n\'est pas un nombre premier.)}}',
        '$P(N)=\\dfrac{1}{2}\\times\\dfrac{ {{fA}} }{ {{nA}} }+\\dfrac{1}{2}\\times\\dfrac{ {{fB}} }{ {{nB}} }'
        '=\\dfrac{ {{Num}} }{ {{Den}} }{{if:g>1|=\\dfrac{ {{Rn}} }{ {{Td}} } }}$, soit $'
        + couleur(' \\dfrac{ {{Rn}} }{ {{Td}} } ') + '$.',
    ],
    'La pièce choisit l\'urne : écris la probabilité de l\'évènement dans chaque urne (une fraction), '
    'puis combine-les avec la probabilité de choisir chaque urne.',
)


def specs_p6():
    out = []
    for t in [0, 2, 4, 5, 7, 9, 10, 13, 15, 17, 18, 19]:
        u = COUPLES[t]
        nA, nB, fA, fB, oA, oB, c = u['nA'], u['nB'], u['fA'], u['fB'], u['oA'], u['oB'], u['c']
        num, den = fA * nB + fB * nA, 2 * nA * nB
        if c == 3:
            e3 = ('\\frac{%d}{%d}' % ((fA + oA) * nB + (fB + oB) * nA, 2 * nA * nB), MSG_P6_UN)
        else:
            e3 = ('\\frac{%d}{%d}' % (fA, nA), MSG_P6_URNE_A)
        out += specs_fraction('Urnes %d (évènement %d)' % (t, c), 0, {'t': t}, num, den, [
            ('boules ensemble', '\\frac{%d}{%d}' % (fA + fB, nA + nB), MSG_P6_ENSEMBLE),
            ('probabilités additionnées', '\\frac{%d}{%d}' % (num, nA * nB), MSG_P6_SOMME),
            ('un compté premier ou urne A seule', e3[0], e3[1]),
        ])
    return out


# =============================================================================================
# 0bcf9fae — 1SPE-340, probabilités totales à l'envers. P7.
# =============================================================================================

MSG_P7_INTER = ('Tu as trouvé la probabilité de l\'intersection de A barre et de C, pas celle de la '
                'branche : il reste à diviser par P(A barre).')
MSG_P7_COMPL = ('Tu as donné la probabilité de la branche qui mène à C barre : on demande celle qui mène '
                'à C.')
MSG_P7_DIV = ('Tu as divisé P(C) par P(A barre) : mais une partie de P(C) vient du chemin qui passe par '
              'A.')

P7_ARBRE = variation(
    'On considère l\'arbre pondéré ci-dessous, où $x$ est une probabilité inconnue.\n\n```probtree\n'
    'A:0.{{a}}\n  C:0.{{b}}\n  \\overline{C}:0.{{eval:10-b}}\n\\overline{A}:0.{{eval:10-a}}\n  C:x\n'
    '  \\overline{C}:1-x\n```\n\nOn sait de plus que $P(C)={{eval:(a*b+(10-a)*k)/100;d}}$.\n\nCalcule '
    '$x$. Réponds par une fraction irréductible ou par un nombre décimal exact.\n\n$x=?$',
    [var('a', '2..8'), var('b', '1..9'), var('k', '1..9')],
    [case('{{eval:k/10}}', [
        erreur('{{eval:(10-a)*k/100}}', MSG_P7_INTER, 'P(A barre ∩ C), sans diviser'),
        erreur('{{eval:(10-k)/10}}', MSG_P7_COMPL, 'Branche vers C barre'),
        erreur('{{eval:(a*b+(10-a)*k)/(10*(10-a))}}', MSG_P7_DIV, 'P(C) divisé par P(A barre)'),
    ])],
    [
        '$P(A\\cap C)=P(A)\\times P_A(C)=0.{{a}}\\times0.{{b}}={{eval:a*b/100;d}}$.',
        'D\'après la formule des probabilités totales, $P(C)=P(A\\cap C)+P(\\overline{A})\\times x$, soit '
        '${{eval:(a*b+(10-a)*k)/100;d}}={{eval:a*b/100;d}}+0.{{eval:10-a}}\\,x$.',
        'Donc $0.{{eval:10-a}}\\,x={{eval:(10-a)*k/100;d}}$ et $x=\\dfrac{ {{eval:(10-a)*k/100;d}} }{0.{{eval:10-a}} }='
        + couleur(' {{eval:k/10;d}} ') + '$.',
    ],
    'Écris $P(C)$ avec la formule des probabilités totales : tu obtiens une équation d\'inconnue $x$.',
    ['a != 5', 'k != 5', 'b != k', '(10-a)*k != 10*(10-k)',
     '(10-a)*(10-a)*k != 10*(a*b+(10-a)*k)', '(a*b+(10-a)*k) != (10-k)*(10-a)'],
)


def specs_p7_arbre():
    out = []
    for a, b, k in [(3, 6, 2), (7, 2, 8), (4, 9, 3), (6, 1, 7), (2, 4, 9), (8, 3, 1)]:
        v = {'a': a, 'b': b, 'k': k}
        nom = 'Arbre, P(A) = 0,%d, P_A(C) = 0,%d, x = 0,%d' % (a, b, k)
        e1 = (10 - a) * k / 100
        e2 = (10 - k) / 10
        n3, d3 = a * b + (10 - a) * k, 10 * (10 - a)
        g3 = math.gcd(n3, d3)
        gk = math.gcd(k, 10)
        fmt = lambda x: ('%.6f' % x).rstrip('0').rstrip('.').replace('.', '{,}')
        out += [
            spec('%s : 0,%d' % (nom, k), 0, v, 'correct', [fmt(k / 10)]),
            spec('%s : fraction %d/%d' % (nom, k // gk, 10 // gk), 0, v, 'correct',
                 ['\\frac{%d}{%d}' % (k // gk, 10 // gk)]),
        ]
        if gk > 1:
            out.append(spec('%s : fraction non réduite' % nom, 0, v, 'unoptimal_form',
                            ['\\frac{%d}{10}' % k], None, ['reducedFractions']))
        out += [
            spec('%s : erreur sans diviser par P(A barre)' % nom, 0, v, 'incorrect', [fmt(e1)],
                 MSG_P7_INTER),
            spec('%s : erreur branche vers C barre' % nom, 0, v, 'incorrect', [fmt(e2)], MSG_P7_COMPL),
            spec('%s : erreur P(C) divisé par P(A barre)' % nom, 0, v, 'incorrect',
                 ['\\frac{%d}{%d}' % (n3 // g3, d3 // g3)], MSG_P7_DIV),
        ]
    return out


LAB = ['P(E \\cap F)', 'P(E \\cap \\overline{F})', 'P_{\\overline{E} }(F)', 'P(F)']


def egalite(j, nom_valeur):
    """Texte de l'égalité du type j (0 à 3), de valeur `nom_valeur` (variable entière, en %)"""
    return '$' + LAB[j] + '={{' + nom_valeur + '}}\\,\\%$'


def egalite_v(j, famille):
    """`{{if:…}}` qui écrit l'égalité de type j, avec la variable V<j> (vraie) ou F<j> (fausse)"""
    return egalite(j, famille + str(j))


def choix_parmi(cle, famille):
    """Texte de l'égalité de type donné par la variable `cle`"""
    paires = [(j, egalite_v(j, famille)) for j in range(3)]
    return selon(cle, paires, egalite_v(3, famille))


P7_EGALITE = variation(
    'Dans une médiathèque, ${{eval:10*a}}\\,\\%$ des abonnés sont des enfants. '
    '{{if:u==1|Parmi les enfants, ${{F1}}\\,\\%$ n\'empruntent pas de livre numérique.|Parmi les '
    'enfants, ${{F0}}\\,\\%$ empruntent un livre numérique.}} '
    '{{if:u==2|Parmi les autres abonnés, ${{F2}}\\,\\%$ n\'empruntent pas de livre numérique.|Parmi '
    'les autres abonnés, ${{V2}}\\,\\%$ empruntent un livre numérique.}}\n\nOn choisit un abonné au '
    'hasard. On note $E$ l\'évènement « l\'abonné est un enfant » et $F$ l\'évènement « l\'abonné '
    'emprunte un livre numérique ».\n\nQuelle égalité est vraie ?\n\n```choix\n'
    '- ' + choix_parmi('w', 'V') + '\n'
    '- ' + choix_parmi('j1', 'F') + '\n'
    '- ' + choix_parmi('j2', 'F') + '\n'
    '- ' + choix_parmi('j3', 'F') + '\n```',
    [var('a', '2..8'), var('b', '1..9'), var('c', '1..9'), var('u', '0..2'), var('w', '0..3'),
     var('V0', 'eval:a*b'), var('V1', 'eval:a*(10-b)'), var('V2', 'eval:10*c'),
     var('V3', 'eval:a*b+(10-a)*c'),
     var('F0', 'eval:10*b'), var('F1', 'eval:10*(10-b)'), var('F2', 'eval:10*(10-c)'),
     var('F3', 'eval:a*b+10*c'),
     var('j1', 'eval:mod(w+1,4)'), var('j2', 'eval:mod(w+2,4)'), var('j3', 'eval:mod(w+3,4)')],
    [case('0')],
    [
        'Les données sont $P(E)=0,{{a}}$, $P_E(F)=0,{{b}}$ et $P_{\\overline{E} }(F)=0,{{c}}$.'
        '{{if:u==1| L\'énoncé donne le contraire de $P_E(F)$ : $P_E(F)=1-P_E(\\overline{F})=1-0,{{eval:10-b}}$.|'
        '{{if:u==2| L\'énoncé donne le contraire de $P_{\\overline{E} }(F)$ : $P_{\\overline{E} }(F)=1-P_{\\overline{E} }(\\overline{F})=1-0,{{eval:10-c}}$.}}}}',
        '$P(E\\cap F)=P(E)\\times P_E(F)=0,{{a}}\\times0,{{b}}={{V0}}\\,\\%$ et '
        '$P(E\\cap\\overline{F})=0,{{a}}\\times0,{{eval:10-b}}={{V1}}\\,\\%$.',
        '$P(\\overline{E}\\cap F)=0,{{eval:10-a}}\\times0,{{c}}={{eval:(10-a)*c}}\\,\\%$ ; par les '
        'probabilités totales, $P(F)=P(E\\cap F)+P(\\overline{E}\\cap F)={{V0}}+{{eval:(10-a)*c}}='
        '{{V3}}\\,\\%$.',
        'Les quatre valeurs justes sont donc $P(E\\cap F)={{V0}}\\,\\%$, $P(E\\cap\\overline{F})={{V1}}\\,\\%$, '
        '$P_{\\overline{E} }(F)={{V2}}\\,\\%$ et $P(F)={{V3}}\\,\\%$ : la seule égalité vraie est '
        + choix_parmi('w', 'V') + '.',
    ],
    'Dessine l\'arbre pondéré de la situation, puis calcule ce que demande chaque égalité : une '
    'intersection se calcule par un produit.',
    ['c != 5', 'F3 <= 100', 'u == 2 || w != 2'],
)


def specs_p7_egalite():
    out = []
    for a, b, c, u, w in [(3, 6, 2, 0, 0), (7, 2, 8, 1, 1), (4, 9, 3, 2, 2), (6, 1, 7, 0, 3),
                          (2, 4, 9, 1, 3), (8, 3, 1, 2, 0), (5, 5, 4, 2, 2), (3, 7, 6, 0, 1)]:
        v = {'a': a, 'b': b, 'c': c, 'u': u, 'w': w}
        nom = 'Égalités, P(E) = %d %%, tirage u=%d, vraie : type %d' % (10 * a, u, w)
        out += [
            spec('%s : la bonne' % nom, 0, v, 'correct', ['0']),
            spec('%s : une fausse (1)' % nom, 0, v, 'incorrect', ['1']),
            spec('%s : une fausse (2)' % nom, 0, v, 'incorrect', ['2']),
            spec('%s : une fausse (3)' % nom, 0, v, 'incorrect', ['3']),
        ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('52796a6c', [P4_URNES, P4_CARTES],
        reindexer(specs_p4_urnes(), 0) + reindexer(specs_p4_cartes(), 1))
ajouter('b28ed4fa', [P5_SOMME], specs_p5())
ajouter('5ba712bc', [P6_COUPLES], specs_p6())
ajouter('0bcf9fae', [P7_ARBRE, P7_EGALITE],
        reindexer(specs_p7_arbre(), 0) + reindexer(specs_p7_egalite(), 1))
