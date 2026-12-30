"""Écrit les 4 modèles neufs du groupe « Boucle while en Python » (objectifs 22 et 23).

Usage : python3 docs/wip/questions/objectifs-2de-variations/g5.py scripts/questions/2de-objectifs-variations-while

Le code à écrire est jugé dans le navigateur (essai-python.ts), sans spec : ici, chaque solution tourne sur ses essais, et les
erreurs classiques (inégalité large ou stricte, `if` au lieu de `while`) doivent s'y tromper au moins une fois.
"""
import re
import sys

from socle import *  # noqa: F403

modele = groupe2(sys.argv[1], WHILE)
OPT = {'intent': 'algorithm'}
INTRO = 'On exécute le programme Python suivant.\n\n'


def code(*lignes):
    return '```python\n' + '\n'.join(lignes) + '\n```'


# --- Objectif 22 : le résultat d'une boucle ---------------------------------------------------------------------------------
H22 = 'Écris les valeurs successives de `x`. Avant chaque tour, la condition est-elle encore vraie ?'
TOT = 'Avec cette valeur, la condition est encore vraie : la boucle fait un tour de plus.'
SEUIL = 'La boucle s\'arrête quand la condition devient fausse : `x` ne tombe pas forcément sur le seuil.'
PLUS = (['x = {{a}}', 'while x < {{M}}:', '    x = x + {{r}}'], [var('a', '1..9'), var('r', '3..9'), var('n', '3..5'), var('j', '1..8'), var('M', 'eval:a+r*(n-1)+j')], 'a+r*n', 'a+r*(n-1)', ['j < r'], {'a': 2, 'r': 5, 'n': 4, 'j': 3})
MOINS = (['x = {{a}}', 'while x >= {{M}}:', '    x = x - {{r}}'], [var('a', '40..60'), var('r', '4..9'), var('n', '3..5'), var('j', '0..8'), var('M', 'eval:a-r*(n-1)-j')], 'a-r*n', 'a-r*(n-1)', ['j < r', 'j > 0'], {'a': 50, 'r': 7, 'n': 4, 'j': 2})
DOUBLE = (['x = {{a}}', 'while x <= {{M}}:', '    x = 2 * x'], [var('a', '2..5'), var('n', '3..5'), var('j', '1..2'), var('M', 'eval:a*2^(n-1)+j')], 'a*2^n', 'a*2^(n-1)', [], {'a': 3, 'n': 4, 'j': 1})


def suite_(final, n):
    return f'La dernière valeur pour laquelle la condition est vraie est `x` $={v(final)}$.' if n else ''


def finale(lignes, vs, fin, avant, conditions, _):
    return variation(INTRO + code(*lignes) + '\n\nÀ la fin, `x` vaut $?$.', vs, [case(v(fin), [err(v(avant), 'Un tour oublié', TOT), err('{{M}}', 'Seuil donné', SEUIL)])],
                     [suite_(avant, True), f'Au tour suivant, `x` vaut ${v(fin)}$ : la condition est fausse, la boucle s\'arrête.'], H22, conditions)


def tours(lignes, vs, fin, avant, conditions, _):
    return variation(INTRO + code(*lignes) + '\n\nLa ligne `' + lignes[2].strip() + '` est exécutée $?$ fois.', vs,
                     [case('{{n}}', [err('{{eval:n-1}}', 'Un tour de moins', 'Il manque un tour : la condition est encore vraie.'), err('{{eval:n+1}}', 'Un tour de trop', 'Un tour de trop : la condition est déjà fausse. Ne compte pas la valeur de départ.')])],
                     [suite_(avant, True) + ' Elle est obtenue après ${{eval:n-1}}$ tours.', f'Un dernier tour donne ${v(fin)}$, et la condition est fausse : la ligne est exécutée ${{{{n}}}}$ fois.'], H22, conditions)


CAS = [PLUS, MOINS, DOUBLE]
modele('O22a-resultat-while', 'Trouver le résultat d\'une boucle while : cas 1', 'La valeur d\'une variable à la fin.', '2-413', [finale(*c) for c in CAS], [c[5] for c in CAS], options=OPT, delay=60)
ZERO = variation(INTRO + code('x = {{a}}', 'while x < {{M}}:', '    x = x + {{r}}') + '\n\nLa ligne `x = x + {{r}}` est exécutée $?$ fois.', [var('M', '10..20'), var('u', '0..9'), var('a', 'eval:M+u'), var('r', '2..9')],
                 [case('0', [err('1', 'Un tour quand même', 'La condition est testée avant le premier tour : est-elle vraie au départ ?')])],
                 ['Au départ, `x` vaut ${{a}}$ : la condition `x < {{M}}` est fausse.', 'La boucle ne commence pas : la ligne est exécutée $0$ fois.'], H22)
modele('O22b-nombre-de-tours', 'Trouver le résultat d\'une boucle while : cas 2', 'Le nombre de tours, zéro compris.', '2-413', [tours(*c) for c in CAS] + [ZERO], [c[5] for c in CAS] + [{'M': 12, 'u': 3, 'r': 4}], options=OPT, delay=60)

# --- Objectif 23 : écrire une boucle ---------------------------------------------------------------------------------------------
ENVERS = {'<=': '<', '<': '<=', '>=': '>', '>': '>='}


def appels(entete, lignes, essais):
    espace = {}
    exec('def %s:\n' % entete + '\n'.join('    ' + ligne for ligne in lignes), espace)
    return [eval(e, espace) for e in essais]


def programme(consigne, entete, solution, essais, etapes, hint):
    boucle = next(ligne for ligne in solution if ligne.startswith('while'))
    juste = appels(entete, solution, essais)
    strict_ = re.sub(r'<=|>=|<|>', lambda m: ENVERS[m[0]], boucle)
    for faux in (strict_, boucle.replace('while', 'if')):
        assert appels(entete, [faux if ligne == boucle else ligne for ligne in solution], essais) != juste, ('erreur non vue', faux)
    print(entete, dict(zip(essais, juste)))
    corps = '\n'.join('      ' + ligne for ligne in solution)
    return variation(f'{consigne}\n\n```python-a-ecrire\nfonction: {entete.split("(")[0]}\ndepart: |\n  def {entete}:\n      ...\nsolution: |\n  def {entete}:\n{corps}\nessais: {" ; ".join(essais)}\nexiger: boucle\n```', [], [], etapes, hint)


UTIL = ' Utilise une boucle `while`.'
H23A = 'Il faut deux variables : la quantité qui change et le nombre d\'étapes. Tant que le but n\'est pas atteint, on continue.'
modele('O23a-ecrire-while', 'Écrire une boucle while : cas 1', 'Compter les étapes jusqu\'à dépasser un seuil.', '2-227', [
    programme('Une culture contient $500$ bactéries. Leur nombre double chaque heure.\n\nÉcris la fonction `heures(s)` qui renvoie le nombre d\'heures au bout duquel il y a strictement plus de `s` bactéries.' + UTIL, 'heures(s)', ['b = 500', 'n = 0', 'while b <= s:', '    b = 2 * b', '    n = n + 1', 'return n'],
              ['heures(100)', 'heures(500)', 'heures(1500)', 'heures(4000)', 'heures(100000)'], ['`b` est le nombre de bactéries, `n` le nombre d\'heures.', 'On continue tant qu\'il n\'y a pas strictement plus de `s` bactéries : `while b <= s`.'], H23A),
    programme('On a $300~\\unit{€}$ dans une tirelire. On ajoute $40~\\unit{€}$ chaque mois.\n\nÉcris la fonction `mois(s)` qui renvoie le nombre de mois nécessaires pour avoir au moins `s` euros.' + UTIL, 'mois(s)', ['t = 300', 'n = 0', 'while t < s:', '    t = t + 40', '    n = n + 1', 'return n'],
              ['mois(200)', 'mois(300)', 'mois(330)', 'mois(420)', 'mois(1000)'], ['`t` est la somme dans la tirelire, `n` le nombre de mois.', 'On continue tant qu\'il y a moins de `s` euros : `while t < s`.'], H23A),
    programme('Des nénuphars couvrent $2$ m² d\'un étang. Chaque semaine, la surface couverte triple.\n\nÉcris la fonction `semaines(a)` qui renvoie le nombre de semaines au bout duquel la surface couverte est d\'au moins `a` mètres carrés.' + UTIL, 'semaines(a)', ['c = 2', 'n = 0', 'while c < a:', '    c = 3 * c', '    n = n + 1', 'return n'],
              ['semaines(1)', 'semaines(2)', 'semaines(18)', 'semaines(50)', 'semaines(1000)'], ['`c` est la surface couverte, `n` le nombre de semaines.', 'On continue tant que la surface est plus petite que `a` : `while c < a`.'], H23A)],
       [{}] * 3, options=OPT, delay=240, level=3)
H23B = 'Une seule variable suffit : la quantité qui diminue. Tant que le but n\'est pas atteint, on continue. Que faut-il renvoyer ?'
modele('O23b-ecrire-while', 'Écrire une boucle while : cas 2', 'Une grandeur qui diminue : renvoyer sa dernière valeur.', '2-227', [
    programme('Un réservoir contient $500$ litres. Chaque jour, on en retire $35$ litres.\n\nÉcris la fonction `reste(s)` qui renvoie le volume du réservoir, en litres, la première fois qu\'il est strictement inférieur à `s`.' + UTIL, 'reste(s)', ['v = 500', 'while v >= s:', '    v = v - 35', 'return v'],
              ['reste(600)', 'reste(500)', 'reste(465)', 'reste(300)', 'reste(100)'], ['`v` est le volume du réservoir.', 'On continue tant qu\'il n\'est pas strictement inférieur à `s` : `while v >= s`. À la fin, on renvoie `v`.'], H23B),
    programme('On lâche une balle d\'une hauteur de $256$ cm. À chaque rebond, elle remonte à la moitié de la hauteur précédente.\n\nÉcris la fonction `hauteur(s)` qui renvoie la première hauteur, en centimètres, inférieure ou égale à `s`.' + UTIL, 'hauteur(s)', ['h = 256', 'while h > s:', '    h = h / 2', 'return h'],
              ['hauteur(300)', 'hauteur(256)', 'hauteur(100)', 'hauteur(32)', 'hauteur(5)'], ['`h` est la hauteur de la balle.', 'On continue tant qu\'elle est strictement supérieure à `s` : `while h > s`. À la fin, on renvoie `h`.'], H23B),
    programme('On part d\'un entier positif `n`. On lui retire $7$ autant de fois que possible, sans jamais obtenir un nombre négatif.\n\nÉcris la fonction `dernier(n)` qui renvoie le dernier nombre obtenu.' + UTIL, 'dernier(n)', ['while n >= 7:', '    n = n - 7', 'return n'],
              ['dernier(5)', 'dernier(7)', 'dernier(20)', 'dernier(49)', 'dernier(100)'], ['On peut encore retirer $7$ tant que `n` est supérieur ou égal à $7$ : `while n >= 7`.', 'À la fin, on renvoie `n`.'], H23B)],
       [{}] * 3, options=OPT, delay=240, level=3)
