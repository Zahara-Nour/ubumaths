"""Écrit les 11 modèles neufs du groupe « Couper un pavé droit ou un cylindre » (objectifs 5 à 8).

Usage : python3 docs/wip/questions/objectifs-3e-espace/g2.py scripts/questions/3-objectifs-espace-pave-cylindre
Un disque est une ellipse et un rectangle est un parallélogramme : les mauvais choix le disent (« aplatie », « sans angle droit »).
"""
import sys

from espace3 import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], SECT, G))

# --- 5 : forme de la section --------------------------------------------------------------------------------------------------
FORMES = ['un rectangle', 'un disque', 'une ellipse aplatie', 'un parallélogramme sans angle droit']
H5 = 'Le dessin en perspective déforme les angles et les cercles. Imagine la coupe vue de face.'


def forme(enonce, juste, raison, variables=(), cond=()):
    m = {0: ('Rectangle à tort', 'La coupe est perpendiculaire à l\'axe : elle a la même forme que la base du cylindre, qui n\'a pas de côtés droits.'),
         1: ('Disque à tort', 'Regarde le bord de la coupe : ici, il est formé de segments. Ce n\'est pas un disque.'),
         2: ('Ellipse vue en perspective', 'C\'est ce qu\'on voit sur un dessin en perspective. En vraie grandeur, la coupe a la même forme que la base.' if juste == 1
             else 'Le bord de la coupe est formé de segments : ce n\'est pas une ellipse.'),
         3: ('Parallélogramme vu en perspective', 'Le dessin en perspective déforme les angles. En vraie grandeur, la coupe a quatre angles droits.' if juste == 0
             else 'Le bord de la coupe est arrondi : il n\'a pas de côtés droits.')}
    return qcm(f'{enonce}\n\nEn vraie grandeur, la section est :', FORMES, juste, {i: x for i, x in m.items() if i != juste}, list(variables), raison, H5, list(cond))


PAVE = [var('l', '4..9'), var('p', '3..7'), var('h', '3..8'), var('k', '1..2')]
P_COND = ['l != p', 'l != h', 'p != h']
FACES = {'ABCD': ('l', 'p', 'h'), 'ABFE': ('l', 'h', 'p'), 'BCGF': ('p', 'h', 'l')}
R_PAVE = ['Le plan est parallèle à une face du pavé. La section est superposable à cette face.', 'Une face de pavé droit est un rectangle : la section est un rectangle.']
R_PERP = ['Le plan est parallèle aux bases du cylindre. La section est superposable à une base.', 'La base d\'un cylindre est un disque : la section est un disque.']
R_PARA = ['Le plan est parallèle à l\'axe. Il coupe les deux bases suivant deux segments, et la surface du cylindre suivant deux segments de la longueur de la hauteur.',
          'Ces quatre segments forment des angles droits : la section est un rectangle.']


def dessin_pave(face, k='{{k}}'):
    return pave('{{l}}', '{{p}}', '{{h}}', face, k)


modele('O5a-pave', 'Reconnaître la forme d\'une section de pavé ou de cylindre : cas 1', 'Un pavé droit coupé parallèlement à une face.', '3-020', [
    forme(f'Le pavé droit $ABCDEFGH$ est coupé par un plan parallèle à la face ${f}$ du pavé.\n\n{dessin_pave(f)}', 0, R_PAVE, PAVE, P_COND) for f in FACES], delay=40)
CYL = [var('r', '3..5'), var('h', '6..10'), var('k', '2..4')]
modele('O5b-cylindre-perpendiculaire', 'Reconnaître la forme d\'une section de pavé ou de cylindre : cas 2', 'Un cylindre coupé perpendiculairement à son axe.', '3-020', [
    forme(f'Un cylindre est coupé par un plan perpendiculaire à son axe $(OO\')$ entre les deux bases.\n\n{cylindre("{{r}}", "{{h}}", "perpendiculaire {{k}}")}', 1, R_PERP, CYL),
    forme(f'Un cylindre est coupé par un plan parallèle à ses bases.\n\n{cylindre("{{r}}", "{{h}}", "perpendiculaire {{k}}")}', 1, R_PERP, CYL),
    forme('Un saucisson a la forme d\'un cylindre. On coupe une rondelle : la lame du couteau est perpendiculaire à l\'axe du saucisson.', 1, R_PERP)], delay=40)
modele('O5c-cylindre-parallele', 'Reconnaître la forme d\'une section de pavé ou de cylindre : cas 3', 'Un cylindre coupé parallèlement à son axe.', '3-020', [
    forme(f'Un cylindre est coupé par un plan parallèle à son axe $(OO\')$ sans passer par cet axe.\n\n{cylindre("{{r}}", "{{h}}", "parallele {{k}}")}', 0, R_PARA, [var('r', '3..5'), var('h', '4..9'), var('k', '1..2')]),
    forme(f'Un cylindre est coupé par un plan qui contient son axe tout entier.\n\n{cylindre("{{r}}", "{{h}}", "parallele 0")}', 0, R_PARA, CYL[:2]),
    forme('Une bûche a la forme d\'un cylindre. On la fend dans le sens de la longueur : le plan de coupe est parallèle à son axe.', 0, R_PARA)], delay=40)

# --- 6 : dimensions -----------------------------------------------------------------------------------------------------------------
H6 = 'À quelle partie du solide la section est-elle superposable ?'
DIMS = {'l': 'AB', 'p': 'BC', 'h': 'AE'}


def donnees_pave(face):
    return puces(*(f'$ {DIMS[x]}={{{{{x}}}}}~\\unit{{cm}}$'.replace('$ ', '$') for x in 'lph'))


def coupe_pave(face):
    return (f'Le pavé droit $ABCDEFGH$ est coupé par un plan parallèle à la face ${face}$ du pavé, à {cm("{{k}}")} de cette face. On donne :\n\n{donnees_pave(face)}\n\n{dessin_pave(face)}')


def dims_pave(face):
    u, v, autre = FACES[face]
    g, pt = f'max({u},{v})', f'min({u},{v})'
    ech = ('Longueurs échangées', 'Tu as échangé les deux dimensions : la longueur est le plus grand côté du rectangle.')
    face_ = ('Dimension d\'une autre face', f'Cette dimension n\'est pas celle de la face ${face}$ du pavé. La section est superposable à cette face.')
    dist = ('Distance du plan', 'C\'est la distance entre le plan et la face. Elle ne change pas les dimensions de la section.')
    return variation(f'{coupe_pave(face)}\n\nDonne les dimensions de la section, du plus grand côté au plus petit.\n\n{trou("Longueur")}\n\n{trou("Largeur")}', PAVE,
                     [exacte(g, [(pt, *ech), (autre, *face_), ('k', *dist)]), exacte(pt, [(g, *ech), (autre, *face_), ('k', *dist)])],
                     [f'La section est un rectangle superposable à la face ${face}$ du pavé.', f'Cette face a pour côtés {cm("{{" + u + "}}")} et {cm("{{" + v + "}}")} en vraie grandeur.',
                      'La distance entre le plan et la face ne change rien.'], H6, [*P_COND, 'k < min(l,min(p,h))'])


modele('O6a-pave', 'Donner les dimensions d\'une section de pavé ou de cylindre : cas 1', 'Un pavé droit.', '3-020', [dims_pave(f) for f in FACES], delay=60)
D2 = var('D', 'eval:2*r')
CONF = ('Rayon et diamètre confondus', 'Tu as confondu le rayon et le diamètre : le diamètre est le double du rayon.')
DISTB = ('Distance du plan', 'C\'est la distance entre le plan et la base. Elle ne change pas la taille de la section.')
HAUT = ('Hauteur du cylindre', 'C\'est la hauteur du cylindre. La section est superposable à une base : elle ne dépend pas de la hauteur.')


def disque(donne, cherche):
    """Rayon ou diamètre donné ; rayon ou diamètre demandé."""
    nom = {'r': 'rayon', 'D': 'diamètre'}
    faux = [('k', *DISTB), ('h', *HAUT)]
    if donne != cherche:
        faux.insert(0, (donne, *CONF))
    else:
        faux.insert(0, ('D' if cherche == 'r' else 'r', *CONF))
    return variation(f'Un cylindre a pour {nom[donne]} {cm("{{" + donne + "}}")} et pour hauteur {cm("{{h}}")}. On le coupe par un plan perpendiculaire à son axe, à {cm("{{k}}")} de la base.\n\n'
                     f'{cylindre("{{r}}", "{{h}}", "perpendiculaire {{k}}")}\n\nLa section est un disque. Donne son {nom[cherche]} en vraie grandeur.\n\n{trou(nom[cherche].capitalize())}',
                     [var('r', '3..8'), D2, var('h', '7..19'), var('k', '1..6')], [exacte(cherche, faux)],
                     ['La section est un disque superposable à la base du cylindre.', f'Elle a donc pour rayon {cm("{{r}}")} et pour diamètre {cm("{{D}}")} en vraie grandeur.'], H6,
                     ['k < h-1', 'h <= 3*r', *differents('r', 'D', 'k', 'h')])


modele('O6b-cylindre-perpendiculaire', 'Donner les dimensions d\'une section de pavé ou de cylindre : cas 2', 'Un cylindre coupé perpendiculairement à son axe.', '3-020', [
    disque('D', 'r'), disque('r', 'r'), disque('r', 'D')], delay=45)
H6C = 'Le plan passe par le centre de chaque base. Quelle longueur de la base voit-on sur la section ?'


def axial(donne):
    nom = {'r': 'rayon', 'D': 'diamètre'}[donne]
    large = [('r', *CONF), ('h', 'Dimensions échangées', 'Tu as échangé la hauteur et la largeur du rectangle.'), ('4*r', 'Doublé une fois de trop', 'Tu as doublé une fois de trop : la largeur est égale au diamètre, le double du rayon.')]
    haut = [('D', 'Dimensions échangées', 'Tu as échangé la hauteur et la largeur du rectangle.'), ('2*h', 'Hauteur doublée', 'La hauteur ne se double pas : la section a la même hauteur que le cylindre.')]
    return variation(f'Un cylindre a pour {nom} {cm("{{" + donne + "}}")} et pour hauteur {cm("{{h}}")}. On le coupe par un plan qui contient son axe.\n\n{cylindre("{{r}}", "{{h}}", "parallele 0")}\n\n'
                     f'La section est un rectangle. Donne ses dimensions.\n\n{trou("Hauteur")}\n\n{trou("Largeur")}', [var('r', '2..7'), D2, var('h', '5..15')], [exacte('h', haut), exacte('D', large)],
                     ['La hauteur du rectangle est celle du cylindre.', 'Le plan passe par le centre de chaque base : la largeur du rectangle est un diamètre de la base.',
                      (f'$$2\\times {{{{r}}}}={{{{D}}}}$$' if donne == 'r' else 'Le diamètre est donné : il n\'y a pas de calcul à faire.')], H6C, ['h <= 4*r', *differents('h', 'D', 'r', '4*r', '2*h')])


modele('O6c-cylindre-par-l-axe', 'Donner les dimensions d\'une section de pavé ou de cylindre : cas 3', 'Un cylindre coupé par un plan qui contient l\'axe.', '3-020', [axial('r'), axial('D')], level=2, delay=60)

# --- 7 : aire ------------------------------------------------------------------------------------------------------------------------
H7 = 'Quelle est la forme de la section, et quelles sont ses dimensions ? Calcule ensuite l\'aire de cette figure plane.'


def aire_pave(face):
    u, v, autre = FACES[face]
    return variation(f'{coupe_pave(face)}\n\nCalcule l\'aire de la section en vraie grandeur.\n\n{trou("Aire", "cm^2")}', PAVE,
                     [exacte(f'{u}*{v}', [(f'{u}*{autre}', 'Aire d\'une autre face', f'C\'est l\'aire d\'une autre face. La section est superposable à la face ${face}$ du pavé.'),
                                          ('l*p*h', 'Volume du pavé', 'C\'est le volume du pavé. La section est une figure plane : on demande son aire.'),
                                          (f'2*({u}+{v})', 'Périmètre', 'C\'est le périmètre de la section. Son aire est égale à la longueur multipliée par la largeur.')])],
                     [f'La section est un rectangle superposable à la face ${face}$ du pavé.', f'$${{{{{u}}}}}\\times {{{{{v}}}}}={E(f"{u}*{v}")}$$', f'L\'aire de la section est de {cm(E(f"{u}*{v}"), "cm^2")} en vraie grandeur.'],
                     H7, [*P_COND, 'k < min(l,min(p,h))', *differents(f'{u}*{v}', f'{u}*{autre}', 'l*p*h', f'2*({u}+{v})')])


modele('O7a-pave', 'Calculer l\'aire d\'une section de pavé ou de cylindre : cas 1', 'Un pavé droit.', '3-020', [aire_pave(f) for f in FACES], level=2, delay=75)


def aire_disque(donne, texte, unite='cm', figure=True):
    nom = {'r': 'rayon', 'D': 'diamètre'}[donne]
    x = '\\pi*r^2'
    faux = [('2*\\pi*r', 'Longueur du cercle', 'C\'est la longueur du cercle. L\'aire d\'un disque est égale à pi fois le carré du rayon.'),
            ('4*\\pi*r^2', 'Diamètre au carré', 'Tu as mis le diamètre au carré. L\'aire d\'un disque se calcule avec le rayon.') if donne == 'D' else
            ('2*\\pi*r^2', 'Doublé à tort', 'Tu as multiplié par deux à tort : l\'aire d\'un disque est égale à pi fois le carré du rayon.'),
            ('\\pi*r^2*h', 'Volume du cylindre', 'C\'est le volume du cylindre. La section est une figure plane : on demande son aire.')]
    return variation(f'{texte.format(nom=nom, val=cm("{{" + donne + "}}", unite), h=cm("{{h}}", unite))}\n\n' + (cylindre('{{r}}', '{{h}}', 'perpendiculaire {{k}}') + '\n\n' if figure else '')
                     + f'Calcule l\'aire de la section, arrondie au dixième.\n\n{trou("Aire", unite + "^2", True)}', [var('r', '2..9'), D2, var('h', '5..18'), var('k', '2..4')], [reponse(x, faux)],
                     [f'La section est un disque superposable à la base du cylindre : son rayon est de {cm("{{r}}", unite)} exactement.', 'L\'aire d\'un disque est égale à pi fois le carré de son rayon.',
                      f'$$\\pi\\times {{{{r}}}}^2\\approx {E(arrondi(x))}$$', f'L\'aire de la section est d\'environ {cm(E(arrondi(x)), unite + "^2")} au dixième près.'], H7, [*conditions(x, faux), *(['h <= 3*r'] if figure else [])])


modele('O7b-cylindre-perpendiculaire', 'Calculer l\'aire d\'une section de pavé ou de cylindre : cas 2', 'Un cylindre coupé perpendiculairement à son axe.', '3-020', [
    aire_disque('r', 'Un cylindre a pour {nom} {val} et pour hauteur {h}. On le coupe par un plan perpendiculaire à son axe.'),
    aire_disque('D', 'Un cylindre a pour {nom} {val} et pour hauteur {h}. On le coupe par un plan perpendiculaire à son axe.'),
    aire_disque('D', 'Un gâteau roulé a la forme d\'un cylindre de {nom} {val} et de longueur {h}. On coupe une tranche perpendiculairement à son axe.', figure=False)], level=2, delay=90)


def aire_axiale(donne, texte, figure=True):
    nom = {'r': 'rayon', 'D': 'diamètre'}[donne]
    faux = [('r*h', 'Rayon au lieu du diamètre', 'Tu as pris le rayon pour largeur. Le plan contient l\'axe : la largeur du rectangle est le diamètre de la base.'),
            ('4*r*h', 'Doublé une fois de trop', 'Tu as doublé une fois de trop : la largeur du rectangle est le diamètre de la base.'),
            ('2*(D+h)', 'Périmètre', 'C\'est le périmètre du rectangle. Son aire est égale à la hauteur multipliée par la largeur.')]
    return variation(f'{texte.format(nom=nom, val=cm("{{" + donne + "}}"), h=cm("{{h}}"))}\n\n' + (cylindre('{{r}}', '{{h}}', 'parallele 0') + '\n\n' if figure else '') + f'Calcule l\'aire de la section en vraie grandeur.\n\n{trou("Aire", "cm^2")}',
                     [var('r', '2..9'), D2, var('h', '5..16')], [exacte('D*h', faux)],
                     ['La section est un rectangle. Sa hauteur est celle du cylindre et sa largeur est le diamètre de la base.', *(['$$2\\times {{r}}={{D}}$$'] if donne == 'r' else []),
                      f'$${{{{D}}}}\\times {{{{h}}}}={E("D*h")}$$', f'L\'aire de la section est de {cm(E("D*h"), "cm^2")} en vraie grandeur.'], H7, ['h <= 4*r', *differents('D*h', 'r*h', '4*r*h', '2*(D+h)')])


modele('O7c-cylindre-par-l-axe', 'Calculer l\'aire d\'une section de pavé ou de cylindre : cas 3', 'Un cylindre coupé par un plan qui contient l\'axe.', '3-020', [
    aire_axiale('r', 'Un cylindre a pour {nom} {val} et pour hauteur {h}. On le coupe par un plan qui contient son axe.'),
    aire_axiale('D', 'Un cylindre a pour {nom} {val} et pour hauteur {h}. On le coupe par un plan qui contient son axe.'),
    aire_axiale('r', 'Une bougie a la forme d\'un cylindre de {nom} {val} et de hauteur {h}. On la coupe en deux moitiés par un plan qui contient son axe.', False)], level=2, delay=90)

# --- 8 : largeur d'une section parallèle à l'axe --------------------------------------------------------------------------------------
H8 = 'Regarde la base vue de dessus : le centre, le milieu de la corde et une extrémité forment un triangle rectangle.'
E8 = ['Le plan coupe la base suivant une corde, qui est la largeur du rectangle. On note $H$ le milieu de cette corde et $M$ une de ses extrémités.\n\n'
      + profil('{{R}}', '{{d}}', 'Base du cylindre vue de dessus : cercle de centre O, corde à la distance OH du centre, triangle OHM rectangle en H.')]


def pyth(r, d, resultat, environ=False):
    return [f'Le triangle $OHM$ est rectangle en $H$ et son hypoténuse $[OM]$ est un rayon.', f'$$HM^2=OM^2-OH^2={r}^2-{d}^2={E("R^2-d^2")}$$', resultat]


def largeur_entiere(texte, figure=True):
    faux = [('c', 'Demi-largeur', 'C\'est la moitié de la largeur. Le théorème de Pythagore donne la distance du milieu de la corde à son extrémité : il faut la doubler.'),
            ('2*R', 'Diamètre', 'C\'est le diamètre. La largeur est égale au diamètre seulement si le plan passe par l\'axe.'), ('2*(R-d)', 'Longueurs soustraites', 'On ne soustrait pas les longueurs : ce sont leurs carrés qui se soustraient, avec le théorème de Pythagore.')]
    return variation(f'{texte}\n\n' + (cylindre('{{R}}', '{{hh}}', 'parallele {{d}}') + '\n\n' if figure else '') + f'La section est un rectangle. Calcule sa largeur, c\'est-à-dire son côté dans la base.\n\n{trou("Largeur")}',
                     [*TRIPLET, C, var('hh', 'eval:R+4')], [exacte('2*c', faux)], [*E8, *pyth('{{R}}', '{{d}}', '$$HM=\\sqrt{' + E('R^2-d^2') + '}={{c}}$$'), 'La largeur est le double de cette longueur.', '$$2\\times {{c}}=' + E('2*c') + '$$'],
                     H8, [*T_COND, *differents('2*c', 'c', '2*R', '2*(R-d)')])


modele('O8a-rayon-donne', 'Calculer la largeur d\'une section parallèle à l\'axe d\'un cylindre : cas 1', 'Le rayon est donné, le résultat est entier.', '3-020', [
    largeur_entiere(f'Un cylindre a pour rayon {cm("{{R}}")}. On le coupe par un plan parallèle à son axe, à {cm("{{d}}")} de cet axe.'),
    largeur_entiere(f'Une bûche a la forme d\'un cylindre de rayon {cm("{{R}}")}. On la scie parallèlement à son axe, à {cm("{{d}}")} de cet axe.')], level=3, delay=120)


def largeur_arrondie(texte):
    x = '2*sqrt(R^2-d^2)'
    faux = [('sqrt(R^2-d^2)', 'Demi-largeur', 'C\'est la moitié de la largeur. Le théorème de Pythagore donne la distance du milieu de la corde à son extrémité : il faut la doubler.'),
            ('2*sqrt(D^2-d^2)', 'Diamètre au lieu du rayon', 'Tu as pris le diamètre pour hypoténuse. L\'hypoténuse du triangle rectangle est un rayon.'),
            ('2*sqrt(R^2+d^2)', 'Carrés ajoutés', 'Le rayon est l\'hypoténuse du triangle rectangle : on soustrait les carrés, on ne les ajoute pas.')]
    return variation(f'{texte}\n\nLa section est un rectangle. Calcule sa largeur, c\'est-à-dire son côté dans la base, arrondie au dixième. Tu peux faire un schéma de la base.\n\n{trou("Largeur", environ=True)}',
                     [var('R', '4..15'), var('D', 'eval:2*R'), var('d', '2..12')], [reponse(x, faux)],
                     [f'Le rayon est la moitié du diamètre : il mesure {cm("{{R}}")} exactement.', *E8, *pyth('{{R}}', '{{d}}', 'La largeur est le double de la longueur $HM$ trouvée.'), f'$$2\\times\\sqrt{{{E("R^2-d^2")}}}\\approx {E(arrondi(x))}$$'],
                     H8, ['d < R-1', *conditions(x, faux)])


modele('O8b-diametre-donne', 'Calculer la largeur d\'une section parallèle à l\'axe d\'un cylindre : cas 2', 'Le diamètre est donné, sans figure.', '3-020', [
    largeur_arrondie(f'Un cylindre a pour diamètre {cm("{{D}}")}. On le coupe par un plan parallèle à son axe, à {cm("{{d}}")} de cet axe.'),
    largeur_arrondie(f'Un fromage a la forme d\'un cylindre de diamètre {cm("{{D}}")}. On le coupe par un plan parallèle à son axe, à {cm("{{d}}")} de cet axe.')], level=3, delay=150)
