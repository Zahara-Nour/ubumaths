"""Écrit les 11 modèles neufs du groupe « Résoudre un problème avec des droites » (objectifs 25 à 28).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g6.py scripts/questions/2de-objectifs-droites-problemes
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EQD, N)
PROPO = 'Proportionnalité', 'Tu as fait comme si les deux grandeurs étaient proportionnelles : la droite ne passe pas par l\'origine.'

# --- Objectif 25 : représenter une situation ------------------------------------------------------------------
H25 = 'Les deux relevés sont deux points d\'une même droite : cherche sa pente, puis son équation.'


def prevoir(texte, fin, m, p, x1, x2, cherche, erreurs, variables, etape, conditions):
    y1, y2 = f'({m})*{x1}+({p})', f'({m})*{x2}+({p})'
    return variation(texte.format(x1=E(x1), x2=E(x2), y1=E(y1), y2=E(y2)) + '\n\n' + fin, variables, [nombre(E(cherche), erreurs)],
                     [f'La pente est $\\dfrac{{ {E(y2)}-{E(y1)} }}{{ {E(x2)}-{E(x1)} }}={E(m)}$.', f'La droite a pour équation $y={E(m)}x+p$, et ${E(y1)}={E(m)}\\times {E(x1)}+p$, donc $p={E(p)}$ : $y={E(m)}x{E(p, "+")}$.', etape], H25,
                     conditions + distinctes(cherche, *[e['answer'][7:-2] for e in erreurs]))


T = [var('x1', '2..4'), var('z', '2..4'), var('x2', 'eval:x1+z'), var('g', '2..5'), var('x3', 'eval:x2+g')]
modele('O25a-prevoir-une-valeur', 'Représenter une situation par une droite et s\'en servir : cas 1', 'Deux relevés donnés, prévoir une valeur.', '2-314',
       [prevoir('Un taxi demande une somme fixe au départ, puis un prix par kilomètre. Une course de ${x1}$ km coûte ${y1}$ €, une course de ${x2}$ km coûte ${y2}$ €.', f'Une course de ${E("x3")}$ km coûte $?$ €.', 'm', 'p', 'x1', 'x2', 'm*x3+p',
                [err(E('m*x3'), 'Somme fixe oubliée', 'Tu as oublié la somme fixe demandée au départ.'), err(E('(m*x2+p)*x3/x2'), *PROPO)], [var('m', '2|3'), var('p', '4..9'), *T], f'Pour $x={E("x3")}$ : $y={E("m")}\\times {E("x3")}{E("p", "+")}={E("m*x3+p")}$.', []),
        prevoir('Une bougie allumée raccourcit régulièrement. Après ${x1}$ h, elle mesure ${y1}$ cm ; après ${x2}$ h, elle mesure ${y2}$ cm.', 'Quand on l\'a allumée, la bougie mesurait $?$ cm.', '-m', 'h', 'x1', 'x2', 'h',
                [err(E('-m*x1+h+m'), 'Une seule heure ajoutée', 'Tu n\'es revenu que d\'une heure en arrière : il faut remonter jusqu\'au départ.'), err(E('-m*x1+h+m*z'), 'Écart mal utilisé', 'Tu as ajouté la baisse entre les deux relevés : il faut la baisse depuis le départ.')], [var('m', '2|3'), var('h', '24..30'), *T[:3]],
                'Au départ, $x=0$ : la bougie mesurait ${{h}}$ cm.', []),
        prevoir('Une bougie allumée raccourcit régulièrement. Après ${x1}$ h, elle mesure ${y1}$ cm ; après ${x2}$ h, elle mesure ${y2}$ cm.', 'Elle sera entièrement consumée $?$ h après avoir été allumée.', '-m', 'm*t', 'x1', 'x2', 't',
                [err(E('t-x2'), 'Compté depuis le dernier relevé', 'C\'est le temps qui reste après le second relevé : la durée se compte depuis l\'allumage.'), err(E('m*t'), 'Hauteur au départ', 'C\'est la hauteur de la bougie au départ, pas une durée.')], [var('m', '2|3'), var('t', '9..12'), *T[:3]],
                'La bougie est consumée quand $y=0$ : $x=' + E('t') + '$.', ['x2 < t'])],
       [{'m': 2, 'p': 5, 'x1': 4, 'z': 3, 'g': 5}, {'m': 3, 'h': 26, 'x1': 2, 'z': 3}, {'m': 2, 't': 10, 'x1': 3, 'z': 4}], delay=150)


def graphe(corps, x, y, grille, axes, desc):
    return courbe(f'axes: {axes}\n{corps}', desc, x, y, grille)


def interpreter(texte, corps, x, y, grille, axes, debut, options, juste, erreurs, variables, etape, conditions=None):
    return qcm(texte + '\n\n' + graphe(corps, x, y, grille, axes, 'Droite représentant la situation.') + '\n\n' + debut, options, juste, erreurs, variables, [etape],
               'La pente dit de combien $y$ change quand $x$ augmente de $1$ ; l\'ordonnée à l\'origine est la valeur de $y$ pour $x=0$.', conditions)


TAXI = 'La droite ci-dessous donne le prix d\'une course de taxi, en euros, en fonction de la distance, en kilomètres.'
OT = ['${{m}}$ €, le prix d\'un kilomètre', '${{p}}$ €, le prix d\'un kilomètre', '${{p}}$ €, la somme payée au départ', '${{m}}$ €, la somme payée au départ']
CUVE = 'La droite ci-dessous donne le volume d\'eau d\'une cuve qui se vide, en litres, en fonction du temps, en minutes.'
OC = ['${{m}}$ L, le volume qui s\'écoule chaque minute', '${{p}}$ L, le volume qui s\'écoule chaque minute', '${{p}}$ L, le volume au départ', '${{m}}$ L, le volume au départ']
CT = ('f(x) = {{m}}*x+{{p}} sur [0 ; 8]   bleu', '0 ; 8', '0 ; 24', '1 ; 2', 'x = Distance (km) ; y = Prix (€)')
CC = ('f(x) = {{p}}-{{m}}*x sur [0 ; {{eval:p/m}}]   bleu', '0 ; 10', '0 ; 120', '1 ; 10', 'x = Temps (min) ; y = Volume (L)')
VT, VC = [var('m', '1|2'), var('p', '4|6|8')], [var('m', '10|20'), var('p', '60|80|100')]
NB = 'Nombre mal lu', 'L\'interprétation est la bonne, mais pas le nombre : relis le graphique.'
PO = 'Ordonnée à l\'origine', 'Ça, c\'est la valeur pour x = 0 : la pente dit de combien on change quand x augmente de 1.'
OP = 'Pente', 'Ça, c\'est ce qui change quand x augmente de 1 : l\'ordonnée à l\'origine est la valeur pour x = 0.'
LP, LO = 'La pente de cette droite donne :', 'L\'ordonnée à l\'origine de cette droite donne :'
modele('O25b-interpreter-la-droite', 'Représenter une situation par une droite et s\'en servir : cas 2', 'Dire ce que représentent la pente et l\'ordonnée à l\'origine.', '2-315',
       [interpreter(TAXI, *CT, LP, OT, 0, {1: NB, 2: PO, 3: PO}, VT, 'Quand la distance augmente de $1$ km, le prix augmente de ${{m}}$ € : la pente est le prix d\'un kilomètre.'),
        interpreter(TAXI, *CT, LO, OT, 2, {0: OP, 1: OP, 3: NB}, VT, 'Pour une distance de $0$ km, le prix est déjà ${{p}}$ € : c\'est la somme payée au départ.'),
        interpreter(CUVE, *CC, LP, OC, 0, {1: NB, 2: PO, 3: PO}, VC, 'À chaque minute, le volume baisse de ${{m}}$ L : la pente est ${{eval:-m}}$, elle donne le volume qui s\'écoule chaque minute.'),
        interpreter(CUVE, *CC, LO, OC, 2, {0: OP, 1: OP, 3: NB}, VC, 'Au temps $0$, la cuve contient ${{p}}$ L : c\'est le volume au départ.')],
       [{'m': 2, 'p': 6}, {'m': 1, 'p': 4}, {'m': 20, 'p': 80}, {'m': 10, 'p': 60}], noeud=DIR, delay=60)

# --- Objectif 26 : deux droites qui se croisent ---------------------------------------------------------------
H26 = 'Écris les deux grandeurs en fonction de la même variable : chacune est représentée par une droite. Que cherche-t-on sur ces deux droites ?'
modele('O26a-croisement-par-le-calcul', 'Résoudre un problème où deux droites se croisent : cas 1', 'Par le calcul.', '2-319',
       [variation('La salle A demande ${{f}}$ € d\'inscription, puis ${{u}}$ € par séance. La salle B demande ${{g}}$ € d\'inscription, puis ${{w}}$ € par séance.\n\nOn paie le même prix dans les deux salles pour $?$ séances.',
                  [var('u', '4..7'), var('k', '2..4'), var('w', 'eval:u+k'), var('n', '5..12'), var('g', '10|15|20'), var('f', 'eval:g+k*n')],
                  [nombre('{{n}}', [err(E('k*n'), 'Division oubliée', 'C\'est la différence des inscriptions : il reste à la partager entre les séances.'), err(E('(f+g)/k'), 'Signe', 'Vérifie les signes : un terme qui change de membre change de signe.')])],
                  ['Pour $x$ séances, le prix est ${{u}}x{{f;+}}$ dans la salle A et ${{w}}x{{g;+}}$ dans la salle B.', 'On résout ${{u}}x{{f;+}}={{w}}x{{g;+}}$ : ${{eval:k*n}}={{k}}x$, donc $x={{n}}$.'], H26),
        variation('Une marcheuse avance à ${{u}}$ km/h. Quand elle est à ${{d}}$ km du village, un cycliste part du village sur la même route, à ${{w}}$ km/h.\n\nIl la rattrape à $?$ km du village.',
                  [var('u', '4..6'), var('t', '1|2'), var('k', '6..12'), var('w', 'eval:u+k'), var('d', 'eval:k*t')],
                  [nombre(E('w*t'), [err('{{t}}', 'Durée donnée', 'C\'est la durée, en heures, avant le rattrapage : on demande une distance.'), err(E('u*t'), 'Avance oubliée', 'C\'est la distance parcourue par la marcheuse pendant ce temps : elle avait déjà de l\'avance.')])],
                  ['Après $x$ heures, la marcheuse est à ${{u}}x{{d;+}}$ km du village et le cycliste à ${{w}}x$ km.', 'On résout ${{w}}x={{u}}x{{d;+}}$ : ${{k}}x={{d}}$, donc $x={{t}}$.', 'Le cycliste est alors à ${{w}}\\times{{t}}={{eval:w*t}}$ km du village.'], H26, ['u != 1']),
        variation('Une cuve contient ${{f}}$ L d\'eau et perd ${{u}}$ L par minute. Une autre contient ${{g}}$ L et reçoit ${{w}}$ L par minute.\n\nElles contiennent le même volume au bout de $?$ minutes.',
                  [var('u', '3..6'), var('w', '2..7'), var('n', '10..20'), var('g', '20|30|40'), var('f', 'eval:g+(u+w)*n')],
                  [nombre('{{n}}', [err(E('(f-g)/(w-u)'), 'Signe du débit', 'Une cuve se vide et l\'autre se remplit : l\'écart diminue de la somme des deux débits.'), err(E('f-g'), 'Division oubliée', 'C\'est l\'écart entre les deux volumes au départ : il reste à diviser.')])],
                  ['Après $x$ minutes, les volumes sont ${{f}}-{{u}}x$ et ${{g}}+{{w}}x$.', 'On résout ${{f}}-{{u}}x={{g}}+{{w}}x$ : ${{eval:f-g}}={{eval:u+w}}x$, donc $x={{n}}$.'], H26, ['w != u'])],
       [{'u': 5, 'k': 3, 'n': 8, 'g': 10}, {'u': 5, 't': 2, 'k': 10}, {'u': 4, 'w': 6, 'n': 12, 'g': 30}], noeud=INTER, delay=150)
CORPS = 'f(x) = {{f}}+{{u}}*x   bleu   nom=d_A\ng(x) = {{g}}+{{w}}*x   rouge   nom=d_B'
FEN = ('0 ; 10', '0 ; 120', '1 ; 10', 'x = Séances ; y = Prix (€)')


def avantage(quel):
    a = quel == 'A'
    return qcm('Les droites $d_A$ et $d_B$ donnent le prix à payer avec les tarifs A et B, en fonction du nombre de séances.\n\n' + graphe(CORPS, *FEN, 'Deux droites sécantes d_A et d_B.') + f'\n\nLe tarif {quel} est le moins cher :',
               ['pour moins de ${{n}}$ séances', 'pour plus de ${{n}}$ séances', 'pour moins de ${{eval:f+u*n}}$ séances', 'pour plus de ${{eval:f+u*n}}$ séances'], 1 if a else 0,
               {(0 if a else 1): ('Tarifs inversés', 'C\'est l\'autre tarif qui est le moins cher dans ce cas : le moins cher est celui dont la droite est en dessous.'),
                2: ('Prix pris pour le nombre de séances', 'Ce nombre est un prix : le nombre de séances se lit sur l\'axe horizontal.'), 3: ('Prix pris pour le nombre de séances', 'Ce nombre est un prix : le nombre de séances se lit sur l\'axe horizontal.')},
               [var('u', '5'), var('k', '5|10'), var('w', 'eval:u+k'), var('n', '4|6'), var('g', '0|10'), var('f', 'eval:g+k*n')],
               ['Les droites se croisent pour ${{n}}$ séances.', f'La droite $d_{quel}$ est en dessous de l\'autre {"après" if a else "avant"} ce point : le tarif {quel} est le moins cher pour {"plus" if a else "moins"} de ${{{{n}}}}$ séances.'],
               'Le tarif le moins cher est celui dont la droite est en dessous de l\'autre. Où les droites se croisent-elles ?')


modele('O26b-croisement-sur-un-graphique', 'Résoudre un problème où deux droites se croisent : cas 2', 'Sur un graphique.', '2-319', [avantage('A'), avantage('B')], [{'k': 5, 'n': 6, 'g': 10, 'u': 5}, {'k': 10, 'n': 4, 'g': 0, 'u': 5}], noeud=INTER, delay=60)

# --- Objectif 27 : géométrie ----------------------------------------------------------------------------------
def P(nom, x, y):
    return f'${point(nom, E(x), E(y))}$'


def red(m, p):
    return f'y={E(m)}x{E(p, "+")}'


MIL = 'Milieu d\'un côté', 'C\'est le milieu d\'un côté : les médianes passent par ces milieux, mais se coupent ailleurs.'
G = [var('xg', '-3..3'), var('yg', '-3..3'), var('m1', '1..3;±'), var('m2', '1..3;±'), var('s', '1|2|-1'), var('t', '1|-1|-2'),
     var('xa', 'eval:xg+2*s'), var('ya', 'eval:yg+2*s*m1'), var('xb', 'eval:xg+2*t'), var('yb', 'eval:yg+2*t*m2'), var('xc', 'eval:xg-2*s-2*t'), var('yc', 'eval:yg-2*s*m1-2*t*m2'), var('p1', 'eval:yg-m1*xg'), var('p2', 'eval:yg-m2*xg')]


def coord(z):
    bon, i, j, tot = f'{z}g', f'({z}b+{z}c)/2', f'({z}a+{z}c)/2', f'{z}a+{z}b+{z}c'
    return nombre(E(bon), [err(E(i), *MIL), err(E(j), *MIL), err(E(f'({tot})/2'), 'Division par 2', 'Tu as divisé par 2 la somme des trois coordonnées : ce point n\'est pas sur les médianes.')])


modele('O27a-point-de-concours-medianes', 'Résoudre un problème de géométrie avec des équations de droites : cas 1', 'Le point où se coupent deux médianes.', '2-319',
       [variation(f'Dans un repère, on considère les points {P("A", "xa", "ya")}, {P("B", "xb", "yb")} et {P("C", "xc", "yc")}.\n\nLes médianes du triangle $ABC$ issues de $A$ et de $B$ se coupent en $G$.\n\n$$G(?\\,;\\,?)$$', G, [coord('x'), coord('y')],
                  [f'La médiane issue de $A$ passe par le milieu {P("I", "(xb+xc)/2", "(yb+yc)/2")} de $[BC]$. Celle issue de $B$ passe par le milieu {P("J", "(xa+xc)/2", "(ya+yc)/2")} de $[AC]$.',
                   f'$(AI)$ a pour équation ${red("m1", "p1")}$ et $(BJ)$ a pour équation ${red("m2", "p2")}$.', f'On résout ${E("m1")}x{E("p1", "+")}={E("m2")}x{E("p2", "+")}$ : $x={E("xg")}$, puis $y={E("yg")}$.'],
                  'Une médiane passe par un sommet et par le milieu du côté opposé. Trouve une équation de chacune des deux médianes.', ['m1 != m2', 's*m1+t*m2 != 0', 'p1 != 0', 'p2 != 0', 'xg != 0', 'yg != 0'] + dedans('ya', 'yb', 'yc', borne=9))],
       [[{'xg': 1, 'yg': -2, 'm1': 2, 'm2': -1, 's': 1, 't': 1}, {'xg': -2, 'yg': 1, 'm1': -3, 'm2': 1, 's': -1, 't': -1}]], noeud=INTER, delay=240)
Q = [var('x0', '-4..4'), var('y0', '-4..4'), var('m1', '1..3;±'), var('m2', '1..4;±'), var('s', '1..3;±'), var('k', '1|2'), var('xb', '-4..4'), var('yb', '-4..4'),
     var('xa', 'eval:x0+s'), var('ya', 'eval:y0+s*m1'), var('xc', 'eval:xb+k'), var('yc', 'eval:yb+k*m1'), var('p1', 'eval:y0-m1*x0'), var('p2', 'eval:y0-m2*x0'), var('p3', 'eval:yb-m1*xb')]
XBC = '(p2-p3)/(m1-m2)'
modele('O27b-parallele-coupe-une-droite', 'Résoudre un problème de géométrie avec des équations de droites : cas 2', 'Le point où la parallèle à un côté coupe une autre droite.', '2-319',
       [variation(f'Dans un repère, on considère les points {P("A", "xa", "ya")}, {P("B", "xb", "yb")} et {P("C", "xc", "yc")}, et la droite $d$ d\'équation ${red("m2", "p2")}$.\n\nLa parallèle à $(BC)$ passant par $A$ coupe $d$ en $M$.\n\n$$M(?\\,;\\,?)$$', Q,
                  [nombre(E('x0'), [err(E('-x0'), 'Signe', 'Vérifie les signes : un terme qui change de membre change de signe.'), err(E(XBC), 'Droite (BC) utilisée', 'Tu as cherché où (BC) coupe d : c\'est la parallèle passant par A qu\'il faut utiliser.')]),
                   nombre(E('y0'), [err(E(f'm2*{XBC}+p2'), 'Droite (BC) utilisée', 'Tu as cherché où (BC) coupe d : c\'est la parallèle passant par A qu\'il faut utiliser.'), err(E('m1*x0+p2'), 'Équations mélangées', 'Tu as mélangé les deux équations : calcule y avec une seule des deux.')])],
                  [f'La pente de $(BC)$ est $\\dfrac{{ {E("yc")}-{E("yb", "()")} }}{{ {E("xc")}-{E("xb", "()")} }}={E("m1")}$. La parallèle a la même pente.', f'Elle passe par $A$ : ${E("ya")}={E("m1")}\\times{E("xa", "()")}+p$, donc $p={E("p1")}$. Son équation est ${red("m1", "p1")}$.',
                   f'On résout ${E("m1")}x{E("p1", "+")}={E("m2")}x{E("p2", "+")}$ : $x={E("x0")}$, puis $y={E("y0")}$.'],
                  'Trouve d\'abord une équation de la parallèle : elle a la même pente que $(BC)$ et passe par $A$.',
                  ['m1 != m2', 'x0 != 0', 'y0 != 0', 'p1 != 0', 'p2 != 0', 'p3 != p1', 'abs(ya) <= 9', 'xa != 0', 'ya != yb || xa != xb', 'ya != yc || xa != xc'] + distinctes('x0', '-x0', XBC) + distinctes('y0', f'm2*{XBC}+p2', 'm1*x0+p2'))],
       [[{'x0': 2, 'y0': -1, 'm1': 2, 'm2': -1, 's': -1, 'k': 2, 'xb': -3, 'yb': 0}, {'x0': -1, 'y0': 3, 'm1': -2, 'm2': 3, 's': 2, 'k': 1, 'xb': 0, 'yb': 4}]], noeud=INTER, delay=240)
AIRE = '\n\nElle coupe les axes en deux points $A$ et $B$. L\'aire du triangle $OAB$ est $?$ unités d\'aire.'
H27 = 'Cherche les points où la droite coupe les axes : avec $O$, ils forment un triangle rectangle.'


def aire(eq, variables, trouver, conditions, autre):
    return variation(f'Dans un repère orthonormé d\'origine $O$, la droite $d$ a pour équation ${eq}$.' + AIRE, variables,
                     [nombre(E('abs(x0*y0)/2'), [err(E('abs(x0*y0)'), 'Moitié oubliée', 'C\'est l\'aire du rectangle : le triangle en est la moitié.'), autre])],
                     [*trouver, 'Le triangle $OAB$ est rectangle en $O$ : son aire est $\\dfrac{ {{eval:abs(x0)}}\\times{{eval:abs(y0)}} }{2}=' + E('abs(x0*y0)/2') + '$.'], H27, conditions)


modele('O27c-aire-triangle-axes', 'Résoudre un problème de géométrie avec des équations de droites : cas 3', 'L\'aire d\'un triangle formé par une droite et les axes.', '2-439',
       [aire('y={{m}}x{{y0;+}}', [var('m', '2..4;±'), var('x0', '1..5;±'), var('y0', 'eval:-m*x0')], ['Pour $x=0$, $y={{y0}}$ ; pour $y=0$, $x={{x0}}$.', 'La droite coupe les axes en $A(0\\,;\\,{{y0}})$ et $B({{x0}}\\,;\\,0)$.'], ['abs(m) != 2*abs(x0)', 'x0 != m && x0 != -m'],
             err(E('abs(m*y0)/2'), 'Pente prise pour une longueur', 'La pente n\'est pas une longueur du triangle : cherche où la droite coupe l\'axe des abscisses.')),
        aire(carte('a', 'b', 'c'), [var('x0', '2..6;±'), var('y0', '2..6;±'), var('a', 'eval:-y0'), var('b', 'eval:-x0'), var('c', 'eval:x0*y0')], ['Pour $x=0$ : ${{b}}y{{c;+}}=0$, donc $y={{y0}}$. Pour $y=0$ : ${{a}}x{{c;+}}=0$, donc $x={{x0}}$.', 'La droite coupe les axes en $A(0\\,;\\,{{y0}})$ et $B({{x0}}\\,;\\,0)$.'], ['gcd(abs(x0),abs(y0)) == 1', 'abs(x0*y0) != 2*(abs(x0)+abs(y0))', 'abs(x0*y0) != abs(x0)+abs(y0)'],
             err(E('abs(x0)+abs(y0)'), 'Longueurs ajoutées', 'Tu as ajouté les longueurs des deux côtés : pour une aire, on les multiplie.'))],
       [{'m': -3, 'x0': 4}, {'x0': -5, 'y0': 4}], delay=150)

# --- Objectif 28 : choisir la méthode -------------------------------------------------------------------------
METH = ['on remplace $x$ et $y$ par les coordonnées d\'un point dans une équation', 'on compare deux pentes', 'on écrit que deux expressions de $y$ sont égales, puis on résout l\'équation', 'on calcule une pente, puis une ordonnée à l\'origine']
FAUX = {0: ('Remplacer dans une équation', 'Cela sert à savoir si un point connu est sur une droite dont on a une équation : ce n\'est pas la question ici.'),
        1: ('Comparer des pentes', 'Cela sert à savoir si deux droites ont la même direction : ce n\'est pas la question ici.'),
        2: ('Résoudre une équation', 'Cela sert à trouver le point commun à deux droites : ce n\'est pas la question ici.'),
        3: ('Calculer une pente, puis p', 'Cela sert à trouver l\'équation d\'une droite : ce n\'est pas la question ici.')}
PAR = [var('m', '2..5;±'), var('p', '1..9;±'), var('r', '1..9;±'), var('n', '2..5;±')]
CP = ['m != n', 'p != r', 'm != -n']
JP = {'m': 3, 'p': -2, 'r': 5, 'n': -4}


def methode(juste, situation, pourquoi):
    return qcm(situation + '\n\nLe plus direct :', METH, juste, {i: e for i, e in FAUX.items() if i != juste}, PAR, [pourquoi], 'Que connais-tu : des équations, des points ? Que cherches-tu : une équation, un point, une direction ?', CP)


REDM, REDN = 'y={{m}}x{{p;+}}', 'y={{n}}x{{r;+}}'
CH = 'Choisir la méthode adaptée pour un problème de droites : cas '
modele('O28a-methode-remplacer', CH + '1', 'Remplacer x et y par les coordonnées d\'un point.', '2-439',
       [methode(0, f'La droite $(AB)$ a pour équation ${REDM}$. On veut savoir si le point $C({{{{n}}}}\\,;\\,{{{{r}}}})$ est aligné avec $A$ et $B$.', '$C$ est aligné avec $A$ et $B$ s\'il est sur la droite $(AB)$ : on regarde si ses coordonnées vérifient l\'équation.'),
        methode(0, 'Sur une carte, une route suit la droite d\'équation ${{m}}x{{n;+}}y{{p;+}}=0$, et une maison est au point $M({{r}}\\,;\\,{{m}})$. On veut savoir si la maison est sur la route.', '$M$ est sur la route si ses coordonnées vérifient l\'équation : on les remplace.')], [JP, JP], delay=45)
modele('O28b-methode-comparer-pentes', CH + '2', 'Comparer deux pentes.', '2-318',
       [methode(1, 'La droite $d$ a pour équation $' + REDM + '$, et $d\'$ passe par les points $A(1\\,;\\,{{r}})$ et $B(3\\,;\\,{{n}})$. On veut savoir si $d$ et $d\'$ sont parallèles.', 'Deux droites sont parallèles quand elles ont la même pente : on calcule celle de $d\'$ et on la compare à ${{m}}$.'),
        methode(1, 'On connaît les coordonnées de quatre points $A$, $B$, $C$ et $D$, d\'abscisses différentes. On veut savoir si les droites $(AB)$ et $(CD)$ sont parallèles.', 'Deux droites sont parallèles quand elles ont la même pente : on calcule celle de $(AB)$ et celle de $(CD)$.')], [JP, JP], noeud=INTER, delay=45)
modele('O28c-methode-point-commun', CH + '3', 'Résoudre une équation pour trouver un point commun.', '2-319',
       [methode(2, f'Les droites $d$ et $d\'$ ont pour équations ${REDM}$ et ${REDN}$. On veut les coordonnées de leur point d\'intersection.', 'Au point d\'intersection, les deux équations donnent le même $y$ : on résout ${{m}}x{{p;+}}={{n}}x{{r;+}}$.'),
        methode(2, 'Avec deux forfaits, le prix $y$ de $x$ séances est $y={{eval:abs(m)}}x{{eval:abs(p)+20;+}}$ ou $y={{eval:abs(m)+abs(n)}}x{{eval:abs(r);+}}$. On veut le nombre de séances pour lequel les deux prix sont égaux.', 'Les deux prix sont égaux quand les deux expressions de $y$ sont égales : on résout une équation.')], [JP, JP], noeud=INTER, delay=45)
modele('O28d-methode-equation-de-droite', CH + '4', 'Calculer une pente, puis une ordonnée à l\'origine.', '2-314',
       [methode(3, 'On connaît les points $A(1\\,;\\,{{p}})$ et $B(4\\,;\\,{{r}})$. On veut l\'équation réduite de la droite $(AB)$.', 'L\'équation est de la forme $y=mx+p$ : les deux points donnent la pente $m$, puis l\'un d\'eux donne $p$.'),
        methode(3, 'Une bougie raccourcit régulièrement. On connaît sa hauteur après $2$ h et après $5$ h. On veut une formule qui donne sa hauteur en fonction de la durée.', 'Les deux relevés sont deux points d\'une droite : on calcule sa pente, puis son ordonnée à l\'origine.')], [JP, JP], delay=45)
