"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-statistiques-publies/ (chantier automatismes-lycee-statistiques :
fiches P1 à P4, lot A).

Phase 0 : section « Variations de modèles publiés » de docs/wip/automatismes-lycee-statistiques-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. Aucun des quatre exports n'a de `shared` : chaque variation écrit tout.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère les tirages
  (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se confondent ; les
  conditions écartent les tirages où cela arrive. Messages sans variable ni formule (écriture
  ordinaire). Quand l'espace des tirages dépasse LIMITE_ENUM, `verifier` tire 40 000 tirages au
  hasard (graine fixe) au lieu de tout énumérer.
- P1 (9852d62c, 1re) : v2 choisit parmi 4 diagrammes circulaires (```circulaire comme choix d'un
  ````choix), sans étiquettes de valeur. Deux familles (tirées) : moitié / tiers / sixième (6 permutations)
  et moitié / quart / quart (3 permutations). Distracteurs : secteurs échangés (2 pour la première
  famille, les 2 autres permutations pour la seconde) et « quart pris pour un tiers » (ou l'inverse).
  ÉCART À LA FICHE : « les autres oubliés » n'est pas un distracteur (un diagramme à 2 secteurs ne se
  compare pas à 3 groupes nommés) ; il est remplacé par un 2e échange de secteurs.
- P2 (86e43598, 5e) : v3 six tranches d'âge de 5 ans (15 à 44 ans) de 50 joueurs par unité, total 1 000,
  effectifs affichés ; cumul « … ans et moins », « moins de … ans », « plus de … ans » (type tiré).
  ÉCART À LA FICHE : toujours 6 tranches (la fiche disait 5 ou 6) ; un pourcentage multiple de 5.
  Erreurs : borne mal prise (tranche voisine en trop), effectif donné au lieu du pourcentage, part
  complémentaire. v4 disque sans étiquettes de valeur, secteur d'un quart ou de trois quarts sur
  12 m élèves (m de 4 à 16 : 48 à 192) ; effectif du secteur ou des autres (tiré). Erreurs : l'autre
  morceau, la moitié, le tiers.
- P3 (98db0948, 5e) : v3 8 barres (3 à 10 exercices), au plus / au moins s (s de 4 à 9, sens tiré), total
  de 20 à 40 ; v4 même diagramme, proportion en fraction (toute écriture égale acceptée) ; v5 notes sur
  10 (de 3 à 8), total 10, 20 ou 25, pourcentage de « au moins 5 ». Erreurs v3 : barre de s oubliée
  (strict), sens inversé, une seule barre lue (ÉCART À LA FICHE : la fiche ne prévoit que les deux
  premières ; la troisième remplit la case). v4 : effectif donné, pourcentage sur le nombre de barres
  (÷ 8), sens inversé. v5 : effectif donné, note 5 oubliée, part complémentaire.
- P4 (acaa7317, 3e) : v3 liste de 7 à 10 valeurs (2 à 30, strictement croissantes une fois rangées),
  écrite dans un ordre mélangé par `mod(13 j + t, N)`, Q1 ou Q3 (tiré), convention du programme (rang
  ⌈N/4⌉ ou ⌈3N/4⌉). Erreurs : liste lue sans la trier, médiane, moyenne de la valeur de rang r et de la
  suivante (convention d'ailleurs).

Usage : python3 docs/wip/questions/automatismes-lycee-statistiques-publies-a.py scripts/questions/automatismes-lycee-statistiques-publies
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


# =============================================================================================
# 9852d62c — 5-113, diagramme circulaire. P1 : choisir le diagramme.
# =============================================================================================
# Le total est 12 m ; chaque groupe pèse x douzièmes (6 : moitié, 4 : tiers, 3 : quart, 2 : sixième).

NOMS_P1 = ['Football', 'Natation', 'Tennis']
PERMS_TIERS = [(6, 4, 2), (6, 2, 4), (4, 6, 2), (4, 2, 6), (2, 6, 4), (2, 4, 6)]
PERMS_QUARTS = [(6, 3, 3), (3, 6, 3), (3, 3, 6)]


def triplets_p1(t):
    """(bonne, échange 1, échange 2, quart/tiers pris l'un pour l'autre) pour le tirage t de 0 à 8"""
    if t < 6:
        x = PERMS_TIERS[t]
        d1 = (x[1], x[0], x[2])
        d2 = (x[0], x[2], x[1])
        d3 = tuple(6 if p == 6 else 3 for p in x)
    else:
        x = PERMS_QUARTS[t - 6]
        d1, d2 = [p for p in PERMS_QUARTS if p != x]
        reste = iter([4, 2])
        d3 = tuple(6 if p == 6 else next(reste) for p in x)
    return x, d1, d2, d3


def _vars_triplet(prefixe, rang):
    return [var('%s%d' % (prefixe, k + 1),
                selon('t', [(t, str(triplets_p1(t)[rang][k])) for t in range(8)],
                      str(triplets_p1(8)[rang][k])))
            for k in range(3)]


def _choix_circulaires(prefixes):
    corps = ''
    for p in prefixes:
        corps += '- ```circulaire\n  étiquettes: aucune\n'
        for k, nom in enumerate(NOMS_P1):
            corps += '  %s = {{%s%d}}\n' % (nom, p, k + 1)
        corps += '  ```\n'
    return '\n\n````choix\n' + corps + '````'


def fr12(nom):
    """Fraction simplifiée de la part `nom` (en douzièmes), à poser dans une formule"""
    return selon(nom, [(6, '\\dfrac{1}{2} '), (4, '\\dfrac{1}{3} '), (3, '\\dfrac{1}{4} ')],
                 '\\dfrac{1}{6} ')


P1_DIAGRAMMES = variation(
    'Dans un club de ${{eval:12*m}}$ adhérents, ${{eval:x1*m}}$ font du football, ${{eval:x2*m}}$ '
    'de la natation et les autres du tennis.\n\nQuel diagramme circulaire représente cette '
    'répartition ?' + _choix_circulaires(['x', 'y', 'z', 'w']),
    [var('m', '5..20'), var('t', '0..8')]
    + _vars_triplet('x', 0) + _vars_triplet('y', 1) + _vars_triplet('z', 2) + _vars_triplet('w', 3),
    [case('0')],
    [
        'Le club a ${{eval:12*m}}$ adhérents : chaque groupe représente la fraction '
        '$\\dfrac{\\text{effectif du groupe}}{\\text{effectif total}}$ du disque.',
        'Football : $\\dfrac{ {{eval:x1*m}} }{ {{eval:12*m}} }=' + fr12('x1') + '$ ; natation : '
        '$\\dfrac{ {{eval:x2*m}} }{ {{eval:12*m}} }=' + fr12('x2') + '$ ; tennis (les autres) : '
        '$\\dfrac{ {{eval:x3*m}} }{ {{eval:12*m}} }=' + fr12('x3') + '$.',
        'Le bon diagramme est celui où chaque secteur a cette part du disque, avec les bons sports :',
        '```circulaire\nétiquettes: fractions\nFootball = {{x1}}\nNatation = {{x2}}\nTennis = {{x3}}\n```',
    ],
    'Calcule la part de chaque sport dans le total (une fraction du disque), puis compare avec les '
    'secteurs de chaque diagramme, sport par sport.',
)


def specs_p1():
    out = []
    for t, m in [(0, 5), (3, 9), (5, 20), (6, 7), (8, 12), (7, 15)]:
        v = {'m': m, 't': t}
        x, d1, d2, d3 = triplets_p1(t)
        nom = 'club de %d : %s sur 12' % (12 * m, '/'.join(map(str, x)))
        out.append(spec('Choix de diagramme, %s : le bon' % nom, 0, v, 'correct', ['0']))
        for k, lib in [(1, 'secteurs échangés'), (2, 'autres secteurs échangés'),
                       (3, 'quart pris pour un tiers (ou l\'inverse)')]:
            out.append(spec('Choix de diagramme, %s : erreur %s' % (nom, lib), 0, v, 'incorrect',
                            [str(k)]))
    return out


# =============================================================================================
# 86e43598 — 5-138, interpréter un diagramme circulaire. P2.
# =============================================================================================

MSG_P2_BORNE = ('Regarde bien quelles tranches sont concernées : l\'âge cité dans la question est-il '
                'compris ou non ?')
MSG_P2_EFFECTIF = ('Tu as donné un nombre de joueurs ; on demande quel pourcentage des 1 000 joueurs '
                   'cela représente.')
MSG_P2_AUTRES = 'Tu as donné la part des autres joueurs : relis bien ce que demande la question.'

# Tranches de 5 ans de 15 à 44 ans ; k_j × 5 % des 1 000 joueurs, soit 50 k_j joueurs.
P2_AGES = variation(
    'On a relevé l\'âge des $1~000$ joueurs d\'un jeu en ligne.\n\n```circulaire\n'
    'titre: Âge des 1 000 joueurs\n15 à 19 ans = {{eval:50*k1}}\n20 à 24 ans = {{eval:50*k2}}\n'
    '25 à 29 ans = {{eval:50*k3}}\n30 à 34 ans = {{eval:50*k4}}\n35 à 39 ans = {{eval:50*k5}}\n'
    '40 à 44 ans = {{eval:50*k6}}\nétiquettes: effectifs\n```\n\n'
    'Quel pourcentage des joueurs ont '
    '{{if:t==1|${{L}}$ ans et moins|{{if:t==2|moins de ${{eval:L+1}}$ ans|plus de ${{L}}$ ans}}}} ?\n\n'
    '$?\\,\\%$',
    [var('k1', '1..5'), var('k2', '1..5'), var('k3', '1..5'), var('k4', '1..5'), var('k5', '1..5'),
     var('k6', 'eval:20-k1-k2-k3-k4-k5'), var('t', '1..3'), var('j', '1..5'),
     var('L', 'eval:14+5*j'),
     var('C1', 'eval:k1'), var('C2', 'eval:k1+k2'), var('C3', 'eval:k1+k2+k3'),
     var('C4', 'eval:k1+k2+k3+k4'), var('C5', 'eval:k1+k2+k3+k4+k5'),
     var('F', choisir('j', 1, 5, 'C')), var('Rr', 'eval:20-F'),
     var('Cj', choisir('j', 1, 5, 'k')),
     var('Nx', selon('j', [(n, '{{k%d}}' % (n + 1)) for n in range(1, 5)], '{{k6}}')),
     var('cm', '{{if:t==3|{{Rr}}|{{F}}}}'), var('ex', '{{if:t==3|{{Cj}}|{{Nx}}}}')],
    [case('{{eval:5*cm}}', [
        erreur('{{eval:5*(cm+ex)}}', MSG_P2_BORNE, 'Tranche voisine en trop'),
        erreur('{{eval:50*cm}}', MSG_P2_EFFECTIF, 'Effectif au lieu du pourcentage'),
        erreur('{{eval:100-5*cm}}', MSG_P2_AUTRES, 'Part complémentaire'),
    ])],
    [
        '$1~000$ joueurs, c\'est $100~\\%$ : donc $50$ joueurs, c\'est $5~\\%$.',
        'Les tranches concernées sont {{if:t==3|celles qui suivent ${{L}}$ ans|celles jusqu\'à '
        '${{L}}$ ans}} : en tout ${{eval:50*cm}}$ joueurs.',
        '$\\dfrac{ {{eval:50*cm}} }{1000}=' + couleur('{{eval:5*cm}}~\\%') + '$.',
    ],
    'Repère les tranches d\'âge qui sont concernées (l\'âge cité est-il compris ?), additionne leurs '
    'effectifs, puis compare au total des joueurs.',
    ['k6 >= 1', 'k6 <= 5', 'cm != 10', '5*(cm+ex) != 100-5*cm'],
)


def specs_p2_ages():
    out = []
    # (k1..k5, t, j)
    for ks, t, j in [((2, 3, 5, 1, 4), 1, 2), ((4, 3, 2, 3, 4), 2, 3), ((1, 5, 3, 3, 3), 3, 1),
                     ((3, 2, 2, 4, 4), 3, 4), ((5, 3, 3, 2, 3), 1, 5)]:
        k = list(ks) + [20 - sum(ks)]
        v = {'k%d' % (n + 1): k[n] for n in range(5)}
        v.update({'t': t, 'j': j})
        cm = sum(k[:j]) if t != 3 else sum(k[j:])
        ex = k[j - 1] if t == 3 else k[j]
        nom = 'type %d, tranche %d' % (t, j)
        out.append(spec('Âges, %s : %d %%' % (nom, 5 * cm), 0, v, 'correct', [str(5 * cm)]))
        out += [
            spec('Âges, %s : erreur tranche voisine en trop' % nom, 0, v, 'incorrect',
                 [str(5 * (cm + ex))], MSG_P2_BORNE),
            spec('Âges, %s : erreur effectif au lieu du pourcentage' % nom, 0, v, 'incorrect',
                 [str(50 * cm)], MSG_P2_EFFECTIF),
            spec('Âges, %s : erreur part complémentaire' % nom, 0, v, 'incorrect',
                 [str(100 - 5 * cm)], MSG_P2_AUTRES),
        ]
    return out


MSG_P2_RESTE = 'Tu as donné l\'effectif de l\'autre morceau du disque : relis bien la question.'
MSG_P2_MOITIE = ('Regarde bien la part du disque que prend chaque secteur : ce n\'est pas la '
                 'moitié.')
MSG_P2_TIERS = 'Le disque est partagé en quarts (des angles droits), pas en tiers.'

P2_QUARTS = variation(
    'On a demandé à ${{eval:12*m}}$ élèves comment ils viennent au lycée.\n\n```circulaire\n'
    'Vélo = {{q}}\nAutres moyens = {{eval:4-q}}\nétiquettes: aucune\n```\n\n'
    'Combien d\'élèves {{if:w==0|viennent à vélo|ne viennent pas à vélo}} ?\n\n$?$ élèves',
    [var('m', '4..16'), var('q', '1|3'), var('w', '0|1'),
     var('R', '{{if:w==0|{{eval:3*q*m}}|{{eval:3*(4-q)*m}}}}'),
     var('A', '{{if:w==0|{{eval:3*(4-q)*m}}|{{eval:3*q*m}}}}')],
    [case('{{R}}', [
        erreur('{{A}}', MSG_P2_RESTE, 'L\'autre morceau'),
        erreur('{{eval:6*m}}', MSG_P2_MOITIE, 'La moitié'),
        erreur('{{eval:4*m}}', MSG_P2_TIERS, 'Le tiers'),
    ])],
    [
        'Le disque entier représente les ${{eval:12*m}}$ élèves. Le secteur « vélo » est '
        '{{if:q==1|un angle droit : un quart du disque|trois angles droits : trois quarts du disque}}, '
        'les autres moyens {{if:q==1|trois quarts|un quart}}.',
        'Un quart des élèves, c\'est ${{eval:12*m}} \\div 4 = {{eval:3*m}}$ élèves.',
        '{{if:w==0|Vélo|Autres moyens}} : ${{if:w==0|{{q}}|{{eval:4-q}}}} \\times {{eval:3*m}} = '
        + couleur('{{R}}') + '$ élèves.',
    ],
    'Un angle droit est un quart du tour complet. Combien de quarts le secteur demandé occupe-t-il, '
    'et combien d\'élèves représente un quart du disque ?',
)


def specs_p2_quarts():
    out = []
    for m, q, w in [(4, 1, 0), (9, 3, 0), (16, 1, 1), (7, 3, 1)]:
        v = {'m': m, 'q': q, 'w': w}
        sect, autre = 3 * q * m, 3 * (4 - q) * m
        bonne, reste = (sect, autre) if w == 0 else (autre, sect)
        nom = '%d élèves, secteur de %d/4, %s' % (12 * m, q, 'secteur' if w == 0 else 'les autres')
        out.append(spec('Quarts : %s : %d' % (nom, bonne), 0, v, 'correct', [str(bonne)]))
        out += [
            spec('Quarts : %s, erreur autre morceau' % nom, 0, v, 'incorrect', [str(reste)],
                 MSG_P2_RESTE),
            spec('Quarts : %s, erreur la moitié' % nom, 0, v, 'incorrect', [str(6 * m)],
                 MSG_P2_MOITIE),
            spec('Quarts : %s, erreur le tiers' % nom, 0, v, 'incorrect', [str(4 * m)],
                 MSG_P2_TIERS),
        ]
    return out


# =============================================================================================
# 98db0948 — 5-137, interpréter un diagramme en barres. P3.
# =============================================================================================

MSG_P3_STRICT = ('Regarde l\'énoncé : la barre du nombre cité est-elle comprise dans ce qu\'on '
                 'compte ?')
MSG_P3_SENS = 'Tu as compté de l\'autre côté : « au plus » et « au moins » ne vont pas dans le même sens.'
MSG_P3_UNE = 'Tu n\'as lu qu\'une seule barre : il faut additionner toutes celles qui sont concernées.'
MSG_P3_EFFECTIF_FRAC = ('Tu as donné un nombre d\'élèves : une proportion se compare au nombre total '
                        'd\'élèves.')
MSG_P3_BARRES = ('Le total à prendre est celui des élèves de la classe, pas le nombre de barres du '
                 'diagramme.')
MSG_P3_EFFECTIF_PCT = ('Tu as donné un nombre d\'élèves ; on demande quel pourcentage de la classe '
                       'cela représente.')
MSG_P3_NOTE5 = 'Regarde bien l\'énoncé : la note 5 est-elle comprise dans « au moins 5 » ?'
MSG_P3_MOINS = 'Tu as donné la part des élèves qui ont moins de 5 : relis bien la question.'

BARRES_EXO = ('```barres\ntitre: Exercices faits par les élèves\naxes: Exercices faits ; Élèves\n'
              + ''.join('%d = {{n%d}}\n' % (j, j) for j in range(3, 11))
              + 'axe: 0 à 8, de 1 en 1\n```')
VARS_EXO = ([var('n%d' % j, '1..6') for j in range(3, 11)]
            + [var('C%d' % j, 'eval:' + '+'.join('n%d' % x for x in range(3, j + 1)))
               for j in range(3, 11)]
            + [var('T', 'eval:C10'), var('s', '4..9'), var('sens', '0|1'),
               var('Cs', choisir('s', 3, 10, 'C')),
               var('Cp', selon('s', [(n, '{{C%d}}' % (n - 1)) for n in range(4, 9)], '{{C8}}')),
               var('ns', choisir('s', 3, 10, 'n')),
               var('R', '{{if:sens==0|{{Cs}}|{{eval:T-Cp}}}}'),
               var('Rs', '{{if:sens==0|{{eval:Cs-ns}}|{{eval:T-Cs}}}}'),
               var('Ri', '{{if:sens==0|{{eval:T-Cp}}|{{Cs}}}}')])
COND_EXO = ['T >= 20', 'T <= 40', 'R != Ri']

QUESTION_EXO = ('{{if:sens==0|au plus|au moins}} ${{s}}$ exercices')
SOMME_PLUS = ('${{n3}}' + ''.join('{{if:s>=%d|+{{n%d}}}}' % (j, j) for j in range(4, 10)) + '$')
SOMME_MOINS = ('${{n10}}' + ''.join('{{if:s<=%d|+{{n%d}}}}' % (j, j) for j in range(9, 3, -1)) + '$')
ETAPE_BARRES = ('{{if:sens==0|Les barres de $3$ à ${{s}}$ exercices : ' + SOMME_PLUS
                + '|Les barres de ${{s}}$ à $10$ exercices : ' + SOMME_MOINS + '}}')

P3_CUMUL = variation(
    'Voici le nombre d\'exercices faits par les élèves d\'une classe pendant les vacances.\n\n'
    + BARRES_EXO + '\n\nCombien d\'élèves ont fait ' + QUESTION_EXO + ' ?\n\n$?$ élèves',
    VARS_EXO,
    [case('{{R}}', [
        erreur('{{Rs}}', MSG_P3_STRICT, 'Barre du nombre cité oubliée'),
        erreur('{{Ri}}', MSG_P3_SENS, 'Sens inversé'),
        erreur('{{ns}}', MSG_P3_UNE, 'Une seule barre'),
    ])],
    [
        'On lit la hauteur de chaque barre : c\'est le nombre d\'élèves qui ont fait ce nombre '
        'd\'exercices.',
        '« ' + QUESTION_EXO + ' » : ' + ETAPE_BARRES,
        '$' + '{{if:sens==0|{{n3}}' + ''.join('{{if:s>=%d|+{{n%d}}}}' % (j, j) for j in range(4, 10))
        + '|{{n10}}' + ''.join('{{if:s<=%d|+{{n%d}}}}' % (j, j) for j in range(9, 3, -1)) + '}}'
        + '=' + couleur('{{R}}') + '$ élèves.',
    ],
    'Repère les barres qui sont concernées par « au plus » ou « au moins » (le nombre cité est-il '
    'compris ?), puis additionne leurs hauteurs.',
    COND_EXO + ['Rs != Ri', 'Rs != ns', 'Ri != ns', 'ns != R'],
)

P3_FRACTION = variation(
    'Voici le nombre d\'exercices faits par les élèves d\'une classe pendant les vacances.\n\n'
    + BARRES_EXO + '\n\nQuelle proportion des élèves ont fait ' + QUESTION_EXO
    + ' ? Donne la réponse sous la forme d\'une fraction irréductible.\n\n$?$',
    VARS_EXO + [var('G', 'eval:gcd(R,T)'), var('Rn', 'eval:R/G'), var('Td', 'eval:T/G')],
    [case('\\frac{ {{Rn}} }{ {{Td}} }', [
        erreur('{{R}}', MSG_P3_EFFECTIF_FRAC, 'Effectif au lieu de la proportion'),
        erreur('\\frac{ {{R}} }{8}', MSG_P3_BARRES, 'Nombre de barres au lieu du total'),
        erreur('\\frac{ {{Ri}} }{ {{T}} }', MSG_P3_SENS, 'Sens inversé'),
    ], {'requiredForm': 'exactReduced'})],
    [
        'La proportion est $\\dfrac{\\text{élèves concernés}}{\\text{élèves en tout}}$. Total : '
        '${{n3}}+{{n4}}+{{n5}}+{{n6}}+{{n7}}+{{n8}}+{{n9}}+{{n10}}={{T}}$ élèves.',
        '« ' + QUESTION_EXO + ' » : ' + ETAPE_BARRES.replace('Les barres', 'les barres') + ' ; en tout '
        '${{R}}$ élèves.',
        '$\\dfrac{ {{R}} }{ {{T}} }{{if:G>1|=\\dfrac{ {{Rn}} }{ {{Td}} } }}$ : la proportion est $' + couleur('\\dfrac{ {{Rn}} }{ {{Td}} }') + '$ (fraction irréductible).',
    ],
    'Calcule d\'abord combien d\'élèves ont répondu en tout, puis combien sont concernés : la '
    'proportion les compare.',
    COND_EXO + ['R != 8', 'Ri != 8', '8*Ri != R*T'],
)

P3_NOTES = variation(
    'Voici les notes sur $10$ des élèves d\'une classe à un contrôle.\n\n```barres\n'
    'titre: Notes sur 10 des élèves\naxes: Note ; Élèves\n'
    + ''.join('%d = {{m%d}}\n' % (j, j) for j in range(3, 9))
    + 'axe: 0 à 10, de 1 en 1\n```\n\nQuel pourcentage des élèves ont au moins $5$ sur $10$ ?\n\n'
    '$?\\,\\%$',
    [var('m3', '1..6'), var('m4', '1..6'), var('m5', '1..6'), var('m6', '1..6'), var('m7', '1..6'),
     var('Tn', '10|20|25'), var('m8', 'eval:Tn-m3-m4-m5-m6-m7'),
     var('D', 'eval:Tn-m3-m4'), var('Ds', 'eval:Tn-m3-m4-m5'), var('P', 'eval:100*D/Tn'),
     var('Ps', 'eval:100*Ds/Tn'), var('Pc', 'eval:100-P')],
    [case('{{P}}', [
        erreur('{{D}}', MSG_P3_EFFECTIF_PCT, 'Effectif au lieu du pourcentage'),
        erreur('{{Ps}}', MSG_P3_NOTE5, 'Note 5 oubliée'),
        erreur('{{Pc}}', MSG_P3_MOINS, 'Part complémentaire'),
    ])],
    [
        'Total des élèves : ${{m3}}+{{m4}}+{{m5}}+{{m6}}+{{m7}}+{{m8}}={{Tn}}$.',
        'Au moins $5$ : les notes $5$, $6$, $7$ et $8$, soit ${{m5}}+{{m6}}+{{m7}}+{{m8}}={{D}}$ '
        'élèves.',
        '$\\dfrac{ {{D}} }{ {{Tn}} }=' + couleur('{{P}}~\\%') + '$ (${{Tn}}$ élèves : $100\\div {{Tn}}$ '
        'pour cent par élève).',
    ],
    'Compte d\'abord tous les élèves de la classe, puis ceux qui ont au moins $5$ : « au moins $5$ » '
    'comprend-il la note $5$ ?',
    ['m8 >= 1', 'm8 <= 10', 'P != 50', 'Ps != Pc', 'D != P', 'D != Pc', 'D != Ps'],
)


def _exo(ns, s, sens):
    n = dict(zip(range(3, 11), ns))
    T = sum(ns)
    Cs = sum(n[j] for j in range(3, s + 1))
    Cp = sum(n[j] for j in range(3, s))
    R, Rs, Ri = (Cs, Cs - n[s], T - Cp) if sens == 0 else (T - Cp, T - Cs, Cs)
    return T, R, Rs, Ri, n[s]


def factorisation(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def specs_p3_exo(fraction):
    out = []
    tirages = [((2, 3, 4, 5, 3, 2, 1, 1), 5, 0), ((1, 4, 3, 2, 3, 2, 2, 3), 7, 1),
               ((3, 3, 2, 4, 2, 3, 2, 1), 4, 1), ((2, 1, 5, 3, 4, 2, 3, 2), 9, 0)]
    for ns, s, sens in tirages:
        v = {'n%d' % (3 + k): ns[k] for k in range(8)}
        v.update({'s': s, 'sens': sens})
        T, R, Rs, Ri, nss = _exo(ns, s, sens)
        nom = 'au %s %d, total %d' % ('plus' if sens == 0 else 'moins', s, T)
        if not fraction:
            out.append(spec('Barres, %s : %d' % (nom, R), 0, v, 'correct', [str(R)]))
            out += [
                spec('Barres, %s : erreur barre oubliée' % nom, 0, v, 'incorrect', [str(Rs)],
                     MSG_P3_STRICT),
                spec('Barres, %s : erreur sens inversé' % nom, 0, v, 'incorrect', [str(Ri)],
                     MSG_P3_SENS),
                spec('Barres, %s : erreur une seule barre' % nom, 0, v, 'incorrect', [str(nss)],
                     MSG_P3_UNE),
            ]
        else:
            g = math.gcd(R, T)
            out.append(spec('Barres, %s : %d/%d' % (nom, R // g, T // g), 0, v, 'correct',
                            ['\\frac{%d}{%d}' % (R // g, T // g)]))
            if g > 1:
                out.append(spec('Barres, %s : fraction non réduite refusée' % nom, 0, v, 'bad_form',
                                ['\\frac{%d}{%d}' % (R, T)]))
            if all(p in (1, 2, 5) for p in factorisation(T // g)):
                dec = ('%.6f' % (R / T)).rstrip('0').rstrip('.').replace('.', '{,}')
                out.append(spec('Barres, %s : écriture décimale %s acceptée' % (nom, dec), 0, v,
                                'correct', [dec]))
            out += [
                spec('Barres, %s : erreur effectif au lieu de la proportion' % nom, 0, v,
                     'incorrect', [str(R)], MSG_P3_EFFECTIF_FRAC),
                spec('Barres, %s : erreur nombre de barres' % nom, 0, v, 'incorrect',
                     ['\\frac{%d}{8}' % R], MSG_P3_BARRES),
                spec('Barres, %s : erreur sens inversé' % nom, 0, v, 'incorrect',
                     ['\\frac{%d}{%d}' % (Ri, T)], MSG_P3_SENS),
            ]
    return out


def specs_p3_notes():
    out = []
    for ms, Tn in [((2, 1, 3, 2, 1), 10), ((4, 3, 5, 2, 4), 20), ((4, 2, 3, 5, 3), 25),
                   ((1, 2, 3, 2, 3), 20)]:
        m = dict(zip(range(3, 8), ms))
        m[8] = Tn - sum(ms)
        v = {'m%d' % j: m[j] for j in range(3, 8)}
        v['Tn'] = Tn
        D = Tn - m[3] - m[4]
        P = 100 * D / Tn
        Ps = 100 * (D - m[5]) / Tn
        nom = '%d élèves' % Tn
        fmt = lambda x: ('%.4f' % x).rstrip('0').rstrip('.')
        out.append(spec('Notes, %s : %s %%' % (nom, fmt(P)), 0, v, 'correct', [fmt(P)]))
        out += [
            spec('Notes, %s : erreur effectif au lieu du pourcentage' % nom, 0, v, 'incorrect',
                 [str(D)], MSG_P3_EFFECTIF_PCT),
            spec('Notes, %s : erreur note 5 oubliée' % nom, 0, v, 'incorrect', [fmt(Ps)],
                 MSG_P3_NOTE5),
            spec('Notes, %s : erreur part complémentaire' % nom, 0, v, 'incorrect', [fmt(100 - P)],
                 MSG_P3_MOINS),
        ]
    return out


# =============================================================================================
# acaa7317 — 3-029, quartiles. P4 : Q1 ou Q3 d'une liste de valeurs non triées.
# =============================================================================================

MSG_P4_TRIE = 'Les valeurs ne sont pas rangées : il faut d\'abord les mettre dans l\'ordre croissant.'
MSG_P4_MEDIANE = 'Tu as donné la médiane de la série : un quartile a un autre rang.'
MSG_P4_MOYENNE = ('Dans le programme, un quartile est une valeur de la série : on ne fait pas la '
                  'moyenne de deux valeurs voisines.')


def _pioche(cle, debut, fin, prefixe):
    return choisir(cle, debut, fin, prefixe)


P4_LISTE = variation(
    'Voici les notes obtenues par les élèves d\'un groupe à un devoir.\n\n'
    '${{d1}} \\; ; \\; {{d2}} \\; ; \\; {{d3}} \\; ; \\; {{d4}} \\; ; \\; {{d5}} \\; ; \\; {{d6}} \\; ; \\; {{d7}}'
    '{{if:N>=8| \\; ; \\; {{d8}}}}{{if:N>=9| \\; ; \\; {{d9}}}}{{if:N>=10| \\; ; \\; {{d10}}}}$\n\n'
    'Détermine le {{if:qq==1|premier|troisième}} quartile $Q_{{qq}}$ de cette série.\n\n$Q_{{qq}}=?$',
    [var('N', '7..10'), var('qq', '1|3'), var('t', '0..6'), var('s1', '2..3')]
    + [var('g%d' % k, '1..3') for k in range(2, 11)]
    + [var('s%d' % k, 'eval:s%d+g%d' % (k - 1, k)) for k in range(2, 11)]
    + [var('x%d' % j, 'eval:mod(13*%d+t,N)+1' % j) for j in range(1, 11)]
    + [var('d%d' % j, _pioche('x%d' % j, 1, 10, 's')) for j in range(1, 11)]
    + [var('rq', 'eval:floor((qq*N+3)/4)'),
       var('Qv', _pioche('rq', 1, 10, 's')),
       var('Qs', selon('rq', [(n, '{{s%d}}' % (n + 1)) for n in range(1, 9)], '{{s10}}')),
       var('pe', 'eval:mod(13*rq+t,N)+1'), var('Qn', _pioche('pe', 1, 10, 's')),
       var('mA', 'eval:floor((N+1)/2)'), var('mB', 'eval:floor(N/2)+1'),
       var('Ma', _pioche('mA', 1, 10, 's')), var('Mb', _pioche('mB', 1, 10, 's'))],
    [case('{{Qv}}', [
        erreur('{{Qn}}', MSG_P4_TRIE, 'Liste lue sans la trier'),
        erreur('{{eval:(Ma+Mb)/2;d}}', MSG_P4_MEDIANE, 'Médiane'),
        erreur('{{eval:(Qv+Qs)/2;d}}', MSG_P4_MOYENNE, 'Moyenne de deux valeurs voisines'),
    ])],
    [
        'On range les valeurs dans l\'ordre croissant : ${{s1}} ; {{s2}} ; {{s3}} ; {{s4}} ; {{s5}} ; '
        '{{s6}} ; {{s7}}{{if:N>=8| ; {{s8}}}}{{if:N>=9| ; {{s9}}}}{{if:N>=10| ; {{s10}}}}$.',
        'Il y a ${{N}}$ valeurs. ${{if:qq==1|\\dfrac{ {{N}} }{4}|\\dfrac{3 \\times {{N}} }{4}}}'
        '={{eval:qq*N/4;d}}$ : on prend la valeur de rang ${{rq}}$ (si le résultat n\'est pas entier, '
        'on prend le rang entier juste au-dessus).',
        '$Q_{{qq}} = ' + couleur('{{Qv}}') + '$.',
    ],
    'Commence par ranger les valeurs dans l\'ordre croissant. Puis calcule $\\dfrac{N}{4}$ (ou '
    '$\\dfrac{3N}{4}$) et prends le rang entier juste au-dessus.',
    ['pe != rq', 'pe != mA', 'Qv != Qn'],
)


def _liste(N, qq, t, gaps, s1):
    s = [s1]
    for g in gaps[:N - 1]:
        s.append(s[-1] + g)
    d = [s[(13 * j + t) % N] for j in range(1, N + 1)]
    rq = (qq * N + 3) // 4
    Qv = s[rq - 1]
    Qn = d[rq - 1]
    mA, mB = (N + 1) // 2, N // 2 + 1
    med = (s[mA - 1] + s[mB - 1]) / 2
    moy = (Qv + s[rq]) / 2
    return s, d, rq, Qv, Qn, med, moy


def specs_p4():
    out = []
    # gaps : g2..g10
    for N, qq, t, s1, gaps in [(7, 1, 2, 2, [2, 1, 3, 1, 2, 1, 1, 1, 1]),
                               (8, 3, 3, 3, [1, 3, 2, 2, 1, 1, 3, 2, 1]),
                               (9, 1, 0, 2, [3, 1, 2, 2, 1, 2, 3, 1, 1]),
                               (10, 3, 4, 2, [1, 2, 2, 3, 1, 1, 2, 3, 2]),
                               (8, 1, 6, 2, [2, 2, 1, 1, 3, 1, 2, 2, 1])]:
        v = {'N': N, 'qq': qq, 't': t, 's1': s1}
        v.update({'g%d' % k: gaps[k - 2] for k in range(2, 11)})
        s, d, rq, Qv, Qn, med, moy = _liste(N, qq, t, gaps, s1)
        assert 2 <= min(s) and max(s) <= 30 and Qn != Qv
        fmt = lambda x: ('%.4f' % x).rstrip('0').rstrip('.')
        nom = 'N = %d, Q%d' % (N, qq)
        out.append(spec('Liste, %s : %d' % (nom, Qv), 0, v, 'correct', [str(Qv)]))
        out += [
            spec('Liste, %s : erreur liste non triée' % nom, 0, v, 'incorrect', [str(Qn)],
                 MSG_P4_TRIE),
            spec('Liste, %s : erreur médiane' % nom, 0, v, 'incorrect', [fmt(med)], MSG_P4_MEDIANE),
            spec('Liste, %s : erreur moyenne de deux valeurs voisines' % nom, 0, v, 'incorrect',
                 [fmt(moy)], MSG_P4_MOYENNE),
        ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

def controle_structure_p4():
    """Les rangs ne dépendent pas des valeurs (strictement croissantes) : on les énumère tous"""
    n = 0
    for N in range(7, 11):
        for qq in (1, 3):
            for t in range(7):
                rq = (qq * N + 3) // 4
                pe = (13 * rq + t) % N + 1
                mA = (N + 1) // 2
                if pe != rq and pe != mA:
                    n += 1
    print('  structure P4 : %d combinaisons (N, Q, t) sans collision de rang sur 56' % n)


controle_structure_p4()

ajouter('9852d62c', [P1_DIAGRAMMES], specs_p1())
ajouter('86e43598', [P2_AGES, P2_QUARTS],
        reindexer(specs_p2_ages(), 0) + reindexer(specs_p2_quarts(), 1))
ajouter('98db0948', [P3_CUMUL, P3_FRACTION, P3_NOTES],
        reindexer(specs_p3_exo(False), 0) + reindexer(specs_p3_exo(True), 1)
        + reindexer(specs_p3_notes(), 2))
ajouter('acaa7317', [P4_LISTE], specs_p4())
