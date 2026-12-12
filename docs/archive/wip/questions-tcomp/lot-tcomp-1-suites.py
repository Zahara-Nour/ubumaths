"""Écrit les 9 modèles du lot 1 « suites » des maths complémentaires de Terminale dans
scripts/questions/tcomp-1-suites/.

Phase 0 validée par David le 2026-12-11 (« je valide », § 9 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                   | Niveau |
| M1 | TCOMP-206 | Suites > Limites de suites > suites géométriques       | 1      |
| M2 | TCOMP-207 | Suites > Limites de suites > suites géométriques       | 2      |
| M3 | TCOMP-208 | Suites > Suites arithmético-géométriques > limite      | 3      |
| M4 | TCOMP-211 | Suites > Suites récurrentes > escalier                 | 3      |
| M5 | TCOMP-215 | Suites > Limites de suites > suites géométriques       | 5      |
| M6 | TCOMP-217 | Suites > Suites récurrentes (notion)                   | 3      |
| M7 | TCOMP-217 | Suites > Suites récurrentes (notion)                   | 4      |
| M8 | TCOMP-218 | Suites > Limites de suites (notion, comme 96b59ee9)    | 5      |
| M9 | TCOMP-332 | Suites > Limites de suites > comparaison et encadrement| 2      |

Décisions : L1 lot 1 « suites » puis lot 2 « limites de fonctions » ; L2 deux modèles pour 217
(lire, écrire) ; L3 π par la somme de Leibniz (pas de hasard) ; L4 variation a > 1 dans M3 (borne
a ⩾ 0). Bornes `lycee/tcomp.json` : 206 q ⩾ 0, 207 0 ⩽ q < 1, 208 a ⩾ 0 pour la limite, 332 admis.
Voisins à ne pas répéter : 1ebd1c86 (a·qⁿ + b, 209), 708f8a08 (somme en 1/r, 210), 81ff485d
(solution constante, 213), 9f14d672 (expression de uₙ, 214), 667a3618 (escalier tracé, 212).
S6 : aucune factorielle dans M8.

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-1-suites.py scripts/questions/tcomp-1-suites
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PINF = '+\\infty'
MINF = '-\\infty'
LIM_N = '\\displaystyle\\lim_{n\\to+\\infty}'
QUESTION_U = 'Détermine la limite de la suite $(u_n)$.\n\n$' + LIM_N + 'u_n=?$'


def spec(desc, vi, variables, answers, status, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in variables.items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(nom, noeud, point, title, description, level, variations, specs, delay=60,
           shared=None):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': shared if shared is not None else
         {'blankDefaults': {'acceptDecimal': True}, 'cleanCoefficients': True},
         'variations': variations}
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


def si(cond, alors, sinon):
    return '{{if:' + cond + '|' + alors + '|' + sinon + '}}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(*options):
    """Bloc choix : la bonne réponse en premier (case « 0 ») ; l'écran mélange."""
    return bloc('choix', *['- ' + o for o in options])


MODELES = []
GEO = 'Suites > Limites de suites > suites géométriques'

# --- M1, TCOMP-206 : limite de qⁿ, q ⩾ 0 ------------------------------------------------------

M_Q_GRAND_0 = 'Pour $q > 1$, les puissances $q^n$ grandissent sans limite : elles ne tendent pas vers $0$.'
M_Q_GRAND_M = 'Pour $q > 1$, les puissances $q^n$ sont positives et grandissent : la limite est $+\\infty$.'
M_Q_PETIT_P = 'Pour $0 < q < 1$, multiplier par $q$ rend le nombre plus petit : $q^n$ se rapproche de $0$.'
M_Q_PETIT_1 = 'Tous les termes sont plus petits que $1$ et diminuent : ils se rapprochent de $0$.'

V206_GRAND = variation(
    'Soit $(u_n)$ la suite définie pour tout entier naturel $n$ par $u_n={{eval:k/10;d}}^{n}$.\n\n'
    + QUESTION_U,
    [var('k', '11|12|15|20|25|30')],
    [case(PINF, erreur('0', M_Q_GRAND_0, 'Limite 0 pour une raison plus grande que 1'),
          erreur(MINF, M_Q_GRAND_M, 'Signe de la limite'))],
    ['$(u_n)$ est la suite géométrique $q^n$ de raison $q={{eval:k/10;d}}$, et $q>1$.',
     'Pour $q>1$, $' + LIM_N + 'q^n=+\\infty$.',
     '$$' + LIM_N + 'u_n=' + col(PINF) + '$$'],
    'Compare la raison $q$ à $1$.')
V206_PETIT = variation(
    'Soit $(u_n)$ la suite définie pour tout entier naturel $n$ par $u_n={{eval:k/10;d}}^{n}$.\n\n'
    + QUESTION_U,
    [var('k', '1..9')],
    [case('0', erreur(PINF, M_Q_PETIT_P, 'Limite +∞ pour une raison entre 0 et 1'),
          erreur('1', M_Q_PETIT_1, 'Limite 1'))],
    ['$(u_n)$ est la suite géométrique $q^n$ de raison $q={{eval:k/10;d}}$, et $0\\leqslant q<1$.',
     'Pour $0\\leqslant q<1$, $' + LIM_N + 'q^n=0$.',
     '$$' + LIM_N + 'u_n=' + col('0') + '$$'],
    'Compare la raison $q$ à $1$.')
V206_UN = variation(
    'La suite $(u_n)$ est géométrique de raison $1$ et de premier terme $u_0={{a}}$.\n\n' + QUESTION_U,
    [var('a', '2..9')],
    [case('{{a}}',
          erreur(PINF, 'Avec une raison égale à $1$, chaque terme est égal au précédent : la suite ne grandit pas.',
                 'Limite +∞ pour une raison égale à 1'),
          erreur('0', 'Avec une raison égale à $1$, chaque terme est égal au précédent : la suite ne diminue pas.',
                 'Limite 0 pour une raison égale à 1'),
          erreur('1', 'C\'est la raison qui vaut $1$ ; les termes, eux, sont tous égaux à $u_0$.',
                 'Confusion entre la raison et les termes'))],
    ['Pour tout $n$, $u_n=u_0\\times1^n=u_0={{a}}$ : la suite est constante.',
     '$$' + LIM_N + 'u_n=' + col('{{a}}') + '$$'],
    'Écris $u_n$ en fonction de $u_0$ et de la raison.')
V206_CHOIX = variation(
    'Soit $q$ un réel positif ou nul. Pour quelles valeurs de $q$ la suite $(q^n)$ converge-t-elle vers $0$ ?\n\n'
    + choix('$0\\leqslant q<1$', '$q>1$', '$q=1$', '$q\\leqslant1$'),
    [], [case('0')],
    ['Pour $0\\leqslant q<1$, $' + LIM_N + 'q^n=0$ ; pour $q=1$, la suite est constante égale à $1$ ;'
     ' pour $q>1$, elle tend vers $+\\infty$.',
     'La bonne réponse est donc $' + col('0\\leqslant q<1') + '$, sans $q=1$.'],
    'Que vaut $1^n$ ? Que fait $2^n$ quand $n$ grandit ?')

MODELES.append(modele(
    '01-limite-de-q-puissance-n', GEO, 'TCOMP-206',
    'Cours : limite de qⁿ, raison positive',
    'Limite de la suite géométrique qⁿ selon q ⩾ 0 : q > 1, 0 ⩽ q < 1, q = 1 ; question de cours en choix',
    1, [V206_GRAND, V206_PETIT, V206_UN, V206_CHOIX],
    [spec('q = 1,5 : +∞', 0, {'k': 15}, PINF, 'correct'),
     spec('Erreur : 0', 0, {'k': 15}, '0', 'incorrect', M_Q_GRAND_0),
     spec('Erreur : −∞', 0, {'k': 15}, MINF, 'incorrect', M_Q_GRAND_M),
     spec('q = 0,8 : 0', 1, {'k': 8}, '0', 'correct'),
     spec('Erreur : +∞', 1, {'k': 8}, PINF, 'incorrect', M_Q_PETIT_P),
     spec('Erreur : 1', 1, {'k': 8}, '1', 'incorrect', M_Q_PETIT_1),
     spec('u₀ = 5 : 5', 2, {'a': 5}, '5', 'correct'),
     spec('Erreur : 1', 2, {'a': 5}, '1', 'incorrect',
          'C\'est la raison qui vaut $1$ ; les termes, eux, sont tous égaux à $u_0$.'),
     spec('Choix : 0 ⩽ q < 1', 3, {}, '0', 'correct'),
     spec('Choix : q ⩽ 1', 3, {}, '3', 'incorrect')]))

# --- M2, TCOMP-207 : limite de 1 + q + … + qⁿ, 0 ⩽ q < 1 -----------------------------------------

M_PLUS = 'La limite de $1+q+\\cdots+q^n$ est $\\dfrac{1}{1-q}$, avec un signe moins au dénominateur.'
M_MOINS = 'Tu as calculé $1 - q$ : la limite est son inverse, $\\dfrac{1}{1-q}$.'
M_Q_SUR = 'La somme commence par $1 = q^0$ : sa limite est $\\dfrac{1}{1-q}$, pas $\\dfrac{q}{1-q}$.'
M_INF = 'Les termes ajoutés deviennent très petits : pour $0\\leqslant q<1$, la somme a une limite finie.'
STEP_FORMULE = ('Pour $0\\leqslant q<1$, $' + LIM_N + '\\left(1+q+q^2+\\cdots+q^n\\right)=\\dfrac{1}{1-q}$.')

V207_FRACTION = variation(
    'Pour tout entier naturel $n$, on pose $S_n=1+\\dfrac{ {{p}} }{ {{r}} }+\\left(\\dfrac{ {{p}} }{ {{r}} }\\right)^{2}'
    '+\\cdots+\\left(\\dfrac{ {{p}} }{ {{r}} }\\right)^{n}$.\n\nDétermine la limite de la suite $(S_n)$.\n\n$'
    + LIM_N + 'S_n=?$',
    [var('r', '3..5'), var('p', '2..4')],
    [case('{{eval:r/(r-p)}}',
          erreur('{{eval:r/(r+p)}}', M_PLUS, 'Formule 1/(1 + q)'),
          erreur('{{eval:(r-p)/r}}', M_MOINS, 'Formule 1 − q'),
          erreur('{{eval:p/(r-p)}}', M_Q_SUR, 'Formule q/(1 − q)'))],
    ['$S_n$ est la somme des termes de la suite géométrique de raison $q=\\dfrac{ {{p}} }{ {{r}} }$, et $0\\leqslant q<1$.',
     STEP_FORMULE,
     '$1-q=\\dfrac{ {{eval:r-p}} }{ {{r}} }$, donc $' + LIM_N + 'S_n=' + col('{{eval:r/(r-p)}}') + '$.'],
    'Repère la raison $q$, puis utilise la limite du cours.',
    ['p < r', 'p*2 != r'])
V207_DECIMAL = variation(
    'Pour tout entier naturel $n$, on pose $S_n=1+{{eval:k/10;d}}+{{eval:k/10;d}}^{2}+\\cdots+{{eval:k/10;d}}^{n}$.'
    '\n\nDétermine la limite de la suite $(S_n)$.\n\n$' + LIM_N + 'S_n=?$',
    [var('k', '2|4|5|6|8')],
    [case('{{eval:10/(10-k)}}',
          erreur('{{eval:10/(10+k)}}', M_PLUS, 'Formule 1/(1 + q)'),
          erreur('{{eval:(10-k)/10;d}}', M_MOINS, 'Formule 1 − q'),
          erreur(PINF, M_INF, 'Limite +∞'))],
    ['$S_n$ est la somme des termes de la suite géométrique de raison $q={{eval:k/10;d}}$, et $0\\leqslant q<1$.',
     STEP_FORMULE,
     '$1-q={{eval:(10-k)/10;d}}$, donc $' + LIM_N + 'S_n=\\dfrac{1}{ {{eval:(10-k)/10;d}} }='
     + col('{{eval:10/(10-k)}}') + '$.'],
    'Repère la raison $q$, puis utilise la limite du cours.')
V207_CHOIX = variation(
    'Soit $q$ un réel tel que $0\\leqslant q<1$. Quelle est la limite de la suite $(S_n)$ définie par'
    ' $S_n=1+q+q^2+\\cdots+q^n$ ?\n\n'
    + choix('$\\dfrac{1}{1-q}$', '$\\dfrac{1}{1+q}$', '$\\dfrac{q}{1-q}$', '$+\\infty$'),
    [], [case('0')],
    ['$S_n=\\dfrac{1-q^{n+1}}{1-q}$ et, comme $0\\leqslant q<1$, $' + LIM_N + 'q^{n+1}=0$.',
     'Donc $' + LIM_N + 'S_n=' + col('\\dfrac{1}{1-q}') + '$.'],
    'Essaie avec $q=0$ : que vaut $S_n$ ?')
V207_PREMIER = variation(
    'La suite $(u_n)$ est géométrique de premier terme $u_0={{a}}$ et de raison ${{eval:k/10;d}}$.'
    ' Pour tout entier naturel $n$, on pose $S_n=u_0+u_1+\\cdots+u_n$.\n\nDétermine la limite de la'
    ' suite $(S_n)$.\n\n$' + LIM_N + 'S_n=?$',
    [var('a', '2..9'), var('k', '2|5|6|8')],
    [case('{{eval:10*a/(10-k)}}',
          erreur('{{eval:10/(10-k)}}', 'Chaque terme est $u_0$ fois une puissance de $q$ : multiplie aussi la limite par $u_0$.',
                 'Premier terme oublié'),
          erreur('{{eval:10*a/(10+k)}}', M_PLUS, 'Formule 1/(1 + q)'),
          erreur(PINF, M_INF, 'Limite +∞'))],
    ['$S_n={{a}}\\left(1+q+\\cdots+q^n\\right)$ avec $q={{eval:k/10;d}}$, et $0\\leqslant q<1$.',
     STEP_FORMULE,
     'Donc $' + LIM_N + 'S_n={{a}}\\times\\dfrac{1}{ {{eval:(10-k)/10;d}} }=' + col('{{eval:10*a/(10-k)}}') + '$.'],
    'Mets $u_0$ en facteur dans $S_n$.')

MODELES.append(modele(
    '02-limite-somme-geometrique', GEO, 'TCOMP-207',
    'Cours : limite de 1 + q + … + qⁿ, raison entre 0 et 1',
    'Limite de la somme des termes d\'une suite géométrique de raison 0 ⩽ q < 1 : raison fraction, décimale, premier terme différent de 1 ; formule du cours en choix',
    2, [V207_FRACTION, V207_DECIMAL, V207_CHOIX, V207_PREMIER],
    [spec('q = 3/4 : 4', 0, {'r': 4, 'p': 3}, '4', 'correct'),
     spec('Erreur : 1/(1 + q) = 4/7', 0, {'r': 4, 'p': 3}, '\\frac{4}{7}', 'incorrect', M_PLUS),
     spec('Erreur : 1 − q = 1/4', 0, {'r': 4, 'p': 3}, '\\frac{1}{4}', 'incorrect', M_MOINS),
     spec('Erreur : q/(1 − q) = 3', 0, {'r': 4, 'p': 3}, '3', 'incorrect', M_Q_SUR),
     spec('q = 0,8 : 5', 1, {'k': 8}, '5', 'correct'),
     spec('q = 0,2 : 1,25', 1, {'k': 2}, '1,25', 'correct'),
     spec('q = 0,2 : 5/4', 1, {'k': 2}, '\\frac{5}{4}', 'correct'),
     spec('Erreur : +∞', 1, {'k': 8}, PINF, 'incorrect', M_INF),
     spec('Choix : 1/(1 − q)', 2, {}, '0', 'correct'),
     spec('Choix : +∞', 2, {}, '3', 'incorrect'),
     spec('u₀ = 3, q = 0,5 : 6', 3, {'a': 3, 'k': 5}, '6', 'correct'),
     spec('Erreur : premier terme oublié', 3, {'a': 3, 'k': 5}, '2', 'incorrect',
          'Chaque terme est $u_0$ fois une puissance de $q$ : multiplie aussi la limite par $u_0$.')]))

# --- M3, TCOMP-208 : suite arithmético-géométrique, la reconnaître et sa limite ------------------

V208_RECONNAITRE = variation(
    'Laquelle de ces relations, vraie pour tout entier naturel $n$, définit une suite'
    ' arithmético-géométrique ?\n\n'
    + choix('$u_{n+1}={{eval:k/10;d}}u_n+{{b}}$', '$u_{n+1}={{eval:k/10;d}}u_n+{{b}}n$',
            '$u_{n+1}=u_n^2+{{b}}$', '$u_n={{eval:k/10;d}}n+{{b}}$'),
    [var('k', '2..9'), var('b', '2..9')], [case('0')],
    ['Une suite arithmético-géométrique vérifie $u_{n+1}=au_n+b$, avec $a$ et $b$ deux réels'
     ' **constants**.',
     '$u_{n+1}={{eval:k/10;d}}u_n+{{b}}n$ ajoute un terme qui dépend de $n$, $u_n^2$ n\'est pas'
     ' de la forme $au_n$, et $u_n={{eval:k/10;d}}n+{{b}}$ est une suite arithmétique donnée'
     ' par une formule explicite.',
     'La bonne réponse est $' + col('u_{n+1}={{eval:k/10;d}}u_n+{{b}}') + '$.'],
    'Cherche la forme $u_{n+1}=au_n+b$, avec $a$ et $b$ qui ne dépendent pas de $n$.')

M_PART = 'Les ${{p}}~\\%$ qui partent ne restent pas : il en reste $100-{{p}}$ pour cent.'
M_POURCENT = 'Un pourcentage s\'écrit en coefficient : divise par $100$.'
M_HAUSSE = 'Des abonnés partent : le coefficient multiplicateur est plus petit que $1$.'
M_SIGNE_B = 'Les nouveaux abonnés s\'ajoutent : $b$ est positif.'

V208_MODELISER = variation(
    'Un club de sport compte ${{u0}}$ abonnés au 1er janvier 2026. Chaque année, ${{p}}~\\%$ des'
    ' abonnés partent et ${{b}}$ nouveaux abonnés arrivent. On note $u_n$ le nombre d\'abonnés au'
    ' 1er janvier de l\'année $2026+n$.\n\nComplète la relation, vraie pour tout entier naturel $n$.'
    '\n\n$u_{n+1}=?\\,u_n+?$',
    [var('u0', '200|300|400|500|600'), var('p', '5|10|15|20|25'), var('b', '20|30|40|50|60')],
    [case('{{eval:(100-p)/100;d}}',
          erreur('{{eval:p/100;d}}', M_PART, 'Part qui part au lieu de la part qui reste'),
          erreur('{{eval:100-p}}', M_POURCENT, 'Pourcentage non converti'),
          erreur('{{eval:(100+p)/100;d}}', M_HAUSSE, 'Hausse au lieu de baisse')),
     case('{{b}}', erreur('{{eval:-b}}', M_SIGNE_B, 'Signe de b'))],
    ['Il reste $100-{{p}}={{eval:100-p}}$ pour cent des abonnés, soit $u_n\\times{{eval:(100-p)/100;d}}$.',
     'On ajoute les ${{b}}$ nouveaux abonnés : $u_{n+1}=' + col('{{eval:(100-p)/100;d}}') + 'u_n+'
     + col('{{b}}') + '$.'],
    'Baisser de $t~\\%$, c\'est multiplier par $1-\\dfrac{t}{100}$.')

M_B_LIM = 'Le nombre $b$ ajouté à chaque étape n\'est pas la limite : cherche la suite constante $\\ell=a\\ell+b$.'
M_ZERO = 'C\'est $u_n-\\ell$ qui tend vers $0$ ; $u_n$, lui, tend vers $\\ell$.'
M_DIVERGE = 'Le coefficient $a$ est compris entre $0$ et $1$ : la suite a une limite finie.'

V208_CONVERGE = variation(
    'La suite $(u_n)$ est définie par $u_0={{u0}}$ et, pour tout entier naturel $n$,'
    ' $u_{n+1}={{eval:k/10;d}}u_n{{eval:m*(10-k);+}}$.\n\n' + QUESTION_U,
    [var('k', '1..9'), var('m', '1..9;±'), var('u0', '0..20')],
    [case('{{eval:10*m}}',
          erreur('{{eval:m*(10-k)}}', M_B_LIM, 'b pris pour la limite'),
          erreur('0', M_ZERO, 'Limite 0'),
          erreur(PINF, M_DIVERGE, 'Limite +∞'))],
    ['Solution constante : $\\ell={{eval:k/10;d}}\\ell{{eval:m*(10-k);+}}$ donne $\\ell={{eval:10*m}}$.',
     '$v_n=u_n-{{eval:10*m;()}}$ est géométrique de raison ${{eval:k/10;d}}$, et $0\\leqslant{{eval:k/10;d}}<1$ :'
     ' $' + LIM_N + 'v_n=0$.',
     'Donc $' + LIM_N + 'u_n=' + col('{{eval:10*m}}') + '$.'],
    'Cherche d\'abord la suite constante, puis la limite de $u_n-\\ell$.',
    ['u0 != 10*m'])

M_INVERSE = 'Regarde le signe de $u_0-\\ell$ : il donne celui des termes $u_n-\\ell$.'
M_L = 'Le coefficient est plus grand que $1$ : $u_n-\\ell$ s\'éloigne de $0$, la suite ne tend pas vers $\\ell$.'

V208_DIVERGE = variation(
    'La suite $(u_n)$ est définie par $u_0={{eval:L+d}}$ et, pour tout entier naturel $n$,'
    ' $u_{n+1}={{a}}u_n{{eval:L*(1-a);+}}$.\n\n' + QUESTION_U,
    [var('a', '2..4'), var('L', '1..5;±'), var('d', '1..3;±')],
    [case(si('d>0', PINF, MINF),
          erreur(si('d>0', MINF, PINF), M_INVERSE, 'Signe de la limite'),
          erreur('{{L}}', M_L, 'Limite ℓ alors que a > 1'))],
    ['Solution constante : $\\ell={{a}}\\ell{{eval:L*(1-a);+}}$ donne $\\ell={{L}}$.',
     '$v_n=u_n-{{eval:L;()}}$ est géométrique de raison ${{a}}$ et de premier terme $v_0={{d}}$ :'
     ' $v_n={{d}}\\times{{a}}^n$.',
     'Comme ${{a}}>1$, $' + LIM_N + '{{a}}^n=+\\infty$ ; $v_0$ est ' + si('d>0', 'positif', 'négatif')
     + ', donc $' + LIM_N + 'u_n=' + col(si('d>0', PINF, MINF)) + '$.'],
    'Cherche la suite constante $\\ell$, puis regarde la raison et le signe de $u_0-\\ell$.')

MODELES.append(modele(
    '03-suite-arithmetico-geometrique-limite', 'Suites > Suites arithmético-géométriques > limite',
    'TCOMP-208',
    'Suite arithmético-géométrique : la reconnaître, sa limite',
    'Reconnaître uₙ₊₁ = auₙ + b (choix), modéliser une situation (a et b), limite pour 0 < a < 1 et pour a > 1 (+∞ ou −∞ selon u₀ − ℓ)',
    3, [V208_RECONNAITRE, V208_MODELISER, V208_CONVERGE, V208_DIVERGE],
    [spec('Choix : uₙ₊₁ = auₙ + b', 0, {'k': 8, 'b': 3}, '0', 'correct'),
     spec('Choix : terme en n', 0, {'k': 8, 'b': 3}, '1', 'incorrect'),
     spec('20 % partent, 50 arrivent', 1, {'u0': 400, 'p': 20, 'b': 50}, ['0,8', '50'], 'correct'),
     spec('Erreur : 0,2', 1, {'u0': 400, 'p': 20, 'b': 50}, ['0,2', '50'], 'incorrect',
          'Les $20~\\%$ qui partent ne restent pas : il en reste $100 - 20$ pour cent.'),
     spec('Erreur : 80', 1, {'u0': 400, 'p': 20, 'b': 50}, ['80', '50'], 'incorrect', M_POURCENT),
     spec('Erreur : 1,2', 1, {'u0': 400, 'p': 20, 'b': 50}, ['1,2', '50'], 'incorrect', M_HAUSSE),
     spec('Erreur : −50', 1, {'u0': 400, 'p': 20, 'b': 50}, ['0,8', '-50'], 'incorrect', M_SIGNE_B),
     spec('a = 0,6, ℓ = 30', 2, {'k': 6, 'm': 3, 'u0': 5}, '30', 'correct'),
     spec('Erreur : b = 12', 2, {'k': 6, 'm': 3, 'u0': 5}, '12', 'incorrect', M_B_LIM),
     spec('Erreur : 0', 2, {'k': 6, 'm': 3, 'u0': 5}, '0', 'incorrect', M_ZERO),
     spec('ℓ = −20', 2, {'k': 5, 'm': -2, 'u0': 0}, '-20', 'correct'),
     spec('a = 2, ℓ = 3, u₀ = 5 : +∞', 3, {'a': 2, 'L': 3, 'd': 2}, PINF, 'correct'),
     spec('Erreur : −∞', 3, {'a': 2, 'L': 3, 'd': 2}, MINF, 'incorrect', M_INVERSE),
     spec('Erreur : 3', 3, {'a': 2, 'L': 3, 'd': 2}, '3', 'incorrect', M_L),
     spec('a = 3, ℓ = −2, u₀ = −3 : −∞', 3, {'a': 3, 'L': -2, 'd': -1}, MINF, 'correct')]))

# --- M4, TCOMP-211 : construire l'escalier ----------------------------------------------------

ESCALIER_CONSIGNE = ('On a tracé la courbe $\\mathcal{C}_f$ et la droite d\'équation $y=x$.\n\n'
                     'Construis l\'escalier : place $u_1$, $u_2$ et $u_3$ sur l\'axe des abscisses.\n\n')
ESCALIER_STEPS = [
    'De $u_0$, on monte (ou on descend) verticalement jusqu\'à $\\mathcal{C}_f$ : l\'ordonnée du point'
    ' atteint est $u_1=f(u_0)$.',
    'On va horizontalement jusqu\'à la droite $y=x$, puis verticalement jusqu\'à l\'axe : on y lit $u_1$.'
    ' On recommence à partir de $u_1$ pour $u_2$, puis $u_3$.',
]
ESCALIER_HINT = ('De $u_0$, va verticalement jusqu\'à la courbe, puis horizontalement jusqu\'à la'
                 ' droite $y=x$ : tu es au-dessus de $u_1$.')

V211_RACINE = variation(
    'La suite $(u_n)$ est définie par $u_0=0$ et $u_{n+1}=f(u_n)$, où $f(x)=\\sqrt{ {{a}}x+{{eval:a+1}} }$.\n\n'
    + ESCALIER_CONSIGNE
    + bloc('courbe', 'x: -0.5 ; {{eval:a+2}}', 'y: -0.5 ; {{eval:a+2}}',
           'u(0) = 0 ; u(n+1) = sqrt({{a}}*u(n)+{{eval:a+1}}) pour n de 0 à 3 construire 3 nom=C_f',
           'taille: moyenne',
           'description: Courbe de la fonction f et droite d\'équation y = x ; u_0 = 0 est marqué sur l\'axe des abscisses.'),
    [var('a', '2..4')], [],
    ESCALIER_STEPS + ['On obtient $u_1=\\sqrt{ {{eval:a+1}} }$, puis des termes qui se rapprochent de'
                      ' $' + col('{{eval:a+1}}') + '$, abscisse du point d\'intersection de'
                      ' $\\mathcal{C}_f$ et de la droite.'],
    ESCALIER_HINT)
V211_AFFINE = variation(
    'La suite $(u_n)$ est définie par $u_0=0$ et $u_{n+1}=f(u_n)$, où $f(x)=0{,}5x+{{c}}$.\n\n'
    + ESCALIER_CONSIGNE
    + bloc('courbe', 'x: -0.5 ; {{eval:2*c+1}}', 'y: -0.5 ; {{eval:2*c+1}}',
           'u(0) = 0 ; u(n+1) = 0.5*u(n)+{{c}} pour n de 0 à 3 construire 3 nom=C_f',
           'taille: moyenne',
           'description: Droite représentant la fonction f et droite d\'équation y = x ; u_0 = 0 est marqué sur l\'axe des abscisses.'),
    [var('c', '2..3')], [],
    ESCALIER_STEPS + ['On obtient $u_1={{c}}$, $u_2={{eval:1.5*c;d}}$, $u_3={{eval:1.75*c;d}}$ : les termes'
                      ' se rapprochent de $' + col('{{eval:2*c}}') + '$.'],
    ESCALIER_HINT)
V211_SPIRALE = variation(
    'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=f(u_n)$, où $f(x)=\\dfrac{6}{x+1}$.\n\n'
    + ESCALIER_CONSIGNE
    + bloc('courbe', 'x: -0.5 ; 4', 'y: -0.5 ; 4',
           'u(0) = 1 ; u(n+1) = 6/(u(n)+1) pour n de 0 à 3 construire 3 nom=C_f',
           'taille: moyenne',
           'description: Courbe de la fonction f et droite d\'équation y = x ; u_0 = 1 est marqué sur l\'axe des abscisses.'),
    [], [],
    ESCALIER_STEPS + ['On obtient $u_1=3$, $u_2=1{,}5$, $u_3=2{,}4$ : $f$ est décroissante, l\'escalier'
                      ' tourne en spirale autour de $' + col('2') + '$.'],
    ESCALIER_HINT)

MODELES.append(modele(
    '04-construire-escalier', 'Suites > Suites récurrentes > escalier', 'TCOMP-211',
    'uₙ₊₁ = f(uₙ) : construire l\'escalier',
    'Placer u₁, u₂, u₃ sur l\'axe en construisant l\'escalier (outil construire N) : racine, affine, spirale avec 6/(x + 1)',
    3, [V211_RACINE, V211_AFFINE, V211_SPIRALE],
    [spec('√(2x + 3) : 1,73 ; 2,54 ; 2,84', 0, {'a': 2}, ['1.73', '1.73;2.54', '1.73;2.54;2.84'], 'correct'),
     spec('Erreur : termes posés à la limite', 0, {'a': 2}, ['3', '3;3', '3;3;3'], 'incorrect'),
     spec('0,5x + 2 : 2 ; 3 ; 3,5', 1, {'c': 2}, ['2', '2;3', '2;3;3.5'], 'correct'),
     spec('Erreur : u₁ = u₀', 1, {'c': 2}, ['0', '0;2', '0;2;3'], 'incorrect'),
     spec('6/(x + 1) : 3 ; 1,5 ; 2,4', 2, {}, ['3', '3;1.5', '3;1.5;2.4'], 'correct'),
     spec('Erreur : escalier croissant', 2, {}, ['3', '3;3.5', '3;3.5;3.8'], 'incorrect')],
    delay=120, shared={}))

# --- M5, TCOMP-215 : démontrer la limite de 1 + q + … + qⁿ --------------------------------------

INTRO_215 = ('Soit $q$ un réel tel que $0\\leqslant q<1$. Pour tout entier naturel $n$, on pose'
             ' $S_n=1+q+q^2+\\cdots+q^n$. On démontre que $' + LIM_N + 'S_n=\\dfrac{1}{1-q}$.\n\n')
M_DERNIER = 'Le dernier terme de $q S_n$ est $q\\times q^n=q^{n+1}$.'
M_SIGNE_215 = 'On calcule $S_n - q S_n$ : le $1$ de $S_n$ reste, le $q^{n + 1}$ de $q S_n$ est retranché.'

V215_DIFF = variation(
    INTRO_215 + 'On a $qS_n=q+q^2+\\cdots+q^{n+1}$. Complète en simplifiant.\n\n$S_n-qS_n=?$',
    [], [case('1-q^{n+1}',
              erreur('1-q^n', M_DERNIER, 'Dernier terme q^n au lieu de q^(n+1)'),
              erreur('q^{n+1}-1', M_SIGNE_215, 'Signes échangés'),
              erreur('1-q', 'Les termes de $q$ à $q^n$ s\'en vont, mais le dernier terme de $qS_n$ est $q^{n+1}$.',
                     'Seul le premier terme gardé'))],
    ['Dans $S_n-qS_n$, les termes $q$, $q^2$, …, $q^n$ apparaissent dans les deux sommes et s\'en vont.',
     'Il reste le $1$ de $S_n$ et le $q^{n+1}$ de $qS_n$ : $S_n-qS_n=' + col('1-q^{n+1}') + '$.'],
    'Écris $S_n$ et $qS_n$ l\'une sous l\'autre : quels termes se retrouvent dans les deux ?')
V215_SN = variation(
    INTRO_215 + 'On a $S_n-qS_n=1-q^{n+1}$, et $q\\neq1$. Complète.\n\n$S_n=?$',
    [], [case('\\frac{1-q^{n+1}}{1-q}',
              erreur('\\frac{1-q^n}{1-q}', 'Recopie le numérateur sans le changer : c\'est $1-q^{n+1}$.',
                     'Exposant n au lieu de n + 1'),
              erreur('\\frac{1-q^{n+1}}{1+q}', 'On factorise : $S_n - q S_n = S_n \\left( 1 - q \\right)$.', 'Dénominateur 1 + q'),
              erreur('(1-q^{n+1})(1-q)', 'Pour isoler $S_n$ dans $S_n(1-q)=1-q^{n+1}$, on divise par $1-q$.',
                     'Multiplication au lieu de division'))],
    ['$S_n-qS_n=S_n(1-q)$, donc $S_n(1-q)=1-q^{n+1}$.',
     'Comme $q\\neq1$, $1-q\\neq0$ et $S_n=' + col('\\dfrac{1-q^{n+1}}{1-q}') + '$.'],
    'Factorise $S_n-qS_n$ par $S_n$.')
V215_POURQUOI = variation(
    INTRO_215 + 'On a $S_n=\\dfrac{1-q^{n+1}}{1-q}$. Pourquoi $' + LIM_N + 'q^{n+1}=0$ ?\n\n'
    + choix('Car $0\\leqslant q<1$ : c\'est la limite d\'une suite géométrique de raison positive plus petite que $1$.',
            'Car $n+1$ tend vers $+\\infty$, et toute puissance d\'exposant infini tend vers $0$.',
            'Car $q^{n+1}<1$ pour tout entier naturel $n$.',
            'Car la suite $(S_n)$ converge.'),
    [], [case('0')],
    ['Pour $0\\leqslant q<1$, $' + LIM_N + 'q^n=0$, donc aussi $' + LIM_N + 'q^{n+1}=0$.',
     'L\'exposant seul ne suffit pas : $2^{n+1}$ tend vers $+\\infty$. Et que la suite $(S_n)$ converge est'
     ' ce qu\'on veut démontrer : on ne peut pas s\'en servir.',
     'La bonne réponse : $' + col('0\\leqslant q<1') + '$, limite d\'une suite géométrique.'],
    'Que fait $2^{n+1}$ quand $n$ grandit ? Qu\'est-ce qui change avec $q$ ?')
V215_LIMITE = variation(
    INTRO_215 + 'On a $S_n=\\dfrac{1-q^{n+1}}{1-q}$ et $' + LIM_N + 'q^{n+1}=0$. Complète.\n\n$'
    + LIM_N + 'S_n=?$',
    [], [case('\\frac{1}{1-q}',
              erreur('\\frac{1-q^{n+1}}{1-q}', 'Une limite ne dépend plus de $n$ : remplace $q^{n+1}$ par sa limite.',
                     'n encore présent'),
              erreur('0', 'C\'est $q^{n + 1}$ qui tend vers $0$, pas $S_n$ : le numérateur tend vers $1$.',
                     'Limite 0'),
              erreur('1-q', 'Le numérateur tend vers $1$ ; le dénominateur $1-q$ reste au dénominateur.',
                     'Dénominateur perdu'))],
    ['Le numérateur $1-q^{n+1}$ tend vers $1-0=1$ ; le dénominateur $1-q$ ne dépend pas de $n$.',
     'Donc $' + LIM_N + 'S_n=' + col('\\dfrac{1}{1-q}') + '$.'],
    'Remplace $q^{n+1}$ par sa limite.')
V215_RANGER = variation(
    INTRO_215 + 'Remets les étapes de la démonstration dans l\'ordre.\n\n'
    + bloc('ranger', 'signe: aucun',
           '- On écrit $qS_n=q+q^2+\\cdots+q^{n+1}$.',
           '- Par différence, les termes communs s\'en vont : $S_n-qS_n=1-q^{n+1}$.',
           '- Comme $q\\neq1$, on divise par $1-q$ : $S_n=\\dfrac{1-q^{n+1}}{1-q}$.',
           '- Comme $0\\leqslant q<1$, $' + LIM_N + 'q^{n+1}=0$.',
           '- Donc $' + LIM_N + 'S_n=\\dfrac{1}{1-q}$.'),
    [], [],
    ['On calcule d\'abord $qS_n$, puis $S_n-qS_n$, qui donne $S_n$.',
     'On passe ensuite à la limite, avec celle de $q^{n+1}$.'],
    'Avant de passer à la limite, il faut une formule de $S_n$ sans « $\\cdots$ ».')

MODELES.append(modele(
    '05-demontrer-limite-somme-geometrique', GEO, 'TCOMP-215',
    'Démontrer la limite de 1 + q + … + qⁿ quand 0 ⩽ q < 1',
    'Démonstration à trous : Sₙ − qSₙ (case), Sₙ (case), pourquoi qⁿ⁺¹ → 0 (choix), limite (case) ; étapes à ranger',
    5, [V215_DIFF, V215_SN, V215_POURQUOI, V215_LIMITE, V215_RANGER],
    [spec('1 − qⁿ⁺¹', 0, {}, '1-q^{n+1}', 'correct'),
     spec('Erreur : 1 − qⁿ', 0, {}, '1-q^n', 'incorrect', M_DERNIER),
     spec('Erreur : signes', 0, {}, 'q^{n+1}-1', 'incorrect', M_SIGNE_215),
     spec('Sₙ', 1, {}, '\\frac{1-q^{n+1}}{1-q}', 'correct'),
     spec('Erreur : 1 + q', 1, {}, '\\frac{1-q^{n+1}}{1+q}', 'incorrect', 'On factorise : $S_n - q S_n = S_n \\left( 1 - q \\right)$.'),
     spec('Choix : raison', 2, {}, '0', 'correct'),
     spec('Choix : exposant', 2, {}, '1', 'incorrect'),
     spec('1/(1 − q)', 3, {}, '\\frac{1}{1-q}', 'correct'),
     spec('Erreur : 0', 3, {}, '0', 'incorrect',
          'C\'est $q^{n + 1}$ qui tend vers $0$, pas $S_n$ : le numérateur tend vers $1$.'),
     spec('Étapes dans l\'ordre', 4, {}, ['4', '0', '1', '2', '3'], 'correct'),
     spec('Erreur : division avant la différence', 4, {}, ['4', '1', '0', '2', '3'], 'incorrect')],
    delay=90, shared={'cleanCoefficients': True}))

# --- M6, TCOMP-217 : lire un programme qui calcule les termes ----------------------------------


def programme_u(u0, relation):
    return bloc('python', 'def u(n):', '    x = ' + u0, '    for k in range(n):',
                '        x = ' + relation, '    return x')


M_UN_TOUR = 'Un seul tour de boucle : `u(3)` applique la relation $3$ fois à partir de $u_0$.'
M_DEUX_TOURS = 'Tu t\'es arrêté un tour trop tôt : `range(3)` fait tourner la boucle $3$ fois.'
M_QUATRE = 'Un tour de trop : `u(3)` part de $u_0$ et applique la relation $3$ fois, pas $4$.'


def lire(u0_txt, relation_py, relation_math, variables, x1, x2, x3, x4, conditions=None):
    return variation(
        'On considère la fonction Python suivante.\n\n' + programme_u(u0_txt, relation_py)
        + '\n\nQue renvoie `u(3)` ?\n\n$?$',
        variables,
        [case(x3, erreur(x1, M_UN_TOUR, 'Un seul tour'), erreur(x2, M_DEUX_TOURS, 'Un tour de moins'),
              erreur(x4, M_QUATRE, 'Un tour de plus'))],
        ['`u(n)` calcule le terme $u_n$ de la suite définie par $u_0=' + u0_txt + '$ et $u_{n+1}='
         + relation_math + '$ : la boucle fait $n$ tours.',
         'Avec `n = 3` : $u_1=' + x1 + '$, $u_2=' + x2 + '$, puis $u_3=' + col(x3) + '$.'],
        'Fais un tableau de la valeur de `x` après chaque tour de boucle.',
        conditions)


V217_AFFINE = lire('{{u0}}', '{{a}} * x - {{b}}', '{{a}}u_n-{{b}}',
                   [var('u0', '1..4'), var('a', '2..3'), var('b', '1..5'),
                    var('x1', 'eval:a*u0-b'), var('x2', 'eval:a*x1-b'), var('x3', 'eval:a*x2-b'),
                    var('x4', 'eval:a*x3-b')],
                   '{{x1}}', '{{x2}}', '{{x3}}', '{{x4}}', ['x1 > u0'])
V217_CARRE = lire('1', 'x ** 2 + {{c}}', 'u_n^2+{{c}}',
                  [var('c', '1..2'), var('x1', 'eval:1+c'), var('x2', 'eval:x1*x1+c'),
                   var('x3', 'eval:x2*x2+c'), var('x4', 'eval:x3*x3+c')],
                  '{{x1}}', '{{x2}}', '{{x3}}', '{{x4}}')
V217_DECIMAL = lire('0', '0.5 * x + {{b}}', '0{,}5u_n+{{b}}',
                    [var('b', '2|4|6|8')],
                    '{{b}}', '{{eval:1.5*b;d}}', '{{eval:1.75*b;d}}', '{{eval:1.875*b;d}}')

MODELES.append(modele(
    '06-lire-termes-successifs-python', 'Suites > Suites récurrentes', 'TCOMP-217',
    'Termes successifs d\'une suite récurrente : lire un programme Python',
    'Que renvoie u(3) ? Fonction Python à boucle for qui calcule uₙ pour uₙ₊₁ = auₙ − b, uₙ² + c, 0,5uₙ + b',
    3, [V217_AFFINE, V217_CARRE, V217_DECIMAL],
    [spec('u₀ = 2, 3x − 1 : 41', 0,
          {'u0': 2, 'a': 3, 'b': 1, 'x1': 5, 'x2': 14, 'x3': 41, 'x4': 122}, '41', 'correct'),
     spec('Erreur : 14', 0, {'u0': 2, 'a': 3, 'b': 1, 'x1': 5, 'x2': 14, 'x3': 41, 'x4': 122},
          '14', 'incorrect', M_DEUX_TOURS),
     spec('Erreur : 122', 0, {'u0': 2, 'a': 3, 'b': 1, 'x1': 5, 'x2': 14, 'x3': 41, 'x4': 122},
          '122', 'incorrect', M_QUATRE),
     spec('x² + 1 : 26', 1, {'c': 1, 'x1': 2, 'x2': 5, 'x3': 26, 'x4': 677}, '26', 'correct'),
     spec('Erreur : 5', 1, {'c': 1, 'x1': 2, 'x2': 5, 'x3': 26, 'x4': 677}, '5', 'incorrect',
          M_DEUX_TOURS),
     spec('0,5x + 4 : 7', 2, {'b': 4}, '7', 'correct'),
     spec('Erreur : 6', 2, {'b': 4}, '6', 'incorrect', M_DEUX_TOURS),
     spec('Erreur : 7,5', 2, {'b': 4}, '7,5', 'incorrect', M_QUATRE)],
    delay=90))

# --- M7, TCOMP-217 : programmer les termes successifs ------------------------------------------

V217_ECRIRE_U = variation(
    'La suite $(u_n)$ est définie par $u_0={{u0}}$ et, pour tout entier naturel $n$,'
    ' $u_{n+1}={{a}}u_n-{{b}}$.\n\nÉcris la fonction `u(n)` qui renvoie $u_n$. Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: u', 'depart: |', '  def u(n):', '      x = ...',
           '      for k in range(...):', '          ...', '      return x',
           'solution: |', '  def u(n):', '      x = {{u0}}', '      for k in range(n):',
           '          x = {{a}} * x - {{b}}', '      return x',
           'essais: u(0) ; u(1) ; u(3) ; u(6)', 'exiger: boucle'),
    [var('u0', '1..4'), var('a', '2..3'), var('b', '1..5')], [],
    ['On part de $u_0$ : `x = {{u0}}`.',
     'Pour aller de $u_0$ à $u_n$, on applique $n$ fois la relation : `for k in range(n):` puis'
     ' `x = {{a}} * x - {{b}}`.'],
    'Combien de fois faut-il appliquer la relation pour aller de $u_0$ à $u_n$ ?',
    ['a*u0-b != u0'])
V217_ECRIRE_LISTE = variation(
    'La suite $(u_n)$ est définie par $u_0=0$ et, pour tout entier naturel $n$, $u_{n+1}=0{,}5u_n+{{b}}$.'
    '\n\nÉcris la fonction `termes(n)` qui renvoie la liste $[u_0, u_1, \\ldots, u_n]$. Par exemple,'
    ' `termes(2)` renvoie `[0, {{b}}, {{eval:1.5*b}}]`. Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: termes', 'depart: |', '  def termes(n):', '      x = 0',
           '      L = [x]', '      for k in range(...):', '          ...', '      return L',
           'solution: |', '  def termes(n):', '      x = 0', '      L = [x]', '      for k in range(n):',
           '          x = 0.5 * x + {{b}}', '          L.append(x)', '      return L',
           'essais: termes(0) ; termes(1) ; termes(4)', 'exiger: boucle', 'tolérance: 1e-9'),
    [var('b', '2|4|6|8')], [],
    ['La liste part de $[u_0]$ : `L = [x]`.',
     'À chaque tour, on calcule le terme suivant, `x = 0.5 * x + {{b}}`, et on l\'ajoute à la fin :'
     ' `L.append(x)`. Il faut $n$ tours : `range(n)`.'],
    'Ajoute chaque nouveau terme à la fin de la liste avec `L.append(…)`.')
V217_ECRIRE_INVERSE = variation(
    'La suite $(u_n)$ est définie par $u_0=1$ et, pour tout entier naturel $n$, $u_{n+1}=\\dfrac{6}{u_n+1}$.'
    '\n\nÉcris la fonction `u(n)` qui renvoie $u_n$. Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: u', 'depart: |', '  def u(n):', '      x = 1',
           '      for k in range(...):', '          ...', '      return x',
           'solution: |', '  def u(n):', '      x = 1', '      for k in range(n):',
           '          x = 6 / (x + 1)', '      return x',
           'essais: u(0) ; u(1) ; u(2) ; u(10)', 'exiger: boucle', 'tolérance: 1e-9'),
    [], [],
    ['On part de `x = 1` et on applique $n$ fois la relation : `for k in range(n):`.',
     'Attention aux parenthèses : `x = 6 / (x + 1)`, et non `6 / x + 1`.'],
    'Comment écrire $\\dfrac{6}{u_n+1}$ en Python ? Pense aux parenthèses.')

MODELES.append(modele(
    '07-programmer-termes-successifs-python', 'Suites > Suites récurrentes', 'TCOMP-217',
    'Programmer le calcul des termes d\'une suite récurrente en Python',
    'Écrire en Python u(n) (uₙ₊₁ = auₙ − b, uₙ₊₁ = 6/(uₙ + 1)) et termes(n), la liste [u₀, …, uₙ]',
    4, [V217_ECRIRE_U, V217_ECRIRE_LISTE, V217_ECRIRE_INVERSE], [], delay=240, shared={}))

# --- M8, TCOMP-218 : valeurs approchées de √2, ln 2, π ------------------------------------------

V218_HERON = variation(
    'La suite $(u_n)$ définie par $u_0=1$ et $u_{n+1}=\\dfrac{1}{2}\\left(u_n+\\dfrac{2}{u_n}\\right)$'
    ' converge vers $\\sqrt{2}$ (méthode de Héron).\n\nÉcris la fonction `heron(n)` qui renvoie $u_n$.'
    ' Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: heron', 'depart: |', '  def heron(n):', '      u = 1',
           '      for k in range(...):', '          ...', '      return u',
           'solution: |', '  def heron(n):', '      u = 1', '      for k in range(n):',
           '          u = (u + 2 / u) / 2', '      return u',
           'essais: heron(0) ; heron(1) ; heron(3) ; heron(10)', 'exiger: boucle', 'tolérance: 1e-9'),
    [], [],
    ['On part de `u = 1` et on applique $n$ fois la relation : `range(n)`.',
     '`u = (u + 2 / u) / 2` : $u_1=1{,}5$, $u_2\\approx1{,}4167$, $u_3\\approx1{,}414216$, déjà très proche'
     ' de $\\sqrt{2}\\approx1{,}414214$.'],
    'Combien de fois faut-il appliquer la relation pour aller de $u_0$ à $u_n$ ?')
V218_LN2 = variation(
    'La somme $S_n=1-\\dfrac{1}{2}+\\dfrac{1}{3}-\\dfrac{1}{4}+\\cdots+\\dfrac{(-1)^{n+1}}{n}$ (pour'
    ' $n\\geqslant1$) se rapproche de $\\ln 2$ quand $n$ grandit.\n\nÉcris la fonction `approx_ln2(n)`'
    ' qui renvoie $S_n$. Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: approx_ln2', 'depart: |', '  def approx_ln2(n):', '      s = 0',
           '      for k in range(...):', '          ...', '      return s',
           'solution: |', '  def approx_ln2(n):', '      s = 0', '      for k in range(1, n + 1):',
           '          s = s + (-1) ** (k + 1) / k', '      return s',
           'essais: approx_ln2(1) ; approx_ln2(2) ; approx_ln2(5) ; approx_ln2(1000)', 'exiger: boucle',
           'tolérance: 1e-9'),
    [], [],
    ['`k` va de $1$ à $n$ : `range(1, n + 1)`.',
     'Le terme numéro $k$ est $\\dfrac{(-1)^{k+1}}{k}$ : `(-1) ** (k + 1) / k`, positif pour $k$ impair.'],
    'Le signe change à chaque terme : $(-1)^{k+1}$ vaut $1$ pour $k$ impair et $-1$ pour $k$ pair.')
V218_PI = variation(
    'La somme $S_n=4\\left(1-\\dfrac{1}{3}+\\dfrac{1}{5}-\\dfrac{1}{7}+\\cdots+\\dfrac{(-1)^{n}}{2n+1}\\right)$'
    ' se rapproche de $\\pi$ quand $n$ grandit (formule de Leibniz).\n\nÉcris la fonction `approx_pi(n)`'
    ' qui renvoie $S_n$. Utilise une boucle `for`.\n\n'
    + bloc('python-a-ecrire', 'fonction: approx_pi', 'depart: |', '  def approx_pi(n):', '      s = 0',
           '      for k in range(...):', '          ...', '      return ...',
           'solution: |', '  def approx_pi(n):', '      s = 0', '      for k in range(n + 1):',
           '          s = s + (-1) ** k / (2 * k + 1)', '      return 4 * s',
           'essais: approx_pi(0) ; approx_pi(1) ; approx_pi(4) ; approx_pi(1000)', 'exiger: boucle',
           'tolérance: 1e-9'),
    [], [],
    ['`k` va de $0$ à $n$ : `range(n + 1)`. Le terme numéro $k$ est $\\dfrac{(-1)^k}{2k+1}$.',
     'On multiplie la somme par $4$ à la fin : `return 4 * s`. La convergence est lente :'
     ' `approx_pi(1000)` ne donne que deux décimales justes, $3{,}14$.'],
    'Écris d\'abord la somme entre parenthèses, puis multiplie-la par $4$.')

MODELES.append(modele(
    '08-valeurs-approchees-racine2-ln2-pi', 'Suites > Limites de suites', 'TCOMP-218',
    'Valeurs approchées de √2, ln 2 et π en Python',
    'Écrire en Python la méthode de Héron (√2), la somme alternée de ln 2 et la somme de Leibniz (π), sans factorielle',
    5, [V218_HERON, V218_LN2, V218_PI], [], delay=240, shared={}))

# --- M9, TCOMP-332 : passage à la limite dans les inégalités ----------------------------------

V332_MAJ = variation(
    'La suite $(u_n)$ converge vers un réel $\\ell$ et, pour tout entier naturel $n$, $u_n\\leqslant{{m}}$.'
    '\n\nQue peut-on affirmer ?\n\n'
    + choix('$\\ell\\leqslant{{m}}$', '$\\ell={{m}}$', '$\\ell\\geqslant{{m}}$', '$\\ell<{{m}}$'),
    [var('m', '2..9')], [case('0')],
    ['Une inégalité large vérifiée par tous les termes passe à la limite.',
     'Donc $' + col('\\ell\\leqslant{{m}}') + '$. On ne peut pas dire mieux : la suite constante égale à ${{m}}$'
     ' vérifie $u_n\\leqslant{{m}}$ et sa limite est ${{m}}$ ; la suite constante égale à $0$ la vérifie aussi, et sa limite est $0$.'],
    'Les termes ne dépassent jamais ${{m}}$ : leur limite peut-elle dépasser ${{m}}$ ?')
V332_STRICT = variation(
    'La suite $(u_n)$ converge vers un réel $\\ell$ et, pour tout entier naturel $n$, $u_n<{{m}}$.'
    '\n\nQue peut-on affirmer ?\n\n'
    + choix('$\\ell\\leqslant{{m}}$', '$\\ell<{{m}}$', '$\\ell={{m}}$', 'On ne peut rien dire sur $\\ell$.'),
    [var('m', '2..9')], [case('0')],
    ['Par passage à la limite, l\'inégalité **devient large** : $\\ell\\leqslant{{m}}$.',
     'On ne peut pas garder « $<$ » : $u_n={{m}}-\\dfrac{1}{n+1}$ vérifie $u_n<{{m}}$ pour tout $n$,'
     ' et pourtant $' + LIM_N + 'u_n={{m}}$.',
     'La bonne réponse : $' + col('\\ell\\leqslant{{m}}') + '$.'],
    'Pense à $u_n={{m}}-\\dfrac{1}{n+1}$ : tous ses termes sont plus petits que ${{m}}$. Vers quoi tend-elle ?')
V332_ENCADRE = variation(
    'La suite $(u_n)$ converge vers un réel $\\ell$ et, pour tout entier naturel $n$,'
    ' ${{a}}\\leqslant u_n\\leqslant{{b}}$.\n\nQue peut-on affirmer ?\n\n'
    + choix('${{a}}\\leqslant\\ell\\leqslant{{b}}$', '${{a}}<\\ell<{{b}}$', '$\\ell={{eval:(a+b)/2;d}}$',
            '$\\ell={{a}}$'),
    [var('a', '1..5'), var('b', '7..12')], [case('0')],
    ['Les deux inégalités larges passent à la limite : $\\ell\\geqslant{{a}}$ et $\\ell\\leqslant{{b}}$.',
     'Donc $' + col('{{a}}\\leqslant\\ell\\leqslant{{b}}') + '$ ; l\'encadrement ne dit pas quelle est la'
     ' valeur exacte de $\\ell$.'],
    'Passe à la limite dans chacune des deux inégalités.')
V332_CONTEXTE = variation(
    'On relève chaque heure la température d\'une pièce chauffée. On note $T_n$ la température, en'
    ' degrés Celsius, au bout de $n$ heures. Elle reste toujours supérieure à ${{m}}~\\unit{°C}$, et la'
    ' suite $(T_n)$ converge vers un réel $\\ell$.\n\nQue peut-on affirmer ?\n\n'
    + choix('$\\ell\\geqslant{{m}}$', '$\\ell>{{m}}$', '$\\ell={{m}}$', '$\\ell\\leqslant{{m}}$'),
    [var('m', '16..20')], [case('0')],
    ['Pour tout $n$, $T_n>{{m}}$ ; par passage à la limite, l\'inégalité devient large.',
     'Donc $' + col('\\ell\\geqslant{{m}}') + '$ : la température finale peut être égale à'
     ' ${{m}}~\\unit{°C}$.'],
    'Une inégalité stricte vérifiée par tous les termes reste-t-elle stricte à la limite ?')

MODELES.append(modele(
    '09-passage-a-la-limite-inegalites', 'Suites > Limites de suites > comparaison et encadrement',
    'TCOMP-332',
    'Passage à la limite dans une inégalité',
    'Inégalité large, stricte (qui devient large), encadrement, contexte : que dire de la limite ℓ ? (choix)',
    2, [V332_MAJ, V332_STRICT, V332_ENCADRE, V332_CONTEXTE],
    [spec('Majorant : ℓ ⩽ m', 0, {'m': 3}, '0', 'correct'),
     spec('Erreur : ℓ = m', 0, {'m': 3}, '1', 'incorrect'),
     spec('Strict : ℓ ⩽ m', 1, {'m': 3}, '0', 'correct'),
     spec('Erreur : ℓ < m', 1, {'m': 3}, '1', 'incorrect'),
     spec('Encadrement', 2, {'a': 2, 'b': 9}, '0', 'correct'),
     spec('Erreur : strict', 2, {'a': 2, 'b': 9}, '1', 'incorrect'),
     spec('Contexte : ℓ ⩾ m', 3, {'m': 18}, '0', 'correct'),
     spec('Erreur : ℓ > m', 3, {'m': 18}, '1', 'incorrect')]))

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
