"""Ajoute les variations validées à 7 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-calcul-publies/ (chantier automatismes-lycee-calcul, partie A : fiches P1 à P7).

Phase 0 : table « Variations de modèles publiés » de docs/wip/automatismes-lycee-calcul-fiches.md
(validée par le prof). La partie B (les 7 autres modèles du dossier) est dans
automatismes-lycee-calcul-publies-b.py : ce script ne réécrit que ses 7 fichiers.
Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`, `level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- P1 (d8b9e814) : deux cases comme le dit la fiche (le rapport, puis < = >). Rapport de nombres
  entiers `a = m×j`, `b = 10×j` : a / b = m / 10 se lit de tête. k = 1 écarté : a et b seraient le
  même nombre écrit deux fois (l'égalité reste un choix possible, jamais juste). Variation qⁿ / qⁿ⁺¹ :
  le rapport demandé est b / a (= q, décimal), a / b = 1 / q ne se calculerait pas de tête.
- P2 (9660771f) : une seule case (choix). La différence d est tirée en centièmes : nulle (a = b),
  petite (0,01 à 0,09, le piège « petit donc égal ») ou de 0,5 à 4,9, de signe tiré. Indicatrices
  `min(max(…))` : `eval:` ne connaît ni `==` ni `>`.
- P3 (51f08367) : à ranger 4 nombres de valeurs voisines : sci < pct < fraction < décimal en
  centièmes (H−1, H, p/q ∈ ]H, H+1[, H+1) ; q ∈ {7, 9, 11, 13} : la fraction n'est jamais un
  centième, donc toujours différente des trois autres. Le TYPE d'écriture des trois valeurs
  décimales tourne avec `w` (3 permutations circulaires) ; la fraction reste 3ᵉ. Aucun des trois
  H−1, H, H+1 n'est multiple de 10 (une mantisse `4×10⁻¹` serait entière). Les positions affichées
  des specs dépendent du mélange de l'instance (variables fixées : toujours le même), relevées par
  un tirage du générateur (voir POS_RANGER).
  Comparer à 1 : somme (p/q + r/s, p<q, r<s) ou produit (p/q × s/r, s/r > 1) ; Z = signe de la
  différence avec 1, jamais 0 (conditions) ; case choix, pas d'erreur prévue.
- P4 (aece0612) : une seule case (choix à 4 égalités, la juste écrite en premier, mélange par défaut).
  Fausses sur TOUS les tirages : (a + c)/(b + d) (ad² + b²c > 0), (n + a)/b (b ≥ 2) et
  (a − c)/(b − d) (condition `(ad − bc)(b − d) != (a − c)bd`). Trois justes possibles (`v`).
  La fiche écrit « (a − c)/(b − b) » : lu (a − c)/(b − d), le mauvais réflexe des élèves.
- P5 (3e4a8f6c) : « les deux tiers de c/d » : le mot est écrit pour la première fraction (5 cas),
  la seconde est une fraction. Erreurs : somme, quotient, dénominateurs additionnés.
- P6 (46b95c39) : fraction du prix pour chaque mensualité = (1 − p/q)/n. `2p != q` et
  `n(q − p) != p` : sinon deux erreurs prévues tombent sur la même valeur.
- P7 (777c5d31) : variable littérale `n` (jamais une variable du modèle, juste du texte). (1)-(3) :
  la case est l'EXPOSANT (`a^{?}`, comme la fiche) ou un nombre entier ; (4) : case sur toute la
  réponse, `requiredForm` motif `{{b}}^u` (la base de la consigne, `8^n` refusé : bad_form).
- Une erreur prévue qui tombe sur la bonne réponse d'un tirage est ignorée par le jeu ; chaque
  erreur est vérifiée sur TOUS les tirages de la simulation.
- Pas de variable `e` (Euler) ni `i` : lettres m, j, u, v, w, k, s, t, z…

Usage : python3 docs/wip/questions/automatismes-lycee-calcul-publies-a.py scripts/questions/automatismes-lycee-calcul-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-30)
ORIGINE = {'d8b9e814': (2, 6), '9660771f': (3, 17), '51f08367': (4, 15), 'aece0612': (4, 25),
           '3e4a8f6c': (3, 16), '46b95c39': (5, 26), '777c5d31': (2, 8)}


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


CHOIX_COMPARE = '```choix\nmelanger: non\n- $a<b$\n- $a>b$\n- $a=b$\n```'

# =============================================================================================
# d8b9e814 — 2-425, comparer deux nombres positifs par leur rapport. P1.
# (v3) a = m×j, b = 10×j : a / b = m / 10 ; (v4) qⁿ et qⁿ⁺¹ : le rapport b / a vaut q.
# =============================================================================================

P1_COMPARER = ('**Comparer par le rapport** (nombres strictement positifs) : si $\\dfrac{a}{b}>1$ '
               'alors $a>b$ ; si $\\dfrac{a}{b}<1$ alors $a<b$.')
MSG_P1_INVERSE = 'Tu as calculé $\\dfrac{b}{a}$ au lieu de $\\dfrac{a}{b}$.'
MSG_P1_DIFF = ('Tu as soustrait les deux nombres : pour comparer par le rapport, on les divise '
               'l\'un par l\'autre.')
MSG_P1_VIRGULE = ('Vérifie la virgule : quand $a$ et $b$ ont à peu près la même taille, leur '
                  'rapport est proche de $1$.')

P1_RAPPORT = variation(
    'On veut comparer les nombres strictement positifs $a={{u}}$ et $b={{v}}$ en calculant leur '
    'rapport.\n\n$$\\dfrac{a}{b}=?$$\n\nOn en déduit :\n\n' + CHOIX_COMPARE,
    [var('z', '0..5'), var('m0', '5..19'),
     var('m', 'eval:(m0)*min((z),1)+10*(1-min((z),1))'), var('j', '2..9'),
     var('u', 'eval:(m)*(j)'), var('v', 'eval:10*(j)'),
     var('t', 'eval:min(max((m)-10,0),1)+2*(1-min(abs((m)-10),1))'),
     var('f', 'eval:1-min(abs(((m)-5)*((m)-8)*((m)-16)),1)')],
    [case('{{eval:(m)/10}}', [
        erreur('{{if:f==1|{{eval:10/(m)}}|{{eval:(m)/10}}}}', MSG_P1_INVERSE, 'Rapport b / a'),
        erreur('{{eval:(u)-(v)}}', MSG_P1_DIFF, 'Différence au lieu du rapport'),
        erreur('{{m}}', MSG_P1_VIRGULE, 'Virgule oubliée'),
    ]), case('{{t}}')],
    [
        P1_COMPARER,
        '$$\\dfrac{a}{b}=\\dfrac{ {{u}} }{ {{v}} }=\\dfrac{ {{m}}\\times{{j}} }{10\\times{{j}} }'
        '=\\dfrac{ {{m}} }{10}=' + couleur('{{eval:(m)/10;d}}') + '$$',
        'Le rapport est {{if:t==2|égal à|{{if:t==1|plus grand que|plus petit que}}}} $1$, donc $'
        + couleur('a{{if:t==2|=|{{if:t==1|>|<}}}}b', P1) + '$.',
    ],
    'Simplifie la fraction $\\dfrac{a}{b}$ avant de la convertir en nombre décimal.',
)

MSG_P1_EXPOSANTS = ('Tu as divisé les exposants entre eux : $x^{n + 1}$ s\'écrit $x^n \\times x$, '
                    'donc dans le quotient il ne reste que $x$.')
Q = '{{eval:(m)/10;d}}'
P1_PUISSANCES = variation(
    'On veut comparer les nombres strictement positifs $a=\\left(' + Q + '\\right)^{ {{n}} }$ et '
    '$b=\\left(' + Q + '\\right)^{ {{eval:(n)+1}} }$ en calculant le rapport $\\dfrac{b}{a}$.'
    '\n\n$$\\dfrac{b}{a}=?$$\n\nOn en déduit :\n\n' + CHOIX_COMPARE,
    [var('m', '2|3|4|5|6|7|8|9|11|12|13|14|15'), var('n', '2|4|5'),
     var('t', 'eval:1-min(max((m)-10,0),1)'),
     var('f', 'eval:1-min(abs(((m)-2)*((m)-4)*((m)-5)*((m)-8)),1)')],
    [case('{{eval:(m)/10}}', [
        erreur('{{if:f==1|{{eval:10/(m)}}|{{eval:(m)/10}}}}', 'Tu as calculé $\\dfrac{a}{b}$ au lieu de $\\dfrac{b}{a}$.',
               'Rapport a / b'),
        erreur('\\frac{ {{eval:(n)+1}} }{ {{n}} }', MSG_P1_EXPOSANTS, 'Exposants divisés'),
        erreur('{{eval:((m)/10)^((n)+1)-((m)/10)^(n)}}', MSG_P1_DIFF,
               'Différence au lieu du rapport'),
    ]), case('{{t}}')],
    [
        'On compare $b$ et $a$ par le rapport $\\dfrac{b}{a}$ : si $\\dfrac{b}{a}>1$ alors $b>a$ ; '
        'si $\\dfrac{b}{a}<1$ alors $b<a$.',
        '$$\\dfrac{b}{a}=\\dfrac{\\left(' + Q + '\\right)^{ {{eval:(n)+1}} } }'
        '{\\left(' + Q + '\\right)^{ {{n}} } }=\\dfrac{\\left(' + Q + '\\right)^{ {{n}} }\\times '
        + Q + ' }{\\left(' + Q + '\\right)^{ {{n}} } }=' + couleur(Q) + '$$',
        'Le rapport $\\dfrac{b}{a}$ est {{if:t==0|plus grand|plus petit}} que $1$ : $b$ est '
        '{{if:t==0|plus grand|plus petit}} que $a$, donc $' + couleur(
            'a{{if:t==0|<|>}}b', P1) + '$.',
    ],
    'Rappel : $x^{n + 1}=x^n\\times x$. Simplifie le quotient avant de calculer.',
)

V1_RAP1 = {'z': 1, 'm0': 8, 'j': 4}
V1_RAP2 = {'z': 1, 'm0': 14, 'j': 5}
V1_RAP3 = {'z': 0, 'm0': 7, 'j': 3}
V1_PUI1 = {'m': 5, 'n': 2}
V1_PUI2 = {'m': 12, 'n': 2}

SPECS_P1 = [
    spec('32 et 40 : 32 / 40 = 0,8 < 1, a < b', 0, V1_RAP1, 'correct', ['0,8', '0']),
    spec('Le même rapport en fraction (4/5)', 0, V1_RAP1, 'correct', ['\\frac{4}{5}', '0']),
    spec('70 et 50 : 70 / 50 = 1,4 > 1, a > b', 0, V1_RAP2, 'correct', ['1,4', '1']),
    spec('Erreur : rapport < 1 lu « a > b »', 0, V1_RAP1, 'incorrect', ['0,8', '1']),
    spec('Erreur : égalité choisie quand le rapport est proche de 1 (27 / 30 = 0,9)', 0,
         {'z': 1, 'm0': 9, 'j': 3}, 'incorrect', ['0,9', '2']),
    spec('30 et 30 : 30 / 30 = 1, a = b', 0, V1_RAP3, 'correct', ['1', '2']),
    spec('Erreur : rapport 1 lu « a > b »', 0, V1_RAP3, 'incorrect', ['1', '1']),
    spec('Erreur prévue : rapport b / a (1,25)', 0, V1_RAP1, 'incorrect', ['1,25', '0'],
         MSG_P1_INVERSE),
    spec('Erreur prévue : différence 32 − 40', 0, V1_RAP1, 'incorrect', ['-8', '0'], MSG_P1_DIFF),
    spec('Erreur prévue : virgule oubliée (8)', 0, V1_RAP1, 'incorrect', ['8', '0'],
         MSG_P1_VIRGULE),
    spec('0,5² et 0,5³ : b / a = 0,5 < 1, donc a > b', 1, V1_PUI1, 'correct', ['0,5', '1']),
    spec('Le même rapport en fraction (1/2)', 1, V1_PUI1, 'correct', ['\\frac{1}{2}', '1']),
    spec('1,2² et 1,2³ : b / a = 1,2 > 1, donc a < b', 1, V1_PUI2, 'correct', ['1,2', '0']),
    spec('Erreur : rapport < 1 lu « a < b »', 1, V1_PUI1, 'incorrect', ['0,5', '0']),
    spec('Erreur : égalité choisie', 1, V1_PUI2, 'incorrect', ['1,2', '2']),
    spec('Erreur prévue : rapport a / b (2)', 1, V1_PUI1, 'incorrect', ['2', '1'],
         'Tu as calculé $\\dfrac{a}{b}$ au lieu de $\\dfrac{b}{a}$.'),
    spec('Erreur prévue : exposants divisés (3/2)', 1, V1_PUI1, 'incorrect', ['\\frac{3}{2}', '1'],
         MSG_P1_EXPOSANTS),
    spec('Erreur prévue : différence 0,5³ − 0,5²', 1, V1_PUI1, 'incorrect', ['-0,125', '1'],
         MSG_P1_DIFF),
]

# =============================================================================================
# 9660771f — 2-264, comparer deux nombres par leur différence. P2.
# a − b = d en centièmes : nulle (c = 0), petite (c = 1, 2), de 0,5 à 4,9 (c = 3, 4, 5).
# =============================================================================================

P2_DIFF = variation(
    'Deux nombres $a$ et $b$ vérifient $a-b={{eval:(d)/100;d}}$.\n\nOn en déduit :\n\n'
    + CHOIX_COMPARE,
    [var('c', '0..5'), var('s', '0..1'), var('z1', '1..9'), var('z2', '5..49'),
     var('d', 'eval:(1-2*(s))*(min((c),1)*(1-min(max((c)-2,0),1))*(z1)'
              '+min(max((c)-2,0),1)*10*(z2))'),
     var('t', 'eval:min(max((d),0),1)+2*(1-min(abs((d)),1))')],
    [{'expectedAnswer': '{{t}}'}],
    [
        '**Comparer par la différence** : si $a-b>0$ alors $a>b$ ; si $a-b<0$ alors $a<b$ ; '
        'si $a-b=0$ alors $a=b$.',
        'Ici $a-b={{eval:(d)/100;d}}$ est {{if:t==1|**positif**|{{if:t==0|**négatif**|**nul**}}}}, '
        'donc $' + couleur('a{{if:t==1|>|{{if:t==0|<|=}}}}b', P1) + '$.',
        'Peu importe la taille de la différence : seul son signe compte.',
    ],
    'Pense à un exemple : avec $a=5$ et $b=3$, la différence $a-b$ est-elle positive ou négative ?',
)

SPECS_P2 = [
    spec('a − b = 1,3 > 0 : a > b', 0, {'c': 3, 's': 0, 'z1': 1, 'z2': 13}, 'correct', ['1']),
    spec('a − b = −1,3 < 0 : a < b', 0, {'c': 3, 's': 1, 'z1': 1, 'z2': 13}, 'correct', ['0']),
    spec('a − b = 0 : a = b', 0, {'c': 0, 's': 0, 'z1': 1, 'z2': 5}, 'correct', ['2']),
    spec('a − b = 0,04 : petite mais positive, a > b', 0, {'c': 1, 's': 0, 'z1': 4, 'z2': 5},
         'correct', ['1']),
    spec('a − b = −0,07 : petite mais négative, a < b', 0, {'c': 2, 's': 1, 'z1': 7, 'z2': 5},
         'correct', ['0']),
    spec('Erreur : signe lu à l\'envers (a − b = 1,3, a < b)', 0,
         {'c': 3, 's': 0, 'z1': 1, 'z2': 13}, 'incorrect', ['0']),
    spec('Erreur : signe lu à l\'envers (a − b = −1,3, a > b)', 0,
         {'c': 3, 's': 1, 'z1': 1, 'z2': 13}, 'incorrect', ['1']),
    spec('Erreur : a = b choisi quand la différence est petite (0,04)', 0,
         {'c': 1, 's': 0, 'z1': 4, 'z2': 5}, 'incorrect', ['2']),
    spec('Erreur : a = b choisi quand la différence est petite (−0,07)', 0,
         {'c': 2, 's': 1, 'z1': 7, 'z2': 5}, 'incorrect', ['2']),
]

# =============================================================================================
# 51f08367 — 2-264, comparer une fraction à 1, ranger. P3.
# (v5) ranger sci < pct < fraction < décimal ; (v6) somme ou produit de fractions comparé à 1.
# =============================================================================================


def _sci(v):
    return '{{eval:(' + v + ')/10;d}}\\times10^{-1}'


def _pct(v):
    return '{{eval:' + v + '}}\\,\\%'


def _dec(v):
    return '{{eval:(' + v + ')/100;d}}'


TYPES = [_sci, _pct, _dec]


def etiquette(rang_type, v):
    """Écriture de la valeur v (en centièmes) : le type tourne avec w (0, 1, 2)."""
    return si('w==0', TYPES[rang_type % 3](v),
              si('w==1', TYPES[(rang_type + 1) % 3](v), TYPES[(rang_type + 2) % 3](v)))


L0 = etiquette(0, 'H-1')
L1 = etiquette(1, 'H')
L2 = '\\dfrac{ {{p}} }{ {{q}} }'
L3 = etiquette(2, 'H+1')
APPROX = '{{eval:round(1000*p/q)/1000;d}}'


def egal(rang_type, v):
    """« = valeur décimale » sauf quand l'étiquette est déjà un décimal"""
    return si('w==%d' % ((2 - rang_type) % 3), '', '={{eval:(' + v + ')/100;d}}')

P3_RANGER = variation(
    'Range ces nombres dans l\'ordre **croissant**.\n\n```ranger\nsigne: <\n- $' + L0 + '$\n- $'
    + L1 + '$\n- $' + L2 + '$\n- $' + L3 + '$\n```',
    [var('w', '0..2'), var('q', '7|9|11|13'), var('p', '1..12'), var('H', 'eval:floor(100*(p)/(q))')],
    [],
    [
        'On écrit chaque nombre en écriture décimale : $' + L0 + egal(0, 'H-1') + '$ ; $' + L1
        + egal(1, 'H') + '$ ; $' + L2 + '\\approx ' + APPROX + '$ ; $' + L3 + egal(2, 'H+1')
        + '$.',
        'Un pourcentage se divise par $100$, et $x\\times10^{-1}=\\dfrac{x}{10}$ : on compare '
        'ensuite les nombres décimaux.',
        '$' + couleur(L0 + '<' + L1 + '<' + L2 + '<' + L3) + '$',
    ],
    'Écris tous les nombres en écriture décimale, avec le même nombre de chiffres après la '
    'virgule, puis compare-les. Rappel : $x\\,\\%=\\dfrac{x}{100}$ et $x\\times10^{-1}=\\dfrac{x}{10}$.',
    ['p < q', 'gcd(p,q) == 1', 'H >= 12', 'H <= 97', 'mod(H-1,10) != 0', 'mod(H,10) != 0',
     'mod(H+1,10) != 0'],
)

A_SOMME = ('\\dfrac{ {{p}} }{ {{q}} }' + si('k==0', '+\\dfrac{ {{r}} }{ {{s}} }',
                                            '\\times\\dfrac{ {{s}} }{ {{r}} }'))
P3_COMPARER = variation(
    'Compare ce nombre à $1$ : pas besoin d\'en calculer la valeur exacte.\n\n$$' + A_SOMME
    + '$$\n\n```choix\nmelanger: non\n- $' + A_SOMME + '<1$\n- $' + A_SOMME + '=1$\n- $' + A_SOMME
    + '>1$\n```',
    [var('k', '0..1'), var('q', '2..9'), var('p', '1..8'), var('s', '2..9'), var('r', '1..8'),
     var('Z', 'eval:(1-(k))*((p)*(s)+(r)*(q)-(q)*(s))+(k)*((p)*(s)-(q)*(r))'),
     var('idx', 'eval:2*min(max((Z),0),1)'), var('U', 'eval:(p)*(s)+(r)*(q)'),
     var('V', 'eval:(q)*(s)'), var('X', 'eval:(p)*(s)'), var('Y', 'eval:(q)*(r)'),
     var('R1', 'eval:(q)-(p)'), var('A1', 'eval:(r)*(q)'), var('B1', 'eval:((q)-(p))*(s)')],
    [{'expectedAnswer': '{{idx}}'}],
    [
        '{{if:k==0|Pour une somme, on regarde ce qu\'il manque à $\\dfrac{ {{p}} }{ {{q}} }$ pour '
        'atteindre $1$ : $1-\\dfrac{ {{p}} }{ {{q}} }=\\dfrac{ {{R1}} }{ {{q}} }$. La somme dépasse $1$ '
        'si $\\dfrac{ {{r}} }{ {{s}} }$ est plus grand que ce manque, elle reste sous $1$ sinon.|'
        'Le premier facteur est plus petit que $1$ et le second plus grand que $1$ : on ne peut pas '
        'conclure directement. Le produit est plus petit que $1$ quand $p\\times s$ est plus petit '
        'que $q\\times r$ (produits en croix).}}',
        '{{if:k==0|On compare $\\dfrac{ {{r}} }{ {{s}} }$ et $\\dfrac{ {{R1}} }{ {{q}} }$ par les produits '
        'en croix : ${{r}}\\times{{q}}={{A1}}$ et ${{R1}}\\times{{s}}={{B1}}$, et ${{A1}}$ est '
        '{{if:idx==0|**plus petit**|**plus grand**}} que ${{B1}}$.|Ici $p\\times s={{p}}\\times{{s}}'
        '={{X}}$ et $q\\times r={{q}}\\times{{r}}={{Y}}$, et ${{X}}$ est '
        '{{if:idx==0|**plus petit**|**plus grand**}} que ${{Y}}$.}}',
        'Le nombre est donc {{if:idx==0|plus petit|plus grand}} que $1$ : $' + couleur(
            A_SOMME + '{{if:idx==0|<|>}}1') + '$.',
    ],
    'Pour une somme, regarde ce qu\'il manque à la première fraction pour atteindre $1$ et compare-le '
    'à la seconde. Pour un produit, compare le numérateur et le dénominateur du résultat sans '
    'chercher sa valeur.',
    ['p < q', 'r < s', 'gcd(p,q) == 1', 'gcd(r,s) == 1', 'Z != 0'],
)

V3_RANGER1 = {'w': 0, 'q': 7, 'p': 3}
V3_RANGER2 = {'w': 1, 'q': 9, 'p': 5}
V3_RANGER3 = {'w': 2, 'q': 11, 'p': 4}
V3_SOMME1 = {'k': 0, 'q': 3, 'p': 1, 's': 4, 'r': 1}
V3_SOMME2 = {'k': 0, 'q': 3, 'p': 2, 's': 5, 'r': 2}
V3_PROD = {'k': 1, 'q': 8, 'p': 7, 's': 9, 'r': 8}
V3_PROD2 = {'k': 1, 'q': 4, 'p': 3, 's': 5, 'r': 2}

# Positions affichées des étiquettes, dans l'ordre croissant : le mélange de l'instance d'une spec
# (variables fixées) est le même à chaque fois pour 4 étiquettes ; relevé par un tirage du générateur
# (`generateInstanceWithFixedVariables`) : l'étiquette la plus petite est affichée 4ᵉ (position 3),
# la suivante 1ʳᵉ (0), etc.
POS_RANGER = ['3', '0', '1', '2']


def pos(_cle):
    return list(POS_RANGER)


def inverse_deux(positions):
    p = list(positions)
    p[0], p[1] = p[1], p[0]
    return p


SPECS_P3 = [
    spec('3/7 ≈ 0,428 : 4,1×10⁻¹ < 42 % < 3/7 < 0,43', 0, V3_RANGER1, 'correct', pos('r1')),
    spec('Erreur : deux nombres échangés', 0, V3_RANGER1, 'incorrect', inverse_deux(pos('r1'))),
    spec('5/9 ≈ 0,555 (écritures permutées)', 0, V3_RANGER2, 'correct', pos('r2')),
    spec('Erreur : deux nombres échangés', 0, V3_RANGER2, 'incorrect', inverse_deux(pos('r2'))),
    spec('4/11 ≈ 0,363 (écritures permutées)', 0, V3_RANGER3, 'correct', pos('r3')),
    spec('1/3 + 1/4 = 7/12 < 1', 1, V3_SOMME1, 'correct', ['0']),
    spec('Erreur : 1/3 + 1/4 > 1 (7/12 jugé grand)', 1, V3_SOMME1, 'incorrect', ['2']),
    spec('Erreur : 1/3 + 1/4 = 1', 1, V3_SOMME1, 'incorrect', ['1']),
    spec('2/3 + 2/5 = 16/15 > 1', 1, V3_SOMME2, 'correct', ['2']),
    spec('Erreur : 2/3 + 2/5 < 1 (4/8 lu 1/2 en additionnant les dénominateurs)', 1, V3_SOMME2,
         'incorrect', ['0']),
    spec('7/8 × 9/8 = 63/64 < 1', 1, V3_PROD, 'correct', ['0']),
    spec('Erreur : 7/8 × 9/8 > 1 (9/8 > 1 retenu)', 1, V3_PROD, 'incorrect', ['2']),
    spec('3/4 × 5/2 = 15/8 > 1', 1, V3_PROD2, 'correct', ['2']),
    spec('Erreur : 3/4 × 5/2 < 1 (3/4 < 1 retenu)', 1, V3_PROD2, 'incorrect', ['0']),
]

# =============================================================================================
# aece0612 — 2-272, somme et différence de fractions. P4.
# (v5) quatre égalités numériques, une seule juste.
# =============================================================================================

JUSTE0 = ('\\dfrac{ {{a}} }{ {{b}} }+\\dfrac{ {{c}} }{ {{b}} }=\\dfrac{ {{eval:a+c}} }{ {{b}} }')
JUSTE1 = ('\\dfrac{ {{a}} }{ {{b}} }-\\dfrac{ {{c}} }{ {{b}} }=\\dfrac{ {{eval:a-c}} }{ {{b}} }')
JUSTE2 = ('{{n}}+\\dfrac{ {{a}} }{ {{b}} }=\\dfrac{ {{eval:n*b+a}} }{ {{b}} }')
JUSTE = si('v==0', JUSTE0, si('v==1', JUSTE1, JUSTE2))
FAUX1 = '\\dfrac{ {{a}} }{ {{b}} }+\\dfrac{ {{c}} }{ {{d}} }=\\dfrac{ {{eval:a+c}} }{ {{eval:b+d}} }'
FAUX2 = '{{n}}+\\dfrac{ {{a}} }{ {{b}} }=\\dfrac{ {{eval:n+a}} }{ {{b}} }'
FAUX3 = '\\dfrac{ {{a}} }{ {{b}} }-\\dfrac{ {{c}} }{ {{d}} }=\\dfrac{ {{eval:a-c}} }{ {{eval:b-d}} }'
P4_EGALITES = variation(
    'Une seule de ces quatre égalités est juste. Laquelle ?\n\n```choix\n- $' + JUSTE + '$\n- $'
    + FAUX1 + '$\n- $' + FAUX2 + '$\n- $' + FAUX3 + '$\n```',
    [var('v', '0..2'), var('b', '3..9'), var('d', '2..8'), var('a', '2..9'), var('c', '2..9'),
     var('n', '2..6')],
    [{'expectedAnswer': '0'}],
    [
        'Pour additionner ou soustraire des fractions, il faut le **même dénominateur** : on le '
        'garde, et on additionne ou on soustrait seulement les numérateurs. L\'égalité juste est '
        '$' + couleur(JUSTE) + '$.',
        'Les autres sont fausses : on n\'additionne pas les dénominateurs, on ne soustrait pas les '
        'dénominateurs, et on n\'ajoute pas un entier au numérateur sans l\'écrire d\'abord avec le '
        'même dénominateur.',
        'Par exemple $\\dfrac{ {{a}} }{ {{b}} }+\\dfrac{ {{c}} }{ {{d}} }=\\dfrac{ {{eval:a*d+c*b}} }'
        '{ {{eval:b*d}} }$ et non $\\dfrac{ {{eval:a+c}} }{ {{eval:b+d}} }$.',
    ],
    'Pour additionner ou soustraire deux fractions, que faut-il avoir en commun ? Teste chaque '
    'égalité avec de petits nombres, comme $\\dfrac{1}{2}+\\dfrac{1}{2}$.',
    ['a > c', 'b > d', '(a*d-b*c)*(b-d) != (a-c)*b*d'],
)

V4_1 = {'v': 0, 'b': 5, 'd': 3, 'a': 4, 'c': 2, 'n': 3}
V4_2 = {'v': 1, 'b': 6, 'd': 4, 'a': 7, 'c': 2, 'n': 2}
V4_3 = {'v': 2, 'b': 4, 'd': 2, 'a': 3, 'c': 2, 'n': 5}

SPECS_P4 = [
    spec('4/5 + 2/5 = 6/5 est juste', 0, V4_1, 'correct', ['0']),
    spec('Erreur : (a + c)/(b + d)', 0, V4_1, 'incorrect', ['1']),
    spec('Erreur : (n + a)/b', 0, V4_1, 'incorrect', ['2']),
    spec('Erreur : (a − c)/(b − d)', 0, V4_1, 'incorrect', ['3']),
    spec('7/6 − 2/6 = 5/6 est juste', 0, V4_2, 'correct', ['0']),
    spec('Erreur : (a + c)/(b + d), autre tirage', 0, V4_2, 'incorrect', ['1']),
    spec('Erreur : (a − c)/(b − d), autre tirage', 0, V4_2, 'incorrect', ['3']),
    spec('5 + 3/4 = 23/4 est juste', 0, V4_3, 'correct', ['0']),
    spec('Erreur : (n + a)/b, autre tirage', 0, V4_3, 'incorrect', ['2']),
]

# =============================================================================================
# 3e4a8f6c — 2-272, produit de fractions. P5.
# (v4) « la moitié, le tiers, les deux tiers, le quart, les trois quarts » de c/d.
# =============================================================================================


def phrase(w='w'):
    return ('{{if:' + w + '==0|la moitié|{{if:' + w + '==1|le tiers|{{if:' + w + '==2|les deux tiers|'
            '{{if:' + w + '==3|le quart|les trois quarts}}}}}}}}')


MSG_P5_SOMME = ('Tu as additionné les deux fractions : prendre une fraction d\'une quantité, '
                'c\'est la multiplier.')
MSG_P5_QUOTIENT = ('Tu as divisé au lieu de multiplier : prendre une fraction d\'une quantité, '
                   'c\'est multiplier par cette fraction.')
MSG_P5_DENOM = ('Pour multiplier deux fractions, on multiplie les dénominateurs entre eux : on ne '
                'les additionne pas.')
P5_FRACTION_DE = variation(
    'Calcule ' + phrase() + ' de $\\dfrac{ {{c}} }{ {{d}} }$. Donne le résultat sous la forme '
    'd\'une fraction irréductible.\n\n$$?$$',
    [var('w', '0..4'), var('b', 'eval:floor(((w)+3)/2)+1'),
     var('a', 'eval:1+(1-min(abs((w)-2),1))+2*(1-min(abs((w)-4),1))'), var('d', '3..9'),
     var('c', '1..6'), var('X', 'eval:(a)*(c)'), var('Y', 'eval:(b)*(d)'),
     var('g', 'eval:gcd(abs(X),Y)'), var('N', 'eval:(X)/(g)'), var('D', 'eval:(Y)/(g)')],
    [case('\\frac{ {{N}} }{ {{D}} }', [
        erreur('\\frac{ {{eval:a*d+b*c}} }{ {{eval:b*d}} }', MSG_P5_SOMME, 'Addition'),
        erreur('\\frac{ {{eval:b*c}} }{ {{eval:a*d}} }', MSG_P5_QUOTIENT,
               'Division au lieu du produit'),
        erreur('\\frac{ {{eval:a*c}} }{ {{eval:b+d}} }', MSG_P5_DENOM,
               'Dénominateurs additionnés'),
    ])],
    [
        'Prendre ' + phrase() + ' d\'une quantité, c\'est la multiplier par $\\dfrac{ {{a}} }'
        '{ {{b}} }$.',
        '$$\\dfrac{ {{a}} }{ {{b}} }\\times\\dfrac{ {{c}} }{ {{d}} }=\\dfrac{ {{a}}\\times{{c}} }'
        '{ {{b}}\\times{{d}} }=\\dfrac{ {{X}} }{ {{Y}} }$$',
        '{{if:g>1|On simplifie par ${{g}}$ : $\\dfrac{ {{X}} }{ {{Y}} }=' + couleur(
            '\\dfrac{ {{N}} }{ {{D}} }') + '$.|Le résultat $' + couleur(
            '\\dfrac{ {{N}} }{ {{D}} }') + '$ ne se simplifie pas.}}',
    ],
    'Prendre une fraction d\'une quantité, c\'est multiplier par cette fraction. Écris d\'abord '
    'la fraction qui correspond au mot, puis simplifie le résultat.',
    ['c < d', 'gcd(c,d) == 1', 'b+d != b*d'],
)

V5_1 = {'w': 0, 'c': 3, 'd': 5}
V5_2 = {'w': 2, 'c': 3, 'd': 4}
V5_3 = {'w': 1, 'c': 3, 'd': 4}
V5_4 = {'w': 4, 'c': 5, 'd': 7}

SPECS_P5 = [
    spec('La moitié de 3/5 : 3/10', 0, V5_1, 'correct', ['\\frac{3}{10}']),
    spec('Non simplifiée : 6/20', 0, V5_1, 'unoptimal_form', ['\\frac{6}{20}'], None,
         ['reducedFractions']),
    spec('Les deux tiers de 3/4 : 6/12 = 1/2', 0, V5_2, 'correct', ['\\frac{1}{2}']),
    spec('Les trois quarts de 5/7 : 15/28', 0, V5_4, 'correct', ['\\frac{15}{28}']),
    spec('Le tiers de 3/4 : 3/12 = 1/4', 0, V5_3, 'correct', ['\\frac{1}{4}']),
    spec('Erreur prévue : 1/3 + 3/4 = 13/12', 0, V5_3, 'incorrect', ['\\frac{13}{12}'],
         MSG_P5_SOMME),
    spec('Erreur prévue : (3/4) ÷ (1/3) = 9/4', 0, V5_3, 'incorrect', ['\\frac{9}{4}'],
         MSG_P5_QUOTIENT),
    spec('Erreur prévue : 3/(3 + 4) = 3/7', 0, V5_3, 'incorrect', ['\\frac{3}{7}'], MSG_P5_DENOM),
    spec('Erreur : le numérateur de la fraction oublié (1/4 → 1/12)', 0, V5_3, 'incorrect',
         ['\\frac{1}{12}']),
]

# =============================================================================================
# 46b95c39 — 2-272, problème : une fraction du reste. P6.
# (v6) acompte de p/q du prix, puis le reste en n mensualités égales.
# =============================================================================================

MSG_P6_UN_SUR_N = ('Tu as partagé le prix entier : mais une partie du prix est déjà payée par '
                   'l\'acompte, seul le reste est à partager.')
MSG_P6_RESTE = ('Tu as donné ce qui reste à payer après l\'acompte : ce reste est encore à '
                'partager entre les mensualités.')
MSG_P6_ACOMPTE = ('Ce n\'est pas l\'acompte qu\'on partage entre les mensualités, mais ce qui '
                  'reste du prix après l\'acompte.')
P6_MENSUALITES = variation(
    '{{if:w==0|Léa|{{if:w==1|Nathan|Jade}}}} achète {{if:u==0|un ordinateur|{{if:u==1|un vélo|'
    'un canapé}}}}. {{if:w==1|Il|Elle}} verse un acompte de $\\dfrac{ {{p}} }{ {{q}} }$ du prix, '
    'puis paie le reste en {{n}} mensualités égales.\n\nQuelle fraction du prix chaque mensualité '
    'représente-t-elle ? Donne le résultat sous la forme d\'une fraction irréductible.\n\n$$?$$',
    [var('w', '0..2'), var('u', '0..2'), var('q', '2..6'), var('p', '1..4'), var('n', '2..6'),
     var('R', 'eval:(q)-(p)'), var('X', 'eval:(q)-(p)'), var('Y', 'eval:(q)*(n)'),
     var('g', 'eval:gcd(abs(X),Y)'), var('N', 'eval:(X)/(g)'), var('D', 'eval:(Y)/(g)')],
    [case('\\frac{ {{N}} }{ {{D}} }', [
        erreur('\\frac{1}{ {{n}} }', MSG_P6_UN_SUR_N, 'Prix entier partagé'),
        erreur('\\frac{ {{R}} }{ {{q}} }', MSG_P6_RESTE, 'Reste non partagé'),
        erreur('\\frac{ {{p}} }{ {{eval:q*n}} }', MSG_P6_ACOMPTE, 'Acompte partagé'),
    ])],
    [
        'Après l\'acompte, il reste $1-\\dfrac{ {{p}} }{ {{q}} }=\\dfrac{ {{R}} }{ {{q}} }$ du prix.',
        'Ce reste est partagé en {{n}} mensualités égales : chaque mensualité en est $\\dfrac{1}'
        '{ {{n}} }$.',
        'Prendre une fraction d\'une quantité, c\'est multiplier :',
        '$$\\dfrac{1}{ {{n}} }\\times\\dfrac{ {{R}} }{ {{q}} }=\\dfrac{ {{R}} }{ {{q}}\\times{{n}} }'
        '=\\dfrac{ {{X}} }{ {{Y}} }$$',
        '{{if:g>1|On simplifie par ${{g}}$ : $\\dfrac{ {{X}} }{ {{Y}} }=' + couleur(
            '\\dfrac{ {{N}} }{ {{D}} }') + '$.|Le résultat $' + couleur(
            '\\dfrac{ {{N}} }{ {{D}} }') + '$ ne se simplifie pas.}}',
    ],
    'Calcule d\'abord la fraction du prix qui reste à payer après l\'acompte, puis partage-la en '
    'parts égales.',
    ['p < q', 'gcd(p,q) == 1', '2*p != q', 'n*(q-p) != p'],
)

V6_1 = {'w': 0, 'u': 0, 'q': 3, 'p': 1, 'n': 4}
V6_2 = {'w': 1, 'u': 1, 'q': 5, 'p': 2, 'n': 3}

SPECS_P6 = [
    spec('Acompte 1/3, reste 2/3 en 4 mensualités : 2/12 = 1/6', 0, V6_1, 'correct',
         ['\\frac{1}{6}']),
    spec('Non simplifiée : 2/12', 0, V6_1, 'unoptimal_form', ['\\frac{2}{12}'], None,
         ['reducedFractions']),
    spec('Acompte 2/5, reste 3/5 en 3 mensualités : 1/5', 0, V6_2, 'correct', ['\\frac{1}{5}']),
    spec('Erreur prévue : 1/4 (prix entier partagé)', 0, V6_1, 'incorrect', ['\\frac{1}{4}'],
         MSG_P6_UN_SUR_N),
    spec('Erreur prévue : 2/3 (reste non partagé)', 0, V6_1, 'incorrect', ['\\frac{2}{3}'],
         MSG_P6_RESTE),
    spec('Erreur prévue : 1/12 (acompte partagé)', 0, V6_1, 'incorrect', ['\\frac{1}{12}'],
         MSG_P6_ACOMPTE),
    spec('Erreur prévue : 1/3 (prix entier partagé), autre tirage', 0, V6_2, 'incorrect',
         ['\\frac{1}{3}'], MSG_P6_UN_SUR_N),
    spec('Erreur : acompte donné (2/5)', 0, V6_2, 'incorrect', ['\\frac{2}{5}']),
]

# =============================================================================================
# 777c5d31 — 2-270, réduire une expression avec des puissances. P7.
# (v3) (aⁿ)ᵏ = a^? ; (v4) aⁿ + … + aⁿ = a^? ; (v5) aⁿ⁺ᵖ / aⁿ⁻ᑫ = nombre ; (v6) 4ⁿ × 2ⁿ, 9ⁿ / 3ⁿ.
# =============================================================================================

MSG_P7_ADD = ('Tu as additionné les exposants : pour une puissance de puissance, on les multiplie, '
              '$(x^p)^q=x^{p \\times q}$.')
P7_PUISSANCE = variation(
    'Complète, pour tout entier $n$ :\n\n$$\\left({{a}}^n\\right)^{ {{k}} }={{a}}^{?}$$',
    [var('a', '2..7'), var('k', '2..4')],
    [case('{{k}}n', [
        erreur('n+{{k}}', MSG_P7_ADD, 'Exposants additionnés'),
        erreur('n^{ {{k}} }', 'Tu as mis l\'exposant $n$ à la puissance {{k}} : c\'est la puissance '
               '${{a}}^n$ tout entière qui est élevée à la puissance {{k}}, et on multiplie les '
               'exposants.', 'Exposant élevé à la puissance'),
        erreur('{{k}}', 'Il manque la lettre $n$ : on multiplie l\'exposant $n$ par {{k}}.',
               'Lettre n oubliée'),
    ])],
    [
        'On utilise $(x^p)^q=x^{p \\times q}$ : les exposants se multiplient.',
        '$$\\left({{a}}^n\\right)^{ {{k}} }={{a}}^{n\\times{{k}} }={{a}}^{ ' + couleur('{{k}}n')
        + ' }$$',
    ],
    'Une puissance de puissance : que se passe-t-il pour les deux exposants ? Écris par exemple '
    '$(x^2)^3=x^2\\times x^2\\times x^2$.',
)

MSG_P7_SOMME = ('Tu as additionné les exposants comme pour un produit : ici on additionne des '
                'termes identiques, ce qui revient à les multiplier par leur nombre.')
P7_SOMME = variation(
    'Complète, pour tout entier $n$ :\n\n$${{a}}^n+{{a}}^n{{if:a>2|+{{a}}^n}}{{if:a>3|+{{a}}^n}}'
    '{{if:a>4|+{{a}}^n}}={{a}}^{?}$$',
    [var('a', '2..5')],
    [case('n+1', [
        erreur('{{a}}n', MSG_P7_SOMME, 'Exposants additionnés'),
        erreur('n+{{a}}', 'Le nombre de termes, {{a}}, multiplie la puissance : $x\\times x^n=x^{n + 1}$, '
               'l\'exposant n\'augmente que de $1$.', 'Exposant augmenté du nombre de termes'),
        erreur('n', 'Tu as gardé le même exposant : la somme de {{a}} termes égaux à ${{a}}^n$ '
               'vaut ${{a}}\\times{{a}}^n$, pas ${{a}}^n$.', 'Exposant inchangé'),
    ])],
    [
        '{{a}} termes égaux à ${{a}}^n$ : on les regroupe en un produit.',
        '$${{a}}^n+\\cdots+{{a}}^n={{a}}\\times{{a}}^n={{a}}^1\\times{{a}}^n={{a}}^{ '
        + couleur('n+1') + ' }$$',
    ],
    'Une somme de termes tous égaux est un produit : $x+x+x=3x$. Puis utilise '
    '$x^p\\times x^q=x^{p + q}$.',
)

MSG_P7_SIGNE = ('Attention au signe : retrancher $n-{{q}}$ revient à retrancher $n$ puis à ajouter '
                '${{q}}$.')
MSG_P7_BASE_FOIS = ('Tu as multiplié la base par l\'exposant : ${{a}}^{ {{eval:p+q}} }$ se calcule '
                    'en multipliant ${{a}}$ par lui-même ${{eval:p+q}}$ fois.')
MSG_P7_EXPOSANT = 'Tu as donné l\'exposant : il faut calculer la puissance ${{a}}^{ {{eval:p+q}} }$.'
P7_QUOTIENT = variation(
    'Calcule, pour tout entier $n$, sous la forme d\'un nombre entier :\n\n$$\\dfrac{ {{a}}^{n+{{p}} } }'
    '{ {{a}}^{n-{{q}} } }=?$$',
    [var('a', '2..4'), var('p', '1..3'), var('q', '1..3')],
    [case('{{eval:(a)^((p)+(q))}}', [
        erreur('{{eval:(a)^((p)-(q))}}', MSG_P7_SIGNE, 'Erreur de signe sur les exposants'),
        erreur('{{eval:(a)*((p)+(q))}}', MSG_P7_BASE_FOIS, 'Base multipliée par l\'exposant'),
        erreur('{{eval:(p)+(q)}}', MSG_P7_EXPOSANT, 'Exposant donné au lieu de la puissance'),
    ])],
    [
        'On utilise $\\dfrac{x^p}{x^q}=x^{p - q}$ : les exposants se soustraient.',
        '$$\\dfrac{ {{a}}^{n+{{p}} } }{ {{a}}^{n-{{q}} } }={{a}}^{(n+{{p}})-(n-{{q}})}={{a}}^{n+{{p}}-n+{{q}} }'
        '={{a}}^{ {{eval:p+q}} }=' + couleur('{{eval:(a)^((p)+(q))}}') + '$$',
    ],
    'Pour diviser deux puissances de même base, que fais-tu avec les exposants ? Retrancher une '
    'parenthèse change le signe de chaque terme.',
    ['(a)^((p)+(q)) <= 100'],
)

MSG_P7_PRODUIT = ('Les exposants ne se multiplient pas : pour multiplier (ou diviser) deux puissances '
                  'de même base, on additionne (ou on soustrait) les exposants.')
MSG_P7_OPERATION = ('Vérifie l\'opération sur les exposants : on les additionne pour un produit, on '
                    'les soustrait pour un quotient.')
MSG_P7_N_PLUS = ('L\'exposant $n$ est multiplié dans chaque puissance : il ne s\'additionne pas à '
                 'un nombre.')
SN2 = '{{if:s2==1|n|{{s2}}n}}'
P7_FORME = variation(
    'Écris l\'expression sous la forme d\'une puissance de ${{b}}$, c\'est-à-dire ${{b}}$ élevé à un exposant ($n$ est un entier).\n\n$$'
    + si('o==0', '{{eval:b^s1}}^n\\times{{eval:b^s2}}^n', '\\dfrac{ {{eval:b^s1}}^n }{ {{eval:b^s2}}^n }')
    + '=?$$',
    [var('b', '2|3'), var('o', '0..1'), var('s1', '2..3'), var('s2', '1..3'),
     var('r', 'eval:(s1)+(1-2*(o))*(s2)')],
    [case(si('r==1', '{{b}}^n', '{{b}}^{ {{r}}n }'), [
        erreur('{{b}}^{ {{eval:(s1)*(s2)}}n }', MSG_P7_PRODUIT, 'Exposants multipliés'),
        erreur('{{b}}^{ {{eval:(s1)+(2*(o)-1)*(s2)}}n }', MSG_P7_OPERATION,
               'Mauvaise opération sur les exposants'),
        erreur('{{b}}^{ n+{{r}} }', MSG_P7_N_PLUS, 'Exposant n additionné'),
    ], {'requiredForm': {'pattern': '{{b}}^u'}})],
    [
        'On écrit chaque nombre comme une puissance de ${{b}}$ : ${{eval:b^s1}}={{b}}^{ {{s1}} }$ '
        'et ${{eval:b^s2}}={{b}}^{ {{s2}} }$, donc ${{eval:b^s1}}^n=\\left({{b}}^{ {{s1}} }\\right)^n'
        '={{b}}^{ {{s1}}n }$ '+si('s2==1', ' ; ${{b}}^n$ a déjà la base ${{b}}$.', ' et ${{eval:b^s2}}^n={{b}}^{ {{s2}}n }$.'),
        '$$' + si('o==0', '{{b}}^{ {{s1}}n }\\times{{b}}^{ '+SN2+' }={{b}}^{ {{s1}}n+'+SN2+' }',
                  '\\dfrac{ {{b}}^{ {{s1}}n } }{ {{b}}^{ '+SN2+' } }={{b}}^{ {{s1}}n-'+SN2+' }')
        + '=' + couleur(si('r==1', '{{b}}^n', '{{b}}^{ {{r}}n }')) + '$$',
    ],
    'Écris d\'abord chaque nombre comme une puissance de ${{b}}$, puis utilise '
    '$(x^p)^n=x^{p \\times n}$ et les règles de calcul sur les puissances de même base.',
    ['(1-o)*5+(s1-s2) > 0', 's1 != s2'],
)

V7_PUI1 = {'a': 3, 'k': 2}
V7_PUI2 = {'a': 5, 'k': 4}
V7_SOM1 = {'a': 2}
V7_SOM2 = {'a': 5}
V7_QUO1 = {'a': 3, 'p': 2, 'q': 1}
V7_QUO2 = {'a': 2, 'p': 3, 'q': 2}
V7_FOR1 = {'b': 2, 'o': 0, 's1': 2, 's2': 1}
V7_FOR2 = {'b': 3, 'o': 1, 's1': 2, 's2': 1}
V7_FOR3 = {'b': 3, 'o': 1, 's1': 3, 's2': 2}
V7_FOR4 = {'b': 2, 'o': 0, 's1': 3, 's2': 2}

SPECS_P7 = [
    spec('(3ⁿ)² = 3^{2n} : exposant 2n', 0, V7_PUI1, 'correct', ['2n']),
    spec('(5ⁿ)⁴ : exposant 4n', 0, V7_PUI2, 'correct', ['4n']),
    spec('Erreur : (3ⁿ)² = 3^{n+2}', 0, V7_PUI1, 'incorrect', ['n+2']),
    spec('Erreur prévue : exposants additionnés (n + 2)', 0, V7_PUI1, 'incorrect', ['n+2'],
         MSG_P7_ADD),
    spec('Erreur prévue : n à la puissance 2', 0, V7_PUI1, 'incorrect', ['n^2'],
         'Tu as mis l\'exposant $n$ à la puissance 2 : c\'est la puissance $3^n$ tout entière qui '
         'est élevée à la puissance 2, et on multiplie les exposants.'),
    spec('Erreur prévue : lettre n oubliée', 0, V7_PUI1, 'incorrect', ['2'],
         'Il manque la lettre $n$ : on multiplie l\'exposant $n$ par 2.'),
    spec('2ⁿ + 2ⁿ = 2^{n+1}', 1, V7_SOM1, 'correct', ['n+1']),
    spec('5ⁿ + 5ⁿ + 5ⁿ + 5ⁿ + 5ⁿ = 5^{n+1}', 1, V7_SOM2, 'correct', ['n+1']),
    spec('Le même exposant, écrit 1 + n', 1, V7_SOM1, 'correct', ['1+n']),
    spec('Erreur : 2ⁿ + 2ⁿ = 4ⁿ lu 2^{2n}', 1, V7_SOM1, 'incorrect', ['2n']),
    spec('Erreur prévue : exposants additionnés (5n)', 1, V7_SOM2, 'incorrect', ['5n'],
         MSG_P7_SOMME),
    spec('Erreur prévue : n + 5', 1, V7_SOM2, 'incorrect', ['n+5'],
         'Le nombre de termes, 5, multiplie la puissance : $x\\times x^n=x^{n + 1}$, l\'exposant '
         'n\'augmente que de $1$.'),
    spec('Erreur prévue : exposant inchangé', 1, V7_SOM2, 'incorrect', ['n'],
         'Tu as gardé le même exposant : la somme de 5 termes égaux à $5^n$ vaut $5\\times5^n$, '
         'pas $5^n$.'),
    spec('3^{n+2} / 3^{n−1} = 3³ = 27', 2, V7_QUO1, 'correct', ['27']),
    spec('2^{n+3} / 2^{n−2} = 2⁵ = 32', 2, V7_QUO2, 'correct', ['32']),
    spec('Forme : 3³ non calculé', 2, V7_QUO1, 'bad_form', ['3^3']),
    spec('Erreur prévue : signe sur les exposants (3¹ = 3)', 2, V7_QUO1, 'incorrect', ['3'],
         'Attention au signe : retrancher $n - 1$ revient à retrancher $n$ puis à ajouter $1$.'),
    spec('Erreur prévue : base fois exposant (9)', 2, V7_QUO1, 'incorrect', ['9'],
         'Tu as multiplié la base par l\'exposant : $3^3$ se calcule en multipliant $3$ par '
         'lui-même $3$ fois.'),
    spec('Erreur prévue : exposant donné (3)', 2, {'a': 2, 'p': 1, 'q': 2}, 'incorrect', ['3'],
         'Tu as donné l\'exposant : il faut calculer la puissance $2^3$.'),
    spec('4ⁿ × 2ⁿ = 2^{3n} (puissance de 2)', 3, V7_FOR1, 'correct', ['2^{3n}']),
    spec('Même valeur sous une écriture non demandée : 8ⁿ, la puissance de 2 est exigée', 3,
         V7_FOR1, 'bad_form', ['8^n']),
    spec('9ⁿ / 3ⁿ = 3ⁿ', 3, V7_FOR2, 'correct', ['3^n']),
    spec('27ⁿ / 9ⁿ = 3ⁿ', 3, V7_FOR3, 'correct', ['3^n']),
    spec('Quotient non transformé en puissance de 3', 3, V7_FOR3, 'bad_form', ['\\frac{27^n}{9^n}']),
    spec('Erreur : 4ⁿ × 2ⁿ = 2^{n+3} (3ⁿ lu 3 + n)', 3, V7_FOR1, 'incorrect', ['2^{n+3}']),
    spec('Erreur : 9ⁿ / 3ⁿ = 3^{n+1} (n + 2 − 1)', 3, V7_FOR2, 'incorrect', ['3^{n+1}']),
    spec('Erreur prévue : exposants multipliés (2^{4n})', 3, V7_FOR4, 'incorrect', ['2^{6n}'],
         MSG_P7_PRODUIT),
]

if __name__ == '__main__':
    ajouter('d8b9e814', [P1_RAPPORT, P1_PUISSANCES], SPECS_P1)
    ajouter('9660771f', [P2_DIFF], SPECS_P2)
    ajouter('51f08367', [P3_RANGER, P3_COMPARER], SPECS_P3)
    ajouter('aece0612', [P4_EGALITES], SPECS_P4)
    ajouter('3e4a8f6c', [P5_FRACTION_DE], SPECS_P5)
    ajouter('46b95c39', [P6_MENSUALITES], SPECS_P6)
    ajouter('777c5d31', [P7_PUISSANCE, P7_SOMME, P7_QUOTIENT, P7_FORME], SPECS_P7)
