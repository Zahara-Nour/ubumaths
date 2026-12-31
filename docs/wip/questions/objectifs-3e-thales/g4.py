"""Écrit les 10 modèles neufs du groupe « Résoudre un problème avec Thalès » (objectifs 13 à 16).

Usage : python3 docs/wip/questions/objectifs-3e-thales/g4.py scripts/questions/3-objectifs-thales-problemes
AM = p, AB = g ; second quotient r/s. Situations différentes de celles des modèles publiés (arbre, pyramide, rivière,
charpente, toboggan).
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], LONG, G)
T = '\\times'
SOL = ((1, 1), (9, 1), (9, 5.6))         # A au sol, [BC] vertical
ECHELLE = ((5, 5.9), (2, 0.9), (8, 0.9))  # A en haut, [BC] au sol
CROIX = ((5, 3.3), (2.4, 0.9), (7.6, 0.9))  # pieds croisés, [BC] au sol
ETANG = ((5, 3), (8.6, 0.8), (8, 5.6))
PAS_ECHELLE = 'La figure n\'est pas à l\'échelle.'


def erreur(expr, label, message):
    return err(E(f'round(100*({expr}))/100', 'd'), label, message)


def loin(*exprs):
    return [f'abs(({a})-({b})) > 0.02' for i, a in enumerate(exprs) for b in exprs[i + 1:]]


def exact(x):
    return f'round(100*({x})) == 100*({x})'


def droits(noms, *sommets):
    a, b, c, m, n = noms
    return [f'angle({a}, {b}, {c}, marque="carre")' if s == b else f'angle({a}, {m}, {n}, marque="carre")' for s in sommets]


def probleme(texte, fig, lignes, question, unite, variables, x, erreurs, etapes, hint, conditions, attendu=None):
    """`x` : résultat ; `erreurs` : [(expression, nom, message)] ; `question` : (phrase, longueur)."""
    phrase, nom = question
    return variation(f'{texte} {PAS_ECHELLE}\n\n{fig}\n\n{lignes}\n\n{phrase}\n\n${nom}=?~\\unit{{{unite}}}$', variables,
                     [case(attendu or E(x, 'd'), [erreur(*e) for e in erreurs])], etapes, hint, [*conditions, *loin(x, *(e[0] for e in erreurs))])


def egalite(noms, c1, c2):
    a, b, c, m, n = noms
    return f'Les droites $({m}{n})$ et $({b}{c})$ sont parallèles. D\'après le théorème de Thalès : ${q(*c1)} = {q(*c2)}$ dans cette figure.'


def resultat(nom, haut, bas, x, unite, signe='='):
    return f'${nom}={q(haut, bas)}{signe}{E(x, "d")}~\\unit{{{unite}}}$.'


VERT = 'Deux droites verticales sont parallèles.'
RENV = ('Quotient retourné', 'Un des deux quotients est à l\'envers. Vérifie ton résultat : est-il plus grand ou plus petit que prévu ?')
DIFF = ('Différence au lieu d\'un quotient', 'Dans le théorème de Thalès, ce sont les quotients qui sont égaux, pas les différences.')

# --- 13a : une hauteur, la longueur entière AB à calculer d'abord ---------------------------------------------------
H13A = 'Repère les deux triangles et leur sommet commun. La longueur du grand côté posé au sol n\'est pas donnée : calcule-la d\'abord.'


def hauteur(noms, texte, phrase):
    a, b, c, m, n = noms
    x = 'h*(p+t)/(10*p)'
    return probleme(texte, figure(noms, SOL, '{{p}}/({{p}}+{{t}})', plus=droits(noms, b, m)),
                    donnees((a + m, '{{p}}'), (m + b, '{{t}}'), (m + n, E('h/10', 'd')), unite='m'), (phrase, b + c), 'm',
                    [var('p', '2..6'), var('t', '4..18'), var('h', '12|14|15|16|18|20|24')], x,
                    [('h*t/(10*p)', 'Morceau pris pour un côté', f'{m}{b} n\'est pas un côté du triangle {a}{b}{c} : calcule d\'abord {a}{b}.'),
                     ('h*p/(10*(p+t))', *RENV), ('h/10+t', *DIFF)],
                    [f'${a}{b}={a}{m}+{m}{b}={{{{p}}}}+{{{{t}}}}={E("p+t")}~\\unit{{m}}$.', VERT, egalite(noms, (a + m, a + b), (m + n, b + c)),
                     resultat(b + c, f'{E("h/10", "d")}{T}{E("p+t")}', '{{p}}', x, 'm')], H13A, [exact(x), f'{x} >= 4', f'{x} <= 18', 'p/(p+t) >= 0.2', 'p/(p+t) <= 0.6'])


modele('O13a-hauteur', 'Calculer une hauteur ou une distance avec Thalès : cas 1', 'Une hauteur, avec une longueur entière à calculer d\'abord.', '3-060', [
    hauteur(L1, 'Un câble est tendu entre le sommet $C$ d\'un mât et un point $A$ du sol. Un piquet $[MN]$ touche le câble en $N$ et tient droit. Le mât et le piquet sont verticaux.',
            'Calcule la hauteur du mât.'),
    hauteur(L2, 'Allongé sur le sol en $R$, Nino voit le haut $V$ d\'un panneau exactement devant le haut $T$ d\'un phare. Le panneau $[UV]$ et le phare $[ST]$ sont verticaux.',
            'Calcule la hauteur du phare.'),
], [{'p': 3, 't': 9, 'h': 15}, {'p': 4, 't': 12, 'h': 18}], delay=150)

# --- 13b : une distance, papillon ---------------------------------------------------------------------------------
H13B = 'Repère les deux triangles : ils ont un sommet commun. Écris l\'égalité de Thalès avec les longueurs connues.'


def distance(noms, positions, texte, phrase):
    a, b, c, m, n = noms
    x = 'r*g/p'
    return probleme(texte, figure(noms, positions, '{{p}}/{{g}}', True), donnees((a + m, '{{p}}'), (a + b, '{{g}}'), (m + n, '{{r}}'), unite='m'), (phrase, b + c), 'm',
                    [var('p', '6..15'), var('g', '18|20|24|25|30|36|40|45'), var('r', '6..18')], x,
                    [('r*p/g', *RENV), ('r+g-p', *DIFF), ('p*g/r', 'Mauvais produit en croix', 'Vérifie le produit en croix : on multiplie les deux longueurs placées en diagonale, puis on divise par la troisième.')],
                    [egalite(noms, (a + m, a + b), (m + n, b + c)), f'On remplace : ${q("{{p}}", "{{g}}")} = {q("{{r}}", b + c)}$ dans l\'égalité.',
                     resultat(b + c, f'{{{{r}}}}{T}{{{{g}}}}', '{{p}}', x, 'm')], H13B,
                    [f'round(10*({x})) == 10*({x})', 'p/g >= 0.3', 'p/g <= 0.7', 'r/p >= 0.6', 'r/p <= 1.4'])


modele('O13b-distance-papillon', 'Calculer une hauteur ou une distance avec Thalès : cas 2', 'Une distance, avec un papillon.', '3-060', [
    distance(L1, ETANG, 'Un étang sépare deux arbres $B$ et $C$. Inès plante un piquet $A$. Elle prolonge $[BA]$ jusqu\'à $M$ et $[CA]$ jusqu\'à $N$ pour que $(MN)$ soit parallèle à $(BC)$.',
             'Calcule la distance entre les deux arbres.'),
    distance(L3, PAP[1], 'On veut percer un tunnel $[KL]$ sous une colline. Depuis un point $O$, on prolonge $[KO]$ jusqu\'à $F$ et $[LO]$ jusqu\'à $G$ pour que $(FG)$ soit parallèle à $(KL)$.',
             'Calcule la longueur du tunnel.'),
], [{'p': 10, 'g': 25, 'r': 8}, {'p': 12, 'g': 30, 'r': 9}], delay=120)

# --- 13c : résultat à arrondir au dixième ---------------------------------------------------------------------------
H13C = 'Écris l\'égalité de Thalès et fais le produit en croix. Arrondis seulement à la fin, en regardant le chiffre des centièmes.'
TRONQUE = ('Arrondi oublié', 'Tu as gardé le premier chiffre après la virgule sans regarder le suivant : s\'il vaut 5 ou plus, on arrondit au-dessus.')


def arrondi(x):
    return f'round(10*({x}))/10'


def au_dixieme(texte, fig, noms, lignes, phrase, nom, unite, variables, x, haut, bas, c1, c2, avant, conditions):
    """Le chiffre des centièmes vaut 6 à 9 : la troncature est une vraie erreur."""
    return probleme(texte, fig, lignes, (phrase, nom), unite, variables, arrondi(x),
                    [(f'floor(10*({x}))/10', *TRONQUE), ('round(10*(' + avant + '))/10', *RENV)],
                    [VERT, egalite(noms, c1, c2), f'${nom}={q(haut, bas)}$ : la calculatrice affiche environ ${E(f"round(1000*({x}))/1000", "d")}~\\unit{{{unite}}}$.',
                     f'Au dixième près, ${nom}\\approx {E(arrondi(x), "d")}~\\unit{{{unite}}}$.'], H13C,
                    [f'round(100*({x})) != 100*({x})', f'mod(floor(100*({x})),10) >= 6', *conditions])


modele('O13c-arrondi', 'Calculer une hauteur ou une distance avec Thalès : cas 3', 'Résultat à arrondir au dixième.', '3-060', [
    au_dixieme('Un projecteur posé au sol en $A$ éclaire une pancarte verticale $[MN]$. L\'ombre de la pancarte sur le mur vertical est $[BC]$.',
               figure(L1, SOL, '{{p}}/{{g}}', plus=droits(L1, 'B', 'M')), L1, donnees(('AM', '{{p}}'), ('AB', '{{g}}'), ('MN', E('h/10', 'd')), unite='m'),
               'Calcule la hauteur de l\'ombre, arrondie au dixième.', 'BC', 'm', [var('p', '3|6|7|9'), var('g', '8..16'), var('h', '11..19')],
               'h*g/(10*p)', f'{E("h/10", "d")}{T}{{{{g}}}}', '{{p}}', ('AM', 'AB'), ('MN', 'BC'), 'h*p/(10*g)', ['p/g >= 0.3', 'p/g <= 0.75']),
    au_dixieme('Une bougie $[KL]$ est placée devant une boîte percée d\'un petit trou $O$. Son image renversée $[FG]$ se forme au fond de la boîte. La bougie et son image sont verticales.',
               figure(L3, ((5.4, 2.4), (9.2, 2.4), (9.2, 5.8)), '{{p}}/{{g}}', True, plus=droits(L3, 'K', 'F')), L3, donnees(('OF', '{{p}}'), ('OK', '{{g}}'), ('KL', '{{s}}')),
               'Calcule la hauteur de l\'image, arrondie au dixième.', 'FG', 'cm', [var('p', '11..20'), var('g', '27|33|36|39|42'), var('s', '14..25')],
               's*p/g', f'{{{{p}}}}{T}{{{{s}}}}', '{{g}}', ('OF', 'OK'), ('FG', 'KL'), 's*g/p', ['p/g >= 0.3', 'p/g <= 0.6']),
], [{'p': 7, 'g': 13, 'h': 16}, {'p': 17, 'g': 36, 's': 19}], delay=150)

# --- 14 : objets à deux barres parallèles ----------------------------------------------------------------------------
H14 = 'Dans l\'objet, repère deux triangles qui ont un sommet commun et des côtés parallèles. Puis écris l\'égalité de Thalès.'
VP = [var('p', '40|50|60|70|80|90|100'), var('g', '120|140|150|160|180|200')]


def barre(noms, positions, papillon, texte, phrase, para):
    """On cherche MN avec AM, AB, BC."""
    a, b, c, m, n = noms
    x = 's*p/g'
    return probleme(texte, figure(noms, positions, '{{p}}/{{g}}', papillon), donnees((a + m, '{{p}}'), (a + b, '{{g}}'), (b + c, '{{s}}')), (phrase, m + n), 'cm',
                    [*VP, var('s', '80|90|100|120|130|140')] if not papillon else [var('p', '30|35|40|45|50'), var('g', '50|60|70|75|80'), var('s', '50|60|70|80|90')], x,
                    [('s*g/p', *RENV), ('s-(g-p)', *DIFF), ('s*(g-p)/g', 'Mauvais petit côté', f'C\'est {a}{m} qu\'il faut utiliser : les triangles ont le sommet {a} en commun.')],
                    [para, egalite(noms, (a + m, a + b), (m + n, b + c)), resultat(m + n, f'{{{{p}}}}{T}{{{{s}}}}', '{{g}}', x, 'cm')], H14,
                    [exact(x), 'p/g >= 0.3', 'p/g <= 0.8', 's-(g-p) > 0', 's/g >= 0.6', 's/g <= 1.3'])


def ecart(noms, positions, papillon, texte, phrase, para):
    """On cherche BC avec AM, AB, MN."""
    a, b, c, m, n = noms
    x = 'r*g/p'
    return probleme(texte, figure(noms, positions, '{{p}}/{{g}}', papillon), donnees((a + m, '{{p}}'), (a + b, '{{g}}'), (m + n, '{{r}}')), (phrase, b + c), 'cm',
                    [*VP, var('r', '40|45|50|60|70|80')] if not papillon else [var('p', '20|24|25|30|32'), var('g', '30|35|40|45|50'), var('r', '20|24|28|30|35|40')], x,
                    [('r*p/g', *RENV), ('r+(g-p)', *DIFF)],
                    [para, egalite(noms, (a + m, a + b), (m + n, b + c)), resultat(b + c, f'{{{{r}}}}{T}{{{{g}}}}', '{{p}}', x, 'cm')], H14,
                    [exact(x), 'p/g >= 0.3', 'p/g <= 0.8', 'r/p >= 0.6', 'r/p <= 1.3'])


modele('O14a-barres-emboitees', 'Calculer une longueur dans un objet avec Thalès : cas 1', 'Deux barres parallèles, triangles emboîtés.', '3-060', [
    barre(L1, ECHELLE, False, 'Une échelle double est ouverte. Ses montants $[AB]$ et $[AC]$ touchent le sol en $B$ et $C$. Une barre $[MN]$, parallèle au sol, relie les deux montants.', 'Calcule la longueur de la barre.',
          'La barre et le sol sont parallèles.'),
    ecart(L2, ECHELLE, False, 'Le côté d\'une balançoire a la forme d\'un A. Ses deux poteaux $[RS]$ et $[RT]$ touchent le sol en $S$ et $T$. Une barre $[UV]$, parallèle au sol, relie les deux poteaux.', 'Calcule l\'écart entre les poteaux au sol.',
          'La barre et le sol sont parallèles.'),
], [{'p': 80, 'g': 200, 's': 140}, {'p': 60, 'g': 150, 'r': 50}], delay=120)
modele('O14b-pieds-croises', 'Calculer une longueur dans un objet avec Thalès : cas 2', 'Deux barres parallèles, pieds croisés.', '3-060', [
    barre(L1, CROIX, True, 'Les pieds $[BM]$ et $[CN]$ d\'une table à repasser se croisent en $A$. Le plateau, qui passe par $M$ et $N$, est parallèle au sol.', 'Calcule l\'écart entre les pieds, sous le plateau.',
          'Le plateau et le sol sont parallèles.'),
    ecart(L4, CROIX, True, 'Les pieds $[AH]$ et $[CJ]$ d\'un tabouret pliant se croisent en $D$. Le siège, tendu entre $H$ et $J$, est parallèle au sol.', 'Calcule l\'écart entre les pieds au sol.',
          'Le siège et le sol sont parallèles.'),
], [{'p': 45, 'g': 75, 's': 70}, {'p': 24, 'g': 30, 'r': 28}], delay=120)

# --- 15 : vérifier que deux droites sont parallèles -------------------------------------------------------------------
H15 = 'Il faut comparer deux quotients de longueurs, un sur chaque droite. Utilise les produits en croix.'


def verifier(noms, positions, papillon, texte, question, oui, plages):
    a, b, c, m, n = noms
    P, Gd, R, S = a + m, a + b, a + n, a + c
    variables = [*plages, var('r', 'eval:p*h/10'), var('s', 'eval:g*h/10' if oui else 'eval:g*h/10+z')]
    egaux = 'sont égaux' if oui else 'ne sont pas égaux'
    rs = f'{E("r", "d")}/{E("s", "d")}'
    return qcm(f'{texte} {PAS_ECHELLE}\n\n' + figure(noms, positions, '{{p}}/{{g}}', papillon, kn=rs) + '\n\n'
               + donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, E('r', 'd')), (S, E('s', 'd'))) + f'\n\n{question}', ['Oui', 'Non'], 0 if oui else 1,
               {(1 if oui else 0): (('Non à tort', 'Calcule les deux produits en croix : ils sont égaux.') if oui
                                    else ('Oui à tort', 'Cela se voit mal sur la figure : calcule les deux produits en croix, ils sont différents.'))},
               variables,
               [f'${P}{T} {S}={{{{p}}}}{T}{E("s", "d")}={E("p*s", "d")}$ et ${Gd}{T} {R}={{{{g}}}}{T}{E("r", "d")}={E("g*r", "d")}$, donc les quotients ${q(P, Gd)}$ et ${q(R, S)}$ {egaux}.',
                f'Les points sont dans le même ordre sur les deux droites. D\'après la {"réciproque" if oui else "contraposée"} du théorème de Thalès, les droites $({m}{n})$ et $({b}{c})$ {"sont" if oui else "ne sont pas"} parallèles.'],
               H15, ['p/g >= 0.3', 'p/g <= 0.8'] + ([] if oui else ['abs(p/g-r/s) >= 0.01', 'abs(p/g-r/s) <= 0.06']))


GRAND = [var('p', '40|50|60|70|80|90|100'), var('g', '120|130|140|150|160|180|200'), var('h', '8|9|11|12')]
PETIT = [var('p', '20|30|40|50'), var('g', '50|60|70|80'), var('h', '8|9|11|12')]
Z = [var('z', '-5|-4|4|5')]
ESC = 'Yanis a fixé une barre $[MN]$ entre les montants $[AB]$ et $[AC]$ d\'une échelle double. Les montants touchent le sol en $B$ et $C$.'
TENTE = 'Vue de face, une tente a la forme du triangle $RST$, posé au sol sur $[ST]$. Une corde à linge $[UV]$ est tendue entre les côtés $[RS]$ et $[RT]$.'
TABLE = 'Les pieds $[BM]$ et $[CN]$ d\'une table pliante se croisent en $A$. Le plateau passe par $M$ et $N$, et les pieds touchent le sol en $B$ et $C$.'
SIEGE = 'Les pieds $[AH]$ et $[CJ]$ d\'un siège de camping se croisent en $D$. L\'assise passe par $H$ et $J$, et les pieds touchent le sol en $A$ et $C$.'
QESC, QTENTE = 'La barre est-elle parallèle au sol ?', 'La corde est-elle parallèle au sol ?'
QTABLE, QSIEGE = 'Le plateau est-il parallèle au sol ?', 'L\'assise est-elle parallèle au sol ?'
modele('O15a-verifier-emboites', 'Vérifier que deux droites sont parallèles dans un objet : cas 1', 'Triangles emboîtés.', '3-055', [
    verifier(L1, ECHELLE, False, ESC, QESC, True, GRAND), verifier(L1, ECHELLE, False, ESC, QESC, False, GRAND + Z),
    verifier(L2, ECHELLE, False, TENTE, QTENTE, True, GRAND), verifier(L2, ECHELLE, False, TENTE, QTENTE, False, GRAND + Z),
], [{'p': 80, 'g': 200, 'h': 9}, {'p': 90, 'g': 150, 'h': 11, 'z': 5}, {'p': 60, 'g': 160, 'h': 11}, {'p': 100, 'g': 180, 'h': 9, 'z': -4}], noeud=RECI, delay=120)
modele('O15b-verifier-pieds-croises', 'Vérifier que deux droites sont parallèles dans un objet : cas 2', 'Pieds croisés.', '3-055', [
    verifier(L1, CROIX, True, TABLE, QTABLE, True, PETIT), verifier(L1, CROIX, True, TABLE, QTABLE, False, PETIT + [var('z', '-3|-2|2|3')]),
    verifier(L4, CROIX, True, SIEGE, QSIEGE, True, PETIT), verifier(L4, CROIX, True, SIEGE, QSIEGE, False, PETIT + [var('z', '-3|-2|2|3')]),
], [{'p': 40, 'g': 60, 'h': 9}, {'p': 50, 'g': 70, 'h': 11, 'z': 3}, {'p': 30, 'g': 50, 'h': 12}, {'p': 40, 'g': 80, 'h': 9, 'z': -2}], noeud=RECI, delay=120)

# --- 16a : Pythagore puis Thalès --------------------------------------------------------------------------------------
H16A = 'Il manque une longueur pour écrire l\'égalité de Thalès : l\'angle droit permet de la calculer avec le théorème de Pythagore.'


def deux_theoremes(noms, texte, phrase):
    """Triangles (4, 3, 5) et (12, 5, 13) agrandis w fois, AM = f dixièmes de AB ; on cherche AN."""
    a, b, c, m, n = noms
    x = 'p*z/g'
    return probleme(texte, figure(noms, SOL, '{{f}}/10', plus=droits(noms, b, m)), donnees((a + b, '{{g}}'), (b + c, '{{s}}'), (a + m, E('p', 'd')), unite='m'), (phrase, a + n), 'm',
                    [var('u', '2|3'), var('w', '1|2|3|4'), var('f', '3..8'), var('g', 'eval:2*u*(u-1)*w'), var('s', 'eval:(2*u-1)*w'), var('z', 'eval:(2*u*u-2*u+1)*w'), var('p', 'eval:g*f/10')], x,
                    [('p*s/g', 'Mauvais côté', f'Tu as calculé {m}{n}. Pour trouver {a}{n}, il faut la longueur {a}{c}.'),
                     ('z', 'Calcul arrêté trop tôt', f'C\'est la longueur {a}{c}. Il reste à utiliser le théorème de Thalès pour trouver {a}{n}.'),
                     ('z-p', 'Soustraction', f'{a}{m} et {a}{c} ne sont pas sur la même droite : il faut utiliser le théorème de Thalès.')],
                    [f'Le triangle ${a}{b}{c}$ est rectangle en ${b}$ : on utilise le théorème de Pythagore.',
                     f'${a}{c}^2={{{{g}}}}^2+{{{{s}}}}^2={E("z*z")}$, donc ${a}{c}={{{{z}}}}~\\unit{{m}}$.',
                     egalite(noms, (a + m, a + b), (a + n, a + c)), resultat(a + n, f'{E("p", "d")}{T}{{{{z}}}}', '{{g}}', x, 'm')], H16A,
                    ['g <= 24', exact(x)])


modele('O16a-pythagore-puis-thales', 'Résoudre un problème de Thalès en plusieurs étapes : cas 1', 'Pythagore, puis Thalès.', '3-060', [
    deux_theoremes(L1, 'Une rampe droite $[AC]$ monte jusqu\'à un quai de hauteur $BC$. Un poteau $[MN]$ la soutient. Le poteau et le mur $[BC]$ sont perpendiculaires au sol $(AB)$.',
                   'Calcule la longueur de rampe entre le bas et le poteau.'),
    deux_theoremes(L2, 'Une guirlande est tendue du point $R$ au sol jusqu\'au sommet $T$ d\'une tour. Un piquet $[UV]$ touche la guirlande en $V$. Le piquet et la tour $[ST]$ sont perpendiculaires au sol $(RS)$.',
                   'Calcule la longueur de guirlande entre le sol et le piquet.'),
], [{'u': 2, 'w': 2, 'f': 6}, {'u': 3, 'w': 1, 'f': 5}], delay=180)

# --- 16b : Thalès puis un périmètre ----------------------------------------------------------------------------------
H16B = 'Un périmètre est la somme des trois côtés. Calcule d\'abord les deux côtés qui manquent avec le théorème de Thalès.'


def perimetre(noms, positions, texte, phrase, petit):
    a, b, c, m, n = noms
    P, Gd, R, S, X, Y = a + m, a + b, a + n, a + c, m + n, b + c
    cotes = '15..45' if petit else '8..28'
    vs = [var('p', '12|15|16|18|20|24|25'), var('g', '20|24|25|30|36|40|45|50'), var('r', cotes), var('s', cotes)]
    if petit:
        c1, c2 = 'r*p/g', 's*p/g'
        total, donne, cote = 'p+r*p/g+s*p/g', '{{p}}', P
        lignes = donnees((P, '{{p}}'), (Gd, '{{g}}'), (S, '{{r}}'), (Y, '{{s}}'), unite='m')
        calculs = [resultat(R, f'{{{{p}}}}{T}{{{{r}}}}', '{{g}}', c1, 'm'), resultat(X, f'{{{{p}}}}{T}{{{{s}}}}', '{{g}}', c2, 'm')]
        faux = [('g+r+s', 'Mauvais triangle', f'C\'est le périmètre du grand triangle. On cherche celui du triangle {a}{m}{n}.')]
        cond = ['r/g >= 0.6', 'r/g <= 1.2', 's/g >= 0.5', 's/g <= 1.1', 'r != s']
        nom = f'{P}+{X}+{R}'
        somme = f'{{{{p}}}}+{E(c2, "d")}+{E(c1, "d")}'
    else:
        c1, c2 = 'r*g/p', 's*g/p'
        total, donne, cote = 'g+r*g/p+s*g/p', '{{g}}', Gd
        lignes = donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, '{{r}}'), (X, '{{s}}'), unite='m')
        calculs = [resultat(S, f'{{{{r}}}}{T}{{{{g}}}}', '{{p}}', c1, 'm'), resultat(Y, f'{{{{s}}}}{T}{{{{g}}}}', '{{p}}', c2, 'm')]
        faux = [('p+r+s', 'Mauvais triangle', f'C\'est le périmètre du petit triangle. On cherche celui du triangle {a}{b}{c}.')]
        cond = ['r/p >= 0.6', 'r/p <= 1.2', 's/p >= 0.5', 's/p <= 1.1', 'r != s']
        nom = f'{Gd}+{Y}+{S}'
        somme = f'{{{{g}}}}+{E(c2, "d")}+{E(c1, "d")}'
    faux.append((f'{c1}+{c2}', 'Côté oublié', f'Il manque un côté : un triangle en a trois. Ajoute aussi {cote}.'))
    v = variation(f'{texte} {PAS_ECHELLE}\n\n{figure(noms, positions, "{{p}}/{{g}}")}\n\n{lignes}\n\n{phrase}\n\n$?~\\unit{{m}}$', vs,
                  [case(E(total, 'd'), [erreur(*e) for e in faux])],
                  [egalite(noms, (P, Gd), (R, S)) + ' Ces quotients sont aussi égaux à ' + f'${q(X, Y)}$ pour les côtés parallèles.', *calculs, f'Périmètre : ${nom}={somme}$, soit ${E(total, "d")}~\\unit{{m}}$.'],
                  H16B, [f'round(10*({c1})) == 10*({c1})', f'round(10*({c2})) == 10*({c2})', 'p/g >= 0.3', 'p/g <= 0.8', *cond, *loin(total, *(e[0] for e in faux))])
    return v


modele('O16b-thales-puis-perimetre', 'Résoudre un problème de Thalès en plusieurs étapes : cas 2', 'Thalès, puis un périmètre.', '3-060', [
    perimetre(L1, EMB[0], 'Un jardin a la forme du triangle $ABC$. Une allée $[MN]$, parallèle au côté $[BC]$, le coupe en deux. On veut entourer d\'une clôture la partie triangulaire $AMN$ du jardin.',
              'Calcule la longueur de clôture nécessaire.', True),
    perimetre(L2, EMB[2], 'Une place triangulaire $RUV$ est agrandie : elle devient le triangle $RST$, avec $(ST)$ parallèle à $(UV)$. On veut poser une guirlande tout autour de la grande place.',
              'Calcule la longueur de guirlande nécessaire.', False),
], [{'p': 15, 'g': 25, 'r': 30, 's': 20}, {'p': 20, 'g': 30, 'r': 18, 's': 15}], delay=210)

# --- 16c : prouver que les droites sont parallèles, puis calculer --------------------------------------------------------
H16C = 'Rien ne dit que les droites sont parallèles : prouve-le d\'abord. Ensuite, le théorème de Thalès donne la longueur.'


def prouver(noms, positions, papillon, texte, phrase, plages):
    """Quatre longueurs, quotients égaux ; puis BC avec MN."""
    a, b, c, m, n = noms
    P, Gd, R, S = a + m, a + b, a + n, a + c
    x = 'k*g/p'
    return probleme(texte, figure(noms, positions, '{{p}}/{{g}}', papillon),
                    donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, E('r', 'd')), (S, E('s', 'd')), (m + n, '{{k}}'), unite='m'), (phrase, b + c), 'm',
                    [*plages, var('r', 'eval:p*h/10'), var('s', 'eval:g*h/10')], x, [('k*p/g', *RENV), ('k+g-p', *DIFF)],
                    [f'${P}{T} {S}={{{{p}}}}{T}{E("s", "d")}={E("p*s", "d")}$ et ${Gd}{T} {R}={{{{g}}}}{T}{E("r", "d")}={E("g*r", "d")}$, donc les quotients ${q(P, Gd)}$ et ${q(R, S)}$ sont égaux.',
                     f'Les points sont dans le même ordre sur les deux droites. D\'après la réciproque du théorème de Thalès, $({m}{n})$ et $({b}{c})$ sont parallèles.',
                     f'Le théorème de Thalès donne alors ${q(P, Gd)} = {q(m + n, b + c)}$ pour les côtés parallèles.', resultat(b + c, f'{{{{k}}}}{T}{{{{g}}}}', '{{p}}', x, 'm')], H16C,
                    [f'round(10*({x})) == 10*({x})', 'p/g >= 0.3', 'p/g <= 0.8', 'k/p >= 0.5', 'k/p <= 1.2', 'k != r'])


PL = [var('p', '10|12|15|16|20|24'), var('g', '20|24|25|30|32|36|40'), var('h', '8|9|11|12'), var('k', '6..24')]
modele('O16c-prouver-puis-calculer', 'Résoudre un problème de Thalès en plusieurs étapes : cas 3', 'Prouver que les droites sont parallèles, puis calculer.', '3-060', [
    prouver(L1, EMB[1], False, 'Dans un parc, deux allées partent du portail $A$. Un pont $[MN]$ les relie, et une piste cyclable $[BC]$ les relie plus loin.', 'Calcule la longueur de la piste cyclable.', PL),
    prouver(L3, PAP[3], True, 'Dans un champ, deux chemins $[KF]$ et $[LG]$ se croisent en $O$. Une haie va de $F$ à $G$, et une clôture va de $K$ à $L$.', 'Calcule la longueur de la clôture.', PL),
], [{'p': 20, 'g': 32, 'h': 9, 'k': 15}, {'p': 12, 'g': 30, 'h': 11, 'k': 8}], delay=210)
