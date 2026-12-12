"""Écrit les 8 modèles du lot 8 « lois à densité » des maths complémentaires de Terminale dans
scripts/questions/tcomp-8-lois-a-densite/.

Phase 0 validée par David le 2026-12-12 (« je valide », § 16 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                   | Niveau |
| D1 | TCOMP-308 | Probabilités > Autres lois > densité et aire            | 1      |
| D2 | TCOMP-309 | Probabilités > Autres lois > fonction de répartition    | 2      |
| D3 | TCOMP-310 | Probabilités > Autres lois > espérance et variance      | 2      |
| D4 | TCOMP-371 | Probabilités > Autres lois > espérance et variance      | 3      |
| D5 | TCOMP-311 | Probabilités > Autres lois > loi uniforme continue      | 1      |
| D6 | TCOMP-374 | Probabilités > Autres lois > loi uniforme continue      | 2      |
| D7 | TCOMP-312 | Probabilités > Autres lois > loi exponentielle          | 2      |
| D8 | TCOMP-375 | Probabilités > Autres lois > loi exponentielle          | 3      |

Décisions : L34 un modèle par point ; L35 D1 = cours et choix d'une densité à aires lisibles, sans
intégrale ni constante k (314) ; L36 D3, D4 : l'intégrale écrite, pas calculée (316), variance par sa
définition ; L37 D6 : (b − a)²/12, retrouvée sur [0 ; 1] ; L38 D7, D8 : aucun décimal dans les
messages, F obtenue par l'intégrale, P(X > t) = e^{−λt}, autres probabilités à 315.
Voisins à ne pas répéter : 6b26aba3 (370), 3cfcc718 (314), c6b5894c et 89e16891 (315), df88eea9 (316),
d9ac0141 (372), 441d7ed2 (373), 63ee5d66 (376), 88202a40 (313).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-8-lois-a-densite.py scripts/questions/tcomp-8-lois-a-densite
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


MODELES = []
DENSITE = 'Probabilités > Autres lois > densité et aire'
REPARTITION = 'Probabilités > Autres lois > fonction de répartition'
ESP_VAR = 'Probabilités > Autres lois > espérance et variance'
UNIFORME = 'Probabilités > Autres lois > loi uniforme continue'
EXPO = 'Probabilités > Autres lois > loi exponentielle'
INT = '\\displaystyle\\int'
DX = '\\,\\mathrm{d}x'
DT = '\\,\\mathrm{d}t'

# --- D1, TCOMP-308 : notion de loi à densité ------------------------------------------------------

V308_CONTINUE = variation(
    'Laquelle de ces variables aléatoires se modélise par une **loi à densité** ?\n\n'
    + choix('{{if:t==1|La durée d\'attente à un guichet, en minutes.|La taille d\'un nouveau-né, en centimètres.}}',
            'Le nombre de clients qui attendent au guichet.',
            'Le nombre de $6$ obtenus en dix lancers d\'un dé.',
            'Le rang du premier pile quand on lance une pièce.'),
    [var('t', '0..1')], [case('0')],
    ['Une loi à densité modélise une grandeur qui peut prendre **toutes les valeurs** d\'un intervalle : une durée,'
     ' une longueur, une masse.',
     'Les trois autres variables comptent quelque chose (valeurs entières) : leurs lois sont discrètes. La bonne'
     ' réponse est ' + '$' + col('\\text{{{if:t==1|la durée d\'attente|la taille}}}') + '$.'],
    'Quelle variable peut prendre n\'importe quelle valeur d\'un intervalle, et pas seulement des entiers ?')

V308_DEFINITION = variation(
    'Une fonction $f$ définie sur un intervalle $[a\\,;b]$ est une **densité de probabilité** sur $[a\\,;b]$'
    ' lorsque :\n\n'
    + choix('$f$ est continue et positive sur $[a\\,;b]$, et l\'aire sous sa courbe entre $a$ et $b$ vaut $1$.',
            '$f$ est croissante sur $[a\\,;b]$ et $f(b)=1$.',
            '$f$ prend toutes ses valeurs entre $0$ et $1$.',
            'L\'aire entre sa courbe et l\'axe des abscisses vaut $1$, même si $f$ prend des valeurs négatives.'),
    [], [case('0')],
    ['Une probabilité est positive et la probabilité totale vaut $1$.',
     'D\'où la définition : ' + '$' + col('f\\text{ continue, positive, d\'aire totale }1') + '$ sur $[a\\,;b]$.'
     ' Une densité peut dépasser $1$ : seule l\'aire compte.'],
    'Une probabilité peut-elle être négative ? Que vaut la probabilité de l\'univers tout entier ?')

V308_PONCTUELLE = variation(
    'La variable aléatoire $X$ suit une loi à densité sur $[0\\,;{{b}}]$.\n\nQue vaut $P(X={{c}})$ ?\n\n'
    + choix('$0$', '$f({{c}})$, la valeur de la densité en ${{c}}$.', '$\\dfrac{1}{ {{b}} }$',
            'On ne peut pas le savoir sans la densité.'),
    [var('b', '4..10'), var('c', '1..3')], [case('0')],
    ['$P(X={{c}})=P({{c}}\\leqslant X\\leqslant {{c}})$ : c\'est l\'aire sous la courbe entre ${{c}}$ et ${{c}}$.',
     'Un domaine de largeur nulle a une aire nulle : $P(X={{c}})=' + col('0') + '$. Pour une loi à densité, la'
     ' probabilité d\'une valeur isolée est toujours nulle.'],
    'Avec une densité, une probabilité est une aire. Quelle est l\'aire d\'un domaine de largeur nulle ?')


# Formes : 0 = densité (rectangle 2 × 0,5), 1 = rectangle 3 × 0,5 (aire 1,5), 2 = triangle (aire 0,5).
# La courbe C_j (j = 1, 2, 3) reçoit la forme (j − 1 − r) modulo 3 : la bonne courbe est C_{r+1}.
FORMES = ['0.5 sur [0 ; 2]', '0.5 sur [0 ; 3]', '0.25*x sur [0 ; 2]']


def forme_de(j):
    """Expression de la courbe C_j selon r (bonne courbe : C_{r+1})."""
    f = [FORMES[(j - 1 - r) % 3] for r in range(3)]
    return '{{if:r==0|' + f[0] + '|{{if:r==1|' + f[1] + '|' + f[2] + '}}}}'


def courbe_c(j, nom_f, couleur):
    return bloc('courbe', 'x: -0.5 ; 5', 'y: -0.1 ; 1.1', 'grille: 1 ; 0.25',
                nom_f + '(x) = ' + forme_de(j) + '   ' + couleur + '   nom=C_' + str(j),
                'taille: petite', 'description: Courbe C_' + str(j) + ', rectangle ou triangle.')


V308_COURBES = variation(
    'Voici trois fonctions, chacune nulle en dehors de l\'intervalle où elle est tracée.\n\n'
    + courbe_c(1, 'f', 'bleu') + '\n\n' + courbe_c(2, 'g', 'rouge') + '\n\n' + courbe_c(3, 'h', 'vert')
    + '\n\nLaquelle est une densité de probabilité ?\n\n'
    + choix('$C_{ {{eval:r+1}} }$', '{{if:r==0|$C_2$|{{if:r==1|$C_3$|$C_1$}}}}',
            '{{if:r==0|$C_3$|{{if:r==1|$C_1$|$C_2$}}}}', 'Aucune des trois.'),
    [var('r', '0..2')], [case('0')],
    ['Les trois fonctions sont positives : on compare les aires sous les courbes.',
     'Rectangle $2\\times0{,}5=1$ ; rectangle $3\\times0{,}5=1{,}5$ ; triangle $\\dfrac{2\\times0{,}5}{2}=0{,}5$.'
     ' Seule ' + '$' + col('C_{ {{eval:r+1}} }') + '$, le rectangle de largeur $2$, a une aire égale à $1$.'],
    'Calcule l\'aire sous chaque courbe : rectangle (largeur × hauteur) ou triangle.')

MODELES.append(modele(
    '01-notion-de-densite', DENSITE, 'TCOMP-308',
    'Cours : qu\'est-ce qu\'une loi à densité ?',
    'Grandeur continue (choix), définition d\'une densité (choix), P(X = c) = 0 (choix), quelle courbe est une densité ? aires lues sur la grille (choix)',
    1, [V308_CONTINUE, V308_DEFINITION, V308_PONCTUELLE, V308_COURBES],
    [spec('Choix : durée', 0, {'t': 1}, '0', 'correct'),
     spec('Choix : nombre de clients', 0, {'t': 1}, '1', 'incorrect'),
     spec('Choix : définition', 1, {}, '0', 'correct'),
     spec('Choix : valeurs entre 0 et 1', 1, {}, '2', 'incorrect'),
     spec('Choix : 0', 2, {'b': 5, 'c': 2}, '0', 'correct'),
     spec('Choix : f(c)', 2, {'b': 5, 'c': 2}, '1', 'incorrect'),
     spec('Choix : bonne courbe (r = 0)', 3, {'r': 0}, '0', 'correct'),
     spec('Choix : bonne courbe (r = 2)', 3, {'r': 2}, '0', 'correct'),
     spec('Choix : autre courbe (r = 1)', 3, {'r': 1}, '1', 'incorrect')]))

# --- D2, TCOMP-309 : fonction de répartition --------------------------------------------------------

V309_DEFINITION = variation(
    'La variable aléatoire $X$ suit une loi à densité. Sa **fonction de répartition** $F$ est définie, pour tout'
    ' réel $x$, par :\n\n'
    + choix('$F(x)=P(X\\leqslant x)$', '$F(x)=P(X=x)$', '$F(x)=P(X\\geqslant x)$', '$F(x)=f(x)$, la densité en $x$'),
    [], [case('0')],
    ['La fonction de répartition « cumule » la probabilité jusqu\'à $x$.',
     '$F(x)=' + col('P(X\\leqslant x)') + '$ : c\'est l\'aire sous la densité, à gauche de $x$.'],
    '« Répartition » : quelle part de la probabilité se trouve avant $x$ ?')

V309_AIRE = variation(
    'La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\\,;{{a}}]$ par'
    ' $f(x)=\\dfrac{2x}{ {{eval:a^2}} }$, représentée ci-dessous. On note $F$ sa fonction de répartition.\n\n'
    + bloc('courbe', 'x: -0.5 ; {{eval:a+1}}', 'y: -0.1 ; {{eval:2/a+0.2;d}}', 'grille: 1 ; {{eval:1/(2*a);d}}',
           'f(x) = 2*x/{{eval:a^2}} sur [0 ; {{a}}]   bleu   nom=C_f', 'aire: f ; 0 ; {{t}}', 'taille: moyenne',
           'description: Densité triangulaire croissante sur [0 ; {{a}}], aire coloriée entre 0 et {{t}}.')
    + '\n\nQue représente l\'aire coloriée ?\n\n'
    + choix('$F({{t}})$', '$P(X\\geqslant {{t}})$', '$f({{t}})$', '$P(X={{t}})$'),
    [var('a', '2|4|5'), var('t', '1..3')], [case('0')],
    ['L\'aire sous la densité entre $0$ et ${{t}}$ vaut $P(0\\leqslant X\\leqslant {{t}})=P(X\\leqslant {{t}})$,'
     ' car $X$ ne prend pas de valeur négative.',
     'C\'est donc $' + col('F({{t}})') + '$, la fonction de répartition en ${{t}}$.'],
    'L\'aire coloriée est-elle à gauche ou à droite de ${{t}}$ ?',
    conditions=['t < a'])

M_FB_SOMME = 'On ne fait pas la somme : $P(s < X \\leqslant t)$ est l\'aire entre les deux, c\'est-à-dire la différence $F\\left( t \\right) - F\\left( s \\right)$.'
M_FB_UN = 'Tu as donné une seule valeur de $F$ : $P(s < X \\leqslant t)$ s\'obtient par la différence $F\\left( t \\right) - F\\left( s \\right)$.'
M_FB_INV = 'Une probabilité est positive : c\'est $F\\left( t \\right) - F\\left( s \\right)$, la plus grande valeur moins la plus petite.'
V309_ECART = variation(
    'La variable aléatoire $X$ suit une loi à densité, de fonction de répartition $F$. On sait que'
    ' $F({{s}})={{eval:u/100;d}}$ et $F({{t}})={{eval:v/100;d}}$.\n\nCalcule $P({{s}}<X\\leqslant {{t}})$.'
    '\n\n$P({{s}}<X\\leqslant {{t}})=?$',
    [var('s', '1..4'), var('t', 'eval:s+3'), var('u', '10..40'), var('v', '55..90')],
    [case('{{eval:(v-u)/100;d}}',
          erreur('{{eval:(v+u)/100;d}}', M_FB_SOMME, 'Somme'),
          erreur('{{eval:v/100;d}}', M_FB_UN, 'F(t) seul'),
          erreur('{{eval:(u-v)/100;d}}', M_FB_INV, 'F(s) − F(t)'))],
    ['$P({{s}}<X\\leqslant {{t}})=P(X\\leqslant {{t}})-P(X\\leqslant {{s}})=F({{t}})-F({{s}})$.',
     '$P({{s}}<X\\leqslant {{t}})={{eval:v/100;d}}-{{eval:u/100;d}}=' + col('{{eval:(v-u)/100;d}}') + '$.'],
    'L\'aire entre ${{s}}$ et ${{t}}$, c\'est l\'aire à gauche de ${{t}}$ moins l\'aire à gauche de ${{s}}$.')

M_FC_F = 'Tu as donné $F(t) = P(X \\leqslant t)$ : on cherche l\'évènement contraire, $P \\left( X > t \\right) = 1 - F\\left( t \\right)$.'
V309_CONTRAIRE = variation(
    'La variable aléatoire $X$ suit une loi à densité, de fonction de répartition $F$, avec'
    ' $F({{t}})={{eval:u/100;d}}$.\n\nCalcule $P(X>{{t}})$.\n\n$P(X>{{t}})=?$',
    [var('t', '1..9'), var('u', '15..85')],
    [case('{{eval:1-u/100;d}}', erreur('{{eval:u/100;d}}', M_FC_F, 'F(t)'))],
    ['$\\{X>{{t}}\\}$ est l\'évènement contraire de $\\{X\\leqslant {{t}}\\}$.',
     '$P(X>{{t}})=1-F({{t}})=1-{{eval:u/100;d}}=' + col('{{eval:1-u/100;d}}') + '$.'],
    'Quel est l\'évènement contraire de $\\{X>{{t}}\\}$ ?',
    conditions=['u != 50'])

V309_VARIATIONS = variation(
    'La variable aléatoire $X$ suit une loi à densité sur $[a\\,;b]$, de fonction de répartition $F$.\n\n'
    'Que peut-on dire de $F$ sur $[a\\,;b]$ ?\n\n'
    + choix('$F$ est croissante, de $F(a)=0$ à $F(b)=1$.',
            '$F$ est décroissante, de $F(a)=1$ à $F(b)=0$.',
            '$F$ peut dépasser $1$ si la densité dépasse $1$.',
            '$F$ a les mêmes variations que la densité $f$.'),
    [], [case('0')],
    ['Quand $x$ augmente, l\'aire à gauche de $x$ augmente : $F$ est croissante.',
     'À gauche de $a$, aucune aire : $F(a)=0$ ; jusqu\'à $b$, toute l\'aire : $F(b)=1$. Donc '
     + '$' + col('F\\text{ croît de }0\\text{ à }1') + '$, et une probabilité ne dépasse jamais $1$.'],
    'Que devient l\'aire à gauche de $x$ quand $x$ avance vers $b$ ?')

MODELES.append(modele(
    '02-fonction-de-repartition', REPARTITION, 'TCOMP-309',
    'La fonction de répartition F(x) = P(X ⩽ x)',
    'Définition (choix), aire coloriée = F(t) (choix), P(s < X ⩽ t) = F(t) − F(s) (case), P(X > t) = 1 − F(t) (case), F croît de 0 à 1 (choix)',
    2, [V309_DEFINITION, V309_AIRE, V309_ECART, V309_CONTRAIRE, V309_VARIATIONS],
    [spec('Choix : P(X ⩽ x)', 0, {}, '0', 'correct'),
     spec('Choix : P(X = x)', 0, {}, '1', 'incorrect'),
     spec('Choix : F(t)', 1, {'a': 4, 't': 2}, '0', 'correct'),
     spec('Choix : P(X ⩾ t)', 1, {'a': 4, 't': 2}, '1', 'incorrect'),
     spec('0,8 − 0,25 = 0,55', 2, {'s': 2, 't': 5, 'u': 25, 'v': 80}, '0{,}55', 'correct'),
     spec('Erreur : somme', 2, {'s': 2, 't': 5, 'u': 25, 'v': 80}, '1{,}05', 'incorrect', M_FB_SOMME),
     spec('Erreur : F(t) seul', 2, {'s': 2, 't': 5, 'u': 25, 'v': 80}, '0{,}8', 'incorrect', M_FB_UN),
     spec('Erreur : négatif', 2, {'s': 2, 't': 5, 'u': 25, 'v': 80}, '-0{,}55', 'incorrect', M_FB_INV),
     spec('1 − 0,3 = 0,7', 3, {'t': 4, 'u': 30}, '0{,}7', 'correct'),
     spec('Erreur : F(t)', 3, {'t': 4, 'u': 30}, '0{,}3', 'incorrect', M_FC_F),
     spec('Choix : croissante', 4, {}, '0', 'correct'),
     spec('Choix : décroissante', 4, {}, '1', 'incorrect')]))

# --- D3, TCOMP-310 : espérance, expression intégrale -----------------------------------------------

V310_FORMULE = variation(
    'La variable aléatoire $X$ a pour densité une fonction $f$ sur $[a\\,;b]$. Son espérance est :\n\n'
    + choix('$E(X)=' + INT + '_a^b x\\,f(x)' + DX + '$',
            '$E(X)=' + INT + '_a^b f(x)' + DX + '$',
            '$E(X)=' + INT + '_a^b x' + DX + '$',
            '$E(X)=\\dfrac{a+b}{2}$, quelle que soit la densité'),
    [], [case('0')],
    ['Pour une loi discrète, $E(X)=\\sum x_i\\,p_i$ : chaque valeur est pondérée par sa probabilité.',
     'Pour une loi à densité, la somme devient une intégrale et $p_i$ devient $f(x)\\,\\mathrm{d}x$ : $E(X)='
     + col(INT + '_a^b x\\,f(x)' + DX) + '$. L\'intégrale de $f$ seule vaut $1$.'],
    'Pense à la formule $E(X)=\\sum x_i\\,p_i$ d\'une loi discrète : par quoi remplace-t-on $p_i$ ?')

M_EI_F = 'Tu as écrit la densité seule : dans l\'espérance, on intègre $x f\\left( x \\right)$, il manque le facteur $x$.'
M_EI_X = 'Tu as oublié la densité : on intègre $x f\\left( x \\right)$, pas $x$ seul.'
V310_INTEGRANDE = variation(
    'La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\\,;1]$ par'
    ' $f(x)={{eval:n+1}}x^{ {{n}} }$.\n\nComplète l\'écriture de son espérance (on ne demande pas de la'
    ' calculer).\n\n$E(X)=' + INT + '_0^1\\,?' + DX + '$',
    [var('n', '1..4')],
    [case('{{eval:n+1}}x^{ {{eval:n+1}} }',
          erreur('{{eval:n+1}}x^{ {{n}} }', M_EI_F, 'f seule'),
          erreur('x', M_EI_X, 'x seul'))],
    ['$E(X)=' + INT + '_0^1 x\\,f(x)' + DX + '$, avec $x\\,f(x)=x\\times{{eval:n+1}}x^{ {{n}} }$.',
     '$E(X)=' + INT + '_0^1 ' + col('{{eval:n+1}}x^{ {{eval:n+1}} }') + DX + '$.'],
    'Que faut-il intégrer pour obtenir l\'espérance : $f(x)$, ou autre chose ?')

V310_ANALOGIE = variation(
    'Dans la formule $E(X)=' + INT + '_a^b x\\,f(x)' + DX + '$ d\'une loi à densité, on retrouve celle d\'une'
    ' loi discrète de valeurs $x_i$ et de probabilités $p_i$. Laquelle ?\n\n'
    + choix('$E(X)=\\sum x_i\\,p_i$', '$\\sum p_i=1$', '$E(X)=\\dfrac{\\sum x_i}{n}$', '$V(X)=\\sum p_i\\,(x_i-E(X))^2$'),
    [], [case('0')],
    ['Les valeurs $x_i$ deviennent la variable $x$, les probabilités $p_i$ deviennent $f(x)\\,\\mathrm{d}x$.',
     'La somme devient une intégrale : on retrouve $' + col('E(X)=\\sum x_i\\,p_i') + '$.'],
    'Dans les deux formules, chaque valeur est multipliée par… ?')

V310_INFINI = variation(
    'La variable aléatoire $X$ a pour densité une fonction $f$ définie sur $[0\\,;+\\infty[$.\n\n'
    'Comment s\'écrit son espérance ?\n\n'
    + choix('$E(X)=\\lim\\limits_{x\\to+\\infty}' + INT + '_0^x t\\,f(t)' + DT + '$',
            '$E(X)=' + INT + '_0^1 t\\,f(t)' + DT + '$',
            '$E(X)=\\lim\\limits_{x\\to+\\infty}x\\,f(x)$',
            '$E(X)=\\lim\\limits_{x\\to+\\infty}' + INT + '_0^x f(t)' + DT + '$'),
    [], [case('0')],
    ['Sur $[0\\,;x]$, l\'espérance s\'écrirait $' + INT + '_0^x t\\,f(t)' + DT + '$.',
     'Sur $[0\\,;+\\infty[$, on fait tendre $x$ vers $+\\infty$ : $E(X)='
     + col('\\lim\\limits_{x\\to+\\infty}' + INT + '_0^x t\\,f(t)' + DT) + '$. La limite de $'
     + INT + '_0^x f(t)' + DT + '$ vaut $1$, ce n\'est pas l\'espérance.'],
    'On ne sait intégrer que sur un segment $[0\\,;x]$ : que fait-on ensuite de $x$ ?')

MODELES.append(modele(
    '03-esperance-expression-integrale', ESP_VAR, 'TCOMP-310',
    'L\'espérance d\'une loi à densité s\'écrit ∫ x f(x) dx',
    'Formule (choix), intégrande x f(x) à écrire (case), analogie avec Σ xᵢ pᵢ (choix), densité sur [0 ; +∞[ : limite de ∫₀ˣ t f(t) dt (choix) ; aucun calcul',
    2, [V310_FORMULE, V310_INTEGRANDE, V310_ANALOGIE, V310_INFINI],
    [spec('Choix : ∫ x f(x) dx', 0, {}, '0', 'correct'),
     spec('Choix : ∫ f(x) dx', 0, {}, '1', 'incorrect'),
     spec('n = 2 : 3x³', 1, {'n': 2}, '3x^3', 'correct'),
     spec('n = 2 : x × 3x²', 1, {'n': 2}, 'x\\times3x^2', 'correct'),
     spec('Erreur : f seule', 1, {'n': 2}, '3x^2', 'incorrect', M_EI_F),
     spec('Erreur : x seul', 1, {'n': 2}, 'x', 'incorrect', M_EI_X),
     spec('Choix : Σ xᵢ pᵢ', 2, {}, '0', 'correct'),
     spec('Choix : Σ pᵢ = 1', 2, {}, '1', 'incorrect'),
     spec('Choix : limite de ∫ t f(t)', 3, {}, '0', 'correct'),
     spec('Choix : limite de ∫ f(t)', 3, {}, '3', 'incorrect')],
    options={'constraints': {'form': 'off', 'products': 'off'}}))

# --- D4, TCOMP-371 : variance, expression intégrale ------------------------------------------------

V371_FORMULE = variation(
    'La variable aléatoire $X$ a pour densité une fonction $f$ sur $[a\\,;b]$, et pour espérance $E(X)$. Sa'
    ' variance est :\n\n'
    + choix('$V(X)=' + INT + '_a^b \\left(x-E(X)\\right)^2 f(x)' + DX + '$',
            '$V(X)=' + INT + '_a^b \\left(x-E(X)\\right) f(x)' + DX + '$',
            '$V(X)=' + INT + '_a^b \\left(x-E(X)\\right)^2' + DX + '$',
            '$V(X)=\\left(' + INT + '_a^b x\\,f(x)' + DX + '\\right)^2$'),
    [], [case('0')],
    ['La variance est la moyenne des carrés des écarts à l\'espérance, $(x-E(X))^2$, pondérés par la densité.',
     '$V(X)=' + col(INT + '_a^b \\left(x-E(X)\\right)^2 f(x)' + DX) + '$. Sans le carré, l\'intégrale vaut $0$.'],
    'Pour une loi discrète, $V(X)=\\sum p_i\\,(x_i-E(X))^2$. Que deviennent $p_i$ et la somme ?')

M_VI_CARRE = 'Il manque le carré : la variance mesure les écarts $\\left( x - E\\left( X \\right) \\right)^2$, toujours positifs.'
M_VI_F = 'Tu as oublié la densité : chaque écart au carré est pondéré par $f\\left( x \\right)$.'
V371_INTEGRANDE = variation(
    'La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\\,;{{a}}]$ par'
    ' $f(x)=\\dfrac{2x}{ {{eval:a^2}} }$, et son espérance vaut $E(X)={{eval:2*a/3}}$.\n\n'
    'Complète l\'écriture de sa variance (on ne demande pas de la calculer).\n\n'
    '$V(X)=' + INT + '_0^{ {{a}} }\\,?' + DX + '$',
    [var('a', '3|6')],
    [case('\\left(x-{{eval:2*a/3}}\\right)^2\\times\\dfrac{2x}{ {{eval:a^2}} }',
          erreur('\\left(x-{{eval:2*a/3}}\\right)\\times\\dfrac{2x}{ {{eval:a^2}} }', M_VI_CARRE, 'Sans carré'),
          erreur('\\left(x-{{eval:2*a/3}}\\right)^2', M_VI_F, 'Sans densité'))],
    ['$V(X)=' + INT + '_0^{ {{a}} } \\left(x-E(X)\\right)^2 f(x)' + DX + '$ avec $E(X)={{eval:2*a/3}}$.',
     '$V(X)=' + INT + '_0^{ {{a}} } ' + col('\\left(x-{{eval:2*a/3}}\\right)^2\\times\\dfrac{2x}{ {{eval:a^2}} }')
     + DX + '$.'],
    'La variance intègre l\'écart à l\'espérance, élevé au carré, multiplié par… ?')

M_SV_CARRE = 'Tu as élevé la variance au carré : l\'écart type est sa racine carrée, $\\sigma = \\sqrt{V}$.'
M_SV_V = 'Tu as donné la variance : l\'écart type est sa racine carrée.'
V371_ECART_TYPE = variation(
    'La variable aléatoire $X$ suit une loi à densité, de variance $V(X)={{m}}$.\n\n'
    'Donne la valeur exacte de son écart type $\\sigma(X)$.\n\n$\\sigma(X)=?$',
    [var('m', '2|3|5|6|7|10|11|13')],
    [case('\\sqrt{ {{m}} }',
          erreur('{{eval:m^2}}', M_SV_CARRE, 'V²'),
          erreur('{{m}}', M_SV_V, 'V'))],
    ['L\'écart type est la racine carrée de la variance : $\\sigma(X)=\\sqrt{V(X)}$.',
     '$\\sigma(X)=' + col('\\sqrt{ {{m}} }') + '$.'],
    'Quel lien y a-t-il entre l\'écart type et la variance ?')

V371_ANALOGIE = variation(
    'Dans la formule $V(X)=' + INT + '_a^b \\left(x-E(X)\\right)^2 f(x)' + DX + '$ d\'une loi à densité, on'
    ' retrouve celle d\'une loi discrète de valeurs $x_i$ et de probabilités $p_i$. Laquelle ?\n\n'
    + choix('$V(X)=\\sum p_i\\,(x_i-E(X))^2$', '$V(X)=\\sum p_i\\,(x_i-E(X))$', '$E(X)=\\sum x_i\\,p_i$',
            '$V(X)=\\sum (x_i-E(X))^2$'),
    [], [case('0')],
    ['Les valeurs $x_i$ deviennent $x$, les probabilités $p_i$ deviennent $f(x)\\,\\mathrm{d}x$, la somme devient'
     ' une intégrale.',
     'On retrouve $' + col('V(X)=\\sum p_i\\,(x_i-E(X))^2') + '$ : la moyenne des carrés des écarts.'],
    'Cherche une formule de variance où chaque écart au carré est pondéré par sa probabilité.')

MODELES.append(modele(
    '04-variance-expression-integrale', ESP_VAR, 'TCOMP-371',
    'La variance d\'une loi à densité s\'écrit ∫ (x − E)² f(x) dx',
    'Formule (choix), intégrande (x − E)² f(x) à écrire (case), écart type = √V (case), analogie avec Σ pᵢ(xᵢ − E)² (choix) ; aucun calcul d\'intégrale',
    3, [V371_FORMULE, V371_INTEGRANDE, V371_ECART_TYPE, V371_ANALOGIE],
    [spec('Choix : définition', 0, {}, '0', 'correct'),
     spec('Choix : sans carré', 0, {}, '1', 'incorrect'),
     spec('a = 3 : (x − 2)² × 2x/9', 1, {'a': 3}, '\\left(x-2\\right)^2\\times\\dfrac{2x}{9}', 'correct'),
     spec('a = 3 : 2x/9 × (x − 2)²', 1, {'a': 3}, '\\dfrac{2x}{9}\\left(x-2\\right)^2', 'correct'),
     spec('a = 6 : (x − 4)² × x/18', 1, {'a': 6}, '\\left(x-4\\right)^2\\times\\dfrac{x}{18}', 'correct'),
     spec('Erreur : sans carré', 1, {'a': 3}, '\\left(x-2\\right)\\times\\dfrac{2x}{9}', 'incorrect', M_VI_CARRE),
     spec('Erreur : sans densité', 1, {'a': 3}, '\\left(x-2\\right)^2', 'incorrect', M_VI_F),
     spec('σ = √5', 2, {'m': 5}, '\\sqrt{5}', 'correct'),
     spec('Erreur : 25', 2, {'m': 5}, '25', 'incorrect', M_SV_CARRE),
     spec('Erreur : 5', 2, {'m': 5}, '5', 'incorrect', M_SV_V),
     spec('Choix : Σ pᵢ (xᵢ − E)²', 3, {}, '0', 'correct'),
     spec('Choix : sans pᵢ', 3, {}, '3', 'incorrect')],
    delay=90, options={'constraints': {'form': 'off', 'products': 'off'}}))

# --- D5, TCOMP-311 : densité de la loi uniforme -----------------------------------------------------

M_U1_DEMI = 'Un demi est l\'espérance de la loi uniforme sur $\\left[ 0 ; 1 \\right]$ : la densité, elle, est constante, de hauteur telle que l\'aire du carré vaut $1$.'
V311_ZERO_UN = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[0\\,;1]$, de densité $f$ constante sur $[0\\,;1]$.\n\n'
    'Que vaut $f(x)$ pour $x$ dans $[0\\,;1]$ ?\n\n$f(x)=?$',
    [],
    [case('1', erreur('\\frac{1}{2}', M_U1_DEMI, '1/2'))],
    ['L\'aire sous la densité vaut $1$ : c\'est un rectangle de largeur $1$ et de hauteur $f(x)$.',
     '$1\\times f(x)=1$, donc $f(x)=' + col('1') + '$ sur $[0\\,;1]$.'],
    'L\'aire sous la densité est un rectangle de largeur $1$ : quelle hauteur lui donne une aire égale à $1$ ?')

M_UA_INV = 'Tu as donné la longueur de l\'intervalle : la hauteur du rectangle est son inverse, pour que l\'aire vaille $1$.'
M_UA_B = 'La largeur du rectangle est la longueur de l\'intervalle, $b - a$, pas $b$ seul.'
M_UA_SOMME = 'La largeur du rectangle est $b - a$, la différence des bornes, pas leur somme.'
V311_AB = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[{{a}}\\,;{{eval:a+l}}]$.\n\n'
    'Que vaut sa densité $f(x)$ pour $x$ dans $[{{a}}\\,;{{eval:a+l}}]$ ?\n\n$f(x)=?$',
    [var('a', '1..6'), var('l', '2|4|5|8|10')],
    [case('\\frac{1}{ {{l}} }',
          erreur('{{l}}', M_UA_INV, 'Longueur'),
          erreur('\\frac{1}{ {{eval:a+l}} }', M_UA_B, '1/b'),
          erreur('\\frac{1}{ {{eval:2*a+l}} }', M_UA_SOMME, '1/(a + b)'))],
    ['La densité de la loi uniforme sur $[a\\,;b]$ est constante, égale à $\\dfrac{1}{b-a}$.',
     'Ici $b-a={{eval:a+l}}-{{a}}={{l}}$, donc $f(x)=' + col('\\dfrac{1}{ {{l}} }') + '$.'],
    'L\'aire sous la densité est un rectangle de largeur $b-a$ et d\'aire $1$ : quelle est sa hauteur ?')

M_UL_B = 'Tu as donné la borne $b$ : la hauteur de la densité est son inverse, $\\dfrac{1}{b}$.'
V311_LIRE = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[0\\,;b]$ ; sa densité est représentée ci-dessous.\n\n'
    + bloc('courbe', 'x: -0.5 ; {{eval:b+1}}', 'y: -0.1 ; {{eval:1/b+0.2;d}}', 'grille: 1 ; {{eval:1/b;d}}',
           'f(x) = 1/{{b}} sur [0 ; {{b}}]   bleu   nom=C_f', 'taille: moyenne',
           'description: Densité constante de la loi uniforme sur [0 ; {{b}}].')
    + '\n\nLis $b$ sur le graphique, puis donne la valeur de la densité $f(x)$ sur $[0\\,;b]$.\n\n$f(x)=?$',
    [var('b', '2|4|5|8|10')],
    [case('\\frac{1}{ {{b}} }', erreur('{{b}}', M_UL_B, 'b'))],
    ['La densité est tracée de $0$ à ${{b}}$ : $b={{b}}$.',
     'La densité de la loi uniforme sur $[0\\,;{{b}}]$ vaut $f(x)=\\dfrac{1}{ {{b}}-0}=' + col('\\dfrac{1}{ {{b}} }')
     + '$ : le rectangle a pour aire ${{b}}\\times\\dfrac{1}{ {{b}} }=1$.'],
    'Où s\'arrête la courbe ? La hauteur doit donner au rectangle une aire égale à $1$.')

V311_POURQUOI = variation(
    'La densité de la loi uniforme sur $[a\\,;b]$ vaut $\\dfrac{1}{b-a}$. Pourquoi ?\n\n'
    + choix('Parce que l\'aire du rectangle de largeur $b-a$ sous la densité doit valoir $1$.',
            'Parce qu\'une densité est toujours plus petite que $1$.',
            'Parce que l\'espérance vaut $\\dfrac{a+b}{2}$.',
            'Parce que la densité est nulle en $a$ et en $b$.'),
    [], [case('0')],
    ['La densité est constante, égale à $k$ : le domaine sous la courbe est un rectangle d\'aire $(b-a)\\times k$.',
     'Une densité a une aire totale égale à $1$ : $(b-a)\\,k=1$, donc $k=\\dfrac{1}{b-a}$. C\'est '
     + '$' + col('\\text{l\'aire du rectangle égale à }1') + '$.'],
    'Quelle propriété toute densité doit-elle vérifier ? Calcule l\'aire du rectangle.')

MODELES.append(modele(
    '05-loi-uniforme-densite', UNIFORME, 'TCOMP-311',
    'La densité de la loi uniforme',
    'Densité 1 sur [0 ; 1] (case), 1/(b − a) sur [a ; b] (case), b lu sur la courbe puis densité (case), pourquoi 1/(b − a) : aire du rectangle (choix)',
    1, [V311_ZERO_UN, V311_AB, V311_LIRE, V311_POURQUOI],
    [spec('1', 0, {}, '1', 'correct'),
     spec('Erreur : 1/2', 0, {}, '\\frac{1}{2}', 'incorrect', M_U1_DEMI),
     spec('[3 ; 7] : 1/4', 1, {'a': 3, 'l': 4}, '\\frac{1}{4}', 'correct'),
     spec('[3 ; 7] : 0,25', 1, {'a': 3, 'l': 4}, '0{,}25', 'correct'),
     spec('Erreur : 4', 1, {'a': 3, 'l': 4}, '4', 'incorrect', M_UA_INV),
     spec('Erreur : 1/7', 1, {'a': 3, 'l': 4}, '\\frac{1}{7}', 'incorrect', M_UA_B),
     spec('Erreur : 1/10', 1, {'a': 3, 'l': 4}, '\\frac{1}{10}', 'incorrect', M_UA_SOMME),
     spec('b = 5 : 1/5', 2, {'b': 5}, '\\frac{1}{5}', 'correct'),
     spec('Erreur : 5', 2, {'b': 5}, '5', 'incorrect', M_UL_B),
     spec('Choix : aire 1', 3, {}, '0', 'correct'),
     spec('Choix : plus petite que 1', 3, {}, '1', 'incorrect')]))

# --- D6, TCOMP-374 : variance de la loi uniforme ----------------------------------------------------

V374_FORMULE = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[a\\,;b]$. Sa variance est :\n\n'
    + choix('$V(X)=\\dfrac{(b-a)^2}{12}$', '$V(X)=\\dfrac{b-a}{12}$', '$V(X)=\\dfrac{(b-a)^2}{2}$',
            '$V(X)=\\dfrac{a+b}{2}$'),
    [], [case('0')],
    ['Pour la loi uniforme sur $[a\\,;b]$ : $E(X)=\\dfrac{a+b}{2}$ et $V(X)=\\dfrac{(b-a)^2}{12}$.',
     'La variance est $' + col('\\dfrac{(b-a)^2}{12}') + '$ : elle dépend de la longueur de l\'intervalle, au carré.'
     ' $\\dfrac{a+b}{2}$ est l\'espérance.'],
    'Une variance s\'exprime dans l\'unité au carré : la longueur $b-a$ doit y être élevée au carré.')

M_VU_SANS = 'Il manque le carré : $V\\left( X \\right) = \\dfrac{\\left( b - a \\right)^2}{12}$.'
M_VU_E = 'Tu as calculé l\'espérance $\\dfrac{a + b}{2}$ : on demande la variance, $\\dfrac{\\left( b - a \\right)^2}{12}$.'
M_VU_B = 'La formule utilise la longueur $b - a$ de l\'intervalle, pas la borne $b$ seule.'
V374_CALCUL = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[{{a}}\\,;{{eval:a+l}}]$.\n\n'
    'Calcule la valeur exacte de sa variance.\n\n$V(X)=?$',
    [var('a', '1..5'), var('l', '2|3|4|6')],
    [case('{{eval:l^2/12}}',
          erreur('{{eval:l/12}}', M_VU_SANS, 'Sans carré'),
          erreur('{{eval:(2*a+l)/2}}', M_VU_E, 'Espérance'),
          erreur('{{eval:(a+l)^2/12}}', M_VU_B, 'b²/12'))],
    ['$V(X)=\\dfrac{(b-a)^2}{12}$ avec $b-a={{eval:a+l}}-{{a}}={{l}}$.',
     '$V(X)=\\dfrac{ {{l}}^2}{12}=\\dfrac{ {{eval:l^2}} }{12}=' + col('{{eval:l^2/12}}') + '$.'],
    'Commence par calculer la longueur $b-a$ de l\'intervalle.')

M_SU_V = 'Tu as donné la variance : l\'écart type est sa racine carrée.'
V374_ECART_TYPE = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[0\\,;{{eval:6*k}}]$.\n\n'
    'Calcule la valeur exacte de son écart type $\\sigma(X)$.\n\n$\\sigma(X)=?$',
    [var('k', '1..2')],
    [case('{{if:k==1|\\sqrt{3}|2\\sqrt{3}}}', erreur('{{eval:3*k^2}}', M_SU_V, 'Variance'))],
    ['$V(X)=\\dfrac{ {{eval:6*k}}^2}{12}=\\dfrac{ {{eval:36*k^2}} }{12}={{eval:3*k^2}}$.',
     '$\\sigma(X)=\\sqrt{ {{eval:3*k^2}} }=' + col('{{if:k==1|\\sqrt{3}|2\\sqrt{3}}}') + '$.'],
    'Calcule d\'abord la variance $\\dfrac{(b-a)^2}{12}$, puis prends sa racine carrée.')

M_VI_UNE = 'Tu as oublié la borne $0$ : en $0$, la primitive $\\dfrac{\\left( x - \\frac{1}{2} \\right)^3}{3}$ vaut $-\\dfrac{1}{24}$, et on la retranche.'
M_VI_X2 = 'Tu as intégré $x^2$ : on intègre l\'écart à l\'espérance, $\\left( x - \\frac{1}{2} \\right)^2$.'
V374_INTEGRALE = variation(
    'La variable aléatoire $X$ suit la loi uniforme sur $[0\\,;1]$ : sa densité vaut $1$ et $E(X)=\\dfrac{1}{2}$.\n\n'
    'Calcule $V(X)=' + INT + '_0^1 \\left(x-\\dfrac{1}{2}\\right)^2' + DX + '$.\n\n$V(X)=?$',
    [],
    [case('\\frac{1}{12}',
          erreur('\\frac{1}{24}', M_VI_UNE, 'Une seule borne'),
          erreur('\\frac{1}{3}', M_VI_X2, 'x²'))],
    ['Une primitive de $\\left(x-\\dfrac{1}{2}\\right)^2$ est $\\dfrac{1}{3}\\left(x-\\dfrac{1}{2}\\right)^3$.',
     '$V(X)=\\dfrac{1}{3}\\left(\\dfrac{1}{8}-\\left(-\\dfrac{1}{8}\\right)\\right)=\\dfrac{1}{3}\\times\\dfrac{1}{4}='
     + col('\\dfrac{1}{12}') + '$ : c\'est bien $\\dfrac{(1-0)^2}{12}$.'],
    'Une primitive de $(x-c)^2$ est $\\dfrac{(x-c)^3}{3}$. N\'oublie pas sa valeur en $0$.')

MODELES.append(modele(
    '06-loi-uniforme-variance', UNIFORME, 'TCOMP-374',
    'La variance de la loi uniforme',
    'Formule (b − a)²/12 (choix), variance sur [a ; b] (case), écart type exact (case), V = ∫₀¹ (x − 1/2)² dx = 1/12 (case)',
    2, [V374_FORMULE, V374_CALCUL, V374_ECART_TYPE, V374_INTEGRALE],
    [spec('Choix : (b − a)²/12', 0, {}, '0', 'correct'),
     spec('Choix : (b − a)/12', 0, {}, '1', 'incorrect'),
     spec('[2 ; 6] : 4/3', 1, {'a': 2, 'l': 4}, '\\frac{4}{3}', 'correct'),
     spec('Erreur : sans carré', 1, {'a': 2, 'l': 4}, '\\frac{1}{3}', 'incorrect', M_VU_SANS),
     spec('Erreur : espérance', 1, {'a': 2, 'l': 4}, '4', 'incorrect', M_VU_E),
     spec('Erreur : b²/12', 1, {'a': 2, 'l': 4}, '3', 'incorrect', M_VU_B),
     spec('[1 ; 7] : 3', 1, {'a': 1, 'l': 6}, '3', 'correct'),
     spec('[0 ; 6] : √3', 2, {'k': 1}, '\\sqrt{3}', 'correct'),
     spec('[0 ; 12] : 2√3', 2, {'k': 2}, '2\\sqrt{3}', 'correct'),
     spec('Erreur : variance', 2, {'k': 2}, '12', 'incorrect', M_SU_V),
     spec('1/12', 3, {}, '\\frac{1}{12}', 'correct'),
     spec('Erreur : 1/24', 3, {}, '\\frac{1}{24}', 'incorrect', M_VI_UNE),
     spec('Erreur : 1/3', 3, {}, '\\frac{1}{3}', 'incorrect', M_VI_X2)]))

# --- D7, TCOMP-312 : densité de la loi exponentielle ------------------------------------------------

L = '{{eval:k/10;d}}'

V312_FORMULE = variation(
    'La variable aléatoire $X$ suit la loi exponentielle de paramètre $\\lambda>0$. Sa densité est la fonction $f$'
    ' définie sur $[0\\,;+\\infty[$ par :\n\n'
    + choix('$f(x)=\\lambda\\mathrm{e}^{-\\lambda x}$', '$f(x)=\\mathrm{e}^{-\\lambda x}$',
            '$f(x)=\\lambda\\mathrm{e}^{\\lambda x}$', '$f(x)=1-\\mathrm{e}^{-\\lambda x}$'),
    [], [case('0')],
    ['La densité de la loi exponentielle de paramètre $\\lambda$ est $f(x)=\\lambda\\mathrm{e}^{-\\lambda x}$ sur'
     ' $[0\\,;+\\infty[$.',
     'C\'est $' + col('\\lambda\\mathrm{e}^{-\\lambda x}') + '$ : sans le facteur $\\lambda$, l\'aire ne vaudrait pas $1$ ;'
     ' $1-\\mathrm{e}^{-\\lambda x}$ est la fonction de répartition.'],
    'La densité doit décroître vers $0$, et son aire totale doit valoir $1$.')

M_EL_NEG = 'Le paramètre $\\lambda$ est strictement positif : le signe moins fait partie de l\'exposant $-\\lambda x$.'
M_EL_INV = 'Tu as donné l\'inverse de $\\lambda$, qui est l\'espérance : $\\lambda$ est le facteur devant l\'exponentielle.'
V312_LIRE_LAMBDA = variation(
    'La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\\,;+\\infty[$ par'
    ' $f(x)=' + L + '\\mathrm{e}^{-' + L + 'x}$.\n\nQuelle loi exponentielle suit $X$ ? Donne son paramètre.'
    '\n\n$\\lambda=?$',
    [var('k', '2|3|4|5|15|20|25|30')],
    [case(L, erreur('-' + L, M_EL_NEG, 'Négatif'), erreur('{{eval:10/k}}', M_EL_INV, 'Inverse'))],
    ['La densité de la loi exponentielle de paramètre $\\lambda$ s\'écrit $\\lambda\\mathrm{e}^{-\\lambda x}$.',
     'On lit $\\lambda=' + col(L) + '$ (devant l\'exponentielle, et dans l\'exposant).'],
    'Compare avec $f(x)=\\lambda\\mathrm{e}^{-\\lambda x}$.',
    conditions=['k != 10'])

M_F0_UN = 'On a bien $\\mathrm{e}^{0} = 1$, mais il reste le facteur $\\lambda$ : $f\\left( 0 \\right) = \\lambda \\times 1$.'
M_F0_ZERO = 'On a $\\mathrm{e}^{0} = 1$, pas $0$ : la densité ne s\'annule pas en $0$.'
V312_F0 = variation(
    'La variable aléatoire $X$ suit la loi exponentielle de paramètre $\\lambda=' + L + '$, de densité $f$.\n\n'
    'Calcule $f(0)$.\n\n$f(0)=?$',
    [var('k', '2|3|4|5|15|20|25|30')],
    [case(L, erreur('1', M_F0_UN, '1'), erreur('0', M_F0_ZERO, '0'))],
    ['$f(x)=\\lambda\\mathrm{e}^{-\\lambda x}$, donc $f(0)=\\lambda\\mathrm{e}^{0}=\\lambda$.',
     '$f(0)=' + col(L) + '$ : la courbe de la densité coupe l\'axe des ordonnées à la hauteur $\\lambda$.'],
    'Que vaut $\\mathrm{e}^{0}$ ?')

M_CL_INV = 'Tu as donné l\'inverse : la courbe coupe l\'axe des ordonnées à la hauteur $f\\left( 0 \\right) = \\lambda$.'
V312_COURBE = variation(
    'La variable aléatoire $X$ suit une loi exponentielle ; sa densité est représentée ci-dessous.\n\n'
    + bloc('courbe', 'x: -0.5 ; 6', 'y: -0.2 ; {{eval:k/2+0.5;d}}', 'grille: 1 ; 0.5',
           'f(x) = {{eval:k/2;d}}*exp(-{{eval:k/2;d}}*x) sur [0 ; 6]   bleu   nom=C_f', 'taille: moyenne',
           'description: Densité décroissante de la loi exponentielle, qui part de la hauteur {{eval:k/2;d}} en 0.')
    + '\n\nLis le paramètre $\\lambda$ de cette loi sur le graphique.\n\n$\\lambda=?$',
    [var('k', '1..4')],
    [case('{{eval:k/2;d}}', erreur('{{eval:2/k}}', M_CL_INV, 'Inverse'))],
    ['$f(0)=\\lambda\\mathrm{e}^{0}=\\lambda$ : le paramètre se lit à l\'ordonnée du point de départ de la courbe.',
     'La courbe part de la hauteur ${{eval:k/2;d}}$ : $\\lambda=' + col('{{eval:k/2;d}}') + '$.'],
    'Que vaut $f(0)$ pour la densité $\\lambda\\mathrm{e}^{-\\lambda x}$ ? Lis-le sur l\'axe des ordonnées.',
    conditions=['k != 2'])

V312_DENSITE = variation(
    'Pourquoi la fonction $f:x\\mapsto\\lambda\\mathrm{e}^{-\\lambda x}$ (avec $\\lambda>0$) est-elle une densité de'
    ' probabilité sur $[0\\,;+\\infty[$ ?\n\n'
    + choix('Elle est continue et positive, et $' + INT + '_0^x \\lambda\\mathrm{e}^{-\\lambda t}' + DT
            + '=1-\\mathrm{e}^{-\\lambda x}$ tend vers $1$ quand $x$ tend vers $+\\infty$.',
            'Parce que $f(0)=\\lambda$.',
            'Parce que $' + INT + '_0^x \\lambda\\mathrm{e}^{-\\lambda t}' + DT + '=1$ pour tout $x>0$.',
            'Parce que $f(x)$ tend vers $0$ quand $x$ tend vers $+\\infty$.'),
    [], [case('0')],
    ['$f$ est continue et positive. Sur $[0\\,;x]$, $' + INT + '_0^x \\lambda\\mathrm{e}^{-\\lambda t}' + DT
     + '=\\left[-\\mathrm{e}^{-\\lambda t}\\right]_0^x=1-\\mathrm{e}^{-\\lambda x}$.',
     'Quand $x\\to+\\infty$, $\\mathrm{e}^{-\\lambda x}\\to0$ : l\'aire totale vaut $' + col('1') + '$.'
     ' Que $f$ tende vers $0$ ne suffit pas.'],
    'Une densité a une aire totale égale à $1$. Sur $[0\\,;+\\infty[$, on calcule l\'aire sur $[0\\,;x]$, puis on fait'
    ' tendre $x$ vers $+\\infty$.')

MODELES.append(modele(
    '07-loi-exponentielle-densite', EXPO, 'TCOMP-312',
    'La densité de la loi exponentielle',
    'Formule λe^{−λx} (choix), λ lu sur l\'expression (case), f(0) = λ (case), λ lu sur la courbe (case), pourquoi c\'est une densité : limite de ∫₀ˣ (choix)',
    2, [V312_FORMULE, V312_LIRE_LAMBDA, V312_F0, V312_COURBE, V312_DENSITE],
    [spec('Choix : λe^{−λx}', 0, {}, '0', 'correct'),
     spec('Choix : 1 − e^{−λx}', 0, {}, '3', 'incorrect'),
     spec('λ = 0,3', 1, {'k': 3}, '0{,}3', 'correct'),
     spec('λ = 2', 1, {'k': 20}, '2', 'correct'),
     spec('Erreur : négatif', 1, {'k': 3}, '-0{,}3', 'incorrect', M_EL_NEG),
     spec('Erreur : inverse', 1, {'k': 20}, '\\frac{1}{2}', 'incorrect', M_EL_INV),
     spec('f(0) = 0,5', 2, {'k': 5}, '0{,}5', 'correct'),
     spec('Erreur : 1', 2, {'k': 5}, '1', 'incorrect', M_F0_UN),
     spec('Erreur : 0', 2, {'k': 5}, '0', 'incorrect', M_F0_ZERO),
     spec('Courbe : 1,5', 3, {'k': 3}, '1{,}5', 'correct'),
     spec('Erreur : inverse', 3, {'k': 4}, '\\frac{1}{2}', 'incorrect', M_CL_INV),
     spec('Choix : limite', 4, {}, '0', 'correct'),
     spec('Choix : f tend vers 0', 4, {}, '3', 'incorrect')]))

# --- D8, TCOMP-375 : fonction de répartition de la loi exponentielle ---------------------------------

V375_FORMULE = variation(
    'La variable aléatoire $X$ suit la loi exponentielle de paramètre $\\lambda>0$. Sa fonction de répartition'
    ' est, pour $x\\geqslant 0$ :\n\n'
    + choix('$F(x)=1-\\mathrm{e}^{-\\lambda x}$', '$F(x)=\\mathrm{e}^{-\\lambda x}$',
            '$F(x)=\\lambda\\mathrm{e}^{-\\lambda x}$', '$F(x)=1+\\mathrm{e}^{-\\lambda x}$'),
    [], [case('0')],
    ['$F(x)=P(X\\leqslant x)=' + INT + '_0^x \\lambda\\mathrm{e}^{-\\lambda t}' + DT
     + '=\\left[-\\mathrm{e}^{-\\lambda t}\\right]_0^x$.',
     '$F(x)=' + col('1-\\mathrm{e}^{-\\lambda x}') + '$ : elle vaut $0$ en $0$ et tend vers $1$.'
     ' $\\mathrm{e}^{-\\lambda x}$ est $P(X>x)$, $\\lambda\\mathrm{e}^{-\\lambda x}$ la densité.'],
    'Une fonction de répartition vaut $0$ en $0$ et croît vers $1$ : laquelle de ces fonctions le fait ?')

M_FX_P = 'Tu as écrit $P\\left( X > x \\right)$ : la fonction de répartition est $P\\left( X \\leqslant x \\right) = 1 - \\mathrm{e}^{-\\lambda x}$.'
M_FX_D = 'Tu as écrit la densité : la fonction de répartition est l\'aire sous la densité, $1 - \\mathrm{e}^{-\\lambda x}$.'
V375_EXPRESSION = variation(
    'La variable aléatoire $X$ suit la loi exponentielle de paramètre $\\lambda={{l}}$.\n\n'
    'Écris sa fonction de répartition $F(x)$ en fonction de $x\\geqslant 0$.\n\n$F(x)=?$',
    [var('l', '2..5')],
    [case('1-\\mathrm{e}^{-{{l}}x}',
          erreur('\\mathrm{e}^{-{{l}}x}', M_FX_P, 'P(X > x)'),
          erreur('{{l}}\\mathrm{e}^{-{{l}}x}', M_FX_D, 'Densité'))],
    ['Pour la loi exponentielle de paramètre $\\lambda$ : $F(x)=1-\\mathrm{e}^{-\\lambda x}$.',
     'Avec $\\lambda={{l}}$ : $F(x)=' + col('1-\\mathrm{e}^{-{{l}}x}') + '$.'],
    'Remplace $\\lambda$ par ${{l}}$ dans $F(x)=1-\\mathrm{e}^{-\\lambda x}$.')

M_PR_SIGNE = 'Dérive ta réponse : la dérivée de $\\mathrm{e}^{-\\lambda t}$ est $-\\lambda \\mathrm{e}^{-\\lambda t}$, il faut donc un signe moins devant.'
M_PR_L = 'Dérive ta réponse : on trouve $\\lambda^2 \\mathrm{e}^{-\\lambda t}$ ; le facteur $\\lambda$ est en trop.'
V375_PRIMITIVE = variation(
    'La variable aléatoire $X$ suit la loi exponentielle de paramètre $\\lambda={{l}}$. Pour $x\\geqslant 0$,'
    ' $F(x)=' + INT + '_0^x {{l}}\\mathrm{e}^{-{{l}}t}' + DT + '$.\n\n'
    'Donne une primitive $G(t)$ de $t\\mapsto {{l}}\\mathrm{e}^{-{{l}}t}$, pour écrire $F(x)=G(x)-G(0)$.\n\n$G(t)=?$',
    [var('l', '2..5')],
    [case('-\\mathrm{e}^{-{{l}}t}',
          erreur('\\mathrm{e}^{-{{l}}t}', M_PR_SIGNE, 'Signe'),
          erreur('-{{l}}\\mathrm{e}^{-{{l}}t}', M_PR_L, 'Facteur λ'))],
    ['La dérivée de $-\\mathrm{e}^{-{{l}}t}$ est $-(-{{l}})\\mathrm{e}^{-{{l}}t}={{l}}\\mathrm{e}^{-{{l}}t}$.',
     '$G(t)=' + col('-\\mathrm{e}^{-{{l}}t}') + '$, d\'où $F(x)=-\\mathrm{e}^{-{{l}}x}-(-1)=1-\\mathrm{e}^{-{{l}}x}$.'],
    'La dérivée de $\\mathrm{e}^{u}$ est $u\'\\mathrm{e}^{u}$ : quel nombre faut-il mettre devant $\\mathrm{e}^{-{{l}}t}$ ?')

M_FT_P = 'Tu as calculé $P\\left( X > t \\right)$ : $F\\left( t \\right) = P\\left( X \\leqslant t \\right) = 1 - \\mathrm{e}^{-\\lambda t}$.'
M_FT_SIGNE = 'L\'exposant est négatif : $F\\left( t \\right) = 1 - \\mathrm{e}^{-\\lambda t}$.'
V375_VALEUR = variation(
    'La durée de vie $X$, en heures, d\'un composant suit la loi exponentielle de paramètre $\\lambda=' + L + '$, de'
    ' fonction de répartition $F$.\n\nCalcule la valeur exacte de $F({{t}})$.\n\n$F({{t}})=?$',
    [var('k', '1..5'), var('t', '10|20')],
    [case('1-\\mathrm{e}^{-{{eval:k*t/10}}}',
          erreur('\\mathrm{e}^{-{{eval:k*t/10}}}', M_FT_P, 'P(X > t)'),
          erreur('1-\\mathrm{e}^{ {{eval:k*t/10}} }', M_FT_SIGNE, 'Signe'))],
    ['$F(t)=1-\\mathrm{e}^{-\\lambda t}$ avec $\\lambda t=' + L + '\\times{{t}}={{eval:k*t/10}}$.',
     '$F({{t}})=' + col('1-\\mathrm{e}^{-{{eval:k*t/10}}}') + '$.'],
    'Calcule d\'abord le produit $\\lambda\\times{{t}}$.')

M_PT_F = 'Tu as calculé $F\\left( t \\right) = P\\left( X \\leqslant t \\right)$ : $P\\left( X > t \\right) = 1 - F\\left( t \\right) = \\mathrm{e}^{-\\lambda t}$.'
V375_SURVIE = variation(
    'La durée de vie $X$, en années, d\'un appareil suit la loi exponentielle de paramètre $\\lambda=' + L + '$.\n\n'
    'Donne la valeur exacte de la probabilité que l\'appareil fonctionne encore au bout de ${{t}}$ ans,'
    ' $P(X>{{t}})$.\n\n$P(X>{{t}})=?$',
    [var('k', '1..5'), var('t', '10|20')],
    [case('\\mathrm{e}^{-{{eval:k*t/10}}}', erreur('1-\\mathrm{e}^{-{{eval:k*t/10}}}', M_PT_F, 'F(t)'))],
    ['$P(X>t)=1-F(t)=1-\\left(1-\\mathrm{e}^{-\\lambda t}\\right)=\\mathrm{e}^{-\\lambda t}$.',
     'Avec $\\lambda t=' + L + '\\times{{t}}={{eval:k*t/10}}$ : $P(X>{{t}})=' + col('\\mathrm{e}^{-{{eval:k*t/10}}}') + '$.'],
    '$\\{X>{{t}}\\}$ est le contraire de $\\{X\\leqslant {{t}}\\}$, dont la probabilité est $F({{t}})$.')

MODELES.append(modele(
    '08-loi-exponentielle-repartition', EXPO, 'TCOMP-375',
    'La fonction de répartition de la loi exponentielle',
    'Formule 1 − e^{−λx} (choix), F(x) en fonction de x (case), primitive de λe^{−λt} pour obtenir F (case), F(t) exacte (case), P(X > t) = e^{−λt} (case)',
    3, [V375_FORMULE, V375_EXPRESSION, V375_PRIMITIVE, V375_VALEUR, V375_SURVIE],
    [spec('Choix : 1 − e^{−λx}', 0, {}, '0', 'correct'),
     spec('Choix : e^{−λx}', 0, {}, '1', 'incorrect'),
     spec('λ = 3 : 1 − e^{−3x}', 1, {'l': 3}, '1-\\mathrm{e}^{-3x}', 'correct'),
     spec('Erreur : P(X > x)', 1, {'l': 3}, '\\mathrm{e}^{-3x}', 'incorrect', M_FX_P),
     spec('Erreur : densité', 1, {'l': 3}, '3\\mathrm{e}^{-3x}', 'incorrect', M_FX_D),
     spec('Primitive : −e^{−3t}', 2, {'l': 3}, '-\\mathrm{e}^{-3t}', 'correct'),
     spec('Erreur : signe', 2, {'l': 3}, '\\mathrm{e}^{-3t}', 'incorrect', M_PR_SIGNE),
     spec('Erreur : facteur', 2, {'l': 3}, '-3\\mathrm{e}^{-3t}', 'incorrect', M_PR_L),
     spec('F(20), λ = 0,2 : 1 − e^{−4}', 3, {'k': 2, 't': 20}, '1-\\mathrm{e}^{-4}', 'correct'),
     spec('Erreur : P(X > t)', 3, {'k': 2, 't': 20}, '\\mathrm{e}^{-4}', 'incorrect', M_FT_P),
     spec('Erreur : signe', 3, {'k': 2, 't': 20}, '1-\\mathrm{e}^{4}', 'incorrect', M_FT_SIGNE),
     spec('P(X > 10), λ = 0,3 : e^{−3}', 4, {'k': 3, 't': 10}, '\\mathrm{e}^{-3}', 'correct'),
     spec('Erreur : F(t)', 4, {'k': 3, 't': 10}, '1-\\mathrm{e}^{-3}', 'incorrect', M_PT_F)],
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
