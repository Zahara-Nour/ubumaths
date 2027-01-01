"""Écrit les 10 modèles neufs du groupe « Utiliser une translation » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-3e-vecteurs/g1.py scripts/questions/3e-objectifs-vecteurs-translation
"""
import sys

from commun import *  # noqa: F403
from commun import RES  # noqa: F401

modele = groupe(sys.argv[1], TRANS)
P = '3-024'
AB = [var('a', '2..4;±'), var('b', '1..3;±')]


def coin(nom, x, y, place='haut-droite'):
    return f'{nom} = point({x}, {y}, etiquette="{place}")'


# Étiquettes des deux bouts d'une flèche, du côté opposé à la flèche
EA = '{{if:b>0|bas|haut}}-{{if:a>0|gauche|droite}}'
EB = '{{if:b>0|haut|bas}}-{{if:a>0|droite|gauche}}'


# --- Objectif 1 : image d'un point --------------------------------------------------------------------------
IMAGE = "verifier: point M' = translation(M, vecteur=(A, B))"
LIBRE = [var('xa', '1..11'), var('ya', '1..8'), *AB, var('xm', '1..11'), var('ym', '1..8')]
DANS = ['xa+a >= 1', 'xa+a <= 11', 'ya+b >= 1', 'ya+b <= 8', 'xm+a >= 1', 'xm+a <= 11', 'ym+b >= 1', 'ym+b <= 8',
        'abs(a*(ym-ya)-b*(xm-xa)) >= 5', 'abs(a) != abs(b)']
COMPTE = 'De $A$ à $B$, on avance de {{eval:abs(a)}} carreau{{if:abs(a)>1|x|}} vers la {{if:a>0|droite|gauche}} et de {{eval:abs(b)}} vers le {{if:b>0|haut|bas}}.'
PAR = "On obtient ainsi un parallélogramme $ABM'M$ : ses côtés $[AB]$ et $[MM']$ sont parallèles et de même longueur."
J1 = {'xa': 2, 'ya': 6, 'a': 3, 'b': 1, 'xm': 5, 'ym': 2}


def sur_grille(debut, avec_fleche):
    corps = '\n'.join([coin('A', '{{xa}}', '{{ya}}', EA), coin('B', E('xa+a'), E('ya+b'), EB), coin('M', '{{xm}}', '{{ym}}')] + (['vecteur(A, B)'] if avec_fleche else []))
    return variation(debut + '\n\n' + construire('0 ; 12 ; 0 ; 9', 'outils: point\n' + IMAGE, corps), LIBRE, [],
                     [COMPTE, "On fait le même déplacement à partir de $M$ pour arriver en $M'$. " + PAR],
                     'Compte les carreaux pour aller de $A$ à $B$, vers la droite ou la gauche, puis vers le haut ou le bas.', DANS)


modele('O1a-image-point-quadrillage', 'Construire l\'image d\'un point par une translation : cas 1', 'Sur un quadrillage, avec ou sans la flèche.', P,
       [sur_grille("Place le point $M'$, image du point $M$ par la translation qui transforme $A$ en $B$.", True),
        sur_grille("Place le point $M'$, image du point $M$ par la translation qui transforme $A$ en $B$.", False)],
       [J1, J1], delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, J1, 'point(8;3)', {'Erreur : sens contraire': 'point(2;1)', 'Erreur : carreaux échangés': 'point(6;5)',
                                                                       'Erreur : symétrique par rapport à B': 'point(5;12)'})])

UNI = [((1, 6), (4, 7), (5, 2)), ((2, 2), (6, 1), (4, 5)), ((10, 2), (6, 3), (9, 5)), ((2, 7), (3, 3), (7, 6))]


def croise(A, B, M):
    """L'autre intersection des deux reports : symétrique de M' par rapport à (MB)."""
    I = (M[0] + B[0] - A[0], M[1] + B[1] - A[1])
    d = (B[0] - M[0], B[1] - M[1])
    t = ((I[0] - M[0]) * d[0] + (I[1] - M[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return round(2 * (M[0] + t * d[0]) - I[0], 3), round(2 * (M[1] + t * d[1]) - I[1], 3)


def uni(A, B, M):
    h, g = B[1] > A[1], B[0] > A[0]
    ea, eb = f'{"bas" if h else "haut"}-{"gauche" if g else "droite"}', f'{"haut" if h else "bas"}-{"droite" if g else "gauche"}'
    corps = '\n'.join([coin('A', *A, ea), coin('B', *B, eb), coin('M', *M, ('bas' if M[1] < A[1] else 'haut') + ('-gauche' if g else '-droite')), 'vecteur(A, B)'])
    return variation("Construis le point $M'$, image du point $M$ par la translation qui transforme $A$ en $B$.\n\n" + construire('0 ; 12 ; 0 ; 8', IMAGE, corps, False),
                     [], [], ["$ABM'M$ doit être un parallélogramme : ses côtés opposés ont la même longueur.",
                              'Avec le compas, on reporte la longueur $AB$ à partir de $M$, puis la longueur $AM$ à partir de $B$.',
                              "Les deux arcs se coupent en deux points : $M'$ est celui pour lequel $ABM'M$ n'est pas croisé."],
                     "$ABM'M$ est un parallélogramme : ses côtés opposés ont la même longueur. Quelles longueurs peux-tu reporter au compas ?")


def specs_uni(i, A, B, M):
    r = 'report(%s;%s;%s;%s;%s;%s)|report(%s;%s;%s;%s;%s;%s)|' % (*M, *A, *B, *B, *A, *M)
    a, b = B[0] - A[0], B[1] - A[1]
    return gestes(i, {}, r + 'point(%s;%s)' % (M[0] + a, M[1] + b), {'Erreur : quadrilatère croisé': r + 'point(%s;%s)' % croise(A, B, M),
                                                                     'Erreur : sens contraire': 'point(%s;%s)' % (M[0] - a, M[1] - b)})


modele('O1b-image-point-compas', 'Construire l\'image d\'un point par une translation : cas 2', 'Sur papier uni, au compas.', P,
       [uni(*c) for c in UNI], [{}] * 4, delay=120, en_plus=[s for i, c in enumerate(UNI) for s in specs_uni(i, *c)])

# --- Objectif 2 : image d'une figure ------------------------------------------------------------------------
TRI, QUA, TRI2 = [(1, 1), (4, 1), (2, 4)], [(9, 3), (13, 3), (12, 6), (10, 6)], [(6, 1), (9, 2), (7, 4)]
NOMS = 'EFGH'
SOMMETS = 'On fait glisser chaque sommet de la figure de la même façon, puis on relie les images dans le même ordre.'


def figure_image(points, de, vers, autres, variables, conditions, etape, hint, debut, fenetre):
    n = len(points)
    nom = NOMS[:n]
    c = (sum(x for x, _ in points) / n, sum(y for _, y in points) / n)
    corps = [coin(s, *p, c2_place(p, c)) for s, p in zip(nom, points)] + [f'polygone({", ".join(nom)})'] + autres
    return variation(debut + '\n\n' + construire(fenetre, f'verifier: translation de {de} vers {vers}', '\n'.join(corps)), variables, [],
                     [etape, SOMMETS], hint, conditions)


def c2_place(p, c):
    return ('haut' if p[1] > c[1] else 'bas') + '-' + ('droite' if p[0] > c[0] else 'gauche')


DEB = 'Trace l\'image {} par la translation qui transforme $A$ en $B$.'
HF = 'Commence par un sommet : fais, à partir de lui, le déplacement de $A$ à $B$. Recommence avec les autres sommets.'


def apart(points, xa, ya, variables, quoi):
    return figure_image(points, 'A', 'B', [coin('A', xa, ya, EA), coin('B', E(f'{xa}+a'), E(f'{ya}+b'), EB), 'vecteur(A, B)'], variables, [],
                        COMPTE, HF, DEB.format(quoi), '0 ; 14 ; 0 ; 11')


J2 = [{'a': 6, 'b': 1}, {'a': -7, 'b': -2}, {'a': 2, 'b': 5}]
SP2 = []
for i, (pts, j) in enumerate(zip([TRI, QUA, TRI2], J2)):
    SP2 += gestes(i, j, poly(glisse(pts, j['a'], j['b'])), {
        'Erreur : un côté oublié': poly(glisse(pts, j['a'], j['b'])).rsplit('|', 1)[0],
        'Erreur : un carreau de moins': poly(glisse(pts, j['a'] - (1 if j['a'] > 0 else -1), j['b']))})
modele('O2a-image-figure-fleche-a-cote', 'Construire l\'image d\'une figure par une translation : cas 1', 'Flèche dessinée à côté de la figure, sur un quadrillage.', P,
       [apart(TRI, 2, 8, [var('a', '5..8'), var('b', '1..2')], 'du triangle $EFG$'),
        apart(QUA, 12, 10, [var('a', '-8..-5'), var('b', '-2..-1')], 'du quadrilatère $EFGH$'),
        apart(TRI2, 1, 2, [var('a', '1..3'), var('b', '5')], 'du triangle $EFG$')], J2, delay=90, en_plus=SP2)

T3, Q3 = [(4, 3), (9, 4), (5, 8)], [(4, 3), (9, 4), (8, 7), (5, 8)]
OFF = [var('a', '-3..3'), var('b', '-2..2')]


def par_sommet(points, i):
    s = NOMS[i]
    cotes = [(q[0] - p[0], q[1] - p[1]) for p, q in zip(points, points[1:] + points[:1])]
    x, y = points[i]
    quoi = f'{"du triangle" if len(points) == 3 else "du quadrilatère"} ${NOMS[:len(points)]}$'
    return figure_image(points, s, 'P', [coin('P', E(f'{x}+a'), E(f'{y}+b'), 'haut-gauche')], OFF,
                        ['abs(a)+abs(b) >= 3', 'a*b != 0'] + [f'({dx})*b-({dy})*a != 0' for dx, dy in cotes],
                        f'De ${s}$ à $P$, on avance de {{{{eval:abs(a)}}}} carreau{{{{if:abs(a)>1|x|}}}} vers la {{{{if:a>0|droite|gauche}}}} et de {{{{eval:abs(b)}}}} vers le {{{{if:b>0|haut|bas}}}}.',
                        f'L\'image de ${s}$ est déjà placée : c\'est $P$. Fais le même déplacement à partir des autres sommets ; l\'image peut chevaucher la figure.',
                        f'Trace l\'image {quoi} par la translation qui transforme ${s}$ en $P$.', '0 ; 13 ; 0 ; 11')


J2b = {'a': 3, 'b': -2}
modele('O2b-image-figure-sommet', 'Construire l\'image d\'une figure par une translation : cas 2', 'La translation envoie un sommet de la figure sur un point donné.', P,
       [par_sommet(T3, 0), par_sommet(Q3, 2), par_sommet(T3, 2)], [J2b] * 3, delay=90,
       en_plus=[s for i, p in enumerate([T3, Q3, T3]) for s in gestes(i, J2b, poly(glisse(p, 3, -2)), {
           'Erreur : sens contraire': poly(glisse(p, -3, 2)), 'Erreur : déplacement d\'un carreau de trop': poly(glisse(p, 4, -2))})])

# --- Objectif 3 : coordonnées -------------------------------------------------------------------------------
XY = [var('xa', '-9..9'), var('ya', '-9..9'), var('a', '2..9;±'), var('b', '2..9;±'), var('xm', '-9..9'), var('ym', '-9..9')]


def coordonnees(A, B, M, I, phrase):
    cases, cond = couple('xm+a', 'ym+b', [('xm-a', 'ym-b', 'Sens contraire', f'Tu as fait le déplacement de ${B}$ vers ${A}$ : il va de ${A}$ vers ${B}$.'),
                                          ('a', 'b', 'Déplacement seul', f'C\'est le déplacement de ${A}$ à ${B}$ : il reste à le faire à partir de ${M}$.'),
                                          ('xm+xa+a', 'ym+ya+b', 'Coordonnées ajoutées', f'Tu as ajouté les coordonnées de ${B}$ : ajoute plutôt le déplacement de ${A}$ à ${B}$.')])
    return variation(f'Dans un repère, on connaît trois points :\n\n- ${A}({{{{xa}}}}\\,;\\,{{{{ya}}}})$\n- ${B}({E("xa+a")}\\,;\\,{E("ya+b")})$\n- ${M}({{{{xm}}}}\\,;\\,{{{{ym}}}})$\n\n'
                     + phrase + f'\n\n${I}(?\\,;\\,?)$', XY, cases,
                     [f'De ${A}$ à ${B}$, l\'abscisse {{{{if:a>0|augmente|diminue}}}} de {E("abs(a)")} et l\'ordonnée {{{{if:b>0|augmente|diminue}}}} de {E("abs(b)")}.',
                      f'On fait le même déplacement à partir de ${M}$.',
                      f'Abscisse : ${{{{xm}}}}{{{{a;+}}}}={E("xm+a")}$', f'Ordonnée : ${{{{ym}}}}{{{{b;+}}}}={E("ym+b")}$'],
                     f'Cherche d\'abord de combien l\'abscisse change de ${A}$ à ${B}$, puis de combien l\'ordonnée change.',
                     cond + ['abs(xa+a) <= 9', 'abs(ya+b) <= 9', 'abs(xm+a) <= 15', 'xa != 0', 'ya != 0', 'a*(ym-ya)-b*(xm-xa) != 0'])


J3 = {'xa': -3, 'ya': 4, 'a': 5, 'b': -6, 'xm': -1, 'ym': 2}
modele('O3a-coordonnees-sans-figure', 'Calculer les coordonnées de l\'image d\'un point par une translation', 'Sans figure, coordonnées négatives comprises.', P,
       [coordonnees('A', 'B', 'M', "M'", "Le point $M'$ est l'image de $M$ par la translation qui transforme $A$ en $B$."),
        coordonnees('E', 'F', 'C', 'D', 'Le point $D$ est l\'image de $C$ par la translation de vecteur $\\overrightarrow{EF}$.')], [J3, J3], delay=90)

# --- Objectif 4 : longueur, angle, aire ---------------------------------------------------------------------


def deux(points, a, b, desc, plus=()):
    """Un polygone et son image, sans échelle."""
    n = len(points)
    nom = 'ABCD'[:n]
    c = (sum(x for x, _ in points) / n, sum(y for _, y in points) / n)
    l = [coin(s, *p, c2_place(p, c)) for s, p in zip(nom, points)] + [coin(s + "'", p[0] + a, p[1] + b, c2_place(p, c)) for s, p in zip(nom, points)]
    l += [f'polygone({", ".join(nom)})', f'polygone({", ".join(s + chr(39) for s in nom)})', *plus]
    return figure('0 ; 15 ; 0 ; 9', '\n'.join(l), desc, grille=False)


DESC = "Le triangle ABC et son image A'B'C', plus à droite."
T = deux([(1.5, 2), (6.5, 1.5), (3, 5.5)], 7, 2, DESC)
IMG = "Le triangle $A'B'C'$ est l'image du triangle $ABC$ par une translation (la figure n'est pas à l'échelle).\n\n"
CM = '~\\unit{cm}'


def longueur(cherche, attendu, erreurs, etapes, hint):
    return variation(IMG + T + f"\n\nOn sait que :\n\n- $AB={{{{x}}}}{CM}$\n- $BC={{{{y}}}}{CM}$\n- $AA'={{{{t}}}}{CM}$\n\n${cherche}=?{CM}$",
                     [var('x', '3..9'), var('y', '3..9'), var('t', '4..12')], [case(attendu, [err(*e) for e in erreurs])], etapes, hint,
                     distinctes('x', 'y', 't'))


CONS = 'Une translation conserve les longueurs.'
GLI = ('{{t}}', 'Longueur du glissement', 'C\'est la longueur du glissement : elle ne change pas les côtés du triangle.')
J4 = {'x': 5, 'y': 7, 't': 9}
modele('O4a-longueur', 'Trouver une longueur grâce à une translation', 'Un côté de l\'image, ou la distance entre un point et son image.', P,
       [longueur("B'C'", '{{y}}', [GLI, ('{{x}}', 'Autre côté', 'C\'est un autre côté : regarde les lettres. Quel segment a pour image celui que tu cherches ?'),
                                   ('{{eval:y+t}}', 'Glissement ajouté', 'Le triangle glisse sans s\'agrandir : n\'ajoute pas la longueur du glissement.')],
                 [CONS, "$[B'C']$ est l'image de $[BC]$, donc $B'C'=BC={{y}}~\\unit{cm}$"], "Quel côté du triangle $ABC$ a pour image le segment $[B'C']$ ?"),
        longueur("A'B'", '{{x}}', [GLI, ('{{y}}', 'Autre côté', 'C\'est un autre côté : regarde les lettres. Quel segment a pour image celui que tu cherches ?'),
                                   ('{{eval:x+t}}', 'Glissement ajouté', 'Le triangle glisse sans s\'agrandir : n\'ajoute pas la longueur du glissement.')],
                 [CONS, "$[A'B']$ est l'image de $[AB]$, donc $A'B'=AB={{x}}~\\unit{cm}$"], "Quel côté du triangle $ABC$ a pour image le segment $[A'B']$ ?"),
        longueur("CC'", '{{t}}', [('{{y}}', 'Côté du triangle', 'C\'est un côté du triangle. Ici, on cherche la distance entre un point et son image.'),
                                  ('{{x}}', 'Côté du triangle', 'C\'est un côté du triangle. Ici, on cherche la distance entre un point et son image.'),
                                  ('{{eval:y+t}}', 'Longueurs ajoutées', 'N\'ajoute rien : tous les points glissent de la même longueur.')],
                 ['Par une translation, tous les points glissent de la même longueur.', "Donc $CC'=AA'={{t}}~\\unit{cm}$"],
                 "Le point $C$ glisse-t-il plus loin que le point $A$, moins loin, ou de la même longueur ?")], [J4] * 3, delay=60)


def angle(cherche, attendu, erreurs, etapes, hint):
    return variation(IMG + T + f"\n\nOn sait que :\n\n- $\\widehat{{BAC}}={{{{p}}}}^\\circ$\n- $\\widehat{{ABC}}={{{{q}}}}^\\circ$\n\n$\\widehat{{{cherche}}}=?^\\circ$",
                     [var('p', '50..80'), var('q', '30..48')], [case(attendu, [err(*e) for e in erreurs])], etapes, hint,
                     distinctes('p', 'q', '180-p-q') + ['p+q != 90'])


CA = 'Une translation conserve les angles.'
modele('O4b-angle', 'Trouver un angle grâce à une translation', 'Un angle de l\'image, donné ou à calculer avec la somme des angles.', P,
       [angle("A'B'C'", '{{q}}', [('{{p}}', 'Autre angle', 'C\'est l\'angle en $A$ : regarde la lettre du milieu de l\'angle cherché.'),
                                  ('{{eval:180-q}}', 'Supplémentaire', 'Ne calcule pas le supplémentaire : la translation conserve l\'angle.'),
                                  ('{{eval:180-p-q}}', 'Troisième angle', 'C\'est le troisième angle du triangle : regarde la lettre du milieu de l\'angle cherché.')],
              [CA, "$\\widehat{A'B'C'}$ est l'image de $\\widehat{ABC}$, donc $\\widehat{A'B'C'}={{q}}^\\circ$"],
              'Quel angle du triangle $ABC$ a pour image l\'angle cherché ?'),
        angle("A'C'B'", '{{eval:180-p-q}}', [('{{p}}', 'Angle en A', 'C\'est l\'angle en $A$ : on cherche celui dont le sommet est l\'image de $C$.'),
                                             ('{{q}}', 'Angle en B', 'C\'est l\'angle en $B$ : on cherche celui dont le sommet est l\'image de $C$.'),
                                             ('{{eval:p+q}}', 'Somme des deux angles', 'Tu as ajouté les deux angles connus : il reste à enlever cette somme de 180 degrés.')],
              ['La somme des angles du triangle $ABC$ est $180^\\circ$ : $\\widehat{ACB}=180-{{p}}-{{q}}={{eval:180-p-q}}^\\circ$',
               CA + " Donc $\\widehat{A'C'B'}={{eval:180-p-q}}^\\circ$"],
              'Calcule d\'abord l\'angle en $C$ du triangle $ABC$ : la somme des trois angles est 180 degrés.')], [{'p': 62, 'q': 41}] * 2, delay=60)

R = deux([(1.5, 1.5), (6.5, 1.5), (1.5, 5)], 7, 2.5, "Le triangle ABC, rectangle en A, et son image A'B'C', plus à droite.",
         ['angle(B, A, C, marque="carre")'])
PLUS = 'N\'ajoute pas la longueur du glissement : le triangle ne change pas de taille.'
modele('O4c-perimetre-aire', 'Trouver un périmètre ou une aire grâce à une translation', 'Données réparties entre la figure et son image.', P,
       [variation(IMG + T + f"\n\nOn sait que :\n\n- $AB={{{{x}}}}{CM}$\n- $BC={{{{y}}}}{CM}$\n- $A'C'={{{{z}}}}{CM}$\n- $AA'={{{{t}}}}{CM}$\n\nLe périmètre du triangle $A'B'C'$ est égal à $?{CM}$",
                  [var('x', '5..9'), var('y', '5..9'), var('z', '5..9'), var('t', '10..14')],
                  [case(E('x+y+z'), [err(E('x+y+z+t'), 'Glissement ajouté', PLUS), err(E('x+y'), 'Un côté oublié', 'Il manque un côté : un triangle en a trois.'),
                                     err(E('2*(x+y+z)'), 'Deux triangles', 'Tu as compté les deux triangles : on demande le périmètre d\'un seul.')])],
                  [CONS + " Les côtés de $A'B'C'$ ont donc les mêmes longueurs que ceux de $ABC$.", '${{x}}+{{y}}+{{z}}={{eval:x+y+z}}$, donc le périmètre est $' + E('x+y+z') + CM + '$'],
                  'Les deux triangles ont les mêmes longueurs de côtés. Une des quatre données ne sert pas.', ['x != y']),
        variation("Le triangle $A'B'C'$ est l'image du triangle $ABC$, rectangle en $A$, par une translation (la figure n'est pas à l'échelle).\n\n" + R
                  + f"\n\nOn sait que :\n\n- $AB={{{{x}}}}{CM}$\n- $A'C'={{{{y}}}}{CM}$\n- $AA'={{{{t}}}}{CM}$\n\nL'aire du triangle $A'B'C'$ est égale à $?~\\unit{{cm^2}}$",
                  [var('x', '4..12'), var('y', '3..11'), var('t', '4..14')],
                  [case(E('x*y/2'), [err(E('x*y'), 'Moitié oubliée', 'Tu as calculé l\'aire d\'un rectangle : le triangle en est la moitié.'),
                                     err(E('x*t/2'), 'Glissement pris pour un côté', 'Tu as utilisé la longueur du glissement : ce n\'est pas un côté du triangle.'),
                                     err(E('x+y'), 'Longueurs ajoutées', 'Pour une aire, on multiplie les deux côtés de l\'angle droit, puis on prend la moitié.')], )],
                  ["Une translation conserve les longueurs et les angles : $A'B'={{x}}~\\unit{cm}$ et le triangle $A'B'C'$ est rectangle en $A'$",
                   '${{x}}\\times{{y}}\\div2={{eval:x*y/2}}$, donc l\'aire est ${{eval:x*y/2}}~\\unit{cm^2}$'],
                  'Quels sont les deux côtés de l\'angle droit ? Une des trois données ne sert pas.', ['mod(x*y,2) == 0', 'x != y', 'x != t'] + distinctes('x*y/2', 'x*y', 'x*t/2', 'x+y'))],
       [{'x': 6, 'y': 8, 'z': 7, 't': 10}, {'x': 8, 'y': 5, 't': 11}], delay=90)

# --- Objectif 5 : parallélogramme ---------------------------------------------------------------------------
L, V, J = alphabet('ABCD', 'EFGH', 'RSTU')
RIEN = 'on ne peut pas savoir'
ORDRE = 'Mauvais ordre des sommets'


def quadri(phrase, juste, faux, etape, dernier='On peut savoir : un point et son image glissent comme les deux autres.'):
    return qcm(phrase + '\n\nLequel de ces quadrilatères est sûrement un parallélogramme ?', [f'${L(q)}$' for q in [juste, *faux]] + [RIEN], 0,
               {1: (ORDRE, 'Regarde l\'ordre des lettres : ce quadrilatère serait croisé.'), 2: (ORDRE, 'Dans ce quadrilatère, les deux segments qui glissent l\'un sur l\'autre ne sont pas des côtés opposés.'),
                3: ('On peut savoir', dernier)}, [J],
               [etape, f'On fait le tour dans l\'ordre : ${L(juste)}$ est un parallélogramme.'],
               'Fais un dessin à main levée, puis fais le tour du quadrilatère sans croiser ses côtés.', melanger=True)


NA = 'Les points ${}$, ${}$ et ${}$ ne sont pas alignés. '.format(*(L(x) for x in 'ABC'))
modele('O5a-sans-figure', 'Reconnaître un parallélogramme à partir d\'une translation : cas 1', 'Sans figure : l\'ordre des lettres.', P,
       [quadri(NA + f'Le point ${L("D")}$ est l\'image du point ${L("C")}$ par la translation qui transforme ${L("A")}$ en ${L("B")}$.', 'ABDC', ['ABCD', 'ACBD'],
               f'$[{L("AB")}]$ et $[{L("CD")}]$ sont parallèles et de même longueur, dans le même sens de ${L("A")}$ à ${L("B")}$ et de ${L("C")}$ à ${L("D")}$.'),
        quadri(NA + f'Le point ${L("C")}$ est l\'image du point ${L("B")}$ par la translation qui transforme ${L("A")}$ en ${L("D")}$.', 'ABCD', ['ADBC', 'ABDC'],
               f'$[{L("AD")}]$ et $[{L("BC")}]$ sont parallèles et de même longueur, dans le même sens de ${L("A")}$ à ${L("D")}$ et de ${L("B")}$ à ${L("C")}$.')],
       [{'j': 0}, {'j': 1}], delay=60)


def trois_glissements(pts, a, b, noms, justes, faux):
    l = []
    for (x, y), (p, q) in zip(pts, noms):
        l += [coin(p, x, y, 'bas-gauche' if a > 0 else 'bas-droite'), coin(q, E(f'{x}+({a})+c'), E(f'{y}+({b})'), 'haut-droite' if a > 0 else 'haut-gauche'), f'vecteur({p}, {q})']
    (p, q), (r, s), (t, u) = noms
    options = justes + [f[0] for f in faux]
    return cocher(f'La translation qui transforme ${p}$ en ${q}$ transforme aussi ${r}$ en ${s}$, et ${t}$ en ${u}$.\n\n'
                  + figure('0 ; 15 ; 0 ; 11', '\n'.join(l), f'Trois flèches égales, de {p} à {q}, de {r} à {s} et de {t} à {u}.')
                  + '\n\nCoche **tous** les parallélogrammes.', [f'${o}$' for o in options], list(range(len(justes))),
                  {len(justes) + i: f[1:] for i, f in enumerate(faux)}, [var('c', '0..2')],
                  ['Une flèche et son image sont les côtés opposés d\'un parallélogramme.', 'On fait le tour sans croiser les côtés : ' + ' et '.join(f'${j}$' for j in justes) + ' sont des parallélogrammes.'],
                  'Suis les lettres avec le doigt : si les côtés se croisent, ce n\'est pas un parallélogramme.')


CR = ('Quadrilatère croisé', 'Suis les lettres dans l\'ordre : ce quadrilatère est croisé.')
modele('O5b-sur-une-figure', 'Reconnaître un parallélogramme à partir d\'une translation : cas 2', 'Sur une figure : tous les parallélogrammes.', P,
       [trois_glissements([(1, 1), (3, 5), (8, 2)], 4, 1, ['AB', 'CD', 'EF'], ['ABDC', 'ABFE'], [('ABCD', *CR), ('ABEF', *CR), ('CDEF', *CR)]),
        trois_glissements([(2, 8), (1, 4), (7, 1)], 4, -1 + 2, ['MN', 'PQ', 'RS'], ['MNQP', 'RSQP'], [('MNPQ', *CR), ('MNRS', *CR), ('PQRS', *CR)])],
       [{'c': 0}, {'c': 1}], delay=60)
