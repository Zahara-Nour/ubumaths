"""Ajoute les erreurs prévues à 7 modèles publiés repris dans les séries du chapitre géométrie repérée (1re spé).

Chantier series-1spe-geometrie-reperee (lot 1 sur 3 : -p1, -p2, -p3 écrivent dans le même dossier de sortie,
chacun ses modèles). Pistes d'erreurs validées par David. Source : l'instantané de prod
`scripts/questions/1spe-series-geometrie-reperee-publies/` ; sortie :
`scripts/questions/1spe-series-geometrie-reperee-erreurs/`.

Seuls changent : `expectedErrors` des cases sans erreur prévue (toutes, ici) et les `testSpecs` (une spec
`incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Équations : jugées comme droites (équations proportionnelles égales) ; une erreur n'est retenue que si sa
droite diffère de la bonne. Vecteurs en mode « colinéaire » : l'erreur ne doit pas être colinéaire à
l'attendu. Messages sans formule ni valeur, pour qu'ils ne soient pas réécrits à la résolution.

Erreurs écartées (elles tombent sur la bonne réponse pour certains tirages) :
- 71d10661 v1 : « (b ; a) coordonnées échangées » (juste quand a = b) → remplacée par le second vecteur
  directeur (b ; −a). v5 et v7 : (b ; a) en mode colinéaire (|a| = |b|) écarté de même.
- e710f32f v3 : « pente −b/a » gardée malgré m = ±1 (elle y vaut la bonne pente) ; voir ci-dessous.
- 9bea5ec2 : « coordonnées échangées » écartée (juste quand x_H = y_H).
- 518f7f0b v1/v3 : « droite par l'origine » écartée (juste quand c' = 0).
- 81811b59 v2 : « mauvais côté pris comme vecteur normal » écarté en équation réduite (le côté (CA) ou
  (CB) peut être horizontal : pas d'équation réduite) ; remplacé par la pente opposée.
- c2add21a : « AB⃗ pris pour directeur » donne la droite (AB) elle-même (elle passe par le milieu) : une
  seule erreur pour les deux.
- f6c423de v2/v3 : « |ax+by+c| sans diviser » n'a pas de sens sans équation donnée (et vaut MH² en v2) →
  remplacée par « somme des écarts de coordonnées ».

Erreurs gardées qui tombent sur la bonne réponse pour de rares tirages (le rejeu les ignore alors, et
l'élève a juste) :
- 71d10661 v3 « facteur oublié » (q = −1) ; v4 « division oubliée » (u2 = 1) ; v5 (a ; c) (c = b) ;
  v6 (m ; p) (p = −1) ; v7 (u1 ; −u2) (|u1| = |u2|).
- e710f32f v1/v2 « signe de c » et « c = 0 » (A sur une droite par l'origine, c = 0) ; v3 « pente −b/a »
  (m = ±1).
- 518f7f0b v1/v3 « signe de c' » (c' = 0) ; v2 « pente −m » (m = ±1), « ordonnée de d gardée » (p = q).
- 81811b59 « médiatrice » (triangle isocèle au sommet de la hauteur), « signe de c » (c = 0).
- c2add21a v1/v3 « (k ; h) normal » (|h| = |k|) ; v2 « pente inversée » (|h| = 1).

Usage : python3 docs/wip/questions/series-1spe-geometrie-reperee-erreurs-p1.py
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

# Vecteur normal
M_DIRECTEUR = ('Tu as donné un vecteur directeur : un vecteur normal a pour coordonnées les coefficients de x'
               ' et de y.')
M_SIGNE_Y = 'Tu as changé le signe d\'un coefficient : lis chaque coefficient avec son signe.'
M_CONSTANTE = 'Tu as pris le terme constant : un vecteur normal a pour coordonnées les coefficients de x et de y.'
M_FACTEUR_OUBLIE = ('Tu n\'as pas multiplié par le facteur de colinéarité : trouve-le sur la coordonnée connue,'
                    ' puis applique-le à l\'autre.')
M_FACTEUR_SIGNE = 'Ton facteur de colinéarité a le mauvais signe : compare les signes des deux coordonnées connues.'
M_FACTEUR_DIVISE = ('Tu as divisé par le facteur de colinéarité : les deux coordonnées se multiplient par le même'
                    ' nombre.')
M_ORTHO_NORMAL = ('Tu as cherché un vecteur orthogonal au vecteur normal : le vecteur cherché doit lui être'
                  ' colinéaire.')
M_REDUITE_PLUS_UN = ('Tu as oublié de passer y de l\'autre côté : dans l\'équation cartésienne, le coefficient de y'
                     ' devient l\'opposé de 1.')
M_REDUITE_DIRECTEUR = ('Tu as utilisé un vecteur directeur de d : un vecteur normal lui est orthogonal, pas'
                       ' colinéaire.')
M_REDUITE_ORDONNEE = ('Tu as pris l\'ordonnée à l\'origine : écris d\'abord une équation cartésienne et lis les'
                      ' coefficients de x et de y.')
M_COLINEAIRE_DIRECTEUR = ('Tu as cherché un vecteur colinéaire au vecteur directeur : un vecteur normal lui est'
                          ' orthogonal, leur produit scalaire est nul.')
M_SIGNE_ORTHO = 'Tu as fait une erreur de signe : le produit scalaire des deux vecteurs doit être nul.'
M_DIVISION_OUBLIEE = 'Tu n\'as pas fini de résoudre : il reste à diviser par le coefficient de l\'inconnue.'
M_RECOPIE_DIRECTEUR = 'Tu as recopié le vecteur directeur : un vecteur normal lui est orthogonal.'
M_ECHANGE_SANS_SIGNE = ('Tu as échangé les coordonnées sans changer de signe : il faut aussi changer le signe de'
                        ' l\'une d\'elles.')
M_SIGNE_SANS_ECHANGE = ('Tu as changé un signe sans échanger les coordonnées : il faut faire les deux pour obtenir'
                        ' un vecteur orthogonal.')

# Équation par un point et un vecteur normal
M_N_DIRECTEUR = ('Tu as pris le vecteur normal pour un vecteur directeur : ses coordonnées sont les coefficients'
                 ' de x et de y.')
M_SIGNE_C = ('Ton terme constant a le mauvais signe : remplace x et y par les coordonnées du point pour le'
             ' vérifier.')
M_C_NUL = ('Ta droite passe par l\'origine, pas par le point donné : calcule le terme constant avec les'
           ' coordonnées du point.')
M_PENTE_OPPOSEE = ('Ta pente a le mauvais signe : isole y pas à pas à partir de l\'équation cartésienne.')
M_PENTE_INVERSE = ('Tu as divisé dans le mauvais sens : la pente est l\'opposé du coefficient de x divisé par celui'
                   ' de y.')

# Perpendiculaire
M_PARALLELE = 'Ta droite est parallèle à d : la perpendiculaire a pour vecteur normal un vecteur directeur de d.'
M_ECHANGE_NORMAL = ('Tu as échangé les coefficients sans changer de signe : un vecteur directeur de d s\'obtient en'
                    ' échangeant les coordonnées et en changeant un signe.')
M_SIGNE_CP = 'Ton terme constant a le mauvais signe : remplace x et y par les coordonnées de A pour le vérifier.'
M_PENTE_MOINS_M = ('Tu as seulement changé le signe de la pente : deux droites perpendiculaires ont des pentes de'
                   ' produit égal à moins un.')
M_PENTE_INVERSE_SEUL = ('Tu as seulement pris l\'inverse de la pente : il faut aussi changer son signe.')
M_ORDONNEE_D = ('Tu as gardé l\'ordonnée à l\'origine de d : calcule-la pour que la droite passe par A.')

# Hauteur
M_MEDIATRICE = ('Tu as tracé la médiatrice du côté : la hauteur passe par le sommet opposé, pas par le milieu.')
M_MAUVAIS_COTE = ('Tu as pris le mauvais côté : la hauteur est perpendiculaire au côté opposé au sommet.')
M_COTE_LUI_MEME = 'Tu as donné le côté lui-même : la hauteur lui est perpendiculaire.'
M_SIGNE_C_HAUTEUR = ('Ton terme constant a le mauvais signe : remplace x et y par les coordonnées du sommet pour le'
                     ' vérifier.')
M_PENTE_OPPOSEE_HAUTEUR = ('Ta pente a le mauvais signe : isole y pas à pas à partir de l\'équation cartésienne.')
M_SIGNE_ORDONNEE = ('Ton ordonnée à l\'origine a le mauvais signe : remplace x et y par les coordonnées du sommet'
                    ' pour la vérifier.')

# Médiatrice
M_PAR_A = 'Ta droite passe par une extrémité du segment : la médiatrice passe par son milieu.'
M_DROITE_AB = 'Tu as donné la droite (AB) : la médiatrice lui est perpendiculaire.'
M_NORMAL_ECHANGE = ('Tu as échangé les coordonnées du vecteur normal : prends exactement celles du vecteur AB.')
M_PENTE_INVERSEE_MED = ('Ta pente est inversée : la pente est l\'opposé du coefficient de x divisé par celui de y.')
M_PENTE_OPPOSEE_MED = ('Ta pente a le mauvais signe : isole y pas à pas à partir de l\'équation cartésienne.')

# Projeté orthogonal
M_PIED_VERTICAL = ('Tu as pris le point de d de même abscisse que M : la droite (MH) doit être perpendiculaire'
                   ' à d, pas verticale.')
M_PIED_HORIZONTAL = ('Tu as pris le point de d de même ordonnée que M : la droite (MH) doit être perpendiculaire'
                     ' à d, pas horizontale.')
M_SYMETRIQUE = ('Tu es allé deux fois trop loin : H est le milieu de M et de son symétrique par rapport à d.')

# Distance
M_SANS_RACINE = 'Tu as donné le carré de la distance : il reste à prendre la racine carrée.'
M_POINT_VERTICAL = ('Tu as mesuré la distance verticale jusqu\'à d : la distance se mesure perpendiculairement à d,'
                    ' jusqu\'au projeté orthogonal.')
M_AUTRE_POINT = ('Tu as calculé la distance à un autre point de la droite : la distance se mesure jusqu\'au projeté'
                 ' orthogonal.')
M_SANS_DIVISER = ('Tu as oublié de diviser par la norme du vecteur normal : sans elle, le résultat n\'est pas une'
                  ' distance.')
M_SOMME_ECARTS = ('Tu as additionné les écarts de coordonnées : la distance se calcule avec le théorème de'
                  ' Pythagore.')


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

# Équations : même forme que l'attendue
CART_C_SIGNE = '{{a}}x{{b;+}}y{{eval:-c;+}}=0'
CART_C_NUL = '{{a}}x{{b;+}}y=0'

ERREURS = {
    # Lire un vecteur normal
    '71d10661': [
        (0, 0, [E('({{eval:-b}};{{eval:a}})', M_DIRECTEUR, 'Vecteur directeur pris pour normal'),
                E('({{eval:b}};{{eval:-a}})', M_DIRECTEUR, 'Vecteur directeur pris pour normal'),
                E('({{eval:a}};{{eval:-b}})', M_SIGNE_Y, 'Signe d\'un coefficient')]),
        (1, 0, [E('{{eval:b}}', M_FACTEUR_OUBLIE, 'Facteur de colinéarité oublié'),
                E('{{eval:-k*b}}', M_FACTEUR_SIGNE, 'Signe du facteur'),
                E('{{eval:b/k}}', M_FACTEUR_DIVISE, 'Division par le facteur')]),
        (2, 0, [E('{{eval:m*q}}', M_REDUITE_PLUS_UN, '(m ; 1) pris pour normal'),
                E('{{eval:q/m}}', M_REDUITE_DIRECTEUR, '(1 ; m) pris pour normal'),
                E('{{eval:m}}', M_FACTEUR_OUBLIE, 'Facteur de colinéarité oublié')]),
        (3, 0, [E('{{eval:t*u1}}', M_SIGNE_ORTHO, 'Erreur de signe'),
                E('{{eval:t*u2*u2/u1}}', M_COLINEAIRE_DIRECTEUR, 'Colinéaire au lieu d\'orthogonal'),
                E('{{eval:-t*u1*u2}}', M_DIVISION_OUBLIEE, 'Division oubliée')]),
        (4, 0, [E('({{eval:-b}};{{eval:a}})', M_DIRECTEUR, 'Vecteur directeur pris pour normal'),
                E('({{eval:a}};{{eval:-b}})', M_SIGNE_Y, 'Signe d\'un coefficient'),
                E('({{eval:a}};{{eval:c}})', M_CONSTANTE, 'Terme constant pris')]),
        (5, 0, [E('({{eval:m}};1)', M_REDUITE_PLUS_UN, '(m ; 1) pris pour normal'),
                E('(1;{{eval:m}})', M_REDUITE_DIRECTEUR, '(1 ; m) pris pour normal'),
                E('({{eval:m}};{{eval:p}})', M_REDUITE_ORDONNEE, 'Ordonnée à l\'origine prise')]),
        (6, 0, [E('({{eval:u1}};{{eval:u2}})', M_RECOPIE_DIRECTEUR, 'Vecteur directeur recopié'),
                E('({{eval:u2}};{{eval:u1}})', M_ECHANGE_SANS_SIGNE, 'Échange sans changement de signe'),
                E('({{eval:u1}};{{eval:-u2}})', M_SIGNE_SANS_ECHANGE, 'Signe sans échange')]),
    ],
    # Équation par un point et un vecteur normal
    'e710f32f': [
        (0, 0, [E('{{b}}x{{eval:-a;+}}y{{eval:a*y0-b*x0;+}}=0', M_N_DIRECTEUR, 'Vecteur normal pris pour directeur'),
                E(CART_C_SIGNE, M_SIGNE_C, 'Signe du terme constant'),
                E(CART_C_NUL, M_C_NUL, 'Droite par l\'origine')]),
        (1, 0, [E('{{b}}x{{eval:-a;+}}y{{eval:a*y0-b*x0;+}}=0', M_N_DIRECTEUR, 'Vecteur normal pris pour directeur'),
                E(CART_C_SIGNE, M_SIGNE_C, 'Signe du terme constant'),
                E(CART_C_NUL, M_C_NUL, 'Droite par l\'origine')]),
        (2, 0, [E('y={{eval:-1/m}}x{{eval:y0+x0/m;+}}', M_N_DIRECTEUR, 'Vecteur normal pris pour directeur'),
                E('y={{eval:-m}}x{{eval:y0+m*x0;+}}', M_PENTE_OPPOSEE, 'Pente opposée'),
                E('y={{eval:1/m}}x{{eval:y0-x0/m;+}}', M_PENTE_INVERSE, 'Pente −b/a au lieu de −a/b')]),
    ],
    # Perpendiculaire passant par un point
    '518f7f0b': [
        (0, 0, [E('{{a}}x{{b;+}}y{{eval:-(a*x0+b*y0);+}}=0', M_PARALLELE, 'Parallèle au lieu de perpendiculaire'),
                E('{{b}}x{{a;+}}y{{eval:-(b*x0+a*y0);+}}=0', M_ECHANGE_NORMAL, 'Coefficients échangés sans signe'),
                E('{{eval:mb}}x{{a;+}}y{{eval:-cp;+}}=0', M_SIGNE_CP, 'Signe du terme constant')]),
        (1, 0, [E('y={{m}}x{{eval:y0-m*x0;+}}', M_PARALLELE, 'Parallèle au lieu de perpendiculaire'),
                E('y={{eval:-m}}x{{eval:y0+m*x0;+}}', M_PENTE_MOINS_M, 'Pente −m au lieu de −1/m'),
                E('y={{eval:1/m}}x{{eval:y0-j;+}}', M_PENTE_INVERSE_SEUL, 'Pente 1/m au lieu de −1/m'),
                E('y={{eval:-1/m}}x{{p;+}}', M_ORDONNEE_D, 'Ordonnée à l\'origine de d gardée')]),
        (2, 0, [E('{{a}}x{{b;+}}y{{eval:-(a*x0+b*y0);+}}=0', M_PARALLELE, 'Parallèle au lieu de perpendiculaire'),
                E('{{b}}x{{a;+}}y{{eval:-(b*x0+a*y0);+}}=0', M_ECHANGE_NORMAL, 'Coefficients échangés sans signe'),
                E('{{eval:mb}}x{{a;+}}y{{eval:-cp;+}}=0', M_SIGNE_CP, 'Signe du terme constant')]),
    ],
    # Hauteur d'un triangle
    '81811b59': [
        # v1 : issue de A, normale BC⃗
        (0, 0, [E('{{eval:2*dx}}x{{eval:2*dy;+}}y{{eval:-(dx*(xB+xC)+dy*(yB+yC));+}}=0', M_MEDIATRICE,
                  'Médiatrice au lieu de hauteur'),
                E('{{eval:xB-xA}}x{{eval:yB-yA;+}}y{{eval:-((xB-xA)*xA+(yB-yA)*yA);+}}=0', M_MAUVAIS_COTE,
                  'Mauvais côté pris comme vecteur normal'),
                E('{{eval:-dy}}x{{eval:dx;+}}y{{eval:dy*xB-dx*yB;+}}=0', M_COTE_LUI_MEME, 'Le côté lui-même'),
                E('{{eval:dx}}x{{eval:dy;+}}y{{eval:-c;+}}=0', M_SIGNE_C_HAUTEUR, 'Signe du terme constant')]),
        # v2 : issue de C, normale AB⃗ (dy = −1), équation réduite
        (1, 0, [E('y={{eval:dx}}x{{eval:(yA+yB)/2-dx*(xA+xB)/2;+}}', M_MEDIATRICE, 'Médiatrice au lieu de hauteur'),
                E('y={{eval:-1/dx}}x{{eval:yA+xA/dx;+}}', M_COTE_LUI_MEME, 'Le côté lui-même'),
                E('y={{eval:-dx}}x{{eval:yC+dx*xC;+}}', M_PENTE_OPPOSEE_HAUTEUR, 'Pente opposée'),
                E('y={{eval:dx}}x{{eval:-q;+}}', M_SIGNE_ORDONNEE, 'Signe de l\'ordonnée à l\'origine')]),
        # v3 : issue de B, normale AC⃗
        (2, 0, [E('{{eval:2*dx}}x{{eval:2*dy;+}}y{{eval:-(dx*(xA+xC)+dy*(yA+yC));+}}=0', M_MEDIATRICE,
                  'Médiatrice au lieu de hauteur'),
                E('{{eval:xA-xB}}x{{eval:yA-yB;+}}y{{eval:-((xA-xB)*xB+(yA-yB)*yB);+}}=0', M_MAUVAIS_COTE,
                  'Mauvais côté pris comme vecteur normal'),
                E('{{eval:-dy}}x{{eval:dx;+}}y{{eval:dy*xA-dx*yA;+}}=0', M_COTE_LUI_MEME, 'Le côté lui-même'),
                E('{{eval:dx}}x{{eval:dy;+}}y{{eval:-c;+}}=0', M_SIGNE_C_HAUTEUR, 'Signe du terme constant')]),
    ],
    # Médiatrice
    'c2add21a': [
        (0, 0, [E('{{h}}x{{k;+}}y{{eval:-(h*xA+k*yA);+}}=0', M_PAR_A, 'Droite par A au lieu du milieu'),
                E('{{eval:-k}}x{{h;+}}y{{eval:k*xA-h*yA;+}}=0', M_DROITE_AB, 'La droite (AB)'),
                E('{{k}}x{{h;+}}y{{eval:-(k*xI+h*yI);+}}=0', M_NORMAL_ECHANGE, 'Coordonnées du vecteur normal échangées')]),
        (1, 0, [E('y={{eval:-h/k}}x{{eval:yA+h*xA/k;+}}', M_PAR_A, 'Droite par A au lieu du milieu'),
                E('y={{eval:k/h}}x{{eval:yI-k*xI/h;+}}', M_DROITE_AB, 'La droite (AB)'),
                E('y={{eval:-k/h}}x{{eval:yI+k*xI/h;+}}', M_PENTE_INVERSEE_MED, 'Pente inversée'),
                E('y={{eval:h/k}}x{{eval:yI-h*xI/k;+}}', M_PENTE_OPPOSEE_MED, 'Pente opposée')]),
        (2, 0, [E('{{h}}x{{k;+}}y{{eval:-(h*xA+k*yA);+}}=0', M_PAR_A, 'Droite par A au lieu du milieu'),
                E('{{eval:-k}}x{{h;+}}y{{eval:k*xA-h*yA;+}}=0', M_DROITE_AB, 'La droite (AB)'),
                E('{{k}}x{{h;+}}y{{eval:-(k*xI+h*yI);+}}=0', M_NORMAL_ECHANGE, 'Coordonnées du vecteur normal échangées')]),
    ],
    # Coordonnées du projeté orthogonal (case 1 : abscisse, case 2 : ordonnée)
    '9bea5ec2': [
        (0, 0, [E('{{xM}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{eval:xH-t*b*b/a}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:xH-t*a}}', M_SYMETRIQUE, 'Symétrique de M')]),
        (0, 1, [E('{{eval:yH-t*a*a/b}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{yM}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:yH-t*b}}', M_SYMETRIQUE, 'Symétrique de M')]),
        (1, 0, [E('{{xM}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{eval:xH-t/m}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:xH-t*m}}', M_SYMETRIQUE, 'Symétrique de M')]),
        (1, 1, [E('{{eval:yH+t*m*m}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{yM}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:yH+t}}', M_SYMETRIQUE, 'Symétrique de M')]),
        (2, 0, [E('{{xM}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{eval:xH+t*u1*u1/u2}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:xH+t*u2}}', M_SYMETRIQUE, 'Symétrique de M')]),
        (2, 1, [E('{{eval:yH-t*u2*u2/u1}}', M_PIED_VERTICAL, 'Pied vertical'),
                E('{{yM}}', M_PIED_HORIZONTAL, 'Pied horizontal'),
                E('{{eval:yH-t*u1}}', M_SYMETRIQUE, 'Symétrique de M')]),
    ],
    # Distance d'un point à une droite
    'f6c423de': [
        (0, 0, [E('{{eval:t*t*S}}', M_SANS_RACINE, 'MH² sans racine'),
                E('{{eval:abs(t)*S/abs(b)}}', M_POINT_VERTICAL, 'Distance à un autre point de d'),
                E('{{eval:abs(t)*S}}', M_SANS_DIVISER, 'Sans diviser par la norme')]),
        (1, 0, [E('{{UU}}', M_SANS_RACINE, 'MH² sans racine'),
                E('\\sqrt{ {{eval:(s*s+1)*UU}} }', M_AUTRE_POINT, 'Distance MA à un point de d'),
                E('{{eval:abs(u1)+abs(u2)}}', M_SOMME_ECARTS, 'Somme des écarts')]),
        (2, 0, [E('{{eval:t*t*UU}}', M_SANS_RACINE, 'AH² sans racine'),
                E('\\sqrt{ {{eval:(s1*s1+t*t)*UU}} }', M_AUTRE_POINT, 'Distance AB à un point de (BC)'),
                E('{{eval:abs(t)*(abs(u1)+abs(u2))}}', M_SOMME_ECARTS, 'Somme des écarts')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur prévue (variables fixées, réponses concrètes)
# ---------------------------------------------------------------------------------------------

def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


F = '\\frac'
V71_0 = {'a': 2, 'b': -3, 'c': 5}
V71_1 = {'a': 2, 'b': -5, 'c': 1, 'k': 3}
V71_2 = {'m': 3, 'p': 2, 'q': 2}
V71_3 = {'u1': 2, 'u2': 3, 't': 2}
V71_5 = {'m': 3, 'p': 2}
V71_6 = {'u1': 2, 'u2': 3}
VE7_0 = {'a': 2, 'b': -3, 'x0': -2, 'y0': 3}
VE7_1 = {'a': 3, 'b': 2, 'x0': 1, 'y0': -1}
VE7_2 = {'m': 2, 'p': -3, 's': 1, 'x0': 1}
V51_0 = {'a': 2, 'b': 3, 'c': 1, 'x0': -1, 'y0': 2}
V51_1 = {'m': 2, 'p': 3, 'j': 1, 'y0': 0}
V51_2 = {'a': 2, 'b': 3, 'xB': 1, 'yB': 0, 'x0': -1, 'y0': 2}
V81_0 = {'xA': 1, 'yA': 3, 'xB': -2, 'yB': -1, 'dx': 3, 'dy': 1}
V81_1 = {'xA': 0, 'yA': 0, 'dx': 2, 'xC': 1, 'yC': 3}
V81_2 = {'xA': 0, 'yA': 0, 'dx': 2, 'dy': 1, 'xB': 1, 'yB': 4}
VC2_0 = {'xI': 1, 'yI': 2, 'h': 2, 'k': 1}
VC2_1 = {'xI': 1, 'yI': 2, 'h': 2, 'k': 1}
VC2_2 = {'xI': -1, 'yI': 1, 'h': 1, 'k': -2}
V9B_0 = {'a': 1, 'b': 2, 'xH': 1, 'yH': 0, 't': 1}
V9B_1 = {'m': 2, 'p': 1, 'xH': 0, 't': 1}
V9B_2 = {'u1': 1, 'u2': 2, 'xA': 0, 'yA': 0, 's': 1, 't': 1}
VF6_0 = {'a': 1, 'b': 2, 'xH': 1, 'yH': 0, 't': 2}
VF6_1 = {'u1': 1, 'u2': 2, 'xA': 0, 'yA': 0, 's': 1, 't': 1}
VF6_2 = {'u1': 1, 'u2': 2, 'xH': 0, 'yH': 0, 's1': -1, 's2': 1, 't': 2}

SPECS = {
    '71d10661': [
        S(0, V71_0, ['(3;2)'], M_DIRECTEUR), S(0, V71_0, ['(-3;-2)'], M_DIRECTEUR), S(0, V71_0, ['(2;3)'], M_SIGNE_Y),
        S(1, V71_1, ['-5'], M_FACTEUR_OUBLIE), S(1, V71_1, ['15'], M_FACTEUR_SIGNE),
        S(1, V71_1, ['-' + F + '{5}{3}'], M_FACTEUR_DIVISE),
        S(2, V71_2, ['6'], M_REDUITE_PLUS_UN), S(2, V71_2, [F + '{2}{3}'], M_REDUITE_DIRECTEUR),
        S(2, V71_2, ['3'], M_FACTEUR_OUBLIE),
        S(3, V71_3, ['4'], M_SIGNE_ORTHO), S(3, V71_3, ['9'], M_COLINEAIRE_DIRECTEUR),
        S(3, V71_3, ['-12'], M_DIVISION_OUBLIEE),
        S(4, V71_0, ['(3;2)'], M_DIRECTEUR), S(4, V71_0, ['(2;3)'], M_SIGNE_Y), S(4, V71_0, ['(2;5)'], M_CONSTANTE),
        S(5, V71_5, ['(3;1)'], M_REDUITE_PLUS_UN), S(5, V71_5, ['(1;3)'], M_REDUITE_DIRECTEUR),
        S(5, V71_5, ['(3;2)'], M_REDUITE_ORDONNEE),
        S(6, V71_6, ['(2;3)'], M_RECOPIE_DIRECTEUR), S(6, V71_6, ['(3;2)'], M_ECHANGE_SANS_SIGNE),
        S(6, V71_6, ['(2;-3)'], M_SIGNE_SANS_ECHANGE),
    ],
    'e710f32f': [
        S(0, VE7_0, ['-3x-2y=0'], M_N_DIRECTEUR), S(0, VE7_0, ['2x-3y-13=0'], M_SIGNE_C),
        S(0, VE7_0, ['2x-3y=0'], M_C_NUL),
        S(1, VE7_1, ['2x-3y-5=0'], M_N_DIRECTEUR), S(1, VE7_1, ['3x+2y+1=0'], M_SIGNE_C),
        S(1, VE7_1, ['3x+2y=0'], M_C_NUL),
        S(2, VE7_2, ['y=-' + F + '{1}{2}x-' + F + '{1}{2}'], M_N_DIRECTEUR), S(2, VE7_2, ['y=-2x+1'], M_PENTE_OPPOSEE),
        S(2, VE7_2, ['y=' + F + '{1}{2}x-' + F + '{3}{2}'], M_PENTE_INVERSE),
    ],
    '518f7f0b': [
        S(0, V51_0, ['2x+3y-4=0'], M_PARALLELE), S(0, V51_0, ['3x+2y-1=0'], M_ECHANGE_NORMAL),
        S(0, V51_0, ['-3x+2y+7=0'], M_SIGNE_CP),
        S(1, V51_1, ['y=2x-4'], M_PARALLELE), S(1, V51_1, ['y=-2x+4'], M_PENTE_MOINS_M),
        S(1, V51_1, ['y=' + F + '{1}{2}x-1'], M_PENTE_INVERSE_SEUL),
        S(1, V51_1, ['y=-' + F + '{1}{2}x+3'], M_ORDONNEE_D),
        S(2, V51_2, ['2x+3y-4=0'], M_PARALLELE), S(2, V51_2, ['3x+2y-1=0'], M_ECHANGE_NORMAL),
        S(2, V51_2, ['-3x+2y+7=0'], M_SIGNE_CP),
    ],
    '81811b59': [
        S(0, V81_0, ['6x+2y+4=0'], M_MEDIATRICE), S(0, V81_0, ['-3x-4y+15=0'], M_MAUVAIS_COTE),
        S(0, V81_0, ['-x+3y+1=0'], M_COTE_LUI_MEME), S(0, V81_0, ['3x+y+6=0'], M_SIGNE_C_HAUTEUR),
        S(1, V81_1, ['y=2x-' + F + '{5}{2}'], M_MEDIATRICE), S(1, V81_1, ['y=-' + F + '{1}{2}x'], M_COTE_LUI_MEME),
        S(1, V81_1, ['y=-2x+5'], M_PENTE_OPPOSEE_HAUTEUR), S(1, V81_1, ['y=2x-1'], M_SIGNE_ORDONNEE),
        S(2, V81_2, ['4x+2y-5=0'], M_MEDIATRICE), S(2, V81_2, ['-x-4y+17=0'], M_MAUVAIS_COTE),
        S(2, V81_2, ['-x+2y=0'], M_COTE_LUI_MEME), S(2, V81_2, ['2x+y+6=0'], M_SIGNE_C_HAUTEUR),
    ],
    'c2add21a': [
        S(0, VC2_0, ['2x+y+1=0'], M_PAR_A), S(0, VC2_0, ['-x+2y-3=0'], M_DROITE_AB),
        S(0, VC2_0, ['x+2y-5=0'], M_NORMAL_ECHANGE),
        S(1, VC2_1, ['y=-2x-1'], M_PAR_A), S(1, VC2_1, ['y=' + F + '{1}{2}x+' + F + '{3}{2}'], M_DROITE_AB),
        S(1, VC2_1, ['y=-' + F + '{1}{2}x+' + F + '{5}{2}'], M_PENTE_INVERSEE_MED),
        S(1, VC2_1, ['y=2x'], M_PENTE_OPPOSEE_MED),
        # A(−2 ; 3), B(0 ; −1), I(−1 ; 1), h = 1, k = −2
        S(2, VC2_2, ['x-2y+8=0'], M_PAR_A), S(2, VC2_2, ['2x+y+1=0'], M_DROITE_AB),
        S(2, VC2_2, ['-2x+y-3=0'], M_NORMAL_ECHANGE),
    ],
    '9bea5ec2': [
        # Les deux cases fausses de la même façon
        S(0, V9B_0, ['2', '-' + F + '{1}{2}'], M_PIED_VERTICAL), S(0, V9B_0, ['-3', '2'], M_PIED_HORIZONTAL),
        S(0, V9B_0, ['0', '-2'], M_SYMETRIQUE),
        S(1, V9B_1, ['2', '5'], M_PIED_VERTICAL), S(1, V9B_1, ['-' + F + '{1}{2}', '0'], M_PIED_HORIZONTAL),
        S(1, V9B_1, ['-2', '2'], M_SYMETRIQUE),
        S(2, V9B_2, ['-1', '-2'], M_PIED_VERTICAL), S(2, V9B_2, [F + '{3}{2}', '3'], M_PIED_HORIZONTAL),
        S(2, V9B_2, ['3', '1'], M_SYMETRIQUE),
    ],
    'f6c423de': [
        S(0, VF6_0, ['20'], M_SANS_RACINE), S(0, VF6_0, ['5'], M_POINT_VERTICAL), S(0, VF6_0, ['10'], M_SANS_DIVISER),
        S(1, VF6_1, ['5'], M_SANS_RACINE), S(1, VF6_1, ['\\sqrt{10}'], M_AUTRE_POINT), S(1, VF6_1, ['3'], M_SOMME_ECARTS),
        S(2, VF6_2, ['20'], M_SANS_RACINE), S(2, VF6_2, ['5'], M_AUTRE_POINT), S(2, VF6_2, ['6'], M_SOMME_ECARTS),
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
