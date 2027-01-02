"""Écrit les 9 modèles neufs du groupe « Calculer le volume d'une boule » (objectifs 13 à 16).

Usage : python3 docs/wip/questions/objectifs-3e-espace/g4.py scripts/questions/3-objectifs-espace-volume-boule
Aucune réponse n'atteint 100 000 : au-delà, le juge demande des espaces entre les groupes de chiffres.
"""
import sys

from espace3 import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], VOL, G))
QT = '\\dfrac{4}{3}\\times\\pi\\times '
BOULE = 'Le volume d\'une boule est égal à quatre tiers de pi fois le cube du rayon.'
MOITIE = 'Le rayon est la moitié du diamètre :\n\n$${{D}}\\div 2={{r}}$$'
H = 'Un volume se calcule avec le rayon au cube. As-tu le rayon ou le diamètre ?'
SANS43 = ('Quatre tiers oublié', 'Tu as oublié de multiplier par quatre tiers : le volume d\'une boule est égal à quatre tiers de pi fois le cube du rayon.')
CARRE = ('Rayon au carré', 'Tu as mis le rayon au carré. Un volume se calcule avec le rayon au cube.')
CUBE_D = ('Diamètre au cube', 'Tu as mis le diamètre au cube. La formule utilise le rayon, la moitié du diamètre.')
D = var('D', 'eval:2*r')


def donnee(donne, unite='cm'):
    return f'{"rayon" if donne == "r" else "diamètre"} {cm("{{" + donne + "}}", unite)}'


# --- 13 : volume d'une boule -----------------------------------------------------------------------------------------------------


def exact(valeurs, texte, entier):
    x = '4*r^3/3'
    faux = [('r^3', *SANS43), ('4*r^2/3', *CARRE), ('4*r^3', 'Division par trois oubliée', 'Tu as oublié de diviser par trois : le volume d\'une boule est égal à quatre tiers de pi fois le cube du rayon.')]
    fin = f'$$\\dfrac{{4\\times {E("r^3")}}}{{3}}\\times\\pi={E(x) if entier else q(E("4*r^3"), "3")}\\pi$$'
    return variation(f'{texte}\n\nCalcule le volume de cette boule. Donne la valeur exacte, avec $\\pi$ dans la réponse.\n\n{trou("Volume", "cm^3")}', [var('r', valeurs)], [en_pi(x, faux)],
                     [BOULE, f'$${QT}{{{{r}}}}^3={QT}{E("r^3")}$$', fin] + ([] if entier else ['Cette fraction est irréductible : on la garde pour avoir la valeur exacte.']), H, differents(x, *(f[0] for f in faux)))


modele('O13a-rayon-valeur-exacte', 'Calculer le volume d\'une boule : cas 1', 'Le rayon est donné, valeur exacte.', '3-021', [
    exact('3|6|9|12', f'Une boule a pour {donnee("r")} exactement.', True), exact('2|4|5|7|8|10', f'Une boule a pour {donnee("r")} exactement.', False)], delay=90, options={'constraints': {'form': 'off', 'spaces': 'off', 'products': 'off'}})  # « π × 32/3 » est juste : aucune forme n'est demandée


def arrondi_diametre(texte, d, unite='cm'):
    x = '4*\\pi*r^3/3'
    faux = [('4*\\pi*D^3/3', *CUBE_D), ('\\pi*r^3', *SANS43), ('4*\\pi*r^2/3', *CARRE)]
    return variation(f'{texte}\n\nCalcule le volume de cette boule, arrondi à l\'unité.\n\n{trou("Volume", unite + "^3", True)}', [var('D', d), var('r', 'eval:D/2')], [reponse(x, faux, 0)],
                     [MOITIE, BOULE, f'$${QT}{{{{r}}}}^3\\approx {E(arrondi(x, 0))}$$', f'Le volume de la boule est d\'environ {cm(E(arrondi(x, 0)), unite + "^3")} à l\'unité près.'], H, conditions(x, faux, 0))


modele('O13b-diametre-arrondi', 'Calculer le volume d\'une boule : cas 2', 'Le diamètre est donné, résultat arrondi.', '3-021', [
    arrondi_diametre(f'Une boule a pour {donnee("D")} exactement.', '5..20'), arrondi_diametre(f'Une orange ressemble à une boule de {donnee("D")} environ.', '6..10'),
    arrondi_diametre(f'Une perle en verre est une boule de {donnee("D", "mm")} exactement.', '5..18', 'mm')], delay=90)

# --- 14 : demi-boule, solide composé --------------------------------------------------------------------------------------------------
H14A = 'Calcule d\'abord le volume de la boule entière. Quelle partie de cette boule le solide occupe-t-il ?'
ENTIERE = ('Boule entière', 'C\'est le volume de la boule entière. Il faut en prendre la moitié.')
RMOITIE = ('Rayon divisé par deux', 'Tu as divisé le rayon par deux. C\'est le volume de la boule qu\'il faut diviser par deux.')


def demi(texte, donne, valeurs, unite='cm'):
    x = '2*\\pi*r^3/3'
    faux = [('4*\\pi*r^3/3', *ENTIERE), ('\\pi*r^3/6', *RMOITIE), ('16*\\pi*r^3/3', *CUBE_D) if donne == 'D' else ('2*\\pi*r^2/3', *CARRE)]
    return variation(f'{texte}\n\nCalcule le volume de cette demi-boule, arrondi à l\'unité.\n\n{trou("Volume", unite + "^3", True)}', [var('r', valeurs), D], [reponse(x, faux, 0)],
                     [*([MOITIE] if donne == 'D' else []), 'Une demi-boule a la moitié du volume de la boule entière.', f'$${QT}{{{{r}}}}^3\\div 2\\approx {E(arrondi(x, 0))}$$',
                      f'Le volume de la demi-boule est d\'environ {cm(E(arrondi(x, 0)), unite + "^3")} à l\'unité près.'], H14A, conditions(x, faux, 0))


modele('O14a-demi-boule', 'Calculer un volume avec une demi-boule : cas 1', 'Une demi-boule seule.', '3-021', [
    demi(f'Un bol a la forme d\'une demi-boule de {donnee("r")} exactement.', 'r', '4..12'), demi(f'Un igloo a la forme d\'une demi-boule de {donnee("D", "m")} exactement.', 'D', '2..6', 'm'),
    demi(f'Un moule à gâteau a la forme d\'une demi-boule de {donnee("D")} exactement.', 'D', '3..11')], delay=100)
H14B = 'Coupe le solide en deux morceaux dont tu connais les formules, puis ajoute leurs volumes.'


def compose(texte, cone, r, h, unite='cm'):
    autre = '\\pi*r^2*h/3' if cone else '\\pi*r^2*h'
    nom = 'cône' if cone else 'cylindre'
    x = f'{autre}+2*\\pi*r^3/3'
    faux = [(f'{autre}+4*\\pi*r^3/3', 'Boule entière', 'Tu as ajouté une boule entière. Le solide n\'en contient que la moitié.'), (autre, 'Demi-boule oubliée', f'C\'est le volume du {nom} seul. Il faut ajouter celui de la demi-boule.'),
            (f'2*\\pi*r^3/3', f'{nom.capitalize()} oublié', f'C\'est le volume de la demi-boule seule. Il faut ajouter celui du {nom}.')]
    if cone:
        faux.append(('\\pi*r^2*h+2*\\pi*r^3/3', 'Division par trois oubliée', 'Tu as calculé le volume d\'un cylindre. Celui du cône est trois fois plus petit.'))
    formule = f'$${q("1", "3") + chr(92) + "times" if cone else ""}\\pi\\times {{{{r}}}}^2\\times {{{{h}}}}\\approx {E(arrondi(autre))}$$'
    return variation(f'{texte}\n\nCalcule le volume total, arrondi à l\'unité.\n\n{trou("Volume", unite + "^3", True)}', [var('r', r), var('h', h)], [reponse(x, faux, 0)],
                     [f'Le solide est formé d\'un {nom} et d\'une demi-boule de même rayon. Volume du {nom} :\n\n{formule}', f'Volume de la demi-boule, la moitié de celui de la boule :\n\n$${QT}{{{{r}}}}^3\\div 2\\approx {E(arrondi("2*" + chr(92) + "pi*r^3/3"))}$$',
                      f'On ajoute les deux volumes avec leurs valeurs exactes : le total est d\'environ {cm(E(arrondi(x, 0)), unite + "^3")} à l\'unité près.'], H14B, conditions(x, faux, 0))


modele('O14b-solide-compose', 'Calculer un volume avec une demi-boule : cas 2', 'Un cylindre ou un cône surmonté d\'une demi-boule.', '3-021', [
    compose(f'Un silo à grains est formé d\'un cylindre de rayon {cm("{{r}}", "m")} et de hauteur {cm("{{h}}", "m")}. Il est surmonté d\'une demi-boule de même rayon.', False, '2..5', '6..15', 'm'),
    compose(f'Une glace remplit un cône de rayon {cm("{{r}}")} et de hauteur {cm("{{h}}")}. Elle dépasse du cône en formant une demi-boule de même rayon.', True, '2..5', '8..14'),
    compose(f'Un bouchon de carafe est formé d\'un cylindre de rayon {cm("{{r}}")} et de hauteur {cm("{{h}}")}. Il est surmonté d\'une demi-boule de même rayon.', False, '2..4', '3..8')], level=2, delay=150)

# --- 15 : en litres ------------------------------------------------------------------------------------------------------------------------
H15 = 'Calcule d\'abord le volume avec la formule. Combien de litres contient un cube de dix centimètres de côté ? et un cube d\'un mètre de côté ?'


def faux_exact(valeur, d):
    return E(arrondi(valeur, d))


def litres_cm(texte, donne, r):
    x = '4*\\pi*r^3/3000'
    faux = [('4*\\pi*r^3/300', 'Divisé par 100', 'Un litre contient 1000 centimètres cubes, pas 100. Il faut diviser par 1000.'), ('4*\\pi*r^3/3', 'Conversion oubliée', 'C\'est le volume en centimètres cubes. Il reste à le convertir en litres.'),
            ('32*\\pi*r^3/3000', *CUBE_D) if donne == 'D' else ('\\pi*r^3/1000', *SANS43)]
    return variation(f'{texte}\n\nCalcule son volume en litres, arrondi au dixième.\n\n{trou("Volume", "L", True)}', [var('r', r), D], [reponse(x, faux)],
                     [*([MOITIE] if donne == 'D' else []), f'On calcule d\'abord le volume en centimètres cubes :\n\n$${QT}{{{{r}}}}^3\\approx {E(arrondi("4*" + chr(92) + "pi*r^3/3", 0))}$$', 'Un litre contient 1000 centimètres cubes : on divise par 1000.',
                      f'Le volume est d\'environ {cm(E(arrondi(x)), "L")} au dixième près.'], H15, conditions(x, faux))


modele('O15a-centimetres', 'Calculer un volume de boule en litres : cas 1', 'La longueur est en centimètres.', '3-021', [
    litres_cm(f'Un ballon a la forme d\'une boule de {donnee("r")} exactement.', 'r', '9..20'), litres_cm(f'Un aquarium a la forme d\'une boule de {donnee("D")} exactement.', 'D', '10..25')], level=2, delay=120)


def litres_m(texte, donne, n):
    x = '4000*\\pi*r^3/3'
    faux = [('400*\\pi*r^3/3', 'Multiplié par 100', 'Un mètre cube contient 1000 litres, pas 100. Il faut multiplier par 1000.'), ('32000*\\pi*r^3/3', *CUBE_D) if donne == 'D' else ('1000*\\pi*r^3', *SANS43)]
    c = reponse(x, faux, 0)
    c['expectedErrors'].append(err(faux_exact('4*\\pi*r^3/3', 1), 'Conversion oubliée', 'C\'est le volume en mètres cubes. Il reste à le convertir en litres.'))
    return variation(f'{texte}\n\nCalcule son volume en litres, arrondi à l\'unité.\n\n{trou("Volume", "L", True)}', [var('n', n), var('r', 'eval:n/10'), D], [c],
                     [*([MOITIE] if donne == 'D' else []), f'On calcule d\'abord le volume en mètres cubes :\n\n$${QT}{{{{r}}}}^3\\approx {E("round(10000*4*" + chr(92) + "pi*r^3/3)/10000")}$$', 'Un mètre cube contient 1000 litres : on multiplie par 1000 sans arrondir avant.',
                      f'Le volume est d\'environ {cm(E(arrondi(x, 0)), "L")} à l\'unité près.'], H15, ['mod(n,10) != 0', *conditions(x, faux, 0)])


modele('O15b-metres', 'Calculer un volume de boule en litres : cas 2', 'La longueur est en mètres.', '3-021', [
    litres_m(f'Une cuve a la forme d\'une boule de {donnee("r", "m")} exactement.', 'r', '4..14'), litres_m(f'Un réservoir a la forme d\'une boule de {donnee("D", "m")} exactement.', 'D', '4..13')], level=2, delay=120)

# --- 16 : problèmes ---------------------------------------------------------------------------------------------------------------------------
H16A = 'Le métal garde le même volume. Combien de fois le volume d\'une bille tient-il dans celui du bloc ?'


def billes(texte, bloc_v, calcul, variables, donne):
    quotient = f'3*{bloc_v}/(4*\\pi*r^3)'
    x = f'floor({quotient})'
    faux = [(f'floor({quotient})+1', 'Arrondi au-dessus', 'Il ne reste pas assez de métal pour une bille de plus. On garde seulement les billes entières.'), (f'floor({bloc_v}/(\\pi*r^3))', *SANS43),
            (f'floor({quotient}/8)', *CUBE_D) if donne == 'D' else (f'floor(3*{bloc_v}/(4*\\pi*r^2))', *CARRE)]
    return variation(f'{texte} On fond tout le métal pour fabriquer des billes pleines de {donnee(donne)} chacune.\n\nCalcule le nombre de billes entières qu\'on peut fabriquer.\n\nNombre de billes $= ?$', variables, [exacte(x, faux)],
                     [*([MOITIE] if donne == 'D' else []), f'Volume du bloc de métal, en centimètres cubes :\n\n{calcul}', f'Volume d\'une bille, en centimètres cubes :\n\n$${QT}{{{{r}}}}^3\\approx {E("round(100*4*" + chr(92) + "pi*r^3/3)/100")}$$',
                      f'On divise le volume du bloc par celui d\'une bille : on trouve environ ${E(f"round(100*{quotient})/100")}$ billes.', f'On ne garde que les billes entières : on peut en fabriquer {E(x)} au plus.'], H16A,
                     [f'{quotient}-floor({quotient}) > 0.1', f'{quotient}-floor({quotient}) < 0.95', f'{quotient} > 9', f'{quotient} < 900', *differents(x, *(f[0] for f in faux))])


modele('O16a-nombre-de-billes', 'Résoudre un problème avec le volume d\'une boule : cas 1', 'Le nombre de billes fabriquées avec un bloc de métal.', '3-021', [
    billes(f'Un bloc de métal est un cube de côté {cm("{{a}}")} exactement.', 'a^3', '$${{a}}^3=' + E('a^3') + '$$', [var('a', '6..15'), var('r', '1|1.5|2|2.5')], 'r'),
    billes(f'Un lingot de métal est un pavé droit de {cm("{{a}}")} sur {cm("{{b}}")} sur {cm("{{c}}")} exactement.', 'a*b*c', '$${{a}}\\times {{b}}\\times {{c}}=' + E('a*b*c') + '$$',
           [var('a', '12..25'), var('b', '6..11'), var('c', '3..5'), var('D', '2|3|4'), var('r', 'eval:D/2')], 'D')], level=3, delay=180)
H16B = 'Calcule d\'abord le volume. Si chaque centimètre cube a la même masse, comment trouver la masse totale ?'


def masse(texte, rho, donne, r):
    x = '4*\\pi*r^3/3*m'
    faux = [('4*\\pi*r^3/3', 'Volume au lieu de la masse', 'C\'est le volume de la boule. Il reste à calculer sa masse.'), ('4*\\pi*r^3/(3*m)', 'Division au lieu de multiplication', 'Chaque centimètre cube a la même masse : on multiplie le volume par cette masse, on ne divise pas.'),
            ('32*\\pi*r^3/3*m', *CUBE_D) if donne == 'D' else ('\\pi*r^3*m', *SANS43)]
    return variation(f'{texte}\n\nCalcule la masse de cette boule, arrondie au gramme.\n\n{trou("Masse", "g", True)}', [var('r', r), D, var('m', rho)], [reponse(x, faux, 0)],
                     [*([MOITIE] if donne == 'D' else []), f'Volume de la boule, en centimètres cubes :\n\n$${QT}{{{{r}}}}^3\\approx {E("round(100*4*" + chr(92) + "pi*r^3/3)/100")}$$', 'On multiplie le volume par la masse d\'un centimètre cube, sans arrondir avant :',
                      f'$${QT}{{{{r}}}}^3\\times {{{{m}}}}\\approx {E(arrondi(x, 0))}$$', f'La masse de la boule est d\'environ {cm(E(arrondi(x, 0)), "g")} au gramme près.'], H16B, conditions(x, faux, 0))


UN = 'Un centimètre cube de {} a une masse de ${{{{m}}}}$ grammes.'
modele('O16b-masse', 'Résoudre un problème avec le volume d\'une boule : cas 2', 'La masse d\'une boule.', '3-021', [
    masse(f'Une bille pleine en acier a pour {donnee("r")} exactement. {UN.format("cet acier")}', '7.8|7.9', 'r', '1.5|2|2.5|3|3.5'), masse(f'Une boule pleine en bois a pour {donnee("D")} exactement. {UN.format("ce bois")}', '0.6|0.7|0.8', 'D', '3..9'),
    masse(f'Une boule pleine en verre a pour {donnee("D")} exactement. {UN.format("ce verre")}', '2.4|2.5|2.6', 'D', '2..6')], level=3, delay=150)
H16C = 'Le volume libre est celui du tube moins celui de toutes les balles. Quelle est la hauteur du tube ?'


def tube(n, mot, texte, r):
    x = f'{2 * n}*\\pi*r^3-{4 * n}*\\pi*r^3/3'
    faux = [(f'{2 * n}*\\pi*r^3-4*\\pi*r^3/3', 'Une seule balle retirée', f'Tu as retiré le volume d\'une seule balle. Il y en a {mot} dans le tube.'), (f'{2 * n}*\\pi*r^3', 'Tube entier', 'C\'est le volume du tube entier. Il faut retirer celui des balles.'),
            (f'{4 * n}*\\pi*r^3/3', 'Volume des balles', 'C\'est le volume des balles. On demande la place qui reste dans le tube.')]
    return variation(f'{texte} Le tube est un cylindre de même rayon que les balles. Elles sont empilées et touchent le fond et le couvercle.\n\nCalcule le volume laissé libre dans le tube, arrondi à l\'unité.\n\n{trou("Volume libre", "cm^3", True)}', [var('r', r)], [reponse(x, faux, 0)],
                     [f'La hauteur du tube est égale à {mot} diamètres :\n\n$${n}\\times 2\\times {{{{r}}}}={E(f"{2 * n}*r")}$$', f'Volume du tube :\n\n$$\\pi\\times {{{{r}}}}^2\\times {E(f"{2 * n}*r")}\\approx {E(arrondi(f"{2 * n}*" + chr(92) + "pi*r^3"))}$$',
                      f'Volume des {mot} balles :\n\n$${n}\\times {QT}{{{{r}}}}^3\\approx {E(arrondi(f"{4 * n}*" + chr(92) + "pi*r^3/3"))}$$', f'On soustrait avec les valeurs exactes : il reste environ {cm(E(arrondi(x, 0)), "cm^3")} à l\'unité près.'], H16C, conditions(x, faux, 0))


modele('O16c-place-dans-un-tube', 'Résoudre un problème avec le volume d\'une boule : cas 3', 'Le volume laissé libre par des balles dans un tube.', '3-021', [
    tube(3, 'trois', f'Trois balles de tennis de rayon {cm("{{r}}")} sont rangées dans un tube.', '3.2|3.3|3.4'), tube(4, 'quatre', f'Quatre balles en mousse de rayon {cm("{{r}}")} sont rangées dans un tube.', '2|2.5|3|3.5|4|4.5|5'),
    tube(5, 'cinq', f'Cinq balles de golf de rayon {cm("{{r}}")} sont rangées dans un tube.', '2|2.1|2.2|2.3')], level=3, delay=180)
