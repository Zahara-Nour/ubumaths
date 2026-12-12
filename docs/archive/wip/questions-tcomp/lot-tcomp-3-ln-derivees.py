"""Écrit les 7 modèles du lot 3 « ln et dérivées » des maths complémentaires de Terminale dans
scripts/questions/tcomp-3-ln-derivees/.

Phase 0 validée par David le 2026-12-11 (« je valide », § 11 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                  | Niveau |
| D1 | TCOMP-228 | Fonctions > Dérivation > fonctions composées          | 2      |
| D2 | TCOMP-342 | Fonctions > Dérivation > fonctions composées          | 2      |
| D3 | TCOMP-343 | Fonctions > Dérivation > fonctions composées          | 2      |
| D4 | TCOMP-347 | Fonctions > Dérivation > fonctions composées          | 5      |
| D5 | TCOMP-242 | Fonctions > Dérivation > fonctions composées          | 4      |
| D6 | TCOMP-240 | Fonctions > Logarithmes > propriétés algébriques      | 3      |
| D7 | TCOMP-346 | Fonctions > Logarithmes > propriétés algébriques      | 3      |

Décisions : L9 ce lot, puis le lot 4 (réciproque, allure, f(x) ⩽ k, balayage) ; L10 (eᵘ)′ démontrée
par le taux d'accroissement, « k ≠ 0 » admis ; L11 une variation de lecture (sens de variation,
ensemble de définition) dans D1 et D2 ; L12 u² seulement, jamais uⁿ (n ⩾ 3).
Bornes `lycee/tcomp.json` : compositions f(ax + b), eᵘ, ln u, u² seulement ; ln u avec u > 0, pas de
ln |u|. Voisins à ne pas répéter : 50feeefd (les trois formules mêlées, TSPE-413), 2d8d1efd (ln′ = 1/x,
TCOMP-241, gabarit des démonstrations).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-3-ln-derivees.py scripts/questions/tcomp-3-ln-derivees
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


def modele(nom, noeud, point, title, description, level, variations, specs, delay=60, forme_libre=False):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': {'blankDefaults': {'acceptDecimal': True}, 'cleanCoefficients': True},
         'variations': variations}
    if forme_libre:
        # dérivée juste sous toute forme : factorisée, développée, simplifiée (phase 0, D1-D3)
        m['options'] = {'constraints': {'form': 'off'}}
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


def ranger(*etapes):
    return bloc('ranger', 'signe: aucun', *['- ' + e for e in etapes])


MODELES = []
COMPOSEES = 'Fonctions > Dérivation > fonctions composées'
PROPRIETES_LN = 'Fonctions > Logarithmes > propriétés algébriques'
X = var('x', 'x|x')  # x reste une lettre : les {{eval:…}} écrivent des polynômes en x
DEFINIE_R = 'Soit $f$ la fonction définie sur $\\mathbb{R}$ par '
DEFINIE_POS = 'Soit $f$ la fonction définie sur $\\left]0\\,;+\\infty\\right[$ par '
QUESTION_DERIVEE = '\n\nDétermine sa fonction dérivée.\n\n$f\'(x)=?$'

# --- D1, TCOMP-228 : dériver e^u ----------------------------------------------------------------

M_EU_SEUL = 'Tu as oublié de multiplier par $u\'$ : $(e^{u})\'=u\'e^{u}$.'
M_EU_EXPOSANT = 'La dérivée ne se calcule pas dans l\'exposant : $(e^{u})\'=u\'e^{u}$, l\'exposant reste $u$.'
M_EU_UPRIME = 'Tu n\'as gardé que $u\'$ : $(e^{u})\'=u\'e^{u}$, le facteur $e^{u}$ reste.'
FORMULE_EU = '$f=e^{u}$ avec $u(x)='


def derivee_eu(f_u, u, uprime, reponse, variables, hint, statement_debut=DEFINIE_R, conditions=None,
               etape_u=None):
    """f = e^u : une case, les trois erreurs de la formule."""
    return variation(
        statement_debut + '$f(x)=e^{' + f_u + '}$.' + QUESTION_DERIVEE,
        variables,
        [case(reponse,
              erreur('e^{' + f_u + '}', M_EU_SEUL, '(eᵘ)′ = eᵘ'),
              erreur('e^{' + uprime + '}', M_EU_EXPOSANT, 'Exposant dérivé'),
              erreur(uprime, M_EU_UPRIME, 'eᵘ oublié'))],
        [FORMULE_EU + u + '$, donc $f\'=u\'e^{u}$.',
         etape_u or ('$u\'(x)=' + uprime + '$, d\'où $f\'(x)=' + col(reponse) + '$.')],
        hint, conditions)


V228_AFFINE = derivee_eu(
    '{{eval:a*x+b}}', '{{eval:a*x+b}}', '{{a}}', '{{a}}e^{{{eval:a*x+b}}}',
    [X, var('a', '2..6;±'), var('b', '1..9;±')],
    'Pose $u(x)$ égal à l\'exposant : que vaut $u\'(x)$ ?')
V228_CARRE = derivee_eu(
    '{{eval:a*x^2+b}}', '{{eval:a*x^2+b}}', '{{eval:2*a*x}}', '{{eval:2*a*x}}e^{{{eval:a*x^2+b}}}',
    [X, var('a', '1..5;±'), var('b', '1..9;±')],
    'Pose $u(x)={{eval:a*x^2+b}}$ et calcule $u\'(x)$.')
V228_TRINOME = derivee_eu(
    '{{eval:a*x^2+b*x+c}}', '{{eval:a*x^2+b*x+c}}', '{{eval:2*a*x+b}}',
    '\\left({{eval:2*a*x+b}}\\right)e^{{{eval:a*x^2+b*x+c}}}',
    [X, var('a', '1..3;±'), var('b', '1..5;±'), var('c', '-5..5')],
    'Pose $u(x)$ égal à l\'exposant, calcule $u\'(x)$, puis applique la formule de la dérivée de $e^{u}$.')
V228_INVERSE = derivee_eu(
    '\\frac{ {{a}} }{x}', '\\dfrac{ {{a}} }{x}', '-\\dfrac{ {{a}} }{x^{2}}',
    '-\\dfrac{ {{a}} }{x^{2}}e^{\\frac{ {{a}} }{x}}',
    [var('a', '2..9')],
    'La dérivée de $x\\mapsto\\dfrac{1}{x}$ est $x\\mapsto-\\dfrac{1}{x^{2}}$.',
    statement_debut=DEFINIE_POS,
    etape_u='$u\'(x)=-\\dfrac{ {{a}} }{x^{2}}$ (dérivée de $\\dfrac{1}{x}$ multipliée par ${{a}}$), d\'où'
            ' $f\'(x)=' + col('-\\dfrac{ {{a}} }{x^{2}}e^{\\frac{ {{a}} }{x}}') + '$.')

# Variation de lecture (L11) : f(x) = e^(x² − 2ax), f′ du signe de 2x − 2a.
INTER_AVANT = '\\left]-\\infty\\,;{{a}}\\right]'
INTER_APRES = '\\left[{{a}}\\,;+\\infty\\right['
V228_VARIATIONS = variation(
    DEFINIE_R + '$f(x)=e^{{{eval:x^2-2*a*x}}}$.\n\nDétermine sa fonction dérivée, puis le sens de variation'
    ' de $f$.\n\n$f\'(x)=?$\n\n'
    + choix('$f$ est décroissante sur $' + INTER_AVANT + '$ et croissante sur $' + INTER_APRES + '$.',
            '$f$ est croissante sur $' + INTER_AVANT + '$ et décroissante sur $' + INTER_APRES + '$.',
            '$f$ est croissante sur $\\mathbb{R}$.',
            '$f$ est décroissante sur $\\mathbb{R}$.'),
    [X, var('a', '1..5;±')],
    [case('\\left({{eval:2*x-2*a}}\\right)e^{{{eval:x^2-2*a*x}}}',
          erreur('e^{{{eval:x^2-2*a*x}}}', M_EU_SEUL, '(eᵘ)′ = eᵘ'),
          erreur('e^{{{eval:2*x-2*a}}}', M_EU_EXPOSANT, 'Exposant dérivé'),
          erreur('{{eval:2*x-2*a}}', M_EU_UPRIME, 'eᵘ oublié')),
     case('0')],
    [FORMULE_EU + '{{eval:x^2-2*a*x}}$ : $f\'(x)=' + col('\\left({{eval:2*x-2*a}}\\right)e^{{{eval:x^2-2*a*x}}}')
     + '$.',
     'Une exponentielle est toujours strictement positive : $f\'(x)$ a le signe de ${{eval:2*x-2*a}}$, négatif'
     ' pour $x<{{a}}$ et positif pour $x>{{a}}$.',
     '$f$ est $' + col('\\text{décroissante sur }' + INTER_AVANT + '\\text{ et croissante sur }' + INTER_APRES)
     + '$.'],
    'Une fois $f\'(x)$ trouvée, quel est le signe de $e^{u(x)}$ ? Le signe de $f\'(x)$ ne dépend que de l\'autre'
    ' facteur.')

MODELES.append(modele(
    '01-deriver-exp-u', COMPOSEES, 'TCOMP-228',
    'Dériver x ↦ e^(u(x))',
    'Dérivée de e^(ax+b), e^(ax²+b), e^(ax²+bx+c), e^(a/x) (case) ; dérivée de e^(x²−2ax) et sens de variation (case et choix)',
    2, [V228_AFFINE, V228_CARRE, V228_TRINOME, V228_INVERSE, V228_VARIATIONS],
    [spec('e^(3x−2)', 0, {'a': 3, 'b': -2}, '3e^{3x-2}', 'correct'),
     spec('Erreur : eᵘ seul', 0, {'a': 3, 'b': -2}, 'e^{3x-2}', 'incorrect', M_EU_SEUL),
     spec('Erreur : exposant dérivé', 0, {'a': 3, 'b': -2}, 'e^{3}', 'incorrect'),
     spec('e^(−2x²+5)', 1, {'a': -2, 'b': 5}, '-4xe^{-2x^2+5}', 'correct'),
     spec('Erreur : u′ seul', 1, {'a': -2, 'b': 5}, '-4x', 'incorrect'),
     spec('e^(x²−3x+1)', 2, {'a': 1, 'b': -3, 'c': 1}, '(2x-3)e^{x^2-3x+1}', 'correct'),
     spec('e^(x²−3x+1), développée', 2, {'a': 1, 'b': -3, 'c': 1},
          '2xe^{x^2-3x+1}-3e^{x^2-3x+1}', 'correct'),
     spec('e^(4/x)', 3, {'a': 4}, '-\\frac{4}{x^2}e^{\\frac{4}{x}}', 'correct'),
     spec('Erreur : signe de u′', 3, {'a': 4}, '\\frac{4}{x^2}e^{\\frac{4}{x}}', 'incorrect'),
     spec('Erreur : eᵘ seul', 3, {'a': 4}, 'e^{\\frac{4}{x}}', 'incorrect'),
     spec('e^(x²−4x) : dérivée et variations', 4, {'a': 2}, ['(2x-4)e^{x^2-4x}', '0'], 'correct'),
     spec('Erreur : sens inversé', 4, {'a': 2}, ['(2x-4)e^{x^2-4x}', '1'], 'incorrect'),
     spec('Erreur : eᵘ seul', 4, {'a': 2}, ['e^{x^2-4x}', '0'], 'incorrect')],
    delay=60, forme_libre=True))

# --- D2, TCOMP-342 : dériver ln u ---------------------------------------------------------------

M_LN_1U = '$(\\ln u)\'=\\dfrac{u\'}{u}$ : il manque $u\'$ au numérateur.'
M_LN_1UP = '$(\\ln u)\'=\\dfrac{u\'}{u}$, pas $\\dfrac{1}{u\'}$.'
M_LN_RENVERSE = '$(\\ln u)\'=\\dfrac{u\'}{u}$ : $u\'$ au numérateur, $u$ au dénominateur.'
FORMULE_LN = 'donc $f\'=\\dfrac{u\'}{u}$.'


def derivee_ln(statement_debut, f_u, u, uprime, variables, hint, positif, conditions=None):
    """f = ln u : une case, les trois erreurs de la formule."""
    reponse = '\\dfrac{' + uprime + '}{' + u + '}'
    return variation(
        statement_debut + '$f(x)=\\ln\\left(' + f_u + '\\right)$.' + QUESTION_DERIVEE,
        variables,
        [case(reponse,
              erreur('\\dfrac{1}{' + u + '}', M_LN_1U, '1/u'),
              erreur('\\dfrac{1}{' + uprime + '}', M_LN_1UP, '1/u′'),
              erreur('\\dfrac{' + u + '}{' + uprime + '}', M_LN_RENVERSE, 'u/u′'))],
        [positif + ' : $f=\\ln u$ avec $u(x)=' + u + '$, ' + FORMULE_LN,
         '$u\'(x)=' + uprime + '$, d\'où $f\'(x)=' + col(reponse) + '$.'],
        hint, conditions)


V342_AFFINE = derivee_ln(
    'Soit $f$ la fonction définie sur $\\left]{{eval:-b/a}}\\,;+\\infty\\right[$ par ', '{{eval:a*x+b}}',
    '{{eval:a*x+b}}', '{{a}}', [X, var('a', '2..6'), var('b', '1..9;±')],
    'Pose $u(x)={{eval:a*x+b}}$ : que vaut $u\'(x)$ ?',
    'Sur l\'intervalle, ${{eval:a*x+b}}>0$')
V342_CARRE = derivee_ln(
    DEFINIE_R, '{{eval:x^2+c}}', '{{eval:x^2+c}}', '2x', [X, var('c', '1..9')],
    'Quelle est la dérivée de $\\ln u$ ? Commence par $u\'(x)$.',
    '${{eval:x^2+c}}>0$ pour tout réel $x$')
V342_TRINOME = derivee_ln(
    DEFINIE_R, '{{eval:x^2+b*x+c}}', '{{eval:x^2+b*x+c}}', '{{eval:2*x+b}}',
    [X, var('b', '1..6;±'), var('c', '1..20')],
    'Reconnais la forme $\\ln u$ : quelle est la dérivée de $\\ln u$ ?',
    '${{eval:x^2+b*x+c}}>0$ pour tout réel $x$ (son discriminant ${{eval:b^2-4*c}}$ est négatif)',
    conditions=['b^2-4*c < 0'])
V342_EXP = derivee_ln(
    DEFINIE_R, 'e^{x}+{{a}}', 'e^{x}+{{a}}', 'e^{x}', [var('a', '1..9')],
    'Pose $u(x)=e^{x}+{{a}}$ : que vaut $u\'(x)$ ?',
    '$e^{x}+{{a}}>0$ pour tout réel $x$')

# Variation de lecture (L11) : ensemble de définition de ln(ax + b).
BORNE_DEF = '{{eval:-b/a}}'
DROITE = '\\left]' + BORNE_DEF + '\\,;+\\infty\\right['
GAUCHE = '\\left]-\\infty\\,;' + BORNE_DEF + '\\right['
V342_DEFINITION = variation(
    'On considère la fonction $f:x\\mapsto\\ln\\left({{eval:a*x+b}}\\right)$.\n\nSur quel intervalle'
    ' $f$ est-elle définie ?\n\n'
    + choix('$' + si('a>0', DROITE, GAUCHE) + '$', '$' + si('a>0', GAUCHE, DROITE) + '$',
            '$\\left]0\\,;+\\infty\\right[$', '$\\mathbb{R}$'),
    [X, var('a', '2..5;±'), var('b', '1..9;±')],
    [case('0')],
    ['$\\ln u$ n\'existe que si $u>0$ : il faut ${{eval:a*x+b}}>0$.',
     'On isole $x$ : ' + si('a>0', '$x>' + BORNE_DEF + '$ (on divise par ${{a}}>0$, le sens ne change pas)',
                           '$x<' + BORNE_DEF + '$ (on divise par ${{a}}<0$, le sens change)')
     + '.',
     '$f$ est définie sur $' + col(si('a>0', DROITE, GAUCHE)) + '$.'],
    'Le logarithme n\'existe que pour un nombre strictement positif : résous ${{eval:a*x+b}}>0$.')

MODELES.append(modele(
    '02-deriver-ln-u', COMPOSEES, 'TCOMP-342',
    'Dériver x ↦ ln(u(x))',
    'Dérivée de ln(ax+b), ln(x²+c), ln(x²+bx+c), ln(eˣ+a) (case) ; ensemble de définition de ln(ax+b) (choix)',
    2, [V342_AFFINE, V342_CARRE, V342_TRINOME, V342_EXP, V342_DEFINITION],
    [spec('ln(3x+6)', 0, {'a': 3, 'b': 6}, '\\frac{3}{3x+6}', 'correct'),
     spec('ln(3x+6), simplifiée', 0, {'a': 3, 'b': 6}, '\\frac{1}{x+2}', 'correct'),
     spec('Erreur : 1/u', 0, {'a': 3, 'b': 6}, '\\frac{1}{3x+6}', 'incorrect', M_LN_1U),
     spec('ln(x²+4)', 1, {'c': 4}, '\\frac{2x}{x^2+4}', 'correct'),
     spec('Erreur : 1/u′', 1, {'c': 4}, '\\frac{1}{2x}', 'incorrect', M_LN_1UP),
     spec('ln(x²−2x+5)', 2, {'b': -2, 'c': 5}, '\\frac{2x-2}{x^2-2x+5}', 'correct'),
     spec('Erreur : u/u′', 2, {'b': -2, 'c': 5}, '\\frac{x^2-2x+5}{2x-2}', 'incorrect',
          M_LN_RENVERSE),
     spec('ln(eˣ+3)', 3, {'a': 3}, '\\frac{e^{x}}{e^{x}+3}', 'correct'),
     spec('Erreur : 1/u', 3, {'a': 3}, '\\frac{1}{e^{x}+3}', 'incorrect', M_LN_1U),
     spec('Définition, a > 0', 4, {'a': 2, 'b': -6}, '0', 'correct'),
     spec('Définition, a < 0', 4, {'a': -2, 'b': 6}, '0', 'correct'),
     spec('Erreur : mauvais côté', 4, {'a': -2, 'b': 6}, '1', 'incorrect')],
    delay=60, forme_libre=True))

# --- D3, TCOMP-343 : dériver u² -----------------------------------------------------------------

M_U2_2U = 'Tu as oublié $u\'$ : $(u^{2})\'=2u\'u$.'
M_U2_SANS2 = 'Il manque le facteur $2$ : $(u^{2})\'=2u\'u$.'
M_U2_2UP = 'Tu as dérivé $u$ seulement : $(u^{2})\'=2u\'u$, le facteur $u$ reste.'


def derivee_u2(statement_debut, u, uprime, reponse, sans2, deux_uprime, variables, hint, steps_fin):
    return variation(
        statement_debut + '$f(x)=\\left(' + u + '\\right)^{2}$.' + QUESTION_DERIVEE,
        variables,
        [case(reponse,
              erreur('2\\left(' + u + '\\right)', M_U2_2U, '2u (u′ oublié)'),
              erreur(sans2, M_U2_SANS2, 'Facteur 2 oublié'),
              erreur(deux_uprime, M_U2_2UP, '2u′ (u oublié)'))],
        ['$f=u^{2}$ avec $u(x)=' + u + '$, donc $f\'=2u\'u$.',
         '$u\'(x)=' + uprime + '$, d\'où ' + steps_fin],
        hint)


V343_AFFINE = derivee_u2(
    DEFINIE_R, '{{eval:a*x+b}}', '{{a}}', '{{eval:2*a}}\\left({{eval:a*x+b}}\\right)',
    '{{a}}\\left({{eval:a*x+b}}\\right)', '{{eval:2*a}}',
    [X, var('a', '2..6;±'), var('b', '1..9;±')],
    'Pose $u(x)={{eval:a*x+b}}$ et applique la formule de la dérivée de $u^{2}$.',
    '$f\'(x)=2\\times{{a;()}}\\times\\left({{eval:a*x+b}}\\right)=' + col('{{eval:2*a}}\\left({{eval:a*x+b}}\\right)')
    + '$.')
V343_CARRE = derivee_u2(
    DEFINIE_R, '{{eval:x^2+b}}', '2x', '4x\\left({{eval:x^2+b}}\\right)', '2x\\left({{eval:x^2+b}}\\right)', '4x',
    [X, var('b', '1..9;±')],
    'Pose $u(x)={{eval:x^2+b}}$ : que vaut $u\'(x)$ ?',
    '$f\'(x)=2\\times2x\\times\\left({{eval:x^2+b}}\\right)=' + col('4x\\left({{eval:x^2+b}}\\right)') + '$.')
V343_EXP = derivee_u2(
    DEFINIE_R, 'e^{x}{{a;+}}', 'e^{x}', '2e^{x}\\left(e^{x}{{a;+}}\\right)', 'e^{x}\\left(e^{x}{{a;+}}\\right)',
    '2e^{x}', [var('a', '1..9;±')],
    'Pose $u(x)=e^{x}{{a;+}}$ : que vaut $u\'(x)$ ?',
    '$f\'(x)=2\\times e^{x}\\times\\left(e^{x}{{a;+}}\\right)=' + col('2e^{x}\\left(e^{x}{{a;+}}\\right)') + '$.'
    + '\n\nAutre chemin : on développe $f(x)=e^{2x}{{eval:2*a;+}}e^{x}+{{eval:a^2}}$ (car $\\left(e^{x}\\right)^{2}=e^{2x}$),'
    ' puis $f\'(x)=2e^{2x}{{eval:2*a;+}}e^{x}$ : c\'est la même fonction.')
V343_LN = derivee_u2(
    DEFINIE_POS, '\\ln x{{a;+}}', '\\dfrac{1}{x}', '\\dfrac{2\\left(\\ln x{{a;+}}\\right)}{x}',
    '\\dfrac{\\ln x{{a;+}}}{x}', '\\dfrac{2}{x}', [var('a', '1..9;±')],
    'Pose $u(x)=\\ln x{{a;+}}$ : que vaut $u\'(x)$ ?',
    '$f\'(x)=2\\times\\dfrac{1}{x}\\times\\left(\\ln x{{a;+}}\\right)=' + col('\\dfrac{2\\left(\\ln x{{a;+}}\\right)}{x}')
    + '$.')

MODELES.append(modele(
    '03-deriver-u-carre', COMPOSEES, 'TCOMP-343',
    'Dériver x ↦ u(x)²',
    'Dérivée de (ax+b)², (x²+b)², (eˣ+a)², (ln x+a)² (case), réponse développée ou factorisée',
    2, [V343_AFFINE, V343_CARRE, V343_EXP, V343_LN],
    [spec('(3x−2)²', 0, {'a': 3, 'b': -2}, '6(3x-2)', 'correct'),
     spec('(3x−2)², développée', 0, {'a': 3, 'b': -2}, '18x-12', 'correct'),
     spec('Erreur : 2u', 0, {'a': 3, 'b': -2}, '2(3x-2)', 'incorrect', M_U2_2U),
     spec('Erreur : 2u′', 0, {'a': 3, 'b': -2}, '6', 'incorrect', M_U2_2UP),
     spec('(x²−5)²', 1, {'b': -5}, '4x(x^2-5)', 'correct'),
     spec('Erreur : facteur 2', 1, {'b': -5}, '2x(x^2-5)', 'incorrect', M_U2_SANS2),
     spec('(eˣ+3)²', 2, {'a': 3}, '2e^{x}(e^{x}+3)', 'correct'),
     spec('(eˣ+3)², développée', 2, {'a': 3}, '2e^{2x}+6e^{x}', 'correct'),
     spec('Erreur : 2u', 2, {'a': 3}, '2(e^{x}+3)', 'incorrect', M_U2_2U),
     spec('(ln x − 2)²', 3, {'a': -2}, '\\frac{2(\\ln x-2)}{x}', 'correct'),
     spec('Erreur : 2u′', 3, {'a': -2}, '\\frac{2}{x}', 'incorrect', M_U2_2UP)],
    delay=60, forme_libre=True))

# --- D4, TCOMP-347 : démontrer (e^u)′ = u′e^u ---------------------------------------------------

INTRO_347 = ('Soit $u$ une fonction dérivable sur un intervalle $I$ et $f$ la fonction définie sur $I$ par'
             ' $f(x)=e^{u(x)}$. On démontre que $f\'(x)=u\'(x)\\,e^{u(x)}$.\n\nOn fixe $x$ dans $I$ ; pour $h\\neq0$,'
             ' on pose $k=u(x+h)-u(x)$, et on admet que $k\\neq0$ quand $h$ est assez petit.\n\n')
TAUX_347 = 'e^{u(x)}\\times\\dfrac{e^{k}-1}{k}\\times\\dfrac{u(x+h)-u(x)}{h}'

V347_TAUX = variation(
    INTRO_347 + 'Le taux d\'accroissement $\\dfrac{f(x+h)-f(x)}{h}$ s\'écrit :\n\n'
    + choix('$' + TAUX_347 + '$',
            '$e^{u(x+h)}\\times\\dfrac{e^{k}-1}{k}\\times\\dfrac{u(x+h)-u(x)}{h}$',
            '$e^{u(x)}\\times\\dfrac{e^{k}-1}{h}\\times\\dfrac{u(x+h)-u(x)}{k}$',
            '$\\dfrac{e^{k}-1}{k}\\times\\dfrac{u(x+h)-u(x)}{h}$'),
    [], [case('0')],
    ['$f(x+h)-f(x)=e^{u(x)+k}-e^{u(x)}=e^{u(x)}\\left(e^{k}-1\\right)$, car $e^{a+b}=e^{a}e^{b}$.',
     'On divise par $h$, en multipliant et divisant par $k\\neq0$ : $\\dfrac{f(x+h)-f(x)}{h}=' + col(TAUX_347)
     + '$.'],
    'Écris $u(x+h)=u(x)+k$, puis $e^{u(x)+k}=e^{u(x)}\\times e^{k}$.')
M_EXP0_0 = ('$\\dfrac{e^{k}-1}{k}$ est le taux d\'accroissement de $\\exp$ en $0$ : sa limite est le nombre'
            ' dérivé $\\exp\'(0)$, pas $0$.')
M_EXP0_E = '$\\exp\'(0)=\\mathrm{e}^{0}$, et $\\mathrm{e}^{0}=1$.'
M_EXP0_INF = 'Le numérateur $e^{k} - 1$ tend aussi vers $0$ : le quotient a une limite finie, $\\exp\'(0)$.'
V347_LIMITE = variation(
    INTRO_347 + 'Quand $h$ tend vers $0$, $k$ tend vers $0$ ($u$ est dérivable, donc continue). La fonction'
    ' $\\exp$ est dérivable en $0$ et $\\exp\'=\\exp$.\n\nComplète.\n\n$\\displaystyle\\lim_{k\\to0}\\dfrac{e^{k}-1}{k}=?$',
    [], [case('1', erreur('0', M_EXP0_0, 'Limite 0'), erreur('e', M_EXP0_E, 'Limite e'),
              erreur('+\\infty', M_EXP0_INF, 'Limite +∞'))],
    ['$\\dfrac{e^{k}-1}{k}=\\dfrac{e^{0+k}-e^{0}}{k}$ est le taux d\'accroissement de $\\exp$ entre $0$ et $k$.',
     'Sa limite est $\\exp\'(0)=e^{0}=' + col('1') + '$.'],
    'Écris $1=e^{0}$ : de quelle fonction, et en quel point, reconnais-tu un taux d\'accroissement ?')
V347_FIN = variation(
    INTRO_347 + 'On a $\\dfrac{f(x+h)-f(x)}{h}=' + TAUX_347 + '$ et $\\displaystyle\\lim_{k\\to0}\\dfrac{e^{k}-1}{k}=1$.'
    '\n\nQuand $h$ tend vers $0$, $\\dfrac{u(x+h)-u(x)}{h}$ tend vers :\n\n'
    + choix('$u\'(x)$, donc $f\'(x)=u\'(x)\\,e^{u(x)}$.', '$u(x)$, donc $f\'(x)=u(x)\\,e^{u(x)}$.',
            '$0$, donc $f\'(x)=0$.', '$1$, donc $f\'(x)=e^{u(x)}$.'),
    [], [case('0')],
    ['$\\dfrac{u(x+h)-u(x)}{h}$ est le taux d\'accroissement de $u$ en $x$ : il tend vers $u\'(x)$, car $u$ est'
     ' dérivable.',
     'Le produit tend vers $e^{u(x)}\\times1\\times u\'(x)$ : $' + col('f\'(x)=u\'(x)\\,e^{u(x)}') + '$.'],
    'Reconnais un taux d\'accroissement : de quelle fonction, en quel point ?')
V347_RANGER = variation(
    INTRO_347 + 'Remets les étapes de la démonstration dans l\'ordre.\n\n'
    + ranger('On écrit $f(x+h)-f(x)=e^{u(x)+k}-e^{u(x)}=e^{u(x)}\\left(e^{k}-1\\right)$.',
             'On en déduit $\\dfrac{f(x+h)-f(x)}{h}=' + TAUX_347 + '$.',
             'Quand $h$ tend vers $0$, $k$ tend vers $0$, donc $\\dfrac{e^{k}-1}{k}$ tend vers $\\exp\'(0)=1$.',
             'Et $\\dfrac{u(x+h)-u(x)}{h}$ tend vers $u\'(x)$.',
             'Donc $f\'(x)=u\'(x)\\,e^{u(x)}$.'),
    [], [],
    ['On transforme d\'abord la différence $f(x+h)-f(x)$, puis on écrit le taux d\'accroissement comme un'
     ' produit.',
     'On passe ensuite à la limite, facteur par facteur.'],
    'Avant de passer à la limite, il faut écrire le taux d\'accroissement comme un produit.')

MODELES.append(modele(
    '04-demontrer-derivee-exp-u', COMPOSEES, 'TCOMP-347',
    'Démontrer la dérivée de x ↦ e^(u(x))',
    'Démonstration à trous par le taux d\'accroissement : écriture en produit (choix), limite de (eᵏ − 1)/k (case), conclusion (choix) ; étapes à ranger',
    5, [V347_TAUX, V347_LIMITE, V347_FIN, V347_RANGER],
    [spec('Choix : produit', 0, {}, '0', 'correct'),
     spec('Choix : e^(u(x+h))', 0, {}, '1', 'incorrect'),
     spec('Limite 1', 1, {}, '1', 'correct'),
     spec('Erreur : 0', 1, {}, '0', 'incorrect', M_EXP0_0),
     spec('Erreur : e', 1, {}, 'e', 'incorrect', M_EXP0_E),
     spec('Choix : u′(x)', 2, {}, '0', 'correct'),
     spec('Choix : u(x)', 2, {}, '1', 'incorrect'),
     spec('Étapes dans l\'ordre', 3, {}, ['4', '0', '1', '2', '3'], 'correct'),
     spec('Erreur : limite avant le produit', 3, {}, ['4', '0', '2', '1', '3'], 'incorrect')],
    delay=90))

# --- D5, TCOMP-242 : démontrer (ln u)′ = u′/u ---------------------------------------------------

INTRO_242 = ('Soit $u$ une fonction dérivable et strictement positive sur un intervalle $I$, et $f$ la fonction'
             ' définie sur $I$ par $f(x)=\\ln u(x)$. On admet que $f$ est dérivable sur $I$. On démontre que'
             ' $f\'(x)=\\dfrac{u\'(x)}{u(x)}$.\n\n')

V242_DEPART = variation(
    INTRO_242 + 'On part d\'une égalité vraie pour tout $x$ de $I$ :\n\n'
    + choix('$e^{f(x)}=u(x)$', '$e^{f(x)}=f(x)$', '$e^{f(x)}=e^{u(x)}$', '$e^{f(x)}=1$'),
    [], [case('0')],
    ['$\\ln u(x)$ est le réel dont l\'exponentielle vaut $u(x)$ (qui est strictement positif).',
     'Donc, pour tout $x$ de $I$, $' + col('e^{f(x)}=u(x)') + '$.'],
    'Pour $a>0$, que vaut $e^{\\ln a}$ ?')
V242_DERIVEE = variation(
    INTRO_242 + 'Pour tout $x$ de $I$, $e^{f(x)}=u(x)$. On dérive les deux membres. Quelle est la dérivée de'
    ' $x\\mapsto e^{f(x)}$ ?\n\n'
    + choix('$x\\mapsto f\'(x)\\,e^{f(x)}$', '$x\\mapsto e^{f(x)}$', '$x\\mapsto e^{f\'(x)}$',
            '$x\\mapsto f\'(x)\\,f(x)$'),
    [], [case('0')],
    ['La dérivée de $x\\mapsto e^{v(x)}$ est $x\\mapsto v\'(x)\\,e^{v(x)}$.',
     'Avec $v=f$, la dérivée de $x\\mapsto e^{f(x)}$ est $x\\mapsto' + col('f\'(x)\\,e^{f(x)}') + '$.'],
    'Applique la formule de la dérivée de $e^{u}$, avec $f$ à la place de $u$.')
V242_FIN = variation(
    INTRO_242 + 'En dérivant $e^{f(x)}=u(x)$, on obtient $f\'(x)\\,e^{f(x)}=u\'(x)$, c\'est-à-dire'
    ' $f\'(x)\\times u(x)=u\'(x)$.\n\nDonc :\n\n'
    + choix('$f\'(x)=\\dfrac{u\'(x)}{u(x)}$', '$f\'(x)=\\dfrac{u(x)}{u\'(x)}$', '$f\'(x)=u\'(x)\\times u(x)$',
            '$f\'(x)=\\dfrac{1}{u(x)}$'),
    [], [case('0')],
    ['$e^{f(x)}=u(x)$, donc l\'égalité s\'écrit $f\'(x)\\times u(x)=u\'(x)$.',
     'Comme $u(x)>0$, on divise par $u(x)$ : $' + col('f\'(x)=\\dfrac{u\'(x)}{u(x)}') + '$.'],
    'Isole $f\'(x)$ : par quoi faut-il diviser ?')
V242_RANGER = variation(
    INTRO_242 + 'Remets les étapes de la démonstration dans l\'ordre.\n\n'
    + ranger('Pour tout $x$ de $I$, $e^{f(x)}=u(x)$.',
             'On dérive les deux membres : $f\'(x)\\,e^{f(x)}=u\'(x)$.',
             'Comme $e^{f(x)}=u(x)$, cela s\'écrit $f\'(x)\\times u(x)=u\'(x)$.',
             'On divise par $u(x)>0$ : $f\'(x)=\\dfrac{u\'(x)}{u(x)}$.'),
    [], [],
    ['On dérive l\'égalité $e^{f(x)}=u(x)$, la dérivabilité de $f$ étant admise.',
     'Conclusion : $' + col('f\'(x)=\\dfrac{u\'(x)}{u(x)}') + '$ pour tout $x$ de $I$.'],
    'La démonstration part de $e^{\\ln u(x)}=u(x)$.')

MODELES.append(modele(
    '05-demontrer-derivee-ln-u', COMPOSEES, 'TCOMP-242',
    'Démontrer la dérivée de x ↦ ln(u(x))',
    'Démonstration à trous : égalité de départ e^(f(x)) = u(x), dérivée de e^f, conclusion (choix) ; étapes à ranger',
    4, [V242_DEPART, V242_DERIVEE, V242_FIN, V242_RANGER],
    [spec('Choix : u(x)', 0, {}, '0', 'correct'),
     spec('Choix : e^u', 0, {}, '2', 'incorrect'),
     spec('Choix : f′e^f', 1, {}, '0', 'correct'),
     spec('Choix : e^f seul', 1, {}, '1', 'incorrect'),
     spec('Choix : u′/u', 2, {}, '0', 'correct'),
     spec('Choix : u/u′', 2, {}, '1', 'incorrect'),
     spec('Étapes dans l\'ordre', 3, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 3, {}, ['3', '1', '0', '2'], 'incorrect')],
    delay=90))

# --- D6, TCOMP-240 : démontrer ln(ab) = ln a + ln b ---------------------------------------------

INTRO_240 = 'Soient $a$ et $b$ deux réels strictement positifs. On démontre que $\\ln(ab)=\\ln a+\\ln b$.\n\n'
M_AB_SOMME = '$e^{\\ln a}=a$ et $e^{\\ln b}=b$ : on multiplie, on n\'additionne pas.'
M_AB_LN = 'L\'exponentielle et le logarithme se compensent : $e^{\\ln a}=a$.'
M_AB_EXP = 'On calcule $e^{\\ln a}\\times e^{\\ln b}$ : chaque facteur se simplifie, $e^{\\ln a}=a$.'

V240_PRODUIT = variation(
    INTRO_240 + 'Complète.\n\n$e^{\\ln a+\\ln b}=e^{\\ln a}\\times e^{\\ln b}=?$',
    [], [case('ab', erreur('a+b', M_AB_SOMME, 'Somme a + b'),
              erreur('\\ln a\\times\\ln b', M_AB_LN, 'ln a × ln b'),
              erreur('e^{a+b}', M_AB_EXP, 'e^(a+b)'))],
    ['Pour $a>0$, $e^{\\ln a}=a$ ; de même $e^{\\ln b}=b$.',
     'Donc $e^{\\ln a+\\ln b}=' + col('ab') + '$.'],
    'Que vaut $e^{\\ln a}$ ?')
V240_PROPRIETE = variation(
    INTRO_240 + 'Pour écrire $e^{\\ln a+\\ln b}=e^{\\ln a}\\times e^{\\ln b}$, on utilise :\n\n'
    + choix('$e^{x+y}=e^{x}\\times e^{y}$ pour tous réels $x$ et $y$',
            '$e^{xy}=e^{x}\\times e^{y}$ pour tous réels $x$ et $y$',
            '$e^{x+y}=e^{x}+e^{y}$ pour tous réels $x$ et $y$',
            '$\\ln(x+y)=\\ln x+\\ln y$ pour tous réels $x>0$ et $y>0$'),
    [], [case('0')],
    ['La propriété de l\'exponentielle : l\'exponentielle d\'une somme est le produit des exponentielles.',
     'Avec $x=\\ln a$ et $y=\\ln b$ : $' + col('e^{x+y}=e^{x}\\times e^{y}') + '$.'],
    'L\'exposant est une somme ; le résultat est un produit.')
V240_CONCLURE = variation(
    INTRO_240 + 'On a $e^{\\ln a+\\ln b}=ab$, et aussi $e^{\\ln(ab)}=ab$. Pourquoi peut-on conclure que'
    ' $\\ln a+\\ln b=\\ln(ab)$ ?\n\n'
    + choix('Car la fonction exponentielle est strictement croissante : deux réels qui ont la même'
            ' exponentielle sont égaux.',
            'Car $ab>0$.',
            'Car la fonction exponentielle est sa propre dérivée.',
            'Car $e^{\\ln a}=a$ pour tout réel $a>0$.'),
    [], [case('0')],
    ['Les réels $\\ln a+\\ln b$ et $\\ln(ab)$ ont la même exponentielle, $ab$.',
     'La fonction exponentielle est strictement croissante : deux réels différents ont des exponentielles'
     ' différentes. Donc $' + col('\\ln a+\\ln b=\\ln(ab)') + '$.'],
    'Si $e^{X}=e^{Y}$, que peut-on dire de $X$ et $Y$ ?')
V240_RANGER = variation(
    INTRO_240 + 'Remets les étapes de la démonstration dans l\'ordre.\n\n'
    + ranger('On écrit $e^{\\ln a+\\ln b}=e^{\\ln a}\\times e^{\\ln b}$.',
             'Comme $e^{\\ln a}=a$ et $e^{\\ln b}=b$, on obtient $e^{\\ln a+\\ln b}=ab$.',
             'Or $e^{\\ln(ab)}=ab$ : les deux réels ont la même exponentielle.',
             'La fonction exponentielle étant strictement croissante, $\\ln a+\\ln b=\\ln(ab)$.'),
    [], [],
    ['On calcule l\'exponentielle de $\\ln a+\\ln b$, puis on la compare à celle de $\\ln(ab)$.',
     'Conclusion : $' + col('\\ln(ab)=\\ln a+\\ln b') + '$.'],
    'La démonstration commence par l\'exponentielle de $\\ln a+\\ln b$.')

MODELES.append(modele(
    '06-demontrer-ln-produit', PROPRIETES_LN, 'TCOMP-240',
    'Démontrer ln(ab) = ln a + ln b',
    'Démonstration à trous : e^(ln a + ln b) = ab (case), propriété de exp utilisée (choix), conclusion (choix) ; étapes à ranger',
    3, [V240_PRODUIT, V240_PROPRIETE, V240_CONCLURE, V240_RANGER],
    [spec('ab', 0, {}, 'ab', 'correct'),
     spec('ba', 0, {}, 'ba', 'correct'),
     spec('Erreur : a + b', 0, {}, 'a+b', 'incorrect', M_AB_SOMME),
     spec('Choix : e^(x+y)', 1, {}, '0', 'correct'),
     spec('Choix : e^(xy)', 1, {}, '1', 'incorrect'),
     spec('Choix : croissance', 2, {}, '0', 'correct'),
     spec('Choix : ab > 0', 2, {}, '1', 'incorrect'),
     spec('Étapes dans l\'ordre', 3, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 3, {}, ['3', '1', '0', '2'], 'incorrect')],
    delay=90))

# --- D7, TCOMP-346 : démontrer ln(1/a) = −ln a --------------------------------------------------

INTRO_346 = ('Soit $a$ un réel strictement positif. On démontre que $\\ln\\left(\\dfrac{1}{a}\\right)=-\\ln a$, en'
             ' utilisant $\\ln(xy)=\\ln x+\\ln y$ pour tous réels $x>0$ et $y>0$.\n\n')
M_INV_SOMME = 'La propriété transforme un produit en somme : $\\ln x+\\ln y=\\ln(xy)$, avec le produit $\\dfrac{1}{a}\\times a$.'
M_INV_0 = '$\\dfrac{1}{a}\\times a=1$, pas $0$ (et $\\ln 0$ n\'existe pas).'
M_INV_A = 'On multiplie $\\dfrac{1}{a}$ par $a$ : le résultat ne dépend plus de $a$.'
M_LN1_1 = '$\\mathrm{e}^{0}=1$, donc $\\ln 1=0$ (c\'est $\\ln e$ qui vaut $1$).'
M_LN1_E = '$\\ln e=1$ ; ici on cherche $\\ln 1$, le réel dont l\'exponentielle vaut $1$.'

V346_PRODUIT = variation(
    INTRO_346 + 'Complète.\n\n$\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln\\left(?\\right)$',
    [], [case('1', erreur('\\dfrac{1}{a}+a', M_INV_SOMME, 'Somme au lieu du produit'),
              erreur('0', M_INV_0, 'Produit 0'), erreur('a', M_INV_A, 'Produit a'))],
    ['Avec $x=\\dfrac{1}{a}$ et $y=a$ : $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln\\left(\\dfrac{1}{a}\\times a\\right)$.',
     'Or $\\dfrac{1}{a}\\times a=1$ : $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln\\left(' + col('1') + '\\right)$.'],
    'Une somme de logarithmes est le logarithme d\'un produit : lequel ?')
V346_LN1 = variation(
    INTRO_346 + 'On a $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln 1$. Complète.\n\n$\\ln 1=?$',
    [], [case('0', erreur('1', M_LN1_1, 'ln 1 = 1'), erreur('e', M_LN1_E, 'ln 1 = e'))],
    ['$\\ln 1$ est le réel dont l\'exponentielle vaut $1$.',
     'Comme $e^{0}=1$, $\\ln 1=' + col('0') + '$.'],
    'Quel réel a pour exponentielle $1$ ?')
V346_CONCLURE = variation(
    INTRO_346 + 'On a $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=0$. Donc :\n\n'
    + choix('$\\ln\\left(\\dfrac{1}{a}\\right)=-\\ln a$', '$\\ln\\left(\\dfrac{1}{a}\\right)=\\dfrac{1}{\\ln a}$',
            '$\\ln\\left(\\dfrac{1}{a}\\right)=\\ln a$', '$\\ln\\left(\\dfrac{1}{a}\\right)=\\ln(-a)$'),
    [], [case('0')],
    ['On retranche $\\ln a$ aux deux membres de $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=0$.',
     'Donc $' + col('\\ln\\left(\\dfrac{1}{a}\\right)=-\\ln a') + '$.'],
    'Isole $\\ln\\left(\\dfrac{1}{a}\\right)$ dans l\'égalité.')
V346_RANGER = variation(
    INTRO_346 + 'Remets les étapes de la démonstration dans l\'ordre.\n\n'
    + ranger('On écrit $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln\\left(\\dfrac{1}{a}\\times a\\right)$.',
             'Comme $\\dfrac{1}{a}\\times a=1$, on obtient $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=\\ln 1$.',
             'Or $\\ln 1=0$, donc $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a=0$.',
             'On en déduit $\\ln\\left(\\dfrac{1}{a}\\right)=-\\ln a$.'),
    [], [],
    ['On applique $\\ln(xy)=\\ln x+\\ln y$ avec $x=\\dfrac{1}{a}$ et $y=a$, puis on utilise $\\ln 1=0$.',
     'Conclusion : $' + col('\\ln\\left(\\dfrac{1}{a}\\right)=-\\ln a') + '$.'],
    'La démonstration commence par la somme $\\ln\\left(\\dfrac{1}{a}\\right)+\\ln a$.')

MODELES.append(modele(
    '07-demontrer-ln-inverse', PROPRIETES_LN, 'TCOMP-346',
    'Démontrer ln(1/a) = −ln a',
    'Démonstration à trous : ln(1/a) + ln a = ln 1 (case), ln 1 = 0 (case), conclusion (choix) ; étapes à ranger',
    3, [V346_PRODUIT, V346_LN1, V346_CONCLURE, V346_RANGER],
    [spec('ln 1', 0, {}, '1', 'correct'),
     spec('Erreur : somme', 0, {}, '\\frac{1}{a}+a', 'incorrect', M_INV_SOMME),
     spec('Erreur : 0', 0, {}, '0', 'incorrect', M_INV_0),
     spec('ln 1 = 0', 1, {}, '0', 'correct'),
     spec('Erreur : 1', 1, {}, '1', 'incorrect', M_LN1_1),
     spec('Choix : −ln a', 2, {}, '0', 'correct'),
     spec('Choix : 1/ln a', 2, {}, '1', 'incorrect'),
     spec('Étapes dans l\'ordre', 3, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 3, {}, ['3', '1', '0', '2'], 'incorrect')],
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
