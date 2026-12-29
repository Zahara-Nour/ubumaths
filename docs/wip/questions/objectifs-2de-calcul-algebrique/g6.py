"""Écrit les 10 modèles neufs du groupe « Variables en Python » (objectifs 32 à 35).

Usage : python3 docs/wip/questions/objectifs-2de-calcul-algebrique/g6.py scripts/questions/2de-objectifs-calcul-algebrique-python
"""
import sys

from commun import G, case, distinctes, err, ev, groupe, qcm, var, variation

ALGO = 'Algorithmique > Variables et instructions'
modele = groupe(sys.argv[1], ALGO, G)
PY = {'options': {'intent': 'algorithm'}}

# --- Objectif 32 : type d'une variable -----------------------------------------------------------------------------------------------
T32 = 'Donner le type d\'une variable : cas %d'
TYPES = ['entier (`int`)', 'flottant (`float`)', 'chaîne de caractères (`str`)', 'booléen (`bool`)']
NOMS = ['Entier', 'Flottant', 'Chaîne', 'Booléen']


def typer(enonce, juste, messages, variables, etape, hint, conditions=()):
    return qcm(enonce, TYPES, juste, {i: (NOMS[i], m) for i, m in enumerate(messages) if m}, variables, [etape], hint, list(conditions))


def apres(ligne, *reste):
    return typer('Après cette instruction Python, quel est le type de la variable `x` ?\n\n```python\n%s\n```' % ligne, *reste)


PAS_STR = 'Il n\'y a pas de guillemets : ce n\'est pas une chaîne de caractères.'
PAS_BOOL = 'Un booléen vaut `True` ou `False`.'
M32 = {'noeud': ALGO + ' > types', 'delay': 30, **PY}
H32 = 'Regarde l\'opération, et pas seulement la valeur du résultat.'
AB = [var('a', '2..9'), var('b', '2..9')]
modele('O32a-apres-un-calcul', T32 % 1, 'Après un calcul.', '2-223',
       [apres('x = {{c}} / {{b}}', 1, ['La division `/` donne toujours un flottant, même si le résultat tombe juste.', None, PAS_STR, PAS_BOOL], [var('b', '2..5'), var('q', '2..6'), var('c', 'eval:b*q')], 'La division `/` donne toujours un flottant : `x` vaut `{{q}}.0`.', H32),
        apres('x = {{a}} * {{b}} + 1', 0, [None, 'Il n\'y a que des entiers, une multiplication et une addition : le résultat reste entier.', PAS_STR, PAS_BOOL], AB, 'Une somme et un produit d\'entiers donnent un entier.', H32),
        apres('x = {{a}} * {{b}}.0', 1, ['Un des deux nombres est un flottant : le résultat l\'est aussi.', None, PAS_STR, PAS_BOOL], AB, '`{{b}}.0` est un flottant : le produit est un flottant.', H32)],
       [{'b': 2, 'q': 3}, {'a': 2, 'b': 3}, {'a': 2, 'b': 3}], **M32)
GUILLEMETS = 'Les guillemets indiquent une chaîne de caractères, même autour d\'un nombre.'
COMPARE = 'C\'est une comparaison : le résultat est vrai ou faux, pas un nombre.'
H32B = 'Y a-t-il des guillemets ? Est-ce une comparaison ?'
modele('O32b-guillemets-ou-comparaison', T32 % 2, 'Après des guillemets ou une comparaison.', '2-223',
       [apres('x = "{{n}}"', 2, [GUILLEMETS, GUILLEMETS, None, PAS_BOOL], [var('n', '10..99')], GUILLEMETS, H32B),
        apres('x = {{a}} < {{b}}', 3, [COMPARE, COMPARE, PAS_STR, None], AB, 'Une comparaison donne un booléen : ici `x` vaut `{{if:a<b|True|False}}`.', H32B, ['a != b']),
        apres('x = "{{a}}" + "{{b}}"', 2, [GUILLEMETS, GUILLEMETS, None, PAS_BOOL], AB, 'Entre deux chaînes, `+` les met bout à bout : `x` vaut `"{{a}}{{b}}"`.', H32B)],
       [{'n': 12}, {'a': 3, 'b': 5}, {'a': 3, 'b': 5}], **M32)
Q32 = 'Un programme Python garde en mémoire %s. Quel type convient le mieux ?'
H32C = 'Donne un exemple de valeur : est-ce un nombre entier, un nombre à virgule, un texte, un vrai ou faux ?'
ENT, FLO, STR, BOO = 'Cette valeur n\'est pas toujours un nombre entier.', 'Cette valeur est toujours un nombre entier.', 'On veut pouvoir calculer avec cette valeur : ce n\'est pas un texte.', 'Cette valeur peut prendre plus de deux états : un booléen ne suffit pas.'
OUINON = 'Il n\'y a que deux réponses possibles, oui ou non : un type est fait pour cela.'
ZERO = 'Un code postal peut commencer par un zéro, qu\'un nombre perdrait.'
modele('O32c-choisir-un-type', T32 % 3, 'Choisir le type pour une situation.', '2-218',
       [typer(Q32 % 'le nombre de pages d\'un livre', 0, [None, FLO, STR, BOO], [], 'Un nombre de pages est un entier.', H32C),
        typer(Q32 % 'la température d\'une pièce, au dixième de degré', 1, [ENT, None, STR, BOO], [], 'Une température au dixième de degré est un nombre à virgule : un flottant.', H32C),
        typer(Q32 % 'le code postal d\'une ville, par exemple celui de Bourg-en-Bresse, 01000', 2, [ZERO, ZERO, None, BOO], [], 'Le zéro du début compte et on ne calcule pas avec un code postal : c\'est une chaîne de caractères.', H32C),
        typer(Q32 % 'le fait qu\'une lampe soit allumée ou non', 3, [OUINON, OUINON, OUINON, None], [], 'Il n\'y a que deux états, vrai ou faux : c\'est un booléen.', H32C)],
       [{}] * 4, **M32)

# --- Objectif 33 : valeur après une suite d'instructions ----------------------------------------------------------------------------------
T33 = 'Trouver la valeur d\'une variable à la fin d\'un programme : cas %d'
M33 = {'noeud': ALGO + ' > variables et affectation', 'delay': 60, **PY}
H33 = 'Écris la valeur de chaque variable après chaque ligne.'


def derouler(lignes, cases, variables, etapes, conditions=(), naturel=False):
    """`cases` : [(lettre, attendue, erreurs)]."""
    texte = 'On exécute %s suivant.\n\n```%s\n%s\n```\n\nÀ la fin, %s.' % ('l\'algorithme' if naturel else 'le programme Python', '' if naturel else 'python', '\n'.join(lignes), ' et '.join('$%s=?$' % c[0] for c in cases))
    return variation(texte, variables, [case(r, [err(*e) for e in faux]) for _, r, faux in cases], etapes, H33, list(conditions))


modele('O33a-variable-modifiee', T33 % 1, 'Une variable modifiée à partir d\'elle-même.', '2-224',
       [derouler(['x = {{a}}', 'x = {{b}} * x + {{c}}', 'x = x - {{d}}'], [('x', ev('b*a+c-d'), [(ev('a-d'), 'Ligne oubliée', 'La deuxième ligne a changé la valeur de `x` : la troisième part de cette nouvelle valeur.'), (ev('b*a+c'), 'Dernière ligne oubliée', 'Il reste une ligne à exécuter.')])], [var('a', '2..9'), var('b', '2..5'), var('c', '1..9'), var('d', '2..9')], ['Après la deuxième ligne, `x` vaut $%s$.' % ev('b*a+c'), 'Après la troisième, `x` vaut $%s-{{d}}=%s$.' % (ev('b*a+c'), ev('b*a+c-d'))]),
        derouler(['x = {{a}}', 'x = x + {{b}}', 'x = x * x'], [('x', ev('(a+b)^2'), [(ev('a^2'), 'Ligne oubliée', 'La deuxième ligne a changé la valeur de `x` : la troisième part de cette nouvelle valeur.'), (ev('a*(a+b)'), 'Ancienne valeur', 'Les deux `x` de la dernière ligne ont la même valeur : la dernière calculée.')])], [var('a', '1..6'), var('b', '1..5')], ['Après la deuxième ligne, `x` vaut $%s$.' % ev('a+b'), 'Après la troisième, `x` vaut $%s\\times%s=%s$.' % (ev('a+b'), ev('a+b'), ev('(a+b)^2'))], ['a^2 != a*(a+b)'])],
       [{'a': 3, 'b': 2, 'c': 1, 'd': 4}, {'a': 2, 'b': 3}], **M33)
XY = [var('a', '2..20'), var('b', '2..20')]
modele('O33b-valeur-ecrasee', T33 % 2, 'Échanger deux variables : réussi ou raté.', '2-225',
       [derouler(['x = {{a}}', 'y = {{b}}', 'y = x', 'x = y'], [('x', '{{a}}', [('{{b}}', 'Échange supposé', 'La troisième ligne a écrasé la valeur de départ de `y` : elle est perdue.')]), ('y', '{{a}}', [('{{b}}', 'Valeur écrasée', 'La troisième ligne remplace la valeur de `y`.')])], XY, ['Après `y = x`, les deux variables valent ${{a}}$ : la valeur ${{b}}$ est perdue.', 'La dernière ligne ne change rien : `x` et `y` valent ${{a}}$. L\'échange est raté.'], ['a != b']),
        derouler(['x = {{a}}', 'y = {{b}}', 't = y', 'y = x', 'x = t'], [('x', '{{b}}', [('{{a}}', 'Copie oubliée', 'La variable `t` a gardé la valeur de départ de `y`.')]), ('y', '{{a}}', [('{{b}}', 'Valeur écrasée', 'La quatrième ligne remplace la valeur de `y`.')])], XY, ['`t` garde la valeur de départ de `y` : ${{b}}$.', 'Puis `y` prend la valeur ${{a}}$ et `x` la valeur de `t`, ${{b}}$. L\'échange est réussi.'], ['a != b'])],
       [{'a': 5, 'b': 8}] * 2, **M33)
def naturel(lignes, *reste):
    return derouler(lignes, *reste, naturel=True)


modele('O33c-langage-naturel', T33 % 3, 'En langage naturel, avec la flèche.', '2-219',
       [naturel(['x ← {{a}}', 'y ← {{b}}', 'x ← x + y', 'y ← x − y'], [('x', ev('a+b'), [('{{a}}', 'Valeur de départ', 'La troisième ligne change la valeur de `x`.')]), ('y', '{{a}}', [(ev('a-b'), 'Ancienne valeur de x', 'La dernière ligne utilise la nouvelle valeur de `x`.')])], XY, ['Après la troisième ligne, `x` vaut $%s$.' % ev('a+b'), '`y` prend la valeur $%s-{{b}}={{a}}$.' % ev('a+b')], ['a != b']),
        naturel(['x ← {{a}}', 'y ← x × x', 'x ← y − x', 'y ← y + x'], [('x', ev('a^2-a'), [('{{a}}', 'Valeur de départ', 'La troisième ligne change la valeur de `x`.')]), ('y', ev('2*a^2-a'), [(ev('a^2+a'), 'Ancienne valeur de x', 'La dernière ligne utilise la nouvelle valeur de `x`.')])], [var('a', '3..9')], ['`y` vaut $%s$, puis `x` vaut $%s-{{a}}=%s$.' % (ev('a^2'), ev('a^2'), ev('a^2-a')), '`y` prend la valeur $%s+%s=%s$.' % (ev('a^2'), ev('a^2-a'), ev('2*a^2-a'))])],
       [{'a': 5, 'b': 8}, {'a': 4}], **M33)

# --- Objectifs 34 et 35 : code écrit par l'élève --------------------------------------------------------------------------------------------------


def code(texte, fonction, parametres, corps, essais, variables, etapes, hint, depart=('return ...',), conditions=()):
    entete = 'def %s(%s):' % (fonction, parametres)

    def bloc(lignes):
        return '\n'.join(['  ' + entete] + ['      ' + x for x in lignes])
    return variation('%s\n\n```python-a-ecrire\nfonction: %s\ndepart: |\n%s\nsolution: |\n%s\nessais: %s\ntolérance: 1e-9\n```' % (texte, fonction, bloc(depart), bloc(corps), ' ; '.join('%s(%s)' % (fonction, e) for e in essais)), variables, [], etapes, hint, list(conditions))


T34 = 'Écrire une formule en Python : cas %d'
M34 = {'delay': 120, **PY}
modele('O34a-parentheses-et-quotient', T34 % 1, 'Parenthèses et quotient.', '2-220',
       [code('Un cycliste fait l\'aller à la vitesse $a$ et le retour, par la même route, à la vitesse $b$. Sa vitesse moyenne est $\\dfrac{2ab}{a+b}$.\n\nÉcris la fonction `vitesse_moyenne(a, b)` qui renvoie cette vitesse.', 'vitesse_moyenne', 'a, b', ['return 2 * a * b / (a + b)'], ['15, 30', '20, 20', '12, 18'], [], ['Chaque multiplication s\'écrit avec `*` : `2 * a * b`.', 'Tout le dénominateur va entre parenthèses : `2 * a * b / (a + b)`.'], 'Comment dire à Python que l\'on divise par toute la somme ?'),
        code('Écris la fonction `image(x)` qui renvoie $\\dfrac{ {{a}}x+{{b}} }{ x+{{c}} }$ pour un nombre `x` positif.', 'image', 'x', ['return ({{a}} * x + {{b}}) / (x + {{c}})'], ['0', '1', '4', '2.5'], [var('a', '2..9'), var('b', '1..9'), var('c', '2..9')], ['`{{a}}x` ne veut rien dire en Python : on écrit `{{a}} * x`.', 'Le numérateur et le dénominateur vont entre parenthèses : `({{a}} * x + {{b}}) / (x + {{c}})`.'], 'Le numérateur et le dénominateur sont des sommes : que faut-il ajouter autour ?')],
       [{}, {'a': 3, 'b': 5, 'c': 2}], **M34)
modele('O34b-puissance-et-produits', T34 % 2, 'Puissance et produits.', '2-220',
       [code('Un objet de masse $m$ (en kg) et de vitesse $v$ (en m/s) a une énergie, en joules, égale à $\\dfrac{1}{2}mv^2$.\n\nÉcris la fonction `energie(m, v)` qui renvoie cette énergie.', 'energie', 'm, v', ['return m * v ** 2 / 2'], ['2, 3', '1, 10', '80, 5'], [], ['Le carré de `v` s\'écrit `v ** 2`.', 'La puissance passe avant les produits : `m * v ** 2 / 2`.'], 'Comment écrit-on une puissance en Python ?'),
        code('Écris la fonction `image(x)` qui renvoie ${{a}}x^3-{{b}}x^2+{{c}}$.', 'image', 'x', ['return {{a}} * x ** 3 - {{b}} * x ** 2 + {{c}}'], ['0', '1', '-2', '3'], [var('a', '2..5'), var('b', '2..9'), var('c', '1..9')], ['$x^3$ s\'écrit `x ** 3` et $x^2$ s\'écrit `x ** 2`.', 'Chaque produit s\'écrit avec `*` : `{{a}} * x ** 3 - {{b}} * x ** 2 + {{c}}`.'], 'Comment écrit-on une puissance en Python ? Et un produit ?')],
       [{}, {'a': 2, 'b': 3, 'c': 5}], **M34)

T35 = 'Écrire une suite d\'instructions en Python : cas %d'
M35 = {'delay': 150, **PY}
DEPART = ('...', 'return ...')


def liste(*etapes):
    return 'Voici un programme de calcul :\n\n- choisir un nombre ;\n' + ' ;\n'.join('- ' + e for e in etapes) + '.\n\nÉcris la fonction `programme(x)` qui renvoie le résultat obtenu en partant du nombre `x`.'


H35 = 'Écris une instruction par étape. Attention à ne pas perdre le nombre de départ s\'il sert encore.'
modele('O35a-programme-de-calcul', T35 % 1, 'Traduire un programme de calcul.', '2-414',
       [code(liste('lui soustraire ${{a}}$', 'élever le résultat au carré', 'ajouter le nombre de départ'), 'programme', 'x', ['y = x - {{a}}', 'y = y ** 2', 'y = y + x', 'return y'], ['0', '3', '-2', '10'], [var('a', '2..9')], ['On garde le nombre de départ dans `x` et on calcule dans `y` : `y = x - {{a}}`, puis `y = y ** 2`.', 'Le nombre de départ sert encore : `y = y + x`, puis `return y`.'], H35, DEPART),
        code(liste('le multiplier par ${{a}}$', 'ajouter ${{b}}$', 'multiplier le résultat par le nombre de départ', 'diviser par ${{c}}$'), 'programme', 'x', ['y = {{a}} * x', 'y = y + {{b}}', 'y = y * x', 'y = y / {{c}}', 'return y'], ['0', '2', '-3', '5'], [var('a', '2..5'), var('b', '1..9'), var('c', '2..5')], ['On garde le nombre de départ dans `x` : `y = {{a}} * x`, puis `y = y + {{b}}`.', 'Le nombre de départ sert encore : `y = y * x`, puis `y = y / {{c}}` et `return y`.'], H35, DEPART)],
       [{'a': 3}, {'a': 2, 'b': 5, 'c': 4}], **M35)
modele('O35b-situation', T35 % 2, 'Traduire une situation.', '2-414',
       [code('Une citerne contient de l\'eau. On en utilise ${{r}}\\,\\%$, puis on y ajoute ${{q}}$ litres.\n\nÉcris la fonction `reste(v)` qui renvoie le volume final, en litres, quand la citerne contient `v` litres au départ.', 'reste', 'v', ['v = v - v * {{r}} / 100', 'v = v + {{q}}', 'return v'], ['1000', '500', '0'], [var('r', '10|15|20|30|40'), var('q', '20|50|80|120')], ['On enlève ${{r}}\\,\\%$ : `v = v - v * {{r}} / 100`.', 'On ajoute l\'eau : `v = v + {{q}}`, puis `return v`.'], 'Écris une instruction pour chaque étape, dans l\'ordre.', DEPART),
        code('Pour une course en taxi, on paie ${{p}}$ € de prise en charge et ${{k}}$ € par kilomètre. Le client ajoute à ce total un pourboire de $10\\,\\%$.\n\nÉcris la fonction `prix(d)` qui renvoie la somme payée, en euros, pour une course de `d` kilomètres.', 'prix', 'd', ['p = {{p}} + {{k}} * d', 'p = p + p * 10 / 100', 'return p'], ['0', '10', '25'], [var('p', '3|4|5|6'), var('k', '2|3')], ['Le prix de la course : `p = {{p}} + {{k}} * d`.', 'Le pourboire se calcule sur tout ce prix : `p = p + p * 10 / 100`, puis `return p`.'], 'Écris une instruction pour chaque étape, dans l\'ordre.', DEPART)],
       [{'r': 20, 'q': 50}, {'p': 4, 'k': 2}], **M35)
