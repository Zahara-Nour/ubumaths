"""Écrit les 10 modèles neufs des objectifs « La droite d'ajustement » (19 à 24), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-droite.py scripts/questions/1gen-objectifs-ajustement-droite
"""
import sys

from objectifs_ajustement_commun import AJUSTEMENT, COULEUR, bon, case, choix, distinctes, err, ev, gras, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], AJUSTEMENT)

# --- Objectif 19 : au jugé ---------------------------------------------------------------------------------------------
COULEURS = [('bleu', 'bleue'), ('rouge', 'rouge'), ('vert', 'verte'), ('orange', 'orange')]


def au_juge(place, sens):
    """Huit points : le premier est loin des autres ; la bonne droite est en position `place`."""
    a = 'a' if sens > 0 else '-a'
    ecart = 7 if sens > 0 else -7
    bruit = ['%d' % ecart, '-1', 'n3', 'n4', 'n5', 'n6', '-1' if sens < 0 else '1', '0']
    ys = [ev(f'({a})*{i}+b+({z})') for i, z in enumerate(bruit, 1)]
    droites = [(f'({ev(a)})*x+({{{{b}}}})', None),
               (f'({ev(a)})*x+({ev("b-5" if sens > 0 else "b+5")})', 'Cette droite a la bonne direction, mais presque tous les points sont du même côté.'),
               (f'({ev(f"-({a})")})*x+({ev(f"b+9*({a})")})', 'Cette droite ne va pas dans le sens du nuage.'),
               (f'({ev(f"{a}-({ecart})/7", "d")})*x+({ev(f"b+{ecart}+({ecart})/7")})', 'Cette droite joint le premier et le dernier point, mais elle passe loin des autres.')]
    ordre = droites[1:]
    ordre.insert(place, droites[0])
    lignes = [f'{f}(x) = {d}   {c[0]}   nom=d_{i}' for i, (f, (d, _), c) in enumerate(zip('fghk', ordre, COULEURS), 1)]
    fig = '\n'.join(['```courbe', 'x: 0 ; 9', 'y: 0 ; 26', 'grille: 1 ; 2', 'points: ' + ', '.join(f'{n}({i} ; {y})' for i, (n, y) in enumerate(zip('ABCDEFGH', ys), 1)), *lignes,
                     'taille: grande', 'description: Nuage de huit points et quatre droites : d₁ (bleue), d₂ (rouge), d₃ (verte), d₄ (orange).', '```'])
    vs = [('a', '1..2'), ('b', '4..6' if sens > 0 else '19..21'), *((f'n{i}', '-1..1') for i in (3, 4, 5, 6))]
    return poser(f'Quatre droites sont tracées sur ce nuage de points.\n\n{fig}\n\nLa droite qui ajuste le mieux ce nuage est :\n\n{choix([f"$d_{i}$" for i in range(1, 5)], melanger=False)}', vs,
                 [bon(place, {i: m for i, (_, m) in enumerate(ordre) if m}, 'Mauvaise droite')],
                 ["Une bonne droite d'ajustement suit la direction du nuage et passe près du plus grand nombre de points, avec des points de chaque côté.",
                  f'La droite $d_{place + 1}$ passe tout près de sept points sur huit ; un seul point est loin d\'elle.'],
                 'Écarte les droites qui ne vont pas dans la direction du nuage, puis celles qui passent loin de la plupart des points.')


modele('O19-choisir-au-juge', 'Choisir au jugé la droite qui ajuste le mieux un nuage', 'Quatre droites : la bonne, une décalée, une dans le mauvais sens, une qui joint le premier et le dernier point.', '1GEN-003',
       [au_juge(0, 1), au_juge(1, -1), au_juge(2, 1), au_juge(3, -1)], delay=45)

# --- Objectif 20 : équation d'une droite tracée ---------------------------------------------------------------------------
T20 = "Trouver l'équation d'une droite d'ajustement tracée au jugé : cas %d"
H20 = "Choisis deux points de la droite placés sur des nœuds du quadrillage. Le coefficient $a$ est l'écart vertical divisé par l'écart horizontal."
SIGNE_A = "Vérifie le signe : la droite monte-t-elle ou descend-elle ?"


def nuage_autour(a, b, xs, bruit):
    return ', '.join(f'{n}({x} ; {ev(f"{a}*{x}+{b}+({z})", "d")})' for n, x, z in zip('ABCDEFGH', xs, bruit))


def tracee(intro, axes, fenetre, grille, a, b, xs, vs, m, n, erreurs_b, bruit, conditions=()):
    """La droite y = ax + b passe par les nœuds d'abscisses m et n ; `a`, `b` : expressions."""
    fig = '\n'.join(['```courbe', f'x: {fenetre[0]}', f'y: {fenetre[1]}', f'grille: {grille}', f'axes: x = {axes[0]} ; y = {axes[1]}', f'points: {nuage_autour(a, b, xs, bruit)}',
                     f'f(x) = ({ev(a, "d")})*x+({ev(b, "d")})   rouge', 'taille: grande', 'description: Nuage de points et droite d\'ajustement tracée en rouge.', '```'])
    ym, yn = f'({a})*{m}+{b}', f'({a})*{n}+{b}'
    d = n - m
    return poser(f"{intro} On a tracé au jugé une droite d'ajustement, qui passe par des nœuds du quadrillage.\n\n{fig}\n\nL'équation de cette droite est $y=ax+b$, avec $a=?$ et $b=?$.", vs,
                 [rep(a, (f'{d}*({a})', 'Écart non divisé', "Tu as donné l'écart vertical : divise-le par l'écart horizontal."), (f'-({a})', 'Signe', SIGNE_A),
                      fmt='d'), rep(b, *erreurs_b, fmt='d')],
                 [f'On lit deux points de la droite : $({m}\\,;{ev(ym)})$ et $({n}\\,;{ev(yn)})$.', f'$a=\\dfrac{{ {ev(yn)}-{ev(ym)} }}{{ {n}-{m} }}={gras(a, "d")}$.',
                  (f'$b$ se lit sur l\'axe vertical, en $x=0$ : $b={gras(b)}$.' if m == 0 else f'Le premier point est sur la droite : ${ev(ym)}={ev(a, "d")}\\times{m}+b$, donc $b={gras(b, "d")}$.')], H20, conditions)


BR = ['1', '-1', '0', '1', '-1', '0']
RESSORT = ("On a suspendu des masses à un ressort et relevé sa longueur.", ('Masse (hg)', 'Longueur (cm)'))
BOUGIE = ("On a relevé la hauteur d'une bougie qui brûle.", ('Durée (h)', 'Hauteur (cm)'))
VENTE = ("On a relevé les ventes d'un magasin depuis son ouverture.", ('Mois', 'Ventes'))
lu1 = lambda a, b: (f'{a}+{b}', 'Lu en x = 1', "L'ordonnée à l'origine se lit pour x égal à 0, pas à 1.")
modele('O20a-l-ordonnee-a-l-origine-se-lit', T20 % 1, "L'axe des abscisses commence à 0 : b se lit sur l'axe vertical.", '1GEN-007', [
    tracee(*RESSORT, ('0 ; 9', '0 ; 20'), '1 ; 1', 'h/2', 'b', [1, 2, 4, 5, 6, 8], [('h', '1|2|3'), ('b', '3..6')], 0, 4, [lu1('h/2', 'b')], BR),
    tracee(*BOUGIE, ('0 ; 9', '0 ; 20'), '1 ; 1', '-h/2', 'b', [1, 2, 3, 5, 6, 8], [('h', '1|2|3'), ('b', '14..18')], 0, 4, [lu1('-h/2', 'b')], BR),
    tracee(*VENTE, ('0 ; 9', '0 ; 160'), '1 ; 10', '5*h', '10*c', [1, 3, 4, 5, 7, 8], [('h', '1|2|3'), ('c', '1..3')], 0, 4, [lu1('5*h', '10*c')], ['5', '-6', '4', '-5', '6', '-4']),
], level=2, delay=90)


def bord(a, b):
    return [(f'10*({a})+{b}', "Lu au bord du graphique", "L'axe des abscisses commence à 10 : ce que tu lis au bord n'est pas l'ordonnée pour x égal à 0."),
            (f'24*({a})+{b}', 'Signe', "Vérifie le signe : retire le produit de a par l'abscisse à l'ordonnée du point.")]


TEMP = ('On a relevé la température extérieure et le nombre de clients d\'un glacier.', ('Température (°C)', 'Clients'))
PRIX = ("On a relevé le prix d'un article et le nombre d'articles vendus.", ('Prix (€)', 'Ventes'))
TAILLE = ("On a relevé l'âge d'enfants et la distance de leur saut en longueur.", ('Âge (ans)', 'Distance (dm)'))
XS2 = [11, 12, 13, 15, 16, 18]
modele('O20b-l-ordonnee-a-l-origine-se-calcule', T20 % 2, "L'axe des abscisses commence à 10 : b se calcule avec deux points de la droite.", '1GEN-007', [
    tracee(*TEMP, ('10 ; 19', '0 ; 30'), '1 ; 2', 'h', 'c-12*h', XS2, [('h', '1|2'), ('c', '6|8|10')], 12, 16, bord('h', 'c-12*h'), ['1', '-2', '1', '2', '-1', '-1'], ['c-12*h != 0']),
    tracee(*PRIX, ('10 ; 19', '0 ; 30'), '1 ; 2', '-h', 'c+12*h', XS2, [('h', '1|2'), ('c', '20|22|24')], 12, 16, bord('-h', '(c+12*h)'), ['1', '-2', '1', '2', '-1', '-1']),
    tracee(*TAILLE, ('10 ; 19', '10 ; 40'), '1 ; 2', 'h/2', 'c-6*h', XS2, [('h', '1|3'), ('c', '16|18|20')], 12, 16, bord('h/2', 'c-6*h'), ['1', '-2', '1', '2', '-1', '-1'], ['c-6*h != 0']),
], level=2, delay=120)

# --- Objectif 21 : droite de Mayer ---------------------------------------------------------------------------------------
T21 = "Déterminer l'équation de la droite de Mayer : cas %d"
H21 = "Calcule le point moyen de chaque groupe. La droite de Mayer est celle qui passe par ces deux points."


def mayer(intro, tete, ordre, sens):
    """Six couples ; groupes : les trois plus petits x, les trois autres ; `ordre` : ordre des colonnes."""
    vs = [('m', '3..5'), ('p', '1..2'), ('d', '5|6'), ('r', '1..2'), ('a', '2..5'), ('g', '40..70'), ('q', '1..4'), ('s', '1..4'),
          ('k', f'eval:g{"+" if sens > 0 else "-"}a*d'), ('b', f'eval:g{"-" if sens > 0 else "+"}a*m')]
    xs = ['m-p', 'm', 'm+p', 'm+d-r', 'm+d', 'm+d+r']
    ys = ['g-q', 'g+q-1', 'g+1', 'k+s', 'k-s+2', 'k-2']
    a = 'a' if sens > 0 else '-a'
    ligne = lambda nom, v: f'| {nom} | ' + ' | '.join(f'${ev(v[j])}$' for j in ordre) + ' |'
    tab = f'{ligne(tete[0], xs)}\n' + '|---' * 7 + f'|\n{ligne(tete[1], ys)}'
    premiers, derniers = ordre[:3], ordre[3:]
    som = lambda v, js: '+'.join(f'({v[j]})' for j in js)
    faux = []
    if ordre != [0, 1, 2, 3, 4, 5]:
        den = f'({som(xs, derniers)}-({som(xs, premiers)}))'
        faux = [(f'round(100*({som(ys, derniers)}-({som(ys, premiers)}))/{den})/100', 'Colonnes non triées', "Range d'abord les colonnes selon les valeurs de x : le premier groupe contient les trois plus petites.")]
    return poser(f"{intro}\n\n{tab}\n\nPour la droite de Mayer, le premier groupe contient les trois plus petites valeurs de $x$, le second les trois autres. L'équation de cette droite est $y=ax+b$, avec $a=?$ et $b=?$.", vs,
                 [rep(a, (f'k-g', 'Écart non divisé', "Tu as donné l'écart des ordonnées : divise-le par l'écart des abscisses des deux points moyens."), (f'-({a})', 'Signe', "Vérifie le signe : calcule les deux écarts dans le même ordre."), *faux, fmt='d'),
                  rep('b', ('g', 'Ordonnée du premier point moyen', "Tu as donné l'ordonnée du premier point moyen : b est l'ordonnée pour x égal à 0."),
                      (f'g+m*({a})', 'Signe', "Vérifie le signe : retire le produit de a par l'abscisse du point moyen."), fmt='d')],
                 [f'Premier groupe : abscisses ${ev(xs[0])}$, ${ev(xs[1])}$, ${ev(xs[2])}$ ; point moyen $G_1({{{{m}}}}\\,;{{{{g}}}})$.',
                  f'Second groupe : abscisses ${ev(xs[3])}$, ${ev(xs[4])}$, ${ev(xs[5])}$ ; point moyen $G_2({ev("m+d")}\\,;{{{{k}}}})$.',
                  f'$a=\\dfrac{{ {{{{k}}}}-{{{{g}}}} }}{{ {ev("m+d")}-{{{{m}}}} }}={gras(a)}$.', f'$G_1$ est sur la droite : ${{{{g}}}}={ev(a)}\\times{{{{m}}}}+b$, donc $b={gras("b")}$.'], H21)


MAGASIN = ("Le tableau donne, pour six magasins, le nombre $x$ de vendeurs et le nombre $y$ de clients par heure.", ('$x$', '$y$'))
VOITURE = ("Le tableau donne, pour six voitures d'occasion, l'âge $x$ (en années) et le prix $y$ (en centaines d'euros).", ('$x$', '$y$'))
SERRE = ("Le tableau donne, pour six plants, la durée $x$ d'éclairage par jour (en heures) et la hauteur $y$ (en cm).", ('$x$', '$y$'))
modele('O21a-tableau-range', T21 % 1, 'Tableau déjà rangé selon x.', '1GEN-007', [mayer(*MAGASIN, [0, 1, 2, 3, 4, 5], 1), mayer(*VOITURE, [0, 1, 2, 3, 4, 5], -1), mayer(*SERRE, [0, 1, 2, 3, 4, 5], 1)], level=2, delay=180)
modele('O21b-tableau-a-ranger', T21 % 2, 'Tableau non rangé : il faut trier avant de faire les groupes.', '1GEN-007', [mayer(*MAGASIN, [3, 0, 5, 1, 4, 2], 1), mayer(*VOITURE, [1, 5, 0, 4, 2, 3], -1), mayer(*SERRE, [4, 1, 3, 0, 2, 5], 1)], level=2, delay=180)

# --- Objectif 22 : équation donnée par la calculatrice ----------------------------------------------------------------------


def machine(intro, sa, sb):
    """La calculatrice affiche a et b à quatre décimales ; on écrit l'équation avec les coefficients arrondis au centième."""
    a, b = f'{sa}round(u/100)/100', f'{sb}round(v/100)/100'
    signe = lambda s, x: ev(f'{s}{x}', 'd')
    eq = lambda p, q: '%sx%s' % (ev(p, 'd'), ev(q, 'd;+'))
    c = case(eq(a, b), [err(eq(b, a), 'Coefficients échangés', "Tu as échangé les deux coefficients : a multiplie x."),
                        err(eq(f'{sa}(u-mod(u,100))/10000', f'{sb}(v-mod(v,100))/10000'), 'Troncature', "Tu as coupé les décimales : pour arrondir, regarde le chiffre des millièmes.")], {'pattern': 'u'})
    c['acceptDecimal'] = True
    c['_cond'] = ['mod(u,100) > 50', 'mod(v,100) > 50', 'mod(u,10) != 0', 'mod(v,10) != 0', 'abs(u-v) > 200']
    return poser(f"{intro} La calculatrice donne, pour la droite d'ajustement $y=ax+b$ :\n\n$a={signe(sa, 'u/10000')}$ et $b={signe(sb, 'v/10000')}$.\n\nAvec des coefficients arrondis au centième, l'équation de cette droite est $y=?$.", [('u', '1111..39999'), ('v', '11111..89999')], [c],
                 [f'Au centième : $a\\approx{ev(a, "d")}$ et $b\\approx{ev(b, "d")}$.', f'On remplace $a$ et $b$ dans $y=ax+b$ : $y={COULEUR % eq(a, b)}$.'],
                 "Arrondis chaque coefficient, puis place-le dans l'équation : lequel multiplie x ?")


modele('O22-equation-de-la-calculatrice', "Écrire l'équation de la droite d'ajustement donnée par la calculatrice", 'Coefficients à arrondir au centième, positifs ou négatifs.', '1GEN-007', [
    machine("On a saisi l'âge et la taille de plusieurs enfants.", '', ''), machine('On a saisi le prix et les ventes de plusieurs articles.', '-', ''), machine('On a saisi la température et la consommation de boissons fraîches de plusieurs journées.', '', '-'),
], delay=60, options={'constraints': {'form': 'off', 'spaces': 'off'}})

# --- Objectif 23 : droite passant par le point moyen --------------------------------------------------------------------------
T23 = "Déterminer une droite d'ajustement qui passe par le point moyen : cas %d"
H23 = "Le point moyen est sur la droite : ses coordonnées vérifient l'équation. Que devient l'équation quand tu remplaces x et y ?"


def par_g(intro, sens, tableau):
    a = 'h/2' if sens > 0 else '-h/2'
    b = f'gy-({a})*gx'
    vs = [('h', '1|3|5|7'), ('gx', '4..8'), ('gy', '20..50')]
    erreurs = [(f'gy+({a})*gx', 'Signe', "Vérifie le signe : retire le produit de a par l'abscisse du point moyen."), ('gy', 'Ordonnée du point moyen', "Tu as donné l'ordonnée du point moyen : b est l'ordonnée pour x égal à 0."),
               (f'gx-({a})*gy', 'Coordonnées échangées', "Tu as échangé les coordonnées du point moyen : la première remplace x.")]
    etapes = []
    if tableau:
        vs += [('p', '1..2'), ('q', 'eval:(h*(p+1)+mod(h*(p+1),2))/2'), ('r', 'eval:(h+1)/2'), ('t', 'eval:(h*p+mod(h*p,2))/2'), ('s', '0..1')]
        xs = ['gx-p-1', 'gx-1', 'gx', 'gx+p', 'gx+2']
        moins, plus = ('-', '+') if sens > 0 else ('+', '-')
        ys = [f'gy{moins}q', f'gy{moins}r', f'gy{moins}s', f'gy{plus}t', f'gy{plus}(q+r+s-t)']
        ligne = lambda nom, v: f'| {nom} | ' + ' | '.join(f'${ev(x)}$' for x in v) + ' |'
        donnee = f'{ligne("$x$", xs)}\n' + '|---' * 6 + f'|\n{ligne("$y$", ys)}'
        somme = lambda v: '+'.join(ev(x) for x in v)
        etapes = [f'$x_G=\\dfrac{{ {somme(xs)} }}{{5}}={{{{gx}}}}$ et $y_G=\\dfrac{{ {somme(ys)} }}{{5}}={{{{gy}}}}$.']
        erreurs[2] = (f'{ys[0]}-({a})*({xs[0]})', 'Premier point du tableau', 'La droite passe par le point moyen, pas par le premier point du tableau.')
    else:
        donnee = 'Le point moyen du nuage est $G({{gx}}\\,;{{gy}})$.'
    return poser(f"{intro}\n\n{donnee}\n\nOn ajuste ce nuage par la droite de coefficient directeur ${ev(a, 'd')}$ qui passe par son point moyen. Son équation est $y={ev(a, 'd')}x+b$, avec $b=?$.", vs,
                 [rep(b, *erreurs, fmt='d')], [*etapes, f'Le point moyen est sur la droite : ${{{{gy}}}}={ev(a, "d")}\\times{{{{gx}}}}+b$.', f'Donc $b={gras(b, "d")}$.'], H23, ['gx-p-1 != gx-1'] if tableau else [])


C23 = [("On étudie le nombre $x$ d'heures de pratique par semaine et le score $y$ obtenu à un jeu.", 1), ("On étudie l'âge $x$ d'une batterie (en années) et son autonomie $y$ (en heures).", -1), ("On étudie la surface $x$ d'un potager (en dizaines de m²) et la récolte $y$ (en kg).", 1)]
modele('O23a-point-moyen-donne', T23 % 1, 'Coefficient directeur et point moyen donnés.', '1GEN-007', [par_g(*c, False) for c in C23], delay=75)
modele('O23b-point-moyen-a-calculer', T23 % 2, 'Coefficient directeur donné, point moyen à calculer à partir du tableau.', '1GEN-007', [par_g(*c, True) for c in C23], level=2, delay=150)

# --- Objectif 24 : interpréter les coefficients ----------------------------------------------------------------------------
T24 = "Interpréter un coefficient d'une droite d'ajustement : cas %d"
H24 = "Dans l'équation, quel nombre donne y quand x vaut 0 ? Et de combien change y quand x augmente de 1 ?"


def interpreter(intro, sens, quel, options, messages):
    eq = f'$y={"-" if sens < 0 else ""}{{{{eval:u/10;d}}}}x+{{{{b}}}}$'
    nombre = f'${"-" if sens < 0 else ""}{{{{eval:u/10;d}}}}$' if quel == 'a' else '${{b}}$'
    return poser(f"{intro} Une droite d'ajustement a pour équation {eq}.\n\nDans cette équation, le nombre {nombre} signifie que :\n\n{choix(options)}", [('u', '12..48'), ('b', '60..95')],
                 [bon(0, dict(enumerate(messages, 1)), 'Mauvaise interprétation')],
                 [("Le coefficient directeur dit de combien $y$ change, environ, quand $x$ augmente de $1$." if quel == 'a' else "Le nombre $b$ est la valeur de $y$ donnée par la droite quand $x$ vaut $0$."), f'Donc : {options[0]}.'], H24, ['mod(u,10) != 0'])


D = '${{eval:u/10;d}}$'
B = '${{b}}$'
ORIGINE, MULT, POURC = "Tu as décrit l'ordonnée à l'origine, la valeur pour x égal à 0.", 'Le coefficient directeur dit ce qui est ajouté à chaque fois, pas ce qui multiplie.', "Le coefficient directeur est exprimé dans l'unité de y, pas en pourcentage."
modele('O24a-que-signifie-a', T24 % 1, 'Interpréter le coefficient directeur, positif ou négatif.', '1GEN-003', [
    interpreter("On étudie le nombre $y$ d'abonnés à une chaîne (en milliers) en fonction du nombre $x$ de mois écoulés.", 1, 'a',
                [f'la chaîne gagne environ {D} milliers d\'abonnés par mois', f'la chaîne avait {D} milliers d\'abonnés au départ', f'le nombre d\'abonnés est multiplié par {D} chaque mois', f'la chaîne gagne environ {D} % d\'abonnés par mois'], [ORIGINE, MULT, POURC]),
    interpreter("On étudie l'autonomie $y$ d'une batterie (en heures) en fonction de son âge $x$ (en années).", -1, 'a',
                [f'la batterie perd environ {D} heures d\'autonomie par an', f'la batterie gagne environ {D} heures d\'autonomie par an', f'la batterie neuve a {D} heures d\'autonomie', f'la batterie perd environ {D} % d\'autonomie par an'], ['Le coefficient est négatif : quand x augmente, y diminue.', ORIGINE, POURC]),
    interpreter("On étudie la consommation $y$ de chauffage d'une maison (en kWh par jour) en fonction de la température extérieure $x$ (en °C).", -1, 'a',
                [f'pour un degré de plus dehors, la maison consomme environ {D} kWh de moins par jour', f'pour un degré de plus dehors, la maison consomme environ {D} kWh de plus par jour', f'quand il fait $0$ °C dehors, la maison consomme environ {D} kWh par jour', f'pour un degré de plus dehors, la consommation est divisée par {D}'], ['Le coefficient est négatif : quand x augmente, y diminue.', ORIGINE, 'Le coefficient directeur dit ce qui est retiré à chaque fois, pas ce qui divise.']),
], delay=60)
PENTE, MOYENNE, LIMITE = "Tu as décrit le coefficient directeur, celui qui multiplie x.", "Ce nombre n'est pas une moyenne des données : c'est la valeur de y pour x égal à 0.", "Une droite d'ajustement ne donne ni maximum ni minimum."
modele('O24b-que-signifie-b', T24 % 2, "Interpréter l'ordonnée à l'origine.", '1GEN-003', [
    interpreter("On étudie le nombre $y$ d'abonnés à une chaîne (en milliers) en fonction du nombre $x$ de mois écoulés.", 1, 'b',
                [f'au départ, la droite donne environ {B} milliers d\'abonnés', f'la chaîne gagne environ {B} milliers d\'abonnés par mois', f'la chaîne a eu en moyenne {B} milliers d\'abonnés', f'la chaîne ne dépassera pas {B} milliers d\'abonnés'], [PENTE, MOYENNE, LIMITE]),
    interpreter("On étudie l'autonomie $y$ d'une batterie (en heures) en fonction de son âge $x$ (en années).", -1, 'b',
                [f'pour une batterie neuve, la droite donne environ {B} heures d\'autonomie', f'la batterie perd environ {B} heures d\'autonomie par an', f'la batterie a en moyenne {B} heures d\'autonomie', f'l\'autonomie ne descendra pas sous {B} heures'], [PENTE, MOYENNE, LIMITE]),
    interpreter("On étudie la consommation $y$ de chauffage d'une maison (en kWh par jour) en fonction de la température extérieure $x$ (en °C).", -1, 'b',
                [f'quand il fait $0$ °C dehors, la droite donne environ {B} kWh par jour', f'pour un degré de plus dehors, la maison consomme environ {B} kWh de moins', f'la maison consomme en moyenne {B} kWh par jour', f'la maison ne consomme jamais plus de {B} kWh par jour'], [PENTE, MOYENNE, LIMITE]),
], delay=60)
