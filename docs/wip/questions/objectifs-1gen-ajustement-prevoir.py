"""Écrit les 7 modèles neufs des objectifs « Prévoir » (25 à 29), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-prevoir.py scripts/questions/1gen-objectifs-ajustement-prevoir
"""
import sys

from objectifs_ajustement_commun import AJUSTEMENT, bon, case, choix, err, ev, gras, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], AJUSTEMENT)
P = '1GEN-045'


def droite(sens):
    """« y = 1,2x + 45 » : a = u/10, b entier."""
    return f'$y={"-" if sens < 0 else ""}{{{{eval:u/10;d}}}}x+{{{{b}}}}$'


# --- Objectif 25 : estimer une valeur ------------------------------------------------------------------------------------
T25 = "Estimer une valeur à l'aide d'une droite d'ajustement : cas %d"


def estimer(intro, sens, plage, b, phrase):
    s = '' if sens > 0 else '-'
    y = f'{s}u*x0/10+b'
    return poser(f"{intro} Une droite d'ajustement a pour équation {droite(sens)}.\n\n{phrase}", [('u', '12..48'), ('b', b), ('x0', plage)],
                 [rep(y, (f'b*x0{"+" if sens > 0 else "-"}u/10', 'Coefficients échangés', "Tu as échangé les coefficients : c'est a qui multiplie x."), (f'{s}u*x0/10', 'Terme constant oublié', "Tu as oublié d'ajouter b."),
                      (f'{s}u/10+b+x0', 'Addition au lieu du produit', 'Dans ax, il y a un produit : multiplie a par la valeur de x.'), fmt='d')],
                 [f'On remplace $x$ par ${{{{x0}}}}$ : $y={ev(s + "u/10", "d")}\\times{{{{x0}}}}+{{{{b}}}}={gras(y, "d")}$.'],
                 "Dans l'équation, que représente x ? Remplace-le par la valeur donnée.", ['mod(u,10) != 0'])


modele('O25a-valeur-de-x-donnee', T25 % 1, 'La valeur de x est donnée.', P, [
    estimer("On étudie la recette $y$ d'un glacier (en centaines d'euros) en fonction de la température $x$ (en °C).", 1, '18..34', '10..30',
            'Pour une température de ${{x0}}$ °C, on estime la recette à $?$ centaines d\'euros.'),
    estimer("On étudie l'autonomie $y$ d'un téléphone (en heures) en fonction de son âge $x$ (en années).", -1, '2..6', '30..45', 'Pour un téléphone de ${{x0}}$ ans, on estime l\'autonomie à $?$ heures.'),
    estimer("On étudie la hauteur $y$ d'un plant (en cm) en fonction du nombre $x$ de semaines.", 1, '4..15', '5..20', 'Au bout de ${{x0}}$ semaines, on estime la hauteur du plant à $?$ cm.'),
], delay=60)

T0 = [('d0', '2010|2012|2015|2016'), ('g', '12..25')]


def annee(intro, unite, sens, b, phrase):
    s = '' if sens > 0 else '-'
    y = f'{s}u*g/10+b'
    return poser(f"{intro} depuis ${{{{d0}}}}$ (rang $x=1$ pour ${{{{d0}}}}$). Une droite d'ajustement a pour équation {droite(sens)}, où $x$ est le rang de l'année.\n\n{phrase}", [('u', '12..28'), ('b', b), *T0, ('w', 'eval:d0+g-1')],
                 [rep(y, (f'{s}u*(g-1)/10+b', 'Rang décalé', "Rang décalé : la première année a le rang 1, pas le rang 0."), (f'{s}u*w/10+b', "Année au lieu du rang", "Remplace x par le rang de l'année, pas par l'année elle-même."),
                      (f'{s}u*g/10', 'Terme constant oublié', "Tu as oublié d'ajouter b."), fmt='d')],
                 [f"Rang de l'année ${{{{w}}}}$ : ${{{{w}}}}-{{{{d0}}}}+1={{{{g}}}}$.", f'$y={ev(s + "u/10", "d")}\\times{{{{g}}}}+{{{{b}}}}={gras(y, "d")}$ ({unite}).'],
                 "Dans l'équation, x est un rang. Quel est le rang de l'année demandée, si la première année a le rang 1 ?", ['mod(u,10) != 0'])


ABO = ("On a relevé chaque année le nombre $y$ d'abonnés d'une chaîne (en milliers)", 'milliers', 1, '20..60')
CO2 = ("On a relevé chaque année les émissions $y$ de CO₂ d'une région (en millions de tonnes)", 'millions de tonnes', -1, '85..120')
LOYER = ("On a relevé chaque année le prix $y$ d'un abonnement de transport (en euros)", 'euros', 1, '150..250')
modele('O25b-annee-donnee', T25 % 2, "Une année est donnée : il faut d'abord trouver son rang.", P, [
    annee(*ABO, "En ${{w}}$, on estime le nombre d'abonnés à $?$ milliers."), annee(*CO2, 'En ${{w}}$, on estime les émissions à $?$ millions de tonnes.'), annee(*LOYER, "En ${{w}}$, on estime le prix de l'abonnement à $?$ euros."),
], level=2, delay=75)

# --- Objectif 26 : quand une valeur sera dépassée ------------------------------------------------------------------------------
T26 = "Déterminer quand une valeur sera dépassée : cas %d"


def seuil(intro, unite, sens, b, quoi):
    """Le rang limite n'est jamais entier ; g est le premier rang qui convient."""
    s = '' if sens > 0 else '-'
    vs = [('u', '12..28'), ('b', b), *T0, ('z', f'eval:round(b{"+" if sens > 0 else "-"}u*(2*g-1)/20)'), ('w', 'eval:d0+g-1')]
    dep = f'u*g/10 > {"z-b" if sens > 0 else "b-z"}'
    avant = f'u*(g-1)/10 < {"z-b" if sens > 0 else "b-z"}'
    signe = ('>', '>') if sens > 0 else ('<', '>')
    ecart = ev('z-b') if sens > 0 else ev('b-z')
    return poser(f"{intro} depuis ${{{{d0}}}}$ (rang $x=1$ pour ${{{{d0}}}}$). Une droite d'ajustement a pour équation {droite(sens)}, où $x$ est le rang de l'année.\n\nSelon cette droite, la première année où {quoi} ${{{{z}}}}$ {unite} est $?$.", vs,
                 [rep('w', ('g', 'Rang au lieu de l\'année', "Tu as donné le rang : reviens à l'année."), ('w-1', 'Une année trop tôt', "Cette année-là, le seuil n'est pas encore franchi : vérifie ton arrondi et le rang de la première année."),
                      ('w+1', 'Rang décalé', "Le seuil est déjà franchi l'année d'avant : la première année a le rang 1."))],
                 [f'On cherche $x$ tel que ${ev(s + "u/10", "d")}x+{{{{b}}}}{signe[0]}{{{{z}}}}$.', f'On obtient $x>\\dfrac{{ {ecart} }}{{ {ev("u/10", "d")} }}$, soit environ ${ev("round(1000*(z-b)/u)/100" if sens > 0 else "round(1000*(b-z)/u)/100", "d")}$'
                  + (' (diviser par un nombre négatif change le sens de l\'inégalité).' if sens < 0 else '.'), f"Le premier rang entier qui convient est ${{{{g}}}}$ : c'est l'année ${{{{d0}}}}+{{{{g}}}}-1={gras('w')}$."],
                 "Écris une inégalité avec l'équation de la droite, trouve le premier rang entier qui convient, puis reviens à l'année.", [dep, avant, 'mod(u,10) != 0'])


modele('O26a-quantite-qui-augmente', T26 % 1, 'La quantité augmente.', P, [seuil(*ABO, "le nombre d'abonnés dépasse"), seuil(*LOYER, "le prix de l'abonnement dépasse")], combien=3, level=2, delay=120)
modele('O26b-quantite-qui-diminue', T26 % 2, "La quantité diminue : le sens de l'inégalité change.", P, [
    seuil(*CO2, 'les émissions passent sous'), seuil("On a relevé chaque année la quantité $y$ de déchets d'une commune (en tonnes)", 'tonnes', -1, '85..120', 'la quantité de déchets passe sous')], combien=3, level=2, delay=120)

# --- Objectif 27 : interpolation ou extrapolation ------------------------------------------------------------------------------


def reconnaitre(donnees, options, extrapolations, variables, dit):
    """Coche toutes les extrapolations : ce sont les `extrapolations` premières options."""
    n = extrapolations
    return poser(f"{donnees} On a ajusté le nuage par une droite, et on s'en sert pour faire quatre estimations.\n\nCoche toutes les extrapolations.\n\n{choix(options, plusieurs=True)}", variables,
                 [case(';'.join(str(i) for i in range(n)), [err(str(i), 'Interpolation cochée', "Cette valeur est comprise entre deux valeurs observées : c'est une interpolation.") for i in range(n, 4)])],
                 [f'Une estimation est une extrapolation quand elle est faite en dehors des valeurs observées, ici {dit}.', 'Extrapolations : ' + ' ; '.join(options[:n]) + '.', 'Les autres sont des interpolations.'],
                 "Repère la plus petite et la plus grande valeur observées : l'estimation est-elle entre les deux ?")


modele('O27-reconnaitre-les-extrapolations', 'Reconnaître les extrapolations', "Quatre estimations, avant, dans ou après la plage observée : cocher toutes les extrapolations.", '1GEN-005', [
    reconnaitre("On a relevé tous les deux ans, de $2010$ à $2024$, la population d'une ville.", ['la population en ${{p}}$', 'la population en ${{q}}$', 'la population en ${{r}}$', 'la population en ${{s}}$'], 2,
                [('p', '2026..2035'), ('q', '2000..2008'), ('r', '2011|2013|2015'), ('s', '2017|2019|2021|2023')], 'avant $2010$ ou après $2024$'),
    reconnaitre("On a relevé la masse et la longueur d'un ressort pour des masses de $20$ g à $80$ g.", ['la longueur pour ${{p}}$ g', 'la longueur pour ${{q}}$ g', 'la longueur pour ${{r}}$ g', 'la longueur pour ${{s}}$ g'], 3,
                [('p', '85..95'), ('q', '100..150'), ('r', '5..15'), ('s', '33|37|45|52|68|74')], 'sous $20$ g ou au-dessus de $80$ g'),
    reconnaitre("On a relevé l'âge et la taille d'enfants de $3$ à $12$ ans.", ['la taille à ${{p}}$ ans', 'la taille à ${{q}}$ ans et demi', 'la taille à ${{r}}$ ans et demi', 'la taille à ${{s}}$ ans et demi'], 1,
                [('p', '14..20'), ('q', '3..5'), ('r', '6..8'), ('s', '9..11')], 'avant $3$ ans ou après $12$ ans'),
], combien=1, delay=60)

# --- Objectif 28 : estimation fiable ? --------------------------------------------------------------------------------------------
FIABLE = ['fiable : elle est faite entre des valeurs observées, et les points sont proches de la droite', 'peu fiable : elle est faite loin des valeurs observées', 'peu fiable : les points sont loin de la droite']


def fiable(intro, noms, ys, variables, phrase, juste, dit):
    fig = '\n'.join(['```nuage', 'x: 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8', 'y: ' + ' ; '.join(ys), f'nom x: {noms[0]}', f'nom y: {noms[1]}', 'ajustement: affine', '```'])
    m = {0: "Vérifie deux choses : la valeur est-elle entre les valeurs observées, et les points sont-ils proches de la droite ?", 1: "Regarde l'axe horizontal : la valeur est comprise entre les valeurs observées.", 2: 'Regarde le nuage : les points restent proches de la droite.'}
    if juste == 2:
        m[1] = "La valeur est comprise entre les valeurs observées : le défaut est ailleurs."
    return poser(f"{intro}\n\n{fig}\n\n{phrase}\n\nCette estimation est :\n\n{choix(FIABLE, melanger=False)}", variables, [bon(juste, {i: x for i, x in m.items() if i != juste}, 'Mauvaise conclusion')],
                 [dit, f'Cette estimation est **{FIABLE[juste]}**.'], "Pose-toi deux questions : la valeur est-elle entre les valeurs observées ? Les points sont-ils proches de la droite ?")


ALIGNE = [ev(f'b+a*{i}+n{i}') for i in range(1, 9)]
DISPERSE = [ev(f'c+{z}+n{i}'.replace('+-', '-')) for i, z in enumerate([-8, 12, -5, 9, 14, -11, 10, -6], 1)]
VA, VD = [('a', '4..6'), ('b', '10..30'), *((f'n{i}', '-1..1') for i in range(1, 9))], [('c', '30..45'), *((f'n{i}', '-2..2') for i in range(1, 9))]
CHAINE = ("Une chaîne a relevé son nombre d'abonnés pendant ses huit premiers mois.", ('Mois', 'Abonnés (milliers)'))
CAFE = ("Un café a relevé ses ventes de boissons chaudes pendant huit semaines.", ('Semaine', 'Ventes'))
modele('O28-estimation-fiable', 'Dire si une estimation est fiable', 'Trois cas : interpolation et bon ajustement, extrapolation lointaine, mauvais ajustement.', '1GEN-005', [
    fiable(*CHAINE, ALIGNE, [*VA, ('k', '2..6')], "On utilise la droite pour estimer le nombre d'abonnés au bout de ${{k}}$ mois et demi.", 0, "La durée demandée est comprise entre $1$ et $8$ mois, et les points sont presque alignés."),
    fiable(*CAFE, ALIGNE, [*VA, ('k', '2..6')], 'Le café était fermé quelques jours entre la semaine ${{k}}$ et la suivante. On utilise la droite pour estimer les ventes à ce moment-là.', 0, "Le moment demandé est compris entre la semaine $1$ et la semaine $8$, et les points sont presque alignés."),
    fiable(*CHAINE, ALIGNE, [*VA, ('k', '48|60|72')], "On utilise la droite pour estimer le nombre d'abonnés au bout de ${{k}}$ mois.", 1, "Les points sont presque alignés, mais ${{k}}$ mois est très loin des huit mois observés : rien ne dit que la tendance va durer."),
    fiable(*CAFE, ALIGNE, [*VA, ('k', '40|45|52')], 'On utilise la droite pour estimer les ventes de la semaine ${{k}}$.', 1, "Les points sont presque alignés, mais la semaine ${{k}}$ est très loin des huit semaines observées : rien ne dit que la tendance va durer."),
    fiable(*CHAINE, DISPERSE, [*VD, ('k', '2..6')], "On utilise la droite pour estimer le nombre d'abonnés au bout de ${{k}}$ mois et demi.", 2, "La durée demandée est comprise entre $1$ et $8$ mois, mais beaucoup de points sont loin de la droite."),
    fiable(*CAFE, DISPERSE, [*VD, ('k', '2..6')], 'Le café était fermé quelques jours entre la semaine ${{k}}$ et la suivante. On utilise la droite pour estimer les ventes à ce moment-là.', 2, "Le moment demandé est compris entre la semaine $1$ et la semaine $8$, mais beaucoup de points sont loin de la droite."),
], combien=1, delay=45)

# --- Objectif 29 : déterminer un ajustement, puis prévoir ----------------------------------------------------------------------------


def ajuster_prevoir(intro, colonne, unite, sens, gy, phrase):
    """Cinq années (rangs 1 à 5, x_G = 3) ; droite de coefficient a donné qui passe par le point moyen."""
    s, moins, plus = ('', '-', '+') if sens > 0 else ('-', '+', '-')
    ys = [f'gy{moins}q', f'gy{moins}r', f'gy{moins}s', f'gy{plus}r', f'gy{plus}(q+s)']
    b = f'gy{moins}3*u/10'
    y = f'{b}{plus}u*g/10'
    lignes = '\n'.join(f'| ${ev(f"d0+{i}")}$ | ${i + 1}$ | ${ev(v)}$ |' for i, v in enumerate(ys))
    a = ev(s + 'u/10', 'd')
    return poser(f"{intro}\n\n| Année | Rang $x$ | {colonne} $y$ |\n|---|---|---|\n{lignes}\n\nOn ajuste ce nuage par la droite de coefficient directeur ${a}$ qui passe par son point moyen. Son équation est $y={a}x+b$, avec $b=?$.\n\n{phrase}",
                 [('u', '12..38'), ('gy', gy), ('q', 'eval:round(u/5)'), ('r', 'eval:(u+5-mod(u+5,10))/10'), ('s', '0..1'), ('d0', '2018|2019|2020'), ('g', '8..15'), ('w', 'eval:d0+g-1')],
                 [rep(b, ('gy', 'Ordonnée du point moyen', "Tu as donné l'ordonnée du point moyen : b est l'ordonnée pour x égal à 0."), (f'gy{plus}3*u/10', 'Signe', "Vérifie le signe : retire le produit de a par l'abscisse du point moyen."),
                      (f'{ys[0]}{moins}u/10', 'Premier point du tableau', 'La droite passe par le point moyen, pas par le premier point du tableau.'), fmt='d'),
                  rep(y, (f'{b}{plus}u*(g-1)/10', 'Rang décalé', "Rang décalé : la première année a le rang 1, pas le rang 0."), (f'{b}{plus}u*w/10', 'Année au lieu du rang', "Remplace x par le rang de l'année, pas par l'année elle-même."),
                      (f'{s}u*g/10', 'Terme constant oublié', "Tu as oublié d'ajouter b."), fmt='d')],
                 [f'Point moyen : $x_G=\\dfrac{{1+2+3+4+5}}{{5}}=3$.', f'$y_G=\\dfrac{{ {"+".join(ev(v) for v in ys)} }}{{5}}={{{{gy}}}}$.', f'Il est sur la droite : ${{{{gy}}}}={a}\\times3+b$, donc $b={gras(b, "d")}$.',
                  f"Rang de l'année ${{{{w}}}}$ : ${{{{w}}}}-{{{{d0}}}}+1={{{{g}}}}$. Estimation : ${a}\\times{{{{g}}}}+{ev(b, 'd')}={gras(y, 'd')}$ ({unite})."],
                 "Le point moyen est sur la droite : remplace x et y par ses coordonnées pour trouver b. Ensuite, quel est le rang de l'année demandée ?", ['mod(u,10) != 0'])


modele('O29b-point-moyen-puis-prevoir', "Ajuster par une droite qui passe par le point moyen, puis prévoir", 'Coefficient directeur donné, point moyen à calculer, puis estimation pour une année future.', P, [
    ajuster_prevoir("Une médiathèque a relevé chaque année son nombre $y$ d'inscrits (en centaines).", 'Inscrits', 'centaines', 1, '40..70', "Avec cette droite, on estime le nombre d'inscrits en ${{w}}$ à $?$ centaines."),
    ajuster_prevoir("Une commune a relevé chaque année sa consommation $y$ d'eau (en milliers de m³).", 'Eau', 'milliers de m³', -1, '80..120', "Avec cette droite, on estime la consommation en ${{w}}$ à $?$ milliers de m³."),
    ajuster_prevoir("Un festival a relevé chaque année son nombre $y$ de spectateurs (en milliers).", 'Spectateurs', 'milliers', 1, '40..70', "Avec cette droite, on estime le nombre de spectateurs en ${{w}}$ à $?$ milliers."),
], level=2, delay=180)
