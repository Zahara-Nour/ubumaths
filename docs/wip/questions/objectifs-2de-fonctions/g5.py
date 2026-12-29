"""Écrit les 8 modèles neufs du groupe « Fonctions en Python » (objectifs 23 à 26).

Usage : python3 docs/wip/questions/objectifs-2de-fonctions/g5.py scripts/questions/2de-objectifs-fonctions-python

Le code à écrire est jugé dans le navigateur, sans spec : chaque solution tourne ici sur ses essais, et le code de départ
d'une fonction fausse doit s'y tromper au moins une fois.
"""
import sys

from commun import *  # noqa: F403

APPELER, DEFINIR = 'Algorithmique > Fonctions Python > appeler une fonction', 'Algorithmique > Fonctions Python > définir une fonction'
modele = groupe(sys.argv[1], DEFINIR, N)
OPT = {'intent': 'algorithm'}


def code(*lignes):
    return '```python\n' + '\n'.join(lignes) + '\n```'


def renvoie(lignes, appel, attendu, erreurs, variables, etapes, hint, conditions=None):
    pluriel = sum(ligne.startswith('def ') for ligne in lignes) > 1
    intro = 'On considère les fonctions Python suivantes.' if pluriel else 'On considère la fonction Python suivante.'
    return variation(f'{intro}\n\n{code(*lignes)}\n\nL\'appel `{appel}` renvoie $?$.', variables, [case(attendu, erreurs)], etapes, hint, conditions)


# --- Objectif 23 : prévoir ce que renvoie un appel -------------------------------------------------------------------
H23 = 'Quel nombre remplace chaque paramètre ? Suis l\'ordre des parenthèses.'
ORDRE = 'Le premier nombre de l\'appel va dans le premier paramètre, le deuxième dans le deuxième.'
V23 = [var('k', '2..5'), var('u', '2..9'), var('v', '2..9')]
modele('O23a-appel-arguments', 'Prévoir ce que renvoie un appel de fonction : cas 1', 'Plusieurs arguments.', '2-229',
       [renvoie(['def f(a, b):', '    return {{k}} * a - b'], 'f({{u}}, {{v}})', '{{eval:k*u-v}}', [err('{{eval:k*v-u}}', 'Arguments échangés', ORDRE)], V23,
                ['`a` vaut ${{u}}$ et `b` vaut ${{v}}$.', '${{k}}\\times{{u}}-{{v}}={{eval:k*u-v}}$'], H23, ['u != v']),
        renvoie(['def g(y, x):', '    return x - {{k}} * y'], 'g({{u}}, {{v}})', '{{eval:v-k*u}}', [err('{{eval:u-k*v}}', 'Arguments échangés', 'Regarde l\'ordre des paramètres dans la première ligne : ' + ORDRE[0].lower() + ORDRE[1:])], V23,
                ['Le premier paramètre est `y` : il vaut ${{u}}$. Le second est `x` : il vaut ${{v}}$.', '${{v}}-{{k}}\\times{{u}}={{eval:v-k*u}}$'], H23, ['u != v']),
        renvoie(['def prix(n, p, r):', '    return n * p - r'], 'prix({{u}}, {{v}}, {{k}})', '{{eval:u*v-k}}', [err('{{eval:u*(v-k)}}', 'Priorité', 'La multiplication se fait avant la soustraction.'), err('{{eval:v*k-u}}', 'Arguments échangés', ORDRE)], V23,
                ['`n` vaut ${{u}}$, `p` vaut ${{v}}$ et `r` vaut ${{k}}$.', '${{u}}\\times{{v}}-{{k}}={{eval:u*v-k}}$'], H23, distinctes('u*v-k', 'u*(v-k)', 'v*k-u'))],
       [{'k': 3, 'u': 4, 'v': 5}] * 3, noeud=APPELER, options=OPT, delay=45)
H23B = 'Commence par l\'appel le plus à l\'intérieur des parenthèses.'
ARRET = 'Tu t\'es arrêté au premier appel : il reste à appliquer la fonction au résultat.'
V23B = [var('k', '2..4'), var('p', '1..6'), var('q', '2..6'), var('u', '1..6')]
DEUXF = ['def f(x):', '    return {{k}} * x + {{p}}', '', 'def g(x):', '    return x - {{q}}']
modele('O23b-appels-combines', 'Prévoir ce que renvoie un appel de fonction : cas 2', 'Appels combinés.', '2-416',
       [renvoie(DEUXF[:2], 'f(f({{u}}))', '{{eval:k*(k*u+p)+p}}', [err('{{eval:k*u+p}}', 'Un seul appel', ARRET), err('{{eval:2*(k*u+p)}}', 'Résultat doublé', 'La fonction s\'applique au résultat : elle ne le double pas.')], V23B,
                ['`f({{u}})` renvoie ${{k}}\\times{{u}}+{{p}}={{eval:k*u+p}}$.', '`f({{eval:k*u+p}})` renvoie ${{k}}\\times{{eval:k*u+p}}+{{p}}={{eval:k*(k*u+p)+p}}$.'], H23B, distinctes('k*(k*u+p)+p', 'k*u+p', '2*(k*u+p)')),
        renvoie(DEUXF, 'f(g({{u}}))', '{{eval:k*(u-q)+p}}', [err('{{eval:u-q}}', 'Un seul appel', ARRET), err('{{eval:k*u+p-q}}', 'Ordre des appels', 'Le premier calcul est celui de la fonction `g`, à l\'intérieur.')], V23B,
                ['`g({{u}})` renvoie ${{u}}-{{q}}={{eval:u-q}}$.', '`f({{eval:u-q}})` renvoie ${{k}}\\times{{eval:u-q;()}}+{{p}}={{eval:k*(u-q)+p}}$.'], H23B, distinctes('k*(u-q)+p', 'u-q', 'k*u+p-q')),
        renvoie(DEUXF, 'g(f({{u}}))', '{{eval:k*u+p-q}}', [err('{{eval:k*u+p}}', 'Un seul appel', ARRET), err('{{eval:k*(u-q)+p}}', 'Ordre des appels', 'Le premier calcul est celui de la fonction `f`, à l\'intérieur.')], V23B,
                ['`f({{u}})` renvoie ${{k}}\\times{{u}}+{{p}}={{eval:k*u+p}}$.', '`g({{eval:k*u+p}})` renvoie ${{eval:k*u+p}}-{{q}}={{eval:k*u+p-q}}$.'], H23B, distinctes('k*(u-q)+p', 'k*u+p', 'k*u+p-q'))],
       [{'k': 3, 'p': 2, 'q': 4, 'u': 2}] * 3, noeud=APPELER, options=OPT, delay=60)

# --- Objectifs 24 et 26 : écrire, compléter, corriger ------------------------------------------------------------------
PROGRAMMES = []


def programme(consigne, entete, depart, solution, essais, etape, hint, boucle=False, faux=False):
    PROGRAMMES.append((entete, depart, solution, essais, faux))

    def corps(lignes):
        return '\n'.join('      ' + ligne for ligne in lignes)

    return variation(f'{consigne}\n\n```python-a-ecrire\nfonction: {entete.split("(")[0]}\ndepart: |\n  def {entete}:\n{corps(depart)}\nsolution: |\n  def {entete}:\n{corps(solution)}\n'
                     f'essais: {" ; ".join(essais)}' + ('\nexiger: boucle' if boucle else '') + '\n```', [], [], [etape], hint)


SI = ['if ...:', '    return ...', 'else:', '    return ...']
H24 = 'Écris la condition du premier cas ; `else` s\'occupe de tous les autres.'
modele('O24a-ecrire-condition', 'Écrire une fonction Python avec une condition', 'Avec if et else.', '2-231',
       [programme('L\'entrée d\'un musée coûte $5~\\unit{€}$ avant $18$ ans et $12~\\unit{€}$ à partir de $18$ ans.\n\nÉcris la fonction `tarif(age)` qui renvoie le prix de l\'entrée.', 'tarif(age)', SI, ['if age < 18:', '    return 5', 'else:', '    return 12'],
                  ['tarif(10)', 'tarif(17)', 'tarif(18)', 'tarif(40)'], 'À $18$ ans, on paie déjà $12~\\unit{€}$ : la condition du premier cas est `age < 18`, avec une inégalité stricte.', H24),
        programme('Un magasin en ligne ajoute $6~\\unit{€}$ de livraison aux commandes de moins de $50~\\unit{€}$. À partir de $50~\\unit{€}$, la livraison est gratuite.\n\nÉcris la fonction `total(prix)` qui renvoie la somme à payer pour une commande de `prix` euros.', 'total(prix)', SI, ['if prix < 50:', '    return prix + 6', 'else:', '    return prix'],
                  ['total(20)', 'total(49)', 'total(50)', 'total(80)'], 'La condition `prix < 50` donne le cas où l\'on ajoute $6$. Sinon, on renvoie `prix`.', H24),
        programme('La fonction $f$ est définie par $f(x)=x^2$ si $x$ est négatif, et $f(x)=3x$ si $x$ est positif ou nul.\n\nÉcris la fonction Python `f(x)` qui renvoie $f(x)$.', 'f(x)', SI, ['if x < 0:', '    return x ** 2', 'else:', '    return 3 * x'],
                  ['f(-4)', 'f(-1)', 'f(0)', 'f(5)'], 'La condition `x < 0` donne la première formule ; `else` donne la seconde.', H24),
        programme('Écris la fonction `distance(a, b)` qui renvoie la distance entre les nombres `a` et `b` sur une droite graduée, sans utiliser `abs`.', 'distance(a, b)', SI, ['if a > b:', '    return a - b', 'else:', '    return b - a'],
                  ['distance(8, 3)', 'distance(2, 9)', 'distance(-4, 1)', 'distance(5, 5)'], 'On soustrait toujours le plus petit du plus grand : le résultat est positif.', H24)],
       [{}] * 4, options=OPT, delay=180, level=2)
H26 = 'Suis la boucle à la main sur le premier essai : que doit-elle faire à chaque tour ?'
modele('O26a-completer-boucle', 'Compléter une fonction Python avec une boucle', 'Compléter les pointillés.', '2-232',
       [programme('La fonction `somme_carres(n)` doit renvoyer la somme $1^2+2^2+\\cdots+n^2$.\n\nComplète-la.', 'somme_carres(n)', ['s = 0', 'for k in range(...):', '    s = ...', 'return s'], ['s = 0', 'for k in range(1, n + 1):', '    s = s + k ** 2', 'return s'],
                  ['somme_carres(1)', 'somme_carres(3)', 'somme_carres(10)'], '`range(1, n + 1)` va de $1$ à $n$. À chaque tour, on ajoute `k ** 2` à `s`.', H26, True),
        programme('On place $200~\\unit{€}$ dans une tirelire, puis on ajoute $15~\\unit{€}$ par semaine. La fonction `semaines(objectif)` doit renvoyer le nombre de semaines nécessaires pour avoir au moins `objectif` euros.\n\nComplète-la.', 'semaines(objectif)', ['s = 200', 'n = 0', 'while ...:', '    s = ...', '    n = ...', 'return n'], ['s = 200', 'n = 0', 'while s < objectif:', '    s = s + 15', '    n = n + 1', 'return n'],
                  ['semaines(200)', 'semaines(215)', 'semaines(220)', 'semaines(500)'], 'On continue tant que la somme est plus petite que l\'objectif : `while s < objectif`. À chaque tour, `s` augmente de $15$ et `n` de $1$.', H26, True),
        programme('La fonction `puissance(a, n)` doit renvoyer $a^n$ sans utiliser `**`.\n\nComplète-la.', 'puissance(a, n)', ['p = ...', 'for k in range(n):', '    p = ...', 'return p'], ['p = 1', 'for k in range(n):', '    p = p * a', 'return p'],
                  ['puissance(2, 5)', 'puissance(3, 1)', 'puissance(7, 0)', 'puissance(-2, 3)'], 'Un produit part de $1$. À chaque tour, on le multiplie par `a`.', H26, True)],
       [{}] * 3, options=OPT, delay=240, level=2)
H26B = 'Fais tourner la fonction à la main sur un petit nombre : à quelle ligne se trompe-t-elle ?'
modele('O26b-corriger-fonction', 'Corriger une fonction Python qui se trompe', 'Une seule erreur à trouver.', '2-232',
       [programme('La fonction `somme(n)` doit renvoyer $1+2+\\cdots+n$, mais elle se trompe.\n\nCorrige-la.', 'somme(n)', ['s = 0', 'for k in range(1, n):', '    s = s + k', 'return s'], ['s = 0', 'for k in range(1, n + 1):', '    s = s + k', 'return s'],
                  ['somme(1)', 'somme(4)', 'somme(10)'], '`range(1, n)` s\'arrête à $n-1$ : le dernier nombre manque. Il faut `range(1, n + 1)`.', H26B, True, True),
        programme('La fonction `produit(n)` doit renvoyer $1\\times 2\\times\\cdots\\times n$, mais elle se trompe.\n\nCorrige-la.', 'produit(n)', ['p = 0', 'for k in range(1, n + 1):', '    p = p * k', 'return p'], ['p = 1', 'for k in range(1, n + 1):', '    p = p * k', 'return p'],
                  ['produit(1)', 'produit(3)', 'produit(5)'], 'Avec `p = 0` au départ, le produit reste nul. Il faut partir de $1$.', H26B, True, True),
        programme('Une salle de cinéma est gratuite avant $4$ ans et coûte $8~\\unit{€}$ à partir de $4$ ans. La fonction `tarif(age)` doit renvoyer le prix, mais elle se trompe.\n\nCorrige-la.', 'tarif(age)', ['if age <= 4:', '    return 0', 'else:', '    return 8'], ['if age < 4:', '    return 0', 'else:', '    return 8'],
                  ['tarif(2)', 'tarif(4)', 'tarif(5)', 'tarif(30)'], 'À $4$ ans, on paie déjà : la condition doit être stricte, `age < 4`.', H26B, False, True),
        programme('La fonction `nb_doublements(objectif)` part de $1$ et doit renvoyer le nombre de fois où il faut doubler pour atteindre ou dépasser `objectif`, mais elle se trompe.\n\nCorrige-la.', 'nb_doublements(objectif)', ['x = 1', 'n = 0', 'while x < objectif:', '    x = 2 * x', '    n = n + 1', 'return x'], ['x = 1', 'n = 0', 'while x < objectif:', '    x = 2 * x', '    n = n + 1', 'return n'],
                  ['nb_doublements(1)', 'nb_doublements(8)', 'nb_doublements(100)'], 'La fonction renvoie la valeur atteinte, `x`, au lieu du nombre de tours, `n`.', H26B, True, True)],
       [{}] * 4, options=OPT, delay=240, level=2)

# --- Objectif 25 : comprendre une condition ou une boucle ----------------------------------------------------------------
H25A = 'La condition est-elle vraie pour ce nombre ? Choisis la bonne ligne `return`.'
BRANCHE = 'Teste la condition avec ${{u}}$ : ce n\'est pas cette ligne `return` qui est exécutée.'
SI25 = ['def f(x):', '    if x < {{m}}:', '        return x + {{p}}', '    else:', '        return {{k}} * x']
V25 = [var('m', '3..8'), var('p', '2..9'), var('k', '2..5')]
modele('O25a-comprendre-condition', 'Trouver ce que renvoie une fonction Python : cas 1', 'Avec une condition.', '2-232',
       [renvoie(SI25, 'f({{u}})', '{{eval:u+p}}', [err('{{eval:k*u}}', 'Mauvaise branche', BRANCHE)], V25 + [var('t', '1..4'), var('u', 'eval:m-t')], ['${{u}}<{{m}}$ : la condition est vraie, on renvoie `x + {{p}}`.', '${{u}}+{{p}}={{eval:u+p}}$'], H25A, ['u+p != k*u', 'u > 0']),
        renvoie(SI25, 'f({{u}})', '{{eval:k*u}}', [err('{{eval:u+p}}', 'Mauvaise branche', BRANCHE)], V25 + [var('t', '0..1'), var('u', 'eval:m+t')], ['${{u}}<{{m}}$ est faux : on passe à `else` et on renvoie `{{k}} * x`.', '${{k}}\\times{{u}}={{eval:k*u}}$'], H25A, ['u+p != k*u']),
        renvoie(['def f(x):', '    if x >= {{m}}:', '        x = x - {{p}}', '    return {{k}} * x'], 'f({{u}})', '{{eval:k*(u-p)}}', [err('{{eval:k*u}}', 'Condition ignorée', 'Teste la condition avec ${{u}}$ : la ligne sous le `if` est-elle exécutée ?'), err('{{eval:u-p}}', 'Dernière ligne oubliée', 'Après le `if`, il reste une ligne à exécuter.')],
                [var('m', '6..9'), var('p', '2..5'), var('k', '2..5'), var('t', '0..3'), var('u', 'eval:m+t')], ['${{u}}\\geqslant{{m}}$ : la condition est vraie, `x` devient ${{u}}-{{p}}={{eval:u-p}}$.', 'La dernière ligne est toujours exécutée : ${{k}}\\times{{eval:u-p}}={{eval:k*(u-p)}}$.'], H25A)],
       [{'m': 5, 'p': 4, 'k': 3, 't': 1}, {'m': 5, 'p': 4, 'k': 3, 't': 0}, {'m': 7, 'p': 3, 'k': 2, 't': 0}], options=OPT, delay=60)
H25B = 'Note la valeur de la variable après chaque tour de boucle.'
TOURS = 'Compte les tours de boucle : `range({{n}})` en fait ${{n}}$.'
modele('O25b-comprendre-for', 'Trouver ce que renvoie une fonction Python : cas 2', 'Avec une boucle for.', '2-232',
       [renvoie(['def f(n):', '    s = {{a}}', '    for i in range(n):', '        s = s + {{r}}', '    return s'], 'f({{n}})', '{{eval:a+n*r}}', [err('{{eval:a+(n-1)*r}}', 'Un tour oublié', TOURS), err('{{eval:a+r}}', 'Un seul tour', TOURS)], [var('a', '1..9'), var('r', '2..6'), var('n', '3..5')],
                ['`range({{n}})` fait ${{n}}$ tours, et chaque tour ajoute ${{r}}$.', '${{a}}+{{n}}\\times{{r}}={{eval:a+n*r}}$'], H25B),
        renvoie(['def f(n):', '    s = 0', '    for i in range(1, n + 1):', '        s = s + {{r}} * i', '    return s'], 'f({{n}})', '{{eval:r*n*(n+1)/2}}', [err('{{eval:r*n*(n-1)/2}}', 'Dernier tour oublié', 'La dernière valeur prise par `i` est ${{n}}$, pas ${{eval:n-1}}$.'), err('{{eval:r*n}}', 'Dernier terme seul', 'Chaque tour ajoute un nombre à `s` : il faut tous les garder.')], [var('r', '2..5'), var('n', '3..4')],
                ['`i` prend les valeurs de $1$ à ${{n}}$ ; à chaque tour, on ajoute ${{r}}\\times i$.', '${{r}}\\times({{if:n==3|1+2+3|1+2+3+4}})={{eval:r*n*(n+1)/2}}$'], H25B),
        renvoie(['def f(n):', '    p = {{a}}', '    for i in range(n):', '        p = 2 * p', '    return p'], 'f({{n}})', '{{eval:a*2^n}}', [err('{{eval:a*2^(n-1)}}', 'Un tour oublié', TOURS), err('{{eval:2*a*n}}', 'Multiplication par 2n', 'À chaque tour, on double le résultat du tour précédent.')], [var('a', '3|5|7'), var('n', '3..5')],
                ['`range({{n}})` fait ${{n}}$ tours, et chaque tour double `p`.', '${{a}}\\times 2^{{n}}={{eval:a*2^n}}$'], H25B, distinctes('a*2^n', 'a*2^(n-1)', '2*a*n'))],
       [{'a': 5, 'r': 3, 'n': 4}, {'r': 2, 'n': 4}, {'a': 3, 'n': 3}], options=OPT, delay=75)
H25C = 'Note les valeurs après chaque tour, et teste la condition avant le tour suivant.'
VALEUR = 'Regarde la ligne `return` : quelle variable est renvoyée ?'
modele('O25c-comprendre-while', 'Trouver ce que renvoie une fonction Python : cas 3', 'Avec une boucle while.', '2-232',
       [renvoie(['def f(s):', '    x = {{a}}', '    n = 0', '    while x < s:', '        x = x + {{r}}', '        n = n + 1', '    return n'], 'f({{M}})', '{{n}}', [err('{{eval:n-1}}', 'Un tour oublié', 'Après ce nombre de tours, la condition est-elle encore vraie ?'), err('{{eval:a+n*r}}', 'Mauvaise variable', VALEUR)],
                [var('a', '1..5'), var('r', '3..6'), var('n', '3..5'), var('t', '0..2'), var('M', 'eval:a+r*n-t')], ['`x` vaut ${{a}}$, puis augmente de ${{r}}$ à chaque tour. Après ${{eval:n-1}}$ tours, `x` vaut ${{eval:a+(n-1)*r}}<{{M}}$ : on continue.', 'Après ${{n}}$ tours, `x` vaut ${{eval:a+n*r}}$ : la boucle s\'arrête et on renvoie ${{n}}$.'], H25C),
        renvoie(['def f(s):', '    x = {{a}}', '    while x < s:', '        x = 2 * x', '    return x'], 'f({{M}})', '{{eval:a*2^n}}', [err('{{eval:a*2^(n-1)}}', 'Arrêt trop tôt', 'Avec cette valeur de `x`, la condition est-elle encore vraie ?'), err('{{n}}', 'Nombre de tours', VALEUR)],
                [var('a', '3|5|7'), var('n', '2..4'), var('t', '0..2'), var('M', 'eval:a*2^n-t')], ['`x` double à chaque tour, tant qu\'il est plus petit que ${{M}}$.', 'Il vaut ${{eval:a*2^(n-1)}}$, puis ${{eval:a*2^n}}$ : la boucle s\'arrête et on renvoie ${{eval:a*2^n}}$.'], H25C),
        renvoie(['def f(x):', '    n = 0', '    while x >= {{r}}:', '        x = x - {{r}}', '        n = n + 1', '    return n'], 'f({{M}})', '{{n}}', [err('{{eval:n+1}}', 'Un tour de trop', 'La boucle s\'arrête dès que `x` est plus petit que ${{r}}$.'), err('{{t}}', 'Mauvaise variable', VALEUR)],
                [var('r', '4..9'), var('n', '3..6'), var('t', '0..2'), var('M', 'eval:r*n+t')], ['Chaque tour retire ${{r}}$ à `x`, tant que `x` vaut au moins ${{r}}$.', 'Après ${{n}}$ tours, `x` vaut ${{t}}$ : la boucle s\'arrête et on renvoie ${{n}}$.'], H25C)],
       [{'a': 2, 'r': 4, 'n': 3, 't': 1}, {'a': 3, 'n': 3, 't': 1}, {'r': 5, 'n': 4, 't': 2}], options=OPT, delay=75)

for entete, depart, solution, essais, faux in PROGRAMMES:
    def tourner(lignes):
        espace = {}
        exec(f'def {entete}:\n' + '\n'.join('    ' + ligne for ligne in lignes), espace)
        return [eval(e, espace) for e in essais]
    resultats = tourner(solution)
    assert len(set(map(repr, resultats))) > 1, entete
    if faux:
        assert tourner(depart) != resultats, ('le code faux passe les essais', entete)
    print(entete, resultats)
