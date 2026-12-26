"""Écrit les 10 modèles du lot « problèmes de 3e » dans scripts/questions/3-problemes/.

Phase 0 validée par David le 2026-12-12 (« ok pour tes recos », § 5 du journal
docs/archive/wip/questions-3-problemes-progress.md) :

| #  | Point | Nœud (Nombres et calculs > …)                         | Niveau |
| F1 | 3-003 | Fractions : calculs > fraction d'une quantité          | 2      |
| F2 | 3-003 | Fractions : calculs > addition et soustraction         | 2      |
| F3 | 3-003 | Fractions : calculs > multiplication                   | 2      |
| N1 | 3-007 | Puissances : sens et écritures > notation scientifique | 2      |
| N2 | 3-007 | Puissances : sens et écritures > notation scientifique | 2      |
| N3 | 3-007 | Puissances : sens et écritures > notation scientifique | 2      |
| N4 | 3-007 | Puissances : sens et écritures > notation scientifique | 1      |
| R1 | 3-009 | Racines carrées : calculs > techniques de calcul       | 2      |
| R2 | 3-009 | Racines carrées : calculs > techniques de calcul       | 2      |
| R3 | 3-009 | Racines carrées : calculs > techniques de calcul       | 2      |

Décisions : modèles neufs ; F1 sans la variation « à rebours » (doublon du modèle publié 93998734) ;
notation scientifique en UNE case, forme exigée par un motif (vérifié le 2026-12-12 : 3,4×10^23 juste,
34×10^22, 0,34×10^24, 340000 refusés) et annoncée dans la consigne ; R1 en texte seul ; N4 sur
« notation scientifique » (3-007 est posé sur cette sous-notion : ADR 0020).
Fractions : « fraction irréductible » demandée et exigée (`reducedFraction`).
Pas d'erreur prévue sur une case arrondie (la valeur d'une erreur arrondie est fragile).

    python3 docs/wip/questions/lot-3-problemes.py scripts/questions/3-problemes
"""
import json
import math
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

FRACTIONS = 'Nombres et calculs > Fractions : calculs > '
SCIENTIFIQUE = 'Nombres et calculs > Puissances : sens et écritures > notation scientifique'
RACINES = 'Nombres et calculs > Racines carrées : calculs > techniques de calcul'

NOTATION_SCIENTIFIQUE = {
    'pattern': 'a:number & gte(1) & lt(10) * 10^n:integer',
    'message': 'Écris le résultat en notation scientifique : $a \\times 10^{n}$ avec $1 \\leqslant a < 10$.',
}


def spec(desc, vi, variables, answers, status, message=None, violations=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in variables.items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    if violations:
        s['expected']['constraintViolations'] = violations
    return s


def modele(nom, noeud, point, title, description, level, variations, specs, delay=90):
    return nom, {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
                 'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
                 'status': 'draft', 'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(answer, *erreurs, **reglages):
    b = {'expectedAnswer': answer}
    b.update(reglages)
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


def frac(n, d):
    return '\\dfrac{' + n + '}{' + d + '}'


def frac_red(num, den):
    """Fraction irréductible écrite par eval : num et den sont des expressions."""
    g = 'gcd(' + num + ',' + den + ')'
    return frac('{{eval:(' + num + ')/' + g + '}}', '{{eval:(' + den + ')/' + g + '}}')


def egal_reduite(num, den):
    """« = num/den = réduite » ; une seule fois « = num/den » (coloré) si elle est déjà irréductible."""
    brute = frac('{{eval:' + num + '}}', '{{eval:' + den + '}}')
    return ('{{if:gcd(' + num + ',' + den + ')==1|=' + col(brute) + '|=' + brute + '=' + col(frac_red(num, den)) + '}}')


def ltx(fr):
    """Fraction Python → LaTeX (spec)."""
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\dfrac{' + str(fr.numerator) + '}{' + str(fr.denominator) + '}'


def dec(x):
    """Décimal Python → écriture à virgule (spec)."""
    s = ('%.10f' % x).rstrip('0').rstrip('.')
    return s.replace('.', ',')


def sci(m, e):
    return dec(m) + '\\times10^{' + str(e) + '}'


IRRED = {'requiredForm': 'reducedFraction'}
MODELES = []

# --- F1, 3-003 : une partie, puis une partie du reste -----------------------------------------
# a/b vendu le matin, c/d du reste l'après-midi, N = k·b·d bouquets au départ.

F1_VARS = [var('b', '3..5'), var('a', '1..4'), var('d', '3..5'), var('c', '1..4'), var('k', '1..4'),
           var('N', 'eval:k*b*d')]
F1_CONDS = ['a<b', 'c<d', 'gcd(a,b)==1', 'gcd(c,d)==1', 'N>=24', 'N<=200']
F1_ENONCE = ('Un fleuriste a ${{N}}$ bouquets. Il en vend les $' + frac('{{a}}', '{{b}}')
             + '$ le matin, puis les $' + frac('{{c}}', '{{d}}') + '$ du reste l\'après-midi.\n\n')
F1_ETAPE_RESTE = ('Le matin, il reste $1-' + frac('{{a}}', '{{b}}') + '=' + frac('{{eval:b-a}}', '{{b}}')
                  + '$ des bouquets, soit $' + frac('{{eval:b-a}}', '{{b}}') + '\\times {{N}} = {{eval:k*(b-a)*d}}$ bouquets.')

F1 = [
    variation(
        F1_ENONCE + 'Combien de bouquets a-t-il vendus l\'après-midi ?\n\n$?$ bouquets',
        F1_VARS,
        [case('{{eval:k*(b-a)*c}}',
              erreur('{{eval:k*b*c}}', 'Les $' + frac('{{c}}', '{{d}}') + '$ portent sur le reste, pas sur tous les bouquets.',
                     'Fraction prise du total au lieu du reste'),
              erreur('{{eval:k*(b-a)*d}}', 'C\'est ce qui reste après le matin : il faut encore en prendre les $' + frac('{{c}}', '{{d}}') + '$.',
                     'Reste du matin donné'),
              erreur('{{eval:k*(b-a)*(d-c)}}', 'C\'est ce qui reste le soir, pas ce qui est vendu l\'après-midi.',
                     'Reste du soir donné'))],
        [F1_ETAPE_RESTE,
         'L\'après-midi, il vend les $' + frac('{{c}}', '{{d}}') + '$ de ce reste : $' + frac('{{c}}', '{{d}}')
         + '\\times {{eval:k*(b-a)*d}} = ' + col('{{eval:k*(b-a)*c}}') + '$ bouquets.'],
        'Cherche d\'abord combien de bouquets il reste après le matin : l\'après-midi, la fraction porte sur ce reste.',
        F1_CONDS),
    variation(
        F1_ENONCE + 'Quelle fraction du nombre de bouquets de départ a-t-il vendue l\'après-midi ?'
        ' Donne une fraction irréductible.\n\n$?$',
        F1_VARS,
        [case(frac_red('(b-a)*c', 'b*d'),
              erreur(frac('{{c}}', '{{d}}'), 'Les $' + frac('{{c}}', '{{d}}') + '$ portent sur le reste, pas sur tous les bouquets.',
                     'Fraction prise du total au lieu du reste'),
              erreur(frac('{{eval:b-a}}', '{{b}}'), 'C\'est la part qui reste après le matin, pas celle vendue l\'après-midi.',
                     'Reste du matin donné'),
              erreur(frac('{{eval:(b-a)*(d-c)}}', '{{eval:b*d}}'), 'C\'est la part qui reste le soir, pas celle vendue l\'après-midi.',
                     'Reste du soir donné'),
              **IRRED)],
        ['Après le matin, il reste $' + frac('{{eval:b-a}}', '{{b}}') + '$ des bouquets.',
         'L\'après-midi, il vend les $' + frac('{{c}}', '{{d}}') + '$ de ce reste : $' + frac('{{c}}', '{{d}}')
         + '\\times' + frac('{{eval:b-a}}', '{{b}}') + egal_reduite('(b-a)*c', 'b*d') + '$.'],
        'Prendre les $' + frac('{{c}}', '{{d}}') + '$ d\'une part, c\'est multiplier cette part par $' + frac('{{c}}', '{{d}}') + '$.',
        F1_CONDS),
]


def f1(a, b, c, d, k):
    return {'b': b, 'a': a, 'd': d, 'c': c, 'k': k, 'N': k * b * d}


v = f1(3, 4, 2, 5, 4)  # 80 bouquets, 3/4 puis 2/5 du reste : 8
F1_SPECS = [
    spec('80 bouquets, 3/4 puis 2/5 du reste : 8', 0, v, '8', 'correct'),
    spec('Erreur : 2/5 de 80 = 32', 0, v, '32', 'incorrect',
         'Les $\\dfrac{2}{5}$ portent sur le reste, pas sur tous les bouquets.'),
    spec('Erreur : reste du matin, 20', 0, v, '20', 'incorrect',
         'C\'est ce qui reste après le matin : il faut encore en prendre les $\\dfrac{2}{5}$.'),
    spec('Erreur : reste du soir, 12', 0, v, '12', 'incorrect',
         'C\'est ce qui reste le soir, pas ce qui est vendu l\'après-midi.'),
    spec('Fraction : 1/10', 1, v, '\\dfrac{1}{10}', 'correct'),
    spec('Fraction non réduite 2/20 : forme', 1, v, '\\dfrac{2}{20}', 'bad_form', violations=['form']),
    spec('Erreur : 2/5', 1, v, '\\dfrac{2}{5}', 'incorrect',
         'Les $\\dfrac{2}{5}$ portent sur le reste, pas sur tous les bouquets.'),
    spec('Erreur : 1/4', 1, v, '\\dfrac{1}{4}', 'incorrect',
         'C\'est la part qui reste après le matin, pas celle vendue l\'après-midi.'),
    spec('Erreur : 3/20', 1, v, '\\dfrac{3}{20}', 'incorrect',
         'C\'est la part qui reste le soir, pas celle vendue l\'après-midi.'),
]
MODELES.append(modele('01-une-partie-puis-une-partie-du-reste', FRACTIONS + 'fraction d\'une quantité', '3-003',
                      'Une partie, puis une partie du reste',
                      'Fraction d\'une quantité en deux temps : 80 bouquets, les 3/4 le matin, les 2/5 du reste'
                      ' l\'après-midi → 8 bouquets, soit 1/10 du départ',
                      2, F1, F1_SPECS, delay=120))

# --- F2, 3-003 : ce qui reste de la tarte -----------------------------------------------------

F2_ENONCE = 'Paul mange les $' + frac('{{a}}', '{{b}}') + '$ d\'une tarte, et Léa les $' + frac('{{c}}', '{{d}}') + '$.\n\n'
F2_RESTE = frac_red('b*d-a*d-c*b', 'b*d')
F2_ERREURS_RESTE = [
    erreur(frac('{{eval:a*d+c*b}}', '{{eval:b*d}}'), 'C\'est la part mangée : la question demande ce qui reste.',
           'Part mangée au lieu du reste'),
    erreur(frac('{{eval:b+d-a-c}}', '{{eval:b+d}}'), 'On n\'additionne pas les dénominateurs : mets d\'abord les fractions au même dénominateur.',
           'Numérateurs et dénominateurs additionnés'),
    erreur(frac('{{eval:b-a}}', '{{b}}'), 'Tu as oublié la part de Léa.', 'Part de Léa oubliée'),
]
F2_ETAPES_RESTE = [
    'Ensemble, ils mangent $' + frac('{{a}}', '{{b}}') + '+' + frac('{{c}}', '{{d}}') + '='
    + frac('{{eval:a*d}}', '{{eval:b*d}}') + '+' + frac('{{eval:c*b}}', '{{eval:b*d}}') + '='
    + frac('{{eval:a*d+c*b}}', '{{eval:b*d}}') + '$ de la tarte.',
    'Il reste $1-' + frac('{{eval:a*d+c*b}}', '{{eval:b*d}}') + egal_reduite('b*d-a*d-c*b', 'b*d') + '$ de la tarte.',
]
F2_HINT_RESTE = 'La tarte entière, c\'est $1$. Pour additionner deux fractions, mets-les d\'abord au même dénominateur.'
F2_QUESTION_RESTE = 'Quelle fraction de la tarte reste-t-il ? Donne une fraction irréductible.\n\n$?$'

F2 = [
    variation(F2_ENONCE + F2_QUESTION_RESTE,
              [var('b', '2..5'), var('m', '2..3'), var('d', 'eval:b*m'), var('a', '1..4'), var('c', '1..14')],
              [case(F2_RESTE, *F2_ERREURS_RESTE, **IRRED)], F2_ETAPES_RESTE, F2_HINT_RESTE,
              ['a<b', 'c<d', 'gcd(a,b)==1', 'gcd(c,d)==1', 'a*d+c*b<b*d']),
    variation(F2_ENONCE + F2_QUESTION_RESTE,
              [var('b', '3..7'), var('d', '4..9'), var('a', '1..3'), var('c', '1..4')],
              [case(F2_RESTE, *F2_ERREURS_RESTE, **IRRED)], F2_ETAPES_RESTE, F2_HINT_RESTE,
              ['b<d', 'gcd(b,d)==1', 'a<b', 'c<d', 'gcd(a,b)==1', 'gcd(c,d)==1', 'a*d+c*b<b*d']),
    variation(F2_ENONCE + 'Quelle fraction de la tarte Paul a-t-il mangée de plus que Léa ?'
              ' Donne une fraction irréductible.\n\n$?$',
              [var('b', '3..7'), var('d', '4..9'), var('a', '1..3'), var('c', '1..4')],
              [case(frac_red('a*d-c*b', 'b*d'),
                    erreur(frac('{{eval:a-c}}', '{{eval:b-d}}'), 'On ne soustrait pas les dénominateurs : mets d\'abord les fractions au même dénominateur.',
                           'Numérateurs et dénominateurs soustraits'),
                    erreur(frac('{{eval:a*d+c*b}}', '{{eval:b*d}}'), 'Tu as additionné les deux parts : la question demande l\'écart entre elles.',
                           'Somme au lieu de différence'),
                    **IRRED)],
              ['Au même dénominateur : $' + frac('{{a}}', '{{b}}') + '=' + frac('{{eval:a*d}}', '{{eval:b*d}}') + '$ et $'
               + frac('{{c}}', '{{d}}') + '=' + frac('{{eval:c*b}}', '{{eval:b*d}}') + '$.',
               'Paul a mangé $' + frac('{{eval:a*d}}', '{{eval:b*d}}') + '-' + frac('{{eval:c*b}}', '{{eval:b*d}}')
               + egal_reduite('a*d-c*b', 'b*d') + '$ de la tarte de plus que Léa.'],
              '« De plus que » : c\'est une soustraction. Mets d\'abord les deux fractions au même dénominateur.',
              ['b<d', 'gcd(b,d)==1', 'a<b', 'c<d', 'gcd(a,b)==1', 'gcd(c,d)==1', 'a*d>c*b', 'a*d+c*b<=b*d', 'a!=c']),
]

F2_SPECS = [
    spec('1/3 et 1/6 : il reste 1/2', 0, {'b': 3, 'm': 2, 'd': 6, 'a': 1, 'c': 1}, '\\dfrac{1}{2}', 'correct'),
    spec('Erreur : part mangée 1/2… égale au reste, pris un autre tirage', 0,
         {'b': 4, 'm': 2, 'd': 8, 'a': 1, 'c': 3}, '\\dfrac{5}{8}', 'incorrect',
         'C\'est la part mangée : la question demande ce qui reste.'),
    spec('1/4 et 3/8 : il reste 3/8', 0, {'b': 4, 'm': 2, 'd': 8, 'a': 1, 'c': 3}, '\\dfrac{3}{8}', 'correct'),
    spec('Erreur : (4+8−1−3)/(4+8) = 8/12', 0, {'b': 4, 'm': 2, 'd': 8, 'a': 1, 'c': 3}, '\\dfrac{8}{12}', 'incorrect',
         'On n\'additionne pas les dénominateurs : mets d\'abord les fractions au même dénominateur.'),
    spec('Erreur : part de Léa oubliée, 3/4', 0, {'b': 4, 'm': 2, 'd': 8, 'a': 1, 'c': 3}, '\\dfrac{3}{4}', 'incorrect',
         'Tu as oublié la part de Léa.'),
    spec('2/5 et 3/8 : il reste 9/40', 1, {'b': 5, 'd': 8, 'a': 2, 'c': 3}, '\\dfrac{9}{40}', 'correct'),
    spec('Erreur : 31/40 mangés', 1, {'b': 5, 'd': 8, 'a': 2, 'c': 3}, '\\dfrac{31}{40}', 'incorrect',
         'C\'est la part mangée : la question demande ce qui reste.'),
    spec('2/5 − 1/8 = 11/40', 2, {'b': 5, 'd': 8, 'a': 2, 'c': 1}, '\\dfrac{11}{40}', 'correct'),
    spec('Erreur : (2−1)/(5−8)', 2, {'b': 5, 'd': 8, 'a': 2, 'c': 1}, '\\dfrac{1}{-3}', 'incorrect',
         'On ne soustrait pas les dénominateurs : mets d\'abord les fractions au même dénominateur.'),
    spec('Erreur : somme 21/40', 2, {'b': 5, 'd': 8, 'a': 2, 'c': 1}, '\\dfrac{21}{40}', 'incorrect',
         'Tu as additionné les deux parts : la question demande l\'écart entre elles.'),
]
# La spec 2 du tableau ci-dessus garde une description claire :
F2_SPECS[1]['description'] = 'Erreur : part mangée 5/8 au lieu du reste'
MODELES.append(modele('02-ce-qui-reste-de-la-tarte', FRACTIONS + 'addition et soustraction', '3-003',
                      'Ce qui reste de la tarte',
                      'Additionner et soustraire des fractions dans un partage : Paul 2/5, Léa 3/8 → il reste 9/40 ;'
                      ' de combien Paul a-t-il mangé de plus',
                      2, F2, F2_SPECS))

# --- F3, 3-003 : une partie d'une partie -----------------------------------------------------
# Jardin de S = k·b·d m² ; a/b en potager ; c/d du potager en tomates.

F3_VARS = [var('b', '2..5'), var('a', '1..4'), var('d', '2..5'), var('c', '1..4'), var('k', '2..20'),
           var('S', 'eval:k*b*d')]
F3_CONDS = ['a<b', 'c<d', 'gcd(a,b)==1', 'gcd(c,d)==1', 'S<=1000', 'b!=d']
F3_ENONCE = ('Un jardin a une aire de ${{S}}~\\unit{m^2}$. Les $' + frac('{{a}}', '{{b}}') + '$ du jardin sont un potager,'
             ' et les $' + frac('{{c}}', '{{d}}') + '$ du potager sont plantés de tomates.\n\n')
F3_ENONCE_REBOURS = ('Dans un jardin, les $' + frac('{{a}}', '{{b}}') + '$ de l\'aire sont un potager,'
                     ' et les $' + frac('{{c}}', '{{d}}') + '$ du potager sont plantés de tomates. Les tomates occupent'
                     ' ${{eval:k*a*c}}~\\unit{m^2}$.\n\n')
F3_ETAPE_PART = ('Les tomates occupent les $' + frac('{{c}}', '{{d}}') + '$ des $' + frac('{{a}}', '{{b}}') + '$ du jardin : $'
                 + frac('{{c}}', '{{d}}') + '\\times' + frac('{{a}}', '{{b}}') + '=' + frac('{{eval:a*c}}', '{{eval:b*d}}') + '$.')

F3 = [
    variation(F3_ENONCE + 'Quelle fraction du jardin est plantée de tomates ? Donne une fraction irréductible.\n\n$?$',
              F3_VARS,
              [case(frac_red('a*c', 'b*d'),
                    erreur(frac('{{c}}', '{{d}}'), 'Les $' + frac('{{c}}', '{{d}}') + '$, c\'est la part du potager, pas celle du jardin.',
                           'Part du potager au lieu du jardin'),
                    erreur(frac('{{eval:a*d+c*b}}', '{{eval:b*d}}'), 'Une partie d\'une partie se calcule par une multiplication, pas une addition.',
                           'Fractions additionnées'),
                    **IRRED)],
              [F3_ETAPE_PART, 'Les tomates occupent $' + col(frac_red('a*c', 'b*d')) + '$ du jardin.'],
              'Prendre les $' + frac('{{c}}', '{{d}}') + '$ d\'une part, c\'est multiplier cette part par $' + frac('{{c}}', '{{d}}') + '$.',
              F3_CONDS),
    variation(F3_ENONCE + 'Quelle est l\'aire plantée de tomates ?\n\n$?~\\unit{m^2}$',
              F3_VARS,
              [case('{{eval:k*a*c}}',
                    erreur('{{eval:k*a*d}}', 'C\'est l\'aire du potager : les tomates n\'en occupent qu\'une partie.',
                           'Aire du potager'),
                    erreur('{{eval:k*b*c}}', 'Les $' + frac('{{c}}', '{{d}}') + '$ portent sur le potager, pas sur tout le jardin.',
                           'Fraction prise du jardin entier'))],
              ['Le potager a une aire de $' + frac('{{a}}', '{{b}}') + '\\times {{S}} = {{eval:k*a*d}}~\\unit{m^2}$.',
               'Les tomates en occupent $' + frac('{{c}}', '{{d}}') + '\\times {{eval:k*a*d}} = ' + col('{{eval:k*a*c}}') + '~\\unit{m^2}$.'],
              'Calcule d\'abord l\'aire du potager.',
              F3_CONDS),
    variation(F3_ENONCE_REBOURS + 'Quelle est l\'aire du jardin ?\n\n$?~\\unit{m^2}$',
              F3_VARS,
              [case('{{S}}',
                    erreur('{{eval:k*a*d}}', 'C\'est l\'aire du potager : le jardin est plus grand.', 'Aire du potager'),
                    erreur(frac('{{eval:k*a*a*c*c}}', '{{eval:b*d}}'), 'Tu as pris une partie des tomates : ici, on cherche le tout à partir d\'une partie, il faut diviser.',
                           'Multiplié au lieu de divisé'))],
              [F3_ETAPE_PART,
               'Donc $' + frac('{{eval:a*c}}', '{{eval:b*d}}') + '$ du jardin font ${{eval:k*a*c}}~\\unit{m^2}$ : le jardin mesure $'
               + '{{eval:k*a*c}} \\div ' + frac('{{eval:a*c}}', '{{eval:b*d}}') + '= {{eval:k*a*c}} \\times ' + frac('{{eval:b*d}}', '{{eval:a*c}}')
               + '=' + col('{{S}}') + '~\\unit{m^2}$.'],
              'Cherche d\'abord quelle fraction du jardin occupent les tomates.',
              F3_CONDS),
]


def f3(a, b, c, d, k):
    return {'b': b, 'a': a, 'd': d, 'c': c, 'k': k, 'S': k * b * d}


v = f3(2, 3, 3, 4, 50)  # 600 m², 2/3 potager, 3/4 tomates
F3_SPECS = [
    spec('2/3 puis 3/4 : 1/2 du jardin', 0, v, '\\dfrac{1}{2}', 'correct'),
    spec('Erreur : 3/4', 0, v, '\\dfrac{3}{4}', 'incorrect', 'Les $\\dfrac{3}{4}$, c\'est la part du potager, pas celle du jardin.'),
    spec('Erreur : 17/12', 0, v, '\\dfrac{17}{12}', 'incorrect', 'Une partie d\'une partie se calcule par une multiplication, pas une addition.'),
    spec('600 m² : 300 m² de tomates', 1, v, '300', 'correct'),
    spec('Erreur : 400 m² (potager)', 1, v, '400', 'incorrect', 'C\'est l\'aire du potager : les tomates n\'en occupent qu\'une partie.'),
    spec('Erreur : 450 m² (3/4 du jardin)', 1, v, '450', 'incorrect', 'Les $\\dfrac{3}{4}$ portent sur le potager, pas sur tout le jardin.'),
    spec('300 m² de tomates : jardin de 600 m²', 2, v, '600', 'correct'),
    spec('Erreur : 400 m²', 2, v, '400', 'incorrect', 'C\'est l\'aire du potager : le jardin est plus grand.'),
    spec('Erreur : 150 m²', 2, v, '150', 'incorrect',
         'Tu as pris une partie des tomates : ici, on cherche le tout à partir d\'une partie, il faut diviser.'),
]
MODELES.append(modele('03-une-partie-d-une-partie', FRACTIONS + 'multiplication', '3-003',
                      'Une partie d\'une partie',
                      'Fraction d\'une fraction : les 3/4 des 2/3 d\'un jardin de 600 m² → 1/2, 300 m² ; à rebours, l\'aire du jardin',
                      2, F3, F3_SPECS, delay=120))

# --- N1, 3-007 : le trajet de la lumière ------------------------------------------------------

N1 = [
    variation('La lumière parcourt $3 \\times 10^{8}~\\unit{m}$ par seconde. Une sonde spatiale se trouve à'
              ' ${{D}}$ millions de kilomètres de la Terre.\n\nCombien de secondes met un signal lumineux pour aller'
              ' de la Terre à la sonde ?\n\n$?~\\unit{s}$',
              [var('k', '10..90'), var('D', 'eval:3*k')],
              [case('{{eval:10*k}}',
                    erreur('{{eval:k/100;d}}', 'Les kilomètres n\'ont pas été convertis en mètres : $1~\\unit{km} = 10^{3}~\\unit{m}$.',
                           'Kilomètres non convertis'))],
              ['La distance en mètres : ${{D}}$ millions de km $= {{D}} \\times 10^{6} \\times 10^{3}~\\unit{m} = {{D}} \\times 10^{9}~\\unit{m}$.',
               'Durée $=$ distance $\\div$ vitesse : $\\dfrac{ {{D}} \\times 10^{9}}{3 \\times 10^{8}} = {{k}} \\times 10^{1} = ' + col('{{eval:10*k}}') + '~\\unit{s}$.'],
              'Durée = distance ÷ vitesse, avec la distance et la vitesse dans la même unité de longueur.'),
    variation('La lumière parcourt $3 \\times 10^{8}~\\unit{m}$ par seconde. Une planète se trouve à'
              ' ${{eval:m/10;d}} \\times 10^{8}~\\unit{km}$ du Soleil.\n\nCombien de temps met la lumière du Soleil pour'
              ' l\'atteindre ? Arrondis à la seconde.\n\n$?~\\unit{s}$',
              [var('m', '11..99!m(3)')],
              [case('{{eval:round(100*m/3)}}', precision={'type': 'decimal', 'digits': 0})],
              ['En mètres : ${{eval:m/10;d}} \\times 10^{8}~\\unit{km} = {{eval:m/10;d}} \\times 10^{11}~\\unit{m}$.',
               'Durée : $\\dfrac{ {{eval:m/10;d}} \\times 10^{11}}{3 \\times 10^{8}} \\approx ' + col('{{eval:round(100*m/3)}}') + '~\\unit{s}$.'],
              'Durée = distance ÷ vitesse. Convertis d\'abord les kilomètres en mètres.'),
    variation('La lumière parcourt $3 \\times 10^{5}~\\unit{km}$ par seconde. Un signal radio, qui va à la même vitesse,'
              ' met ${{m}}$ minutes pour aller de la Terre à une sonde.\n\nÀ quelle distance de la Terre est la sonde ?'
              ' Donne le résultat en kilomètres, en notation scientifique.\n\n$?~\\unit{km}$',
              [var('m', '2..5')],
              [case('{{eval:18*m/10;d}}\\times10^{7}',
                    erreur('{{eval:3*m}}\\times10^{5}', 'La vitesse est donnée par seconde : convertis les minutes en secondes.',
                           'Minutes non converties'),
                    erreur('{{eval:18*m/10;d}}\\times10^{10}', 'La vitesse est en kilomètres par seconde : le résultat est déjà en kilomètres.',
                           'Conversion en mètres en trop'),
                    requiredForm=NOTATION_SCIENTIFIQUE)],
              ['${{m}}$ minutes $= {{eval:60*m}}$ secondes.',
               'Distance $=$ vitesse $\\times$ durée : $3 \\times 10^{5} \\times {{eval:60*m}} = {{eval:180*m}} \\times 10^{5} = '
               + col('{{eval:18*m/10;d}} \\times 10^{7}') + '~\\unit{km}$.'],
              'Distance = vitesse × durée, avec la durée en secondes.'),
]
N1_SPECS = [
    spec('Soleil, 150 millions de km : 500 s', 0, {'k': 50, 'D': 150}, '500', 'correct'),
    spec('Erreur : km non convertis, 0,5', 0, {'k': 50, 'D': 150}, '0,5', 'incorrect',
         'Les kilomètres n\'ont pas été convertis en mètres : $1~\\unit{km} = 10^{3}~\\unit{m}$.'),
    spec('1,6 × 10⁸ km : ≈ 533 s', 1, {'m': 16}, '533', 'correct'),
    spec('2,2 × 10⁸ km : ≈ 733 s', 1, {'m': 22}, '733', 'correct'),
    spec('Erreur : 734', 1, {'m': 22}, '734', 'incorrect'),
    spec('3 minutes : 5,4 × 10⁷ km', 2, {'m': 3}, '5,4\\times10^{7}', 'correct'),
    spec('Forme : 54 × 10⁶ refusé', 2, {'m': 3}, '54\\times10^{6}', 'bad_form', violations=['form']),
    spec('Erreur : 9 × 10⁵ (minutes)', 2, {'m': 3}, '9\\times10^{5}', 'incorrect',
         'La vitesse est donnée par seconde : convertis les minutes en secondes.'),
    spec('Erreur : 5,4 × 10¹⁰ (en m)', 2, {'m': 3}, '5,4\\times10^{10}', 'incorrect',
         'La vitesse est en kilomètres par seconde : le résultat est déjà en kilomètres.'),
]
MODELES.append(modele('04-le-trajet-de-la-lumiere', SCIENTIFIQUE, '3-007', 'Le trajet de la lumière',
                      'Durée et distance parcourues par la lumière : 150 millions de km à 3 × 10⁸ m/s → 500 s ;'
                      ' distance en notation scientifique à partir d\'une durée',
                      2, N1, N1_SPECS, delay=120))

# --- N2, 3-007 : comparer de très petites masses ------------------------------------------------

N2 = [
    variation('Voici les masses de trois particules.\n\n'
              '- électron : $0{,}0091094 \\times 10^{-28}~\\unit{kg}$\n'
              '- proton : $1672{,}6 \\times 10^{-30}~\\unit{kg}$\n'
              '- neutron : $1{,}6749 \\times 10^{-27}~\\unit{kg}$\n\n'
              'Quelle est la particule la plus lourde ?\n\n'
              + bloc('choix', '- le neutron', '- le proton', '- l\'électron'),
              [],
              [case('0')],
              ['En notation scientifique : électron $9{,}1094 \\times 10^{-31}~\\unit{kg}$ ; proton $1{,}6726 \\times 10^{-27}~\\unit{kg}$ ;'
               ' neutron $1{,}6749 \\times 10^{-27}~\\unit{kg}$.',
               'L\'électron a le plus petit exposant : c\'est le plus léger. Proton et neutron ont le même exposant :'
               ' $1{,}6749 > 1{,}6726$, donc $' + col('\\text{le neutron}') + '$ est le plus lourd.'],
              'Écris d\'abord les trois masses en notation scientifique, puis compare les exposants.'),
    variation('La masse d\'un électron est $0{,}0091094 \\times 10^{-28}~\\unit{kg}$. La masse d\'un proton est'
              ' $1672{,}6 \\times 10^{-30}~\\unit{kg}$.\n\nCombien de fois le proton est-il plus lourd que l\'électron ?'
              ' Arrondis à l\'unité.\n\n$?$',
              [],
              [case('1836', precision={'type': 'decimal', 'digits': 0})],
              ['En notation scientifique : électron $9{,}1094 \\times 10^{-31}~\\unit{kg}$ ; proton $1{,}6726 \\times 10^{-27}~\\unit{kg}$.',
               '$\\dfrac{1{,}6726 \\times 10^{-27}}{9{,}1094 \\times 10^{-31}} = \\dfrac{1{,}6726}{9{,}1094} \\times 10^{4} \\approx '
               + col('1836') + '$.'],
              'Combien de fois plus lourd : divise la plus grande masse par la plus petite.'),
    variation('Une poussière A a une masse de ${{a}} \\times 10^{-{{f}}}~\\unit{kg}$. Une poussière B a une masse de'
              ' ${{eval:a*k}} \\times 10^{-{{eval:f-j}}}~\\unit{kg}$.\n\nCombien de fois B est-elle plus lourde que A ?\n\n$?$',
              [var('a', '2..5'), var('k', '2..9'), var('j', '1..3'), var('f', '8..12')],
              [case('{{eval:k*10^j}}',
                    erreur('{{eval:k/10^j;d}}', 'Attention au signe des exposants : $10^{-{{eval:f-j}}} \\div 10^{-{{f}}} = 10^{{{j}}}$.',
                           'Exposants soustraits dans le mauvais sens'),
                    erreur('{{k}}', 'Tu as comparé les nombres devant les puissances de $10$, sans les exposants.',
                           'Exposants oubliés'))],
              ['$\\dfrac{ {{eval:a*k}} \\times 10^{-{{eval:f-j}}}}{ {{a}} \\times 10^{-{{f}}}} = \\dfrac{ {{eval:a*k}}}{ {{a}}} \\times 10^{-{{eval:f-j}}-(-{{f}})} = {{k}} \\times 10^{{{j}}}$.',
               'B est $' + col('{{eval:k*10^j}}') + '$ fois plus lourde que A.'],
              'Divise la masse de B par celle de A : nombres devant d\'un côté, puissances de $10$ de l\'autre.',
              ['k*a>=10']),
]
N2_SPECS = [
    spec('Le neutron', 0, {}, '0', 'correct'),
    spec('Le proton', 0, {}, '1', 'incorrect'),
    spec('Rapport 1836', 1, {}, '1836', 'correct'),
    spec('Erreur : 1835', 1, {}, '1835', 'incorrect'),
    spec('3 × 10⁻¹⁰ et 12 × 10⁻⁸ : 400', 2, {'a': 3, 'k': 4, 'j': 2, 'f': 10}, '400', 'correct'),
    spec('Erreur : 0,04', 2, {'a': 3, 'k': 4, 'j': 2, 'f': 10}, '0,04', 'incorrect',
         'Attention au signe des exposants : $10^{-8} \\div 10^{-10} = 10^{2}$.'),
    spec('Erreur : 4', 2, {'a': 3, 'k': 4, 'j': 2, 'f': 10}, '4', 'incorrect',
         'Tu as comparé les nombres devant les puissances de $10$, sans les exposants.'),
]
MODELES.append(modele('05-comparer-de-tres-petites-masses', SCIENTIFIQUE, '3-007', 'Comparer de très petites masses',
                      'Comparer des masses écrites avec des puissances de 10 : électron, proton, neutron ; le proton'
                      ' est environ 1836 fois plus lourd que l\'électron',
                      2, N2, N2_SPECS, delay=120))

# --- N3, 3-007 : beaucoup de très petits ---------------------------------------------------------

N3_ENONCE = ('Une goutte d\'eau contient environ ${{eval:m/10;d}} \\times 10^{21}$ molécules d\'eau.\n\n'
             'Combien de molécules y a-t-il dans ${{eval:c*10^p}}$ gouttes ? Donne le résultat en notation scientifique.\n\n$?$')
N3 = [
    variation(N3_ENONCE,
              [var('m', '11..49!m(10)'), var('c', '2..8'), var('p', '1..3')],
              [case('{{eval:m*c/10;d}}\\times10^{{{eval:21+p}}}',
                    erreur('{{eval:m*c/10;d}}\\times10^{21}', 'Tu as oublié la puissance de $10$ du nombre de gouttes : ${{eval:c*10^p}} = {{c}} \\times 10^{{{p}}}$.',
                           'Puissance de 10 des gouttes oubliée'),
                    erreur('{{eval:m*c/10;d}}\\times10^{{{eval:21*p}}}', 'On additionne les exposants : $10^{21} \\times 10^{{{p}}} = 10^{21 + {{p}}}$.',
                           'Exposants multipliés'),
                    requiredForm=NOTATION_SCIENTIFIQUE)],
              ['${{eval:c*10^p}} = {{c}} \\times 10^{{{p}}}$.',
               '${{eval:m/10;d}} \\times 10^{21} \\times {{c}} \\times 10^{{{p}}} = {{eval:m*c/10;d}} \\times 10^{21 + {{p}}} = '
               + col('{{eval:m*c/10;d}} \\times 10^{{{eval:21+p}}}') + '$.'],
              'Écris le nombre de gouttes avec une puissance de $10$, puis multiplie les nombres entre eux et les puissances de $10$ entre elles.',
              ['m*c<100']),
    variation(N3_ENONCE,
              [var('m', '15..49!m(10)'), var('c', '3..9'), var('p', '1..3')],
              [case('{{eval:m*c/100;d}}\\times10^{{{eval:22+p}}}',
                    erreur('{{eval:m*c/100;d}}\\times10^{{{eval:20+p}}}', 'En divisant le premier nombre par $10$, on multiplie la puissance de $10$ par $10$ : l\'exposant augmente de $1$, il ne diminue pas.',
                           'Exposant corrigé dans le mauvais sens'),
                    erreur('{{eval:m*c/100;d}}\\times10^{22}', 'Tu as oublié la puissance de $10$ du nombre de gouttes : ${{eval:c*10^p}} = {{c}} \\times 10^{{{p}}}$.',
                           'Puissance de 10 des gouttes oubliée'),
                    requiredForm=NOTATION_SCIENTIFIQUE)],
              ['${{eval:m/10;d}} \\times 10^{21} \\times {{c}} \\times 10^{{{p}}} = {{eval:m*c/10;d}} \\times 10^{{{eval:21+p}}}$.',
               '${{eval:m*c/10;d}}$ n\'est pas entre $1$ et $10$ : ${{eval:m*c/10;d}} = {{eval:m*c/100;d}} \\times 10$.',
               'Donc le résultat est $' + col('{{eval:m*c/100;d}} \\times 10^{{{eval:22+p}}}') + '$.'],
              'Multiplie les nombres entre eux et les puissances de $10$ entre elles ; vérifie ensuite que le premier nombre est entre $1$ et $10$.',
              ['m*c>=100', 'mod(m*c,100)!=0']),
    variation('Une molécule d\'eau a une masse d\'environ $3 \\times 10^{-26}~\\unit{kg}$.\n\nQuelle est la masse de'
              ' ${{c}} \\times 10^{{{p}}}$ molécules d\'eau ? Donne le résultat en notation scientifique.\n\n$?~\\unit{kg}$',
              [var('c', '4..9'), var('p', '20..25')],
              [case('{{eval:3*c/10;d}}\\times10^{{{eval:p-25}}}',
                    erreur('{{eval:3*c/10;d}}\\times10^{{{eval:p-26}}}', '${{eval:3*c}}$ n\'est pas entre $1$ et $10$ : en le divisant par $10$, l\'exposant augmente de $1$.',
                           'Exposant pas corrigé'),
                    erreur('{{eval:3*c/10;d}}\\times10^{{{eval:p+27}}}', '$10^{-26} \\times 10^{{{p}}} = 10^{-26 + {{p}}}$ : attention au signe moins.',
                           'Signe moins oublié'),
                    requiredForm=NOTATION_SCIENTIFIQUE)],
              ['$3 \\times 10^{-26} \\times {{c}} \\times 10^{{{p}}} = {{eval:3*c}} \\times 10^{{{eval:p-26}}}$.',
               '${{eval:3*c}} = {{eval:3*c/10;d}} \\times 10$, donc la masse est $' + col('{{eval:3*c/10;d}} \\times 10^{{{eval:p-25}}}') + '~\\unit{kg}$.'],
              'Masse totale = masse d\'une molécule × nombre de molécules.'),
]
N3_SPECS = [
    spec('1,7 × 10²¹ × 200 = 3,4 × 10²³', 0, {'m': 17, 'c': 2, 'p': 2}, '3,4\\times10^{23}', 'correct'),
    spec('Forme : 34 × 10²² refusé', 0, {'m': 17, 'c': 2, 'p': 2}, '34\\times10^{22}', 'bad_form', violations=['form']),
    spec('Erreur : 3,4 × 10²¹', 0, {'m': 17, 'c': 2, 'p': 2}, '3,4\\times10^{21}', 'incorrect',
         'Tu as oublié la puissance de $10$ du nombre de gouttes : $200 = 2 \\times 10^{2}$.'),
    spec('Erreur : 3,4 × 10⁴²', 0, {'m': 17, 'c': 2, 'p': 2}, '3,4\\times10^{42}', 'incorrect',
         'On additionne les exposants : $10^{21} \\times 10^{2} = 10^{21 + 2}$.'),
    spec('2,5 × 10²¹ × 50 = 1,25 × 10²³', 1, {'m': 25, 'c': 5, 'p': 1}, '1,25\\times10^{23}', 'correct'),
    spec('3,5 × 10²¹ × 600 = 2,1 × 10²⁴', 1, {'m': 35, 'c': 6, 'p': 2}, '2,1\\times10^{24}', 'correct'),
    spec('Erreur : 2,1 × 10²²', 1, {'m': 35, 'c': 6, 'p': 2}, '2,1\\times10^{22}', 'incorrect',
         'En divisant le premier nombre par $10$, on multiplie la puissance de $10$ par $10$ : l\'exposant augmente de $1$, il ne diminue pas.'),
    spec('5 × 10²² molécules : 1,5 × 10⁻³ kg', 2, {'c': 5, 'p': 22}, '1,5\\times10^{-3}', 'correct'),
    spec('Erreur : 1,5 × 10⁻⁴', 2, {'c': 5, 'p': 22}, '1,5\\times10^{-4}', 'incorrect',
         '$15$ n\'est pas entre $1$ et $10$ : en le divisant par $10$, l\'exposant augmente de $1$.'),
    spec('Erreur : 1,5 × 10⁴⁹', 2, {'c': 5, 'p': 22}, '1,5\\times10^{49}', 'incorrect',
         '$10^{-26} \\times 10^{22} = 10^{-26 + 22}$ : attention au signe moins.'),
]
MODELES.append(modele('06-beaucoup-de-tres-petits', SCIENTIFIQUE, '3-007', 'Beaucoup de très petits',
                      'Produits en notation scientifique : molécules dans 200 gouttes d\'eau → 3,4 × 10²³ ;'
                      ' renormaliser ; masse de 5 × 10²² molécules',
                      2, N3, N3_SPECS, delay=120))

# --- N4, 3-007 : méga, giga ---------------------------------------------------------------------

N4 = [
    variation('Une clé USB a une capacité de ${{G}}~\\text{Go}$. Une photo occupe ${{P}}~\\text{Mo}$.'
              ' On rappelle que $1~\\text{Go} = 1\\,000~\\text{Mo}$.\n\nCombien de photos peut-on mettre sur la clé ?\n\n$?$ photos',
              [var('G', '8|16|32|64'), var('P', '2|4|5|8')],
              [case('{{eval:G*1000/P}}',
                    erreur('{{eval:G*100/P}}', '$1~\\text{Go} = 1\\,000~\\text{Mo}$, pas $100$.', '1 Go = 100 Mo'),
                    erreur('{{eval:G*1024/P;d}}', 'L\'énoncé fixe $1~\\text{Go} = 1\\,000~\\text{Mo}$.', '1 Go = 1 024 Mo'),
                    erreur('{{eval:G/P;d}}', 'Convertis d\'abord la capacité de la clé en Mo.', 'Go non convertis'))],
              ['${{G}}~\\text{Go} = {{eval:G*1000}}~\\text{Mo}$.',
               '${{eval:G*1000}} \\div {{P}} = ' + col('{{eval:G*1000/P}}') + '$ photos.'],
              'Exprime la capacité de la clé et la taille d\'une photo dans la même unité.'),
    variation('Un disque dur a une capacité de ${{G}}~\\text{Go}$. Un fichier texte occupe ${{K}}~\\text{ko}$.'
              ' On rappelle que $1~\\text{Go} = 10^{9}$ octets et $1~\\text{ko} = 10^{3}$ octets.\n\n'
              'Combien de fichiers texte peut-on mettre sur le disque ?\n\n$?$ fichiers',
              [var('G', '2..8'), var('K', '20|25|40|50')],
              [case('{{eval:G*10^6/K}}',
                    erreur('{{eval:G*1000/K}}', '$1~\\text{Go} = 10^{6}~\\text{ko}$ : $10^{9} \\div 10^{3} = 10^{6}$.', 'Go = 1 000 ko'),
                    erreur('{{eval:G*10^9/K}}', 'Les ko n\'ont pas été convertis en octets : $1~\\text{ko} = 10^{3}$ octets.', 'ko non convertis'))],
              ['$1~\\text{Go} = \\dfrac{10^{9}}{10^{3}}~\\text{ko} = 10^{6}~\\text{ko}$, donc ${{G}}~\\text{Go} = {{G}} \\times 10^{6}~\\text{ko}$.',
               '$\\dfrac{ {{G}} \\times 10^{6}}{ {{K}}} = ' + col('{{eval:G*10^6/K}}') + '$ fichiers.'],
              'Exprime les deux tailles en octets, ou cherche combien de ko il y a dans $1~\\text{Go}$.'),
    variation('On télécharge un film de ${{F}}~\\text{Go}$ à la vitesse de ${{V}}~\\text{Mo}$ par seconde.'
              ' On rappelle que $1~\\text{Go} = 1\\,000~\\text{Mo}$.\n\nCombien de secondes dure le téléchargement ?\n\n$?~\\unit{s}$',
              [var('F', '1..9'), var('V', '20|25|40|50')],
              [case('{{eval:F*1000/V}}',
                    erreur('{{eval:F/V;d}}', 'Convertis d\'abord la taille du film en Mo.', 'Go non convertis'),
                    erreur('{{eval:F*1000*V}}', 'Durée = taille ÷ vitesse, pas taille × vitesse.', 'Multiplié au lieu de divisé'))],
              ['${{F}}~\\text{Go} = {{eval:F*1000}}~\\text{Mo}$.',
               '${{eval:F*1000}} \\div {{V}} = ' + col('{{eval:F*1000/V}}') + '~\\unit{s}$.'],
              'Durée = taille du fichier ÷ vitesse, les deux en Mo.'),
]
N4_SPECS = [
    spec('16 Go, photos de 4 Mo : 4 000', 0, {'G': 16, 'P': 4}, '4\\,000', 'correct'),
    spec('Erreur : 400', 0, {'G': 16, 'P': 4}, '400', 'incorrect', '$1~\\text{Go} = 1\\,000~\\text{Mo}$, pas $100$.'),
    spec('Erreur : 4 096', 0, {'G': 16, 'P': 4}, '4\\,096', 'incorrect', 'L\'énoncé fixe $1~\\text{Go} = 1\\,000~\\text{Mo}$.'),
    spec('Erreur : 4', 0, {'G': 16, 'P': 4}, '4', 'incorrect', 'Convertis d\'abord la capacité de la clé en Mo.'),
    spec('2 Go, fichiers de 25 ko : 80 000', 1, {'G': 2, 'K': 25}, '80\\,000', 'correct'),
    spec('Erreur : 80', 1, {'G': 2, 'K': 25}, '80', 'incorrect', '$1~\\text{Go} = 10^{6}~\\text{ko}$ : $10^{9} \\div 10^{3} = 10^{6}$.'),
    spec('3 Go à 40 Mo/s : 75 s', 2, {'F': 3, 'V': 40}, '75', 'correct'),
    spec('Erreur : 120 000', 2, {'F': 3, 'V': 40}, '120\\,000', 'incorrect', 'Durée = taille ÷ vitesse, pas taille × vitesse.'),
]
MODELES.append(modele('07-mega-giga', SCIENTIFIQUE, '3-007', 'Méga, giga : clés USB et téléchargements',
                      'Préfixes méga, giga, kilo en informatique : 16 Go de photos de 4 Mo → 4 000 photos ;'
                      ' fichiers en ko ; durée d\'un téléchargement',
                      1, N4, N4_SPECS))

# --- R1, 3-009 : une droite et un cercle ---------------------------------------------------------
# Triplets (r, d, h) : r² = d² + h². Corde = 2h.

# Sans triplet où 2(r − d) = h (deux erreurs prévues de même valeur) : ni (5, 3, 4) ni (10, 6, 8).
TRIPLETS = [(5, 4, 3), (13, 5, 12), (13, 12, 5), (10, 8, 6), (17, 8, 15), (25, 7, 24)]


def ind(expr, k):
    return '(1-min(abs(' + expr + '-' + str(k) + '),1))'


def selon_triplet(rang):
    return 'eval:' + '+'.join(str(t[rang]) + '*' + ind('w', n) for n, t in enumerate(TRIPLETS))


R1_ENONCE = 'Un cercle a pour centre $O$ et pour rayon ${{r}}~\\unit{cm}$. Une droite passe à ${{d}}~\\unit{cm}$ du point $O$.\n\n'
R1 = [
    variation(R1_ENONCE + 'Combien la droite et le cercle ont-ils de points communs ?\n\n'
              + bloc('choix', '- deux', '- un seul', '- aucun'),
              [var('r', '3..9'), var('u', '1..2'), var('t', '0..2'), var('d', 'eval:r+(t-1)*u')],
              [case('{{t}}')],
              ['On compare la distance de $O$ à la droite (${{d}}~\\unit{cm}$) au rayon (${{r}}~\\unit{cm}$).',
               '{{if:t==0|La distance est plus petite que le rayon : la droite coupe le cercle en $' + col('\\text{deux points}') + '$.|'
               '{{if:t==1|La distance est égale au rayon : la droite touche le cercle en $' + col('\\text{un seul point}') + '$ (elle est tangente).|'
               'La distance est plus grande que le rayon : la droite et le cercle n\'ont $' + col('\\text{aucun point commun}') + '$.}}}}'],
              'Compare la distance du centre à la droite avec le rayon du cercle.'),
    variation(R1_ENONCE + 'La droite coupe le cercle en deux points $A$ et $B$. Quelle est la longueur $AB$ ?\n\n$AB = ?~\\unit{cm}$',
              [var('w', '0..5'), var('r', selon_triplet(0)), var('d', selon_triplet(1)), var('h', selon_triplet(2))],
              [case('{{eval:2*h}}',
                    erreur('{{h}}', 'C\'est la moitié de $AB$ : le pied $H$ de la perpendiculaire est le milieu de la corde.', 'Oubli du × 2'),
                    erreur('{{eval:2*(r-d)}}', 'Utilise le triangle rectangle $OHA$ et le théorème de Pythagore.', 'Différence des longueurs'))],
              ['Soit $H$ le pied de la perpendiculaire à la droite passant par $O$ : $OH = {{d}}$ et $H$ est le milieu de $[AB]$.',
               'Dans le triangle $OHA$ rectangle en $H$ : $HA^{2} = OA^{2} - OH^{2} = {{eval:r*r}} - {{eval:d*d}} = {{eval:h*h}}$, donc $HA = \\sqrt{ {{eval:h*h}}} = {{h}}$.',
               '$AB = 2 \\times {{h}} = ' + col('{{eval:2*h}}') + '~\\unit{cm}$.'],
              'Trace le rayon $[OA]$ et la perpendiculaire à la droite passant par $O$ : tu obtiens un triangle rectangle.'),
    variation(R1_ENONCE + 'La droite coupe le cercle en deux points $A$ et $B$. Quelle est la valeur exacte de la longueur $AB$ ?\n\n$AB = ?~\\unit{cm}$',
              [var('r', '4..9'), var('d', '1..8'), var('N', 'eval:r*r-d*d')],
              [case('2\\sqrt{ {{N}} }',
                    erreur('\\sqrt{ {{N}} }', 'C\'est la moitié de $AB$ : le pied $H$ de la perpendiculaire est le milieu de la corde.', 'Oubli du × 2'),
                    erreur('2\\sqrt{ {{eval:r*r+d*d}} }', 'Dans le triangle rectangle, $OA$ est l\'hypoténuse : $HA^{2} = OA^{2} - OH^{2}$.', 'Carrés additionnés'))],
              ['Soit $H$ le pied de la perpendiculaire à la droite passant par $O$ : $OH = {{d}}$ et $H$ est le milieu de $[AB]$.',
               'Dans le triangle $OHA$ rectangle en $H$ : $HA^{2} = {{eval:r*r}} - {{eval:d*d}} = {{N}}$, donc $HA = \\sqrt{ {{N}} }$.',
               '$AB = ' + col('2\\sqrt{ {{N}} }') + '~\\unit{cm}$.'],
              'Trace le rayon $[OA]$ et la perpendiculaire à la droite passant par $O$ : tu obtiens un triangle rectangle.',
              ['d<r', 'mod(N,4)!=0', 'mod(N,9)!=0', 'mod(N,25)!=0', 'mod(N,49)!=0', 'floor(sqrt(N))^2!=N']),
]
R1_SPECS = [
    spec('r = 5, d = 3 : deux points', 0, {'r': 5, 'u': 2, 't': 0, 'd': 3}, '0', 'correct'),
    spec('r = 5, d = 3 : « aucun » faux', 0, {'r': 5, 'u': 2, 't': 0, 'd': 3}, '2', 'incorrect'),
    spec('r = 5, d = 5 : un seul point', 0, {'r': 5, 'u': 2, 't': 1, 'd': 5}, '1', 'correct'),
    spec('r = 5, d = 7 : aucun', 0, {'r': 5, 'u': 2, 't': 2, 'd': 7}, '2', 'correct'),
    spec('r = 5, d = 4 : AB = 6', 1, {'w': 0, 'r': 5, 'd': 4, 'h': 3}, '6', 'correct'),
    spec('Erreur : 3', 1, {'w': 0, 'r': 5, 'd': 4, 'h': 3}, '3', 'incorrect',
         'C\'est la moitié de $AB$ : le pied $H$ de la perpendiculaire est le milieu de la corde.'),
    spec('Erreur : 2 × (5 − 3)', 1, {'w': 0, 'r': 5, 'd': 3, 'h': 4}, '4', 'incorrect',
         'C\'est la moitié de $AB$ : le pied $H$ de la perpendiculaire est le milieu de la corde.'),
    spec('r = 13, d = 5 : AB = 24', 1, {'w': 1, 'r': 13, 'd': 5, 'h': 12}, '24', 'correct'),
    spec('Erreur : 2 × (13 − 5) = 16', 1, {'w': 1, 'r': 13, 'd': 5, 'h': 12}, '16', 'incorrect',
         'Utilise le triangle rectangle $OHA$ et le théorème de Pythagore.'),
    spec('r = 5, d = 2 : 2√21', 2, {'r': 5, 'd': 2, 'N': 21}, '2\\sqrt{21}', 'correct'),
    spec('Erreur : √21', 2, {'r': 5, 'd': 2, 'N': 21}, '\\sqrt{21}', 'incorrect',
         'C\'est la moitié de $AB$ : le pied $H$ de la perpendiculaire est le milieu de la corde.'),
    spec('Erreur : 2√29', 2, {'r': 5, 'd': 2, 'N': 21}, '2\\sqrt{29}', 'incorrect',
         'Dans le triangle rectangle, $OA$ est l\'hypoténuse : $HA^2 = OA^2 - OH^2$.'),
]
# La spec « 2 × (5 − 3) » tombe sur h = 4 : on la retire, l'autre tirage la couvre.
R1_SPECS = [s for s in R1_SPECS if s['description'] != 'Erreur : 2 × (5 − 3)']
MODELES.append(modele('08-une-droite-et-un-cercle', RACINES, '3-009', 'Une droite et un cercle',
                      'Position d\'une droite et d\'un cercle selon la distance au centre ; longueur de la corde'
                      ' par Pythagore : r = 5, d = 3 → AB = 8 ; valeur exacte 2√21',
                      2, R1, R1_SPECS, delay=120))

# --- R2, 3-009 : échelle contre un mur ------------------------------------------------------------
# Triplets décimaux (L, a, h), en mètres.

ECHELLES = [(5, 3, 4), (5, 4, 3), (2.5, 1.5, 2), (2.5, 0.7, 2.4), (6.5, 2.5, 6), (3, 1.8, 2.4)]


def selon_echelle(rang):
    # en dixièmes entiers, puis ÷ 10 : pas de flottant tiré (2,4 et non 2,4000000001)
    return 'eval:(' + '+'.join(str(round(10 * t[rang])) + '*' + ind('w', n) for n, t in enumerate(ECHELLES)) + ')/10'


R2_ETAPE = ('L\'échelle, le mur et le sol forment un triangle rectangle ; l\'échelle en est l\'hypoténuse.')
R2 = [
    variation('Une échelle de ${{eval:L;d}}~\\unit{m}$ est posée contre un mur vertical. Son pied est à ${{eval:a;d}}~\\unit{m}$ du mur.\n\n'
              'À quelle hauteur le haut de l\'échelle touche-t-il le mur ?\n\n$?~\\unit{m}$',
              [var('w', '0..5'), var('L', selon_echelle(0)), var('a', selon_echelle(1)), var('h', selon_echelle(2))],
              [case('{{eval:h;d}}',
                    erreur('{{eval:L*L-a*a;d}}', 'C\'est le carré de la hauteur : prends sa racine carrée.', 'Racine oubliée'),
                    erreur('{{eval:L-a;d}}', 'Utilise le théorème de Pythagore dans le triangle rectangle.', 'Différence des longueurs'))],
              [R2_ETAPE,
               '$h^{2} = {{eval:L;d}}^{2} - {{eval:a;d}}^{2} = {{eval:L*L;d}} - {{eval:a*a;d}} = {{eval:L*L-a*a;d}}$, donc $h = \\sqrt{ {{eval:L*L-a*a;d}}} = '
               + col('{{eval:h;d}}') + '~\\unit{m}$.'],
              'L\'échelle, le mur et le sol forment un triangle rectangle : lequel de ses côtés est l\'hypoténuse ?'),
    variation('Une échelle de ${{eval:l/2;d}}~\\unit{m}$ est posée contre un mur vertical. Son pied est à ${{eval:q/10;d}}~\\unit{m}$ du mur.\n\n'
              'À quelle hauteur le haut de l\'échelle touche-t-il le mur ? Arrondis au centimètre.\n\n$?~\\unit{m}$',
              [var('l', '6..12'), var('q', '8..20')],
              [case('{{eval:round(100*sqrt(l*l/4-q*q/100))/100;d}}', precision={'type': 'decimal', 'digits': 2})],
              [R2_ETAPE,
               '$h^{2} = {{eval:l/2;d}}^{2} - {{eval:q/10;d}}^{2} = {{eval:l*l/4-q*q/100;d}}$, donc $h = \\sqrt{ {{eval:l*l/4-q*q/100;d}}} \\approx '
               + col('{{eval:round(100*sqrt(l*l/4-q*q/100))/100;d}}') + '~\\unit{m}$.'],
              'L\'échelle, le mur et le sol forment un triangle rectangle : lequel de ses côtés est l\'hypoténuse ?',
              ['q*5<l*10', 'floor(sqrt(25*l*l-q*q))^2!=25*l*l-q*q']),
    variation('Un écran rectangulaire a une diagonale de ${{D}}~\\unit{cm}$ et une largeur de ${{W}}~\\unit{cm}$.\n\n'
              'Quelle est sa hauteur ? Arrondis au millimètre.\n\n$?~\\unit{cm}$',
              [var('D', '50..120'), var('W', 'eval:round(87*D/100)')],
              [case('{{eval:round(10*sqrt(D*D-W*W))/10;d}}', precision={'type': 'decimal', 'digits': 1})],
              ['La diagonale, la largeur et la hauteur forment un triangle rectangle ; la diagonale en est l\'hypoténuse.',
               '$h^{2} = {{D}}^{2} - {{W}}^{2} = {{eval:D*D-W*W}}$, donc $h = \\sqrt{ {{eval:D*D-W*W}}} \\approx '
               + col('{{eval:round(10*sqrt(D*D-W*W))/10;d}}') + '~\\unit{cm}$.'],
              'La diagonale coupe l\'écran en deux triangles rectangles.',
              ['floor(sqrt(D*D-W*W))^2!=D*D-W*W']),
]
R2_SPECS = [
    spec('5 m, pied à 3 m : 4 m', 0, {'w': 0, 'L': 5, 'a': 3, 'h': 4}, '4', 'correct'),
    spec('Erreur : 16', 0, {'w': 0, 'L': 5, 'a': 3, 'h': 4}, '16', 'incorrect', 'C\'est le carré de la hauteur : prends sa racine carrée.'),
    spec('Erreur : 2', 0, {'w': 0, 'L': 5, 'a': 3, 'h': 4}, '2', 'incorrect', 'Utilise le théorème de Pythagore dans le triangle rectangle.'),
    spec('2,5 m, pied à 0,7 m : 2,4 m', 0, {'w': 3, 'L': 2.5, 'a': 0.7, 'h': 2.4}, '2,4', 'correct'),
    spec('5 m, pied à 1,5 m : 4,77 m', 1, {'l': 10, 'q': 15}, '4,77', 'correct'),
    spec('Erreur d\'arrondi : 4,76', 1, {'l': 10, 'q': 15}, '4,76', 'incorrect'),
    spec('Écran 100 cm, largeur 87 cm : 49,3 cm', 2, {'D': 100, 'W': 87}, '49,3', 'correct'),
    spec('Erreur : 13', 2, {'D': 100, 'W': 87}, '13', 'incorrect'),
]
MODELES.append(modele('09-echelle-contre-un-mur', RACINES, '3-009', 'Échelle contre un mur',
                      'Racine carrée et Pythagore en situation : échelle de 5 m, pied à 1,5 m → 4,77 m ; hauteur d\'un écran',
                      2, R2, R2_SPECS, delay=120))

# --- R3, 3-009 : agrandir une aire -----------------------------------------------------------------

R3 = [
    variation('Un carré a un côté de ${{c}}~\\unit{cm}$. On construit un autre carré dont l\'aire est ${{eval:k*k}}$ fois plus grande.\n\n'
              'Quel est le côté du nouveau carré ?\n\n$?~\\unit{cm}$',
              [var('c', '2..12'), var('k', '2..4')],
              [case('{{eval:k*c}}',
                    erreur('{{eval:k*k*c}}', 'Si le côté était multiplié par ${{eval:k*k}}$, l\'aire serait multipliée par ${{eval:k*k*k*k}}$.',
                           'Côté multiplié comme l\'aire'))],
              ['L\'aire du premier carré : ${{c}}^{2} = {{eval:c*c}}~\\unit{cm^2}$. Celle du nouveau : ${{eval:k*k}} \\times {{eval:c*c}} = {{eval:k*k*c*c}}~\\unit{cm^2}$.',
               'Son côté : $\\sqrt{ {{eval:k*k*c*c}}} = ' + col('{{eval:k*c}}') + '~\\unit{cm}$.'],
              'Calcule l\'aire du nouveau carré, puis cherche le nombre dont le carré vaut cette aire.'),
    variation('Un carré a un côté de ${{c}}~\\unit{cm}$. On construit un autre carré dont l\'aire est le double.\n\n'
              'Quelle est la valeur exacte du côté du nouveau carré ?\n\n$?~\\unit{cm}$',
              [var('c', '2..12')],
              [case('{{c}}\\sqrt{2}',
                    erreur('{{eval:2*c}}', 'Si le côté doublait, l\'aire serait multipliée par $4$.', 'Côté doublé'),
                    erreur('\\sqrt{ {{eval:2*c}} }', 'L\'aire du premier carré est ${{c}}^{2}$, pas ${{c}}$ : le double est $2 \\times {{eval:c*c}}$.',
                           'Aire confondue avec le côté'))],
              ['L\'aire du premier carré : ${{c}}^{2} = {{eval:c*c}}~\\unit{cm^2}$ ; le double : ${{eval:2*c*c}}~\\unit{cm^2}$.',
               'Le côté du nouveau carré : $\\sqrt{ {{eval:2*c*c}}} = \\sqrt{ {{eval:c*c}} \\times 2} = ' + col('{{c}}\\sqrt{2}') + '~\\unit{cm}$.'],
              'Calcule l\'aire du nouveau carré, puis sa racine carrée ; $\\sqrt{a \\times b} = \\sqrt{a} \\times \\sqrt{b}$.'),
    variation('Un disque a une aire de ${{A}}~\\unit{cm^2}$.\n\nQuel est son rayon ? Arrondis au millimètre.\n\n$?~\\unit{cm}$',
              [var('A', '20..300')],
              [case('{{eval:round(10*sqrt(A/\\pi))/10;d}}', precision={'type': 'decimal', 'digits': 1})],
              ['L\'aire d\'un disque de rayon $r$ est $\\pi r^{2}$ : $\\pi r^{2} = {{A}}$, donc $r^{2} = \\dfrac{ {{A}}}{\\pi}$.',
               '$r = \\sqrt{\\dfrac{ {{A}}}{\\pi}} \\approx ' + col('{{eval:round(10*sqrt(A/\\pi))/10;d}}') + '~\\unit{cm}$.'],
              'L\'aire d\'un disque de rayon $r$ est $\\pi \\times r^{2}$.'),
]
R3_SPECS = [
    spec('Côté 5, aire × 9 : 15', 0, {'c': 5, 'k': 3}, '15', 'correct'),
    spec('Erreur : 45', 0, {'c': 5, 'k': 3}, '45', 'incorrect', 'Si le côté était multiplié par $9$, l\'aire serait multipliée par $81$.'),
    spec('Côté 6, aire double : 6√2', 1, {'c': 6}, '6\\sqrt{2}', 'correct'),
    spec('Erreur : 12', 1, {'c': 6}, '12', 'incorrect', 'Si le côté doublait, l\'aire serait multipliée par $4$.'),
    spec('Erreur : √12', 1, {'c': 6}, '\\sqrt{12}', 'incorrect',
         'L\'aire du premier carré est $6^2$, pas $6$ : le double est $2 \\times 36$.'),
    spec('Disque de 100 cm² : 5,6 cm', 2, {'A': 100}, '5,6', 'correct'),
    spec('Erreur : 10 (racine sans π)', 2, {'A': 100}, '10', 'incorrect'),
]
MODELES.append(modele('10-agrandir-une-aire', RACINES, '3-009', 'Agrandir une aire',
                      'Racine carrée et aires : aire × 9 → côté × 3 ; aire doublée → côté × √2 (6√2) ;'
                      ' rayon d\'un disque d\'aire donnée',
                      2, R3, R3_SPECS))

for nom, m in MODELES:
    with open(f'{DOSSIER}/{nom}.json', 'w') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(MODELES), 'modèles écrits')
