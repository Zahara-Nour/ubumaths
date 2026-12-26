"""Écrit les 5 modèles du lot 1 « programmes Python à écrire, sans hasard » de la seconde
dans scripts/questions/2de-programmes-1/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-2de-programmes » (journal docs/archive/wip/questions-2de-programmes-progress.md),
décisions D1 et D2 de David (2026-11-29) : un modèle par point, rangé sur le nœud du point ;
énoncé en mots, début de fonction fourni (`depart:`), 2-3 variations ; boucle exigée pour 226
et 227 ; niveaux après ceux déjà présents sur le nœud (relevé prod du 2026-11-29).

| # | Point | Titre                                          | Niv. | Nœud du modèle                                       |
| 1 | 2-414 | Écrire une suite d'instructions en Python      | 4    | Algorithmique > Variables et instructions (notion)   |
| 2 | 2-225 | Écrire une formule en Python                   | 4    | … > Variables et instructions > variables et affect. |
| 3 | 2-226 | Écrire une boucle bornée en Python             | 4    | Algorithmique > Boucles > boucle bornée              |
| 4 | 2-227 | Écrire une boucle non bornée en Python         | 4    | Algorithmique > Boucles > boucle non bornée          |
| 5 | 2-231 | Écrire une fonction simple en Python           | 4    | Algorithmique > Fonctions Python > définir une fonct.|

Bornes (2de.json) : « Aucune connaissance sur les listes n'est exigée » → ni liste ni tuple.

Case Python (outil 49, docs/systeme/ubumark.md § « Programme Python exécuté ») : pas de `blanks`,
pas de spec exigée ; la solution n'est JAMAIS exécutée par `checkTemplate` → ce script la fait
tourner lui-même (`verifier`) sur tous les tirages des variables : la solution doit répondre à
chaque essai, chaque ERREUR TYPIQUE doit rater au moins un essai, le départ aussi (un départ
déjà juste n'est pas une réponse). `{{…}}` est collé tel quel dans le code : nombres entiers
seulement. Flottants : le juge compare avec une tolérance ; les seuils des boucles non bornées
sont choisis pour qu'aucun essai ne tombe sur une égalité exacte.

    python3 docs/archive/wip/questions-2de-programmes/lot-2de-programmes-1.py scripts/questions/2de-programmes-1
"""
import itertools
import json
import os
import re
import signal
import sys

DOSSIER = sys.argv[1]


# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['2'], 'level': level, 'delay': 180, 'status': 'draft',
                 'variations': [v['json'] for v in variations]}, variations


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def bloc(fonction, depart, solution, essais, exiger=None):
    def litteral(code):
        return '|\n' + '\n'.join('  ' + l if l else '' for l in code.strip('\n').split('\n'))
    lignes = ['```python-a-ecrire', 'fonction: ' + fonction,
              'depart: ' + litteral(depart), 'solution: ' + litteral(solution),
              'essais: ' + ' ; '.join(essais)]
    if exiger:
        lignes.append('exiger: ' + exiger)
    return '\n'.join(lignes) + '\n```'


def variation(consigne, variables, fonction, depart, solution, essais, erreurs, steps, hint,
              exiger=None):
    """`erreurs` : programmes faux typiques (pour la vérification seulement)."""
    statement = consigne + '\n\n' + bloc(fonction, depart, solution, essais, exiger)
    return {'json': {'statement': statement, 'variables': variables,
                     'correction': {'steps': steps}, 'hint': hint},
            'check': {'fonction': fonction, 'depart': depart, 'solution': solution,
                      'essais': essais, 'erreurs': erreurs, 'variables': variables,
                      'exiger': exiger}}


def euros(x):
    return '$' + x + '~\\unit{€}$'


# ---------------------------------------------------------------------------
# 1. 2-414 : concevoir et écrire une séquence d'instructions
# ---------------------------------------------------------------------------

V414_CALCUL = variation(
    'Voici un programme de calcul :\n\n'
    '- choisir un nombre ;\n- lui ajouter ${{a}}$ ;\n- multiplier le résultat par ${{b}}$ ;\n'
    '- soustraire ${{c}}$ au résultat.\n\n'
    'Écris la fonction `programme(x)` qui renvoie le résultat obtenu en partant du nombre `x`.',
    [var('a', '2..9'), var('b', '2..5'), var('c', '1..9')],
    'programme',
    'def programme(x):\n    ...\n    return ...',
    'def programme(x):\n    y = x + {{a}}\n    y = y * {{b}}\n    y = y - {{c}}\n    return y',
    ['programme(0)', 'programme(3)', 'programme(-2)', 'programme(10)'],
    ['def programme(x):\n    return x + {{a}} * {{b}} - {{c}}',
     'def programme(x):\n    y = x + {{a}}\n    y = y * {{b}}\n    return y',
     'def programme(x):\n    y = x * {{b}}\n    y = y + {{a}}\n    y = y - {{c}}\n    return y'],
    ['Chaque étape devient une affectation qui remplace la valeur de `y` : `y = x + {{a}}`,'
     ' puis `y = y * {{b}}`, puis `y = y - {{c}}`. La fonction renvoie `y`.',
     'Attention à l\'ordre : `x + {{a}} * {{b}}` multiplierait ${{a}}$ seulement, pas la somme.'],
    'Range le résultat de chaque étape dans une variable : `y = x + …`, puis `y = y * …`.')

V414_CARRE = variation(
    'Voici un programme de calcul :\n\n'
    '- choisir un nombre ;\n- calculer son carré ;\n'
    '- ajouter au résultat ${{a}}$ fois le nombre de départ ;\n- soustraire ${{c}}$.\n\n'
    'Écris la fonction `programme(x)` qui renvoie le résultat obtenu en partant du nombre `x`.',
    [var('a', '2..9'), var('c', '1..9')],
    'programme',
    'def programme(x):\n    ...\n    return ...',
    'def programme(x):\n    y = x * x\n    y = y + {{a}} * x\n    y = y - {{c}}\n    return y',
    ['programme(0)', 'programme(1)', 'programme(-3)', 'programme(5)'],
    ['def programme(x):\n    y = x * 2\n    y = y + {{a}} * x\n    y = y - {{c}}\n    return y',
     'def programme(x):\n    y = x * x\n    y = y + {{a}} * y\n    y = y - {{c}}\n    return y',
     'def programme(x):\n    y = x * x\n    y = y + {{a}}\n    y = y - {{c}}\n    return y'],
    ['`y = x * x` range le carré. Le nombre de départ est toujours dans `x` : `y = y + {{a}} * x`'
     ' ajoute ${{a}}$ fois le nombre de départ, puis `y = y - {{c}}`.',
     'Écrire `{{a}} * y` à la deuxième étape multiplierait le carré, pas le nombre de départ.'],
    'Garde le nombre de départ dans `x` et le résultat dans une autre variable : tu as besoin'
    ' de `x` à la troisième étape.')

V414_ACHAT = variation(
    'Dans une boutique en ligne, on applique une remise de ${{r}}~\\%$ sur le prix d\'un article,'
    ' puis on ajoute ' + euros('{{f}}') + ' de frais de livraison.\n\n'
    'Écris la fonction `total(prix)` qui renvoie la somme à payer pour un article de prix `prix`'
    ' (en euros).',
    [var('r', '10|20|25|30|40'), var('f', '3..9')],
    'total',
    'def total(prix):\n    ...\n    return ...',
    'def total(prix):\n    p = prix - prix * {{r}} / 100\n    p = p + {{f}}\n    return p',
    ['total(100)', 'total(40)', 'total(0)'],
    ['def total(prix):\n    p = prix + {{f}}\n    p = p - p * {{r}} / 100\n    return p',
     'def total(prix):\n    p = prix - {{r}}\n    p = p + {{f}}\n    return p',
     'def total(prix):\n    p = prix * {{r}} / 100\n    p = p + {{f}}\n    return p'],
    ['La remise vaut `prix * {{r}} / 100` : `p = prix - prix * {{r}} / 100` donne le prix'
     ' remisé. Puis `p = p + {{f}}` ajoute les frais. La fonction renvoie `p`.',
     'L\'ordre compte : les frais de livraison ne sont pas remisés.'],
    'Calcule d\'abord le prix après la remise, range-le dans une variable, puis ajoute les frais.')

# ---------------------------------------------------------------------------
# 2. 2-225 : écrire une formule combinant des variables
# ---------------------------------------------------------------------------

V225_TVA = variation(
    'Le prix toutes taxes comprises (TTC) d\'un article s\'obtient en ajoutant au prix hors taxes'
    ' (HT) une taxe de ${{t}}~\\%$ du prix HT.\n\n'
    'Écris la fonction `prix_ttc(ht)` qui renvoie le prix TTC d\'un article de prix HT `ht`.',
    [var('t', '10|20')],
    'prix_ttc',
    'def prix_ttc(ht):\n    return ...',
    'def prix_ttc(ht):\n    return ht * (1 + {{t}} / 100)',
    ['prix_ttc(100)', 'prix_ttc(15)', 'prix_ttc(0)'],
    ['def prix_ttc(ht):\n    return ht + {{t}}',
     'def prix_ttc(ht):\n    return ht * {{t}} / 100',
     'def prix_ttc(ht):\n    return ht * 1 + {{t}} / 100'],
    ['La taxe vaut `ht * {{t}} / 100`. Le prix TTC est `ht + ht * {{t}} / 100`,'
     ' c\'est-à-dire `ht * (1 + {{t}} / 100)`.'],
    'Ajouter ${{t}}~\\%$, c\'est ajouter `ht * {{t}} / 100` à `ht`.')

V225_TRAPEZE = variation(
    'L\'aire d\'un trapèze de grande base $B$, de petite base $b$ et de hauteur $h$ est'
    ' $\\dfrac{(B+b)\\times h}{2}$.\n\n'
    'Écris la fonction `aire_trapeze(B, b, h)` qui renvoie cette aire.',
    [],
    'aire_trapeze',
    'def aire_trapeze(B, b, h):\n    return ...',
    'def aire_trapeze(B, b, h):\n    return (B + b) * h / 2',
    ['aire_trapeze(5, 3, 4)', 'aire_trapeze(10, 6, 3)', 'aire_trapeze(7, 2, 5)'],
    ['def aire_trapeze(B, b, h):\n    return B + b * h / 2',
     'def aire_trapeze(B, b, h):\n    return (B + b) * h',
     'def aire_trapeze(B, b, h):\n    return B * b * h / 2'],
    ['Les parenthèses sont nécessaires : `(B + b) * h / 2`. Sans elles, `B + b * h / 2`'
     ' ne multiplierait que `b` par `h`.'],
    'Python respecte les priorités de calcul : place des parenthèses autour de la somme des bases.')

V225_MOYENNE = variation(
    'À un contrôle, la note d\'écrit compte ${{p}}$ fois et la note d\'oral compte ${{q}}$ fois.\n\n'
    'Écris la fonction `moyenne(ecrit, oral)` qui renvoie la moyenne pondérée des deux notes.',
    [var('p', '3|4'), var('q', '1|2'), var('pq', 'eval:p+q')],
    'moyenne',
    'def moyenne(ecrit, oral):\n    return ...',
    'def moyenne(ecrit, oral):\n    return ({{p}} * ecrit + {{q}} * oral) / {{pq}}',
    ['moyenne(10, 10)', 'moyenne(12, 18)', 'moyenne(20, 5)'],
    ['def moyenne(ecrit, oral):\n    return (ecrit + oral) / 2',
     'def moyenne(ecrit, oral):\n    return {{p}} * ecrit + {{q}} * oral / {{pq}}',
     'def moyenne(ecrit, oral):\n    return ({{p}} * ecrit + {{q}} * oral) / 2'],
    ['On multiplie chaque note par son coefficient, on ajoute, puis on divise par la somme des'
     ' coefficients, ${{p}}+{{q}}={{pq}}$ : `({{p}} * ecrit + {{q}} * oral) / {{pq}}`.'],
    'Une moyenne pondérée : somme des notes multipliées par leur coefficient, divisée par la'
    ' somme des coefficients.')

# ---------------------------------------------------------------------------
# 3. 2-226 : programmer une boucle bornée
# ---------------------------------------------------------------------------

V226_SOMME = variation(
    'Écris la fonction `somme(n)` qui renvoie la somme $1+2+3+\\dots+n$ des entiers de $1$'
    ' à $n$. Utilise une boucle `for`.',
    [],
    'somme',
    'def somme(n):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    'def somme(n):\n    s = 0\n    for k in range(1, n + 1):\n        s = s + k\n    return s',
    ['somme(1)', 'somme(4)', 'somme(10)'],
    ['def somme(n):\n    s = 0\n    for k in range(n):\n        s = s + k\n    return s',
     'def somme(n):\n    s = 0\n    for k in range(1, n + 1):\n        s = k\n    return s',
     'def somme(n):\n    s = 0\n    for k in range(1, n):\n        s = s + k\n    return s'],
    ['`range(1, n + 1)` donne les entiers de $1$ à $n$ : la borne de droite est exclue.'
     ' À chaque tour, `s = s + k` ajoute l\'entier `k` à la somme.'],
    '`range(a, b)` s\'arrête juste avant `b` : quelle borne faut-il pour aller jusqu\'à `n` ?',
    exiger='boucle')

V226_CAPITAL = variation(
    'On place ' + euros('{{c}}') + ' sur un compte qui rapporte ${{t}}~\\%$ d\'intérêts par an :'
    ' chaque année, le capital augmente de ${{t}}~\\%$.\n\n'
    'Écris la fonction `capital(n)` qui renvoie le capital au bout de `n` années. Utilise une'
    ' boucle `for`.',
    [var('c', '200|300|500|800'), var('t', '2|4|5|10')],
    'capital',
    'def capital(n):\n    c = {{c}}\n    for k in range(n):\n        ...\n    return c',
    'def capital(n):\n    c = {{c}}\n    for k in range(n):\n        c = c * (1 + {{t}} / 100)\n'
    '    return c',
    ['capital(0)', 'capital(1)', 'capital(5)'],
    ['def capital(n):\n    c = {{c}}\n    for k in range(n):\n        c = c + {{t}}\n    return c',
     'def capital(n):\n    c = {{c}}\n    for k in range(n):\n        c = c + {{c}} * {{t}} / 100\n'
     '    return c',
     'def capital(n):\n    c = {{c}}\n    for k in range(n):\n        c = {{c}} * (1 + {{t}} / 100)\n'
     '    return c'],
    ['Augmenter de ${{t}}~\\%$, c\'est multiplier par $1+\\dfrac{ {{t}} }{100}$.'
     ' La boucle répète `n` fois `c = c * (1 + {{t}} / 100)`.',
     'Chaque année, les intérêts se calculent sur le capital de l\'année, pas sur le capital'
     ' de départ.'],
    'Augmenter de ${{t}}~\\%$ revient à multiplier par un même nombre : lequel ?',
    exiger='boucle')

V226_PUISSANCE = variation(
    'Écris la fonction `puissance(x, n)` qui renvoie $x^n$ en multipliant `n` fois le nombre `x`'
    ' (sans utiliser `**`). Utilise une boucle `for`.',
    [],
    'puissance',
    'def puissance(x, n):\n    p = ...\n    for k in range(n):\n        ...\n    return p',
    'def puissance(x, n):\n    p = 1\n    for k in range(n):\n        p = p * x\n    return p',
    ['puissance(2, 0)', 'puissance(3, 4)', 'puissance(-2, 5)', 'puissance(10, 1)'],
    ['def puissance(x, n):\n    p = 0\n    for k in range(n):\n        p = p * x\n    return p',
     'def puissance(x, n):\n    p = x\n    for k in range(n):\n        p = p * x\n    return p',
     'def puissance(x, n):\n    p = 1\n    for k in range(n):\n        p = p * k\n    return p'],
    ['`p` commence à $1$ : multiplier par $1$ ne change rien, et $x^0=1$.'
     ' La boucle répète `n` fois `p = p * x`.'],
    'Par quel nombre faut-il commencer pour qu\'une suite de multiplications ne soit pas faussée ?',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 4. 2-227 : programmer une boucle non bornée
# ---------------------------------------------------------------------------

V227_CAPITAL = variation(
    'On place ' + euros('{{c}}') + ' sur un compte qui rapporte ${{t}}~\\%$ d\'intérêts par an.\n\n'
    'Écris la fonction `annees(S)` qui renvoie le nombre d\'années au bout duquel le capital'
    ' devient strictement supérieur à `S` euros. Utilise une boucle `while`.',
    [var('c', '200|300|500|800'), var('t', '2|4|5|10'), var('c2', 'eval:2*c'),
     var('c10', 'eval:10*c')],
    'annees',
    'def annees(S):\n    c = {{c}}\n    n = 0\n    while ...:\n        ...\n    return n',
    'def annees(S):\n    c = {{c}}\n    n = 0\n    while c <= S:\n        c = c * (1 + {{t}} / 100)\n'
    '        n = n + 1\n    return n',
    ['annees({{c}})', 'annees({{c2}})', 'annees({{c10}})'],
    ['def annees(S):\n    c = {{c}}\n    n = 0\n    while c < S:\n        c = c * (1 + {{t}} / 100)\n'
     '        n = n + 1\n    return n',
     'def annees(S):\n    c = {{c}}\n    n = 0\n    while c <= S:\n        c = c * (1 + {{t}} / 100)\n'
     '    return n',
     'def annees(S):\n    c = {{c}}\n    n = 0\n    while c <= S:\n        c = c + {{t}}\n'
     '        n = n + 1\n    return n'],
    ['Tant que le capital ne dépasse pas `S` (`c <= S`), on passe une année : le capital est'
     ' multiplié par $1+\\dfrac{ {{t}} }{100}$ et le compteur `n` augmente de $1$.',
     'À la sortie de la boucle, `c > S` pour la première fois : `n` est le nombre d\'années'
     ' cherché.'],
    'La boucle continue tant que le capital n\'a pas dépassé `S` : quelle condition écrire'
    ' après `while` ?',
    exiger='boucle')

V227_SOMME = variation(
    'Écris la fonction `rang(S)` qui renvoie le plus petit entier $n$ tel que'
    ' $1+2+\\dots+n>S$. Utilise une boucle `while`.',
    [],
    'rang',
    'def rang(S):\n    s = 0\n    n = 0\n    while ...:\n        ...\n    return n',
    'def rang(S):\n    s = 0\n    n = 0\n    while s <= S:\n        n = n + 1\n        s = s + n\n'
    '    return n',
    ['rang(0)', 'rang(10)', 'rang(100)'],
    ['def rang(S):\n    s = 0\n    n = 0\n    while s < S:\n        n = n + 1\n        s = s + n\n'
     '    return n',
     'def rang(S):\n    s = 0\n    n = 0\n    while s <= S:\n        s = s + n\n        n = n + 1\n'
     '    return n',
     'def rang(S):\n    s = 0\n    n = 0\n    while s <= S:\n        n = n + 1\n        s = n\n'
     '    return n'],
    ['Tant que la somme ne dépasse pas `S` (`s <= S`), on passe à l\'entier suivant'
     ' (`n = n + 1`) et on l\'ajoute à la somme (`s = s + n`).',
     'Par exemple, $1+2+3+4=10$ ne dépasse pas $10$ : `rang(10)` vaut $5$.'],
    'Quand la boucle s\'arrête, la somme doit être strictement plus grande que `S` : la'
    ' condition du `while` dit quand continuer.',
    exiger='boucle')

V227_BALLE = variation(
    'On lâche une balle d\'une hauteur de ${{h}}~\\unit{m}$. Après chaque rebond, elle remonte'
    ' à ${{p}}~\\%$ de la hauteur précédente.\n\n'
    'Écris la fonction `rebonds(hmin)` qui renvoie le nombre de rebonds au bout duquel la'
    ' hauteur devient strictement inférieure à `hmin` mètres. Utilise une boucle `while`.',
    [var('h', '2..5'), var('p', '50|75')],
    'rebonds',
    'def rebonds(hmin):\n    h = {{h}}\n    n = 0\n    while ...:\n        ...\n    return n',
    'def rebonds(hmin):\n    h = {{h}}\n    n = 0\n    while h >= hmin:\n        h = h * {{p}} / 100\n'
    '        n = n + 1\n    return n',
    ['rebonds({{h}})', 'rebonds(1)', 'rebonds(0.1)'],
    ['def rebonds(hmin):\n    h = {{h}}\n    n = 0\n    while h > hmin:\n        h = h * {{p}} / 100\n'
     '        n = n + 1\n    return n',
     'def rebonds(hmin):\n    h = {{h}}\n    n = 0\n    while h >= hmin:\n        h = h - {{p}} / 100\n'
     '        n = n + 1\n    return n',
     'def rebonds(hmin):\n    h = {{h}}\n    n = 0\n    while h >= hmin:\n        h = h * {{p}} / 100\n'
     '    return n'],
    ['Tant que la hauteur n\'est pas descendue sous `hmin` (`h >= hmin`), la balle rebondit :'
     ' `h = h * {{p}} / 100` et `n = n + 1`.',
     'Garder ${{p}}~\\%$ de la hauteur, c\'est la multiplier par $\\dfrac{ {{p}} }{100}$.'],
    'Que faut-il vérifier avant chaque rebond pour savoir si la boucle doit continuer ?',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 5. 2-231 : écrire des fonctions simples
# ---------------------------------------------------------------------------

V231_FONCTION = variation(
    'On considère la fonction $f$ définie par $f(x)={{a}}x^2-{{b}}x+{{c}}$.\n\n'
    'Écris la fonction Python `f(x)` qui renvoie $f(x)$.',
    [var('a', '2..5'), var('b', '1..9'), var('c', '1..9')],
    'f',
    'def f(x):\n    return ...',
    'def f(x):\n    return {{a}} * x**2 - {{b}} * x + {{c}}',
    ['f(0)', 'f(1)', 'f(-2)', 'f(3)'],
    ['def f(x):\n    return {{a}} * x * 2 - {{b}} * x + {{c}}',
     'def f(x):\n    return {{a}} * x^2 - {{b}} * x + {{c}}',
     'def f(x):\n    return ({{a}} * x)**2 - {{b}} * x + {{c}}'],
    ['En Python, $x^2$ s\'écrit `x**2` (ou `x * x`) ; `x^2` ne calcule pas un carré.'
     ' La fonction renvoie `{{a}} * x**2 - {{b}} * x + {{c}}`.'],
    'Attention : en Python, la puissance s\'écrit `**`, et le signe × doit être écrit (`*`).')

V231_PLUS_GRAND = variation(
    'Écris la fonction `plus_grand(a, b)` qui renvoie le plus grand des deux nombres `a` et `b`'
    ' (sans utiliser `max`).',
    [],
    'plus_grand',
    'def plus_grand(a, b):\n    if ...:\n        return ...\n    else:\n        return ...',
    'def plus_grand(a, b):\n    if a > b:\n        return a\n    else:\n        return b',
    ['plus_grand(3, 8)', 'plus_grand(9, 2)', 'plus_grand(5, 5)', 'plus_grand(-4, -1)'],
    ['def plus_grand(a, b):\n    if a > b:\n        return b\n    else:\n        return a',
     'def plus_grand(a, b):\n    if a > b:\n        return a',
     'def plus_grand(a, b):\n    return a'],
    ['On compare les deux nombres avec `if a > b:`. Si c\'est vrai, on renvoie `a` ; sinon'
     ' (`else`), on renvoie `b`.'],
    'Une instruction `if … else` choisit entre deux réponses selon une comparaison.')

V231_TARIF = variation(
    'Dans un cinéma, la place coûte ' + euros('{{p1}}') + ' pour les moins de $18$ ans et '
    + euros('{{p2}}') + ' à partir de $18$ ans.\n\n'
    'Écris la fonction `tarif(age)` qui renvoie le prix de la place pour une personne d\'âge'
    ' `age`.',
    [var('p1', '4..7'), var('p2', '8..12')],
    'tarif',
    'def tarif(age):\n    if ...:\n        return ...\n    else:\n        return ...',
    'def tarif(age):\n    if age < 18:\n        return {{p1}}\n    else:\n        return {{p2}}',
    ['tarif(12)', 'tarif(17)', 'tarif(18)', 'tarif(40)'],
    ['def tarif(age):\n    if age <= 18:\n        return {{p1}}\n    else:\n        return {{p2}}',
     'def tarif(age):\n    if age < 18:\n        return {{p2}}\n    else:\n        return {{p1}}',
     'def tarif(age):\n    if age > 18:\n        return {{p2}}\n    else:\n        return {{p1}}'],
    ['« Moins de $18$ ans » s\'écrit `age < 18` : à $18$ ans, on paie déjà ' + euros('{{p2}}')
     + '. Si la condition est vraie, on renvoie `{{p1}}` ; sinon, `{{p2}}`.'],
    'Une personne de $18$ ans tout juste paie-t-elle le tarif réduit ? Choisis bien entre `<`'
    ' et `<=`.')

MODELES = [
    modele('01-suite-instructions', {'noeud': 'Algorithmique > Variables et instructions',
                                     'point': '2-414'},
           'Écrire une suite d\'instructions en Python',
           'Écrire en Python une fonction qui enchaîne plusieurs instructions : programme de'
           ' calcul, programme avec un carré, prix après remise et frais de livraison',
           4, [V414_CALCUL, V414_CARRE, V414_ACHAT]),
    modele('02-formule', {'noeud': 'Algorithmique > Variables et instructions > variables et'
                                   ' affectation', 'point': '2-225'},
           'Écrire une formule en Python',
           'Écrire en Python une fonction qui renvoie une formule de plusieurs variables : prix'
           ' TTC, aire d\'un trapèze, moyenne pondérée',
           4, [V225_TVA, V225_TRAPEZE, V225_MOYENNE]),
    modele('03-boucle-bornee', {'noeud': 'Algorithmique > Boucles > boucle bornée',
                                'point': '2-226'},
           'Écrire une boucle bornée en Python',
           'Écrire en Python une fonction avec une boucle for : somme des entiers de 1 à n,'
           ' capital au bout de n années, puissance par multiplications',
           4, [V226_SOMME, V226_CAPITAL, V226_PUISSANCE]),
    modele('04-boucle-non-bornee', {'noeud': 'Algorithmique > Boucles > boucle non bornée',
                                    'point': '2-227'},
           'Écrire une boucle non bornée en Python',
           'Écrire en Python une fonction avec une boucle while : années pour dépasser un'
           ' capital, rang où une somme dépasse un seuil, rebonds d\'une balle',
           4, [V227_CAPITAL, V227_SOMME, V227_BALLE]),
    modele('05-fonction-simple', {'noeud': 'Algorithmique > Fonctions Python > définir une'
                                           ' fonction', 'point': '2-231'},
           'Écrire une fonction simple en Python',
           'Écrire en Python une fonction simple : fonction polynôme du second degré, plus grand'
           ' de deux nombres, tarif selon l\'âge',
           4, [V231_FONCTION, V231_PLUS_GRAND, V231_TARIF]),
]


# ---------------------------------------------------------------------------
# Vérification en vrai Python
# ---------------------------------------------------------------------------

def tirages(variables):
    """Tous les tirages (plages `a..b`, listes `a|b`, `eval:` simple)."""
    libres = [(v['name'], v['expression']) for v in variables
              if not v['expression'].startswith('eval:')]
    calcules = [(v['name'], v['expression'][5:]) for v in variables
                if v['expression'].startswith('eval:')]
    domaines = []
    for nom, expr in libres:
        if '..' in expr:
            a, b = expr.split('..')
            domaines.append([str(k) for k in range(int(a), int(b) + 1)])
        else:
            domaines.append(expr.split('|'))
    for valeurs in itertools.product(*domaines):
        t = dict(zip([n for n, _ in libres], valeurs))
        for nom, expr in calcules:
            t[nom] = str(eval(expr, {}, {k: int(v) for k, v in t.items()}))
        yield t


def resoudre(texte, t):
    return re.sub(r'\{\{(\w+)\}\}', lambda m: t[m.group(1)], texte)


def resultats(code, fonction, essais):
    ns = {}
    try:
        exec(code, ns)
        f = ns[fonction]
    except Exception as erreur:  # le code ne se charge pas : tout essai rate
        return [('erreur', repr(erreur))] * len(essais)
    out = []
    for essai in essais:
        signal.setitimer(signal.ITIMER_REAL, 0.5)  # un départ `while ...:` ne s'arrête jamais
        try:
            out.append(('ok', eval(essai, {fonction: f})))
        except Exception as erreur:
            out.append(('erreur', repr(erreur)))
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return out


class TropLong(Exception):
    pass


def _trop_long(signum, frame):
    raise TropLong('ne s\'arrête pas')


signal.signal(signal.SIGALRM, _trop_long)


def egaux(r1, r2):
    (k1, a), (k2, b) = r1, r2
    if k1 != 'ok' or k2 != 'ok':
        return False
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= max(1e-9, 1e-9 * max(abs(a), abs(b)))
    return a == b


def verifier(nom, variations):
    problemes = []
    for vi, v in enumerate(variations):
        c = v['check']
        n = 0
        for t in tirages(c['variables']):
            n += 1
            essais = [resoudre(e, t) for e in c['essais']]
            attendu = resultats(resoudre(c['solution'], t), c['fonction'], essais)
            for k, r in enumerate(attendu):
                if r[0] != 'ok':
                    problemes.append(f'{nom} v{vi} {t} : la solution plante sur {essais[k]} {r[1]}')
            if 'def ' + c['fonction'] + '(' not in c['solution']:
                problemes.append(f'{nom} v{vi} : solution sans def {c["fonction"]}(')
            for faux in [c['depart']] + c['erreurs']:
                obtenu = resultats(resoudre(faux, t), c['fonction'], essais)
                if all(egaux(a, b) for a, b in zip(obtenu, attendu)):
                    problemes.append(f'{nom} v{vi} {t} : erreur non détectée :\n{resoudre(faux, t)}')
            if c['exiger'] == 'boucle' and not re.search(r'\b(for|while)\b', c['solution']):
                problemes.append(f'{nom} v{vi} : solution sans boucle')
        print(f'  {nom} v{vi} : {n} tirage(s), {len(c["erreurs"])} erreur(s) typique(s)')
    return problemes


os.makedirs(DOSSIER, exist_ok=True)
tous = []
for nom, contenu, variations in MODELES:
    tous += verifier(nom, variations)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):  # garder l'`id` posé après la création en base
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            contenu = {'id': ancien['id'], **contenu}
    with open(chemin, 'w', encoding='utf-8') as fichier:
        json.dump(contenu, fichier, ensure_ascii=False, indent='\t')
        fichier.write('\n')

if tous:
    print('\n'.join(tous))
    sys.exit(1)
print(f'{len(MODELES)} modèles écrits dans {DOSSIER}, vérification : 0 problème')
