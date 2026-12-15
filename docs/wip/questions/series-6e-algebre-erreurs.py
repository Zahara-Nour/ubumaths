"""Ajoute les erreurs prévues à 12 modèles publiés, repris dans les séries du chapitre « Trouver le nombre caché :
schémas en barre et motifs » (6e) et dans sa Préparation.

Chantier series-6e-algebre, section « Lot des modèles : phase 0 », partie C, du journal, validée par David le
2026-12-15 ; liste : `ERREURS_A_ECRIRE` de `series-6e-algebre-composition.py`. Source : l'instantané de prod
`scripts/questions/6e-series-algebre-publies/` (export du 2026-12-15) ; sortie :
`scripts/questions/6e-series-algebre-erreurs/`, lot `algebre-erreurs-6` de `scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases visées (« aucune erreur prévue » des variations listées) et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la suite). Rien d'autre :
`controler()` relit sortie et instantané et le vérifie.

Règle dure : aucune erreur n'égale la bonne réponse sur un tirage. `verifier()` énumère TOUS les tirages de
chaque variation (plages finies, conditions du modèle) et compare, en valeur exacte, la bonne réponse du modèle et
chaque erreur ; une coïncidence arrête le script. Seule exception : une erreur écrite `{{if:condition|erreur|juste}}`,
dont la branche « sinon » est la bonne réponse (ignorée par le rejeu, comme dans series-6e-cercle-erreurs.py) ;
`verifier()` contrôle alors que la branche « alors » ne coïncide jamais et que la branche « sinon » est exactement
la bonne réponse. Les conditions servent aussi à ne garder qu'un quotient entier (ou au centième, prix en euros) :
une division qui ne tombe pas juste n'est pas l'erreur d'un élève.

Erreurs de la liste remplacées ou gardées sous condition :
- d79ea0bc v1 (Léa) : « total ÷ n » n'a pas de sens pour Léa → Léa = total − total ÷ n (Tom trouvé par
  total ÷ n) ; v2 (Tom) : l'écart pris pour Tom égale Tom pour n = 2 → sous `n>2` ; v2 (Léa) : écart doublé,
  sous `n>2` (égal pour n = 2).
- 399342ff (grand morceau, Nina) : total − écart égale la bonne réponse quand l'écart vaut le petit → sous `p>d`.
- e97ca3dd (argent) : T ÷ 3 égale l'argent quand les deux écarts sont égaux (v1) ou quand u = v (v2) → sous
  `u!=v` ; les écarts « retirés tous deux » ne valent pas pour l'argent seul en v1 : erreur « pas partagé en
  trois » à la place de l'inversion or/bronze (l'argent ne bouge pas).
- 4c967bde v1 (cahier) : « cahier = total 2 − différence » est la même valeur que « différence prise pour un
  stylo » → remplacée par l'inversion des prix.
- 39bafe0e v2 (ce qu'on ajoute) : les erreurs de l'étape lointaine n'y ont pas de sens → étape 1 recopiée (sous
  `c>0`, égale sinon), colonnes comptées, ajout sur deux étapes ; v4 : N ÷ ajout (colonnes) sous `c>0`.
- a8ec4c14 v3 : « distance ÷ pas arrondi » est la bonne réponse (la division tombe juste) → le pas d'un passage
  recopié, sous `c!=n` (égal pour 10 pas et 10 répétitions).
- d962df2c v2 : « s ÷ n » lu comme le premier total partagé entre les carrés ; différence des totaux pour □ sous
  `n>2` (égale pour n = 2), pour △ sous `(n-1)*s!=t`.
- b47f2699 v1 : « décalage d'un terme » donne la même valeur que « ajout doublé » sur le 6e nombre → remplacé par
  « ajouter un au lieu de l'écart ».

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-6e-algebre-erreurs.py
"""
import copy
import functools
import itertools
import json
import os
import re
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-algebre-publies'
SORTIE = 'scripts/questions/6e-series-algebre-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def si(condition, erreur, juste):
    """Erreur gardée sous condition ; sinon la bonne réponse, ignorée par le rejeu."""
    assert '||' not in condition
    return '{{if:' + condition + '|' + erreur + '|' + juste + '}}'


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule, espace des milliers)."""
    x = F(x)
    signe = '-' if x < 0 else ''
    x = abs(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, f"non décimal : {x}"
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    if len(ent) >= 4:
        ent = f'{int(ent):,}'.replace(',', ' ')
    dec = dec.rstrip('0')
    return signe + ent + ('{,}' + dec if dec else '')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# d79ea0bc : Léa a n fois plus de timbres que Tom
M_NF_TOTAL_N = ('Tu as partagé le total par le nombre de fois : le schéma compte aussi la part de Tom. Partage le'
                ' total entre toutes les parts égales.')
M_NF_TOTAL_N_LEA = ('Tu as trouvé la part de Tom en partageant le total par le nombre de fois : le schéma compte'
                    ' aussi la part de Tom, partage le total entre toutes les parts égales.')
M_NF_DEUX = ('Tu as partagé le total en deux : Léa et Tom n\'ont pas autant de timbres. Compte les parts égales'
             ' du schéma.')
M_NF_TOM_LEA = 'Tu as donné le nombre de timbres de Léa : Tom en a moins, une seule part du schéma.'
M_NF_LEA_TOM = 'Tu as donné le nombre de timbres de Tom : Léa en a plusieurs fois plus, toutes ses parts ensemble.'
M_NF_ECART_N = ('Tu as partagé l\'écart par le nombre de fois : l\'écart, ce sont les parts que Léa a en plus de'
                ' Tom, une de moins que le nombre de fois.')
M_NF_ECART_TOM = ('Tu as pris l\'écart pour le nombre de timbres de Tom : l\'écart, ce sont les parts que Léa a en'
                  ' plus, partage-le entre elles.')
M_NF_ECART_TOTAL = ('Tu as partagé l\'écart comme si c\'était le total : l\'écart ne compte que les parts que Léa'
                    ' a en plus de Tom.')
M_NF_ECART_LEA = 'Tu as donné l\'écart : c\'est ce que Léa a de plus que Tom, il faut y ajouter la part de Tom.'
M_NF_ECART_DOUBLE = ('Tu as pris l\'écart pour la part de Tom, puis tu l\'as ajouté : l\'écart n\'est pas la part'
                     ' de Tom, ce sont les parts que Léa a en plus.')

# 2af325bb : parts égales et un reste
M_PR_CAHIER_DIV = ('Tu as partagé tout le prix sans retirer d\'abord celui de la règle : enlève-le, puis partage'
                   ' le reste entre les cahiers.')
M_PR_CAHIER_AJOUT = ('Tu as ajouté le prix de la règle au lieu de le retirer : enlève-le du total, puis partage'
                     ' entre les cahiers.')
M_PR_CAHIER_RESTE = ('Tu as bien retiré le prix de la règle : ce qui reste est le prix de tous les cahiers,'
                     ' partage-le entre eux.')
M_PR_BILLE_DIV = ('Tu as partagé toutes les billes sans retirer d\'abord celles en vrac : enlève-les, puis partage'
                  ' le reste entre les paquets.')
M_PR_BILLE_AJOUT = ('Tu as ajouté les billes en vrac au lieu de les retirer : enlève-les du total, puis partage'
                    ' entre les paquets.')
M_PR_BILLE_RESTE = ('Tu as bien retiré les billes en vrac : ce qui reste est rangé dans tous les paquets,'
                    ' partage-le entre eux.')

# 399342ff : somme et différence
M_SD_CARTES_DEUX = ('Tu as partagé le total en deux parts égales : Nina a plus de cartes que Hugo. Retire d\'abord'
                    ' l\'écart, puis partage en deux.')
M_SD_CARTES_AJOUT = ('Tu as ajouté l\'écart avant de partager : c\'est la part de Nina. Pour Hugo, retire l\'écart'
                     ' du total, puis partage en deux.')
M_SD_CARTES_RESTE = ('Tu as retiré l\'écart : ce qui reste fait deux parts égales, partage-le encore en deux.')
M_SD_CARTES_OUBLI = 'Tu as donné la part de Hugo : Nina a l\'écart en plus.'
M_SD_CARTES_RESTE_G = ('Tu as retiré l\'écart sans partager en deux : ce reste fait deux parts égales, et Nina a'
                       ' une part plus l\'écart.')
M_SD_RUBAN_DEUX = ('Tu as coupé le ruban en deux morceaux égaux : le grand est plus long que le petit. Retire'
                   ' d\'abord l\'écart, puis partage en deux.')
M_SD_RUBAN_AJOUT = ('Tu as ajouté l\'écart avant de partager : c\'est le grand morceau. Pour le petit, retire'
                    ' l\'écart du total, puis partage en deux.')
M_SD_RUBAN_RESTE = 'Tu as retiré l\'écart : ce qui reste fait deux longueurs égales, partage-le encore en deux.'
M_SD_RUBAN_OUBLI = 'Tu as donné le petit morceau : le grand mesure l\'écart en plus.'
M_SD_RUBAN_RESTE_G = ('Tu as retiré l\'écart sans partager en deux : ce reste fait deux longueurs égales, et le'
                      ' grand morceau mesure une longueur plus l\'écart.')

# e97ca3dd : trois primes
M_TP_TROIS = ('Tu as partagé le total en trois parts égales, mais les trois primes ne sont pas égales : ramène'
              ' d\'abord les trois barres à la même longueur, puis partage.')
M_TP_RETIRES = ('Tu as retiré les deux écarts du total : la prime de bronze a un écart en moins, il faut l\'ajouter'
                ' au total, pas le retirer.')
M_TP_INVERSE = 'Tu as échangé l\'or et le bronze : l\'or est la plus grande prime, le bronze la plus petite.'
M_TP_PARTAGE = ('Tu as bien ramené les trois barres à la même longueur : ce total fait trois parts égales,'
                ' partage-le encore en trois.')
M_TP_UNE_FOIS = ('Tu n\'as retiré qu\'une fois l\'écart entre l\'argent et le bronze : il est dans la barre de'
                 ' l\'argent et dans celle de l\'or, retire-le deux fois.')

# 4c967bde : deux achats
M_DA_STYLO_TOUS = ('Tu as partagé le prix du premier achat entre tous les objets : un stylo et un cahier n\'ont pas'
                   ' le même prix. Compare plutôt les deux achats.')
M_DA_STYLO_DIFF = ('La différence entre les deux achats est le prix de deux stylos, pas d\'un seul : partage-la en'
                   ' deux.')
M_DA_STYLO_INV = 'Tu as échangé les deux prix : un stylo coûte moins cher qu\'un cahier.'
M_DA_CAHIER_DIFF = ('Tu as pris la différence des deux achats pour le prix d\'un stylo : c\'est le prix de deux'
                    ' stylos. Trouve d\'abord le prix d\'un stylo, puis retire-le du deuxième achat.')
M_DA_ANANAS_TOUS = ('Tu as partagé le prix du premier achat entre tous les fruits : un ananas et une pastèque'
                    ' n\'ont pas le même prix.')
M_DA_ANANAS_DIFF = ('Tu as soustrait les deux achats tels quels : ils n\'ont pas le même nombre de pastèques. Prends'
                    ' d\'abord la moitié du deuxième achat : un ananas et une pastèque.')
M_DA_ANANAS_INV = 'Tu as échangé les deux prix : un ananas coûte moins cher qu\'une pastèque.'
M_DA_PASTEQUE_TOUS = ('Tu as partagé le prix du deuxième achat entre tous les fruits : un ananas et une pastèque'
                      ' n\'ont pas le même prix.')
M_DA_PASTEQUE_MOITIE = ('La moitié du deuxième achat est le prix d\'un ananas et d\'une pastèque ensemble : retire'
                        ' encore le prix d\'un ananas.')

# 39bafe0e et 37dd213b : motifs
M_MO_CARRE_TROIS = ('Tu as compté trois allumettes par carré : le premier carré en a quatre, puis chaque carré en'
                    ' ajoute trois.')
M_MO_CARRE_QUATRE = ('Tu as compté quatre allumettes par carré : les carrés accolés partagent un côté, chaque'
                     ' nouveau carré n\'en ajoute que trois.')
M_MO_UNE_DE_TROP = ('Tu as ajouté une fois de trop : de l\'étape 1 à l\'étape demandée, on ajoute une fois de moins'
                    ' que le numéro de l\'étape.')
M_MO_TRI_DEUX = ('Tu as compté deux allumettes par triangle : le premier triangle en a trois, puis chaque triangle'
                 ' en ajoute deux.')
M_MO_TRI_TROIS = ('Tu as compté trois allumettes par triangle : les triangles accolés partagent un côté, chaque'
                  ' nouveau triangle n\'en ajoute que deux.')
M_MO_ETAPE1 = ('Tu as donné le nombre de jetons de l\'étape 1 : on demande combien on en ajoute d\'une étape à la'
               ' suivante.')
M_MO_COLONNE = 'Tu as compté les colonnes ajoutées : on demande le nombre de jetons, compte ceux d\'une colonne.'
M_MO_DEUX_ETAPES = ('Tu as compté ce qu\'on ajoute de l\'étape 1 à l\'étape 3 : cela fait deux étapes, on demande'
                    ' d\'une étape à la suivante.')
M_MO_COLONNES = ('Tu as trouvé le nombre de colonnes, pas le numéro de l\'étape : l\'étape 1 a déjà plusieurs'
                 ' colonnes.')
M_MO_PLUS_UN = ('Tu as compté les colonnes ajoutées depuis l\'étape 1 : ajoute un pour avoir le numéro de'
                ' l\'étape.')
M_MO_PAS_DIVISE = ('Tu as retiré les jetons de l\'étape 1 : ce qui reste est fait de colonnes ajoutées, divise par'
                   ' le nombre de jetons d\'une colonne, puis ajoute un.')
M_MO_PLUS_QUATRE = ('Tu as ajouté quatre allumettes à chaque étape : un nouveau carré partage un côté avec le'
                    ' précédent, il n\'en ajoute que trois.')
M_MO_PLUS_1 = 'Tu as ajouté une allumette à chaque étape : on ajoute un carré, donc trois allumettes.'

# a8ec4c14 : nombre de répétitions
M_RE_MOINS = ('Tu as soustrait le nombre de pas d\'un passage : on cherche combien de fois il tient dans le total,'
              ' c\'est une division.')
M_RE_FOIS = 'Tu as multiplié le total par le nombre de pas d\'un passage : il faut le diviser.'
M_RE_PAS = 'Tu as recopié le nombre de pas d\'un passage : on demande combien de fois il faut le répéter.'

# c4011427 : le nombre choisi
M_NC_DIV = ('Tu as divisé sans retirer d\'abord le nombre ajouté : enlève-le, puis partage entre les parts'
            ' égales.')
M_NC_AJOUT = ('Tu as ajouté le nombre au lieu de le retirer : Mia l\'a ajouté, il faut l\'enlever avant de'
              ' partager.')
M_NC_RESTE = ('Tu as bien retiré le nombre ajouté : ce qui reste fait plusieurs parts égales, partage-le.')
M_NC_TOTAL_K = ('Tu as partagé le total par le nombre de fois : il y a aussi la part de Léo, partage le total entre'
                ' toutes les parts du schéma.')
M_NC_TOTAL_K_ZOE = ('Tu as trouvé la part de Léo en partageant le total par le nombre de fois : il y a aussi la'
                    ' part de Léo, partage le total entre toutes les parts du schéma.')
M_NC_DEUX = ('Tu as partagé le total en deux : Zoé a plus de billes que Léo, compte les parts égales du'
             ' schéma.')
M_NC_PEU = ('Tu as partagé le total entre trop peu de parts : compte toutes les parts du schéma, celle de Léo et'
            ' celles de Zoé.')
M_NC_ZOE_LEO = 'Tu as donné le nombre de billes de Léo : Zoé en a plusieurs fois plus, toutes ses parts ensemble.'

# b28c7f78 : balance
M_BA_DIV = ('Tu as partagé la masse de droite sans retirer d\'abord la masse posée avec les billes : enlève-la,'
            ' puis partage entre les billes.')
M_BA_AJOUT = ('Tu as ajouté la masse de gauche au lieu de la retirer : enlève-la des deux côtés, puis partage'
              ' entre les billes.')
M_BA_RESTE = ('Tu as bien retiré la masse de gauche : ce qui reste est la masse de toutes les billes, partage-la'
              ' entre elles.')

# d962df2c : symboles
M_SY_DIFF_CARRE = ('La différence des deux égalités vaut plusieurs carrés, pas un seul : compte les carrés en plus,'
                   ' puis partage.')
M_SY_TOTAL_CARRE = ('Tu as partagé le premier total entre les carrés : il contient aussi le triangle. Compare'
                    ' plutôt les deux égalités.')
M_SY_INVERSE = 'Tu as échangé le carré et le triangle.'
M_SY_DIFF_TRIANGLE = ('Tu as pris la différence des deux égalités pour le triangle : le triangle est dans les deux,'
                      ' la différence ne compte que des carrés.')
M_SY_MOITIE = ('Tu as partagé la deuxième égalité en deux : le carré et le triangle ne cachent pas le même'
               ' nombre.')

# b47f2699 : suite où l'on ajoute toujours le même nombre
M_SU_OUBLI = ('Tu as oublié d\'ajouter l\'écart une fois : chaque nombre s\'obtient en ajoutant le même écart au'
              ' précédent.')
M_SU_DOUBLE = 'Tu as ajouté l\'écart deux fois : on l\'ajoute une seule fois d\'un nombre au suivant.'
M_SU_UN = ('Tu as ajouté un : regarde de combien on avance d\'un nombre au suivant, et ajoute toujours cet'
           ' écart.')

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs]) ; variations et cases comptées depuis 0 (v2 du journal = 1)
# ---------------------------------------------------------------------------------------------


def parts_et_reste(vi, garde, m_div, m_ajout, m_reste):
    """2af325bb, c4011427 v1, b28c7f78 v2 : total = k parts + reste ; `garde` : quotient lisible."""
    return lambda tot, k, reste, juste: (vi, 0, [
        E(si(garde, '{{eval:(' + tot + ')/' + k + ';d}}', juste), m_div, 'Reste pas retiré'),
        E(si(garde, '{{eval:(' + tot + '+' + reste + ')/' + k + ';d}}', juste), m_ajout, 'Reste ajouté'),
        E('{{eval:' + tot + '-' + reste + '}}', m_reste, 'Pas partagé')])


ERREURS = {
    'd79ea0bc': [
        # v1 : total (n + 1) t ; Tom t, Léa n t
        (0, 0, [E(si('mod((n+1)*t,n)==0', '{{eval:(n+1)*t/n}}', '{{t}}'), M_NF_TOTAL_N, 'Total ÷ n'),
                E('{{eval:(n+1)*t/2;d}}', M_NF_DEUX, 'Total ÷ 2'),
                E('{{eval:n*t}}', M_NF_TOM_LEA, 'Tom et Léa inversés')]),
        (0, 1, [E('{{eval:(n+1)*t/2;d}}', M_NF_DEUX, 'Total ÷ 2'),
                E(si('mod((n+1)*t,n)==0', '{{eval:(n+1)*t-(n+1)*t/n}}', '{{eval:n*t}}'), M_NF_TOTAL_N_LEA,
                  'Tom = total ÷ n'),
                E('{{t}}', M_NF_LEA_TOM, 'Tom et Léa inversés')]),
        # v2 : écart (n − 1) t
        (1, 0, [E(si('mod((n-1)*t,n)==0', '{{eval:(n-1)*t/n}}', '{{t}}'), M_NF_ECART_N, 'Écart ÷ n'),
                E(si('n>2', '{{eval:(n-1)*t}}', '{{t}}'), M_NF_ECART_TOM, 'Écart pris pour Tom'),
                E(si('mod((n-1)*t,n+1)==0', '{{eval:(n-1)*t/(n+1)}}', '{{t}}'), M_NF_ECART_TOTAL,
                  'Écart pris pour le total'),
                E('{{eval:n*t}}', M_NF_TOM_LEA, 'Tom et Léa inversés')]),
        (1, 1, [E('{{eval:(n-1)*t}}', M_NF_ECART_LEA, 'Écart pris pour Léa'),
                E(si('n>2', '{{eval:2*(n-1)*t}}', '{{eval:n*t}}'), M_NF_ECART_DOUBLE, 'Écart doublé'),
                E('{{t}}', M_NF_LEA_TOM, 'Tom et Léa inversés')]),
    ],
    '2af325bb': [
        # x = (c − b) ÷ a, c = a x + b ; v1 en euros (quotient au centième), v2 en billes (entier)
        parts_et_reste(0, 'mod(100*b,a)==0', M_PR_CAHIER_DIV, M_PR_CAHIER_AJOUT, M_PR_CAHIER_RESTE)(
            'a*x+b', 'a', 'b', '{{x}}'),
        parts_et_reste(1, 'mod(b,a)==0', M_PR_BILLE_DIV, M_PR_BILLE_AJOUT, M_PR_BILLE_RESTE)(
            'a*x+b', 'a', 'b', '{{x}}'),
    ],
    '399342ff': [
        (vi, 0, [E('{{eval:(2*p+d)/2;d}}', m_deux, 'Total ÷ 2'),
                 E('{{eval:p+d}}', m_ajout, 'Écart ajouté'),
                 E('{{eval:2*p}}', m_reste, 'Pas partagé')])
        for vi, m_deux, m_ajout, m_reste in ((0, M_SD_CARTES_DEUX, M_SD_CARTES_AJOUT, M_SD_CARTES_RESTE),
                                             (1, M_SD_RUBAN_DEUX, M_SD_RUBAN_AJOUT, M_SD_RUBAN_RESTE))
    ] + [
        (vi, 1, [E('{{eval:(2*p+d)/2;d}}', m_deux, 'Total ÷ 2'),
                 E('{{p}}', m_oubli, 'Écart oublié'),
                 E(si('p>d', '{{eval:2*p}}', '{{eval:p+d}}'), m_reste_g, 'Pas partagé')])
        for vi, m_deux, m_oubli, m_reste_g in ((0, M_SD_CARTES_DEUX, M_SD_CARTES_OUBLI, M_SD_CARTES_RESTE_G),
                                               (1, M_SD_RUBAN_DEUX, M_SD_RUBAN_OUBLI, M_SD_RUBAN_RESTE_G))
    ],
    'e97ca3dd': [
        # v1 : argent a, or a + u, bronze a − v, T = 3a + u − v ; écarts retirés tous deux : argent a − 2v/3
        (0, 0, [E(si('mod(T,3)==0', '{{eval:T/3}}', '{{eval:a+u}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3+u}}', '{{eval:a+u}}'), M_TP_RETIRES, 'Écarts retirés'),
                E('{{eval:a-v}}', M_TP_INVERSE, 'Or et bronze inversés')]),
        (0, 1, [E(si('mod(T,3)==0 && u!=v', '{{eval:T/3}}', '{{a}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3}}', '{{a}}'), M_TP_RETIRES, 'Écarts retirés'),
                E('{{eval:T-u+v}}', M_TP_PARTAGE, 'Pas partagé')]),
        (0, 2, [E(si('mod(T,3)==0', '{{eval:T/3}}', '{{eval:a-v}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3-v}}', '{{eval:a-v}}'), M_TP_RETIRES, 'Écarts retirés'),
                E('{{eval:a+u}}', M_TP_INVERSE, 'Or et bronze inversés')]),
        # v2 : bronze b, argent b + v, or b + v + u, T = 3b + 2v + u ; v retiré une fois : bronze b + v/3
        (1, 0, [E(si('mod(T,3)==0', '{{eval:T/3}}', '{{eval:b+v+u}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3+v+u}}', '{{eval:b+v+u}}'), M_TP_UNE_FOIS,
                  'Écart retiré une fois'),
                E('{{b}}', M_TP_INVERSE, 'Or et bronze inversés')]),
        (1, 1, [E(si('mod(T,3)==0 && u!=v', '{{eval:T/3}}', '{{eval:b+v}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3+v}}', '{{eval:b+v}}'), M_TP_UNE_FOIS,
                  'Écart retiré une fois'),
                E('{{eval:T-u-2*v}}', M_TP_PARTAGE, 'Pas partagé')]),
        (1, 2, [E(si('mod(T,3)==0', '{{eval:T/3}}', '{{b}}'), M_TP_TROIS, 'Partage égal'),
                E(si('mod(v,3)==0', '{{eval:(T-u-v)/3}}', '{{b}}'), M_TP_UNE_FOIS, 'Écart retiré une fois'),
                E('{{eval:b+v+u}}', M_TP_INVERSE, 'Or et bronze inversés')]),
    ],
    '4c967bde': [
        # v1 : 3 stylos + 1 cahier, 1 stylo + 1 cahier ; stylo x, cahier y (x < y)
        (0, 0, [E('{{eval:(3*x+y)/4;d}}', M_DA_STYLO_TOUS, 'Total ÷ nombre d\'objets'),
                E('{{eval:2*x}}', M_DA_STYLO_DIFF, 'Différence = un stylo'),
                E('{{y}}', M_DA_STYLO_INV, 'Prix inversés')]),
        (0, 1, [E('{{eval:(3*x+y)/4;d}}', M_DA_STYLO_TOUS, 'Total ÷ nombre d\'objets'),
                E('{{eval:y-x}}', M_DA_CAHIER_DIFF, 'Différence = un stylo'),
                E('{{x}}', M_DA_STYLO_INV, 'Prix inversés')]),
        # v2 : 4 ananas + 1 pastèque, 2 ananas + 2 pastèques ; ananas x, pastèque y (x < y)
        (1, 0, [E('{{eval:(4*x+y)/5;d}}', M_DA_ANANAS_TOUS, 'Total ÷ nombre de fruits'),
                E('{{eval:2*x-y}}', M_DA_ANANAS_DIFF, 'Achats soustraits tels quels'),
                E('{{y}}', M_DA_ANANAS_INV, 'Prix inversés')]),
        (1, 1, [E('{{eval:(2*x+2*y)/4;d}}', M_DA_PASTEQUE_TOUS, 'Total ÷ nombre de fruits'),
                E('{{eval:x+y}}', M_DA_PASTEQUE_MOITIE, 'Moitié du deuxième achat'),
                E('{{x}}', M_DA_ANANAS_INV, 'Prix inversés')]),
    ],
    '39bafe0e': [
        # v1 : carrés accolés, étape s → 3s + 1
        (0, 0, [E('{{eval:3*s}}', M_MO_CARRE_TROIS, 'Ajout × étape'),
                E('{{eval:4*s}}', M_MO_CARRE_QUATRE, 'Étape 1 × étape'),
                E('{{eval:3*s+4}}', M_MO_UNE_DE_TROP, 'Un ajout de trop')]),
        # v2 : rectangle de r lignes, 1 + c colonnes à l'étape 1 → r jetons ajoutés
        (1, 0, [E(si('c>0', '{{eval:r*(1+c)}}', '{{r}}'), M_MO_ETAPE1, 'Étape 1 recopiée'),
                E('1', M_MO_COLONNE, 'Colonnes comptées'),
                E('{{eval:2*r}}', M_MO_DEUX_ETAPES, 'Ajout sur deux étapes')]),
        # v3 : triangles accolés, étape s → 2s + 1
        (2, 0, [E('{{eval:2*s}}', M_MO_TRI_DEUX, 'Ajout × étape'),
                E('{{eval:3*s}}', M_MO_TRI_TROIS, 'Étape 1 × étape'),
                E('{{eval:2*s+3}}', M_MO_UNE_DE_TROP, 'Un ajout de trop')]),
        # v4 : N = r (s + c) jetons → étape s
        (3, 0, [E(si('c>0', '{{eval:s+c}}', '{{s}}'), M_MO_COLONNES, 'N ÷ ajout'),
                E('{{eval:s-1}}', M_MO_PLUS_UN, 'Un oublié'),
                E('{{eval:r*(s-1)}}', M_MO_PAS_DIVISE, 'Pas divisé')]),
    ],
    'a8ec4c14': [
        # v3 : c n pas, c pas par passage → n répétitions
        (2, 0, [E('{{eval:c*n-c}}', M_RE_MOINS, 'Distance − pas'),
                E('{{eval:c*c*n}}', M_RE_FOIS, 'Distance × pas'),
                E(si('c!=n', '{{c}}', '{{n}}'), M_RE_PAS, 'Pas recopié')]),
    ],
    'c4011427': [
        # v1 : r = k n + b → n (CM1 : quotients entiers seulement)
        parts_et_reste(0, 'mod(b,k)==0', M_NC_DIV, M_NC_AJOUT, M_NC_RESTE)('r', 'k', 'b', '{{n}}'),
        # v3 : t = (k + 1) n ; Léo n, Zoé k n
        (2, 0, [E(si('mod(t,k)==0', '{{eval:t/k}}', '{{n}}'), M_NC_TOTAL_K, 'Total ÷ k'),
                E(si('mod(t,2)==0', '{{eval:t/2}}', '{{n}}'), M_NC_DEUX, 'Total ÷ 2'),
                E(si('mod(t,k-1)==0', '{{eval:t/(k-1)}}', '{{n}}'), M_NC_PEU, 'Total ÷ (k − 1)')]),
        (2, 1, [E(si('mod(t,2)==0', '{{eval:t/2}}', '{{eval:k*n}}'), M_NC_DEUX, 'Total ÷ 2'),
                E(si('mod(t,k)==0', '{{eval:t-t/k}}', '{{eval:k*n}}'), M_NC_TOTAL_K_ZOE, 'Léo = total ÷ k'),
                E('{{n}}', M_NC_ZOE_LEO, 'Léo et Zoé inversés')]),
    ],
    'b28c7f78': [
        # v2 : w = k p + a → p
        parts_et_reste(1, 'mod(a,k)==0', M_BA_DIV, M_BA_AJOUT, M_BA_RESTE)('w', 'k', 'a', '{{p}}'),
    ],
    'd962df2c': [
        # v2 : n □ + △ = n s + t, □ + △ = s + t
        (1, 0, [E(si('n>2', '{{eval:(n-1)*s}}', '{{s}}'), M_SY_DIFF_CARRE, 'Différence pas partagée'),
                E(si('mod(t,n)==0', '{{eval:(n*s+t)/n}}', '{{s}}'), M_SY_TOTAL_CARRE, 'Total ÷ n'),
                E('{{t}}', M_SY_INVERSE, 'Symboles inversés')]),
        (1, 1, [E(si('(n-1)*s!=t', '{{eval:(n-1)*s}}', '{{t}}'), M_SY_DIFF_TRIANGLE, 'Différence = triangle'),
                E('{{s}}', M_SY_INVERSE, 'Symboles inversés'),
                E(si('mod(s+t,2)==0', '{{eval:(s+t)/2}}', '{{t}}'), M_SY_MOITIE, 'Moitié')]),
    ],
    'b47f2699': [
        # v1 : u, u + a, … ; 6e, 7e, 8e nombres = u + 5a, u + 6a, u + 7a
        (0, j, [E('{{eval:u+' + str(4 + j) + '*a}}', M_SU_OUBLI, 'Un ajout oublié'),
                E('{{eval:u+' + str(4 + 2 * (j + 1)) + '*a}}', M_SU_DOUBLE, 'Écart doublé'),
                E('{{eval:u+4*a+' + str(j + 1) + '}}', M_SU_UN, 'Un ajouté')])
        for j in range(3)
    ],
    '37dd213b': [
        # v3 : carrés accolés, étapes 4, 5, 6 → 13, 16, 19 (étape 3 : 10)
        (2, j, [E(str(4 * (4 + j)), M_MO_CARRE_QUATRE, 'Quatre par carré'),
                E(str(10 + 4 * (j + 1)), M_MO_PLUS_QUATRE, 'Plus quatre'),
                E(str(10 + j + 1), M_MO_PLUS_1, 'Plus un')])
        for j in range(3)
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


@functools.cache
def tirages(id8, vi):
    if id8 == 'd79ea0bc':
        if vi == 0:
            return [v for v in produit(n=R(2, 5), t=R(3, 150)) if (v['n'] + 1) * v['t'] < 1000]
        return [v for v in produit(n=R(2, 5), t=R(3, 150)) if v['n'] * v['t'] < 1000]
    if id8 == '2af325bb':
        return [v for v in produit(a=R(2, 6), x=R(2, 150), b=R(2, 50))
                if v['a'] * v['x'] + v['b'] < 1000 and v['b'] <= 2 * v['x'] and v['b'] * 5 >= v['x']]
    if id8 == '399342ff':
        return [v for v in produit(p=R(10, 400), d=R(2, 150))
                if 2 * v['p'] + v['d'] < 1000 and v['p'] >= v['d'] and v['d'] * 4 >= v['p']]
    if id8 == 'e97ca3dd':
        if vi == 0:
            return [dict(v, T=3 * v['a'] + v['u'] - v['v']) for v in produit(a=R(30, 300), u=R(5, 90), v=R(5, 90))
                    if v['a'] - v['v'] >= 10 and v['a'] >= v['u'] and v['a'] >= v['v'] and v['u'] * 5 >= v['a']
                    and v['v'] * 5 >= v['a'] and 3 * v['a'] + v['u'] - v['v'] < 1000]
        return [dict(v, T=3 * v['b'] + 2 * v['v'] + v['u']) for v in produit(b=R(10, 250), u=R(5, 90), v=R(5, 90))
                if 3 * v['b'] + 2 * v['v'] + v['u'] < 1000 and v['b'] >= v['u'] and v['b'] >= v['v']
                and v['u'] * 4 >= v['b'] and v['v'] * 4 >= v['b']]
    if id8 == '4c967bde':
        return [v for v in produit(x=R(1, 20), y=R(2, 30)) if v['x'] < v['y'] <= 2 * v['x']]
    if id8 == '39bafe0e':
        if vi == 0:
            return list(produit(s=R(4, 5)))
        if vi == 1:
            return list(produit(r=R(2, 4), c=R(0, 2)))
        if vi == 2:
            return list(produit(s=R(8, 20)))
        return list(produit(r=R(2, 4), c=R(0, 2), s=R(6, 12)))
    if id8 == 'a8ec4c14':
        return list(produit(c=[10, 20, 25, 50], n=R(3, 12)))
    if id8 == 'c4011427':
        if vi == 0:
            return [dict(v, r=v['k'] * v['n'] + v['b']) for v in produit(k=R(2, 5), n=R(5, 40), b=R(1, 30))
                    if v['k'] * v['n'] + v['b'] <= 200]
        return [dict(v, t=(v['k'] + 1) * v['n']) for v in produit(k=R(2, 5), n=R(3, 40)) if (v['k'] + 1) * v['n'] <= 200]
    if id8 == 'b28c7f78':
        return [dict(v, a=10 * v['x'], w=v['k'] * v['p'] + 10 * v['x'])
                for v in produit(k=R(2, 4), p=R(20, 150), x=R(2, 30))]
    if id8 == 'd962df2c':
        return [v for v in produit(n=R(2, 4), s=R(3, 40), t=R(2, 40)) if v['s'] != v['t']]
    if id8 == 'b47f2699':
        return list(produit(u=R(1, 50), a=R(2, 12)))
    if id8 == '37dd213b':
        return [{}]
    raise ValueError(id8)


# ---------------------------------------------------------------------------------------------
# Évaluation exacte des réponses du modèle et des erreurs (fractions), `{{if}}` compris
# ---------------------------------------------------------------------------------------------


def _mod(a, b):
    return F(a) % F(b)


def _env(variables):
    env = {k: F(v) for k, v in variables.items()}
    env.update(F=F, mod=_mod, abs=abs, max=max, min=min)
    return env


def _condition(cond, env):
    expr = cond.replace('&&', ' and ')
    return bool(eval(expr, {'__builtins__': {}}, env))  # noqa: S307 - conditions du script


def _si(reponse):
    """`{{if:c|alors|sinon}}` entier → (c, alors, sinon) ; sinon None."""
    if not reponse.startswith('{{if:') or not reponse.endswith('}}'):
        return None
    inner = reponse[5:-2]
    parts, depth, cur = [], 0, ''
    for ch in inner:
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
        if ch == '|' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    parts.append(cur)
    assert len(parts) == 3, reponse
    return parts


def valeur_simple(reponse, variables):
    env = _env(variables)

    def calcul(m):
        expr = re.sub(r';\s*d\s*$', '', m.group(1))
        v = F(eval(expr, {'__builtins__': {}}, env))  # noqa: S307 - expressions du script
        return f'F({v.numerator},{v.denominator})'

    s = re.sub(r'\{\{eval:(.*?)\}\}', calcul, reponse.strip())
    s = re.sub(r'\{\{(\w+)\}\}', lambda m: f'F({env[m.group(1)].numerator},{env[m.group(1)].denominator})', s)
    return F(eval(s, {'__builtins__': {}}, env))  # noqa: S307


def valeur(reponse, variables):
    """(valeur exacte, branche « alors » prise ?) ; une réponse sans `{{if}}` compte comme « alors »."""
    si_ = _si(reponse)
    if si_ is None:
        return valeur_simple(reponse, variables), True
    cond, alors, sinon = si_
    if _condition(cond, _env(variables)):
        return valeur_simple(alors, variables), True
    return valeur_simple(sinon, variables), False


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
        variations = {vi for vi, _, _ in cases}
        for vi in variations:
            total += len(tirages(id8, vi))
        for vi, ci, erreurs in cases:
            attendu = modeles[id8]['variations'][vi]['blanks'][ci]['expectedAnswer']
            for t in tirages(id8, vi):
                juste = valeur_simple(attendu, t)
                for e in erreurs:
                    v, alors = valeur(e['answer'], t)
                    lieu = f'{id8} v{vi + 1} case {ci + 1} : « {e["label"]} »'
                    if alors:
                        assert v != juste, f'{lieu} = bonne réponse sur {t}'
                        assert est_decimal(v), f'{lieu} non décimale sur {t}'
                    else:
                        assert v == juste, f'{lieu} : la branche « sinon » n\'est pas la bonne réponse sur {t}'
    return total


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur ; tirage = le premier candidat où l'erreur s'applique et ne double pas une
# erreur écrite avant elle dans la même case (sinon c'est le message de la première qui s'affiche)
# ---------------------------------------------------------------------------------------------

CANDIDATS = {
    'd79ea0bc': {0: [{'n': 3, 't': 24}], 1: [{'n': 4, 't': 20}]},
    '2af325bb': {0: [{'a': 3, 'x': 25, 'b': 6}], 1: [{'a': 3, 'x': 25, 'b': 6}]},
    '399342ff': {0: [{'p': 36, 'd': 12}], 1: [{'p': 60, 'd': 30}]},
    'e97ca3dd': {0: [{'a': 100, 'u': 60, 'v': 30, 'T': 330}], 1: [{'b': 80, 'u': 30, 'v': 24, 'T': 318}]},
    '4c967bde': {0: [{'x': 4, 'y': 7}], 1: [{'x': 6, 'y': 9}]},
    '39bafe0e': {0: [{'s': 4}, {'s': 5}], 1: [{'r': 3, 'c': 2}], 2: [{'s': 10}], 3: [{'r': 3, 'c': 1, 's': 7}]},
    'a8ec4c14': {2: [{'c': 25, 'n': 8}]},
    'c4011427': {0: [{'k': 3, 'n': 31, 'b': 6, 'r': 99}],
                 2: [{'k': 3, 'n': 24, 't': 96}, {'k': 4, 'n': 15, 't': 75}]},
    'b28c7f78': {1: [{'k': 2, 'p': 120, 'x': 14, 'a': 140, 'w': 380}]},
    'd962df2c': {1: [{'n': 3, 's': 10, 't': 6}]},
    'b47f2699': {0: [{'u': 3, 'a': 4}]},
    '37dd213b': {2: [{}]},
}


def tirage_valide(id8, vi, t):
    """Le candidat est un vrai tirage de la variation (mêmes variables, conditions comprises)."""
    return t in tirages(id8, vi)


def specs_du_modele(id8, m):
    specs = []
    for vi, ci, erreurs in ERREURS[id8]:
        blanks = m['variations'][vi]['blanks']
        for k, e in enumerate(erreurs):
            choisi = None
            for t in CANDIDATS[id8][vi]:
                juste = valeur_simple(blanks[ci]['expectedAnswer'], t)
                v, alors = valeur(e['answer'], t)
                avant = [valeur(p['answer'], t)[0] for p in erreurs[:k]]
                if alors and v != juste and v not in avant:
                    choisi = (t, v)
                    break
            assert choisi, f'{id8} v{vi + 1} case {ci + 1} « {e["label"]} » : aucun candidat de spec'
            t, v = choisi
            assert tirage_valide(id8, vi, t), f'{id8} v{vi + 1} : {t} n\'est pas un tirage'
            reponses = [fr(v) if j == ci else fr(valeur_simple(b['expectedAnswer'], t)) for j, b in enumerate(blanks)]
            specs.append({'description': 'Erreur prévue : ' + e['message'], 'variationIndex': vi,
                          'variables': {key: str(val) for key, val in t.items()},
                          'answers': reponses,
                          'expected': {'status': 'incorrect', 'expectedErrorMessage': e['message']}})
    return specs


# ---------------------------------------------------------------------------------------------
# Contrôle : entre instantané et sortie, seuls `expectedErrors` (cases visées) et `testSpecs` (ajouts)
# ---------------------------------------------------------------------------------------------


def controler(id8):
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        avant = json.load(f)
    with open(os.path.join(SORTIE, id8 + '.json'), encoding='utf-8') as f:
        apres = json.load(f)
    visees = {(vi, ci) for vi, ci, _ in ERREURS[id8]}
    a, b = copy.deepcopy(avant), copy.deepcopy(apres)
    for vi, ci in visees:
        assert 'expectedErrors' not in a['variations'][vi]['blanks'][ci]
        del b['variations'][vi]['blanks'][ci]['expectedErrors']
    anciennes = a.pop('testSpecs', [])
    nouvelles = b.pop('testSpecs', [])
    assert nouvelles[:len(anciennes)] == anciennes, f'{id8} : specs existantes modifiées'
    assert len(nouvelles) > len(anciennes)
    assert a == b, f'{id8} : autre chose que expectedErrors et testSpecs a changé'
    for vi, ci in visees:
        n = len(apres['variations'][vi]['blanks'][ci]['expectedErrors'])
        assert 3 <= n <= 5, f'{id8} v{vi + 1} case {ci + 1} : {n} erreurs'
        for e in apres['variations'][vi]['blanks'][ci]['expectedErrors']:
            assert len(e['message']) <= 500 and '{{' not in e['message'] and '$' not in e['message']


modeles = {}
for id8 in ERREURS:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        modeles[id8] = json.load(f)
nombre_tirages = verifier(modeles)

os.makedirs(SORTIE, exist_ok=True)
nombre_specs = 0
for id8, cases in ERREURS.items():
    m = copy.deepcopy(modeles[id8])
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    nouvelles = specs_du_modele(id8, m)
    nombre_specs += len(nouvelles)
    m['testSpecs'] = m.get('testSpecs', []) + nouvelles
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    controler(id8)
print(len(ERREURS), 'modèle(s),', sum(len(c) for c in ERREURS.values()), 'cases,',
      sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,', nombre_specs, 'specs écrits dans', SORTIE,
      ';', nombre_tirages, 'tirages vérifiés ; contrôle instantané / sortie : seuls expectedErrors et testSpecs')
