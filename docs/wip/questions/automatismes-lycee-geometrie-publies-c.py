"""Ajoute les variations validées des fiches P10, P11 et P12 à trois modèles publiés exportés de prod
dans scripts/questions/automatismes-lycee-geometrie-publies/ (chantier automatismes-lycee-geometrie).

Phase 0 : docs/archive/wip/automatismes-lycee-geometrie/automatismes-lycee-geometrie-fiches.md (validée par le prof). Les variations
s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ; seuls
`variations` et `testSpecs` changent, jamais `shared`, `options`, `title`, `level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit les ajouts sans les doubler. Il ne touche qu'aux trois fichiers ci-dessous.

- P10 → 22d947f4 « Calculer une longueur avec Pythagore » (4-034, 9 variations d'origine)
  (v10) triangle rectangle, hypoténuse (3 à 10) et un côté de l'angle droit (2 à 9) : l'autre côté,
  valeur exacte réduite (entier si le radicande est un carré parfait, sinon a√b avec b sans facteur
  carré) ; case `requiredForm: exactReduced` (√12 et √16 refusés) ;
  (v11) deux triangles rectangles qui partagent l'hypoténuse AC, B et F de part et d'autre de AC,
  sur le cercle de diamètre AC (les deux angles droits sont vrais sur la figure) : AB, BC, AF
  donnés, FC exact réduit en deux Pythagore.
- P11 → f55d07b0 « Calculer une longueur avec Thalès » (3-060, 7 variations d'origine)
  (v8) triangles emboîtés, MN, BC et MB (entre les parallèles) donnés : AM, entier de 2 à 6
  (poser x ; x/(x+MB) = MN/BC) ; données entières ou à une décimale (demi-entiers) ;
  (v9) papillon, la diagonale entière [BM] et la moitié [AM] données, BC : MN (AB par différence).
- P12 → dbd5debf « Écrire cos, sin ou tan d'un angle » (3-023, 6 variations d'origine)
  (v7) figure, les trois côtés d'un triplet pythagoricien (3-4-5, 5-12-13, 8-15-17, 7-24-25,
  20-21-29, multiplié par 1 à 3, hypoténuse ≤ 30) : cos, sin ou tan de l'angle marqué (en B ou C)
  en fraction irréductible ; (v8) même question sans figure, angle nommé.

Décisions et pièges du lot :
- Aucune variable `e` ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Trois erreurs prévues par case, écrites en toutes lettres (aucune lettre de sommet : les lettres
  des figures tournent) ; le script énumère TOUS les tirages (`verifier`) et refuse une erreur qui
  vaut la bonne réponse, ou deux erreurs qui se confondent (au centième près).
- Valeur exacte : `kk` est le plus grand k dont le carré divise le radicande `dd`, `mm = dd / kk²` ;
  la réponse s'écrit `kk` (mm = 1), `√mm` (kk = 1) ou `kk√mm` : trois drapeaux `fa`, `fb`, `fc`
  commandent trois `{{if:…}}` mis bout à bout.
- P10 v10 : l'erreur « carrés additionnés » est √(h² + c²) ; « longueurs soustraites » h − c ;
  « racine oubliée » h² − c². P10 v11 : « AC donné pour FC », « carrés additionnés » √(AC² + AF²),
  « racine oubliée ». √64 laissé (écriture non réduite de la bonne valeur) n'est pas une erreur
  prévue (même valeur : le juge répond « Simplifie la racine. »), c'est une spec refusée.
- P11 v8 : x = AM de 2 à 6, MB de 1 à 6 (x ≠ MB), facteur n/2 (n de 3 à 6, soit 1,5 ; 2 ; 2,5 ; 3) :
  MN = x·n/2 et BC = (x + MB)·n/2. Le facteur évite MN = AM, qui rendrait la figure trop
  parlante. Erreurs : MB pris pour AB (rapport AM/MB), rapport renversé, AB donné pour AM.
  P11 v9 : AB de 2 à 8, AM de 2 à 8 avec AM < AB (sinon M sort de la fenêtre de la figure), BM = AB + AM, BC = AB·n/2 (n de 3 à 6).
  Erreurs : diagonale entière prise pour la moitié, rapport renversé, même différence ajoutée.
- P12 : fractions irréductibles par `requiredForm` (motif `pn/pd`), 6/10 refusé ; un triplet
  primitif a ses côtés deux à deux premiers entre eux, donc la fraction réduite est celle du triplet.

Usage : python3 docs/wip/questions/automatismes-lycee-geometrie-publies-c.py scripts/questions/automatismes-lycee-geometrie-publies
(lance ensuite `pnpm exec prettier` sur les trois fichiers : lancer depuis la racine du dépôt.)
"""
import itertools
import json
import math
import os
import re
import subprocess
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine, relevés sur l'export de prod
ORIGINE = {'22d947f4': (9, 30), 'f55d07b0': (7, 18), 'dbd5debf': (6, 25)}

ECRITS = []


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    attendu = {'status': status}
    if violations:
        attendu['constraintViolations'] = violations
    if message is not None:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': attendu, 'answers': answers}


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


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return P0 + '{' + contenu + '}'


def choisir(nom, valeurs):
    """Expression `eval:` qui vaut valeurs[j] quand la variable `nom` vaut j (somme d'indicatrices)"""
    return 'eval:' + '+'.join('(%s)*(1-min(abs(%s-%d),1))' % (v, nom, j) for j, v in enumerate(valeurs))


# Les lettres des figures tournent avec la variable `s` (comme le reste du modèle) : A R E, B S F…
LETTRES = {'A': 'ARE', 'B': 'BSF', 'C': 'CTG', 'M': 'MUK', 'N': 'NVL'}


def T(texte):
    """Remplace chaque marqueur <A>, <B>, <C>, <M>, <N> par la lettre du jeu tiré (variable s)."""
    def sub(m):
        return ''.join('{{if:s==%d|%s|}}' % (j, c) for j, c in enumerate(LETTRES[m.group(1)]))
    return re.sub(r'<([ABCMN])>', sub, texte)


# ---------------------------------------------------------------------------------------------
# Vérification : énumère tous les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

ENV_FONCTIONS = {'floor': math.floor, 'abs': abs, 'min': min, 'max': max, 'gcd': math.gcd,
                 'mod': lambda a, b: a % b, 'round': round, 'sqrt': math.sqrt}


def _pool(expression):
    if expression.startswith('eval:'):
        return None
    if '..' in expression:
        a, b = expression.split('..')
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in expression.split('|')]


def _evaluer(expression, valeurs):
    expression = expression.split(';')[0].replace('^', '**')
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


_MOD_SIMPLE = re.compile(r'\{\{(?!\{)((?:[^{}]|\{[^{}]*\})*?)\}\}')


def _resoudre(modele, valeurs):
    """Remplace les `{{…}}` (variables, eval, if) du plus profond au plus extérieur."""
    def remplacer(m):
        contenu = m.group(1)
        if contenu.startswith('eval:'):
            v = _evaluer(contenu[5:], valeurs)
            return repr(v)
        if contenu.startswith('if:'):
            corps = contenu[3:]
            cond, reste = corps.split('|', 1)
            a, b = reste.split('|', 1)
            return a if _evaluer(cond.strip(), valeurs) else b
        nom = contenu.split(';')[0]
        return repr(valeurs[nom])
    precedent = None
    while precedent != modele:
        precedent = modele
        modele = _MOD_SIMPLE.sub(remplacer, modele)
    return modele


def _nombre(modele, valeurs):
    texte = _resoudre(modele, valeurs)
    texte = texte.replace('{,}', '.')
    texte = re.sub(r'\\dfrac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    texte = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', texte)
    texte = re.sub(r'(\d)\s*sqrt', r'\1*sqrt', texte)
    return float(eval(texte, {'__builtins__': {}}, {'sqrt': math.sqrt}))


def verifier(nom, v):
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
            vus = []
            for e in b.get('expectedErrors', []):
                val = _nombre(e['answer'], valeurs)
                if abs(val - bonne) < 0.006:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {e["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if any(abs(val - w) < 0.006 for w in vus):
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j}', v)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    ECRITS.append(chemin)
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


# ---------------------------------------------------------------------------------------------
# Valeur exacte réduite : radicande dd = kk² × mm, mm sans facteur carré
# ---------------------------------------------------------------------------------------------

def _facteur_carre(radicande):
    cartes = ['1'] + ['%d*(1-min(mod(%s,%d),1))' % (k, radicande, k * k) for k in range(2, 10)]
    return 'eval:max(' + ','.join(cartes) + ')'


def variables_exactes(radicande):
    """kk, mm et les drapeaux fa (entier), fb (√mm), fc (kk√mm) pour le radicande `radicande`"""
    return [var('kk', _facteur_carre(radicande)), var('mm', 'eval:(%s)/(kk)^2' % radicande),
            var('fa', 'eval:1-min(mm-1,1)'), var('fb', 'eval:min(mm-1,1)*(1-min(kk-1,1))'),
            var('fc', 'eval:min(mm-1,1)*min(kk-1,1)')]


EXACTE = ('{{if:fa==1|{{kk}}|}}{{if:fb==1|\\sqrt{ {{mm}} }|}}'
          '{{if:fc==1|{{kk}}\\sqrt{ {{mm}} }|}}')
EXACT_FORME = {'requiredForm': 'exactReduced'}


FIN_EXACTE = couleur(EXACTE)
# « √dd = » n'est écrit que si la réduction change quelque chose (pas quand dd n'a aucun facteur carré)
SUITE_RACINE = '{{if:fb==0|\\sqrt{ {{dd}} } = |}}'

# =============================================================================================
# 22d947f4 — 4-034, P10
# =============================================================================================

MSG_P10_CARRES = ('Tu as additionné les carrés : le côté cherché est un côté de l\'angle droit, on '
                  'soustrait le carré du côté connu au carré de l\'hypoténuse.')
MSG_P10_LONGUEURS = ('Les longueurs ne se soustraient pas : dans le théorème de Pythagore, ce sont '
                     'leurs carrés.')
MSG_P10_RACINE = ('Tu as oublié la racine carrée : le théorème de Pythagore donne le carré de la '
                  'longueur, pas la longueur.')

# --- (v10) un côté de l'angle droit, valeur exacte -------------------------------------------

_MX = 'max(cc, sqrt(dd))'
P10_V1_FIGURE = T(
    '```figure\n'
    'fenetre: 0 ; 10 ; 0 ; {{eval:round(10*(2.2 + 7*sqrt(dd)/' + _MX + '))/10;d}}\n'
    'description: Triangle <A><B><C> rectangle en <A>.\n'
    '---\n'
    '<A> = point({{if:o==0|1|9}}, 1, etiquette="{{if:o==0|bas-gauche|bas-droite}}")\n'
    '<B> = point({{if:o==0|{{eval:round(100*(1 + 7*cc/' + _MX + '))/100;d}}|'
    '10 - ({{eval:round(100*(1 + 7*cc/' + _MX + '))/100;d}})}}, 1, '
    'etiquette="{{if:o==0|bas-droite|bas-gauche}}")\n'
    '<C> = point({{if:o==0|1|9}}, {{eval:round(100*(1 + 7*sqrt(dd)/' + _MX + '))/100;d}}, '
    'etiquette="{{if:o==0|haut-gauche|haut-droite}}")\n'
    'segment(<A>, <B>)\n'
    'segment(<B>, <C>)\n'
    'segment(<C>, <A>)\n'
    'angle(<B>, <A>, <C>, marque="carre")\n'
    '```')

P10_V1 = variation(
    T('Le triangle $<A><B><C>$ est rectangle en $<A>$. On donne $<B><C> = {{hy}}~\\unit{cm}$ et '
      '$<A><B> = {{cc}}~\\unit{cm}$. Calcule la valeur **exacte** de $<A><C>$ : un entier si c\'est '
      'possible, sinon une racine carrée simplifiée.\n\n')
    + P10_V1_FIGURE + T('\n\n$<A><C> = ?~\\unit{cm}$'),
    [var('s', '0..2'), var('o', '0..1'), var('hy', '3..10'), var('cc', '2..9'),
     var('dd', 'eval:(hy)^2-(cc)^2')] + variables_exactes('dd'),
    [case(EXACTE, [
        erreur('\\sqrt{ {{eval:(hy)^2+(cc)^2}} }', MSG_P10_CARRES, 'Carrés additionnés'),
        erreur('{{eval:(hy)-(cc)}}', MSG_P10_LONGUEURS, 'Longueurs soustraites'),
        erreur('{{dd}}', MSG_P10_RACINE, 'Racine oubliée'),
    ], EXACT_FORME)],
    [T('Le triangle $<A><B><C>$ est rectangle en $<A>$ : son hypoténuse est $<B><C>$. D\'après le '
       '**théorème de Pythagore**, $$<B><C>^2 = <A><B>^2 + <A><C>^2 \\quad\\text{donc}\\quad '
       '<A><C>^2 = <B><C>^2 - <A><B>^2$$'),
     T('$$<A><C>^2 = {{hy}}^2 - {{cc}}^2 = {{eval:(hy)^2}} - {{eval:(cc)^2}} = {{dd}}$$'),
     '{{if:fa==1|${{dd}}$ est un carré parfait : ${{kk}}^2 = {{dd}}$.|}}'
     '{{if:fb==1|${{dd}}$ n\'a aucun carré parfait comme facteur : on garde la racine carrée.|}}'
     '{{if:fc==1|${{dd}} = {{eval:(kk)^2}} \\times {{mm}}$ : on sort ${{kk}}$ de la racine.|}}',
     T('$$<A><C> = ') + SUITE_RACINE + FIN_EXACTE + '~\\unit{cm}$$'],
    T('Repère l\'hypoténuse : c\'est le côté en face de l\'angle droit. Le côté cherché n\'est pas '
      'l\'hypoténuse : écris le théorème de Pythagore, puis isole le carré du côté cherché.'),
    ['cc < hy'],
)

P10_V1_SPECS_BASE = {'s': 0, 'o': 0}


def _s10a(desc, hy, cc, status, rep, message=None, violations=None):
    return spec(desc, 0, dict(P10_V1_SPECS_BASE, hy=hy, cc=cc), status, rep, message, violations)


SPECS_P10_V1 = [
    _s10a('BC = 5, AB = 3 : AC = 4 (carré parfait, sans racine)', 5, 3, 'correct', ['4']),
    _s10a('BC = 10, AB = 6 : AC = 8', 10, 6, 'correct', ['8']),
    _s10a('BC = 3, AB = 2 : AC = √5', 3, 2, 'correct', ['\\sqrt{5}']),
    _s10a('BC = 4, AB = 2 : AC = 2√3', 4, 2, 'correct', ['2\\sqrt{3}']),
    _s10a('BC = 6, AB = 3 : AC = 3√3', 6, 3, 'correct', ['3\\sqrt{3}']),
    _s10a('BC = 9, AB = 2 : AC = √77', 9, 2, 'correct', ['\\sqrt{77}']),
    _s10a('√12 refusé : la racine se simplifie', 4, 2, 'bad_form', ['\\sqrt{12}'], None, ['form']),
    _s10a('√16 refusé : c\'est un entier', 5, 3, 'bad_form', ['\\sqrt{16}'], None, ['form']),
    _s10a('Valeur approchée 3,46 refusée', 4, 2, 'incorrect', ['3{,}46']),
    _s10a('Erreur : carrés additionnés, √34', 5, 3, 'incorrect', ['\\sqrt{34}'], MSG_P10_CARRES),
    _s10a('Erreur : carrés additionnés, √20', 4, 2, 'incorrect', ['\\sqrt{20}'], MSG_P10_CARRES),
    _s10a('Erreur : longueurs soustraites, 2', 5, 3, 'incorrect', ['2'], MSG_P10_LONGUEURS),
    _s10a('Erreur : longueurs soustraites, 4 − 2', 4, 2, 'incorrect', ['2'], MSG_P10_LONGUEURS),
    _s10a('Erreur : racine oubliée, 16', 5, 3, 'incorrect', ['16'], MSG_P10_RACINE),
    _s10a('Erreur : racine oubliée, 12', 4, 2, 'incorrect', ['12'], MSG_P10_RACINE),
]

# --- (v11) deux triangles rectangles, une hypoténuse commune -------------------------------

MSG_P10_AC = ('Tu as donné AC, l\'hypoténuse commune aux deux triangles : on demande FC, un côté de '
              'l\'angle droit du triangle AFC.')
MSG_P10_CARRES_2 = ('Tu as additionné les carrés : FC est un côté de l\'angle droit, on soustrait '
                    'le carré de AF au carré de AC.')
MSG_P10_RACINE_2 = ('Tu as oublié la racine carrée : le théorème de Pythagore donne le carré de '
                    'la longueur, pas la longueur.')

# A = (1 ; 0), C = (9 ; 0) : B et F sont sur le cercle de diamètre [AC] (angles droits vrais).
# Coordonnées d'un point P d'hypoténuse [AC] avec AP = p et P au-dessus : (1 + 8p²/AC² ; 8·p·PC/AC²).
P10_V2_FIGURE = (
    '```figure\n'
    'fenetre: -0.5 ; 10.5 ; {{eval:-round(10*(8*(af)*sqrt(dd)/(ll) + 1.2))/10;d}} ; '
    '{{eval:round(10*(8*(ab)*(bc)/(ll) + 1.2))/10;d}}\n'
    'description: Les triangles ABC, rectangle en B, et AFC, rectangle en F, ont la même '
    'hypoténuse [AC] ; B est au-dessus de [AC] et F en dessous.\n'
    '---\n'
    'A = point(1, 0, etiquette="gauche")\n'
    'C = point(9, 0, etiquette="droite")\n'
    'B = point({{eval:round(100*(1 + 8*(ab)^2/(ll)))/100;d}}, '
    '{{eval:round(100*(8*(ab)*(bc)/(ll)))/100;d}}, etiquette="haut")\n'
    'F = point({{eval:round(100*(1 + 8*(af)^2/(ll)))/100;d}}, '
    '{{eval:-round(100*(8*(af)*sqrt(dd)/(ll)))/100;d}}, etiquette="bas")\n'
    'segment(A, B)\n'
    'segment(B, C)\n'
    'segment(A, F)\n'
    'segment(F, C)\n'
    'segment(A, C)\n'
    'angle(A, B, C, marque="carre")\n'
    'angle(A, F, C, marque="carre")\n'
    '```')

P10_V2 = variation(
    'Les triangles $ABC$ et $AFC$ sont rectangles en $B$ et en $F$ ; ils ont la même hypoténuse '
    '$[AC]$. On donne $AB = {{ab}}~\\unit{cm}$, $BC = {{bc}}~\\unit{cm}$ et $AF = {{af}}~\\unit{cm}$. '
    'Calcule la valeur **exacte** de $FC$ : un entier si c\'est possible, sinon une racine carrée '
    'simplifiée.\n\n' + P10_V2_FIGURE + '\n\n$FC = ?~\\unit{cm}$',
    [var('ab', '2..9'), var('bc', '2..9'), var('af', '2..9'),
     var('ll', 'eval:(ab)^2+(bc)^2'), var('dd', 'eval:(ll)-(af)^2')] + variables_exactes('dd'),
    [case(EXACTE, [
        erreur('\\sqrt{ {{ll}} }', MSG_P10_AC, 'AC donné pour FC'),
        erreur('\\sqrt{ {{eval:(ll)+(af)^2}} }', MSG_P10_CARRES_2, 'Carrés additionnés'),
        erreur('{{dd}}', MSG_P10_RACINE_2, 'Racine oubliée'),
    ], EXACT_FORME)],
    ['Le triangle $ABC$ est rectangle en $B$ : son hypoténuse est $[AC]$. D\'après le **théorème de '
     'Pythagore**, $$AC^2 = AB^2 + BC^2 = {{ab}}^2 + {{bc}}^2 = {{eval:(ab)^2}} + {{eval:(bc)^2}} '
     '= {{ll}}$$',
     'Le triangle $AFC$ est rectangle en $F$ : $[AC]$ est aussi son hypoténuse. D\'après le '
     '**théorème de Pythagore**, $$AC^2 = AF^2 + FC^2 \\quad\\text{donc}\\quad '
     'FC^2 = AC^2 - AF^2 = {{ll}} - {{af}}^2 = {{ll}} - {{eval:(af)^2}} = {{dd}}$$',
     '{{if:fa==1|${{dd}}$ est un carré parfait : ${{kk}}^2 = {{dd}}$.|}}'
     '{{if:fb==1|${{dd}}$ n\'a aucun carré parfait comme facteur : on garde la racine carrée.|}}'
     '{{if:fc==1|${{dd}} = {{eval:(kk)^2}} \\times {{mm}}$ : on sort ${{kk}}$ de la racine.|}}',
     '$$FC = ' + SUITE_RACINE + FIN_EXACTE + '~\\unit{cm}$$'],
    'Les deux triangles ont la même hypoténuse $[AC]$ : calcule d\'abord $AC^2$ dans le triangle où '
    'tu connais les deux côtés de l\'angle droit.',
    ['dd >= 2', 'af != ab', 'af != bc'],
)


def _s10b(desc, ab, bc, af, status, rep, message=None, violations=None):
    return spec(desc, 1, {'ab': ab, 'bc': bc, 'af': af}, status, rep, message, violations)


SPECS_P10_V2 = [
    _s10b('AB = 3, BC = 5, AF = 4 : AC² = 34, FC = 3√2', 3, 5, 4, 'correct', ['3\\sqrt{2}']),
    _s10b('AB = 3, BC = 4, AF = 2 : AC² = 25, FC = √21', 3, 4, 2, 'correct', ['\\sqrt{21}']),
    _s10b('AB = 6, BC = 7, AF = 2 : AC² = 85, FC = 9 (entier)', 6, 7, 2, 'correct', ['9']),
    _s10b('AB = 4, BC = 8, AF = 2 : AC² = 80, FC = √76 = 2√19', 4, 8, 2, 'correct', ['2\\sqrt{19}']),
    _s10b('AB = 3, BC = 5, AF = 2 : FC = √30', 3, 5, 2, 'correct', ['\\sqrt{30}']),
    _s10b('√18 refusé : la racine se simplifie', 3, 5, 4, 'bad_form', ['\\sqrt{18}'], None, ['form']),
    _s10b('√81 refusé : c\'est un entier', 6, 7, 2, 'bad_form', ['\\sqrt{81}'], None, ['form']),
    _s10b('Valeur approchée 4,24 refusée', 3, 5, 4, 'incorrect', ['4{,}24']),
    _s10b('Erreur : AC donné pour FC, √34', 3, 5, 4, 'incorrect', ['\\sqrt{34}'], MSG_P10_AC),
    _s10b('Erreur : AC donné pour FC, √25', 3, 4, 2, 'incorrect', ['5'], MSG_P10_AC),
    _s10b('Erreur : carrés additionnés, √50', 3, 5, 4, 'incorrect', ['\\sqrt{50}'], MSG_P10_CARRES_2),
    _s10b('Erreur : carrés additionnés, √29', 3, 4, 2, 'incorrect', ['\\sqrt{29}'], MSG_P10_CARRES_2),
    _s10b('Erreur : racine oubliée, 18', 3, 5, 4, 'incorrect', ['18'], MSG_P10_RACINE_2),
    _s10b('Erreur : racine oubliée, 21', 3, 4, 2, 'incorrect', ['21'], MSG_P10_RACINE_2),
]

ajouter('22d947f4', [P10_V1, P10_V2], SPECS_P10_V1 + SPECS_P10_V2)

# =============================================================================================
# f55d07b0 — 3-060, P11
# =============================================================================================

MSG_P11_SOMMET = ('Tu as pris la longueur entre les parallèles pour la longueur depuis le sommet : '
                  'dans le rapport de Thalès, il faut la longueur depuis le sommet.')
MSG_P11_RENVERSE = ('Tu as renversé le rapport : le petit triangle a des côtés plus courts que le '
                    'grand, la longueur cherchée est la plus petite.')
MSG_P11_ENTIERE = ('Tu as calculé la longueur entière depuis le sommet : on demande seulement la '
                   'partie avant la parallèle.')

_FIG_EMBOITES = T(
    '```figure\n'
    'fenetre: 0 ; 10 ; 0 ; 6.6\n'
    'description: Triangle <A><B><C>, <M> sur [<A><B>], <N> sur [<A><C>], segment [<M><N>] parallèle à '
    '[<B><C>].\n'
    '---\n'
    '<A> = point(1, {{if:o==0|1|5.6}}, etiquette="gauche")\n'
    '<B> = point(9, {{if:o==0|1.6|5.0}}, etiquette="droite")\n'
    '<C> = point(6.2, {{if:o==0|5.6|1.0}}, etiquette="{{if:o==0|haut|bas}}")\n'
    '<M> = point(<A>.x + ({{xa}}/({{xa}}+{{mb}}))*(<B>.x - <A>.x), '
    '<A>.y + ({{xa}}/({{xa}}+{{mb}}))*(<B>.y - <A>.y), etiquette="{{if:o==0|bas|haut}}")\n'
    '<N> = point(<A>.x + ({{xa}}/({{xa}}+{{mb}}))*(<C>.x - <A>.x), '
    '<A>.y + ({{xa}}/({{xa}}+{{mb}}))*(<C>.y - <A>.y), etiquette="{{if:o==0|haut-gauche|bas-gauche}}")\n'
    'segment(<A>, <B>)\n'
    'segment(<A>, <C>)\n'
    'segment(<B>, <C>)\n'
    'segment(<M>, <N>)\n'
    '```')

P11_V1 = variation(
    T('Les points $<A>$, $<M>$, $<B>$ sont alignés, ainsi que $<A>$, $<N>$, $<C>$, et les droites '
      '$(<M><N>)$ et $(<B><C>)$ sont parallèles. On donne $<M><N> = {{rn;d}}~\\unit{cm}$, '
      '$<B><C> = {{rb;d}}~\\unit{cm}$ et $<M><B> = {{mb}}~\\unit{cm}$. Calcule $<A><M>$.\n\n')
    + _FIG_EMBOITES + T('\n\n$<A><M> = ?~\\unit{cm}$'),
    [var('s', '0..2'), var('o', '0..1'), var('xa', '2..6'), var('mb', '1..6'), var('n', '3..6'),
     var('rn', 'eval:(xa)*(n)/2'), var('rb', 'eval:((xa)+(mb))*(n)/2')],
    [case('{{xa}}', [
        erreur('{{eval:(mb)*(xa)/((xa)+(mb))}}', MSG_P11_SOMMET,
               'MB pris pour la longueur depuis le sommet'),
        erreur('{{eval:(mb)*((xa)+(mb))/(xa)}}', MSG_P11_RENVERSE,
               'Rapport renversé'),
        erreur('{{eval:(xa)+(mb)}}', MSG_P11_ENTIERE, 'Longueur entière depuis le sommet'),
    ])],
    [T('Les points $<A>$, $<M>$, $<B>$ sont alignés, ainsi que $<A>$, $<N>$, $<C>$, et les droites '
       '$(<M><N>)$ et $(<B><C>)$ sont parallèles. D\'après le **théorème de Thalès** : '
       '$$\\dfrac{<A><M>}{<A><B>} = \\dfrac{<A><N>}{<A><C>} = \\dfrac{<M><N>}{<B><C>}$$'),
     T('On pose $x = <A><M>$. Alors $<A><B> = <A><M> + <M><B> = x + {{mb}}$. On garde les deux rapports '
       'utiles : $$\\dfrac{x}{x + {{mb}}} = \\dfrac{ {{rn;d}} }{ {{rb;d}} }$$'),
     'Produit en croix : ${{rb;d}} \\times x = {{rn;d}} \\times (x + {{mb}})$, donc '
     '$({{rb;d}} - {{rn;d}})\\,x = {{rn;d}} \\times {{mb}}$.',
     '$${{eval:(rb)-(rn);d}}\\,x = {{eval:(rn)*(mb);d}} \\quad\\text{donc}\\quad x = '
     '\\dfrac{ {{eval:(rn)*(mb);d}} }{ {{eval:(rb)-(rn);d}} } = ' + couleur('{{xa}}~\\unit{cm}')
     + '$$'],
    'Appelle $x$ la longueur cherchée : la longueur entière depuis le sommet vaut alors $x$ plus la '
    'longueur donnée entre les parallèles. Écris l\'égalité des rapports avec $x$.',
    ['xa != mb'],
)

SPECS_P11_V1 = [
    spec('AM = 3, MB = 2, facteur 2 (MN = 6, BC = 10) : AM = 3', 0,
         {'s': 0, 'o': 0, 'xa': 3, 'mb': 2, 'n': 4}, 'correct', ['3']),
    spec('AM = 4, MB = 3, facteur 1,5 (MN = 6, BC = 10,5) : AM = 4', 0,
         {'s': 0, 'o': 0, 'xa': 4, 'mb': 3, 'n': 3}, 'correct', ['4']),
    spec('AM = 2, MB = 5, facteur 2,5 (MN = 5, BC = 17,5) : AM = 2', 0,
         {'s': 0, 'o': 0, 'xa': 2, 'mb': 5, 'n': 5}, 'correct', ['2']),
    spec('AM = 6, MB = 1, facteur 3 (MN = 18, BC = 21) : AM = 6', 0,
         {'s': 1, 'o': 1, 'xa': 6, 'mb': 1, 'n': 6}, 'correct', ['6']),
    spec('Erreur : MB pris pour AB, 1,2', 0, {'s': 0, 'o': 0, 'xa': 3, 'mb': 2, 'n': 4},
         'incorrect', ['1{,}2'], MSG_P11_SOMMET),
    spec('Erreur : MB pris pour AB, 1,71', 0, {'s': 0, 'o': 0, 'xa': 4, 'mb': 3, 'n': 3},
         'incorrect', ['\\dfrac{12}{7}'], MSG_P11_SOMMET),
    spec('Erreur : rapport renversé, 3,33', 0, {'s': 0, 'o': 0, 'xa': 3, 'mb': 2, 'n': 4},
         'incorrect', ['\\dfrac{10}{3}'], MSG_P11_RENVERSE),
    spec('Erreur : rapport renversé, 5,25', 0, {'s': 0, 'o': 0, 'xa': 4, 'mb': 3, 'n': 3},
         'incorrect', ['5{,}25'], MSG_P11_RENVERSE),
    spec('Erreur : longueur entière depuis le sommet, 5', 0, {'s': 0, 'o': 0, 'xa': 3, 'mb': 2, 'n': 4},
         'incorrect', ['5'], MSG_P11_ENTIERE),
    spec('Erreur : longueur entière depuis le sommet, 7', 0, {'s': 0, 'o': 0, 'xa': 4, 'mb': 3, 'n': 3},
         'incorrect', ['7'], MSG_P11_ENTIERE),
]

# --- (v9) papillon, diagonale entière et une moitié données ----------------------------------

MSG_P11_DIAGONALE = ('Tu as pris la diagonale entière pour la moitié : retire d\'abord la partie '
                     'connue pour trouver la demi-diagonale manquante.')
MSG_P11_RENVERSE_2 = ('Tu as renversé le rapport de Thalès : relis quelle longueur va avec quelle '
                      'autre.')
MSG_P11_DIFFERENCE = ('Dans une configuration de Thalès, les longueurs sont proportionnelles : on '
                      'les multiplie par un même rapport, on n\'ajoute pas la même différence.')

_FIG_PAPILLON = T(
    '```figure\n'
    'fenetre: 0 ; 10 ; 0 ; 6.6\n'
    'description: Papillon : droites (<B><M>) et (<C><N>) sécantes en <A>, segments [<B><C>] et '
    '[<M><N>] parallèles.\n'
    '---\n'
    '<A> = point(5, 3.3, etiquette="haut")\n'
    '<B> = point(9.2, {{if:o==0|1.2|5.4}}, etiquette="{{if:o==0|bas|haut}}")\n'
    '<C> = point(8.4, {{if:o==0|5.8|0.8}}, etiquette="{{if:o==0|haut|bas}}")\n'
    '<M> = point(<A>.x - ({{am}}/{{ab}})*(<B>.x - <A>.x), <A>.y - ({{am}}/{{ab}})*(<B>.y - <A>.y), '
    'etiquette="{{if:o==0|haut|bas}}")\n'
    '<N> = point(<A>.x - ({{am}}/{{ab}})*(<C>.x - <A>.x), <A>.y - ({{am}}/{{ab}})*(<C>.y - <A>.y), '
    'etiquette="{{if:o==0|bas|haut}}")\n'
    'segment(<B>, <M>)\n'
    'segment(<C>, <N>)\n'
    'segment(<B>, <C>)\n'
    'segment(<M>, <N>)\n'
    '```')

P11_V2 = variation(
    T('Les droites $(<B><M>)$ et $(<C><N>)$ sont sécantes en $<A>$, et les droites $(<M><N>)$ et '
      '$(<B><C>)$ sont parallèles. On donne $<B><M> = {{bm}}~\\unit{cm}$, $<A><M> = {{am}}~\\unit{cm}$ '
      'et $<B><C> = {{bc;d}}~\\unit{cm}$. Calcule $<M><N>$.\n\n')
    + _FIG_PAPILLON + T('\n\n$<M><N> = ?~\\unit{cm}$'),
    [var('s', '0..2'), var('o', '0..1'), var('ab', '2..8'), var('am', '2..8'), var('n', '3..6'),
     var('bm', 'eval:(ab)+(am)'), var('bc', 'eval:(ab)*(n)/2'), var('mn', 'eval:(am)*(n)/2')],
    [case('{{eval:(am)*(n)/2}}', [
        erreur('{{eval:(bc)*(am)/(bm)}}', MSG_P11_DIAGONALE,
               'Diagonale entière prise pour la moitié'),
        erreur('{{eval:(bc)*(ab)/(am)}}', MSG_P11_RENVERSE_2, 'Rapport renversé'),
        erreur('{{eval:(bc)-(ab)+(am)}}', MSG_P11_DIFFERENCE,
               'Même différence ajoutée'),
    ], {'acceptDecimal': True})],
    [T('Les points $<B>$, $<A>$, $<M>$ sont alignés, ainsi que $<C>$, $<A>$, $<N>$, et les droites '
       '$(<M><N>)$ et $(<B><C>)$ sont parallèles.'),
     T('$[<B><M>]$ est entière et $<A>$ est un point de $[<B><M>]$ : $<A><B> = <B><M> - <A><M> = {{bm}} - {{am}} '
       '= {{ab}}~\\unit{cm}$.'),
     T('D\'après le **théorème de Thalès** : $$\\dfrac{<A><M>}{<A><B>} = \\dfrac{<A><N>}{<A><C>} = '
       '\\dfrac{<M><N>}{<B><C>} \\quad\\text{donc}\\quad \\dfrac{ {{am}} }{ {{ab}} } = '
       '\\dfrac{<M><N>}{ {{bc;d}} }$$'),
     T('$$<M><N> = \\dfrac{ {{bc;d}} \\times {{am}} }{ {{ab}} } = ') + couleur('{{mn;d}}~\\unit{cm}')
     + '$$'],
    'La diagonale entière contient la demi-diagonale connue : déduis-en la demi-diagonale manquante, '
    'puis écris l\'égalité des rapports de Thalès.',
    ['am < ab'],
)

SPECS_P11_V2 = [
    spec('BM = 7, AM = 3, BC = 6 (AB = 4, facteur 1,5) : MN = 4,5', 1,
         {'s': 0, 'o': 0, 'ab': 4, 'am': 3, 'n': 3}, 'correct', ['4{,}5']),
    spec('BM = 9, AM = 4, BC = 10 (AB = 5, facteur 2) : MN = 8', 1,
         {'s': 0, 'o': 0, 'ab': 5, 'am': 4, 'n': 4}, 'correct', ['8']),
    spec('BM = 8, AM = 2, BC = 15 (AB = 6, facteur 2,5) : MN = 5', 1,
         {'s': 1, 'o': 1, 'ab': 6, 'am': 2, 'n': 5}, 'correct', ['5']),
    spec('Fraction juste : MN = 9/2', 1,
         {'s': 0, 'o': 0, 'ab': 4, 'am': 3, 'n': 3}, 'correct', ['\\dfrac{9}{2}']),
    spec('Erreur : diagonale entière prise pour la moitié, 2,57', 1,
         {'s': 0, 'o': 0, 'ab': 4, 'am': 3, 'n': 3}, 'incorrect', ['\\dfrac{18}{7}'], MSG_P11_DIAGONALE),
    spec('Erreur : diagonale entière prise pour la moitié, 4,44', 1,
         {'s': 0, 'o': 0, 'ab': 5, 'am': 4, 'n': 4}, 'incorrect', ['\\dfrac{40}{9}'], MSG_P11_DIAGONALE),
    spec('Erreur : rapport renversé, 8', 1,
         {'s': 0, 'o': 0, 'ab': 4, 'am': 3, 'n': 3}, 'incorrect', ['8'], MSG_P11_RENVERSE_2),
    spec('Erreur : rapport renversé, 12,5', 1,
         {'s': 0, 'o': 0, 'ab': 5, 'am': 4, 'n': 4}, 'incorrect', ['12{,}5'], MSG_P11_RENVERSE_2),
    spec('Erreur : même différence ajoutée, 5', 1,
         {'s': 0, 'o': 0, 'ab': 4, 'am': 3, 'n': 3}, 'incorrect', ['5'], MSG_P11_DIFFERENCE),
    spec('Erreur : même différence ajoutée, 9', 1,
         {'s': 0, 'o': 0, 'ab': 5, 'am': 4, 'n': 4}, 'incorrect', ['9'], MSG_P11_DIFFERENCE),
]

ajouter('f55d07b0', [P11_V1, P11_V2], SPECS_P11_V1 + SPECS_P11_V2)

# =============================================================================================
# dbd5debf — 3-023, P12
# =============================================================================================

# Triplets primitifs : (côté, côté, hypoténuse) ; k de 1 à 3, hypoténuse ≤ 30.
TRIPLETS = ([3, 5, 8, 7, 20], [4, 12, 15, 24, 21], [5, 13, 17, 25, 29])

MSG_P12_RENVERSE = ('Tu as renversé le quotient : {{if:f==2|le côté adjacent|l\'hypoténuse}} va au '
                    'dénominateur.')
MSG_P12_AUTRE_COTE = ('{{if:f==2|La tangente ne fait pas intervenir l\'hypoténuse : c\'est le côté '
                      'opposé sur le côté adjacent.|Tu as pris l\'autre côté de l\'angle droit : le '
                      'côté adjacent touche l\'angle, le côté opposé est en face.}}')
MSG_P12_DIVISEUR = ('{{if:f==2|La tangente ne fait pas intervenir l\'hypoténuse : c\'est le côté '
                    'opposé sur le côté adjacent.|Tu as divisé par l\'autre côté de l\'angle droit : '
                    '{{if:f==0|le cosinus|le sinus}} se calcule avec l\'hypoténuse.}}')

FONCTION = '{{if:f==0|\\cos|}}{{if:f==1|\\sin|}}{{if:f==2|\\tan|}}'


def variables_trigo(avec_figure):
    """Variables communes de P12 : triplet t × k, côtés AB, AC, BC, angle en B (g = 0) ou en C (g = 1),
    fonction f (cos, sin, tan) ; pn / pd : la fraction réduite ; n1 / d1 … n3 / d3 : les erreurs."""
    base = [var('s', '0..2')]
    if avec_figure:
        base.append(var('o', '0..1'))
    base += [var('t', '0..4'), var('k', '1..3'), var('r', '0..1'), var('g', '0..1'), var('f', '0..2'),
             var('p0', choisir('t', TRIPLETS[0])), var('q0', choisir('t', TRIPLETS[1])),
             var('h0', choisir('t', TRIPLETS[2])),
             var('ab0', 'eval:(1-(r))*(p0)+(r)*(q0)'), var('ac0', 'eval:(r)*(p0)+(1-(r))*(q0)'),
             var('adj0', 'eval:(1-(g))*(ab0)+(g)*(ac0)'), var('opp0', 'eval:(g)*(ab0)+(1-(g))*(ac0)'),
             var('ab', 'eval:(k)*(ab0)'), var('ac', 'eval:(k)*(ac0)'), var('bc', 'eval:(k)*(h0)'),
             var('adj', 'eval:(k)*(adj0)'), var('opp', 'eval:(k)*(opp0)'),
             var('nn', 'eval:(1-min(f,1))*(adj)+min(f,1)*(opp)'),
             var('dn', 'eval:floor(f/2)*(adj)+(1-floor(f/2))*(bc)'),
             var('pn', 'eval:(1-min(f,1))*(adj0)+min(f,1)*(opp0)'),
             var('pd', 'eval:floor(f/2)*(adj0)+(1-floor(f/2))*(h0)'),
             var('n1', choisir('f', ['h0', 'h0', 'adj0'])), var('d1', choisir('f', ['adj0', 'opp0', 'opp0'])),
             var('n2', choisir('f', ['opp0', 'adj0', 'opp0'])), var('d2', 'eval:h0'),
             var('n3', choisir('f', ['adj0', 'opp0', 'adj0'])), var('d3', choisir('f', ['opp0', 'adj0', 'h0']))]
    return base


def fraction(n, d):
    return '\\dfrac{ {{%s}} }{ {{%s}} }' % (n, d)


BLANK_TRIGO = case(fraction('pn', 'pd'), [
    erreur(fraction('n1', 'd1'), MSG_P12_RENVERSE, 'Quotient renversé'),
    erreur(fraction('n2', 'd2'), MSG_P12_AUTRE_COTE, 'Mauvais côté'),
    erreur(fraction('n3', 'd3'), MSG_P12_DIVISEUR, 'Mauvais diviseur'),
], {'requiredForm': {'pattern': '{{pn}}/{{pd}}'}})

ANGLE = '{{if:g==0|<A><B><C>|<A><C><B>}}'
FORMULE = ('{{if:f==0|\\cos = \\dfrac{\\text{côté adjacent}}{\\text{hypoténuse}}|}}'
           '{{if:f==1|\\sin = \\dfrac{\\text{côté opposé}}{\\text{hypoténuse}}|}}'
           '{{if:f==2|\\tan = \\dfrac{\\text{côté opposé}}{\\text{côté adjacent}}|}}')


def etapes_trigo():
    return [
        T('Le triangle $<A><B><C>$ est rectangle en $<A>$ : l\'**hypoténuse** est $<B><C> = {{bc}}~\\unit{cm}$. '
          'Pour l\'angle $\\widehat{' + ANGLE + '}$, le **côté adjacent** (qui touche l\'angle) est '
          '$<A>{{if:g==0|<B>|<C>}} = {{adj}}~\\unit{cm}$ et le **côté opposé** (en face de l\'angle) est '
          '$<A>{{if:g==0|<C>|<B>}} = {{opp}}~\\unit{cm}$.'),
        '$$' + FORMULE + '$$',
        T('{{if:k>1|On simplifie la fraction par ${{k}}$ : |}}$$' + FONCTION + '\\widehat{' + ANGLE + '} = '
          '{{if:k==1|' + couleur('\\dfrac{ {{nn}} }{ {{dn}} }') + '|}}'
          '{{if:k>1|\\dfrac{ {{nn}} }{ {{dn}} } = ' + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '|}}$$'),
    ]


_MXT = 'max(ab, ac)'
P12_FIGURE = T(
    '```figure\n'
    'fenetre: 0 ; 10 ; 0 ; {{eval:round(10*(2.2 + 7*ac/' + _MXT + '))/10;d}}\n'
    'description: Triangle <A><B><C> rectangle en <A>, angle en {{if:g==0|<B>|<C>}} marqué.\n'
    '---\n'
    '<A> = point({{if:o==0|1|9}}, 1, etiquette="{{if:o==0|bas-gauche|bas-droite}}")\n'
    '<B> = point({{if:o==0|{{eval:round(100*(1 + 7*ab/' + _MXT + '))/100;d}}|'
    '10 - ({{eval:round(100*(1 + 7*ab/' + _MXT + '))/100;d}})}}, 1, '
    'etiquette="{{if:o==0|bas-droite|bas-gauche}}")\n'
    '<C> = point({{if:o==0|1|9}}, {{eval:round(100*(1 + 7*ac/' + _MXT + '))/100;d}}, '
    'etiquette="{{if:o==0|haut-gauche|haut-droite}}")\n'
    'segment(<A>, <B>)\n'
    'segment(<B>, <C>)\n'
    'segment(<C>, <A>)\n'
    'angle(<B>, <A>, <C>, marque="carre")\n'
    '{{if:g==0|angle(<C>, <B>, <A>)|angle(<A>, <C>, <B>)}}\n'
    '```')

P12_HINT = ('Repère l\'hypoténuse (en face de l\'angle droit), puis le côté adjacent à l\'angle '
            '(il le touche) et le côté opposé (en face de lui). Choisis ensuite les deux côtés '
            'que la formule demande.')

P12_V1 = variation(
    T('Le triangle $<A><B><C>$ est rectangle en $<A>$, avec $<A><B> = {{ab}}~\\unit{cm}$, '
      '$<A><C> = {{ac}}~\\unit{cm}$ et $<B><C> = {{bc}}~\\unit{cm}$. Écris $' + FONCTION
      + '\\widehat{' + ANGLE + '}$ sous la forme d\'une fraction irréductible.\n\n')
    + P12_FIGURE + T('\n\n$' + FONCTION + '\\widehat{' + ANGLE + '} = ?$'),
    variables_trigo(True), [BLANK_TRIGO], etapes_trigo(), P12_HINT, ['(k)*(h0) <= 30'],
)

P12_V2 = variation(
    T('Dans le triangle $<A><B><C>$ rectangle en $<A>$, on a $<A><B> = {{ab}}~\\unit{cm}$, '
      '$<A><C> = {{ac}}~\\unit{cm}$ et $<B><C> = {{bc}}~\\unit{cm}$. Écris $' + FONCTION
      + '\\widehat{' + ANGLE + '}$ sous la forme d\'une fraction irréductible.\n\n$'
      + FONCTION + '\\widehat{' + ANGLE + '} = ?$'),
    variables_trigo(False), [BLANK_TRIGO], etapes_trigo(), P12_HINT, ['(k)*(h0) <= 30'],
)


def _s12(vi, t, k, r, g, f, o=None):
    d = {'s': 0, 't': t, 'k': k, 'r': r, 'g': g, 'f': f}
    if o is not None:
        d['o'] = o
    return d


# triplet 0 = 3-4-5 ; r = 0 : AB = 3, AC = 4 ; g = 0 : angle en B (adjacent AB, opposé AC)
SPECS_P12 = []
for vi in (0, 1):
    o = 0 if vi == 0 else None
    nom = 'v7' if vi == 0 else 'v8'
    SPECS_P12 += [
        spec(f'{nom} cos B = 3/5 (AB = 3, AC = 4, BC = 5)', vi, _s12(vi, 0, 1, 0, 0, 0, o), 'correct',
             ['\\dfrac{3}{5}']),
        spec(f'{nom} cos B = 3/5, écrit en ligne', vi, _s12(vi, 0, 1, 0, 0, 0, o), 'correct', ['3/5']),
        spec(f'{nom} sin B = 4/5', vi, _s12(vi, 0, 1, 0, 0, 1, o), 'correct', ['\\dfrac{4}{5}']),
        spec(f'{nom} tan B = 4/3', vi, _s12(vi, 0, 1, 0, 0, 2, o), 'correct', ['\\dfrac{4}{3}']),
        spec(f'{nom} cos C = 4/5 (angle en C)', vi, _s12(vi, 0, 1, 0, 1, 0, o), 'correct',
             ['\\dfrac{4}{5}']),
        spec(f'{nom} tan C = 3/4 (angle en C)', vi, _s12(vi, 0, 1, 0, 1, 2, o), 'correct',
             ['\\dfrac{3}{4}']),
        spec(f'{nom} sin B = 12/13 (5-12-13 × 2 : AB = 10, AC = 24, BC = 26)', vi, _s12(vi, 1, 2, 0, 0, 1, o), 'correct',
             ['\\dfrac{12}{13}']),
        spec(f'{nom} cos B = 15/17 (8-15-17, AB = 15)', vi, _s12(vi, 2, 1, 1, 0, 0, o), 'correct',
             ['\\dfrac{15}{17}']),
        spec(f'{nom} fraction non réduite : 6/10 refusée', vi, _s12(vi, 0, 2, 0, 0, 0, o), 'bad_form',
             ['\\dfrac{6}{10}'], None, ['form']),
        spec(f'{nom} 6/8 refusée pour tan B = 4/3 ? non : 8/6 refusée', vi, _s12(vi, 0, 2, 0, 0, 2, o),
             'bad_form', ['\\dfrac{8}{6}'], None, ['form']),
        spec(f'{nom} valeur décimale 0,6 refusée', vi, _s12(vi, 0, 1, 0, 0, 0, o), 'bad_form',
             ['0{,}6'], None, ['form']),
        spec(f'{nom} erreur : cos B renversé, 5/3', vi, _s12(vi, 0, 1, 0, 0, 0, o), 'incorrect',
             ['\\dfrac{5}{3}'], 'Tu as renversé le quotient : l\'hypoténuse va au dénominateur.'),
        spec(f'{nom} erreur : cos B avec le côté opposé, 4/5', vi, _s12(vi, 0, 1, 0, 0, 0, o),
             'incorrect', ['\\dfrac{4}{5}'],
             'Tu as pris l\'autre côté de l\'angle droit : le côté adjacent touche l\'angle, le côté '
             'opposé est en face.'),
        spec(f'{nom} erreur : cos B divisé par le côté opposé, 3/4', vi, _s12(vi, 0, 1, 0, 0, 0, o),
             'incorrect', ['\\dfrac{3}{4}'],
             'Tu as divisé par l\'autre côté de l\'angle droit : le cosinus se calcule avec '
             'l\'hypoténuse.'),
        spec(f'{nom} erreur : sin B renversé, 5/4', vi, _s12(vi, 0, 1, 0, 0, 1, o), 'incorrect',
             ['\\dfrac{5}{4}'], 'Tu as renversé le quotient : l\'hypoténuse va au dénominateur.'),
        spec(f'{nom} erreur : sin B avec le côté adjacent, 3/5', vi, _s12(vi, 0, 1, 0, 0, 1, o),
             'incorrect', ['\\dfrac{3}{5}'],
             'Tu as pris l\'autre côté de l\'angle droit : le côté adjacent touche l\'angle, le côté '
             'opposé est en face.'),
        spec(f'{nom} erreur : sin B divisé par le côté adjacent, 4/3', vi, _s12(vi, 0, 1, 0, 0, 1, o),
             'incorrect', ['\\dfrac{4}{3}'],
             'Tu as divisé par l\'autre côté de l\'angle droit : le sinus se calcule avec '
             'l\'hypoténuse.'),
        spec(f'{nom} erreur : tan B renversé, 3/4', vi, _s12(vi, 0, 1, 0, 0, 2, o), 'incorrect',
             ['\\dfrac{3}{4}'], 'Tu as renversé le quotient : le côté adjacent va au dénominateur.'),
        spec(f'{nom} erreur : tan B avec l\'hypoténuse, 4/5', vi, _s12(vi, 0, 1, 0, 0, 2, o),
             'incorrect', ['\\dfrac{4}{5}'],
             'La tangente ne fait pas intervenir l\'hypoténuse : c\'est le côté opposé sur le côté '
             'adjacent.'),
    ]

ajouter('dbd5debf', [P12_V1, P12_V2], SPECS_P12)


def mettre_en_forme():
    subprocess.run(['pnpm', 'exec', 'prettier', '--write', '--log-level', 'warn', *ECRITS], check=True)


mettre_en_forme()
