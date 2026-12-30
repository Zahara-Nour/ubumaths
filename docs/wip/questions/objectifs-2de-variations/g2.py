"""Écrit les 8 modèles neufs du groupe « Maximum et minimum » (objectifs 7 à 10).

Usage : python3 docs/wip/questions/objectifs-2de-variations/g2.py scripts/questions/2de-objectifs-variations-extremums
"""
import sys

from socle import *  # noqa: F403

modele = groupe2(sys.argv[1], EXT)

# --- Objectifs 7 et 8 : maximum et minimum sur un intervalle ---------------------------------------------------------
X7 = [var('a', '-6..-3'), var('g', '3..4'), var('b', 'eval:a+g'), var('h', '3..4'), var('c', 'eval:b+h'), var('l', '2..3'), var('d', 'eval:c+l')]
J7 = {'a': -5, 'g': 3, 'h': 3, 'l': 3}
VAL = 'Tu as donné l\'abscisse, c\'est-à-dire la valeur de $x$ : le %s est une image, une valeur de $f(x)$.'
ABS = 'Tu as donné le %s : on demande ici la valeur de $x$ où il est atteint.'


def extremes(courbe_, s, bornes, vals, imax, imin, fmax, fmin, pourquoi):
    """`imax`, `imin` : rangs du maximum et du minimum ; `fmax`, `fmin` : rangs pris par erreur."""
    m1, m2 = bornes
    I = joli(m1, m2)
    noms = 'Hors de l\'intervalle' if pourquoi == 'hors' else 'Autre bout de flèche'

    def valeur(mot, i, f):
        msg = f'Cette valeur est atteinte en dehors de ${I}$.' if pourquoi == 'hors' else f'Compare toutes les images du tableau : une autre est plus {"grande" if mot == "maximum" else "petite"}.'
        return case(v(PQRT[i]), [err(v(PQRT[f]), noms, msg), err(v(ABCD[i]), 'Abscisse au lieu de l\'image', VAL % mot)])

    def abscisse(mot, i, f):
        msg = f'Cette valeur n\'est pas dans l\'intervalle ${I}$.' if pourquoi == 'hors' else f'Le {mot} n\'est pas atteint là : compare toutes les images du tableau.'
        return case(v(ABCD[i]), [err(v(ABCD[f]), noms, msg), err(v(PQRT[i]), 'Image au lieu de l\'abscisse', ABS % mot)])

    debut = LA + ', définie sur $' + joli('a', 'd') + '$.\n\n' + trace(ABCD, PQRT) if courbe_ else 'Voici le tableau de variations d\'une fonction $f$.\n\n' + tableau(ABCD, PQRT, s)
    P = f'({v(ABCD[imax])}\\,;{v(PQRT[imax])})', f'({v(ABCD[imin])}\\,;{v(PQRT[imin])})'
    lus = [i for i in range(4) if (bornes[0] == 'a' or i > 0) and (bornes[1] == 'd' or i < 3)]
    etape = (f'On ne regarde que la partie de la courbe entre $x={v(m1)}$ et $x={v(m2)}$. Son point le plus haut est ${P[0]}$ ; son point le plus bas est ${P[1]}$.' if courbe_ else
             f'Sur ${I}$, on lit au bout des flèches : ' + ', '.join(f'$f({v(ABCD[i])})={v(PQRT[i])}$' for i in lus) + '. On garde la plus grande et la plus petite de ces images.')
    return variation(debut + f'\n\nSur ${I}$, le maximum de $f$ est $?$, atteint en $x=?$, et le minimum de $f$ est $?$, atteint en $x=?$.', X7 + vals,
                     [valeur('maximum', imax, fmax), abscisse('maximum', imax, fmax), valeur('minimum', imin, fmin), abscisse('minimum', imin, fmin)],
                     [etape, f'Le maximum est ${v(PQRT[imax])}$, atteint en $x={v(ABCD[imax])}$ ; le minimum est ${v(PQRT[imin])}$, atteint en $x={v(ABCD[imin])}$.'],
                     ('Ne regarde que la partie de la courbe au-dessus ou au-dessous de cet intervalle. Le maximum et le minimum se lisent sur l\'axe des ordonnées.' if courbe_ else
                      'Regarde les images au bout des flèches, seulement sur cet intervalle, bornes comprises. Laquelle est la plus grande ? La plus petite ?'),
                     distinctes(PQRT[imax], PQRT[fmax], ABCD[imax]) + distinctes(PQRT[imin], PQRT[fmin], ABCD[imin]) + [f'{ABCD[fmax]} != {PQRT[imax]}', f'{ABCD[fmin]} != {PQRT[imin]}'])


UWZ = [var('u', '1..2'), var('w', '3..4'), var('z', '1..2')]
PARTIE = [  # s, bornes, images, rangs : maximum, minimum, puis ceux pris hors de l'intervalle
    (1, 'ac', [var('q', '0..2')] + UWZ + [var('p', 'eval:q-u'), var('r', 'eval:q-w'), var('t', 'eval:q+z')], 1, 2, 3, 0),
    (-1, 'ac', [var('q', '-2..0')] + UWZ + [var('p', 'eval:q+w'), var('r', 'eval:q+u'), var('t', 'eval:q-z')], 0, 1, 2, 3),
    (1, 'bd', [var('r', '-2..0')] + UWZ + [var('q', 'eval:r+u'), var('t', 'eval:r+w'), var('p', 'eval:r-z')], 3, 2, 1, 0),
    (-1, 'bd', [var('r', '0..2')] + UWZ + [var('q', 'eval:r-w'), var('t', 'eval:r-u'), var('p', 'eval:r+z')], 2, 1, 0, 3)]
JP = [{**J7, 'q': 2, 'u': 2, 'w': 4, 'z': 1}, {**J7, 'q': -1, 'u': 1, 'w': 4, 'z': 2}, {**J7, 'r': 0, 'u': 1, 'w': 3, 'z': 2}, {**J7, 'r': 2, 'u': 1, 'w': 3, 'z': 2}]


def partie(courbe_):
    return [extremes(courbe_, s, bo, vs, M, m, fM, fm, 'hors') for s, bo, vs, M, m, fM, fm in PARTIE]


modele('O7a-extremums-courbe', 'Lire le maximum et le minimum sur une partie d\'une courbe', 'Un intervalle plus petit que la courbe tracée.', '2-350', partie(True), JP, delay=75, level=2)

TOUT8 = [
    (1, [var('r', '-1..1'), var('z', '1..3'), var('u', '2..4'), var('w', '1..3'), var('p', 'eval:r-z'), var('q', 'eval:r+u'), var('t', 'eval:q+w')], 3, 0, 1, 2),
    (1, [var('q', '3..6'), var('z', '1..2'), var('u', '3..4'), var('w', '1..3'), var('t', 'eval:q-z'), var('p', 'eval:q-u'), var('r', 'eval:p-w')], 1, 2, 3, 0),
    (-1, [var('q', '-6..-3'), var('z', '1..2'), var('u', '2..3'), var('w', '1..3'), var('t', 'eval:q+z'), var('r', 'eval:t+u'), var('p', 'eval:r+w')], 0, 1, 2, 3),
    (-1, [var('t', '-6..-3'), var('z', '1..2'), var('u', '2..3'), var('w', '1..3'), var('q', 'eval:t+z'), var('p', 'eval:q+u'), var('r', 'eval:p+w')], 2, 3, 0, 1)]
modele('O8a-extremums-tableau', 'Trouver le maximum et le minimum avec un tableau de variations : cas 1', 'Sur tout l\'ensemble de définition.', '2-346',
       [extremes(False, s, 'ad', vs, M, m, fM, fm, 'autre') for s, vs, M, m, fM, fm in TOUT8],
       [{**J7, 'r': 0, 'z': 2, 'u': 3, 'w': 2}, {**J7, 'q': 5, 'z': 1, 'u': 3, 'w': 2}, {**J7, 'q': -4, 'z': 1, 'u': 2, 'w': 3}, {**J7, 't': -4, 'z': 1, 'u': 2, 'w': 3}], delay=60)
modele('O8b-extremums-tableau', 'Trouver le maximum et le minimum avec un tableau de variations : cas 2', 'Sur une partie de l\'ensemble de définition.', '2-346', partie(False), JP, delay=60, level=2)

# --- Objectif 9 : encadrer f(x) ------------------------------------------------------------------------------------------
H9 = 'Sur cet intervalle, quelle est la plus petite image ? La plus grande ?'
ABS9 = 'Tu as donné une borne de l\'intervalle : on encadre $f(x)$, pas $x$.'


def encadrer(s, bornes, vals, imin, imax, faux_min, faux_max, etape, conditions=()):
    I = joli(*bornes)
    return variation('Voici le tableau de variations d\'une fonction $f$.\n\n' + tableau(ABCD, PQRT, s) + f'\n\nDonne l\'encadrement le plus précis possible.\n\nPour tout $x$ de ${I}$, $?\\leqslant f(x)\\leqslant ?$.', X7 + vals,
                     [case(v(PQRT[imin]), faux_min + [err(v(bornes[0]), 'Borne de l\'intervalle', ABS9)]), case(v(PQRT[imax]), faux_max + [err(v(bornes[1]), 'Borne de l\'intervalle', ABS9)])],
                     [etape, f'Pour tout $x$ de ${I}$, ${v(PQRT[imin])}\\leqslant f(x)\\leqslant {v(PQRT[imax])}$.'], H9,
                     [f'{bornes[0]} != {PQRT[imin]}', f'{bornes[1]} != {PQRT[imax]}'] + list(conditions))


def garde(s, i):
    monte = (i % 2 == 0) == (s > 0)
    g, d = i, i + 1
    petit, grand = (g, d) if monte else (d, g)
    ordre = 'Le plus petit nombre s\'écrit à gauche : regarde le sens de la flèche.'
    return encadrer(s, (ABCD[g], ABCD[d]), images(s, 4), petit, grand, [err(v(PQRT[grand]), 'Ordre des images', ordre)], [err(v(PQRT[petit]), 'Ordre des images', ordre)],
                    f'Sur ${joli(ABCD[g], ABCD[d])}$, $f$ est {"croissante" if monte else "décroissante"} : la plus petite image est $f({v(ABCD[petit])})={v(PQRT[petit])}$, la plus grande est $f({v(ABCD[grand])})={v(PQRT[grand])}$.',
                    [f'{ABCD[g]} != {PQRT[grand]}', f'{ABCD[d]} != {PQRT[petit]}'])


JG = {**J7, 'q': 2, 'u': 3, 'w': 3, 'z': 2}
modele('O9a-encadrer', 'Encadrer f(x) avec un tableau de variations : cas 1', 'La fonction garde le même sens.', '2-346', [garde(1, 1), garde(-1, 1), garde(1, 0), garde(-1, 2)], [JG] * 4, delay=45)

BOUT = 'Tu as pris les images des deux bornes : $f$ change de sens dans cet intervalle.'


def change(s, bornes, vals, imin, imax, autre):
    """`autre` : rang de la borne dont l'image n'est ni le maximum, ni le minimum."""
    sommet = 1 if bornes == 'ac' else 2
    haut = imax == sommet
    piege = [err(v(PQRT[autre]), 'Images des bornes', BOUT)]
    borne = [err(v(PQRT[autre]), 'Mauvaise borne', f'Compare les images des deux bornes de l\'intervalle : une autre est plus {"petite" if haut else "grande"}.')]
    lus = [f'$f({v(x)})={v(PQRT[ABCD.index(x)])}$' for x in (bornes[0], ABCD[sommet], bornes[1])]
    return encadrer(s, tuple(bornes), vals, imin, imax, borne if haut else piege, piege if haut else borne,
                    f'$f$ change de sens en $x={v(ABCD[sommet])}$. On compare trois images : {lus[0]}, {lus[1]} et {lus[2]}.', [f'{bornes[0]} != {PQRT[autre]}', f'{bornes[1]} != {PQRT[autre]}'])


modele('O9b-encadrer', 'Encadrer f(x) avec un tableau de variations : cas 2', 'La fonction change de sens.', '2-346',
       [change(1, 'ac', PARTIE[0][2], 2, 1, 0), change(-1, 'ac', PARTIE[1][2], 1, 0, 2), change(1, 'bd', PARTIE[2][2], 2, 3, 1), change(-1, 'bd', PARTIE[3][2], 1, 2, 3)], JP, delay=60, level=2)

# --- Objectif 10 : problèmes ------------------------------------------------------------------------------------------------
H10A = 'Le point le plus haut de la courbe donne la largeur. Sers-toi ensuite de la longueur de grillage pour trouver l\'autre dimension.'
AIRE = 'C\'est l\'aire maximale : on demande une longueur, lue sur l\'axe horizontal.'


def enclos(texte, corps, xmax, y, grille, larg, long_, faux_long, total, vs, etape, dit):
    dessin = courbe(f'-1 ; {xmax}', y, corps, 'Courbe de l\'aire en fonction de la largeur, qui monte puis descend.', grille=grille, taille='grande', axes='x = Largeur (m) ; y = Aire (m²)')
    return variation(texte + ' On note $x$ sa largeur, en mètres, et $A(x)$ son aire, en m². Voici la courbe de la fonction $A$.\n\n' + dessin + '\n\nL\'aire est maximale quand la largeur est $?$ m et la longueur est $?$ m.', vs,
                     [case(larg, [err(total, 'Aire donnée', AIRE)]), case(long_, faux_long)], [f'Le point le plus haut de la courbe est $({larg}\\,;{total})$ : la largeur est ${larg}$ m.', etape, dit], H10A)


modele('O10a-probleme-courbe', 'Résoudre un problème de maximum : cas 1', 'Avec une courbe, les deux dimensions demandées.', '2-353', [
    enclos('Avec ${{eval:4*n}}$ m de grillage, on clôture un enclos rectangulaire le long d\'un mur. Le côté contre le mur, une longueur, n\'a pas de grillage.', 'f(x) = x*({{eval:4*n}}-2*x) sur [0 ; {{eval:2*n}}]   bleu',
           '{{eval:2*n+1}}', '-{{n}} ; {{eval:2*n^2+n}}', '1 ; {{n}}', '{{n}}', '{{eval:2*n}}',
           [err('{{n}}', 'Carré', 'Rien ne dit que l\'enclos est un carré : calcule la longueur avec le grillage qui reste.'), err('{{eval:3*n}}', 'Une seule largeur retirée', 'Le grillage couvre deux largeurs et une longueur.')], '{{eval:2*n^2}}',
           [var('n', '3..6')], 'Le grillage couvre deux largeurs et une longueur : la longueur est ${{eval:4*n}}-2\\times {{n}}={{eval:2*n}}$ m.', 'Les dimensions sont ${{n}}$ m et ${{eval:2*n}}$ m.'),
    enclos('Avec ${{eval:12*n}}$ m de grillage, on clôture un enclos rectangulaire et on le sépare en deux par un grillage parallèle aux largeurs. Il y a donc trois largeurs et deux longueurs de grillage.',
           'f(x) = x*({{eval:12*n}}-3*x)/2 sur [0 ; {{eval:4*n}}]   bleu', '{{eval:4*n+1}}', '-{{eval:2*n}} ; {{eval:6*n^2+2*n}}', '1 ; {{eval:2*n}}', '{{eval:2*n}}', '{{eval:3*n}}',
           [err('{{eval:2*n}}', 'Carré', 'Rien ne dit que l\'enclos est un carré : calcule la longueur avec le grillage qui reste.'), err('{{eval:6*n}}', 'Les deux longueurs', 'Le grillage qui reste couvre deux longueurs : divise par $2$.')], '{{eval:6*n^2}}',
           [var('n', '2..4')], 'Il reste ${{eval:12*n}}-3\\times {{eval:2*n}}={{eval:6*n}}$ m pour deux longueurs : la longueur est ${{eval:3*n}}$ m.', 'Les dimensions sont ${{eval:2*n}}$ m et ${{eval:3*n}}$ m.')],
       [{'n': 4}, {'n': 3}], delay=120, level=3)

H10B = 'Quels nombres d\'objets sont permis ? Sur cette partie du tableau, la fonction est-elle croissante ou décroissante ?'
OUBLI = 'Relis la contrainte : ce nombre d\'objets n\'est pas permis.'
IMG = 'C\'est une somme en euros, lue sur la ligne des images : on demande un nombre d\'objets.'


def contrainte(texte, nom, ys, s, vs, fin, juste, faux, etapes, debut='0'):
    return variation(texte + '\n\n' + tableau([debut, 'x0', 'n'], ys, s, nom=nom) + '\n\n' + fin, vs, [case(juste, faux)], etapes, H10B)


BEN = 'Un atelier fabrique $x$ objets par jour, avec $x$ entre $0$ et ${{n}}$. Son bénéfice $B(x)$, en euros, a ce tableau de variations.'
COUT = 'Un atelier fabrique $x$ objets par jour, avec $x$ entre $10$ et ${{n}}$. Le coût de fabrication d\'un objet $C(x)$, en euros, a ce tableau de variations.'
modele('O10b-probleme-contrainte', 'Résoudre un problème de maximum : cas 2', 'Avec un tableau de variations et une contrainte.', '2-353', [
    contrainte(BEN, 'B(x)', ['-m0', 'M', 'f'], 1, [var('x0', '40|50|60'), var('n', '100'), var('m0', '100|150|200'), var('M', '400|450|500|600|650|700|800|900'), var('f', '50|100|150'), var('k', '5|10|15'), var('l', 'eval:x0-k')],
               'Cette semaine, l\'atelier peut fabriquer **au plus** ${{l}}$ objets par jour.\n\nLe bénéfice est le plus grand possible pour $?$ objets par jour.', '{{l}}',
               [err('{{x0}}', 'Contrainte oubliée', OUBLI), err('{{M}}', 'Bénéfice donné', IMG)],
               ['On peut fabriquer de $0$ à ${{l}}$ objets. Sur $\\left[0\\,;{{l}}\\right]$, $B$ est croissante.', 'Le bénéfice est donc le plus grand pour ${{l}}$ objets.']),
    contrainte(COUT, 'C(x)', ['m0', 'f', 'M'], -1, [var('x0', '30|40|50'), var('n', '100'), var('f', '4..9'), var('u', '6..12'), var('w', '3..8'), var('m0', 'eval:f+u'), var('M', 'eval:f+w'), var('k', '5|10|15'), var('l', 'eval:x0+k')],
               'Pour une commande, l\'atelier doit fabriquer **au moins** ${{l}}$ objets par jour.\n\nLe coût de fabrication d\'un objet est le plus petit possible pour $?$ objets par jour.', '{{l}}',
               [err('{{x0}}', 'Contrainte oubliée', OUBLI), err('{{f}}', 'Coût donné', IMG)],
               ['On peut fabriquer de ${{l}}$ à ${{n}}$ objets. Sur $\\left[{{l}}\\,;{{n}}\\right]$, $C$ est croissante.', 'Le coût est donc le plus petit pour ${{l}}$ objets.'], '10'),
    contrainte(BEN, 'B(x)', ['-m0', 'M', 'f'], 1, [var('x0', '30|40|50'), var('n', '100'), var('m0', '100|150|200'), var('M', '400|450|500|600|650|700|800|900'), var('f', '50|100|150'), var('k', '5|10|15'), var('l', 'eval:x0+k')],
               'Cette semaine, l\'atelier peut fabriquer **au plus** ${{l}}$ objets par jour.\n\nLe bénéfice est le plus grand possible pour $?$ objets par jour.', '{{x0}}',
               [err('{{l}}', 'Limite prise', 'Au-delà du sommet, $B$ est décroissante : fabriquer le plus d\'objets possible n\'est pas le meilleur choix.'), err('{{M}}', 'Bénéfice donné', IMG)],
               ['On peut fabriquer de $0$ à ${{l}}$ objets : ${{x0}}$ objets, c\'est permis.', 'Le bénéfice est le plus grand pour ${{x0}}$ objets.'])],
       [{'x0': 50, 'n': 100, 'm0': 100, 'M': 600, 'f': 50, 'k': 10}, {'x0': 40, 'n': 100, 'f': 5, 'u': 8, 'w': 4, 'k': 10}, {'x0': 40, 'n': 100, 'm0': 100, 'M': 600, 'f': 50, 'k': 10}], delay=75, level=3)

H10C = 'Trace la courbe avec ta calculatrice, ou affiche un tableau de valeurs avec un petit pas : pour quelle valeur de $x$ l\'image est-elle la plus grande ou la plus petite ?'
INV10 = 'Tu as échangé la valeur de $x$ et son image.'
modele('O10c-probleme-calculatrice', 'Résoudre un problème de maximum : cas 3', 'Avec une formule et la calculatrice.', '2-353', [
    variation('Un atelier fabrique $x$ objets par jour, avec $x$ entre $0$ et ${{n}}$. Son bénéfice, en euros, est $B(x)=-x^2{{eval:2*b;+}}x{{eval:-k;+}}$.\n\nUtilise ta calculatrice.\n\nLe bénéfice maximal est $?~\\unit{€}$, pour $?$ objets par jour.',
              [var('b', '15..35'), var('n', 'eval:2*b'), var('k', '20|40|50|60|80|100'), var('y', 'eval:b*b-k')],
              [case('{{y}}', [err('{{b}}', 'Valeurs échangées', INV10), err('{{eval:b*b}}', 'Dernier terme oublié', 'Vérifie la formule entrée dans la calculatrice : il manque le dernier terme.')]), case('{{b}}', [err('{{y}}', 'Valeurs échangées', INV10), err('{{n}}', 'Bout de l\'intervalle', 'Fabriquer le plus d\'objets possible ne donne pas ici le plus grand bénéfice.')])],
              ['Sur la courbe ou dans le tableau de valeurs, $B(x)$ augmente jusqu\'à $x={{b}}$, puis diminue.', '$B({{b}})={{y}}$ : le bénéfice maximal est ${{y}}~\\unit{€}$, pour ${{b}}$ objets.'], H10C),
    variation('Dans un carton carré de ${{eval:6*n}}$ cm de côté, on découpe un carré de côté $x$ cm à chaque coin, puis on plie pour former une boîte sans couvercle. Son volume, en cm³, est $V(x)=x({{eval:6*n}}-2x)^2$, avec $x$ entre $0$ et ${{eval:3*n}}$.\n\nUtilise ta calculatrice.\n\nLe volume maximal est $?$ cm³, pour $x=?$.',
              [var('n', '2..5'), var('y', 'eval:16*n^3')],
              [case('{{y}}', [err('{{n}}', 'Valeurs échangées', INV10)]), case('{{n}}', [err('{{y}}', 'Valeurs échangées', INV10), err('{{eval:3*n}}', 'Bout de l\'intervalle', 'Pour cette valeur, il ne reste plus de fond à la boîte : son volume est nul.')])],
              ['Sur la courbe ou dans le tableau de valeurs, $V(x)$ augmente jusqu\'à $x={{n}}$, puis diminue.', '$V({{n}})={{y}}$ : le volume maximal est ${{y}}$ cm³, pour $x={{n}}$.'], H10C),
    variation('Un jardin rectangulaire a une aire de ${{eval:n^2}}$ m². Si sa largeur est $x$ m, son périmètre, en mètres, est $P(x)=2x+\\dfrac{ {{eval:2*n^2}} }{x}$, avec $x$ entre $1$ et ${{eval:n^2}}$.\n\nUtilise ta calculatrice.\n\nLe périmètre minimal est $?$ m, pour $x=?$.',
              [var('n', '5..12'), var('y', 'eval:4*n')],
              [case('{{y}}', [err('{{n}}', 'Valeurs échangées', INV10)]), case('{{n}}', [err('{{y}}', 'Valeurs échangées', INV10), err('1', 'Bout de l\'intervalle', 'Pour cette valeur, le périmètre est très grand : cherche où il est le plus petit.')])],
              ['Sur la courbe ou dans le tableau de valeurs, $P(x)$ diminue jusqu\'à $x={{n}}$, puis augmente.', '$P({{n}})={{y}}$ : le périmètre minimal est ${{y}}$ m, pour $x={{n}}$.'], H10C)],
       [{'b': 20, 'k': 50}, {'n': 3}, {'n': 6}], delay=150, level=3)
