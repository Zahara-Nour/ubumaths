"""Écrit les modèles neufs du chantier idees-2de-probabilites dans
scripts/questions/idees-2de-probabilites-neufs/.

Phase 0 : fiches de docs/wip/idees-2de-probabilites-progress.md, validées par David le 2026-11-29
(« je valide », Q1 comprise) :
- N1 « Loi d'un dé truqué » (2P10-7), point 2-499 (automatisme « somme des probabilités des
  issues », ajouté par #3373), 3 variations ;
- N2 « Deux tirages sans remise » (2P20-4, 2P10-5), point 2-390, 4 variations.
F1 à F4 : variations de modèles publiés, script idees-2de-probabilites-publies.py.

Rangement relevé en prod le 2026-11-29 :
- N1 : « Probabilités > Expériences aléatoires > événements » (nœud de 2-499) ; aucun modèle de 2de
  n'y est : niveau 1.
- N2 : « Probabilités > Probabilités conditionnelles » (nœud de 2-390) ; 31096bae (niveau 1) et
  289a085b (niveau 2) y sont en 2de : niveau 3.

Bornes (bornes/lycee/2de.md) : 2-499 = loi donnée (liste ou tableau), probabilité manquante par la
somme égale à 1, pas de somme de chemins ; 2-390 = P_A(B), A de probabilité non nulle. N2 ne
calcule qu'un chemin à la fois (décision l2-4).

Règles suivies (couvrir-un-niveau.md § 5) : trois erreurs prévues par case, chacune avec sa spec
`incorrect` ; un coup de pouce par variation, qui ne donne pas la réponse ; une case unique.

Usage : python3 docs/wip/questions/idees-2de-probabilites-neufs.py scripts/questions/idees-2de-probabilites-neufs
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
REPONSE_DEC = 'Donne le résultat sous la forme d\'un nombre décimal.'
REPONSE_FR = 'Donne le résultat sous la forme d\'une fraction.'


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    elif status in ('unoptimal_form', 'bad_form'):
        expected['constraintViolations'] = ['form']
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(rangement, title, description, level, variations, specs, options):
    return {'rangement': rangement, 'title': title, 'description': description, 'grades': ['2'],
            'level': level, 'delay': 180, 'status': 'draft',
            'shared': {'blankDefaults': {'acceptDecimal': True}}, 'options': options,
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(statement, variables, attendue, erreurs, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': [{'expectedAnswer': attendue, 'expectedErrors': erreurs}],
            'correction': {'steps': steps}, 'hint': hint}


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def fr(x):
    """Rationnel en LaTeX, comme l'élève le tape."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return '\\frac{' + str(x.numerator) + '}{' + str(x.denominator) + '}'


def brut(n, d):
    return '\\frac{' + str(n) + '}{' + str(d) + '}'


def dec(x):
    """Décimal exact en LaTeX d'élève (virgule)."""
    x = Fr(x)
    for n in range(0, 9):
        if (x * 10 ** n).denominator == 1:
            s = str(abs((x * 10 ** n).numerator)).rjust(n + 1, '0')
            ent, frac = s[:len(s) - n], s[len(s) - n:]
            return ('-' if x < 0 else '') + ent + ('{,}' + frac if n else '')
    raise ValueError(x)


def cent(nom):
    """Probabilité en centièmes, écrite en décimal dans l'énoncé."""
    return '{{eval:' + nom + '/100;d}}'


def choix(nom, valeurs):
    """{{if:nom==1|v1|{{if:nom==2|v2|…}}}} sur les indices 1..len(valeurs)."""
    s = valeurs[-1]
    for i in range(len(valeurs) - 1, 0, -1):
        s = '{{if:' + nom + '==' + str(i) + '|' + valeurs[i - 1] + '|' + s + '}}'
    return s


# =============================================================================================
# N1 — Loi d'un dé truqué (2P10-7). Probabilités des faces en centièmes (q1 à q6), somme 1.
# =============================================================================================

RANG_N1 = {'noeud': 'Probabilités > Expériences aléatoires > événements', 'point': '2-499'}
def loi(cellules):
    """Tableau de la loi en colonnes (six lignes) : sept colonnes débordaient à 390 px."""
    return ('| Face | Probabilité |\n|---|---|\n'
            + ''.join('| $' + str(i) + '$ | ' + c + ' |\n' for i, c in enumerate(cellules, start=1)))
RAPPEL_SOMME = ('**Somme des issues.** Les probabilités de toutes les issues d\'une expérience ont '
                'pour somme $1$.')

n1, n1s = [], []

# v0 — une face manquante (m), les cinq autres données
Q_M = choix('m', ['q' + str(i) for i in range(1, 7)])
# Dernière probabilité écrite dans le tableau : face 6, ou face 5 si la 6 est cachée
Q_DERNIERE = '{{if:m==6|q5|q6}}'
ERR_SOMME = ('Tu as donné la somme des cinq probabilités connues : la probabilité cherchée est ce '
             'qu\'il manque pour arriver à $1$.')
ERR_DERNIERE = ('Tu as fait $1$ moins une seule probabilité : il faut retirer de $1$ la somme des '
                '**cinq** probabilités connues.')
ERR_POURCENT = ('Tu as donné un pourcentage : une probabilité est un nombre entre $0$ et $1$, écris-la '
                'en décimal comme celles du tableau.')
cellules = ['{{if:m==' + str(i) + '|…|$' + cent('q' + str(i)) + '$}}' for i in range(1, 7)]
connues = '+'.join('{{if:m==' + str(i) + '|0|q' + str(i) + '}}' for i in range(1, 7))
n1.append(variation(
    'On lance un dé truqué à six faces. Le tableau donne la probabilité d\'obtenir chaque face ; '
    'celle de la face ${{m}}$ est effacée.\n\n' + loi(cellules)
    + '\nQuelle est la probabilité d\'obtenir la face ${{m}}$ ? ' + REPONSE_DEC + '\n\n$$?$$',
    [var('m', '1..6')] + [var('q' + str(i), '5..30') for i in range(1, 6)]
    + [var('q6', 'eval:100-q1-q2-q3-q4-q5')],
    '{{eval:(' + Q_M + ')/100}}',
    [erreur('{{eval:(100-(' + Q_M + '))/100}}', ERR_SOMME, 'Somme des probabilités connues'),
     erreur('{{eval:(100-(' + Q_DERNIERE + '))/100}}', ERR_DERNIERE, '1 moins une seule probabilité'),
     erreur('{{eval:' + Q_M + '}}', ERR_POURCENT, 'Pourcentage au lieu d\'une probabilité')],
    [RAPPEL_SOMME,
     'Les cinq probabilités connues ont pour somme ${{eval:(' + connues + ')/100;d}}$.',
     '$P(\\text{face } {{m}})=1-{{eval:(' + connues + ')/100;d}}=' + PRIMAIRE
     + '{ {{eval:(' + Q_M + ')/100;d}} }$.'],
    'Que vaut la somme des probabilités des six faces ?',
    ['q6 >= 5', 'q6 <= 35']))
v = {'m': 3, 'q1': 10, 'q2': 15, 'q3': 20, 'q4': 25, 'q5': 12, 'q6': 18}
n1s += [spec('Dé, face 3 : 0,2', 0, v, 'correct', [dec(Fr(20, 100))]),
        spec('Dé, face 3 : fraction 1/5', 0, v, 'correct', [fr(Fr(1, 5))]),
        spec('Dé, face 3 : somme des connues', 0, v, 'incorrect', [dec(Fr(80, 100))], ERR_SOMME),
        spec('Dé, face 3 : 1 − dernière', 0, v, 'incorrect', [dec(Fr(82, 100))], ERR_DERNIERE),
        spec('Dé, face 3 : pourcentage', 0, v, 'incorrect', ['20'], ERR_POURCENT)]
v = {'m': 6, 'q1': 10, 'q2': 15, 'q3': 20, 'q4': 25, 'q5': 12, 'q6': 18}
n1s += [spec('Dé, face 6 : 0,18', 0, v, 'correct', [dec(Fr(18, 100))]),
        spec('Dé, face 6 : 1 − dernière (face 5)', 0, v, 'incorrect', [dec(Fr(88, 100))],
             ERR_DERNIERE)]

# v1 — faces 5 et 6 de même probabilité p, les quatre autres données
ERR_SANS_DEMI = ('Tu as donné la probabilité d\'obtenir $5$ **ou** $6$ : les deux faces se la '
                 'partagent, chacune en a la moitié.')
ERR_SIXIEME = ('Le dé est truqué : ses faces n\'ont pas toutes la probabilité $\\dfrac{1}{6}$. '
               'Sers-toi du tableau.')
ERR_POURCENT_P = ('Tu as donné un pourcentage : une probabilité est un nombre entre $0$ et $1$, '
                  'écris-la en décimal comme celles du tableau.')
cellules = ['$' + cent('q' + str(i)) + '$' for i in range(1, 5)] + ['$p$', '$p$']
n1.append(variation(
    'On lance un dé truqué à six faces. Le tableau donne la probabilité d\'obtenir chaque face : '
    'les faces $5$ et $6$ ont la même probabilité $p$.\n\n' + loi(cellules)
    + '\nCalcule $p$. ' + REPONSE_DEC + '\n\n$p=?$',
    [var('q' + str(i), '5..30') for i in range(1, 5)] + [var('r', 'eval:100-q1-q2-q3-q4'),
                                                         var('p', 'eval:r/2')],
    '{{eval:p/100}}',
    [erreur('{{eval:r/100}}', ERR_SANS_DEMI, 'Oubli de la division par 2'),
     erreur('\\frac{1}{6}', ERR_SIXIEME, 'Dé lu comme équilibré'),
     erreur('{{eval:p}}', ERR_POURCENT_P, 'Pourcentage au lieu d\'une probabilité')],
    [RAPPEL_SOMME,
     'Les faces $1$ à $4$ ont pour probabilité totale ${{eval:(100-r)/100;d}}$, donc '
     '$2p=1-{{eval:(100-r)/100;d}}={{eval:r/100;d}}$.',
     '$p=\\dfrac{ {{eval:r/100;d}} }{2}=' + PRIMAIRE + '{ {{eval:p/100;d}} }$.'],
    'Écris la somme des six probabilités avec $p$ deux fois, puis résous l\'équation.',
    ['r - 2*floor(r/2) == 0', 'p >= 5', 'p <= 35']))
v = {'q1': 10, 'q2': 20, 'q3': 15, 'q4': 25, 'r': 30, 'p': 15}
n1s += [spec('Faces égales : 0,15', 1, v, 'correct', [dec(Fr(15, 100))]),
        spec('Faces égales : fraction 3/20', 1, v, 'correct', [fr(Fr(3, 20))]),
        spec('Faces égales : sans diviser par 2', 1, v, 'incorrect', [dec(Fr(30, 100))],
             ERR_SANS_DEMI),
        spec('Faces égales : 1/6', 1, v, 'incorrect', ['\\frac{1}{6}'], ERR_SIXIEME),
        spec('Faces égales : pourcentage', 1, v, 'incorrect', ['15'], ERR_POURCENT_P)]

# v2 — loi complète ; k = 0 « un nombre pair », k = 1 « au moins 5 »
cellules = ['$' + cent('q' + str(i)) + '$' for i in range(1, 7)]
JUSTE_E = '((1-k)*(q2+q4+q6)+k*(q5+q6))'
ERR_EQUI = ('Le dé est truqué : les issues ne sont pas équiprobables, on ne compte pas les faces. '
            'On additionne leurs probabilités.')
ERR_OUBLI_E = ('{{if:k==0|Tu as oublié la face $6$ : $6$ est pair.|« Au moins $5$ » compte aussi la '
               'face $5$.}}')
ERR_CONTRAIRE = ('Tu as calculé la probabilité de l\'évènement contraire : additionne les probabilités '
                 'des faces {{if:k==0|$2$, $4$ et $6$|$5$ et $6$}}.')
n1.append(variation(
    'On lance un dé truqué à six faces. Le tableau donne la probabilité d\'obtenir chaque face.\n\n'
    + loi(cellules) + '\nQuelle est la probabilité d\'obtenir '
    '{{if:k==0|un nombre pair|un nombre supérieur ou égal à $5$}} ? ' + REPONSE_DEC + '\n\n$$?$$',
    [var('k', '0..1')] + [var('q' + str(i), '5..30') for i in range(1, 6)]
    + [var('q6', 'eval:100-q1-q2-q3-q4-q5')],
    '{{eval:(' + JUSTE_E + ')/100}}',
    [erreur('{{if:k==0|\\frac{1}{2}|\\frac{1}{3}}}', ERR_EQUI, 'Faces comptées comme équiprobables'),
     erreur('{{eval:({{if:k==0|q2+q4|q6}})/100}}', ERR_OUBLI_E, 'Une issue oubliée'),
     erreur('{{eval:(100-(' + JUSTE_E + '))/100}}', ERR_CONTRAIRE, 'Évènement contraire')],
    ['L\'évènement est réalisé par les faces {{if:k==0|$2$, $4$ et $6$|$5$ et $6$}} : sa '
     'probabilité est la somme de leurs probabilités.',
     '$P={{if:k==0|' + cent('q2') + '+' + cent('q4') + '+' + cent('q6') + '|' + cent('q5') + '+'
     + cent('q6') + '}}=' + PRIMAIRE + '{ {{eval:' + JUSTE_E + '/100;d}} }$.'],
    'Quelles faces réalisent l\'évènement ? Le dé est truqué : regarde leurs probabilités.',
    ['q6 >= 5', 'q6 <= 35', '2*(' + JUSTE_E + ') != 100', '3*(' + JUSTE_E + ') != 100']))
v = {'k': 0, 'q1': 10, 'q2': 15, 'q3': 20, 'q4': 25, 'q5': 12, 'q6': 18}
n1s += [spec('Pair : 0,58', 2, v, 'correct', [dec(Fr(58, 100))]),
        spec('Pair : 29/50', 2, v, 'correct', [fr(Fr(29, 50))]),
        spec('Pair : équiprobable', 2, v, 'incorrect', ['\\frac{1}{2}'], ERR_EQUI),
        spec('Pair : 6 oublié', 2, v, 'incorrect', [dec(Fr(40, 100))],
             'Tu as oublié la face $6$ : $6$ est pair.'),
        spec('Pair : contraire', 2, v, 'incorrect', [dec(Fr(42, 100))],
             'Tu as calculé la probabilité de l\'évènement contraire : additionne les probabilités '
             'des faces $2$, $4$ et $6$.')]
v = {'k': 1, 'q1': 10, 'q2': 15, 'q3': 20, 'q4': 25, 'q5': 12, 'q6': 18}
n1s += [spec('Au moins 5 : 0,3', 2, v, 'correct', [dec(Fr(30, 100))]),
        spec('Au moins 5 : équiprobable', 2, v, 'incorrect', ['\\frac{1}{3}'], ERR_EQUI),
        spec('Au moins 5 : 5 oublié', 2, v, 'incorrect', [dec(Fr(18, 100))],
             '« Au moins $5$ » compte aussi la face $5$.'),
        spec('Au moins 5 : contraire', 2, v, 'incorrect', [dec(Fr(70, 100))],
             'Tu as calculé la probabilité de l\'évènement contraire : additionne les probabilités '
             'des faces $5$ et $6$.')]

ecrire('n1-loi-d-un-de-truque', modele(
    RANG_N1, 'Loi d\'un dé truqué',
    'Utiliser la loi d\'un dé truqué : retrouver une probabilité manquante (somme des issues égale à '
    '1), puis calculer la probabilité d\'un évènement comme somme des probabilités de ses issues.',
    1, n1, n1s, None))

# =============================================================================================
# N2 — Deux tirages sans remise (2P20-4, 2P10-5). Urne de r rouges et b bleues ; R1 : la première
# boule est rouge ; R2, B2 : la seconde est rouge, bleue. Fraction non réduite acceptée.
# =============================================================================================

RANG_N2 = {'noeud': 'Probabilités > Probabilités conditionnelles', 'point': '2-390'}
URNE = ('Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules bleues, indiscernables au '
        'toucher. On tire une boule au hasard, on ne la remet pas dans l\'urne, puis on tire une '
        'seconde boule.\n\nOn note $R_1$ l\'évènement « la première boule est rouge », $R_2$ '
        '« la seconde boule est rouge » et $B_2$ « la seconde boule est bleue ».')
APRES = ('Sachant $R_1$, il reste ${{eval:r+b-1}}$ boules dans l\'urne, dont ${{eval:r-1}}$ '
         '{{if:r==2|rouge|rouges}} et ${{b}}$ bleues.')
TIRAGES = [var('r', '2..9'), var('b', '2..9')]
HINT_APRES = 'Après le premier tirage, combien reste-t-il de boules dans l\'urne, et de quelles couleurs ?'

n2, n2s = [], []

# v0 — P_{R1}(R2)
ERR_REMISE = ('Le tirage est **sans remise** : après le premier tirage, il reste une boule de moins '
              'dans l\'urne.')
ERR_TOTAL = ('Tu as bien retiré la boule rouge, mais l\'urne aussi a perdu une boule : il en reste '
             '${{eval:r+b-1}}$.')
ERR_ROUGE = ('Il reste ${{eval:r+b-1}}$ boules, mais la boule tirée était rouge : il ne reste que '
             '${{eval:r-1}}$ {{if:r==2|rouge|rouges}}.')
n2.append(variation(
    URNE + '\n\nCalcule $P_{R_1}(R_2)$. ' + REPONSE_FR + '\n\n$P_{R_1}(R_2)=?$',
    TIRAGES,
    '{{eval:(r-1)/(r+b-1)}}',
    [erreur('{{eval:r/(r+b)}}', ERR_REMISE, 'Tirage lu avec remise'),
     erreur('{{eval:(r-1)/(r+b)}}', ERR_TOTAL, 'Total non diminué'),
     erreur('{{eval:r/(r+b-1)}}', ERR_ROUGE, 'Rouges non diminuées')],
    ['$P_{R_1}(R_2)$ est la probabilité que la seconde boule soit rouge, sachant que la première '
     'l\'était.', APRES,
     '$P_{R_1}(R_2)=\\dfrac{ {{eval:r-1}} }{ {{eval:r+b-1}} }=' + PRIMAIRE + '{ {{solution}} }$.'],
    HINT_APRES))
v = {'r': 5, 'b': 4}
n2s += [spec('Rouge sachant rouge : 4/8', 0, v, 'correct', [brut(4, 8)]),
        spec('Rouge sachant rouge : 1/2', 0, v, 'correct', [fr(Fr(1, 2))]),
        spec('Rouge sachant rouge : 0,5', 0, v, 'correct', [dec(Fr(1, 2))]),
        spec('Rouge sachant rouge : avec remise', 0, v, 'incorrect', [brut(5, 9)], ERR_REMISE),
        spec('Rouge sachant rouge : total', 0, v, 'incorrect', [brut(4, 9)],
             'Tu as bien retiré la boule rouge, mais l\'urne aussi a perdu une boule : il en '
             'reste $8$.'),
        spec('Rouge sachant rouge : rouges', 0, v, 'incorrect', [brut(5, 8)],
             'Il reste $8$ boules, mais la boule tirée était rouge : il ne reste que $4$ rouges.')]

# v1 — P_{R1}(B2)
ERR_REMISE_B = ('Le tirage est **sans remise** : après le premier tirage, il reste une boule de moins '
                'dans l\'urne.')
ERR_BLEUE = ('La boule tirée était rouge : les ${{b}}$ bleues sont toutes encore dans l\'urne.')
ERR_COULEUR = ('Tu as calculé $P_{R_1} \\left( R_2 \\right)$ : on demande la probabilité que la seconde boule soit '
               '**bleue**.')
n2.append(variation(
    URNE + '\n\nCalcule $P_{R_1}(B_2)$. ' + REPONSE_FR + '\n\n$P_{R_1}(B_2)=?$',
    TIRAGES,
    '{{eval:b/(r+b-1)}}',
    [erreur('{{eval:b/(r+b)}}', ERR_REMISE_B, 'Tirage lu avec remise'),
     erreur('{{eval:(b-1)/(r+b-1)}}', ERR_BLEUE, 'Une bleue retirée'),
     erreur('{{eval:(r-1)/(r+b-1)}}', ERR_COULEUR, 'Couleur confondue')],
    ['$P_{R_1}(B_2)$ est la probabilité que la seconde boule soit bleue, sachant que la première '
     'était rouge.', APRES,
     '$P_{R_1}(B_2)=\\dfrac{ {{b}} }{ {{eval:r+b-1}} }=' + PRIMAIRE + '{ {{solution}} }$.'],
    HINT_APRES,
    ['b != r-1']))
v = {'r': 6, 'b': 3}
n2s += [spec('Bleue sachant rouge : 3/8', 1, v, 'correct', [brut(3, 8)]),
        spec('Bleue sachant rouge : 0,375', 1, v, 'correct', [dec(Fr(3, 8))]),
        spec('Bleue sachant rouge : avec remise', 1, v, 'incorrect', [brut(3, 9)], ERR_REMISE_B),
        spec('Bleue sachant rouge : bleue retirée', 1, v, 'incorrect', [brut(2, 8)],
             'La boule tirée était rouge : les $3$ bleues sont toutes encore dans l\'urne.'),
        spec('Bleue sachant rouge : couleur', 1, v, 'incorrect', [brut(5, 8)], ERR_COULEUR)]

# v2 — P(R1 ∩ R2) = P(R1) × P_{R1}(R2)
ERR_REMISE_I = ('Le tirage est **sans remise** : au second tirage, il reste ${{eval:r+b-1}}$ boules, '
                'dont ${{eval:r-1}}$ {{if:r==2|rouge|rouges}}.')
ERR_ADDITION = ('Tu as additionné : pour « $R_1$ **et** $R_2$ », on multiplie, '
                '$P(R_1\\cap R_2)=P(R_1)\\times P_{R_1}(R_2)$.')
ERR_SEULE = ('Tu as donné $P_{R_1} \\left( R_2 \\right)$ : il faut encore la multiplier par '
             '$P \\left( R_1 \\right)$.')
n2.append(variation(
    URNE + '\n\nCalcule la probabilité que les deux boules tirées soient rouges, '
    '$P(R_1\\cap R_2)$. ' + REPONSE_FR + '\n\n$P(R_1\\cap R_2)=?$',
    TIRAGES,
    '{{eval:r*(r-1)/((r+b)*(r+b-1))}}',
    [erreur('{{eval:r*r/((r+b)*(r+b))}}', ERR_REMISE_I, 'Tirage lu avec remise'),
     erreur('{{eval:r/(r+b)+(r-1)/(r+b-1)}}', ERR_ADDITION, 'Addition au lieu du produit'),
     erreur('{{eval:(r-1)/(r+b-1)}}', ERR_SEULE, 'P_{R1}(R2) seule')],
    ['$P(R_1)=\\dfrac{ {{r}} }{ {{eval:r+b}} }$ et, sachant $R_1$, il reste ${{eval:r-1}}$ {{if:r==2|rouge|rouges}} '
     'sur ${{eval:r+b-1}}$ boules : $P_{R_1}(R_2)=\\dfrac{ {{eval:r-1}} }{ {{eval:r+b-1}} }$.',
     '$P(R_1\\cap R_2)=P(R_1)\\times P_{R_1}(R_2)=\\dfrac{ {{r}} }{ {{eval:r+b}} }\\times'
     '\\dfrac{ {{eval:r-1}} }{ {{eval:r+b-1}} }=' + PRIMAIRE + '{ {{solution}} }$.'],
    'Calcule d\'abord $P(R_1)$, puis $P_{R_1}(R_2)$ en comptant les boules qui restent.'))
v = {'r': 4, 'b': 3}
n2s += [spec('Deux rouges : 12/42', 2, v, 'correct', [brut(12, 42)]),
        spec('Deux rouges : 2/7', 2, v, 'correct', [fr(Fr(2, 7))]),
        spec('Deux rouges : produit écrit (pas une fraction)', 2, v, 'bad_form', ['\\frac{4}{7}\\times\\frac{3}{6}'],
             violations=['products', 'form']),
        spec('Deux rouges : avec remise', 2, v, 'incorrect', [brut(16, 49)],
             'Le tirage est **sans remise** : au second tirage, il reste $6$ boules, dont $3$ '
             'rouges.'),
        spec('Deux rouges : addition', 2, v, 'incorrect', [fr(Fr(4, 7) + Fr(1, 2))], ERR_ADDITION),
        spec('Deux rouges : P_R1(R2) seule', 2, v, 'incorrect', [brut(3, 6)], ERR_SEULE)]

# v3 — P(R1 ∩ R2) en fonction de n : n rouges, k bleues (n ⩾ 2)
URNE_N = ('Une urne contient $n$ boules rouges et ${{k}}$ boules bleues, où $n$ est un entier '
          'supérieur ou égal à $2$. On tire une boule au hasard, on ne la remet pas dans l\'urne, '
          'puis on tire une seconde boule.\n\nOn note $R_1$ l\'évènement « la première boule est '
          'rouge » et $R_2$ « la seconde boule est rouge ».')
TOT_N = '(n+{{k}})'
TOT_N1 = '(n+{{eval:k-1}})'
ERR_REMISE_N = ('Le tirage est **sans remise** : au second tirage, il reste $n - 1$ rouges sur '
                '$n + {{eval:k-1}}$ boules.')
ERR_TOTAL_N = ('Au second tirage, l\'urne a perdu une boule : il en reste $n + {{eval:k-1}}$, pas '
               '$n + {{k}}$.')
ERR_SEULE_N = ('Tu as donné $P_{R_1} \\left( R_2 \\right)$ : il faut encore la multiplier par '
               '$P(R_1)=\\dfrac{n}{n+{{k}}}$.')
n2.append(variation(
    URNE_N + '\n\nExprime $P(R_1\\cap R_2)$ en fonction de $n$, sous la forme d\'une fraction.\n\n$P(R_1\\cap R_2)=?$',
    [var('k', '2..7')],
    '\\frac{n(n-1)}{' + TOT_N + TOT_N1 + '}',
    [erreur('\\frac{n^2}{' + TOT_N + '^2}', ERR_REMISE_N, 'Tirage lu avec remise'),
     erreur('\\frac{n(n-1)}{' + TOT_N + '^2}', ERR_TOTAL_N, 'Total non diminué'),
     erreur('\\frac{n-1}{n+{{eval:k-1}}}', ERR_SEULE_N, 'P_{R1}(R2) seule')],
    ['$P(R_1)=\\dfrac{n}{n+{{k}}}$ et, sachant $R_1$, il reste $n-1$ rouges sur $n+{{eval:k-1}}$ '
     'boules : $P_{R_1}(R_2)=\\dfrac{n-1}{n+{{eval:k-1}}}$.',
     '$P(R_1\\cap R_2)=P(R_1)\\times P_{R_1}(R_2)=\\dfrac{n}{n+{{k}}}\\times'
     '\\dfrac{n-1}{n+{{eval:k-1}}}=' + PRIMAIRE + '{ {{solution}} }$.'],
    'Fais comme avec des nombres : combien de boules, et combien de rouges, restent après le '
    'premier tirage ?'))
# Toute fraction égale est juste (forme factorisée ou développée) : l'élève trouve l'expression
n2[-1]['requiredForm'] = 'fraction'
v = {'k': 3}
n2s += [spec('En n : forme factorisée', 3, v, 'correct', ['\\frac{n(n-1)}{(n+3)(n+2)}']),
        spec('En n : produit écrit (pas une fraction)', 3, v, 'bad_form', ['\\frac{n}{n+3}\\times\\frac{n-1}{n+2}']),
        spec('En n : développée', 3, v, 'correct', ['\\frac{n^2-n}{n^2+5n+6}']),
        spec('En n : avec remise', 3, v, 'incorrect', ['\\frac{n^2}{(n+3)^2}'],
             'Le tirage est **sans remise** : au second tirage, il reste $n - 1$ rouges sur $n + 2$ '
             'boules.'),
        spec('En n : total non diminué', 3, v, 'incorrect', ['\\frac{n(n-1)}{(n+3)^2}'],
             'Au second tirage, l\'urne a perdu une boule : il en reste $n + 2$, pas $n + 3$.'),
        spec('En n : P_R1(R2) seule', 3, v, 'incorrect', ['\\frac{n-1}{n+2}'],
             'Tu as donné $P_{R_1} \\left( R_2 \\right)$ : il faut encore la multiplier par '
             '$P(R_1)=\\dfrac{n}{n+3}$.')]

ecrire('n2-deux-tirages-sans-remise', modele(
    RANG_N2, 'Deux tirages sans remise',
    'Deux tirages sans remise dans une urne de deux couleurs : lire la probabilité conditionnelle '
    'du second tirage, puis calculer celle d\'un chemin, en nombres ou en fonction de n.',
    3, n2, n2s, {'constraints': {'reducedFractions': 'off'}}))

print('N1 :', len(n1), 'variations,', len(n1s), 'specs ; N2 :', len(n2), 'variations,', len(n2s),
      'specs')
