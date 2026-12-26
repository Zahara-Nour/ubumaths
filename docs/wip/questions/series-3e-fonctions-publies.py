"""Ajoute les erreurs prévues (et leurs specs) aux 9 modèles publiés repris dans les séries du
chantier series-3e-fonctions, exportés de la prod dans
scripts/questions/3-series-fonctions-publies/ (`export-question-templates.ts`).

Phase 0 validée par David le 2026-12-13 : docs/wip/series-3e-fonctions-progress.md, groupe G.
Seules les cases que `question:specs` signale sans erreur prévue en reçoivent ; ni les variables
ni les conditions ne changent. Le juge compare la valeur : chaque erreur retenue est fausse pour
TOUS les tirages (vérifié à la main sur les bornes des variables).

Écarts à la phase 0 (l'erreur peut tomber sur la bonne réponse pour certains tirages, donc écartée) :
- d820232a v0 « antécédent au lieu de l'image » (a k + b = k possible) → colonne de l'opposé ;
- 6ad254b4 v2 « abscisse donnée » (pas de condition f(n) ≠ n) → lecture décalée seule ;
- edcc194a v1 « carré oublié » (n + a = 1) et « carré de n seul » → (n + a)² pris pour n² + a² ;
- bd2aa548 v0 et v1 « opérations remontées sans être inversées » (point fixe possible, par ex.
  a = 2, b = 3, s = −3) → opération non inversée sur une seule étape ;
- 87e396e4 v0 « 2 × côté » et « 4 × côté » (k = 2 ou 4) ; 87e396e4 v1 « heure recopiée » ;
- 6f3c6c5f v0 « heure voisine » (deux hauteurs peuvent être égales) → graduation voisine.
- 6f3c6c5f : la phase 0 dit « variations 0 et 2 », mais la 2 a déjà trois erreurs ; c'est la 1
  (abscisse d'un point d'ordonnée donnée, « axe inversé ») que `question:specs` signale.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-3e-fonctions-publies.py scripts/questions/3-series-fonctions-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = [
    ('$f(x)$', '$f\\left( x \\right)$'),
]


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': rw(message)}}


def colonne(var, indice, n, debut=1):
    """Valeur de la colonne `indice` (expression) parmi var1..varn ; 0 hors du tableau."""
    return '+'.join('{0}{1}*(1-min(abs({2}-{1}),1))'.format(var, i, indice)
                    for i in range(debut, n + 1))


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- d820232a : image et antécédent ---------------------------------------------------------------
M_D_VOIS_IMG = ('Tu as lu la colonne voisine : l\'image se lit juste sous le nombre, dans la même'
                ' colonne.')
M_D_OPP = 'Attention au signe : tu as lu la colonne de l\'opposé du nombre.'
M_D_RECOPIE = ('Tu as recopié le nombre de l\'énoncé : son antécédent se lit sur la ligne de $x$,'
               ' dans la même colonne.')
M_D_IMAGE = ('Tu as calculé l\'image de ce nombre : on cherche au contraire le nombre $x$ dont il est'
             ' l\'image. Cherche-le sur la ligne de $f(x)$.')
M_D_VOIS_ANT = ('Tu as lu la colonne voisine : l\'antécédent se lit juste au-dessus de l\'image, dans'
                ' la même colonne.')
M_D_ABS = ('Tu as donné l\'abscisse : l\'image se lit sur l\'axe des ordonnées, à la hauteur du'
           ' point de la courbe.')
M_D_GRAD = ('Lecture décalée d\'une graduation : suis bien la verticale jusqu\'à la courbe, puis'
            ' l\'horizontale jusqu\'à l\'axe des ordonnées.')
M_D_OUBLI_C = 'Il manque un antécédent : la droite horizontale coupe la courbe en deux points.'
M_D_LUI_C = ('Tu as donné le nombre lui-même : ses antécédents sont des abscisses, à lire sur l\'axe'
             ' des abscisses.')
M_D_OUBLI_T = ('Il manque un antécédent : parcours toute la ligne de $f(x)$, ce nombre peut y'
               ' apparaître plusieurs fois.')
M_D_LUI_T = ('Tu as recopié le nombre : ses antécédents se lisent sur la ligne de $x$, au-dessus de'
             ' lui.')
M_D_IMG_T = ('Tu as lu l\'image de ce nombre : on cherche les nombres de la ligne de $x$ dont l\'image'
             ' vaut ce nombre.')
M_D_LIGNE_T = ('Tu as trouvé ce nombre sur la ligne de $x$ : un antécédent se cherche à partir de la'
               ' ligne de $f(x)$.')
M_D_ORD = ('Tu as donné une ordonnée : les antécédents sont des abscisses, à lire sur l\'axe des'
           ' abscisses.')
M_D_DEUX = ('La droite horizontale ne coupe pas la courbe en deux points ici : regarde où elle la'
            ' touche.')
M_D_VIDE = ('La droite horizontale touche la courbe en un point : il compte, l\'ensemble n\'est pas'
            ' vide.')
V_D0 = {'a': 3, 'b': 1, 'k': 2}
V_D2 = {'c': -1, 'p': 1, 'q': 2, 'd': 2}  # n = 3, f(3) = −2
V_D3 = {'c': 1, 'd': 4, 'k': 1, 'p': -2}  # r = 2
V_D5 = {'d': 7, 'w': 0, 'a1': 2, 'a2': -5, 'a3': 6, 'a4': -1, 'a5': 9,
        'b1': 11, 'b2': -3, 'b3': 15, 'b4': 0, 'b5': -12}
V_D6 = {'s': 3, 'a1': 2, 'a2': -5, 'a3': 6, 'a4': -1, 'a5': 9,
        'b1': 11, 'b2': -3, 'b3': 15, 'b4': 0, 'b5': -12}
V_D8 = {'c': 1, 'p': 1, 'q': -2}
LOT['d820232a'] = [
    (0, 0, [e('{{eval:(a)*(k+1)+(b)}}', M_D_VOIS_IMG, 'Colonne de droite'),
            e('{{eval:(a)*(k-1)+(b)}}', M_D_VOIS_IMG, 'Colonne de gauche'),
            e('{{eval:-(a)*(k)+(b)}}', M_D_OPP, 'Colonne de l\'opposé')],
     [s(0, V_D0, '10', M_D_VOIS_IMG, 'v0 colonne de droite'),
      s(0, V_D0, '4', M_D_VOIS_IMG, 'v0 colonne de gauche'),
      s(0, V_D0, '-5', M_D_OPP, 'v0 colonne de l\'opposé')]),
    (1, 0, [e('{{eval:(a)*(k)+(b)}}', M_D_RECOPIE, 'Nombre de l\'énoncé recopié'),
            e('{{eval:(a)*((a)*(k)+(b))+(b)}}', M_D_IMAGE, 'Image au lieu de l\'antécédent'),
            e('{{eval:k+1}}', M_D_VOIS_ANT, 'Colonne de droite'),
            e('{{eval:k-1}}', M_D_VOIS_ANT, 'Colonne de gauche')],
     [s(1, V_D0, '7', M_D_RECOPIE, 'v1 recopié'),
      s(1, V_D0, '22', M_D_IMAGE, 'v1 image de l\'image'),
      s(1, V_D0, '3', M_D_VOIS_ANT, 'v1 colonne de droite'),
      s(1, V_D0, '1', M_D_VOIS_ANT, 'v1 colonne de gauche')]),
    (2, 0, [e('{{n}}', M_D_ABS, 'Abscisse donnée'),
            e('{{eval:(q)+(c)*(d)^2+1}}', M_D_GRAD, 'Graduation au-dessus'),
            e('{{eval:(q)+(c)*(d)^2-1}}', M_D_GRAD, 'Graduation au-dessous')],
     [s(2, V_D2, '3', M_D_ABS, 'v2 abscisse'),
      s(2, V_D2, '-1', M_D_GRAD, 'v2 graduation au-dessus'),
      s(2, V_D2, '-3', M_D_GRAD, 'v2 graduation au-dessous')]),
    (3, 0, [e('\\{ {{p}} \\}', M_D_OUBLI_C, 'Antécédent de droite oublié'),
            e('\\{ {{r}} \\}', M_D_OUBLI_C, 'Antécédent de gauche oublié'),
            e('\\{ {{k}} \\}', M_D_LUI_C, 'Nombre lui-même')],
     [s(3, V_D3, '\\{-2\\}', M_D_OUBLI_C, 'v3 antécédent de droite oublié'),
      s(3, V_D3, '\\{2\\}', M_D_OUBLI_C, 'v3 antécédent de gauche oublié'),
      s(3, V_D3, '\\{1\\}', M_D_LUI_C, 'v3 nombre lui-même')]),
    (5, 0, [e('\\{ {{ra}} \\}', M_D_OUBLI_T, 'Second antécédent oublié'),
            e('\\{ {{rb}} \\}', M_D_OUBLI_T, 'Premier antécédent oublié'),
            e('\\{ {{d}} \\}', M_D_LUI_T, 'Nombre recopié')],
     [s(5, V_D5, '\\{2\\}', M_D_OUBLI_T, 'v5 second oublié'),
      s(5, V_D5, '\\{-1\\}', M_D_OUBLI_T, 'v5 premier oublié'),
      s(5, V_D5, '\\{7\\}', M_D_LUI_T, 'v5 nombre recopié')]),
    (6, 0, [e('\\{ {{fd}} \\}', M_D_IMG_T, 'Image lue au lieu des antécédents'),
            e('\\{ {{d}} \\}', M_D_LIGNE_T, 'Nombre pris sur la ligne de x')],
     [s(6, V_D6, '\\{15\\}', M_D_IMG_T, 'v6 image lue'),
      s(6, V_D6, '\\{6\\}', M_D_LIGNE_T, 'v6 nombre de la ligne de x')]),
    (8, 0, [e('\\{ {{q}} \\}', M_D_ORD, 'Ordonnée donnée'),
            e('\\{ {{eval:p-1}} ; {{eval:p+1}} \\}', M_D_DEUX, 'Deux antécédents inventés'),
            e('\\varnothing', M_D_VIDE, 'Point de contact non compté')],
     [s(8, V_D8, '\\{-2\\}', M_D_ORD, 'v8 ordonnée'),
      s(8, V_D8, '\\{0;2\\}', M_D_DEUX, 'v8 deux antécédents'),
      s(8, V_D8, '\\varnothing', M_D_VIDE, 'v8 ensemble vide')]),
]

# --- 6ad254b4 : formule, tableau de valeurs, courbe ---------------------------------------------------
M_6_SIGNE = ('Garde le signe de $x$ : un nombre positif multiplié par un nombre négatif donne un'
             ' nombre négatif.')
M_6_COLLE = 'Le nombre écrit devant $x$ multiplie $x$ : on ne l\'ajoute pas.'
M_6_PROP = ('Ce n\'est pas une situation de proportionnalité : calcule avec la formule, au lieu de'
            ' multiplier l\'image de $1$.')
M_6_CARRE = ('Le carré d\'un nombre négatif est positif : remplace $x$ par le nombre entre'
             ' parenthèses.')
M_6_2X = '$x^2$ veut dire $x\\times x$, et non $2\\times x$.'
M_6_CONST = 'Le terme constant ne contient pas $x$ : il reste quand $x$ vaut $0$.'
M_6_ZERO = 'Un produit par $0$ vaut $0$ : les termes en $x$ disparaissent quand $x$ vaut $0$.'
V_64 = {'a': 2, 'b': -3, 'c': 1, 'm': 3}
LOT['6ad254b4'] = [
    (0, 0, [e('{{eval:-(a)*(n)+(b)}}', M_6_SIGNE, 'Signe de x oublié'),
            e('{{eval:(a)+(n)+(b)}}', M_6_COLLE, 'ax lu a + x'),
            e('{{eval:(n)*((a)+(b))}}', M_6_PROP, 'Image de 1 multipliée')],
     [s(0, {'a': 3, 'b': 2, 'n': -4}, '14', M_6_SIGNE, 'v0 signe'),
      s(0, {'a': 3, 'b': 2, 'n': -4}, '1', M_6_COLLE, 'v0 ax lu a + x'),
      s(0, {'a': 3, 'b': 2, 'n': -4}, '-20', M_6_PROP, 'v0 proportionnalité')]),
    (1, 0, [e('{{eval:-(n)^2+(c)}}', M_6_CARRE, '(−n)² calculé −n²'),
            e('{{eval:2*(n)+(c)}}', M_6_2X, 'x² calculé 2x')],
     [s(1, {'c': 1, 'n': -3}, '-8', M_6_CARRE, 'v1 carré d\'un négatif'),
      s(1, {'c': 1, 'n': -3}, '-5', M_6_2X, 'v1 x² pris pour 2x')]),
    (2, 0, [e('{{eval:(q)+(c)*(d)^2+1}}', M_D_GRAD, 'Graduation au-dessus'),
            e('{{eval:(q)+(c)*(d)^2-1}}', M_D_GRAD, 'Graduation au-dessous')],
     [s(2, V_D2, '-1', M_D_GRAD, 'v2 graduation au-dessus'),
      s(2, V_D2, '-3', M_D_GRAD, 'v2 graduation au-dessous')]),
    (4, 1, [e('0', M_6_CONST, 'Terme constant annulé'),
            e('{{eval:(b)+(c)}}', M_6_ZERO, 'b × 0 lu b'),
            e('{{eval:(a)+(c)}}', M_6_ZERO, 'a × 0² lu a')],
     [s(4, V_64, ['28', '0', '10'], M_6_CONST, 'v4 terme constant annulé'),
      s(4, V_64, ['28', '-2', '10'], M_6_ZERO, 'v4 b × 0 lu b'),
      s(4, V_64, ['28', '3', '10'], M_6_ZERO, 'v4 a × 0² lu a')]),
]

# --- 0a470416 : bloc personnalisé -----------------------------------------------------------------------
M_0_TROP = ('Le dernier ajout se fait après le dernier carré : il ne change aucun carré dessiné.')
M_0_MOINS = ('Tu as compté un ajout de moins : le côté augmente entre deux carrés successifs, à'
             ' chaque tour sauf après le dernier.')
M_0_PREMIER = ('Tu as donné le côté du premier carré, le plus petit : le côté augmente à chaque'
               ' tour.')
M_0_N_TROP = ('Tu as compté un carré de trop : le test a lieu avant chaque tour, la boucle s\'arrête'
              ' dès que le côté dépasse la limite.')
M_0_N_MOINS = 'Tu as compté un carré de moins : le premier carré, de côté de départ, compte aussi.'
M_0_COTES = 'Tu as ajouté les côtés : chaque carré a quatre côtés.'
M_0_UN = 'Tu n\'as compté qu\'un seul carré : le stylo trace les deux.'
M_0_ANGLE = '$a$ est une longueur, pas un angle : regarde l\'instruction « avancer ».'
M_0_COTE = 'Les quatre côtés d\'un losange ont la même longueur.'
V_00 = {'a': 20, 'k': 10, 'n': 4}
V_01 = {'a': 20, 'k': 10, 's': 75}
V_02 = {'a': 30, 'b': 50}
V_03 = {'t': 60, 'kc': 4}
LOT['0a470416'] = [
    (0, 0, [e('{{eval:a+n*k}}', M_0_TROP, 'Dernier ajout compté'),
            e('{{eval:a+(n-2)*k}}', M_0_MOINS, 'Un ajout de moins'),
            e('{{a}}', M_0_PREMIER, 'Premier carré')],
     [s(0, V_00, '60', M_0_TROP, 'v0 dernier ajout compté'),
      s(0, V_00, '40', M_0_MOINS, 'v0 un ajout de moins'),
      s(0, V_00, '20', M_0_PREMIER, 'v0 premier carré')]),
    (1, 0, [e('{{eval:floor((s-a)/k)+2}}', M_0_N_TROP, 'Un carré de trop'),
            e('{{eval:floor((s-a)/k)}}', M_0_N_MOINS, 'Un carré de moins')],
     [s(1, V_01, '7', M_0_N_TROP, 'v1 un carré de trop'),
      s(1, V_01, '5', M_0_N_MOINS, 'v1 un carré de moins')]),
    (2, 0, [e('{{eval:a+b}}', M_0_COTES, 'Côtés seuls'),
            e('{{eval:4*a}}', M_0_UN, 'Premier carré seul'),
            e('{{eval:4*b}}', M_0_UN, 'Second carré seul')],
     [s(2, V_02, '80', M_0_COTES, 'v2 côtés seuls'),
      s(2, V_02, '120', M_0_UN, 'v2 premier carré seul'),
      s(2, V_02, '200', M_0_UN, 'v2 second carré seul')]),
    (3, 0, [e('{{eval:180-t}}', M_0_ANGLE, 'Angle au lieu de la longueur'),
            e('{{eval:2*c}}', M_0_COTE, 'Côté doublé'),
            e('{{eval:c/2}}', M_0_COTE, 'Côté divisé par deux')],
     [s(3, V_03, ['120', '120'], M_0_ANGLE, 'v3 angle au lieu de la longueur'),
      s(3, V_03, ['80', '120'], M_0_COTE, 'v3 côté doublé'),
      s(3, V_03, ['20', '120'], M_0_COTE, 'v3 côté divisé par deux')]),
]

# --- cb545bd7 : produire une formule ----------------------------------------------------------------
M_C_PEC = ('La prise en charge se paie une seule fois : elle n\'est pas multipliée par le nombre'
           ' de kilomètres.')
M_C_OUBLI = 'Tu as oublié la prise en charge, payée une fois au départ.'
M_C_AJOUT = ('Le prix par kilomètre se multiplie par le nombre de kilomètres : on ne l\'ajoute'
             ' pas.')
M_C_SOMME = ('Tu as ajouté les deux dimensions : l\'aire d\'un rectangle est le produit de sa'
             ' longueur par sa largeur.')
M_C_PERI = 'Tu as calculé le périmètre : l\'aire est le produit de la longueur par la largeur.'
M_C_DEV = 'Développe en entier : $x$ multiplie chacun des deux termes de la longueur.'
M_C_SIGNE = 'Le réservoir se vide : le volume diminue avec le temps, on soustrait.'
M_C_ECOULE = 'Tu as calculé le volume écoulé : on demande le volume qui reste.'
M_C_ROLES = ('Le volume de départ ne dépend pas de $t$ : c\'est le volume écoulé qui est'
             ' proportionnel au temps.')
LOT['cb545bd7'] = [
    (0, 0, [e('{{eval:a+b}}d', M_C_PEC, 'Prise en charge multipliée'),
            e('{{a}}d', M_C_OUBLI, 'Prise en charge oubliée'),
            e('{{eval:a+b}}+d', M_C_AJOUT, 'Prix au kilomètre ajouté')],
     [s(0, {'a': 2, 'b': 4}, '6d', M_C_PEC, 'v0 prise en charge multipliée'),
      s(0, {'a': 2, 'b': 4}, '2d', M_C_OUBLI, 'v0 prise en charge oubliée'),
      s(0, {'a': 2, 'b': 4}, '6+d', M_C_AJOUT, 'v0 prix au kilomètre ajouté')]),
    (1, 0, [e('x+(x+{{a}})', M_C_SOMME, 'Aire écrite en somme'),
            e('2(x+x+{{a}})', M_C_PERI, 'Périmètre'),
            e('x^2+{{a}}', M_C_DEV, 'Développement incomplet')],
     [s(1, {'a': 3}, 'x+x+3', M_C_SOMME, 'v1 aire en somme'),
      s(1, {'a': 3}, '4x+6', M_C_PERI, 'v1 périmètre'),
      s(1, {'a': 3}, 'x^2+3', M_C_DEV, 'v1 développement incomplet')]),
    (3, 0, [e('{{v}}+{{a}}t', M_C_SIGNE, 'Signe du débit'),
            e('{{a}}t', M_C_ECOULE, 'Volume écoulé'),
            e('{{v}}t-{{a}}', M_C_ROLES, 'Rôles échangés')],
     [s(3, {'a': 4, 'k': 12}, '120+4t', M_C_SIGNE, 'v3 signe du débit'),
      s(3, {'a': 4, 'k': 12}, '4t', M_C_ECOULE, 'v3 volume écoulé'),
      s(3, {'a': 4, 'k': 12}, '120t-4', M_C_ROLES, 'v3 rôles échangés')]),
]

# --- e678f1d0 : formule, tableau et graphique -----------------------------------------------------
M_E_PROP = ('Le prix n\'est pas proportionnel à la durée : la part fixe est comprise dans le prix'
            ' d\'une heure, elle ne se multiplie pas.')
M_E_FIXE = 'Tu as oublié la part fixe, ajoutée une seule fois.'
M_E_PRIO = ('La multiplication passe avant l\'addition : on multiplie le nombre d\'heures par le'
            ' prix horaire, puis on ajoute la part fixe.')
M_E_DEPART = 'Tu as lu le volume au départ : lis le volume au temps demandé.'
M_E_TEMPS = 'Tu as recopié le temps : le volume se lit sur l\'axe vertical.'
V_E0 = {'a': 4, 'b': 2, 'h1': 3, 'h2': 6}
V_E1 = {'a': 2, 'b': 1, 'k': 3}


def erreurs_e678(h):
    return [e('{{eval:(a+b)*' + h + '}}', M_E_PROP, 'Prix d\'une heure multiplié'),
            e('{{eval:a*' + h + '}}', M_E_FIXE, 'Part fixe oubliée'),
            e('{{eval:a*(' + h + '+b)}}', M_E_PRIO, 'Priorités')]


LOT['e678f1d0'] = [
    (0, 0, erreurs_e678('h1'),
     [s(0, V_E0, ['18', '26'], M_E_PROP, 'v0 case 1 proportionnalité'),
      s(0, V_E0, ['12', '26'], M_E_FIXE, 'v0 case 1 part fixe'),
      s(0, V_E0, ['20', '26'], M_E_PRIO, 'v0 case 1 priorités')]),
    (0, 1, erreurs_e678('h2'),
     [s(0, V_E0, ['14', '36'], M_E_PROP, 'v0 case 2 proportionnalité'),
      s(0, V_E0, ['14', '24'], M_E_FIXE, 'v0 case 2 part fixe'),
      s(0, V_E0, ['14', '32'], M_E_PRIO, 'v0 case 2 priorités')]),
    (1, 0, [e('{{b}}', M_E_DEPART, 'Ordonnée de départ'),
            e('{{k}}', M_E_TEMPS, 'Temps recopié'),
            e('{{eval:a*k+b+1}}', M_D_GRAD, 'Graduation au-dessus'),
            e('{{eval:a*k+b-1}}', M_D_GRAD, 'Graduation au-dessous')],
     [s(1, V_E1, '1', M_E_DEPART, 'v1 ordonnée de départ'),
      s(1, V_E1, '3', M_E_TEMPS, 'v1 temps recopié'),
      s(1, V_E1, '8', M_D_GRAD, 'v1 graduation au-dessus'),
      s(1, V_E1, '6', M_D_GRAD, 'v1 graduation au-dessous')]),
]

# --- edcc194a : appliquer un programme de calcul ---------------------------------------------------
M_ED_TOUT = ('La dernière étape porte sur tout le résultat : on ajoute d\'abord, puis on multiplie'
             ' le tout.')
M_ED_ORDRE = 'Respecte l\'ordre des étapes : on multiplie d\'abord, puis on ajoute.'
M_ED_SAUT = 'Tu as sauté une étape : n\'oublie pas d\'ajouter.'
M_ED_SOMME = ('Le carré d\'une somme n\'est pas la somme des carrés : calcule d\'abord la somme,'
              ' puis élève-la au carré.')
M_ED_NEG = 'Un carré n\'est jamais négatif : le carré d\'un nombre négatif est positif.'
M_ED_FIN = 'La dernière étape soustrait : on enlève ce nombre, on ne l\'ajoute pas.'
V_ED0 = {'a': 4, 'b': 5, 'c': 2, 'n': -3}
V_ED1 = {'a': 2, 'b': 4, 'n': -5}
LOT['edcc194a'] = [
    (0, 0, [e('{{eval:c*a*n+b}}', M_ED_TOUT, 'Dernière multiplication sur un seul terme'),
            e('{{eval:a*c*(n+b)}}', M_ED_ORDRE, 'Ajout avant la multiplication'),
            e('{{eval:c*a*n}}', M_ED_SAUT, 'Ajout oublié')],
     [s(0, V_ED0, '-19', M_ED_TOUT, 'v0 priorités'),
      s(0, V_ED0, '16', M_ED_ORDRE, 'v0 ordre des étapes'),
      s(0, V_ED0, '-24', M_ED_SAUT, 'v0 ajout oublié')]),
    (1, 0, [e('{{eval:n^2+a^2-b}}', M_ED_SOMME, '(n + a)² pris pour n² + a²'),
            e('{{eval:-(n+a)^2-b}}', M_ED_NEG, 'Carré négatif'),
            e('{{eval:(n+a)^2+b}}', M_ED_FIN, 'Ajouté au lieu de soustrait')],
     [s(1, V_ED1, '25', M_ED_SOMME, 'v1 somme des carrés'),
      s(1, V_ED1, '-13', M_ED_NEG, 'v1 carré négatif'),
      s(1, V_ED1, '13', M_ED_FIN, 'v1 ajouté')]),
]

# --- bd2aa548 : remonter un programme de calcul ----------------------------------------------------
M_BD_ORDRE = ('Pour remonter un programme, on défait les étapes dans l\'ordre inverse : la dernière'
              ' d\'abord.')
M_BD_DIV = 'Tu as oublié de défaire la multiplication.'
M_BD_AJOUT = 'Pour défaire « ajouter », on soustrait.'
M_BD_PREM = 'Tu as oublié de défaire la première étape, « ajouter ».'
M_BD_SOUS = 'Pour défaire « soustraire », on ajoute.'
V_BD0 = {'a': 3, 'b': 6, 's': 4}           # r = 18
V_BD1 = {'a': 2, 'b': 2, 'c': 4, 's': 3}   # r = 6
LOT['bd2aa548'] = [
    (0, 0, [e('{{eval:r/a-b}}', M_BD_ORDRE, 'Étapes défaites dans l\'ordre'),
            e('{{eval:r-b}}', M_BD_DIV, 'Division oubliée'),
            e('{{eval:(r+b)/a}}', M_BD_AJOUT, 'Ajout non inversé')],
     [s(0, V_BD0, '0', M_BD_ORDRE, 'v0 ordre gardé'),
      s(0, V_BD0, '12', M_BD_DIV, 'v0 division oubliée'),
      s(0, V_BD0, '8', M_BD_AJOUT, 'v0 ajout non inversé')]),
    (1, 0, [e('{{eval:(r-a)/b+c}}', M_BD_ORDRE, 'Étapes défaites dans l\'ordre'),
            e('{{eval:(r+c)/b}}', M_BD_PREM, 'Première étape non défaite'),
            e('{{eval:(r-c)/b-a}}', M_BD_SOUS, 'Soustraction non inversée')],
     [s(1, V_BD1, '6', M_BD_ORDRE, 'v1 ordre gardé'),
      s(1, V_BD1, '5', M_BD_PREM, 'v1 première étape'),
      s(1, V_BD1, '-1', M_BD_SOUS, 'v1 soustraction non inversée')]),
]

# --- 87e396e4 : lire un tableau de valeurs ---------------------------------------------------------
M_87_VOIS_A = 'Tu as lu la colonne voisine : l\'aire se lit juste sous la longueur du côté.'
M_87_COTE = 'Tu as recopié le côté : l\'aire se lit sur la ligne du dessous.'
M_87_VOIS_T = 'Tu as lu la colonne voisine : la température se lit juste sous l\'heure demandée.'
M_87_PRIX = 'Tu as recopié le prix : la distance se lit sur la ligne du dessus.'
M_87_VOIS_D = 'Tu as lu la colonne voisine : la distance se lit juste au-dessus du prix.'
V_871 = {'k': 4, 't1': 4, 't2': 6, 't3': 9, 't4': 11, 't5': 14, 't6': 15, 't7': 17}
V_872 = {'a': 2, 'b': 5, 'k': 4}
LOT['87e396e4'] = [
    (0, 0, [e('{{eval:(k-1)^2}}', M_87_VOIS_A, 'Colonne de gauche'),
            e('{{eval:(k+1)^2}}', M_87_VOIS_A, 'Colonne de droite'),
            e('{{k}}', M_87_COTE, 'Côté recopié')],
     [s(0, {'k': 5}, '16', M_87_VOIS_A, 'v0 colonne de gauche'),
      s(0, {'k': 5}, '36', M_87_VOIS_A, 'v0 colonne de droite'),
      s(0, {'k': 5}, '5', M_87_COTE, 'v0 côté recopié')]),
    (1, 0, [e('{{eval:' + colonne('t', 'k-1', 7) + '}}', M_87_VOIS_T, 'Colonne de gauche'),
            e('{{eval:' + colonne('t', 'k+1', 7) + '}}', M_87_VOIS_T, 'Colonne de droite')],
     [s(1, V_871, '9', M_87_VOIS_T, 'v1 colonne de gauche'),
      s(1, V_871, '14', M_87_VOIS_T, 'v1 colonne de droite')]),
    (2, 0, [e('{{v}}', M_87_PRIX, 'Prix recopié'),
            e('{{eval:k-1}}', M_87_VOIS_D, 'Colonne de gauche'),
            e('{{eval:k+1}}', M_87_VOIS_D, 'Colonne de droite')],
     [s(2, V_872, '13', M_87_PRIX, 'v2 prix recopié'),
      s(2, V_872, '3', M_87_VOIS_D, 'v2 colonne de gauche'),
      s(2, V_872, '5', M_87_VOIS_D, 'v2 colonne de droite')]),
]

# --- 6f3c6c5f : lire un graphique cartésien ---------------------------------------------------------
M_6F_TEMPS = 'Tu as recopié le temps : la hauteur se lit sur l\'axe vertical.'
M_6F_GRAD_Y = ('Lecture décalée d\'une graduation : suis la verticale jusqu\'au point, puis'
               ' l\'horizontale jusqu\'à l\'axe vertical.')
M_6F_ORD = 'Tu as donné l\'ordonnée : l\'abscisse se lit sur l\'axe horizontal.'
M_6F_GRAD_X = ('Lecture décalée d\'une graduation : descends bien à la verticale du point jusqu\'à'
               ' l\'axe horizontal.')
V_6F0 = {'k': 3, 'y0': 2, 'y1': 5, 'y2': 7, 'y3': 8, 'y4': 6, 'y5': 9, 'y6': 11}
V_6F1 = {'k': 5, 'y1': 3, 'y2': 8, 'y3': 5, 'y4': 1, 'y5': 9, 'y6': 6}
LOT['6f3c6c5f'] = [
    (0, 0, [e('{{k}}', M_6F_TEMPS, 'Temps recopié'),
            e('{{eval:v+1}}', M_6F_GRAD_Y, 'Graduation au-dessus'),
            e('{{eval:v-1}}', M_6F_GRAD_Y, 'Graduation au-dessous')],
     [s(0, V_6F0, '3', M_6F_TEMPS, 'v0 temps recopié'),
      s(0, V_6F0, '9', M_6F_GRAD_Y, 'v0 graduation au-dessus'),
      s(0, V_6F0, '7', M_6F_GRAD_Y, 'v0 graduation au-dessous')]),
    (1, 0, [e('{{v}}', M_6F_ORD, 'Ordonnée donnée'),
            e('{{eval:k+1}}', M_6F_GRAD_X, 'Graduation à droite'),
            e('{{eval:k-1}}', M_6F_GRAD_X, 'Graduation à gauche')],
     [s(1, V_6F1, '9', M_6F_ORD, 'v1 ordonnée donnée'),
      s(1, V_6F1, '6', M_6F_GRAD_X, 'v1 graduation à droite'),
      s(1, V_6F1, '4', M_6F_GRAD_X, 'v1 graduation à gauche')]),
]


def appliquer(id8, travaux):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    specs = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    for vi, ci, erreurs, nouvelles in travaux:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
        specs += nouvelles
    m['testSpecs'] = specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
