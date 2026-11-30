"""Ajoute les variations validées à 7 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-calcul-publies/ (chantier automatismes-lycee-calcul, fiches P8 à P14).

Fiches : table « Variations de modèles publiés » de docs/wip/automatismes-lycee-calcul-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. Les autres modèles du dossier sont dans un autre script : celui-ci ne réécrit que
ses 7 fichiers. Le script repart du contenu de prod (variations et specs d'origine, comptées dans
ORIGINE) : le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Pas de variable `e` (Euler) ni `i`. Lettres tirées : valeurs `x|m|t`, `y|n|k`, jamais `a` ni `b` quand
  la variation passe par un `{{eval}}` et que le modèle a des variables `a`, `b` partagées (P10).
- P8 : l'écriture scientifique est exigée par la contrainte `form` (réponse attendue de la forme
  `m\\times10^{n}`, comme la variation 4 du modèle) : 15 × 10² ou 1 500 sont `bad_form`, pas des erreurs.
  ÉCART : les feuilles vont de 5 × 10² à 9 × 10³ et non jusqu'à 2 × 10⁴, car N = 2 × 10⁴ donne une
  hauteur de 1,6 à 2,4 m, soit un exposant 0 (« 1,6 × 10⁰ » : l'élève écrirait 1,6, refusé par la forme).
- P9 v1 (0/a, 0 × x) : la case n'a PAS de bouton « impossible » (`impossibleLabel` s'affiche sur tous les
  tirages et offrirait la réponse fausse en un clic). L'erreur « impossible » (0/a lu comme a/0) n'est donc
  pas prévisible en `expectedErrors` : une spec `incorrect` seule (texte « impossible » tapé).
  Deux erreurs prévues (pas trois) sur chaque case : on n'invente pas de valeur pour atteindre trois.
- P11 : jugée par équivalence (`requiredForm: {pattern: 'u'}`, comme les variations 5 à 8) ; aucune des
  trois formules n'est déjà dans le modèle. La première porte un décimal : `acceptDecimal` sur la case.
- P12 : tirages « simples » : θ multiple de 5 (1,8 × 5 = 9), P tiré dans une liste qui donne R entier ou à
  une décimale, puissances multiples de 500 W et prix 0,10 / 0,20 / 0,30 € (coût à deux décimales).
- P13 : ensemble de solutions (`answerKind: intervalles` du modèle) : nature sans erreurs prévues,
  erreurs typiques en specs `incorrect`. Racine −b/a jamais entière (fraction irréductible).
- P14 : case choix `plusieurs: oui` sans erreurs prévues ; deux bonnes (même racine, même signe de
  coefficient, coefficients différents), un leurre de racine juste mais coefficient de mauvais signe,
  un leurre de racine opposée (r ≠ 0 donc toujours faux) : faux sur TOUS les tirages.

Usage : python3 docs/wip/questions/automatismes-lycee-calcul-publies-b.py scripts/questions/automatismes-lycee-calcul-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'

# id court → (variations, specs) d'origine en prod (export commité)
ORIGINE = {'0369c9ac': (5, 34), '36a37542': (4, 8), '34e569e7': (3, 9), 'ec690625': (9, 49),
           'c1c9cfc3': (6, 19), 'bb3b8e76': (6, 26), '0f673c27': (2, 8)}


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


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def si(condition, alors, sinon):
    return '{{if:' + condition + '|' + alors + '|' + sinon + '}}'


def couleur(contenu, c=P0):
    return c + '{' + contenu + '}'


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


X = var('x', 'x|x')

# =============================================================================================
# 0369c9ac — 2-270, puissances de 10. P8 : pile de N feuilles de e mm, hauteur en m, écriture
# scientifique. N = a × 10^m (m = 2 ou 3), e = b/100 mm (b de 8 à 12), a × b < 100.
# h = a × b × 10^(m − 5) m = (ab/10) × 10^(m − 4).
# =============================================================================================

P8_MM = ('Tu as laissé l\'épaisseur en millimètres : la hauteur est demandée en mètres, et '
         '$1 \\text{ mm} = 10^{-3} \\text{ m}$.')
P8_SOUSTRAIT = ('Tu as soustrait les exposants au lieu de les additionner : pour un produit de '
                'puissances de $10$, les exposants s\'ajoutent.')
P8_CENT = ('Un millimètre vaut un millième de mètre, pas un centième : '
           '$1 \\text{ mm} = 10^{-3} \\text{ m}$.')

P8_MANT = '{{eval:(a)*(b)/10;d}}'
P8_V0 = variation(
    'Une pile contient ${{a}}\\times10^{ {{m}} }$ feuilles de papier, chacune de '
    '${{eval:(b)/100;d}}$ mm d\'épaisseur.\n\nDonne la hauteur de la pile **en mètres**, en écriture '
    'scientifique.\n\n$$h=?$$',
    [var('m', '2..3'), var('a', '2..9'), var('b', '8..12')],
    [case(P8_MANT + '\\times10^{ {{eval:(m)-4}} }', [
        erreur(P8_MANT + '\\times10^{ {{eval:(m)-1}} }', P8_MM, 'Millimètres non convertis en mètres'),
        erreur(P8_MANT + '\\times10^{ {{eval:(m)+6}} }', P8_SOUSTRAIT, 'Exposants soustraits'),
        erreur(P8_MANT + '\\times10^{ {{eval:(m)-3}} }', P8_CENT, 'Conversion par 100 au lieu de 1000'),
    ])],
    [
        '**Conversion.** $1 \\text{ mm} = 10^{-3} \\text{ m}$, donc ${{eval:(b)/100;d}}$ mm '
        '$={{b}}\\times10^{-2}\\times10^{-3}={{b}}\\times10^{-5}$ m.',
        'On multiplie le nombre de feuilles par l\'épaisseur d\'une feuille, en regroupant les nombres '
        'et les puissances de $10$ : $h=({{a}}\\times10^{ {{m}} })\\times({{b}}\\times10^{-5})=('
        '{{a}}\\times{{b}})\\times10^{ {{m}}-5}={{eval:(a)*(b)}}\\times10^{ {{eval:(m)-5}} }$.',
        '${{eval:(a)*(b)}}$ n\'est pas entre $1$ et $10$ : ${{eval:(a)*(b)}}=' + P8_MANT +
        '\\times10^{1}$, donc $h=' + P8_MANT + '\\times10^{ {{eval:(m)-5}}+1}$.',
        '$$h=' + couleur(P8_MANT + '\\times10^{ {{eval:(m)-4}} }') + '\\text{ m}$$',
    ],
    'Convertis d\'abord l\'épaisseur d\'une feuille en mètres, puis multiplie par le nombre de feuilles '
    'en regroupant les nombres d\'un côté et les puissances de $10$ de l\'autre.',
    ['m != 2 or a >= 5', 'a*b < 100'],
)

V8 = {'a': 5, 'b': 10, 'm': 3}  # 5 000 feuilles de 0,1 mm : 500 mm = 0,5 m = 5 × 10⁻¹
V8B = {'a': 6, 'b': 9, 'm': 2}  # 600 feuilles de 0,09 mm : 54 mm = 5,4 × 10⁻² m
V8C = {'a': 3, 'b': 12, 'm': 3}  # 3 000 feuilles de 0,12 mm : 360 mm = 3,6 × 10⁻¹ m
SPECS_0369 = [
    spec('P8 : 5 000 feuilles de 0,1 mm = 5 × 10⁻¹ m', 0, V8, 'correct', ['5\\times10^{-1}']),
    spec('P8 : 600 feuilles de 0,09 mm = 5,4 × 10⁻² m', 0, V8B, 'correct', ['5,4\\times10^{-2}']),
    spec('P8 : 3 000 feuilles de 0,12 mm = 3,6 × 10⁻¹ m', 0, V8C, 'correct', ['3,6\\times10^{-1}']),
    spec('P8 : forme, 54 × 10⁻³ (pas scientifique)', 0, V8B, 'bad_form', ['54\\times10^{-3}']),
    spec('P8 : forme, 0,054 (écriture décimale)', 0, V8B, 'bad_form', ['0,054']),
    spec('P8 : millimètres non convertis', 0, V8B, 'incorrect', ['5,4\\times10^{1}'], P8_MM),
    spec('P8 : exposants soustraits', 0, V8B, 'incorrect', ['5,4\\times10^{8}'], P8_SOUSTRAIT),
    spec('P8 : conversion par 100', 0, V8B, 'incorrect', ['5,4\\times10^{-1}'], P8_CENT),
    spec('P8 : exposants soustraits, mantisse entière', 0, V8, 'incorrect', ['5\\times10^{9}'],
         P8_SOUSTRAIT),
]

# =============================================================================================
# 36a37542 — 2-489, calcul littéral multiplicatif. P9 : (1) 0/a et 0 × x ; (2) ab/c = a × ?/c ;
# (3) (a/b)/c ; (4) l'inverse du double de n, le double de l'inverse de n.
# =============================================================================================

P9_ZERO_NUM = 'Zéro partagé en parts égales reste $0$ : $\\dfrac{0}{a}=0$ dès que $a$ n\'est pas nul.'
P9_ZERO_UN = ('Une fraction ne vaut $1$ que si son numérateur est égal à son dénominateur : '
              'ici le numérateur est $0$.')
P9_ZERO_PROD = 'Multiplier par $0$ donne toujours $0$, quel que soit l\'autre facteur.'

P9_V0 = variation(
    'Complète. On suppose ${{p}}\\neq0$.\n\n$$\\dfrac{0}{ {{p}} }=?$$\n\n$$0\\times {{q}}=?$$',
    [var('p', 'x|m|t'), var('q', 'y|n|k')],
    [case('0', [
        erreur('{{p}}', P9_ZERO_NUM, '0/a = a'),
        erreur('1', P9_ZERO_UN, '0/a = 1'),
    ]), case('0', [
        erreur('{{q}}', P9_ZERO_PROD, '0 × x = x'),
    ])],
    [
        '**Zéro.** $0$ divisé par un nombre non nul vaut $0$ ; $0$ multiplié par n\'importe quel nombre '
        'vaut $0$.',
        '$$\\dfrac{0}{ {{p}} }=' + couleur('0') + '\\qquad 0\\times {{q}}=' + couleur('0') + '$$',
    ],
    'Imagine $0$ partagé en ${{p}}$ parts égales : que reçoit chaque part ? Et que donne $0$ fois '
    'un nombre ?',
)

FAC = '{{if:t0==0|{{p}}|{{a}}}}'
P9_AB_COPIE = ('Tu as recopié tout le numérateur : le facteur $' + FAC + '$ est déjà écrit devant la fraction, '
               'il ne reste que l\'autre facteur.')
P9_AB_DOUBLE = ('Le dénominateur est déjà écrit sous la case : il ne faut pas diviser une seconde '
                'fois par lui.')
P9_AB_A = ('Le facteur $' + FAC + '$ est déjà écrit devant : ce qui manque est l\'autre facteur du '
           'numérateur.')

P9_V1 = variation(
    '{{if:t0==0|Complète : $\\dfrac{ {{p}}{{q}} }{ {{r}} }={{p}}\\times\\dfrac{?}{ {{r}} }$|'
    'Complète : $\\dfrac{ {{a}}\\times{{b}} }{ {{c}} }={{a}}\\times\\dfrac{?}{ {{c}} }$}}',
    [var('t0', '0..1'), var('p', 'x|m|t'), var('q', 'y|n|k'), var('r', 'z|u|w'),
     var('a', '2..9'), var('b', '2..9'), var('c', '2..9')],
    [case(si('t0==0', '{{q}}', '{{b}}'), [
        erreur(si('t0==0', '{{p}}{{q}}', '{{eval:(a)*(b)}}'), P9_AB_COPIE,
               'Numérateur recopié'),
        erreur(si('t0==0', '\\frac{ {{q}} }{ {{r}} }', '\\frac{ {{b}} }{ {{c}} }'), P9_AB_DOUBLE,
               'Division par le dénominateur en double'),
        erreur(si('t0==0', '{{p}}', '{{a}}'), P9_AB_A, 'Facteur déjà écrit'),
    ])],
    [
        '**Fraction et produit.** On peut sortir un facteur du numérateur : $\\dfrac{ab}{c}='
        'a\\times\\dfrac{b}{c}$.',
        '{{if:t0==0|$$\\dfrac{ {{p}}{{q}} }{ {{r}} }=' + couleur('{{p}}') + '\\times\\dfrac{' +
        couleur('{{q}}', P1) + '}{ {{r}} }$$|$$\\dfrac{ {{a}}\\times{{b}} }{ {{c}} }=' +
        couleur('{{a}}') + '\\times\\dfrac{' + couleur('{{b}}', P1) + '}{ {{c}} }$$}}',
    ],
    'Dans le numérateur, $' + FAC + '$ est déjà sorti de la fraction : quel est l\'autre facteur qui reste '
    'au-dessus de la barre ?',
    ['a != b', 'b != c', 'a != c'],
)

P9_QUOTIENT_C = ('Quand on divise une fraction par $c$, $c$ va au dénominateur : '
                 '$\\dfrac{a}{b}\\div c=\\dfrac{a}{b\\times c}$.')
P9_QUOTIENT_INV = ('Tu as inversé la fraction : $\\dfrac{a}{b}\\div c$ garde $a$ au numérateur et '
                   'multiplie le dénominateur par $c$.')
P9_QUOTIENT_SOMME = ('On ne divise pas par $c$ en l\'ajoutant au dénominateur : '
                     '$\\dfrac{a}{b}\\div c=\\dfrac{a}{b}\\times\\dfrac{1}{c}$.')

P9_V2 = variation(
    'Écris sous la forme d\'une fraction irréductible : '
    '$\\dfrac{\\dfrac{ {{a}} }{ {{b}} }}{ {{c}} }=?$',
    [var('a', '1..9'), var('b', '2..9'), var('c', '2..9')],
    [case('{{eval:(a)/((b)*(c))}}', [
        erreur('{{eval:(a)*(c)/(b)}}', P9_QUOTIENT_C, 'c au numérateur'),
        erreur('{{eval:(c)/((a)*(b))}}', P9_QUOTIENT_INV, 'Fraction inversée'),
        erreur('{{eval:(a)/((b)+(c))}}', P9_QUOTIENT_SOMME, 'c ajouté au dénominateur'),
    ])],
    [
        'Diviser par $c$, c\'est multiplier par son inverse : $\\dfrac{ \\dfrac{a}{b} }{c}='
        '\\dfrac{a}{b}\\times\\dfrac{1}{c}=\\dfrac{a}{b\\times c}$.',
        '$$\\dfrac{\\dfrac{ {{a}} }{ {{b}} }}{ {{c}} }=\\dfrac{ {{a}} }{ {{b}} }\\times\\dfrac{1}{ {{c}} }'
        '=\\dfrac{ {{a}} }{ {{eval:(b)*(c)}} }=' + couleur('{{eval:(a)/((b)*(c))}}') + '$$',
    ],
    'Diviser par ${{c}}$, c\'est multiplier par son inverse. Où se place ${{c}}$ dans la fraction '
    'obtenue ?',
    ['gcd(a,b) == 1', 'a != c', 'b*c != b+c'],
)

P9_INV_DOUBLE_OUBLIE = ('Tu as pris le double de l\'inverse : ici on double d\'abord le nombre, '
                        'puis on prend l\'inverse du résultat.')
P9_INV_MOITIE = ('Tu as pris la moitié du nombre : l\'inverse de $x$ est $\\dfrac{1}{x}$, pas '
                 '$\\dfrac{x}{2}$.')
P9_INV_DOUBLE_SEUL = ('Tu as oublié de prendre l\'inverse : l\'inverse d\'un nombre est un quotient '
                      '$\\dfrac{1}{\\cdot}$.')
P9_DOUBLE_INV_ORDRE = ('Tu as pris l\'inverse du double : ici on prend d\'abord l\'inverse, puis on '
                       'double.')

P9_V3 = variation(
    'Écris sous la forme d\'une fraction irréductible '
    '{{if:t==0|l\'inverse du double de ${{n}}$|le double de l\'inverse de ${{n}}$}}.\n\n$?$',
    [var('t', '0..1'), var('n', '3|5|7|9|11')],
    [case(si('t==0', '\\frac{1}{ {{eval:2*n}} }', '\\frac{2}{ {{n}} }'), [
        erreur(si('t==0', '\\frac{2}{ {{n}} }', '\\frac{1}{ {{eval:2*n}} }'),
               si('t==0', P9_INV_DOUBLE_OUBLIE, P9_DOUBLE_INV_ORDRE), 'Ordre des deux opérations inversé'),
        erreur('\\frac{ {{n}} }{2}', si('t==0', P9_INV_MOITIE, P9_INV_MOITIE), 'Moitié au lieu de l\'inverse'),
        erreur(si('t==0', '\\frac{1}{ {{n}} }', '{{eval:2*n}}'),
               si('t==0', 'Tu as oublié de doubler : l\'inverse de ${{n}}$ est $\\dfrac{1}{ {{n}} }$, '
                  'mais il faut l\'inverse du double de ${{n}}$.', P9_INV_DOUBLE_SEUL),
               'Une des deux opérations oubliée'),
    ])],
    [
        '{{if:t==0|Le double de ${{n}}$ est ${{eval:2*n}}$ ; son inverse est $\\dfrac{1}{ {{eval:2*n}} }$.|'
        'L\'inverse de ${{n}}$ est $\\dfrac{1}{ {{n}} }$ ; son double est $2\\times\\dfrac{1}{ {{n}} }'
        '=\\dfrac{2}{ {{n}} }$.}}',
        '$$' + couleur('{{if:t==0|\\dfrac{1}{ {{eval:2*n}} }|\\dfrac{2}{ {{n}} }}}') + '$$',
    ],
    'Repère les deux opérations (doubler, prendre l\'inverse) et l\'ordre dans lequel on les '
    'effectue : l\'ordre du texte est celui du calcul.',
)

P9S = {'p': 'x|x', 'q': 'y|y'}


def v9b(t, **kw):
    d = {'t0': t}
    d.update(kw)
    return d


V9L = v9b(0, p='x|x', q='y|y', r='z|z')
V9N = v9b(1, a=3, b=5, c=7)
V9C = {'a': 3, 'b': 4, 'c': 5}
V9C2 = {'a': 4, 'b': 3, 'c': 6}  # 4/(3 × 6) = 2/9 : la fraction se simplifie
V9T0 = {'t': 0, 'n': 7}
V9T1 = {'t': 1, 'n': 7}
SPECS_36A = [
    spec('P9 : 0/a = 0 et 0 × x = 0', 0, P9S, 'correct', ['0', '0']),
    spec('P9 : 0/a = a', 0, P9S, 'incorrect', ['x', '0'], P9_ZERO_NUM),
    spec('P9 : 0/a = 1', 0, P9S, 'incorrect', ['1', '0'], P9_ZERO_UN),
    spec('P9 : 0 × x = x', 0, P9S, 'incorrect', ['0', 'y'], P9_ZERO_PROD),
    spec('P9 : « impossible » écrit pour 0/a (pas de bouton, pas d\'erreur prévue)', 0, P9S,
         'incorrect', ['impossible', '0']),
    spec('P9 : ab/c, lettres : ?=b', 1, V9L, 'correct', ['y']),
    spec('P9 : ab/c, lettres : numérateur recopié', 1, V9L, 'incorrect', ['xy'], P9_AB_COPIE.replace(FAC, 'x')),
    spec('P9 : ab/c, lettres : divisé deux fois', 1, V9L, 'incorrect', ['\\frac{y}{z}'],
         P9_AB_DOUBLE),
    spec('P9 : ab/c, lettres : facteur déjà écrit', 1, V9L, 'incorrect', ['x'], P9_AB_A.replace(FAC, 'x')),
    spec('P9 : 3 × 5 / 7 = 3 × 5/7 : ?=5', 1, V9N, 'correct', ['5']),
    spec('P9 : 3 × 5 / 7 : produit recopié', 1, V9N, 'incorrect', ['15'], P9_AB_COPIE.replace(FAC, '3')),
    spec('P9 : 3 × 5 / 7 : divisé deux fois', 1, V9N, 'incorrect', ['\\frac{5}{7}'], P9_AB_DOUBLE),
    spec('P9 : 3 × 5 / 7 : facteur déjà écrit', 1, V9N, 'incorrect', ['3'], P9_AB_A.replace(FAC, '3')),
    spec('P9 : (3/4)/5 = 3/20', 2, V9C, 'correct', ['\\frac{3}{20}']),
    spec('P9 : (4/3)/6 = 2/9 (simplifiée)', 2, V9C2, 'correct', ['\\frac{2}{9}']),
    spec('P9 : (4/3)/6 = 4/18 (non simplifiée)', 2, V9C2, 'unoptimal_form', ['\\frac{4}{18}'],
         violations=['reducedFractions']),
    spec('P9 : (3/4)/5 : c au numérateur', 2, V9C, 'incorrect', ['\\frac{15}{4}'], P9_QUOTIENT_C),
    spec('P9 : (3/4)/5 : fraction inversée', 2, V9C, 'incorrect', ['\\frac{5}{12}'],
         P9_QUOTIENT_INV),
    spec('P9 : (3/4)/5 : c ajouté au dénominateur', 2, V9C, 'incorrect', ['\\frac{3}{9}'],
         P9_QUOTIENT_SOMME),
    spec('P9 : l\'inverse du double de 7 = 1/14', 3, V9T0, 'correct', ['\\frac{1}{14}']),
    spec('P9 : l\'inverse du double de 7 = 2/7', 3, V9T0, 'incorrect', ['\\frac{2}{7}'],
         P9_INV_DOUBLE_OUBLIE),
    spec('P9 : l\'inverse du double de 7 = 7/2', 3, V9T0, 'incorrect', ['\\frac{7}{2}'], P9_INV_MOITIE),
    spec('P9 : l\'inverse du double de 7 = 1/7', 3, V9T0, 'incorrect', ['\\frac{1}{7}'],
         'Tu as oublié de doubler : l\'inverse de $7$ est $\\dfrac{1}{7}$, mais il faut l\'inverse du '
         'double de $7$.'),
    spec('P9 : le double de l\'inverse de 7 = 2/7', 3, V9T1, 'correct', ['\\frac{2}{7}']),
    spec('P9 : le double de l\'inverse de 7 = 1/14', 3, V9T1, 'incorrect', ['\\frac{1}{14}'],
         P9_DOUBLE_INV_ORDRE),
    spec('P9 : le double de l\'inverse de 7 = 7/2', 3, V9T1, 'incorrect', ['\\frac{7}{2}'], P9_INV_MOITIE),
    spec('P9 : le double de l\'inverse de 7 = 14', 3, V9T1, 'incorrect', ['14'], P9_INV_DOUBLE_SEUL),
]

# =============================================================================================
# 34e569e7 — 2-262, opposé d'une expression. P10 : (1) −(a − b) sans parenthèses, lettres tirées ;
# (2) −(pa ± qb), p et q de 2 à 9. Lettres x|m|t et y|n|k (pas `a` ni `b` : variables partagées).
# =============================================================================================

P10_PREMIER = ('Le signe $-$ devant les parenthèses change le signe de **chaque** terme, pas '
               'seulement du premier.')
P10_SECOND = ('Le signe $-$ devant les parenthèses change aussi le signe du **premier** terme, pas '
              'seulement du second.')
P10_INCHANGE = ('Tu as recopié l\'expression sans rien changer : le signe $-$ devant les '
                'parenthèses change le signe de chaque terme.')
P10_CORR = ('**Opposé d\'une expression.** On obtient l\'opposé d\'une expression en changeant le '
            'signe de chacun de ses termes : $-(a + b) = -a - b$ et $-(a - b) = -a + b$.')

P10_V0 = variation(
    'Écris sans parenthèses :\n\n$$-({{u}}-{{w}})=?$$',
    [var('u', 'x|m|t'), var('w', 'y|n|k')],
    [case('-{{u}}+{{w}}', [
        erreur('-{{u}}-{{w}}', P10_PREMIER, 'Signe changé sur le premier terme seulement'),
        erreur('{{u}}+{{w}}', P10_SECOND, 'Signe changé sur le second terme seulement'),
        erreur('{{u}}-{{w}}', P10_INCHANGE, 'Expression recopiée'),
    ])],
    [
        P10_CORR,
        'On change le signe de chaque terme : ${{u}}$ devient $-{{u}}$ et $-{{w}}$ devient $+{{w}}$.',
        '$$-({{u}}-{{w}})=' + couleur('-{{u}}+{{w}}') + '$$',
    ],
    'Il y a deux termes dans la parenthèse : ${{u}}$ et $-{{w}}$. Change le signe de chacun.',
)

P10_V1 = variation(
    'Écris sans parenthèses :\n\n$$-({{p}}{{u}}{{if:t0==0|+|-}}{{q}}{{w}})=?$$',
    [var('u', 'x|m|t'), var('w', 'y|n|k'), var('p', '2..9'), var('q', '2..9'), var('t0', '0..1'),
     var('s', 'eval:1-2*t0')],
    [case('{{eval:-(p)*u-(s)*(q)*w}}', [
        erreur('{{eval:-(p)*u+(s)*(q)*w}}', P10_PREMIER, 'Signe changé sur le premier terme seulement'),
        erreur('{{eval:(p)*u-(s)*(q)*w}}', P10_SECOND, 'Signe changé sur le second terme seulement'),
        erreur('{{eval:(p)*u+(s)*(q)*w}}', P10_INCHANGE, 'Expression recopiée'),
    ])],
    [
        P10_CORR,
        'On change le signe de chaque terme : $' + couleur('{{eval:(p)*u}}') + '$ devient $' +
        couleur('{{eval:-(p)*u}}', P1) + '$ et $' + couleur('{{eval:(s)*(q)*w;+}}') + '$ devient $' +
        couleur('{{eval:-(s)*(q)*w;+}}', P1) + '$.',
        '$$-({{p}}{{u}}{{if:t0==0|+|-}}{{q}}{{w}})=' + couleur('{{eval:-(p)*u-(s)*(q)*w}}') + '$$',
    ],
    'Il y a deux termes dans la parenthèse. Change le signe de chacun, sans oublier le signe '
    'du premier.',
)

V10 = {'u': 'x|x', 'w': 'y|y'}
V10B = {'u': 'x|x', 'w': 'y|y', 'p': 3, 'q': 5, 't0': 0, 's': 1}
V10C = {'u': 'm|m', 'w': 'n|n', 'p': 4, 'q': 7, 't0': 1, 's': -1}
SPECS_34E = [
    spec('P10 : −(x − y) = −x + y', 0, V10, 'correct', ['-x+y']),
    spec('P10 : −(x − y) = y − x (ordre libre)', 0, V10, 'correct', ['y-x']),
    spec('P10 : −(x − y), parenthèses gardées', 0, V10, 'bad_form', ['-(x-y)']),
    spec('P10 : −(x − y) = −x − y', 0, V10, 'incorrect', ['-x-y'], P10_PREMIER),
    spec('P10 : −(x − y) = x + y', 0, V10, 'incorrect', ['x+y'], P10_SECOND),
    spec('P10 : −(x − y) = x − y', 0, V10, 'incorrect', ['x-y'], P10_INCHANGE),
    spec('P10 : −(3x + 5y) = −3x − 5y', 1, V10B, 'correct', ['-3x-5y']),
    spec('P10 : −(3x + 5y) = −5y − 3x (ordre libre)', 1, V10B, 'correct', ['-5y-3x']),
    spec('P10 : −(4m − 7n) = −4m + 7n', 1, V10C, 'correct', ['-4m+7n']),
    spec('P10 : −(3x + 5y), parenthèses gardées', 1, V10B, 'bad_form', ['-(3x+5y)']),
    spec('P10 : −(3x + 5y) = −3x + 5y', 1, V10B, 'incorrect', ['-3x+5y'], P10_PREMIER),
    spec('P10 : −(3x + 5y) = 3x − 5y', 1, V10B, 'incorrect', ['3x-5y'], P10_SECOND),
    spec('P10 : −(3x + 5y) = 3x + 5y', 1, V10B, 'incorrect', ['3x+5y'], P10_INCHANGE),
    spec('P10 : −(4m − 7n) = −4m − 7n', 1, V10C, 'incorrect', ['-4m-7n'], P10_PREMIER),
]

# =============================================================================================
# ec690625 — 2-273, isoler une grandeur. P11 : (1) F = 1,8C + 32 → C ; (2) C = (1 + t)², t > 0 → t ;
# (3) v = √(aR) → R. Jugée par équivalence (requiredForm {pattern: 'u'}) comme les variations 5 à 8.
# =============================================================================================

FORME_U = {'requiredForm': {'pattern': 'u'}}

P11_F_DIV = ('Tu as multiplié par $1{,}8$ : pour isoler $C$ dans $F = 1{,}8 C + 32$, on divise par '
             '$1{,}8$ (après avoir retranché $32$).')
P11_F_PARENTHESE = ('Tu as divisé seulement $F$ par $1{,}8$ : le $32$ se retranche d\'abord, puis '
                    'tout ce qui reste est divisé par $1{,}8$.')
P11_F_SIGNE = 'Pour passer $32$ de l\'autre côté, on le retranche aux deux membres (on ne l\'ajoute pas).'

P11_V0 = variation(
    'La température $F$ en degrés Fahrenheit se déduit de la température $C$ en degrés Celsius par '
    'la formule $F=1{,}8C+32$. Exprime $C$ en fonction de $F$.\n\n$C=?$',
    [],
    [case('\\frac{F-32}{1{,}8}', [
        erreur('\\frac{F}{1{,}8}-32', P11_F_PARENTHESE, 'Seul F divisé par 1,8'),
        erreur('1{,}8(F-32)', P11_F_DIV, 'Multiplié par 1,8 au lieu de divisé'),
        erreur('\\frac{F+32}{1{,}8}', P11_F_SIGNE, 'Signe perdu en changeant de membre'),
    ], {'requiredForm': {'pattern': 'u'}, 'acceptDecimal': True})],
    [
        'On isole $C$ en défaisant les opérations dans l\'ordre inverse : on retranche $32$ aux deux '
        'membres, puis on divise par $1{,}8$.',
        '$F=1{,}8C+32\\iff F-32=1{,}8C\\iff ' + couleur('C=\\dfrac{F-32}{1{,}8}') + '$',
    ],
    'Défais les opérations dans l\'ordre inverse de celui où on les effectue pour calculer $F$ : '
    'qu\'est-ce qui est fait en dernier ?',
)

P11_T_RACINE = ('Tu as oublié de retrancher $1$ : $\\sqrt{C} = 1 + t$, donc $t = \\sqrt{C} - 1$.')
P11_T_CARRE = ('Pour défaire un carré, on prend une racine carrée : $C - 1$ n\'est pas égal à $t$.')
P11_T_SOUS = ('La racine carrée s\'applique à $C$ tout entier, avant de retrancher $1$ : '
              '$\\sqrt{C - 1}$ n\'est pas égal à $\\sqrt{C} - 1$.')

P11_V1 = variation(
    'On donne la formule $C=(1+t)^2$ avec $t>0$. Exprime $t$ en fonction de $C$.\n\n$t=?$',
    [],
    [case('\\sqrt{C}-1', [
        erreur('\\sqrt{C}', P11_T_RACINE, '1 non retranché'),
        erreur('C-1', P11_T_CARRE, 'Carré non défait'),
        erreur('\\sqrt{C-1}', P11_T_SOUS, 'Racine appliquée après avoir retranché 1'),
    ], FORME_U)],
    [
        'Comme $t>0$, $1+t>0$ : $1+t$ est la racine carrée **positive** de $C$.',
        '$C=(1+t)^2\\iff 1+t=\\sqrt{C}\\iff ' + couleur('t=\\sqrt{C}-1') + '$',
    ],
    'Défais les opérations dans l\'ordre inverse : le carré est la dernière opération faite sur '
    '$1+t$. Pense au signe de $1+t$.',
)

P11_R_DIV = 'Tu as oublié le carré : $v = \\sqrt{aR}$ donne $v^2 = a R$, qu\'on divise ensuite par $a$.'
P11_R_RACINE = ('Pour défaire une racine carrée, on élève au carré (on ne prend pas une racine) : '
                '$v^2 = a R$.')
P11_R_PRODUIT = 'Pour isoler $R$ dans $v^2 = a R$, on divise par $a$ (on ne multiplie pas).'

P11_V2 = variation(
    'La vitesse $v$ vérifie $v=\\sqrt{aR}$ avec $a>0$ et $R>0$. Exprime $R$ en fonction de $v$ et '
    'de $a$.\n\n$R=?$',
    [],
    [case('\\frac{v^2}{a}', [
        erreur('\\frac{v}{a}', P11_R_DIV, 'Carré oublié'),
        erreur('\\sqrt{\\frac{v}{a}}', P11_R_RACINE, 'Racine au lieu du carré'),
        erreur('av^2', P11_R_PRODUIT, 'Multiplié par a au lieu de divisé'),
    ], FORME_U)],
    [
        'Les deux membres sont positifs : on les élève au carré pour supprimer la racine, $v^2=aR$.',
        'On divise par $a$ (non nul) : $v=\\sqrt{aR}\\iff v^2=aR\\iff ' + couleur('R=\\dfrac{v^2}{a}') + '$',
    ],
    'Pour supprimer la racine carrée, que peut-on faire aux deux membres ? Isole ensuite $R$.',
)

SPECS_EC6 = [
    spec('P11 : C = (F − 32)/1,8', 0, {}, 'correct', ['\\frac{F-32}{1{,}8}']),
    spec('P11 : C = 5(F − 32)/9', 0, {}, 'correct', ['\\frac{5\\left(F-32\\right)}{9}']),
    spec('P11 : C = F/1,8 − 32', 0, {}, 'incorrect', ['\\frac{F}{1{,}8}-32'], P11_F_PARENTHESE),
    spec('P11 : C = 1,8(F − 32)', 0, {}, 'incorrect', ['1{,}8\\left(F-32\\right)'], P11_F_DIV),
    spec('P11 : C = (F + 32)/1,8', 0, {}, 'incorrect', ['\\frac{F+32}{1{,}8}'], P11_F_SIGNE),
    spec('P11 : t = √C − 1', 1, {}, 'correct', ['\\sqrt{C}-1']),
    spec('P11 : t = −1 + √C', 1, {}, 'correct', ['-1+\\sqrt{C}']),
    spec('P11 : t = √C', 1, {}, 'incorrect', ['\\sqrt{C}'], P11_T_RACINE),
    spec('P11 : t = C − 1', 1, {}, 'incorrect', ['C-1'], P11_T_CARRE),
    spec('P11 : t = √(C − 1)', 1, {}, 'incorrect', ['\\sqrt{C-1}'], P11_T_SOUS),
    spec('P11 : R = v²/a', 2, {}, 'correct', ['\\frac{v^2}{a}']),
    spec('P11 : R = (1/a)v²', 2, {}, 'correct', ['\\frac{1}{a}v^2']),
    spec('P11 : R = v/a', 2, {}, 'incorrect', ['\\frac{v}{a}'], P11_R_DIV),
    spec('P11 : R = √(v/a)', 2, {}, 'incorrect', ['\\sqrt{\\frac{v}{a}}'], P11_R_RACINE),
    spec('P11 : R = a v²', 2, {}, 'incorrect', ['av^2'], P11_R_PRODUIT),
]

# =============================================================================================
# c1c9cfc3 — 2-496, application numérique. P12 : (1) F = 1,8θ + 32, θ = 5k de −20 à 40 ;
# (2) R = U²/P (U = 230 ou 12, P choisi pour un résultat simple) ; (3) coût = P × t × prix.
# =============================================================================================

P12_F_PAREN = ('Tu as multiplié $1{,}8$ par la somme de $\\theta$ et de $32$ : la formule est $F = 1{,}8\\theta + 32$, '
               'on ajoute $32$ au produit $1{,}8\\theta$.')
P12_F_SIGNE = 'Dans la formule, on ajoute $32$ : $F = 1{,}8\\theta + 32$ (et non $-32$).'
P12_F_OUBLI = 'Tu as oublié d\'ajouter $32$ : $F = 1{,}8\\theta + 32$.'

P12_V0 = variation(
    'La température $F$ en degrés Fahrenheit se déduit de la température $\\theta$ en degrés Celsius '
    'par la formule $F=1{,}8\\theta+32$.\n\nCalcule $F$ pour $\\theta={{eval:5*k}}$ degrés Celsius.\n\n$F=?$',
    [var('k', '-4..8')],
    [case('{{eval:9*(k)+32}}', [
        erreur('{{eval:9*(k)+288/5;d}}', P12_F_PAREN, 'Produit 1,8 × (θ + 32)'),
        erreur('{{eval:9*(k)-32}}', P12_F_SIGNE, 'Signe de 32 inversé'),
        erreur('{{eval:9*(k)}}', P12_F_OUBLI, '32 oublié'),
    ])],
    [
        'On remplace $\\theta$ par sa valeur : le produit $1{,}8\\times\\theta$ se calcule avant l\'addition.',
        '$$F=1{,}8\\times{{if:k<0|({{eval:5*k}})|{{eval:5*k}}}}+32={{eval:9*k}}+32=' + couleur('{{eval:9*(k)+32}}') + '$$',
    ],
    'Remplace $\\theta$ par sa valeur, puis effectue la multiplication avant l\'addition.',
    ['k != 0'],
)

P12_R_CARRE = ('Tu as oublié le carré : $R = \\dfrac{U^2}{P}$, avec $U^2 = U \\times U$.')
P12_R_DOUBLE = 'Tu as doublé $U$ au lieu de l\'élever au carré : $U^2 = U \\times U$.'
P12_R_PRODUIT = '$R = \\dfrac{U^2}{P}$ : on divise par $P$, on ne multiplie pas.'

P12_V1 = variation(
    'La résistance $R$ d\'un appareil, en ohms, se calcule par $R=\\dfrac{U^2}{P}$ : $U$ est la tension '
    '(en volts) et $P$ la puissance (en watts).\n\nCalcule la résistance $R$, en ohms, pour '
    '$U={{U}}$ et $P={{P}}$.\n\n$R=?$',
    [var('t', '0..1'), var('Pa', '100|1000|2300'), var('Pb', '4|6|8|12|16|24|48'),
     var('U', 'eval:230-218*(t)'), var('P', 'eval:(1-(t))*(Pa)+(t)*(Pb)')],
    [case('{{eval:(U)^2/(P);d}}', [
        erreur('{{eval:(U)/(P);d}}', P12_R_CARRE, 'Carré oublié'),
        erreur('{{eval:2*(U)/(P);d}}', P12_R_DOUBLE, 'U doublé au lieu d\'être élevé au carré'),
        erreur('{{eval:(U)^2*(P);d}}', P12_R_PRODUIT, 'Multiplié par P au lieu de divisé'),
    ])],
    [
        'On remplace $U$ et $P$ par leurs valeurs ; on calcule le carré avant la division.',
        '$$R=\\dfrac{U^2}{P}=\\dfrac{ {{U}}^2 }{ {{P}} }=\\dfrac{ {{eval:(U)^2}} }{ {{P}} }='
        + couleur('{{eval:(U)^2/(P);d}}') + '$$',
    ],
    'Calcule d\'abord le carré de $U$ : $U^2=U\\times U$. Divise ensuite le résultat par $P$.',
)

P12_C_W = ('La formule demande la puissance en **kilowatts** : $1 \\text{ kW} = 1\\,000 \\text{ W}$, '
           'il faut convertir avant de multiplier.')
P12_C_CENT = '$1 \\text{ kW}$ vaut $1\\,000 \\text{ W}$, pas $100 \\text{ W}$ : la conversion se fait par $1\\,000$.'
P12_C_PRIX = 'Tu as oublié le prix du kWh : le coût est le produit de la puissance, de la durée et du prix.'

P12_V2 = variation(
    'Un appareil de ${{eval:500*m}}$ W fonctionne pendant ${{t}}$ h. Le prix de l\'électricité est de '
    '${{eval:(k)/10;a2}}~\\unit{€}$ le kWh.\n\nLe coût de fonctionnement, en euros, est donné par '
    '$\\text{coût}=P\\times t\\times\\text{prix du kWh}$, avec $P$ en **kW** et $t$ en h.\n\n'
    'Calcule ce coût, en euros.\n\n$\\text{coût}=?$',
    [var('m', '2..6'), var('t', '2..8'), var('k', '2..3')],
    [case('{{eval:(m)*(t)*(k)/20;d}}', [
        erreur('{{eval:50*(m)*(t)*(k)}}', P12_C_W, 'Watts non convertis en kilowatts'),
        erreur('{{eval:(m)*(t)*(k)/2;d}}', P12_C_CENT, 'Conversion par 100 au lieu de 1000'),
        erreur('{{eval:(m)*(t)/2;d}}', P12_C_PRIX, 'Prix du kWh oublié'),
    ])],
    [
        '**Conversion.** La puissance doit être en kW : ${{eval:500*m}}$ W $={{eval:(m)/2;d}}$ kW.',
        '$$\\text{coût}={{eval:(m)/2;d}}\\times{{t}}\\times{{eval:(k)/10;a2}}='
        + couleur('{{eval:(m)*(t)*(k)/20;d}}') + '\\text{ euros}$$',
    ],
    'La formule utilise la puissance en kilowatts : convertis d\'abord les watts, puis multiplie les '
    'trois grandeurs.',
)

V12 = {'k': -2}
V12B = {'k': 6}
V12C = {'t': 0, 'Pa': 100, 'Pb': 4}   # U = 230, P = 100 : R = 529
V12D = {'t': 0, 'Pa': 1000, 'Pb': 4}  # R = 52,9
V12E = {'t': 0, 'Pa': 2300, 'Pb': 4}  # R = 23
V12F = {'t': 1, 'Pa': 100, 'Pb': 16}  # U = 12, P = 16 : R = 9
V12G = {'m': 3, 't': 4, 'k': 2}       # 1 500 W, 4 h, 0,20 € : 1,2 €
V12H = {'m': 5, 't': 3, 'k': 3}       # 2 500 W, 3 h, 0,30 € : 2,25 €
SPECS_C1C = [
    spec('P12 : θ = −10 : F = 14', 0, V12, 'correct', ['14']),
    spec('P12 : θ = 30 : F = 86', 0, V12B, 'correct', ['86']),
    spec('P12 : θ = −10, 1,8 × (θ + 32) = 39,6', 0, V12, 'incorrect', ['39,6'], P12_F_PAREN),
    spec('P12 : θ = −10, 32 retranché (−50)', 0, V12, 'incorrect', ['-50'], P12_F_SIGNE),
    spec('P12 : θ = −10, 32 oublié (−18)', 0, V12, 'incorrect', ['-18'], P12_F_OUBLI),
    spec('P12 : U = 230, P = 100 : R = 529', 1, V12C, 'correct', ['529']),
    spec('P12 : U = 230, P = 1 000 : R = 52,9', 1, V12D, 'correct', ['52,9']),
    spec('P12 : U = 230, P = 2 300 : R = 23', 1, V12E, 'correct', ['23']),
    spec('P12 : U = 12, P = 16 : R = 9', 1, V12F, 'correct', ['9']),
    spec('P12 : U = 230, P = 100 : carré oublié (2,3)', 1, V12C, 'incorrect', ['2,3'], P12_R_CARRE),
    spec('P12 : U = 230, P = 100 : U doublé (4,6)', 1, V12C, 'incorrect', ['4,6'], P12_R_DOUBLE),
    spec('P12 : U = 12, P = 16 : multiplié par P (2 304)', 1, V12F, 'incorrect', ['2\\,304'],
         P12_R_PRODUIT),
    spec('P12 : 1 500 W, 4 h, 0,20 € : 1,2 €', 2, V12G, 'correct', ['1,2']),
    spec('P12 : 2 500 W, 3 h, 0,30 € : 2,25 €', 2, V12H, 'correct', ['2,25']),
    spec('P12 : watts non convertis (1 200)', 2, V12G, 'incorrect', ['1\\,200'], P12_C_W),
    spec('P12 : conversion par 100 (12)', 2, V12G, 'incorrect', ['12'], P12_C_CENT),
    spec('P12 : prix du kWh oublié (6)', 2, V12G, 'incorrect', ['6'], P12_C_PRIX),
]

# =============================================================================================
# bb3b8e76 — 2-267, produit nul. P13 : ax² + bx + c = c, racines 0 et −b/a (jamais entière).
# =============================================================================================

P13_V0 = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{eval:a*x^2+(b)*x+(c)}}={{c}}$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('a', '2..6'), var('b', '1..9;±'), var('c', '1..9;±')],
    [case('\\{ 0 ; {{eval:-(b)/(a)}} \\}')],
    [
        'On passe tout dans le même membre pour obtenir $0$ à droite : le terme constant ${{c}}$ disparaît.',
        '$$\\begin{align} {{eval:a*x^2+(b)*x+(c)}}={{c}} & \\iff {{eval:a*x^2+(b)*x}}=0 \\\\ '
        '& \\iff x({{eval:a*x+(b)}})=0 \\end{align}$$',
        'Un produit est nul si et seulement si l\'un de ses facteurs est nul : $x=0$ ou '
        '${{eval:a*x+(b)}}=0$, c\'est-à-dire $x={{eval:-(b)/(a)}}$.',
        '$S=' + couleur('\\{ 0 ; {{eval:-(b)/(a)}} \\}') + '$.',
    ],
    'Ne développe rien et ne divise pas par $x$ : passe tout dans un membre, simplifie, puis '
    'factorise avant d\'annuler chaque facteur.',
    ['mod(b,a) != 0'],
)

SPECS_BB3 = [
    spec('P13 : 3x² − 5x − 4 = −4 : S = {0 ; 5/3}', 0, {'a': 3, 'b': -5, 'c': -4, 'x': 'x|x'},
         'correct', ['\\{0;\\frac{5}{3}\\}']),
    spec('P13 : ordre inverse', 0, {'a': 3, 'b': -5, 'c': -4, 'x': 'x|x'}, 'correct',
         ['\\{\\frac{5}{3};0\\}']),
    spec('P13 : 4x² + 6x + 5 = 5 : S = {0 ; −3/2}', 0, {'a': 4, 'b': 6, 'c': 5, 'x': 'x|x'},
         'correct', ['\\{0;-\\frac{3}{2}\\}']),
    spec('P13 : fraction non réduite −6/4', 0, {'a': 4, 'b': 6, 'c': 5, 'x': 'x|x'},
         'unoptimal_form', ['\\{0;-\\frac{6}{4}\\}'], violations=['intervalForm']),
    spec('P13 : 0 perdu (division par x)', 0, {'a': 3, 'b': -5, 'c': -4, 'x': 'x|x'}, 'incorrect',
         ['\\{\\frac{5}{3}\\}']),
    spec('P13 : signe de la seconde solution', 0, {'a': 3, 'b': -5, 'c': -4, 'x': 'x|x'},
         'incorrect', ['\\{0;-\\frac{5}{3}\\}']),
    spec('P13 : b/a et a/b échangés', 0, {'a': 3, 'b': -5, 'c': -4, 'x': 'x|x'}, 'incorrect',
         ['\\{0;\\frac{3}{5}\\}']),
    # 2x² − 3x − 2 = −2 : le discriminant de 2x² − 3x − 2 = 0 (c oublié à droite) donne {2 ; −1/2}
    spec('P13 : discriminant utilisé sur ax² + bx + c = 0', 0, {'a': 2, 'b': -3, 'c': -2, 'x': 'x|x'},
         'incorrect', ['\\{2;-\\frac{1}{2}\\}']),
    spec('P13 : 2x² − 3x − 2 = −2 : S = {0 ; 3/2}', 0, {'a': 2, 'b': -3, 'c': -2, 'x': 'x|x'},
         'correct', ['\\{0;\\frac{3}{2}\\}']),
]

# =============================================================================================
# 0f673c27 — 2-328, tableau de signes du premier degré. P14 : tableau donné (racine r, signes),
# cocher les deux expressions qui l'ont parmi quatre.
#   g0 = a1 x − a1 r, g1 = a2 x − a2 r (bonnes : même signe sg), g2 = a3 x − a3 r avec sg(a3) opposé
#   (racine juste, coefficient de mauvais signe), g3 = a4 x + a4 r (racine −r ≠ r, signe sg).
# =============================================================================================

P14_G = ['$ {{eval:(a1)*x+(b1)}}$', '$ {{eval:(a2)*x+(b2)}}$', '$ {{eval:(a3)*x+(b3)}}$',
         '$ {{eval:(a4)*x+(b4)}}$']

P14_V0 = variation(
    'Voici le tableau de signes d\'une expression du premier degré $f(x)$.\n\n'
    '```variation\nvariable: x\ndomain: -inf, {{r}}, +inf\n\nsign: f(x)\n'
    '  -inf,{{r}}: {{if:t==0|-|+}}\n  {{r}}: z\n  {{r}},+inf: {{if:t==0|+|-}}\n```\n\n'
    'Coche **toutes** les expressions qui ont ce tableau de signes.\n\n'
    '```choix\nplusieurs: oui\n' + '\n'.join('- ' + g for g in P14_G) + '\n```',
    [X, var('t', '0..1'), var('sg', 'eval:1-2*(t)'), var('r', '-6..6!0'), var('u1', '1..5'),
     var('u2', '1..5'), var('u3', '1..5'), var('u4', '1..5'),
     var('a1', 'eval:(sg)*(u1)'), var('b1', 'eval:-(a1)*(r)'),
     var('a2', 'eval:(sg)*(u2)'), var('b2', 'eval:-(a2)*(r)'),
     var('a3', 'eval:-(sg)*(u3)'), var('b3', 'eval:-(a3)*(r)'),
     var('a4', 'eval:(sg)*(u4)'), var('b4', 'eval:(a4)*(r)')],
    [case('0;1')],
    [
        'Une expression du premier degré $ax+b$ s\'annule en une seule valeur, $x=-\\dfrac{b}{a}$, et '
        'est du signe de $a$ à droite de cette valeur, du signe contraire à gauche. Le tableau donne '
        'la valeur qui annule : $x={{r}}$ ; à droite, l\'expression est '
        '{{if:t==0|positive, donc $a>0$|négative, donc $a<0$}}.',
        '$ {{eval:(a1)*x+(b1)}}$ s\'annule en $x={{r}}$ et $a={{a1}}$ est {{if:t==0|positif|négatif}} : '
        '**convient**.',
        '$ {{eval:(a2)*x+(b2)}}$ s\'annule en $x={{r}}$ et $a={{a2}}$ est {{if:t==0|positif|négatif}} : '
        '**convient**.',
        '$ {{eval:(a3)*x+(b3)}}$ s\'annule bien en $x={{r}}$, mais $a={{a3}}$ est '
        '{{if:t==0|négatif|positif}} : les signes seraient à l\'envers, **ne convient pas**.',
        '$ {{eval:(a4)*x+(b4)}}$ s\'annule en $x={{eval:-(r)}}$ et non en ${{r}}$ : **ne convient pas**.',
        'Les deux bonnes réponses sont $' + couleur('{{eval:(a1)*x+(b1)}}') + '$ et $' +
        couleur('{{eval:(a2)*x+(b2)}}') + '$.',
    ],
    'Pour chaque expression, cherche d\'abord la valeur de $x$ qui l\'annule, puis regarde le signe '
    'de son coefficient de $x$.',
    ['u1 != u2'],
)

# t = 0 : f positive à droite. r = 3, u = (2, 5, 1, 3) : 2x − 6 ; 5x − 15 ; −x + 3 ; 3x + 9
V14A = {'t': 0, 'r': 3, 'u1': 2, 'u2': 5, 'u3': 1, 'u4': 3, 'x': 'x|x'}
# t = 1 : f négative à droite. r = −2, u = (3, 1, 4, 2) : −3x − 6 ; −x − 2 ; 4x + 8 ; −2x + 4
V14B = {'t': 1, 'r': -2, 'u1': 3, 'u2': 1, 'u3': 4, 'u4': 2, 'x': 'x|x'}
SPECS_0F6 = [
    spec('P14 : f(x) − 0 + : 2x − 6 et 5x − 15', 0, V14A, 'correct', ['0;1']),
    spec('P14 : ordre de coche différent', 0, V14A, 'correct', ['1;0']),
    spec('P14 : f(x) + 0 − : −3x − 6 et −x − 2', 0, V14B, 'correct', ['0;1']),
    spec('P14 : une seule bonne cochée (½)', 0, V14A, 'unoptimal_form', ['0']),
    spec('P14 : racine juste, coefficient de mauvais signe coché en plus', 0, V14A, 'incorrect',
         ['0;1;2']),
    spec('P14 : racine opposée cochée en plus', 0, V14A, 'incorrect', ['0;1;3']),
    spec('P14 : les deux leurres seuls', 0, V14A, 'incorrect', ['2;3']),
    spec('P14 : une bonne et le leurre de signe', 0, V14A, 'incorrect', ['0;2']),
    spec('P14 : leurre de signe seul, tableau + 0 −', 0, V14B, 'incorrect', ['2']),
    spec('P14 : les deux bonnes et le leurre de racine, tableau + 0 −', 0, V14B, 'incorrect',
         ['0;1;3']),
]

ajouter('0369c9ac', [P8_V0], SPECS_0369)
ajouter('36a37542', [P9_V0, P9_V1, P9_V2, P9_V3], SPECS_36A)
ajouter('34e569e7', [P10_V0, P10_V1], SPECS_34E)
ajouter('ec690625', [P11_V0, P11_V1, P11_V2], SPECS_EC6)
ajouter('c1c9cfc3', [P12_V0, P12_V1, P12_V2], SPECS_C1C)
ajouter('bb3b8e76', [P13_V0], SPECS_BB3)
ajouter('0f673c27', [P14_V0], SPECS_0F6)
