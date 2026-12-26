"""Écrit les 5 modèles du lot 5 « intégration et notion de solution » des maths complémentaires de
Terminale dans scripts/questions/tcomp-5-integration/.

Phase 0 validée par David le 2026-12-12 (« oui », § 13 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                          | Niveau |
| I1 | TCOMP-245 | Équations différentielles > Généralités > notion de solution   | 2      |
| I2 | TCOMP-268 | Intégration > Valeur moyenne (notion)                          | 2      |
| I3 | TCOMP-269 | Intégration > Valeur moyenne (notion)                          | 2      |
| I4 | TCOMP-273 | Intégration > Calcul d'intégrales > par une primitive          | 2      |
| I5 | TCOMP-278 | Intégration > Intégrale et aire > aire algébrique              | 3      |

Décisions : L18 un modèle par point ; L19 I1 reste sur la notion (une fonction, une infinité de
solutions, une seule pour une condition initiale), ni « trouver C » (253) ni « vérifier » (250) ;
L20 I4 : la primitive est donnée par l'énoncé, même hors des formes du programme (xe^{−x}, x ln x − x) ;
L21 I2 : approche numérique = moyenne de valeurs prises à pas régulier ; L22 I5 : réponse exacte, une
variation en cm².
Voisins à ne pas répéter : efb12f4b (250), 76843d15 (277), b9d542d5 (275), 7a0b795c (355),
b52c53d8 (276), 6ed907d7 (266).

I1 : les trois courbes de solutions ont la même couleur et un nom tourné par `k` (le nom C_c de la courbe
C·e^{x/2} donnerait la réponse).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-5-integration.py scripts/questions/tcomp-5-integration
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


def modele(nom, noeud, point, title, description, level, variations, specs, delay=60):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': {'blankDefaults': {'acceptDecimal': True}},
         'variations': variations}
    if specs:
        m['testSpecs'] = specs
    return nom, m


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(answer, *erreurs, kind=None):
    b = {'expectedAnswer': answer}
    if erreurs:
        b['expectedErrors'] = list(erreurs)
    if kind:
        b['answerKind'] = kind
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


def courbe(*lignes):
    return bloc('courbe', *lignes)


MODELES = []
SOLUTION = 'Équations différentielles > Généralités > notion de solution'
MOYENNE = 'Intégration > Valeur moyenne'
PRIMITIVE = "Intégration > Calcul d'intégrales > par une primitive"
AIRE = 'Intégration > Intégrale et aire > aire algébrique'
INT = '\\int_{ {{a}} }^{ {{b}} }f(x)\\,\\mathrm{d}x'

# --- I1, TCOMP-245 : notion de solution d'une équation différentielle -------------------------------

V245_FONCTION = variation(
    'On considère l\'équation différentielle $y\'={{a}}y$, d\'inconnue $y$.\n\n'
    'Qu\'est-ce qu\'une solution de cette équation ?\n\n'
    + choix('Une fonction $f$ dérivable sur $\\mathbb{R}$ telle que $f\'(x)={{a}}f(x)$ pour tout réel $x$.',
            'Un nombre réel $y$ tel que $y={{a}}y$.',
            'Le nombre ${{a}}$.',
            'Un nombre réel $x$ tel que $f\'(x)={{a}}$.'),
    [var('a', '2..5')], [case('0')],
    ['Dans une équation différentielle, l\'inconnue $y$ est une **fonction** : l\'équation relie la fonction et'
     ' sa dérivée.',
     'Une solution est donc ' + '$' + col('\\text{une fonction }f\\text{ telle que }f\'(x)={{a}}f(x)') + '$'
     ' pour tout réel $x$, par exemple $x\\mapsto e^{ {{a}}x}$.'],
    'Dans $y\'={{a}}y$, que désigne $y\'$ ? Peut-on dériver un nombre ?')

V245_COMBIEN = variation(
    'On admet que les solutions de l\'équation différentielle $y\'={{a}}y$ sont les fonctions'
    ' $x\\mapsto Ce^{ {{a}}x}$, où $C$ est un réel quelconque.\n\n'
    'Combien l\'équation $y\'={{a}}y$ a-t-elle de solutions ?\n\n'
    + choix('Une infinité : une pour chaque valeur de $C$.',
            'Une seule : la fonction $x\\mapsto e^{ {{a}}x}$.',
            'Deux : $x\\mapsto e^{ {{a}}x}$ et $x\\mapsto -e^{ {{a}}x}$.',
            'Aucune, car $C$ n\'est pas connu.'),
    [var('a', '2..5')], [case('0')],
    ['Chaque réel $C$ donne une solution : $x\\mapsto e^{ {{a}}x}$ ($C=1$), $x\\mapsto 3e^{ {{a}}x}$ ($C=3$),'
     ' $x\\mapsto 0$ ($C=0$)…',
     'L\'équation a donc ' + '$' + col('\\text{une infinité de solutions}') + '$.'],
    'Combien de valeurs différentes le réel $C$ peut-il prendre ?')

V245_CONDITION = variation(
    'On admet que les solutions de l\'équation différentielle $y\'={{a}}y$ sont les fonctions'
    ' $x\\mapsto Ce^{ {{a}}x}$, où $C$ est un réel quelconque.\n\n'
    'Combien de solutions $f$ vérifient en plus la condition $f(0)={{k}}$ ?\n\n'
    + choix('Une seule.', 'Une infinité.', 'Aucune.', 'Deux.'),
    [var('a', '2..5'), var('k', '2..9')], [case('0')],
    ['Pour $f(x)=Ce^{ {{a}}x}$, on a $f(0)=Ce^{0}=C$.',
     'La condition $f(0)={{k}}$ impose $C={{k}}$ : il y a ' + '$' + col('\\text{une seule solution}') + '$,'
     ' la fonction $x\\mapsto {{k}}e^{ {{a}}x}$.'],
    'Que vaut $f(0)$ quand $f(x)=Ce^{ {{a}}x}$ ? Combien de valeurs de $C$ conviennent ?')

# k tourne les noms : la courbe x ↦ j·e^{x/2} s'appelle C_n avec n = ((j + k) mod 3) + 1
def nom_courbe(j):
    return '{{eval:' + str(j) + '+k-3*floor((' + str(j) + '+k)/3)+1}}'


BONNE = '{{eval:c+k-3*floor((c+k)/3)+1}}'
AUTRE1 = '{{eval:c+k+1-3*floor((c+k+1)/3)+1}}'
AUTRE2 = '{{eval:c+k+2-3*floor((c+k+2)/3)+1}}'

V245_COURBES = variation(
    'On admet que les solutions de l\'équation différentielle $y\'=0{,}5y$ sont les fonctions'
    ' $x\\mapsto Ce^{0{,}5x}$, $C$ réel. On a tracé trois d\'entre elles.\n\n'
    + courbe('x: -4 ; 2', 'y: -1 ; 8', 'grille: 1 ; 1',
             'f(x) = exp(0.5*x)   bleu   nom=C_' + nom_courbe(1),
             'g(x) = 2*exp(0.5*x)   bleu   nom=C_' + nom_courbe(2),
             'h(x) = 3*exp(0.5*x)   bleu   nom=C_' + nom_courbe(3),
             'taille: moyenne',
             'description: Trois courbes croissantes de la forme y = C e^(0,5x), nommées C_1, C_2, C_3, qui coupent'
             ' l\'axe des ordonnées en 1, 2 et 3.')
    + '\n\nQuelle courbe représente la solution $f$ qui vérifie $f(0)={{c}}$ ?\n\n'
    + choix('La courbe $C_{' + BONNE + '}$.', 'La courbe $C_{' + AUTRE1 + '}$.',
            'La courbe $C_{' + AUTRE2 + '}$.', 'Aucune de ces trois courbes.'),
    [var('k', '0..2'), var('c', '1..3')], [case('0')],
    ['$f(0)$ est l\'ordonnée du point de la courbe d\'abscisse $0$ : on lit où chaque courbe coupe l\'axe des'
     ' ordonnées.',
     'Une seule courbe passe par le point $(0\\,;{{c}})$ : c\'est $' + col('C_{' + BONNE + '}') + '$, celle de'
     ' $x\\mapsto {{c}}e^{0{,}5x}$. La condition $f(0)={{c}}$ choisit une solution parmi toutes.'],
    '$f(0)={{c}}$ veut dire que la courbe passe par le point $(0\\,;{{c}})$ : où est-il ?')

M_CST_NUL = ('$f\' = 0$ veut dire que $f$ ne change pas de valeur, pas que $f$ est nulle : $f$ garde la valeur'
             ' qu\'elle a en $1$.')
M_CST_PROP = ('$f$ n\'est pas proportionnelle à $x$ : sa dérivée est nulle, elle garde la même valeur partout.')
V245_CONSTANTE = variation(
    'On admet que les solutions de l\'équation différentielle $y\'=0$ sont les fonctions constantes sur'
    ' $\\mathbb{R}$.\n\nLa fonction $f$ est une solution de $y\'=0$ et $f(1)={{k}}$. Calcule $f(5)$.\n\n'
    '$f(5)=?$',
    [var('k', '2..9')],
    [case('{{k}}',
          erreur('0', M_CST_NUL, 'Constante nulle'),
          erreur('{{eval:5*k}}', M_CST_PROP, 'Proportionnalité'))],
    ['$f$ est une solution de $y\'=0$, donc $f$ est constante : elle prend la même valeur en tout réel.',
     'Comme $f(1)={{k}}$, $f(5)=' + col('{{k}}') + '$.'],
    'Une fonction constante prend-elle des valeurs différentes en $1$ et en $5$ ?')

MODELES.append(modele(
    '01-notion-de-solution', SOLUTION, 'TCOMP-245',
    'Cours : qu\'est-ce qu\'une solution d\'une équation différentielle ?',
    'Une solution est une fonction (choix), une infinité de solutions Ce^{ax} (choix), une seule avec f(0) = k (choix), courbe de la solution qui vérifie f(0) = c (choix), solutions de y\' = 0 (case)',
    2, [V245_FONCTION, V245_COMBIEN, V245_CONDITION, V245_COURBES, V245_CONSTANTE],
    [spec('Choix : une fonction', 0, {'a': 3}, '0', 'correct'),
     spec('Choix : un nombre', 0, {'a': 3}, '1', 'incorrect'),
     spec('Choix : une infinité', 1, {'a': 2}, '0', 'correct'),
     spec('Choix : une seule', 1, {'a': 2}, '1', 'incorrect'),
     spec('Choix : une seule avec f(0) = 4', 2, {'a': 2, 'k': 4}, '0', 'correct'),
     spec('Choix : une infinité', 2, {'a': 2, 'k': 4}, '1', 'incorrect'),
     spec('Choix : la bonne courbe', 3, {'k': 1, 'c': 2}, '0', 'correct'),
     spec('Choix : une autre courbe', 3, {'k': 1, 'c': 2}, '1', 'incorrect'),
     spec('f(5) = 7', 4, {'k': 7}, '7', 'correct'),
     spec('Erreur : nulle', 4, {'k': 7}, '0', 'incorrect', M_CST_NUL),
     spec('Erreur : 5k', 4, {'k': 7}, '35', 'incorrect', M_CST_PROP)]))

# --- I2, TCOMP-268 : valeur moyenne, définition, approche graphique et numérique -----------------

V268_FORMULE = variation(
    'Soit $f$ une fonction continue sur un intervalle $\\left[a\\,;b\\right]$, avec $a<b$.\n\n'
    'Quelle est la valeur moyenne $\\mu$ de $f$ sur $\\left[a\\,;b\\right]$ ?\n\n'
    + choix('$\\mu=\\dfrac{1}{b-a}\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x$',
            '$\\mu=\\dfrac{1}{a+b}\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x$',
            '$\\mu=\\dfrac{f(a)+f(b)}{2}$',
            '$\\mu=\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x$'),
    [], [case('0')],
    ['La valeur moyenne est l\'intégrale divisée par la **longueur** de l\'intervalle, $b-a$.',
     '$' + col('\\mu=\\dfrac{1}{b-a}\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x') + '$'],
    'Pense à la moyenne de notes : on additionne, puis on divise. Ici, par quoi divise-t-on l\'intégrale ?')

M_MOY_DIVISE = 'Tu as donné l\'intégrale, c\'est-à-dire l\'aire : la hauteur du rectangle s\'obtient en divisant cette aire par la largeur $b - a$.'
M_MOY_SOMME = 'On divise par la longueur de l\'intervalle, $b - a$, pas par $a + b$.'
M_MOY_B = 'La largeur du rectangle est $b - a$, pas $b$ : l\'intervalle ne commence pas en $0$.'
V268_RECTANGLE = variation(
    'La fonction $f$ est continue et positive sur $\\left[{{a}}\\,;{{eval:a+L}}\\right]$ ; l\'aire sous sa courbe'
    ' est coloriée ci-dessous (repère orthonormé).\n\n'
    + courbe('x: -1 ; {{eval:a+L+1}}', 'y: -1 ; {{eval:mu+L}}', 'grille: 1 ; 1',
             'f(x) = {{mu}}+({{s}})*0.5*(x-{{a}}-{{L}}/2) sur [{{a}} ; {{eval:a+L}}]   bleu   nom=C_f',
             'aire: f ; {{a}} ; {{eval:a+L}}',
             'taille: moyenne',
             'description: Segment de droite C_f au-dessus de l\'axe des abscisses, aire coloriée entre la courbe et'
             ' l\'axe des abscisses.')
    + '\n\nOn donne $\\displaystyle\\int_{ {{a}} }^{ {{eval:a+L}} }f(x)\\,\\mathrm{d}x={{eval:mu*L}}$. Le rectangle de'
    ' base $\\left[{{a}}\\,;{{eval:a+L}}\\right]$ qui a la même aire a pour hauteur la valeur moyenne $\\mu$ de $f$.'
    '\n\nCalcule $\\mu$.\n\n$\\mu=?$',
    [var('a', '1..3'), var('L', '2..4'), var('mu', '2..5'), var('s', '-1|1')],
    [case('{{mu}}',
          erreur('{{eval:mu*L}}', M_MOY_DIVISE, 'Intégrale au lieu de la moyenne'),
          erreur('{{eval:mu*L/(2*a+L)}}', M_MOY_SOMME, 'Divisé par a + b'),
          erreur('{{eval:mu*L/(a+L)}}', M_MOY_B, 'Divisé par b'))],
    ['Aire du rectangle = largeur × hauteur, et sa largeur est ${{eval:a+L}}-{{a}}={{L}}$.',
     'Donc ${{L}}\\times\\mu={{eval:mu*L}}$, soit $\\mu=\\dfrac{ {{eval:mu*L}} }{ {{L}} }=' + col('{{mu}}') + '$.'],
    'L\'aire d\'un rectangle vaut largeur × hauteur. Quelle est la largeur de ce rectangle ?')

M_NUM_SOMME = 'Tu as donné la somme des cinq valeurs : la moyenne, c\'est cette somme divisée par $5$.'
M_NUM_QUATRE = 'On a cinq valeurs (en $0$, $1$, $2$, $3$ et $4$) : on divise leur somme par $5$, pas par $4$.'
M_NUM_BORNES = 'Tu as fait la moyenne des deux valeurs aux bornes seulement : il faut les cinq valeurs.'
V268_NUMERIQUE = variation(
    'La fonction $f : x\\mapsto x^2+{{c}}$ est continue sur $\\left[0\\,;4\\right]$. Pour approcher sa valeur moyenne'
    ' sur $\\left[0\\,;4\\right]$, on calcule la moyenne de ses valeurs en $x=0$, $1$, $2$, $3$ et $4$.\n\n'
    '| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |\n| --- | --- | --- | --- | --- | --- |\n'
    '| $f(x)$ | ${{c}}$ | ${{eval:1+c}}$ | ${{eval:4+c}}$ | ${{eval:9+c}}$ | ${{eval:16+c}}$ |\n\n'
    'Calcule cette moyenne.\n\nMoyenne $=?$',
    [var('c', '0..6!2')],
    [case('{{eval:6+c}}',
          erreur('{{eval:30+5*c}}', M_NUM_SOMME, 'Somme sans division'),
          erreur('{{eval:(30+5*c)/4}}', M_NUM_QUATRE, 'Divisé par 4'),
          erreur('{{eval:8+c}}', M_NUM_BORNES, 'Moyenne des bornes'))],
    ['Somme des cinq valeurs : ${{c}}+{{eval:1+c}}+{{eval:4+c}}+{{eval:9+c}}+{{eval:16+c}}={{eval:30+5*c}}$.',
     'Moyenne : $\\dfrac{ {{eval:30+5*c}} }{5}=' + col('{{eval:6+c}}') + '$. La valeur moyenne exacte vaut'
     ' $\\dfrac{16}{3}+{{c}}=\\dfrac{ {{eval:16+3*c}} }{3}$ : plus on prend de valeurs, plus la moyenne s\'en approche.'],
    'Additionne les cinq valeurs du tableau, puis divise par le nombre de valeurs.')

V268_BORNES = variation(
    'Un élève affirme : « La valeur moyenne de $f : x\\mapsto e^{x}$ sur $\\left[0\\,;1\\right]$ vaut'
    ' $\\dfrac{f(0)+f(1)}{2}$. » On donne $\\displaystyle\\int_0^1 e^{x}\\,\\mathrm{d}x=e-1$.\n\n'
    'Qu\'en penses-tu ?\n\n'
    + choix('Il a tort : $\\mu=e-1\\approx 1{,}72$, alors que $\\dfrac{f(0)+f(1)}{2}=\\dfrac{1+e}{2}\\approx 1{,}86$.',
            'Il a raison : la valeur moyenne est toujours la moyenne des valeurs aux bornes.',
            'Il a raison, car $f$ est croissante sur $\\left[0\\,;1\\right]$.',
            'Il a tort : $\\mu=\\dfrac{e-1}{2}$.'),
    [], [case('0')],
    ['L\'intervalle a pour longueur $1-0=1$, donc $\\mu=\\dfrac{1}{1}\\displaystyle\\int_0^1 e^{x}\\,\\mathrm{d}x=e-1\\approx 1{,}72$.',
     'Or $\\dfrac{1+e}{2}\\approx 1{,}86$ : ' + '$' + col('\\text{il a tort}') + '$. La valeur moyenne tient'
     ' compte de toutes les valeurs de $f$, pas seulement de celles aux bornes.'],
    'Calcule la valeur moyenne avec la formule, puis compare avec $\\dfrac{f(0)+f(1)}{2}$.')

MODELES.append(modele(
    '02-valeur-moyenne', MOYENNE, 'TCOMP-268',
    'Cours : la valeur moyenne d\'une fonction',
    'Formule de la valeur moyenne (choix), hauteur du rectangle de même aire (case), approche numérique par la moyenne de cinq valeurs (case), moyenne des bornes ≠ valeur moyenne (choix)',
    2, [V268_FORMULE, V268_RECTANGLE, V268_NUMERIQUE, V268_BORNES],
    [spec('Choix : 1/(b − a)', 0, {}, '0', 'correct'),
     spec('Choix : 1/(a + b)', 0, {}, '1', 'incorrect'),
     spec('μ = 3', 1, {'a': 2, 'L': 4, 'mu': 3, 's': 1}, '3', 'correct'),
     spec('Erreur : intégrale', 1, {'a': 2, 'L': 4, 'mu': 3, 's': 1}, '12', 'incorrect', M_MOY_DIVISE),
     spec('Erreur : a + b', 1, {'a': 2, 'L': 4, 'mu': 3, 's': 1}, '\\frac{12}{8}', 'incorrect', M_MOY_SOMME),
     spec('Erreur : divisé par b', 1, {'a': 2, 'L': 4, 'mu': 3, 's': 1}, '2', 'incorrect', M_MOY_B),
     spec('Moyenne = 9', 2, {'c': 3}, '9', 'correct'),
     spec('Erreur : somme', 2, {'c': 3}, '45', 'incorrect', M_NUM_SOMME),
     spec('Erreur : divisé par 4', 2, {'c': 3}, '11{,}25', 'incorrect', M_NUM_QUATRE),
     spec('Erreur : bornes', 2, {'c': 3}, '11', 'incorrect', M_NUM_BORNES),
     spec('Choix : il a tort', 3, {}, '0', 'correct'),
     spec('Choix : toujours', 3, {}, '1', 'incorrect')],
    delay=90))

# --- I3, TCOMP-269 : la valeur moyenne est entre le minimum et le maximum ------------------------

V269_VALEUR = variation(
    'La fonction $f$ est continue sur $\\left[0\\,;5\\right]$ et, pour tout $x$ de cet intervalle,'
    ' ${{m}}\\leqslant f(x)\\leqslant {{eval:m+d}}$.\n\n'
    'Parmi ces nombres, lequel peut être la valeur moyenne $\\mu$ de $f$ sur $\\left[0\\,;5\\right]$ ?\n\n'
    + choix('${{eval:m+1}}$', '${{eval:m-1}}$', '${{eval:m+d+1}}$', '${{eval:2*m+d}}$'),
    [var('m', '1..4'), var('d', '2..4')], [case('0')],
    ['Si $m\\leqslant f(x)\\leqslant M$ sur $\\left[a\\,;b\\right]$, alors $m\\leqslant\\mu\\leqslant M$.',
     'Ici ${{m}}\\leqslant\\mu\\leqslant {{eval:m+d}}$ : seul $' + col('{{eval:m+1}}') + '$ convient.'],
    'La valeur moyenne d\'une fonction peut-elle être plus grande que toutes ses valeurs ?')

V269_COURBE = variation(
    'La fonction $f$ est continue sur $\\left[0\\,;4\\right]$ ; sa courbe est tracée ci-dessous.\n\n'
    + courbe('x: -1 ; 5', 'y: -1 ; {{eval:c+3}}', 'grille: 1 ; 1',
             'f(x) = {{c}}+0.5*(x-2)^2 sur [0 ; 4]   bleu   nom=C_f',
             'points: A(2 ; {{c}}), B(0 ; {{eval:c+2}}), D(4 ; {{eval:c+2}})',
             'taille: moyenne',
             'description: Courbe en forme de cuvette sur [0 ; 4], qui descend du point B(0 ; c+2) au point le plus'
             ' bas A(2 ; c) puis remonte jusqu\'au point D(4 ; c+2).')
    + '\n\nQue peut-on dire de la valeur moyenne $\\mu$ de $f$ sur $\\left[0\\,;4\\right]$, sans la calculer ?\n\n'
    + choix('${{c}}\\leqslant\\mu\\leqslant {{eval:c+2}}$', '$0\\leqslant\\mu\\leqslant 4$',
            '$\\mu\\geqslant {{eval:c+2}}$', '$\\mu\\leqslant {{c}}$'),
    [var('c', '1..4')], [case('0')],
    ['On lit le minimum et le maximum de $f$ sur $\\left[0\\,;4\\right]$ : ${{c}}\\leqslant f(x)\\leqslant {{eval:c+2}}$.',
     'La valeur moyenne est entre le minimum et le maximum : $' + col('{{c}}\\leqslant\\mu\\leqslant {{eval:c+2}}') + '$.'],
    'Lis sur la courbe la plus petite et la plus grande valeur de $f(x)$ (en ordonnée).')

V269_SIGNE = variation(
    'La fonction $f$ est continue sur $\\left[{{a}}\\,;{{eval:a+L}}\\right]$ et $f(x)\\geqslant 0$ pour tout $x$ de'
    ' cet intervalle.\n\nQue peut-on dire de sa valeur moyenne $\\mu$ sur cet intervalle ?\n\n'
    + choix('$\\mu\\geqslant 0$', '$\\mu\\leqslant 0$', '$\\mu=0$', 'On ne peut rien dire du signe de $\\mu$.'),
    [var('a', '1..5'), var('L', '2..6')], [case('0')],
    ['Ici $0\\leqslant f(x)$ : le nombre $0$ minore $f$ sur l\'intervalle.',
     'La valeur moyenne est au-dessus de tout minorant de $f$, donc $' + col('\\mu\\geqslant 0') + '$.'],
    'La propriété « $m\\leqslant f\\leqslant M$ donne $m\\leqslant\\mu\\leqslant M$ » marche aussi avec un seul côté.')

V269_RECIPROQUE = variation(
    'La fonction $f$ est continue sur $\\left[0\\,;4\\right]$ et sa valeur moyenne sur cet intervalle vaut'
    ' $\\mu={{v}}$.\n\nQue peut-on affirmer ?\n\n'
    + choix('$f(x)\\geqslant {{v}}$ pour au moins un $x$ de $\\left[0\\,;4\\right]$.',
            '$f(x)\\leqslant {{v}}$ pour tout $x$ de $\\left[0\\,;4\\right]$.',
            '$f(x)={{v}}$ pour tout $x$ de $\\left[0\\,;4\\right]$.',
            '$f(2)={{v}}$.'),
    [var('v', '2..6')], [case('0')],
    ['Si l\'on avait $f(x)<{{v}}$ pour tout $x$, le maximum $M$ de $f$ serait plus petit que ${{v}}$, et'
     ' $\\mu\\leqslant M<{{v}}$ : impossible.',
     'Donc $' + col('f(x)\\geqslant {{v}}\\text{ pour au moins un }x') + '$. En revanche $f$ peut dépasser'
     ' ${{v}}$ par endroits et rester en dessous ailleurs : les autres affirmations ne sont pas sûres.'],
    'Si $f$ restait partout strictement en dessous de ${{v}}$, que dirait la propriété de $\\mu$ ?')

MODELES.append(modele(
    '03-moyenne-entre-min-et-max', MOYENNE, 'TCOMP-269',
    'Cours : la valeur moyenne est entre le minimum et le maximum',
    'm ⩽ f ⩽ M donne m ⩽ μ ⩽ M : valeur possible de μ (choix), encadrement lu sur une courbe (choix), f ⩾ 0 donne μ ⩾ 0 (choix), μ = v donne f(x) ⩾ v quelque part (choix)',
    2, [V269_VALEUR, V269_COURBE, V269_SIGNE, V269_RECIPROQUE],
    [spec('Choix : m + 1', 0, {'m': 2, 'd': 3}, '0', 'correct'),
     spec('Choix : m − 1', 0, {'m': 2, 'd': 3}, '1', 'incorrect'),
     spec('Choix : c ⩽ μ ⩽ c + 2', 1, {'c': 2}, '0', 'correct'),
     spec('Choix : 0 ⩽ μ ⩽ 4', 1, {'c': 2}, '1', 'incorrect'),
     spec('Choix : μ ⩾ 0', 2, {'a': 1, 'L': 3}, '0', 'correct'),
     spec('Choix : rien', 2, {'a': 1, 'L': 3}, '3', 'incorrect'),
     spec('Choix : au moins un x', 3, {'v': 3}, '0', 'correct'),
     spec('Choix : f ⩽ v partout', 3, {'v': 3}, '1', 'incorrect')]))

# --- I4, TCOMP-273 : ∫ = F(b) − F(a), primitive donnée -------------------------------------------

V273_FORMULE = variation(
    'La fonction $F$ est une primitive de la fonction $f$, continue sur $\\left[a\\,;b\\right]$.\n\n'
    'Que vaut $\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x$ ?\n\n'
    + choix('$F(b)-F(a)$', '$F(a)-F(b)$', '$f(b)-f(a)$', '$F(b)+F(a)$'),
    [], [case('0')],
    ['Si $F$ est une primitive de $f$ sur $\\left[a\\,;b\\right]$ : $\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x=F(b)-F(a)$.',
     'On prend la primitive (et non $f$), à la borne du haut moins à la borne du bas : $' + col('F(b)-F(a)') + '$.'],
    'Ce sont les valeurs de la primitive qu\'on utilise : dans quel ordre ?')

M_PR_SIGNE = 'Tu as fait $F\\left( a \\right) - F\\left( b \\right)$ : on calcule la borne du haut moins la borne du bas, $F\\left( b \\right) - F\\left( a \\right)$.'
M_PR_SOMME = 'On soustrait les deux valeurs de la primitive, on ne les ajoute pas : $F\\left( b \\right) - F\\left( a \\right)$.'
M_PR_MOYENNE = 'Tu as divisé par la longueur de l\'intervalle : c\'est la valeur moyenne, pas l\'intégrale.'
V273_VALEURS = variation(
    'La fonction $F$ est une primitive sur $\\left[1\\,;4\\right]$ d\'une fonction continue $f$. On sait que'
    ' $F(1)={{p}}$ et $F(4)={{eval:p+d}}$.\n\nCalcule $\\displaystyle\\int_1^4 f(x)\\,\\mathrm{d}x$.\n\n'
    '$\\displaystyle\\int_1^4 f(x)\\,\\mathrm{d}x=?$',
    [var('p', '9..14'), var('d', '1..8;±')],
    [case('{{d}}',
          erreur('{{eval:-d}}', M_PR_SIGNE, 'F(a) − F(b)'),
          erreur('{{eval:2*p+d}}', M_PR_SOMME, 'F(b) + F(a)'),
          erreur('{{eval:d/3}}', M_PR_MOYENNE, 'Divisé par b − a'))],
    ['$\\displaystyle\\int_1^4 f(x)\\,\\mathrm{d}x=F(4)-F(1)={{eval:p+d}}-{{p}}$.',
     'Donc $\\displaystyle\\int_1^4 f(x)\\,\\mathrm{d}x=' + col('{{d}}') + '$.'],
    'Utilise $F(b)-F(a)$ avec les valeurs données.')

M_XE_SIGNE = 'Tu as calculé $F\\left( 0 \\right) - F\\left( {{b}} \\right)$ : c\'est $F\\left( {{b}} \\right) - F\\left( 0 \\right)$, la borne du haut moins la borne du bas.'
M_XE_OUBLI = 'Tu as oublié de retrancher $F\\left( 0 \\right)$, qui vaut $-1$ et non $0$.'
M_XE_F = 'Tu as utilisé $f$ au lieu de sa primitive $F$ : calcule $F\\left( {{b}} \\right) - F\\left( 0 \\right)$.'
V273_XEX = variation(
    'On admet que la fonction $F : x\\mapsto(-x-1)e^{-x}$ est une primitive de $f : x\\mapsto xe^{-x}$ sur'
    ' $\\mathbb{R}$.\n\nCalcule la valeur exacte de $\\displaystyle\\int_0^{ {{b}} } xe^{-x}\\,\\mathrm{d}x$.\n\n'
    '$\\displaystyle\\int_0^{ {{b}} } xe^{-x}\\,\\mathrm{d}x=?$',
    [var('b', '1..3')],
    [case('1-{{eval:b+1}}e^{-{{b}} }',
          erreur('{{eval:b+1}}e^{-{{b}} }-1', M_XE_SIGNE, 'F(0) − F(b)'),
          erreur('-{{eval:b+1}}e^{-{{b}} }', M_XE_OUBLI, 'F(0) oublié'),
          erreur('{{b}}e^{-{{b}} }', M_XE_F, 'f au lieu de F'))],
    ['$F({{b}})=(-{{b}}-1)e^{-{{b}} }=-{{eval:b+1}}e^{-{{b}} }$ et $F(0)=(-0-1)e^{0}=-1$.',
     '$\\displaystyle\\int_0^{ {{b}} } xe^{-x}\\,\\mathrm{d}x=F({{b}})-F(0)=-{{eval:b+1}}e^{-{{b}} }+1='
     + col('1-{{eval:b+1}}e^{-{{b}} }') + '$.'],
    'Calcule $F({{b}})$ et $F(0)$ séparément, sans oublier que $e^{0}=1$.')

M_LN_SIGNE = 'Tu as calculé $F\\left( 1 \\right) - F\\left( {{a}} \\right)$ : c\'est $F\\left( {{a}} \\right) - F\\left( 1 \\right)$, la borne du haut moins la borne du bas.'
M_LN_OUBLI = 'Tu as oublié de retrancher $F\\left( 1 \\right)$, qui vaut $-1$ et non $0$.'
M_LN_F = 'Tu as utilisé $\\ln$ au lieu de sa primitive $F$ : calcule $F\\left( {{a}} \\right) - F\\left( 1 \\right)$.'
V273_LN = variation(
    'On admet que la fonction $F : x\\mapsto x\\ln x-x$ est une primitive de la fonction $\\ln$ sur'
    ' $\\left]0\\,;+\\infty\\right[$.\n\nCalcule la valeur exacte de $\\displaystyle\\int_1^{ {{a}} }\\ln x\\,\\mathrm{d}x$.'
    '\n\n$\\displaystyle\\int_1^{ {{a}} }\\ln x\\,\\mathrm{d}x=?$',
    [var('a', '2..6')],
    [case('{{a}}\\ln({{a}})-{{eval:a-1}}',
          erreur('{{eval:a-1}}-{{a}}\\ln({{a}})', M_LN_SIGNE, 'F(1) − F(a)'),
          erreur('{{a}}\\ln({{a}})-{{a}}', M_LN_OUBLI, 'F(1) oublié'),
          erreur('\\ln({{a}})', M_LN_F, 'ln au lieu de F'))],
    ['$F({{a}})={{a}}\\ln {{a}}-{{a}}$ et $F(1)=1\\times\\ln 1-1=-1$, car $\\ln 1=0$.',
     '$\\displaystyle\\int_1^{ {{a}} }\\ln x\\,\\mathrm{d}x=F({{a}})-F(1)={{a}}\\ln {{a}}-{{a}}+1='
     + col('{{a}}\\ln {{a}}-{{eval:a-1}}') + '$.'],
    'Calcule $F({{a}})$ et $F(1)$ séparément, sans oublier que $\\ln 1=0$.')

V273_CONSTANTE = variation(
    'Les fonctions $F$ et $G : x\\mapsto F(x)+{{c}}$ sont deux primitives de la même fonction $f$, continue sur'
    ' $\\left[a\\,;b\\right]$.\n\nSi l\'on calcule $\\displaystyle\\int_a^b f(x)\\,\\mathrm{d}x$ avec $G$ au lieu'
    ' de $F$, on trouve :\n\n'
    + choix('la même valeur qu\'avec $F$.',
            'la valeur obtenue avec $F$, plus ${{c}}$.',
            'la valeur obtenue avec $F$, plus ${{eval:2*c}}$.',
            'la valeur obtenue avec $F$, multipliée par ${{c}}$.'),
    [var('c', '2..9')], [case('0')],
    ['$G(b)-G(a)=\\left(F(b)+{{c}}\\right)-\\left(F(a)+{{c}}\\right)=F(b)-F(a)$ : les deux ${{c}}$ s\'annulent.',
     'On trouve ' + '$' + col('\\text{la même valeur}') + '$ : n\'importe quelle primitive convient.'],
    'Écris $G(b)-G(a)$ en remplaçant $G$ par $F+{{c}}$.')

MODELES.append(modele(
    '04-integrale-par-une-primitive-donnee', PRIMITIVE, 'TCOMP-273',
    '∫ = F(b) − F(a) avec une primitive donnée',
    'Formule F(b) − F(a) (choix), intégrale à partir de F(a) et F(b) (case), primitive donnée de xe^{−x} et de ln (cases, valeur exacte), primitive à une constante près (choix)',
    2, [V273_FORMULE, V273_VALEURS, V273_XEX, V273_LN, V273_CONSTANTE],
    [spec('Choix : F(b) − F(a)', 0, {}, '0', 'correct'),
     spec('Choix : F(a) − F(b)', 0, {}, '1', 'incorrect'),
     spec('∫ = 5', 1, {'p': 10, 'd': 5}, '5', 'correct'),
     spec('Erreur : signe', 1, {'p': 10, 'd': 5}, '-5', 'incorrect', M_PR_SIGNE),
     spec('Erreur : somme', 1, {'p': 10, 'd': 5}, '25', 'incorrect', M_PR_SOMME),
     spec('Erreur : divisé par 3', 1, {'p': 10, 'd': 5}, '\\frac{5}{3}', 'incorrect', M_PR_MOYENNE),
     spec('∫ = −4 (d négatif)', 1, {'p': 12, 'd': -4}, '-4', 'correct'),
     spec('∫₀¹ = 1 − 2e⁻¹', 2, {'b': 1}, '1-2e^{-1}', 'correct'),
     spec('∫₀¹ = 1 − 2/e', 2, {'b': 1}, '1-\\frac{2}{e}', 'correct'),
     spec('Erreur : signe', 2, {'b': 1}, '2e^{-1}-1', 'incorrect',
          'Tu as calculé $F\\left( 0 \\right) - F\\left( 1 \\right)$ : c\'est $F\\left( 1 \\right) - F\\left( 0 \\right)$, la borne du haut moins la borne du bas.'),
     spec('Erreur : F(0) oublié', 2, {'b': 1}, '-2e^{-1}', 'incorrect', M_XE_OUBLI),
     spec('Erreur : f au lieu de F', 2, {'b': 1}, 'e^{-1}', 'incorrect',
          'Tu as utilisé $f$ au lieu de sa primitive $F$ : calcule $F\\left( 1 \\right) - F\\left( 0 \\right)$.'),
     spec('Valeur approchée refusée', 2, {'b': 1}, '0{,}26', 'incorrect'),
     spec('∫₁³ ln = 3 ln 3 − 2', 3, {'a': 3}, '3\\ln(3)-2', 'correct'),
     spec('Erreur : signe', 3, {'a': 3}, '2-3\\ln(3)', 'incorrect',
          'Tu as calculé $F\\left( 1 \\right) - F\\left( 3 \\right)$ : c\'est $F\\left( 3 \\right) - F\\left( 1 \\right)$, la borne du haut moins la borne du bas.'),
     spec('Erreur : F(1) oublié', 3, {'a': 3}, '3\\ln(3)-3', 'incorrect', M_LN_OUBLI),
     spec('Erreur : ln au lieu de F', 3, {'a': 3}, '\\ln(3)', 'incorrect',
          'Tu as utilisé $\\ln$ au lieu de sa primitive $F$ : calcule $F\\left( 3 \\right) - F\\left( 1 \\right)$.'),
     spec('Choix : la même valeur', 4, {'c': 5}, '0', 'correct'),
     spec('Choix : plus c', 4, {'c': 5}, '1', 'incorrect')],
    delay=90))

# --- I5, TCOMP-278 : calculer l'aire sous une courbe ----------------------------------------------

M_AI_SIGNE = 'Une aire est positive : tu as calculé $F\\left( a \\right) - F\\left( b \\right)$ au lieu de $F\\left( b \\right) - F\\left( a \\right)$.'
M_AI_F = 'Tu as utilisé $f$ au lieu d\'une primitive : l\'aire vaut $F\\left( b \\right) - F\\left( a \\right)$, avec $F\' = f$.'
M_AI_POLY_OUBLI = 'Une primitive de $3 x^2 + 1$ est $x^3 + x$ : tu as oublié la primitive du terme $1$, qui est $x$.'
V278_POLY = variation(
    'La fonction $f : x\\mapsto 3x^2+1$ est continue et positive sur $\\left[0\\,;{{b}}\\right]$. Le domaine'
    ' sous sa courbe est colorié ci-dessous.\n\n'
    + courbe('x: -1 ; {{eval:b+1}}', 'y: -1 ; {{eval:3*b^2+2}}', 'grille: 1 ; {{b}}',
             'f(x) = 3*x^2+1 sur [0 ; {{b}}]   bleu   nom=C_f',
             'aire: f ; 0 ; {{b}}',
             'taille: moyenne',
             'description: Arc de parabole croissant au-dessus de l\'axe des abscisses, domaine colorié entre la'
             ' courbe, l\'axe des abscisses et les droites x = 0 et x = b.')
    + '\n\nCalcule l\'aire de ce domaine, en unités d\'aire.\n\nAire $=?$ u.a.',
    [var('b', '1..2')],
    [case('{{eval:b^3+b}}',
          erreur('{{eval:-(b^3+b)}}', M_AI_SIGNE, 'F(a) − F(b)'),
          erreur('{{eval:3*b^2}}', M_AI_F, 'f au lieu de F'),
          erreur('{{eval:b^3}}', M_AI_POLY_OUBLI, 'Primitive de 1 oubliée'))],
    ['$f$ est positive sur $\\left[0\\,;{{b}}\\right]$, donc l\'aire vaut $\\displaystyle\\int_0^{ {{b}} }(3x^2+1)\\,\\mathrm{d}x$.'
     ' Une primitive de $f$ est $F : x\\mapsto x^3+x$.',
     'Aire $=F({{b}})-F(0)={{eval:b^3+b}}-0=' + col('{{eval:b^3+b}}') + '$ u.a.'],
    'L\'aire sous la courbe d\'une fonction positive est une intégrale : cherche une primitive de $3x^2+1$.')

M_AI_EXP_OUBLI = 'Tu as oublié de retrancher $F\\left( 0 \\right)$, qui vaut $1$ et non $0$.'
M_AI_EXP_SIGNE = 'Une aire est positive : tu as calculé $F\\left( 0 \\right) - F\\left( {{b}} \\right)$ au lieu de $F\\left( {{b}} \\right) - F\\left( 0 \\right)$.'
EB = '{{if:b==1|e|e^{ {{b}} }}}'  # e¹ s'écrit e
V278_EXP = variation(
    'Le domaine sous la courbe de la fonction exponentielle, entre $x=0$ et $x={{b}}$, est colorié ci-dessous.\n\n'
    + courbe('x: -1 ; 3', 'y: -1 ; 8', 'grille: 1 ; 1',
             'f(x) = exp(x) sur [-1 ; {{eval:b+1}}]   bleu   nom=C_f',
             'aire: f ; 0 ; {{b}}',
             'taille: moyenne',
             'description: Courbe de la fonction exponentielle, domaine colorié entre la courbe, l\'axe des abscisses'
             ' et les droites x = 0 et x = b.')
    + '\n\nCalcule la valeur exacte de l\'aire de ce domaine, en unités d\'aire.\n\nAire $=?$ u.a.',
    [var('b', '1..2')],
    [case(EB + '-1',
          erreur(EB, M_AI_EXP_OUBLI, 'F(0) oublié'),
          erreur('1-' + EB, M_AI_EXP_SIGNE, 'F(0) − F(b)'))],
    ['$\\exp$ est positive, donc l\'aire vaut $\\displaystyle\\int_0^{ {{b}} } e^{x}\\,\\mathrm{d}x$ ; une primitive de'
     ' $\\exp$ est $\\exp$.',
     'Aire $=' + EB + '-e^{0}=' + col(EB + '-1') + '$ u.a.'],
    'Une primitive de $\\exp$ est $\\exp$ ; n\'oublie pas que $e^{0}=1$.')

M_AI_INV_F = 'Tu as utilisé $f$ au lieu d\'une primitive : une primitive de $x\\mapsto\\dfrac{1}{x}$ est $\\ln$.'
M_AI_INV_SIGNE = 'Une aire est positive : tu as calculé $F\\left( 1 \\right) - F\\left( {{a}} \\right)$ au lieu de $F\\left( {{a}} \\right) - F\\left( 1 \\right)$.'
V278_INVERSE = variation(
    'Le domaine sous la courbe de $f : x\\mapsto\\dfrac{1}{x}$, entre $x=1$ et $x={{a}}$, est colorié ci-dessous.\n\n'
    + courbe('x: -0,5 ; {{eval:a+1}}', 'y: -0,5 ; 2', 'grille: 1 ; 0,5',
             'f(x) = 1/x sur ]0 ; {{eval:a+1}}]   bleu   nom=C_f',
             'aire: f ; 1 ; {{a}}',
             'taille: moyenne',
             'description: Courbe de la fonction inverse pour x > 0, domaine colorié entre la courbe, l\'axe des'
             ' abscisses et les droites x = 1 et x = a.')
    + '\n\nCalcule la valeur exacte de l\'aire de ce domaine, en unités d\'aire.\n\nAire $=?$ u.a.',
    [var('a', '2..6')],
    [case('\\ln({{a}})',
          erreur('-\\ln({{a}})', M_AI_INV_SIGNE, 'F(1) − F(a)'),
          erreur('\\frac{1}{ {{a}} }-1', M_AI_INV_F, 'f au lieu de F'))],
    ['$f$ est positive sur $\\left[1\\,;{{a}}\\right]$ ; une primitive de $x\\mapsto\\dfrac{1}{x}$ sur'
     ' $\\left]0\\,;+\\infty\\right[$ est $\\ln$.',
     'Aire $=\\ln {{a}}-\\ln 1=' + col('\\ln {{a}}') + '$ u.a., car $\\ln 1=0$.'],
    'Quelle fonction a pour dérivée $x\\mapsto\\dfrac{1}{x}$ sur $\\left]0\\,;+\\infty\\right[$ ?')

M_AI_AFF_OUBLI = 'Tu as donné $F\\left( {{eval:a+L}} \\right)$ seul : il faut retrancher $F\\left( {{a}} \\right)$.'
M_AI_AFF_F = 'Tu as calculé $f\\left( b \\right) - f\\left( a \\right)$ : il faut une primitive, $F\\left( x \\right) = x^2 + x$.'
M_AI_AFF_SIGNE = 'Une aire est positive : tu as calculé $F\\left( a \\right) - F\\left( b \\right)$ au lieu de $F\\left( b \\right) - F\\left( a \\right)$.'
V278_AFFINE = variation(
    'La fonction $f : x\\mapsto 2x+1$ est continue et positive sur $\\left[{{a}}\\,;{{eval:a+L}}\\right]$. Le domaine'
    ' sous sa courbe est colorié ci-dessous.\n\n'
    + courbe('x: -1 ; {{eval:a+L+1}}', 'y: -1 ; {{eval:2*a+2*L+2}}', 'grille: 1 ; 1',
             'f(x) = 2*x+1 sur [{{a}} ; {{eval:a+L}}]   bleu   nom=C_f',
             'aire: f ; {{a}} ; {{eval:a+L}}',
             'taille: moyenne',
             'description: Segment de droite croissant au-dessus de l\'axe des abscisses, domaine colorié entre le'
             ' segment, l\'axe des abscisses et les droites x = a et x = b.')
    + '\n\nCalcule l\'aire de ce domaine, en unités d\'aire.\n\nAire $=?$ u.a.',
    [var('a', '1..3'), var('L', '1..3')],
    [case('{{eval:(a+L)^2+(a+L)-a^2-a}}',
          erreur('{{eval:(a+L)^2+(a+L)}}', M_AI_AFF_OUBLI, 'F(a) oublié'),
          erreur('{{eval:2*L}}', M_AI_AFF_F, 'f au lieu de F'),
          erreur('{{eval:-((a+L)^2+(a+L)-a^2-a)}}', M_AI_AFF_SIGNE, 'F(a) − F(b)'))],
    ['Une primitive de $f$ est $F : x\\mapsto x^2+x$.',
     'Aire $=F({{eval:a+L}})-F({{a}})={{eval:(a+L)^2+(a+L)}}-{{eval:a^2+a}}=' + col('{{eval:(a+L)^2+(a+L)-a^2-a}}')
     + '$ u.a.'],
    'L\'aire est l\'intégrale de $f$ entre ${{a}}$ et ${{eval:a+L}}$ : cherche une primitive de $2x+1$.')

M_CM_UA = 'Tu as donné l\'aire en unités d\'aire : convertis-la en $\\text{cm}^2$, une unité d\'aire vaut ${{u}}\\times{{v}}$ $\\text{cm}^2$.'
M_CM_SOMME = 'L\'unité d\'aire est un rectangle de ${{u}}$ cm sur ${{v}}$ cm : son aire est ${{u}}\\times{{v}}$ $\\text{cm}^2$, pas ${{u}}+{{v}}$.'
M_CM_UNE = 'Une unité d\'aire est un rectangle de ${{u}}$ cm sur ${{v}}$ cm : tiens compte des deux unités.'
V278_CM = variation(
    'Dans le repère ci-dessous, une unité mesure ${{u}}$ cm en abscisse et ${{v}}$ cm en ordonnée. Le domaine sous'
    ' la courbe de $f : x\\mapsto x^2$, entre $x=0$ et $x=3$, est colorié.\n\n'
    + courbe('x: -1 ; 4', 'y: -1 ; 10', 'grille: 1 ; 1',
             'f(x) = x^2 sur [0 ; 3]   bleu   nom=C_f',
             'aire: f ; 0 ; 3',
             'taille: moyenne',
             'description: Arc de parabole au-dessus de l\'axe des abscisses, domaine colorié entre la courbe, l\'axe'
             ' des abscisses et la droite x = 3.')
    + '\n\nCalcule l\'aire de ce domaine en $\\text{cm}^2$.\n\nAire $=?$ $\\text{cm}^2$',
    [var('u', '3..4'), var('v', '2..3')],
    [case('{{eval:9*u*v}}',
          erreur('9', M_CM_UA, 'Unités d\'aire non converties'),
          erreur('{{eval:9*(u+v)}}', M_CM_SOMME, 'u + v au lieu de u × v'),
          erreur('{{eval:9*u}}', M_CM_UNE, 'Une seule unité'))],
    ['Une primitive de $x^2$ est $\\dfrac{x^3}{3}$ : l\'aire vaut $\\dfrac{27}{3}-0=9$ u.a.',
     'Une unité d\'aire est un rectangle de ${{u}}$ cm sur ${{v}}$ cm, soit ${{eval:u*v}}~\\text{cm}^2$ :'
     ' l\'aire vaut $9\\times{{eval:u*v}}=' + col('{{eval:9*u*v}}') + '~\\text{cm}^2$.'],
    'Calcule d\'abord l\'aire en unités d\'aire, puis l\'aire en $\\text{cm}^2$ d\'une unité d\'aire.')

MODELES.append(modele(
    '05-aire-sous-une-courbe', AIRE, 'TCOMP-278',
    'Calculer l\'aire sous une courbe',
    'Aire sous la courbe d\'une fonction positive par une primitive du programme : 3x² + 1, eˣ, 1/x, 2x + 1 (valeur exacte, u.a.), puis x² en cm²',
    3, [V278_POLY, V278_EXP, V278_INVERSE, V278_AFFINE, V278_CM],
    [spec('b = 2 : 10', 0, {'b': 2}, '10', 'correct'),
     spec('Erreur : signe', 0, {'b': 2}, '-10', 'incorrect', M_AI_SIGNE),
     spec('Erreur : f(b)', 0, {'b': 2}, '12', 'incorrect', M_AI_F),
     spec('Erreur : x oublié', 0, {'b': 2}, '8', 'incorrect', M_AI_POLY_OUBLI),
     spec('e² − 1', 1, {'b': 2}, 'e^{2}-1', 'correct'),
     spec('e − 1, écrit e − 1', 1, {'b': 1}, 'e-1', 'correct'),
     spec('Erreur : F(0) oublié', 1, {'b': 1}, 'e', 'incorrect', M_AI_EXP_OUBLI),
     spec('Erreur : signe', 1, {'b': 1}, '1-e', 'incorrect',
          'Une aire est positive : tu as calculé $F\\left( 0 \\right) - F\\left( 1 \\right)$ au lieu de $F\\left( 1 \\right) - F\\left( 0 \\right)$.'),
     spec('Valeur approchée refusée', 1, {'b': 1}, '1{,}72', 'incorrect'),
     spec('ln 4', 2, {'a': 4}, '\\ln(4)', 'correct'),
     spec('Erreur : signe', 2, {'a': 4}, '-\\ln(4)', 'incorrect',
          'Une aire est positive : tu as calculé $F\\left( 1 \\right) - F\\left( 4 \\right)$ au lieu de $F\\left( 4 \\right) - F\\left( 1 \\right)$.'),
     spec('Erreur : f', 2, {'a': 4}, '-\\frac{3}{4}', 'incorrect', M_AI_INV_F),
     spec('a = 1, L = 2 : 10', 3, {'a': 1, 'L': 2}, '10', 'correct'),
     spec('Erreur : F(a) oublié', 3, {'a': 1, 'L': 2}, '12', 'incorrect',
          'Tu as donné $F\\left( 3 \\right)$ seul : il faut retrancher $F\\left( 1 \\right)$.'),
     spec('Erreur : f', 3, {'a': 1, 'L': 2}, '4', 'incorrect', M_AI_AFF_F),
     spec('Erreur : signe', 3, {'a': 1, 'L': 2}, '-10', 'incorrect', M_AI_AFF_SIGNE),
     spec('u = 3, v = 2 : 54', 4, {'u': 3, 'v': 2}, '54', 'correct'),
     spec('Erreur : u.a.', 4, {'u': 3, 'v': 2}, '9', 'incorrect',
          'Tu as donné l\'aire en unités d\'aire : convertis-la en $\\text{cm}^2$, une unité d\'aire vaut $3\\times2$ $\\text{cm}^2$.'),
     spec('Erreur : somme', 4, {'u': 3, 'v': 2}, '45', 'incorrect',
          'L\'unité d\'aire est un rectangle de $3$ cm sur $2$ cm : son aire est $3\\times2$ $\\text{cm}^2$, pas $3 + 2$.'),
     spec('Erreur : une unité', 4, {'u': 3, 'v': 2}, '27', 'incorrect', 'Une unité d\'aire est un rectangle de $3$ cm sur $2$ cm : tiens compte des deux unités.')],
    delay=120))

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
