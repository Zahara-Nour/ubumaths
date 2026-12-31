"""Écrit les 9 modèles neufs du groupe « Problèmes » (objectifs 18 à 21).

Usage : python3 docs/wip/questions/objectifs-3e-puissances/g4.py scripts/questions/3e-objectifs-puissances-problemes
"""
import sys

from commun import OFF, SCIENTIFIQUE, case, distinctes, err, ev, groupe, qcm, var, variation

modele = groupe(sys.argv[1], SCIENTIFIQUE)
P = '3-007'
FORME = {'pattern': 'm:number & gte(1) & lt(10) * 10^n:integer', 'message': 'C\'est égal, mais ce n\'est pas la notation scientifique : le nombre devant doit être au moins $1$ et plus petit que $10$.'}
NS = ' (en notation scientifique)'


def sci(m, x):
    return m + '\\times10^{ %s }' % (x if x.lstrip('-').isdigit() else ev(x))


def pb(enonce, attendu, erreurs, variables, etapes, hint, conditions=None, forme=None):
    return variation(enonce, variables, [case(attendu, [err(*e) for e in erreurs], forme)], etapes, hint, conditions)


# --- Objectif 18 : préfixes --------------------------------------------------------------------------------------------
PREFIXES = [('kilo', 'k', 3, 'W'), ('méga', 'M', 6, 'W'), ('giga', 'G', 9, 'W'), ('milli', 'm', -3, 'm'), ('micro', 'μ', -6, 'm'), ('nano', 'n', -9, 'm')]
T18 = 'Convertir une grandeur avec un préfixe : cas %d'
H18 = 'Kilo : $10^3$, méga : $10^6$, giga : $10^9$ ; milli : $10^{-3}$, micro : $10^{-6}$, nano : $10^{-9}$.'
D10 = ev('N/10', 'd')


def vers_unite(nom, s, x, u):
    r = lambda n: sci(D10, str(n))  # noqa: E731
    return pb('Donne le résultat en notation scientifique.\n\n$${{N}}~\\unit{%s%s}=?~\\unit{%s}$$' % (s, u, u), r(x + 1),
              [(r(x), 'Exposant pas corrigé', 'Tu as divisé le nombre devant par dix : l\'exposant augmente de un.'), (r(x - 1), 'Exposant corrigé dans le mauvais sens', 'Le nombre devant diminue : l\'exposant augmente.'), (r(1 - x), 'Signe de l\'exposant', 'Le préfixe %s %s l\'unité : regarde le signe de l\'exposant.' % (nom, 'agrandit' if x > 0 else 'rapetisse'))],
              [var('N', '11..99!m(10)')], ['Le préfixe %s correspond à $10^{ %d }$ : ${{N}}~\\unit{%s%s}={{N}}\\times10^{ %d }~\\unit{%s}$.' % (nom, x, s, u, x, u), '${{N}}=%s\\times10^1$, donc le résultat est $%s~\\unit{%s}$.' % (D10, r(x + 1), u)], H18, forme=FORME)


def vers_prefixe(nom, s, x, u):
    juste = ev('N*10^(r-1)')
    return pb('$$%s~\\unit{%s}=?~\\unit{%s%s}$$' % (sci(D10, '%d+r' % x), u, s, u), juste,
              [(D10, 'Nombre devant recopié', 'L\'exposant n\'est pas celui du préfixe : le nombre change aussi.'), (ev('N*10^r'), 'Un rang de trop', 'Compare l\'exposant à celui du préfixe : combien de rangs les séparent ?'), (ev('N*10^(-r-1)', 'd'), 'Décalage dans le mauvais sens', 'L\'exposant est plus grand que celui du préfixe : le nombre augmente.')],
              [var('N', '11..99!m(10)'), var('r', '1..2')], ['Le préfixe %s correspond à $10^{ %d }$.' % (nom, x), '$10^{ %s }=10^{ {{r}} }\\times10^{ %d }$ et $%s\\times10^{ {{r}} }=%s$, donc le résultat est $%s~\\unit{%s%s}$.' % (ev('%d+r' % x), x, D10, juste, juste, s, u)], H18)


modele('O18a-vers-l-unite', T18 % 1, 'Du préfixe à l\'unité de base.', P, [vers_unite(*p) for p in PREFIXES], [{'N': 45}] * 6, consigne='Convertis.', options=OFF, delay=45)
modele('O18b-vers-le-prefixe', T18 % 2, 'De l\'unité de base au préfixe.', P, [vers_prefixe(*p) for p in PREFIXES], [{'N': 32, 'r': 1}] * 5 + [{'N': 32, 'r': 2}], consigne='Convertis.', options=OFF, delay=45)

# --- Objectif 19 : choisir l'opération -------------------------------------------------------------------------------------
T19 = 'Choisir l\'opération d\'un problème avec des puissances de 10 : cas %d'
OPS = ['$A\\times B$', '$A\\div B$', '$B\\div A$', '$A+B$']
NOMS = ['Produit', 'Quotient de A par B', 'Quotient de B par A', 'Somme']
H19 = 'Imagine le même problème avec des nombres simples, comme $2$ et $10$ : quelle opération ferais-tu ?'
V19 = [var('a', '2..9'), var('b', '2..9'), var('p', '5..7'), var('q', '0..2')]


def operation(texte, juste, erreurs, etape, variables=V19):
    return qcm(texte, OPS, juste, {i: (NOMS[i], m) for i, m in erreurs.items()}, variables, [etape], H19)


PLUS = 'Ajouter ces deux grandeurs n\'a pas de sens : elles n\'ont pas la même unité.'
PARTAGE = 'Diviser donnerait une part, pas un total : ici la même quantité est répétée.'
modele('O19a-situation-1', T19 % 1, 'Une même quantité répétée.', P,
       [operation('Un sac contient $A={{a}}\\times10^{ {{p}} }$ grains de sable. Un grain a une masse de $B={{b}}\\times10^{ %s }~\\unit{kg}$.\n\nLa masse du sable, en kilogrammes, est :' % ev('-8+q'), 0, {1: PARTAGE, 2: PARTAGE, 3: PLUS}, 'La masse d\'un grain est répétée $A$ fois : la masse du sable est $A\\times B$.'),
        operation('Un signal parcourt $A=3\\times10^5~\\unit{km}$ par seconde. Il voyage pendant $B={{b}}\\times10^{ %s }~\\unit{s}$.\n\nLa distance parcourue, en kilomètres, est :' % ev('p-3'), 0, {1: 'Diviser donnerait une distance plus petite que celle d\'une seconde.', 2: 'Diviser une durée par une vitesse ne donne pas une distance.', 3: PLUS}, 'La même distance est parcourue à chaque seconde, $B$ fois : la distance est $A\\times B$.'),
        operation('Une feuille a une épaisseur de $A={{a}}\\times10^{-5}~\\unit{m}$. On empile $B={{b}}\\times10^{ %s }$ feuilles.\n\nLa hauteur de la pile, en mètres, est :' % ev('p-3'), 0, {1: PARTAGE, 2: PARTAGE, 3: PLUS}, 'L\'épaisseur d\'une feuille est répétée $B$ fois : la hauteur est $A\\times B$.')],
       [{'a': 5, 'b': 3, 'p': 6, 'q': 1}] * 3, delay=45)
SENS = 'La division est dans le mauvais sens : vérifie avec des nombres simples.'
MULTI = 'Multiplier donnerait un nombre encore plus grand : ici on cherche combien de fois l\'un contient l\'autre.'
modele('O19b-situation-2', T19 % 2, 'Une part, une durée ou un nombre de fois.', P,
       [operation('Une planète est à $A={{a}}\\times10^{ %s }~\\unit{km}$ de son étoile. La lumière parcourt $B=3\\times10^5~\\unit{km}$ par seconde.\n\nLe temps que met la lumière de l\'étoile pour l\'atteindre, en secondes, est :' % ev('p+2'), 1, {0: MULTI, 2: SENS, 3: PLUS}, 'On cherche combien de fois la distance d\'une seconde tient dans $A$ : c\'est $A\\div B$.'),
        operation('Une bactérie a une longueur de $A={{a}}\\times10^{-6}~\\unit{m}$. On en aligne sur une longueur de $B={{b}}\\times10^{-2}~\\unit{m}$.\n\nLe nombre de bactéries alignées est :', 2, {0: 'Multiplier deux longueurs ne donne pas un nombre de bactéries.', 1: SENS, 3: 'Ajouter donnerait une longueur, pas un nombre de bactéries.'}, 'On cherche combien de fois la longueur d\'une bactérie tient dans $B$ : c\'est $B\\div A$.'),
        operation('Un atome a une masse de $A={{a}}\\times10^{-26}~\\unit{kg}$. Un grain de métal a une masse de $B={{b}}\\times10^{ %s }~\\unit{kg}$.\n\nLe nombre d\'atomes dans ce grain est :' % ev('-8+q'), 2, {0: 'Multiplier deux masses ne donne pas un nombre d\'atomes.', 1: SENS, 3: 'Ajouter donnerait une masse, pas un nombre d\'atomes.'}, 'On cherche combien de fois la masse d\'un atome tient dans $B$ : c\'est $B\\div A$.'),
        operation('Une bouteille contient $A=%s\\times10^{-1}~\\unit{kg}$ d\'eau, soit $B={{b}}\\times10^{25}$ molécules.\n\nLa masse d\'une molécule, en kilogrammes, est :' % ev('3*b'), 1, {0: 'Multiplier donnerait une masse plus grande que celle de la bouteille.', 2: SENS, 3: PLUS}, 'On partage la masse de l\'eau entre les $B$ molécules : c\'est $A\\div B$.', [var('b', '2..3')])],
       [{'a': 6, 'b': 3, 'p': 6, 'q': 1}] * 3 + [{'b': 2}], delay=45)

# --- Objectif 20 : combien de fois plus grand ----------------------------------------------------------------------------------
T20 = 'Calculer combien de fois une grandeur est plus grande : cas %d'
H20 = 'Divise la plus grande grandeur par la plus petite, écrites dans la même unité.'


def fois(texte, k, j, variables, etapes, conditions=None):
    juste = ev('%s*10^%s' % (k, j))
    return pb(texte, juste, [(ev(k), 'Puissances de 10 oubliées', 'Divise aussi les puissances de dix.'), (ev('%s*10^(-%s)' % (k, j), 'd'), 'Exposants soustraits dans le mauvais sens', 'La plus grande grandeur est au numérateur : le résultat est plus grand que un.'), (ev('%s*10^(%s+1)' % (k, j)), 'Un rang de trop', 'Recompte la différence entre les deux exposants.')], variables, etapes, H20, conditions)


modele('O20a-meme-unite', T20 % 1, 'Deux grandeurs dans la même unité.', P,
       [fois('Un cheveu a une épaisseur de $%s\\times10^{-5}~\\unit{m}$ et un virus de $2\\times10^{-7}~\\unit{m}$.\n\nLe cheveu est $?$ fois plus épais que le virus (nombre entier).' % ev('2*k'), 'k', '2', [var('k', '2..4')], ['$\\dfrac{ %s }{ 2 }={{k}}$ et $\\dfrac{ 10^{-5} }{ 10^{-7} }=10^{ -5-(-7) }=10^2$.' % ev('2*k'), 'Le cheveu est donc $%s$ fois plus épais.' % ev('k*100')]),
        fois('L\'étoile $A$ est à ${{a}}\\times10^{ {{f}} }~\\unit{km}$ de la Terre et l\'étoile $B$ à $%s\\times10^{ %s }~\\unit{km}$.\n\nL\'étoile $B$ est $?$ fois plus loin que l\'étoile $A$ (nombre entier).' % (ev('a*k'), ev('f+j')), 'k', 'j', [var('a', '2..4'), var('k', '2..4'), var('f', '13..14'), var('j', '1..2')], ['$\\dfrac{ %s }{ {{a}} }={{k}}$ et $\\dfrac{ 10^{ %s } }{ 10^{ {{f}} } }=10^{ {{j}} }$.' % (ev('a*k'), ev('f+j')), 'L\'étoile $B$ est donc $%s$ fois plus loin.' % ev('k*10^j')], ['a*k < 10'])],
       [{'k': 3}, {'a': 2, 'k': 3, 'f': 14, 'j': 2}], options=OFF, delay=60)

H20B = 'Écris d\'abord les deux grandeurs dans la même unité, avec des puissances de $10$, puis divise.'


def unites(texte, juste, erreurs, variables, etapes, conditions=None):
    return pb(texte, ev(juste), [(ev(x, 'd'), 'Unités pas converties' if i == 0 else 'Mauvais préfixe', m) for i, (x, m) in enumerate(erreurs)], variables, etapes, H20B, conditions)


modele('O20b-unites-differentes', T20 % 2, 'Deux grandeurs dans des unités différentes.', P,
       [unites('Un cheveu a une épaisseur de $%s~\\unit{mm}$ et un virus de ${{v}}~\\unit{nm}$.\n\nLe cheveu est $?$ fois plus épais que le virus (nombre entier).' % ev('h/100', 'd'), 'h*10000/v', [('h/(100*v)', 'Les deux longueurs ne sont pas dans la même unité : convertis d\'abord.'), ('h*10/v', 'Un nanomètre est un milliardième de mètre, pas un millionième.')], [var('h', '4..9'), var('v', '100|200')],
               ['En mètres : $%s~\\unit{mm}={{h}}\\times10^{-5}~\\unit{m}$ et ${{v}}~\\unit{nm}={{v}}\\times10^{-9}~\\unit{m}$.' % ev('h/100', 'd'), '$\\dfrac{ {{h}}\\times10^{-5} }{ {{v}}\\times10^{-9} }=\\dfrac{ {{h}} }{ {{v}} }\\times10^4=%s$.' % ev('h*10000/v')]),
        unites('Une cellule a un diamètre de ${{c}}~\\unit{μm}$ et une molécule de ${{v}}~\\unit{nm}$.\n\nLe diamètre de la cellule est $?$ fois plus grand que celui de la molécule (nombre entier).', 'c*1000/v', [('c/v', 'Les deux longueurs ne sont pas dans la même unité : convertis d\'abord.'), ('c*10^6/v', 'Du micromètre au nanomètre, il n\'y a que trois rangs.')], [var('c', '10|20|30|40|50'), var('v', '2|5')],
               ['En mètres : ${{c}}~\\unit{μm}={{c}}\\times10^{-6}~\\unit{m}$ et ${{v}}~\\unit{nm}={{v}}\\times10^{-9}~\\unit{m}$.', '$\\dfrac{ {{c}}\\times10^{-6} }{ {{v}}\\times10^{-9} }=\\dfrac{ {{c}} }{ {{v}} }\\times10^3=%s\\,000$.' % ev('c/v')]),
        unites('Une vidéo occupe ${{g}}~\\text{Go}$ et un texte ${{t}}~\\text{ko}$. On rappelle que $1~\\text{Go}=10^9$ octets et $1~\\text{ko}=10^3$ octets.\n\nLa vidéo occupe $?$ fois plus de place que le texte (nombre entier).', 'g*10^6/t', [('g/t', 'Les deux tailles ne sont pas dans la même unité : convertis d\'abord.'), ('g*10^3/t', 'Un giga-octet vaut un million de kilo-octets, pas mille.')], [var('g', '2..8'), var('t', '20|40|50')],
               ['En octets : ${{g}}~\\text{Go}={{g}}\\times10^9$ et ${{t}}~\\text{ko}={{t}}\\times10^3$.', '$\\dfrac{ {{g}}\\times10^9 }{ {{t}}\\times10^3 }=\\dfrac{ {{g}} }{ {{t}} }\\times10^6=%s\\,000$.' % ev('g*1000/t')])],
       [{'h': 6, 'v': 200}, {'c': 30, 'v': 5}, {'g': 4, 't': 50}], options=OFF, delay=90)

# --- Objectif 21 : résoudre un problème --------------------------------------------------------------------------------------------
T21 = 'Résoudre un problème avec de très grands ou de très petits nombres : cas %d'
MONTE = 'Le nombre devant a été divisé par dix : l\'exposant augmente de un.'


def resultat(texte, m, x, faux, variables, etapes, hint, conditions=()):
    return pb(texte, sci(m, x), [(sci(m, y), nom, msg) for y, nom, msg in faux], variables, etapes + ['Le résultat est $%s$.' % sci(m, x)], hint, list(conditions) + distinctes(x, *(y for y, _, _ in faux)), FORME)


H21A = 'La même quantité est répétée : multiplie les nombres devant, puis les puissances de $10$.'
C21 = ['a*b > 10', 'mod(a*b,10) != 0']
AB10 = ev('a*b/10', 'd')


def produit(x):
    return [(x, 'Exposant pas corrigé', MONTE), (x + '-1', 'Exposant corrigé dans le mauvais sens', MONTE)]


modele('O21a-probleme-1', T21 % 1, 'Un total à calculer.', P,
       [resultat('Un millimètre cube de sang contient environ $5\\times10^6$ globules rouges. Un tube contient ${{b}}\\times10^3~\\unit{mm^3}$ de sang.\n\nIl y a environ $?$ globules rouges dans ce tube' + NS + '.', ev('5*b/10', 'd'), '10+0*b', [('9+0*b', 'Exposant pas corrigé', MONTE), ('19+0*b', 'Exposants multipliés', 'Pour un produit de puissances de dix, on ajoute les exposants.')], [var('b', '3|5|7|9')],
                 ['On multiplie : $5\\times{{b}}=%s$ et $10^6\\times10^3=10^9$.' % ev('5*b'), '$%s=%s\\times10^1$, donc l\'exposant augmente de $1$.' % (ev('5*b'), ev('5*b/10', 'd'))], H21A),
        resultat('Un grain de sable a une masse de ${{a}}\\times10^{ -{{m}} }~\\unit{kg}$. Une dune contient ${{b}}\\times10^{ {{n}} }$ grains.\n\nLa masse de la dune est $?~\\unit{kg}$' + NS + '.', AB10, 'n-m+1', produit('n-m') + [('n+m+1', 'Signe moins oublié', 'Un des exposants est négatif : garde son signe.')], [var('a', '2..9'), var('b', '2..9'), var('m', '6..7'), var('n', '11..13')],
                 ['On multiplie : ${{a}}\\times{{b}}=%s$ et $10^{ -{{m}} }\\times10^{ {{n}} }=10^{ %s }$.' % (ev('a*b'), ev('n-m')), '$%s=%s\\times10^1$, donc l\'exposant augmente de $1$.' % (ev('a*b'), AB10)], H21A, C21)],
       [{'b': 3}, {'a': 4, 'b': 8, 'm': 7, 'n': 12}], options=OFF, delay=90)

BAISSE = 'Le nombre devant a été multiplié par dix : l\'exposant diminue de un.'
H21B = 'Combien de fois l\'une des grandeurs tient-elle dans l\'autre ? Divise les nombres devant, puis les puissances de $10$.'
modele('O21b-probleme-2', T21 % 2, 'Une durée ou un nombre d\'objets à calculer.', P,
       [resultat('Une planète est à $%s\\times10^{ {{n}} }~\\unit{km}$ de son étoile. La lumière parcourt $3\\times10^5~\\unit{km}$ par seconde.\n\nLa lumière de l\'étoile met $?~\\unit{s}$ pour atteindre la planète' % ev('3*c/10', 'd') + NS + '.', '{{c}}', 'n-6', [('n-5', 'Exposant pas corrigé', BAISSE), ('n+4', 'Exposants ajoutés', 'Pour un quotient de puissances de dix, on soustrait les exposants.')], [var('c', '4..9'), var('n', '8..9')],
                 ['On divise : $\\dfrac{ %s }{ 3 }=%s$ et $\\dfrac{ 10^{ {{n}} } }{ 10^5 }=10^{ %s }$.' % (ev('3*c/10', 'd'), ev('c/10', 'd'), ev('n-5')), '$%s={{c}}\\times10^{ -1 }$, donc l\'exposant diminue de $1$.' % ev('c/10', 'd')], H21B),
        resultat('Une poudre a une masse de $%s\\times10^{ -{{n}} }~\\unit{kg}$. Chaque grain a une masse de ${{a}}\\times10^{ -{{m}} }~\\unit{kg}$.\n\nCette poudre contient $?$ grains' % ev('a*c') + NS + '.', '{{c}}', 'm-n', [('n-m', 'Soustraction dans le mauvais sens', 'C\'est l\'exposant du dénominateur que l\'on soustrait : la poudre contient beaucoup de grains.'), ('-m-n', 'Exposants ajoutés', 'Pour un quotient de puissances de dix, on soustrait les exposants.')], [var('a', '2..4'), var('c', '2..4'), var('m', '8..10'), var('n', '2..3')],
                 ['On divise la masse de la poudre par celle d\'un grain : $\\dfrac{ %s }{ {{a}} }={{c}}$.' % ev('a*c'), '$\\dfrac{ 10^{ -{{n}} } }{ 10^{ -{{m}} } }=10^{ -{{n}}+{{m}} }=10^{ %s }$.' % ev('m-n')], H21B, ['a*c < 10'])],
       [{'c': 5, 'n': 8}, {'a': 2, 'c': 3, 'm': 9, 'n': 2}], options=OFF, delay=90)

H21C = 'Regarde les unités avant de calculer : écris tout dans la même unité.'
modele('O21c-probleme-3', T21 % 3, 'Des grandeurs à mettre dans la même unité.', P,
       [resultat('Une bactérie a une longueur de ${{a}}~\\unit{μm}$. On en aligne ${{b}}\\times10^{ {{n}} }$, bout à bout.\n\nLa ligne a une longueur de $?~\\unit{m}$' + NS + '.', AB10, 'n-5', [('n+1', 'Unité pas convertie', 'La longueur de la bactérie est en micromètres : convertis-la en mètres.'), ('n-6', 'Exposant pas corrigé', MONTE), ('n-2', 'Mauvais préfixe', 'Un micromètre est un millionième de mètre, pas un millième.')], [var('a', '2..9'), var('b', '2..9'), var('n', '7..9')],
                 ['En mètres : ${{a}}~\\unit{μm}={{a}}\\times10^{-6}~\\unit{m}$.', '${{a}}\\times{{b}}=%s$ et $10^{-6}\\times10^{ {{n}} }=10^{ %s }$.' % (ev('a*b'), ev('n-6')), '$%s=%s\\times10^1$, donc l\'exposant augmente de $1$.' % (ev('a*b'), AB10)], H21C, C21),
        resultat('Une sonde spatiale est à $%s\\times10^{ {{n}} }~\\unit{km}$ de la Terre. Un signal parcourt $3\\times10^8~\\unit{m}$ par seconde.\n\nLe signal met $?~\\unit{s}$ pour aller de la Terre à la sonde' % ev('3*c/10', 'd') + NS + '.', '{{c}}', 'n-6', [('n-9', 'Unité pas convertie', 'La distance est en kilomètres et la vitesse en mètres par seconde : convertis d\'abord.'), ('n-5', 'Exposant pas corrigé', BAISSE), ('n-12', 'Conversion à l\'envers', 'Un kilomètre vaut mille mètres : l\'exposant augmente de trois.')], [var('c', '4..9'), var('n', '8..9')],
                 ['En mètres : la distance est $%s\\times10^{ %s }~\\unit{m}$.' % (ev('3*c/10', 'd'), ev('n+3')), '$\\dfrac{ %s }{ 3 }=%s$ et $\\dfrac{ 10^{ %s } }{ 10^8 }=10^{ %s }$.' % (ev('3*c/10', 'd'), ev('c/10', 'd'), ev('n+3'), ev('n-5')), '$%s={{c}}\\times10^{ -1 }$, donc l\'exposant diminue de $1$.' % ev('c/10', 'd')], H21C)],
       [{'a': 3, 'b': 8, 'n': 8}, {'c': 5, 'n': 9}], options=OFF, delay=120)
