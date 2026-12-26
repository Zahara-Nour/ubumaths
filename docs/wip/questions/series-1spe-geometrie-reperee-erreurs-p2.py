"""Ajoute les erreurs prévues à 8 modèles publiés repris dans les séries du chapitre géométrie repérée (1re spé).

Chantier series-1spe-geometrie-reperee (lot 2 sur 3 : -p1, -p2, -p3 écrivent dans le même dossier de sortie,
chacun ses modèles). Pistes validées par David. Source : l'instantané de prod
`scripts/questions/1spe-series-geometrie-reperee-publies/` ; sortie :
`scripts/questions/1spe-series-geometrie-reperee-erreurs/`.

Seuls changent : `expectedErrors` des cases d'écriture qui n'en ont pas et les `testSpecs` (une spec `incorrect`
par erreur, avec son message, ajoutée à la fin). Rien d'autre. Les cases choix (9f4c4a19 v1 et v4, bbafb6dd
case 10, 64f54fc1 v3) n'en portent pas.

Écarts assumés (une erreur qui tombe sur la bonne réponse d'un tirage est ignorée par le moteur : l'élève a
juste) :
- 3a6583b5 v1 et v3 : « r au lieu de r² » se confond avec la bonne réponse quand r = 1, « 2r » quand r = 2 ;
  gardées (pistes de David), inactives sur ces tirages seulement.
- 60a428b9 : « rayon r² » inactive quand r = 1 (v1, v3) ; « terme constant oublié » inactive quand ce terme
  est nul (rares tirages : a² + b² = r²).
- 64f54fc1 v2 : « 2b » écartée (égale à b² quand b = 2) ; remplacée par « b sans carré ».
- 8cbfcf4b v1 : « a·k + b·k + c » inactive quand k = 1.
- bbafb6dd : les pistes « H = I » et « pied vertical » ne collent pas aux quatre premières cases, qui sont les
  coordonnées des vecteurs OI et OC (pas de I et H) : erreurs adaptées (coordonnées échangées, vecteur dans
  l'autre sens, vecteurs échangés). Case 3 (abscisse de OC = 0) : deux erreurs seulement, le sens contraire
  donne encore 0 et les autres pistes retombent sur la même valeur.
- Nombres de points (a98fd3cf v3, 8cbfcf4b v3) : quatre erreurs couvrent toutes les mauvaises valeurs de
  chaque tirage : cas inversés (2 − bonne réponse, inactive quand il y a un seul point), « un seul point »
  (inactive quand c'est juste), et, au point de contact seulement, « deux points » et « aucun point »
  (égales à la bonne réponse sur les autres tirages, donc inactives).

Messages sans formule LaTeX, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-1spe-geometrie-reperee-erreurs-p2.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/1spe-series-geometrie-reperee-publies'
SORTIE = 'scripts/questions/1spe-series-geometrie-reperee-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Équation d'un cercle
M_SIGNES = ('Tu as inversé les signes du centre : dans l\'équation, on soustrait à x et à y les coordonnées'
            ' du centre.')
M_RAYON = 'Tu as écrit le rayon au second membre : l\'équation porte sur le carré du rayon.'
M_DIAMETRE = 'Tu as écrit le diamètre au second membre : l\'équation porte sur le carré du rayon.'
M_CENTRE_A = 'Tu as pris A pour centre : le centre du cercle est Ω, et A est un point du cercle.'
M_AB2 = ('Tu as pris le carré du diamètre : le rayon est la moitié du diamètre, donc son carré en est'
         ' le quart.')
M_AB2_DEMI = ('Tu as divisé le carré du diamètre par 2 : le rayon est la moitié du diamètre, donc son carré'
              ' en est le quart.')
M_CENTRE_A_DIAM = 'Tu as pris A pour centre : le centre du cercle est le milieu du diamètre.'
M_CARRES_OUBLIES = 'En développant, tu as oublié les carrés des coordonnées du centre.'
M_R2_SIGNE = 'Tu as mal reporté le carré du rayon : en passant de l\'autre côté, il change de signe.'

# Centre et rayon d'une équation développée
M_COORD_SIGNE = ('Tu t\'es trompé de signe : le coefficient vaut moins deux fois la coordonnée du centre.')
M_COEF_RECOPIE = 'Tu as recopié le coefficient : il vaut moins deux fois la coordonnée du centre.'
M_COEF_NON_DIVISE = 'Tu as oublié de diviser par 2 : le coefficient vaut moins deux fois la coordonnée du centre.'
M_K_CENTRE = ('Tu n\'as pas divisé l\'équation par le coefficient de x² : il doit valoir 1 avant de lire'
              ' le centre.')
M_RAYON_CARRE = 'Tu as donné le carré du rayon : il reste à prendre la racine carrée.'
M_CONSTANTE_OUBLIEE = 'Tu as oublié le terme constant de l\'équation : il compte dans le carré du rayon.'
M_COEFS_AU_CARRE = ('Tu as élevé au carré les coefficients de x et de y : il faut les carrés des coordonnées'
                    ' du centre.')
M_K_RAYON = ('Tu n\'as pas divisé l\'équation par le coefficient de x² : il doit valoir 1 avant de calculer'
             ' le rayon.')

# Configuration dans un carré
M_YJ_DEPUIS_C = 'Tu as mesuré depuis C : la longueur BJ se compte à partir de B, sur l\'axe des ordonnées.'
M_YJ_MILIEU = 'J n\'est pas le milieu de [BC] : relis sa position sur [BC], en partant de B.'
M_YJ_C = 'Tu as donné l\'ordonnée de C : J est entre B et C, relis sa position en partant de B.'
M_IJ = 'Tu as calculé la longueur IJ : la question demande son carré, sans racine.'
M_DIFF_NON_CARRE = ('Tu n\'as pas élevé les différences au carré : on additionne les carrés des écarts'
                    ' d\'abscisses et d\'ordonnées.')
M_CARRES_SOUSTRAITS = 'Tu as soustrait les carrés des écarts : on les additionne.'
M_AI2 = 'Tu as calculé la distance AI au carré : prends les coordonnées de I et de J.'

# Synthèse : coordonnées des vecteurs OI et OC
M_COORD_ECHANGEES = ('Tu as échangé les deux coordonnées : l\'abscisse s\'écrit en haut, l\'ordonnée'
                     ' en bas.')
M_VECTEUR_SENS = ('Tu as pris le vecteur dans l\'autre sens : on soustrait les coordonnées de l\'origine'
                  ' à celles de l\'extrémité.')
M_VECTEUR_OC = 'Tu as donné une coordonnée de l\'autre vecteur : ici, c\'est le vecteur qui va de O à I.'
M_VECTEUR_OI = 'Tu as donné une coordonnée de l\'autre vecteur : ici, c\'est le vecteur qui va de O à C.'

# Points équidistants
M_EQ_B = ('Tu as donné l\'ordonnée de F : le point cherché est à égale distance de l\'axe et de F,'
          ' donc entre les deux.')
M_EQ_2B = 'Tu as doublé l\'ordonnée de F : le point cherché est entre l\'axe et F, à égale distance des deux.'
M_EQ_SIGNE = ('Ton point est sous l\'axe des abscisses : il doit être à égale distance de l\'axe et de F,'
              ' donc entre les deux.')
M_DEV_SIGNE = 'Tu t\'es trompé de signe : le carré de l\'ordonnée de F est positif.'
M_DEV_DOUBLE = 'Tu as doublé le carré : seul le double produit porte un facteur 2.'
M_DEV_SANS_CARRE = ('Tu as oublié d\'élever au carré : le développement fait apparaître le carré de'
                    ' l\'ordonnée de F.')

# Intersection d'un cercle et d'une droite
M_PLUS_PETITE_X = 'Tu as donné la plus petite abscisse : la question demande la plus grande.'
M_PLUS_GRANDE_Y = 'Tu as donné la plus grande ordonnée : la question demande la plus petite.'
M_SANS_RACINE = 'Tu as oublié la racine carrée : l\'écart au centre est la racine du nombre trouvé.'
M_ECART_DROITE = ('Tu as reporté l\'écart entre la droite et le centre : remplace dans l\'équation du cercle'
                  ' et résous.')
M_CERCLE_INVERSE = ('Tu as inversé les cas : la droite coupe le cercle en deux points quand sa distance'
                    ' au centre est plus petite que le rayon.')
M_CERCLE_UN = ('Un seul point, c\'est le cas d\'une droite tangente : compare la distance du centre'
               ' à la droite avec le rayon.')
M_CERCLE_DEUX = 'Tu as compté deux points : compare précisément la distance du centre à la droite avec le rayon.'
M_CERCLE_AUCUN = 'Tu n\'as trouvé aucun point : compare précisément la distance du centre à la droite avec le rayon.'

# Intersection d'une parabole et d'une droite
M_K_PAS_AU_CARRE = 'Tu n\'as pas élevé au carré : remplace x par sa valeur dans x², puis multiplie par a.'
M_CARRE_SIGNE = 'Un carré est toujours positif : vérifie le calcul de x² avant de multiplier par a.'
M_C_OUBLIE = 'Tu as oublié le terme constant de l\'équation de la parabole.'
M_PLUS_PETITE_RACINE = 'Tu as donné la plus petite abscisse : la question demande la plus grande.'
M_RACINES_SIGNE = 'Tu t\'es trompé de signe en résolvant : vérifie tes solutions dans l\'équation.'
M_SOMMET = ('Tu as donné l\'abscisse du sommet : les deux points sont de part et d\'autre, résous'
            ' l\'équation.')
M_PARABOLE_INVERSE = ('Tu t\'es trompé de sens : regarde si la parabole est tournée vers le haut ou vers le bas,'
                      ' et où est la droite par rapport au sommet.')
M_PARABOLE_UN = ('Un seul point, c\'est quand la droite passe par le sommet : compare l\'ordonnée de la droite'
                 ' à celle du sommet.')
M_PARABOLE_DEUX = 'Tu as compté deux points : compare l\'ordonnée de la droite à celle du sommet.'
M_PARABOLE_AUCUN = 'Tu n\'as trouvé aucun point : compare l\'ordonnée de la droite à celle du sommet.'


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

SIGNES_CERCLE = '(x{{eval:a;+}})^2+(y{{eval:b;+}})^2={{eval:R2}}'
CENTRE_RAYON = '(x{{eval:-(a);+}})^2+(y{{eval:-(b);+}})^2='

# Nombre de points d'une droite et d'un cercle (s = signe de r² − t², T = 1 au point de contact)
S_C = 'sign(r^2-t^2)'
T_C = '(1-abs(sign(r^2-t^2)))'
# Nombre de points d'une droite et d'une parabole
S_P = 'sign(a*(k-m))'
T_P = '(1-abs(sign(a*(k-m))))'

ERREURS = {
    # Cercle de centre et rayon donnés (v1 : forme centre-rayon exigée ; v2 : rayon √R2 ; v3 : figure)
    '3a6583b5': [
        (0, 0, [E(SIGNES_CERCLE, M_SIGNES, 'Signes du centre inversés'),
                E(CENTRE_RAYON + '{{r}}', M_RAYON, 'r au lieu de r²'),
                E(CENTRE_RAYON + '{{eval:2*r}}', M_DIAMETRE, '2r au lieu de r²')]),
        (1, 0, [E(SIGNES_CERCLE, M_SIGNES, 'Signes du centre inversés'),
                E(CENTRE_RAYON + '\\sqrt{ {{R2}} }', M_RAYON, 'r au lieu de r²'),
                E(CENTRE_RAYON + '2\\sqrt{ {{R2}} }', M_DIAMETRE, '2r au lieu de r²')]),
        (2, 0, [E(SIGNES_CERCLE, M_SIGNES, 'Signes du centre inversés'),
                E(CENTRE_RAYON + '{{r}}', M_RAYON, 'r au lieu de r²'),
                E(CENTRE_RAYON + '{{eval:2*r}}', M_DIAMETRE, '2r au lieu de r²')]),
    ],
    # Cercle : centre et point (v1, v3), diamètre (v2), forme développée (v4)
    'a6d7b414': [
        (0, 0, [E('(x{{eval:a;+}})^2+(y{{eval:b;+}})^2={{R2}}', M_SIGNES, 'Signes du centre inversés'),
                E(CENTRE_RAYON + '\\sqrt{ {{R2}} }', M_RAYON, 'ΩA au lieu de ΩA²'),
                E('(x{{eval:-(xa);+}})^2+(y{{eval:-(ya);+}})^2={{R2}}', M_CENTRE_A, 'Centre en A')]),
        (1, 0, [E(CENTRE_RAYON + '{{eval:4*R2}}', M_AB2, 'AB² au lieu de AB²/4'),
                E(CENTRE_RAYON + '{{eval:2*R2}}', M_AB2_DEMI, 'AB²/2 au lieu de AB²/4'),
                E('(x{{eval:-(xa);+}})^2+(y{{eval:-(ya);+}})^2={{eval:4*R2}}', M_CENTRE_A_DIAM, 'Centre en A'),
                E('(x{{eval:a;+}})^2+(y{{eval:b;+}})^2={{R2}}', M_SIGNES, 'Signes du centre inversés')]),
        (2, 0, [E('(x{{eval:a;+}})^2+(y{{eval:b;+}})^2={{R2}}', M_SIGNES, 'Signes du centre inversés'),
                E(CENTRE_RAYON + '\\sqrt{ {{R2}} }', M_RAYON, 'ΩA au lieu de ΩA²'),
                E('(x{{eval:-(xa);+}})^2+(y{{eval:-(ya);+}})^2={{R2}}', M_CENTRE_A, 'Centre en A')]),
        (3, 0, [E('x^2+y^2{{eval:-2*a;+}}x{{eval:-2*b;+}}y{{eval:-R2;+}}=0', M_CARRES_OUBLIES,
                  'Carrés du centre oubliés'),
                E('x^2+y^2{{eval:2*a;+}}x{{eval:2*b;+}}y{{eval:a^2+b^2-R2;+}}=0', M_SIGNES,
                  'Signes du centre inversés'),
                E('x^2+y^2{{eval:-2*a;+}}x{{eval:-2*b;+}}y{{eval:a^2+b^2+R2;+}}=0', M_R2_SIGNE,
                  'Signe de r² non changé')]),
    ],
    # Centre et rayon d'une équation développée (3 cases : x, y, r)
    '60a428b9': [
        (0, 0, [E('{{eval:-a}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*a}}', M_COEF_RECOPIE, 'Coefficient recopié'),
                E('{{eval:2*a}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2')]),
        (0, 1, [E('{{eval:-b}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*b}}', M_COEF_RECOPIE, 'Coefficient recopié'),
                E('{{eval:2*b}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2')]),
        (0, 2, [E('{{R2}}', M_RAYON_CARRE, 'r² au lieu de r'),
                E('\\sqrt{ {{eval:a^2+b^2}} }', M_CONSTANTE_OUBLIEE, 'Terme constant oublié'),
                E('\\sqrt{ {{eval:3*(a^2+b^2)+R2}} }', M_COEFS_AU_CARRE, 'Coefficients au carré')]),
        (1, 0, [E('{{eval:-a}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*a}}', M_COEF_RECOPIE, 'Coefficient recopié'),
                E('{{eval:2*a}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2')]),
        (1, 1, [E('{{eval:-b}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*b}}', M_COEF_RECOPIE, 'Coefficient recopié'),
                E('{{eval:2*b}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2')]),
        (1, 2, [E('{{R2}}', M_RAYON_CARRE, 'r² au lieu de r'),
                E('\\sqrt{ {{eval:a^2+b^2}} }', M_CONSTANTE_OUBLIEE, 'Terme constant oublié'),
                E('\\sqrt{ {{eval:3*(a^2+b^2)+R2}} }', M_COEFS_AU_CARRE, 'Coefficients au carré')]),
        (2, 0, [E('{{eval:k*a}}', M_K_CENTRE, 'Équation non divisée par k'),
                E('{{eval:-a}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*a}}', M_COEF_RECOPIE, 'Coefficient recopié')]),
        (2, 1, [E('{{eval:k*b}}', M_K_CENTRE, 'Équation non divisée par k'),
                E('{{eval:-b}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*b}}', M_COEF_RECOPIE, 'Coefficient recopié')]),
        (2, 2, [E('\\sqrt{ {{eval:(k^2-k)*(a^2+b^2)+k*R2}} }', M_K_RAYON, 'Équation non divisée par k'),
                E('{{R2}}', M_RAYON_CARRE, 'r² au lieu de r'),
                E('\\sqrt{ {{eval:a^2+b^2}} }', M_CONSTANTE_OUBLIEE, 'Terme constant oublié')]),
        (3, 0, [E('{{eval:al/2}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-al}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2'),
                E('{{al}}', M_COEF_RECOPIE, 'Coefficient recopié')]),
        (3, 1, [E('{{eval:-b}}', M_COORD_SIGNE, 'Signe inversé'),
                E('{{eval:-2*b}}', M_COEF_RECOPIE, 'Coefficient recopié'),
                E('{{eval:2*b}}', M_COEF_NON_DIVISE, 'Coefficient non divisé par 2')]),
        (3, 2, [E('{{eval:m^2/4}}', M_RAYON_CARRE, 'r² au lieu de r'),
                E('\\frac{ \\sqrt{ {{eval:al^2+4*b^2}} } }{2}', M_CONSTANTE_OUBLIEE, 'Terme constant oublié'),
                E('\\frac{ \\sqrt{ {{eval:3*(al^2+4*b^2)+m^2}} } }{2}', M_COEFS_AU_CARRE,
                  'Coefficients au carré')]),
    ],
    # Configuration dans un carré (v2 : ordonnée de J ; v3 : IJ²)
    '9f4c4a19': [
        (1, 0, [E('\\frac{1}{4}', M_YJ_DEPUIS_C, 'BJ lu depuis C'),
                E('\\frac{1}{2}', M_YJ_MILIEU, 'Milieu de [BC]'),
                E('1', M_YJ_C, 'Ordonnée de C')]),
        (2, 0, [E('\\frac{\\sqrt{5}}{4}', M_IJ, 'IJ au lieu de IJ²'),
                E('\\frac{1}{4}', M_DIFF_NON_CARRE, 'Différences non élevées au carré'),
                E('\\frac{3}{16}', M_CARRES_SOUSTRAITS, 'Carrés soustraits'),
                E('\\frac{5}{4}', M_AI2, 'AI² au lieu de IJ²')]),
    ],
    # Synthèse : coordonnées de OI (cases 1, 2) et de OC (cases 3, 4), dans les deux variations
    'bbafb6dd': [
        (vi, ci, erreurs)
        for vi in (0, 1)
        for ci, erreurs in (
            (0, [E('{{yI}}', M_COORD_ECHANGEES, 'Coordonnées échangées'),
                 E('{{eval:-xI}}', M_VECTEUR_SENS, 'Vecteur IO'),
                 E('0', M_VECTEUR_OC, 'Vecteurs échangés')]),
            (1, [E('{{xI}}', M_COORD_ECHANGEES, 'Coordonnées échangées'),
                 E('{{eval:-yI}}', M_VECTEUR_SENS, 'Vecteur IO'),
                 E('{{c}}', M_VECTEUR_OC, 'Vecteurs échangés')]),
            (2, [E('{{c}}', M_COORD_ECHANGEES, 'Coordonnées échangées'),
                 E('{{xI}}', M_VECTEUR_OI, 'Vecteurs échangés')]),
            (3, [E('0', M_COORD_ECHANGEES, 'Coordonnées échangées'),
                 E('{{eval:-c}}', M_VECTEUR_SENS, 'Vecteur CO'),
                 E('{{yI}}', M_VECTEUR_OI, 'Vecteurs échangés')]),
        )
    ],
    # Points équidistants de l'axe des abscisses et de F (v1 : point sur x = a ; v2 : développement)
    '64f54fc1': [
        (0, 0, [E('{{b}}', M_EQ_B, 'b au lieu de b/2'),
                E('{{eval:2*b}}', M_EQ_2B, '2b'),
                E('{{eval:-b/2}}', M_EQ_SIGNE, 'Signe')]),
        (1, 0, [E('{{eval:-b^2}}', M_DEV_SIGNE, 'Signe'),
                E('{{eval:2*b^2}}', M_DEV_DOUBLE, '2b²'),
                E('{{b}}', M_DEV_SANS_CARRE, 'b sans carré')]),
    ],
    # Cercle ∩ droite parallèle à un axe
    'a98fd3cf': [
        (0, 0, [E('{{eval:p-sqrt(25-d^2)}}', M_PLUS_PETITE_X, 'La plus petite'),
                E('{{eval:p+25-d^2}}', M_SANS_RACINE, 'Sans racine'),
                E('{{eval:p+d}}', M_ECART_DROITE, 'p + d')]),
        (1, 0, [E('{{eval:q+sqrt(25-d^2)}}', M_PLUS_GRANDE_Y, 'La plus grande'),
                E('{{eval:q-(25-d^2)}}', M_SANS_RACINE, 'Sans racine'),
                E('{{eval:q+d}}', M_ECART_DROITE, 'q + d')]),
        (2, 0, [E('{{eval:1-' + S_C + '}}', M_CERCLE_INVERSE, 'Cas inversés'),
                E('1', M_CERCLE_UN, 'Un seul point'),
                E('{{eval:1+' + S_C + '+' + T_C + '}}', M_CERCLE_DEUX, 'Deux points quand tangente'),
                E('{{eval:1+' + S_C + '-' + T_C + '}}', M_CERCLE_AUCUN, 'Aucun point quand tangente')]),
    ],
    # Parabole ∩ droite parallèle à un axe
    '8cbfcf4b': [
        (0, 0, [E('{{eval:a*k+b*k+c}}', M_K_PAS_AU_CARRE, 'a·k + b·k + c'),
                E('{{eval:-a*k^2+b*k+c}}', M_CARRE_SIGNE, 'Signe du carré'),
                E('{{eval:a*k^2+b*k}}', M_C_OUBLIE, 'Terme constant oublié')]),
        (1, 0, [E('{{u}}', M_PLUS_PETITE_RACINE, 'La plus petite'),
                E('{{eval:-u}}', M_RACINES_SIGNE, 'Signes des solutions'),
                E('{{eval:(u+v)/2}}', M_SOMMET, 'Abscisse du sommet')]),
        (2, 0, [E('{{eval:1-' + S_P + '}}', M_PARABOLE_INVERSE, 'Sens de la parabole inversé'),
                E('1', M_PARABOLE_UN, 'Un seul point'),
                E('{{eval:1+' + S_P + '+' + T_P + '}}', M_PARABOLE_DEUX, 'Deux points au sommet'),
                E('{{eval:1+' + S_P + '-' + T_P + '}}', M_PARABOLE_AUCUN, 'Aucun point au sommet')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur prévue (variables fixées, réponses concrètes)
# ---------------------------------------------------------------------------------------------

def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


V_3A0 = {'a': -3, 'b': 2, 'r': 4}
V_3A1 = {'a': 2, 'b': -5, 'R2': 7}
V_3A2 = {'a': 1, 'b': -2, 'r': 3}
V_A60 = {'a': 2, 'b': -1, 'p': 3, 'q': -2}
V_A61 = {'a': -1, 'b': 2, 'p': 2, 'q': 1}
V_A62 = {'a': 1, 'b': -2, 'p': 2, 'q': 1}
V_600 = {'a': 2, 'b': -3, 'r': 4}
V_601 = {'a': -1, 'b': 2, 'R2': 7}
V_602 = {'k': 2, 'a': 1, 'b': -2, 'r': 3}
V_603 = {'al': -3, 'b': 1, 'm': 5}
V_BB0 = {'xI': 5, 'yI': 2, 'j': 2, 's': -1, 'w': 0}
V_BB1 = {'j': 2, 's': -1, 'w': 2}
BB0 = ['5', '2', '0', '7', '14', '\\sqrt{29}', '\\frac{14\\sqrt{29}}{29}', '5x+2y-14=0', 'x^2+y^2-5x-5y+12=0', '0']
BB1 = ['4', '3', '0', '6', '18', '5', '\\frac{18}{5}', '4x+3y-18=0', 'x^2+y^2-4x-4y+7=0', '2']
V_64 = {'a': 3, 'b': 4}


def sauf(juste, i, valeur):
    """Les bonnes réponses, sauf la case i"""
    reponses = list(juste)
    reponses[i] = valeur
    return reponses


def specs_bb(vi, variables, juste, xI, yI, c):
    return [
        S(vi, variables, sauf(juste, 0, str(yI)), M_COORD_ECHANGEES),
        S(vi, variables, sauf(juste, 0, str(-xI)), M_VECTEUR_SENS),
        S(vi, variables, sauf(juste, 0, '0'), M_VECTEUR_OC),
        S(vi, variables, sauf(juste, 1, str(xI)), M_COORD_ECHANGEES),
        S(vi, variables, sauf(juste, 1, str(-yI)), M_VECTEUR_SENS),
        S(vi, variables, sauf(juste, 1, str(c)), M_VECTEUR_OC),
        S(vi, variables, sauf(juste, 2, str(c)), M_COORD_ECHANGEES),
        S(vi, variables, sauf(juste, 2, str(xI)), M_VECTEUR_OI),
        S(vi, variables, sauf(juste, 3, '0'), M_COORD_ECHANGEES),
        S(vi, variables, sauf(juste, 3, str(-c)), M_VECTEUR_SENS),
        S(vi, variables, sauf(juste, 3, str(yI)), M_VECTEUR_OI),
    ]


SPECS = {
    '3a6583b5': [
        S(0, V_3A0, ['(x-3)^2+(y+2)^2=16'], M_SIGNES), S(0, V_3A0, ['(x+3)^2+(y-2)^2=4'], M_RAYON),
        S(0, V_3A0, ['(x+3)^2+(y-2)^2=8'], M_DIAMETRE),
        S(1, V_3A1, ['(x+2)^2+(y-5)^2=7'], M_SIGNES), S(1, V_3A1, ['(x-2)^2+(y+5)^2=\\sqrt{7}'], M_RAYON),
        S(1, V_3A1, ['(x-2)^2+(y+5)^2=2\\sqrt{7}'], M_DIAMETRE),
        S(2, V_3A2, ['(x+1)^2+(y-2)^2=9'], M_SIGNES), S(2, V_3A2, ['(x-1)^2+(y+2)^2=3'], M_RAYON),
        S(2, V_3A2, ['(x-1)^2+(y+2)^2=6'], M_DIAMETRE),
    ],
    'a6d7b414': [
        S(0, V_A60, ['(x+2)^2+(y-1)^2=13'], M_SIGNES), S(0, V_A60, ['(x-2)^2+(y+1)^2=\\sqrt{13}'], M_RAYON),
        S(0, V_A60, ['(x-5)^2+(y+3)^2=13'], M_CENTRE_A),
        S(1, V_A61, ['(x+1)^2+(y-2)^2=20'], M_AB2), S(1, V_A61, ['(x+1)^2+(y-2)^2=10'], M_AB2_DEMI),
        S(1, V_A61, ['(x+3)^2+(y-1)^2=20'], M_CENTRE_A_DIAM), S(1, V_A61, ['(x-1)^2+(y+2)^2=5'], M_SIGNES),
        S(2, V_A62, ['(x+1)^2+(y-2)^2=5'], M_SIGNES), S(2, V_A62, ['(x-1)^2+(y+2)^2=\\sqrt{5}'], M_RAYON),
        S(2, V_A62, ['(x-3)^2+(y+1)^2=5'], M_CENTRE_A),
        S(3, V_A60, ['x^2+y^2-4x+2y-13=0'], M_CARRES_OUBLIES), S(3, V_A60, ['x^2+y^2+4x-2y-8=0'], M_SIGNES),
        S(3, V_A60, ['x^2+y^2-4x+2y+18=0'], M_R2_SIGNE),
    ],
    '60a428b9': [
        S(0, V_600, ['-2', '-3', '4'], M_COORD_SIGNE), S(0, V_600, ['-4', '-3', '4'], M_COEF_RECOPIE),
        S(0, V_600, ['4', '-3', '4'], M_COEF_NON_DIVISE),
        S(0, V_600, ['2', '3', '4'], M_COORD_SIGNE), S(0, V_600, ['2', '6', '4'], M_COEF_RECOPIE),
        S(0, V_600, ['2', '-6', '4'], M_COEF_NON_DIVISE),
        S(0, V_600, ['2', '-3', '16'], M_RAYON_CARRE), S(0, V_600, ['2', '-3', '\\sqrt{13}'], M_CONSTANTE_OUBLIEE),
        S(0, V_600, ['2', '-3', '\\sqrt{55}'], M_COEFS_AU_CARRE),
        S(1, V_601, ['1', '2', '\\sqrt{7}'], M_COORD_SIGNE), S(1, V_601, ['2', '2', '\\sqrt{7}'], M_COEF_RECOPIE),
        S(1, V_601, ['-2', '2', '\\sqrt{7}'], M_COEF_NON_DIVISE),
        S(1, V_601, ['-1', '-2', '\\sqrt{7}'], M_COORD_SIGNE), S(1, V_601, ['-1', '-4', '\\sqrt{7}'], M_COEF_RECOPIE),
        S(1, V_601, ['-1', '4', '\\sqrt{7}'], M_COEF_NON_DIVISE),
        S(1, V_601, ['-1', '2', '7'], M_RAYON_CARRE), S(1, V_601, ['-1', '2', '\\sqrt{5}'], M_CONSTANTE_OUBLIEE),
        S(1, V_601, ['-1', '2', '\\sqrt{22}'], M_COEFS_AU_CARRE),
        S(2, V_602, ['2', '-2', '3'], M_K_CENTRE), S(2, V_602, ['-1', '-2', '3'], M_COORD_SIGNE),
        S(2, V_602, ['-2', '-2', '3'], M_COEF_RECOPIE),
        S(2, V_602, ['1', '-4', '3'], M_K_CENTRE), S(2, V_602, ['1', '2', '3'], M_COORD_SIGNE),
        S(2, V_602, ['1', '4', '3'], M_COEF_RECOPIE),
        S(2, V_602, ['1', '-2', '\\sqrt{28}'], M_K_RAYON), S(2, V_602, ['1', '-2', '9'], M_RAYON_CARRE),
        S(2, V_602, ['1', '-2', '\\sqrt{5}'], M_CONSTANTE_OUBLIEE),
        S(3, V_603, ['-\\frac{3}{2}', '1', '\\frac{5}{2}'], M_COORD_SIGNE),
        S(3, V_603, ['3', '1', '\\frac{5}{2}'], M_COEF_NON_DIVISE),
        S(3, V_603, ['-3', '1', '\\frac{5}{2}'], M_COEF_RECOPIE),
        S(3, V_603, ['\\frac{3}{2}', '-1', '\\frac{5}{2}'], M_COORD_SIGNE),
        S(3, V_603, ['\\frac{3}{2}', '-2', '\\frac{5}{2}'], M_COEF_RECOPIE),
        S(3, V_603, ['\\frac{3}{2}', '2', '\\frac{5}{2}'], M_COEF_NON_DIVISE),
        S(3, V_603, ['\\frac{3}{2}', '1', '\\frac{25}{4}'], M_RAYON_CARRE),
        S(3, V_603, ['\\frac{3}{2}', '1', '\\frac{\\sqrt{13}}{2}'], M_CONSTANTE_OUBLIEE),
        S(3, V_603, ['\\frac{3}{2}', '1', '4'], M_COEFS_AU_CARRE),
    ],
    '9f4c4a19': [
        S(1, {}, ['\\frac{1}{4}'], M_YJ_DEPUIS_C), S(1, {}, ['\\frac{1}{2}'], M_YJ_MILIEU), S(1, {}, ['1'], M_YJ_C),
        S(2, {}, ['\\frac{\\sqrt{5}}{4}'], M_IJ), S(2, {}, ['\\frac{1}{4}'], M_DIFF_NON_CARRE),
        S(2, {}, ['\\frac{3}{16}'], M_CARRES_SOUSTRAITS), S(2, {}, ['\\frac{5}{4}'], M_AI2),
    ],
    'bbafb6dd': specs_bb(0, V_BB0, BB0, 5, 2, 7) + specs_bb(1, V_BB1, BB1, 4, 3, 6),
    '64f54fc1': [
        S(0, V_64, ['4'], M_EQ_B), S(0, V_64, ['8'], M_EQ_2B), S(0, V_64, ['-2'], M_EQ_SIGNE),
        S(1, V_64, ['-16'], M_DEV_SIGNE), S(1, V_64, ['32'], M_DEV_DOUBLE), S(1, V_64, ['4'], M_DEV_SANS_CARRE),
    ],
    'a98fd3cf': [
        S(0, {'p': 2, 'q': -1, 'd': 3}, ['-2'], M_PLUS_PETITE_X),
        S(0, {'p': 2, 'q': -1, 'd': 3}, ['18'], M_SANS_RACINE),
        S(0, {'p': 2, 'q': -1, 'd': 3}, ['5'], M_ECART_DROITE),
        S(1, {'p': 2, 'q': -1, 'd': -4}, ['2'], M_PLUS_GRANDE_Y),
        S(1, {'p': 2, 'q': -1, 'd': -4}, ['-10'], M_SANS_RACINE),
        S(1, {'p': 2, 'q': -1, 'd': -4}, ['-5'], M_ECART_DROITE),
        S(2, {'p': 1, 'q': 1, 'r': 3, 't': 2}, ['0'], M_CERCLE_INVERSE),
        S(2, {'p': 1, 'q': 1, 'r': 3, 't': 2}, ['1'], M_CERCLE_UN),
        S(2, {'p': 1, 'q': 1, 'r': 3, 't': -3}, ['2'], M_CERCLE_DEUX),
        S(2, {'p': 1, 'q': 1, 'r': 3, 't': -3}, ['0'], M_CERCLE_AUCUN),
    ],
    '8cbfcf4b': [
        S(0, {'a': 1, 'b': 2, 'c': 1, 'k': -2}, ['-5'], M_K_PAS_AU_CARRE),
        S(0, {'a': 1, 'b': 2, 'c': 1, 'k': -2}, ['-7'], M_CARRE_SIGNE),
        S(0, {'a': 1, 'b': 2, 'c': 1, 'k': -2}, ['0'], M_C_OUBLIE),
        S(1, {'a': 1, 'k': 2, 'u': -2, 'v': 3}, ['-2'], M_PLUS_PETITE_RACINE),
        S(1, {'a': 1, 'k': 2, 'u': -2, 'v': 3}, ['2'], M_RACINES_SIGNE),
        S(1, {'a': 1, 'k': 2, 'u': -2, 'v': 3}, ['\\frac{1}{2}'], M_SOMMET),
        S(2, {'a': 1, 's': 1, 'm': -2, 'k': 0}, ['0'], M_PARABOLE_INVERSE),
        S(2, {'a': 1, 's': 1, 'm': -2, 'k': 0}, ['1'], M_PARABOLE_UN),
        S(2, {'a': 1, 's': 1, 'm': -2, 'k': -2}, ['2'], M_PARABOLE_DEUX),
        S(2, {'a': 1, 's': 1, 'm': -2, 'k': -2}, ['0'], M_PARABOLE_AUCUN),
    ],
}


def spec_json(id8, vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(id8, *s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
