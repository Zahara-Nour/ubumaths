"""Erreurs prévues de 20 modèles publiés repris dans les séries du Produit scalaire (Tle spé, et 1re spé).

Même démarche que le lot du Logarithme (docs/archive/wip/series-tspe-logarithme-progress.md) : trois vraies
erreurs d'élèves par case d'écriture sans erreur, moins là où une erreur égalerait la bonne réponse sur un
tirage (vérifié sur tous les tirages, ou un large échantillon), et une spec `incorrect` par erreur. Rien
d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-produit-scalaire-publies/<id8>.json, écrit
scripts/questions/tspe-series-produit-scalaire-erreurs/<id8>.json. Les messages attendus sont recopiés tels que
le juge les réécrit.

Une entrée : E(id8, variation, variables de la spec, réponses justes sous ces variables,
{case: [(réponse du modèle, réponse sous ces variables, message, libellé), …]}).

Cases laissées sans erreur (raison) :
- 1277a5b6 v2 (AB·AC dans l'espace) : une coordonnée de AB ou de AC, ou le produit scalaire lui-même, peut être
  nulle ; « z oublié », « OB·OC », « BA·AC », « x oublié » égalent alors la bonne réponse.
- 62e446cb v1 (distance AB dans l'espace) : AB² égale AB quand AB = 1, « z oublié » quand z_A = z_B,
  « coordonnées ajoutées » et « somme des écarts » sur d'autres tirages.

Usage : python3 docs/wip/questions/series-tspe-produit-scalaire-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tspe-series-produit-scalaire-publies'
SORTIE = 'scripts/questions/tspe-series-produit-scalaire-erreurs'

ENTREES = []


def E(id8, vi, variables, justes, cases):
    ENTREES.append((id8, vi, variables, justes, cases))


# ---------------------------------------------------------------------------------------------
# Tle spé

# f42d3f90 — bilinéarité dans l'espace
E('f42d3f90', 0, {'a': 2, 'b': -1, 'p': 3, 'q': 4}, ['2'], {0: [
    ('{{eval:p+b*q}}', '-1', 'Le coefficient devant $\\vec{v}$ sort aussi du produit scalaire : '
     '$\\vec{u}\\cdot(a\\vec{v})=a\\,(\\vec{u}\\cdot\\vec{v})$.', 'Coefficient de v oublié'),
    ('{{eval:a*p}}', '6', 'On développe les deux termes : le produit scalaire avec $\\vec{w}$ compte aussi.',
     'Terme en w oublié'),
    ('{{eval:a*p-b*q}}', '10', 'Regarde le signe devant $\\vec{w}$ : il se retrouve devant $\\vec{u}\\cdot\\vec{w}$.',
     'Signe du second terme')]})
M_COEF = 'Les deux coefficients sortent du produit scalaire et se multiplient : ' \
    '$(a\\vec{u})\\cdot(b\\vec{v})=ab\\,(\\vec{u}\\cdot\\vec{v})$.'
E('f42d3f90', 1, {'a': 3, 'b': -2, 'p': 5}, ['-30'], {0: [
    ('{{eval:a*p}}', '15', M_COEF, 'Coefficient de v oublié'),
    ('{{eval:b*p}}', '-10', M_COEF, 'Coefficient de u oublié'),
    ('{{p}}', '5', 'Les coefficients ne disparaissent pas : ils sortent du produit scalaire.',
     'Coefficients oubliés')]})
E('f42d3f90', 2, {'a': -3, 'b': 2, 'p': 2, 'q': -5}, ['-16'], {0: [
    ('{{eval:p+b*q}}', '-8', 'Le coefficient devant $\\vec{u}$ sort aussi du produit scalaire : '
     '$(a\\vec{u})\\cdot\\vec{w}=a\\,(\\vec{u}\\cdot\\vec{w})$.', 'Coefficient de u oublié'),
    ('{{eval:a*p}}', '-6', 'On développe les deux termes : le produit scalaire de $\\vec{v}$ avec $\\vec{w}$ compte '
     'aussi.', 'Terme en v oublié'),
    ('{{eval:a*p-b*q}}', '4', 'Regarde le signe devant $\\vec{v}$ : il se retrouve devant $\\vec{v}\\cdot\\vec{w}$.',
     'Signe du second terme')]})

# 49b2182f — symétrie
E('49b2182f', 0, {'a': 5, 'b': 3}, ['16'], {0: [
    ('{{eval:a-b}}', '2', 'Le produit scalaire $\\vec{u}\\cdot\\vec{u}$ vaut $\\|\\vec{u}\\|^2$ : les normes '
     's\'élèvent au carré.', 'Normes non élevées au carré'),
    ('{{eval:a^2+b^2}}', '34', 'Développe avec soin : $\\vec{v}\\cdot(-\\vec{v})=-\\|\\vec{v}\\|^2$.',
     'Signe de −v·v'),
    ('{{eval:b^2-a^2}}', '-16', 'Attention à l\'ordre : c\'est $\\vec{v}$ qui est retranché.', 'Ordre inversé')]})
E('49b2182f', 1, {'k': -3, 'p': 4}, ['-12'], {0: [
    ('{{p}}', '4', 'Le coefficient sort du produit scalaire : $\\vec{v}\\cdot(k\\vec{u})=k\\,(\\vec{v}\\cdot\\vec{u})$.',
     'Coefficient oublié'),
    ('{{eval:-k*p}}', '12', 'Le produit scalaire est symétrique : $\\vec{v}\\cdot\\vec{u}=\\vec{u}\\cdot\\vec{v}$, '
     'sans changement de signe.', 'Signe changé')]})

# 1277a5b6 — produit scalaire en coordonnées (v2 : aucune erreur, cf. en-tête)
E('1277a5b6', 0, {'u1': 2, 'u2': -1, 'u3': 3, 'v1': 4, 'v2': 5, 'v3': -2}, ['-3'], {0: [
    ('{{eval:u1*v1+u2*v2}}', '3', 'Dans l\'espace, il y a trois coordonnées : $\\vec{u}\\cdot\\vec{v}=xx\'+yy\'+zz\'$.',
     'z oublié')]})

# 119b9148 — norme
E('119b9148', 0, {'u1': 2, 'u2': -1, 'u3': 2}, ['3'], {0: [
    ('{{eval:u1^2+u2^2+u3^2}}', '9', 'C\'est le carré de la norme : il reste à prendre la racine carrée.',
     'Racine oubliée'),
    ('{{eval:sqrt(u1^2+u2^2)}}', '\\sqrt{5}', 'Dans l\'espace, la norme tient compte des trois coordonnées : '
     '$\\sqrt{x^2+y^2+z^2}$.', 'z oublié'),
    ('{{eval:abs(u1)+abs(u2)+abs(u3)}}', '5', 'La racine d\'une somme n\'est pas la somme des racines : calcule '
     'd\'abord $x^2 + y^2 + z^2$.', 'Racine prise terme à terme')]})

# 2af3814b — ‖u ± v‖² et ‖u + v‖ (toute erreur sur le double produit égale la réponse quand u·v = 0)
E('2af3814b', 0, {'a': 3, 'b': 4, 'p': -2}, ['21'], {0: [
    ('{{eval:(a+b)^2}}', '49', 'La norme d\'une somme n\'est pas la somme des normes : développe '
     '$(\\vec{u}+\\vec{v})\\cdot(\\vec{u}+\\vec{v})$.', 'Normes additionnées')]})
E('2af3814b', 1, {'a': 3, 'b': 4, 'p': -2}, ['29'], {0: [
    ('{{eval:(a-b)^2}}', '1', 'La norme d\'une différence n\'est pas la différence des normes : développe '
     '$(\\vec{u}-\\vec{v})\\cdot(\\vec{u}-\\vec{v})$.', 'Normes soustraites')]})
E('2af3814b', 2, {'a': 3, 'b': 4, 'p': -2}, ['\\sqrt{21}'], {0: [
    ('{{eval:a^2+2*p+b^2}}', '21', 'C\'est $\\|\\vec{u}+\\vec{v}\\|^2$ : il reste à prendre la racine carrée.',
     'Racine oubliée'),
    ('{{eval:a+b}}', '7', 'La norme d\'une somme n\'est pas la somme des normes : passe par '
     '$\\|\\vec{u}+\\vec{v}\\|^2$.', 'Normes additionnées')]})

# 7c8bd127 — polarisation (½ oublié, signe, normes non élevées au carré : égaux quand u·v = 0 ou sur un tirage)
E('7c8bd127', 0, {'a': 3, 'b': 4, 'c': 6}, ['\\frac{11}{2}'], {0: [
    ('{{eval:(c^2+a^2+b^2)/2}}', '\\frac{61}{2}', 'En isolant $\\vec{u}\\cdot\\vec{v}$, les termes '
     '$\\|\\vec{u}\\|^2$ et $\\|\\vec{v}\\|^2$ changent de signe.', 'Signes des carrés')]})

# 294206b9 — orthogonalité, paramètre
M_SIGNE_M = 'Regarde le signe : en passant de l\'autre côté du signe égal, le terme change de signe.'
E('294206b9', 0, {'u1': 2, 'u2': -1, 'u3': 3, 'v2': 4, 'v3': 1}, ['\\frac{1}{2}'], {0: [
    ('{{eval:(u2*v2+u3*v3)/u1}}', '-\\frac{1}{2}', M_SIGNE_M, 'Signe')]})
E('294206b9', 1, {'ax': 0, 'ay': 1, 'az': 0, 'cx': 1, 'cy': 0, 'cz': 2, 'dy': 3, 'dz': 1, 'w1': 2, 'w2': 1,
                  'w3': -1}, ['-1'], {0: [
    ('{{eval:cx+(w2*(dy-cy)+w3*(dz-cz))/w1}}', '3', M_SIGNE_M, 'Signe')]})

# 4f056eb3 — distance d'un point à une droite
E('4f056eb3', 0, {'r': 1, 's': 1, 'ax': 1, 'ay': 0, 'az': -1, 'u1': 1, 'u2': 2, 'u3': -1, 'sel': 0},
  ['\\sqrt{5}'], {0: [
      ('{{eval:sqrt((mx-ax)^2+(my-ay)^2+(mz-az)^2)}}', '\\sqrt{11}', 'C\'est la distance $AM$ : la distance à la '
       'droite se mesure jusqu\'au projeté orthogonal $H$.', 'Distance AM')]})

# 274804ba — projeté orthogonal, point le plus proche (réponse 0 sans variable : seule erreur réelle, le produit
# des longueurs, comme pour deux vecteurs colinéaires)
E('274804ba', 0, {}, ['0'], {0: [
    ('MH\\times HN', 'MH\\times HN', 'Les vecteurs $\\overrightarrow{MH}$ et $\\overrightarrow{HN}$ ne sont pas '
     'colinéaires : regarde la position de $\\overrightarrow{MH}$ par rapport au plan.', 'Produit des longueurs')]})

# ca36b9c4 — angle
E('ca36b9c4', 0, {'a': 2, 'b': -1, 'ax': 0, 'ay': 1, 'az': -1}, ['120'], {0: [
    ('{{eval:sign(a*b)/2}}', '-\\frac{1}{2}', 'C\'est le cosinus de l\'angle : il reste à trouver l\'angle.',
     'Cosinus donné'),
    ('{{eval:90+30*sign(a*b)}}', '60', 'Regarde le signe du cosinus : il dit si l\'angle est aigu ou obtus.',
     'Angle supplémentaire'),
    ('{{if:a*b>0|\\frac{\\pi}{3}|\\frac{2\\pi}{3}}}', '\\frac{2\\pi}{3}', 'La mesure est demandée en degrés.',
     'Radians')]})
E('ca36b9c4', 1, {'a': 3, 'b': 2, 'ax': 1, 'ay': 0, 'az': 2}, ['45'], {0: [
    ('{{eval:sign(a*b)*sqrt(2)/2}}', '\\frac{\\sqrt{2}}{2}', 'C\'est le cosinus de l\'angle : il reste à trouver '
     'l\'angle.', 'Cosinus donné'),
    ('{{eval:90+45*sign(a*b)}}', '135', 'Regarde le signe du cosinus : il dit si l\'angle est aigu ou obtus.',
     'Angle supplémentaire'),
    ('{{if:a*b>0|\\frac{\\pi}{4}|\\frac{3\\pi}{4}}}', '\\frac{\\pi}{4}', 'La mesure est demandée en degrés.',
     'Radians')]})

# 2edf8213 — longueurs
E('2edf8213', 0, {'a': 2, 'b': 3, 'c': 6}, ['7'], {0: [
    ('{{eval:a^2+b^2+c^2}}', '49', 'C\'est $AG^2$ : il reste à prendre la racine carrée.', 'Racine oubliée'),
    ('{{eval:a+b+c}}', '11', 'Une somme de vecteurs n\'a pas pour longueur la somme des longueurs : passe par '
     '$AG^2$.', 'Somme des arêtes'),
    ('{{eval:sqrt(a^2+b^2)}}', '\\sqrt{13}', 'C\'est la diagonale de la face $ABCD$ : l\'arête $\\left[ AE \\right]$ compte aussi.',
     'AE oublié')]})
E('2edf8213', 1, {'a': 3, 'b': 4, 'p': 2}, ['\\sqrt{21}'], {0: [
    ('{{eval:a^2-2*p+b^2}}', '21', 'C\'est $AB^2$ : il reste à prendre la racine carrée.', 'Racine oubliée'),
    ('{{eval:abs(a-b)}}', '1', '$\\overrightarrow{AB}=\\overrightarrow{OB}-\\overrightarrow{OA}$, mais les longueurs '
     'ne se soustraient pas : passe par $AB^2$.', 'Longueurs soustraites'),
    ('{{eval:a+b}}', '7', 'Les longueurs ne s\'ajoutent pas : passe par '
     '$AB^2=\\overrightarrow{AB}\\cdot\\overrightarrow{AB}$.', 'Longueurs additionnées')]})

# aaa16821 — aire et volume
E('aaa16821', 0, {'r': 1, 'ax': 1, 'ay': 0, 'az': -1, 'u1': 1, 'u2': 2, 'u3': -1, 'sel': 0},
  ['\\frac{\\sqrt{30}}{2}'], {0: [
      ('{{eval:sqrt((u1^2+u2^2+u3^2)*(w1^2+w2^2+w3^2))}}', '\\sqrt{30}', 'L\'aire d\'un triangle rectangle est la '
       'moitié du produit des côtés de l\'angle droit.', 'Division par 2 oubliée'),
      ('{{eval:sqrt((u1^2+u2^2+u3^2+w1^2+w2^2+w3^2)*(u1^2+u2^2+u3^2))/2}}', '\\frac{\\sqrt{66}}{2}',
       '$\\left[ BC \\right]$ est l\'hypoténuse : les côtés de l\'angle droit sont $\\left[ AB \\right]$ et '
       '$\\left[ AC \\right]$.', 'Hypoténuse prise')]})
E('aaa16821', 1, {'a': 2, 'b': 3, 'c': 4, 'dx': 1, 'dy': -1, 'dz': 0}, ['4'], {0: [
    ('{{eval:a*b*c/2}}', '12', 'Le volume d\'un tétraèdre est le tiers du produit de l\'aire de la base par la '
     'hauteur.', '1/3 oublié'),
    ('{{eval:a*b*c}}', '24', 'Ce serait le volume du pavé : la base du tétraèdre est un triangle, et il y a un '
     'facteur $\\dfrac{1}{3}$.', 'Produit seul'),
    ('{{eval:a*b*c/3}}', '8', 'La base est un triangle rectangle : son aire est la moitié du produit des côtés de '
     'l\'angle droit.', 'Aire de la base non divisée par 2')]})

# b6392aeb — fonction scalaire de Leibniz
E('b6392aeb', 1, {'u': 3}, ['18'], {0: [
    ('{{eval:4*u^2}}', '36', 'C\'est $AB^2$ : ici s\'ajoutent $IA^2$ et $IB^2$, avec $IA=IB=\\dfrac{AB}{2}$.',
     'AB²'),
    ('{{eval:u^2}}', '9', 'Il y a deux termes : $IA^2$ et $IB^2$.', 'IA² seul')]})
E('b6392aeb', 2, {'r': 5, 'u': 2}, ['5'], {0: [
    ('{{eval:sqrt(r^2+u^2)}}', '\\sqrt{29}', 'Retranche d\'abord $\\dfrac{AB^2}{2}$ des deux côtés : il reste '
     '$2 MI^2$.', 'AB²/2 oublié'),
    ('{{eval:r*sqrt(2)}}', '5\\sqrt{2}', 'La condition donne $2 MI^2$ : divise par $2$ avant de prendre la racine.',
     'Division par 2 oubliée')]})

# 31d52b00 — sphère circonscrite
CENTRE = [('x', 'A', 'p', 'l\'abscisse'), ('y', 'B', 'q', 'l\'ordonnée'), ('z', 'C', 's', 'la cote')]
E('31d52b00', 0, {'p': 1, 'q': 2, 's': 3}, ['1', '2', '3'], {
    ci: [('{{eval:2*' + v + '}}', str(2 * val), 'C\'est ' + nom + ' de $' + pt + '$ : écris $\\Omega O^2 = \\Omega '
          + pt + '^2$.', 'Sommet ' + pt),
         ('{{eval:' + v + '/2}}', ['\\frac{1}{2}', '1', '\\frac{3}{2}'][ci], 'C\'est ' + nom + ' de '
          'l\'isobarycentre des quatre sommets, qui n\'est pas équidistant des sommets : écris $\\Omega O^2 = \\Omega '
          + pt + '^2$.', 'Isobarycentre'),
         ('{{eval:2*' + v + '/3}}', ['\\frac{2}{3}', '\\frac{4}{3}', '2'][ci], 'C\'est ' + nom + ' du centre de '
          'gravité du triangle $ABC$ : le centre cherché est équidistant des quatre sommets.', 'Centre de ABC')]
    for ci, (_, pt, v, nom), val in zip(range(3), CENTRE, [1, 2, 3])})
E('31d52b00', 1, {'p': 1, 'q': 2, 's': 3}, ['14'], {0: [
    ('{{eval:4*(p^2+q^2+s^2)}}', '56', 'C\'est le carré du diamètre : le rayon en est la moitié.', 'Diamètre'),
    ('{{eval:sqrt(p^2+q^2+s^2)}}', '\\sqrt{14}', 'C\'est $R$ : on demande $R^2$.', 'R au lieu de R²'),
    ('{{eval:(p+q+s)^2}}', '36', 'On ajoute les carrés des coordonnées de $\\Omega$, pas le carré de leur somme.',
     'Carré de la somme')]})
E('31d52b00', 3, {'p': 1, 'q': 1, 'd1': 1, 'd2': 0, 'd3': 3}, ['\\frac{4}{3}'], {0: [
    ('{{eval:(d1^2+d2^2-2*p*d1-2*q*d2)/(2*d3)}}', '-\\frac{1}{6}', 'Développe $\\Omega D^2$ avec soin : le carré '
     'de la cote de $D$ reste après la simplification de $z^2$.', 'Carré de la cote oublié'),
    ('{{eval:(d1^2+d2^2+d3^2-2*p*d1-2*q*d2+p^2+q^2)/(2*d3)}}', '\\frac{5}{3}', '$\\Omega O^2$ tient compte des '
     'trois coordonnées de $\\Omega$, pas seulement de $z$.', 'ΩO² = z²')]})

# ---------------------------------------------------------------------------------------------
# 1re spé

# ba8ae428 — normes et angle (« signe oublié » égale la réponse quand l'angle est droit)
M_COS = 'Le produit scalaire n\'est pas le produit des normes : il faut multiplier par le cosinus de l\'angle.'
M_DEMI = 'N\'oublie pas le dénominateur $2$ du cosinus.'
E('ba8ae428', 0, {'a': 3, 'b': 5, 'k': 1}, ['-\\frac{15}{2}'], {0: [
    ('{{eval:a*b}}', '15', M_COS, 'Cosinus oublié'),
    ('{{eval:a*b*sqrt(3)/2}}', '\\frac{15\\sqrt{3}}{2}', 'Attention aux valeurs remarquables : '
     '$\\dfrac{\\sqrt{3}}{2}$ est le cosinus de $30^\\circ$.', 'Mauvaise valeur du cosinus')]})
E('ba8ae428', 1, {'a': 3, 'b': 5, 'k': 5, 'm': 3}, ['\\frac{15\\sqrt{3}}{2}'], {0: [
    ('{{eval:a*b}}', '15', M_COS, 'Cosinus oublié'),
    ('{{eval:a*b/2}}', '\\frac{15}{2}', 'Attention aux valeurs remarquables : $\\dfrac{1}{2}$ est le cosinus de '
     '$60^\\circ$.', 'Mauvaise valeur du cosinus'),
    ('{{eval:a*b*sqrt(m)}}', '15\\sqrt{3}', M_DEMI, '½ oublié')]})
E('ba8ae428', 2, {'a': 3, 'b': 5, 'k': 1, 'm': 2}, ['-\\frac{15\\sqrt{2}}{2}'], {0: [
    ('{{eval:a*b}}', '15', M_COS, 'Cosinus oublié'),
    ('{{eval:a*b*sqrt(m)}}', '15\\sqrt{2}', M_DEMI, '½ oublié')]})
E('ba8ae428', 3, {'a': 2, 'b': 3, 'k': 5, 'm': 2}, ['6'], {0: [
    ('{{eval:a*b*sqrt(m)}}', '6\\sqrt{2}', M_COS, 'Cosinus oublié'),
    ('{{eval:a*b*sqrt(m)/2}}', '3\\sqrt{2}', 'Un produit de deux racines carrées égales se simplifie : '
     '$\\sqrt{n}\\times\\sqrt{n}=n$.', '√m × √m'),
    ('{{eval:a*b*m}}', '12', M_DEMI, '½ oublié')]})

# fe407c88 — coordonnées
M_XX = 'Dans une base orthonormée, $\\vec{u}\\cdot\\vec{v}=xx\'+yy\'$ : les deux produits s\'ajoutent.'
M_ENVERS = 'Les coordonnées d\'un vecteur s\'obtiennent par extrémité moins origine.'
E('fe407c88', 0, {'x1': 3, 'x2': 4, 'y1': -2, 'y2': 5}, ['2'], {0: [
    ('{{eval:x1*x2-y1*y2}}', '22', M_XX, 'xx\' − yy\'')]})
E('fe407c88', 1, {'xA': 1, 'xB': 4, 'xC': -1, 'yA': 2, 'yB': -1, 'yC': 5}, ['-15'], {0: [
    ('{{eval:ux*vx-uy*vy}}', '3', M_XX, 'xx\' − yy\''),
    ('{{eval:-(ux*vx+uy*vy)}}', '15', M_ENVERS, 'Vecteur à l\'envers')]})
E('fe407c88', 2, {'xA': 1, 'xB': 4, 'xC': -1, 'xD': 1, 'yA': 2, 'yB': -1, 'yC': 5, 'yD': 1}, ['18'], {0: [
    ('{{eval:ux*vx-uy*vy}}', '-6', M_XX, 'xx\' − yy\''),
    ('{{eval:-(ux*vx+uy*vy)}}', '-18', M_ENVERS, 'Vecteur à l\'envers')]})
E('fe407c88', 3, {'x1': 2, 'x2': -1, 'y1': 3, 'y2': 1}, ['\\frac{1}{2}'], {0: [
    ('{{eval:(x1*x2-y1*y2)/2}}', '-\\frac{5}{2}', M_XX, 'xx\' − yy\'')]})

# d520539a — bilinéarité
M_CROISES = 'En développant, il y a quatre produits : les deux termes croisés comptent aussi.'
M_UN_CROISE = 'Il y a deux termes croisés, $\\vec{u}\\cdot\\vec{v}$ et $\\vec{v}\\cdot\\vec{u}$, qui sont égaux.'
E('d520539a', 0, {'a': 3, 'b': 2, 'p': 4, 'bt': 2, 'dl': -2, 'gm': 3}, ['27'], {0: [
    ('{{eval:gm*a^2+bt*dl*b^2}}', '11', M_CROISES, 'Termes croisés oubliés'),
    ('{{eval:gm*a^2+bt*gm*p+bt*dl*b^2}}', '35', M_UN_CROISE, 'Terme u·v oublié'),
    ('{{eval:gm*a^2+dl*p+bt*dl*b^2}}', '3', M_UN_CROISE, 'Terme v·u oublié')]})
E('d520539a', 1, {'a': 3, 'b': 2, 'p': -1, 'al': 2, 'dl': 3}, ['1'], {0: [
    ('{{eval:al*a^2-dl*b^2}}', '6', M_CROISES, 'Termes croisés oubliés'),
    ('{{eval:al*a^2+al*dl*p-dl*b^2}}', '0', 'Il y a deux termes croisés : n\'oublie pas $-\\vec{v}\\cdot\\vec{u}$.',
     'Terme −v·u oublié'),
    ('{{eval:al*a^2+(al*dl-1)*p+dl*b^2}}', '25', 'Le produit de $-\\vec{v}$ par un multiple de $\\vec{v}$ donne un '
     'terme négatif en $\\|\\vec{v}\\|^2$.', 'Signe du terme en ‖v‖²')]})
E('d520539a', 2, {'a': 4, 'b': 3, 'p': 5}, ['-11'], {0: [
    ('{{eval:p+a^2}}', '21', '$\\overrightarrow{BA}=-\\overrightarrow{AB}$ : attention au signe.', 'Signe de BA'),
    ('{{p}}', '5', 'C\'est $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}$ : la relation de Chasles fait apparaître '
     'un second terme.', 'AB·AC recopié'),
    ('{{eval:p-a}}', '1', '$\\overrightarrow{AB}\\cdot\\overrightarrow{AB}=AB^2$ : la longueur s\'élève au carré.',
     'AB non élevé au carré')]})

# 74363137 — norme d'une somme ou d'une différence
M_FACT2 = 'Le double produit vaut $2\\,\\vec{u}\\cdot\\vec{v}$ : il y a un facteur $2$.'
M_DOUBLE = 'N\'oublie pas le double produit, comme dans une identité remarquable.'
M_SIGNE_D = 'Regarde le signe du double produit pour une différence.'
E('74363137', 0, {'a': 4, 'b': 3, 'p': 5}, ['35'], {0: [
    ('{{eval:a^2+p+b^2}}', '30', M_FACT2, 'Facteur 2 oublié'),
    ('{{eval:a+2*p+b}}', '17', '$\\vec{u}\\cdot\\vec{u}=\\|\\vec{u}\\|^2$ : les normes s\'élèvent au carré.',
     'Normes non élevées au carré'),
    ('{{eval:a^2+b^2}}', '25', M_DOUBLE, 'Double produit oublié')]})
E('74363137', 1, {'a': 4, 'b': 3, 'p': 5}, ['15'], {0: [
    ('{{eval:a^2+2*p+b^2}}', '35', M_SIGNE_D, 'Signe du double produit'),
    ('{{eval:a^2-p+b^2}}', '20', M_FACT2, 'Facteur 2 oublié'),
    ('{{eval:a^2+b^2}}', '25', M_DOUBLE, 'Double produit oublié')]})
E('74363137', 2, {'a': 4, 'b': 2, 'p': -2}, ['2\\sqrt{6}'], {0: [
    ('{{eval:a^2-2*p+b^2}}', '24', 'C\'est $\\|\\vec{u}-\\vec{v}\\|^2$ : il reste à prendre la racine carrée.',
     'Racine oubliée'),
    ('{{eval:sqrt(a^2+2*p+b^2)}}', '4', M_SIGNE_D, 'Signe du double produit'),
    ('{{eval:abs(a-b)}}', '2', 'La norme d\'une différence n\'est pas la différence des normes : passe par '
     '$\\|\\vec{u}-\\vec{v}\\|^2$.', 'Normes soustraites')]})

# f7c15433 — Al-Kashi
M_ISOLE = 'Isole le cosinus avec soin : c\'est $BC^2$, le carré du côté opposé à l\'angle, qui est retranché.'
M_DEUX = 'Le dénominateur est $2\\times AB\\times AC$ : n\'oublie pas le $2$.'
M_COTE = 'Le côté opposé à l\'angle $\\widehat{BAC}$ est $\\left[ BC \\right]$ : c\'est son carré qui est retranché.'
M_DEG = 'La mesure est demandée en degrés.'
E('f7c15433', 0, {'k': 1, 'm': 3, 'n': 1}, ['\\frac{1}{2}', '60'], {
    0: [('-\\frac{1}{2}', '-\\frac{1}{2}', M_ISOLE, 'Signe'),
        ('1', '1', M_DEUX, '2 oublié'),
        ('{{eval:(a^2+c^2-b^2)/(2*a*c)}}', '\\frac{1}{7}', M_COTE, 'Mauvais côté opposé')],
    1: [('120', '120', 'Le cosinus est positif : l\'angle est aigu.', 'Angle supplémentaire'),
        ('30', '30', 'C\'est le sinus de $30^\\circ$ qui vaut $\\dfrac{1}{2}$, pas son cosinus.', 'Confusion cos/sin'),
        ('\\frac{\\pi}{3}', '\\frac{\\pi}{3}', M_DEG, 'Radians')]})
E('f7c15433', 1, {'k': 1, 'm': 2, 'n': 1}, ['-\\frac{1}{2}', '120'], {
    0: [('\\frac{1}{2}', '\\frac{1}{2}', M_ISOLE, 'Signe'),
        ('-1', '-1', M_DEUX, '2 oublié'),
        ('{{eval:(a^2+c^2-b^2)/(2*a*c)}}', '\\frac{13}{14}', M_COTE, 'Mauvais côté opposé')],
    1: [('60', '60', 'Le cosinus est négatif : l\'angle est obtus.', 'Angle supplémentaire'),
        ('\\frac{2\\pi}{3}', '\\frac{2\\pi}{3}', M_DEG, 'Radians')]})
M_SUPPL = 'Le signe du cosinus dit si l\'angle est aigu ou obtus : utilise directement $\\cos^{-1}$.'
E('f7c15433', 2, {'a': 6, 'b': 5, 'c': 4}, ['\\frac{1}{8}', '83'], {
    0: [('{{eval:-q}}', '-\\frac{1}{8}', M_ISOLE, 'Signe'),
        ('{{eval:2*q}}', '\\frac{1}{4}', M_DEUX, '2 oublié')],
    1: [('{{eval:180-R}}', '97', M_SUPPL, 'Angle supplémentaire')]})
E('f7c15433', 3, {'a': 6, 'b': 5, 'c': 4}, ['\\frac{9}{16}', '56'], {
    0: [('{{eval:-q}}', '-\\frac{9}{16}', 'Isole le cosinus avec soin : c\'est $AC^2$, le carré du côté opposé à '
         'l\'angle, qui est retranché.', 'Signe'),
        ('{{eval:2*q}}', '\\frac{9}{8}', 'Le dénominateur est $2\\times BA\\times BC$ : n\'oublie pas le $2$.',
         '2 oublié')],
    1: [('{{eval:180-R}}', '124', M_SUPPL, 'Angle supplémentaire')]})

# ---------------------------------------------------------------------------------------------

def main():
    os.makedirs(SORTIE, exist_ok=True)
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        source = copy.deepcopy(m)
        for _, vi, variables, justes, cases in entrees:
            blanks = m['variations'][vi]['blanks']
            for ci, erreurs in cases.items():
                if source['variations'][vi]['blanks'][ci].get('expectedErrors'):
                    raise SystemExit(f'{id8} v{vi} case {ci} : erreurs déjà prévues')
                deja = blanks[ci].setdefault('expectedErrors', [])
                for tmpl, conc, msg, label, *rendu in erreurs:
                    if tmpl is not None:
                        deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} »' + (f' ({variables})' if variables else ''), 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': rendu[0] if rendu else msg}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(v) for k, v in variables.items()}, 'answers': list(justes),
                'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


if __name__ == '__main__':
    main()
