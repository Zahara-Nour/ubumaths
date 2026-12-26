"""Ajoute les variations validées à 6 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-probabilites-publies/ (chantier automatismes-lycee-probabilites :
fiches P8, P9 et O1, lot C).
P10 retirée (borne l2-10, décision du prof du 2026-12-02) : 89e928a4 n'est plus touché.

Phase 0 : section « Variations de modèles publiés » de docs/wip/automatismes-lycee-probabilites-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. Les variations n'écrivent aucun `blankDefaults` (il remplacerait celui de `shared`
en bloc : `acceptDecimal` reste hérité) ; 406224a9 n'a pas de `shared`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère les tirages
  (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se confondent ; les
  conditions écartent les tirages où cela arrive. Messages sans formule (écriture ordinaire) ; quand
  l'erreur dépend du type tiré, le message est choisi par `{{if:t==…|…}}` (résolu comme le corrigé).
  Quand l'espace des tirages dépasse LIMITE_ENUM, `verifier` tire 40 000 tirages au hasard (graine
  fixe) au lieu de tout énumérer. Les specs sont tirées au hasard (graine fixe) parmi les tirages
  conformes aux conditions, leurs réponses recalculées ici sans passer par les variables du modèle.
- P8 (d7507e78 v3, 1cfc575d v4, 2-397 et 2-399) : arbres ```probtree dont les branches utiles sont
  effacées (`?`). d7507e78 : A et ses deux branches effacées, P(Ā) écrite avec ses deux branches,
  P(A ∩ C) donnée : P_A(C̄) = 1 − P(A ∩ C) / (1 − P(Ā)). Erreurs : division par P(Ā), P_A(C) pour
  P_A(C̄), produit sur la branche de Ā. 1cfc575d : seules P(Ā) et la branche A → C̄ sont écrites :
  P(A ∩ C) = (1 − P(Ā)) (1 − P_A(C̄)). Erreurs : P(Ā) pour P(A), branche C̄ pour C, produit des deux
  nombres écrits.
  ÉCART À LA FICHE : la fiche ne détaille les erreurs que pour d7507e78 ; celles de 1cfc575d sont
  choisies ici (P(Ā) au lieu de P(A), branche de C̄ au lieu de C, produit des deux nombres écrits).
  Lecture de la fiche : « seules les branches Ā et A → C̄ sont écrites » = ces deux nombres, les
  autres branches portent `?`.
- P9 (4016b05c v3, 406224a9 v5, 2-396 et 2-395) : tableau ```tableau-croise de 3 tranches d'âge × sport
  / pas de sport (effectifs 6 à 30 par case), avec totaux. 4016b05c : une probabilité tirée parmi
  P(A_i), P(S ∩ A_i), P_{A_i}(S), P_{A_i}(S̄) (ligne i tirée), réponse en fraction. Erreurs selon le
  type : effectif au lieu de la probabilité, total de colonne, effectif total au dénominateur d'une
  conditionnelle, colonne au lieu de ligne (P_S(A) pour P_A(S)), P(S ∩ A) pris pour P_A(S), contraire.
  406224a9 : une fraction non simplifiée (numérateur et dénominateur sans diviseur commun) tirée dans
  le tableau ; quel nom ? (P_{A_i}(S), P_S(A_i), P(S ∩ A_i), P(A_i)) ; case choix, réponse = le type
  tiré (les quatre propositions sont toujours écrites dans cet ordre).
  ÉCART À LA FICHE : « effectif total au dénominateur d'une conditionnelle » et « P(S ∩ A) pris pour
  P_A(S) » valent pour les conditionnelles ; pour P(A_i) et P(S ∩ A_i) les erreurs sont adaptées
  (effectif, total de colonne, ligne trop courte, conditionnelle prise pour l'intersection).
- P10 (89e928a4 v3, 2-386) : tableau ```tableau-croise A / non A × B / non B en probabilités
  (multiples de 0,05, total général 1), trois cases cachées par l'un de trois motifs tirés, chacune
  retrouvée par une différence (total de sa ligne ou colonne − case connue). Le bloc lit les décimaux
  (cases = fractions exactes `Fraction.parse`) et calcule les totaux. Les noms de lignes / colonnes
  sont du texte simple (« non A »), la question porte les notations $\\overline{A}$.
  ÉCART À LA FICHE : l'erreur « ligne complétée par la colonne » est remplacée par « total recopié »
  (la case voisine de la colonne est elle-même cachée dans les motifs) ; les deux autres (total
  général pris à 100, 1 − valeur) et la somme sont gardées.
- O1 (289a085b v6, 2-390) : diagramme de Venn dessiné par le bloc ```figure (rectangle `polygone`,
  deux `cercle` à remplissage translucide, `texte` pour les quatre effectifs et les noms A et B) ;
  P(A ∩ B), P_A(B) ou P_B(A) (tiré). Erreurs : « A seul » ou « B seul » pris pour l'effectif du
  groupe, total sans les élèves hors de A et B, effectif total au dénominateur d'une conditionnelle,
  P_B(A) pour P_A(B), effectif au lieu de la probabilité, P_A(B) pour P(A ∩ B).

Usage : python3 docs/wip/questions/automatismes-lycee-probabilites-publies-c.py scripts/questions/automatismes-lycee-probabilites-publies
"""
from fractions import Fraction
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
ORIGINE = {'d7507e78': (2, 6), '1cfc575d': (3, 15), '4016b05c': (2, 14), '406224a9': (4, 16),
          '289a085b': (5, 29)}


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




# ---------------------------------------------------------------------------------------------
# Outils propres à ce lot
# ---------------------------------------------------------------------------------------------

def coul(contenu):
    """Réponse en couleur dans le corrigé (forme des modèles existants, avec espaces)"""
    return '\\textcolor{{{color:primary.0}}}{ ' + contenu + ' }'


def par_type(cle, textes):
    """Texte choisi par la valeur de `cle` (0, 1, 2…) : le dernier est le défaut"""
    return selon(cle, [(i, t) for i, t in enumerate(textes[:-1])], textes[-1])


def frac(n, d):
    return '\\frac{ %s }{ %s }' % (n, d)


def valeurs_depuis(v, donnees):
    """Toutes les valeurs (tirées et dérivées) d'un tirage de variation"""
    valeurs = {}
    for x in v['variables']:
        ex = x['expression']
        if ex.startswith('eval:'):
            valeurs[x['name']] = _evaluer(ex[5:], valeurs)
        elif '{{' in ex:
            valeurs[x['name']] = _entier(float(_resoudre(ex, valeurs).replace('{,}', '.')))
        else:
            valeurs[x['name']] = donnees[x['name']]
    return valeurs


def tirage(v, hasard, fixes=None):
    """Un tirage conforme aux conditions de `v`, avec des valeurs imposées (`fixes`)"""
    fixes = fixes or {}
    tirees = [x for x in v['variables'] if not x['expression'].startswith('eval:')
              and '{{' not in x['expression']]
    for _ in range(100000):
        d = {x['name']: fixes.get(x['name'], hasard.choice(_pool(x['expression']))) for x in tirees}
        valeurs = valeurs_depuis(v, d)
        if all(_evaluer(c, valeurs) for c in v['conditions']):
            return d
    raise SystemExit('aucun tirage conforme pour %s' % fixes)


def latex(f):
    """Fraction (ou entier) écrite en LaTeX, forme réduite"""
    f = Fraction(f)
    return str(f.numerator) if f.denominator == 1 else '\\frac{%d}{%d}' % (f.numerator, f.denominator)


def decimal(f):
    """Écriture décimale à virgule `0{,}35` d'une fraction décimale, ou None"""
    f = Fraction(f)
    for k in range(0, 7):
        if (f * 10 ** k).denominator == 1:
            n = int(f * 10 ** k)
            if k == 0:
                return str(n)
            texte = str(abs(n)).rjust(k + 1, '0')
            return texte[:-k] + '{,}' + texte[-k:]
    return None


def specs_valeur(nom, vi, v, valeur, erreurs, pourcent=True):
    """Specs d'une case de nombre : écritures justes acceptées, forme non réduite et pourcentage
    signalés, une spec par erreur prévue (valeur, message)"""
    f = Fraction(valeur)
    out = [spec('%s : %s' % (nom, latex(f)), 0, v, 'correct', [latex(f)])]
    d = decimal(f)
    if d is not None and f.denominator != 1:
        out.append(spec('%s : décimal %s' % (nom, d), 0, v, 'correct', [d]))
        out.append(spec('%s : décimal à point' % nom, 0, v, 'correct', [d.replace('{,}', '.')]))
    if f.denominator != 1:
        out.append(spec('%s : fraction non réduite' % nom, 0, v, 'unoptimal_form',
                        ['\\frac{%d}{%d}' % (2 * f.numerator, 2 * f.denominator)], None,
                        ['reducedFractions']))
    if pourcent and decimal(f * 100) is not None:
        out.append(spec('%s : pourcentage refusé' % nom, 0, v, 'bad_form', ['%s\\%%' % decimal(f * 100)]))
    for (val, message, libelle) in erreurs:
        out.append(spec('%s : erreur %s' % (nom, libelle), 0, v, 'incorrect', [latex(val)], message))
    return out


def preparer(variation_, specs_, vi):
    for s in specs_:
        s['variationIndex'] = vi
    return specs_


# Tableaux 3 × 2 (tranches d'âge × sport) de 4016b05c et 406224a9
LIGNES_AGE = ['Moins de 25 ans', 'De 25 à 49 ans', '50 ans ou plus']


def tableau_age():
    corps = ('```tableau-croise\nlignes: ' + ' ; '.join(LIGNES_AGE) + '\ncolonnes: Sport ; Pas de sport\n')
    for k, nom in enumerate(LIGNES_AGE):
        corps += '%s = {{s%d}} ; {{n%d}}\n' % (nom, k + 1, k + 1)
    return corps + 'coin: Âge \\ Pratique\n```'


CONTEXTE_AGE = ('On a interrogé des habitants d\'une ville sur leur pratique sportive. On note $A_1$ '
                'l\'évènement « la personne a moins de 25 ans », $A_2$ l\'évènement « elle a de 25 à '
                '49 ans », $A_3$ l\'évènement « elle a 50 ans ou plus » et $S$ l\'évènement « elle '
                'pratique un sport ». Le tableau donne les effectifs.')

VARS_AGE = ([var('s%d' % k, '6..30') for k in (1, 2, 3)] + [var('n%d' % k, '6..30') for k in (1, 2, 3)]
            + [var('r', '1..3'), var('t', '0..3'),
               var('T1', 'eval:s1+n1'), var('T2', 'eval:s2+n2'), var('T3', 'eval:s3+n3'),
               var('N', 'eval:T1+T2+T3'), var('Cs', 'eval:s1+s2+s3'), var('Cn', 'eval:n1+n2+n3'),
               var('sx', choisir('r', 1, 3, 's')), var('nx', choisir('r', 1, 3, 'n')),
               var('Tx', choisir('r', 1, 3, 'T'))])
COND_AGE = ['Tx != Cs', 'Tx != Cn', 'sx != nx']
# Pas de coïncidence entre erreurs du type 2 ou 3 (comparaisons croisées)
COND_AGE_CROISEES = ['t != 2 || sx*Tx != nx*N', 't != 2 || sx*Tx != nx*Cs', 't != 3 || nx*Tx != sx*N', 't != 3 || sx*Cn != nx*Tx']


def tirage_age(hasard, r, t, v):
    return tirage(v, hasard, {'r': r, 't': t})


def cellules_age(d):
    s = [d['s1'], d['s2'], d['s3']]
    n = [d['n1'], d['n2'], d['n3']]
    r = d['r'] - 1
    sx, nx = s[r], n[r]
    return dict(sx=sx, nx=nx, Tx=sx + nx, N=sum(s) + sum(n), Cs=sum(s), Cn=sum(n))


# =============================================================================================
# d7507e78 — 2-397, probabilité conditionnelle sur un arbre. P8, v3 : branches de A effacées.
# =============================================================================================

MSG_P8A_DIVISE = ('Tu as divisé par la probabilité de Ā : pour une probabilité sachant A, on divise '
                  'par la probabilité de A, qu\'il faut d\'abord retrouver à partir de celle de son '
                  'contraire.')
MSG_P8A_CONTRAIRE = ('Tu as donné la probabilité de C sachant A : on demande celle de l\'évènement '
                     'contraire de C, toujours sachant A.')
MSG_P8A_CHEMIN = ('Tu as multiplié sur la branche de Ā : on demande une probabilité sachant A, '
                  'les branches de Ā ne servent qu\'à retrouver la probabilité de A.')

P8_ARBRE_A = variation(
    'On considère l\'arbre pondéré ci-dessous, dont plusieurs branches sont effacées.\n\n'
    '```probtree\nA:?\n  C:?\n  \\overline{C}:?\n\\overline{A}:0.{{na}}\n  C:0.{{c}}\n'
    '  \\overline{C}:0.{{nc}}\n```\n\n'
    'On sait que $P(A\\cap C)={{eval:a*b/100;d}}$. Calcule $P_A(\\overline{C})$. Réponds par une '
    'fraction irréductible ou par un nombre décimal exact.\n\n$P_A(\\overline{C})=?$',
    [var('a', '2..8'), var('b', '1..9'), var('c', '1..9'), var('na', 'eval:10-a'),
     var('nb', 'eval:10-b'), var('nc', 'eval:10-c')],
    [case('{{eval:nb/10}}', [
        erreur(frac('{{eval:a*b}}', '{{eval:10*na}}'), MSG_P8A_DIVISE, 'Divisé par P(Ā)'),
        erreur('{{eval:b/10}}', MSG_P8A_CONTRAIRE, 'P_A(C) au lieu de P_A(C̄)'),
        erreur('{{eval:na*nc/100}}', MSG_P8A_CHEMIN, 'Mauvais chemin'),
    ])],
    [
        'Les deux branches issues de la racine sont contraires : $P(A)=1-P(\\overline{A})='
        '1-{{eval:na/10;d}}={{eval:a/10;d}}$.',
        'Un chemin se calcule par un produit : $P(A\\cap C)=P(A)\\times P_A(C)$, donc '
        '$P_A(C)=\\dfrac{P(A\\cap C)}{P(A)}=\\dfrac{ {{eval:a*b/100;d}} }{ {{eval:a/10;d}} }'
        '={{eval:b/10;d}}$.',
        'Les deux branches issues de $A$ sont contraires : $P_A(\\overline{C})=1-P_A(C)='
        '1-{{eval:b/10;d}}=' + coul('{{eval:nb/10;d}}') + '$.',
    ],
    'Les branches de $A$ sont effacées, mais celle de $\\overline{A}$ est écrite : commence par en '
    'déduire la probabilité de $A$.',
    ['b != 5', 'a != 5', 'a*b != na*nb', '10*a*b != na*na*nc', 'na*nc != 10*nb', 'na*nc != 10*b'],
)


def specs_p8a():
    v = P8_ARBRE_A
    out = []
    hasard = random.Random(81)
    for k in range(5):
        d = tirage(v, hasard)
        a, b, c = d['a'], d['b'], d['c']
        na, nb, nc = 10 - a, 10 - b, 10 - c
        nom = 'P_A(C̄), a = %d, b = %d' % (a, b)
        out += specs_valeur(nom, 0, d, Fraction(nb, 10), [
            (Fraction(a * b, 10 * na), MSG_P8A_DIVISE, 'divisé par P(Ā)'),
            (Fraction(b, 10), MSG_P8A_CONTRAIRE, 'P_A(C) au lieu de P_A(C̄)'),
            (Fraction(na * nc, 100), MSG_P8A_CHEMIN, 'mauvais chemin'),
        ], pourcent=(k == 0))
    return out


# =============================================================================================
# 1cfc575d — 2-399, probabilité d'un chemin. P8, v4 : seules Ā et A → C̄ sont écrites.
# =============================================================================================

MSG_P8B_COMPLEMENT = ('Tu as utilisé la probabilité de Ā écrite sur l\'arbre : celle du chemin '
                      'demandé commence par A, dont la probabilité se déduit de celle de Ā.')
MSG_P8B_BRANCHE = ('Tu as utilisé la branche écrite, qui mène à l\'évènement contraire de C : le '
                   'chemin demandé passe par C, dont la probabilité sachant A se déduit de celle-là.')
MSG_P8B_DEUX = ('Tu as multiplié les deux nombres écrits sur l\'arbre : ils ne sont pas sur le '
                'chemin demandé. Il faut d\'abord retrouver les deux probabilités de ce chemin.')

P8_CHEMIN = variation(
    'On considère l\'arbre pondéré ci-dessous, dont plusieurs branches sont effacées.\n\n'
    '```probtree\nA:?\n  C:?\n  \\overline{C}:0.{{nb}}\n\\overline{A}:0.{{na}}\n  C:?\n'
    '  \\overline{C}:?\n```\n\n'
    'Calcule $P(A\\cap C)$. Réponds par une fraction irréductible ou par un nombre décimal exact.'
    '\n\n$P(A\\cap C)=?$',
    [var('a', '2..8'), var('b', '2..8'), var('na', 'eval:10-a'), var('nb', 'eval:10-b')],
    [case('{{eval:a*b/100}}', [
        erreur('{{eval:na*b/100}}', MSG_P8B_COMPLEMENT, 'P(Ā) au lieu de P(A)'),
        erreur('{{eval:a*nb/100}}', MSG_P8B_BRANCHE, 'Branche de C̄ au lieu de C'),
        erreur('{{eval:na*nb/100}}', MSG_P8B_DEUX, 'Les deux nombres écrits'),
    ])],
    [
        'Un chemin se calcule par un produit : $P(A\\cap C)=P(A)\\times P_A(C)$. Aucune de ces deux '
        'probabilités n\'est écrite, mais on peut les déduire de celles qui le sont.',
        'Les branches issues de la racine sont contraires : $P(A)=1-P(\\overline{A})='
        '1-{{eval:na/10;d}}={{eval:a/10;d}}$. Les deux branches issues de $A$ aussi : '
        '$P_A(C)=1-P_A(\\overline{C})=1-{{eval:nb/10;d}}={{eval:b/10;d}}$.',
        '$P(A\\cap C)={{eval:a/10;d}}\\times{{eval:b/10;d}}=' + coul('{{eval:a*b/100;d}}') + '$.',
    ],
    'Pour le chemin qui passe par $A$ puis par $C$, il te faut $P(A)$ et $P_A(C)$ : aucune n\'est '
    'écrite, mais les branches contraires s\'ajoutent à $1$.',
    ['a != 5', 'b != 5', 'a != b', 'a + b != 10'],
)


def specs_p8b():
    v = P8_CHEMIN
    out = []
    hasard = random.Random(82)
    vus = []
    for k in range(5):
        d = tirage(v, hasard)
        while d in vus:
            d = tirage(v, hasard)
        vus.append(d)
        a, b = d['a'], d['b']
        na, nb = 10 - a, 10 - b
        nom = 'P(A∩C), a = %d, b = %d' % (a, b)
        out += specs_valeur(nom, 0, d, Fraction(a * b, 100), [
            (Fraction(na * b, 100), MSG_P8B_COMPLEMENT, 'P(Ā) au lieu de P(A)'),
            (Fraction(a * nb, 100), MSG_P8B_BRANCHE, 'branche de C̄ au lieu de C'),
            (Fraction(na * nb, 100), MSG_P8B_DEUX, 'les deux nombres écrits'),
        ], pourcent=(k == 0))
    return out


# =============================================================================================
# 4016b05c — 2-396, tableau croisé. P9, v3 : tableau 3 × 2 avec totaux, probabilité tirée.
# =============================================================================================

MSGS_P9A = {
    0: ['Un effectif n\'est pas une probabilité : divise-le par l\'effectif total.',
        'Tu as pris le total d\'une colonne : la tranche d\'âge correspond à une ligne.',
        'Il faut toute la ligne de la tranche, pas seulement ceux qui pratiquent un sport.'],
    1: ['Tu as divisé par le total de la ligne : ici, on divise par l\'effectif total.',
        'Un effectif n\'est pas une probabilité : divise-le par l\'effectif total.',
        'Tu as divisé par le total de la colonne : ici, on divise par l\'effectif total.'],
    2: ['Sachant la tranche, on ne garde que sa ligne : divise par le total de la ligne.',
        'Tu as divisé par le total de la colonne : sachant la tranche, on divise par celui de la ligne.',
        'Tu as calculé pour ceux qui ne pratiquent pas de sport : relis la question.'],
    3: ['Sachant la tranche, on ne garde que sa ligne : divise par le total de la ligne.',
        'Tu as calculé pour ceux qui pratiquent un sport : on demande le contraire.',
        'Tu as divisé par le total de la colonne : sachant la tranche, on divise par celui de la ligne.'],
}
LIBELLES_P9A = [['effectif au lieu de la probabilité', 'total d\'une colonne', 'sport seulement'],
                ['divisé par la ligne', 'effectif au lieu de la probabilité', 'divisé par la colonne'],
                ['divisé par le total', 'divisé par la colonne sport', 'contraire'],
                ['divisé par le total', 'sport au lieu du contraire', 'divisé par la colonne']]

# (numérateur, dénominateur) de chaque erreur, pour chaque type de question
E_NUM = [['{{Tx}}', '{{sx}}', '{{sx}}', '{{nx}}'],        # ... erreur 1 : numérateurs
         ['{{Cs}}', '{{sx}}', '{{sx}}', '{{sx}}'],        # erreur 2
         ['{{sx}}', '{{sx}}', '{{nx}}', '{{nx}}']]        # erreur 3
E_DEN = [['1', '{{Tx}}', '{{N}}', '{{N}}'],
         ['{{N}}', '1', '{{Cs}}', '{{Tx}}'],
         ['{{N}}', '{{Cs}}', '{{Tx}}', '{{Cn}}']]


QUESTIONS_P9A = [
    '$P(A_{{r}})=?$',
    '$P(S\\cap A_{{r}})=?$',
    '$P_{A_{{r}} }(S)=?$',
    '$P_{A_{{r}} }(\\overline{S})=?$',
]

VARS_P9A = (VARS_AGE + [
    var('num', par_type('t', ['{{Tx}}', '{{sx}}', '{{sx}}', '{{nx}}'])),
    var('den', par_type('t', ['{{N}}', '{{N}}', '{{Tx}}', '{{Tx}}'])),
    var('G', 'eval:gcd(num,den)'), var('Rn', 'eval:num/G'), var('Rd', 'eval:den/G'),
] + [var('w%d%s' % (e + 1, c), par_type('t', [(E_NUM if c == 'n' else E_DEN)[e][t] for t in range(4)]))
     for e in range(3) for c in ('n', 'd')])


def _messages_p9a(e):
    return par_type('t', [MSGS_P9A[t][e] for t in range(4)])


ETAPES_P9A = [
    ('Dans le tableau, la tranche $A_{{r}}$ compte ${{Tx}}$ personnes : ${{sx}}$ pratiquent un sport '
     'et ${{nx}}$ n\'en pratiquent pas. Il y a ${{N}}$ personnes interrogées en tout.'),
    par_type('t', [
        '$P(A_{{r}})=\\dfrac{ {{Tx}} }{ {{N}} }$ : on divise l\'effectif de la tranche (total de la '
        'ligne) par l\'effectif total.',
        '$P(S\\cap A_{{r}})=\\dfrac{ {{sx}} }{ {{N}} }$ : « sport et tranche » est une case du tableau, '
        'divisée par l\'effectif total.',
        '$P_{A_{{r}} }(S)=\\dfrac{ {{sx}} }{ {{Tx}} }$ : sachant la tranche, on ne regarde que la ligne '
        'de la tranche, donc on divise par le total de la ligne.',
        '$P_{A_{{r}} }(\\overline{S})=\\dfrac{ {{nx}} }{ {{Tx}} }$ : sachant la tranche, on ne regarde que '
        'la ligne de la tranche, donc on divise par le total de la ligne.']),
    '$\\dfrac{ {{num}} }{ {{den}} }{{if:G>1|=\\dfrac{ {{Rn}} }{ {{Rd}} } }}$ : la réponse est $' + coul('\\dfrac{ {{Rn}} }{ {{Rd}} }') + '$.',
]

P9_TABLEAU = variation(
    CONTEXTE_AGE + '\n\n' + tableau_age() + '\n\nOn choisit au hasard une personne parmi celles '
    'interrogées. Réponds par une fraction irréductible ou par un nombre décimal exact.\n\n'
    + par_type('t', QUESTIONS_P9A),
    VARS_P9A,
    [case(frac('{{Rn}}', '{{Rd}}'), [
        erreur(frac('{{w1n}}', '{{w1d}}'), _messages_p9a(0), 'Première erreur'),
        erreur(frac('{{w2n}}', '{{w2d}}'), _messages_p9a(1), 'Deuxième erreur'),
        erreur(frac('{{w3n}}', '{{w3d}}'), _messages_p9a(2), 'Troisième erreur'),
    ])],
    ETAPES_P9A,
    'Repère dans le tableau la ligne de la tranche d\'âge concernée. Une probabilité sachant cette '
    'tranche se calcule sur la ligne ; sinon, sur l\'ensemble des personnes interrogées.',
    COND_AGE + COND_AGE_CROISEES,
)


def specs_p9a():
    v = P9_TABLEAU
    out = []
    hasard = random.Random(91)
    for r, t in [(1, 0), (2, 1), (3, 2), (1, 3), (2, 2), (3, 3), (1, 1), (3, 0)]:
        d = tirage_age(hasard, r, t, v)
        c = cellules_age(d)
        sx, nx, Tx, N, Cs, Cn = c['sx'], c['nx'], c['Tx'], c['N'], c['Cs'], c['Cn']
        valeur = [Fraction(Tx, N), Fraction(sx, N), Fraction(sx, Tx), Fraction(nx, Tx)][t]
        erreurs_val = [(Fraction(Tx), Fraction(Cs, N), Fraction(sx, N)),
                       (Fraction(sx, Tx), Fraction(sx), Fraction(sx, Cs)),
                       (Fraction(sx, N), Fraction(sx, Cs), Fraction(nx, Tx)),
                       (Fraction(nx, N), Fraction(sx, Tx), Fraction(nx, Cn))][t]
        erreurs = [(erreurs_val[e], MSGS_P9A[t][e], LIBELLES_P9A[t][e]) for e in range(3)]
        nom = 'Tableau âge, ligne %d, %s' % (r, ['P(A)', 'P(S∩A)', 'P_A(S)', 'P_A(S̄)'][t])
        out += specs_valeur(nom, 0, d, valeur, erreurs, pourcent=(len(out) < 3 * 9))
    return out


# =============================================================================================
# 406224a9 — 2-395, quelle probabilité ? P9, v5 : une fraction lue dans un tableau.
# =============================================================================================

CHOIX_P9B = ('```choix\n- $P_{A_{{r}} }(S)$\n- $P_S(A_{{r}})$\n- $P(S\\cap A_{{r}})$\n'
             '- $P(A_{{r}})$\n```')

P9_CHOIX = variation(
    CONTEXTE_AGE + '\n\n' + tableau_age() + '\n\nOn choisit au hasard une personne parmi celles '
    'interrogées. On calcule une fraction avec les nombres du tableau, sans la simplifier : '
    '$\\dfrac{ {{fn}} }{ {{fd}} }$. Ce nombre est :\n\n' + CHOIX_P9B,
    VARS_AGE + [var('fn', par_type('t', ['{{sx}}', '{{sx}}', '{{sx}}', '{{Tx}}'])),
                var('fd', par_type('t', ['{{Tx}}', '{{Cs}}', '{{N}}', '{{N}}']))],
    [case('{{t}}')],
    [
        'Dans le tableau, la tranche $A_{{r}}$ compte ${{Tx}}$ personnes (total de sa ligne), '
        '${{Cs}}$ personnes pratiquent un sport (total de la colonne « sport »), et ${{N}}$ '
        'personnes sont interrogées (effectif total). Parmi les personnes de la tranche, ${{sx}}$ '
        'pratiquent un sport.',
        par_type('t', [
            'Le numérateur ${{sx}}$ est la case « tranche et sport » ; le dénominateur ${{Tx}}$ est le '
            'total de la ligne de la tranche : on ne garde que la tranche, c\'est une probabilité '
            'sachant $A_{{r}}$. Le nombre est $P_{A_{{r}} }(S)$.',
            'Le numérateur ${{sx}}$ est la case « tranche et sport » ; le dénominateur ${{Cs}}$ est le '
            'total de la colonne « sport » : on ne garde que les personnes qui pratiquent un sport, '
            'c\'est une probabilité sachant $S$. Le nombre est $P_S(A_{{r}})$.',
            'Le numérateur ${{sx}}$ est la case « tranche et sport » ; le dénominateur ${{N}}$ est '
            'l\'effectif total : c\'est la probabilité de l\'intersection. Le nombre est $P(S\\cap A_{{r}})$.',
            'Le numérateur ${{Tx}}$ est le total de la ligne de la tranche ; le dénominateur ${{N}}$ est '
            'l\'effectif total : c\'est la probabilité de la tranche. Le nombre est $P(A_{{r}})$.']),
    ],
    'Regarde d\'où viennent le numérateur et le dénominateur : une case, le total d\'une ligne, le '
    'total d\'une colonne, ou l\'effectif total ?',
    COND_AGE + ['gcd(fn, fd) == 1'],
)


def specs_p9b():
    v = P9_CHOIX
    out = []
    hasard = random.Random(92)
    for r, t in [(1, 0), (2, 1), (3, 2), (1, 3), (2, 0), (3, 1), (1, 2), (2, 3)]:
        d = tirage_age(hasard, r, t, v)
        nom = 'Fraction du tableau, ligne %d, %s' % (r, ['P_A(S)', 'P_S(A)', 'P(S∩A)', 'P(A)'][t])
        out.append(spec('%s : le bon choix' % nom, 0, d, 'correct', [str(t)]))
        for k in range(4):
            if k != t:
                out.append(spec('%s : proposition %d refusée' % (nom, k), 0, d, 'incorrect', [str(k)]))
    return out


# =============================================================================================
# 89e928a4 — 2-386, tableau croisé à compléter. P10, v3 : probabilités, total 1, trois cases.
# =============================================================================================

# u1 = P(A∩B), u2 = P(A∩B̄), u3 = P(Ā∩B), u4 = P(Ā∩B̄), en multiples de 0,05 (total 20)
# (listes ci-dessous : une par case demandée k, trois valeurs, une par motif m)
# Trois motifs de cases cachées (m), chacune retrouvée par une différence « total − case connue » :
#   cachée                  total (T)  case connue (x)
# m0 A∩B̄ ; Ā∩B ; P(B̄)     rA ; rN ; 20       u1 ; u4 ; q1
# m1 A∩B ; Ā∩B̄ ; P(Ā)     q1 ; q2 ; 20       u3 ; u2 ; rA
# m2 P(A) ; Ā∩B ; A∩B̄     20 ; q1 ; q2       rN ; u1 ; u4
TOTAUX_P10 = [['{{rA}}', '{{q1}}', '20'], ['{{rN}}', '{{q2}}', '{{q1}}'], ['20', '20', '{{q2}}']]
CONNUES_P10 = [['{{u1}}', '{{u3}}', '{{rN}}'], ['{{u4}}', '{{u2}}', '{{u1}}'], ['{{q1}}', '{{rA}}', '{{u4}}']]

MSG_P10_CENT = 'Tu as pris le total général égal à 100 : dans un tableau de probabilités, il vaut 1.'
MSG_P10_GENERAL = ('Tu as retiré la case connue au total général : il faut la retirer au total de '
                   'sa ligne ou de sa colonne.')
MSG_P10_SOMME = ('Tu as additionné : une case manquante s\'obtient par une différence, le total '
                 'moins les cases connues.')
MSG_P10_RECOPIE = ('Tu as recopié un total : il faut en retirer la case déjà connue de la même '
                   'ligne ou de la même colonne.')


def _vars_p10():
    out = [var('u1', '2..10'), var('u2', '2..10'), var('u3', '2..10'), var('u4', 'eval:20-u1-u2-u3'),
           var('m', '0..2'),
           var('rA', 'eval:u1+u2'), var('rN', 'eval:u3+u4'), var('q1', 'eval:u1+u3'),
           var('q2', 'eval:u2+u4')]
    for k in range(3):
        out.append(var('T%d' % (k + 1), par_type('m', [TOTAUX_P10[k][m] for m in range(3)])))
        out.append(var('x%d' % (k + 1), par_type('m', [CONNUES_P10[k][m] for m in range(3)])))
        out.append(var('g%d' % (k + 1), '{{if:T%d==20|{{eval:10000-5*x%d}}|{{eval:100-5*x%d}}}}'
                       % (k + 1, k + 1, k + 1)))
    return out


def _case_p10(k):
    kk = k + 1
    return case('{{eval:5*(T%d-x%d)/100}}' % (kk, kk), [
        erreur('{{eval:g%d/100}}' % kk,
               '{{if:T%d==20|%s|%s}}' % (kk, MSG_P10_CENT, MSG_P10_GENERAL), 'Total général'),
        erreur('{{eval:5*(T%d+x%d)/100}}' % (kk, kk), MSG_P10_SOMME, 'Somme'),
        erreur('{{eval:5*T%d/100}}' % kk, MSG_P10_RECOPIE, 'Total recopié'),
    ])


MASQUES_P10 = ['A/non B ; non A/B ; Total/non B', 'A/B ; non A/non B ; non A/Total',
               'A/Total ; non A/B ; A/non B']
# une liste par case demandée k, une question par motif m
LIGNES_P10 = [
    ['$P(A\\cap\\overline{B})=?$', '$P(A\\cap B)=?$', '$P(A)=?$'],
    ['$P(\\overline{A}\\cap B)=?$', '$P(\\overline{A}\\cap\\overline{B})=?$',
     '$P(\\overline{A}\\cap B)=?$'],
    ['$P(\\overline{B})=?$', '$P(\\overline{A})=?$', '$P(A\\cap\\overline{B})=?$'],
]

P10_PROBA = variation(
    'Soit $A$ et $B$ deux évènements d\'une même expérience aléatoire. Le tableau donne les '
    'probabilités de leurs intersections et de chacun des évènements ; « non A » désigne '
    'l\'évènement contraire $\\overline{A}$ et « non B » l\'évènement $\\overline{B}$.\n\n'
    '```tableau-croise\nlignes: A ; non A\ncolonnes: B ; non B\n'
    'A = {{eval:u1*5/100;d}} ; {{eval:u2*5/100;d}}\nnon A = {{eval:u3*5/100;d}} ; {{eval:u4*5/100;d}}\n'
    'coin: Évènement\nmasquer: ' + par_type('m', MASQUES_P10) + '\n```\n\n'
    'Complète les cases cachées.\n\n'
    + '\n\n'.join(par_type('m', [LIGNES_P10[k][m] for m in range(3)]) for k in range(3)),
    _vars_p10(),
    [_case_p10(0), _case_p10(1), _case_p10(2)],
    [
        'Dans un tableau de probabilités, chaque total est la **somme** de sa ligne ou de sa colonne, '
        'et le total général vaut $1$ : une case inconnue s\'obtient par **différence**.',
        'Première case demandée : total moins case connue, ${{eval:5*T1/100;d}}-{{eval:5*x1/100;d}}=' + coul('{{eval:5*(T1-x1)/100;d}}') + '$.',
        'Deuxième case demandée : total moins case connue, ${{eval:5*T2/100;d}}-{{eval:5*x2/100;d}}=' + coul('{{eval:5*(T2-x2)/100;d}}') + '$.',
        'Troisième case demandée : total moins case connue, ${{eval:5*T3/100;d}}-{{eval:5*x3/100;d}}=' + coul('{{eval:5*(T3-x3)/100;d}}') + '$.',
    ],
    'Une case cachée est la différence entre le total de sa ligne (ou de sa colonne) et la case '
    'connue de cette ligne (ou de cette colonne). Le total général vaut $1$.',
    ['u4 >= 2', 'u4 <= 10'] + ['T%d == 20 || (T%d + 2*x%d != 20 && T%d + x%d != 20)' % (k, k, k, k, k)
                              for k in (1, 2, 3)],
)


def specs_p10():
    v = P10_PROBA
    out = []
    hasard = random.Random(93)
    fmt = lambda x: decimal(Fraction(x, 20))
    for m in range(3):
        for k in range(2):
            d = tirage(v, hasard, {'m': m})
            u = [d['u1'], d['u2'], d['u3'], 20 - d['u1'] - d['u2'] - d['u3']]
            rA, rN, q1, q2 = u[0] + u[1], u[2] + u[3], u[0] + u[2], u[1] + u[3]
            T = {0: [rA, rN, 20], 1: [q1, q2, 20], 2: [20, q1, q2]}[m]
            x = {0: [u[0], u[3], q1], 1: [u[2], u[1], rA], 2: [rN, u[0], u[3]]}[m]
            rep = [fmt(T[j] - x[j]) for j in range(3)]
            nom = 'Tableau de probabilités, motif %d, tirage %d' % (m, k + 1)
            out.append(spec('%s : trois cases justes' % nom, 0, d, 'correct', rep))
            if k == 0:
                out.append(spec('%s : fractions décimales' % nom, 0, d, 'correct',
                                [latex(Fraction(T[j] - x[j], 20)) for j in range(3)]))
            for j in range(3):
                faux = list(rep)
                if T[j] == 20:
                    e1, msg1 = decimal(Fraction(10000 - 5 * x[j], 100)), MSG_P10_CENT
                else:
                    e1, msg1 = decimal(Fraction(100 - 5 * x[j], 100)), MSG_P10_GENERAL
                for texte, msg in [(e1, msg1), (decimal(Fraction(5 * (T[j] + x[j]), 100)), MSG_P10_SOMME),
                                   (decimal(Fraction(5 * T[j], 100)), MSG_P10_RECOPIE)]:
                    faux = list(rep)
                    faux[j] = texte
                    out.append(spec('%s : case %d, %s' % (nom, j + 1, msg[:28]), 0, d, 'incorrect',
                                    faux, msg))
    return out


# =============================================================================================
# 289a085b — 2-390, probabilité conditionnelle et intersection. O1 : diagramme de Venn.
# =============================================================================================

MSGS_O1 = {
    0: ['Les élèves hors de A et de B comptent dans l\'effectif total : ne les oublie pas.',
        'Tu as divisé par l\'effectif de A : on cherche l\'intersection, sur l\'ensemble des élèves.',
        'Un effectif n\'est pas une probabilité : divise-le par l\'effectif total.'],
    1: ['Le groupe A comprend aussi les élèves de A et B : ne prends pas seulement « A seul ».',
        'Sachant A, on ne garde que les élèves de A : divise par leur effectif, pas par le total.',
        'Tu as calculé la probabilité de A sachant B : on garde ici les élèves de A.'],
    2: ['Le groupe B comprend aussi les élèves de A et B : ne prends pas seulement « B seul ».',
        'Sachant B, on ne garde que les élèves de B : divise par leur effectif, pas par le total.',
        'Tu as calculé la probabilité de B sachant A : on garde ici les élèves de B.'],
}
LIBELLES_O1 = {0: ['sans les élèves hors de A et B', 'P_A(B) donnée', 'effectif au lieu de la probabilité'],
               1: ['A seul au dénominateur', 'effectif total au dénominateur', 'P_B(A)'],
               2: ['B seul au dénominateur', 'effectif total au dénominateur', 'P_A(B)']}

# erreur e, type t : (numérateur, dénominateur)
ERR_O1 = {
    (0, 0): ('{{c}}', '{{eval:a+b+c}}'), (0, 1): ('{{c}}', '{{eval:a+c}}'), (0, 2): ('{{c}}', '1'),
    (1, 0): ('{{c}}', '{{a}}'), (1, 1): ('{{c}}', '{{N}}'), (1, 2): ('{{c}}', '{{eval:b+c}}'),
    (2, 0): ('{{c}}', '{{b}}'), (2, 1): ('{{c}}', '{{N}}'), (2, 2): ('{{c}}', '{{eval:a+c}}'),
}

VENN = (
    '```figure\nfenetre: 0 ; 12 ; 0 ; 7\ntaille: grande\n'
    'description: Diagramme de Venn dans un rectangle : {{a}} élèves dans A seulement, {{c}} dans A '
    'et B, {{b}} dans B seulement, {{d}} ni dans A ni dans B.\n---\n'
    'R1 = point(0.2, 0.2, visible=faux)\nR2 = point(11.8, 0.2, visible=faux)\n'
    'R3 = point(11.8, 6.8, visible=faux)\nR4 = point(0.2, 6.8, visible=faux)\n'
    'polygone(R1, R2, R3, R4, couleur="gris")\n'
    'OA = point(4.2, 3.5, visible=faux)\nOB = point(7.8, 3.5, visible=faux)\n'
    'cercle(OA, rayon=2.6, couleur="bleu", remplissage="bleu", opacite_fond=0.12)\n'
    'cercle(OB, rayon=2.6, couleur="rouge", remplissage="rouge", opacite_fond=0.12)\n'
    'texte(2.1, 6.0, "A")\ntexte(9.9, 6.0, "B")\n'
    'texte(3.0, 3.5, "{{a}}")\ntexte(6.0, 3.5, "{{c}}")\ntexte(9.0, 3.5, "{{b}}")\n'
    'texte(1.0, 1.0, "{{d}}")\n```'
)

QUESTIONS_O1 = ['$P(A\\cap B)=?$', '$P_A(B)=?$', '$P_B(A)=?$']

VARS_O1 = ([var('a', '3..14'), var('b', '3..14'), var('c', '2..12'), var('d', '3..14'),
            var('t', '0..2'), var('N', 'eval:a+b+c+d'),
            var('num', '{{c}}'),
            var('den', par_type('t', ['{{N}}', '{{eval:a+c}}', '{{eval:b+c}}'])),
            var('G', 'eval:gcd(num,den)'), var('Rn', 'eval:num/G'), var('Rd', 'eval:den/G')]
           + [var('w%d%s' % (e + 1, cc), par_type('t', [ERR_O1[(t, e)][0 if cc == 'n' else 1] for t in range(3)]))
              for e in range(3) for cc in ('n', 'd')])


def _msg_o1(e):
    return par_type('t', [MSGS_O1[t][e] for t in range(3)])


P_VENN = variation(
    'Dans un lycée, on interroge des élèves. On note $A$ l\'évènement « l\'élève joue d\'un '
    'instrument » et $B$ l\'évènement « l\'élève chante dans la chorale ». Le diagramme donne le '
    'nombre d\'élèves dans chaque zone.\n\n' + VENN + '\n\nOn choisit au hasard un élève parmi '
    'ceux qui ont été interrogés. Réponds par une fraction irréductible ou par un nombre décimal '
    'exact.\n\n' + par_type('t', QUESTIONS_O1),
    VARS_O1,
    [case(frac('{{Rn}}', '{{Rd}}'), [
        erreur(frac('{{w1n}}', '{{w1d}}'), _msg_o1(0), 'Première erreur'),
        erreur(frac('{{w2n}}', '{{w2d}}'), _msg_o1(1), 'Deuxième erreur'),
        erreur(frac('{{w3n}}', '{{w3d}}'), _msg_o1(2), 'Troisième erreur'),
    ])],
    [
        'Les nombres du diagramme sont des effectifs : ${{a}}$ élèves dans $A$ seulement, ${{c}}$ dans '
        '$A$ et $B$, ${{b}}$ dans $B$ seulement, ${{d}}$ dans aucun des deux. Il y a '
        '${{a}}+{{c}}+{{b}}+{{d}}={{N}}$ élèves en tout.',
        par_type('t', [
            '$P(A\\cap B)=\\dfrac{ {{c}} }{ {{N}} }$ : les élèves de $A\\cap B$ sont dans la zone commune, '
            'sur l\'effectif total.',
            '$P_A(B)=\\dfrac{ {{c}} }{ {{eval:a+c}} }$ : sachant $A$, on ne garde que le cercle $A$ '
            '(${{a}}+{{c}}={{eval:a+c}}$ élèves), dont ${{c}}$ sont aussi dans $B$.',
            '$P_B(A)=\\dfrac{ {{c}} }{ {{eval:b+c}} }$ : sachant $B$, on ne garde que le cercle $B$ '
            '(${{b}}+{{c}}={{eval:b+c}}$ élèves), dont ${{c}}$ sont aussi dans $A$.']),
        '$\\dfrac{ {{num}} }{ {{den}} }{{if:G>1|=\\dfrac{ {{Rn}} }{ {{Rd}} } }}$ : la réponse est $' + coul('\\dfrac{ {{Rn}} }{ {{Rd}} }') + '$.',
    ],
    '{{if:t==0|Les élèves de $A\\cap B$ sont dans la zone commune aux deux cercles : compare leur nombre à celui de tous les élèves interrogés, y compris ceux qui sont hors des deux cercles.|{{if:t==1|Sachant $A$, on se restreint au cercle de $A$ : il contient deux zones, compte les deux. Parmi ces élèves, combien sont aussi dans $B$ ?|Sachant $B$, on se restreint au cercle de $B$ : il contient deux zones, compte les deux. Parmi ces élèves, combien sont aussi dans $A$ ?}}}}',
    ['a != b', 'a != b + c', 'b != a + c'],
)


def specs_o1():
    v = P_VENN
    out = []
    hasard = random.Random(94)
    for k, t in enumerate([0, 1, 2, 0, 1, 2]):
        d = tirage(v, hasard, {'t': t})
        a, b, c, dd = d['a'], d['b'], d['c'], d['d']
        N = a + b + c + dd
        valeur = [Fraction(c, N), Fraction(c, a + c), Fraction(c, b + c)][t]
        faux = {0: [Fraction(c, a + b + c), Fraction(c, a + c), Fraction(c)],
                1: [Fraction(c, a), Fraction(c, N), Fraction(c, b + c)],
                2: [Fraction(c, b), Fraction(c, N), Fraction(c, a + c)]}[t]
        erreurs = [(faux[e], MSGS_O1[t][e], LIBELLES_O1[t][e]) for e in range(3)]
        nom = 'Venn %s, a = %d, c = %d, b = %d, d = %d' % (['P(A∩B)', 'P_A(B)', 'P_B(A)'][t], a, c, b, dd)
        out += specs_valeur(nom, 0, d, valeur, erreurs, pourcent=(k < 3))
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('d7507e78', [P8_ARBRE_A], specs_p8a())
ajouter('1cfc575d', [P8_CHEMIN], specs_p8b())
ajouter('4016b05c', [P9_TABLEAU], specs_p9a())
ajouter('406224a9', [P9_CHOIX], specs_p9b())
ajouter('289a085b', [P_VENN], specs_o1())
