"""Écrit les 10 modèles neufs des objectifs « Ensembles de points et problèmes » (23 à 27), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-lieux.py scripts/questions/1spe-objectifs-produit-scalaire-lieux
"""
import sys
from math import acos, cos, degrees, pi, sqrt

from objectifs_1spe_prodscal_commun import (COULEUR, F, LIEUX, PS, au_choix, carre, co, dot, fr, groupe, liste, moins, oui_non, produits, ps, racine, reponse, variation, vec, vides)

modele = groupe(sys.argv[1], LIEUX)
MAMB = ps('MA', 'MB')
FORMULE = f'${MAMB}=MI^2-IA^2$'
H23 = f'Avec $I$ milieu de $[AB]$, décompose ${vec("MA")}$ et ${vec("MB")}$ en passant par $I$.'
CHASLES = f'${vec("MA")}={vec("MI")}+{vec("IA")}$ et ${vec("MB")}={vec("MI")}-{vec("IA")}$, donc {FORMULE}.'
REP = 'Dans un repère orthonormé, on considère les points '

# --- Objectif 23 : MA·MB avec le milieu ----------------------------------------------------------------------------------------------
T23 = 'Calculer MA·MB avec le milieu de [AB] : %s'


def milieu23(mi, ab):
    ia = F(ab, 2)
    x = mi * mi - ia * ia
    return variation(f'$I$ est le milieu de $[AB]$. $M$ est un point tel que $MI={mi}$, et $AB={ab}$.\n\n${MAMB}=?$', [],
                     [reponse(fr(x), (fr(mi * mi - ab * ab), 'AB au lieu de IA', 'C\'est la moitié de la longueur du segment qui intervient, pas le segment entier.'), (fr(mi * mi + ia * ia), 'Signe', 'Le produit d\'une somme par une différence donne une différence de carrés.'), (fr(-x), 'Ordre inversé', 'Vérifie dans quel ordre tu retranches les deux carrés.'))],
                     [CHASLES, f'$IA=\\dfrac{{AB}}{{2}}={fr(ia)}$.', f'${MAMB}={mi}^2-{f"{fr(ia)}^2" if ia.denominator == 1 else f"{chr(92)}left({fr(ia)}{chr(92)}right)^2"}={COULEUR % fr(x)}$.'], H23)


V23A = [milieu23(*x) for x in [(5, 6), (2, 10), (4, 8), (3, 4), (1, 6), (6, 12), (2, 3)]]
modele('O23a-mi-et-ab', T23 % 'cas 1', 'On donne MI et AB ; résultat positif, négatif ou nul.', '1SPE-317', V23A, vides(V23A), delay=90)


def guide23(mi, ab):
    ia = ab // 2
    x = mi * mi - ia * ia
    return variation(f'$I$ est le milieu de $[AB]$. $M$ est un point tel que $MI={mi}$, et $AB={ab}$.\n\n$IA=?$\n\n{FORMULE}\n\n$MI^2=?$\n\n$IA^2=?$\n\nDonc ${MAMB}=?$', [],
                     [reponse(str(ia), (str(ab), 'Segment entier', 'Le point $I$ est au milieu : prends la moitié.')), reponse(str(mi * mi), (str(2 * mi), 'Double au lieu du carré', 'Le carré d\'un nombre est ce nombre multiplié par lui-même.')),
                      reponse(str(ia * ia), (str(2 * ia), 'Double au lieu du carré', 'Le carré d\'un nombre est ce nombre multiplié par lui-même.')), reponse(str(x), (str(mi * mi + ia * ia), 'Signe', 'Les deux carrés se retranchent.'), (str(-x), 'Ordre inversé', 'Vérifie dans quel ordre tu retranches les deux carrés.'))],
                     [f'$I$ est le milieu de $[AB]$ : $IA={COULEUR % ia}$.', f'$MI^2={COULEUR % (mi * mi)}$ et $IA^2={COULEUR % (ia * ia)}$.', f'${MAMB}={mi * mi}-{ia * ia}={COULEUR % x}$.'], 'La formule vient de la relation de Chasles, en passant par $I$. Remplace chaque longueur par sa valeur.')


V23E = [guide23(*x) for x in [(7, 10), (3, 8), (5, 10), (6, 8)]]
modele('O23e-guide', T23 % 'pas à pas', 'Guidé : IA, les deux carrés, puis le produit scalaire.', '1SPE-317', V23E, vides(V23E), delay=75)

# --- Objectif 24 : MA·MB = 0 ----------------------------------------------------------------------------------------------------------
T24 = 'Trouver l\'ensemble des points M tels que MA·MB = 0 : cas %d'
O24 = ['le cercle de diamètre $[AB]$', 'le cercle de centre $A$ passant par $B$', 'la médiatrice de $[AB]$', 'la perpendiculaire à $(AB)$ passant par $A$']
M24 = [('Cercle de diamètre [AB]', 'Ce cercle est l\'ensemble des points d\'où l\'on voit le segment sous un angle droit, avec ses deux extrémités.'), ('Cercle de centre A', 'Ce cercle est l\'ensemble des points à une distance fixe de $A$.'),
       ('Médiatrice', 'La médiatrice est l\'ensemble des points à égale distance des deux extrémités.'), ('Perpendiculaire', 'Sur cette droite, c\'est l\'angle en $A$ qui est droit.')]


def lieu24(condition, juste, raison):
    return au_choix(f'$A$ et $B$ sont deux points distincts. L\'ensemble des points $M$ du plan tels que {condition} est :', O24, juste, dict(enumerate(M24)), [], [raison, f'C\'est **{O24[juste]}**.'],
                    'Que dit cette condition : un angle droit, et en quel point, ou une égalité de longueurs ?')


DROIT = 'Le produit scalaire est nul quand $M$ est en $A$, en $B$, ou quand l\'angle en $M$ est droit.'
V24A = [lieu24(f'${MAMB}=0$', 0, DROIT), lieu24(f'${ps("AM", "BM")}=0$', 0, DROIT), lieu24(f'${ps("AM", "AB")}=0$', 3, 'Le produit scalaire est nul quand $M$ est en $A$ ou quand $(AM)$ est perpendiculaire à $(AB)$.'), lieu24('$MA=MB$', 2, 'Les points à égale distance de $A$ et de $B$ forment une droite.'),
        lieu24('$MA=AB$', 1, 'La distance de $M$ à $A$ est fixe, égale à $AB$.'), lieu24('$MI=\\dfrac{AB}{2}$, où $I$ est le milieu de $[AB]$,', 0, 'La distance de $M$ à $I$ est fixe, égale à la moitié de $AB$.')]
modele('O24a-reconnaitre', T24 % 1, 'Reconnaître l\'ensemble parmi quatre, toujours les mêmes.', '1SPE-317', V24A, vides(V24A), delay=45)


def centre_rayon(a, b, k=0):
    a, b = tuple(map(F, a)), tuple(map(F, b))
    i = tuple((x + y) / 2 for x, y in zip(a, b))
    u = moins(b, a)
    n = carre(u)
    r2 = k + n / 4
    assert r2 > 0
    d = tuple((y - x) / 2 for x, y in zip(a, b))
    cx = lambda j: reponse(fr(i[j]), (fr(d[j]), 'Différence au lieu de la somme', 'Les coordonnées du milieu sont des moyennes : ajoute, puis divise par deux.'), (fr(2 * i[j]), 'Moitié oubliée', 'Divise la somme par deux.'))
    if k:
        erreurs = [(fr(r2), 'Racine oubliée', 'C\'est le carré du rayon : prends la racine carrée.'), (racine(k + n), 'AB au lieu de IA', 'C\'est la moitié de la longueur du segment qui intervient.'), (racine(n / 4), 'Cas du produit nul', 'Ce rayon est celui du cercle obtenu quand le produit scalaire est nul.')]
        lignes = [f'$I$, milieu de $[AB]$, a pour coordonnées $\\left({COULEUR % fr(i[0])}\\,;{COULEUR % fr(i[1])}\\right)$.', f'{FORMULE}, et $IA^2=\\dfrac{{AB^2}}{{4}}={fr(n / 4)}$.', f'$MI^2={fr(k)}+{fr(n / 4)}={fr(r2)}$, donc $r={COULEUR % racine(r2)}$.']
    else:
        erreurs = [(racine(n), 'Diamètre', 'Le segment est un diamètre : le rayon en est la moitié.'), (fr(r2), 'Racine oubliée', 'C\'est le carré du rayon : prends la racine carrée.')]
        lignes = ['C\'est le cercle de diamètre $[AB]$.', f'Son centre est le milieu de $[AB]$ : $I\\left({COULEUR % fr(i[0])}\\,;{COULEUR % fr(i[1])}\\right)$.', f'$AB={racine(n)}$, donc $r={COULEUR % racine(r2)}$.']
    return variation(f'{REP}{liste({"A": a, "B": b})}. L\'ensemble des points $M$ tels que ${MAMB}={fr(k)}$ est un cercle de centre $I$ et de rayon $r$. Donne les valeurs exactes.\n\n$I(?\\,;\\,?)$\n\n$r=?$', [],
                     [cx(0), cx(1), reponse(racine(r2), *erreurs)], lignes, H23 if k else 'Ce cercle a pour diamètre $[AB]$ : où est son centre ?')


V24B = [centre_rayon(*x) for x in [((1, 2), (7, 10)), ((-3, 1), (5, 7)), ((4, -2), (2, 4)), ((-1, -4), (3, 2)), ((0, 5), (6, -3)), ((2, 3), (-3, 1))]]
modele('O24b-centre-et-rayon', T24 % 2, 'Centre et rayon, avec des coordonnées.', '1SPE-317', V24B, vides(V24B), delay=120)

# --- Objectif 25 : MA·MB = k -------------------------------------------------------------------------------------------------------------
T25 = 'Trouver l\'ensemble des points M tels que MA·MB = k : cas %d'
O25 = ['un cercle', 'un seul point', 'l\'ensemble vide']
M25 = [('Cercle', 'Pour un cercle, le carré de $MI$ doit être strictement positif.'), ('Un seul point', 'Il n\'y a qu\'un seul point quand le carré de $MI$ est nul.'), ('Ensemble vide', 'L\'ensemble est vide quand le carré de $MI$ serait négatif.')]


def nature25(ab, k):
    q = F(ab * ab, 4)
    r2 = k + q
    j = 0 if r2 > 0 else 1 if r2 == 0 else 2
    fin = {0: f'$M$ est à la distance ${racine(r2) if r2 > 0 else 0}$ de $I$.', 1: '$M$ est confondu avec $I$.', 2: 'Un carré n\'est jamais négatif.'}[j]
    return au_choix(f'$A$ et $B$ sont deux points tels que $AB={ab}$. L\'ensemble des points $M$ du plan tels que ${MAMB}={k}$ est :', O25, j, dict(enumerate(M25)), [],
                    [f'Avec $I$ milieu de $[AB]$ : {FORMULE}, et $IA^2={fr(q)}$.', f'$MI^2={k}+{fr(q)}={fr(r2)}$. {fin}', f'L\'ensemble est **{O25[j]}**.'], H23 + ' Quel est alors le signe de $MI^2$ ?')


V25A = [nature25(*x) for x in [(6, 16), (6, -9), (6, -12), (10, -20), (4, -4), (8, -20), (2, 3)]]
modele('O25a-nature', T25 % 1, 'Nature de l\'ensemble selon k ; mêmes trois choix.', '1SPE-317', V25A, vides(V25A), delay=100)
V25B = [centre_rayon(*x) for x in [((1, 2), (5, 2), 5), ((-2, 1), (4, 1), -5), ((0, -1), (6, 7), 11), ((3, 4), (1, -2), 6), ((-1, 3), (3, 5), -1), ((2, -3), (-4, 5), -9)]]
modele('O25b-centre-et-rayon', T25 % 2, 'Centre et rayon, avec des coordonnées et k non nul.', '1SPE-317', V25B, vides(V25B), level=2, delay=180)

# --- Objectif 26 : travail d'une force ------------------------------------------------------------------------------------------------------
T26 = 'Calculer le travail d\'une force : cas %d'
O26 = ['moteur', 'résistant']
FAB = f'\\vec{{F}}\\cdot{vec("AB")}'
DEF = f'Le travail d\'une force constante $\\vec{{F}}$ sur un trajet rectiligne de $A$ à $B$ est $W={FAB}$, en joules.'
SIGNE = 'Un travail est moteur s\'il est positif, résistant s\'il est négatif.'


def travail(phrase, f, d, t, arr=False):
    x = f * d * cos(t * pi / 180)
    w = str(round(x))
    assert arr or abs(x - round(x)) < 1e-6
    assert abs(x % 1 - .5) > .02
    s = '\\approx' if arr else '='
    demi = {60: '\\dfrac{1}{2}', 120: '\\left(-\\dfrac{1}{2}\\right)', 180: '(-1)'}.get(t, f'\\cos {t}^\\circ')
    return oui_non(f'{phrase}\n\n{DEF} {SIGNE}' + (' Arrondis à l\'unité.' if arr else '') + f'\n\n$W{s} ?~\\unit{{J}}$',
                   [reponse(w, (str(f * d), 'Cosinus oublié', 'Seule la part de la force dans la direction du trajet travaille : il manque le cosinus de l\'angle.'), (str(-round(x)), 'Signe', 'Vérifie le signe du cosinus de l\'angle.'), (str(round(f * d * (1 - cos(t * pi / 180) ** 2) ** .5)), 'Sinus au lieu du cosinus', 'Le produit scalaire utilise le cosinus de l\'angle.'))],
                   'Ce travail est', O26, 0 if x > 0 else 1, [f'$W=F\\times AB\\times\\cos {t}^\\circ$.', f'$W={f}\\times {d}\\times {demi}{s} {COULEUR % w}~\\unit{{J}}$.'], 'Le travail est un produit scalaire : force, longueur du trajet et cosinus de l\'angle.', 'Regarde le signe du travail : positif, il est moteur ; négatif, il est résistant.')


ANG = 'et fait un angle de ${}^\\circ$ avec le sens du trajet.'
V26A = [travail('On tire une luge sur $40~\\unit{m}$ avec une corde. La force vaut $80~\\unit{N}$ ' + ANG.format(60), 80, 40, 60), travail('Un vent freine un cycliste sur $200~\\unit{m}$. La force du vent vaut $15~\\unit{N}$ ' + ANG.format(120), 15, 200, 120),
        travail('Une caisse glisse sur $6~\\unit{m}$. Le frottement vaut $50~\\unit{N}$ ' + ANG.format(180), 50, 6, 180), travail('Un remorqueur tire un bateau sur $60~\\unit{m}$. La force vaut $95~\\unit{N}$ ' + ANG.format(25), 95, 60, 25, True),
        travail('Un courant ralentit une nageuse sur $50~\\unit{m}$. La force du courant vaut $30~\\unit{N}$ ' + ANG.format(140), 30, 50, 140, True)]
modele('O26a-force-et-angle', T26 % 1, 'Force, trajet et angle ; travail moteur ou résistant.', '1SPE-436', V26A, vides(V26A), delay=100, noeud=PS)


def travail_coord(f, a, b):
    f, a, b = (tuple(map(F, x)) for x in (f, a, b))
    u = moins(b, a)
    x = dot(f, u)
    return oui_non(f'{DEF} {SIGNE}\n\nDans un repère orthonormé d\'unité $1~\\unit{{m}}$, la force, en newtons, est {co(chr(92) + "vec{F}", f)}, et le trajet va de {liste({"A": a, "B": b}).replace(" et ", " à ")}.\n\n$W=?~\\unit{{J}}$',
                   [reponse(fr(x), (fr(-x), 'Signe', 'Le trajet va de $A$ à $B$ : arrivée moins départ.'), (fr(f[0] * u[0] - f[1] * u[1]), 'Produits soustraits', 'Les deux produits s\'ajoutent.'), (fr(dot(f, b)), 'Point au lieu du vecteur', 'Utilise les coordonnées du vecteur du trajet, pas celles du point d\'arrivée.'))],
                   'Ce travail est', O26, 0 if x > 0 else 1, [f'{co(vec("AB"), u)}.', f'$W={produits(f, u)}={COULEUR % fr(x)}~\\unit{{J}}$.'], 'Calcule d\'abord les coordonnées du vecteur du trajet, puis le produit scalaire.', 'Regarde le signe du travail : positif, il est moteur ; négatif, il est résistant.')


V26B = [travail_coord(*x) for x in [((30, 10), (1, 2), (9, 4)), ((0, -50), (2, 1), (6, 5)), ((-20, 15), (0, 3), (10, 5)), ((40, -25), (3, 6), (8, 2)), ((12, 35), (-4, 7), (6, 1))]]
modele('O26b-coordonnees', T26 % 2, 'Force et trajet donnés par leurs coordonnées.', '1SPE-436', V26B, vides(V26B), delay=100, noeud=PS)

# --- Objectif 27 : problème concret -----------------------------------------------------------------------------------------------------------
T27 = 'Résoudre un problème concret avec la formule d\'Al-Kashi : cas %d'


def distance(texte, a, b, t, unite, n=0):
    c2 = a * a + b * b - 2 * a * b * cos(t * pi / 180)
    x = sqrt(c2)
    assert abs(x * 10 ** n % 1 - .5) > .02
    s = lambda v: f'{sqrt(v):.{n}f}'
    assert n == 0 or s(c2)[-1] != '0'
    ea, eb = (str(z).replace('.', '{,}') for z in (a, b))
    return variation(f'{texte}\n\n$?~\\unit{{{unite}}}$', [],
                     [reponse(s(c2), (s(a * a + b * b), 'Pythagore', 'Rien ne dit que l\'angle est droit : utilise la formule d\'Al-Kashi.'), (s(a * a + b * b + 2 * a * b * cos(t * pi / 180)), 'Signe', 'La formule d\'Al-Kashi retranche le double produit.'), (s(a * a + b * b - 2 * a * b * cos(t)), 'Calculatrice en radians', 'Vérifie que ta calculatrice est réglée en degrés.'))],
                     [f'Al-Kashi, avec $d$ la distance cherchée : $d^2={ea}^2+{eb}^2-2\\times {ea}\\times {eb}\\times\\cos {t}^\\circ$.', f'La calculatrice donne $d\\approx {COULEUR % s(c2).replace(".", "{,}")}~\\unit{{{unite}}}$.'], 'Fais un schéma : deux côtés et l\'angle qu\'ils forment sont connus.')


V27A = [distance('Pour mesurer la largeur $AB$ d\'un étang, on se place en $C$. On mesure $CA=120~\\unit{m}$, $CB=90~\\unit{m}$ et $\\widehat{ACB}=72^\\circ$. Quelle est la largeur de l\'étang ? Arrondis au mètre.', 120, 90, 72, 'm'),
        distance('Deux bateaux quittent le même port, en ligne droite. Leurs routes forment un angle de $110^\\circ$. Le premier a parcouru $14~\\unit{km}$, le second $9~\\unit{km}$. Quelle distance les sépare ? Arrondis au kilomètre.', 14, 9, 110, 'km'),
        distance('Les aiguilles d\'une horloge mesurent $60~\\unit{cm}$ et $90~\\unit{cm}$. À $4$ heures, elles forment un angle de $120^\\circ$. Quelle distance sépare leurs pointes ? Arrondis au centimètre.', 60, 90, 120, 'cm'),
        distance('Deux tunnels droits partent du même puits et forment un angle de $35^\\circ$. Ils mesurent $250~\\unit{m}$ et $400~\\unit{m}$. Quelle distance sépare leurs extrémités ? Arrondis au mètre.', 250, 400, 35, 'm')]
modele('O27a-une-longueur', T27 % 1, 'Trouver une longueur.', '1SPE-436', V27A, vides(V27A), level=2, delay=150, noeud=PS)


def angle27(texte, a, b, c):
    k = F(a * a + b * b - c * c, 2 * a * b)
    x = degrees(acos(k))
    assert abs(x % 1 - .5) > .02
    t = round(x)
    autre = round(degrees(acos((a * a + c * c - b * b) / (2 * a * c))))
    return variation(f'{texte} Arrondis au degré.\n\n$?~^\\circ$', [], [reponse(str(t), (str(180 - t), 'Signe', 'Vérifie le signe du cosinus : négatif, l\'angle est obtus ; positif, il est aigu.'), (str(autre), 'Mauvais côté opposé', 'Le côté à retrancher est celui qui est en face de l\'angle cherché.'))],
                     [f'Al-Kashi, avec $\\theta$ l\'angle cherché : ${c}^2={a}^2+{b}^2-2\\times {a}\\times {b}\\times\\cos\\theta$.', f'$\\cos\\theta={fr(k)}$, donc $\\theta\\approx {COULEUR % t}^\\circ$.'], 'Fais un schéma : quel est le côté en face de l\'angle cherché ?')


V27B = [angle27('Une régate suit un triangle de côtés $5~\\unit{km}$, $8~\\unit{km}$ et $11~\\unit{km}$. Quel angle forment les côtés de $5~\\unit{km}$ et de $8~\\unit{km}$ ?', 5, 8, 11),
        angle27('Les deux pieds d\'un compas mesurent chacun $12~\\unit{cm}$. Leurs pointes sont écartées de $7~\\unit{cm}$. Quel angle forment les deux pieds ?', 12, 12, 7),
        angle27('Un terrain triangulaire a des côtés de $30~\\unit{m}$, $40~\\unit{m}$ et $45~\\unit{m}$. Quel angle forment les côtés de $30~\\unit{m}$ et de $40~\\unit{m}$ ?', 30, 40, 45),
        angle27('Une voile triangulaire a des côtés de $6~\\unit{m}$, $7~\\unit{m}$ et $4~\\unit{m}$. Quel angle forment les côtés de $6~\\unit{m}$ et de $7~\\unit{m}$ ?', 6, 7, 4)]
modele('O27b-un-angle', T27 % 2, 'Trouver un angle.', '1SPE-436', V27B, vides(V27B), level=2, delay=150, noeud=PS)
