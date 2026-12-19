"""Écrit les 4 modèles du lot 9 « statistique » des maths complémentaires de Terminale dans
scripts/questions/tcomp-9-statistique/.

Phase 0 validée par David le 2026-12-12 (« je valide », § 17 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                              | Niveau |
| S1 | TCOMP-201 | Ensembles > Cardinal et produit cartésien > produit cartésien     | 1      |
| S2 | TCOMP-202 | Statistiques > Indicateurs > déciles et rapport interdécile        | 2      |
| S3 | TCOMP-331 | Statistiques > Indicateurs > déciles et rapport interdécile        | 2      |
| S4 | TCOMP-327 | Statistiques > Statistique à deux variables > ajustement affine    | 3      |

Décisions : L39 un modèle par point ; L40 S1 = la notion seule, sans dénombrement (ltc-9) ni
« appartient à A × B » (330, db8b5dc8) ; L41 S2 = convention des quartiles (ltc-5), 25 valeurs → rang 3,
lecture sur le polygone seulement quand 10 % et 90 % tombent sur un sommet ; L42 S3 = D9 / D1 calculé et
interprété, distracteur D9 − D1, deux séries comparées ; L43 S4 = calculatrice, tableur, calcul avec les
formules en Σ données (sans « covariance »), b par le point moyen ; ni Mayer ni jugé, r jamais calculé.
Aucune valeur décimale dans les messages d'erreur (piège du lot 6).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-9-statistique.py scripts/questions/tcomp-9-statistique
"""
import json
import os
import sys

DOSSIER = sys.argv[1]


def spec(desc, vi, variables, answers, status, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in variables.items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(nom, noeud, point, title, description, level, variations, specs, delay=60, options=None):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': {'blankDefaults': {'acceptDecimal': True}},
         'variations': variations}
    if options:
        m['options'] = options
    if specs:
        m['testSpecs'] = specs
    return nom, m


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(answer, *erreurs):
    b = {'expectedAnswer': answer}
    if erreurs:
        b['expectedErrors'] = list(erreurs)
    return b


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables, 'blanks': blanks,
         'correction': {'steps': steps}, 'hint': hint}
    if conditions:
        v['conditions'] = conditions
    return v


def col(x):
    return '\\textcolor{{{color:primary.0}}}{' + x + '}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(*options):
    """Bloc choix : la bonne réponse en premier (case « 0 ») ; l'écran mélange."""
    return bloc('choix', *['- ' + o for o in options])


def t(*parties):
    """n-uplet affiché : (a ; b ; c)."""
    return '(' + '\\,;'.join(parties) + ')'


def selon(nom, *textes):
    """{{if:nom==0|…|{{if:nom==1|…|…}}}} : un texte par valeur 0, 1, 2… de la variable."""
    if len(textes) == 1:
        return textes[0]
    return '{{if:' + nom + '==0|' + textes[0] + '|' + selon_suite(nom, 1, textes[1:]) + '}}'


def selon_suite(nom, k, textes):
    if len(textes) == 1:
        return textes[0]
    return '{{if:' + nom + '==' + str(k) + '|' + textes[0] + '|' + selon_suite(nom, k + 1, textes[1:]) + '}}'


def ind(expr, k):
    """Indicatrice « expr vaut k » pour eval (qui ne connaît pas ==)."""
    return '(1-min(abs(' + expr + '-' + str(k) + '),1))'


MODELES = []
PRODUIT = 'Ensembles > Cardinal et produit cartésien > produit cartésien'
DECILES = 'Statistiques > Indicateurs > déciles et rapport interdécile'
AJUSTEMENT = 'Statistiques > Statistique à deux variables > ajustement affine'
KE = '~\\text{k€}'

# --- S1, TCOMP-201 : couples, triplets, n-uplets -----------------------------------------------------

# Trois n-uplets à valeurs répétées : longueur 3, 4, 5 (t = 0, 1, 2).
UPLETS = [t('{{a}}', '{{b}}', '{{a}}'), t('{{a}}', '{{b}}', '{{b}}', '{{c}}'),
          t('{{a}}', '{{b}}', '{{c}}', '{{a}}', '{{b}}')]
M_DISTINCTES = 'Tu as compté les valeurs différentes : dans un n-uplet, chaque composante compte, même répétée.'
V201_COMPTER = variation(
    'Combien de composantes compte le n-uplet $' + selon('t', *UPLETS) + '$ ?\n\n$?$ composantes',
    [var('t', '0..2'), var('a', '1..9'), var('b', '1..9'), var('c', '1..9')],
    [case('{{eval:t+3}}', erreur('{{eval:2+min(t,1)}}', M_DISTINCTES, 'Valeurs distinctes'))],
    ['Les composantes se comptent une à une, dans l\'ordre, même quand une valeur revient.',
     '$' + selon('t', *UPLETS) + '$ a ' + '$' + col('{{eval:t+3}}') + '$ composantes : c\'est un'
     + selon('t', ' triplet.', ' 4-uplet.', ' 5-uplet.')],
    'Compte les nombres écrits entre les parenthèses, y compris ceux qui se répètent.',
    ['a != b', 'b != c', 'a != c'])

M_RANG = 'Compte les composantes à partir de la gauche : la première est celle écrite juste après la parenthèse.'
V201_COMPOSANTE = variation(
    'On considère le 4-uplet $' + t('{{a}}', '{{b}}', '{{c}}', '{{d}}') + '$.\n\nQuelle est sa '
    + selon('k', 'première', 'deuxième', 'troisième', 'quatrième') + ' composante ?\n\n$?$',
    [var('k', '0..3'), var('a', '1..9'), var('b', '1..9'), var('c', '1..9'), var('d', '1..9')],
    [case('{{eval:a*' + ind('k', 0) + '+b*' + ind('k', 1) + '+c*' + ind('k', 2) + '+d*' + ind('k', 3) + '}}',
          erreur('{{eval:d*' + ind('k', 0) + '+c*' + ind('k', 1) + '+b*' + ind('k', 2) + '+a*' + ind('k', 3) + '}}',
                 M_RANG, 'Compté de la droite'))],
    ['Les composantes d\'un n-uplet sont rangées dans l\'ordre, de gauche à droite.',
     'La ' + selon('k', 'première', 'deuxième', 'troisième', 'quatrième') + ' composante est $'
     + col('{{eval:a*' + ind('k', 0) + '+b*' + ind('k', 1) + '+c*' + ind('k', 2) + '+d*' + ind('k', 3) + '}}')
     + '$.'],
    'Lis les composantes de gauche à droite et compte-les.',
    ['a != b', 'a != c', 'a != d', 'b != c', 'b != d', 'c != d'])

V201_ORDRE = variation(
    'Les couples $' + t('{{a}}', '{{b}}') + '$ et $' + t('{{b}}', '{{a}}') + '$ sont-ils égaux ?\n\n'
    + choix('Non : dans un couple, l\'ordre des composantes compte.',
            'Oui : ils contiennent les mêmes nombres.',
            'Oui, car ${{a}}+{{b}}={{b}}+{{a}}$.',
            'On ne peut pas le savoir.'),
    [var('a', '1..9'), var('b', '1..9')], [case('0')],
    ['Deux couples sont égaux lorsqu\'ils ont la même première composante **et** la même deuxième composante.',
     'Ici, les premières composantes sont ${{a}}$ et ${{b}}$, différentes : les couples sont '
     + '$' + col('\\text{différents}') + '$. C\'est ce qui distingue un couple d\'un ensemble à deux éléments.'],
    'Compare les premières composantes des deux couples.',
    ['a != b'])

V201_REPETITION = variation(
    'Que peut-on dire du triplet $' + t('{{a}}', '{{a}}', '{{b}}') + '$ et de l\'ensemble $\\{ {{a}}\\,;{{b}} \\}$ ?\n\n'
    + choix('Le triplet a trois composantes, l\'ensemble a deux éléments : ce n\'est pas le même objet.',
            'Ils sont égaux : ils contiennent les mêmes nombres.',
            'Le triplet est mal écrit : une valeur ne peut pas se répéter.',
            'L\'ensemble est mal écrit : il faut répéter ${{a}}$.'),
    [var('a', '1..9'), var('b', '1..9')], [case('0')],
    ['Dans un n-uplet, une valeur peut se répéter et l\'ordre compte ; dans un ensemble, chaque élément n\'est écrit'
     ' qu\'une fois et l\'ordre ne compte pas.',
     '$' + t('{{a}}', '{{a}}', '{{b}}') + '$ a ' + '$' + col('3') + '$ composantes, $\\{ {{a}}\\,;{{b}} \\}$ a $2$'
     ' éléments.'],
    'Un ensemble peut-il contenir deux fois le même élément ? Et un n-uplet ?',
    ['a != b'])

V201_SITUATION = variation(
    'On lance un dé trois fois de suite. On obtient ${{a}}$, puis ${{b}}$, puis ${{c}}$.\n\n'
    'Quel objet décrit ce résultat ?\n\n'
    + choix('Le triplet $' + t('{{a}}', '{{b}}', '{{c}}') + '$',
            'Le triplet $' + t('{{c}}', '{{b}}', '{{a}}') + '$',
            'L\'ensemble $\\{ {{a}}\\,;{{b}}\\,;{{c}} \\}$',
            'Le nombre ${{eval:a+b+c}}$'),
    [var('a', '1..6'), var('b', '1..6'), var('c', '1..6')], [case('0')],
    ['Le résultat garde l\'ordre des lancers : premier lancer, deuxième, troisième.',
     'C\'est le triplet $' + col(t('{{a}}', '{{b}}', '{{c}}')) + '$. Un ensemble perdrait l\'ordre, une somme'
     ' perdrait les résultats.'],
    'Faut-il garder l\'ordre des lancers ?',
    ['a != b', 'b != c', 'a != c'])

NOMS = ['un couple', 'un triplet', 'un 4-uplet (ou quadruplet)']
V201_NOM = variation(
    'Comment appelle-t-on $' + selon('n', t('{{a}}', '{{b}}'), t('{{a}}', '{{b}}', '{{c}}'),
                                     t('{{a}}', '{{b}}', '{{c}}', '{{d}}')) + '$ ?\n\n'
    + choix(selon('n', *NOMS), selon('n', NOMS[1], NOMS[2], NOMS[0]), selon('n', NOMS[2], NOMS[0], NOMS[1]),
            'un intervalle'),
    [var('n', '0..2'), var('a', '1..9'), var('b', '1..9'), var('c', '1..9'), var('d', '1..9')], [case('0')],
    ['Un n-uplet à $2$ composantes est un couple, à $3$ un triplet, à $4$ un 4-uplet (quadruplet).',
     'Ici il y a ${{eval:n+2}}$ composantes : c\'est $' + col('\\text{' + selon('n', *NOMS) + '}') + '$.'],
    'Compte les composantes.')

MODELES.append(modele(
    '01-couples-triplets-n-uplets', PRODUIT, 'TCOMP-201',
    'Couples, triplets, n-uplets',
    'Nombre de composantes (case), k-ième composante (case), l\'ordre compte (choix), n-uplet et ensemble (choix), triplet d\'une situation (choix), couple, triplet ou 4-uplet (choix)',
    1, [V201_COMPTER, V201_COMPOSANTE, V201_ORDRE, V201_REPETITION, V201_SITUATION, V201_NOM],
    [spec('Triplet (3 ; 5 ; 3) : 3', 0, {'t': 0, 'a': 3, 'b': 5, 'c': 1}, '3', 'correct'),
     spec('Erreur : valeurs distinctes (2)', 0, {'t': 0, 'a': 3, 'b': 5, 'c': 1}, '2', 'incorrect', M_DISTINCTES),
     spec('5-uplet : 5', 0, {'t': 2, 'a': 3, 'b': 5, 'c': 1}, '5', 'correct'),
     spec('Erreur : 5-uplet, valeurs distinctes (3)', 0, {'t': 2, 'a': 3, 'b': 5, 'c': 1}, '3', 'incorrect', M_DISTINCTES),
     spec('Troisième composante de (2 ; 7 ; 4 ; 9) : 4', 1, {'k': 2, 'a': 2, 'b': 7, 'c': 4, 'd': 9}, '4', 'correct'),
     spec('Erreur : comptée de la droite (7)', 1, {'k': 2, 'a': 2, 'b': 7, 'c': 4, 'd': 9}, '7', 'incorrect', M_RANG),
     spec('Première composante : 2', 1, {'k': 0, 'a': 2, 'b': 7, 'c': 4, 'd': 9}, '2', 'correct'),
     spec('Choix : l\'ordre compte', 2, {'a': 2, 'b': 5}, '0', 'correct'),
     spec('Choix : mêmes nombres', 2, {'a': 2, 'b': 5}, '1', 'incorrect'),
     spec('Choix : pas le même objet', 3, {'a': 2, 'b': 5}, '0', 'correct'),
     spec('Choix : égaux', 3, {'a': 2, 'b': 5}, '1', 'incorrect'),
     spec('Choix : triplet dans l\'ordre', 4, {'a': 2, 'b': 5, 'c': 3}, '0', 'correct'),
     spec('Choix : ensemble', 4, {'a': 2, 'b': 5, 'c': 3}, '2', 'incorrect'),
     spec('Choix : triplet (n = 1)', 5, {'n': 1, 'a': 2, 'b': 5, 'c': 3, 'd': 1}, '0', 'correct'),
     spec('Choix : 4-uplet pour un triplet', 5, {'n': 1, 'a': 2, 'b': 5, 'c': 3, 'd': 1}, '1', 'incorrect')]))

# --- S2, TCOMP-202 : déciles ----------------------------------------------------------------------------


def serie_croissante(n, depart='10..14', pas='1..4'):
    """Variables v1 < v2 < … < vn : départ puis écarts tirés."""
    vs = [var('v1', depart)]
    for k in range(1, n):
        vs.append(var('d' + str(k), pas))
    for k in range(2, n + 1):
        vs.append(var('v' + str(k), 'eval:v' + str(k - 1) + '+d' + str(k - 1)))
    return vs


def liste(rangs):
    return ' ; '.join('${{v' + str(r) + '}}$' for r in rangs)


V202_DEFINITION = variation(
    'Le **premier décile** $D_1$ d\'une série statistique est :\n\n'
    + choix('la plus petite valeur de la série telle qu\'au moins $10\\,\\%$ des valeurs lui soient inférieures ou'
            ' égales ;',
            'la moyenne des $10\\,\\%$ plus petites valeurs ;',
            'la plus petite valeur telle qu\'au moins $10\\,\\%$ des valeurs lui soient supérieures ou égales ;',
            '$10\\,\\%$ de la plus grande valeur de la série.'),
    [], [case('0')],
    ['On range la série dans l\'ordre croissant, comme pour la médiane et les quartiles.',
     '$D_1$ est ' + '$' + col('\\text{la plus petite valeur dépassée ou atteinte par au moins }10\\,\\%') + '$'
     ' des valeurs ; de même, $D_9$ est la plus petite valeur telle qu\'au moins $90\\,\\%$ des valeurs lui soient'
     ' inférieures ou égales.'],
    'Le premier quartile se définit avec $25\\,\\%$ : remplace $25\\,\\%$ par $10\\,\\%$.')

M_D1_RANG = 'Tu as donné le rang : le décile est la valeur placée à ce rang dans la série rangée.'
M_D1_PREMIERE = 'C\'est la plus petite valeur : elle ne regroupe pas encore 10 % des valeurs de la série.'
M_D9_HAUT = 'Le rang de D9 se compte depuis la plus petite valeur : c\'est 90 % de l\'effectif total.'
M_D9_RANG = 'Tu as donné le rang : le décile D9 est la valeur placée à ce rang dans la série rangée.'
V202_VINGT = variation(
    'Voici les revenus annuels, en milliers d\'euros, de $20$ personnes, rangés dans l\'ordre croissant :\n\n'
    + liste(range(1, 21)) + '.\n\nDétermine le premier décile $D_1$ et le neuvième décile $D_9$.\n\n'
    '$D_1=?' + KE + '$ et $D_9=?' + KE + '$',
    serie_croissante(20),
    [case('{{v2}}', erreur('2', M_D1_RANG, 'Rang'), erreur('{{v1}}', M_D1_PREMIERE, 'Première valeur')),
     case('{{v18}}', erreur('{{v19}}', M_D9_HAUT, 'Compté depuis le haut'), erreur('18', M_D9_RANG, 'Rang'))],
    ['$10\\,\\%$ de $20$ font $2$ : $D_1$ est la $2^\\text{e}$ valeur. $90\\,\\%$ de $20$ font $18$ : $D_9$ est'
     ' la $18^\\text{e}$ valeur.',
     '$D_1=' + col('{{v2}}') + KE + '$ et $D_9=' + col('{{v18}}') + KE + '$.'],
    'Calcule $10\\,\\%$ et $90\\,\\%$ de l\'effectif : ce sont les rangs des deux déciles.')

# Ordre d'affichage de 25 valeurs (rangs), sans le 3e ni le 23e à leur place.
PERM25 = [14, 3, 21, 7, 25, 1, 18, 10, 23, 5, 16, 12, 2, 20, 9, 24, 6, 13, 22, 4, 17, 11, 19, 8, 15]
M_D1_TRONQUE = '10 % de 25 ne tombe pas juste : on prend le rang entier suivant, pour atteindre au moins 10 %.'
M_NON_RANGE = 'Range d\'abord la série dans l\'ordre croissant : le rang se compte dans la série rangée.'
M_D9_TRONQUE = '90 % de 25 ne tombe pas juste : on prend le rang entier suivant, pour atteindre au moins 90 %.'
V202_VINGT_CINQ = variation(
    'Voici les salaires annuels, en milliers d\'euros, des $25$ salariés d\'une entreprise :\n\n'
    + liste(PERM25) + '.\n\nDétermine le premier décile $D_1$ et le neuvième décile $D_9$.\n\n'
    '$D_1=?' + KE + '$ et $D_9=?' + KE + '$',
    serie_croissante(25, '16..20', '1..3'),
    [case('{{v3}}', erreur('{{v2}}', M_D1_TRONQUE, 'Rang 2'), erreur('{{v21}}', M_NON_RANGE, 'Série non rangée')),
     case('{{v23}}', erreur('{{v22}}', M_D9_TRONQUE, 'Rang 22'), erreur('{{v19}}', M_NON_RANGE, 'Série non rangée'))],
    ['On range la série : ' + liste(range(1, 26)) + '.',
     '$10\\,\\%$ de $25$ font $2{,}5$ : on prend la $3^\\text{e}$ valeur. $90\\,\\%$ de $25$ font $22{,}5$ : on'
     ' prend la $23^\\text{e}$ valeur.',
     '$D_1=' + col('{{v3}}') + KE + '$ et $D_9=' + col('{{v23}}') + KE + '$.'],
    'Range d\'abord la série. $10\\,\\%$ de $25$ ne tombe pas juste : faut-il arrondir au rang inférieur ou'
    ' supérieur pour atteindre au moins $10\\,\\%$ ?')

# Tableau de 50 salariés : D1 = x2 (n1 < 5 ⩽ n1 + n2), D9 = x5 (ECC4 < 45 ⩽ ECC5).
M_TAB_EFF = 'Tu as donné un effectif : le décile est une valeur du caractère, lue sur la première ligne.'
M_TAB_X1 = 'L\'effectif cumulé de cette valeur n\'atteint pas encore 10 % des 50 salariés.'
M_TAB_X6 = 'Cherche la plus petite valeur dont l\'effectif cumulé atteint 90 % de 50, soit 45.'
V202_TABLEAU = variation(
    'Dans une entreprise de $50$ salariés, on a relevé le salaire annuel, en milliers d\'euros.\n\n'
    '| Salaire (k€) | ${{x1}}$ | ${{x2}}$ | ${{x3}}$ | ${{x4}}$ | ${{x5}}$ | ${{x6}}$ |\n'
    '|---|---|---|---|---|---|---|\n'
    '| Effectif | ${{n1}}$ | ${{n2}}$ | ${{n3}}$ | ${{n4}}$ | ${{n5}}$ | ${{n6}}$ |\n'
    '| Effectif cumulé croissant | ${{n1}}$ | ${{eval:n1+n2}}$ | ${{eval:n1+n2+n3}}$ | ${{eval:50-n5-n6}}$ |'
    ' ${{eval:50-n6}}$ | $50$ |\n\n'
    'Détermine le premier décile $D_1$ et le neuvième décile $D_9$ des salaires.\n\n'
    '$D_1=?' + KE + '$ et $D_9=?' + KE + '$',
    [var('x1', '18..22'), var('p2', '2..4'), var('p3', '2..4'), var('p4', '3..6'), var('p5', '4..8'),
     var('p6', '8..15'), var('x2', 'eval:x1+p2'), var('x3', 'eval:x2+p3'), var('x4', 'eval:x3+p4'),
     var('x5', 'eval:x4+p5'), var('x6', 'eval:x5+p6'),
     var('n1', '2..4'), var('n2', '5..9'), var('n5', '4..8'), var('n6', '2..4'), var('n3', '12..18'),
     var('n4', 'eval:50-n1-n2-n3-n5-n6')],
    [case('{{x2}}', erreur('5', M_TAB_EFF, 'Effectif'), erreur('{{x1}}', M_TAB_X1, 'Première valeur')),
     case('{{x5}}', erreur('45', M_TAB_EFF, 'Effectif'), erreur('{{x6}}', M_TAB_X6, 'Dernière valeur'))],
    ['$10\\,\\%$ de $50$ font $5$ : $D_1$ est la première valeur dont l\'effectif cumulé atteint $5$ ;'
     ' $90\\,\\%$ de $50$ font $45$ : $D_9$ est la première valeur dont l\'effectif cumulé atteint $45$.',
     'Effectifs cumulés : ${{n1}}<5\\leqslant {{eval:n1+n2}}$, donc $D_1=' + col('{{x2}}') + KE + '$ ;'
     ' ${{eval:50-n5-n6}}<45\\leqslant {{eval:50-n6}}$, donc $D_9=' + col('{{x5}}') + KE + '$.'],
    'Calcule $10\\,\\%$ et $90\\,\\%$ de $50$, puis cherche-les dans la ligne des effectifs cumulés.',
    ['n4 >= 8', 'x5 != 45', 'x6 != 45'])

# Polygone de 100 salariés, 6 classes de largeur h depuis x0 (k€). Effectifs cumulés C1…C5 :
# p = 1 : C1 = 10 ; p = 2 : C1 = a, C2 = 10. q = 1 : C5 = 90 ; q = 2 : C4 = 90, C5 = 90 + b.
# D1 = x0 + p·h et D9 = x0 + (6 − q)·h : 10 % et 90 % tombent sur un sommet du polygone.
POLY_VARS = [var('x0', '10..14'), var('h', '2|4|5'), var('p', '1..2'), var('q', '1..2'),
             var('a', '3..7'), var('b', '3..7'), var('u', '2..5'), var('w', '2..5'), var('m', '6..14'),
             var('c1', 'eval:10*(2-p)+a*(p-1)'), var('c2', 'eval:10+5*u*(2-p)'),
             var('c4', 'eval:90-5*w*(2-q)'), var('c5', 'eval:90+b*(q-1)'), var('c3', 'eval:5*m'),
             var('dun', 'eval:x0+p*h'), var('dneuf', 'eval:x0+(6-q)*h')]
POLY_CONDITIONS = ['c3 > c2', 'c4 > c3']


def polygone():
    lignes = ['axes: Revenu annuel (k€) ; Fréquence cumulée']
    bornes = ['{{eval:x0+' + str(k) + '*h}}' for k in range(7)]
    cumuls = ['0', 'c1', 'c2', 'c3', 'c4', 'c5', '100']
    for k in range(6):
        eff = '{{c1}}' if k == 0 else '{{eval:' + cumuls[k + 1] + '-' + cumuls[k] + '}}'
        lignes.append('[' + bornes[k] + ' ; ' + bornes[k + 1] + '[ = ' + eff)
    lignes.append('description: Polygone des fréquences cumulées croissantes de six classes de revenus.')
    return bloc('frequences-cumulees', *lignes)


M_POLY_FREQ = 'Tu as donné une fréquence : le décile se lit en abscisse, sous le point d\'ordonnée 10 %.'
M_POLY_FREQ9 = 'Tu as donné une fréquence : le décile se lit en abscisse, sous le point d\'ordonnée 90 %.'
V202_POLYGONE = variation(
    'On a relevé le revenu annuel, en milliers d\'euros, de $100$ ménages. Voici le polygone des fréquences'
    ' cumulées croissantes.\n\n' + polygone() + '\n\n'
    'Lis le premier décile $D_1$ et le neuvième décile $D_9$ des revenus.\n\n'
    '$D_1=?' + KE + '$ et $D_9=?' + KE + '$',
    POLY_VARS,
    [case('{{dun}}', erreur('10', M_POLY_FREQ, 'Fréquence')),
     case('{{dneuf}}', erreur('90', M_POLY_FREQ9, 'Fréquence'))],
    ['$D_1$ est l\'abscisse du point du polygone d\'ordonnée $10\\,\\%$, $D_9$ celle du point d\'ordonnée'
     ' $90\\,\\%$.',
     'Ici ces points sont des sommets du polygone : $D_1=' + col('{{dun}}') + KE + '$ et $D_9='
     + col('{{dneuf}}') + KE + '$.'],
    'Repère sur l\'axe vertical $10\\,\\%$ et $90\\,\\%$, puis descends jusqu\'à l\'axe horizontal.',
    POLY_CONDITIONS)

V202_INTERPRETER = variation(
    'Dans une région, le neuvième décile des revenus annuels des ménages est $D_9={{d}}' + KE + '$.\n\n'
    'Que signifie ce nombre ?\n\n'
    + choix('Au moins $90\\,\\%$ des ménages ont un revenu inférieur ou égal à ${{d}}' + KE + '$.',
            'Au moins $90\\,\\%$ des ménages ont un revenu supérieur ou égal à ${{d}}' + KE + '$.',
            'Le revenu moyen des ménages est ${{d}}' + KE + '$.',
            'Au moins $10\\,\\%$ des ménages ont un revenu inférieur ou égal à ${{d}}' + KE + '$.'),
    [var('d', '45..80')], [case('0')],
    ['$D_9$ est la plus petite valeur telle qu\'au moins $90\\,\\%$ des valeurs lui soient inférieures ou égales.',
     'Donc au moins $90\\,\\%$ des ménages ont un revenu d\'au plus $' + col('{{d}}') + KE + '$ ;'
     ' les $10\\,\\%$ les plus aisés ont au moins ${{d}}' + KE + '$.'],
    '$D_9$ : « 9 » comme $90\\,\\%$ des valeurs, en dessous ou au niveau de $D_9$.')

MODELES.append(modele(
    '02-deciles', DECILES, 'TCOMP-202',
    'Déterminer les déciles D1 et D9',
    'Définition (choix), 20 valeurs rangées (cases), 25 valeurs non rangées, rang 3 et 23 (cases), tableau d\'effectifs cumulés (cases), lecture sur le polygone des fréquences cumulées (cases), interpréter D9 (choix)',
    2, [V202_DEFINITION, V202_VINGT, V202_VINGT_CINQ, V202_TABLEAU, V202_POLYGONE, V202_INTERPRETER], None,
    delay=120))

# --- S3, TCOMP-331 : rapport interdécile ---------------------------------------------------------------

V331_DEFINITION = variation(
    'Le **rapport interdécile** d\'une série statistique est :\n\n'
    + choix('$\\dfrac{D_9}{D_1}$', '$D_9-D_1$', '$\\dfrac{D_1}{D_9}$', '$\\dfrac{Q_3}{Q_1}$'),
    [], [case('0')],
    ['Le rapport interdécile compare le haut et le bas de la série par un **quotient**.',
     'C\'est $' + col('\\dfrac{D_9}{D_1}') + '$, toujours supérieur ou égal à $1$. La différence $D_9-D_1$ est'
     ' l\'écart interdécile.'],
    '« Rapport » : on divise. Lequel des deux déciles est le plus grand ?')

M_RAP_ECART = 'Tu as calculé l\'écart D9 − D1 : le rapport interdécile est le quotient D9 / D1.'
M_RAP_INVERSE = 'Tu as calculé D1 / D9 : le rapport interdécile met D9 au numérateur, il est supérieur à 1.'
V331_CALCUL = variation(
    'Dans un pays, les revenus annuels des ménages ont pour premier décile $D_1={{d1}}' + KE + '$ et pour'
    ' neuvième décile $D_9={{d9}}' + KE + '$.\n\nCalcule le rapport interdécile.\n\n$?$',
    [var('d1', '10|12|14|16|18'), var('r', '25|30|35|40|45'), var('d9', 'eval:d1*r/10')],
    [case('{{eval:r/10;d}}', erreur('{{eval:d9-d1}}', M_RAP_ECART, 'Écart'),
          erreur('{{eval:d1/d9;d}}', M_RAP_INVERSE, 'Inverse'))],
    ['Le rapport interdécile est $\\dfrac{D_9}{D_1}$.',
     '$\\dfrac{ {{d9}} }{ {{d1}} }=' + col('{{eval:r/10;d}}') + '$ : le seuil des $10\\,\\%$ les plus aisés est'
     ' ${{eval:r/10;d}}$ fois celui des $10\\,\\%$ les plus modestes.'],
    'Divise $D_9$ par $D_1$.')

V331_INTERPRETER = variation(
    'Dans une ville, le rapport interdécile des revenus des ménages vaut ${{r}}$.\n\nQue signifie-t-il ?\n\n'
    + choix('Le revenu à partir duquel on fait partie des $10\\,\\%$ les plus aisés est ${{r}}$ fois le revenu'
            ' jusqu\'auquel on fait partie des $10\\,\\%$ les plus modestes.',
            'Les $10\\,\\%$ les plus aisés gagnent en moyenne ${{r}}$ fois plus que la moyenne de la ville.',
            'L\'écart entre $D_9$ et $D_1$ est de ${{r}}' + KE + '$.',
            '$90\\,\\%$ des ménages gagnent ${{r}}$ fois plus que les $10\\,\\%$ restants.'),
    [var('r', '2..5')], [case('0')],
    ['$\\dfrac{D_9}{D_1}={{r}}$ signifie $D_9={{r}}\\times D_1$.',
     '$D_1$ est le plus haut revenu des $10\\,\\%$ les plus modestes, $D_9$ le seuil des $10\\,\\%$ les plus'
     ' aisés : ' + '$' + col('D_9={{r}}\\times D_1') + '$. Il ne dit rien des moyennes.'],
    'Écris l\'égalité $\\dfrac{D_9}{D_1}={{r}}$ autrement, puis rappelle-toi ce que sont $D_1$ et $D_9$.')

# Deux pays : le pays le plus inégalitaire au sens du rapport a le plus petit écart D9 − D1.
# Pays U : D1 = a, D9 = ru·a (ru = 4 ou 5) ; pays V : D1 = b, D9 = 3b, avec 2b > (ru − 1)·a.
# s = 0 : U est le pays A ; s = 1 : U est le pays B.
V331_COMPARER = variation(
    'On compare les revenus annuels des ménages de deux pays, en milliers d\'euros.\n\n'
    '| | $D_1$ | $D_9$ |\n|---|---|---|\n'
    '| Pays A | ${{if:s==0|{{a}}|{{b}}}}$ | ${{if:s==0|{{eval:ru*a}}|{{eval:3*b}}}}$ |\n'
    '| Pays B | ${{if:s==0|{{b}}|{{a}}}}$ | ${{if:s==0|{{eval:3*b}}|{{eval:ru*a}}}}$ |\n\n'
    'Au sens du rapport interdécile, quel pays a les revenus les plus inégalement répartis ?\n\n'
    + choix('{{if:s==0|Le pays A|Le pays B}}', '{{if:s==0|Le pays B|Le pays A}}',
            'Les deux pays, autant l\'un que l\'autre.', 'On ne peut pas comparer sans les moyennes.'),
    [var('s', '0..1'), var('ru', '4..5'), var('a', '8..12'), var('g', '1..5'),
     var('b', 'eval:floor((ru-1)*a/2)+g')],
    [case('0')],
    ['On calcule le rapport $\\dfrac{D_9}{D_1}$ de chaque pays.',
     'Un pays a un rapport de ${{ru}}$, l\'autre de $3$ : le plus inégalitaire est '
     + '$' + col('\\text{{{if:s==0|le pays A|le pays B}}}') + '$, même si son écart $D_9-D_1$ est le plus petit.'],
    'Calcule $\\dfrac{D_9}{D_1}$ pour chaque pays et compare.')

M_RP_FREQ = 'Tu as donné une fréquence : le décile se lit en abscisse, sous le point d\'ordonnée 10 %.'
M_RP_ECART = 'Tu as calculé l\'écart D9 − D1 : le rapport interdécile est le quotient D9 / D1.'
V331_POLYGONE = variation(
    'On a relevé le revenu annuel, en milliers d\'euros, de $100$ ménages. Voici le polygone des fréquences'
    ' cumulées croissantes.\n\n' + polygone() + '\n\n'
    'Lis $D_1$ et $D_9$, puis calcule le rapport interdécile, arrondi au dixième.\n\n'
    '$D_1=?' + KE + '$, $D_9=?' + KE + '$ et $\\dfrac{D_9}{D_1}\\approx ?$',
    POLY_VARS,
    [case('{{dun}}', erreur('10', M_RP_FREQ, 'Fréquence')),
     case('{{dneuf}}'),
     case('{{eval:round(10*dneuf/dun)/10;d}}', erreur('{{eval:dneuf-dun}}', M_RP_ECART, 'Écart'))],
    ['$D_1$ et $D_9$ sont les abscisses des sommets d\'ordonnées $10\\,\\%$ et $90\\,\\%$ : $D_1={{dun}}' + KE
     + '$ et $D_9={{dneuf}}' + KE + '$.',
     '$\\dfrac{D_9}{D_1}=\\dfrac{ {{dneuf}} }{ {{dun}} }\\approx' + col('{{eval:round(10*dneuf/dun)/10;d}}') + '$.'],
    'Lis d\'abord les deux déciles sur le polygone, puis divise $D_9$ par $D_1$.',
    POLY_CONDITIONS + ['mod(20*dneuf, 2*dun) != dun'])

MODELES.append(modele(
    '03-rapport-interdecile', DECILES, 'TCOMP-331',
    'Le rapport interdécile D9 / D1',
    'Définition (choix), D9 / D1 calculé (case), interpréter le rapport (choix), deux pays comparés (choix), déciles lus sur un polygone puis rapport (cases)',
    2, [V331_DEFINITION, V331_CALCUL, V331_INTERPRETER, V331_COMPARER, V331_POLYGONE], None, delay=90))

# --- S4, TCOMP-327 : droite de régression ----------------------------------------------------------------

M_CALC_TRONQUE = 'Tu as tronqué : pour arrondir au centième, regarde le chiffre des millièmes.'
V327_CALCULATRICE = variation(
    'Pour une série statistique à deux variables, la calculatrice affiche les coefficients de la droite des'
    ' moindres carrés $y=ax+b$ :\n\n$a={{eval:A/10000;d}}$ et $b={{eval:B/10000;d}}$.\n\n'
    'Donne l\'équation de cette droite, coefficients arrondis au centième.\n\n$y=?\\,x+?$',
    [var('A', '15001..49999'), var('B', '50001..199999')],
    [case('{{eval:round(A/100)/100;d}}', erreur('{{eval:floor(A/100)/100;d}}', M_CALC_TRONQUE, 'Troncature')),
     case('{{eval:round(B/100)/100;d}}')],
    ['La calculatrice fait le calcul des moindres carrés : il reste à arrondir.',
     'Au centième, on regarde le chiffre des millièmes : $a\\approx{{eval:round(A/100)/100;d}}$ et'
     ' $b\\approx{{eval:round(B/100)/100;d}}$.',
     'La droite des moindres carrés est $' + col('y={{eval:round(A/100)/100;d}}x+{{eval:round(B/100)/100;d}}')
     + '$.'],
    'Arrondir au centième : deux chiffres après la virgule, en regardant le troisième.',
    ['mod(A, 100) > 50', 'mod(B, 100) < 50', 'mod(B, 100) > 0'])

M_TAB_INVERSE = 'La fonction renvoie d\'abord la pente : c\'est le coefficient de x.'
M_TAB_INVERSE_B = 'La fonction renvoie l\'ordonnée à l\'origine en second : c\'est le terme constant.'
V327_TABLEUR = variation(
    'Dans un tableur, la fonction DROITEREG appliquée à une série à deux variables renvoie, **dans cet ordre**,'
    ' la pente puis l\'ordonnée à l\'origine de la droite des moindres carrés :\n\n'
    '| | A | B |\n|---|---|---|\n| 1 | ${{eval:P/10;d}}$ | ${{eval:O/10;d}}$ |\n\n'
    'Donne l\'équation de cette droite.\n\n$y=?\\,x+?$',
    [var('P', '11..49'), var('O', '51..199')],
    [case('{{eval:P/10;d}}', erreur('{{eval:O/10;d}}', M_TAB_INVERSE, 'Inversion')),
     case('{{eval:O/10;d}}', erreur('{{eval:P/10;d}}', M_TAB_INVERSE_B, 'Inversion'))],
    ['La pente est le coefficient $a$ de $x$, l\'ordonnée à l\'origine le terme constant $b$.',
     'La droite des moindres carrés est $' + col('y={{eval:P/10;d}}x+{{eval:O/10;d}}') + '$.'],
    'Dans $y=ax+b$, lequel des deux nombres est la pente ?',
    ['mod(P, 10) > 0', 'mod(O, 10) > 0'])

# Par calcul : x_i = x0 + h(i − 1), y_i = a0·x_i + b0 + s·e_i avec e = (1, −2, 0, 2, −1) ;
# Σe = 0 et Σ(x − x̄)e = 0 : la droite des moindres carrés est exactement y = a0·x + b0.
RESIDUS = [1, -2, 0, 2, -1]


def xs(k):
    return '{{eval:x0+' + str(k) + '*h}}'


def ys(k):
    return '{{eval:a0*(x0+' + str(k) + '*h)+b0+s*(' + str(RESIDUS[k]) + ')}}'


FORMULES = ('$a=\\dfrac{\\sum (x_i-\\overline{x})(y_i-\\overline{y})}{\\sum (x_i-\\overline{x})^2}$ et'
            ' $b=\\overline{y}-a\\,\\overline{x}$')
M_NUMERATEUR = 'Tu as donné le numérateur : divise-le par la somme des carrés des écarts des x à leur moyenne.'
M_B_SIGNE = 'b = ȳ − a x̄ : on retranche le produit a x̄ à la moyenne des y.'
V327_CALCUL = variation(
    'On considère la série statistique à deux variables suivante.\n\n'
    '| $x_i$ | $' + '$ | $'.join(xs(k) for k in range(5)) + '$ |\n|---|---|---|---|---|---|\n'
    '| $y_i$ | $' + '$ | $'.join(ys(k) for k in range(5)) + '$ |\n\n'
    'La droite des moindres carrés a pour équation $y=ax+b$, avec ' + FORMULES + '.\n\n'
    'Calcule $\\overline{x}$, $\\overline{y}$, puis $a$ et $b$.\n\n'
    '$\\overline{x}=?$, $\\overline{y}=?$, $a=?$ et $b=?$',
    [var('x0', '1..4'), var('h', '1..2'), var('a0', '2..6'), var('b0', '5..15'), var('s', '1..2')],
    [case('{{eval:x0+2*h}}'), case('{{eval:a0*(x0+2*h)+b0}}'),
     case('{{a0}}', erreur('{{eval:10*h^2*a0}}', M_NUMERATEUR, 'Numérateur')),
     case('{{b0}}', erreur('{{eval:2*a0*(x0+2*h)+b0}}', M_B_SIGNE, 'Signe'))],
    ['$\\overline{x}={{eval:x0+2*h}}$ et $\\overline{y}={{eval:a0*(x0+2*h)+b0}}$.',
     'Écarts $x_i-\\overline{x}$ : $' + ' ; '.join('{{eval:' + str(k - 2) + '*h}}' for k in range(5)) + '$ ;'
     ' écarts $y_i-\\overline{y}$ : $' + ' ; '.join('{{eval:a0*' + str(k - 2) + '*h+s*(' + str(RESIDUS[k]) + ')}}'
                                                 for k in range(5)) + '$.',
     '$\\sum (x_i-\\overline{x})(y_i-\\overline{y})={{eval:10*h^2*a0}}$ et $\\sum (x_i-\\overline{x})^2'
     '={{eval:10*h^2}}$, donc $a=' + col('{{a0}}') + '$.',
     '$b={{eval:a0*(x0+2*h)+b0}}-{{a0}}\\times{{eval:x0+2*h}}=' + col('{{b0}}') + '$ : la droite est'
     ' $y={{a0}}x+{{b0}}$.'],
    'Commence par les moyennes, puis écris les écarts à la moyenne de chaque valeur.')

M_G_SIGNE = 'b = ȳ − a x̄ : on retranche le produit a x̄ à la moyenne des y.'
M_G_OUBLI_A = 'La droite passe par G : ȳ = a x̄ + b, donc b = ȳ − a x̄ ; tu as oublié le facteur a.'
V327_POINT_MOYEN = variation(
    'On considère la série statistique à deux variables suivante.\n\n'
    '| $x_i$ | $' + '$ | $'.join('{{eval:10*x0+' + str(10 * (k + 1)) + '}}' for k in range(5))
    + '$ |\n|---|---|---|---|---|---|\n'
    '| $y_i$ | $' + '$ | $'.join('{{eval:A*(x0+' + str(k + 1) + ')+b0+s*(' + str(RESIDUS[k]) + ')}}'
                                 for k in range(5)) + '$ |\n\n'
    'La calculatrice donne le coefficient directeur de la droite des moindres carrés : $a={{eval:A/10;d}}$.\n\n'
    'Calcule les coordonnées du point moyen $G\\left(\\overline{x}\\,;\\overline{y}\\right)$, puis $b$, sachant que la'
    ' droite passe par $G$.\n\n$\\overline{x}=?$, $\\overline{y}=?$ et $b=?$',
    [var('x0', '0..2'), var('A', '11..29'), var('b0', '5..30'), var('s', '1..3')],
    [case('{{eval:10*x0+30}}'), case('{{eval:A*(x0+3)+b0}}'),
     case('{{b0}}', erreur('{{eval:2*A*(x0+3)+b0}}', M_G_SIGNE, 'Signe'),
          erreur('{{eval:A*(x0+3)+b0-10*x0-30}}', M_G_OUBLI_A, 'Facteur a oublié'))],
    ['$\\overline{x}={{eval:10*x0+30}}$ et $\\overline{y}={{eval:A*(x0+3)+b0}}$.',
     'La droite passe par $G$ : $\\overline{y}=a\\,\\overline{x}+b$, donc $b=\\overline{y}-a\\,\\overline{x}$.',
     '$b={{eval:A*(x0+3)+b0}}-{{eval:A/10;d}}\\times{{eval:10*x0+30}}=' + col('{{b0}}') + '$.'],
    'La droite des moindres carrés passe par le point moyen : remplace $x$ et $y$ par $\\overline{x}$ et'
    ' $\\overline{y}$ dans $y=ax+b$.',
    ['mod(A, 10) > 0'])

MODELES.append(modele(
    '04-droite-de-regression', AJUSTEMENT, 'TCOMP-327',
    'Déterminer une droite de régression',
    'Calculatrice : coefficients arrondis au centième (cases), tableur DROITEREG (cases), par calcul avec les formules données : moyennes, a, b (cases), b par le point moyen (cases)',
    3, [V327_CALCULATRICE, V327_TABLEUR, V327_CALCUL, V327_POINT_MOYEN], None, delay=180))

# --- Specs des modèles S2 à S4 (variables complètes) ------------------------------------------------------


def vars_serie(n, depart, pas):
    d = {'v1': depart}
    for k in range(1, n):
        d['d' + str(k)] = pas[(k - 1) % len(pas)]
    for k in range(2, n + 1):
        d['v' + str(k)] = d['v' + str(k - 1)] + d['d' + str(k - 1)]
    return d


S20 = vars_serie(20, 11, [2, 1, 3, 2])
S25 = vars_serie(25, 17, [1, 2, 3])
TAB = {'x1': 20, 'p2': 3, 'p3': 2, 'p4': 4, 'p5': 6, 'p6': 11, 'x2': 23, 'x3': 25, 'x4': 29, 'x5': 35, 'x6': 46,
       'n1': 3, 'n2': 6, 'n5': 6, 'n6': 3, 'n3': 15, 'n4': 17}


def poly(x0, h, p, q, a, b, u, w, m):
    d = {'x0': x0, 'h': h, 'p': p, 'q': q, 'a': a, 'b': b, 'u': u, 'w': w, 'm': m}
    d['c1'] = 10 * (2 - p) + a * (p - 1)
    d['c2'] = 10 + 5 * u * (2 - p)
    d['c4'] = 90 - 5 * w * (2 - q)
    d['c5'] = 90 + b * (q - 1)
    d['c3'] = 5 * m
    d['dun'] = x0 + p * h
    d['dneuf'] = x0 + (6 - q) * h
    return d


P1 = poly(12, 4, 2, 1, 4, 5, 3, 3, 10)   # D1 = 20, D9 = 32
P2 = poly(11, 5, 1, 2, 4, 5, 3, 3, 10)   # D1 = 16, D9 = 31

MODELES[1][1]['testSpecs'] = [
    spec('Choix : définition', 0, {}, '0', 'correct'),
    spec('Choix : moyenne', 0, {}, '1', 'incorrect'),
    spec('20 valeurs : D1 = v2, D9 = v18', 1, S20, [str(S20['v2']), str(S20['v18'])], 'correct'),
    spec('Erreur : rang 2', 1, S20, ['2', str(S20['v18'])], 'incorrect', M_D1_RANG),
    spec('Erreur : D9 compté depuis le haut', 1, S20, [str(S20['v2']), str(S20['v19'])], 'incorrect', M_D9_HAUT),
    spec('25 valeurs : D1 = v3, D9 = v23', 2, S25, [str(S25['v3']), str(S25['v23'])], 'correct'),
    spec('Erreur : rang 2 (2,5 tronqué)', 2, S25, [str(S25['v2']), str(S25['v23'])], 'incorrect', M_D1_TRONQUE),
    spec('Erreur : série non rangée', 2, S25, [str(S25['v21']), str(S25['v23'])], 'incorrect', M_NON_RANGE),
    spec('Tableau : D1 = 23, D9 = 35', 3, TAB, ['23', '35'], 'correct'),
    spec('Erreur : effectif 5', 3, TAB, ['5', '35'], 'incorrect', M_TAB_EFF),
    spec('Erreur : dernière valeur', 3, TAB, ['23', '46'], 'incorrect', M_TAB_X6),
    spec('Polygone : D1 = 20, D9 = 32', 4, P1, ['20', '32'], 'correct'),
    spec('Polygone : D1 = 16, D9 = 31', 4, P2, ['16', '31'], 'correct'),
    spec('Erreur : fréquence 10', 4, P1, ['10', '32'], 'incorrect', M_POLY_FREQ),
    spec('Choix : au plus D9 pour 90 %', 5, {'d': 52}, '0', 'correct'),
    spec('Choix : au moins D9', 5, {'d': 52}, '1', 'incorrect')]

COMP = {'s': 0, 'ru': 4, 'a': 10, 'g': 2, 'b': 17}
MODELES[2][1]['testSpecs'] = [
    spec('Choix : D9 / D1', 0, {}, '0', 'correct'),
    spec('Choix : D9 − D1', 0, {}, '1', 'incorrect'),
    spec('14 et 49 : 3,5', 1, {'d1': 14, 'r': 35, 'd9': 49}, '3,5', 'correct'),
    spec('Erreur : écart 35', 1, {'d1': 14, 'r': 35, 'd9': 49}, '35', 'incorrect', M_RAP_ECART),
    spec('Erreur : inverse', 1, {'d1': 10, 'r': 25, 'd9': 25}, '0,4', 'incorrect', M_RAP_INVERSE),
    spec('Choix : seuils', 2, {'r': 3}, '0', 'correct'),
    spec('Choix : moyennes', 2, {'r': 3}, '1', 'incorrect'),
    spec('Choix : pays au rapport 4 (s = 0)', 3, COMP, '0', 'correct'),
    spec('Choix : pays au plus grand écart', 3, COMP, '1', 'incorrect'),
    spec('Choix : s = 1', 3, {**COMP, 's': 1}, '0', 'correct'),
    spec('Polygone : 20, 32, 1,6', 4, P1, ['20', '32', '1,6'], 'correct'),
    spec('Erreur : écart 12', 4, P1, ['20', '32', '12'], 'incorrect', M_RP_ECART),
    spec('Polygone : 16, 31, 1,9', 4, P2, ['16', '31', '1,9'], 'correct')]

CALC = {'x0': 2, 'h': 1, 'a0': 3, 'b0': 7, 's': 1}
PM = {'x0': 1, 'A': 23, 'b0': 12, 's': 2}
MODELES[3][1]['testSpecs'] = [
    spec('a = 2,3471 → 2,35 ; b = 15,0823 → 15,08', 0, {'A': 23471, 'B': 150823}, ['2,35', '15,08'], 'correct'),
    spec('Erreur : troncature (2,34)', 0, {'A': 23471, 'B': 150823}, ['2,34', '15,08'], 'incorrect', M_CALC_TRONQUE),
    spec('Tableur : 2,4 et 15,3', 1, {'P': 24, 'O': 153}, ['2,4', '15,3'], 'correct'),
    spec('Erreur : inversion', 1, {'P': 24, 'O': 153}, ['15,3', '2,4'], 'incorrect', M_TAB_INVERSE),
    spec('Calcul : 4, 19, 3, 7', 2, CALC, ['4', '19', '3', '7'], 'correct'),
    spec('Erreur : numérateur 30', 2, CALC, ['4', '19', '30', '7'], 'incorrect', M_NUMERATEUR),
    spec('Erreur : b = ȳ + a x̄', 2, CALC, ['4', '19', '3', '31'], 'incorrect', M_B_SIGNE),
    spec('Point moyen : 40, 104, 12', 3, PM, ['40', '104', '12'], 'correct'),
    spec('Erreur : signe (196)', 3, PM, ['40', '104', '196'], 'incorrect', M_G_SIGNE),
    spec('Erreur : facteur a oublié (64)', 3, PM, ['40', '104', '64'], 'incorrect', M_G_OUBLI_A)]

# --- Écriture ---------------------------------------------------------------------------------

os.makedirs(DOSSIER, exist_ok=True)
for nom, m in MODELES:
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(MODELES), 'modèles écrits dans', DOSSIER)
