"""Objectifs 5 à 9 de « Raisonner sur les entiers » (2de) : prouver avec des lettres. 13 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-prouver.py
- O6, O8 : mêmes choix dans tous les modèles de l'objectif, sinon les choix donnent la réponse.
- O7, O9 reprennent des variations de `d264f7aa`, `83082954` et `ae8fc470`, qui restent intacts.
"""
from objectifs_multiples_commun import MULTIPLES, PARITE, case, choix, cocher, err, ev, lot, poser, qcm

modele = lot('prouver', MULTIPLES)
U = {'pattern': 'u'}
VERT = '\\textcolor{{{color:primary.0}}}{ %s }'
ENTIER = '$n$ désigne un entier.'

# --- 5. Expression multiple d'un entier donné -------------------------------------------------------------------
CONST = ('Terme constant oublié', 'Le premier terme est un multiple, mais pas le second : leur somme n\'en est pas un.')
COEF = ('Coefficient oublié', 'Le second terme est un multiple, mais le premier ne l\'est pas pour toutes les valeurs de la lettre.')
AJOUT = ('Addition au lieu d\'un produit', 'Ajouter un nombre ne donne pas un de ses multiples : il faut multiplier.')
H5 = 'Dans quelles expressions peux-tu mettre ${{d}}$ en facteur ?'
Q5 = ENTIER + ' Coche toutes les expressions qui sont des multiples de ${{d}}$ quel que soit $n$.'
V5 = [('d', '3|4|5|7'), ('a', '2..5'), ('b', '1..6'), ('f', '2..4'), ('g', '1..9'), ('h', '2..9'), ('j', '1..5')]
C5 = ['mod(g,d) != 0', 'mod(h,d) != 0']
INTRUS5 = ['$' + ev('d*f') + 'n+{{g}}$', '${{h}}n+' + ev('d*j') + '$', '$n+{{d}}$']
FIN5 = ('Les autres expressions ne sont pas toujours des multiples de ${{d}}$ : pour $n=0$, $' + ev('d*f') + 'n+{{g}}$ vaut ${{g}}$ ; pour $n=1$, '
        '${{h}}n+' + ev('d*j') + '$ vaut $' + ev('h+d*j') + '$ et $n+{{d}}$ vaut $' + ev('d+1') + '$.')
modele('O5a-cocher-multiples', 'Cocher les expressions qui sont toujours des multiples', 'Intrus : 3n + 4, 4n + 6, n + 3.', '2-236',
       [cocher(Q5, ['$' + ev('d*a') + 'n+' + ev('d*b') + '$', '${{d}}(n+{{g}})$', *INTRUS5], [0, 1], {2: CONST, 3: COEF, 4: AJOUT}, V5,
               ['$' + ev('d*a') + 'n+' + ev('d*b') + '={{d}}({{a}}n+{{b}})$, et ${{d}}(n+{{g}})$ est déjà factorisée : ce sont des multiples de ${{d}}$.', FIN5],
               H5, C5),
        cocher(Q5, ['$' + ev('d*a') + 'n-' + ev('d*b') + '$', '$' + ev('d*f') + 'n^2$', *INTRUS5], [0, 1], {2: CONST, 3: COEF, 4: AJOUT}, V5,
               ['$' + ev('d*a') + 'n-' + ev('d*b') + '={{d}}({{a}}n-{{b}})$ et $' + ev('d*f') + 'n^2={{d}}\\times{{f}}n^2$ sont des multiples de ${{d}}$.', FIN5],
               H5, C5)], delay=60)

NC = ('Constante non divisée', 'Tu n\'as pas divisé le nombre seul par le facteur commun.')
ND = ('Coefficient non divisé', 'Tu n\'as pas divisé le coefficient de la lettre par le facteur commun.')
NR = ('Rien divisé', 'Tu as recopié l\'expression sans la diviser par le facteur commun.')


def quotient5():
    return case('{{p}}n+{{q}}', [err('{{p}}n+' + ev('d*q'), *NC), err(ev('d*p') + 'n+{{q}}', *ND), err(ev('d*p') + 'n+' + ev('d*q'), *NR)])


modele('O5b-factoriser-1', 'Montrer qu\'une expression est un multiple : cas 1', 'Mettre le nombre en facteur.', '2-236',
       [poser(ENTIER + ' Complète pour montrer que $' + ev('d*p') + 'n+' + ev('d*q') + '$ est un multiple de ${{d}}$.\n\n$'
              + ev('d*p') + 'n+' + ev('d*q') + '={{d}}\\times\\left(?\\right)$', [('d', '2..9'), ('p', '2..5'), ('q', '2..9')], [quotient5()],
              ['On met ${{d}}$ en facteur : $' + ev('d*p') + 'n={{d}}\\times{{p}}n$ et $' + ev('d*q') + '={{d}}\\times{{q}}$.',
               '$' + ev('d*p') + 'n+' + ev('d*q') + '={{d}}\\times\\left(' + VERT % '{{p}}n+{{q}}' + '\\right)$',
               '${{p}}n+{{q}}$ est un entier, donc l\'expression est un multiple de ${{d}}$.'],
              'Par combien faut-il multiplier ${{d}}$ pour obtenir chaque terme ?', ['gcd(p,q) == 1'])], delay=60)
SOMME5 = '({{a}}n+{{b}})+(' + ev('d*p-a') + 'n+' + ev('d*q-b') + ')'
modele('O5c-factoriser-2', 'Montrer qu\'une expression est un multiple : cas 2', 'Une somme à réduire d\'abord.', '2-236',
       [poser(ENTIER + ' Complète pour montrer que $' + SOMME5 + '$ est un multiple de ${{d}}$.\n\n$' + SOMME5 + '={{d}}\\times\\left(?\\right)$',
              [('d', '3..7'), ('p', '2..4'), ('q', '2..5'), ('a', '2..20'), ('b', '1..20')], [quotient5()],
              ['On réduit d\'abord : $' + SOMME5 + '=' + ev('d*p') + 'n+' + ev('d*q') + '$.',
               'On met ${{d}}$ en facteur : $' + ev('d*p') + 'n+' + ev('d*q') + '={{d}}\\times\\left(' + VERT % '{{p}}n+{{q}}' + '\\right)$.',
               '${{p}}n+{{q}}$ est un entier, donc l\'expression est un multiple de ${{d}}$.'],
              'Réduis d\'abord la somme, puis mets ${{d}}$ en facteur.',
              ['gcd(p,q) == 1', 'a < d*p-1', 'b < d*q', 'mod(a,d) != 0', 'mod(b,d) != 0'])], delay=75)

# --- 6. Paire ou impaire --------------------------------------------------------------------------------------------
C6 = ['toujours paire', 'toujours impaire', 'paire ou impaire, selon $n$']
P6, I6, S6 = 'Toujours paire', 'Toujours impaire', 'Selon n'


def parite(debut, expression, juste, messages, variables, etapes, hint):
    return qcm(f'{debut}\n\nL\'expression ${expression}$ est :', C6, juste, dict(zip([i for i in range(3) if i != juste], messages)), variables, etapes, hint)


H6 = 'Essaie avec $n=0$ puis avec $n=1$, et demande-toi si le terme en $n$ est toujours pair.'
PAIR6 = '$' + ev('2*u') + 'n=2\\times{{u}}n$ est toujours pair.'
VARIE = 'Le coefficient de la lettre est pair : ce terme est toujours pair, il ne change pas la parité.'
modele('O6a-parite-1', 'Expression paire ou impaire : cas 1', 'Entier quelconque.', '2-419',
       [parite(ENTIER, ev('2*u') + 'n+' + ev('2*v'), 0, [(I6, 'Les deux termes sont pairs : leur somme est paire.'), (S6, VARIE)],
               [('u', '2..5'), ('v', '1..5')], [PAIR6, '$' + ev('2*v') + '$ est pair aussi : la somme est toujours paire.'], H6),
        parite(ENTIER, ev('2*u') + 'n+' + ev('2*v+1'), 1, [(P6, 'Le premier terme est pair, le second est impair : leur somme est impaire.'), (S6, VARIE)],
               [('u', '2..5'), ('v', '0..4')], [PAIR6, '$' + ev('2*v+1') + '$ est impair : la somme est toujours impaire.'], H6),
        parite(ENTIER, ev('2*u+1') + 'n+{{v}}', 2, [(P6, 'Essaie deux entiers qui se suivent : la parité change.'), (I6, 'Essaie deux entiers qui se suivent : la parité change.')],
               [('u', '1..4'), ('v', '1..9')], ['Pour $n=0$, l\'expression vaut ${{v}}$ ; pour $n=1$, elle vaut $' + ev('2*u+1+v') + '$.',
                                               'L\'un est pair, l\'autre impair : cela dépend de $n$.'], H6)], noeud=PARITE, delay=45)

H6B = 'Le produit de deux nombres impairs est impair ; un produit qui contient un facteur pair est pair.'
DONNE = (S6, 'La parité de la lettre est donnée : on peut donc conclure.')
CALCUL = 'Remplace la lettre par un petit nombre de la bonne parité pour vérifier.'
N_I, N_P = '$n$ désigne un entier **impair**.', '$n$ désigne un entier **pair**.'
modele('O6b-parite-2', 'Expression paire ou impaire : cas 2', 'La parité de n est donnée.', '2-419',
       [parite(N_I, ev('2*u+1') + 'n+' + ev('2*v+1'), 0, [(I6, CALCUL), DONNE], [('u', '1..4'), ('v', '0..4')],
               ['$' + ev('2*u+1') + 'n$ est le produit de deux nombres impairs : il est impair.', 'On lui ajoute un nombre impair : la somme est paire.'], H6B),
        parite(N_P, 'n^2+' + ev('2*v+1'), 1, [(P6, CALCUL), DONNE], [('v', '0..4')],
               ['$n^2=n\\times n$ est pair, car $n$ est pair.', 'On lui ajoute un nombre impair : la somme est impaire.'], H6B),
        parite(N_I, 'n^2+' + ev('2*v'), 1, [(P6, CALCUL), DONNE], [('v', '1..5')],
               ['$n^2=n\\times n$ est impair, car $n$ est impair.', 'On lui ajoute un nombre pair : la somme est impaire.'], H6B),
        parite(N_P, ev('2*u+1') + 'n+' + ev('2*v'), 0, [(I6, CALCUL), DONNE], [('u', '1..4'), ('v', '1..5')],
               ['$' + ev('2*u+1') + 'n$ est pair, car $n$ est pair.', 'On lui ajoute un nombre pair : la somme est paire.'], H6B)], noeud=PARITE, delay=45)

# --- 7. Écrire 2 × (…) ou 2 × (…) + 1 --------------------------------------------------------------------------------
NM = '$n$ et $m$ désignent des entiers.'
modele('O7a-produit-pair', 'Écrire un nombre sous la forme 2 × (…)', 'Produit d\'un pair et d\'un impair.', '2-419',
       [poser(NM + ' Complète pour montrer que le produit est pair.\n\n$2n\\times(2m+{{a}})=2\\times\\left(?\\right)$', [('a', '3|5|7|9')],
              [case('2nm+{{a}}n', [err('4nm+' + ev('2*a') + 'n', 'Facteur 2 laissé', 'Le facteur 2 est déjà sorti de la parenthèse : ne le laisse pas dedans.'),
                                  err('2m+{{a}}', 'Facteur n perdu', 'Tu as perdu un facteur : la première lettre reste dans la parenthèse.'),
                                  err('2nm+{{a}}', 'n distribué une seule fois', 'La lettre multiplie chaque terme de la parenthèse.')], U)],
              ['$2n\\times(2m+{{a}})=2\\times n(2m+{{a}})$', '$n(2m+{{a}})=2nm+{{a}}n$ est un entier : le produit est pair.'],
              '$2n$ contient déjà le facteur $2$ : sors-le, et regarde ce qui reste.')], noeud=PARITE, delay=75)

MOITIE = ('Nombre non divisé par 2', 'Tu n\'as pas divisé le nombre seul par 2.')
LETTRES = ('Termes en n et m non divisés', 'Les termes avec une lettre aussi sont divisés par 2 dans la parenthèse.')
RIEN = ('Rien divisé par 2', 'Tu as recopié la somme sans la diviser par 2.')


def pair7(c, d):
    """(c'n + a) + (d'm + b) = 2 × (…), a et b impairs ; `c`, `d` : gabarits des coefficients divisés par 2 ('' pour 1)."""
    cc, dd = (ev('2*' + x) if x else '2' for x in (c, d))
    c, d = ('{{%s}}' % x if x else '' for x in (c, d))
    s = f'({cc}n+{{{{a}}}})+({dd}m+{{{{b}}}})'
    r = f'{c}n+{d}m+' + ev('(a+b)/2')
    return poser(NM + f' Complète pour montrer que la somme est paire.\n\n${s}=2\\times\\left(?\\right)$',
                 [('a', '1|3|5|7'), ('b', '1|3|5|7'), *([('c', '2..5')] if c else [])],
                 [case(r, [err(f'{c}n+{d}m+' + ev('a+b'), *MOITIE), err(f'{cc}n+{dd}m+' + ev('(a+b)/2'), *LETTRES), err(f'{cc}n+{dd}m+' + ev('a+b'), *RIEN)], U)],
                 [f'${s}={cc}n+{dd}m+' + ev('a+b') + '$', '$=2\\times\\left(' + VERT % r + '\\right)$',
                  'La parenthèse contient un entier : la somme est paire.'], 'Réduis la somme, puis mets $2$ en facteur.')


modele('O7b-montrer-pair', 'Montrer qu\'une expression est paire ou impaire : cas 1', 'Écrire 2 × (…).', '2-419', [pair7('', ''), pair7('c', '')],
       noeud=PARITE, delay=75)
UN = ('Le + 1 compté deux fois', 'Le + 1 est déjà en dehors de la parenthèse : ne le compte pas dedans.')
modele('O7c-montrer-impair', 'Montrer qu\'une expression est paire ou impaire : cas 2', 'Écrire 2 × (…) + 1.', '2-419',
       [poser(ENTIER + ' Complète pour montrer que ce nombre est impair.\n\n$' + ev('2*c') + 'n+' + ev('2*d+1') + '=2\\times\\left(?\\right)+1$',
              [('c', '2..5'), ('d', '1..6')],
              [case('{{c}}n+{{d}}', [err('{{c}}n+' + ev('2*d+1'), *UN), err(ev('2*c') + 'n+{{d}}', 'Coefficient de n non divisé', 'Tu n\'as pas divisé le coefficient de la lettre par 2.'),
                                     err('{{c}}n+' + ev('2*d'), *MOITIE)], U)],
              ['$' + ev('2*c') + 'n+' + ev('2*d+1') + '=' + ev('2*c') + 'n+' + ev('2*d') + '+1$', '$=2\\times\\left(' + VERT % '{{c}}n+{{d}}' + '\\right)+1$',
               'La parenthèse contient un entier : le nombre est impair.'], 'Mets d\'abord le $+1$ de côté, puis mets $2$ en facteur dans ce qui reste.'),
        poser(NM + ' Complète pour montrer que la somme est impaire.\n\n$(2n+' + ev('2*a') + ')+(2m+' + ev('2*b+1') + ')=2\\times\\left(?\\right)+1$',
              [('a', '1..5'), ('b', '1..5')],
              [case('n+m+' + ev('a+b'), [err('n+m+' + ev('2*a+2*b+1'), *UN), err('n+m+' + ev('2*a+2*b'), *MOITIE), err('2n+2m+' + ev('a+b'), *LETTRES)], U)],
              ['$(2n+' + ev('2*a') + ')+(2m+' + ev('2*b+1') + ')=2n+2m+' + ev('2*a+2*b') + '+1$', '$=2\\times\\left(' + VERT % ('n+m+' + ev('a+b')) + '\\right)+1$',
               'La parenthèse contient un entier : la somme est impaire.'], 'Mets d\'abord le $+1$ de côté, puis mets $2$ en facteur dans ce qui reste.')],
       noeud=PARITE, delay=75)

# --- 8. Choisir comment prouver ----------------------------------------------------------------------------------------
C8 = ['mettre un nombre en facteur', 'poser une division euclidienne', 'donner un contre-exemple', 'vérifier sur trois exemples']
F8, D8, X8, T8 = 'Factoriser', 'Division', 'Contre-exemple', 'Trois exemples'
H8 = 'La proposition parle-t-elle de deux nombres précis, ou de tous les entiers ? Est-elle vraie pour $n=0$ et pour $n=1$ ?'
TROIS = 'Trois exemples ne disent rien de tous les autres entiers.'


def methode(proposition, juste, messages, variables, etapes, conditions=()):
    return qcm(f'On considère la proposition : « {proposition} »\n\nPour prouver qu\'elle est vraie, ou qu\'elle est fausse, la bonne méthode est de :',
               C8, juste, messages, variables, etapes, H8, conditions)


T8T = 'Choisir comment prouver qu\'un nombre est un multiple, ou non : cas %d'
VRAI8 = {1: (D8, 'Une division ne traite qu\'une seule valeur de la lettre.'), 2: (X8, 'La proposition est vraie : elle n\'a pas de contre-exemple.'), 3: (T8, TROIS)}
FAUX8 = {0: (F8, 'On ne peut pas : un des deux termes n\'est pas un multiple de ce nombre.'), 1: (D8, 'La lettre peut prendre n\'importe quelle valeur : il faut d\'abord en choisir une.'),
         3: (T8, 'Un seul exemple bien choisi suffit pour prouver que la proposition est fausse.')}
NOMBRES8 = {0: (F8, 'Il n\'y a pas de lettre : la division donne directement la réponse.'), 2: (X8, 'La proposition parle de deux nombres précis, pas de tous les entiers.'),
            3: (T8, 'La proposition parle de deux nombres précis : il n\'y a pas d\'exemple à choisir.')}
modele('O8a-choisir-preuve-1', T8T % 1, '« Pour tout », vraie.', '2-236',
       [methode('Pour tout entier $n$, $' + ev('d*p') + 'n+' + ev('d*q') + '$ est un multiple de ${{d}}$.', 0, VRAI8, [('d', '3..9'), ('p', '2..5'), ('q', '1..7')],
                ['Il faut une preuve qui marche pour tous les entiers : on factorise.', '$' + ev('d*p') + 'n+' + ev('d*q') + '={{d}}({{p}}n+{{q}})$, et ${{p}}n+{{q}}$ est un entier.']),
        methode('Pour tout entier $n$, $(n+{{a}})+(' + ev('d-1') + 'n+' + ev('d*q-a') + ')$ est un multiple de ${{d}}$.', 0, VRAI8, [('d', '3..7'), ('q', '3..5'), ('a', '1..8')],
                ['Il faut une preuve qui marche pour tous les entiers : on réduit, puis on factorise.', 'La somme vaut ${{d}}n+' + ev('d*q') + '={{d}}(n+{{q}})$, et $n+{{q}}$ est un entier.'])], delay=45)
modele('O8b-choisir-preuve-2', T8T % 2, '« Pour tout », fausse.', '2-236',
       [methode('Pour tout entier $n$, $' + ev('d*p') + 'n+{{r}}$ est un multiple de ${{d}}$.', 2, FAUX8, [('d', '3..9'), ('p', '2..4'), ('r', '2..20')],
                ['Pour $n=0$, l\'expression vaut ${{r}}$, qui n\'est pas un multiple de ${{d}}$.', 'Ce contre-exemple suffit : la proposition est fausse.'], ['mod(r,d) != 0']),
        methode('Pour tout entier $n$, ${{a}}n+' + ev('d*q') + '$ est un multiple de ${{d}}$.', 2, FAUX8, [('d', '3..9'), ('a', '2..15'), ('q', '1..4')],
                ['Pour $n=1$, l\'expression vaut $' + ev('a+d*q') + '$, qui n\'est pas un multiple de ${{d}}$.', 'Ce contre-exemple suffit : la proposition est fausse.'], ['mod(a,d) != 0'])], delay=45)
modele('O8c-choisir-preuve-3', T8T % 3, 'Deux nombres donnés.', '2-236',
       [methode('${{N}}$ est un multiple de ${{d}}$.', 1, NOMBRES8, [('d', '7|11|13|17'), ('q', '21..55'), ('r', '0|0|2|5'), ('N', 'eval:d*q+r')],
                ['On pose la division euclidienne de ${{N}}$ par ${{d}}$ : ${{N}}={{d}}\\times{{q}}+{{r}}$.', 'Le reste est {{if:r==0|nul : la proposition est vraie|non nul : la proposition est fausse}}.'], ['N < 1000']),
        methode('${{d}}$ est un diviseur de ${{N}}$.', 1, NOMBRES8, [('d', '7|11|13|17'), ('q', '21..55'), ('r', '0|0|3|6'), ('N', 'eval:d*q+r')],
                ['On pose la division euclidienne de ${{N}}$ par ${{d}}$ : ${{N}}={{d}}\\times{{q}}+{{r}}$.', 'Le reste est {{if:r==0|nul : la proposition est vraie|non nul : la proposition est fausse}}.'], ['N < 1000'])], delay=45)

# --- 9. Compléter une démonstration --------------------------------------------------------------------------------------
FIN9 = choix(['la parenthèse contient un entier', 'la parenthèse contient un multiple de ${{a}}$', '$k$ et $m$ sont égaux', '$x$ et $y$ sont positifs'])
ERR9 = [err('1', 'Multiple de a', 'La parenthèse n\'est pas forcément un multiple de ce nombre, et ce n\'est pas nécessaire.'),
        err('2', 'k = m', 'Rien ne dit que ces deux entiers sont égaux.'), err('3', 'Positifs', 'Le signe ne joue aucun rôle ici.')]


def demo_multiples(mot, signe):
    autre = '-' if signe == '+' else '+'
    return poser(f'On veut démontrer que la {mot} de deux multiples de ${{{{a}}}}$ est un multiple de ${{{{a}}}}$. Complète.\n\n'
                 'Soit $x$ et $y$ deux multiples de ${{a}}$. Il existe un entier $k$ tel que $x={{a}}k$, et un entier $m$ tel que $y=?$.\n\n'
                 f'Donc $x{signe}y={{{{a}}}}\\times\\left(?\\right)$.\n\nC\'est un multiple de ${{{{a}}}}$, car :\n\n' + FIN9, [('a', '3..9')],
                 [case('{{a}}m', [err('{{a}}k', 'Même entier k', 'Tu as repris le même entier que pour le premier nombre : rien ne dit que les deux nombres sont égaux.'),
                                  err('m', 'Facteur oublié', 'Il manque le facteur : le second nombre est aussi un multiple.'),
                                  err('m+{{a}}', 'Addition', 'Un multiple s\'obtient en multipliant, pas en ajoutant.')], U),
                  case(f'k{signe}m', [err(f'k{autre}m', 'Mauvais signe', 'Relis l\'opération entre les deux nombres.'),
                                      err('km', 'Produit', 'Tu as multiplié : quand on factorise, l\'opération entre les termes reste la même.'),
                                      err(f'{{{{a}}}}k{signe}{{{{a}}}}m', 'Rien mis en facteur', 'Tu as recopié l\'expression : le facteur est déjà devant la parenthèse.')], U),
                  case('0', ERR9)],
                 ['$y$ est un multiple de ${{a}}$ : $y={{a}}m$, avec $m$ entier.', f'$x{signe}y={{{{a}}}}k{signe}{{{{a}}}}m={{{{a}}}}\\times(k{signe}m)$',
                  f'$k{signe}m$ est un entier : $x{signe}y$ est un multiple de ${{{{a}}}}$.'],
                 'Un multiple de ${{a}}$ s\'écrit ${{a}}$ fois un entier. Mets ensuite ${{a}}$ en facteur.')


modele('O9a-demontrer-multiples', 'Compléter une démonstration : cas 1', 'Somme ou différence de deux multiples.', '2-239',
       [demo_multiples('somme', '+'), demo_multiples('différence', '-')], delay=120, level=2)

FIN9B = choix(['la parenthèse contient un entier', 'la parenthèse contient un nombre impair', 'tout carré est impair', '$n^2$ est plus grand que $n$'])
ERR9B = [err('1', 'Parenthèse impaire', 'La parenthèse n\'a pas besoin d\'être impaire : c\'est le + 1 qui rend le nombre impair.'),
         err('2', 'Tout carré', 'C\'est faux : 4 est un carré, et il est pair.'), err('3', 'Ordre', 'Être plus grand ne dit rien de la parité.')]


def demo_impair(nombre, reste, variables):
    """`reste` : gabarit de ce qui s'ajoute dans la parenthèse ('' pour le carré seul)."""
    double = ev('2*c') if reste else ''
    fin = '+' + reste if reste else ''
    e = [err('4k^2+4k' + ('+' + double if reste else ''), 'Rien divisé par 2', 'Tu n\'as pas divisé par 2 : le facteur est déjà devant la parenthèse.'),
         err('2k^2+4k' + fin, 'Un seul terme divisé', 'Tu n\'as pas divisé tous les termes par 2.'), err('k^2+k' + fin, 'Divisé par 4', 'Tu as divisé par 4 : on met 2 en facteur.')]
    return poser(f'On veut démontrer que, si $n$ est un entier impair, alors ${nombre}$ est impair. Complète.\n\n'
                 'Comme $n$ est impair, il existe un entier $k$ tel que $n=2k+1$.\n\nDonc $n^2=(2k+1)^2=4k^2+?+1$.\n\n'
                 f'Ainsi, ${nombre}=2\\times\\left(?\\right)+1$.\n\nCe nombre est impair, car :\n\n' + FIN9B, variables,
                 [case('4k', [err('2k', 'Facteur 2 oublié', 'Dans le double produit, tu as oublié un facteur 2.'), err('4', 'Lettre oubliée', 'Le double produit contient aussi la lettre.'),
                              err('k', 'Coefficient oublié', 'Le double produit est deux fois le premier terme, fois le second.')], U),
                  case('2k^2+2k' + fin, e, U), case('0', ERR9B)],
                 ['Le double produit est $2\\times2k\\times1=4k$ : $n^2=4k^2+4k+1$.', f'${nombre}=2\\times\\left(2k^2+2k{fin}\\right)+1$',
                  'La parenthèse contient un entier : le nombre s\'écrit $2K+1$, avec $K$ entier. Il est impair.'],
                 '$(a+b)^2=a^2+2ab+b^2$. Mets ensuite $2$ en facteur dans tout ce qui précède le $+1$.')


modele('O9b-demontrer-impair', 'Compléter une démonstration : cas 2', 'Le carré d\'un nombre impair est impair.', '2-240',
       [demo_impair('n^2', '', []), demo_impair('n^2+' + ev('2*c'), '{{c}}', [('c', '1..6')])], noeud=PARITE, delay=150, level=2)
