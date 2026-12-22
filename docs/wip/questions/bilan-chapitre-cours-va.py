"""Écrit les questions de cours « variables aléatoires » (groupes D, E, F) du chantier
bilan-chapitre dans scripts/questions/1spe-bilan-chapitre-cours-va/.

Phase 0 : docs/archive/wip/bilan-chapitre-progress.md, section « Lot des modèles : phase 0 », validée par
David le 2026-12-01. Séries visées : Loi · Cours, Espérance · Cours, Variance et écart type · Cours
(forme Flash-cards).

Toutes portent le marqueur « question de cours » (`options.courseQuestion`) ; la carte E1b porte
en plus `options.courseCard` (une carte est un type de modèle entier : elle ne cohabite pas avec
des variations évaluables, d'où E1b à part de E1).

Rangement = nœud du point (vérifiés en base le 2026-12-01) :
- 1SPE-347, 1SPE-354 → notion « Variables aléatoires » ;
- 1SPE-348, 1SPE-428 → sous-notion « loi d'une variable aléatoire » ;
- 1SPE-349, 1SPE-351, 1SPE-358 → sous-notion « espérance » ;
- 1SPE-350, 1SPE-352 → sous-notion « variance et écart-type ».

Formes : case choix (la bonne réponse écrite en premier quand l'affichage mélange) ; vrai/faux en
`melanger: non` (Vrai = 0, Faux = 1), plusieurs affirmations par modèle comme les cours de suites ;
quelques cases de calcul direct, avec leurs erreurs prévues. Messages d'erreur sans formule
`E(X)` ni `P(…)` (la résolution les réécrit, la spec serait rouge).

Usage : python3 docs/wip/questions/bilan-chapitre-cours-va.py scripts/questions/1spe-bilan-chapitre-cours-va
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
REPONSE = 'Réponds par un nombre entier ou décimal.'

VA = 'Probabilités > Variables aléatoires'
LOI = VA + ' > loi d\'une variable aléatoire'
ESP = VA + ' > espérance'
VAR = VA + ' > variance et écart-type'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def modele(title, noeud, point, level, variations, specs, carte=False, description='',
           decimal=False):
    options = {'courseQuestion': True}
    if carte:
        options['courseCard'] = True
    else:
        options['constraints'] = {'spaces': 'off'}
    shared = {'blankDefaults': {'acceptDecimal': True}} if decimal else {}
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['1_SPE'], 'level': level, 'delay': 30,
            'status': 'draft', 'options': options, 'shared': shared,
            'variations': variations, 'testSpecs': specs}


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, explication, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + explication]}, 'hint': hint}


def case(enonce, attendue, erreurs, steps, hint, variables, conditions=None):
    blank = {'expectedAnswer': attendue}
    if erreurs:
        blank['expectedErrors'] = erreurs
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': [blank], 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def specs_case(vi, variables, juste, erreurs):
    """`juste` = réponse attendue (Fraction) ; `erreurs` = [(valeur, message, description)]."""
    out = [spec('Réponse juste', vi, dec(juste), 'correct', variables)]
    for valeur, message, desc in erreurs:
        out.append(spec('Erreur prévue : ' + desc, vi, dec(valeur), 'incorrect', variables,
                        message))
    return out


def dec(x):
    """Décimal exact en LaTeX d'élève (virgule)."""
    x = Fr(x)
    for n in range(0, 9):
        if (x * 10 ** n).denominator == 1:
            s = str(abs((x * 10 ** n).numerator)).rjust(n + 1, '0')
            ent, frac = s[:len(s) - n], s[len(s) - n:]
            return ('-' if x < 0 else '') + ent + ('{,}' + frac if n else '')
    raise ValueError(x)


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


MODELES = []

# =============================================================================================
# D. Loi d'une variable aléatoire · Cours
# =============================================================================================

# D1 — qu'est-ce qu'une variable aléatoire, 1SPE-347
HINT_D1 = ('Une variable aléatoire « lit » chaque issue de l\'expérience et lui fait correspondre '
           'un nombre.')
MODELES.append(('D1-cours-variable-aleatoire', modele(
    'Cours : qu\'est-ce qu\'une variable aléatoire ?', VA, '1SPE-347', 1,
    [choix('Une variable aléatoire $X$, définie sur l\'univers $\\Omega$ d\'une expérience '
           'aléatoire, est…',
           'une fonction qui associe un nombre réel à chaque issue de $\\Omega$',
           ['un nombre réel choisi au hasard',
            'la probabilité d\'une issue de $\\Omega$',
            'un évènement de $\\Omega$'],
           ['Une variable aléatoire est une **fonction** définie sur $\\Omega$ : à chaque issue, '
            'elle associe un nombre réel (un gain, un nombre de succès, une somme…).'],
           HINT_D1),
     choix('On lance deux dés équilibrés à six faces et on note $S$ la somme des deux résultats. '
           'À l\'issue $({{a}}\\,;{{b}})$, la variable aléatoire $S$ associe :',
           'le nombre ${{eval:a+b}}$',
           ['le nombre ${{eval:a*b}}$', 'le nombre $\\dfrac{1}{36}$',
            'l\'évènement $\\{ {{a}}\\,;{{b}} \\}$'],
           ['$S$ associe à l\'issue $({{a}}\\,;{{b}})$ la somme des résultats : '
            '${{a}}+{{b}}=' + PRIMAIRE + '{ {{eval:a+b}} }$.',
            '$\\dfrac{1}{36}$ est la probabilité de cette issue, pas la valeur de $S$.'],
           'Que mesure $S$ sur un lancer des deux dés ?',
           [var('a', '1..6'), var('b', '1..6')], ['a*b != a+b']),
     vrai_faux('Une variable aléatoire peut prendre la même valeur pour deux issues '
               'différentes.', True,
               ' : avec deux dés, la somme $S$ vaut $7$ pour l\'issue $(1\\,;6)$ comme pour '
               'l\'issue $(3\\,;4)$.', 'Pense à la somme de deux dés.'),
     vrai_faux('Les valeurs prises par une variable aléatoire sont des probabilités : elles sont '
               'toujours comprises entre $0$ et $1$.', False,
               ' : les valeurs de $X$ sont des nombres réels quelconques (un gain de $-5$ €, une '
               'somme de $12$…). Ce sont les **probabilités** $P(X=x_i)$ qui sont entre $0$ et '
               '$1$.', 'Distingue les valeurs de $X$ et leurs probabilités.')],
    specs_choix(0, 'fonction', ['nombre au hasard', 'probabilité', 'évènement'])
    + specs_choix(1, 'somme', ['produit', 'probabilité', 'évènement'], {'a': 2, 'b': 5})
    + specs_vf(2, True) + specs_vf(3, False),
    description='Une variable aléatoire associe un nombre réel à chaque issue')))

# D2 — la somme des probabilités d'une loi vaut 1, 1SPE-348
TABLE_D2 = ('La loi de probabilité d\'une variable aléatoire $X$ est donnée par le tableau '
            'suivant.\n\n| $x_i$ | ${{x1}}$ | ${{x2}}$ | ${{x3}}$ |\n|---|---|---|---|\n'
            '| $P(X=x_i)$ | ${{eval:a/10;d}}$ | ${{eval:b/10;d}}$ | $p$ |\n\n')
ERR_D2_SOMME = ('Tu as additionné les deux probabilités connues : il faut encore retirer cette '
                'somme de $1$.')
ERR_D2_UNE = 'Tu n\'as retiré de $1$ qu\'une des deux probabilités connues.'
MODELES.append(('D2-cours-somme-des-probabilites-d-une-loi', modele(
    'Cours : la somme des probabilités d\'une loi vaut 1', LOI, '1SPE-348', 1,
    [vrai_faux('$X$ prend les valeurs $x_1$, $x_2$, …, $x_n$. Alors '
               '$P(X=x_1)+P(X=x_2)+\\cdots+P(X=x_n)=1$.', True,
               ' : les évènements $\\{X=x_1\\}$, …, $\\{X=x_n\\}$ se partagent toutes les issues, '
               'la somme de leurs probabilités vaut $1$.',
               'Les évènements $\\{X=x_i\\}$ recouvrent-ils toutes les issues ?'),
     case(TABLE_D2 + 'Calcule $p$. ' + REPONSE + '\n\n$p=?$',
          '{{eval:(10-a-b)/10}}',
          [erreur('{{eval:(a+b)/10}}', ERR_D2_SOMME, 'Somme des probabilités connues'),
           erreur('{{eval:(10-a)/10}}', ERR_D2_UNE, 'Une seule probabilité retirée')],
          ['La somme des probabilités de la loi vaut $1$ : '
           '${{eval:a/10;d}}+{{eval:b/10;d}}+p=1$.',
           'Donc $p=1-{{eval:a/10;d}}-{{eval:b/10;d}}=' + PRIMAIRE
           + '{ {{eval:(10-a-b)/10;d}} }$.'],
          'Que vaut la somme de toutes les probabilités d\'une loi ?',
          [var('x1', '-3..0'), var('x2', '1..4'), var('x3', '5..9'), var('a', '1..7'),
           var('b', '1..7')],
          ['a+b <= 9', 'a+b != 5', '2*a+b != 10']),
     vrai_faux('Une des probabilités de la loi d\'une variable aléatoire peut être '
               'négative.', False,
               ' : une probabilité est toujours comprise entre $0$ et $1$. Ce sont les '
               '**valeurs** $x_i$ qui peuvent être négatives.',
               'Une probabilité est-elle un nombre quelconque ?')],
    specs_vf(0, True)
    + specs_case(1, {'x1': -1, 'x2': 2, 'x3': 6, 'a': 2, 'b': 5}, Fr(3, 10),
                 [(Fr(7, 10), ERR_D2_SOMME, 'somme'), (Fr(8, 10), ERR_D2_UNE, 'une seule')])
    + [spec('Fraction 3/10', 1, '\\frac{3}{10}', 'correct',
            {'x1': -1, 'x2': 2, 'x3': 6, 'a': 2, 'b': 5})]
    + specs_vf(2, False),
    description='La somme des probabilités d\'une loi vaut 1 ; probabilité manquante',
    decimal=True)))

# D3 — P(X ⩽ a) et P(X > a), 1SPE-428
TABLE_D3 = ('La loi de probabilité d\'une variable aléatoire $X$ est donnée par le tableau '
            'suivant.\n\n| $x_i$ | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n'
            '| $P(X=x_i)$ | ${{eval:p1/10;d}}$ | ${{eval:p2/10;d}}$ | ${{eval:p3/10;d}}$ | '
            '${{eval:p4/10;d}}$ |\n\n')
ERR_D3_EGAL = 'Tu n\'as pris que la valeur $2$ : « inférieur ou égal à $2$ » compte aussi $1$.'
ERR_D3_STRICT = 'Tu as oublié la valeur $2$ : « inférieur ou égal » l\'inclut.'
ERR_D3_AUTRE = ('Tu as additionné les probabilités des valeurs plus grandes que $2$ : c\'est '
                'l\'évènement contraire.')
MODELES.append(('D3-cours-probabilite-x-inferieur-ou-egal', modele(
    'Cours : calculer P(X ⩽ a) et P(X > a)', LOI, '1SPE-428', 1,
    [choix('$X$ prend les valeurs $0$, $1$, $2$, $3$ et $4$. $P(X\\leqslant 2)$ est égale à :',
           '$P(X=0)+P(X=1)+P(X=2)$',
           ['$P(X=2)$', '$P(X=0)+P(X=1)$', '$P(X=2)+P(X=3)+P(X=4)$'],
           ['L\'évènement $\\{X\\leqslant 2\\}$ est réalisé quand $X$ vaut $0$, $1$ ou $2$ : on '
            'additionne les trois probabilités.'],
           'Quelles valeurs de $X$ réalisent l\'évènement $\\{X\\leqslant 2\\}$ ?'),
     choix('Soit $a$ un nombre réel. $P(X>a)$ est égale à :',
           '$1-P(X\\leqslant a)$',
           ['$1-P(X<a)$', '$1-P(X\\geqslant a)$', '$P(X\\leqslant a)-1$'],
           ['L\'évènement contraire de $\\{X>a\\}$ est $\\{X\\leqslant a\\}$ (la valeur $a$ '
            'elle-même y est), donc $P(X>a)=1-P(X\\leqslant a)$.'],
           'Quel est l\'évènement contraire de $\\{X>a\\}$ ?'),
     case(TABLE_D3 + 'Calcule $P(X\\leqslant 2)$. ' + REPONSE + '\n\n$P(X\\leqslant 2)=?$',
          '{{eval:(p1+p2)/10}}',
          [erreur('{{eval:p2/10}}', ERR_D3_EGAL, 'Seulement X = 2'),
           erreur('{{eval:p1/10}}', ERR_D3_STRICT, 'Inégalité prise stricte'),
           erreur('{{eval:(p3+p4)/10}}', ERR_D3_AUTRE, 'Évènement contraire')],
          ['$\\{X\\leqslant 2\\}$ est réalisé quand $X$ vaut $1$ ou $2$.',
           '$P(X\\leqslant 2)=P(X=1)+P(X=2)={{eval:p1/10;d}}+{{eval:p2/10;d}}=' + PRIMAIRE
           + '{ {{eval:(p1+p2)/10;d}} }$.'],
          'Liste les valeurs de $X$ qui sont inférieures ou égales à $2$.',
          [var('p1', '1..4'), var('p2', '1..4'), var('p3', '1..4'),
           var('p4', '{{eval:10-p1-p2-p3}}')],
          ['p4 >= 1', 'p1 != p2', 'p1+p2 != 5', 'p2 != 10-p1-p2', 'p1 != 10-p1-p2'])],
    specs_choix(0, 'trois probabilités', ['seulement X = 2', 'inégalité stricte', 'contraire'])
    + specs_choix(1, 'contraire', ['contraire strict', 'mauvais contraire', 'signe'])
    + specs_case(2, {'p1': 1, 'p2': 3, 'p3': 4, 'p4': 2}, Fr(4, 10),
                 [(Fr(3, 10), ERR_D3_EGAL, 'seulement X = 2'),
                  (Fr(1, 10), ERR_D3_STRICT, 'stricte'),
                  (Fr(6, 10), ERR_D3_AUTRE, 'contraire')]),
    description='P(X ⩽ a) somme des P(X = xᵢ) ; P(X > a) par le contraire',
    decimal=True)))

# D4 — valeurs possibles d'une variable aléatoire, 1SPE-354
HINT_D4 = 'Cherche la plus petite et la plus grande valeur possibles, puis celles entre les deux.'
MODELES.append(('D4-cours-valeurs-possibles', modele(
    'Cours : valeurs possibles d\'une variable aléatoire', VA, '1SPE-354', 1,
    [choix('On lance ${{n}}$ fois une pièce et on note $X$ le nombre de Pile obtenus. Les valeurs '
           'possibles de $X$ sont :',
           'les entiers de $0$ à ${{n}}$',
           ['les entiers de $1$ à ${{n}}$', '$0$ et ${{n}}$ seulement',
            'les entiers de $0$ à ${{eval:2*n}}$'],
           ['On peut n\'obtenir aucun Pile ($X=0$) ou que des Pile ($X={{n}}$), et toutes les '
            'valeurs entre les deux : $X$ prend les entiers de ' + PRIMAIRE
            + '{0}$ à $' + PRIMAIRE + '{ {{n}} }$.'],
           HINT_D4, [var('n', '2..4')]),
     choix('Pour jouer, on paie ${{m}}$ € puis on lance un dé équilibré : si on obtient $6$, on '
           'reçoit ${{a}}$ €, sinon on ne reçoit rien. On note $G$ le gain algébrique du joueur '
           '(ce qu\'il reçoit moins ce qu\'il a payé). Les valeurs possibles de $G$ sont :',
           '${{eval:a-m}}$ et $-{{m}}$',
           ['${{a}}$ et $0$', '${{a}}$ et $-{{m}}$', '${{eval:a-m}}$ et $0$'],
           ['Avec un $6$ : $G={{a}}-{{m}}={{eval:a-m}}$. Sinon : $G=0-{{m}}=-{{m}}$.',
            'Les valeurs de $G$ sont ' + PRIMAIRE + '{ {{eval:a-m}} }$ et ' + PRIMAIRE
            + '{-{{m}} }$ : le gain algébrique tient compte de la mise.'],
           'Le gain algébrique retire toujours la mise de ce qu\'on reçoit.',
           [var('a', '5..12'), var('m', '1..4')]),
     choix('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire au hasard '
           'deux boules, l\'une après l\'autre, sans remise. On note $X$ le nombre de boules '
           'rouges tirées. Les valeurs possibles de $X$ sont :',
           '$0$, $1$ et $2$',
           ['$1$ et $2$', 'les entiers de $0$ à ${{r}}$', '$0$ et $2$'],
           ['On tire deux boules : aucune, une ou deux peuvent être rouges (il y a au moins '
            'deux boules de chaque couleur). $X$ prend les valeurs ' + PRIMAIRE + '{0}$, '
            + PRIMAIRE + '{1}$ et ' + PRIMAIRE + '{2}$.'],
           HINT_D4, [var('r', '3..6'), var('v', '2..6')])],
    specs_choix(0, 'de 0 à n', ['sans 0', 'extrêmes', 'double'], {'n': 3})
    + specs_choix(1, 'gain algébrique', ['sans mise', 'mélange', 'perte oubliée'],
                  {'a': 8, 'm': 2})
    + specs_choix(2, '0, 1, 2', ['sans 0', 'jusqu\'à r', 'sans 1'], {'r': 4, 'v': 3}),
    description='Donner les valeurs possibles d\'une variable aléatoire en situation')))

# =============================================================================================
# E. Espérance · Cours
# =============================================================================================

HINT_E1 = 'L\'espérance est une moyenne des valeurs, chacune pondérée par sa probabilité.'

# E1 — formule de l'espérance, 1SPE-349
MODELES.append(('E1-cours-formule-esperance', modele(
    'Cours : formule de l\'espérance', ESP, '1SPE-349', 1,
    [choix('$X$ prend les valeurs $x_1$, $x_2$, …, $x_n$. L\'espérance $E(X)$ est égale à :',
           '$x_1P(X=x_1)+x_2P(X=x_2)+\\cdots+x_nP(X=x_n)$',
           ['$\\dfrac{x_1+x_2+\\cdots+x_n}{n}$', '$P(X=x_1)+P(X=x_2)+\\cdots+P(X=x_n)$',
            '$x_1+x_2+\\cdots+x_n$'],
           ['$E(X)$ est la somme des valeurs $x_i$, chacune multipliée par sa probabilité '
            '$P(X=x_i)$.',
            '$\\dfrac{x_1+\\cdots+x_n}{n}$ ne convient que si les valeurs sont équiprobables ; '
            'la somme des probabilités vaut toujours $1$.'],
           HINT_E1),
     choix('La loi de probabilité d\'une variable aléatoire $X$ est donnée par le tableau '
           'suivant.\n\n| $x_i$ | ${{x1}}$ | ${{x2}}$ | ${{x3}}$ |\n|---|---|---|---|\n'
           '| $P(X=x_i)$ | ${{eval:a/10;d}}$ | ${{eval:b/10;d}}$ | ${{eval:c/10;d}}$ |\n\n'
           'Quel calcul donne $E(X)$ ?',
           '${{x1}}\\times{{eval:a/10;d}}+{{x2}}\\times{{eval:b/10;d}}+{{x3}}\\times'
           '{{eval:c/10;d}}$',
           ['$\\dfrac{ {{x1}}+{{x2}}+{{x3}} }{3}$', '${{x1}}+{{x2}}+{{x3}}$',
            '${{eval:a/10;d}}+{{eval:b/10;d}}+{{eval:c/10;d}}$'],
           ['On multiplie chaque valeur par sa probabilité, puis on additionne.'],
           HINT_E1,
           [var('x1', '1..3'), var('x2', '4..6'), var('x3', '7..9'), var('a', '1..5'),
            var('b', '1..5'), var('c', '{{eval:10-a-b}}')],
           ['c >= 1', 'a != b'])],
    specs_choix(0, 'somme pondérée', ['moyenne simple', 'somme des probabilités',
                                      'somme des valeurs'])
    + specs_choix(1, 'somme pondérée', ['moyenne simple', 'somme des valeurs',
                                        'somme des probabilités'],
                  {'x1': 2, 'x2': 5, 'x3': 8, 'a': 2, 'b': 5, 'c': 3}),
    description='E(X) = somme des xᵢ × P(X = xᵢ)')))

# E1b — carte : définition de l'espérance, 1SPE-349
VERSO_E = [
    'Si $X$ prend les valeurs $x_1$, $x_2$, …, $x_n$, son **espérance** est\n\n'
    '$$E(X)=x_1P(X=x_1)+x_2P(X=x_2)+\\cdots+x_nP(X=x_n)=\\sum_{i=1}^{n}x_i\\,P(X=x_i).$$',
    'C\'est la moyenne des valeurs de $X$ pondérées par leurs probabilités : sur un grand nombre '
    'de répétitions de l\'expérience, la moyenne des valeurs obtenues est proche de $E(X)$.',
]
MODELES.append(('E1b-cours-carte-definition-esperance', modele(
    'Cours : définition de l\'espérance (carte)', ESP, '1SPE-349', 1,
    [carte('Donne la définition de l\'espérance $E(X)$ d\'une variable aléatoire $X$.', VERSO_E,
           HINT_E1),
     carte('Comment calcule-t-on l\'espérance d\'une variable aléatoire à partir de sa loi ?',
           VERSO_E, HINT_E1)],
    [], carte=True, description='Carte de cours : formule et sens de l\'espérance')))

# E2 — vrai ou faux sur l'espérance, 1SPE-349
HINT_E2 = 'L\'espérance est une moyenne pondérée des valeurs de $X$.'
MODELES.append(('E2-cours-vrai-faux-esperance', modele(
    'Cours : vrai ou faux sur l\'espérance', ESP, '1SPE-349', 1,
    [vrai_faux('L\'espérance d\'une variable aléatoire $X$ est toujours une des valeurs prises '
               'par $X$.', False,
               ' : avec un dé équilibré, $E(X)=3{,}5$, que $X$ ne prend jamais.', HINT_E2),
     vrai_faux('L\'espérance de $X$ est comprise entre la plus petite et la plus grande valeur '
               'prise par $X$.', True,
               ' : une moyenne pondérée de nombres est toujours entre le plus petit et le plus '
               'grand d\'entre eux.', HINT_E2),
     vrai_faux('Si toutes les valeurs prises par $X$ sont positives, alors '
               '$E(X)\\geqslant 0$.', True,
               ' : $E(X)$ est une somme de produits $x_iP(X=x_i)$, tous positifs.', HINT_E2),
     vrai_faux('L\'espérance d\'une variable aléatoire est toujours positive.', False,
               ' : un jeu défavorable a un gain algébrique d\'espérance négative.', HINT_E2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    description='Ce que l\'espérance est, et ce qu\'elle n\'est pas')))

# E3 — linéarité, 1SPE-351
ERR_E3_SANS_B = 'Tu as oublié d\'ajouter la constante.'
ERR_E3_SANS_A = 'Tu as oublié de multiplier l\'espérance par le coefficient.'
ERR_E3_TOUT = 'Tu as aussi multiplié la constante : seul $X$ est multiplié par le coefficient.'
HINT_E3 = 'La linéarité de l\'espérance : $E(aX+b)=aE(X)+b$.'
MODELES.append(('E3-cours-linearite-esperance', modele(
    'Cours : linéarité de l\'espérance', ESP, '1SPE-351', 2,
    [choix('Soit $X$ une variable aléatoire, $a$ et $b$ deux réels. $E(aX+b)$ est égale à :',
           '$aE(X)+b$', ['$aE(X)$', '$a^2E(X)+b$', '$E(X)+b$'],
           ['Par linéarité de l\'espérance, $E(aX+b)=aE(X)+b$.'],
           'Pense à un gain multiplié par $a$, puis augmenté de $b$ : que devient la moyenne ?'),
     case('Une variable aléatoire $X$ a pour espérance $E(X)={{k}}$. On pose '
          '$Y={{a}}X{{if:b>0|+}}{{b}}$.\n\nCalcule $E(Y)$.\n\n$E(Y)=?$',
          '{{eval:a*k+b}}',
          [erreur('{{eval:a*k}}', ERR_E3_SANS_B, 'Constante oubliée'),
           erreur('{{eval:k+b}}', ERR_E3_SANS_A, 'Coefficient oublié'),
           erreur('{{eval:a*(k+b)}}', ERR_E3_TOUT, 'Constante multipliée')],
          ['Par linéarité, $E(Y)={{a}}E(X){{if:b>0|+}}{{b}}={{a}}\\times{{k}}{{if:b>0|+}}{{b}}='
           + PRIMAIRE + '{ {{eval:a*k+b}} }$.'],
          HINT_E3,
          [var('k', '2..9'), var('a', '2..5'), var('b', '-9..9')],
          ['b != 0', 'a*k != k+b', 'k+b != a*k+a*b', 'a*k+b != a*(k+b)']),
     case('Une variable aléatoire $X$ a pour espérance $E(X)={{k}}$. On pose '
          '$Y={{b}}-{{a}}X$.\n\nCalcule $E(Y)$.\n\n$E(Y)=?$',
          '{{eval:b-a*k}}',
          [erreur('{{eval:-a*k}}', ERR_E3_SANS_B, 'Constante oubliée'),
           erreur('{{eval:b-k}}', ERR_E3_SANS_A, 'Coefficient oublié'),
           erreur('{{eval:a*k-b}}', 'Tu as changé les signes : le résultat vaut la constante moins '
                  'le coefficient fois l\'espérance.', 'Signes inversés')],
          ['$Y=-{{a}}X+{{b}}$ ; par linéarité, $E(Y)=-{{a}}E(X)+{{b}}=-{{a}}\\times{{k}}+{{b}}='
           + PRIMAIRE + '{ {{eval:b-a*k}} }$.'],
          HINT_E3,
          [var('k', '2..9'), var('a', '2..5'), var('b', '1..20')],
          ['b != a*k', '-a*k != b-k'])],
    specs_choix(0, 'aE(X) + b', ['constante oubliée', 'carré', 'coefficient oublié'])
    + specs_case(1, {'k': 4, 'a': 3, 'b': 5}, 17,
                 [(12, ERR_E3_SANS_B, 'constante oubliée'), (9, ERR_E3_SANS_A, 'coefficient'),
                  (27, ERR_E3_TOUT, 'constante multipliée')])
    + specs_case(2, {'k': 3, 'a': 2, 'b': 10}, 4,
                 [(-6, ERR_E3_SANS_B, 'constante oubliée'), (7, ERR_E3_SANS_A, 'coefficient'),
                  (-4, 'Tu as changé les signes : le résultat vaut la constante moins le coefficient '
                   'fois l\'espérance.', 'signes')]),
    description='E(aX + b) = aE(X) + b')))

# E4 — jeu équitable, favorable, 1SPE-358
HINT_E4 = 'Que gagne en moyenne le joueur, partie après partie, selon le signe de $E(G)$ ?'
PROPS_JEU = ['favorable au joueur', 'défavorable au joueur', 'équitable',
             'impossible à qualifier sans la mise']


def jeu(signe, bonne, explication):
    return {'statement': 'On note $G$ le gain algébrique d\'un joueur pour une partie d\'un jeu. '
                         'On a calculé $E(G)=' + signe + '{{eval:g/10;d}}$. Le jeu est :'
                         '\n\n```choix\nmelanger: non\n' + ''.join('- ' + p + '\n'
                                                                    for p in PROPS_JEU)
                         + '```',
            'variables': [var('g', '1..25')], 'conditions': [],
            'blanks': [{'expectedAnswer': str(bonne)}],
            'correction': {'steps': [explication]}, 'hint': HINT_E4}


MODELES.append(('E4-cours-jeu-equitable', modele(
    'Cours : jeu équitable, favorable ou défavorable', ESP, '1SPE-358', 1,
    [choix('On note $G$ le gain algébrique d\'un joueur pour une partie. Le jeu est '
           '**équitable** lorsque :',
           '$E(G)=0$',
           ['$E(G)>0$', 'la probabilité de gagner est égale à $\\dfrac{1}{2}$',
            'le gain maximal est égal à la mise'],
           ['Un jeu est équitable quand le gain moyen est nul : $E(G)=0$. Il est favorable au '
            'joueur si $E(G)>0$, défavorable si $E(G)<0$.'],
           HINT_E4),
     jeu('', 0, '$E(G)>0$ : en moyenne, sur un grand nombre de parties, le joueur gagne de '
                'l\'argent. Le jeu est **favorable** au joueur.'),
     jeu('-', 1, '$E(G)<0$ : en moyenne, sur un grand nombre de parties, le joueur perd de '
                 'l\'argent. Le jeu est **défavorable** au joueur.')],
    specs_choix(0, 'E(G) = 0', ['favorable', 'une chance sur deux', 'gain maximal'])
    + [spec('favorable', 1, '0', 'correct', {'g': 7}),
       spec('Erreur : défavorable', 1, '1', 'incorrect', {'g': 7}),
       spec('Erreur : équitable', 1, '2', 'incorrect', {'g': 7}),
       spec('défavorable', 2, '1', 'correct', {'g': 12}),
       spec('Erreur : favorable', 2, '0', 'incorrect', {'g': 12}),
       spec('Erreur : sans la mise', 2, '3', 'incorrect', {'g': 12})],
    description='Le signe de E(G) dit si un jeu est équitable, favorable ou défavorable')))

# E5 — gain algébrique, 1SPE-358
ERR_E5_MISE = 'Tu as oublié de retirer la mise.'
ERR_E5_ENVERS = 'Tu as calculé la mise moins ce qu\'on reçoit : c\'est l\'inverse.'
ERR_E5_PLUS = 'Tu as ajouté la mise au lieu de la retirer.'
HINT_E5 = 'Le gain algébrique est $G=X-m$ ; utilise la linéarité de l\'espérance.'
MODELES.append(('E5-cours-esperance-gain-algebrique', modele(
    'Cours : espérance du gain algébrique', ESP, '1SPE-358', 2,
    [choix('Pour jouer, on paie une mise de $m$ euros, puis on reçoit $X$ euros, où $X$ est une '
           'variable aléatoire. Le gain algébrique est $G=X-m$. $E(G)$ est égale à :',
           '$E(X)-m$', ['$E(X)$', '$E(X)+m$', '$m-E(X)$'],
           ['Par linéarité de l\'espérance, $E(G)=E(X-m)=E(X)-m$.'],
           HINT_E5),
     case('Pour jouer, on paie ${{m}}$ €, puis on reçoit $X$ euros, où $X$ est une variable '
          'aléatoire d\'espérance $E(X)={{eval:q/10;d}}$. On note $G$ le gain algébrique du '
          'joueur.\n\nCalcule $E(G)$. ' + REPONSE + '\n\n$E(G)=?$',
          '{{eval:q/10-m}}',
          [erreur('{{eval:q/10}}', ERR_E5_MISE, 'Mise oubliée'),
           erreur('{{eval:m-q/10}}', ERR_E5_ENVERS, 'Soustraction à l\'envers'),
           erreur('{{eval:q/10+m}}', ERR_E5_PLUS, 'Mise ajoutée')],
          ['$G=X-{{m}}$, donc $E(G)=E(X)-{{m}}={{eval:q/10;d}}-{{m}}=' + PRIMAIRE
           + '{ {{eval:q/10-m;d}} }$.'],
          HINT_E5, [var('m', '1..8'), var('q', '5..95')],
          ['q != 10*m', 'mod(q,10) != 0'])],
    specs_choix(0, 'E(X) - m', ['mise oubliée', 'mise ajoutée', 'envers'])
    + specs_case(1, {'m': 3, 'q': 25}, Fr(-1, 2),
                 [(Fr(5, 2), ERR_E5_MISE, 'mise oubliée'), (Fr(1, 2), ERR_E5_ENVERS, 'envers'),
                  (Fr(11, 2), ERR_E5_PLUS, 'mise ajoutée')]),
    description='E(G) = E(X) − m', decimal=True)))

# E6 — unité et sens de l'espérance, 1SPE-349
HINT_E6 = 'L\'espérance est une moyenne des valeurs de $X$.'
MODELES.append(('E6-cours-unite-et-sens-esperance', modele(
    'Cours : unité et sens de l\'espérance', ESP, '1SPE-349', 1,
    [choix('$X$ est la masse, en grammes, d\'une pomme prise au hasard dans une récolte. '
           '$E(X)$ s\'exprime :',
           'en grammes', ['en grammes carrés', 'sans unité, c\'est une probabilité',
                          'en pourcentage'],
           ['$E(X)$ est une moyenne des valeurs de $X$ : elle a la même unité que $X$, le '
            'gramme.'],
           HINT_E6),
     choix('$X$ est la durée d\'attente, en minutes, d\'un client à un guichet, et '
           '$E(X)={{t}}$. Ce résultat signifie que :',
           'sur un grand nombre de clients, la durée d\'attente moyenne est proche de ${{t}}$ '
           'minutes',
           ['chaque client attend ${{t}}$ minutes',
            'la durée d\'attente la plus probable est ${{t}}$ minutes',
            'un client a une chance sur ${{t}}$ d\'attendre'],
           ['L\'espérance est la moyenne des valeurs de $X$ que l\'on obtiendrait sur un grand '
            'nombre de répétitions : ici, sur beaucoup de clients, l\'attente moyenne est '
            'proche de ${{t}}$ minutes. Chaque client peut attendre plus ou moins.'],
           HINT_E6, [var('t', '3..12')]),
     vrai_faux('L\'espérance d\'une variable aléatoire est une probabilité.', False,
               ' : $E(X)$ est une moyenne des **valeurs** de $X$ (un gain, une durée…), avec '
               'l\'unité de $X$ ; elle peut dépasser $1$ ou être négative.', HINT_E6)],
    specs_choix(0, 'grammes', ['carrés', 'probabilité', 'pourcentage'])
    + specs_choix(1, 'moyenne sur un grand nombre', ['chaque client', 'plus probable',
                                                     'une chance sur'], {'t': 5})
    + specs_vf(2, False),
    description='L\'espérance a l\'unité de X et se lit comme une moyenne à long terme')))

# =============================================================================================
# F. Variance et écart type · Cours
# =============================================================================================

# F1 — König-Huygens, 1SPE-352
ERR_F1_SANS_CARRE = 'Tu as retiré l\'espérance sans l\'élever au carré.'
ERR_F1_ENVERS = 'Tu as fait la soustraction dans l\'autre sens : une variance est positive.'
ERR_F1_DOUBLE = 'Tu as multiplié l\'espérance par $2$ au lieu de l\'élever au carré.'
HINT_F1 = ('La formule de König-Huygens : la variance est « la moyenne des carrés moins le '
           'carré de la moyenne ».')
MODELES.append(('F1-cours-konig-huygens', modele(
    'Cours : formule de König-Huygens', VAR, '1SPE-352', 2,
    [choix('Pour toute variable aléatoire $X$, la formule de König-Huygens s\'écrit :',
           '$V(X)=E\\left(X^2\\right)-\\left(E(X)\\right)^2$',
           ['$V(X)=\\left(E(X)\\right)^2-E\\left(X^2\\right)$',
            '$V(X)=E\\left(X^2\\right)+\\left(E(X)\\right)^2$',
            '$V(X)=E\\left(X^2\\right)-E(X)$'],
           ['$V(X)=E\\left(X^2\\right)-\\left(E(X)\\right)^2$ : la moyenne des carrés moins le '
            'carré de la moyenne.'],
           HINT_F1),
     vrai_faux('Pour toute variable aléatoire $X$, $E\\left(X^2\\right)='
               '\\left(E(X)\\right)^2$.', False,
               ' : leur différence est la variance $V(X)$, qui n\'est nulle que si $X$ est '
               'constante. Avec $X$ valant $0$ ou $2$ avec probabilité $\\dfrac{1}{2}$ : '
               '$E\\left(X^2\\right)=2$ et $\\left(E(X)\\right)^2=1$.', HINT_F1),
     case('Une variable aléatoire $X$ vérifie $E(X)={{u}}$ et $E\\left(X^2\\right)={{s}}$.'
          '\n\nCalcule $V(X)$.\n\n$V(X)=?$',
          '{{eval:s-u^2}}',
          [erreur('{{eval:s-u}}', ERR_F1_SANS_CARRE, 'Espérance non élevée au carré'),
           erreur('{{eval:u^2-s}}', ERR_F1_ENVERS, 'Soustraction à l\'envers'),
           erreur('{{eval:s-2*u}}', ERR_F1_DOUBLE, 'Double au lieu du carré')],
          ['D\'après la formule de König-Huygens, $V(X)=E\\left(X^2\\right)-\\left(E(X)\\right)^2'
           '={{s}}-{{u}}^2={{s}}-{{eval:u^2}}=' + PRIMAIRE + '{ {{eval:s-u^2}} }$.'],
          HINT_F1, [var('u', '3..6'), var('v', '1..20'), var('s', '{{eval:u^2+v}}')])],
    specs_choix(0, 'formule', ['envers', 'somme', 'sans carré'])
    + specs_vf(1, False)
    + specs_case(2, {'u': 4, 'v': 5, 's': 21}, 5,
                 [(17, ERR_F1_SANS_CARRE, 'sans carré'), (-5, ERR_F1_ENVERS, 'envers'),
                  (13, ERR_F1_DOUBLE, 'double')]),
    description='V(X) = E(X²) − E(X)²')))

# F2 — V(aX + b) et σ(aX + b), 1SPE-350
ERR_F2_A = 'Tu as multiplié par le coefficient : la variance se multiplie par son carré.'
ERR_F2_B = 'Ajouter une constante ne change pas la dispersion : elle ne compte pas.'
ERR_F2_AB = ('La variance se multiplie par le carré du coefficient, et la constante ne compte '
             'pas.')
HINT_F2 = ('Ajouter $b$ décale toutes les valeurs sans les écarter ; multiplier par $a$ multiplie '
           'les écarts par $|a|$.')
MODELES.append(('F2-cours-variance-de-ax-plus-b', modele(
    'Cours : variance et écart type de aX + b', VAR, '1SPE-350', 2,
    [choix('Soit $X$ une variable aléatoire, $a$ et $b$ deux réels. $V(aX+b)$ est égale à :',
           '$a^2V(X)$', ['$aV(X)+b$', '$a^2V(X)+b$', '$aV(X)$'],
           ['$V(aX+b)=a^2V(X)$ : la constante $b$ décale les valeurs sans changer leur '
            'dispersion, et les écarts sont multipliés par $a$, leurs carrés par $a^2$.'],
           HINT_F2),
     choix('Soit $X$ une variable aléatoire, $a$ et $b$ deux réels. $\\sigma(aX+b)$ est égal à :',
           '$|a|\\,\\sigma(X)$', ['$a^2\\sigma(X)$', '$a\\sigma(X)+b$', '$|a|\\,\\sigma(X)+b$'],
           ['$\\sigma(aX+b)=\\sqrt{V(aX+b)}=\\sqrt{a^2V(X)}=|a|\\,\\sigma(X)$.'],
           HINT_F2),
     case('Une variable aléatoire $X$ a pour variance $V(X)={{v}}$. On pose $Y={{a}}X+{{b}}$.'
          '\n\nCalcule $V(Y)$.\n\n$V(Y)=?$',
          '{{eval:a^2*v}}',
          [erreur('{{eval:a*v}}', ERR_F2_A, 'Coefficient non élevé au carré'),
           erreur('{{eval:a^2*v+b}}', ERR_F2_B, 'Constante ajoutée'),
           erreur('{{eval:a*v+b}}', ERR_F2_AB, 'Formule de l\'espérance')],
          ['$V(Y)=V({{a}}X+{{b}})={{a}}^2\\times V(X)={{eval:a^2}}\\times{{v}}=' + PRIMAIRE
           + '{ {{eval:a^2*v}} }$.'],
          HINT_F2, [var('v', '2..9'), var('a', '2..4'), var('b', '1..9')],
          ['b != a*v*(a-1)'])],
    specs_choix(0, 'a²V(X)', ['linéaire', 'constante', 'sans carré'])
    + specs_choix(1, '|a|σ(X)', ['carré', 'linéaire', 'constante'])
    + specs_case(2, {'v': 3, 'a': 2, 'b': 5}, 12,
                 [(6, ERR_F2_A, 'sans carré'), (17, ERR_F2_B, 'constante'),
                  (11, ERR_F2_AB, 'formule de l\'espérance')]),
    description='V(aX + b) = a²V(X), σ(aX + b) = |a|σ(X)')))

# F3 — vrai ou faux sur la variance, 1SPE-350
HINT_F3 = ('$V(X)=E\\left((X-E(X))^2\\right)$ est une moyenne de carrés d\'écarts, et '
           '$\\sigma(X)=\\sqrt{V(X)}$.')
MODELES.append(('F3-cours-vrai-faux-variance', modele(
    'Cours : vrai ou faux sur la variance et l\'écart type', VAR, '1SPE-350', 1,
    [vrai_faux('Une variance est toujours positive ou nulle.', True,
               ' : c\'est une moyenne de carrés, $V(X)=E\\left((X-E(X))^2\\right)$.', HINT_F3),
     vrai_faux('Si $X$ est une durée en minutes, $\\sigma(X)$ s\'exprime en minutes.', True,
               ' : l\'écart type est la racine carrée de la variance, il a l\'unité de $X$.',
               HINT_F3),
     vrai_faux('Si $X$ est une durée en minutes, $V(X)$ s\'exprime en minutes.', False,
               ' : la variance est une moyenne de **carrés** d\'écarts, elle s\'exprime en '
               'minutes au carré. C\'est l\'écart type qui s\'exprime en minutes.', HINT_F3),
     vrai_faux('Si $X$ prend toujours la même valeur, alors $V(X)=0$.', True,
               ' : $X$ est alors toujours égale à son espérance, tous les écarts sont nuls.',
               HINT_F3),
     vrai_faux('Si $V(X)=4$, alors $\\sigma(X)=16$.', False,
               ' : $\\sigma(X)=\\sqrt{V(X)}=\\sqrt{4}=2$.', HINT_F3)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True)
    + specs_vf(4, False),
    description='Signe, unité et sens de la variance et de l\'écart type')))

# F4 — comparer la dispersion de deux lois, 1SPE-350
HINT_F4 = 'L\'écart type mesure à quel point les valeurs s\'écartent de l\'espérance.'


def deux_lois(petit, grand, bonne_y):
    """Deux lois de même espérance m ; `bonne_y` : Y est la plus dispersée."""
    dx, dy = (petit, grand) if bonne_y else (grand, petit)
    tab = lambda nom, d: (
        '| $' + nom.lower() + '_i$ | ${{eval:m-' + d + '}}$ | ${{m}}$ | ${{eval:m+' + d + '}}$ |'
        '\n|---|---|---|---|\n| $P(' + nom + '=' + nom.lower() + '_i)$ | $0{,}25$ | $0{,}5$ | '
        '$0{,}25$ |\n\n')
    enonce = ('Voici les lois de deux variables aléatoires $X$ et $Y$, qui ont la même '
              'espérance ${{m}}$.\n\n' + tab('X', dx) + tab('Y', dy)
              + 'Sans calcul, laquelle a le plus grand écart type ?')
    gagnante, autre = ('Y', 'X') if bonne_y else ('X', 'Y')
    return choix(enonce, '$' + gagnante + '$',
                 ['$' + autre + '$', 'Elles ont le même écart type.',
                  'On ne peut pas savoir sans calculer.'],
                 ['Les valeurs de $' + gagnante + '$ s\'écartent davantage de l\'espérance '
                  '${{m}}$ (avec les mêmes probabilités) : $' + gagnante + '$ est plus '
                  'dispersée, son écart type est ' + PRIMAIRE + '{\\text{le plus grand}}$.'],
                 HINT_F4, [var('m', '5..20'), var('d', '1..2'), var('D', '5..9')])


MODELES.append(('F4-cours-comparer-deux-dispersions', modele(
    'Cours : comparer la dispersion de deux lois', VAR, '1SPE-350', 1,
    [choix('L\'écart type $\\sigma(X)$ d\'une variable aléatoire $X$ mesure :',
           'la dispersion des valeurs de $X$ autour de son espérance',
           ['la valeur moyenne de $X$', 'la probabilité de la valeur la plus fréquente',
            'l\'écart entre la plus grande et la plus petite valeur de $X$'],
           ['Plus les valeurs de $X$ s\'écartent de $E(X)$, plus $\\sigma(X)$ est grand : '
            'l\'écart type mesure la **dispersion** autour de l\'espérance.'],
           HINT_F4),
     deux_lois('d', 'D', True),
     deux_lois('d', 'D', False)],
    specs_choix(0, 'dispersion', ['moyenne', 'probabilité', 'étendue'])
    + specs_choix(1, 'Y', ['X', 'même', 'sans calcul'], {'m': 10, 'd': 1, 'D': 6})
    + specs_choix(2, 'X', ['Y', 'même', 'sans calcul'], {'m': 10, 'd': 2, 'D': 7}),
    description='L\'écart type mesure la dispersion ; comparer deux lois sans calcul')))


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
