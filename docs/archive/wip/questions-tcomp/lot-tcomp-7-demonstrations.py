"""Écrit les 6 modèles du lot 7 « démonstrations » des maths complémentaires de Terminale dans
scripts/questions/tcomp-7-demonstrations/.

Phase 0 validée par David le 2026-12-12 (« je valide », § 15 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #   | Point     | Nœud                                                              | Niveau |
| DM1 | TCOMP-304 | Probabilités > Loi binomiale > schéma de Bernoulli                 | 3      |
| DM2 | TCOMP-369 | Probabilités > Loi binomiale > schéma de Bernoulli                 | 4      |
| DM3 | TCOMP-305 | Probabilités > Autres lois > loi uniforme discrète                 | 3      |
| DM4 | TCOMP-306 | Probabilités > Loi binomiale > espérance et variance               | 4      |
| DM5 | TCOMP-307 | Probabilités > Autres lois > absence de mémoire                    | 5      |
| DM6 | TCOMP-329 | Statistiques > Statistique à deux variables > ajustement affine    | 5      |

Décisions : L28 un modèle par point ; L29 format de la Tle spé (compléter, justifier, ranger) ;
L30 DM5 sens direct et réciproque ; L31 DM6 minimisation en b en général, en a sur 3 points chiffrés ;
L32 DM4 calcul direct pour n = 2 et n = 3 ; L33 DM2 variance par sa définition.
Voisins à ne pas répéter : 4ccf75c2 (358), 1043c29e (359), b71b4874 (357), dbee4649 (291),
c8e91340 (294), 7d3632bb (301), 040b57c3 (Tle spé, par la linéarité).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-7-demonstrations.py scripts/questions/tcomp-7-demonstrations
"""
import json
import os
import sys

DOSSIER = sys.argv[1]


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


def modele(nom, noeud, point, title, description, level, variations, specs, delay=90, options=None):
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


def ranger(*etapes):
    return bloc('ranger', 'signe: aucun', *['- ' + e for e in etapes])


MODELES = []
BERNOULLI = 'Probabilités > Loi binomiale > schéma de Bernoulli'
UNIFORME = 'Probabilités > Autres lois > loi uniforme discrète'
BINOMIALE = 'Probabilités > Loi binomiale > espérance et variance'
MEMOIRE = 'Probabilités > Autres lois > absence de mémoire'
AJUSTEMENT = 'Statistiques > Statistique à deux variables > ajustement affine'
RANGER = 'Remets les étapes de la démonstration dans l\'ordre.\n\n'

# --- DM1, TCOMP-304 : espérance d'une loi de Bernoulli ---------------------------------------------

INTRO_304 = ('Soit $X$ une variable aléatoire qui suit la loi de Bernoulli de paramètre $p$ : elle vaut $1$ en cas'
             ' de succès et $0$ en cas d\'échec. On démontre que $E(X)=p$.\n\n')

V304_LOI = variation(
    INTRO_304 + 'Quelle est la loi de $X$ ?\n\n'
    + choix('$P(X=1)=p$ et $P(X=0)=1-p$',
            '$P(X=1)=1-p$ et $P(X=0)=p$',
            '$P(X=1)=p$ et $P(X=0)=p$',
            '$P(X=1)=\\dfrac{1}{2}$ et $P(X=0)=\\dfrac{1}{2}$'),
    [], [case('0')],
    ['$X=1$ correspond au succès, de probabilité $p$ ; $X=0$ à l\'échec, de probabilité $1-p$.',
     'Donc $' + col('P(X=1)=p\\text{ et }P(X=0)=1-p') + '$ : les deux probabilités ont pour somme $1$.'],
    'Quelle valeur prend $X$ en cas de succès ? Quelle est la probabilité du succès ?')

M_E_ECHEC = 'Tu as pris la probabilité de l\'échec : $X = 1$ correspond au succès, de probabilité $p$.'
M_E_UN = 'On multiplie chaque valeur par sa probabilité : $1\\times p$, pas $1$.'
M_E_SOMME = 'Tu as additionné les probabilités $p+(1-p)=1$ : il faut multiplier chaque valeur de $X$ par sa probabilité.'
V304_CALCUL = variation(
    INTRO_304 + 'On a $P(X=1)=p$ et $P(X=0)=1-p$. Complète.\n\n$E(X)=1\\times p+0\\times(1-p)=?$',
    [], [case('p', erreur('1-p', M_E_ECHEC, '1 − p'), erreur('1', M_E_SOMME, 'Somme des probabilités'),
              erreur('2p-1', M_E_UN, '2p − 1'))],
    ['L\'espérance est la somme des valeurs de $X$ multipliées par leurs probabilités.',
     '$E(X)=1\\times p+0\\times(1-p)=p+0=' + col('p') + '$.'],
    'Que vaut $0\\times(1-p)$ ?')

V304_ZERO = variation(
    INTRO_304 + 'Dans le calcul $E(X)=1\\times p+0\\times(1-p)$, pourquoi le terme $0\\times(1-p)$ ne compte-t-il pas ?\n\n'
    + choix('Parce que la valeur $0$ multiplie la probabilité : le produit est nul.',
            'Parce que la probabilité $1-p$ est toujours nulle.',
            'Parce que l\'échec ne fait pas partie de la loi de $X$.',
            'Parce que $p$ et $1-p$ ont pour somme $1$.'),
    [], [case('0')],
    ['Le terme de l\'échec est la valeur $0$ multipliée par sa probabilité $1-p$.',
     '$' + col('0\\times(1-p)=0') + '$, quelle que soit la probabilité de l\'échec : il ne reste que $1\\times p=p$.'],
    'Que vaut un produit dont un facteur est nul ?')

M_EX_ECHEC = 'Tu as donné la probabilité de l\'échec : le succès est « obtenir une boule rouge ».'
M_EX_R = 'Tu as donné le nombre de boules rouges : $E(X)=p$ est une probabilité, entre $0$ et $1$.'
V304_EXEMPLE = variation(
    'Une urne contient ${{r}}$ boules rouges et ${{eval:t-r}}$ boules noires. On tire une boule au hasard, et $X$ vaut $1$'
    ' si elle est rouge, $0$ sinon.\n\nEn utilisant $E(X)=p$, donne $E(X)$ sous forme de fraction.\n\n$E(X)=?$',
    [var('t', '5|7|9|11|13'), var('r', '2..4')],
    [case('\\frac{ {{r}} }{ {{t}} }',
          erreur('\\frac{ {{eval:t-r}} }{ {{t}} }', M_EX_ECHEC, 'Probabilité de l\'échec'),
          erreur('{{r}}', M_EX_R, 'Nombre de boules rouges'))],
    ['$X$ suit la loi de Bernoulli de paramètre $p=P(\\text{rouge})=\\dfrac{ {{r}} }{ {{t}} }$.',
     'Donc $E(X)=p=' + col('\\dfrac{ {{r}} }{ {{t}} }') + '$.'],
    'Quelle est la probabilité de tirer une boule rouge ?')

V304_RANGER = variation(
    INTRO_304 + RANGER
    + ranger('$X$ prend la valeur $1$ avec la probabilité $p$ et la valeur $0$ avec la probabilité $1-p$.',
             'Par définition de l\'espérance, $E(X)=1\\times P(X=1)+0\\times P(X=0)$.',
             'On remplace : $E(X)=1\\times p+0\\times(1-p)$.',
             'Le second terme est nul, donc $E(X)=p$.'),
    [], [],
    ['On écrit la loi de $X$, puis la définition de l\'espérance.',
     'Conclusion : $' + col('E(X)=p') + '$.'],
    'La démonstration commence par la loi de $X$.')

MODELES.append(modele(
    '01-demontrer-esperance-bernoulli', BERNOULLI, 'TCOMP-304',
    'Démontrer l\'espérance d\'une loi de Bernoulli',
    'Démonstration à trous : loi de X (choix), E(X) = 1 × p + 0 × (1 − p) (case), terme nul (choix), exemple d\'une urne (case) ; étapes à ranger',
    3, [V304_LOI, V304_CALCUL, V304_ZERO, V304_EXEMPLE, V304_RANGER],
    [spec('Choix : loi juste', 0, {}, '0', 'correct'),
     spec('Choix : loi inversée', 0, {}, '1', 'incorrect'),
     spec('p', 1, {}, 'p', 'correct'),
     spec('Erreur : 1 − p', 1, {}, '1-p', 'incorrect', M_E_ECHEC),
     spec('Erreur : 1', 1, {}, '1', 'incorrect'),
     spec('Choix : produit nul', 2, {}, '0', 'correct'),
     spec('Choix : 1 − p nulle', 2, {}, '1', 'incorrect'),
     spec('3/7', 3, {'t': 7, 'r': 3}, '\\frac{3}{7}', 'correct'),
     spec('Erreur : 4/7', 3, {'t': 7, 'r': 3}, '\\frac{4}{7}', 'incorrect'),
     spec('Erreur : 3', 3, {'t': 7, 'r': 3}, '3', 'incorrect'),
     spec('Étapes dans l\'ordre', 4, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 4, {}, ['0', '3', '1', '2'], 'incorrect')]))

# --- DM2, TCOMP-369 : écart type d'une loi de Bernoulli --------------------------------------------

INTRO_369 = ('Soit $X$ une variable aléatoire qui suit la loi de Bernoulli de paramètre $p$ : $P(X=1)=p$,'
             ' $P(X=0)=1-p$ et $E(X)=p$. On démontre que $\\sigma(X)=\\sqrt{p(1-p)}$.\n\n'
             'On rappelle : $V(X)=\\sum P(X=x_i)\\left(x_i-E(X)\\right)^2$ et $\\sigma(X)=\\sqrt{V(X)}$.\n\n')

V369_ECRITURE = variation(
    INTRO_369 + 'Quelle écriture de $V(X)$ est juste ?\n\n'
    + choix('$V(X)=p(1-p)^2+(1-p)(0-p)^2$',
            '$V(X)=p(1-p)+(1-p)(0-p)$',
            '$V(X)=p\\times1^2+(1-p)\\times0^2$',
            '$V(X)=(1-p)^2+(0-p)^2$'),
    [], [case('0')],
    ['Valeur $1$, de probabilité $p$, d\'écart à la moyenne $1-p$ ; valeur $0$, de probabilité $1-p$, d\'écart $0-p$.',
     'On multiplie chaque écart **au carré** par sa probabilité : $' + col('V(X)=p(1-p)^2+(1-p)(0-p)^2') + '$.'],
    'Pour chaque valeur $x_i$ : sa probabilité, fois le carré de l\'écart $x_i-E(X)$.')

M_V_CARRES = 'Tu as multiplié les deux termes : on met $p(1-p)$ en facteur, il reste $(1-p)+p$.'
M_V_P = ('La parenthèse $\\left( 1 - p \\right) + p$ vaut $1$ : il reste le facteur commun'
         ' $p \\left( 1 - p \\right)$, pas $p$ seul.')
M_V_UN = 'Tu as gardé la seule parenthèse $(1-p)+p=1$ : n\'oublie pas le facteur commun $p(1-p)$.'
V369_FACTEUR = variation(
    INTRO_369 + 'On a $V(X)=p(1-p)^2+(1-p)p^2$. Mets $p(1-p)$ en facteur et simplifie.\n\n'
    '$V(X)=p(1-p)\\left[(1-p)+p\\right]=?$',
    [], [case('p(1-p)', erreur('p^2(1-p)^2', M_V_CARRES, 'Produit des termes'),
              erreur('p', M_V_P, 'p'), erreur('1', M_V_UN, '1'))],
    ['$(0-p)^2=p^2$, et le facteur commun aux deux termes est $p(1-p)$.',
     '$(1-p)+p=1$, donc $V(X)=' + col('p(1-p)') + '$.'],
    'Que vaut $(1-p)+p$ ?')

M_S_VAR = 'Tu as donné la variance : l\'écart type est sa racine carrée.'
M_S_RAC = 'La racine d\'un produit n\'est pas le produit des racines retirées : $\\sigma(X)=\\sqrt{V(X)}$ tout entier.'
V369_RACINE = variation(
    INTRO_369 + 'On a démontré que $V(X)=p(1-p)$. Complète.\n\n$\\sigma(X)=?$',
    [], [case('\\sqrt{p(1-p)}', erreur('p(1-p)', M_S_VAR, 'Variance'),
              erreur('\\sqrt{p}', M_S_RAC, 'Racine de p'),
              erreur('p', M_S_RAC, 'p'))],
    ['L\'écart type est la racine carrée de la variance.',
     '$\\sigma(X)=\\sqrt{V(X)}=' + col('\\sqrt{p(1-p)}') + '$.'],
    'Comment passe-t-on de la variance à l\'écart type ?')

M_SX_VAR = 'Tu as donné la variance $p \\left( 1 - p \\right)$ : l\'écart type est sa racine carrée.'
M_SX_P = 'Tu as pris la racine de $p$ seul : $\\sigma(X)=\\sqrt{p(1-p)}$.'
V369_EXEMPLE = variation(
    'On lance un dé équilibré à ${{d}}$ faces, et $X$ vaut $1$ si on obtient ${{d}}$, $0$ sinon : $X$ suit la loi de'
    ' Bernoulli de paramètre $p=\\dfrac{1}{ {{d}} }$.\n\nEn utilisant $\\sigma(X)=\\sqrt{p(1-p)}$, donne la valeur'
    ' exacte de $\\sigma(X)$.\n\n$\\sigma(X)=?$',
    [var('d', '3|4|6|7|8')],
    [case('\\frac{\\sqrt{ {{eval:d-1}} }}{ {{d}} }',
          erreur('\\frac{ {{eval:d-1}} }{ {{eval:d*d}} }', M_SX_VAR, 'Variance'),
          erreur('\\frac{1}{\\sqrt{ {{d}} }}', M_SX_P, 'Racine de p'))],
    ['$p(1-p)=\\dfrac{1}{ {{d}} }\\times\\dfrac{ {{eval:d-1}} }{ {{d}} }=\\dfrac{ {{eval:d-1}} }{ {{eval:d*d}} }$.',
     '$\\sigma(X)=\\sqrt{\\dfrac{ {{eval:d-1}} }{ {{eval:d*d}} }}=' + col('\\dfrac{\\sqrt{ {{eval:d-1}} }}{ {{d}} }') + '$.'],
    'Calcule d\'abord $p(1-p)$, puis prends la racine carrée.')

V369_RANGER = variation(
    INTRO_369 + RANGER
    + ranger('$X$ prend la valeur $1$ avec la probabilité $p$, la valeur $0$ avec la probabilité $1-p$, et $E(X)=p$.',
             'Par définition, $V(X)=p(1-p)^2+(1-p)(0-p)^2=p(1-p)^2+(1-p)p^2$.',
             'On met $p(1-p)$ en facteur : $V(X)=p(1-p)\\left[(1-p)+p\\right]=p(1-p)$.',
             'L\'écart type est la racine de la variance : $\\sigma(X)=\\sqrt{p(1-p)}$.'),
    [], [],
    ['On part de la loi de $X$ et de son espérance, puis on calcule la variance.',
     'Conclusion : $' + col('\\sigma(X)=\\sqrt{p(1-p)}') + '$.'],
    'Avant la variance, il faut connaître la loi de $X$ et son espérance.')

MODELES.append(modele(
    '02-demontrer-ecart-type-bernoulli', BERNOULLI, 'TCOMP-369',
    'Démontrer l\'écart type d\'une loi de Bernoulli',
    'Démonstration à trous : écriture de V(X) (choix), mise en facteur p(1 − p) (case), σ = √(p(1 − p)) (case), exemple d\'un dé (case exacte) ; étapes à ranger',
    4, [V369_ECRITURE, V369_FACTEUR, V369_RACINE, V369_EXEMPLE, V369_RANGER],
    [spec('Choix : écriture juste', 0, {}, '0', 'correct'),
     spec('Choix : sans carrés', 0, {}, '1', 'incorrect'),
     spec('p(1 − p)', 1, {}, 'p(1-p)', 'correct'),
     spec('(1 − p)p', 1, {}, '(1-p)p', 'correct'),
     spec('Erreur : p', 1, {}, 'p', 'incorrect', M_V_P),
     spec('√(p(1 − p))', 2, {}, '\\sqrt{p(1-p)}', 'correct'),
     spec('Erreur : variance', 2, {}, 'p(1-p)', 'incorrect', M_S_VAR),
     spec('d = 6 : √5/6', 3, {'d': 6}, '\\frac{\\sqrt{5}}{6}', 'correct'),
     spec('Erreur : 5/36', 3, {'d': 6}, '\\frac{5}{36}', 'incorrect', M_SX_VAR),
     spec('Étapes dans l\'ordre', 4, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 4, {}, ['0', '3', '1', '2'], 'incorrect')]))

# --- DM3, TCOMP-305 : espérance de la loi uniforme sur {1, …, n} -----------------------------------

INTRO_305 = ('Soit $X$ une variable aléatoire qui suit la loi uniforme sur $\\{1, 2, \\ldots, n\\}$ :'
             ' $P(X=k)=\\dfrac{1}{n}$ pour tout $k$ de $1$ à $n$. On démontre que $E(X)=\\dfrac{n+1}{2}$.\n\n')

V305_ECRITURE = variation(
    INTRO_305 + 'Quelle écriture de $E(X)$ est juste ?\n\n'
    + choix('$E(X)=\\dfrac{1}{n}\\left(1+2+\\cdots+n\\right)$',
            '$E(X)=1+2+\\cdots+n$',
            '$E(X)=n\\left(1+2+\\cdots+n\\right)$',
            '$E(X)=\\dfrac{1}{n}\\left(1\\times2\\times\\cdots\\times n\\right)$'),
    [], [case('0')],
    ['$E(X)=1\\times\\dfrac{1}{n}+2\\times\\dfrac{1}{n}+\\cdots+n\\times\\dfrac{1}{n}$ : chaque valeur multipliée par sa probabilité.',
     'On met $\\dfrac{1}{n}$ en facteur : $' + col('E(X)=\\dfrac{1}{n}\\left(1+2+\\cdots+n\\right)') + '$.'],
    'Écris $E(X)$ comme la somme des valeurs multipliées par leur probabilité, toutes égales.')

M_SN_DEMI = 'Tu as oublié de diviser par $2$ : $1+2+\\cdots+n=\\dfrac{n(n+1)}{2}$.'
M_SN_CARRE = 'La somme des $n$ premiers entiers n\'est pas $n^2$ : essaie avec $n=3$, $1+2+3=6$.'
M_SN_MOINS = 'Tu as compté de $0$ à $n-1$ : la somme s\'arrête à $n$, elle vaut $\\dfrac{n(n+1)}{2}$.'
V305_SOMME = variation(
    INTRO_305 + 'On a $E(X)=\\dfrac{1}{n}\\left(1+2+\\cdots+n\\right)$. Complète, avec un résultat vu en 1re.\n\n'
    '$1+2+\\cdots+n=?$ (sous la forme d\'un produit divisé par $2$)',
    [], [case('\\frac{n(n+1)}{2}', erreur('n(n+1)', M_SN_DEMI, 'Sans diviser par 2'),
              erreur('n^2', M_SN_CARRE, 'n²'), erreur('\\frac{n(n-1)}{2}', M_SN_MOINS, 'n(n − 1)/2'))],
    ['C\'est la somme des termes d\'une suite arithmétique : nombre de termes fois la moyenne du premier et du dernier.',
     '$1+2+\\cdots+n=n\\times\\dfrac{1+n}{2}=' + col('\\dfrac{n(n+1)}{2}') + '$.'],
    'C\'est la somme des $n$ premiers termes d\'une suite arithmétique de premier terme $1$ et de raison $1$.')

M_EU_SOMME = 'Tu as gardé la somme sans la multiplier par $\\dfrac{1}{n}$ : le $n$ se simplifie.'
M_EU_N2 = 'Le $n$ de $\\dfrac{1}{n}$ se simplifie avec le $n$ de $n(n+1)$ : il reste $\\dfrac{n+1}{2}$.'
M_EU_PLUS = 'Tu as oublié le $2$ du dénominateur : $\\dfrac{1}{n}\\times\\dfrac{n(n+1)}{2}=\\dfrac{n+1}{2}$.'
V305_SIMPLIFIER = variation(
    INTRO_305 + 'On a $E(X)=\\dfrac{1}{n}\\times\\dfrac{n(n+1)}{2}$. Simplifie.\n\n$E(X)=?$',
    [], [case('\\frac{n+1}{2}', erreur('\\frac{n(n+1)}{2}', M_EU_SOMME, 'Somme'),
              erreur('\\frac{n}{2}', M_EU_N2, 'n/2'), erreur('n+1', M_EU_PLUS, 'n + 1'))],
    ['On simplifie par $n$, qui est non nul.',
     '$E(X)=\\dfrac{n(n+1)}{2n}=' + col('\\dfrac{n+1}{2}') + '$.'],
    'Quel facteur apparaît au numérateur et au dénominateur ?')

M_EXU_SOMME = 'Tu as donné la somme $1+2+\\cdots+{{n}}$ : il faut encore la diviser par ${{n}}$.'
M_EXU_DEMI = 'Tu as calculé $\\dfrac{n}{2}$ : la formule est $\\dfrac{n+1}{2}$.'
M_EXU_N = 'Tu as donné le plus grand numéro : la moyenne des numéros est au milieu, $\\dfrac{n+1}{2}$.'
V305_EXEMPLE = variation(
    'Un sac contient ${{n}}$ jetons numérotés de $1$ à ${{n}}$. On tire un jeton au hasard ; son numéro $X$ suit la loi'
    ' uniforme sur $\\{1, 2, \\ldots, {{n}}\\}$.\n\nEn utilisant $E(X)=\\dfrac{n+1}{2}$, calcule $E(X)$.\n\n$E(X)=?$',
    [var('n', '5|7|9|11|15|19|25')],
    [case('{{eval:(n+1)/2}}',
          erreur('{{eval:n*(n+1)/2}}', M_EXU_SOMME, 'Somme'),
          erreur('{{n}}', M_EXU_N, 'Plus grand numéro'))],
    ['Ici $n={{n}}$.',
     '$E(X)=\\dfrac{ {{n}}+1}{2}=' + col('{{eval:(n+1)/2}}') + '$.'],
    'Remplace $n$ par le nombre de jetons dans la formule.')

V305_RANGER = variation(
    INTRO_305 + RANGER
    + ranger('Par définition, $E(X)=1\\times\\dfrac{1}{n}+2\\times\\dfrac{1}{n}+\\cdots+n\\times\\dfrac{1}{n}$.',
             'On met $\\dfrac{1}{n}$ en facteur : $E(X)=\\dfrac{1}{n}\\left(1+2+\\cdots+n\\right)$.',
             'Or $1+2+\\cdots+n=\\dfrac{n(n+1)}{2}$, donc $E(X)=\\dfrac{1}{n}\\times\\dfrac{n(n+1)}{2}$.',
             'On simplifie par $n$ : $E(X)=\\dfrac{n+1}{2}$.'),
    [], [],
    ['On écrit la définition de l\'espérance, puis on utilise la somme des $n$ premiers entiers.',
     'Conclusion : $' + col('E(X)=\\dfrac{n+1}{2}') + '$.'],
    'La démonstration commence par la définition de l\'espérance.')

MODELES.append(modele(
    '03-demontrer-esperance-uniforme', UNIFORME, 'TCOMP-305',
    'Démontrer l\'espérance de la loi uniforme sur {1, …, n}',
    'Démonstration à trous : écriture de E(X) (choix), somme 1 + 2 + … + n (case), simplification (n + 1)/2 (case), exemple de jetons (case) ; étapes à ranger',
    3, [V305_ECRITURE, V305_SOMME, V305_SIMPLIFIER, V305_EXEMPLE, V305_RANGER],
    [spec('Choix : écriture juste', 0, {}, '0', 'correct'),
     spec('Choix : sans 1/n', 0, {}, '1', 'incorrect'),
     spec('n(n + 1)/2', 1, {}, '\\frac{n(n+1)}{2}', 'correct'),
     spec('Forme : (n² + n)/2', 1, {}, '\\frac{n^2+n}{2}', 'bad_form', violations=['form']),
     spec('Erreur : n(n + 1)', 1, {}, 'n(n+1)', 'incorrect', M_SN_DEMI),
     spec('(n + 1)/2', 2, {}, '\\frac{n+1}{2}', 'correct'),
     spec('Erreur : n/2', 2, {}, '\\frac{n}{2}', 'incorrect'),
     spec('n = 9 : 5', 3, {'n': 9}, '5', 'correct'),
     spec('Erreur : 45', 3, {'n': 9}, '45', 'incorrect'),
     spec('Erreur : 9', 3, {'n': 9}, '9', 'incorrect'),
     spec('Étapes dans l\'ordre', 4, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 4, {}, ['0', '3', '1', '2'], 'incorrect')]))

# --- DM4, TCOMP-306 : espérance de la loi binomiale, n ⩽ 3 -----------------------------------------

INTRO_306 = ('Soit $X$ une variable aléatoire qui suit la loi binomiale $\\mathcal{B}(n\\,;p)$, avec $n\\leqslant3$.'
             ' On démontre par le calcul que $E(X)=np$.\n\n')

V306_LOI = variation(
    INTRO_306 + 'Pour $n=2$, les coefficients binomiaux lus dans le triangle de Pascal sont $1$, $2$, $1$. Quelle est'
    ' la loi de $X$ ?\n\n'
    + choix('$P(X=0)=(1-p)^2$, $P(X=1)=2p(1-p)$, $P(X=2)=p^2$',
            '$P(X=0)=(1-p)^2$, $P(X=1)=p(1-p)$, $P(X=2)=p^2$',
            '$P(X=0)=p^2$, $P(X=1)=2p(1-p)$, $P(X=2)=(1-p)^2$',
            '$P(X=0)=1-p$, $P(X=1)=2p$, $P(X=2)=p^2$'),
    [], [case('0')],
    ['$X=k$ : $k$ succès et $2-k$ échecs, et le coefficient compte les chemins de l\'arbre qui y mènent.',
     'Un seul chemin pour $0$ ou $2$ succès, deux pour $1$ succès : $' + col('P(X=1)=2p(1-p)') + '$.'],
    'Combien de chemins de l\'arbre à deux épreuves mènent à exactement un succès ?')

M_B2_OUBLI = 'Tu as oublié le terme $2\\times p^2$ : la somme a trois termes, dont le premier est nul.'
M_B2_CARRE = 'Développe $2p(1-p)=2p-2p^2$, puis ajoute $2p^2$ : les termes en $p^2$ s\'annulent.'
M_B2_P = 'Pour $n=2$, on trouve $2p$, soit $np$ : vérifie le développement de $2p(1-p)$.'
V306_DEUX = variation(
    INTRO_306 + 'Pour $n=2$ : $P(X=0)=(1-p)^2$, $P(X=1)=2p(1-p)$, $P(X=2)=p^2$. Calcule et simplifie.\n\n'
    '$E(X)=0\\times(1-p)^2+1\\times2p(1-p)+2\\times p^2=?$',
    [], [case('2p', erreur('2p(1-p)', M_B2_OUBLI, 'Dernier terme oublié'),
              erreur('2p^2', M_B2_CARRE, '2p²'), erreur('p', M_B2_P, 'p'))],
    ['$E(X)=0+2p(1-p)+2p^2=2p-2p^2+2p^2$.',
     'Les termes en $p^2$ s\'annulent : $E(X)=' + col('2p') + '$, c\'est bien $np$ pour $n=2$.'],
    'Développe $2p(1-p)$ et regroupe les termes en $p^2$.')

M_B3_CUBE = 'La parenthèse vaut $\\left((1-p)+p\\right)^2=1$ : il reste $3p$, pas une puissance de $p$.'
M_B3_P = 'Tu as oublié le facteur $3$ mis en évidence : $E(X)=3p\\times1$.'
M_B3_TROIS = 'La parenthèse vaut $1$, mais le facteur devant est $3p$, pas $3$.'
V306_TROIS = variation(
    INTRO_306 + 'Pour $n=3$ (coefficients $1$, $3$, $3$, $1$), on a :\n\n'
    '$E(X)=1\\times3p(1-p)^2+2\\times3p^2(1-p)+3\\times p^3=3p\\left[(1-p)^2+2p(1-p)+p^2\\right]$.\n\n'
    'La parenthèse est de la forme $a^2+2ab+b^2$ avec $a+b=1$. Complète.\n\n$E(X)=?$',
    [], [case('3p', erreur('3p^3', M_B3_CUBE, '3p³'), erreur('p', M_B3_P, 'p'), erreur('3', M_B3_TROIS, '3'))],
    ['Avec $a=1-p$ et $b=p$ : $(1-p)^2+2p(1-p)+p^2=\\left((1-p)+p\\right)^2=1^2=1$.',
     'Donc $E(X)=3p\\times1=' + col('3p') + '$, c\'est bien $np$ pour $n=3$.'],
    'Que vaut $a^2+2ab+b^2$ quand $a+b=1$ ?')

V306_CONCLURE = variation(
    INTRO_306 + 'Le calcul donne $E(X)=p$ pour $n=1$ (loi de Bernoulli), $E(X)=2p$ pour $n=2$ et $E(X)=3p$ pour'
    ' $n=3$. Que peut-on conclure ?\n\n'
    + choix('$E(X)=np$ pour $n\\leqslant3$ : la formule est démontrée pour ces valeurs de $n$.',
            '$E(X)=p^n$ pour $n\\leqslant3$ : la formule est démontrée pour ces valeurs de $n$.',
            '$E(X)=n+p$ pour $n\\leqslant3$ : la formule est démontrée pour ces valeurs de $n$.',
            '$E(X)=np$ pour tout entier $n$ : trois cas suffisent à le démontrer.'),
    [], [case('0')],
    ['$p=1\\times p$, $2p=2\\times p$, $3p=3\\times p$ : chaque fois $E(X)=n\\times p$.',
     '$' + col('E(X)=np') + '$ est démontrée pour $n\\leqslant3$ ; pour $n$ quelconque, la formule est admise.'],
    'Écris $p$, $2p$ et $3p$ en fonction de $n$ et $p$. Trois cas suffisent-ils pour tous les $n$ ?')

V306_RANGER = variation(
    INTRO_306 + 'Pour $n=3$, ' + RANGER[0].lower() + RANGER[1:]
    + ranger('Le triangle de Pascal donne les coefficients $1$, $3$, $3$, $1$ pour $n=3$.',
             'Donc $P(X=1)=3p(1-p)^2$, $P(X=2)=3p^2(1-p)$ et $P(X=3)=p^3$.',
             'On calcule $E(X)=3p(1-p)^2+6p^2(1-p)+3p^3=3p\\left[(1-p)^2+2p(1-p)+p^2\\right]$.',
             'La parenthèse vaut $\\left((1-p)+p\\right)^2=1$, donc $E(X)=3p$.'),
    [], [],
    ['On lit les coefficients, on écrit la loi, puis on calcule l\'espérance.',
     'Conclusion : $' + col('E(X)=3p=np') + '$ pour $n=3$.'],
    'Avant d\'écrire la loi de $X$, il faut les coefficients binomiaux.')

MODELES.append(modele(
    '04-demontrer-esperance-binomiale', BINOMIALE, 'TCOMP-306',
    'Démontrer l\'espérance de la loi binomiale (n ⩽ 3)',
    'Démonstration par le calcul direct : loi pour n = 2 (choix), E = 2p (case), n = 3 avec (a + b)² = 1 (case), conclusion E = np pour n ⩽ 3 (choix) ; étapes à ranger',
    4, [V306_LOI, V306_DEUX, V306_TROIS, V306_CONCLURE, V306_RANGER],
    [spec('Choix : loi juste', 0, {}, '0', 'correct'),
     spec('Choix : coefficient oublié', 0, {}, '1', 'incorrect'),
     spec('2p', 1, {}, '2p', 'correct'),
     spec('Erreur : 2p(1 − p)', 1, {}, '2p(1-p)', 'incorrect', M_B2_OUBLI),
     spec('Erreur : p', 1, {}, 'p', 'incorrect'),
     spec('3p', 2, {}, '3p', 'correct'),
     spec('Erreur : 3p³', 2, {}, '3p^3', 'incorrect'),
     spec('Erreur : 3', 2, {}, '3', 'incorrect'),
     spec('Choix : np pour n ⩽ 3', 3, {}, '0', 'correct'),
     spec('Choix : pour tout n', 3, {}, '3', 'incorrect'),
     spec('Étapes dans l\'ordre', 4, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 4, {}, ['0', '3', '1', '2'], 'incorrect')]))

# --- DM5, TCOMP-307 : absence de mémoire de la loi géométrique -------------------------------------

INTRO_307 = ('Soit $X$ une variable aléatoire qui suit la loi géométrique de paramètre $p$ : $X$ est le rang du'
             ' premier succès dans une répétition d\'épreuves de Bernoulli indépendantes de paramètre $p$.'
             ' On démontre que, pour tous entiers naturels $m$ et $n$, $P_{X>m}(X>m+n)=P(X>n)$.\n\n')

V307_QUEUE = variation(
    INTRO_307 + 'Pourquoi a-t-on $P(X>n)=(1-p)^n$ ?\n\n'
    + choix('Parce que $X>n$ signifie que les $n$ premières épreuves sont des échecs, indépendants, de probabilité $1-p$ chacun.',
            'Parce que $X>n$ signifie que les $n$ premières épreuves sont des succès, indépendants, de probabilité $1-p$ chacun.',
            'Parce que $X>n$ signifie que la $n$-ième épreuve est un échec, de probabilité $1-p$, à la puissance $n$.',
            'Parce que $X>n$ signifie qu\'il y a $n$ échecs en tout, de probabilité $1-p$ chacun.'),
    [], [case('0')],
    ['Le premier succès arrive après le rang $n$ : aucune des $n$ premières épreuves n\'est un succès.',
     'Ces $n$ échecs sont indépendants, de probabilité $1-p$ : $' + col('P(X>n)=(1-p)^n') + '$.'],
    'Si le premier succès arrive après le rang $n$, que s\'est-il passé aux $n$ premières épreuves ?')

V307_QUOTIENT = variation(
    INTRO_307 + 'On écrit $P_{X>m}(X>m+n)=\\dfrac{P(X>m+n)}{P(X>m)}$. Pourquoi le numérateur est-il $P(X>m+n)$ ?\n\n'
    + choix('Parce que l\'événement $X>m+n$ est inclus dans $X>m$ : leur intersection est $X>m+n$.',
            'Parce que les événements $X>m+n$ et $X>m$ sont indépendants : leur intersection est $X>m+n$.',
            'Parce que les événements $X>m+n$ et $X>m$ sont incompatibles : leur intersection est $X>m+n$.',
            'Parce que l\'événement $X>m$ est inclus dans $X>m+n$ : leur intersection est $X>m+n$.'),
    [], [case('0')],
    ['Par définition, $P_{X>m}(X>m+n)=\\dfrac{P\\left((X>m+n)\\cap(X>m)\\right)}{P(X>m)}$.',
     'Si $X>m+n$, alors $X>m$ : $' + col('(X>m+n)\\cap(X>m)=(X>m+n)') + '$.'],
    'Si $X>m+n$, a-t-on forcément $X>m$ ?')

M_Q_PRODUIT = 'On divise des puissances de même base : on soustrait les exposants, $(m+n)-m=n$.'
M_Q_M = 'Tu as soustrait dans le mauvais sens : $\\left( m + n \\right) - m = n$.'
M_Q_UN = 'Le quotient vaut $1$ seulement si $n=0$ : soustrais les exposants, $(m+n)-m$.'
V307_CALCUL = variation(
    INTRO_307 + 'On a $P(X>k)=(1-p)^k$ pour tout entier naturel $k$. Complète.\n\n'
    '$P_{X>m}(X>m+n)=\\dfrac{(1-p)^{m+n}}{(1-p)^m}=?$',
    [], [case('(1-p)^n', erreur('(1-p)^{2m+n}', M_Q_PRODUIT, 'Exposants additionnés'),
              erreur('(1-p)^m', M_Q_M, '(1 − p)^m'), erreur('1', M_Q_UN, '1'))],
    ['Quotient de deux puissances de même base : $\\dfrac{a^{m+n}}{a^m}=a^{(m+n)-m}=a^n$.',
     '$P_{X>m}(X>m+n)=' + col('(1-p)^n') + '=P(X>n)$ : la loi géométrique est sans mémoire.'],
    'Comment simplifie-t-on $\\dfrac{a^{m+n}}{a^m}$ ?')

V307_RANGER = variation(
    INTRO_307 + RANGER
    + ranger('$X>k$ signifie $k$ échecs de suite, donc $P(X>k)=(1-p)^k$ pour tout entier naturel $k$.',
             'Comme $X>m+n$ entraîne $X>m$, $P_{X>m}(X>m+n)=\\dfrac{P(X>m+n)}{P(X>m)}$.',
             'Donc $P_{X>m}(X>m+n)=\\dfrac{(1-p)^{m+n}}{(1-p)^m}=(1-p)^n$.',
             'On reconnaît $P(X>n)$ : la loi géométrique est sans mémoire.'),
    [], [],
    ['On calcule $P(X>k)$, puis la probabilité conditionnelle.',
     'Conclusion : $' + col('P_{X>m}(X>m+n)=P(X>n)') + '$.'],
    'La démonstration commence par le calcul de $P(X>k)$.')

INTRO_307_R = ('Réciproque. Soit $X$ une variable aléatoire à valeurs dans $\\{1, 2, 3, \\ldots\\}$, **sans mémoire** :'
               ' $P_{X>m}(X>m+n)=P(X>n)$ pour tous entiers naturels $m$ et $n$. On pose $u_n=P(X>n)$ et'
               ' $q=P(X>1)$, avec $0<q<1$. On démontre que $X$ suit une loi géométrique.\n\n')

M_R_PLUS = 'Vérifie $n=0$ : $u_0=P(X>0)=1$, et $q^{0+1}=q$ ne vaut pas $1$.'
M_R_ARITH = 'La suite est géométrique ($u_{n+1}=q\\,u_n$), pas arithmétique : son terme général est une puissance.'
M_R_MOINS = 'Vérifie $n=1$ : $u_1=P(X>1)=q$, et $q^{1-1}=1$ ne vaut pas $q$.'
V307_RECIPROQUE_SUITE = variation(
    INTRO_307_R + 'Avec $m=n$ et un pas de $1$, l\'absence de mémoire donne $P(X>n+1)=P(X>n)\\times P(X>1)$,'
    ' soit $u_{n+1}=q\\,u_n$. De plus $u_0=P(X>0)=1$. Complète.\n\n$u_n=?$',
    [], [case('q^n', erreur('q^{n+1}', M_R_PLUS, 'q^(n+1)'), erreur('nq', M_R_ARITH, 'nq'),
              erreur('q^{n-1}', M_R_MOINS, 'q^(n−1)'))],
    ['$(u_n)$ est géométrique de raison $q$ et de premier terme $u_0=1$.',
     'Donc $u_n=u_0\\times q^n=' + col('q^n') + '$, soit $P(X>n)=q^n$.'],
    'Quelle est la nature de la suite $(u_n)$ si $u_{n+1}=q\\,u_n$ ?')

M_RK_DECALE = ('Tu as pris $q^k$ au lieu de $q^{k - 1}$ : $P \\left( X > k - 1 \\right) - P \\left( X > k \\right)'
               ' = q^{k - 1} - q^k = q^{k - 1} \\left( 1 - q \\right)$.')
M_RK_SOUS = 'On ne soustrait pas les exposants : on met $q^{k-1}$ en facteur, $q^{k-1}-q^k=q^{k-1}(1-q)$.'
M_RK_SANS = 'Tu as oublié le facteur $q^{k-1}$ : $q^{k-1}-q^k=q^{k-1}(1-q)$.'
V307_RECIPROQUE_LOI = variation(
    INTRO_307_R + 'On a démontré que $P(X>n)=q^n$ pour tout entier naturel $n$. Pour $k\\geqslant1$,'
    ' $P(X=k)=P(X>k-1)-P(X>k)$. Complète, en mettant $q^{k-1}$ en facteur.\n\n$P(X=k)=?$',
    [], [case('q^{k-1}(1-q)', erreur('q^k(1-q)', M_RK_DECALE, 'q^k(1 − q)'),
              erreur('q^{-1}', M_RK_SOUS, 'Exposants soustraits'), erreur('1-q', M_RK_SANS, '1 − q'))],
    ['$P(X=k)=q^{k-1}-q^k=q^{k-1}(1-q)$.',
     'Avec $p=1-q$ : $P(X=k)=' + col('(1-p)^{k-1}p') + '$ : $X$ suit la loi géométrique de paramètre $p=1-q$.'],
    'Écris $q^k=q^{k-1}\\times q$, puis factorise.')

MODELES.append(modele(
    '05-demontrer-absence-memoire-geometrique', MEMOIRE, 'TCOMP-307',
    'Démontrer que la loi géométrique est sans mémoire',
    'Sens direct : P(X > n) = (1 − p)ⁿ (choix), probabilité conditionnelle (choix), quotient (case), étapes à ranger ; réciproque : P(X > n) = qⁿ (case), P(X = k) = q^(k−1)(1 − q) (case)',
    5, [V307_QUEUE, V307_QUOTIENT, V307_CALCUL, V307_RANGER, V307_RECIPROQUE_SUITE, V307_RECIPROQUE_LOI],
    [spec('Choix : n échecs', 0, {}, '0', 'correct'),
     spec('Choix : n succès', 0, {}, '1', 'incorrect'),
     spec('Choix : inclusion', 1, {}, '0', 'correct'),
     spec('Choix : indépendance', 1, {}, '1', 'incorrect'),
     spec('(1 − p)^n', 2, {}, '(1-p)^n', 'correct'),
     spec('Erreur : (1 − p)^m', 2, {}, '(1-p)^m', 'incorrect', M_Q_M),
     spec('Erreur : 1', 2, {}, '1', 'incorrect'),
     spec('Étapes dans l\'ordre', 3, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 3, {}, ['0', '3', '1', '2'], 'incorrect'),
     spec('q^n', 4, {}, 'q^n', 'correct'),
     spec('Erreur : q^(n+1)', 4, {}, 'q^{n+1}', 'incorrect'),
     spec('Erreur : nq', 4, {}, 'nq', 'incorrect', M_R_ARITH),
     spec('q^(k−1)(1 − q)', 5, {}, 'q^{k-1}(1-q)', 'correct'),
     spec('(1 − q)q^(k−1)', 5, {}, '(1-q)q^{k-1}', 'correct'),
     spec('Erreur : q^k(1 − q)', 5, {}, 'q^k(1-q)', 'incorrect', M_RK_DECALE),
     spec('Erreur : 1 − q', 5, {}, '1-q', 'incorrect')],
    delay=120))

# --- DM6, TCOMP-329 : droite des moindres carrés ---------------------------------------------------

INTRO_329 = ('On considère un nuage de $n$ points $M_i(x_i\\,;y_i)$, de point moyen $G(\\overline{x}\\,;\\overline{y})$.'
             ' On cherche les réels $a$ et $b$ qui rendent minimale la somme'
             ' $S=\\sum_{i=1}^{n}\\left(y_i-ax_i-b\\right)^2$ : la droite $y=ax+b$ obtenue est la droite des moindres'
             ' carrés.\n\n')

V329_TRINOME = variation(
    INTRO_329 + 'On fixe $a$. Développée, $S(b)=\\sum_{i=1}^{n}\\left(y_i-ax_i-b\\right)^2$ est un polynôme du'
    ' second degré en $b$. Quel est son coefficient de $b^2$ ?\n\n'
    + choix('$n$', '$1$', '$n^2$', '$-2$'),
    [], [case('0')],
    ['Chacun des $n$ termes $\\left(y_i-ax_i-b\\right)^2$ contient $b^2$ avec le coefficient $1$.',
     'La somme de $n$ termes donne $' + col('n') + 'b^2$.'],
    'Combien de termes la somme a-t-elle ? Que vaut le coefficient de $b^2$ dans un seul terme ?')

V329_MINIMUM = variation(
    INTRO_329 + 'On fixe $a$. On développe : $S(b)=nb^2-2b\\sum_{i=1}^{n}\\left(y_i-ax_i\\right)+\\sum_{i=1}^{n}'
    '\\left(y_i-ax_i\\right)^2$, avec $\\sum y_i=n\\overline{y}$ et $\\sum x_i=n\\overline{x}$. Un trinôme'
    ' $\\alpha b^2+\\beta b+\\gamma$ ($\\alpha>0$) est minimal en $b=-\\dfrac{\\beta}{2\\alpha}$.\n\n'
    'Pour quelle valeur de $b$ la somme $S(b)$ est-elle minimale ?\n\n'
    + choix('$b=\\overline{y}-a\\overline{x}$', '$b=\\overline{x}-a\\overline{y}$',
            '$b=\\overline{y}+a\\overline{x}$', '$b=n\\left(\\overline{y}-a\\overline{x}\\right)$'),
    [], [case('0')],
    ['$\\beta=-2\\sum\\left(y_i-ax_i\\right)=-2\\left(n\\overline{y}-an\\overline{x}\\right)$ et $\\alpha=n$.',
     '$b=-\\dfrac{\\beta}{2\\alpha}=\\dfrac{2n\\left(\\overline{y}-a\\overline{x}\\right)}{2n}='
     + col('\\overline{y}-a\\overline{x}') + '$.'],
    'Repère $\\alpha$ et $\\beta$ dans $S(b)$, puis remplace les sommes par $n\\overline{y}$ et $n\\overline{x}$.')

V329_POINT_MOYEN = variation(
    INTRO_329 + 'On a montré que $S$ est minimale pour $b=\\overline{y}-a\\overline{x}$, soit'
    ' $\\overline{y}=a\\overline{x}+b$. Qu\'est-ce que cela signifie ?\n\n'
    + choix('La droite des moindres carrés passe par le point moyen $G$.',
            'La droite des moindres carrés passe par l\'origine du repère.',
            'La droite des moindres carrés passe par le premier point $M_1$.',
            'La droite des moindres carrés est parallèle à l\'axe des abscisses.'),
    [], [case('0')],
    ['$\\overline{y}=a\\overline{x}+b$ : les coordonnées de $G$ vérifient l\'équation $y=ax+b$.',
     'Donc ' + '$' + col('G') + '$' + ' est sur la droite : la droite des moindres carrés passe par le point moyen.'],
    'Remplace $x$ par $\\overline{x}$ dans $y=ax+b$ : que trouves-tu ?')

M_A_OUBLI = 'Le minimum de $\\alpha a^2+\\beta a+\\gamma$ est en $-\\dfrac{\\beta}{2\\alpha}$ : n\'oublie pas $\\alpha=2$.'
M_A_SIGNE = 'Attention au signe : $\\beta=-{{eval:2*d}}$, donc $-\\dfrac{\\beta}{2\\alpha}$ est positif.'
M_A_DOUBLE = 'Tu as divisé par $\\alpha$ au lieu de multiplier : $-\\dfrac{\\beta}{2\\alpha}$ avec $\\alpha=2$.'
V329_EXEMPLE = variation(
    'On considère le nuage des trois points $A(0\\,;{{y1}})$, $B(1\\,;{{y2}})$ et $C(2\\,;{{y3}})$. Son point moyen a'
    ' pour abscisse $\\overline{x}=1$, et on a montré que la droite des moindres carrés passe par ce point moyen :'
    ' elle a une équation $y=a(x-1)+\\overline{y}$.\n\nLe calcul donne $S(a)=2a^2-{{eval:2*d}}a+c$, où $c$ ne dépend'
    ' pas de $a$. Pour quelle valeur de $a$ la somme $S(a)$ est-elle minimale ?\n\n$a=?$',
    [var('y1', '1..6'), var('d', '2|4|6|8'), var('y2', '1..12'), var('y3', 'eval:y1+d')],
    [case('{{eval:d/2}}',
          erreur('{{d}}', M_A_OUBLI, 'Sans le 2 de 2α'),
          erreur('{{eval:-d/2}}', M_A_SIGNE, 'Signe'),
          erreur('{{eval:2*d}}', M_A_DOUBLE, '2d'))],
    ['$S(a)$ est un trinôme en $a$ avec $\\alpha=2>0$ et $\\beta=-{{eval:2*d}}$ : il est minimal en'
     ' $a=-\\dfrac{\\beta}{2\\alpha}$.',
     '$a=\\dfrac{ {{eval:2*d}} }{4}=' + col('{{eval:d/2}}') + '$ : la pente vaut la moitié de ${{y3}}-{{y1}}$.'],
    'Repère $\\alpha$ et $\\beta$ dans $S(a)$ : où un trinôme de coefficient $\\alpha>0$ est-il minimal ?')

V329_RANGER = variation(
    INTRO_329 + RANGER
    + ranger('On fixe $a$ : $S(b)$ est un trinôme en $b$, de coefficient $n>0$ devant $b^2$.',
             'Ce trinôme est minimal pour $b=\\overline{y}-a\\overline{x}$.',
             'Donc $\\overline{y}=a\\overline{x}+b$ : la droite cherchée passe par le point moyen $G$.',
             'On remplace $b$ par $\\overline{y}-a\\overline{x}$ : $S$ devient un trinôme en $a$, que l\'on minimise.'),
    [], [],
    ['On minimise d\'abord en $b$, ce qui fait passer la droite par $G$, puis en $a$.',
     'Conclusion : la ' + '$' + col('\\text{droite des moindres carrés}') + '$' + ' passe par $G$, et sa pente minimise un trinôme.'],
    'La démonstration commence en fixant $a$.')

MODELES.append(modele(
    '06-demontrer-droite-moindres-carres', AJUSTEMENT, 'TCOMP-329',
    'Démontrer la droite des moindres carrés',
    'Minimisation en b en général : coefficient de b² (choix), b = ȳ − a x̄ (choix), passage par G (choix) ; minimisation en a sur trois points chiffrés (case) ; étapes à ranger',
    5, [V329_TRINOME, V329_MINIMUM, V329_POINT_MOYEN, V329_EXEMPLE, V329_RANGER],
    [spec('Choix : n', 0, {}, '0', 'correct'),
     spec('Choix : 1', 0, {}, '1', 'incorrect'),
     spec('Choix : ȳ − a x̄', 1, {}, '0', 'correct'),
     spec('Choix : x̄ − a ȳ', 1, {}, '1', 'incorrect'),
     spec('Choix : passe par G', 2, {}, '0', 'correct'),
     spec('Choix : origine', 2, {}, '1', 'incorrect'),
     spec('d = 6 : a = 3', 3, {'y1': 2, 'd': 6, 'y2': 5, 'y3': 8}, '3', 'correct'),
     spec('Erreur : 6', 3, {'y1': 2, 'd': 6, 'y2': 5, 'y3': 8}, '6', 'incorrect'),
     spec('Erreur : −3', 3, {'y1': 2, 'd': 6, 'y2': 5, 'y3': 8}, '-3', 'incorrect'),
     spec('Étapes dans l\'ordre', 4, {}, ['3', '0', '1', '2'], 'correct'),
     spec('Erreur : deux étapes échangées', 4, {}, ['0', '3', '1', '2'], 'incorrect')],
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
