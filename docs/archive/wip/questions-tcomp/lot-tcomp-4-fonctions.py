"""Écrit les 5 modèles du lot 4 « réciproque, allure, inéquation f(x) ⩽ k, balayage » des maths
complémentaires de Terminale dans scripts/questions/tcomp-4-fonctions/.

Phase 0 validée par David le 2026-12-11 (« je valide », § 12 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                      | Niveau |
| R1 | TCOMP-223 | Fonctions > Continuité > fonction réciproque              | 2      |
| R2 | TCOMP-340 | Fonctions > Continuité > fonction réciproque              | 2      |
| R3 | TCOMP-232 | Fonctions > Généralités sur les fonctions (notion)        | 3      |
| R4 | TCOMP-234 | Fonctions > Généralités sur les fonctions > variations    | 3      |
| R5 | TCOMP-243 | Fonctions > Continuité > encadrement d'une solution       | 4      |

Décisions : L13 un modèle par point ; L14 surtout carré/racine et exp/ln, une variation avec une autre
fonction (ltc-8 : toute), jamais la notation ∛ ; L15 une variation « tracer point par point » (outil 60)
dans R2 ; L16 problèmes courts lus sur l'allure, pas de long problème en contexte ; L17 balayage d'une
fonction croissante seulement.
Bornes `lycee/tcomp.json` : 223 et 340 sans développement théorique ; 232 les six fonctions de référence
seulement (inverse, carré, cube, racine carrée, exp, ln) ; 234 à partir du tableau ; 243 Python.
Voisins à ne pas répéter : 9ad36217 (exp/ln symétriques, TCOMP-225), 1a57c0a4 (ln et exp réciproques,
TCOMP-224), d5252b76 et d3ae0f61 (encadrement lu dans un tableau, 235), a48f550e (dichotomie, gabarit
du Python à écrire).

R2 : les trois courbes candidates ont la même couleur et un nom tiré (`C_1`, `C_2`, `C_3` tournent
avec `k`) : une couleur fixe donnerait la réponse au second tirage.

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-4-fonctions.py scripts/questions/tcomp-4-fonctions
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


def modele(nom, noeud, point, title, description, level, variations, specs, delay=60, intervalles=False):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft',
         'shared': {'blankDefaults': {'acceptDecimal': True}},
         'variations': variations}
    if intervalles:
        m['shared']['blankDefaults']['answerKind'] = 'intervalles'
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
RECIPROQUE = 'Fonctions > Continuité > fonction réciproque'
GENERALITES = 'Fonctions > Généralités sur les fonctions'
VARIATIONS = 'Fonctions > Généralités sur les fonctions > variations'
ENCADREMENT = "Fonctions > Continuité > encadrement d'une solution"

# --- R1, TCOMP-223 : la fonction réciproque --------------------------------------------------------

INTRO_CARRE = ('La fonction $f : x\\mapsto x^2$ est continue et strictement croissante sur'
               ' $\\left[0\\,;+\\infty\\right[$. On note $g$ sa fonction réciproque : pour $y\\geqslant 0$, $g(y)$ est'
               ' le nombre $x\\geqslant 0$ tel que $x^2=y$.\n\n')
M_CARRE_IMAGE = 'Tu as calculé l\'image par $f$ : $g$ fait le chemin inverse, $g\\left( y \\right)$ est le nombre $x$ tel que $f\\left( x \\right) = y$.'
M_CARRE_MOITIE = 'La réciproque de $x\\mapsto x^2$ ne divise pas par $2$ : cherche le nombre positif dont le carré vaut ce nombre.'
M_CARRE_NEGATIF = 'Ce nombre a bien le bon carré, mais $g$ prend ses valeurs dans $\\left[0\\,;+\\infty\\right[$ : la réponse est positive.'

V223_CARRE = variation(
    INTRO_CARRE + 'Calcule $g\\left({{eval:b^2}}\\right)$.\n\n$g\\left({{eval:b^2}}\\right)=?$',
    [var('b', '2..12')],
    [case('{{b}}',
          erreur('{{eval:b^4}}', M_CARRE_IMAGE, 'Image par f au lieu de g'),
          erreur('{{eval:b^2/2}}', M_CARRE_MOITIE, 'Moitié au lieu de racine'),
          erreur('-{{b}}', M_CARRE_NEGATIF, 'Racine négative'))],
    ['$g\\left({{eval:b^2}}\\right)$ est le nombre $x\\geqslant 0$ tel que $x^2={{eval:b^2}}$.',
     'Comme ${{b}}^2={{eval:b^2}}$ et ${{b}}\\geqslant 0$ : $g\\left({{eval:b^2}}\\right)=' + col('{{b}}') + '$.'],
    'Cherche le nombre positif dont le carré vaut ${{eval:b^2}}$.')

INTRO_EXP = ('La fonction $\\exp$ est continue et strictement croissante sur $\\mathbb{R}$, à valeurs dans'
             ' $\\left]0\\,;+\\infty\\right[$. On note $g$ sa fonction réciproque : pour $y>0$, $g(y)$ est le réel $x$'
             ' tel que $e^{x}=y$.\n\n')
M_EXP_IMAGE = 'Tu as recopié le nombre de départ : $g$ fait le chemin inverse de $\\exp$, il rend le réel dont l\'exponentielle vaut ce nombre.'
M_EXP_LN = 'On ne prend pas le logarithme de l\'exposant : le réel dont l\'exponentielle vaut $\\mathrm{e}^{a}$, c\'est l\'exposant $a$ lui-même.'
M_EXP_INVERSE = 'La réciproque de $\\exp$ n\'est pas l\'inverse $\\dfrac{1}{\\exp}$ : cherche le réel dont l\'exponentielle vaut ce nombre.'

V223_EXP = variation(
    INTRO_EXP + 'Calcule $g\\left(e^{ {{a}} }\\right)$.\n\n$g\\left(e^{ {{a}} }\\right)=?$',
    [var('a', '2..9')],
    [case('{{a}}',
          erreur('e^{{{a}}}', M_EXP_IMAGE, 'Nombre de départ recopié'),
          erreur('\\ln({{a}})', M_EXP_LN, 'ln de l\'exposant'),
          erreur('e^{-{{a}}}', M_EXP_INVERSE, 'Inverse au lieu de réciproque'))],
    ['$g\\left(e^{ {{a}} }\\right)$ est le réel $x$ tel que $e^{x}=e^{ {{a}} }$.',
     'Ce réel est l\'exposant : $g\\left(e^{ {{a}} }\\right)=' + col('{{a}}') + '$.'],
    'Quel réel $x$ vérifie $e^{x}=e^{ {{a}} }$ ?')

V223_NOM_EXP = variation(
    'La fonction $\\exp$ est continue et strictement croissante sur $\\mathbb{R}$, à valeurs dans'
    ' $\\left]0\\,;+\\infty\\right[$. Quelle est sa fonction réciproque ?\n\n'
    + choix('La fonction $\\ln$, définie sur $\\left]0\\,;+\\infty\\right[$.',
            'La fonction $x\\mapsto\\dfrac{1}{e^{x}}$, définie sur $\\mathbb{R}$.',
            'La fonction $x\\mapsto -e^{x}$, définie sur $\\mathbb{R}$.',
            'La fonction $x\\mapsto e^{-x}$, définie sur $\\mathbb{R}$.'),
    [], [case('0')],
    ['La réciproque de $\\exp$ associe à chaque $y>0$ le réel $x$ tel que $e^{x}=y$.',
     'C\'est la fonction ' + '$' + col('\\ln') + '$, définie sur $\\left]0\\,;+\\infty\\right[$.'],
    'La réciproque « défait » ce que fait $\\exp$ : elle part d\'un nombre $y>0$ et rend le réel dont l\'exponentielle vaut $y$.')

V223_NOM_CARRE = variation(
    'La fonction $x\\mapsto x^2$ est continue et strictement croissante sur $\\left[0\\,;+\\infty\\right[$.'
    ' Quelle est sa fonction réciproque ?\n\n'
    + choix('La fonction racine carrée $x\\mapsto\\sqrt{x}$.',
            'La fonction $x\\mapsto\\dfrac{1}{x^2}$.',
            'La fonction $x\\mapsto -x^2$.',
            'La fonction $x\\mapsto\\dfrac{x}{2}$.'),
    [], [case('0')],
    ['Pour $y\\geqslant 0$, le nombre $x\\geqslant 0$ tel que $x^2=y$ est $\\sqrt{y}$.',
     'La réciproque est la fonction $' + col('x\\mapsto\\sqrt{x}') + '$.'],
    'Pour $y\\geqslant 0$, quel nombre positif a pour carré $y$ ?')

M_AFF_IMAGE = 'Tu as calculé l\'image par $f$ : $g$ fait le chemin inverse, cherche $x$ tel que $f\\left( x \\right)$ vaut ce nombre.'
M_AFF_B = 'Pour revenir en arrière, on retire d\'abord ${{b}}$, puis on divise par ${{a}}$.'
M_AFF_SIGNE = 'Pour défaire « $+{{b}}$ », on retire ${{b}}$ : on ne l\'ajoute pas une seconde fois.'

V223_AFFINE = variation(
    'La fonction $f : x\\mapsto {{a}}x+{{b}}$ est continue et strictement croissante sur $\\mathbb{R}$. On note'
    ' $g$ sa fonction réciproque : $g(y)$ est le réel $x$ tel que $f(x)=y$.\n\n'
    'Calcule $g({{eval:a*c+b}})$.\n\n$g({{eval:a*c+b}})=?$',
    [var('a', '2..5'), var('b', '1..9'), var('c', '1..8')],
    [case('{{c}}',
          erreur('{{eval:a*(a*c+b)+b}}', M_AFF_IMAGE, 'Image par f au lieu de g'),
          erreur('{{eval:(a*c+b)/a}}', M_AFF_B, 'b oublié'),
          erreur('{{eval:(a*c+2*b)/a}}', M_AFF_SIGNE, 'b ajouté au lieu de retiré'))],
    ['On résout $f(x)={{eval:a*c+b}}$ : ${{a}}x+{{b}}={{eval:a*c+b}}$, soit ${{a}}x={{eval:a*c}}$.',
     'Donc $x={{c}}$ et $g({{eval:a*c+b}})=' + col('{{c}}') + '$.'],
    'Résous l\'équation $f(x)={{eval:a*c+b}}$.')

V223_CONDITION = variation(
    'La fonction $f : x\\mapsto x^2$, définie sur $\\mathbb{R}$ tout entier, a-t-elle une fonction réciproque'
    ' sur $\\mathbb{R}$ ?\n\n'
    + choix('Non : elle n\'est pas strictement monotone sur $\\mathbb{R}$ ; par exemple $f(-{{n}})=f({{n}})={{eval:n^2}}$.',
            'Oui : c\'est la fonction racine carrée $x\\mapsto\\sqrt{x}$.',
            'Oui : c\'est la fonction $x\\mapsto -\\sqrt{x}$.',
            'Non : elle n\'est pas continue sur $\\mathbb{R}$.'),
    [var('n', '2..5')], [case('0')],
    ['Une fonction continue a une réciproque sur un intervalle si elle y est strictement monotone : chaque'
     ' valeur est alors atteinte une seule fois.',
     'Sur $\\mathbb{R}$, $f(-{{n}})=f({{n}})={{eval:n^2}}$ : la valeur ${{eval:n^2}}$ est atteinte deux fois, on'
     ' ne sait pas laquelle rendre. ' + '$' + col('\\text{Pas de réciproque sur }\\mathbb{R}') + '$'
     ' ; il en faut une restriction, à $\\left[0\\,;+\\infty\\right[$ par exemple.'],
    'Une réciproque rend, pour chaque valeur $y$, le seul $x$ tel que $f(x)=y$. Y en a-t-il toujours un seul ici ?')

MODELES.append(modele(
    '01-fonction-reciproque', RECIPROQUE, 'TCOMP-223',
    'Cours : la fonction réciproque',
    'Réciproque d\'une fonction continue strictement monotone : g(y) pour x², exp et une fonction affine (case), réciproque de exp et de x² (choix), pas de réciproque de x² sur ℝ (choix)',
    2, [V223_CARRE, V223_EXP, V223_NOM_EXP, V223_NOM_CARRE, V223_AFFINE, V223_CONDITION],
    [spec('g(49) = 7', 0, {'b': 7}, '7', 'correct'),
     spec('Erreur : image par f', 0, {'b': 7}, '2401', 'incorrect', M_CARRE_IMAGE),
     spec('Erreur : moitié', 0, {'b': 7}, '\\frac{49}{2}', 'incorrect', M_CARRE_MOITIE),
     spec('Erreur : racine négative', 0, {'b': 7}, '-7', 'incorrect', M_CARRE_NEGATIF),
     spec('g(e^3) = 3', 1, {'a': 3}, '3', 'correct'),
     spec('Erreur : e^3 recopié', 1, {'a': 3}, 'e^{3}', 'incorrect', M_EXP_IMAGE),
     spec('Erreur : ln 3', 1, {'a': 3}, '\\ln(3)', 'incorrect', M_EXP_LN),
     spec('Erreur : inverse', 1, {'a': 3}, 'e^{-3}', 'incorrect', M_EXP_INVERSE),
     spec('Choix : ln', 2, {}, '0', 'correct'),
     spec('Choix : 1/exp', 2, {}, '1', 'incorrect'),
     spec('Choix : racine', 3, {}, '0', 'correct'),
     spec('Choix : 1/x²', 3, {}, '1', 'incorrect'),
     spec('g(17) = 4 (f(x) = 3x + 5)', 4, {'a': 3, 'b': 5, 'c': 4}, '4', 'correct'),
     spec('Erreur : image par f', 4, {'a': 3, 'b': 5, 'c': 4}, '56', 'incorrect', M_AFF_IMAGE),
     spec('Erreur : b oublié', 4, {'a': 3, 'b': 5, 'c': 4}, '\\frac{17}{3}', 'incorrect',
          'Pour revenir en arrière, on retire d\'abord $5$, puis on divise par $3$.'),
     spec('Erreur : b ajouté', 4, {'a': 3, 'b': 5, 'c': 4}, '\\frac{22}{3}', 'incorrect',
          'Pour défaire « $+5$ », on retire $5$ : on ne l\'ajoute pas une seconde fois.'),
     spec('Choix : pas monotone', 5, {'n': 3}, '0', 'correct'),
     spec('Choix : racine', 5, {'n': 3}, '1', 'incorrect')]))

# --- R2, TCOMP-340 : courbe de la réciproque ------------------------------------------------------

# k tourne les noms : la bonne courbe s'appelle C_k, les deux autres C_(k+1) et C_(k+2) (modulo 3)
K2 = '{{eval:k+1-3*floor(k/3)}}'
K3 = '{{eval:k+2-3*floor((k+1)/3)}}'

V340_CHOISIR = variation(
    'On a tracé la courbe $\\mathcal{C}_f$ de la fonction racine carrée $f : x\\mapsto\\sqrt{x}$ sur'
    ' $\\left[0\\,;+\\infty\\right[$, la droite d\'équation $y=x$ en pointillés, et trois autres courbes.\n\n'
    + courbe('x: -5 ; 5', 'y: -3 ; 5', 'grille: 1 ; 1',
             'f(x) = sqrt(x) sur [0 ; 5]   bleu   nom=C_f',
             'g(x) = x^2 sur [0 ; 3]   rouge   nom=C_{{k}}',
             'h(x) = sqrt(-x) sur [-5 ; 0]   rouge   nom=C_' + K2,
             'p(x) = -sqrt(x) sur [0 ; 5]   rouge   nom=C_' + K3,
             'q(x) = x   gris pointillé',
             'taille: moyenne',
             'description: Courbe de la racine carrée en bleu, droite y = x en pointillés, et trois courbes rouges'
             ' nommées C_1, C_2, C_3 : la parabole x² pour x positif, la courbe de racine de −x pour x négatif, et'
             ' la courbe de −√x.')
    + '\n\nQuelle courbe représente la fonction réciproque de $f$ ?\n\n'
    + choix('La courbe $C_{{{k}}}$.', 'La courbe $C_{' + K2 + '}$.', 'La courbe $C_{' + K3 + '}$.',
            'Aucune de ces trois courbes.'),
    [var('k', '1..3')], [case('0')],
    ['La courbe de la réciproque est la symétrique de $\\mathcal{C}_f$ par rapport à la droite d\'équation $y=x$ :'
     ' le point $(a\\,;b)$ devient $(b\\,;a)$.',
     'Les points $(1\\,;1)$ et $(4\\,;2)$ de $\\mathcal{C}_f$ deviennent $(1\\,;1)$ et $(2\\,;4)$ : c\'est la'
     ' parabole sur $\\left[0\\,;+\\infty\\right[$, la courbe $' + col('C_{{{k}}}') + '$.'],
    'Cherche la courbe symétrique de $\\mathcal{C}_f$ par rapport à la droite $y=x$ : elle passe par $(2\\,;4)$ si $\\mathcal{C}_f$ passe par $(4\\,;2)$.')

V340_POINT = variation(
    'La fonction $f : x\\mapsto x^2$ est continue et strictement croissante sur $\\left[0\\,;+\\infty\\right[$ ;'
    ' $g$ est sa fonction réciproque. Le point $A\\left({{a}}\\,;{{eval:a^2}}\\right)$ appartient à la courbe de'
    ' $f$.\n\nQuel point appartient à la courbe de $g$ ?\n\n'
    + choix('$\\left({{eval:a^2}}\\,;{{a}}\\right)$', '$\\left(-{{a}}\\,;{{eval:a^2}}\\right)$',
            '$\\left({{a}}\\,;-{{eval:a^2}}\\right)$', '$\\left({{eval:a^2}}\\,;-{{a}}\\right)$'),
    [var('a', '2..6')], [case('0')],
    ['$f({{a}})={{eval:a^2}}$, donc $g({{eval:a^2}})={{a}}$ : la courbe de $g$ passe par le point d\'abscisse'
     ' ${{eval:a^2}}$ et d\'ordonnée ${{a}}$.',
     'C\'est le symétrique de $A$ par rapport à la droite $y=x$ : $' + col('\\left({{eval:a^2}}\\,;{{a}}\\right)') + '$.'],
    'Si $f({{a}})={{eval:a^2}}$, que vaut $g({{eval:a^2}})$ ?')

V340_TRANSFORMATION = variation(
    'La fonction $f : x\\mapsto 2x+1$ est continue et strictement croissante sur $\\mathbb{R}$ ; on note $g$'
    ' sa fonction réciproque. On a tracé leurs courbes $\\mathcal{C}_f$ et $\\mathcal{C}_g$.\n\n'
    + courbe('x: -4 ; 4', 'y: -4 ; 4', 'grille: 1 ; 1',
             'f(x) = 2*x + 1   bleu   nom=C_f',
             'g(x) = (x - 1)/2   rouge   nom=C_g',
             'taille: moyenne',
             'description: Droite C_f d\'équation y = 2x + 1 en bleu et droite C_g d\'équation y = (x − 1)/2 en'
             ' rouge.')
    + '\n\nPar quelle transformation passe-t-on de $\\mathcal{C}_f$ à $\\mathcal{C}_g$ ?\n\n'
    + choix('La symétrie par rapport à la droite d\'équation $y=x$.',
            'La symétrie par rapport à l\'axe des ordonnées.',
            'La symétrie par rapport à l\'axe des abscisses.',
            'La symétrie par rapport à l\'origine du repère.'),
    [], [case('0')],
    ['$g$ est la réciproque de $f$ : le point $(a\\,;b)$ est sur $\\mathcal{C}_f$ si et seulement si $(b\\,;a)$'
     ' est sur $\\mathcal{C}_g$. Par exemple $(1\\,;3)$ et $(3\\,;1)$.',
     'Échanger abscisse et ordonnée, c\'est la $' + col('\\text{symétrie par rapport à la droite d\'équation }y=x') + '$.'],
    'Lis un point de $\\mathcal{C}_f$, par exemple $(1\\,;3)$ : où est le point qui lui correspond sur $\\mathcal{C}_g$ ?')

V340_TRACER = variation(
    'La fonction $f : x\\mapsto x^2$ est continue et strictement croissante sur $\\left[0\\,;3\\right]$ ; sa'
    ' fonction réciproque $g$ est définie sur $\\left[0\\,;9\\right]$. On a tracé $\\mathcal{C}_f$ et la droite'
    ' d\'équation $y=x$.\n\nTrace la courbe de $g$ en plaçant les symétriques par rapport à la droite $y=x$'
    ' des points de $\\mathcal{C}_f$ d\'abscisse $0$, $1$, $2$ et $3$.\n\n'
    + courbe('x: -1 ; 10', 'y: -1 ; 10', 'grille: 1 ; 1',
             'f(x) = x^2 sur [0 ; 3]   bleu   nom=C_f',
             'h(x) = x   gris pointillé',
             'tracer: courbe g(x) = sqrt(x) sur [0 ; 9] avec 4 points',
             'description: Parabole C_f de x² sur [0 ; 3] en bleu et droite y = x en pointillés.'),
    [], [],
    ['Les points de $\\mathcal{C}_f$ d\'abscisse $0$, $1$, $2$, $3$ sont $(0\\,;0)$, $(1\\,;1)$, $(2\\,;4)$,'
     ' $(3\\,;9)$.',
     'Leurs symétriques par rapport à $y=x$ échangent les coordonnées : $' + col('(0\\,;0)') + '$, $'
     + col('(1\\,;1)') + '$, $' + col('(4\\,;2)') + '$, $' + col('(9\\,;3)') + '$ ; ce sont des points de la'
     ' courbe de $g=\\sqrt{\\phantom{x}}$.'],
    'Le symétrique du point $(a\\,;b)$ par rapport à la droite $y=x$ est le point $(b\\,;a)$.')

MODELES.append(modele(
    '02-courbe-de-la-reciproque', RECIPROQUE, 'TCOMP-340',
    'Courbe de la réciproque : symétrie par rapport à y = x',
    'Reconnaître la courbe de la réciproque (choix parmi trois courbes), point (a ; b) → (b ; a), transformation, tracer la courbe de √x point par point',
    2, [V340_CHOISIR, V340_POINT, V340_TRANSFORMATION, V340_TRACER],
    [spec('Choix : la parabole', 0, {'k': 2}, '0', 'correct'),
     spec('Choix : symétrique par l\'axe des ordonnées', 0, {'k': 2}, '1', 'incorrect'),
     spec('Choix : (a² ; a)', 1, {'a': 3}, '0', 'correct'),
     spec('Choix : (−a ; a²)', 1, {'a': 3}, '1', 'incorrect'),
     spec('Choix : y = x', 2, {}, '0', 'correct'),
     spec('Choix : axe des ordonnées', 2, {}, '1', 'incorrect'),
     spec('Courbe de √x', 3, {}, '0;0/1;1/4;2/9;3', 'correct'),
     spec('Erreur : points de f recopiés', 3, {}, '0;0/1;1/2;4/3;9', 'incorrect')],
    delay=90))

# --- R3, TCOMP-232 : allure des courbes de référence ----------------------------------------------

M_EXP_NB = ('Sur sa courbe, $x\\mapsto e^{x}$ est strictement croissante et ne prend que des valeurs strictement'
            ' positives : chaque valeur positive est atteinte une seule fois, une valeur négative jamais.')
V232_EXP = variation(
    'Voici l\'allure de la courbe de la fonction exponentielle.\n\n'
    + courbe('x: -4 ; 3', 'y: -7 ; 8', 'grille: 1 ; 1', 'f(x) = exp(x)   bleu', 'taille: petite',
             'description: Courbe de la fonction exponentielle, au-dessus de l\'axe des abscisses, croissante.')
    + '\n\nCombien de solutions l\'équation $e^{x}={{k}}$ a-t-elle dans $\\mathbb{R}$ ?\n\n$?$ solution(s)',
    [var('k', '1..7;±')],
    [case('{{if:k>0|1|0}}',
          erreur('{{if:k>0|0|1}}', M_EXP_NB, 'Signe de k mal lu'),
          erreur('2', M_EXP_NB, 'Deux solutions'))],
    ['La courbe de $\\exp$ est au-dessus de l\'axe des abscisses et monte de gauche à droite : $e^{x}$ prend chaque'
     ' valeur strictement positive une seule fois, et aucune valeur négative ou nulle.',
     '{{if:k>0|${{k}}>0$ : la droite $y={{k}}$ coupe la courbe une fois, il y a $' + col('1') + '$ solution.'
     '|${{k}}<0$ : la droite $y={{k}}$ ne coupe pas la courbe, il y a $' + col('0') + '$ solution.}}'],
    'Trace en pensée la droite horizontale $y={{k}}$ : combien de fois coupe-t-elle la courbe ?')

M_LN_NB = ('La courbe de $\\ln$ monte sans cesse et prend toutes les valeurs réelles, négatives comprises : toute'
           ' droite horizontale la coupe exactement une fois.')
V232_LN = variation(
    'Voici l\'allure de la courbe de la fonction logarithme népérien.\n\n'
    + courbe('x: -1 ; 8', 'y: -4 ; 3', 'grille: 1 ; 1', 'f(x) = ln(x) sur ]0 ; 8]   bleu',
             'taille: petite',
             'description: Courbe de la fonction ln, définie pour x > 0, croissante, qui descend vers −∞ près de 0.')
    + '\n\nCombien de solutions l\'équation $\\ln x={{k}}$ a-t-elle dans $\\left]0\\,;+\\infty\\right[$ ?\n\n'
    '$?$ solution(s)',
    [var('k', '1..6;±')],
    [case('1',
          erreur('0', M_LN_NB, 'Pas de solution'),
          erreur('2', M_LN_NB, 'Deux solutions'))],
    ['La fonction $\\ln$ est strictement croissante sur $\\left]0\\,;+\\infty\\right[$ et prend toutes les'
     ' valeurs réelles (elle tend vers $-\\infty$ en $0$ et vers $+\\infty$ en $+\\infty$).',
     'La droite $y={{k}}$ coupe la courbe une seule fois : $' + col('1') + '$ solution, $x=e^{ {{k}} }$.'],
    'La courbe de $\\ln$ descend-elle sous l\'axe des abscisses ? Combien de fois croise-t-elle une droite horizontale ?')

M_CARRE_NB = ('Sur $\\mathbb{R}$, la parabole est symétrique par rapport à l\'axe des ordonnées : une valeur'
              ' strictement positive est atteinte deux fois, une valeur négative jamais.')
M_CUBE_NB = ('La fonction cube est strictement croissante sur $\\mathbb{R}$ et prend toutes les valeurs réelles,'
             ' négatives comprises : une seule solution.')
V232_CARRE_CUBE = variation(
    'Voici l\'allure des courbes des fonctions carré (en bleu) et cube (en rouge).\n\n'
    + courbe('x: -3 ; 3', 'y: -10 ; 10', 'grille: 1 ; 2',
             'f(x) = x^2   bleu', 'g(x) = x^3   rouge', 'taille: petite',
             'description: Parabole y = x² en bleu, symétrique par rapport à l\'axe des ordonnées, et courbe'
             ' y = x³ en rouge, croissante, qui passe par l\'origine.')
    + '\n\nDans $\\mathbb{R}$, l\'équation $x^2={{k}}$ a $?$ solution(s) et l\'équation $x^3={{k}}$ a $?$'
    ' solution(s).',
    [var('k', '1..9;±')],
    [case('{{if:k>0|2|0}}',
          erreur('1', M_CARRE_NB, 'Carré : une solution'),
          erreur('{{if:k>0|0|2}}', M_CARRE_NB, 'Carré : signe de k mal lu')),
     case('1',
          erreur('{{if:k>0|2|0}}', M_CUBE_NB, 'Cube comme carré'),
          erreur('{{if:k>0|0|2}}', M_CUBE_NB, 'Cube : signe mal lu'))],
    ['{{if:k>0|${{k}}>0$ : la droite $y={{k}}$ coupe la parabole deux fois, $x^2={{k}}$ a $' + col('2') + '$'
     ' solutions.|${{k}}<0$ : la parabole est au-dessus de l\'axe des abscisses, $x^2={{k}}$ a $' + col('0')
     + '$ solution.}}',
     'La courbe de la fonction cube monte sans cesse et prend toutes les valeurs : $x^3={{k}}$ a $' + col('1')
     + '$ solution.'],
    'Pour chaque courbe, combien de fois la droite horizontale $y={{k}}$ la coupe-t-elle ?')

V232_RANGER = variation(
    'Voici l\'allure des courbes des fonctions $x\\mapsto x$, $x\\mapsto x^2$ et $x\\mapsto x^3$ sur'
    ' $\\left[0\\,;1{,}5\\right]$ : $y=x$ en gris, $y=x^2$ en bleu, $y=x^3$ en rouge.\n\n'
    + courbe('x: 0 ; 1,5', 'y: 0 ; 2', 'grille: 0,5 ; 0,5',
             'f(x) = x   gris', 'g(x) = x^2   bleu', 'h(x) = x^3   rouge',
             'taille: moyenne',
             'description: Les courbes y = x (grise), y = x² (bleue) et y = x³ (rouge) sur [0 ; 1,5] ; elles se'
             ' croisent en (1 ; 1).')
    + '\n\nPour $x$ dans $\\left]0\\,;1\\right[$, comment sont rangés $x$, $x^2$ et $x^3$ ?\n\n'
    + choix('$x^3<x^2<x$', '$x<x^2<x^3$', '$x^2<x^3<x$', '$x^2<x<x^3$'),
    [], [case('0')],
    ['Sur $\\left]0\\,;1\\right[$, la courbe rouge ($y=x^3$) est sous la bleue ($y=x^2$), elle-même sous la'
     ' grise ($y=x$). Par exemple pour $x=0{,}5$ : $0{,}125<0{,}25<0{,}5$.',
     'Donc $' + col('x^3<x^2<x') + '$ ; l\'ordre s\'inverse après $1$.'],
    'Sur $\\left]0\\,;1\\right[$, laquelle des trois courbes est la plus basse ?')

M_AIRE_NEG = 'Ici $x$ est une longueur : $x\\geqslant 0$, les nombres négatifs ne conviennent pas.'
M_AIRE_LARGE = 'L\'inégalité est stricte : pour $x={{k}}$, l\'aire vaut exactement ${{eval:k^2}}$, ce n\'est pas moins.'
M_AIRE_AIRE = 'Tu as donné les valeurs de l\'aire : on cherche la longueur $x$ du côté, avec $x^2<{{eval:k^2}}$.'
V232_AIRE = variation(
    'Un carré a pour côté $x$ cm, avec $x\\geqslant 0$ ; son aire vaut $x^2~\\unit{cm^2}$. Voici l\'allure de la'
    ' courbe de $x\\mapsto x^2$ sur $\\left[0\\,;+\\infty\\right[$.\n\n'
    + courbe('x: 0 ; 12', 'y: 0 ; 150', 'grille: 1 ; 10', 'f(x) = x^2   bleu', 'taille: petite',
             'axes: x = Côté (cm) ; y = Aire (cm²)',
             'description: Courbe de la fonction carré sur [0 ; 12], croissante.')
    + '\n\nPour quelles valeurs de $x$ l\'aire est-elle strictement inférieure à ${{eval:k^2}}~\\unit{cm^2}$ ?'
    ' Donne un intervalle.\n\n$x\\in ?$',
    [var('k', '2..11')],
    [case('[0;{{k}}[',
          erreur(']-{{k}};{{k}}[', M_AIRE_NEG, 'Valeurs négatives gardées'),
          erreur('[0;{{k}}]', M_AIRE_LARGE, 'Borne k incluse'),
          erreur('[0;{{eval:k^2}}[', M_AIRE_AIRE, 'Intervalle de l\'aire'), kind='intervalles')],
    ['Sur $\\left[0\\,;+\\infty\\right[$, la fonction carré est strictement croissante et ${{k}}^2={{eval:k^2}}$.',
     'Donc $x^2<{{eval:k^2}}$ pour $0\\leqslant x<{{k}}$ : $x\\in' + col('\\left[0\\,;{{k}}\\right[') + '$.'],
    'Pour quelle longueur l\'aire vaut-elle exactement ${{eval:k^2}}$ ? La courbe monte-t-elle ou descend-elle ?')

M_INV_SENS = ('La fonction inverse est décroissante sur $\\left]0\\,;+\\infty\\right[$ : $\\dfrac{1}{x}$ est petit'
              ' quand $x$ est grand.')
M_INV_K = '$\\dfrac{1}{x}={{k}}$ pour $x=\\dfrac{1}{ {{k}} }$, pas pour $x={{k}}$.'
M_INV_LARGE = 'L\'inégalité est stricte : pour $x=\\dfrac{1}{ {{k}} }$, $\\dfrac{1}{x}$ vaut exactement ${{k}}$.'
V232_INVERSE = variation(
    'Voici l\'allure de la courbe de la fonction inverse sur $\\left]0\\,;+\\infty\\right[$.\n\n'
    + courbe('x: 0 ; 4', 'y: 0 ; 6', 'grille: 0,5 ; 1', 'f(x) = 1/x sur ]0 ; 4]   bleu',
             'taille: petite',
             'description: Courbe de la fonction inverse pour x > 0, décroissante, qui monte vers +∞ près de 0.')
    + '\n\nRésous dans $\\left]0\\,;+\\infty\\right[$ l\'inéquation $\\dfrac{1}{x}<{{k}}$. Donne un intervalle.'
    '\n\n$x\\in ?$',
    [var('k', '2..5')],
    [case(']\\frac{1}{{{k}}};+\\infty[',
          erreur(']0;\\frac{1}{{{k}}}[', M_INV_SENS, 'Sens de variation inversé'),
          erreur(']{{k}};+\\infty[', M_INV_K, 'Borne k au lieu de 1/k'),
          erreur('[\\frac{1}{{{k}}};+\\infty[', M_INV_LARGE, 'Borne 1/k incluse'), kind='intervalles')],
    ['$\\dfrac{1}{x}={{k}}$ pour $x=\\dfrac{1}{ {{k}} }$, et la fonction inverse est décroissante sur'
     ' $\\left]0\\,;+\\infty\\right[$.',
     'Donc $\\dfrac{1}{x}<{{k}}$ pour $x>\\dfrac{1}{ {{k}} }$ : $x\\in'
     + col('\\left]\\dfrac{1}{ {{k}} }\\,;+\\infty\\right[') + '$.'],
    'Pour quel $x$ a-t-on $\\dfrac{1}{x}={{k}}$ ? La courbe monte-t-elle ou descend-elle ?')

MODELES.append(modele(
    '03-allure-des-courbes-de-reference', GENERALITES, 'TCOMP-232',
    'Problème : utiliser l\'allure des courbes de référence',
    'Courbe de référence dessinée : nombre de solutions de eˣ = k, ln x = k, x² = k, x³ = k ; ranger x, x², x³ sur ]0 ; 1[ ; aire d\'un carré x² < k² ; 1/x < k',
    3, [V232_EXP, V232_LN, V232_CARRE_CUBE, V232_RANGER, V232_AIRE, V232_INVERSE],
    [spec('e^x = 3 : 1 solution', 0, {'k': 3}, '1', 'correct'),
     spec('e^x = −3 : 0 solution', 0, {'k': -3}, '0', 'correct'),
     spec('Erreur : e^x = −3, une solution', 0, {'k': -3}, '1', 'incorrect', M_EXP_NB),
     spec('Erreur : deux solutions', 0, {'k': 3}, '2', 'incorrect', M_EXP_NB),
     spec('ln x = −2 : 1 solution', 1, {'k': -2}, '1', 'correct'),
     spec('Erreur : pas de solution', 1, {'k': -2}, '0', 'incorrect', M_LN_NB),
     spec('k = 4 : 2 et 1', 2, {'k': 4}, ['2', '1'], 'correct'),
     spec('k = −4 : 0 et 1', 2, {'k': -4}, ['0', '1'], 'correct'),
     spec('Erreur : carré, une solution', 2, {'k': 4}, ['1', '1'], 'incorrect', M_CARRE_NB),
     spec('Erreur : cube comme carré', 2, {'k': -4}, ['0', '0'], 'incorrect', M_CUBE_NB),
     spec('Choix : x³ < x² < x', 3, {}, '0', 'correct'),
     spec('Choix : ordre inversé', 3, {}, '1', 'incorrect'),
     spec('Aire < 25 : [0 ; 5[', 4, {'k': 5}, '[0;5[', 'correct'),
     spec('Erreur : négatifs', 4, {'k': 5}, ']-5;5[', 'incorrect', M_AIRE_NEG),
     spec('Erreur : 5 inclus', 4, {'k': 5}, '[0;5]', 'incorrect',
          'L\'inégalité est stricte : pour $x = 5$, l\'aire vaut exactement $25$, ce n\'est pas moins.'),
     spec('Erreur : intervalle de l\'aire', 4, {'k': 5}, '[0;25[', 'incorrect',
          'Tu as donné les valeurs de l\'aire : on cherche la longueur $x$ du côté, avec $x^2 < 25$.'),
     spec('1/x < 4', 5, {'k': 4}, ']\\frac{1}{4};+\\infty[', 'correct'),
     spec('Erreur : sens', 5, {'k': 4}, ']0;\\frac{1}{4}[', 'incorrect', M_INV_SENS),
     spec('Erreur : borne 4', 5, {'k': 4}, ']4;+\\infty[', 'incorrect',
          '$\\dfrac{1}{x}=4$ pour $x = \\dfrac{1}{4}$, pas pour $x = 4$.'),
     spec('Erreur : 1/4 inclus', 5, {'k': 4}, '[\\frac{1}{4};+\\infty[', 'incorrect',
          'L\'inégalité est stricte : pour $x = \\dfrac{1}{4}$, $\\dfrac{1}{x}$ vaut exactement $4$.')],
    delay=90))

# --- R4, TCOMP-234 : résoudre f(x) ⩽ k avec le tableau de variation ---------------------------------

# f sur [0 ; q] : croissante de m sur [0 ; p] jusqu'à M, puis décroissante jusqu'à r sur [p ; q].
# α = p − 2 et β = p + 2 vérifient f(α) = f(β) = k, avec max(m, r) < k < M.
VARS_234 = [var('p', '3..5'), var('d', '3..5'), var('m', '1..5'), var('r', '0..3'), var('M', '4..9'),
            var('k', '1..3')]
TAB_234 = bloc('variation', 'variable: x', 'domain: 0, {{p}}, {{eval:p+d}}', '',
               'variation: f(x)',
               '  0: -{{m}}, bottom',
               '  {{p}}: {{M}}, top',
               '  {{eval:p+d}}: -{{r}}, bottom')
INTRO_234 = ('Voici le tableau de variation d\'une fonction $f$ continue sur'
             ' $\\left[0\\,;{{eval:p+d}}\\right]$.\n\n' + TAB_234 + '\n\nOn sait de plus que'
             ' $f({{eval:p-2}})={{k}}$ et $f({{eval:p+2}})={{k}}$.\n\n')
SOL_LE = '[0;{{eval:p-2}}]\\cup[{{eval:p+2}};{{eval:p+d}}]'
SOL_GE = '[{{eval:p-2}};{{eval:p+2}}]'
M_234_SENS_LE = ('Tu as donné les $x$ où $f(x)\\geqslant {{k}}$ : la courbe passe sous la hauteur ${{k}}$ près'
                 ' des bornes, de part et d\'autre du maximum.')
M_234_OUBLI = ('Il manque un morceau : après le maximum, $f$ redescend et repasse sous ${{k}}$ à partir de'
               ' $x={{eval:p+2}}$.')
M_234_STRICT_LE = 'L\'inégalité est large : $f({{eval:p-2}})={{k}}$ et $f({{eval:p+2}})={{k}}$, ces deux nombres sont solutions.'
V234_LE = variation(
    INTRO_234 + 'Résous l\'inéquation $f(x)\\leqslant {{k}}$ sur $\\left[0\\,;{{eval:p+d}}\\right]$.\n\n$S=?$',
    VARS_234,
    [case(SOL_LE,
          erreur(SOL_GE, M_234_SENS_LE, 'Sens inversé'),
          erreur('[0;{{eval:p-2}}]', M_234_OUBLI, 'Morceau oublié'),
          erreur('[0;{{eval:p-2}}[\\cup]{{eval:p+2}};{{eval:p+d}}]', M_234_STRICT_LE, 'Crochets ouverts'))],
    ['Sur $\\left[0\\,;{{p}}\\right]$, $f$ croît de $-{{m}}$ à ${{M}}$ et $f({{eval:p-2}})={{k}}$ : $f(x)\\leqslant {{k}}$'
     ' pour $0\\leqslant x\\leqslant {{eval:p-2}}$.',
     'Sur $\\left[{{p}}\\,;{{eval:p+d}}\\right]$, $f$ décroît de ${{M}}$ à $-{{r}}$ et $f({{eval:p+2}})={{k}}$ :'
     ' $f(x)\\leqslant {{k}}$ pour ${{eval:p+2}}\\leqslant x\\leqslant {{eval:p+d}}$.',
     '$S=' + col('\\left[0\\,;{{eval:p-2}}\\right]\\cup\\left[{{eval:p+2}}\\,;{{eval:p+d}}\\right]') + '$.'],
    'Sur chaque intervalle où $f$ est monotone, repère où $f$ vaut ${{k}}$ et de quel côté elle est plus petite.')

M_234_SENS_GE = ('Tu as donné les $x$ où $f(x)\\leqslant {{k}}$ : $f$ dépasse ${{k}}$ autour de son maximum,'
                 ' entre ${{eval:p-2}}$ et ${{eval:p+2}}$.')
M_234_STRICT_GE = 'L\'inégalité est large : $f({{eval:p-2}})={{k}}$, donc ${{eval:p-2}}$ est solution, et de même ${{eval:p+2}}$.'
M_234_MOITIE = ('Il manque un morceau : après le maximum en $x={{p}}$, $f$ reste au-dessus de ${{k}}$ jusqu\'à'
                ' $x={{eval:p+2}}$.')
V234_GE = variation(
    INTRO_234 + 'Résous l\'inéquation $f(x)\\geqslant {{k}}$ sur $\\left[0\\,;{{eval:p+d}}\\right]$.\n\n$S=?$',
    VARS_234,
    [case(SOL_GE,
          erreur(SOL_LE, M_234_SENS_GE, 'Sens inversé'),
          erreur(']{{eval:p-2}};{{eval:p+2}}[', M_234_STRICT_GE, 'Crochets ouverts'),
          erreur('[{{eval:p-2}};{{p}}]', M_234_MOITIE, 'Morceau oublié'))],
    ['Sur $\\left[0\\,;{{p}}\\right]$, $f$ croît et $f({{eval:p-2}})={{k}}$ : $f(x)\\geqslant {{k}}$ pour'
     ' ${{eval:p-2}}\\leqslant x\\leqslant {{p}}$.',
     'Sur $\\left[{{p}}\\,;{{eval:p+d}}\\right]$, $f$ décroît et $f({{eval:p+2}})={{k}}$ : $f(x)\\geqslant {{k}}$'
     ' pour ${{p}}\\leqslant x\\leqslant {{eval:p+2}}$.',
     '$S=' + col('\\left[{{eval:p-2}}\\,;{{eval:p+2}}\\right]') + '$.'],
    'Autour du maximum, $f$ est au-dessus de ${{k}}$ : entre quelles valeurs de $x$ ?')

SOL_LT = '[0;{{eval:p-2}}[\\cup]{{eval:p+2}};{{eval:p+d}}]'
M_234_LARGE_LT = 'L\'inégalité est stricte : $f({{eval:p-2}})={{k}}$ n\'est pas strictement inférieur à ${{k}}$, donc ${{eval:p-2}}$ et ${{eval:p+2}}$ sont exclus.'
M_234_SENS_LT = ('Tu as donné les $x$ où $f(x)>{{k}}$ : la courbe est sous la hauteur ${{k}}$ près des bornes,'
                 ' pas autour du maximum.')
V234_LT = variation(
    INTRO_234 + 'Résous l\'inéquation $f(x)<{{k}}$ sur $\\left[0\\,;{{eval:p+d}}\\right]$.\n\n$S=?$',
    VARS_234,
    [case(SOL_LT,
          erreur(SOL_LE, M_234_LARGE_LT, 'Crochets fermés'),
          erreur(']{{eval:p-2}};{{eval:p+2}}[', M_234_SENS_LT, 'Sens inversé'),
          erreur('[0;{{eval:p-2}}[', M_234_OUBLI, 'Morceau oublié'))],
    ['$f(x)<{{k}}$ pour $0\\leqslant x<{{eval:p-2}}$ (partie croissante) et pour ${{eval:p+2}}<x\\leqslant {{eval:p+d}}$'
     ' (partie décroissante) ; en ${{eval:p-2}}$ et ${{eval:p+2}}$, $f$ vaut exactement ${{k}}$.',
     '$S=' + col('\\left[0\\,;{{eval:p-2}}\\right[\\cup\\left]{{eval:p+2}}\\,;{{eval:p+d}}\\right]') + '$.'],
    'Les nombres où $f$ vaut exactement ${{k}}$ sont-ils solutions d\'une inégalité stricte ?')

V234_VIDE = variation(
    'Voici le tableau de variation d\'une fonction $f$ continue sur $\\left[0\\,;{{eval:p+d}}\\right]$.\n\n'
    + TAB_234 + '\n\nQuel est l\'ensemble des solutions de l\'inéquation $f(x)\\geqslant {{eval:M+c}}$ sur'
    ' $\\left[0\\,;{{eval:p+d}}\\right]$ ?\n\n'
    + choix('L\'ensemble vide : l\'inéquation n\'a aucune solution.',
            '$\\left[0\\,;{{eval:p+d}}\\right]$, l\'intervalle entier.',
            '$\\left\\{ {{p}}\\right\\}$, là où $f$ atteint son maximum.',
            '$\\left[{{p}}\\,;{{eval:p+d}}\\right]$, où $f$ décroît.'),
    VARS_234 + [var('c', '1..4')], [case('0')],
    ['Le maximum de $f$ sur $\\left[0\\,;{{eval:p+d}}\\right]$ est ${{M}}$, atteint en $x={{p}}$ : pour tout $x$,'
     ' $f(x)\\leqslant {{M}}<{{eval:M+c}}$.',
     'Aucun $x$ ne vérifie $f(x)\\geqslant {{eval:M+c}}$ : $S=' + col('\\varnothing') + '$.'],
    'Quelle est la plus grande valeur prise par $f$ ?')

M_234_FOUR_SENS = 'La température monte avec le temps : elle est sous ${{k}}$ °C au début du chauffage, avant ${{a}}$ min.'
M_234_FOUR_STRICT = 'L\'inégalité est large : à $t={{a}}$, la température vaut exactement ${{k}}$ °C, cet instant convient.'
M_234_FOUR_K = 'Tu as pris la température comme borne : on cherche des durées $t$, et $T(t)={{k}}$ pour $t={{a}}$.'
V234_FOUR = variation(
    'On allume un four à $t=0$. Sa température $T(t)$, en °C, au bout de $t$ minutes, est donnée sur'
    ' $\\left[0\\,;60\\right]$ par ce tableau de variation.\n\n'
    + bloc('variation', 'variable: t', 'domain: 0, 60', '', 'variation: T(t)', '  0: 20, bottom',
           '  60: {{eval:k+40}}, top')
    + '\n\nOn sait de plus que $T({{a}})={{k}}$. Pendant quelle période la température est-elle inférieure ou'
    ' égale à ${{k}}$ °C ? Donne un intervalle de temps (en minutes).\n\n$t\\in ?$',
    [var('n', '10..18'), var('k', 'eval:10*n'), var('a', '5..40')],
    [case('[0;{{a}}]',
          erreur('[{{a}};60]', M_234_FOUR_SENS, 'Sens inversé'),
          erreur('[0;{{a}}[', M_234_FOUR_STRICT, 'Crochet ouvert'),
          erreur('[0;{{k}}]', M_234_FOUR_K, 'Température comme borne'))],
    ['$T$ est croissante sur $\\left[0\\,;60\\right]$ et $T({{a}})={{k}}$.',
     'Donc $T(t)\\leqslant {{k}}$ pour $0\\leqslant t\\leqslant {{a}}$ : $t\\in' + col('\\left[0\\,;{{a}}\\right]')
     + '$.'],
    'La température monte-t-elle ou descend-elle ? À quel instant vaut-elle ${{k}}$ °C ?')

MODELES.append(modele(
    '04-inequation-avec-le-tableau-de-variation', VARIATIONS, 'TCOMP-234',
    'Résoudre f(x) ⩽ k avec le tableau de variation',
    'Tableau de variation donné, f(α) = f(β) = k : f(x) ⩽ k, f(x) ⩾ k, f(x) < k (intervalles) ; k au-dessus du maximum (choix : ∅) ; four, fonction croissante (intervalle)',
    3, [V234_LE, V234_GE, V234_LT, V234_VIDE, V234_FOUR],
    [spec('f ⩽ 2 (p = 4, d = 4)', 0, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2},
          '[0;2]\\cup[6;8]', 'correct'),
     spec('Erreur : sens inversé', 0, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[2;6]', 'incorrect',
          'Tu as donné les $x$ où $f(x)\\geqslant 2$ : la courbe passe sous la hauteur $2$ près des bornes, de part et d\'autre du maximum.'),
     spec('Erreur : morceau oublié', 0, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[0;2]', 'incorrect',
          'Il manque un morceau : après le maximum, $f$ redescend et repasse sous $2$ à partir de $x = 6$.'),
     spec('Erreur : crochets ouverts', 0, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2},
          '[0;2[\\cup]6;8]', 'incorrect',
          'L\'inégalité est large : $f\\left( 2 \\right) = 2$ et $f\\left( 6 \\right) = 2$, ces deux nombres sont solutions.'),
     spec('f ⩾ 2', 1, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[2;6]', 'correct'),
     spec('Erreur : sens inversé', 1, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[0;2]\\cup[6;8]',
          'incorrect'),
     spec('f < 2', 2, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[0;2[\\cup]6;8]', 'correct'),
     spec('Erreur : crochets fermés', 2, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2}, '[0;2]\\cup[6;8]',
          'incorrect'),
     spec('Choix : vide', 3, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2, 'c': 2}, '0', 'correct'),
     spec('Choix : intervalle entier', 3, {'p': 4, 'd': 4, 'm': 2, 'r': 1, 'M': 6, 'k': 2, 'c': 2}, '1',
          'incorrect'),
     spec('Four : [0 ; 25]', 4, {'n': 15, 'k': 150, 'a': 25}, '[0;25]', 'correct'),
     spec('Erreur : sens', 4, {'n': 15, 'k': 150, 'a': 25}, '[25;60]', 'incorrect'),
     spec('Erreur : borne température', 4, {'n': 15, 'k': 150, 'a': 25}, '[0;150]', 'incorrect')],
    delay=120, intervalles=True))

# --- R5, TCOMP-243 : balayage en Python ------------------------------------------------------------

DEPART_BALAYAGE = ['  def balayage(a, pas):', '      x = a', '      while ...:', '          ...',
                   '      return [x, x + pas]']
SOLUTION_BALAYAGE = ['  def balayage(a, pas):', '      x = a', '      while f(x + pas) < 0:',
                     '          x = x + pas', '      return [x, x + pas]']
CONSIGNE_BALAYAGE = (
    'Écris la fonction `balayage(a, pas)`, où $f(a)<0$ : en partant de `x = a`, tant que $f(x+\\text{pas})$ est'
    ' strictement négatif, on avance `x` d\'un pas. La fonction renvoie la liste `[x, x + pas]`, qui encadre la'
    ' solution. Utilise une boucle `while`.\n\n')

V243_CUBE = variation(
    'La fonction $f : x\\mapsto x^3+x-{{c}}$ est continue et strictement croissante sur $\\mathbb{R}$ ; l\'équation'
    ' $f(x)=0$ a une unique solution $\\alpha$.\n\n' + CONSIGNE_BALAYAGE
    + bloc('python-a-ecrire', 'fonction: balayage', 'depart: |', '  def f(x):', '      return x**3 + x - {{c}}', '',
           *DEPART_BALAYAGE, 'solution: |', '  def f(x):', '      return x**3 + x - {{c}}', '', *SOLUTION_BALAYAGE,
           'essais: balayage(0, 0.1) ; balayage(1, 0.01) ; balayage(-1, 0.5) ; balayage(0, 0.001)',
           'exiger: boucle', 'tolérance: 1e-9'),
    [var('c', '3|5|7|11')], [],
    ['La boucle tourne tant que $f$ est encore négative au point suivant : `while f(x + pas) < 0`, et on avance'
     ' d\'un pas : `x = x + pas`.',
     'À la sortie, $f(x)<0\\leqslant f(x+\\text{pas})$ : $f$ change de signe entre `x` et `x + pas`, donc'
     ' $\\alpha$ est dans $\\left[x\\,;x+\\text{pas}\\right]$.'],
    'La boucle doit s\'arrêter dès que $f$ devient positive ou nulle au point suivant.')

V243_EXP = variation(
    'La fonction $f : x\\mapsto e^{x}-{{c}}$ est continue et strictement croissante sur $\\mathbb{R}$ ; l\'équation'
    ' $f(x)=0$ a une unique solution $\\alpha$.\n\n' + CONSIGNE_BALAYAGE
    + bloc('python-a-ecrire', 'fonction: balayage', 'depart: |', '  from math import exp', '', '  def f(x):',
           '      return exp(x) - {{c}}', '', *DEPART_BALAYAGE, 'solution: |', '  from math import exp', '',
           '  def f(x):', '      return exp(x) - {{c}}', '', *SOLUTION_BALAYAGE,
           'essais: balayage(0, 0.1) ; balayage(0, 0.01) ; balayage(-1, 0.5) ; balayage(0, 0.001)',
           'exiger: boucle', 'tolérance: 1e-9'),
    [var('c', '2|3|5|10')], [],
    ['Tant que `f(x + pas) < 0`, la solution est plus loin : `x = x + pas`.',
     'À la sortie, $f$ change de signe entre `x` et `x + pas` : la liste `[x, x + pas]` encadre $\\alpha=\\ln {{c}}$.'],
    'Que doit-on tester pour savoir si la solution est encore plus loin que `x + pas` ?')

PROGRAMME_TROU = bloc('python', 'def balayage(a, pas):', '    x = a', '    while .........:',
                      '        x = x + pas', '    return [x, x + pas]')
V243_CONDITION = variation(
    'La fonction $f$ est continue et strictement croissante sur $\\mathbb{R}$, et $f(a)<0$. On veut un'
    ' encadrement d\'amplitude `pas` de la solution de $f(x)=0$ par balayage.\n\n' + PROGRAMME_TROU
    + '\n\nQuelle condition faut-il écrire après `while` ?\n\n'
    + choix('`f(x + pas) < 0`', '`f(x) > 0`', '`f(x + pas) > 0`', '`x < pas`'),
    [], [case('0')],
    ['On avance tant que la solution est plus loin que `x + pas`, c\'est-à-dire tant que $f(x+\\text{pas})<0$ :'
     ' $f$ est croissante et négative avant la solution.',
     'La condition est ' + '`f(x + pas) < 0`' + ' ; avec `f(x) > 0`, la boucle ne tournerait jamais, car $f(a)<0$.'],
    'Avant la solution, $f$ est négative ; la boucle doit continuer tant que le point suivant est encore avant la solution.')

M_243_DECALE = ('La boucle s\'arrête dès que $f(x+0{,}1)\\geqslant 0$ : `x` est la dernière valeur où $f$ est'
                ' encore négative, pas la première où elle est positive.')
M_243_PAS = 'Le pas vaut $0{,}1$ : `x` avance de $0{,}1$ en $0{,}1$, les bornes ont un seul chiffre après la virgule.'
M_243_ENTIER = 'Le pas vaut $0{,}1$, pas $1$ : `x` avance de dixième en dixième.'
V243_SORTIE = variation(
    'On considère la fonction $f : x\\mapsto x^2-{{c}}$, croissante sur $\\left[0\\,;+\\infty\\right[$, et ce'
    ' programme.\n\n'
    + bloc('python', 'def f(x):', '    return x**2 - {{c}}', '', 'def balayage(a, pas):', '    x = a',
           '    while f(x + pas) < 0:', '        x = x + pas', '    return [x, x + pas]')
    + '\n\nQue renvoie `balayage(1, 0.1)` ? (On ne tient pas compte des arrondis de l\'ordinateur.)\n\n'
    'Le programme renvoie la liste `[x, x + pas]` avec $x=?$ et $x+0{,}1=?$.',
    [var('c', '2|3|5|6|7')],
    [case('{{eval:floor(10*sqrt(c))/10;d}}',
          erreur('{{eval:(floor(10*sqrt(c))+1)/10;d}}', M_243_DECALE, 'Décalé d\'un pas'),
          erreur('{{eval:floor(100*sqrt(c))/100;d}}', M_243_PAS, 'Pas de 0,01'),
          erreur('{{eval:floor(sqrt(c));d}}', M_243_ENTIER, 'Partie entière')),
     case('{{eval:(floor(10*sqrt(c))+1)/10;d}}',
          erreur('{{eval:(floor(10*sqrt(c))+2)/10;d}}', M_243_DECALE, 'Décalé d\'un pas'),
          erreur('{{eval:(floor(100*sqrt(c))+1)/100;d}}', M_243_PAS, 'Pas de 0,01'),
          erreur('{{eval:floor(sqrt(c))+1;d}}', M_243_ENTIER, 'Partie entière'))],
    ['La solution positive de $x^2={{c}}$ est $\\sqrt{ {{c}} }\\approx {{eval:floor(1000*sqrt(c))/1000;d}}$.',
     'En partant de $1$ au pas de $0{,}1$, la boucle s\'arrête au dernier `x` tel que $f(x+0{,}1)$ est positif :'
     ' le programme renvoie $' + col('\\left[{{eval:floor(10*sqrt(c))/10;d}}\\,;{{eval:(floor(10*sqrt(c))+1)/10;d}}\\right]')
     + '$.'],
    'La boucle s\'arrête juste avant que $x+0{,}1$ ne dépasse la solution $\\sqrt{ {{c}} }$.')

MODELES.append(modele(
    '05-programmer-le-balayage', ENCADREMENT, 'TCOMP-243',
    'Programmer la méthode de balayage en Python',
    'Balayage d\'une fonction croissante : écrire balayage(a, pas) pour x³ + x − c et eˣ − c (Python à écrire), condition du while (choix), sortie de balayage(1, 0.1) pour x² − c (cases)',
    4, [V243_CUBE, V243_EXP, V243_CONDITION, V243_SORTIE],
    [spec('Programme Python (compté juste d\'office)', 0, {'c': 3}, '', 'correct'),
     spec('Programme Python (compté juste d\'office)', 1, {'c': 2}, '', 'correct'),
     spec('Choix : f(x + pas) < 0', 2, {}, '0', 'correct'),
     spec('Choix : f(x) > 0', 2, {}, '1', 'incorrect'),
     spec('c = 3 : [1,7 ; 1,8]', 3, {'c': 3}, ['1{,}7', '1{,}8'], 'correct'),
     spec('Erreur : décalé', 3, {'c': 3}, ['1{,}8', '1{,}9'], 'incorrect', M_243_DECALE),
     spec('Erreur : pas 0,01', 3, {'c': 3}, ['1{,}73', '1{,}74'], 'incorrect', M_243_PAS),
     spec('Erreur : entiers', 3, {'c': 3}, ['1', '2'], 'incorrect', M_243_ENTIER)],
    delay=180))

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
