"""Ajoute les erreurs prévues à 12 modèles publiés, repris dans les séries du chapitre « périmètres et aires »
(6e).

Chantier series-6e-perimetres-aires, section « Erreurs prévues des modèles publiés : phase 0 » du journal,
validée par David le 2026-12-14. Source : l'instantané de prod
`scripts/questions/6e-series-perimetres-aires-publies/` (export du 2026-12-14) ; sortie :
`scripts/questions/6e-series-perimetres-aires-erreurs/`, lot `perimetres-aires-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des 25 cases listées au journal (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Règle dure : aucune erreur n'égale la bonne réponse sur un tirage. `verifier()` énumère TOUS les tirages
de chaque variation (plages finies, conditions du modèle) et compare, en valeur exacte, la bonne réponse
du modèle et chaque erreur ; une coïncidence arrête le script. Erreurs du journal remplacées pour cette
raison : l'aire du carré (côté quatre), l'aire du rectangle (six sur trois), π × R × R (rayon deux),
le périmètre du grand rectangle de la figure en L (toujours égal), l'aire ÷ 2 dans 059e3fc9 (longueur
deux), les carreaux de la figure en L sur quadrillage (3a6017c8 v4) ; retirées : les trois erreurs de 9f33998e v2 (voir ERREURS) et la division par k de 4343af4c v1
(quotient non décimal pour k = 3).

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-6e-perimetres-aires-erreurs.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-perimetres-aires-publies'
SORTIE = 'scripts/questions/6e-series-perimetres-aires-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule, espace des milliers)."""
    x = F(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, f"non décimal : {x}"
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    if len(ent) > 4:
        ent = f'{int(ent):,}'.replace(',', ' ')
    elif len(ent) == 4:
        ent = ent[0] + ' ' + ent[1:]
    dec = dec.rstrip('0')
    return ent + ('{,}' + dec if dec else '')


# ---------------------------------------------------------------------------------------------
# Figures en carreaux de 31d64c00 : erreurs calculées sur les polygones de l'énoncé
# ---------------------------------------------------------------------------------------------


def polygones(statement):
    """Les polygones des branches `{{if:j==k|…}}`, dans l'ordre de j (la dernière branche = le dernier j)."""
    blocs = re.split(r'polygone\(', statement)[:-1]
    res = []
    for bloc in blocs:
        pts = re.findall(r'a(\d+) = point\((\d+), (\d+), visible=faux\)', bloc)
        dernier = {}
        ordre = []
        for nom, x, y in pts:
            if nom == '1':
                dernier, ordre = {}, []
            dernier[nom] = (F(x), F(y))
            ordre.append(nom)
        res.append([dernier[n] for n in ordre])
    return res


def aire(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1]
                   for i in range(len(p)))) / 2


def perimetre_entier(p):
    total = F(0)
    for i in range(len(p)):
        (x1, y1), (x2, y2) = p[i], p[(i + 1) % len(p)]
        assert x1 == x2 or y1 == y2, 'côté oblique'
        total += abs(x2 - x1) + abs(y2 - y1)
    return total


def couper(p, axe, borne, garder_dessous):
    """Sutherland–Hodgman : garde la partie du polygone où coord[axe] ≤ borne (ou ≥)."""
    def dedans(q):
        return q[axe] <= borne if garder_dessous else q[axe] >= borne
    res = []
    for i in range(len(p)):
        a, b = p[i], p[(i + 1) % len(p)]
        if dedans(b):
            if not dedans(a):
                t = (borne - a[axe]) / (b[axe] - a[axe])
                res.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            res.append(b)
        elif dedans(a):
            t = (borne - a[axe]) / (b[axe] - a[axe])
            res.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return res


def bande(p, axe):
    """Aire de la première rangée (axe 1) ou colonne (axe 0) de carreaux de la figure."""
    debut = min(q[axe] for q in p)
    morceau = couper(couper(p, axe, debut, False), axe, debut + 1, True)
    return aire(morceau) if len(morceau) >= 3 else F(0)


def carreaux(p):
    """(carreaux entiers, demi-carreaux) : chaque carreau du quadrillage coupé par la figure."""
    entiers = demis = 0
    xs = [q[0] for q in p]
    ys = [q[1] for q in p]
    for x in range(int(min(xs)), int(max(xs))):
        for y in range(int(min(ys)), int(max(ys))):
            c = couper(couper(couper(couper(p, 0, F(x), False), 0, F(x + 1), True), 1, F(y), False),
                       1, F(y + 1), True)
            s = aire(c) if len(c) >= 3 else F(0)
            if s == 1:
                entiers += 1
            elif s == F(1, 2):
                demis += 1
            else:
                assert s == 0, f'carreau coupé autrement : {s}'
    return entiers, demis


def selon_j(valeurs):
    """Expression eval qui vaut valeurs[k - 1] quand j = k (même écriture que n dans le modèle)."""
    termes = []
    for k, v in enumerate(valeurs, start=1):
        v = F(v)
        ecrit = str(v.numerator) if v.denominator == 1 else f'{v.numerator}/{v.denominator}'
        termes.append(f'(1-min(abs(j-{k}),1))*{ecrit}')
    return '+'.join(termes)


with open(os.path.join(SOURCE, '31d64c00.json'), encoding='utf-8') as f:
    _m31 = json.load(f)
P31_V1 = polygones(_m31['variations'][0]['statement'])
P31_V2 = polygones(_m31['variations'][1]['statement'])
assert len(P31_V1) == 10 and len(P31_V2) == 7
# v1 : carreaux entiers seulement ; v2 : entiers et demis
PERIM_31 = selon_j([perimetre_entier(p) for p in P31_V1])
LIGNE_31_V1 = selon_j([aire(p) - bande(p, 1) for p in P31_V1])
DOUBLE_31_V1 = selon_j([aire(p) + bande(p, 1) for p in P31_V1])
_c2 = [carreaux(p) for p in P31_V2]
for p, (e, d) in zip(P31_V2, _c2):
    assert aire(p) == e + F(d, 2)
ENTIERS_DEMIS_31 = selon_j([e + d for e, d in _c2])
SANS_DEMIS_31 = selon_j([e for e, _ in _c2])
LIGNE_31_V2 = selon_j([aire(p) - bande(p, 1) for p in P31_V2])

# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_CARRE_DEUX = 'Un carré a quatre côtés, pas deux : le périmètre est le tour complet du carré.'
M_CARRE_TROIS = 'Tu as oublié un côté : le tour du carré passe par ses quatre côtés.'
M_CARRE_PLUS = ('Tu as ajouté quatre à la longueur du côté : le périmètre, c\'est quatre fois la longueur du'
                ' côté.')

M_RECT_DEMI = 'Tu n\'as compté que deux côtés : le tour du rectangle passe par ses quatre côtés.'
M_RECT_LARG = 'Tu as oublié une largeur : le rectangle a deux longueurs et deux largeurs.'
M_RECT_LONG = 'Tu as oublié une longueur : le rectangle a deux longueurs et deux largeurs.'

M_COTE_DEUX = ('Tu as partagé le périmètre en deux : un carré a quatre côtés de même longueur, partage-le'
               ' entre les quatre.')
M_COTE_FOIS = ('Tu as multiplié le périmètre par quatre : il faut au contraire le partager entre les quatre'
               ' côtés.')
M_COTE_MOINS = 'Tu as retiré quatre au périmètre : il faut le partager entre les quatre côtés.'

M_MANQ_SOMME = ('Tu as additionné les côtés connus : retire maintenant cette somme du périmètre pour trouver'
                ' le côté qui manque.')
M_MANQ_AJOUT = 'Tu as ajouté les côtés connus au périmètre : il faut les retirer.'
M_MANQ_UN = 'Tu n\'as retiré qu\'un seul côté : retire du périmètre tous les côtés connus.'

M_RECT_UNE_FOIS = ('Tu n\'as retiré le côté connu qu\'une fois : un rectangle a deux côtés de cette longueur,'
                   ' puis il reste à partager en deux.')
M_RECT_PARTAGE = ('Tu as partagé tout le périmètre en deux sans retirer d\'abord les deux côtés connus.')
M_RECT_PAS_PARTAGE = ('Tu as retiré les deux côtés connus : ce qui reste est la somme des deux autres côtés,'
                      ' partage-le encore en deux.')

M_PI_MOITIE = ('Tu as pris la moitié : avec le diamètre, le périmètre vaut pi fois le diamètre, sans le'
               ' partager en deux.')
M_PI_DOUBLE = ('Tu as doublé le diamètre : c\'est le rayon qu\'on double pour obtenir le diamètre, pas le'
               ' diamètre lui-même.')
M_PI_TROIS = 'Tu as remplacé pi par trois : l\'énoncé demande de prendre la valeur qu\'il donne.'
M_PI_R = ('Tu as multiplié le rayon par pi : c\'est le diamètre, le double du rayon, qu\'on multiplie par'
          ' pi.')
M_PI_R_QUATRE = ('Tu as doublé deux fois : le diamètre est le double du rayon, une seule fois, puis on'
                 ' multiplie par pi.')
M_PI_DIAM = 'Tu as calculé le diamètre : il faut encore le multiplier par pi.'

M_PROP_ECART = ('Tu as ajouté au périmètre l\'écart entre les diamètres : le périmètre est proportionnel au'
                ' diamètre, il est multiplié par le même nombre.')
M_PROP_DIAM = 'Tu as donné le nouveau diamètre : on demande le périmètre.'
M_PROP_DEPART = ('Tu as recopié le périmètre de départ : le diamètre a changé, le périmètre change'
                 ' aussi.')
M_RAPP_INVERSE = ('Tu as divisé le diamètre par le périmètre : c\'est le périmètre qu\'il faut diviser par le'
                  ' diamètre.')
M_RAPP_MOINS = 'Tu as soustrait le diamètre au périmètre : on demande une division.'
M_RAPP_FOIS = 'Tu as multiplié le périmètre par le diamètre : on demande une division.'

M_L_BORD = ('Tu as compté le bord du morceau retiré : il n\'est plus sur le contour de la figure.')
M_L_CREUX = 'Tu as oublié les deux côtés du creux : le contour passe aussi par eux.'
M_L_AIRE = ('Tu as multiplié la longueur par la hauteur du grand rectangle : c\'est une aire, pas le tour de'
            ' la figure.')
M_DEMI_DROITE = 'Le côté de droite est remplacé par le demi-cercle : il n\'est plus sur le contour.'
M_DEMI_ENTIER = ('Il n\'y a qu\'un demi-cercle : sa longueur est la moitié du périmètre du disque, pi fois le'
                 ' diamètre.')
M_DEMI_QUART = ('Tu as pris la moitié de pi fois le rayon : la longueur du demi-cercle est déjà pi fois le'
                ' rayon.')
M_PISTE_POINT = 'Le trait en pointillé est à l\'intérieur de la piste : il n\'est pas sur le contour.'
M_PISTE_DEUX = ('Chaque bout de la piste est un demi-cercle : les deux ensemble font un seul cercle'
                ' entier.')
M_PISTE_UN = 'Tu as compté un seul demi-cercle : la piste en a deux, un à chaque bout.'

M_LARG_MOINS = ('Tu as soustrait la longueur à l\'aire : l\'aire est la longueur fois la largeur, il faut'
                ' diviser.')
M_LARG_AIRE = 'Tu as recopié l\'aire : la largeur s\'obtient en divisant l\'aire par la longueur.'
M_LARG_FOIS = 'Tu as multiplié l\'aire par la longueur : il faut la diviser.'

M_MAISON_MUR = 'Tu as oublié un mur : la maison a deux murs de la même longueur.'
M_MAISON_TOIT = 'Tu as compté un côté du toit deux fois : chaque côté se compte une seule fois.'
M_MAISON_BAS = 'Tu as oublié le côté du bas : le tour de la figure passe par ses cinq côtés.'
M_QUAD_OUBLI = ('Tu as oublié un côté du coin : compte les carreaux le long de chacun des six côtés de la'
                ' figure.')
M_QUAD_DOUBLE = 'Tu as compté le côté du bas deux fois : chaque côté se compte une seule fois.'
M_QUAD_BORD = ('Tu as compté les carreaux le long du bord : le périmètre compte les côtés de carreaux, et un'
               ' carreau de coin en a deux sur le bord.')

M_CONV_TROP = ('Tu as décalé d\'un rang de trop : d\'une unité à la suivante, on multiplie seulement par'
               ' dix.')
M_CONV_RIEN = ('Tu n\'as pas converti : l\'unité demandée est plus petite, le nombre doit être plus'
               ' grand.')
M_CONV_DIV = ('Tu as divisé au lieu de multiplier : l\'unité demandée est plus petite, le nombre doit'
              ' grandir.')
M_KM_SOMME = 'Tu as additionné les deux nombres sans convertir d\'abord les kilomètres en mètres.'
M_KM_CENT = 'Un kilomètre vaut mille mètres, pas cent.'
M_KM_DIXMILLE = 'Un kilomètre vaut mille mètres, pas dix mille.'
M_M_SOMME = 'Tu as additionné les deux nombres sans convertir d\'abord les mètres en centimètres.'
M_M_DIX = 'Un mètre vaut cent centimètres, pas dix.'
M_M_MILLE = 'Un mètre vaut cent centimètres, pas mille.'

M_CARR_PERIM = ('Tu as compté les côtés de carreaux sur le bord : c\'est le périmètre. L\'aire compte les'
                ' carreaux de la figure.')
M_CARR_LIGNE = 'Tu as oublié une ligne de carreaux : compte-les rangée par rangée.'
M_CARR_DOUBLE = 'Tu as compté deux fois une ligne de carreaux : compte-les rangée par rangée, chacune une fois.'
M_CARR_ENTIERS = ('Tu as compté chaque demi-carreau comme un carreau entier : deux demi-carreaux font un'
                  ' carreau.')
M_CARR_SANS = 'Tu as oublié les demi-carreaux : deux demi-carreaux font un carreau.'

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs]) ; variations comptées depuis 0 (v2 du journal = 1)
# ---------------------------------------------------------------------------------------------

CM = '\\unit{cm}'
ERREURS = {
    # v2 : périmètre d'un carré de côté a1 cm = 4 a1 cm (aire a1 × a1 = 4 a1 pour a1 = 4 : remplacée)
    '060086c8': [
        (1, 0, [E('{{eval:2*a1}}' + CM, M_CARRE_DEUX, 'Deux côtés'),
                E('{{eval:3*a1}}' + CM, M_CARRE_TROIS, 'Un côté oublié'),
                E('{{eval:a1+4}}' + CM, M_CARRE_PLUS, 'Côté + 4')]),
    ],
    # v2 : périmètre du rectangle a cm × b cm = 2(a + b) (aire = périmètre pour six sur trois : remplacée)
    '66f9abbf': [
        (1, 0, [E('{{eval:a+b}}' + CM, M_RECT_DEMI, 'Demi-périmètre'),
                E('{{eval:2*a+b}}' + CM, M_RECT_LARG, 'Une largeur oubliée'),
                E('{{eval:a+2*b}}' + CM, M_RECT_LONG, 'Une longueur oubliée')]),
    ],
    # v2 (cm), v4 (m) : côté = a1, d'après le périmètre 4 a1
    '00e255ee': [
        (vi, 0, [E('{{eval:2*a1}}\\unit{' + u + '}', M_COTE_DEUX, 'Divisé par deux'),
                 E('{{eval:16*a1}}\\unit{' + u + '}', M_COTE_FOIS, 'Multiplié par quatre'),
                 E('{{eval:4*a1-4}}\\unit{' + u + '}', M_COTE_MOINS, 'Quatre retiré')])
        for vi, u in ((1, 'cm'), (3, 'm'))
    ],
    'd6633d24': [
        # v1 : triangle, côté c d'après P = a + b + c
        (0, 0, [E('{{eval:a+b}}', M_MANQ_SOMME, 'Somme des côtés connus'),
                E('{{eval:2*a+2*b+c}}', M_MANQ_AJOUT, 'Côtés ajoutés'),
                E('{{eval:b+c}}', M_MANQ_UN, 'Un seul côté retiré')]),
        # v2 : quadrilatère, côté f d'après P = a + b + c + f
        (1, 0, [E('{{eval:a+b+c}}', M_MANQ_SOMME, 'Somme des côtés connus'),
                E('{{eval:2*a+2*b+2*c+f}}', M_MANQ_AJOUT, 'Côtés ajoutés'),
                E('{{eval:b+c+f}}', M_MANQ_UN, 'Un seul côté retiré')]),
        # v3 : rectangle, autre côté n / 2 d'après P = 2a + n
        (2, 0, [E('{{eval:a+n}}', M_RECT_UNE_FOIS, 'Côté retiré une fois'),
                E('{{eval:(2*a+n)/2;d}}', M_RECT_PARTAGE, 'Périmètre partagé'),
                E('{{eval:n}}', M_RECT_PAS_PARTAGE, 'Pas partagé en deux')]),
    ],
    'cfb4c692': [
        # v1 : 3,14 × d
        (0, 0, [E('{{eval:157*d/100;d}}', M_PI_MOITIE, 'Moitié'),
                E('{{eval:628*d/100;d}}', M_PI_DOUBLE, 'Diamètre doublé'),
                E('{{eval:3*d}}', M_PI_TROIS, 'Pi pris égal à trois')]),
        # v2 : 2 × 3,14 × r (π × R × R = 2 π R pour r = 2 : remplacée)
        (1, 0, [E('{{eval:314*r/100;d}}', M_PI_R, 'π × R'),
                E('{{eval:1256*r/100;d}}', M_PI_R_QUATRE, 'Rayon doublé deux fois'),
                E('{{eval:2*r}}', M_PI_DIAM, 'Diamètre seul')]),
    ],
    '4343af4c': [
        # v1 : 3,14 × d × k (division par k remplacée : non décimale pour k = 3)
        (0, 0, [E('{{eval:(314*d+100*(k-1)*d)/100;d}}', M_PROP_ECART, 'Écart ajouté'),
                E('{{eval:k*d}}', M_PROP_DIAM, 'Nouveau diamètre'),
                E('{{eval:314*d/100;d}}', M_PROP_DEPART, 'Périmètre de départ')]),
        # v3 : 3,14 (diamètre ÷ périmètre ≈ 0,318, arrondi au centième comme 3,14)
        (2, 0, [E('0.32', M_RAPP_INVERSE, 'Division inversée'),
                E('{{eval:214*d/100;d}}', M_RAPP_MOINS, 'Soustraction'),
                E('{{eval:314*d*d/100;d}}', M_RAPP_FOIS, 'Multiplication')]),
    ],
    '60f165a8': [
        # v1 : figure en L, 2(L + H) (périmètre du grand rectangle toujours égal : remplacé par son aire)
        (0, 0, [E('{{eval:2*(L+H)+w}}', M_L_BORD, 'Bord intérieur compté'),
                E('{{eval:2*(L+H)-w-h}}', M_L_CREUX, 'Côtés du creux oubliés'),
                E('{{eval:L*H}}', M_L_AIRE, 'Aire')]),
        # v2 : 2L + l + 1,57 l, arrondi au dixième (calcul en millièmes, entier)
        (1, 0, [E('{{eval:floor((2000*L+2000*l+1570*l+50)/100)/10;d}}', M_DEMI_DROITE, 'Côté de droite compté'),
                E('{{eval:floor((2000*L+1000*l+3140*l+50)/100)/10;d}}', M_DEMI_ENTIER, 'Cercle entier'),
                E('{{eval:floor((2000*L+1000*l+785*l+50)/100)/10;d}}', M_DEMI_QUART, 'Moitié de π × R')]),
        # v3 : piste, 2L + 3,14 l, arrondi au dixième
        (2, 0, [E('{{eval:floor((2000*L+3140*l+1000*l+50)/100)/10;d}}', M_PISTE_POINT, 'Pointillé compté'),
                E('{{eval:floor((2000*L+6280*l+50)/100)/10;d}}', M_PISTE_DEUX, 'Deux cercles entiers'),
                E('{{eval:floor((2000*L+1570*l+50)/100)/10;d}}', M_PISTE_UN, 'Un seul demi-cercle')]),
    ],
    # 9f33998e v2 (côté a d'un carré d'aire a × a, a de 1 à 11) : AUCUNE erreur. Aire ÷ 4 tombe sur la bonne
    # réponse pour a = 4, aire ÷ 2 pour a = 2, l'aire recopiée pour a = 1 ; pas d'autre erreur d'élève réelle.
    '059e3fc9': [
        # v2 : largeur b, d'après l'aire a × b (aire ÷ 2 = b pour a = 2 : remplacée par l'aire recopiée)
        (1, 0, [E('{{eval:a*b-a}}' + CM, M_LARG_MOINS, 'Soustraction'),
                E('{{eval:a*b}}' + CM, M_LARG_AIRE, 'Aire recopiée'),
                E('{{eval:a*a*b}}' + CM, M_LARG_FOIS, 'Multiplication')]),
    ],
    '3a6017c8': [
        # v2 : maison, 6 + 2h + 2 × 5
        (1, 0, [E('{{eval:16+h}}', M_MAISON_MUR, 'Un mur oublié'),
                E('{{eval:21+2*h}}', M_MAISON_TOIT, 'Toit compté deux fois'),
                E('{{eval:10+2*h}}', M_MAISON_BAS, 'Bas oublié')]),
        # v4 : L sur quadrillage, 2w + 2h
        # (carreaux de la figure = périmètre pour w = 4, h = 5, c = 1, d = 2 : remplacés par les carreaux
        # du bord, 2w + 2h − 5, vérifié par énumération des carreaux : chaque coin saillant compte une fois)
        (3, 0, [E('{{eval:2*w+2*h-d}}', M_QUAD_OUBLI, 'Un côté oublié'),
                E('{{eval:3*w+2*h}}', M_QUAD_DOUBLE, 'Bas compté deux fois'),
                E('{{eval:2*w+2*h-5}}', M_QUAD_BORD, 'Carreaux du bord comptés')]),
    ],
    'da2e705f': [
        # v1 : une unité vers la suivante, 10 a
        (0, 0, [E('{{eval:100*a}}', M_CONV_TROP, 'Un rang de trop'),
                E('{{eval:a}}', M_CONV_RIEN, 'Pas converti'),
                E('{{eval:a/10;d}}', M_CONV_DIV, 'Division au lieu de multiplication')]),
        # v4 : a km b m = 1000 a + b
        (3, 0, [E('{{eval:a+b}}', M_KM_SOMME, 'Unités ignorées'),
                E('{{eval:100*a+b}}', M_KM_CENT, 'Un rang de moins'),
                E('{{eval:10000*a+b}}', M_KM_DIXMILLE, 'Un rang de trop')]),
        # v5 : a m b cm = 100 a + b
        (4, 0, [E('{{eval:a+b}}', M_M_SOMME, 'Unités ignorées'),
                E('{{eval:10*a+b}}', M_M_DIX, 'Un rang de moins'),
                E('{{eval:1000*a+b}}', M_M_MILLE, 'Un rang de trop')]),
    ],
    '31d64c00': [
        # v1 : carreaux entiers
        (0, 0, [E('{{eval:' + PERIM_31 + '}}', M_CARR_PERIM, 'Périmètre'),
                E('{{eval:' + LIGNE_31_V1 + '}}', M_CARR_LIGNE, 'Une ligne oubliée'),
                E('{{eval:' + DOUBLE_31_V1 + '}}', M_CARR_DOUBLE, 'Une ligne comptée deux fois')]),
        # v2 : entiers et demi-carreaux
        (1, 0, [E('{{eval:' + ENTIERS_DEMIS_31 + '}}', M_CARR_ENTIERS, 'Demis comptés entiers'),
                E('{{eval:' + SANS_DEMIS_31 + '}}', M_CARR_SANS, 'Demis oubliés'),
                E('{{eval:' + LIGNE_31_V2 + ';d}}', M_CARR_LIGNE, 'Une ligne oubliée')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Tirages : toutes les variables de chaque variation, conditions du modèle comprises
# ---------------------------------------------------------------------------------------------


def R(a, b):
    return range(a, b + 1)


def produit(**plages):
    noms = list(plages)
    for valeurs in itertools.product(*plages.values()):
        yield dict(zip(noms, valeurs))


N31_V1 = [12, 14, 10, 10, 12, 12, 15, 15, 7, 14]
N31_V2 = [12, 8, 8, 8, 8, 10, 20]


def tirages(id8, vi):
    if id8 in ('060086c8', '00e255ee'):
        return [dict(v, a=v['a1']) for v in produit(a1=R(1, 11))]
    if id8 in ('66f9abbf', '059e3fc9'):
        return [dict(v, c=v['a'], d=v['b']) for v in produit(a=R(1, 11), b=R(1, 11))
                if v['b'] != v['a'] and v['a'] > v['b']]
    if id8 == 'd6633d24':
        if vi == 0:
            return [v for v in produit(a=R(4, 15), b=R(4, 15), c=R(4, 15))
                    if v['c'] < v['a'] + v['b'] and v['a'] < v['b'] + v['c'] and v['b'] < v['a'] + v['c']]
        if vi == 1:
            return [v for v in produit(a=R(3, 15), b=R(3, 15), c=R(3, 15), f=R(3, 15))
                    if v['f'] < v['a'] + v['b'] + v['c']]
        return [v for v in produit(a=R(3, 12), n=R(5, 30)) if v['n'] != 2 * v['a']]
    if id8 == 'cfb4c692':
        return list(produit(c=R(0, 2), d=R(1, 20))) if vi == 0 else list(produit(c=R(0, 2), r=R(1, 10)))
    if id8 == '4343af4c':
        return list(produit(c=R(0, 2), d=R(1, 5), k=R(2, 4))) if vi == 0 else list(produit(c=R(0, 2), d=R(2, 9)))
    if id8 == '60f165a8':
        if vi == 0:
            return [v for v in produit(L=R(6, 10), H=R(4, 7), w=R(2, 4), h=R(1, 3)) if v['h'] < v['H'] - 1]
        return [dict(v, l=2 * v['m']) for v in produit(L=R(4, 9), m=R(1, 3))]
    if id8 == '9f33998e':
        return list(produit(a=R(1, 11)))
    if id8 == '3a6017c8':
        if vi == 1:
            return list(produit(h=R(2, 5)))
        return [v for v in produit(w=R(4, 8), h=R(3, 6), c=R(1, 5), d=R(1, 4))
                if v['c'] <= v['w'] - 2 and v['d'] <= v['h'] - 2]
    if id8 == 'da2e705f':
        if vi == 0:
            return [dict(v, y=v['x'] + 1) for v in produit(x=R(1, 6), a=R(2, 99))]
        if vi == 3:
            return list(produit(a=R(1, 30), b=R(1, 999)))
        return list(produit(a=R(1, 30), b=R(1, 99)))
    if id8 == '31d64c00':
        ns = N31_V1 if vi == 0 else N31_V2
        return [{'j': j, 'n': ns[j - 1]} for j in R(1, len(ns))]
    raise ValueError(id8)


# ---------------------------------------------------------------------------------------------
# Évaluation exacte des réponses du modèle et des erreurs (fractions, unités retirées)
# ---------------------------------------------------------------------------------------------


def _decimales_en_fractions(expr):
    return re.sub(r'(?<![\w.])(\d+\.\d+)', lambda m: f'F("{m.group(1)}")', expr)


def valeur(reponse, variables):
    """Valeur exacte d'une réponse écrite comme dans le modèle (`{{eval:…;d}}`, `{{x}}`, `\\unit{…}`)."""
    s = re.sub(r'\\unit\{[^}]*\}', '', reponse).strip()
    env = {k: F(v) for k, v in variables.items()}
    env.update(F=F, floor=lambda x: F(math.floor(x)), min=min, abs=abs)

    def calcul(m):
        expr = m.group(1)
        expr = re.sub(r';\s*d\s*$', '', expr)
        expr = re.sub(r';?\s*\[[^\]]*\]', '', expr)
        v = eval(_decimales_en_fractions(expr), {'__builtins__': {}}, env)  # noqa: S307 - expressions du script
        return f'F({F(v).numerator},{F(v).denominator})'

    s = re.sub(r'\{\{eval:(.*?)\}\}', calcul, s)
    s = re.sub(r'\{\{(\w+)\}\}', lambda m: f'F({env[m.group(1)].numerator},{env[m.group(1)].denominator})', s)
    return F(eval(_decimales_en_fractions(s), {'__builtins__': {}}, env))  # noqa: S307


def est_decimal(x):
    d = F(x).denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    return d == 1


def verifier(modeles):
    total = 0
    for id8, cases in ERREURS.items():
        for vi, ci, erreurs in cases:
            attendu = modeles[id8]['variations'][vi]['blanks'][ci]['expectedAnswer']
            for t in tirages(id8, vi):
                total += 1
                juste = valeur(attendu, t)
                vues = []
                for e in erreurs:
                    v = valeur(e['answer'], t)
                    assert v != juste, f'{id8} v{vi + 1} : « {e["label"]} » = bonne réponse sur {t}'
                    assert est_decimal(v), f'{id8} v{vi + 1} : « {e["label"]} » non décimale sur {t}'
                    vues.append(v)
    return total


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables) ; la valeur vient de l'erreur elle-même
# ---------------------------------------------------------------------------------------------

TIRAGE_SPEC = {
    '060086c8': {1: {'a1': 7}},
    '66f9abbf': {1: {'a': 8, 'b': 5}},
    '00e255ee': {1: {'a1': 7}, 3: {'a1': 7}},
    'd6633d24': {0: {'a': 7, 'b': 9, 'c': 6}, 1: {'a': 5, 'b': 8, 'c': 6, 'f': 7}, 2: {'a': 8, 'n': 11}},
    'cfb4c692': {0: {'c': 0, 'd': 5}, 1: {'c': 2, 'r': 3}},
    '4343af4c': {0: {'c': 0, 'd': 3, 'k': 2}, 2: {'c': 1, 'd': 7}},
    '60f165a8': {0: {'H': 6, 'L': 8, 'h': 2, 'w': 3}, 1: {'L': 6, 'l': 4, 'm': 2},
                 2: {'L': 5, 'l': 6, 'm': 3}},
    '059e3fc9': {1: {'a': 8, 'b': 5}},
    '3a6017c8': {1: {'h': 3}, 3: {'c': 2, 'd': 2, 'h': 5, 'w': 6}},
    'da2e705f': {0: {'a': 7, 'x': 3, 'y': 4}, 3: {'a': 3, 'b': 250}, 4: {'a': 4, 'b': 5}},
    '31d64c00': {0: {'j': 2, 'n': 14}, 1: {'j': 1, 'n': 12}},
}


def spec_json(vi, variables, reponse, message):
    unite = re.search(r'\\unit\{[^}]*\}', reponse)
    saisie = fr(valeur(reponse, variables)) + (unite.group(0) if unite else '')
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': [saisie],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


modeles = {}
for id8 in ERREURS:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        modeles[id8] = json.load(f)
nombre_tirages = verifier(modeles)

os.makedirs(SORTIE, exist_ok=True)
specs = 0
for id8, cases in ERREURS.items():
    m = copy.deepcopy(modeles[id8])
    nouvelles = []
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
        t = TIRAGE_SPEC[id8][vi]
        nouvelles += [spec_json(vi, t, e['answer'], e['message']) for e in erreurs]
    specs += len(nouvelles)
    m['testSpecs'] = m.get('testSpecs', []) + nouvelles
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèle(s),', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      specs, 'specs écrits dans', SORTIE, ';', nombre_tirages, 'tirages vérifiés')
