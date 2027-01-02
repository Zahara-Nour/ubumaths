"""Écrit les 8 modèles neufs du groupe « Reconnaître une sphère et une boule » (objectifs 1 à 4).

Usage : python3 docs/wip/questions/objectifs-3e-espace/g1.py scripts/questions/3-objectifs-espace-sphere
"""
import sys

from espace3 import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], PROP, G))

# --- 1 : sphère ou boule -----------------------------------------------------------------------------------------------
SB = ['une sphère', 'une boule']
H1 = 'Demande-toi si l\'intérieur compte : la sphère est seulement la surface, la boule est pleine.'
PLEIN = 'La boule est pleine : elle contient la surface et tout l\'intérieur. Ici, il n\'y a que la surface.'
CREUX = 'La sphère est seulement la surface. Ici, l\'intérieur compte aussi.'


def sb(enonce, juste, raison, variables=()):
    faux = 1 - juste
    return qcm(enonce, SB, juste, {faux: (f'{SB[faux].split()[1].capitalize()} à tort', PLEIN if faux else CREUX)}, list(variables), [raison], H1)


modele('O1a-objets', 'Distinguer une sphère d\'une boule : cas 1', 'Des objets de la vie courante.', '3-018', [
    sb('Une bulle de savon est une pellicule très fine, avec de l\'air à l\'intérieur. La pellicule de savon a la forme suivante :', 0, 'La pellicule est une surface : l\'intérieur n\'en fait pas partie. C\'est une sphère.'),
    sb('Une bille d\'acier est remplie de métal jusqu\'à son centre. Cette bille a la forme suivante :', 1, 'La bille est pleine : sa surface et son intérieur sont en acier. C\'est une boule.'),
    sb('Une balle de ping-pong est une coque très fine en plastique, vide à l\'intérieur. Cette coque a la forme suivante :', 0, 'La coque est une surface très fine, sans l\'intérieur. C\'est une sphère.'),
    sb('On mange une orange bien ronde avec toute sa pulpe. L\'orange entière a la forme suivante :', 1, 'L\'orange entière contient sa surface et tout ce qui est à l\'intérieur. C\'est une boule.'),
    sb('Un ballon de baudruche bien rond est gonflé. La peau du ballon a la forme suivante :', 0, 'La peau du ballon est une surface : l\'air à l\'intérieur n\'en fait pas partie. C\'est une sphère.'),
    sb('Un glacier sert de la glace bien tassée avec une cuillère ronde. La portion de glace a la forme suivante :', 1, 'La portion est pleine de glace jusqu\'au centre. C\'est une boule.')], delay=30)
RAY = [var('r', '2..12')]
EXACT, MOINS = 'Tous ces points sont à la même distance du centre : ils forment une surface. C\'est une sphère.', 'Les points plus proches du centre sont pris aussi : l\'intérieur est compris. C\'est une boule.'
modele('O1b-ensembles-de-points', 'Distinguer une sphère d\'une boule : cas 2', 'Un ensemble de points décrit par la distance au centre.', '3-018', [
    sb(f'$O$ est un point de l\'espace. Tous les points situés à exactement {cm("{{r}}")} du point $O$ forment :', 0, EXACT, RAY),
    sb(f'$O$ est un point de l\'espace. Tous les points situés à {cm("{{r}}")} ou moins du point $O$ forment :', 1, MOINS, RAY),
    sb('$O$ est un point de l\'espace. Tous les points $M$ tels que $OM={{r}}~\\unit{cm}$ forment :', 0, EXACT, RAY),
    sb('$O$ est un point de l\'espace. Tous les points $M$ tels que $OM\\leqslant {{r}}~\\unit{cm}$ forment :', 1, MOINS, RAY)], delay=40)

# --- 2 : position d'un point -------------------------------------------------------------------------------------------------
POS = ['à l\'intérieur de la sphère', 'sur la sphère', 'à l\'extérieur de la sphère']
H2 = 'Compare la distance du point au centre avec le rayon. Vérifie que les deux longueurs ont la même unité.'
SIGNE = ['<', '=', '>']
MOT = ['plus petite que le rayon', 'égale au rayon', 'plus grande que le rayon']


def position(donnee, om, juste, variables, cond, avant=(), messages=None, rayon='{{r}}', om_cm=None):
    defaut = {0: ('À l\'intérieur à tort', 'Le point est à l\'intérieur quand sa distance au centre est plus petite que le rayon. Ce n\'est pas le cas ici.'),
              1: ('Sur la sphère à tort', 'Le point est sur la sphère quand sa distance au centre est égale au rayon. Ce n\'est pas le cas ici.'),
              2: ('À l\'extérieur à tort', 'Le point est à l\'extérieur quand sa distance au centre est plus grande que le rayon. Ce n\'est pas le cas ici.')}
    defaut.update(messages or {})
    return qcm(f'Une sphère de centre $O$ a pour {donnee}. Le point $M$ est à {om} du centre $O$.\n\nLe point $M$ est :', POS, juste, {i: m for i, m in defaut.items() if i != juste}, variables,
               [*avant, f'On compare la distance au rayon :\n\n$${om_cm or "{{d}}"} {SIGNE[juste]} {rayon}$$', f'La distance du point $M$ au centre est {MOT[juste]} : il est {POS[juste]}.'], H2, cond)


R_ = [var('r', '4..15'), var('k', '3..25')]
UNITE = {2: ('Unités oubliées', 'Les deux longueurs ne sont pas dans la même unité. Convertis-les avant de comparer.')}
modele('O2a-rayon-donne', 'Situer un point par rapport à une sphère : cas 1', 'Le rayon est donné.', '3-018', [
    position('rayon ' + cm('{{r}}'), cm('{{d}}'), 0, [*R_, var('d', 'eval:r-k/10')], ['d > 0.5']),
    position('rayon ' + cm('{{r}}'), cm('{{d}}'), 2, [*R_, var('d', 'eval:r+k/10')], []),
    position('rayon ' + cm('{{r}}'), cm('{{m}}', 'mm'), 1, [R_[0], var('m', 'eval:10*r')], [], [f'On met les longueurs dans la même unité : {cm("{{m}}", "mm")} font {cm("{{r}}")} exactement.'], UNITE, om_cm='{{r}}'),
    position('rayon ' + cm('{{r}}'), cm('{{m}}', 'mm'), 0, [*R_, var('d', 'eval:r-k/10'), var('m', 'eval:10*r-k')], ['d > 0.5'], [f'On met les longueurs dans la même unité : {cm("{{m}}", "mm")} font {cm("{{d}}")} exactement.'], UNITE)], delay=45)
DIA = {0: ('Comparaison avec le diamètre', 'Tu as comparé la distance au diamètre. Il faut la comparer au rayon, la moitié du diamètre.')}
MOITIE = ['Le rayon est la moitié du diamètre :\n\n$${{D}}\\div 2={{r}}$$']
D_ = [var('r', '4..15'), var('D', 'eval:2*r'), var('k', '3..25')]
modele('O2b-diametre-donne', 'Situer un point par rapport à une sphère : cas 2', 'Le diamètre est donné.', '3-018', [
    position('diamètre ' + cm('{{D}}'), cm('{{d}}'), 2, [*D_, var('d', 'eval:r+k/10')], ['d < D-1'], MOITIE, DIA),
    position('diamètre ' + cm('{{D}}'), cm('{{r}}'), 1, D_[:2], [], MOITIE, DIA, om_cm='{{r}}'),
    position('diamètre ' + cm('{{D}}'), cm('{{d}}'), 0, [*D_, var('d', 'eval:r-k/10')], ['d > 0.5'], MOITIE),
    position('diamètre ' + cm('{{D}}'), cm('{{D}}'), 2, D_[:2], [], MOITIE, {1: ('Comparaison avec le diamètre', DIA[0][1])}, om_cm='{{D}}')], delay=45)

# --- 3 : rayon, diamètre, grand cercle ------------------------------------------------------------------------------------------
SEG = ['un rayon de la sphère', 'un diamètre de la sphère', 'ni l\'un ni l\'autre']
H3 = 'Un rayon joint le centre à un point de la sphère. Un diamètre joint deux points de la sphère en passant par le centre.'
M3 = {0: ('Rayon à tort', 'Un rayon joint le centre à un point de la sphère. Regarde les deux extrémités du segment.'),
      1: ('Diamètre à tort', 'Un diamètre joint deux points de la sphère et il passe par le centre. Vérifie ces deux conditions.'),
      2: ('Ni l\'un ni l\'autre à tort', 'Regarde les extrémités du segment : où sont-elles, et le segment passe-t-il par le centre ?')}


def segment(enonce, nom, juste, raison, variables=()):
    return qcm(f'{enonce}\n\nLe segment $[{nom}]$ est :', SEG, juste, {i: m for i, m in M3.items() if i != juste}, list(variables), [raison], H3)


AB = 'Les points $A$ et $B$ sont sur une sphère de centre $O$'
L = [var('r', '3..12'), var('D', 'eval:2*r')]
modele('O3a-segment', 'Reconnaître un rayon, un diamètre et un grand cercle : cas 1', 'Un segment.', '3-019', [
    segment(f'{AB}. Le point $O$ est le milieu du segment $[AB]$.', 'AB', 1, 'Le segment joint deux points de la sphère et il passe par le centre : c\'est un diamètre.'),
    segment(f'{AB} et $O$ n\'est pas sur le segment $[AB]$.', 'AB', 2, 'Le segment joint deux points de la sphère, mais il ne passe pas par le centre : ce n\'est pas un diamètre. Aucune extrémité n\'est le centre : ce n\'est pas un rayon.'),
    segment('Le point $A$ est sur une sphère de centre $O$.', 'OA', 0, 'Le segment joint le centre à un point de la sphère : c\'est un rayon.'),
    segment(f'{AB} et de rayon {cm("{{r}}")}. On donne $AB={{{{D}}}}~\\unit{{cm}}$.', 'AB', 1, 'La longueur $AB$ est le double du rayon : le segment passe par le centre, c\'est un diamètre.', L),
    segment(f'{AB} et de rayon {cm("{{r}}")}. On donne $AB={{{{r}}}}~\\unit{{cm}}$.', 'AB', 2, 'Le segment a la même longueur qu\'un rayon, mais aucune de ses extrémités n\'est le centre : ce n\'est pas un rayon. Il est trop court pour être un diamètre.', L[:1]),
    segment('Le point $M$ est à l\'intérieur d\'une sphère de centre $O$.', 'OM', 2, 'Le point $M$ n\'est pas sur la sphère : le segment s\'arrête avant la surface. Ce n\'est ni un rayon ni un diamètre.')], delay=45)
GC = ['un grand cercle', 'un cercle qui n\'est pas un grand cercle']
H3B = 'Un grand cercle a le même centre et le même rayon que la sphère.'


def cercle(enonce, juste, raison, variables=()):
    m = ('Grand cercle à tort', 'Tous les cercles tracés sur une sphère ne sont pas des grands cercles. Compare son centre ou son rayon avec ceux de la sphère.') if juste else \
        ('Grand cercle non reconnu', 'Ce cercle a le même centre et le même rayon que la sphère : c\'est un grand cercle.')
    return qcm(f'{enonce}\n\nCe cercle est :', GC, juste, {1 - juste: m}, list(variables), [raison], H3B)


modele('O3b-cercle', 'Reconnaître un rayon, un diamètre et un grand cercle : cas 2', 'Un cercle tracé sur la sphère.', '3-019', [
    cercle(f'Un plan passe par le centre $O$ d\'une sphère. Il la coupe suivant un cercle.\n\n{boule(3, 0)}', 0, 'Le centre du cercle est celui de la sphère : c\'est un grand cercle.'),
    cercle(f'Un plan coupe une sphère de centre $O$ sans passer par ce centre. La section est un cercle.\n\n{boule(3, "1.4")}', 1, 'Le centre du cercle n\'est pas celui de la sphère : ce n\'est pas un grand cercle. Il est plus petit.'),
    cercle(f'Une sphère a pour rayon {cm("{{r}}")}. On trace sur cette sphère un cercle de diamètre {cm("{{D}}")} exactement.', 0, 'Le rayon du cercle est la moitié de {{D}}, donc {{r}} : c\'est aussi le rayon de la sphère. C\'est un grand cercle.', L),
    cercle(f'Une sphère a pour rayon {cm("{{D}}")}. On trace sur cette sphère un cercle de diamètre {cm("{{D}}")} exactement.', 1, 'Le rayon du cercle est la moitié de {{D}}, donc {{r}} : il est plus petit que le rayon de la sphère. Ce n\'est pas un grand cercle.', L),
    cercle('La Terre ressemble à une sphère. On trace l\'équateur à sa surface.', 0, 'Le plan de l\'équateur passe par le centre de la Terre : c\'est un grand cercle.'),
    cercle('La Terre ressemble à une sphère. On trace à sa surface le cercle polaire arctique, qui entoure le pôle Nord.', 1,
           'Le centre de ce cercle est sur l\'axe des pôles, mais ce n\'est pas le centre de la Terre : ce n\'est pas un grand cercle.')], delay=45)

# --- 4 : longueur d'un grand cercle ----------------------------------------------------------------------------------------------
H4 = 'Un grand cercle a le même rayon que la sphère. Comment calcule-t-on la longueur d\'un cercle ?'
AIRE = ('Aire du disque', 'Tu as calculé l\'aire du disque. On demande la longueur du cercle : deux fois pi fois le rayon.')
DEMI = ('Demi-cercle', 'C\'est la longueur d\'un demi-cercle. La longueur d\'un cercle est égale à pi fois son diamètre.')


def grand(texte, diam, unite, variables):
    x = '2*\\pi*r'
    faux = [('\\pi*r', *DEMI), ('\\pi*r^2', *AIRE),
            ('4*\\pi*r', 'Diamètre pris pour le rayon' if diam else 'Doublé deux fois', 'Tu as doublé une fois de trop. La longueur est égale à pi fois le diamètre, ou à deux fois pi fois le rayon.')]
    calcul = '\\pi\\times {{D}}' if diam else '2\\times\\pi\\times {{r}}'
    return variation(f'{texte}\n\nCalcule la longueur d\'un grand cercle de cette sphère, arrondie au dixième.\n\n{trou("Longueur", unite, True)}', variables, [reponse(x, faux)],
                     [f'Un grand cercle a le même {"diamètre" if diam else "rayon"} que la sphère.', 'La longueur d\'un cercle est égale à ' + ('pi fois son diamètre.' if diam else 'deux fois pi fois son rayon.'),
                      f'$${calcul}\\approx {E(arrondi(x))}$$', f'La longueur d\'un grand cercle est d\'environ {cm(E(arrondi(x)), unite)} au dixième près.'], H4, conditions(x, faux))


modele('O4a-rayon-donne', 'Calculer la longueur d\'un grand cercle : cas 1', 'Le rayon est donné.', '3-019', [
    grand(f'Une sphère a pour rayon {cm("{{r}}")} exactement.', False, 'cm', [var('r', '3..25')]),
    grand(f'Un globe terrestre est une sphère de rayon {cm("{{r}}")} exactement.', False, 'cm', [var('n', '20..60'), var('r', 'eval:n/4')]),
    grand(f'La coque d\'un planétarium est une sphère de rayon {cm("{{r}}", "m")} exactement.', False, 'm', [var('r', '5..20')])], delay=75)
modele('O4b-diametre-donne', 'Calculer la longueur d\'un grand cercle : cas 2', 'Le diamètre est donné.', '3-019', [
    grand(f'Une sphère a pour diamètre {cm("{{D}}")} exactement.', True, 'cm', [var('D', '5..40'), var('r', 'eval:D/2')]),
    grand(f'Un ballon de basket est une sphère de diamètre {cm("{{D}}")} exactement.', True, 'cm', [var('n', '230..246'), var('D', 'eval:n/10'), var('r', 'eval:D/2')]),
    grand(f'Un réservoir de gaz a la forme d\'une sphère de diamètre {cm("{{D}}", "m")} exactement.', True, 'm', [var('D', '9..35'), var('r', 'eval:D/2')])], delay=75)
