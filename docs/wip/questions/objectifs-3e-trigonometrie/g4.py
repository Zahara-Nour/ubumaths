"""Écrit les 10 modèles neufs du groupe « Résoudre un problème avec la trigonométrie » (objectifs 13 à 16).

Usage : python3 docs/wip/questions/objectifs-3e-trigonometrie/g4.py scripts/questions/3-objectifs-trigonometrie-problemes
Situations différentes de celles des modèles publiés (rivière, latitude, arbre, falaise, toboggan, route, rampe d'accès).
Figures à l'échelle : le sol est le côté adjacent horizontal, sauf mention contraire.
"""
import sys

from commun import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], LONG, G))
DROITE, GAUCHE = (0, 1), (180, -1)  # l'angle au sol est à gauche, ou à droite
GARDE = 'Garde les valeurs exactes dans la calculatrice jusqu\'au dernier calcul.'
TOT = ('Arrondi trop tôt', 'Tu as arrondi un résultat avant la fin. Garde les valeurs exactes dans la calculatrice.')

# --- 13 : hauteur ou distance ------------------------------------------------------------------------------------------------
modele('O13a-hauteur', 'Calculer une hauteur ou une distance avec la trigonométrie : cas 1', 'Une hauteur.', '3-061', [
    longueur('tan', ('S', 'P', 'T'), 'opp', *DROITE, 'm', 'Depuis un point $P$ du sol, Léna voit le sommet $T$ d\'un clocher. Le clocher $[ST]$ est vertical et le sol est horizontal.',
             'Calcule la hauteur du clocher, c\'est-à-dire', b='25..62', k='12..60'),
    longueur('sin', ('S', 'P', 'B'), 'opp', *GAUCHE, 'm', 'Un ballon $B$ est attaché au point $P$ du sol par une corde $[PB]$ bien tendue. Il flotte juste au-dessus du point $S$ du sol horizontal.',
             'Calcule la hauteur du ballon, c\'est-à-dire', b='40..72', k='10..40')], delay=150)
modele('O13b-distance-au-sol', 'Calculer une hauteur ou une distance avec la trigonométrie : cas 2', 'Une distance au sol.', '3-061', [
    longueur('tan', ('F', 'B', 'H'), 'adj', *DROITE, 'm', 'Depuis son bateau $B$ en mer, un marin voit le haut $H$ d\'un phare. Le phare $[FH]$ est vertical et la mer est horizontale.',
             'Calcule la distance du bateau au phare, c\'est-à-dire', b='14..35', k='20..65'),
    longueur('tan', ('S', 'D', 'R'), 'opp', -90, 1, 'm', 'Un drone $D$ vole juste au-dessus du point $S$ du sol horizontal. Il filme un rocher $R$ posé au sol.',
             'Calcule la distance du rocher au point $S$ du sol, c\'est-à-dire', b='25..65', k='20..90')], level=2, delay=150)
modele('O13c-longueur-en-pente', 'Calculer une hauteur ou une distance avec la trigonométrie : cas 3', 'Une longueur en pente.', '3-061', [
    longueur('sin', ('S', 'A', 'D'), 'hyp', *DROITE, 'm', 'Une tyrolienne part d\'une plateforme $D$ et arrive au point $A$ du sol. La plateforme est juste au-dessus du point $S$ du sol horizontal.',
             'Calcule la longueur de la tyrolienne, c\'est-à-dire', b='14..40', k='8..30'),
    longueur('cos', ('M', 'C', 'H'), 'hyp', *GAUCHE, 'm', 'Un câble tendu relie le haut $H$ d\'un mât vertical $[HM]$ à un anneau $C$ fixé au sol horizontal.',
             'Calcule la longueur du câble, c\'est-à-dire', b='40..70', k='5..25')], level=2, delay=150)

# --- 14 : un angle ---------------------------------------------------------------------------------------------------------------
modele('O14a-pente-longueur-connue', 'Calculer l\'angle d\'une pente, d\'une rampe ou d\'une échelle : cas 1', 'La longueur en pente est connue.', '3-061', [
    mesure('cos', ('S', 'P', 'H'), *DROITE, 'm', 'Une échelle $[PH]$ est posée contre un mur vertical. Son pied $P$ est sur le sol horizontal et $S$ est le bas du mur.',
           'Calcule la mesure de l\'angle entre l\'échelle et le sol, c\'est-à-dire', ('10..30', '30..70'), entre=(50, 78)),
    mesure('sin', ('S', 'B', 'H'), *GAUCHE, 'm', 'Un escalator $[BH]$ monte du point $B$ jusqu\'au point $H$ de l\'étage. Le point $S$ est juste au-dessous de $H$ au niveau du sol.',
           'Calcule la mesure de l\'angle entre l\'escalator et le sol, c\'est-à-dire', ('30..80', '80..180'), entre=(20, 40))], noeud=ANGLE, delay=150)
modele('O14b-pente-hauteur-et-distance', 'Calculer l\'angle d\'une pente, d\'une rampe ou d\'une échelle : cas 2', 'La hauteur et la distance au sol sont connues.', '3-061', [
    mesure('tan', ('M', 'A', 'T'), *DROITE, 'm', 'Un toit monte du bord $A$ jusqu\'au sommet $T$ de la maison. Le point $M$ est juste au-dessous de $T$ à la même hauteur que $A$ sur la figure.',
           'Calcule la mesure de l\'angle entre le toit et l\'horizontale, c\'est-à-dire', ('15..50', '30..70'), entre=(22, 44)),
    mesure('tan', ('S', 'D', 'H'), *GAUCHE, 'm', 'Un tremplin de skate $[DH]$ part du sol en $D$ et monte jusqu\'au point $H$ juste au-dessus du point $S$ du sol.',
           'Calcule la mesure de l\'angle entre le tremplin et le sol, c\'est-à-dire', ('8..25', '20..50'), entre=(15, 43))], noeud=ANGLE, delay=150)

# --- 15 : une règle est-elle respectée ? ------------------------------------------------------------------------------------------------


def regle_angle(f, noms, sens, texte, question, entre, lo, hi, plages, raison):
    """`entre` : bornes de l'angle tiré ; la règle demande un angle de `lo` à `hi` degrés."""
    c = cotes(noms)
    haut, bas = FN[f]
    x = f'a{f}(m/n){INV}'
    oui = entre[0] >= lo and entre[1] <= hi
    return qcm(f'{texte} On donne :\n\n{puces(long(c[haut], E("m"), "m") + " et " + long(c[bas], E("n"), "m"))}\n\n{triangle(noms, x, *sens)}\n\n{question}', ['Oui', 'Non'], 0 if oui else 1,
               {(1 if oui else 0): (('Non à tort', 'Calcule l\'angle avec le sol : il est bien dans l\'intervalle demandé.') if oui
                                    else ('Oui à tort', 'La figure ne suffit pas. Calcule l\'angle avec le sol : il n\'est pas dans l\'intervalle demandé.'))},
               [var('mm', plages[0]), var('nn', plages[1]), var('m', 'eval:mm/10'), var('n', 'eval:nn/10')],
               [*etapes_mesure(f, noms, x), raison], 'Calcule l\'angle avec le sol à partir des deux longueurs connues, puis compare-le à la règle.',
               ['mm < nn', f'{x} >= {entre[0]}', f'{x} <= {entre[1]}'])


ECH = ('Une échelle $[PH]$ est posée contre un mur vertical $[SH]$ sur un sol horizontal. Pour la sécurité, elle doit faire un angle compris entre $65^{\\circ}$ et $75^{\\circ}$ avec le sol.',
       'La règle de sécurité est-elle respectée ?')
ESC = ('Un escalier monte du point $A$ au point $H$ juste au-dessus du point $S$ du sol horizontal. La norme demande que son angle avec le sol soit compris entre $25^{\\circ}$ et $35^{\\circ}$ inclus.',
       'La norme est-elle respectée ?')
PECH, PESC = ('8..32', '30..70'), ('15..40', '30..60')
NE, NS = ('S', 'P', 'H'), ('S', 'A', 'H')
OK_E, OK_S = 'Cet angle est compris entre 65° et 75° : la règle est respectée.', 'Cet angle est compris entre 25° et 35° : la norme est respectée.'
modele('O15a-regle-sur-un-angle', 'Vérifier une règle de sécurité ou une norme : cas 1', 'On compare un angle à la règle.', '3-061', [
    regle_angle('cos', NE, DROITE, *ECH, (66, 74), 65, 75, PECH, OK_E),
    regle_angle('cos', NE, DROITE, *ECH, (55, 63), 65, 75, PECH, 'Cet angle est plus petit que 65° : l\'échelle est trop inclinée, son pied pourrait glisser. La règle n\'est pas respectée.'),
    regle_angle('cos', NE, GAUCHE, *ECH, (77, 82), 65, 75, PECH, 'Cet angle est plus grand que 75° : l\'échelle est trop droite, elle pourrait basculer. La règle n\'est pas respectée.'),
    regle_angle('tan', NS, GAUCHE, *ESC, (26, 34), 25, 35, PESC, OK_S),
    regle_angle('tan', NS, DROITE, *ESC, (37, 43), 25, 35, PESC, 'Cet angle est plus grand que 35° : l\'escalier est trop raide. La norme n\'est pas respectée.')], level=2, noeud=ANGLE, delay=180)


def regle_longueur(f, noms, sens, cherche, texte, question, comparer, oui, b, k, fin):
    """`comparer` : (signe de la règle, valeur)."""
    c = cotes(noms)
    signe, borne = comparer
    x = f'k*{f_de(f, "b")}'
    vrai = f'{x} {signe} {borne}'
    marge = [f'abs(10*({x})-round(10*({x}))) > 0.001', vrai if oui else f'{x} {">" if signe == "<=" else "<"} {borne}', f'abs({x}-{borne}) >= {borne}*0.04', f'abs({x}-{borne}) <= {borne}*0.35']
    return qcm(f'{texte} On donne :\n\n{puces(long(c["hyp"], "{{k}}", "m") + f" et ${hat(noms)}={deg(chr(123) * 2 + chr(98) + chr(125) * 2)}$")}\n\n{triangle(noms, "b", *sens)}\n\n{question}', ['Oui', 'Non'], 0 if oui else 1,
               {(1 if oui else 0): (('Non à tort', 'Ne compare pas la longueur donnée à la règle : calcule d\'abord la bonne longueur avec la trigonométrie.') if oui
                                    else ('Oui à tort', 'La figure ne suffit pas. Calcule la longueur demandée par la règle, puis compare.'))},
               [var('b', b), var('k', k)], [*etapes_longueur(f, noms, cherche, 'm', x), fin], 'Quelle longueur la règle demande-t-elle de vérifier ? Calcule-la avec la trigonométrie, puis compare.', marge)


CERF = ('Un cerf-volant $C$ est tenu au point $P$ par un fil bien tendu. Il vole juste au-dessus du point $S$ du sol horizontal. Il est interdit de voler à plus de $50$ mètres de hauteur.',
        'Ce cerf-volant respecte-t-il la règle ?', ('<=', 50))
HAUB = ('Un câble $[CH]$ tient un mât vertical $[HM]$ sur un sol horizontal. Pour la sécurité, le câble doit être fixé au sol à au moins $6$ mètres du pied $M$ du mât.',
        'La règle de sécurité est-elle respectée ?', ('>=', 6))
NC, NM = ('S', 'P', 'C'), ('M', 'C', 'H')
modele('O15b-regle-sur-une-longueur', 'Vérifier une règle de sécurité ou une norme : cas 2', 'On compare une longueur à la règle.', '3-061', [
    regle_longueur('sin', NC, DROITE, 'opp', *CERF, True, '30..65', '52..80', 'Cette hauteur ne dépasse pas 50 mètres : la règle est respectée.'),
    regle_longueur('sin', NC, GAUCHE, 'opp', *CERF, False, '40..72', '52..80', 'Cette hauteur dépasse 50 mètres : la règle n\'est pas respectée.'),
    regle_longueur('cos', NM, DROITE, 'adj', *HAUB, True, '40..70', '9..20', 'Cette distance est d\'au moins 6 mètres : la règle est respectée.'),
    regle_longueur('cos', NM, GAUCHE, 'adj', *HAUB, False, '45..75', '9..20', 'Cette distance est plus petite que 6 mètres : la règle n\'est pas respectée.')], level=2, delay=180)

# --- 16a : différence de deux hauteurs -----------------------------------------------------------------------------------------------------


def R(x):
    return f'({x})*\\pi/180'


def deux_visees(noms, gauche):
    """P au sol, [SB] puis [BH] sur la même verticale ; angles `a` et `b` en P."""
    p, s, bas, h = noms
    w = f'min(8,5.6/tan({R("b")}))'

    def X(e):
        return arr(f'1+{e}' if gauche else f'9-{e}')
    cote, loin = ('gauche', 'droite') if gauche else ('droite', 'gauche')
    l = [f'{p} = point({1 if gauche else 9}, 1, etiquette="{cote}")', f'{s} = point({X(w)}, 1, etiquette="bas-{loin}")',
         f'{bas} = point({X(w)}, {arr(f"1+{w}*tan({R(chr(97))})")}, etiquette="{loin}")', f'{h} = point({X(w)}, {arr(f"1+{w}*tan({R(chr(98))})")}, etiquette="haut")',
         f'segment({p}, {s})', f'segment({s}, {h})', f'segment({p}, {bas})', f'segment({p}, {h})', f'angle({p}, {s}, {h}, marque="carre")']
    return bloc(l, f'Point {p} au sol, points {s}, {bas}, {h} sur une même verticale.', '7.4')


def difference(noms, gauche, texte, phrase):
    p, s, bas, h = noms
    A, B = f'tan({R("a")})', f'tan({R("b")})'
    PS, SB, SH, BH = (''.join(sorted(x)) for x in (p + s, s + bas, s + h, bas + h))
    ha, hb = hat((s, p, bas)), hat((s, p, h))
    x = f'k*({B}-{A})'
    faux = [(f'k*{B}', 'Calcul arrêté trop tôt', f'C\'est la hauteur totale {SH}. Il reste à soustraire la hauteur {SB}.'),
            (f'k*tan({R("b-a")})', 'Angles soustraits', 'On ne peut pas soustraire les angles : calcule les deux hauteurs, puis leur différence.'),
            (f'k*({B}+{A})', 'Somme au lieu de différence', f'{bas} est entre {s} et {h} : il faut soustraire les deux hauteurs, pas les ajouter.')]
    return variation(f'{texte} On donne :\n\n{puces(long(PS, "{{k}}", "m"), f"${ha}={deg(chr(123) * 2 + chr(97) + chr(125) * 2)}$ et ${hb}={deg(chr(123) * 2 + chr(98) + chr(125) * 2)}$")}\n\n{deux_visees(noms, gauche)}\n\n'
                     f'{phrase} ${BH}$ arrondie au dixième. {GARDE}\n\n${BH}\\approx ?~\\unit{{m}}$',
                     [var('a', '20..50'), var('b', '28..62'), var('k', '10..50')], [reponse(x, faux, libres=[(f'round(10*k*{B})/10-round(10*k*{A})/10', *TOT)])],
                     [f'Les triangles ${p}{s}{bas}$ et ${p}{s}{h}$ sont rectangles en ${s}$ et on connaît leur côté adjacent $[{PS}]$ : on utilise la tangente.',
                      f'$${SB}={{{{k}}}}\\times\\tan({deg("{{a}}")})\\approx {E(f"round(1000*k*{A})/1000")}$$', f'$${SH}={{{{k}}}}\\times\\tan({deg("{{b}}")})\\approx {E(f"round(1000*k*{B})/1000")}$$',
                      f'$${BH}={SH}-{SB}$$', environ(BH, x, 'm') + ' au dixième près.'],
                     'Il y a deux triangles rectangles, qui ont un côté commun au sol. Calcule une hauteur dans chacun.', [*conditions(x, faux), 'a != 45', 'b != 45', 'b-a >= 6', 'b-a <= 20'])


modele('O16a-difference-de-hauteurs', 'Résoudre un problème de trigonométrie en plusieurs étapes : cas 1', 'Différence de deux hauteurs.', '3-061', [
    difference('PSBH', True, 'Une antenne $[BH]$ est posée sur le toit d\'un immeuble $[SB]$ vertical. Du point $P$ du sol, on vise le bas et le haut de l\'antenne.', 'Calcule la hauteur de l\'antenne, c\'est-à-dire'),
    difference('PSCT', False, 'Une statue $[CT]$ est posée sur une colonne $[SC]$ verticale. Du point $P$ du sol, Hugo vise les pieds et la tête de la statue.', 'Calcule la hauteur de la statue, c\'est-à-dire')],
    level=3, delay=240)

# --- 16b : une longueur, puis une durée ou un prix --------------------------------------------------------------------------------------------


def suite_calcul(f, noms, sens, texte, donnee, phrase, unite, variables, cherche_nom, diviser, faux_plus, derniere, cond):
    """Longueur de l'hypoténuse (k divisé par cos ou sin de b), puis division ou produit par `v`."""
    c = cotes(noms)
    connu = FN[f][0]
    L = f'k/{f_de(f, "b")}'
    x = f'{L}/v' if diviser else f'{L}*v'
    faux = [(L, 'Calcul arrêté trop tôt', f'C\'est la longueur {c["hyp"]}, en mètres. Il reste un calcul pour répondre à la question.'), *faux_plus]
    libres = [] if diviser else [(f'round({L})*v', *TOT)]  # durée : arrondir la longueur au mètre ne change presque jamais la réponse
    return variation(f'{texte} On donne :\n\n{puces(long(c[connu], "{{k}}", "m") + f" et ${hat(noms)}={deg(chr(123) * 2 + chr(98) + chr(125) * 2)}$")}\n\n{triangle(noms, "b", *sens)}\n\n{donnee} {phrase} {GARDE}\n\n{cherche_nom} $\\approx ?$ {unite}',
                     variables, [reponse(x, faux, 0, libres=libres)],
                     [*etapes_longueur(f, noms, 'hyp', 'm', L)[:-1], environ(c['hyp'], L, 'm') + ' pour cette longueur.', derniere.replace('@', E(f'round({x})'))],
                     'Calcule d\'abord la longueur en pente avec la trigonométrie. Ensuite, utilise l\'autre renseignement de l\'énoncé.', [*conditions(x, faux, 0), *cond])


TEL = suite_calcul('sin', ('S', 'B', 'H'), DROITE, 'Une cabine de téléphérique monte en ligne droite de la gare $B$ à la gare $H$ qui est juste au-dessus du point $S$ de la figure.',
                   'La cabine avance de ${{v}}$ mètres par seconde.', 'Calcule la durée du trajet arrondie à la seconde.', 'secondes',
                   [var('b', '18..45'), var('k', '120..480'), var('v', '4..9')], 'Durée', True,
                   [('k/v', 'Dénivelé pris pour la longueur', 'La cabine ne monte pas à la verticale : il faut diviser la longueur du trajet, pas la hauteur.'),
                    (f'k/{f_de("sin", "b")}*v', 'Multiplication au lieu de division', 'Pour une durée, on divise la longueur par la vitesse.')],
                   'On divise cette longueur par la vitesse : la durée est d\'environ @ secondes.', [f'k/{f_de("sin", "b")} < 1000'])
CAB = suite_calcul('cos', ('S', 'A', 'D'), GAUCHE, 'Un parc installe un câble droit $[AD]$ entre le point $A$ du sol et une plateforme $D$ située juste au-dessus du point $S$ du sol horizontal.',
                   'Le câble coûte ${{v}}$ euros par mètre.', 'Calcule le prix du câble arrondi à l\'euro.', 'euros',
                   [var('b', '20..50'), var('k', '20..80'), var('v', '4..15')], 'Prix', False,
                   [('k*v', 'Distance au sol prise pour la longueur', 'Le câble est en pente : il est plus long que la distance au sol. Calcule d\'abord sa longueur.'),
                    (f'k*{f_de("cos", "b")}*v', 'Multiplication au lieu de division', 'Le câble est l\'hypoténuse : elle est au dénominateur, on divise par le cosinus.')],
                   'On multiplie cette longueur par le prix d\'un mètre : le câble coûte environ @ euros.', [])
modele('O16b-longueur-puis-duree-ou-prix', 'Résoudre un problème de trigonométrie en plusieurs étapes : cas 2', 'Une longueur, puis une durée ou un prix.', '3-061', [TEL, CAB], level=3, delay=240)

# --- 16c : un angle, puis une longueur dans un autre triangle -------------------------------------------------------------------------------------


def paralleles(noms, al, rapport, gauche):
    """Petit triangle S P H et grand triangle S Q K, [PH] et [QK] parallèles, angle `al` au sol."""
    s, p, h, qq, k = noms
    Lg = f'min(7.6/cos({al}),5.6/sin({al}))'

    def X(e):
        return arr(f'9-{e}' if gauche else f'1+{e}')
    mur, pied = ('droite', 'gauche') if gauche else ('gauche', 'droite')
    l = [f'{s} = point({9 if gauche else 1}, 1, etiquette="bas-{mur}")', f'{qq} = point({X(f"{Lg}*cos({al})")}, 1, etiquette="bas-{pied}")', f'{k} = point({9 if gauche else 1}, {arr(f"1+{Lg}*sin({al})")}, etiquette="{mur}")',
         f'{p} = point({X(f"{rapport}*{Lg}*cos({al})")}, 1, etiquette="bas")', f'{h} = point({9 if gauche else 1}, {arr(f"1+{rapport}*{Lg}*sin({al})")}, etiquette="{mur}")',
         f'segment({qq}, {s})', f'segment({s}, {k})', f'segment({p}, {h})', f'segment({qq}, {k})', f'angle({qq}, {s}, {k}, marque="carre")', f'angle({h}, {p}, {s})', f'angle({k}, {qq}, {s})']
    return bloc(l, f'Triangles {s}{p}{h} et {s}{qq}{k} rectangles en {s}, avec le même angle en {p} et en {qq}.', '7.4')


def meme_pente(f1, f2, noms, gauche, texte, phrase, plages, entre):
    """Angle par f1 (m sur n) dans le petit triangle, puis f2 × k dans le grand."""
    s, p, h, qq, k = noms
    petit, grand = (s, p, h), (s, qq, k)
    c1, c2 = cotes(petit), cotes(grand)
    al = f'a{f1}(m/n)'
    x = f'k*{f2}({al})'
    nom = c2[FN[f2][0]]
    faux = [(f'k*{f1}({al})', 'Mauvais côté', f'Tu as calculé l\'autre côté de l\'angle droit. Ici, on cherche {nom} : il faut {NOM[f2]}.'),
            (f'k/{f2}({al})', 'Division au lieu de multiplication', f'{c2["hyp"]} est l\'hypoténuse et {nom} est au numérateur : on multiplie.')]
    tot = f'k*{f2}(round({al}*180/\\pi)*\\pi/180)'
    return variation(f'{texte} On donne :\n\n{puces(long(c1[FN[f1][0]], E("m"), "m") + " et " + long(c1["hyp"], E("n"), "m"), long(c2["hyp"], "{{k}}", "m"))}\n\n{paralleles(noms, al, "(n/k)", gauche)}\n\n'
                     f'{phrase} ${nom}$ arrondie au dixième. {GARDE}\n\n${nom}\\approx ?~\\unit{{m}}$',
                     [var('mm', plages[0]), var('nn', plages[1]), var('m', 'eval:mm/10'), var('n', 'eval:nn/10'), var('k', plages[2])], [reponse(x, faux, libres=[(tot, *TOT)])],
                     [f'Dans le triangle ${s}{p}{h}$ on connaît deux côtés : on peut calculer l\'angle.', f'$$\\{f1}{hat(petit)}={quotient(f1, petit)}={q(E("m"), E("n"))}$$',
                      f'Avec la touche ${touche(f1)}$ de la calculatrice, on trouve environ ${E(f"round(100*{al}*180/{chr(92)}pi)/100")}^{{\\circ}}$ pour cet angle.',
                      f'L\'angle est le même dans le triangle ${s}{qq}{k}$ et on connaît son hypoténuse.', f'$$\\{f2}{hat(grand)}={quotient(f2, grand)}$$',
                      f'$${nom}={{{{k}}}}\\times\\{f2}{hat(grand)}$$', environ(nom, x, 'm') + ' au dixième près.'],
                     'L\'angle avec le sol est le même dans les deux triangles. Calcule-le dans celui où tu connais deux côtés.',
                     ['mm < nn', f'{al}*180/\\pi >= {entre[0]}', f'{al}*180/\\pi <= {entre[1]}', 'n/k >= 0.35', 'n/k <= 0.75', *conditions(x, faux)])


modele('O16c-angle-puis-longueur', 'Résoudre un problème de trigonométrie en plusieurs étapes : cas 3', 'Un angle, puis une longueur dans un autre triangle.', '3-061', [
    meme_pente('cos', 'sin', 'SPHQK', True, 'Deux échelles $[PH]$ et $[QK]$ sont posées contre un mur vertical. Elles font le même angle avec le sol horizontal.',
               'Calcule la hauteur atteinte par la grande échelle, c\'est-à-dire', ('10..25', '30..50', '5..12'), (55, 76)),
    meme_pente('sin', 'cos', 'SARDT', False, 'Deux rampes $[AR]$ et $[DT]$ montent contre un même mur vertical. Elles font le même angle avec le sol horizontal.',
               'Calcule la distance au sol de la grande rampe, c\'est-à-dire', ('10..35', '30..60', '6..14'), (18, 40))], level=3, delay=270)
