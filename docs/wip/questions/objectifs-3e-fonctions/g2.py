"""Groupe « Tableaux de valeurs » : O5a, O6a, O6b, O7a, O7b, O8a, O8b.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions/g2.py scripts/questions/3e-objectifs-fonctions-tableaux
"""
import sys

from base3 import *  # noqa: F403

modele = groupe(sys.argv[1], IMAGES3, N3)
VOICI = 'Voici un tableau de valeurs d\'une fonction $f$.\n\n'

# --- O5a : lire une image ; n est dans les deux lignes ------------------------------------------------------
LIGNE = 'Tu as cherché ${{n}}$ dans la ligne de $f(x)$ : l\'image se lit en partant de la ligne de $x$.'


def lire(debut, ligne, faux):
    """`debut` : premier x, compté depuis n ; `ligne` : les cinq images ; `faux` : x au-dessus de n, compté depuis n."""
    autres = [v for v in ligne if v not in ('n', 'y')]
    return variation(VOICI + tableau([pas('n', debut + j) for j in range(5)], ['{{%s}}' % v for v in ligne]) + '\n\nL\'image de ${{n}}$ par $f$ est $?$.',
                     [var('n', '-3..3'), var('y', '-9..9')] + [var(v, '-9..9') for v in autres],
                     [case('{{y}}', [err('{{eval:n%+d}}' % faux, 'Lignes échangées', LIGNE), err('{{n}}', 'Nombre recopié', 'Tu as recopié le nombre de départ : son image est dans la ligne de $f(x)$, juste en dessous.')])],
                     ['On cherche ${{n}}$ dans la ligne de $x$, puis on lit le nombre juste en dessous : ${{y}}$.', 'Donc $f({{n}})={{y}}$.'],
                     'Le nombre de départ se cherche dans la ligne de $x$.', differents('y', 'n', 'n%+d' % faux) + [f'{v} != n' for v in autres] + [f'{v} != y' for v in autres])


modele('O5a-image-tableau', 'Lire une image dans un tableau de valeurs', 'Le nombre donné figure dans les deux lignes.', '3-039',
       [lire(-1, ['p', 'y', 'n', 'q', 'r'], 1), lire(-3, ['p', 'n', 'q', 'y', 'r'], -2), lire(-4, ['p', 'q', 'n', 'r', 'y'], -2)],
       [{'n': 2, 'y': -5, 'p': 7, 'q': 4, 'r': 9}, {'n': 1, 'y': 6, 'p': -3, 'q': 8, 'r': 0}, {'n': 3, 'y': -4, 'p': 5, 'q': 1, 'r': -2}], delay=30)

# --- O6a, O6b : antécédents dans un tableau ; k est aussi dans la ligne de x --------------------------------
FIN = '\n\nL\'ensemble des antécédents de ${{k}}$ par $f$ dans ce tableau est $?$. (Écris $\\varnothing$ s\'il n\'y en a aucun.)'
H6 = 'Cherche ${{k}}$ dans la ligne de $f(x)$, d\'un bout à l\'autre du tableau.'


def chercher(rang, ligne, oubli=None):
    """k est le x de rang `rang` ; `ligne` : les cinq images, 'k' aux antécédents ; `oubli` : rangs d'une réponse incomplète."""
    x = lambda j: pas('k', j - rang)  # noqa: E731
    bons = [j for j, v in enumerate(ligne) if v == 'k']
    autres = [v for v in ligne if v != 'k']
    erreurs = [err('\\{ {{%s}} \\}' % ligne[rang], 'Image au lieu des antécédents', 'Tu as cherché ${{k}}$ dans la ligne de $x$ : les antécédents se cherchent dans la ligne de $f(x)$.')]
    if oubli:
        erreurs.append(err(ensemble(*[x(j) for j in oubli]), 'Antécédent oublié', 'Il en manque : parcours la ligne de $f(x)$ jusqu\'au bout.'))
    elif bons:
        erreurs.append(err(VIDE, 'Aucun', 'Cherche ${{k}}$ dans la ligne de $f(x)$ : il y est.'))
    else:
        erreurs.append(err('\\{ 0 \\}', '0 pour « aucun »', '« Aucun » s\'écrit $\\varnothing$ : ta réponse veut dire que $0$ convient.'))
    if len(bons) > 1:
        lus = ', '.join(f'${x(j)}$' for j in bons[:-1]) + f' et ${x(bons[-1])}$'
        etapes = ['Dans la ligne de $f(x)$, on trouve ${{k}}$ %s fois. Au-dessus, on lit %s.' % ({2: 'deux', 3: 'trois'}[len(bons)], lus)]
    elif bons:
        etapes = ['Dans la ligne de $f(x)$, on trouve ${{k}}$ une seule fois. Au-dessus, on lit $%s$.' % x(bons[0])]
    else:
        etapes = ['Le nombre ${{k}}$ n\'est pas dans la ligne de $f(x)$ : il n\'a pas d\'antécédent dans ce tableau.']
    conditions = [f'{v} != k' for v in autres] + ([f'{ligne[rang]} != 0'] if not bons else [])
    conditions += [f'{ligne[rang]} != k{j - rang:+d}' for j in bons if len(bons) == 1]
    return variation(VOICI + tableau([x(j) for j in range(5)], ['{{%s}}' % v for v in ligne]) + FIN, [var('k', '-3..3')] + [var(v, '-9..9') for v in autres],
                     [ens(ensemble(*[x(j) for j in bons]) if bons else VIDE, erreurs)], etapes, H6, conditions)


modele('O6a-antecedents-tableau', 'Trouver des antécédents dans un tableau de valeurs : cas 1', 'Antécédents d\'un nombre présent dans les deux lignes.', '3-039',
       [chercher(2, ['k', 'p', 'q', 'k', 'r'], [0]), chercher(1, ['k', 'p', 'k', 'q', 'k'], [0, 4]), chercher(0, ['p', 'k', 'q', 'r', 'k'], [1])],
       [{'k': 1, 'p': 4, 'q': -2, 'r': 7}, {'k': 2, 'p': -6, 'q': 5}, {'k': -3, 'p': 8, 'q': 0, 'r': 6}], delay=40)
modele('O6b-antecedents-tableau', 'Trouver des antécédents dans un tableau de valeurs : cas 2', 'Antécédents d\'un nombre présent dans la ligne de x.', '3-039',
       [chercher(1, ['p', 'q', 'r', 'k', 's']), chercher(4, ['p', 'k', 'q', 'r', 's']), chercher(3, ['p', 'q', 'r', 's', 'v'])],
       [{'k': 2, 'p': 5, 'q': -4, 'r': 7, 's': 0}, {'k': 1, 'p': 5, 'q': -4, 'r': 7, 's': 6}, {'k': -1, 'p': 5, 'q': 3, 'r': 7, 's': 8, 'v': 2}], delay=40)

# --- O7a, O7b : compléter un tableau avec la formule ---------------------------------------------------------
H7 = 'Remplace $x$ par chaque nombre de la première ligne, avec des parenthèses s\'il est négatif.'


def completer(formule, xs, cases, variables, etapes, conditions):
    return variation(DEF3 % formule + ' Complète son tableau de valeurs.\n\n' + tableau(xs, ['?'] * len(xs)), variables, cases, etapes, H7, conditions)


SIG = err('{{eval:-a*p+b}}', 'Signe du produit', 'Vérifie le signe du produit : ${{a}}$ est multiplié par un nombre négatif.')
CON = 'Ton produit est juste ; il reste à ajouter ${{b}}$.'
VAFF = [var('a', '2..6;±'), var('b', '1..9;±'), var('p', '-5..-1'), var('q', '2..6')]
CAFF = [case('{{eval:a*p+b}}', [SIG, err('{{eval:a*p}}', 'Terme constant oublié', CON)]),
        case('{{b}}', [err('0', 'Terme constant oublié', 'Le produit par $0$ donne $0$ ; il reste à ajouter ${{b}}$.'), err('{{eval:a+b}}', 'Image de 1', 'Tu as calculé l\'image de $1$ : ici, $x$ vaut $0$.')]),
        case('{{eval:a*q+b}}', [err('{{eval:a*q}}', 'Terme constant oublié', CON), err('{{eval:a+q+b}}', 'Somme au lieu du produit', 'Le nombre ${{a}}$ multiplie $x$ : on ne les ajoute pas.')])]
DAFF = differents('a*p+b', '-a*p+b', 'a*p') + differents('b', '0', 'a+b') + differents('a*q+b', 'a*q', 'a+q+b')
modele('O7a-completer-premier-degre', 'Compléter un tableau de valeurs avec une formule : cas 1', 'Formule du premier degré.', '3-039',
       [completer('{{a}}x{{b;+}}', ['{{p}}', '0', '{{q}}'], CAFF, VAFF,
                  ['$f({{p}})={{a}}\\times({{p}}){{b;+}}={{eval:a*p+b}}$.', '$f(0)={{a}}\\times0{{b;+}}={{b}}$.', '$f({{q}})={{a}}\\times{{q}}{{b;+}}={{eval:a*q+b}}$.'], DAFF),
        completer('{{b}}{{a;+}}x', ['{{p}}', '0', '{{q}}'], CAFF, VAFF,
                  ['$f({{p}})={{b}}{{a;+}}\\times({{p}})={{eval:a*p+b}}$.', '$f(0)={{b}}{{a;+}}\\times0={{b}}$.', '$f({{q}})={{b}}{{a;+}}\\times{{q}}={{eval:a*q+b}}$.'], DAFF)],
       [{'a': -2, 'b': 5, 'p': -3, 'q': 4}, {'a': 3, 'b': -4, 'p': -2, 'q': 5}], delay=75)
CARNEG = 'Le carré d\'un nombre négatif est positif.'
DOUBLE = 'Le carré d\'un nombre, c\'est ce nombre multiplié par lui-même, pas par $2$.'
VCAR = [var('c', '1..9;±'), var('p', '-6..-3'), var('q', '3..6')]
ZEROC = case('{{c}}', [err('0', 'Terme constant oublié', 'Le carré de $0$ est $0$ ; il reste à ajouter ${{c}}$.')])
modele('O7b-completer-carre', 'Compléter un tableau de valeurs avec une formule : cas 2', 'Formule avec un carré.', '3-039',
       [completer('x^2{{c;+}}', ['{{p}}', '0', '{{q}}'],
                  [case('{{eval:p*p+c}}', [err('{{eval:-p*p+c}}', 'Carré négatif', CARNEG), err('{{eval:2*p+c}}', 'Double au lieu du carré', DOUBLE)]), ZEROC,
                   case('{{eval:q*q+c}}', [err('{{eval:2*q+c}}', 'Double au lieu du carré', DOUBLE)])],
                  VCAR, ['$f({{p}})=({{p}})^2{{c;+}}={{eval:p*p}}{{c;+}}={{eval:p*p+c}}$.', '$f(0)=0^2{{c;+}}={{c}}$.', '$f({{q}})={{q}}^2{{c;+}}={{eval:q*q}}{{c;+}}={{eval:q*q+c}}$.'], []),
        completer('{{c}}-x^2', ['{{p}}', '0', '{{q}}'],
                  [case('{{eval:c-p*p}}', [err('{{eval:c+p*p}}', 'Signe moins au carré', 'On calcule le carré d\'abord, puis on le soustrait.'), err('{{eval:c-2*p}}', 'Double au lieu du carré', DOUBLE)]), ZEROC,
                   case('{{eval:c-q*q}}', [err('{{eval:c+q*q}}', 'Signe moins oublié', 'Le carré est soustrait : regarde le signe devant $x^2$.'), err('{{eval:c-2*q}}', 'Double au lieu du carré', DOUBLE)])],
                  VCAR, ['$f({{p}})={{c}}-({{p}})^2={{c}}-{{eval:p*p}}={{eval:c-p*p}}$.', '$f(0)={{c}}-0^2={{c}}$.', '$f({{q}})={{c}}-{{q}}^2={{c}}-{{eval:q*q}}={{eval:c-q*q}}$.'], []),
        completer('{{a}}x^2', ['{{p}}', '0', '{{q}}'],
                  [case('{{eval:a*p*p}}', [err('{{eval:-a*p*p}}', 'Carré négatif', CARNEG), err('{{eval:a*a*p*p}}', 'Coefficient mis au carré', 'Seul $x$ est au carré : calcule le carré, puis multiplie par ${{a}}$.'), err('{{eval:2*a*p}}', 'Double au lieu du carré', DOUBLE)]),
                   case('0', [err('{{a}}', 'Image de 1', 'Tu as calculé l\'image de $1$ : ici, $x$ vaut $0$.')]),
                   case('{{eval:a*q*q}}', [err('{{eval:a*a*q*q}}', 'Coefficient mis au carré', 'Seul $x$ est au carré : calcule le carré, puis multiplie par ${{a}}$.'), err('{{eval:2*a*q}}', 'Double au lieu du carré', DOUBLE)])],
                  [var('a', '2..5;±'), var('p', '-5..-3'), var('q', '3..5')],
                  ['$f({{p}})={{a}}\\times({{p}})^2={{a}}\\times{{eval:p*p}}={{eval:a*p*p}}$.', '$f(0)={{a}}\\times0^2=0$.', '$f({{q}})={{a}}\\times{{q}}^2={{a}}\\times{{eval:q*q}}={{eval:a*q*q}}$.'],
                  differents('a*p*p', '-a*p*p', 'a*a*p*p', '2*a*p') + differents('a*q*q', 'a*a*q*q', '2*a*q'))],
       [{'c': -3, 'p': -4, 'q': 3}, {'c': 5, 'p': -3, 'q': 4}, {'a': -2, 'p': -3, 'q': 5}], delay=75)

# --- O8a, O8b : quelle formule pour ce tableau ? -------------------------------------------------------------
H8 = 'Une formule peut donner le bon résultat pour une colonne et pas pour les autres : teste chaque formule sur plusieurs colonnes.'


def formule(xs, ys, justes, fausses, variables, conditions, etapes):
    options = [justes] + [f for f, _, _ in fausses]
    return qcm(VOICI + tableau(xs, ys) + '\n\nUne formule qui convient pour tout le tableau est :', ['$f(x)=%s$' % o for o in options], 0,
               {j + 1: (nom, message) for j, (_, nom, message) in enumerate(fausses)}, variables, etapes, H8, conditions, melanger=True)


UNE = 'Cette formule convient pour la première colonne, mais pas pour toutes les autres.'
modele('O8a-formule-premier-degre', 'Trouver la formule d\'un tableau de valeurs : cas 1', 'Formules du premier degré.', '3-039',
       [formule(['1', '2', '3', '5'], ['{{eval:a+b}}', '{{eval:2*a+b}}', '{{eval:3*a+b}}', '{{eval:5*a+b}}'], '{{a}}x+{{b}}',
                [('{{b}}x+{{a}}', 'Nombres échangés', UNE), ('{{eval:a+b}}x', 'Proportionnalité', UNE), ('x+{{eval:a+b-1}}', 'Addition seule', UNE)],
                [var('a', '2..6'), var('b', '2..9')], ['a != b'],
                ['Les quatre formules donnent ${{eval:a+b}}$ pour $x=1$ : il faut tester une autre colonne.', 'Pour $x=2$, seule la formule ${{a}}x+{{b}}$ donne $2\\times{{a}}+{{b}}={{eval:2*a+b}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)={{a}}x+{{b}}$.']),
        formule(['1', '2', '3', '4'], ['{{eval:b-a}}', '{{eval:b-2*a}}', '{{eval:b-3*a}}', '{{eval:b-4*a}}'], '{{b}}-{{a}}x',
                [('{{eval:b-a}}x', 'Proportionnalité', UNE), ('x+{{eval:b-a-1}}', 'Addition seule', UNE), ('{{a}}x{{eval:b-2*a;+}}', 'Sens de variation', UNE)],
                [var('a', '2..5'), var('b', '8..15')], ['b-a >= 3', 'b-2*a != 0', 'b-a != a'],
                ['Les quatre formules donnent ${{eval:b-a}}$ pour $x=1$ : il faut tester une autre colonne.', 'Pour $x=2$, seule la formule ${{b}}-{{a}}x$ donne ${{b}}-{{a}}\\times2={{eval:b-2*a}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)={{b}}-{{a}}x$.']),
        formule(['1', '2', '4', '5'], ['{{a}}', '{{eval:2*a}}', '{{eval:4*a}}', '{{eval:5*a}}'], '{{a}}x',
                [('x+{{eval:a-1}}', 'Addition seule', UNE), ('{{eval:a-1}}x+1', 'Terme constant en trop', UNE), ('{{eval:a+1}}x-1', 'Terme constant en trop', UNE)],
                [var('a', '3..9')], [],
                ['Les quatre formules donnent ${{a}}$ pour $x=1$ : il faut tester une autre colonne.', 'Pour $x=2$, seule la formule ${{a}}x$ donne ${{a}}\\times2={{eval:2*a}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)={{a}}x$.'])],
       [{'a': 3, 'b': 5}, {'a': 2, 'b': 9}, {'a': 4}], delay=60)
modele('O8b-formule-carre', 'Trouver la formule d\'un tableau de valeurs : cas 2', 'Formules avec ou sans carré.', '3-039',
       [formule(['-1', '0', '2', '3'], ['{{eval:1+c}}', '{{c}}', '{{eval:4+c}}', '{{eval:9+c}}'], 'x^2+{{c}}',
                [('2x+{{c}}', 'Double au lieu du carré', 'Cette formule convient pour $0$ et pour $2$, mais pas pour $3$.'), ('x+{{c}}', 'Carré oublié', 'Cette formule convient pour $0$, mais pas pour $2$.'), ('{{c}}-x^2', 'Signe du carré', 'Cette formule convient pour $0$, mais pas pour $2$.')],
                [var('c', '1..9')], [],
                ['On teste les formules sur plusieurs colonnes. Pour $x=0$, elles donnent toutes ${{c}}$.', 'Pour $x=3$, seule la formule $x^2+{{c}}$ donne $9+{{c}}={{eval:9+c}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)=x^2+{{c}}$.']),
        formule(['-1', '0', '1', '2'], ['{{a}}', '0', '{{a}}', '{{eval:4*a}}'], '{{a}}x^2',
                [('{{a}}x', 'Carré oublié', 'Cette formule convient pour $0$ et pour $1$, mais pas pour $2$.'), ('{{eval:2*a}}x', 'Double au lieu du carré', 'Cette formule convient pour $0$ et pour $2$, mais pas pour $1$.'), ('{{eval:a*a}}x^2', 'Coefficient mis au carré', 'Cette formule convient pour $0$, mais pas pour $1$.')],
                [var('a', '2..6')], [],
                ['On teste les formules sur plusieurs colonnes. Pour $x=0$, elles donnent toutes $0$.', 'Pour $x=-1$, seule la formule ${{a}}x^2$ donne ${{a}}\\times(-1)^2={{a}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)={{a}}x^2$.']),
        formule(['0', '2', '3', '5'], ['{{c}}', '{{eval:4+c}}', '{{eval:6+c}}', '{{eval:10+c}}'], '2x+{{c}}',
                [('x^2+{{c}}', 'Carré au lieu du double', 'Cette formule convient pour $0$ et pour $2$, mais pas pour $3$.'), ('x+{{c}}', 'Double oublié', 'Cette formule convient pour $0$, mais pas pour $2$.'), ('3x+{{c}}', 'Triple au lieu du double', 'Cette formule convient pour $0$, mais pas pour $2$.')],
                [var('c', '1..9')], [],
                ['On teste les formules sur plusieurs colonnes. Pour $x=0$, elles donnent toutes ${{c}}$.', 'Pour $x=3$, seule la formule $2x+{{c}}$ donne $2\\times3+{{c}}={{eval:6+c}}$.', 'Elle convient aussi pour les autres colonnes : $f(x)=2x+{{c}}$.'])],
       [{'c': 4}, {'a': 3}, {'c': 1}], delay=60)
