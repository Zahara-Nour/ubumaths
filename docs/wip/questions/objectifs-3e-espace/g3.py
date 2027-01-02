"""Écrit les 9 modèles neufs du groupe « Couper une boule » (objectifs 9 à 12).

Usage : python3 docs/wip/questions/objectifs-3e-espace/g3.py scripts/questions/3-objectifs-espace-couper-boule
"""
import sys

from espace3 import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], SECT, G))

# --- 9 : nature de la section ------------------------------------------------------------------------------------------------
NATURE = ['un disque de même rayon que la boule', 'un disque plus petit', 'un seul point', 'vide : le plan ne coupe pas la boule']
H9 = 'Compare la distance du centre au plan avec le rayon de la boule.'
M9 = {0: ('Même rayon à tort', 'Le disque a le même rayon que la boule seulement si le plan passe par le centre.'),
      1: ('Disque plus petit à tort', 'La section est un disque plus petit quand le plan ne passe pas par le centre et que sa distance au centre est plus petite que le rayon.'),
      2: ('Un seul point à tort', 'Le plan touche la boule en un seul point quand sa distance au centre est égale au rayon.'),
      3: ('Vide à tort', 'Le plan ne coupe pas la boule quand sa distance au centre est plus grande que le rayon.')}
DIAM = ('Comparaison avec le diamètre', 'Tu as comparé la distance au diamètre. Il faut la comparer au rayon, la moitié du diamètre.')
MOITIE = 'Le rayon est la moitié du diamètre :\n\n$${{D}}\\div 2={{R}}$$'
CONCL = {0: 'Le plan passe par le centre : la section est un disque de même rayon que la boule.', 1: 'La distance est plus petite que le rayon : la section est un disque, plus petit que celui qui passe par le centre.',
         2: 'La distance est égale au rayon : le plan touche la boule en un seul point.', 3: 'La distance est plus grande que le rayon : le plan passe à côté de la boule.'}


def nature(donne, distance, juste, variables=(), cond=(), messages=None, om='{{d}}'):
    nom = {'R': 'rayon', 'D': 'diamètre'}[donne]
    m = {**M9, **(messages or {})}
    etapes = ([MOITIE] if donne == 'D' and juste else []) + ([f'On compare la distance au rayon :\n\n$${om} {" <=>"[juste]} {{{{R}}}}$$'] if juste else []) + [CONCL[juste]]
    return qcm(f'Une boule de centre $O$ a pour {nom} {cm("{{" + donne + "}}")}. Un plan {distance}.\n\nLa section de la boule par ce plan est :', NATURE, juste, {i: x for i, x in m.items() if i != juste},
               [var('R', '4..15'), *([var('D', 'eval:2*R')] if donne == 'D' else []), *variables], etapes, H9, list(cond))


A = f'est à {cm("{{d}}")} du point $O$'
PROCHE, LOIN = [var('k', '5..30'), var('d', 'eval:R-k/10')], [var('k', '5..30'), var('d', 'eval:R+k/10')]
modele('O9a-section-disque', 'Reconnaître la section d\'une boule par un plan : cas 1', 'Le plan passe par le centre ou assez près du centre.', '3-020', [
    nature('R', 'passe par le point $O$ lui-même', 0), nature('R', A, 1, PROCHE, ['d > 0.5']), nature('D', A, 1, PROCHE, ['d > 0.5']), nature('D', 'passe par le point $O$ lui-même', 0)], delay=45)
modele('O9b-section-point-ou-vide', 'Reconnaître la section d\'une boule par un plan : cas 2', 'La distance est égale au rayon, ou plus grande.', '3-020', [
    nature('R', f'est à {cm("{{R}}")} du point $O$', 2, om='{{R}}'), nature('R', A, 3, LOIN), nature('D', A, 3, LOIN, ['d < D-0.5'], {1: DIAM}), nature('D', f'est à {cm("{{R}}")} du point $O$', 2, om='{{R}}', messages={1: DIAM})], delay=45)

# --- 10 et 11 : rayon de la section, distance au centre ------------------------------------------------------------------------------
H10 = 'Le centre de la boule, le centre de la section et un point de son bord forment un triangle rectangle. Lequel de ses côtés est un rayon de la boule ?'
VUE = 'Boule vue de profil : cercle de centre O, section de centre H, triangle OHM rectangle en H.'


def schema(R, d, bas=False):
    return f'On note $H$ le centre de la section et $M$ un point de son bord. Le triangle $OHM$ est rectangle en $H$ et son hypoténuse $[OM]$ est un rayon de la boule.\n\n{profil(R, d, VUE, bas)}'


SOUS = ('Longueurs soustraites', 'On ne soustrait pas les longueurs : ce sont leurs carrés qui se soustraient, avec le théorème de Pythagore.')
AJOUT = ('Carrés ajoutés', 'Le rayon de la boule est l\'hypoténuse du triangle rectangle : on soustrait les carrés, on ne les ajoute pas.')
SANS = ('Racine carrée oubliée', 'C\'est le carré de la longueur cherchée. Il reste à prendre la racine carrée.')


def egalite(cherche, autre, R, a, carre):
    return f'$${cherche}^2=OM^2-{autre}^2={R}^2-{a}^2={E(carre)}$$'


def racine(nom, carre, x, environ=False):
    return f'$${nom}=\\sqrt{{{E(carre)}}}{chr(92) + "approx " if environ else "="}{x}$$'


def rayon_entier(texte, figure=True):
    faux = [('R-d', *SOUS), ('R^2-d^2', *SANS), ('round(10*sqrt(R^2+d^2))/10', *AJOUT)]
    return variation(f'{texte}\n\n' + (boule('{{R}}', '{{d}}') + '\n\n' if figure else '') + f'Calcule le rayon de la section.\n\n{trou("Rayon")}', [*TRIPLET, C], [exacte('c', faux)],
                     [schema('{{R}}', '{{d}}'), egalite('HM', 'OH', '{{R}}', '{{d}}', 'R^2-d^2'), racine('HM', 'R^2-d^2', '{{c}}'), f'Le rayon de la section est de {cm("{{c}}")} exactement.'],
                     H10, [*T_COND, *differents('c', *(f[0] for f in faux))])


modele('O10a-rayon-donne', 'Calculer le rayon de la section d\'une boule : cas 1', 'Le rayon de la boule est donné, le résultat est entier.', '3-020', [
    rayon_entier(f'Une boule de centre $O$ a pour rayon {cm("{{R}}")}. Un plan la coupe à {cm("{{d}}")} du point $O$.'),
    rayon_entier(f'On coupe bien à plat une boule en mousse de centre $O$ et de rayon {cm("{{R}}")}. La coupe passe à {cm("{{d}}")} du point $O$.')], level=2, delay=100)


def rayon_arrondi(texte):
    x = 'sqrt(R^2-d^2)'
    faux = [('sqrt(D^2-d^2)', 'Diamètre au lieu du rayon', 'Tu as pris le diamètre pour hypoténuse. L\'hypoténuse du triangle rectangle est un rayon de la boule.'), ('sqrt(R^2+d^2)', *AJOUT), ('R-d', *SOUS)]
    return variation(f'{texte}\n\nCalcule le rayon de la section, arrondi au dixième. Tu peux faire un schéma.\n\n{trou("Rayon", environ=True)}', [var('R', '4..16'), var('D', 'eval:2*R'), var('d', '2..12')], [reponse(x, faux[:2], libres=faux[2:])],
                     [f'Le rayon de la boule est la moitié de son diamètre : il mesure {cm("{{R}}")} exactement.', schema('{{R}}', '{{d}}'), egalite('HM', 'OH', '{{R}}', '{{d}}', 'R^2-d^2'), racine('HM', 'R^2-d^2', E(arrondi(x)), True),
                      f'Le rayon de la section est d\'environ {cm(E(arrondi(x)))} au dixième près.'], H10, ['d < R-1', *conditions(x, faux)])


modele('O10b-diametre-donne', 'Calculer le rayon de la section d\'une boule : cas 2', 'Le diamètre de la boule est donné, sans figure.', '3-020', [
    rayon_arrondi(f'Une boule de centre $O$ a pour diamètre {cm("{{D}}")}. Un plan la coupe à {cm("{{d}}")} du point $O$.'),
    rayon_arrondi(f'Une boule de pain bien ronde, de centre $O$, a pour diamètre {cm("{{D}}")}. On la coupe suivant un plan situé à {cm("{{d}}")} du point $O$.')], level=3, delay=120)
H11 = H10


def distance_entiere(texte, figure=True, unite='cm'):
    faux = [('R-c', *SOUS), ('R^2-c^2', *SANS), ('round(10*sqrt(R^2+c^2))/10', *AJOUT)]
    return variation(f'{texte}\n\n' + (boule('{{R}}', '{{d}}') + '\n\n' if figure else '') + f'Calcule la distance du point $O$ au plan de coupe.\n\n{trou("Distance", unite)}', [*TRIPLET, C], [exacte('d', faux)],
                     [schema('{{R}}', '{{d}}'), egalite('OH', 'HM', '{{R}}', '{{c}}', 'R^2-c^2'), racine('OH', 'R^2-c^2', '{{d}}'), f'Le plan est à {cm("{{d}}", unite)} du centre de la boule.'], H11, [*T_COND, *differents('d', *(f[0] for f in faux))])


modele('O11a-rayons-donnes', 'Calculer la distance du centre d\'une boule au plan de coupe : cas 1', 'Les deux rayons sont donnés, le résultat est entier.', '3-020', [
    distance_entiere(f'Une boule de centre $O$ a pour rayon {cm("{{R}}")}. Un plan la coupe : la section est un disque de rayon {cm("{{c}}")} exactement.'),
    distance_entiere(f'Une perle en bois est une boule de centre $O$ et de rayon {cm("{{R}}", "mm")}. On la scie : la coupe est un disque de rayon {cm("{{c}}", "mm")} exactement.', unite='mm')], level=2, delay=100)


def distance_arrondie(texte):
    x = 'sqrt(R^2-s^2)'
    faux = [('sqrt(R^2+s^2)', *AJOUT), ('R-s', *SOUS)]
    libre = [('sqrt(abs(R^2-S^2))', 'Diamètre de la section', 'Tu as pris le diamètre de la section. Le côté du triangle rectangle est son rayon.')]
    return variation(f'{texte}\n\nCalcule la distance du point $O$ au plan de coupe, arrondie au dixième. Tu peux faire un schéma.\n\n{trou("Distance", environ=True)}', [var('R', '5..18'), var('s', '2..14'), var('S', 'eval:2*s')], [reponse(x, faux, libres=libre)],
                     [f'Le rayon de la section est la moitié de son diamètre : il mesure {cm("{{s}}")} exactement.', schema('{{R}}', 'sqrt(R^2-s^2)'), egalite('OH', 'HM', '{{R}}', '{{s}}', 'R^2-s^2'), racine('OH', 'R^2-s^2', E(arrondi(x)), True),
                      f'Le plan est à environ {cm(E(arrondi(x)))} du centre de la boule.'], H11, ['s < R-1', *conditions(x, [*faux, *libre])])


modele('O11b-diametre-de-la-section', 'Calculer la distance du centre d\'une boule au plan de coupe : cas 2', 'Le diamètre de la section est donné, sans figure.', '3-020', [
    distance_arrondie(f'Une boule de centre $O$ a pour rayon {cm("{{R}}")}. Un plan la coupe : la section est un disque de diamètre {cm("{{S}}")} exactement.'),
    distance_arrondie(f'Une pastèque ressemble à une boule de centre $O$ et de rayon {cm("{{R}}")}. On la coupe : la tranche est un disque de diamètre {cm("{{S}}")} exactement.')], level=3, delay=120)

# --- 12 : problèmes --------------------------------------------------------------------------------------------------------------------
H12A = 'Le centre de la boule est au niveau du bord du bol. Calcule d\'abord la distance de ce centre à la surface de l\'eau.'


def hauteur(texte, donne):
    faux = [('d', 'Distance au centre', 'C\'est la distance du centre à la surface de l\'eau. La hauteur d\'eau est ce qui reste jusqu\'au fond du bol.'),
            ('R-c', *SOUS), ('R+d', 'Distance ajoutée', 'La surface de l\'eau est plus bas que le centre : on retire la distance du rayon, on ne l\'ajoute pas.')]
    return variation(f'{texte}\n\nCalcule la hauteur d\'eau au milieu du récipient.\n\n{trou("Hauteur")}', [*TRIPLET, C, var('S', 'eval:2*c')], [exacte('R-d', faux)],
                     ['La surface de l\'eau est une section de la boule dont le récipient est la moitié. Le centre $O$ de cette boule est au niveau du bord.',
                      *([f'Le rayon de la surface est la moitié de son diamètre : il mesure {cm("{{c}}")} exactement.'] if donne == 'S' else []), schema('{{R}}', '(0-d)', True),
                      egalite('OH', 'HM', '{{R}}', '{{c}}', 'R^2-c^2'), racine('OH', 'R^2-c^2', '{{d}}'), 'Du centre au fond, il y a un rayon. La hauteur d\'eau est la différence :', '$${{R}}-{{d}}=' + E('R-d') + '$$'],
                     H12A, [*T_COND, *differents('R-d', 'd', 'R-c', 'R+d')])


modele('O12a-hauteur-d-eau', 'Résoudre un problème avec la section d\'une boule : cas 1', 'La hauteur d\'eau dans un récipient en demi-boule.', '3-020', [
    hauteur(f'Un bol a la forme d\'une demi-boule de rayon {cm("{{R}}")}. Il contient de l\'eau : la surface de l\'eau est un disque de rayon {cm("{{c}}")} exactement.', 'c'),
    hauteur(f'Une vasque a la forme d\'une demi-boule de rayon {cm("{{R}}")}. Elle contient de l\'eau : la surface de l\'eau est un disque de diamètre {cm("{{S}}")} exactement.', 'S')], level=3, delay=150)
H12B = 'La tranche est un disque. Il te faut le carré de son rayon pour calculer son aire.'


def tranche(texte):
    x = '\\pi*(R^2-d^2)'
    faux = [('\\pi*R^2', 'Rayon de la boule', 'Tu as pris le rayon de la boule. La coupe ne passe pas par le centre : le rayon de la tranche est plus petit.'),
            ('\\pi*(R-d)^2', *SOUS), ('2*\\pi*sqrt(R^2-d^2)', 'Longueur du cercle', 'C\'est la longueur du bord de la tranche. On demande son aire : pi fois le carré du rayon.')]
    return variation(f'{texte}\n\nCalcule l\'aire de la tranche, arrondie au dixième.\n\n{trou("Aire", "cm^2", True)}', [var('R', '5..14'), var('d', '2..9')], [reponse(x, faux)],
                     [schema('{{R}}', '{{d}}'), egalite('HM', 'OH', '{{R}}', '{{d}}', 'R^2-d^2'), 'L\'aire d\'un disque est égale à pi fois le carré de son rayon. Le carré du rayon est déjà connu : la racine carrée est inutile.',
                      f'$$\\pi\\times {E("R^2-d^2")}\\approx {E(arrondi(x))}$$', f'L\'aire de la tranche est d\'environ {cm(E(arrondi(x)), "cm^2")} au dixième près.'], H12B, ['d < R-1', *conditions(x, faux)])


modele('O12b-aire-d-une-tranche', 'Résoudre un problème avec la section d\'une boule : cas 2', 'L\'aire d\'une tranche.', '3-020', [
    tranche(f'Un melon ressemble à une boule de centre $O$ et de rayon {cm("{{R}}")}. On le coupe suivant un plan situé à {cm("{{d}}")} du point $O$.'),
    tranche(f'Un fromage a la forme d\'une boule de centre $O$ et de rayon {cm("{{R}}")}. On le coupe suivant un plan situé à {cm("{{d}}")} du point $O$.')], level=3, delay=150)
H12C = 'Le rayon de la boule est l\'hypoténuse d\'un triangle rectangle dont tu connais les deux autres côtés.'


def bocal(texte, d, s):
    x = 'sqrt(d^2+s^2)'
    faux = [('sqrt(abs(d^2-s^2))', 'Carrés soustraits', 'Le rayon de la boule est l\'hypoténuse du triangle rectangle : on ajoute les carrés des deux autres côtés.'), ('d+s', 'Longueurs ajoutées', 'On n\'ajoute pas les longueurs : ce sont leurs carrés qui s\'ajoutent, avec le théorème de Pythagore.'),
            ('sqrt(d^2+S^2)', 'Diamètre au lieu du rayon', 'Tu as pris le diamètre du disque. Le côté du triangle rectangle est son rayon.')]
    return variation(f'{texte}\n\nCalcule le rayon de la boule, arrondi au dixième. Tu peux faire un schéma.\n\n{trou("Rayon", environ=True)}', [var('s', s), var('S', 'eval:2*s'), var('d', d)], [reponse(x, faux)],
                     [f'Le rayon du disque est la moitié de son diamètre : il mesure {cm("{{s}}")} exactement.', schema('sqrt(d^2+s^2)', '{{d}}'), f'$$OM^2=OH^2+HM^2={{{{d}}}}^2+{{{{s}}}}^2={E("d^2+s^2")}$$',
                      racine('OM', 'd^2+s^2', E(arrondi(x)), True), f'Le rayon de la boule est d\'environ {cm(E(arrondi(x)))} au dixième près.'], H12C, ['abs(d-s) > 1', 'd <= 2*s', *conditions(x, faux)])


modele('O12c-rayon-de-la-boule', 'Résoudre un problème avec la section d\'une boule : cas 3', 'Le rayon de la boule, à partir de la section.', '3-020', [
    bocal(f'Un bocal à poissons a la forme d\'une boule de centre $O$ coupée par un plan. L\'ouverture est un disque de diamètre {cm("{{S}}")}. Le plan de l\'ouverture est à {cm("{{d}}")} du point $O$.', '7..15', '4..9'),
    bocal(f'Une boule décorative de centre $O$ est coupée à plat pour tenir debout. Le disque posé sur la table a pour diamètre {cm("{{S}}")}. La table est à {cm("{{d}}")} du point $O$.', '6..15', '4..9')], level=3, delay=150)
