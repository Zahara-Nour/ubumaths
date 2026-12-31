"""Écrit les 11 modèles neufs du groupe « Notation scientifique » (objectifs 12 à 17).

Usage : python3 docs/wip/questions/objectifs-3e-puissances/g3.py scripts/questions/3e-objectifs-puissances-notation
"""
import sys

from commun import DECIMALE, OFF, SCIENTIFIQUE, calcul, cocher, distinctes, echange, ev, frac, geste, groupe, positions, qcm, var

modele = groupe(sys.argv[1], SCIENTIFIQUE)
P6, P7 = '3-006', '3-007'
# Une mantisse égale à 1 est jugée perfectible : elle n'est jamais tirée.
FORME = {'pattern': 'm:number & gte(1) & lt(10) * 10^n:integer', 'message': 'C\'est égal, mais ce n\'est pas la notation scientifique : le nombre devant doit être au moins $1$ et plus petit que $10$.'}
S = 'Écris ce nombre en notation scientifique.\n\n'
SR = 'Donne le résultat en notation scientifique.\n\n'


def sci(m, x):
    return m + '\\times10^{ %s }' % (x if x.lstrip('-').isdigit() else ev(x))


def notation(formule, m, x, faux, variables, etapes, hint, conditions=(), avant=S):
    """`faux` : (exposant, nom, message), avec le même nombre devant."""
    return calcul(formule, sci(m, x), [(sci(m, y), nom, msg) for y, nom, msg in faux], variables, etapes + ['La notation scientifique est $%s$.' % sci(m, x)], hint,
                  list(conditions) + distinctes(x, *(y for y, _, _ in faux)) + ['(%s) != 0' % x, '(%s) != 1' % x], FORME, avant)


# --- Objectif 12 : reconnaître -------------------------------------------------------------------------------------
H12 = 'Deux conditions : un nombre devant compris entre $1$ et $10$ ($10$ exclu), et une puissance de $10$.'
GRAND = ('Nombre devant trop grand', 'Le nombre devant doit être plus petit que dix.')
PETIT = ('Nombre devant trop petit', 'Le nombre devant doit être au moins égal à un.')
PASDIX = ('Pas une puissance de 10', 'La notation scientifique utilise toujours une puissance de dix.')
V12 = [var('a', '11..98!m(10)'), var('c', '2..9'), var('d', '11..98!m(10)'), var('m', '2..7'), var('n', '2..7'), var('k', '2..9')]
modele('O12-cocher', 'Cocher les nombres écrits en notation scientifique', 'Cinq écritures, deux bonnes.', P6,
       [cocher('Coche les nombres écrits en notation scientifique.', o, [GRAND, PETIT, PASDIX], V12, e, H12, ['m != n'])
        for o, e in [
            (['$%s\\times10^{ -{{m}} }$' % ev('a/10', 'd'), '${{c}}\\times10^{ {{n}} }$', '${{d}}\\times10^{ {{m}} }$', '$0{,}{{k}}\\times10^{ {{n}} }$', '$%s\\times{{c}}^{ {{m}} }$' % ev('d/10', 'd')],
             ['$%s$ et ${{c}}$ sont entre $1$ et $10$, et ils sont multipliés par une puissance de $10$.' % ev('a/10', 'd'), '${{d}}$ est plus grand que $10$ et $0{,}{{k}}$ est plus petit que $1$.', '${{c}}^{ {{m}} }$ n\'est pas une puissance de $10$.']),
            (['$%s\\times10^{ {{n}} }$' % ev('a/10', 'd'), '${{c}}\\times10^{ -{{m}} }$', '$10\\times10^{ {{n}} }$', '$%s\\times10^{ -{{n}} }$' % ev('d/100', 'd'), '$%s\\times{{k}}^{ {{n}} }$' % ev('d/10', 'd')],
             ['$%s$ et ${{c}}$ sont entre $1$ et $10$, et ils sont multipliés par une puissance de $10$.' % ev('a/10', 'd'), 'Le nombre devant ne peut pas être $10$, ni $%s$, qui est plus petit que $1$.' % ev('d/100', 'd'), '${{k}}^{ {{n}} }$ n\'est pas une puissance de $10$.'])]],
       [{'a': 32, 'c': 7, 'd': 12, 'm': 5, 'n': 4, 'k': 5}] * 2, delay=45)

# --- Objectif 13 : nombre décimal → notation scientifique -------------------------------------------------------------
T13 = 'Écrire un nombre en notation scientifique : cas %d'
H13 = 'Place la virgule juste après le premier chiffre différent de zéro. De combien de rangs s\'est-elle déplacée ?'
RANGS = 'Recompte de combien de rangs la virgule se déplace.'
ABC = [var('a', '1..9'), var('b', '0..9'), var('c', '1..9'), var('M', 'eval:100*a+10*b+c')]
# aucun format ne groupe les chiffres d'un grand nombre : espaces écrites ici, selon p
GROUPE = '{{if:p==3|{{a}}\\,{{b}}{{c}}0|{{if:p==4|{{a}}{{b}}\\,{{c}}00|{{if:p==5|{{a}}{{b}}{{c}}\\,000|{{if:p==6|{{a}}\\,{{b}}{{c}}0\\,000|{{a}}{{b}}\\,{{c}}00\\,000}}}}}}}}'
modele('O13a-grand-nombre', T13 % 1, 'Grand nombre.', P6,
       [notation(GROUPE, ev('M/100', 'd'), 'p', [('-p', 'Signe de l\'exposant', 'Le nombre est plus grand que dix : l\'exposant est positif.'), ('p+1', 'Un rang de trop', RANGS), ('p-1', 'Un rang de moins', RANGS), ('p-2', 'Zéros comptés', 'On compte les rangs de la virgule, pas les zéros.')],
                 ABC + [var('p', '3..7')], ['Le nombre devant est $%s$, entre $1$ et $10$.' % ev('M/100', 'd'), 'La virgule se déplace de ${{p}}$ rangs vers la gauche : l\'exposant est ${{p}}$.'], H13)],
       [[{'a': 4, 'b': 5, 'c': 2, 'p': 4}, {'a': 7, 'b': 0, 'c': 3, 'p': 6}]], options=OFF, delay=45)
modele('O13b-petit-nombre', T13 % 2, 'Nombre plus petit que 1.', P6,
       [notation(ev('N*10^(-p-1)', 'd'), ev('N/10', 'd'), '-p', [('p', 'Signe de l\'exposant', 'Le nombre est plus petit que un : l\'exposant est négatif.'), ('-p-1', 'Un rang de trop', RANGS), ('1-p', 'Un rang de moins', RANGS)],
                 [var('N', '11..99!m(10)'), var('p', '2..6')], ['Le nombre devant est $%s$, entre $1$ et $10$.' % ev('N/10', 'd'), 'La virgule se déplace de ${{p}}$ rangs vers la droite : l\'exposant est $-{{p}}$.'], H13)],
       [[{'N': 32, 'p': 4}, {'N': 58, 'p': 2}]], options=OFF, delay=45)

# --- Objectif 14 : notation scientifique → écriture décimale ------------------------------------------------------------
T14 = 'Donner l\'écriture décimale d\'un nombre en notation scientifique : cas %d'
ENTIER = '{{if:p==2|{{N}}0|{{if:p==3|{{T}}\\,{{U}}00|{{if:p==4|{{N}}\\,000|{{if:p==5|{{N}}0\\,000|{{T}}\\,{{U}}00\\,000}}}}}}}}'
modele('O14a-exposant-positif', T14 % 1, 'Exposant positif.', P6,
       [calcul(sci(ev('N/10', 'd'), 'p'), ev('N*10^(p-1)'), [(ev('N*10^p'), 'Zéros ajoutés sans compter la virgule', 'L\'exposant dit de combien de rangs la virgule avance, pas combien de zéros on écrit.'), (ev('N*10^(p-2)', 'd'), 'Un rang de moins', RANGS), (ev('N*10^(-p-1)', 'd'), 'Virgule déplacée dans le mauvais sens', 'L\'exposant est positif : le nombre est plus grand que dix.')],
               [var('N', '11..99!m(10)'), var('p', '2..6'), var('T', 'eval:floor(N/10)'), var('U', 'eval:N-10*T')], ['L\'exposant est ${{p}}$ : la virgule se déplace de ${{p}}$ rangs vers la droite.', 'Le premier rang prend le chiffre après la virgule, les autres prennent un zéro.', '$%s=%s$.' % (sci(ev('N/10', 'd'), 'p'), ENTIER)], 'De quel côté et de combien de rangs la virgule se déplace-t-elle quand on multiplie par $10^{ {{p}} }$ ?')],
       [[{'N': 32, 'p': 4}, {'N': 75, 'p': 2}]], consigne=DECIMALE, options=OFF, delay=40)
modele('O14b-exposant-negatif', T14 % 2, 'Exposant négatif.', P6,
       [calcul(sci(ev('N/10', 'd'), '-p'), ev('N*10^(-p-1)', 'd'), [(ev('N*10^(-p-2)', 'd'), 'Un zéro de trop', RANGS), (ev('N*10^(-p)', 'd'), 'Un zéro de moins', RANGS), (ev('N*10^(p-1)'), 'Virgule déplacée dans le mauvais sens', 'L\'exposant est négatif : le nombre est plus petit que un.')],
               [var('N', '11..99!m(10)'), var('p', '2..6')], ['L\'exposant est $-{{p}}$ : la virgule se déplace de ${{p}}$ rangs vers la gauche.', '$%s=%s$.' % (sci(ev('N/10', 'd'), '-p'), ev('N*10^(-p-1)', 'd'))], 'De quel côté et de combien de rangs la virgule se déplace-t-elle quand on multiplie par $10^{ -{{p}} }$ ?')],
       [[{'N': 32, 'p': 4}, {'N': 75, 'p': 2}]], consigne=DECIMALE, options=OFF, delay=40)

# --- Objectif 15 : nombre déjà écrit avec une puissance de 10 -------------------------------------------------------------
T15 = 'Mettre en notation scientifique un nombre écrit avec une puissance de 10 : cas %d'
H15 = 'Écris d\'abord le nombre devant en notation scientifique, puis ajoute les exposants de $10$.'
GARDE = 'Tu as changé le nombre devant : l\'exposant change aussi.'
modele('O15a-trop-grand', T15 % 1, 'Nombre devant plus grand que 10.', P6,
       [notation(sci(d, 'p'), m, 'p+%d' % r, [('p', 'Exposant gardé', GARDE), ('p-%d' % r, 'Exposant corrigé dans le mauvais sens', 'Le nombre devant diminue : l\'exposant augmente.')], [var('N', nn), var('p', '-7|-6|-5|-4|3|4|5|6')],
                 ['$%s=%s$.' % (d, sci(m, str(r))), 'On ajoute les exposants : $%d%s=%s$.' % (r, '{{p;+}}', ev('p+%d' % r))], H15, avant=S)
        for d, m, r, nn in [('{{N}}', ev('N/10', 'd'), 1, '11..99!m(10)'), ('{{N}}', ev('N/100', 'd'), 2, '101..999!m(10)')]],
       [{'N': 45, 'p': 3}, {'N': 372, 'p': -5}], options=OFF, delay=50)
modele('O15b-trop-petit', T15 % 2, 'Nombre devant plus petit que 1.', P6,
       [notation(sci(ev(d, 'd'), 'p'), m, 'p-%d' % r, [('p', 'Exposant gardé', GARDE), ('p+%d' % r, 'Exposant corrigé dans le mauvais sens', 'Le nombre devant augmente : l\'exposant diminue.')], [var('N', nn), var('p', '-6|-5|-4|-3|-2|4|5|6')],
                 ['$%s=%s$.' % (ev(d, 'd'), sci(m, str(-r))), 'On ajoute les exposants : $-%d%s=%s$.' % (r, '{{p;+}}', ev('p-%d' % r))], H15, avant=S)
        for d, m, r, nn in [('N/10', '{{N}}', 1, '2..9'), ('N/1000', ev('N/10', 'd'), 2, '11..99!m(10)')]],
       [{'N': 6, 'p': -2}, {'N': 36, 'p': 5}], options=OFF, delay=50)

# --- Objectif 16 : comparer ---------------------------------------------------------------------------------------------------
H16 = 'Compare d\'abord les exposants de $10$. Les nombres devant ne servent que si les exposants sont égaux.'
DEVANT = 'Le nombre devant ne suffit pas : c\'est l\'exposant de dix qui compte d\'abord.'
V16 = [var('a', '11..49!m(10)'), var('b', '51..99!m(10)'), var('n', '3..9')]


def comparer(x, y, juste):
    """Le nombre d'exposant x a le plus petit nombre devant, et le plus grand exposant."""
    g, p = sci(ev('a/10', 'd'), x), sci(ev('b/10', 'd'), y)
    gauche, droite = (g, p) if juste == 0 else (p, g)
    return qcm('Compare $%s$ et $%s$.' % (gauche, droite), ['$%s$ est le plus grand' % gauche, '$%s$ est le plus grand' % droite, 'Ils sont égaux'], juste,
               {1 - juste: ('Nombres devant comparés', DEVANT), 2: ('Égaux', 'Les exposants sont différents, et les nombres devant sont entre un et dix : les deux nombres sont différents.')},
               V16, ['On compare les exposants : $%s>%s$.' % (ev(x), ev(y)), 'Le plus grand nombre est $%s$.' % g], H16)


modele('O16a-deux-nombres', 'Comparer deux nombres en notation scientifique', 'Le nombre devant trompe.', P6,
       [comparer('-n', '-n-1', 0), comparer('n+1', 'n', 1), comparer('-n', '-n-1', 1), comparer('n+1', 'n', 0)],
       [{'a': 32, 'b': 98, 'n': 5}, {'a': 32, 'b': 98, 'n': 4}, {'a': 15, 'b': 87, 'n': 3}, {'a': 15, 'b': 87, 'n': 6}], delay=30)


def rang(lignes, etapes):
    return geste('Range ces nombres du plus petit au plus grand.', 'ranger', ['$%s$' % x for x in lignes], [var('a', '11..49!m(10)'), var('b', '51..89!m(10)'), var('d', '1..9'), var('n', '3..7')], etapes, H16, None, 'signe: <\n')


A16, B16, C16 = ev('a/10', 'd'), ev('b/10', 'd'), ev('(b+d)/10', 'd')
modele('O16b-ranger', 'Ranger quatre nombres en notation scientifique', 'Exposants négatifs, positifs, et deux exposants égaux.', P6,
       [rang([sci(B16, '-n-1'), sci(A16, '-n'), sci(B16, '-n'), sci(A16, 'n-1')], ['On range d\'abord les exposants : $%s<-{{n}}<%s$.' % (ev('-n-1'), ev('n-1')), 'Deux nombres ont l\'exposant $-{{n}}$ : on compare les nombres devant, $%s<%s$.' % (A16, B16)]),
        rang([sci(B16, '-n'), sci(B16, 'n-1'), sci(A16, 'n'), sci(B16, 'n')], ['On range d\'abord les exposants : $-{{n}}<%s<{{n}}$.' % ev('n-1'), 'Deux nombres ont l\'exposant ${{n}}$ : on compare les nombres devant, $%s<%s$.' % (A16, B16)])],
       [{'a': 32, 'b': 75, 'd': 3, 'n': 4}] * 2, delay=60)
positions(sys.argv[1], 'O16b-ranger', [{'a': 32, 'b': 75, 'd': 3, 'n': 4}] * 2, [('exposants mal rangés', echange(0, 1)), ('nombres devant mal comparés', echange(1, 2))])

# --- Objectif 17 : produit ou quotient --------------------------------------------------------------------------------------------
T17 = 'Calculer un produit ou un quotient en notation scientifique : cas %d'
modele('O17a-produit', T17 % 1, 'Produit, nombre devant à corriger.', P7,
       [notation('(%s\\times10^{ {{m}} })\\times({{b}}\\times10^{ {{n}} })' % '{{a;d}}', ev('a*b/10', 'd'), 'm+n+1', [('m+n', 'Exposant pas corrigé', 'Le nombre devant a été divisé par dix : l\'exposant augmente de un.'), ('m+n-1', 'Exposant corrigé dans le mauvais sens', 'Le nombre devant a été divisé par dix : l\'exposant augmente de un.'), ('m*n+1', 'Exposants multipliés', 'Pour un produit de puissances de dix, on ajoute les exposants.')],
                 [var('a', aa), var('b', '3..9'), var('m', '2..9'), var('n', nn)], ['${{a;d}}\\times{{b}}=%s$ et $10^{ {{m}} }\\times10^{ {{n}} }=10^{ %s }$.' % (ev('a*b', 'd'), ev('m+n')), '$%s=%s\\times10^1$, donc l\'exposant augmente de $1$.' % (ev('a*b', 'd'), ev('a*b/10', 'd'))],
                 'Multiplie les nombres devant, puis les puissances de $10$. Le nombre devant est-il plus petit que $10$ ?', ['a*b > 10', 'mod(a*b,10) != 0'], SR)
        for aa, nn in [('2..9', '-9..-2'), ('1.5|2.5|3.5|4.5', '2..6')]],
       [{'a': 4, 'b': 6, 'm': 5, 'n': -2}, {'a': '2.5', 'b': 7, 'm': 3, 'n': 4}], options=OFF, delay=75)
modele('O17b-quotient', T17 % 2, 'Quotient, nombre devant à corriger.', P7,
       [notation(frac('{{a;d}}\\times10^{ {{m}} }', '{{b}}\\times10^{ {{n}} }', True), '{{c}}', 'm-n-1', [('m-n', 'Exposant pas corrigé', 'Le nombre devant a été multiplié par dix : l\'exposant diminue de un.'), ('m-n+1', 'Exposant corrigé dans le mauvais sens', 'Le nombre devant a été multiplié par dix : l\'exposant diminue de un.'), ('m+n-1', 'Exposants ajoutés', 'Pour un quotient de puissances de dix, on soustrait les exposants.')],
                 [var('b', '2..9'), var('c', '2..9'), var('a', 'eval:b*c/10'), var('m', '2..9'), var('n', nn)], ['$\\dfrac{ {{a;d}} }{ {{b}} }=%s$ et $\\dfrac{ 10^{ {{m}} } }{ 10^{ {{n}} } }=10^{ %s }$.' % (ev('c/10', 'd'), ev('m-n')), '$%s={{c}}\\times10^{ -1 }$, donc l\'exposant diminue de $1$.' % ev('c/10', 'd')],
                 'Divise les nombres devant, puis les puissances de $10$. Le nombre devant est-il au moins égal à $1$ ?', ['b*c >= 10'], SR)
        for nn in ('2..9', '-6..-2')],
       [{'b': 6, 'c': 5, 'm': 2, 'n': 5}, {'b': 4, 'c': 3, 'm': 3, 'n': -4}], options=OFF, delay=75)
