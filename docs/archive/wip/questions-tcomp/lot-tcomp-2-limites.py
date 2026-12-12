"""Écrit les 7 modèles du lot 2 « limites de fonctions » des maths complémentaires de Terminale dans
scripts/questions/tcomp-2-limites/.

Phase 0 validée par David le 2026-12-11 (« je valide », § 10 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                   | Niveau |
| N1 | TCOMP-221 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N2 | TCOMP-334 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N3 | TCOMP-335 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N4 | TCOMP-336 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N5 | TCOMP-337 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N6 | TCOMP-338 | Fonctions > Limites de fonctions > limites usuelles    | 1      |
| N7 | TCOMP-378 | Fonctions > Limites de fonctions (notion)              | 3      |

Décisions : L5 un modèle par fonction de référence + un modèle en contexte ; L6 jusqu'à a + b·f(x),
pas plus loin (230 couvert ailleurs) ; L7 piège « √x, ln x en −∞ : la question n'a pas de sens » ;
L8 contextes température, coût moyen, concentration, population, sans croissance comparée.
Voisins à ne pas répéter : 6d611634 (k xⁿ, k/xⁿ, k√x, TCOMP-333), a6b6db45 (b + a ln x en 0).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-2-limites.py scripts/questions/tcomp-2-limites
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PINF = '+\\infty'
MINF = '-\\infty'


def lim(a):
    return '\\displaystyle\\lim_{x\\to' + a + '}'


def spec(desc, vi, variables, answers, status, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in variables.items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(nom, noeud, point, title, description, level, variations, specs, delay=45):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': {'blankDefaults': {'acceptDecimal': True}, 'cleanCoefficients': True},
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


def courbe(x, y, expr, description):
    return bloc('courbe', 'x: ' + x, 'y: ' + y, 'grille: 1 ; 1', 'f(x) = ' + expr + '   bleu   nom=C_f',
                'taille: moyenne', 'description: ' + description)


# Borne choisie par c : 0 → +∞, 1 → −∞.
BORNE = si('c==0', PINF, MINF)
DEFINIE_R = 'Soit $f$ la fonction définie sur $\\mathbb{R}$ par '
LIM_F_BORNE = '$' + lim(BORNE) + 'f(x)=?$'

MODELES = []
USUELLES = 'Fonctions > Limites de fonctions > limites usuelles'

M_CTE = 'La constante ${{a}}$ ne change pas une limite infinie : regarde le terme qui grandit.'
M_SIGNE_B = 'Le coefficient ${{b}}$ est {{if:b>0|positif : il garde|négatif : il change}} le signe de la limite.'


def operation(expr_f, expr_txt, lim_ref, sg, variables, hint, conditions=None, borne=BORNE,
              domaine=DEFINIE_R):
    """f(x) = a + b·(fonction de référence), limite infinie : le signe vient de b."""
    reponse = si(sg + '>0', PINF, MINF)
    return variation(
        domaine + '$f(x)={{a}}{{b;+}}' + expr_f + '$.\n\nDétermine la limite de $f$ en $' + borne
        + '$.\n\n$' + lim(borne) + 'f(x)=?$',
        variables,
        [case(reponse,
              erreur(si(sg + '>0', MINF, PINF), M_SIGNE_B, 'Signe du coefficient b'),
              erreur('{{a}}', M_CTE, 'Constante prise pour la limite'),
              erreur('0', 'Le terme $' + expr_txt + '$ ne tend pas vers $0$ : relis la limite du cours.',
                     'Limite 0'))],
        [lim_ref,
         'On multiplie par ${{b}}$ : {{if:b>0|le signe ne change pas|le signe change}} ; ajouter ${{a}}$ ne'
         ' change pas une limite infinie.',
         '$$' + lim(borne) + 'f(x)=' + col(reponse) + '$$'],
        hint, conditions)


# --- N1, TCOMP-221 : fonction carré --------------------------------------------------------------

M_CARRE_POS = 'Un carré est toujours positif : $x^2$ ne peut pas tendre vers $-\\infty$.'
M_CARRE_0 = 'Quand $x$ s\'éloigne de $0$, $x^2$ devient de plus en plus grand.'

V221_DIRECT = variation(
    'Détermine la limite de la fonction carré en $' + BORNE + '$.\n\n$' + lim(BORNE) + 'x^2=?$',
    [var('c', '0..1')],
    [case(PINF, erreur(MINF, M_CARRE_POS, 'Limite −∞'), erreur('0', M_CARRE_0, 'Limite 0'))],
    ['{{if:c==0|Quand $x$ devient très grand, $x^2$ aussi.|Quand $x$ tend vers $-\\infty$, $x^2=(-x)^2$'
     ' devient très grand, et reste positif.}}',
     '$$' + lim(BORNE) + 'x^2=' + col(PINF) + '$$'],
    'Calcule $x^2$ pour $x={{if:c==0|1000|-1000}}$.')
V221_COURBE = variation(
    'On a tracé la courbe de la fonction carré.\n\n'
    + courbe('-4 ; 4', '-1 ; 10', 'x^2', 'Parabole de sommet l\'origine, tournée vers le haut.')
    + '\n\nQuand $x$ tend vers $' + BORNE + '$, $x^2$…\n\n'
    + choix('tend vers $+\\infty$', 'tend vers $-\\infty$', 'tend vers $0$', 'n\'a pas de limite'),
    [var('c', '0..1')], [case('0')],
    ['Les deux branches de la parabole montent sans fin, à gauche comme à droite.',
     'Donc $' + lim(BORNE) + 'x^2=' + col(PINF) + '$.'],
    'Suis la branche de la courbe {{if:c==0|vers la droite|vers la gauche}} : monte-t-elle ou descend-elle ?')
V221_OPERATION = operation(
    'x^2', 'x^2', 'La fonction carré tend vers $+\\infty$ en $+\\infty$ et en $-\\infty$.', 'b',
    [var('a', '1..9;±'), var('b', '2..5;±'), var('c', '0..1')],
    'Quelle est la limite de $x^2$ ? Que change le coefficient ${{b}}$ ?')

MODELES.append(modele(
    '01-limites-fonction-carre', USUELLES, 'TCOMP-221',
    'Cours : limites de la fonction carré',
    'Limites de x² en +∞ et en −∞ (case), lues sur la parabole (choix), limite de a + b x² (signe de b)',
    1, [V221_DIRECT, V221_COURBE, V221_OPERATION],
    [spec('+∞ en +∞', 0, {'c': 0}, PINF, 'correct'),
     spec('+∞ en −∞', 0, {'c': 1}, PINF, 'correct'),
     spec('Erreur : −∞ en −∞', 0, {'c': 1}, MINF, 'incorrect', M_CARRE_POS),
     spec('Erreur : 0', 0, {'c': 0}, '0', 'incorrect', M_CARRE_0),
     spec('Courbe : +∞', 1, {'c': 1}, '0', 'correct'),
     spec('Courbe : −∞', 1, {'c': 1}, '1', 'incorrect'),
     spec('3 − 2x² en −∞ : −∞', 2, {'a': 3, 'b': -2, 'c': 1}, MINF, 'correct'),
     spec('Erreur : signe de b', 2, {'a': 3, 'b': -2, 'c': 1}, PINF, 'incorrect',
          'Le coefficient $-2$ est négatif : il change le signe de la limite.'),
     spec('Erreur : constante', 2, {'a': 3, 'b': -2, 'c': 1}, '3', 'incorrect',
          'La constante $3$ ne change pas une limite infinie : regarde le terme qui grandit.'),
     spec('−4 + 5x² en +∞ : +∞', 2, {'a': -4, 'b': 5, 'c': 0}, PINF, 'correct')]))

# --- N2, TCOMP-334 : fonction cube ---------------------------------------------------------------

M_CUBE_NEG = 'Le cube d\'un nombre négatif est négatif : en $-\\infty$, $x^3$ tend vers $-\\infty$.'
M_CUBE_POS = 'Le cube d\'un nombre positif est positif : en $+\\infty$, $x^3$ tend vers $+\\infty$.'
M_CUBE_0 = 'Quand $x$ s\'éloigne de $0$, $x^3$ devient de plus en plus grand en valeur absolue.'

V334_DIRECT = variation(
    'Détermine la limite de la fonction cube en $' + BORNE + '$.\n\n$' + lim(BORNE) + 'x^3=?$',
    [var('c', '0..1')],
    [case(BORNE,
          erreur(si('c==0', MINF, PINF), si('c==0', M_CUBE_POS, M_CUBE_NEG), 'Signe de la limite'),
          erreur('0', M_CUBE_0, 'Limite 0'))],
    ['{{if:c==0|Quand $x$ devient très grand, $x^3$ aussi.|Pour $x<0$, $x^3<0$ : quand $x$ tend vers'
     ' $-\\infty$, $x^3$ devient très grand en valeur absolue, et reste négatif.}}',
     '$$' + lim(BORNE) + 'x^3=' + col(BORNE) + '$$'],
    'Calcule $x^3$ pour $x={{if:c==0|100|-100}}$.')
V334_COURBE = variation(
    'On a tracé la courbe de la fonction cube.\n\n'
    + courbe('-3 ; 3', '-9 ; 9', 'x^3', 'Courbe croissante passant par l\'origine, qui descend à gauche et monte à droite.')
    + '\n\nQuand $x$ tend vers $' + BORNE + '$, $x^3$…\n\n'
    + choix('tend vers $' + BORNE + '$', 'tend vers $' + si('c==0', MINF, PINF) + '$', 'tend vers $0$',
            'n\'a pas de limite'),
    [var('c', '0..1')], [case('0')],
    ['La courbe {{if:c==0|monte sans fin vers la droite|descend sans fin vers la gauche}}.',
     'Donc $' + lim(BORNE) + 'x^3=' + col(BORNE) + '$.'],
    'Suis la branche de la courbe {{if:c==0|vers la droite|vers la gauche}} : monte-t-elle ou descend-elle ?')
V334_OPERATION = operation(
    'x^3', 'x^3', 'La fonction cube tend vers $+\\infty$ en $+\\infty$ et vers $-\\infty$ en $-\\infty$.', 'sg',
    [var('a', '1..9;±'), var('b', '2..5;±'), var('c', '0..1'), var('sg', '{{eval:sign(b)*(1-2*c)}}')],
    'Quelle est la limite de $x^3$ en $' + BORNE + '$ ? Que change le coefficient ${{b}}$ ?')

MODELES.append(modele(
    '02-limites-fonction-cube', USUELLES, 'TCOMP-334',
    'Cours : limites de la fonction cube',
    'Limites de x³ en +∞ et en −∞ (case), lues sur la courbe (choix), limite de a + b x³ (signes de b et de la borne)',
    1, [V334_DIRECT, V334_COURBE, V334_OPERATION],
    [spec('+∞ en +∞', 0, {'c': 0}, PINF, 'correct'),
     spec('−∞ en −∞', 0, {'c': 1}, MINF, 'correct'),
     spec('Erreur : +∞ en −∞', 0, {'c': 1}, PINF, 'incorrect', M_CUBE_NEG),
     spec('Erreur : 0', 0, {'c': 1}, '0', 'incorrect', M_CUBE_0),
     spec('Courbe : −∞', 1, {'c': 1}, '0', 'correct'),
     spec('Courbe : +∞', 1, {'c': 1}, '1', 'incorrect'),
     spec('2 − 3x³ en −∞ : +∞', 2, {'a': 2, 'b': -3, 'c': 1, 'sg': 1}, PINF, 'correct'),
     spec('Erreur : signe', 2, {'a': 2, 'b': -3, 'c': 1, 'sg': 1}, MINF, 'incorrect',
          'Le coefficient $-3$ est négatif : il change le signe de la limite.'),
     spec('4x³ − 1 en −∞ : −∞', 2, {'a': -1, 'b': 4, 'c': 1, 'sg': -1}, MINF, 'correct')]))

# --- N3, TCOMP-335 : fonction racine carrée --------------------------------------------------------

DEFINIE_POS = 'Soit $f$ la fonction définie sur $\\left[0\\,;+\\infty\\right[$ par '
M_RAC_0 = 'Quand $x$ grandit, $\\sqrt{x}$ grandit aussi, sans limite : $\\sqrt{10\\,000}=100$.'
M_RAC_NEG = 'Une racine carrée est toujours positive : $\\sqrt{x}$ ne peut pas tendre vers $-\\infty$.'
M_RAC_1 = '$\\sqrt{x}$ grandit lentement, mais sans s\'arrêter : $\\sqrt{x}$ dépasse $1$, puis $10$, puis $100$…'

V335_DIRECT = variation(
    'Détermine la limite de la fonction racine carrée en $+\\infty$.\n\n$' + lim(PINF) + '\\sqrt{x}=?$',
    [],
    [case(PINF, erreur('0', M_RAC_0, 'Limite 0'), erreur(MINF, M_RAC_NEG, 'Limite −∞'),
          erreur('1', M_RAC_1, 'Limite 1'))],
    ['$\\sqrt{100}=10$, $\\sqrt{10\\,000}=100$, $\\sqrt{1\\,000\\,000}=1\\,000$ : $\\sqrt{x}$ grandit sans fin.',
     '$$' + lim(PINF) + '\\sqrt{x}=' + col(PINF) + '$$'],
    'Calcule $\\sqrt{x}$ pour $x=100$, puis $x=10\\,000$.')
V335_MOINS_INF = variation(
    'Peut-on chercher la limite de la fonction racine carrée en $-\\infty$ ?\n\n'
    + choix('Non : $\\sqrt{x}$ n\'est définie que pour $x\\geqslant0$.', 'Oui, elle vaut $-\\infty$.',
            'Oui, elle vaut $+\\infty$.', 'Oui, elle vaut $0$.'),
    [], [case('0')],
    ['La fonction racine carrée est définie sur $\\left[0\\,;+\\infty\\right[$ : $x$ ne peut pas tendre vers'
     ' $-\\infty$.',
     'La bonne réponse : $' + col('\\text{la question n\'a pas de sens}') + '$.'],
    'Que vaut $\\sqrt{-4}$ ?')
V335_COURBE = variation(
    'On a tracé la courbe de la fonction racine carrée.\n\n'
    + courbe('-1 ; 16', '-1 ; 5', 'sqrt(x)', 'Courbe croissante partant de l\'origine, qui monte de moins en moins vite.')
    + '\n\nQuand $x$ tend vers $+\\infty$, $\\sqrt{x}$…\n\n'
    + choix('tend vers $+\\infty$', 'tend vers $4$', 'tend vers $0$', 'n\'a pas de limite'),
    [], [case('0')],
    ['La courbe monte de moins en moins vite, mais elle ne s\'arrête jamais de monter : $\\sqrt{x}$ dépasse'
     ' n\'importe quel nombre.',
     'Donc $' + lim(PINF) + '\\sqrt{x}=' + col(PINF) + '$.'],
    'Prolonge la courbe par la pensée : $\\sqrt{25}=5$, $\\sqrt{100}=10$.')
V335_OPERATION = operation(
    '\\sqrt{x}', '\\sqrt{x}', '$' + lim(PINF) + '\\sqrt{x}=+\\infty$.', 'b',
    [var('a', '1..9;±'), var('b', '2..5;±')],
    'Quelle est la limite de $\\sqrt{x}$ en $+\\infty$ ? Que change le coefficient ${{b}}$ ?',
    borne=PINF, domaine=DEFINIE_POS)

MODELES.append(modele(
    '03-limite-fonction-racine-carree', USUELLES, 'TCOMP-335',
    'Cours : limite de la fonction racine carrée',
    'Limite de √x en +∞ (case), en −∞ : la question n\'a pas de sens (choix), lue sur la courbe (choix), limite de a + b√x',
    1, [V335_DIRECT, V335_MOINS_INF, V335_COURBE, V335_OPERATION],
    [spec('+∞', 0, {}, PINF, 'correct'),
     spec('Erreur : 0', 0, {}, '0', 'incorrect', M_RAC_0),
     spec('Erreur : 1', 0, {}, '1', 'incorrect', M_RAC_1),
     spec('Choix : pas de sens', 1, {}, '0', 'correct'),
     spec('Choix : 0', 1, {}, '3', 'incorrect'),
     spec('Courbe : +∞', 2, {}, '0', 'correct'),
     spec('Courbe : 4', 2, {}, '1', 'incorrect'),
     spec('1 − 3√x : −∞', 3, {'a': 1, 'b': -3}, MINF, 'correct'),
     spec('Erreur : constante', 3, {'a': 1, 'b': -3}, '1', 'incorrect',
          'La constante $1$ ne change pas une limite infinie : regarde le terme qui grandit.')]))

# --- N4, TCOMP-336 : fonction inverse -------------------------------------------------------------

M_INV_INF = 'Quand $x$ devient très grand en valeur absolue, $\\dfrac{1}{x}$ devient très petit : $\\dfrac{1}{1000}=0{,}001$.'
M_INV_0 = ('Quand $x$ se rapproche de $0$, $\\dfrac{1}{x}$ devient très grand en valeur absolue :'
           ' $\\dfrac{1}{0{,}001}=1000$.')
M_INV_SIGNE = 'Regarde le signe de $x$ : $\\dfrac{1}{x}$ a le même signe que $x$.'
M_INV_1 = '$\\dfrac{1}{x}$ vaut $1$ pour $x = 1$ seulement ; quand $x$ grandit, il se rapproche de $0$.'
COTE = si('c==0', 'x>0', 'x<0')

V336_INFINI = variation(
    'Détermine la limite de la fonction inverse en $' + BORNE + '$.\n\n$' + lim(BORNE) + '\\dfrac{1}{x}=?$',
    [var('c', '0..1')],
    [case('0', erreur(BORNE, M_INV_INF, 'Limite infinie'), erreur('1', M_INV_1, 'Limite 1'),
          erreur(si('c==0', MINF, PINF), M_INV_INF, 'Limite infinie de signe opposé'))],
    ['$\\dfrac{1}{{{if:c==0|1000|-1000}}}={{if:c==0|0{,}001|-0{,}001}}$ : quand $x$ tend vers $' + BORNE
     + '$, $\\dfrac{1}{x}$ se rapproche de $0$.',
     '$$' + lim(BORNE) + '\\dfrac{1}{x}=' + col('0') + '$$'],
    'Calcule $\\dfrac{1}{x}$ pour $x={{if:c==0|1000|-1000}}$.')
V336_ZERO = variation(
    'Détermine la limite de la fonction inverse en $0$, avec $' + COTE + '$.\n\n$' + lim('0') + '\\dfrac{1}{x}=?$',
    [var('c', '0..1')],
    [case(BORNE, erreur(si('c==0', MINF, PINF), M_INV_SIGNE, 'Signe de la limite'),
          erreur('0', M_INV_0, 'Limite 0'))],
    ['$\\dfrac{1}{{{if:c==0|0{,}001|-0{,}001}}}={{if:c==0|1000|-1000}}$ : quand $x$ se rapproche de $0$,'
     ' $\\dfrac{1}{x}$ devient très grand en valeur absolue, du signe de $x$.',
     '$$' + lim('0') + '\\dfrac{1}{x}=' + col(BORNE) + '\\quad(\\text{avec }' + COTE + ')$$'],
    'Calcule $\\dfrac{1}{x}$ pour $x={{if:c==0|0{,}001|-0{,}001}}$.')
V336_COURBE = variation(
    'On a tracé la courbe de la fonction inverse.\n\n'
    + courbe('-5 ; 5', '-5 ; 5', '1/x', 'Hyperbole en deux branches, l\'une dans le quart en haut à droite, l\'autre dans le quart en bas à gauche.')
    + '\n\nQuelles droites sont des asymptotes à cette courbe ?\n\n'
    + choix('L\'axe des abscisses et l\'axe des ordonnées', 'L\'axe des abscisses seulement',
            'L\'axe des ordonnées seulement', 'La droite d\'équation $y=x$'),
    [], [case('0')],
    ['En $+\\infty$ et en $-\\infty$, $\\dfrac{1}{x}$ tend vers $0$ : la courbe se rapproche de l\'axe des'
     ' abscisses ($y=0$).',
     'En $0$, $\\dfrac{1}{x}$ tend vers $+\\infty$ ou $-\\infty$ : la courbe longe l\'axe des ordonnées ($x=0$).',
     'Les asymptotes sont $' + col('\\text{les deux axes}') + '$.'],
    'Regarde ce que fait la courbe loin à droite, puis tout près de l\'axe des ordonnées.')
M_INV_CTE = 'Le quotient $\\dfrac{ {{b}} }{x}$ tend vers $0$, mais la constante ${{a}}$ reste.'
V336_OPERATION = variation(
    'Soit $f$ la fonction définie sur $\\mathbb{R}^*$ par $f(x)={{a}}{{if:s==0|+|-}}\\dfrac{ {{b}} }{x}$.\n\nDétermine la'
    ' limite de $f$ en $' + BORNE + '$.\n\n$' + lim(BORNE) + 'f(x)=?$',
    [var('a', '1..9;±'), var('b', '2..9'), var('s', '0..1'), var('c', '0..1')],
    [case('{{a}}', erreur('0', M_INV_CTE, 'Constante oubliée'),
          erreur('{{eval:a+b*(1-2*s)}}', 'Ce n\'est pas $x$ qui vaut $1$ : $\\dfrac{1}{x}$ tend vers $0$.', 'Remplacement par 1/x = 1'),
          erreur(BORNE, M_INV_INF, 'Limite infinie'))],
    ['$' + lim(BORNE) + '\\dfrac{1}{x}=0$, donc $\\dfrac{ {{b}} }{x}$ tend aussi vers $0$.',
     '$$' + lim(BORNE) + 'f(x)={{a}}+0=' + col('{{a}}') + '$$'],
    'Quelle est la limite de $\\dfrac{1}{x}$ en $' + BORNE + '$ ?')

MODELES.append(modele(
    '04-limites-fonction-inverse', USUELLES, 'TCOMP-336',
    'Cours : limites de la fonction inverse',
    'Limites de 1/x en +∞ et −∞ (0), en 0 à droite et à gauche (case), asymptotes de l\'hyperbole (choix), limite de a + b/x',
    1, [V336_INFINI, V336_ZERO, V336_COURBE, V336_OPERATION],
    [spec('0 en +∞', 0, {'c': 0}, '0', 'correct'),
     spec('Erreur : +∞', 0, {'c': 0}, PINF, 'incorrect', M_INV_INF),
     spec('Erreur : 1', 0, {'c': 1}, '1', 'incorrect', M_INV_1),
     spec('0⁺ : +∞', 1, {'c': 0}, PINF, 'correct'),
     spec('0⁻ : −∞', 1, {'c': 1}, MINF, 'correct'),
     spec('Erreur : +∞ en 0⁻', 1, {'c': 1}, PINF, 'incorrect', M_INV_SIGNE),
     spec('Erreur : 0', 1, {'c': 0}, '0', 'incorrect', M_INV_0),
     spec('Asymptotes : les deux axes', 2, {}, '0', 'correct'),
     spec('Asymptotes : y = x', 2, {}, '3', 'incorrect'),
     spec('3 − 2/x en −∞ : 3', 3, {'a': 3, 'b': 2, 's': 1, 'c': 1}, '3', 'correct'),
     spec('Erreur : 0', 3, {'a': 3, 'b': 2, 's': 1, 'c': 1}, '0', 'incorrect',
          'Le quotient $\\dfrac{ 2 }{x}$ tend vers $0$, mais la constante $3$ reste.'),
     spec('Erreur : a − b', 3, {'a': 3, 'b': 2, 's': 1, 'c': 1}, '1', 'incorrect',
          'Ce n\'est pas $x$ qui vaut $1$ : $\\dfrac{1}{x}$ tend vers $0$.')]))

# --- N5, TCOMP-337 : fonction exponentielle -------------------------------------------------------

M_EXP_0 = 'Quand $x$ grandit, $\\mathrm{e}^x$ grandit très vite : $\\mathrm{e}^{10}\\approx22\\,026$.'
M_EXP_1 = '$\\mathrm{e}^0=1$, mais ici $x$ ne tend pas vers $0$.'
M_EXP_NEG = '$\\mathrm{e}^x$ est toujours strictement positif : il ne peut pas tendre vers $-\\infty$.'
M_EXP_INF_MOINS = 'Quand $x$ tend vers $-\\infty$, $\\mathrm{e}^x$ devient très petit : $\\mathrm{e}^{-10}\\approx0{,}000\\,045$.'

V337_PLUS = variation(
    'Détermine la limite de la fonction exponentielle en $+\\infty$.\n\n$' + lim(PINF) + '\\mathrm{e}^x=?$',
    [],
    [case(PINF, erreur('0', M_EXP_0, 'Limite 0'), erreur('1', M_EXP_1, 'Limite 1'),
          erreur(MINF, M_EXP_NEG, 'Limite −∞'))],
    ['$\\mathrm{e}^{10}\\approx22\\,026$, $\\mathrm{e}^{20}\\approx485\\,165\\,195$ : $\\mathrm{e}^x$ grandit sans fin.',
     '$$' + lim(PINF) + '\\mathrm{e}^x=' + col(PINF) + '$$'],
    'Calcule $\\mathrm{e}^{10}$ à la calculatrice.')
V337_MOINS = variation(
    'Détermine la limite de la fonction exponentielle en $-\\infty$.\n\n$' + lim(MINF) + '\\mathrm{e}^x=?$',
    [],
    [case('0', erreur(MINF, M_EXP_NEG, 'Limite −∞'), erreur('1', M_EXP_1, 'Limite 1'),
          erreur(PINF, M_EXP_INF_MOINS, 'Limite +∞'))],
    ['$\\mathrm{e}^{-10}\\approx0{,}000\\,045$ : quand $x$ tend vers $-\\infty$, $\\mathrm{e}^x$ se rapproche de'
     ' $0$, en restant positif.',
     '$$' + lim(MINF) + '\\mathrm{e}^x=' + col('0') + '$$'],
    'Calcule $\\mathrm{e}^{-10}$ à la calculatrice.')
V337_COURBE = variation(
    'On a tracé la courbe de la fonction exponentielle.\n\n'
    + courbe('-5 ; 3', '-1 ; 8', 'exp(x)', 'Courbe croissante, au-dessus de l\'axe des abscisses, passant par le point (0 ; 1).')
    + '\n\nQuand $x$ tend vers $-\\infty$, $\\mathrm{e}^x$…\n\n'
    + choix('se rapproche de $0$ en restant positif', 'tend vers $-\\infty$',
            'devient négatif', 'se rapproche de $1$'),
    [], [case('0')],
    ['À gauche, la courbe se rapproche de l\'axe des abscisses sans jamais le traverser : $\\mathrm{e}^x>0$.',
     'Donc $' + lim(MINF) + '\\mathrm{e}^x=' + col('0') + '$ : l\'axe des abscisses est asymptote en $-\\infty$.'],
    'Suis la courbe vers la gauche : de quelle droite se rapproche-t-elle ?')
M_EXP_CTE = '$\\mathrm{e}^x$ tend vers $0$ en $-\\infty$, mais la constante ${{a}}$ reste.'
V337_OPERATION = variation(
    DEFINIE_R + '$f(x)={{a}}{{b;+}}\\mathrm{e}^x$.\n\nDétermine la limite de $f$ en $-\\infty$.\n\n$'
    + lim(MINF) + 'f(x)=?$',
    [var('a', '1..9;±'), var('b', '2..9;±')],
    [case('{{a}}', erreur('0', M_EXP_CTE, 'Constante oubliée'),
          erreur('{{eval:a+b}}', 'C\'est en $0$ que $\\mathrm{e}^x$ vaut $1$ ; en $-\\infty$, il tend vers $0$.',
                 'e^x remplacé par 1'),
          erreur(si('b>0', MINF, PINF), M_EXP_INF_MOINS, 'Limite infinie'))],
    ['$' + lim(MINF) + '\\mathrm{e}^x=0$, donc ${{b}}\\mathrm{e}^x$ tend aussi vers $0$.',
     '$$' + lim(MINF) + 'f(x)={{a}}+0=' + col('{{a}}') + '$$'],
    'Quelle est la limite de $\\mathrm{e}^x$ en $-\\infty$ ?')
M_EXP_MX = 'Quand $x$ tend vers $+\\infty$, $-{{k}}x$ tend vers $-\\infty$ : $\\mathrm{e}^{-{{k}}x}$ se rapproche de $0$.'
V337_COMPOSEE = variation(
    DEFINIE_R + '$f(x)=\\mathrm{e}^{-{{k}}x}$.\n\nDétermine la limite de $f$ en $+\\infty$.\n\n$'
    + lim(PINF) + 'f(x)=?$',
    [var('k', '2..4')],
    [case('0', erreur(PINF, M_EXP_MX, 'Limite +∞'),
          erreur(MINF, M_EXP_NEG, 'Limite −∞'), erreur('1', M_EXP_1, 'Limite 1'))],
    ['Quand $x$ tend vers $+\\infty$, $-{{k}}x$ tend vers $-\\infty$.',
     'Or $\\mathrm{e}^X$ tend vers $0$ quand $X$ tend vers $-\\infty$ : $' + lim(PINF) + 'f(x)=' + col('0') + '$.'],
    'Que devient l\'exposant $-{{k}}x$ quand $x$ tend vers $+\\infty$ ?')

MODELES.append(modele(
    '05-limites-fonction-exponentielle', USUELLES, 'TCOMP-337',
    'Cours : limites de la fonction exponentielle',
    'Limites de eˣ en +∞ et en −∞ (case), lue sur la courbe (choix), limite de a + b eˣ en −∞, de e^(−kx) en +∞',
    1, [V337_PLUS, V337_MOINS, V337_COURBE, V337_OPERATION, V337_COMPOSEE],
    [spec('+∞', 0, {}, PINF, 'correct'),
     spec('Erreur : 0', 0, {}, '0', 'incorrect', M_EXP_0),
     spec('0 en −∞', 1, {}, '0', 'correct'),
     spec('Erreur : −∞', 1, {}, MINF, 'incorrect', M_EXP_NEG),
     spec('Erreur : 1', 1, {}, '1', 'incorrect', M_EXP_1),
     spec('Courbe : 0 en restant positif', 2, {}, '0', 'correct'),
     spec('Courbe : −∞', 2, {}, '1', 'incorrect'),
     spec('2 − 3eˣ en −∞ : 2', 3, {'a': 2, 'b': -3}, '2', 'correct'),
     spec('Erreur : 0', 3, {'a': 2, 'b': -3}, '0', 'incorrect',
          '$\\mathrm{e}^x$ tend vers $0$ en $-\\infty$, mais la constante $2$ reste.'),
     spec('Erreur : a + b', 3, {'a': 2, 'b': -3}, '-1', 'incorrect',
          'C\'est en $0$ que $\\mathrm{e}^x$ vaut $1$ ; en $-\\infty$, il tend vers $0$.'),
     spec('e^(−2x) en +∞ : 0', 4, {'k': 2}, '0', 'correct'),
     spec('Erreur : +∞', 4, {'k': 2}, PINF, 'incorrect',
          'Quand $x$ tend vers $+\\infty$, $-2 x$ tend vers $-\\infty$ : $\\mathrm{e}^{-2x}$ se rapproche de $0$.')]))

# --- N6, TCOMP-338 : fonction logarithme ----------------------------------------------------------

DEFINIE_LN = 'Soit $f$ la fonction définie sur $\\left]0\\,;+\\infty\\right[$ par '
M_LN_0 = '$\\ln x$ grandit lentement, mais sans s\'arrêter : $\\ln(10^{10})\\approx23$, $\\ln(10^{100})\\approx230$.'
M_LN_NEG = 'Pour $x>1$, $\\ln x$ est positif et croissant : il ne peut pas tendre vers $-\\infty$ en $+\\infty$.'
M_LN_1 = '$\\ln x$ dépasse $1$ dès que $x>\\mathrm{e}$, puis continue de grandir.'
M_LN_ZERO_0 = '$\\ln 1=0$, mais ici $x$ tend vers $0$, pas vers $1$.'
M_LN_ZERO_P = 'Pour $0 < x < 1$, $\\ln x$ est négatif : $\\ln(0{,}001)\\approx-6{,}9$.'
M_LN_ZERO_1 = '$\\ln x$ ne vaut $1$ qu\'en $x=\\mathrm{e}$ ; près de $0$, il est très négatif.'

V338_PLUS = variation(
    'Détermine la limite de la fonction logarithme népérien en $+\\infty$.\n\n$' + lim(PINF) + '\\ln x=?$',
    [],
    [case(PINF, erreur('0', M_LN_0, 'Limite 0'), erreur(MINF, M_LN_NEG, 'Limite −∞'),
          erreur('1', M_LN_1, 'Limite 1'))],
    ['$\\ln(10^{10})\\approx23$, $\\ln(10^{100})\\approx230$ : $\\ln x$ grandit lentement, mais dépasse n\'importe'
     ' quel nombre.',
     '$$' + lim(PINF) + '\\ln x=' + col(PINF) + '$$'],
    '$\\ln x=A$ revient à $x=\\mathrm{e}^A$ : pour tout nombre $A$, il y a un $x$ qui donne $\\ln x=A$.')
V338_ZERO = variation(
    'Détermine la limite de la fonction logarithme népérien en $0$ (avec $x>0$).\n\n$' + lim('0')
    + '\\ln x=?$',
    [],
    [case(MINF, erreur('0', M_LN_ZERO_0, 'Limite 0'), erreur(PINF, M_LN_ZERO_P, 'Limite +∞'),
          erreur('1', M_LN_ZERO_1, 'Limite 1'))],
    ['$\\ln(0{,}001)\\approx-6{,}9$, $\\ln(0{,}000\\,001)\\approx-13{,}8$ : près de $0$, $\\ln x$ est très négatif.',
     '$$' + lim('0') + '\\ln x=' + col(MINF) + '\\quad(\\text{avec }x>0)$$'],
    'Calcule $\\ln(0{,}001)$ à la calculatrice.')
V338_MOINS_INF = variation(
    'Peut-on chercher la limite de la fonction logarithme népérien en $-\\infty$ ?\n\n'
    + choix('Non : $\\ln x$ n\'est définie que pour $x>0$.', 'Oui, elle vaut $-\\infty$.',
            'Oui, elle vaut $0$.', 'Oui, elle vaut $+\\infty$.'),
    [], [case('0')],
    ['La fonction logarithme népérien est définie sur $\\left]0\\,;+\\infty\\right[$ : $x$ ne peut pas tendre'
     ' vers $-\\infty$.',
     'La bonne réponse : $' + col('\\text{la question n\'a pas de sens}') + '$.'],
    'Pour quels nombres $x$ peut-on calculer $\\ln x$ ?')
V338_COURBE = variation(
    'On a tracé la courbe de la fonction logarithme népérien.\n\n'
    + courbe('-1 ; 8', '-4 ; 3', 'ln(x)', 'Courbe croissante, à droite de l\'axe des ordonnées, passant par le point (1 ; 0).')
    + '\n\nQuelle droite est une asymptote à cette courbe ?\n\n'
    + choix('L\'axe des ordonnées', 'L\'axe des abscisses', 'La droite d\'équation $x=1$',
            'Aucune droite'),
    [], [case('0')],
    ['Quand $x$ se rapproche de $0$ (avec $x>0$), $\\ln x$ tend vers $-\\infty$ : la courbe longe l\'axe des'
     ' ordonnées vers le bas.',
     'En $+\\infty$, $\\ln x$ tend vers $+\\infty$ : pas d\'asymptote horizontale.',
     'L\'asymptote est $' + col('\\text{l\'axe des ordonnées}') + '$ ($x=0$).'],
    'Regarde la courbe tout près de l\'axe des ordonnées, puis loin à droite.')
V338_OPERATION = operation(
    '\\ln x', '\\ln x', '$' + lim(PINF) + '\\ln x=+\\infty$.', 'b',
    [var('a', '1..9;±'), var('b', '2..5;±')],
    'Quelle est la limite de $\\ln x$ en $+\\infty$ ? Que change le coefficient ${{b}}$ ?',
    borne=PINF, domaine=DEFINIE_LN)

MODELES.append(modele(
    '06-limites-fonction-logarithme', USUELLES, 'TCOMP-338',
    'Cours : limites de la fonction logarithme népérien',
    'Limites de ln x en +∞ et en 0 (case), en −∞ : la question n\'a pas de sens (choix), asymptote lue sur la courbe (choix), limite de a + b ln x en +∞',
    1, [V338_PLUS, V338_ZERO, V338_MOINS_INF, V338_COURBE, V338_OPERATION],
    [spec('+∞', 0, {}, PINF, 'correct'),
     spec('Erreur : 0', 0, {}, '0', 'incorrect', M_LN_0),
     spec('−∞ en 0', 1, {}, MINF, 'correct'),
     spec('Erreur : 0', 1, {}, '0', 'incorrect', M_LN_ZERO_0),
     spec('Erreur : +∞', 1, {}, PINF, 'incorrect', M_LN_ZERO_P),
     spec('Choix : pas de sens', 2, {}, '0', 'correct'),
     spec('Choix : −∞', 2, {}, '1', 'incorrect'),
     spec('Asymptote : axe des ordonnées', 3, {}, '0', 'correct'),
     spec('Asymptote : axe des abscisses', 3, {}, '1', 'incorrect'),
     spec('5 − 2 ln x : −∞', 4, {'a': 5, 'b': -2}, MINF, 'correct'),
     spec('Erreur : signe', 4, {'a': 5, 'b': -2}, PINF, 'incorrect',
          'Le coefficient $-2$ est négatif : il change le signe de la limite.')]))

# --- N7, TCOMP-378 : limites en contexte ----------------------------------------------------------

M_DEPART = 'C\'est la valeur au départ, pour $t = 0$ ; la question porte sur $t$ très grand.'
M_EXP_DISPARAIT = ('Le terme en $\\mathrm{e}^{-kt}$ tend vers $0$, mais l\'autre terme reste : la limite'
                   ' n\'est pas $0$.')
M_PAS_INFINI = 'Le terme en $\\mathrm{e}^{-kt}$ tend vers $0$ : la quantité se stabilise, elle ne grandit pas sans fin.'
LIM_T = '\\displaystyle\\lim_{t\\to+\\infty}'


def contexte(statement, variables, limite, erreurs, steps, phrases, hint):
    return variation(statement + '\n\n' + choix(*phrases), variables, [case(limite, *erreurs), case('0')],
                     steps, hint)


V378_CAFE = contexte(
    'Une tasse de café est posée dans une pièce. Sa température, en degrés Celsius, au bout de $t$ minutes'
    ' est $T(t)={{a}}+{{d}}\\mathrm{e}^{-{{eval:k/100;d}}t}$.\n\nDétermine la limite de $T$ en $+\\infty$.'
    '\n\n$' + LIM_T + 'T(t)=?$\n\nQue signifie ce résultat ?',
    [var('a', '18..22'), var('d', '50|55|60|65|70'), var('k', '5|10|20')],
    '{{a}}',
    [erreur('{{eval:a+d}}', M_DEPART, 'Valeur au départ'), erreur('0', M_EXP_DISPARAIT, 'Limite 0'),
     erreur(PINF, M_PAS_INFINI, 'Limite +∞')],
    ['Quand $t$ tend vers $+\\infty$, $-{{eval:k/100;d}}t$ tend vers $-\\infty$, donc'
     ' $\\mathrm{e}^{-{{eval:k/100;d}}t}$ tend vers $0$.',
     '$' + LIM_T + 'T(t)={{a}}+{{d}}\\times0=' + col('{{a}}') + '$ : à long terme, le café est à la température'
     ' de la pièce, ${{a}}~\\unit{°C}$.'],
    ['À long terme, le café est à la température de la pièce, ${{a}}~\\unit{°C}$.',
     'Le café finit par refroidir jusqu\'à $0~\\unit{°C}$.',
     'Le café refroidit sans jamais s\'arrêter.',
     'Le café garde sa température de départ.'],
    'Que devient $\\mathrm{e}^{-{{eval:k/100;d}}t}$ quand $t$ devient très grand ?')

M_CM_0 = '$\\dfrac{ {{b}} }{x}$ tend vers $0$, mais le coût ${{a}}$ de chaque objet reste.'
M_CM_B = '${{b}}$ euros sont les frais fixes, partagés entre tous les objets : leur part tend vers $0$.'
M_CM_INF = 'Le coût moyen diminue quand on produit plus : il ne grandit pas sans fin.'
V378_COUT = contexte(
    'Une entreprise fabrique $x$ objets ($x>0$). Le coût total, en euros, est $C(x)={{a}}x+{{b}}$. Le coût'
    ' moyen d\'un objet est $M(x)=\\dfrac{C(x)}{x}={{a}}+\\dfrac{ {{b}} }{x}$.\n\nDétermine la limite de $M$ en'
    ' $+\\infty$.\n\n$' + lim(PINF) + 'M(x)=?$\n\nQue signifie ce résultat ?',
    [var('a', '2..9'), var('b', '200|300|500|800|1000')],
    '{{a}}',
    [erreur('0', M_CM_0, 'Limite 0'), erreur('{{b}}', M_CM_B, 'Frais fixes pris pour la limite'),
     erreur(PINF, M_CM_INF, 'Limite +∞')],
    ['$' + lim(PINF) + '\\dfrac{ {{b}} }{x}=0$.',
     '$' + lim(PINF) + 'M(x)=' + col('{{a}}') + '$ : quand on fabrique beaucoup d\'objets, les frais fixes'
     ' se partagent, et le coût moyen se rapproche de ${{a}}$ euros.'],
    ['Quand on fabrique beaucoup d\'objets, le coût moyen se rapproche de ${{a}}$ euros.',
     'Quand on fabrique beaucoup d\'objets, chaque objet finit par ne plus rien coûter.',
     'Plus on fabrique d\'objets, plus le coût moyen augmente, sans limite.',
     'Quand on fabrique beaucoup d\'objets, le coût moyen se rapproche de ${{b}}$ euros.'],
    'Que devient $\\dfrac{ {{b}} }{x}$ quand $x$ devient très grand ?')

M_CONC_0 = 'L\'exponentielle tend vers $0$, donc la parenthèse tend vers $1$, pas vers $0$.'
M_CONC_1 = 'La parenthèse tend vers $1$ : multiplie par ${{c}}$.'
V378_CONCENTRATION = contexte(
    'Un patient reçoit un médicament en perfusion continue. La concentration du médicament dans le sang, en'
    ' milligrammes par litre, au bout de $t$ heures est $C(t)={{c}}\\left(1-\\mathrm{e}^{-{{eval:k/10;d}}t}\\right)$.'
    '\n\nDétermine la limite de $C$ en $+\\infty$.\n\n$' + LIM_T + 'C(t)=?$\n\nQue signifie ce résultat ?',
    [var('c', '4..12'), var('k', '2..5')],
    '{{c}}',
    [erreur('0', M_CONC_0, 'Limite 0'), erreur('1', M_CONC_1, 'Facteur oublié'),
     erreur(PINF, M_PAS_INFINI, 'Limite +∞')],
    ['$\\mathrm{e}^{-{{eval:k/10;d}}t}$ tend vers $0$, donc $1-\\mathrm{e}^{-{{eval:k/10;d}}t}$ tend vers $1$.',
     '$' + LIM_T + 'C(t)={{c}}\\times1=' + col('{{c}}') + '$ : la concentration se stabilise autour de'
     ' ${{c}}~\\unit{mg/L}$.'],
    ['La concentration se stabilise autour de ${{c}}~\\unit{mg/L}$.',
     'La concentration augmente sans limite.',
     'Le médicament finit par disparaître du sang.',
     'La concentration reste égale à $0$.'],
    'Que devient $\\mathrm{e}^{-{{eval:k/10;d}}t}$ quand $t$ devient très grand ?')

V378_POPULATION = contexte(
    'Dans une réserve, on réintroduit une espèce d\'oiseaux. Le nombre d\'oiseaux au bout de $t$ années est'
    ' modélisé par $P(t)={{n}}-{{d}}\\mathrm{e}^{-{{eval:k/100;d}}t}$.\n\nDétermine la limite de $P$ en $+\\infty$.'
    '\n\n$' + LIM_T + 'P(t)=?$\n\nQue signifie ce résultat ?',
    [var('n', '800|1000|1200|1500'), var('d', '500|600|700'), var('k', '5|10|20')],
    '{{n}}',
    [erreur('{{eval:n-d}}', M_DEPART, 'Valeur au départ'), erreur('0', M_EXP_DISPARAIT, 'Limite 0'),
     erreur(PINF, M_PAS_INFINI, 'Limite +∞')],
    ['$\\mathrm{e}^{-{{eval:k/100;d}}t}$ tend vers $0$ quand $t$ tend vers $+\\infty$.',
     '$' + LIM_T + 'P(t)={{n}}-{{d}}\\times0=' + col('{{n}}') + '$ : la population se rapproche de ${{n}}$'
     ' oiseaux.'],
    ['La population se rapproche de ${{n}}$ oiseaux sans les dépasser.',
     'La population finit par disparaître.',
     'La population augmente sans limite.',
     'La population reste égale à sa valeur de départ.'],
    'Que devient $\\mathrm{e}^{-{{eval:k/100;d}}t}$ quand $t$ devient très grand ?')

MODELES.append(modele(
    '07-limites-en-contexte', 'Fonctions > Limites de fonctions', 'TCOMP-378',
    'Limites en contexte : le comportement à long terme',
    'Limite en +∞ d\'un modèle (case) et son interprétation (choix) : refroidissement, coût moyen, concentration d\'un médicament, population',
    3, [V378_CAFE, V378_COUT, V378_CONCENTRATION, V378_POPULATION],
    [spec('Café : 20', 0, {'a': 20, 'd': 60, 'k': 10}, ['20', '0'], 'correct'),
     spec('Erreur : valeur au départ', 0, {'a': 20, 'd': 60, 'k': 10}, ['80', '0'], 'incorrect', M_DEPART),
     spec('Erreur : 0', 0, {'a': 20, 'd': 60, 'k': 10}, ['0', '0'], 'incorrect', M_EXP_DISPARAIT),
     spec('Erreur : interprétation', 0, {'a': 20, 'd': 60, 'k': 10}, ['20', '1'], 'incorrect'),
     spec('Coût moyen : 4', 1, {'a': 4, 'b': 500}, ['4', '0'], 'correct'),
     spec('Erreur : frais fixes', 1, {'a': 4, 'b': 500}, ['500', '0'], 'incorrect',
          '$500$ euros sont les frais fixes, partagés entre tous les objets : leur part tend vers $0$.'),
     spec('Concentration : 8', 2, {'c': 8, 'k': 3}, ['8', '0'], 'correct'),
     spec('Erreur : 1', 2, {'c': 8, 'k': 3}, ['1', '0'], 'incorrect',
          'La parenthèse tend vers $1$ : multiplie par $8$.'),
     spec('Population : 1000', 3, {'n': 1000, 'd': 600, 'k': 5}, ['1000', '0'], 'correct'),
     spec('Erreur : valeur au départ', 3, {'n': 1000, 'd': 600, 'k': 5}, ['400', '0'], 'incorrect', M_DEPART)],
    delay=90))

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
