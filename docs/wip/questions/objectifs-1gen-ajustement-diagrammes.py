"""Écrit les 7 modèles neufs des objectifs « Les diagrammes » (10 à 13), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-diagrammes.py scripts/questions/1gen-objectifs-ajustement-diagrammes
"""
import sys

from objectifs_ajustement_commun import COULEUR, CROISE, DONNEES, bon, case, choix, err, ev, gras, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], CROISE)
PC = '\\,\\%'


def diagramme(genre, titre, noms, valeurs, unite=''):
    """genre : circulaire ou barres ; `unite` : ' %' pour des pourcentages."""
    tete = ['```' + genre, 'titre: ' + titre]
    tete.append('étiquettes: ' + ('pourcentages' if unite else 'effectifs') if genre == 'circulaire' else 'valeurs: oui')
    return '\n'.join([*tete, *(f'{n} = {v}{unite}' for n, v in zip(noms, valeurs)), '```'])


def colonne(tete, noms, valeurs):
    """Tableau d'effectifs en colonne : en ligne, il est coupé à droite sur téléphone."""
    return '\n'.join([f'| {tete} | Effectif |', '|---|---|', *(f'| {n} | {v} |' for n, v in zip(noms, valeurs))])


# --- Objectif 10 : effectif ou pourcentage à partir d'un diagramme ------------------------------------------------------
T10 = "Calculer à partir d'un diagramme : cas %d"


def en_pourcentage(genre, intro, titre, noms, k, phrase, qui):
    """T au total, quatre effectifs ; on demande la part de la catégorie k."""
    x = f'x{k}'
    vs = [('t', '20|25|40|50|80'), *((f'x{j}', '2..30') for j in (1, 2, 3)), ('x4', 'eval:t-x1-x2-x3')]
    return poser(f'{intro}\n\n{diagramme(genre, titre, noms, ["{{x%d}}" % j for j in (1, 2, 3, 4)])}\n\n{phrase} est $?{PC}$.', vs,
                 [rep(f'100*{x}/t', (x, 'Effectif recopié', "Tu as donné l'effectif : on veut sa part dans le total, en pourcentage."),
                      (f'100-100*{x}/t', 'Part des autres', f'Tu as calculé la part des autres : on veut {qui}.'), fmt='d')],
                 ["L'effectif total est ${{x1}}+{{x2}}+{{x3}}+{{x4}}={{t}}$.", f'$\\dfrac{{ {{{{{x}}}}} }}{{ {{{{t}}}} }}={COULEUR % (ev(f"100*{x}/t", "d") + PC)}$.'],
                 "Le total n'est pas écrit : commence par le calculer.", ['x4 >= 2', 'x4 <= 30'])


SPORT = ['Judo', 'Natation', 'Tennis', 'Danse']
TRANSPORT = ['À pied', 'Vélo', 'Bus', 'Voiture']
REPAS = ['Cantine', 'Maison', 'Snack', 'Autre']
modele('O10a-trouver-un-pourcentage', T10 % 1, 'Effectifs donnés, on cherche un pourcentage.', '1GEN-001', [
    en_pourcentage('circulaire', 'Des élèves ont répondu à une enquête sur leur façon de venir au lycée.', 'Nombre de réponses', TRANSPORT, 3, 'La part des élèves qui viennent en bus', 'ceux qui viennent en bus'),
    en_pourcentage('barres', "On a relevé le sport de chaque adhérent d'un club.", "Nombre d'adhérents", SPORT, 2, 'La part des adhérents qui font de la natation', 'ceux qui font de la natation'),
    en_pourcentage('circulaire', 'Des lycéens ont dit où ils déjeunent le mardi.', 'Nombre de lycéens', REPAS, 1, 'La part des lycéens qui déjeunent à la cantine', 'ceux qui déjeunent à la cantine'),
], delay=60)


def en_effectif(genre, intro, titre, noms, ks, phrase, qui):
    """N personnes, quatre pourcentages ; on demande l'effectif d'une ou deux catégories."""
    p = '+'.join(f'p{k}' for k in ks)
    vs = [('m', '4..30'), ('n', 'eval:20*m'), *((f'r{j}', '1..10') for j in (1, 2, 3)), ('r4', 'eval:20-r1-r2-r3'), *((f'p{j}', f'eval:5*r{j}') for j in (1, 2, 3, 4))]
    erreurs = [(p, 'Pourcentage recopié', "Tu as donné un pourcentage : applique-le à l'effectif total."), (f'n-({p})*n/100', 'Les autres', f'Tu as compté les autres : on veut {qui}.')]
    if len(ks) == 2:
        erreurs.append((f'p{ks[0]}*n/100', 'Une seule catégorie', 'Deux catégories sont concernées : additionne leurs pourcentages.'))
    somme = ('+'.join('{{p%d}}' % k for k in ks) + '=' if len(ks) == 2 else '') + ev(p)
    return poser(f'{intro}\n\n{diagramme(genre, titre, noms, ["{{p%d}}" % j for j in (1, 2, 3, 4)], " %")}\n\n{phrase} est $?$.', vs,
                 [rep(f'({p})*n/100', *erreurs)],
                 [f'On lit le pourcentage : ${somme}{PC}$.', f'$\\dfrac{{ {ev(p)} }}{{100}}\\times{{{{n}}}}={gras(f"({p})*n/100")}$.'],
                 "Le pourcentage lu porte sur l'effectif total : quelle opération donne l'effectif cherché ?", ['r4 >= 1', 'r4 <= 10'])


modele('O10b-trouver-un-effectif', T10 % 2, 'Pourcentages donnés, on cherche un effectif.', '1GEN-001', [
    en_effectif('circulaire', 'On a demandé à ${{n}}$ lycéens comment ils viennent au lycée.', 'Façon de venir (en %)', TRANSPORT, [2], 'Le nombre de lycéens qui viennent à vélo', 'ceux qui viennent à vélo'),
    en_effectif('barres', "Un club compte ${{n}}$ adhérents, répartis entre quatre sports.", 'Répartition des adhérents (en %)', SPORT, [4], 'Le nombre d\'adhérents qui font de la danse', 'ceux qui font de la danse'),
    en_effectif('circulaire', 'On a demandé à ${{n}}$ lycéens comment ils viennent au lycée.', 'Façon de venir (en %)', TRANSPORT, [1, 2], 'Le nombre de lycéens qui viennent à pied ou à vélo', 'ceux qui viennent à pied ou à vélo'),
], delay=60)

# --- Objectif 11 : angle d'un secteur ----------------------------------------------------------------------------------


def angle(intro, tete, noms, k, titre):
    x = f'x{k}'
    vs = [('t', '20|24|30|36|40|60|72'), *((f'x{j}', '2..30') for j in (1, 2, 3)), ('x4', 'eval:t-x1-x2-x3')]
    tab = colonne(tete, noms, ['${{x%d}}$' % j for j in (1, 2, 3, 4)])
    corrige = '\n'.join(['```circulaire', 'titre: ' + titre, *(f'{n} = {{{{x{j}}}}}' for j, n in enumerate(noms, 1)), 'étiquettes: angles', '```'])
    return poser(f"{intro}\n\n{tab}\n\nOn représente ces données par un diagramme circulaire. L'angle du secteur « {noms[k - 1]} » mesure $?^\\circ$.", vs,
                 [rep(f'360*{x}/t', (f'round(1000*{x}/t)/10', 'Pourcentage', 'Tu as calculé un pourcentage : le disque entier mesure 360 degrés.'),
                      (x, 'Effectif recopié', "Tu as recopié l'effectif : l'angle lui est proportionnel."),
                      (f'360-360*{x}/t', 'Reste du disque', "Tu as donné l'angle de tout le reste du disque."), fmt='d')],
                 ["L'effectif total est ${{x1}}+{{x2}}+{{x3}}+{{x4}}={{t}}$ : il correspond au disque entier, soit $360^\\circ$.",
                  f'$\\dfrac{{ {{{{{x}}}}} }}{{ {{{{t}}}} }}\\times 360={COULEUR % (ev(f"360*{x}/t", "d") + "^" + chr(92) + "circ")}$.', corrige],
                 "L'effectif total correspond au disque entier. Combien de degrés mesure un tour complet ?", ['x4 >= 2', 'x4 <= 30', f'mod(360*{x},t) < 1'])


modele('O11-angle-d-un-secteur', "Calculer l'angle d'un secteur", "Tableau d'effectifs sans le total ; on cherche l'angle d'un secteur.", '1GEN-001', [
    angle('Des élèves ont répondu à une enquête sur leur façon de venir au lycée.', 'Transport', TRANSPORT, 2, 'Façon de venir au lycée'),
    angle("On a relevé le sport de chaque adhérent d'un club.", 'Sport', SPORT, 3, 'Sport pratiqué'),
    angle('Des lycéens ont dit où ils déjeunent le mardi.', 'Lieu', REPAS, 1, 'Lieu du déjeuner'),
], delay=75)

# --- Objectif 12 : choisir le diagramme --------------------------------------------------------------------------------
T12 = 'Choisir un diagramme : cas %d'


def circulaire_muet(noms, parts):
    """Un diagramme dans un choix : les lignes du bloc sont en retrait."""
    return '\n  '.join(['```circulaire', 'étiquettes: aucune', *(f'{n} = {{{{{x}}}}}' for n, x in zip(noms, parts)), '```'])


def quel_circulaire(intro, tete, noms):
    tab = colonne(tete, noms, ['${{eval:m*%s}}$' % x for x in 'uvw'])
    options = [circulaire_muet(noms, o) for o in ('uvw', 'vuw', 'uwv', 'wvu')]
    faux = [(1, noms[0], noms[1]), (2, noms[1], noms[2]), (3, noms[0], noms[2])]
    return poser(f'{intro}\n\n{tab}\n\nQuel diagramme représente ces données ?\n\n{choix(options)}', [('m', '4..15'), ('u', '1..8'), ('v', '1..8'), ('w', 'eval:12-u-v')],
                 [bon(0, {i: ('Secteurs échangés', f'Compare les secteurs « {a} » et « {b} » : le plus grand effectif a le plus grand secteur.') for i, a, b in faux})],
                 ["L'effectif total est ${{eval:12*m}}$. La part de chaque catégorie est son effectif divisé par ce total.",
                  *(f'{n} : $\\dfrac{{ {{{{eval:m*{x}}}}} }}{{ {{{{eval:12*m}}}} }}\\approx{{{{eval:round(100*{x}/12)}}}}{PC}$.' for n, x in zip(noms, 'uvw')),
                  'Le bon diagramme est :', circulaire_muet(noms, 'uvw').replace('\n  ', '\n').replace('étiquettes: aucune', 'étiquettes: pourcentages')],
                 "Range les effectifs du plus petit au plus grand, puis fais de même avec les secteurs. Y en a-t-il un qui dépasse la moitié du disque ?",
                 ['w >= 1', 'abs(u-v) >= 2', 'abs(v-w) >= 2', 'abs(u-w) >= 2'])


modele('O12a-quel-diagramme-circulaire', T12 % 1, 'Tableau à trois catégories ; quatre diagrammes circulaires.', '1GEN-001', [
    quel_circulaire("On a relevé le sport de chaque adhérent d'un club.", 'Sport', ['Football', 'Natation', 'Tennis']),
    quel_circulaire("Une médiathèque a compté ses prêts de la semaine.", 'Document', ['Romans', 'BD', 'Revues']),
    quel_circulaire('Des élèves ont dit comment ils viennent au lycée.', 'Transport', ['Vélo', 'Bus', 'Marche']),
], delay=60)

GENRES = ['un diagramme circulaire', 'des barres côte à côte', 'un nuage de points', 'une courbe en fonction du temps']
MSG = {0: 'Un diagramme circulaire montre comment un seul total se partage.', 1: "Des barres comparent des effectifs, catégorie par catégorie.",
       2: 'Un nuage montre le lien entre deux nombres relevés sur les mêmes individus.', 3: "Une courbe suit une seule quantité au cours du temps."}


def quel_genre(situation, juste, raison):
    return poser(f'{situation}\n\nLe diagramme qui convient le mieux est :\n\n{choix(GENRES, melanger=False)}', [],
                 [bon(juste, {i: (GENRES[i], m) for i, m in MSG.items() if i != juste})], [raison, f'On choisit **{GENRES[juste]}**.'],
                 'Que veut-on montrer : un partage, une comparaison, un lien entre deux nombres ou une évolution ?')


modele('O12b-quel-type-de-diagramme', T12 % 2, 'Type de diagramme à demander au tableur selon ce qu\'on veut montrer.', '1GEN-006', [
    quel_genre("Une feuille de calcul contient le budget d'une famille : loyer, courses, transports, loisirs. On veut montrer quelle part du budget total prend chaque dépense.", 0, "On montre comment un total se partage : chaque dépense est une part du disque."),
    quel_genre("Une feuille de calcul contient le nombre de filles et le nombre de garçons qui pratiquent le judo, la natation, le tennis et la danse. On veut comparer, pour chaque sport, ces deux nombres.", 1, 'On compare deux effectifs dans chaque catégorie : il faut deux barres voisines par sport.'),
    quel_genre("Une feuille de calcul contient la taille et la pointure de 40 personnes. On veut voir si les personnes les plus grandes ont aussi les plus grands pieds.", 2, 'On cherche un lien entre deux nombres : chaque personne donne un point, sa taille en abscisse et sa pointure en ordonnée.'),
    quel_genre("Une feuille de calcul contient la température d'une salle, relevée toutes les heures pendant une journée. On veut montrer comment elle évolue.", 3, 'On suit une seule quantité au cours de la journée : les heures sont en abscisse, la température en ordonnée.'),
    quel_genre("Une feuille de calcul contient le nombre de votes obtenus par quatre candidats. On veut montrer si l'un d'eux a eu plus de la moitié des voix.", 0, "La moitié des voix, c'est un demi-disque : un secteur plus grand se voit tout de suite."),
    quel_genre("Une feuille de calcul contient la surface et le prix de 30 appartements. On veut voir si le prix dépend de la surface.", 2, "On cherche un lien entre deux nombres : chaque appartement donne un point, sa surface en abscisse et son prix en ordonnée."),
], combien=1, delay=45, noeud=DONNEES)

# --- Objectif 13 : comparer deux groupes ----------------------------------------------------------------------------------
T13 = 'Comparer deux groupes avec des diagrammes : cas %d'


def deux(genre, titres, noms, unite, a, b):
    return diagramme(genre, titres[0], noms, a, unite) + '\n\n' + diagramme(genre, titres[1], noms, b, unite)


def conclure(vrai, message):
    return case('{{if:%s|0|1}}' % vrai, [err('{{if:%s|1|0}}' % vrai, 'Conclusion', message)])


def proportions(genre, intro, titres, noms, phrases, question, options, premier=True):
    """Effectifs donnés, totaux à calculer ; on compare la part de la première catégorie.

    Un groupe est deux fois plus grand : plus de personnes, mais une part plus petite. `premier` : le petit groupe est le premier.
    """
    (x, s), (y, t) = (('x', 's'), ('y', 't')) if premier else (('y', 't'), ('x', 's'))
    vs = [(s, '20|25'), (t, f'eval:2*{s}'), (f'{x}1', '5..8'), (f'{x}2', '3..8'), (f'{x}3', f'eval:{s}-{x}1-{x}2'),
          (f'{y}1', f'{{{{eval:{x}1+1}}}}..{{{{eval:2*{x}1-2}}}}'), (f'{y}2', '6..14'), (f'{y}3', f'eval:{t}-{y}1-{y}2')]
    p, q, vrai = '100*x1/s', '100*y1/t', 'x1*t > y1*s'

    def une(x, t):
        return rep(f'100*{x}/{t}', (x, 'Effectif recopié', "Tu as donné l'effectif : on veut un pourcentage du groupe."),
                   (f'round(1000*{x}/(s+t))/10', 'Les deux groupes ensemble', "Tu as divisé par l'effectif des deux groupes réunis : prends un seul groupe."), fmt='d')

    return poser(f'{intro}\n\n{deux(genre, titres, noms, "", ["{{x%d}}" % j for j in (1, 2, 3)], ["{{y%d}}" % j for j in (1, 2, 3)])}\n\n'
                 f'{phrases[0]} : $?{PC}$\n\n{phrases[1]} : $?{PC}$\n\n{question}\n\n{choix(options, melanger=False)}', vs,
                 [une('x1', 's'), une('y1', 't'), conclure(vrai, 'Compare les deux pourcentages, pas les effectifs.')],
                 ['Les effectifs des groupes sont ${{x1}}+{{x2}}+{{x3}}={{s}}$ et ${{y1}}+{{y2}}+{{y3}}={{t}}$.',
                  f'{phrases[0]} : $\\dfrac{{ {{{{x1}}}} }}{{ {{{{s}}}} }}={COULEUR % (ev(p, "d") + PC)}$.', f'{phrases[1]} : $\\dfrac{{ {{{{y1}}}} }}{{ {{{{t}}}} }}={COULEUR % (ev(q, "d") + PC)}$.',
                  'On compare ces deux pourcentages : **{{if:%s|%s|%s}}**.' % (vrai, *options)],
                 "Les deux groupes n'ont pas le même effectif : calcule d'abord l'effectif de chaque groupe, puis une part dans chacun.",
                 ['x3 >= 3', 'y3 >= 3'])


def nombres(genre, intro, titres, noms, phrases, question, options):
    """Pourcentages donnés et effectif de chaque groupe ; on compare des nombres de personnes."""
    vs = [('m', '4..20'), ('k', '4..20'), ('s', 'eval:20*m'), ('t', 'eval:20*k'), *((f'{x}{j}', '2..12') for x in 'uv' for j in (1, 2)), ('u3', 'eval:20-u1-u2'), ('v3', 'eval:20-v1-v2')]
    vrai = 'u1*m > v1*k'

    def une(u, m, autre):
        return rep(f'{u}*{m}', (f'5*{u}', 'Pourcentage recopié', "Tu as donné le pourcentage : applique-le à l'effectif du groupe."),
                   (f'{u}*{autre}', 'Mauvais groupe', "Tu as appliqué le pourcentage à l'effectif de l'autre groupe."))

    return poser(f'{intro}\n\n{deux(genre, titres, noms, " %", ["{{eval:5*u%d}}" % j for j in (1, 2, 3)], ["{{eval:5*v%d}}" % j for j in (1, 2, 3)])}\n\n'
                 f'{phrases[0]} : $?$\n\n{phrases[1]} : $?$\n\n{question}\n\n{choix(options, melanger=False)}', vs,
                 [une('u1', 'm', 'k'), une('v1', 'k', 'm'), conclure(vrai, 'Compare les deux nombres de personnes, pas les pourcentages.')],
                 [f'{phrases[0]} : $\\dfrac{{ {{{{eval:5*u1}}}} }}{{100}}\\times{{{{s}}}}={gras("u1*m")}$.', f'{phrases[1]} : $\\dfrac{{ {{{{eval:5*v1}}}} }}{{100}}\\times{{{{t}}}}={gras("v1*k")}$.',
                  'On compare ces deux nombres : **{{if:%s|%s|%s}}**.' % (vrai, *options)],
                 "Un pourcentage plus grand ne donne pas toujours plus de personnes : cela dépend de l'effectif du groupe.",
                 ['u3 >= 2', 'v3 >= 2', '(u1-v1)*(u1*m-v1*k) < 0'])


SPORTS3, VENIR3 = ['Natation', 'Tennis', 'Judo'], ['Vélo', 'Bus', 'Marche']
P13 = [('circulaire', 'On a demandé à des lycéens comment ils viennent au lycée.', ['Filles', 'Garçons'], VENIR3, ['Part des filles à vélo', 'Part des garçons à vélo'], 'En proportion, qui vient le plus à vélo ?', ['Les filles', 'Les garçons']),
       ('barres', 'Deux clubs ont relevé le sport de leurs adhérents.', ['Club A', 'Club B'], SPORTS3, ['Part des nageurs dans le club A', 'Part des nageurs dans le club B'], 'En proportion, quel club a le plus de nageurs ?', ['Le club A', 'Le club B'])]
modele('O13a-comparer-des-proportions', T13 % 1, 'Effectifs donnés : comparer des proportions, les effectifs trompent.', '1GEN-001',
       [proportions(*c, premier=o) for c in P13 for o in (True, False)], level=2, delay=120)
modele('O13b-comparer-des-nombres', T13 % 2, 'Pourcentages et effectif de chaque groupe donnés : comparer des nombres, les pourcentages trompent.', '1GEN-001', [
    nombres('circulaire', 'On a interrogé ${{s}}$ filles et ${{t}}$ garçons sur leur façon de venir au lycée.', ['Filles (en %)', 'Garçons (en %)'], VENIR3, ['Nombre de filles à vélo', 'Nombre de garçons à vélo'], 'Qui est le plus nombreux à venir à vélo ?', ['Les filles', 'Les garçons']),
    nombres('barres', 'Le club A compte ${{s}}$ adhérents et le club B en compte ${{t}}$.', ['Club A (en %)', 'Club B (en %)'], SPORTS3, ['Nombre de nageurs dans le club A', 'Nombre de nageurs dans le club B'], 'Quel club a le plus de nageurs ?', ['Le club A', 'Le club B']),
], level=2, delay=120)
