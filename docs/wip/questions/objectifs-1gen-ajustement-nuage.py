"""Écrit les 5 modèles neufs des objectifs « Le nuage de points » (14 à 18), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-nuage.py scripts/questions/1gen-objectifs-ajustement-nuage
"""
import itertools
import sys

from objectifs_ajustement_commun import AJUSTEMENT, MOYEN, NUAGE, bon, choix, ev, gras, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], NUAGE)


def repere(points, x, y, grille, axes, description):
    """`points` : [(nom, x, y)] ; `x`, `y` : fenêtre « a ; b »."""
    return '\n'.join(['```courbe', f'x: {x}', f'y: {y}', f'grille: {grille}', f'axes: x = {axes[0]} ; y = {axes[1]}',
                      'points: ' + ', '.join(f'{n}({a} ; {b})' for n, a, b in points), 'taille: moyenne', f'description: {description}', '```'])


# --- Objectif 15 : lire une information ---------------------------------------------------------------------------------
T15 = 'Lire une information sur un nuage de points : cas %d'


def valeur(k, pas):
    """L'ordonnée du point d'abscisse k (1 à 6), en unités de l'axe."""
    return f'{pas}*(' + '+'.join(f'y{i}*max(1-abs({k}-{i}),0)' for i in range(1, 7)) + ')'


def lire(intro, axes, pas, phrase, sens):
    """Six points d'abscisses 1 à 6, ordonnées toutes différentes ; `sens` : 'y' (x donné) ou 'x' (y donné)."""
    pts = [(n, i, '{{eval:%d*y%d}}' % (pas, i)) for i, n in enumerate('ABCDEF', 1)]
    fig = repere(pts, '0 ; 7', f'0 ; {11 * pas}', f'1 ; {pas}', axes, f'Nuage de six points, d\'abscisses 1 à 6 ; ordonnées graduées de {pas} en {pas}.')
    vs = [*((f'y{i}', '1..10') for i in range(1, 7)), ('k', '2..5'), ('r', 'eval:' + valeur('k', pas))]
    dif = ['*'.join(f'(y{i}-y{j})' for i, j in itertools.combinations(range(1, 7), 2)) + ' != 0']
    if sens == 'y':
        c = rep('r', (valeur('(k+1)', pas), 'Point voisin', 'Tu as lu le point voisin : vérifie son abscisse.'), (valeur('(k-1)', pas), 'Point voisin', 'Tu as lu le point voisin : vérifie son abscisse.'),
                ('k', 'Donnée recopiée', "Tu as recopié l'abscisse : on veut l'ordonnée du point."))
        etapes = [f"On cherche le point d'abscisse ${{{{k}}}}$, puis on lit son ordonnée sur l'axe vertical : ${gras('r')}$."]
    else:
        c = rep('k', ('k+1', 'Point voisin', 'Tu as lu le point voisin : vérifie son ordonnée.'), ('k-1', 'Point voisin', 'Tu as lu le point voisin : vérifie son ordonnée.'),
                ('r', 'Donnée recopiée', "Tu as recopié l'ordonnée : on veut l'abscisse du point."))
        etapes = [f"On cherche le point d'ordonnée ${{{{r}}}}$, puis on lit son abscisse sur l'axe horizontal : ${gras('k')}$."]
    return poser(f'{intro}\n\n{fig}\n\n{phrase}', vs, [c], etapes, "Quel axe porte la valeur donnée ? Pars de cet axe, rejoins le point, puis lis l'autre axe.", dif)


NOTES = ('Chaque point représente un élève : son temps de révision et sa note au contrôle.', ('Révision (h)', 'Note'), 2)
PLANTS = ("Chaque point représente un plant : son âge et sa hauteur.", ('Âge (semaines)', 'Hauteur (cm)'), 5)
modele('O15a-lire-une-valeur', T15 % 1, 'Lire une ordonnée ou une abscisse ; axe vertical gradué de 2 en 2 ou de 5 en 5.', '1GEN-002', [
    lire(*NOTES, "L'élève qui a révisé ${{k}}$ heures a eu la note $?$.", 'y'),
    lire(*NOTES, "L'élève qui a eu la note ${{r}}$ a révisé $?$ heures.", 'x'),
    lire(*PLANTS, 'Le plant âgé de ${{k}}$ semaines mesure $?$ cm.', 'y'),
    lire(*PLANTS, 'Le plant qui mesure ${{r}}$ cm est âgé de $?$ semaines.', 'x'),
], delay=45)

HUIT = 'ABCDEFGH'


def compter(intro, axes, pas, phrase, genre):
    """Huit points ; genre : 'min' (au moins), 'sous' (strictement moins), 'xmin' (abscisse au moins)."""
    if genre == 'xmin':
        pts = [(n, '{{x%d}}' % i, pas * i) for i, n in enumerate(HUIT, 1)]
        vs, lim, z = [(f'x{i}', '1..6') for i in range(1, 9)], '3..5', 'x'
        fig = repere(pts, '0 ; 7', f'0 ; {9 * pas}', f'1 ; {pas}', axes, 'Nuage de huit points.')
        seuil = '{{h}}'
    else:
        pts = [(n, i, '{{eval:%d*y%d}}' % (pas, i)) for i, n in enumerate(HUIT, 1)]
        vs, lim, z = [(f'y{i}', '1..10') for i in range(1, 9)], '4..7', 'y'
        fig = repere(pts, '0 ; 9', f'0 ; {11 * pas}', f'1 ; {pas}', axes, f'Nuage de huit points ; ordonnées graduées de {pas} en {pas}.')
        seuil = '{{eval:%d*h}}' % pas
    vs = [*vs, ('h', lim)]
    egal = '+'.join(f'max(1-abs({z}{i}-h),0)' for i in range(1, 9))
    sup = '+'.join(f'min(max({z}{i}-h,0),1)' for i in range(1, 9))
    vs += [('q', 'eval:' + egal), ('s', 'eval:' + sup)]
    juste = '8-s-q' if genre == 'sous' else 's+q'
    strict = '8-s' if genre == 'sous' else 's'
    limite = ('Point sur la limite compté', 'Tu as compté un point situé juste sur la limite : la condition est stricte.') if genre == 'sous' else ('Point sur la limite oublié', 'Tu as oublié un point situé juste sur la limite : « au moins » le compte aussi.')
    ligne = 'verticale' if z == 'x' else 'horizontale'
    dit = f'On imagine la droite {ligne} qui passe par ${seuil}$.'
    ou = {'min': "On compte les points situés au-dessus ou dessus", 'sous': 'On compte les points situés en dessous, sans ceux qui sont dessus', 'xmin': 'On compte les points situés à droite ou dessus'}[genre]
    return poser(f'{intro}\n\n{fig}\n\n{phrase.replace("SEUIL", "$" + seuil + "$")}', vs,
                 [rep(juste, (strict, *limite), (f'8-({juste})', 'Les autres points', 'Tu as compté les autres points : relis la condition.'))],
                 [dit, f'{ou} : il y en a ${gras(juste)}$.'], 'Trace en pensée la limite sur le graphique : de quel côté sont les points qui conviennent ? Et ceux qui sont juste dessus ?',
                 ['q >= 1', 'q <= 2', 's >= 1', '8-s-q >= 1'])


modele('O15b-compter-des-points', T15 % 2, 'Compter les points qui vérifient une condition, un point sur la limite.', '1GEN-002', [
    compter('Chaque point représente un élève : son temps de révision et sa note au contrôle.', ('Révision (h)', 'Note'), 2, "Le nombre d'élèves qui ont eu au moins SEUIL est $?$.", 'min'),
    compter('Chaque point représente un plant : son âge et sa hauteur.', ('Âge (semaines)', 'Hauteur (cm)'), 5, 'Le nombre de plants qui mesurent strictement moins de SEUIL cm est $?$.', 'sous'),
    compter('Chaque point représente un appartement : son nombre de pièces et son loyer.', ('Nombre de pièces', 'Loyer (€)'), 100, "Le nombre d'appartements qui ont au moins SEUIL pièces est $?$.", 'xmin'),
], delay=60)

# --- Objectif 16 : la tendance ------------------------------------------------------------------------------------------
ALEA = [(f'n{i}', '-2..2') for i in range(1, 9)]
Z = [9, -9, 6, -4, -7, 8, -8, 6]


def bloc_nuage(ys, noms, xs=range(1, 9), plus=()):
    return '\n'.join(['```nuage', 'x: ' + ' ; '.join(str(x) for x in xs), 'y: ' + ' ; '.join(ys), f'nom x: {noms[0]}', f'nom y: {noms[1]}', *plus, '```'])


def tendance(intro, noms, sujet, quand, s):
    """s = 1 : augmente ; −1 : diminue ; 0 : aucune tendance."""
    ys = [ev(f'b+{s * 2 * (2 * i - 9) if s else Z[i - 1]}+n{i}'.replace('+-', '-')) for i in range(1, 9)]
    options = [f'{sujet} a tendance à augmenter {quand}', f'{sujet} a tendance à diminuer {quand}', 'aucune tendance nette']
    messages = {0: 'Parcours le nuage de gauche à droite : les points ne montent pas dans l\'ensemble.', 1: 'Parcours le nuage de gauche à droite : les points ne descendent pas dans l\'ensemble.',
                2: 'Deux points voisins peuvent varier dans un sens ou dans l\'autre : regarde le nuage dans son ensemble.'}
    juste = {1: 0, -1: 1, 0: 2}[s]
    dit = {1: "Quand on va de gauche à droite, les points montent dans l'ensemble.", -1: "Quand on va de gauche à droite, les points descendent dans l'ensemble.",
           0: "Quand on va de gauche à droite, les points montent et descendent sans direction d'ensemble."}[s]
    return poser(f'{intro}\n\n{bloc_nuage(ys, noms)}\n\nCe nuage montre :\n\n{choix(options, melanger=False)}', [('b', '30..40'), *ALEA],
                 [bon(juste, {i: m for i, m in messages.items() if i != juste}, 'Mauvaise tendance')], [dit, f'Réponse : **{options[juste]}**.'],
                 "Parcours le nuage de gauche à droite, sans t'arrêter à deux points voisins : va-t-il dans une direction ?")


CTX = [('On a relevé, pendant huit semaines, le prix du billet d\'un parc et son nombre de visiteurs.', ('Prix du billet (€)', 'Visiteurs (centaines)'), 'le nombre de visiteurs', 'quand le prix augmente'),
       ("On a relevé, pour huit salariés, l'ancienneté et la durée du trajet jusqu'au travail.", ('Ancienneté (années)', 'Trajet (min)'), 'la durée du trajet', "quand l'ancienneté augmente")]
modele('O16-la-tendance', "Dire si une quantité a tendance à augmenter ou à diminuer", 'Trois cas : augmente, diminue, aucune tendance.', '1GEN-002',
       [tendance(*c, s) for s in (1, -1, 0) for c in CTX], delay=30)

# --- Objectif 17 : une droite convient-elle ? -----------------------------------------------------------------------------
OUI = ['oui, les points sont proches d\'une droite', 'non, les points dessinent une courbe', 'non, les points sont trop dispersés']


def convient(ys, variables, juste, dit):
    messages = {0: "Essaie de placer une droite : beaucoup de points en restent loin.", 1: 'Les points ne suivent pas une ligne courbe.', 2: 'Les points ne sont pas dispersés : ils suivent une ligne.'}
    return poser(f'On veut savoir si on peut ajuster ce nuage par une droite.\n\n{bloc_nuage(ys, ("x", "y"))}\n\nRéponse :\n\n{choix(OUI, melanger=False)}', variables,
                 [bon(juste, {i: m for i, m in messages.items() if i != juste}, 'Mauvaise conclusion')], [dit, f'Réponse : **{OUI[juste]}**.'],
                 'Imagine une règle posée sur le nuage : tous les points peuvent-ils rester près du bord ?')


PETIT = [(f'n{i}', '-1..1') for i in range(1, 9)]
DROITE = 'Une droite passe tout près de tous les points.'
COURBE = 'Les points suivent une ligne qui tourne : aucune droite ne reste proche de tous.'
LOIN = "Les points partent dans tous les sens : aucune droite ne reste proche d'eux."
modele('O17-une-droite-convient-elle', 'Décider si on peut ajuster un nuage par une droite', 'Trois cas : points proches d\'une droite, points sur une courbe, points dispersés.', '1GEN-003', [
    convient([ev(f'b+a*{i}+n{i}') for i in range(1, 9)], [('a', '3..5'), ('b', '5..15'), *PETIT], 0, DROITE),
    convient([ev(f'b-a*{i}+n{i}') for i in range(1, 9)], [('a', '3..5'), ('b', '50..60'), *PETIT], 0, DROITE),
    convient([ev(f'b+a*({i}-m)^2') for i in range(1, 9)], [('a', '2..3'), ('m', '4|5'), ('b', '3..9')], 1, COURBE),
    convient([ev(f'b-a*({i}-m)^2') for i in range(1, 9)], [('a', '2..3'), ('m', '7|8'), ('b', '150..160')], 1, COURBE),
    convient([ev(f'b+{z}+n{i}'.replace('+-', '-')) for i, z in enumerate(Z, 1)], [('b', '20..30'), *ALEA], 2, LOIN),
    convient([ev(f'b+{z}+n{i}'.replace('+-', '-')) for i, z in enumerate([-7, 8, -9, 9, 5, -8, 9, -6], 1)], [('b', '20..30'), *ALEA], 2, LOIN),
], delay=30, noeud=AJUSTEMENT)

# --- Objectif 18 : le point moyen, lu sur le nuage -----------------------------------------------------------------------


def moyen(n, pas):
    noms = 'ABCDE'[:n]
    dernier = f'{n}*gx-' + '-'.join(f'x{i}' for i in range(1, n))
    derniery = f'{n}*gy-' + '-'.join(f'y{i}' for i in range(1, n))
    vs = [('x1', '0..1'), *((f'x{i}', '{{eval:x%d+1}}..{{eval:x%d+2}}' % (i - 1, i - 1)) for i in range(2, n)), ('gx', '3..5'), (f'x{n}', 'eval:' + dernier),
          *((f'y{i}', '1..9') for i in range(1, n)), ('gy', '3..7'), (f'y{n}', 'eval:' + derniery)]
    if n == 5:  # écarts à la moyenne de somme nulle : le tirage direct échouait trop souvent
        vs = [('gx', '4|5'), ('p', '2..3'), ('c', '0|1'), ('x1', 'eval:gx-p-1'), ('x2', 'eval:gx-p'), ('x3', 'eval:gx-c'), ('x4', 'eval:gx+p'), ('x5', 'eval:gx+p+1+c'),
              ('gy', '4..6'), ('q', '1..4'), ('r', '1..4'), ('s', '0..3'), ('y1', 'eval:gy-q'), ('y2', 'eval:gy+r'), ('y3', 'eval:gy-s'), ('y4', 'eval:gy+1'), ('y5', 'eval:gy+q-r+s-1')]
    pts = [(m, '{{x%d}}' % i, '{{eval:%d*y%d}}' % (pas, i) if pas > 1 else '{{y%d}}' % i) for i, m in enumerate(noms, 1)]
    fig = '\n'.join(['```courbe', 'x: -1 ; 10', f'y: {-pas} ; {11 * pas}', f'grille: 1 ; {pas}', 'points: ' + ', '.join(f'{m}({a} ; {b})' for m, a, b in pts), 'taille: moyenne', f'description: Nuage de {n} points ; axe vertical gradué de {pas} en {pas}.', '```'])
    sx = '+'.join('{{x%d}}' % i for i in range(1, n + 1))
    sy = '+'.join('{{eval:%d*y%d}}' % (pas, i) for i in range(1, n + 1))
    m = n // 2 + 1
    return poser(f'Voici un nuage de ${n}$ points.\n\n{fig}\n\nLe point moyen de ce nuage est $G(?\\,;?)$.', vs,
                 [rep('gx', (f'{n}*gx', 'Somme non divisée', f'Tu as additionné les abscisses : divise par le nombre de points.'), (f'{pas}*gy', 'Coordonnées échangées', "La première coordonnée est la moyenne des abscisses."),
                      (f'(x1+x{n})/2', 'Milieu des extrêmes', 'Utilise les abscisses de tous les points, pas seulement la première et la dernière.')),
                  rep(f'{pas}*gy', (f'{n}*{pas}*gy', 'Somme non divisée', 'Tu as additionné les ordonnées : divise par le nombre de points.'), ('gx', 'Coordonnées échangées', 'La seconde coordonnée est la moyenne des ordonnées.'))],
                 ['On lit les coordonnées de chaque point, puis on calcule la moyenne des abscisses et celle des ordonnées.',
                  f'$x_G=\\dfrac{{ {sx} }}{{{n}}}={gras("gx")}$', f'$y_G=\\dfrac{{ {sy} }}{{{n}}}={gras(f"{pas}*gy")}$'],
                 'Lis les coordonnées de tous les points avant de calculer : une moyenne pour les abscisses, une autre pour les ordonnées.',
                 [f'x{n} > x{n - 1}', f'x{n} <= 9', f'y{n} >= 0', f'y{n} <= 10'])


modele('O18b-lire-puis-calculer', "Déterminer le point moyen d'un nuage", 'Coordonnées à lire sur le graphique ; quatre ou cinq points, axe vertical de 1 en 1 ou de 10 en 10.', '1GEN-008', [moyen(4, 1), moyen(5, 1), moyen(4, 10)], delay=90, noeud=MOYEN)
