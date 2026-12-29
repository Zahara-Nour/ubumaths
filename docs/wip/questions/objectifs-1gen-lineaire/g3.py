"""Écrit les 9 modèles neufs du groupe « Modéliser une évolution linéaire » (objectifs 15 à 21).

Bloc `associer` (objectif 16) : la réponse attendue est la place AFFICHÉE de l'étiquette, fixe pour un même
énoncé (PLACES), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-1gen-lineaire/g3.py scripts/questions/1gen-objectifs-lineaire-modeliser
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EVOL, G)
M, R, T = var('m', '3..12'), var('r', '2..9'), var('t', '3..15')

# --- Objectif 15 : évolution linéaire ou non -------------------------------------------------------------
C15 = 'Coche les situations où l\'évolution est linéaire.'
H15 = 'L\'évolution est linéaire quand on ajoute toujours la même quantité pendant des durées égales.'
modele('O15a-situations', 'Repérer les évolutions linéaires parmi des situations', 'Même quantité ajoutée, ou non.', '1GEN-017',
       [cocher(C15, ['Chaque mois, on verse ${{eval:10*m}}~\\unit{€}$ sur un livret sans intérêts ; on note la somme sur le livret.', 'Une bougie raccourcit de ${{r}}~\\unit{mm}$ toutes les dix minutes ; on note sa hauteur.',
                     'Une ville gagne ${{t}}\\,\\%$ d\'habitants chaque année ; on note sa population.', 'Une bactérie se divise en deux toutes les heures ; on note le nombre de bactéries.', 'Le côté d\'un carré augmente de $1~\\unit{cm}$ par jour ; on note son aire.'],
               [('Pourcentage', 'Un pourcentage d\'un nombre qui grandit donne un ajout de plus en plus grand.'), ('Doublement', 'On ajoute $1$, puis $2$, puis $4$ : la quantité ajoutée change.'), ('Aire du carré', 'Calcule l\'aire pour des côtés de $1$, $2$ et $3$ centimètres : l\'écart change.')], [M, R, T],
               ['Livret : on ajoute ${{eval:10*m}}~\\unit{€}$ chaque mois. Bougie : on retire ${{r}}~\\unit{mm}$ toutes les dix minutes.', 'Dans les autres situations, la quantité ajoutée change à chaque étape.'], H15),
        cocher(C15, ['Un taxi facture ${{r}}~\\unit{€}$ au départ, puis $2~\\unit{€}$ par kilomètre ; on note le prix selon la distance.', 'Un réservoir perd ${{m}}~\\unit{L}$ par jour ; on note le volume d\'eau qui reste.',
                     'Le prix d\'un ordinateur baisse de ${{t}}\\,\\%$ chaque année ; on note son prix.', 'Une pierre tombe de $5~\\unit{m}$ la première seconde, de $15~\\unit{m}$ la deuxième, de $25~\\unit{m}$ la troisième ; on note la distance de chute.', 'Chaque jour, on mange la moitié du chocolat qui reste ; on note la masse restante.'],
               [('Pourcentage', 'Un pourcentage d\'un prix qui baisse donne une baisse de plus en plus petite.'), ('Chute', 'La distance parcourue en une seconde change : $5$, puis $15$, puis $25$ mètres.'), ('Moitié', 'La moitié de ce qui reste est de plus en plus petite.')], [M, R, T],
               ['Taxi : chaque kilomètre ajoute $2~\\unit{€}$. Réservoir : chaque jour retire ${{m}}~\\unit{L}$.', 'Dans les autres situations, la quantité ajoutée ou retirée change à chaque étape.'], H15)],
       [{'m': 5, 'r': 4, 't': 8}] * 2, delay=60)


def releve(*couples):
    return ', '.join('${{eval:%s}}$ en ${%d}$' % (v, an) for an, v in couples)


modele('O15b-releves', 'Repérer les évolutions linéaires parmi des relevés', 'Relevés réguliers ou non.', '1GEN-017',
       [cocher('Voici cinq relevés. Coche ceux qui peuvent venir d\'une évolution linéaire.',
               [releve((2020, 'a'), (2021, 'a-r'), (2022, 'a-2*r'), (2023, 'a-3*r')), releve((2018, 'b'), (2020, 'b+2*s'), (2021, 'b+3*s'), (2025, 'b+7*s')),
                releve((2018, 'b'), (2019, 'b+s'), (2021, 'b+2*s'), (2025, 'b+3*s')), releve((2020, 'c'), (2021, '2*c'), (2022, '4*c'), (2023, '8*c')), releve((2020, 'b'), (2021, 'b+s'), (2022, 'b+3*s'), (2023, 'b+6*s'))],
               [('Dates oubliées', 'L\'écart est le même, mais pas la durée : regarde les années.'), ('Doublement', 'La valeur double : l\'écart grandit.'), ('Écarts qui grandissent', 'Calcule tous les écarts, pas seulement le premier.')],
               [var('a', '60..99'), var('b', '20..50'), var('c', '5..9'), var('r', '3..9'), var('s', '3..9')],
               ['Le relevé qui commence par ${{a}}$ baisse de ${{r}}$ chaque année.', 'De ${{b}}$ à ${{eval:b+7*s}}$ : ${{eval:2*s}}$ de plus en deux ans, ${{s}}$ en un an, ${{eval:4*s}}$ en quatre ans. C\'est toujours ${{s}}$ par an.',
                'Dans les autres, la hausse par an change.'], 'Pour chaque relevé, calcule la hausse ou la baisse par année.')],
       [{'a': 80, 'b': 30, 'c': 6, 'r': 5, 's': 4}], delay=90)

# --- Objectif 16 : suite arithmétique ou fonction affine ---------------------------------------------------
SU, FA, NI = 'suite arithmétique', 'fonction affine', 'ni l\'une ni l\'autre'
PLACES = [{SU: '2', FA: '0', NI: '1'}, {SU: '2', FA: '0', NI: '1'}]


def associer(situations, variables, etapes):
    return variation('Associe chaque situation au modèle qui convient le mieux.\n\n```associer\ngeste: étiquettes\n' + ''.join(f'- {s} -> {t}\n' for s, t in situations) + '```',
                     variables, [], etapes, 'Ajoute-t-on toujours la même quantité ? Si oui, est-ce étape par étape, ou à tout instant ?')


S16 = [[('Chaque semaine, Léa colle ${{m}}$ photos dans un album ; on note le nombre de photos.', SU), ('On remplit une baignoire à débit constant ; on note la hauteur d\'eau selon le temps.', FA),
        ('Chaque année, un site gagne ${{t}}\\,\\%$ d\'abonnés ; on note le nombre d\'abonnés.', NI), ('Un train roule à vitesse constante ; on note la distance parcourue selon le temps.', FA)],
       [('Un loyer augmente de ${{m}}~\\unit{€}$ chaque 1er janvier ; on note le loyer de chaque année.', SU), ('On vend des cerises au poids, plus un prix fixe de livraison ; on note le prix selon la masse.', FA),
        ('Chaque jour, Zoé fait $2$ pompes de plus que la veille ; on note le nombre de pompes du jour.', SU), ('Une feuille est pliée en deux, encore et encore ; on note le nombre d\'épaisseurs.', NI)]]
E16 = [['Photos : on ajoute ${{m}}$ une fois par semaine. C\'est une suite arithmétique.', 'Baignoire et train : la hausse est régulière et le temps prend toutes les valeurs. C\'est une fonction affine.', 'Abonnés : un pourcentage donne un ajout de plus en plus grand. Ce n\'est ni l\'une ni l\'autre.'],
       ['Loyer et pompes : une valeur par année ou par jour. C\'est une suite arithmétique.', 'Cerises : la masse prend toutes les valeurs. C\'est une fonction affine.', 'Feuille : le nombre d\'épaisseurs double à chaque pli. Ce n\'est ni l\'une ni l\'autre.']]
modele('O16a-discret-continu', 'Choisir entre une suite arithmétique et une fonction affine', 'Quatre situations à associer.', '1GEN-017',
       [associer(s, v, e) for s, v, e in zip(S16, ([M, T], [M]), E16)], [{'m': 8, 't': 5}, {'m': 8}],
       [spec(nom, i, [p[t if juste else {SU: FA, FA: SU, NI: NI}[t]] for _, t in S16[i]], statut, [{'m': 8, 't': 5}, {'m': 8}][i])
        for i, p in enumerate(PLACES) for nom, juste, statut in (('juste', True, 'correct'), ('modèles échangés', False, 'incorrect'))], delay=60)

# --- Objectif 17 : traduire ------------------------------------------------------------------------------------
Q17 = '\n\nLa suite $u$ est définie par :'
MR = {1: ('Sens', 'Relis l\'énoncé : la quantité augmente-t-elle ou diminue-t-elle ?'), 2: ('Nombres échangés', 'Le premier terme est la quantité de départ.'), 3: ('Multiplication', 'On ajoute ou on retire une quantité, on ne multiplie pas.')}


def relations(s, o):
    return [f'$u(0)={{{{a}}}}$ et $u(n+1)=u(n){s}{{{{r}}}}$', f'$u(0)={{{{a}}}}$ et $u(n+1)=u(n){o}{{{{r}}}}$', f'$u(0)={{{{r}}}}$ et $u(n+1)=u(n){s}{{{{a}}}}$', '$u(0)={{a}}$ et $u(n+1)={{r}}u(n)$']


H17 = 'Quelle est la valeur de départ ? Que fait-on pour passer d\'une étape à la suivante ?'
modele('O17a-situation-recurrence', 'Traduire une situation par une suite arithmétique', 'Choisir la relation de récurrence.', '1GEN-048',
       [qcm('Un club compte ${{a}}$ adhérents. Chaque année, il en gagne ${{r}}$. On note $u(n)$ le nombre d\'adhérents au bout de $n$ années.' + Q17, relations('+', '-'), 0, MR, [var('a', '60..150'), var('r', '5..20')],
            ['Au départ, il y a ${{a}}$ adhérents : $u(0)={{a}}$.', 'Chaque année, on ajoute ${{r}}$ : $u(n+1)=u(n)+{{r}}$.'], H17, melanger=True),
        qcm('Un stock compte ${{a}}$ cartons. Chaque jour, on en livre ${{r}}$ à des clients. On note $u(n)$ le nombre de cartons en stock au bout de $n$ jours.' + Q17, relations('-', '+'), 0, MR, [var('a', '200..400'), var('r', '5..12')],
            ['Au départ, il y a ${{a}}$ cartons : $u(0)={{a}}$.', 'Chaque jour, on retire ${{r}}$ cartons : $u(n+1)=u(n)-{{r}}$.'], H17, melanger=True)],
       [{'a': 90, 'r': 12}, {'a': 300, 'r': 8}], delay=45)
H17D = 'Trouve d\'abord de combien la grandeur change pour une unité de plus.'
modele('O17b-situation-deux-releves', 'Traduire une situation par une fonction affine', 'Deux valeurs connues.', '1GEN-048',
       [variation('Le prix d\'une course en taxi est une prise en charge, plus un prix fixe par kilomètre. Une course de ${{p}}~\\unit{km}$ coûte ${{y}}~\\unit{€}$ et une course de ${{q}}~\\unit{km}$ coûte ${{z}}~\\unit{€}$. On note $f(x)$ le prix, en euros, d\'une course de $x$ kilomètres.\n\n$f(x)=?$',
                  [var('m', '2|3'), var('b', '4..9'), var('p', '3..8'), var('d', '2..6'), var('q', 'eval:p+d'), var('y', 'eval:m*p+b'), var('z', 'eval:m*q+b')],
                  [case('{{m}}x+{{b}}', [err('{{m}}x', 'Prise en charge oubliée', 'Vérifie ta formule avec la course de ${{p}}$ kilomètres.'), err('{{eval:d*m}}x+{{b}}', 'Écart non divisé', 'L\'écart de prix est celui de ${{d}}$ kilomètres, pas d\'un seul.'),
                                         err('{{b}}x+{{m}}', 'Nombres échangés', 'C\'est le prix d\'un kilomètre qui multiplie $x$.')], LIB)],
                  ['${{d}}$ kilomètres de plus coûtent ${{z}}-{{y}}={{eval:d*m}}$ euros : le kilomètre coûte $\\dfrac{ {{eval:d*m}} }{ {{d}} }={{m}}$ euros.', 'Prise en charge : ${{y}}-{{m}}\\times{{p}}={{b}}$ euros.', '$f(x)={{m}}x+{{b}}$.'], H17D),
        variation('Une bougie brûle régulièrement. Elle mesure ${{y}}~\\unit{cm}$ au bout de ${{p}}~\\unit{h}$ et ${{z}}~\\unit{cm}$ au bout de ${{q}}~\\unit{h}$. On note $f(x)$ sa hauteur, en centimètres, au bout de $x$ heures.\n\n$f(x)=?$',
                  [var('m', '2|3'), var('b', '20..30'), var('p', '1..3'), var('d', '2..4'), var('q', 'eval:p+d'), var('y', 'eval:b-m*p'), var('z', 'eval:b-m*q')],
                  [case('{{b}}-{{m}}x', [err('{{b}}+{{m}}x', 'Sens', 'La bougie raccourcit : le nombre qui multiplie $x$ est négatif.'), err('{{y}}-{{m}}x', 'Hauteur de départ', 'Ce n\'est pas la hauteur au départ : la bougie brûle déjà depuis ${{p}}$ h.'),
                                         err('{{b}}-{{eval:d*m}}x', 'Écart non divisé', 'L\'écart de hauteur est celui de ${{d}}$ heures, pas d\'une seule.')], LIB)],
                  ['En ${{d}}$ heures, la bougie perd ${{y}}-{{z}}={{eval:d*m}}~\\unit{cm}$ : elle perd ${{m}}~\\unit{cm}$ par heure.', 'Au départ, elle mesurait ${{y}}+{{m}}\\times{{p}}={{b}}~\\unit{cm}$.', '$f(x)={{b}}-{{m}}x$.'], H17D, ['z >= 3'])],
       [{'m': 2, 'b': 7, 'p': 4, 'd': 5}, {'m': 3, 'b': 25, 'p': 2, 'd': 3}], delay=90)

# --- Objectif 18 : motifs ----------------------------------------------------------------------------------------


class Dessin:
    def __init__(self):
        self.n, self.lignes, self.xs, self.ys = 0, [], [], []

    def jeton(self, x, y, couleur='bleu', rayon=0.3):
        self.n += 1
        n = self.n
        self.xs.append(x), self.ys.append(y)
        self.lignes += [f'Q{n} = point({x:g}, {y:g}, visible=faux)', f'J{n} = cercle(Q{n}, {rayon:g})', f'style(J{n}, couleur="{couleur}", remplissage="{couleur}", opacite_fond=0.85)']


def motif(etape, description, ecart):
    d, x = Dessin(), 0
    for m in (1, 2, 3):
        largeur = etape(d, x, m)
        d.lignes.append(f'texte({x + largeur / 2:g}, -1.1, "Étape {{{{eval:p+{m - 1}}}}}")')
        x += largeur + ecart
    return (f'```figure\nfenetre: {min(d.xs) - 1:g} ; {max(d.xs) + 1:g} ; -1.7 ; {max(d.ys) + 0.7:g}\ntaille: grande\ndescription: {description}\n---\n' + '\n'.join(d.lignes) + '\n```')


def en_t(d, x, m):
    for i in range(2 * m + 1):
        d.jeton(x + i, m)
    for j in range(m):
        d.jeton(x + m, j)
    return 2 * m


def carre_borde(d, x, m):
    for i in range(m + 2):
        for j in range(m + 2):
            d.jeton(x + i, j, 'orange' if i in (0, m + 1) or j in (0, m + 1) else 'bleu')
    return m + 1


H18 = 'Compte les points des trois étapes : de combien augmentent-ils ? Vérifie ta formule sur l\'étape ${{p}}$.'


def formule(intro, figure, quoi, alpha, beta, pourquoi):
    return variation(intro + ' Voici les trois premières étapes.\n\n' + figure + f'\n\nOn note $u(n)$ le nombre de {quoi} de l\'étape $n$ (la première étape dessinée est l\'étape ${{{{p}}}}$).\n\nEn fonction de $n$ : $u(n)=?$',
                     [var('p', '0|1')],
                     [case('%dn{{eval:%d-%d*p;+}}' % (alpha, alpha + beta, alpha),
                           [err('%dn{{eval:%d+%d*p;+}}' % (alpha, beta, alpha), 'Rang décalé', 'Vérifie ta formule sur la première étape dessinée.'),
                            err('n+%d' % alpha, 'Récurrence prise pour la formule', 'Ce qu\'on ajoute à chaque étape devient le nombre devant $n$.')])],
                     [pourquoi, 'La suite est arithmétique de raison $%d$, et $u({{p}})=%d$ : $u(n)=%dn{{eval:%d-%d*p;+}}$.' % (alpha, alpha + beta, alpha, alpha + beta, alpha)], H18)


modele('O18a-motif', 'Trouver la formule d\'un motif qui grandit régulièrement', 'Forme de T, carré bordé.', '1GEN-048',
       [formule('Des points sont disposés en T.', motif(en_t, 'Trois étapes d\'un motif de points en T, qui comptent 4, 7 puis 10 points.', 1.5), 'points', 3, 1, 'À chaque étape, on ajoute un point à gauche, un à droite et un en bas.'),
        formule('Un carré de points bleus est bordé de points orange.', motif(carre_borde, 'Trois étapes : un carré de 1, 4 puis 9 points bleus, entouré de 8, 12 puis 16 points orange.', 1.5), 'points orange', 4, 4, 'À chaque étape, chacun des quatre côtés du bord gagne un point orange.')],
       [[{'p': 0}, {'p': 1}], [{'p': 1}]], delay=90)

# --- Objectif 20 : seuil -------------------------------------------------------------------------------------------
DEMI = {'acceptDecimal': True}


def instant(enonce, fin, variables, seuil_calcul, etapes, exces):
    return variation(enonce, variables,
                     [{**case('{{eval:q+0.5;d}}', [err('{{eval:q+1}}', 'Arrondi', 'Le temps varie en continu : on n\'arrondit pas à l\'entier suivant.'), err('{{q}}', 'Arrondi en dessous', 'Le temps varie en continu : donne la valeur exacte.'), exces]), **DEMI}],
                     etapes, 'Quelle quantité faut-il ' + fin + ' ? À quelle vitesse ?')


modele('O20a-seuil-continu', 'Trouver l\'instant où un seuil est atteint', 'Temps continu, valeur exacte.', '1GEN-021',
       [instant('Une cuve contient ${{v}}~\\unit{L}$ d\'eau. Elle se vide régulièrement de ${{r}}~\\unit{L}$ par minute.\n\nIl reste ${{s}}~\\unit{L}$ dans la cuve au bout de $?$ minutes exactement.', 'retirer',
                [var('r', '4|6|8|12'), var('q', '5..15'), var('s', '20..60'), var('v', 'eval:s+r*q+r/2')], None,
                ['Le volume au bout de $t$ minutes est ${{v}}-{{r}}t$.', '${{v}}-{{r}}t={{s}}$ donne ${{r}}t={{eval:v-s}}$, donc $t=\\dfrac{ {{eval:v-s}} }{ {{r}} }={{eval:q+0.5;d}}$.'],
                err('{{eval:v/r;d}}', 'Cuve vide', 'Tu as cherché quand la cuve est vide : il reste ${{s}}$ litres.')),
        instant('Un ballon est à ${{s}}~\\unit{m}$ d\'altitude. Il monte régulièrement de ${{r}}~\\unit{m}$ par minute.\n\nIl atteint l\'altitude de ${{v}}~\\unit{m}$ au bout de $?$ minutes exactement.', 'gagner',
                [var('r', '4|6|8|12'), var('q', '5..15'), var('s', '20..60'), var('v', 'eval:s+r*q+r/2')], None,
                ['L\'altitude au bout de $t$ minutes est ${{s}}+{{r}}t$.', '${{s}}+{{r}}t={{v}}$ donne ${{r}}t={{eval:v-s}}$, donc $t=\\dfrac{ {{eval:v-s}} }{ {{r}} }={{eval:q+0.5;d}}$.'],
                err('{{eval:v/r;d}}', 'Altitude de départ oubliée', 'Le ballon ne part pas du sol : il est déjà à ${{s}}$ mètres.'))],
       [{'r': 8, 'q': 7, 's': 32}] * 2, noeud=SEUIL, delay=75)

F20 = ('-1 ; 9', '-1 ; 13')
LX, LN = 'Tu as recopié le seuil : lis l\'abscisse, pas l\'ordonnée.', 'Tu as lu la valeur en $0$ : cherche où le seuil est atteint.'


def seuil_droite(dessin, comparaison, variables, conditions, etape):
    return variation('La droite bleue représente une fonction affine $f$ ; la droite rouge en pointillés est à la hauteur ${{s}}$.\n\n'
                     + courbe(F20, f'f(x) = {dessin}   bleu   nom=\\mathcal{{C}}_f\ng(x) = {{{{s}}}}   rouge   pointillé', 'Droite représentant f et droite horizontale à la hauteur {{s}} ; elles se coupent au point ({{c}} ; {{s}}).')
                     + f'\n\n$f(x){comparaison}{{{{s}}}}$ si et seulement si $x\\geqslant ?$.', variables,
                     [case('{{c}}', [err('{{s}}', 'Seuil recopié', LX), err('{{b}}', 'Valeur en 0', LN), err('{{eval:c+1}}', 'Une graduation de trop', 'Au point d\'intersection, le seuil est déjà atteint.')])],
                     ['Les deux droites se coupent au point d\'abscisse ${{c}}$.', etape], 'Repère le point d\'intersection, puis lis son abscisse.', conditions + ['s != c', 'b != c', 'b != s', 's != c+1', 'b != c+1'])


V20 = [var('a', '1|2'), var('c', '2..6')]
modele('O20b-seuil-graphique', 'Lire un seuil sur un graphique', 'Droite ou nuage de points.', '1GEN-021',
       [seuil_droite('{{a}}*x+{{b}}', '\\geqslant ', V20 + [var('b', '1..5'), var('s', 'eval:a*c+b')], ['s <= 11'], 'La droite bleue monte : à partir de là, elle est au-dessus du seuil. $f(x)\\geqslant {{s}}$ pour $x\\geqslant {{c}}$.'),
        seuil_droite('-{{a}}*x+{{b}}', '\\leqslant ', V20 + [var('b', '7..12'), var('s', 'eval:b-a*c')], ['s >= 1'], 'La droite bleue descend : à partir de là, elle est au-dessous du seuil. $f(x)\\leqslant {{s}}$ pour $x\\geqslant {{c}}$.'),
        variation('Le nuage de points représente une suite arithmétique $u$ ; la droite rouge en pointillés est à la hauteur ${{s}}$.\n\n'
                  + courbe(('-1 ; 7', '-1 ; 17'), 'u(n) = {{b}}+{{a}}*n pour n de 0 à 6   bleu\ng(x) = {{s}}   rouge   pointillé', 'Nuage de points alignés, de (0 ; {{b}}) à (6 ; {{eval:b+6*a}}), et droite horizontale à la hauteur {{s}}.')
                  + '\n\nLe plus petit entier $n$ tel que $u(n)>{{s}}$ est $?$.', [var('a', '1|2'), var('c', '2..4'), var('b', '1..4'), var('s', 'eval:a*c+b')],
                  [case('{{eval:c+1}}', [err('{{c}}', 'Seuil atteint, pas dépassé', 'Pour cet entier, $u(n)$ est égal au seuil : il ne le dépasse pas.'), err('{{s}}', 'Seuil recopié', LX), err('{{b}}', 'Valeur en 0', LN)])],
                  ['Le point d\'abscisse ${{c}}$ est sur la droite rouge : $u({{c}})={{s}}$, le seuil n\'est pas dépassé.', 'Le suivant est au-dessus : $u({{eval:c+1}})={{eval:s+a}}$. Le plus petit entier est ${{eval:c+1}}$.'],
                  'Cherche le premier point situé au-dessus de la droite rouge.', ['s != c', 's != c+1', 'b != c', 'b != c+1', 'b != s'])],
       [{'a': 1, 'c': 5, 'b': 3}, {'a': 2, 'c': 4, 'b': 10}, {'a': 2, 'c': 3, 'b': 1}], noeud=SEUIL, delay=45)

# --- Objectif 21 : deux évolutions égales ----------------------------------------------------------------------------
H21 = 'Écris les deux quantités en fonction de la même inconnue, puis cherche quand elles sont égales.'
modele('O21a-deux-evolutions', 'Trouver quand deux évolutions linéaires sont égales', 'Deux tarifs, deux réservoirs.', '1GEN-048',
       [variation('Une salle d\'escalade propose deux tarifs.\n\n- Tarif A : ${{b}}~\\unit{€}$ d\'inscription, puis ${{a}}~\\unit{€}$ par séance.\n- Tarif B : ${{d}}~\\unit{€}$ d\'inscription, puis ${{c}}~\\unit{€}$ par séance.\n\nLes deux tarifs sont égaux pour $?$ séances ; le prix est alors de $?$ €.',
                  [var('a', '4..7'), var('h', '2..5'), var('c', 'eval:a+h'), var('n', '5..12'), var('d', '5..20'), var('b', 'eval:d+h*n')],
                  [case('{{n}}', [err('{{eval:(b+d)/h}}', 'Inscriptions ajoutées', 'Retranche les deux inscriptions, ne les ajoute pas.'), err('{{eval:h*n}}', 'Écart non divisé', 'Divise l\'écart des inscriptions par l\'écart des prix d\'une séance.')]),
                   case('{{eval:a*n+b}}', [err('{{eval:a*n}}', 'Inscription oubliée', 'Ajoute l\'inscription au prix des séances.'), err('{{n}}', 'Nombre de séances', 'C\'est le nombre de séances, pas le prix.')])],
                  ['Pour $x$ séances : ${{a}}x+{{b}}$ euros avec le tarif A, ${{c}}x+{{d}}$ euros avec le tarif B.', '${{a}}x+{{b}}={{c}}x+{{d}}$ donne ${{h}}x={{eval:h*n}}$, donc $x={{n}}$.', 'Le prix est ${{a}}\\times{{n}}+{{b}}={{eval:a*n+b}}$ euros.'], H21),
        variation('Un réservoir A contient ${{b}}~\\unit{L}$ d\'eau et se vide de ${{a}}~\\unit{L}$ par minute. Un réservoir B contient ${{d}}~\\unit{L}$ d\'eau et se remplit de ${{c}}~\\unit{L}$ par minute.\n\nIls contiennent autant d\'eau au bout de $?$ minutes ; chacun contient alors $?$ L.',
                  [var('a', '3..9'), var('c', '2..8'), var('n', '4..12'), var('d', '10..60'), var('b', 'eval:d+(a+c)*n')],
                  [case('{{n}}', [err('{{eval:(b-d)/abs(a-c)}}', 'Vitesses retranchées', 'L\'un se vide, l\'autre se remplit : l\'écart diminue de ${{a}}+{{c}}$ litres par minute.'), err('{{eval:b-d}}', 'Écart non divisé', 'C\'est l\'écart de départ, en litres : divise par ce dont il diminue chaque minute.')]),
                   case('{{eval:d+c*n}}', [err('{{eval:c*n}}', 'Contenu de départ oublié', 'Ajoute ce que le réservoir B contenait au départ.'), err('{{n}}', 'Durée', 'C\'est la durée, pas le volume.')])],
                  ['Au bout de $x$ minutes : ${{b}}-{{a}}x$ litres dans A, ${{d}}+{{c}}x$ litres dans B.', '${{b}}-{{a}}x={{d}}+{{c}}x$ donne ${{eval:a+c}}x={{eval:b-d}}$, donc $x={{n}}$.', 'Le volume est ${{d}}+{{c}}\\times{{n}}={{eval:d+c*n}}$ litres.'], H21, ['a != c'])],
       [{'a': 5, 'h': 3, 'n': 8, 'd': 10}, {'a': 5, 'c': 3, 'n': 6, 'd': 20}], delay=120)
