"""Écrit les 9 modèles neufs des objectifs « Logique et listes en Python » (32, 33 et 36) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».
Objectif 32, phrases à classer : le bloc `associer` exige trois étiquettes, il n'y en a que deux ici (« pour tout »,
« il existe ») : la question est donc « coche les phrases qui veulent dire… ».
Programmes Python : jugés dans le navigateur, donc sans specs ; les solutions sont essayées par `tests-python` (en bas).

Usage : python3 docs/wip/questions/objectifs-suites-logique-python.py scripts/questions/1spe-objectifs-suites-logique-python
"""
import sys

from objectifs_suites_commun import cocher, groupe, qcm, var, variation

QU = 'Logique > Quantificateurs et négation'
modele = groupe(sys.argv[1], QU)

# --- Objectif 32 : quantification implicite ------------------------------------------------------------
Q32 = 'On considère la phrase : « %s »\n\nElle veut dire exactement :'
M32 = {1: ('Il existe', 'Un exemple ne suffit pas : la phrase parle de tous les cas.'), 2: ('Réciproque', 'Tu as échangé la condition et la conclusion.'), 3: ('Condition oubliée', 'La phrase ne parle que des cas où la condition est vraie.')}


def implicite(phrase, options, etape):
    return qcm(Q32 % phrase, options, 0, M32, [], [etape, 'Quand on ne le dit pas, « si…, alors… » est vrai **pour tous** les cas.'], 'De combien de cas parle la phrase : d\'un seul, ou de tous ?', melanger=True)


modele('O32a-phrase-de-meme-sens', 'Retrouver le « pour tout » caché dans une phrase', '« Si…, alors… » : la phrase de même sens.', '1SPE-203',
       [implicite('Si un entier est multiple de $10$, alors il est multiple de $5$.', ['Pour tout entier $n$, si $n$ est multiple de $10$, alors $n$ est multiple de $5$.', 'Il existe un entier $n$ multiple de $10$ et de $5$.', 'Pour tout entier $n$, si $n$ est multiple de $5$, alors $n$ est multiple de $10$.', 'Pour tout entier $n$, $n$ est multiple de $10$ et de $5$.'], 'La phrase parle de tous les multiples de $10$.'),
        implicite('Si un quadrilatère est un losange, alors ses diagonales sont perpendiculaires.', ['Pour tout quadrilatère $Q$, si $Q$ est un losange, alors ses diagonales sont perpendiculaires.', 'Il existe un losange dont les diagonales sont perpendiculaires.', 'Pour tout quadrilatère $Q$, si ses diagonales sont perpendiculaires, alors $Q$ est un losange.', 'Tous les quadrilatères ont des diagonales perpendiculaires.'], 'La phrase parle de tous les losanges.'),
        implicite('Si un réel est strictement supérieur à $3$, alors son carré est strictement supérieur à $9$.', ['Pour tout réel $x$, si $x > 3$, alors $x^2 > 9$.', 'Il existe un réel $x > 3$ tel que $x^2 > 9$.', 'Pour tout réel $x$, si $x^2 > 9$, alors $x > 3$.', 'Pour tout réel $x$, $x^2 > 9$.'], 'La phrase parle de tous les réels strictement supérieurs à $3$.')],
       [{}, {}, {}], delay=45, noeud=QU + ' > pour tout, il existe')
IE, PT = 'Cette phrase parle d\'au moins un cas : « il existe ».', 'Cette phrase parle de tous les cas : « pour tout ».'
C32 = 'Coche les phrases qui veulent dire « %s… ».'
H32 = 'La phrase parle-t-elle de tous les cas, ou d\'au moins un ?'
modele('O32b-pour-tout-ou-il-existe', 'Reconnaître un « pour tout » ou un « il existe » caché', 'Phrases à cocher.', '1SPE-203',
       [cocher(C32 % 'pour tout', ['Le carré d\'un réel est positif ou nul.', 'La somme de deux entiers impairs est paire.', 'Un entier peut être à la fois pair et premier.', 'L\'équation $x^2=5$ a une solution réelle.', 'On peut trouver un réel plus petit que son carré.'], [('Il existe', IE)] * 3, [],
               ['« Le carré d\'un réel » et « la somme de deux entiers impairs » parlent de n\'importe quel réel, de n\'importe quels entiers impairs : pour tout.', '« Peut être », « a une solution » et « on peut trouver » parlent d\'au moins un cas : il existe.'], H32),
        cocher(C32 % 'il existe', ['Certains rectangles sont des carrés.', 'L\'équation $x^3=2$ a une solution réelle.', 'Un multiple de $6$ est un multiple de $3$.', 'Un triangle équilatéral est isocèle.', 'Le produit de deux réels négatifs est positif.'], [('Pour tout', PT)] * 3, [],
               ['« Certains » et « a une solution » parlent d\'au moins un cas : il existe.', '« Un multiple de $6$ », « un triangle équilatéral » et « le produit de deux réels négatifs » parlent de n\'importe lequel : pour tout.'], H32)],
       [{}, {}], delay=60, noeud=QU + ' > pour tout, il existe')
Q32C = 'La phrase « %s » est fausse.\n\nUn contre-exemple est :'
M32C = {1: ('Exemple qui marche', 'Ici, la phrase est vraie : ce n\'est pas un contre-exemple.'), 2: ('Condition non remplie', 'La condition après « si » n\'est pas remplie : ce cas ne compte pas.'), 3: ('Condition non remplie', 'La condition après « si » n\'est pas remplie : ce cas ne compte pas.')}
H32C = 'Un contre-exemple rend vraie la condition, et fausse la conclusion.'
modele('O32c-contre-exemple', 'Choisir un contre-exemple', '« Si…, alors… » fausse.', '1SPE-203',
       [qcm(Q32C % 'Si un entier est multiple de $3$, alors il est multiple de $6$.', ['${{eval:6*k+3}}$', '${{eval:6*k}}$', '${{eval:6*k+2}}$', '${{eval:6*k+1}}$'], 0, M32C, [var('k', '2..9')], ['${{eval:6*k+3}}$ est multiple de $3$, mais il est impair, donc pas multiple de $6$.'], H32C, melanger=True),
        qcm(Q32C % 'Si $x^2 > {{eval:a^2}}$, alors $x > {{a}}$.', ['$x=-{{eval:a+1}}$', '$x={{eval:a+1}}$', '$x=-{{eval:a-1}}$', '$x=0$'], 0, M32C, [var('a', '2..9')], ['$(-{{eval:a+1}})^2={{eval:(a+1)^2}}$ est supérieur à ${{eval:a^2}}$, mais $-{{eval:a+1}}$ est inférieur à ${{a}}$.'], H32C, melanger=True),
        qcm(Q32C % 'Si un entier est premier, alors il est impair.', ['$2$', '$7$', '$9$', '$15$'], 0, M32C, [], ['$2$ est premier, et il est pair.'], H32C, melanger=True)],
       [{'k': 3}, {'a': 4}, {}], delay=45, noeud=QU + ' > pour tout, il existe')

# --- Objectif 33 : négation ---------------------------------------------------------------------------------
Q33 = 'La négation de la proposition « %s » est :'
NEG = QU + ' > négation d\'une proposition'
H33 = 'Quand cette proposition est-elle fausse ?'
MQ, MI, MD = ('Quantificateur gardé', 'Change aussi le début : « pour tout » devient « il existe », et inversement.'), ('Contraire mal formé', 'Le contraire de $<$ est $\\geqslant$ : l\'égalité change de côté.'), ('Conclusion gardée', 'Tu as changé le début, mais pas la suite.')
CUB = [var('a', '2..9'), var('b', '1..9;±'), var('c', '1..20')]
T33 = 'Écrire la négation d\'une proposition : cas %d'
modele('O33a-nier-pour-tout', T33 % 1, '« Pour tout ».', '1SPE-204',
       [qcm(Q33 % 'pour tout réel $x$, ${{a}}x{{b;+}} < {{c}}$', ['il existe un réel $x$ tel que ${{a}}x{{b;+}}\\geqslant{{c}}$', 'pour tout réel $x$, ${{a}}x{{b;+}}\\geqslant{{c}}$', 'il existe un réel $x$ tel que ${{a}}x{{b;+}} > {{c}}$', 'il existe un réel $x$ tel que ${{a}}x{{b;+}} < {{c}}$'], 0, {1: MQ, 2: MI, 3: MD}, CUB,
            ['Elle est fausse dès qu\'un seul réel ne vérifie pas l\'inégalité : « il existe ».', 'Le contraire de $<$ est $\\geqslant$.'], H33, melanger=True),
        qcm(Q33 % 'pour tout entier naturel $n$, $u_n\\geqslant{{c}}$', ['il existe un entier naturel $n$ tel que $u_n < {{c}}$', 'pour tout entier naturel $n$, $u_n < {{c}}$', 'il existe un entier naturel $n$ tel que $u_n\\leqslant{{c}}$', 'il existe un entier naturel $n$ tel que $u_n\\geqslant{{c}}$'], 0,
            {1: MQ, 2: ('Contraire mal formé', 'Le contraire de $\\geqslant$ est $<$ : l\'égalité change de côté.'), 3: MD}, CUB[2:], ['Elle est fausse dès qu\'un seul terme est strictement inférieur à ${{c}}$ : « il existe ».', 'Le contraire de $\\geqslant$ est $<$.'], H33, melanger=True)],
       [{'a': 2, 'b': 3, 'c': 5}, {'c': 5}], delay=45, noeud=NEG)
modele('O33b-nier-il-existe', T33 % 2, '« Il existe ».', '1SPE-204',
       [qcm(Q33 % 'il existe un entier $n$ tel que $n^2={{c}}$', ['pour tout entier $n$, $n^2\\neq{{c}}$', 'il existe un entier $n$ tel que $n^2\\neq{{c}}$', 'pour tout entier $n$, $n^2={{c}}$', 'il existe un seul entier $n$ tel que $n^2={{c}}$'], 0, {1: MQ, 2: MD, 3: ('Un seul', 'La négation dit qu\'il n\'y en a aucun.')}, [var('c', '2..50')],
            ['Dire qu\'il n\'en existe aucun, c\'est dire que tous vérifient le contraire : « pour tout ».', 'Le contraire de $=$ est $\\neq$.'], H33, melanger=True),
        qcm(Q33 % 'il existe un réel $x$ tel que $x^2{{b;+}}x\\leqslant-{{c}}$', ['pour tout réel $x$, $x^2{{b;+}}x > -{{c}}$', 'il existe un réel $x$ tel que $x^2{{b;+}}x > -{{c}}$', 'pour tout réel $x$, $x^2{{b;+}}x\\geqslant-{{c}}$', 'pour tout réel $x$, $x^2{{b;+}}x\\leqslant-{{c}}$'], 0,
            {1: MQ, 2: ('Contraire mal formé', 'Le contraire de $\\leqslant$ est $>$ : l\'égalité change de côté.'), 3: MD}, [var('b', '2..9;±'), var('c', '1..20')], ['Dire qu\'il n\'en existe aucun, c\'est dire que tous vérifient le contraire : « pour tout ».', 'Le contraire de $\\leqslant$ est $>$.'], H33, melanger=True)],
       [{'c': 7}, {'b': 3, 'c': 5}], delay=45, noeud=NEG)
MSI = {1: ('Quantificateur gardé', 'Un seul cas suffit à la rendre fausse : « il existe ».'), 2: ('« Si…, alors… » gardé', 'La négation dit : la condition est vraie **et** la conclusion est fausse.'.replace('**', '')), 3: ('Réciproque', 'Échanger la condition et la conclusion ne donne pas la négation.')}
E33 = 'Elle est fausse dès qu\'un seul cas vérifie la condition sans vérifier la conclusion : « il existe… et… ».'
modele('O33c-nier-si-alors', T33 % 3, '« Pour tout…, si…, alors… ».', '1SPE-204',
       [qcm(Q33 % 'pour tout réel $x$, si $x > {{a}}$, alors $x^2 > {{c}}$', ['il existe un réel $x$ tel que $x > {{a}}$ et $x^2\\leqslant{{c}}$', 'pour tout réel $x$, si $x > {{a}}$, alors $x^2\\leqslant{{c}}$', 'il existe un réel $x$ tel que, si $x > {{a}}$, alors $x^2\\leqslant{{c}}$', 'pour tout réel $x$, si $x^2 > {{c}}$, alors $x > {{a}}$'], 0, MSI, [var('a', '2..9'), var('c', '10..90')], [E33], H33, melanger=True),
        qcm(Q33 % 'pour tout entier $n$, si $n$ est multiple de ${{a}}$, alors $n$ est pair', ['il existe un entier $n$ multiple de ${{a}}$ et impair', 'pour tout entier $n$, si $n$ est multiple de ${{a}}$, alors $n$ est impair', 'il existe un entier $n$ tel que, si $n$ est multiple de ${{a}}$, alors $n$ est impair', 'pour tout entier $n$, si $n$ est pair, alors $n$ est multiple de ${{a}}$'], 0, MSI, [var('a', '3..9')], [E33], H33, melanger=True)],
       [{'a': 3, 'c': 20}, {'a': 5}], delay=60, noeud=NEG)

# --- Objectif 36 : écrire le code ------------------------------------------------------------------------------
LI = 'Algorithmique > Listes > parcourir une liste'
PROGRAMMES = []


def programme(consigne, entete, solution, essais, etape, hint):
    PROGRAMMES.append((entete, solution, essais))
    nom = entete.split('(')[0]
    corps = '\n'.join('      ' + ligne for ligne in solution)
    return variation(f'Écris la fonction `{entete}` {consigne}\n\n```python-a-ecrire\nfonction: {nom}\ndepart: |\n  def {entete}:\n      ...\nsolution: |\n  def {entete}:\n{corps}\n'
                     f'essais: {" ; ".join(essais)}\nexiger: boucle\n```', [], [], [etape], hint)


OPT = {'intent': 'algorithm'}
modele('O36a-compter', 'Écrire un parcours de liste : cas 1', 'Compter.', '1SPE-210',
       [programme('qui renvoie le nombre d\'éléments pairs de la liste d\'entiers `L`.', 'nb_pairs(L)', ['n = 0', 'for x in L:', '    if x % 2 == 0:', '        n = n + 1', 'return n'], ['nb_pairs([3, 8, 5, 10])', 'nb_pairs([1, 7])', 'nb_pairs([])', 'nb_pairs([2, 2, 0, -4, 9])'],
                  'Le compteur part de $0$ et augmente de $1$ à chaque élément pair.', 'Un entier `x` est pair quand `x % 2` vaut $0$.'),
        programme('qui renvoie le nombre de fois où la valeur `a` apparaît dans la liste `L`, sans utiliser `count`.', 'nb_fois(L, a)', ['n = 0', 'for x in L:', '    if x == a:', '        n = n + 1', 'return n'], ['nb_fois([3, 8, 3, 10], 3)', 'nb_fois([1, 7], 4)', 'nb_fois([], 2)', 'nb_fois([5, 5, 5], 5)'],
                  'Le compteur part de $0$ et augmente de $1$ à chaque élément égal à `a`.', 'Compare chaque élément à `a`, et compte.')],
       [{}, {}], noeud=LI, options=OPT, delay=240, level=2)
modele('O36b-additionner', 'Écrire un parcours de liste : cas 2', 'Additionner.', '1SPE-210',
       [programme('qui renvoie la somme des carrés des éléments de la liste `L`.', 'somme_carres(L)', ['s = 0', 'for x in L:', '    s = s + x ** 2', 'return s'], ['somme_carres([1, 2, 3])', 'somme_carres([-4, 5])', 'somme_carres([])', 'somme_carres([10])'],
                  'La somme part de $0$, et on lui ajoute le carré de chaque élément.', 'Pars de $0$ et ajoute le carré de chaque élément.'),
        programme('qui renvoie la somme des éléments positifs de la liste `L`.', 'somme_positifs(L)', ['s = 0', 'for x in L:', '    if x > 0:', '        s = s + x', 'return s'], ['somme_positifs([3, -8, 5])', 'somme_positifs([-1, -2])', 'somme_positifs([])', 'somme_positifs([4, 0, 6, -10, 1])'],
                  'La somme part de $0$, et on lui ajoute seulement les éléments positifs.', 'Pars de $0$ et n\'ajoute un élément que s\'il est positif.')],
       [{}, {}], noeud=LI, options=OPT, delay=240, level=2)
modele('O36c-chercher', 'Écrire un parcours de liste : cas 3', 'Chercher.', '1SPE-209',
       [programme('qui renvoie `True` si la valeur `a` est dans la liste `L`, et `False` sinon. Utilise une boucle.', 'contient(L, a)', ['for x in L:', '    if x == a:', '        return True', 'return False'], ['contient([3, 8, 5], 8)', 'contient([3, 8, 5], 4)', 'contient([], 1)', 'contient([7, 2, 9], 9)'],
                  'On renvoie `True` dès qu\'on trouve `a`. Si la boucle finit sans l\'avoir trouvé, on renvoie `False`.', 'Quand peut-on être sûr que `a` n\'est pas dans la liste ?'),
        programme('qui renvoie l\'indice de la première apparition de la valeur `a` dans la liste `L`, et $-1$ si elle n\'y est pas. N\'utilise pas `index`.', 'position(L, a)', ['for i in range(len(L)):', '    if L[i] == a:', '        return i', 'return -1'], ['position([3, 8, 5], 5)', 'position([3, 8, 3], 3)', 'position([1, 2], 7)', 'position([], 4)'],
                  'On parcourt les indices et on renvoie le premier qui convient. Si la boucle finit, on renvoie $-1$.', 'Parcours les indices avec `range(len(L))`.')],
       [{}, {}], noeud=LI, options=OPT, delay=240, level=2)

# tests-python : chaque solution tourne sur ses essais, et `...` seul (rien écrit) ne donne jamais la bonne réponse partout.
for entete, solution, essais in PROGRAMMES:
    espace = {}
    exec(f'def {entete}:\n' + '\n'.join('    ' + ligne for ligne in solution), espace)
    resultats = [eval(e, espace) for e in essais]
    assert len(set(map(repr, resultats))) > 1, entete
    print(entete, resultats)
