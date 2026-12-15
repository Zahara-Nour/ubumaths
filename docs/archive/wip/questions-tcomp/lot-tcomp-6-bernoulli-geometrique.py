"""Écrit les 7 modèles du lot 6 « Bernoulli et loi géométrique » des maths complémentaires de
Terminale dans scripts/questions/tcomp-6-bernoulli-geometrique/.

Phase 0 validée par David le 2026-12-12 (« je valide », § 14 du journal
« docs/archive/wip/questions-tcomp-progress.md »), un point par modèle, niveau `T_COMP` seul :

| #  | Point     | Nœud                                                  | Niveau |
| G1 | TCOMP-287 | Probabilités > Loi binomiale > schéma de Bernoulli     | 1      |
| G2 | TCOMP-360 | Probabilités > Loi binomiale > schéma de Bernoulli     | 2      |
| G3 | TCOMP-293 | Probabilités > Autres lois > loi géométrique           | 1      |
| G4 | TCOMP-364 | Probabilités > Autres lois > loi géométrique           | 2      |
| G5 | TCOMP-366 | Probabilités > Autres lois > loi géométrique           | 2      |
| G6 | TCOMP-294 | Probabilités > Autres lois > absence de mémoire        | 2      |
| G7 | TCOMP-300 | Probabilités > Variables aléatoires > espérance        | 3      |

Décisions : L23 un modèle par point ; L24 G2 ne fait pas compléter les pondérations (42bb2d66, 303) :
chemins comptés, chemin lu et calculé, arbre dessiné pour n = 3, 2ⁿ sans dessin au-delà ; L25 G4 :
P(X = k) en fonction de k dans une case ; L26 G6 : l'erreur du joueur ; L27 G7 : np et 1/p admises,
une loi par variation sauf la comparaison de deux stratégies.
Voisins à ne pas répéter : ef34cc66 (286), 77498f1b (295), ea8d7ae6 (368), 13e2d419 (298),
7d3632bb (301), 76b4061b (365), 42bb2d66 (303).

    python3 docs/archive/wip/questions-tcomp/lot-tcomp-6-bernoulli-geometrique.py scripts/questions/tcomp-6-bernoulli-geometrique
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


MODELES = []
BERNOULLI = 'Probabilités > Loi binomiale > schéma de Bernoulli'
GEOMETRIQUE = 'Probabilités > Autres lois > loi géométrique'
MEMOIRE = 'Probabilités > Autres lois > absence de mémoire'
ESPERANCE = 'Probabilités > Variables aléatoires > espérance'
SB = '\\overline{S}'

# --- G1, TCOMP-287 : schéma de Bernoulli ------------------------------------------------------------

V287_DEFINITION = variation(
    'Qu\'appelle-t-on un **schéma de Bernoulli** de taille $n$ ?\n\n'
    + choix('La répétition de $n$ épreuves de Bernoulli identiques et indépendantes.',
            'La répétition de $n$ épreuves de Bernoulli qui dépendent chacune de la précédente.',
            'La répétition de $n$ épreuves de Bernoulli de probabilités de succès différentes.',
            'Une seule épreuve qui a $n$ issues possibles.'),
    [], [case('0')],
    ['Une épreuve de Bernoulli a deux issues : succès ou échec.',
     'Un schéma de Bernoulli de taille $n$, c\'est ' + '$' + col('n\\text{ épreuves de Bernoulli identiques et indépendantes}')
     + '$ : même probabilité de succès $p$ à chaque fois, et le résultat d\'une épreuve n\'influe pas sur les autres.'],
    'Deux mots caractérisent les épreuves répétées : elles sont toutes pareilles, et…')

V287_REMISE = variation(
    'Une urne contient ${{r}}$ boules rouges et ${{eval:10-r}}$ boules noires. On tire successivement trois boules'
    ' **{{if:t==1|avec|sans}} remise**, et on appelle succès « obtenir une boule rouge ».\n\n'
    'Cette expérience est-elle un schéma de Bernoulli ?\n\n'
    + choix('{{if:t==1|Oui : la composition de l\'urne ne change pas, les tirages sont identiques et indépendants.'
            '|Non : la composition de l\'urne change à chaque tirage, les tirages ne sont pas indépendants.}}',
            '{{if:t==1|Non : la composition de l\'urne change à chaque tirage, les tirages ne sont pas indépendants.'
            '|Oui : la composition de l\'urne ne change pas, les tirages sont identiques et indépendants.}}',
            'Non : il faudrait autant de boules rouges que de noires.',
            'Oui : il y a deux issues à chaque tirage, cela suffit.'),
    [var('r', '2..8'), var('t', '0..1')], [case('0')],
    ['{{if:t==1|Avec remise, l\'urne est la même à chaque tirage : la probabilité d\'obtenir une rouge vaut toujours'
     ' $\\dfrac{ {{r}} }{10}$.|Sans remise, l\'urne change : la probabilité d\'obtenir une rouge au 2e tirage dépend'
     ' du résultat du 1er.}}',
     '{{if:t==1|Les trois tirages sont identiques et indépendants : c\'est un schéma de Bernoulli de taille $3$.'
     '|Les tirages ne sont pas indépendants : ce n\'est pas un schéma de Bernoulli.}}'
     ' Deux issues ne suffisent pas : il faut aussi des épreuves identiques et indépendantes.'],
    'Après un tirage {{if:t==1|avec|sans}} remise, l\'urne est-elle la même qu\'au départ ?')

V287_PROBA_CHANGE = variation(
    'Un joueur de fléchettes lance ${{n}}$ fléchettes. Il prend de l\'assurance : sa probabilité de toucher le centre'
    ' passe de $0{,}{{a}}$ au premier lancer à $0{,}{{eval:a+1}}$ au deuxième, et ainsi de suite.\n\n'
    'Ces ${{n}}$ lancers forment-ils un schéma de Bernoulli ?\n\n'
    + choix('Non : la probabilité de succès n\'est pas la même à chaque lancer.',
            'Oui : chaque lancer a deux issues, touché ou non.',
            'Oui, car les lancers sont successifs.',
            'Non, car il faudrait au moins $10$ lancers.'),
    [var('n', '3..5'), var('a', '1..4')], [case('0')],
    ['Dans un schéma de Bernoulli, les épreuves sont **identiques** : la probabilité de succès $p$ est la même'
     ' à chaque fois.',
     'Ici elle augmente d\'un lancer à l\'autre : ' + '$' + col('\\text{ce n\'est pas un schéma de Bernoulli}') + '$.'],
    'Compare la probabilité de succès au premier et au deuxième lancer.')

M_N_DEUX = 'Chaque lancer est une épreuve : on ne compte pas les issues (pile, face), on compte les lancers.'
M_N_PUISS = 'Tu as compté les chemins de l\'arbre ($2^n$) : la taille du schéma, c\'est le nombre d\'épreuves répétées.'
V287_TAILLE = variation(
    'On lance ${{n}}$ fois de suite une pièce équilibrée, et on appelle succès « obtenir pile ». Les lancers sont'
    ' identiques et indépendants.\n\nQuelle est la taille $n$ de ce schéma de Bernoulli ?\n\n$n=?$',
    [var('n', '12..60')],
    [case('{{n}}',
          erreur('2', M_N_DEUX, 'Deux issues'),
          erreur('{{eval:2^n}}', M_N_PUISS, '2 puissance n'))],
    ['La taille d\'un schéma de Bernoulli est le nombre d\'épreuves répétées.',
     'On répète ${{n}}$ fois le lancer : $n=' + col('{{n}}') + '$, et la probabilité de succès vaut $p=0{,}5$.'],
    'Combien de fois répète-t-on l\'épreuve « lancer la pièce » ?')

MODELES.append(modele(
    '01-schema-de-bernoulli', BERNOULLI, 'TCOMP-287',
    'Cours : qu\'est-ce qu\'un schéma de Bernoulli ?',
    'Définition (choix), tirages avec ou sans remise (choix), probabilité de succès qui change (choix), taille n d\'un schéma (case)',
    1, [V287_DEFINITION, V287_REMISE, V287_PROBA_CHANGE, V287_TAILLE],
    [spec('Choix : identiques et indépendantes', 0, {}, '0', 'correct'),
     spec('Choix : dépendantes', 0, {}, '1', 'incorrect'),
     spec('Avec remise : oui', 1, {'r': 3, 't': 1}, '0', 'correct'),
     spec('Avec remise : non', 1, {'r': 3, 't': 1}, '1', 'incorrect'),
     spec('Sans remise : non', 1, {'r': 3, 't': 0}, '0', 'correct'),
     spec('Sans remise : deux issues suffisent', 1, {'r': 3, 't': 0}, '3', 'incorrect'),
     spec('Choix : p change', 2, {'n': 4, 'a': 2}, '0', 'correct'),
     spec('Choix : deux issues', 2, {'n': 4, 'a': 2}, '1', 'incorrect'),
     spec('n = 50', 3, {'n': 50}, '50', 'correct'),
     spec('Erreur : 2', 3, {'n': 50}, '2', 'incorrect', M_N_DEUX)]))

# --- G2, TCOMP-360 : arbre d'un schéma de Bernoulli -------------------------------------------------

P = '{{eval:a/10;d}}'
Q = '{{eval:1-a/10;d}}'


def arbre3():
    return bloc('probtree',
                'S:' + P, '  S:' + P, '    S:' + P, '    ' + SB + ':' + Q,
                '  ' + SB + ':' + Q, '    S:' + P, '    ' + SB + ':' + Q,
                SB + ':' + Q, '  S:' + P, '    S:' + P, '    ' + SB + ':' + Q,
                '  ' + SB + ':' + Q, '    S:' + P, '    ' + SB + ':' + Q)


INTRO_ARBRE = ('On répète trois fois, de façon indépendante, une épreuve de Bernoulli de probabilité de succès'
               ' $p=' + P + '$. On note $S$ le succès et $' + SB + '$ l\'échec.\n\n' + arbre3() + '\n\n')

M_CH_TROIS = 'Tu as compté les branches d\'un seul niveau : un chemin va de la racine jusqu\'au bout de l\'arbre.'
M_CH_SIX = 'Tu as additionné $2 + 2 + 2$ : à chaque épreuve, chaque chemin se sépare en deux, on multiplie.'
M_CH_QUATORZE = 'Tu as compté toutes les branches : un chemin est une suite de trois branches, de la racine au bout.'
V360_CHEMINS = variation(
    INTRO_ARBRE + 'Combien cet arbre a-t-il de chemins (de la racine jusqu\'au bout) ?\n\nNombre de chemins $=?$',
    [var('a', '1..9')],
    [case('8',
          erreur('6', M_CH_SIX, '2 + 2 + 2'),
          erreur('14', M_CH_QUATORZE, 'Toutes les branches'),
          erreur('2', M_CH_TROIS, 'Un seul niveau'))],
    ['Chaque épreuve sépare chaque chemin en deux : $2$ chemins après une épreuve, $2\\times2=4$ après deux.',
     'Après trois épreuves : $2\\times2\\times2=2^3=' + col('8') + '$ chemins.'],
    'Compte les extrémités de l\'arbre, tout à droite.')

M_K_TROIS = 'Les chemins à {{k}} succès n\'ont pas forcément leurs succès au même endroit : relis chaque chemin.'
V360_K_SUCCES = variation(
    INTRO_ARBRE + 'Combien de chemins de cet arbre comptent exactement ${{k}}$ succès ?\n\nNombre de chemins $=?$',
    [var('a', '1..9'), var('k', '0..3')],
    [case('{{eval:binom(3,k)}}',
          erreur('{{eval:4-binom(3,k)}}', M_K_TROIS, 'Mauvais comptage'))],
    ['On lit les huit chemins et on compte les $S$ de chacun.',
     'Exactement ${{k}}$ succès : ' + '$' + col('{{eval:binom(3,k)}}') + '$ chemin{{if:k==0||{{if:k==3||s}}}}'
     ' (c\'est le coefficient binomial $\\dbinom{3}{ {{k}} }$).'],
    'Écris chaque chemin, par exemple $S\\,' + SB + '\\,S$, et compte ses $S$.')

V360_CHEMIN = variation(
    INTRO_ARBRE + 'Calcule la probabilité du chemin {{if:j==1|$' + SB + '\\,S\\,' + SB + '$|$S\\,' + SB + '\\,S$}}.\n\n'
    'Réponds par un nombre décimal exact.\n\nProbabilité $=?$',
    [var('a', '1..9'), var('j', '1..2')],
    [case('{{eval:(a/10)^j*(1-a/10)^(3-j);d}}',
          erreur('{{eval:j*a/10+(3-j)*(1-a/10);d}}',
                 'On multiplie les probabilités le long d\'un chemin, on ne les additionne pas.', 'Somme'),
          erreur('{{eval:(a/10)^j*(1-a/10)^(2-j);d}}',
                 'Le chemin a trois branches : il manque un facteur.', 'Facteur oublié'))],
    ['La probabilité d\'un chemin est le **produit** des probabilités de ses branches.',
     '{{if:j==1|$' + Q + '\\times' + P + '\\times' + Q + '|$' + P + '\\times' + Q + '\\times' + P + '}}='
     + col('{{eval:(a/10)^j*(1-a/10)^(3-j);d}}') + '$.'],
    'Le long d\'un chemin, additionne-t-on ou multiplie-t-on les probabilités ?')

V360_POURQUOI = variation(
    INTRO_ARBRE + 'Pourquoi trouve-t-on les mêmes probabilités $' + P + '$ et $' + Q + '$ à chaque niveau de l\'arbre ?\n\n'
    + choix('Parce que les épreuves sont identiques et indépendantes.',
            'Parce que l\'arbre a trois niveaux.',
            'Parce que $' + P + '+' + Q + '=1$.',
            'C\'est une convention de dessin, sans raison.'),
    [var('a', '1..9')], [case('0')],
    ['Les épreuves sont **identiques** : la probabilité de succès vaut $' + P + '$ à chaque fois.',
     'Elles sont **indépendantes** : le résultat d\'avant ne la change pas. D\'où '
     '$' + col('\\text{les mêmes probabilités à chaque niveau}') + '$. La somme $1$ ne vaut que pour deux branches'
     ' issues d\'un même nœud.'],
    'Que veut dire « schéma de Bernoulli » ?')

M_2N_DOUBLE = 'Tu as calculé $2\\times{{n}}$ : à chaque épreuve, le nombre de chemins est multiplié par $2$, il ne gagne pas $2$.'
M_2N_CARRE = 'Tu as calculé ${{n}}^2$ : c\'est $2$ multiplié ${{n}}$ fois par lui-même, $2^{ {{n}} }$.'
V360_2N = variation(
    'On représente par un arbre un schéma de Bernoulli de taille ${{n}}$ (on ne le dessine pas : il est trop grand).'
    '\n\nCombien cet arbre a-t-il de chemins ?\n\nNombre de chemins $=?$',
    [var('n', '4..10')],
    [case('{{eval:2^n}}',
          erreur('{{eval:2*n}}', M_2N_DOUBLE, '2n'),
          erreur('{{eval:n^2}}', M_2N_CARRE, 'n²'))],
    ['Chaque épreuve sépare chaque chemin en deux : le nombre de chemins est multiplié par $2$ à chaque niveau.',
     'Avec ${{n}}$ épreuves : $2^{ {{n}} }=' + col('{{eval:2^n}}') + '$ chemins.'],
    'Avec une épreuve, $2$ chemins ; avec deux, $4$ ; avec trois, $8$. Et avec ${{n}}$ ?',
    conditions=['n != 4'])

MODELES.append(modele(
    '02-arbre-d-un-schema-de-bernoulli', BERNOULLI, 'TCOMP-360',
    'L\'arbre d\'un schéma de Bernoulli',
    'Arbre de trois épreuves : nombre de chemins (case), chemins à k succès (case), probabilité d\'un chemin (case), mêmes pondérations à chaque niveau (choix) ; 2ⁿ chemins sans dessin (case)',
    2, [V360_CHEMINS, V360_K_SUCCES, V360_CHEMIN, V360_POURQUOI, V360_2N],
    [spec('8 chemins', 0, {'a': 3}, '8', 'correct'),
     spec('Erreur : 6', 0, {'a': 3}, '6', 'incorrect', M_CH_SIX),
     spec('Erreur : 14', 0, {'a': 3}, '14', 'incorrect', M_CH_QUATORZE),
     spec('k = 2 : 3 chemins', 1, {'a': 3, 'k': 2}, '3', 'correct'),
     spec('k = 0 : 1 chemin', 1, {'a': 3, 'k': 0}, '1', 'correct'),
     spec('Erreur k = 2 : 1', 1, {'a': 3, 'k': 2}, '1', 'incorrect',
          'Les chemins à 2 succès n\'ont pas forcément leurs succès au même endroit : relis chaque chemin.'),
     spec('S S̄ S, p = 0,3 : 0,063', 2, {'a': 3, 'j': 2}, '0{,}063', 'correct'),
     spec('S̄ S S̄, p = 0,3 : 0,147', 2, {'a': 3, 'j': 1}, '0{,}147', 'correct'),
     spec('Erreur : somme', 2, {'a': 3, 'j': 2}, '1{,}3', 'incorrect',
          'On multiplie les probabilités le long d\'un chemin, on ne les additionne pas.'),
     spec('Erreur : facteur oublié', 2, {'a': 3, 'j': 2}, '0{,}09', 'incorrect',
          'Le chemin a trois branches : il manque un facteur.'),
     spec('Choix : identiques et indépendantes', 3, {'a': 3}, '0', 'correct'),
     spec('Choix : somme 1', 3, {'a': 3}, '2', 'incorrect'),
     spec('n = 6 : 64', 4, {'n': 6}, '64', 'correct'),
     spec('Erreur : 2n', 4, {'n': 6}, '12', 'incorrect', M_2N_DOUBLE.replace('{{n}}', '6')),
     spec('Erreur : n²', 4, {'n': 6}, '36', 'incorrect',
          'Tu as calculé $6^2$ : c\'est $2$ multiplié $6$ fois par lui-même, $2^6$.')]))

# --- G3, TCOMP-293 : loi géométrique, définition ----------------------------------------------------

INTRO_GEO = ('On répète une épreuve de Bernoulli de probabilité de succès $p$ (avec $0<p<1$), de façon'
             ' identique et indépendante, jusqu\'au premier succès. ')

V293_COMPTE = variation(
    INTRO_GEO + 'La variable aléatoire $X$ suit la loi géométrique de paramètre $p$.\n\nQue compte $X$ ?\n\n'
    + choix('Le rang du premier succès.', 'Le nombre de succès.', 'Le nombre total d\'échecs de l\'expérience.',
            'La probabilité du premier succès.'),
    [], [case('0')],
    ['La loi géométrique de paramètre $p$ est la loi du **rang du premier succès** dans la répétition d\'épreuves de'
     ' Bernoulli identiques et indépendantes.',
     '$X=k$ signifie que le premier succès arrive à la $k$-ième épreuve : $X$ compte ' + '$'
     + col('\\text{le rang du premier succès}') + '$.'],
    'On s\'arrête au premier succès : que reste-t-il à compter ?')

V293_VALEURS = variation(
    INTRO_GEO + 'On note $X$ le rang du premier succès.\n\nQuelles sont les valeurs possibles de $X$ ?\n\n'
    + choix('$1$, $2$, $3$, … : tous les entiers à partir de $1$.',
            '$0$, $1$, $2$, … : tous les entiers à partir de $0$.',
            '$1$, $2$, …, $n$, où $n$ est le nombre d\'épreuves.',
            '$0$ et $1$.'),
    [], [case('0')],
    ['Le premier succès arrive au plus tôt à la première épreuve : $X\\geqslant 1$, la valeur $0$ est impossible.',
     'Il n\'y a pas de nombre maximal d\'épreuves : $X$ prend ' + '$'
     + col('\\text{toutes les valeurs entières à partir de }1') + '$.'],
    'Le premier succès peut-il arriver « à l\'épreuve numéro $0$ » ? Y a-t-il un nombre maximal d\'épreuves ?')

V293_SENS = variation(
    INTRO_GEO + 'On note $S$ le succès, $' + SB + '$ l\'échec, et $X$ le rang du premier succès.\n\n'
    'L\'évènement $\\{X={{k}}\\}$ correspond à :\n\n'
    + choix('${{eval:k-1}}$ échec{{if:k==2||s}}, puis un succès.',
            '${{k}}$ succès.',
            '${{k}}$ échecs, puis un succès.',
            '${{eval:k-1}}$ succès, puis un échec.'),
    [var('k', '2..4')], [case('0')],
    ['$X={{k}}$ : le premier succès arrive à la ${{k}}$-ième épreuve.',
     'Les ${{eval:k-1}}$ épreuves d\'avant sont donc des échecs : ' + '$'
     + col('{{eval:k-1}}\\text{ échec(s), puis un succès}') + '$, soit le chemin {{if:k==2|$' + SB + '\\,S$|{{if:k==3|$'
     + SB + '\\,' + SB + '\\,S$|$' + SB + '\\,' + SB + '\\,' + SB + '\\,S$}}}}.'],
    'Si le premier succès est à l\'épreuve ${{k}}$, que s\'est-il passé aux épreuves d\'avant ?')

V293_DE = variation(
    'On lance un dé équilibré à six faces jusqu\'à obtenir un $6$. On note $X$ le nombre de lancers effectués.\n\n'
    'Que signifie l\'évènement $\\{X=1\\}$ ?\n\n'
    + choix('Le $6$ sort dès le premier lancer.', 'On n\'obtient jamais de $6$.',
            'On obtient un seul échec avant le $6$.', 'On obtient exactement un $6$ en six lancers.'),
    [], [case('0')],
    ['$X$ est le rang du premier succès (« obtenir $6$ ») : $X$ suit la loi géométrique de paramètre'
     ' $\\dfrac{1}{6}$.',
     '$X=1$ : ' + '$' + col('\\text{le }6\\text{ sort dès le premier lancer}') + '$, sans aucun échec avant.'],
    'Si l\'on s\'arrête après un seul lancer, qu\'a donné ce lancer ?')

MODELES.append(modele(
    '03-loi-geometrique-definition', GEOMETRIQUE, 'TCOMP-293',
    'Cours : la loi géométrique, rang du premier succès',
    'X = rang du premier succès (choix), valeurs k ⩾ 1 (choix), sens de X = k (choix), lancers d\'un dé jusqu\'au 6 (choix)',
    1, [V293_COMPTE, V293_VALEURS, V293_SENS, V293_DE],
    [spec('Choix : rang', 0, {}, '0', 'correct'),
     spec('Choix : nombre de succès', 0, {}, '1', 'incorrect'),
     spec('Choix : k ⩾ 1', 1, {}, '0', 'correct'),
     spec('Choix : k ⩾ 0', 1, {}, '1', 'incorrect'),
     spec('Choix : k − 1 échecs puis succès', 2, {'k': 3}, '0', 'correct'),
     spec('Choix : k échecs', 2, {'k': 3}, '2', 'incorrect'),
     spec('Choix : dès le premier', 3, {}, '0', 'correct'),
     spec('Choix : un échec avant', 3, {}, '2', 'incorrect')]))

# --- G4, TCOMP-364 : expression de P(X = k) ---------------------------------------------------------

V364_FORMULE = variation(
    '$X$ suit la loi géométrique de paramètre $p$ (rang du premier succès). Pour tout entier $k\\geqslant 1$,'
    ' $P(X=k)$ vaut :\n\n'
    + choix('$(1-p)^{k-1}\\,p$', '$(1-p)^{k}\\,p$', '$p^{k-1}\\,(1-p)$', '$\\dbinom{n}{k}p^{k}(1-p)^{n-k}$'),
    [], [case('0')],
    ['$X=k$ : $k-1$ échecs, chacun de probabilité $1-p$, puis un succès de probabilité $p$.',
     'Les épreuves sont indépendantes, on multiplie : $P(X=k)=' + col('(1-p)^{k-1}\\,p') + '$.'],
    'Combien d\'échecs avant le premier succès quand $X=k$ ? Quelle est la probabilité d\'un échec ?')

PG = '{{eval:p;d}}'
QG = '{{eval:1-p;d}}'
M_EX_K = 'Avant le premier succès au rang $k$, il y a $k - 1$ échecs, pas $k$ : l\'exposant est $k - 1$.'
M_EX_INV = 'Tu as échangé succès et échec : on a $k - 1$ échecs, de probabilité $1 - p$, puis un succès, de probabilité $p$.'
V364_EXPRESSION = variation(
    '$X$ suit la loi géométrique de paramètre $p=' + PG + '$.\n\nÉcris $P(X=k)$ en fonction de l\'entier'
    ' $k\\geqslant 1$.\n\n$P(X=k)=?$',
    [var('p', '0.1|0.2|0.3|0.4|0.6')],
    [case(QG + '^{k-1}\\times' + PG,
          erreur(QG + '^{k}\\times' + PG, M_EX_K, 'Exposant k'),
          erreur(PG + '^{k-1}\\times' + QG, M_EX_INV, 'Succès et échec échangés'))],
    ['$P(X=k)=(1-p)^{k-1}\\,p$ avec $p=' + PG + '$, donc $1-p=' + QG + '$.',
     '$P(X=k)=' + col(QG + '^{k-1}\\times' + PG) + '$.'],
    'Utilise $P(X=k)=(1-p)^{k-1}\\,p$ : que vaut $1-p$ ici ?')

M_X1_Q = 'Au rang $1$, il n\'y a aucun échec avant : $P\\left( X = 1 \\right) = p$, pas $1 - p$.'
V364_UN = variation(
    '$X$ suit la loi géométrique de paramètre $p=' + PG + '$.\n\nCalcule $P(X=1)$.\n\n$P(X=1)=?$',
    [var('p', '0.1|0.2|0.3|0.4|0.6')],
    [case(PG, erreur(QG, M_X1_Q, '1 − p'))],
    ['$P(X=1)=(1-p)^{0}\\,p=1\\times p$.',
     '$P(X=1)=' + col(PG) + '$ : c\'est la probabilité que la première épreuve soit un succès.'],
    'Que vaut $(1-p)^{0}$ ?')

M_RA_P = 'Le quotient $\\dfrac{\\left( 1 - p \\right)^{k} p}{\\left( 1 - p \\right)^{k - 1} p}$ se simplifie en $1 - p$, pas en $p$.'
V364_RAISON = variation(
    '$X$ suit la loi géométrique de paramètre $p=' + PG + '$.\n\nCalcule le quotient'
    ' $\\dfrac{P(X=k+1)}{P(X=k)}$ pour un entier $k\\geqslant 1$.\n\n$\\dfrac{P(X=k+1)}{P(X=k)}=?$',
    [var('p', '0.1|0.2|0.3|0.4|0.6')],
    [case(QG, erreur(PG, M_RA_P, 'p'))],
    ['$\\dfrac{P(X=k+1)}{P(X=k)}=\\dfrac{(1-p)^{k}\\,p}{(1-p)^{k-1}\\,p}=1-p$.',
     'Le quotient vaut $' + col(QG) + '$ : les nombres $P(X=k)$ forment une suite géométrique de raison $1-p$,'
     ' d\'où le nom de la loi.'],
    'Écris $P(X=k+1)$ et $P(X=k)$ avec la formule, puis simplifie.')

MODELES.append(modele(
    '04-loi-geometrique-expression', GEOMETRIQUE, 'TCOMP-364',
    'L\'expression de P(X = k) pour une loi géométrique',
    'Formule (1 − p)^{k−1} p (choix), P(X = k) en fonction de k (case), P(X = 1) = p (case), quotient P(X = k + 1)/P(X = k) = 1 − p (case)',
    2, [V364_FORMULE, V364_EXPRESSION, V364_UN, V364_RAISON],
    [spec('Choix : (1 − p)^{k−1} p', 0, {}, '0', 'correct'),
     spec('Choix : (1 − p)^k p', 0, {}, '1', 'incorrect'),
     spec('0,8^{k−1} × 0,2', 1, {'p': 0.2}, '0{,}8^{k-1}\\times0{,}2', 'correct'),
     spec('0,2 × 0,8^{k−1}', 1, {'p': 0.2}, '0{,}2\\times0{,}8^{k-1}', 'correct'),
     spec('Erreur : exposant k', 1, {'p': 0.2}, '0{,}8^{k}\\times0{,}2', 'incorrect', M_EX_K),
     spec('Erreur : échangés', 1, {'p': 0.2}, '0{,}2^{k-1}\\times0{,}8', 'incorrect',
          M_EX_INV),
     spec('P(X = 1) = 0,3', 2, {'p': 0.3}, '0{,}3', 'correct'),
     spec('Erreur : 0,7', 2, {'p': 0.3}, '0{,}7', 'incorrect', M_X1_Q),
     spec('Quotient 0,6', 3, {'p': 0.4}, '0{,}6', 'correct'),
     spec('Erreur : p', 3, {'p': 0.4}, '0{,}4', 'incorrect', M_RA_P)],
    options={'constraints': {'products': 'off'}}))

# --- G5, TCOMP-366 : diagramme en bâtons d'une loi géométrique ---------------------------------------


def barres_geo(pexpr, titre, nom='X', k_max=8):
    """Diagramme en bâtons de G(p), probabilités en % arrondies au dixième ; pexpr = expression de p."""
    lignes = ['titre: ' + titre, 'axes: k ; P(' + nom + ' = k) en %']
    for k in range(1, k_max + 1):
        lignes.append(str(k) + ' = {{eval:round(1000*(1-(' + pexpr + '))^' + str(k - 1) + '*(' + pexpr + '))/10;d}} %')
    lignes.append('taille: petite')
    return bloc('barres', *lignes)


M_LP_POURCENT = 'Tu as donné le pourcentage : écris $p$ sous forme décimale (par exemple $25~\\%$ s\'écrit $0{,}25$).'
M_LP_Q = 'Le premier bâton est la hauteur de $P\\left( X = 1 \\right) = p$, pas celle de $1 - p$.'
V366_LIRE_P = variation(
    'La variable aléatoire $X$ suit une loi géométrique de paramètre $p$. Voici le diagramme en bâtons de sa loi'
    ' (probabilités en pourcentage, de $k=1$ à $k=8$).\n\n' + barres_geo('a/20', 'Loi de X')
    + '\n\nDéduis-en $p$, sous forme décimale.\n\n$p=?$',
    [var('a', '4..8')],
    [case('{{eval:a/20;d}}',
          erreur('{{eval:5*a}}', M_LP_POURCENT, 'Pourcentage'),
          erreur('{{eval:1-a/20;d}}', M_LP_Q, '1 − p'))],
    ['$P(X=1)=(1-p)^{0}\\,p=p$ : le premier bâton a pour hauteur $p$.',
     'Il mesure ${{eval:5*a}}~\\%$, donc $p=' + col('{{eval:a/20;d}}') + '$.'],
    'Que vaut $P(X=1)$ pour une loi géométrique ?')

V366_ALLURE = variation(
    'La variable aléatoire $X$ suit la loi géométrique de paramètre $p={{eval:a/10;d}}$.\n\n'
    'Quelle est l\'allure de son diagramme en bâtons ?\n\n'
    + choix('Des bâtons de plus en plus petits, le premier de hauteur $p$.',
            'Des bâtons en cloche, le plus haut au milieu.',
            'Des bâtons tous de la même hauteur.',
            'Des bâtons de plus en plus grands.'),
    [var('a', '1..6')], [case('0')],
    ['$P(X=k+1)=(1-p)\\times P(X=k)$ et $0<1-p<1$ : chaque bâton est plus petit que le précédent.',
     'Le premier vaut $P(X=1)=p$ : ' + '$' + col('\\text{bâtons décroissants, le premier de hauteur }p') + '$.'],
    'Par quel nombre multiplie-t-on $P(X=k)$ pour obtenir $P(X=k+1)$ ?')

V366_COMPARER = variation(
    'Les variables aléatoires $X$ et $Y$ suivent des lois géométriques. Voici leurs diagrammes en bâtons'
    ' (probabilités en pourcentage).\n\n'
    + barres_geo('(1-r)*a/10+r*b/10', 'Loi de X') + '\n\n' + barres_geo('r*a/10+(1-r)*b/10', 'Loi de Y', 'Y')
    + '\n\nLaquelle a le plus grand paramètre $p$ ?\n\n'
    + choix('{{if:r==0|$X$|$Y$}}', '{{if:r==0|$Y$|$X$}}', 'Elles ont le même paramètre.',
            'On ne peut pas le savoir sur les diagrammes.'),
    [var('a', '4..6'), var('b', '1..2'), var('r', '0..1')], [case('0')],
    ['Le paramètre $p$ est la hauteur du premier bâton, $P(X=1)=p$.',
     'Le premier bâton de {{if:r==0|$X$|$Y$}} est le plus haut : ' + '$'
     + col('{{if:r==0|X|Y}}') + '$ a le plus grand paramètre, et ses bâtons décroissent plus vite.'],
    'Compare les premiers bâtons des deux diagrammes.')

V366_PLUS_HAUT = variation(
    'La variable aléatoire $X$ suit la loi géométrique de paramètre $p={{eval:a/10;d}}$.\n\n'
    'Pour quelle valeur de $k$ le bâton de $P(X=k)$ est-il le plus haut ?\n\n'
    + choix('$k=1$', '$k={{eval:round(10/a)}}$, autour de $\\dfrac{1}{p}$',
            'Le plus haut dépend de $p$, au milieu du diagramme.', 'Tous les bâtons ont la même hauteur.'),
    [var('a', '1..4')], [case('0')],
    ['Les bâtons décroissent : $P(X=k+1)=(1-p)\\,P(X=k)<P(X=k)$.',
     'Le plus haut est donc toujours le premier : ' + '$' + col('k=1') + '$, quel que soit $p$. La valeur la plus'
     ' probable n\'est pas l\'espérance $\\dfrac{1}{p}$.'],
    'Les bâtons d\'une loi géométrique montent-ils ou descendent-ils ?')

MODELES.append(modele(
    '05-loi-geometrique-diagramme', GEOMETRIQUE, 'TCOMP-366',
    'Le diagramme en bâtons d\'une loi géométrique',
    'Lire p sur le premier bâton (case), allure décroissante (choix), comparer les paramètres de deux diagrammes (choix), bâton le plus haut en k = 1 (choix)',
    2, [V366_LIRE_P, V366_ALLURE, V366_COMPARER, V366_PLUS_HAUT],
    [spec('p = 0,3', 0, {'a': 6}, '0{,}3', 'correct'),
     spec('Erreur : pourcentage', 0, {'a': 6}, '30', 'incorrect', M_LP_POURCENT),
     spec('Erreur : 1 − p', 0, {'a': 6}, '0{,}7', 'incorrect', M_LP_Q),
     spec('Choix : décroissants', 1, {'a': 3}, '0', 'correct'),
     spec('Choix : cloche', 1, {'a': 3}, '1', 'incorrect'),
     spec('Choix : X (r = 0)', 2, {'a': 5, 'b': 2, 'r': 0}, '0', 'correct'),
     spec('Choix : Y (r = 0)', 2, {'a': 5, 'b': 2, 'r': 0}, '1', 'incorrect'),
     spec('Choix : k = 1', 3, {'a': 2}, '0', 'correct'),
     spec('Choix : 1/p', 3, {'a': 2}, '1', 'incorrect')]))

# --- G6, TCOMP-294 : absence de mémoire ------------------------------------------------------------

V294_ENONCE = variation(
    '$X$ suit une loi géométrique. Pour tous entiers naturels $m$ et $n$, $P_{X>m}(X>m+n)$ est égal à :\n\n'
    + choix('$P(X>n)$', '$P(X>m+n)$', '$P(X>m)$', '$P(X=n)$'),
    [], [case('0')],
    ['C\'est la propriété d\'**absence de mémoire** de la loi géométrique.',
     '$P_{X>m}(X>m+n)=' + col('P(X>n)') + '$ : sachant qu\'on a déjà attendu $m$ épreuves, la probabilité d\'attendre'
     ' encore plus de $n$ épreuves est la même qu\'au départ.'],
    'Sachant que $m$ épreuves ont déjà échoué, on « repart de zéro » : il reste à attendre plus de combien d\'épreuves ?')

V294_PHRASE = variation(
    'On dit que la loi géométrique est **sans mémoire**. Qu\'est-ce que cela signifie ?\n\n'
    + choix('Avoir déjà subi des échecs ne change pas les chances pour la suite : tout se passe comme si l\'on'
            ' recommençait.',
            'Après chaque échec, le succès devient plus probable.',
            'Après chaque échec, le succès devient moins probable.',
            'Les épreuves ne sont pas indépendantes.'),
    [], [case('0')],
    ['Les épreuves sont identiques et indépendantes : les échecs passés n\'influent pas sur les épreuves suivantes.',
     'D\'où ' + '$' + col('\\text{l\'absence de mémoire}') + '$ : sachant $X>m$, le temps d\'attente qui reste suit la'
     ' même loi qu\'au départ.'],
    'Les épreuves d\'un schéma de Bernoulli s\'influencent-elles ?')

V294_JOUEUR = variation(
    'À un jeu de roulette, {{if:t==1|Inès|Hugo}} mise à chaque tour sur le numéro $7$ (probabilité de succès'
    ' $\\dfrac{1}{37}$ à chaque tour, tours indépendants). Le $7$ n\'est pas sorti depuis ${{m}}$ tours.\n\n'
    '{{if:t==1|Elle|Il}} pense : « Le $7$ est en retard, il a maintenant plus de chances de sortir au prochain'
    ' tour. » Qu\'en penses-tu ?\n\n'
    + choix('C\'est faux : la probabilité reste $\\dfrac{1}{37}$, la loi géométrique est sans mémoire.',
            'C\'est vrai : après ${{m}}$ échecs, le succès devient plus probable.',
            'C\'est vrai, mais seulement après $37$ tours sans $7$.',
            'C\'est faux : après ${{m}}$ échecs, le succès devient moins probable.'),
    [var('m', '10..40'), var('t', '0..1')], [case('0')],
    ['Les tours sont indépendants : la roue ne garde aucune mémoire des tours passés.',
     'La probabilité que le $7$ sorte au prochain tour vaut toujours $\\dfrac{1}{37}$ : '
     + '$' + col('\\text{c\'est faux}') + '$. Croire le contraire est une erreur classique des joueurs.'],
    'La roue « sait-elle » que le $7$ n\'est pas sorti depuis ${{m}}$ tours ?')

M_SM_MN = 'Tu as répondu $P\\left( X > {{eval:m+n}} \\right)$ ou cherché à le calculer : sachant $X > {{m}}$, la probabilité vaut $P\\left( X > {{n}} \\right)$.'
M_SM_COMPL = 'Tu as donné $1 - P\\left( X > {{n}} \\right)$ : la propriété d\'absence de mémoire donne $P\\left( X > {{n}} \\right)$ lui-même.'
V294_CALCUL = variation(
    '$X$ suit une loi géométrique, et l\'on sait que $P(X>{{n}})={{eval:0.8^n;d}}$.\n\n'
    'Que vaut $P_{X>{{m}} }(X>{{eval:m+n}})$ ?\n\n$P_{X>{{m}} }(X>{{eval:m+n}})=?$',
    [var('n', '2..3'), var('m', '4..9')],
    [case('{{eval:0.8^n;d}}',
          erreur('{{eval:1-0.8^n;d}}', M_SM_COMPL, 'Complémentaire'),
          erreur('{{eval:0.8^(m+n);d}}', M_SM_MN, 'P(X > m + n)'))],
    ['$P_{X>{{m}} }(X>{{m}}+{{n}})=P(X>{{n}})$ : c\'est l\'absence de mémoire, avec $m={{m}}$.',
     'Donc $P_{X>{{m}} }(X>{{eval:m+n}})=' + col('{{eval:0.8^n;d}}') + '$.'],
    'Écris ${{eval:m+n}}$ sous la forme ${{m}}+\\ldots$ et utilise $P_{X>m}(X>m+n)=P(X>n)$.')

MODELES.append(modele(
    '06-loi-geometrique-sans-memoire', MEMOIRE, 'TCOMP-294',
    'Cours : la loi géométrique est sans mémoire',
    'Énoncé P_{X>m}(X > m + n) = P(X > n) (choix), sens de « sans mémoire » (choix), l\'erreur du joueur à la roulette (choix), P(X > n) donné → probabilité conditionnelle (case)',
    2, [V294_ENONCE, V294_PHRASE, V294_JOUEUR, V294_CALCUL],
    [spec('Choix : P(X > n)', 0, {}, '0', 'correct'),
     spec('Choix : P(X > m + n)', 0, {}, '1', 'incorrect'),
     spec('Choix : recommencer', 1, {}, '0', 'correct'),
     spec('Choix : plus probable', 1, {}, '1', 'incorrect'),
     spec('Choix : faux', 2, {'m': 20, 't': 1}, '0', 'correct'),
     spec('Choix : vrai', 2, {'m': 20, 't': 1}, '1', 'incorrect'),
     spec('n = 3 : 0,512', 3, {'n': 3, 'm': 5}, '0{,}512', 'correct'),
     spec('Erreur : complémentaire', 3, {'n': 3, 'm': 5}, '0{,}488', 'incorrect',
          'Tu as donné $1 - P\\left( X > 3 \\right)$ : la propriété d\'absence de mémoire donne $P\\left( X > 3 \\right)$ lui-même.')]))

# --- G7, TCOMP-300 : espérance des lois dans un problème -------------------------------------------

M_BI_MISE = 'Tu as oublié la mise : le gain moyen, c\'est le gain moyen des succès moins la mise de ${{m}}~\\unit{€}$.'
M_BI_NP = 'Tu as donné le nombre moyen de succès $n p$ : chaque succès rapporte ${{g}}~\\unit{€}$, multiplie par ${{g}}$ (puis retire la mise).'
M_BI_P = 'Le nombre moyen de succès est $np = {{n}}\\times{{eval:a/10;d}}$, pas $p$ seul.'
V300_BINOMIALE = variation(
    'Pour jouer, on paie ${{m}}~\\unit{€}$ puis on lance ${{n}}$ fois une fléchette ; chaque lancer touche la cible'
    ' avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres. Chaque lancer réussi rapporte'
    ' ${{g}}~\\unit{€}$.\n\nLe nombre $X$ de lancers réussis suit la loi binomiale'
    ' $\\mathcal{B}({{n}}\\,;{{eval:a/10;d}})$.\n\nCalcule le gain moyen du joueur (gains moins mise), en euros.'
    '\n\nGain moyen $=?$ €',
    [var('n', '10|20'), var('a', '1..5'), var('g', '2..5'), var('m', '5..30')],
    [case('{{eval:n*a*g/10-m}}',
          erreur('{{eval:n*a*g/10}}', M_BI_MISE, 'Mise oubliée'),
          erreur('{{eval:n*a/10}}', M_BI_NP, 'np seul'),
          erreur('{{eval:a*g/10-m;d}}', M_BI_P, 'p au lieu de np'))],
    ['$E(X)=np={{n}}\\times{{eval:a/10;d}}={{eval:n*a/10}}$ : en moyenne, ${{eval:n*a/10}}$ lancers réussis.',
     'Gain moyen : ${{eval:n*a/10}}\\times{{g}}-{{m}}=' + col('{{eval:n*a*g/10-m}}') + '$ €.'],
    'Combien de lancers réussis en moyenne ($E(X)=np$) ? Que rapportent-ils ?',
    conditions=['n*a*g/10 != m', 'n*a/10 != n*a*g/10-m', 'a*g/10-m != n*a/10'])

M_GE_DIV = 'Tu as divisé le coût par ${{d}}$ : le nombre moyen d\'essais est $\\dfrac{1}{p} = {{d}}$, on multiplie le coût d\'un essai par ${{d}}$.'
M_GE_D = 'Tu as donné le nombre moyen d\'essais : chaque essai coûte ${{c}}~\\unit{€}$, multiplie par ce coût.'
M_GE_UN = 'Tu as donné le coût d\'un seul essai : il en faut ${{d}}$ en moyenne ($\\dfrac{1}{p}$).'
V300_GEOMETRIQUE = variation(
    'Un laboratoire répète une réaction chimique jusqu\'à ce qu\'elle réussisse. Chaque essai réussit avec la'
    ' probabilité $\\dfrac{1}{ {{d}} }$, indépendamment des autres, et coûte ${{c}}~\\unit{€}$.\n\n'
    'Le nombre $X$ d\'essais suit la loi géométrique de paramètre $\\dfrac{1}{ {{d}} }$.\n\n'
    'Calcule le coût moyen, en euros, pour obtenir une réaction réussie.\n\nCoût moyen $=?$ €',
    [var('d', '4|5|8|10'), var('c', '2..9')],
    [case('{{eval:c*d}}',
          erreur('{{eval:c/d}}', M_GE_DIV, 'Coût divisé'),
          erreur('{{d}}', M_GE_D, 'Nombre d\'essais seul'),
          erreur('{{c}}', M_GE_UN, 'Un seul essai'))],
    ['Pour une loi géométrique de paramètre $p$, $E(X)=\\dfrac{1}{p}={{d}}$ : en moyenne ${{d}}$ essais.',
     'Coût moyen : ${{d}}\\times{{c}}=' + col('{{eval:c*d}}') + '$ €.'],
    'Combien d\'essais faut-il en moyenne ($E(X)=\\dfrac{1}{p}$) ? Combien coûte chacun ?',
    conditions=['c != d'])

M_UN_N = 'Tu as pris le plus grand numéro : le gain moyen d\'un dé à ${{n}}$ faces est $\\dfrac{ {{n}} + 1}{2}$.'
M_UN_DEMI = 'Le gain moyen est $\\dfrac{1 + 2 + \\ldots + {{n}} }{ {{n}} } = \\dfrac{ {{n}} + 1}{2}$, pas $\\dfrac{ {{n}} }{2}$.'
M_UN_SOMME = 'Tu as additionné les numéros sans diviser par le nombre de faces, ${{n}}$.'
V300_UNIFORME = variation(
    'On lance un dé équilibré à ${{n}}$ faces numérotées de $1$ à ${{n}}$, et le joueur gagne en euros le numéro'
    ' obtenu. Le numéro $X$ suit la loi uniforme sur $\\{1, 2, \\ldots, {{n}}\\}$.\n\n'
    'Quelle mise rend ce jeu équitable (gain moyen égal à la mise) ? Réponds en euros.\n\nMise $=?$ €',
    [var('n', '4|6|8|10|12|20')],
    [case('{{eval:(n+1)/2;d}}',
          erreur('{{n}}', M_UN_N, 'Plus grand numéro'),
          erreur('{{eval:n/2}}', M_UN_DEMI, 'n/2'),
          erreur('{{eval:n*(n+1)/2}}', M_UN_SOMME, 'Somme'))],
    ['Pour la loi uniforme sur $\\{1, \\ldots, n\\}$ : $E(X)=\\dfrac{n+1}{2}$.',
     'Ici $E(X)=\\dfrac{ {{n}}+1}{2}={{eval:(n+1)/2;d}}$ : le jeu est équitable pour une mise de $'
     + col('{{eval:(n+1)/2;d}}') + '$ €.'],
    'Le jeu est équitable quand la mise est égale au gain moyen $E(X)$ : que vaut $E(X)$ pour un dé ?')

M_BE_G = 'Tu as donné le gain du billet gagnant : en moyenne, un billet rapporte $p\\times{{eval:d*k}}$ €.'
M_BE_D = 'Tu as donné ${{d}}$ : l\'espérance de la loi de Bernoulli est $p = \\dfrac{1}{ {{d}} }$, à multiplier par le gain.'
V300_BERNOULLI = variation(
    'Une tombola vend des billets ; chaque billet est gagnant avec la probabilité $\\dfrac{1}{ {{d}} }$ et rapporte alors'
    ' ${{eval:d*k}}~\\unit{€}$. On note $X$ la variable qui vaut $1$ si le billet est gagnant, $0$ sinon : $X$ suit la'
    ' loi de Bernoulli de paramètre $\\dfrac{1}{ {{d}} }$.\n\nQuel prix du billet rend ce jeu équitable ?'
    ' Réponds en euros.\n\nPrix $=?$ €',
    [var('d', '4|5|10|20'), var('k', '1..3')],
    [case('{{k}}',
          erreur('{{eval:d*k}}', M_BE_G, 'Gain du billet gagnant'),
          erreur('{{d}}', M_BE_D, 'd'))],
    ['$E(X)=p=\\dfrac{1}{ {{d}} }$ ; le gain vaut ${{eval:d*k}}X$, de moyenne $\\dfrac{1}{ {{d}} }\\times{{eval:d*k}}={{k}}$ €.',
     'Le jeu est équitable si le billet coûte le gain moyen : ' + '$' + col('{{k}}') + '$ €.'],
    'Que vaut l\'espérance d\'une loi de Bernoulli de paramètre $p$ ? Que rapporte un billet en moyenne ?',
    conditions=['d != k'])

V300_STRATEGIES = variation(
    'Pour réparer une machine, on fait des tentatives jusqu\'à la première réussite (tentatives indépendantes).\n\n'
    '- Avec la méthode A, une tentative coûte ${{ca}}~\\unit{€}$ et réussit avec la probabilité $\\dfrac{1}{ {{da}} }$.\n'
    '- Avec la méthode B, une tentative coûte ${{cb}}~\\unit{€}$ et réussit avec la probabilité'
    ' $\\dfrac{1}{ {{db}} }$.\n\nQuelle méthode coûte le moins cher en moyenne ?\n\n'
    + choix('La méthode {{if:r==0|B|A}}.', 'La méthode {{if:r==0|A|B}}.',
            'Les deux coûtent autant en moyenne.',
            'On ne peut pas le savoir sans faire l\'expérience.'),
    [var('c', '2..6'), var('lent', '8|10'), var('sur', '2..3'), var('r', '0..1'),
     var('ca', 'eval:c+r*c'), var('cb', 'eval:2*c-r*c'),
     var('da', 'eval:lent-r*(lent-sur)'), var('db', 'eval:sur+r*(lent-sur)')], [case('0')],
    ['Le nombre de tentatives suit une loi géométrique : en moyenne $\\dfrac{1}{p}$ tentatives, ${{da}}$ pour A et'
     ' ${{db}}$ pour B.',
     'Coût moyen : A, ${{da}}\\times{{ca}}={{eval:ca*da}}$ € ; B, ${{db}}\\times{{cb}}={{eval:cb*db}}$ €. '
     + '$' + col('\\text{La méthode {{if:r==0|B|A}}}') + '$ est la moins chère en moyenne, bien que chaque tentative'
     ' coûte plus.'],
    'Pour chaque méthode, multiplie le nombre moyen de tentatives $\\dfrac{1}{p}$ par le coût d\'une tentative.')

MODELES.append(modele(
    '07-esperance-dans-un-probleme', ESPERANCE, 'TCOMP-300',
    'Utiliser l\'espérance d\'une loi dans un problème',
    'Gain moyen d\'un jeu binomial (case), coût moyen avec une loi géométrique (case), mise équitable d\'un dé, loi uniforme (case), prix équitable d\'un billet, loi de Bernoulli (case), comparer deux méthodes géométriques, la plus sûre tirée au sort (choix)',
    3, [V300_BINOMIALE, V300_GEOMETRIQUE, V300_UNIFORME, V300_BERNOULLI, V300_STRATEGIES],
    [spec('Binomiale : 10 × 0,3 × 4 − 5 = 7', 0, {'n': 10, 'a': 3, 'g': 4, 'm': 5}, '7', 'correct'),
     spec('Erreur : mise oubliée', 0, {'n': 10, 'a': 3, 'g': 4, 'm': 5}, '12', 'incorrect',
          'Tu as oublié la mise : le gain moyen, c\'est le gain moyen des succès moins la mise de $5~\\unit{€}$.'),
     spec('Erreur : np', 0, {'n': 10, 'a': 3, 'g': 4, 'm': 5}, '3', 'incorrect',
          'Tu as donné le nombre moyen de succès $n p$ : chaque succès rapporte $4~\\unit{€}$, multiplie par $4$ (puis retire la mise).'),
     spec('Binomiale négative : 10 × 0,1 × 2 − 20 = −18', 0, {'n': 10, 'a': 1, 'g': 2, 'm': 20}, '-18', 'correct'),
     spec('Géométrique : 5 × 3 = 15', 1, {'d': 5, 'c': 3}, '15', 'correct'),
     spec('Erreur : nombre d\'essais', 1, {'d': 5, 'c': 3}, '5', 'incorrect',
          'Tu as donné le nombre moyen d\'essais : chaque essai coûte $3~\\unit{€}$, multiplie par ce coût.'),
     spec('Uniforme : dé à 6 faces, 3,5', 2, {'n': 6}, '3{,}5', 'correct'),
     spec('Erreur : 6', 2, {'n': 6}, '6', 'incorrect',
          'Tu as pris le plus grand numéro : le gain moyen d\'un dé à $6$ faces est $\\dfrac{ 6 + 1}{2}$.'),
     spec('Erreur : 3', 2, {'n': 6}, '3', 'incorrect',
          'Le gain moyen est $\\dfrac{1 + 2 + \\ldots + 6 }{ 6 } = \\dfrac{ 6 + 1}{2}$, pas $\\dfrac{6}{2}$.'),
     spec('Bernoulli : 2', 3, {'d': 10, 'k': 2}, '2', 'correct'),
     spec('Erreur : 20', 3, {'d': 10, 'k': 2}, '20', 'incorrect',
          'Tu as donné le gain du billet gagnant : en moyenne, un billet rapporte $p\\times20$ €.'),
     spec('Choix : B (r = 0)', 4, {'c': 3, 'lent': 10, 'sur': 2, 'r': 0, 'ca': 3, 'cb': 6, 'da': 10, 'db': 2}, '0', 'correct'),
     spec('Choix : A (r = 0)', 4, {'c': 3, 'lent': 10, 'sur': 2, 'r': 0, 'ca': 3, 'cb': 6, 'da': 10, 'db': 2}, '1', 'incorrect'),
     spec('Choix : A (r = 1)', 4, {'c': 3, 'lent': 8, 'sur': 3, 'r': 1, 'ca': 6, 'cb': 3, 'da': 3, 'db': 8}, '0', 'correct')],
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
