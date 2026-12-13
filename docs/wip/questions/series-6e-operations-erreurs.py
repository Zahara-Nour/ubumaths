"""Ajoute les erreurs prévues aux 35 modèles publiés repris dans les séries du chapitre « Opérations sur les décimaux » (6e).

Chantier series-6e-operations, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-13. Source : l'instantané de prod `scripts/questions/6e-series-operations-publies/`
(export du 2026-12-13) ; sortie : `scripts/questions/6e-series-operations-erreurs/`, lot `operations-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Formules en nombres entiers quand les variables le permettent. Messages sans formule ni variable, pour qu'ils ne
soient pas réécrits à la résolution. Les réponses des specs sont calculées ici (fractions exactes).

Usage : python3 docs/wip/questions/series-6e-operations-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-operations-publies'
SORTIE = 'scripts/questions/6e-series-operations-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule, espace fine des milliers)."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    groupes.insert(0, ent)
    ent = '\\,'.join(groupes) if len(''.join(groupes)) > 3 else ''.join(groupes)
    return ('-' if neg else '') + ent + ('{,}' + dec if dec else '')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_PARTIES = ('Tu as additionné les chiffres après la virgule comme un nombre entier : aligne les virgules,'
             ' les dixièmes sous les dixièmes.')
M_ALIGNE = 'Tu as aligné les derniers chiffres : aligne les virgules, les chiffres de même rang en colonne.'
M_RETENUE_ADD = ('Tu as oublié la retenue : les chiffres après la virgule donnent plus d\'une unité,'
                 ' elle s\'ajoute aux unités.')
M_ENTIER = 'Ce nombre est un entier : ses chiffres se placent à gauche de la virgule.'
M_RETENUE_SOUS = ('Tu as oublié la retenue : l\'unité empruntée pour les chiffres après la virgule'
                  ' doit être retirée aux unités.')
M_PETIT_GRAND = ('Tu as retiré le petit chiffre du grand dans chaque colonne : quand le chiffre du haut est'
                 ' plus petit, il faut emprunter au rang de gauche.')
M_PARTIES_SOUS = ('Tu as soustrait les chiffres après la virgule comme un nombre entier : aligne les virgules,'
                  ' les dixièmes sous les dixièmes.')
M_DIXIEMES_RECOPIES = ('Tu as recopié les dixièmes : écris l\'entier avec un zéro après la virgule,'
                       ' puis retire aussi les dixièmes.')
M_RETENUE_ENTIER = ('Tu as oublié la retenue : pour retirer les dixièmes, tu as pris une unité,'
                    ' il faut la retirer aussi.')
M_RETENUE_VOISIN = ('Tu as oublié une retenue : quand tu empruntes, il faut la retirer au rang de gauche.')
M_RANG_MILLIEMES = 'Tu as retiré au dernier chiffre : on retire des unités, le chiffre juste avant la virgule.'
M_RANG_DIXIEMES = 'Tu as retiré aux dixièmes : les unités sont le chiffre juste avant la virgule.'
M_RANG_DIZAINES = 'Tu as retiré aux dizaines : les unités sont le chiffre juste avant la virgule.'
M_RANG_VOISIN = 'Tu as retiré au rang voisin : repère bien le rang du chiffre à retirer.'

M_REGROUPE_RETENUE = 'Tu as oublié la retenue : 10 dixièmes font 1 unité.'
M_REGROUPE_010 = 'Les deux dixièmes regroupés font 10 dixièmes, c\'est-à-dire 1 unité, et non 0,1.'
M_REGROUPE_RETENUE_2 = 'Tu as oublié une retenue : chaque regroupement donne une unité de plus.'
M_REGROUPE_RETENUES = 'Tu as oublié les retenues : chaque regroupement donne une unité de plus.'
M_COMP_SENS = ('Tu as compensé dans le mauvais sens : ajouter 0,9 de plus qu\'un entier, c\'est ajouter'
               ' l\'entier suivant puis retirer 0,1.')
M_COMP_OUBLI = 'Tu as ajouté l\'entier suivant sans retirer 0,1 ensuite.'
M_COMP_SENS_SOUS = ('Tu as compensé dans le mauvais sens : retirer un nombre qui finit par 0,9, c\'est retirer'
                    ' l\'entier suivant puis rajouter 0,1.')
M_COMP_OUBLI_SOUS = 'Tu as retiré l\'entier suivant sans rajouter 0,1 ensuite.'
M_RETENUE_DIX = 'Tu as oublié la retenue : 10 dixièmes font 1 unité.'

M_FOIS_10 = 'Tu as multiplié par 10 : multiplier par 0,1, c\'est diviser par 10, le nombre devient plus petit.'
M_FOIS_100 = 'Tu as multiplié par 100 : multiplier par 0,01, c\'est diviser par 100, le nombre devient plus petit.'
M_FOIS_1000 = ('Tu as multiplié par 1 000 : multiplier par 0,001, c\'est diviser par 1 000, le nombre devient'
               ' plus petit.')
M_FOIS_PUISS = ('Tu as multiplié par 10, 100 ou 1 000 : multiplier par 0,1 ; 0,01 ou 0,001 rend le nombre'
                ' plus petit.')
M_RANG_TROP = 'Tu as reculé les chiffres d\'un rang de trop : compte les chiffres après la virgule du facteur.'
M_RANG_MOINS = 'Tu as reculé les chiffres d\'un rang de moins : compte les chiffres après la virgule du facteur.'
M_ZERO_GLISSE = ('Tu as glissé un zéro après la virgule : multiplier par 0,1, c\'est diviser par 10,'
                 ' tous les chiffres reculent d\'un rang.')
M_COMPTE_ZEROS = ('Compte les rangs : multiplier par 0,1 ; 0,01 ; 0,001, c\'est diviser par 10 ; 100 ; 1 000.')
M_COMPTE_ZEROS_INV = ('Compte les rangs : diviser par 10 ; 100 ; 1 000, c\'est multiplier par 0,1 ; 0,01 ; 0,001.')
M_FACTEUR_RECOPIE = 'Tu as recopié le facteur : on cherche le nombre par lequel diviser.'
M_DIVISEUR_RECOPIE = 'Tu as recopié le diviseur : on cherche le nombre par lequel multiplier.'
M_ZEROS_APRES = ('Tu as ajouté des zéros après la virgule : ça ne change pas le nombre. Multiplier par 10,'
                 ' c\'est avancer chaque chiffre d\'un rang.')
M_AVANCE_TROP = 'Tu as avancé les chiffres d\'un rang de trop : compte les zéros du facteur.'
M_DIVISE_PUISS = 'Tu as divisé : multiplier par 10, 100 ou 1 000 rend le nombre plus grand.'

M_PRODUIT_PARTIES = ('Tu as multiplié la partie entière et la partie décimale à part : les dixièmes du produit'
                     ' peuvent former des unités. Multiplie sans la virgule, puis place-la.')
M_VIRGULE_OUBLIEE = ('Tu as oublié la virgule : le produit a autant de chiffres après la virgule que les deux'
                     ' facteurs ensemble.')
M_VIRGULE_TROP = 'Il y a trop de chiffres après la virgule : compte ceux des deux facteurs ensemble.'
M_VIRGULE_MOINS = 'Il manque des chiffres après la virgule : compte ceux des deux facteurs ensemble.'
M_UN_FACTEUR = ('Tu n\'as compté que les chiffres après la virgule d\'un facteur : le produit en a autant'
                ' que les deux facteurs ensemble.')
M_PRODUIT_RECOPIE = 'Tu as recopié le produit connu : un des facteurs a changé, le produit change de la même façon.'
M_PERIMETRE = 'Tu as calculé le périmètre : l\'aire du rectangle est longueur × largeur.'
M_SOMME_COTES = 'Tu as additionné les côtés : l\'aire du rectangle est longueur × largeur.'
M_AIRE_10 = 'Tu as divisé par 10 : il faut 100 cm² pour faire 1 dm², on divise par 100.'
M_AIRE_1000 = 'Tu as divisé par 1 000 : il faut 100 cm² pour faire 1 dm², on divise par 100.'
M_AIRE_RECOPIE = 'Tu as recopié l\'aire en cm² : il faut la convertir dans l\'autre unité.'
M_AIRE_10_M = 'Tu as divisé par 10 : il faut 10 000 cm² pour faire 1 m², on divise par 10 000.'
M_AIRE_10_CM = ('Tu n\'as converti qu\'une des deux longueurs : chaque côté est 10 fois plus long en cm.')
M_AIRE_DECIMALE_M = ('0,1 × 0,1 = 0,01 : le produit a autant de chiffres après la virgule que les deux facteurs'
                     ' ensemble.')

M_LU_5 = 'Tu as lu 0,5 comme 5 : 0,5 × 20 = 10.'
M_DOUBLE = 'Multiplier par 0,5, c\'est prendre la moitié, pas le double.'
M_DIX_PAS_CENT = 'Tu t\'es trompé d\'un rang : ici, les deux facteurs regroupés donnent 10.'
M_DIX_PAS_UN = 'Les deux facteurs regroupés donnent 10, pas 1.'
M_CENT_PAS_DIX = 'Tu t\'es trompé d\'un rang : ici, les deux facteurs regroupés donnent 100.'
M_CENT_PAS_MILLE = 'Tu as avancé les chiffres d\'un rang de trop : les deux facteurs regroupés donnent 100.'
M_ZEROS_APRES_100 = ('Tu as ajouté des zéros après la virgule : ça ne change pas le nombre. Multiplier par 100,'
                     ' c\'est avancer chaque chiffre de deux rangs.')
M_LU_5_A = 'Tu as lu 0,5 comme 5 : multiplier par 0,5, c\'est prendre la moitié.'
M_MOITIE_ENTIERE = 'Tu n\'as pris la moitié que de la partie entière : la partie décimale se partage aussi.'
M_AJOUTE_15 = 'Tu as ajouté 1,5 : multiplier par 1,5, c\'est ajouter au nombre sa moitié.'
M_AJOUTE_05 = 'Tu as ajouté 0,5 : multiplier par 1,5, c\'est ajouter au nombre sa moitié.'
M_VIRGULE_15 = 'Tu as oublié la virgule de 1,5 : le produit a un chiffre après la virgule.'
M_ENTIER_25 = 'Tu as ajouté 0,5 au lieu de le multiplier : 2,5 fois un nombre, c\'est 2 fois ce nombre plus sa moitié.'
M_VIRGULE_25 = 'Tu as oublié la virgule de 2,5 : le produit a un chiffre après la virgule.'
M_AJOUTE_25 = 'Tu as ajouté 2,5 au lieu de multiplier.'
M_FOIS5_SANS_MOITIE = 'Tu as multiplié par 10 sans prendre la moitié : multiplier par 5, c\'est × 10 puis ÷ 2.'
M_FOIS5_SANS_10 = 'Tu as pris la moitié sans multiplier par 10 : multiplier par 5, c\'est × 10 puis ÷ 2.'
M_FOIS5_VIRGULE = 'Tu as oublié la virgule : vérifie ton résultat avec un ordre de grandeur.'
M_ZERO_PERDU = 'Il manque un zéro : chaque facteur apporte son zéro, cela fait deux zéros.'
M_ZERO_TROP = 'Tu as mis un zéro de trop : chaque facteur apporte un seul zéro.'
M_ZEROS_OUBLIES = 'Tu as oublié les zéros : chaque facteur est un nombre de dizaines.'

M_PB_ADDITION = ('Tu as additionné le prix et la quantité : pour trouver ce qu\'on paie, on multiplie le prix'
                 ' d\'une unité par la quantité.')
M_PB_TROP = 'Ton résultat est 10 fois trop grand : vérifie la place de la virgule avec un ordre de grandeur.'
M_PB_MOINS = 'Ton résultat est 10 fois trop petit : vérifie la place de la virgule avec un ordre de grandeur.'

M_BOUCLE_SEULE = ('Tu n\'as compté que les passages dans la boucle : l\'instruction est aussi écrite avant'
                  ' et après elle.')
M_BOUCLE_UNE = 'Tu as oublié une des deux instructions écrites hors de la boucle.'
M_BOUCLE_LIGNES = ('Tu as compté les lignes écrites : celle qui est dans la boucle est exécutée à chaque tour.')
M_DERNIERE = 'Tu as oublié la dernière étape du programme.'
M_ORDRE = 'Tu n\'as pas fait les étapes dans l\'ordre : la dernière multiplication porte sur tout le résultat.'
M_BLOC_TOUT = 'Le bloc multiplie tout le nombre obtenu, pas seulement le nombre ajouté.'
M_DERNIER_BLOC = 'Tu as oublié la dernière instruction : le lutin retire encore un nombre avant de le dire.'
M_DIVISION_OUBLIEE = 'Tu as oublié la dernière étape : il faut encore diviser par 2.'
M_FOIS10_OUBLIE = 'Tu as oublié la deuxième étape : il faut d\'abord multiplier le nombre par 10.'

# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

# Retenue de l'addition A/10 + B/100 (chiffres après la virgule) : 1 si 10·mod(A,10) + mod(B,100) ≥ 100
RET_ADD_V0 = 'floor((10*mod(A,10)+mod(B,100))/100)'
# Emprunt de la soustraction A/10 − B/100 : 1 si 10·mod(A,10) < mod(B,100)
EMP_SOUS_V0 = '(1-floor((10*mod(A,10)-mod(B,100)+100)/100))'

ERREURS = {
    'b586bdf8': [
        (0, 0, [E('{{eval:(100*(floor(A/10)+floor(B/100))+mod(A,10)+mod(B,100))/100;d}}', M_PARTIES,
                  'Parties décimales additionnées comme des entiers'),
                E('{{eval:(A+B)/100;d}}', M_ALIGNE, 'Derniers chiffres alignés'),
                E('{{eval:(10*A+B-100*' + RET_ADD_V0 + ')/100;d}}', M_RETENUE_ADD, 'Retenue oubliée')]),
        (1, 0, [E('{{eval:(n+Y)/100;d}}', M_ENTIER, 'Entier aligné à droite')]),
    ],
    '4b0b03b7': [
        (0, 0, [E('{{eval:(A-B)/100;d}}', M_ALIGNE, 'Derniers chiffres alignés'),
                E('{{eval:(100*(floor(A/10)-floor(B/100))+abs(mod(B,100)-mod(A,10)))/100;d}}', M_PARTIES_SOUS,
                  'Parties décimales soustraites comme des entiers'),
                E('{{eval:(10*A-B+100*' + EMP_SOUS_V0 + ')/100;d}}', M_RETENUE_SOUS, 'Retenue oubliée')]),
        (1, 0, [E('{{eval:(10*(n-floor(M/10))+mod(M,10))/10;d}}', M_DIXIEMES_RECOPIES, 'Dixièmes recopiés'),
                E('{{eval:(10*(n-floor(M/10))+10-mod(M,10))/10;d}}', M_RETENUE_ENTIER, 'Retenue oubliée')]),
        (2, 0, [E('{{eval:(100*(a-b)+10*d+u-c)/100;d}}', M_PETIT_GRAND, 'Petit chiffre retiré du grand'),
                E('{{eval:(100*a+c-100*b-10*d-u+10)/100;d}}', M_RETENUE_VOISIN, 'Retenue oubliée')]),
    ],
    '7d57fb3b': [
        (0, 0, [E('{{eval:(10*(a-d)+f-b)/10;d}}', M_PETIT_GRAND, 'Petit chiffre retiré du grand'),
                E('{{eval:(10*(a-d)+10+b-f)/10;d}}', M_RETENUE_SOUS, 'Retenue oubliée')]),
    ],
    '6a16303a': [
        (0, 0, [E('{{eval:(10*(10+d-a)+b-f)/10;d}}', M_PETIT_GRAND, 'Petit chiffre retiré du grand'),
                E('{{eval:(10*(20+a-d)+b-f)/10;d}}', M_RETENUE_VOISIN, 'Retenue oubliée')]),
    ],
    'ff3ee576': [
        (0, 0, [E('{{eval:(10*(a+d)+b+f-10)/10;d}}', M_RETENUE_DIX, 'Retenue oubliée'),
                E('{{eval:(100*(a+d)+b+f)/100;d}}', M_PARTIES, 'Parties décimales additionnées comme des entiers')]),
    ],
    'eca617ae': [
        (0, 0, [E('{{eval:(N-k)/1000;d}}', M_RANG_MILLIEMES, 'Retiré aux millièmes'),
                E('{{eval:(N-100*k)/1000;d}}', M_RANG_DIXIEMES, 'Retiré aux dixièmes'),
                E('{{eval:(N-10000*k)/1000;d}}', M_RANG_DIZAINES, 'Retiré aux dizaines')]),
        (1, 0, [E('{{eval:(N-k*10^(j-1))/1000;d}}', M_RANG_VOISIN, 'Retiré au rang de droite'),
                E('{{eval:(N-k*10^(j+1))/1000;d}}', M_RANG_VOISIN, 'Retiré au rang de gauche')]),
    ],
    '0a93ac99': [
        (0, 0, [E('{{eval:(10*(c+d+h1)+h2)/10;d}}', M_REGROUPE_RETENUE, 'Retenue oubliée'),
                E('{{eval:(10*(c+d+h1)+h2+1)/10;d}}', M_REGROUPE_010, '10 dixièmes écrits 0,10')]),
        (1, 0, [E('{{eval:(10*(c+d+h1)+h2)/10;d}}', M_REGROUPE_RETENUE, 'Retenue oubliée'),
                E('{{eval:(10*(c+d+h1)+h2+1)/10;d}}', M_REGROUPE_010, '10 dixièmes écrits 0,10')]),
    ],
    '6adcd053': [
        (0, 0, [E('{{eval:(10*(u+w)+M)/10;d}}', M_REGROUPE_RETENUE, 'Retenue oubliée'),
                E('{{eval:(100*(u+w+1)+M)/100;d}}', M_ALIGNE, 'Derniers chiffres alignés')]),
        (1, 0, [E('{{eval:u+w+s+t+1}}', M_REGROUPE_RETENUE_2, 'Une retenue oubliée'),
                E('{{eval:u+w+s+t}}', M_REGROUPE_RETENUES, 'Retenues oubliées')]),
    ],
    '85c1b573': [
        (0, 0, [E('{{eval:(A+10*k+11)/10;d}}', M_COMP_SENS, 'Compensation dans le mauvais sens'),
                E('{{eval:(A+10*k+10)/10;d}}', M_COMP_OUBLI, '0,1 pas retiré'),
                E('{{eval:(A+10*k-1)/10;d}}', M_RETENUE_DIX, 'Retenue oubliée')]),
    ],
    'a2ba4759': [
        (0, 0, [E('{{eval:(A-10*k-11)/10;d}}', M_COMP_SENS_SOUS, 'Compensation dans le mauvais sens'),
                E('{{eval:(A-10*k-10)/10;d}}', M_COMP_OUBLI_SOUS, '0,1 pas rajouté'),
                E('{{eval:(A-10*k+1)/10;d}}', M_RETENUE_SOUS, 'Retenue oubliée')]),
    ],
    # × 0,1 ; 0,01 ; 0,001
    'd3348c15': [
        (v, 0, [E('{{eval:c*10;d}}', M_FOIS_10, 'Multiplié par 10'),
                E('{{eval:c/100;d}}', M_RANG_TROP, 'Deux rangs'),
                E('{{eval:floor(c)+(c-floor(c))/10;d}}', M_ZERO_GLISSE, 'Zéro glissé après la virgule')])
        for v in (0, 1)
    ],
    '7c1f54d2': [
        (v, 0, [E('{{eval:b*10}}', M_FOIS_10, 'Multiplié par 10'),
                E('{{eval:b/100;d}}', M_RANG_TROP, 'Deux rangs')])
        for v in (0, 1)
    ],
    'bac3e110': [
        (v, 0, [E('{{eval:c*100;d}}', M_FOIS_100, 'Multiplié par 100'),
                E('{{eval:c/10;d}}', M_RANG_MOINS, 'Un rang de moins'),
                E('{{eval:c/1000;d}}', M_RANG_TROP, 'Un rang de trop')])
        for v in (0, 1)
    ],
    '4a097db2': [
        (v, 0, [E('{{eval:c*1000;d}}', M_FOIS_1000, 'Multiplié par 1 000'),
                E('{{eval:c/100;d}}', M_RANG_MOINS, 'Un rang de moins'),
                E('{{eval:c/10000;d}}', M_RANG_TROP, 'Un rang de trop')])
        for v in (0, 1)
    ],
    'e1b540fa': [
        (v, 0, [E('{{eval:b*10^a;d}}', M_FOIS_PUISS, 'Multiplié au lieu de divisé'),
                E('{{eval:b/10^(a+1);d}}', M_RANG_TROP, 'Un rang de trop'),
                E('{{eval:b/10^(a-1);d}}', M_RANG_MOINS, 'Un rang de moins')])
        for v in (0, 1)
    ],
    'e3d87166': [
        (1, 0, [E('{{eval:10^(k-1)}}', M_COMPTE_ZEROS, 'Un zéro de moins'),
                E('{{eval:10^(k+1)}}', M_COMPTE_ZEROS, 'Un zéro de trop'),
                E('{{eval:10^(-k);d}}', M_FACTEUR_RECOPIE, 'Facteur recopié')]),
        (2, 0, [E('{{eval:10^k}}', M_DIVISEUR_RECOPIE, 'Diviseur recopié'),
                E('{{eval:10^(-k-1);d}}', M_COMPTE_ZEROS_INV, 'Un rang de trop'),
                E('{{eval:10^(1-k);d}}', M_COMPTE_ZEROS_INV, 'Un rang de moins')]),
        (3, 0, [E('{{eval:n*10^k}}', M_FOIS_PUISS, 'Multiplié au lieu de divisé'),
                E('{{eval:n/10^(k+1);d}}', M_RANG_TROP, 'Un rang de trop'),
                E('{{eval:n/10^(k-1);d}}', M_RANG_MOINS, 'Un rang de moins')]),
    ],
    '819df2a9': [
        (v, 0, [E('{{b}}', M_ZEROS_APRES, 'Zéros ajoutés après la virgule'),
                E('{{eval:b*10^(a+1);d}}', M_AVANCE_TROP, 'Un rang de trop'),
                E('{{eval:b/10^a;d}}', M_DIVISE_PUISS, 'Divisé au lieu de multiplié')])
        for v in (0, 1)
    ],
    # Produit de deux décimaux
    '814a46a9': [
        (v, 0, [E('{{eval:(100*a*b1+a*b2)/100;d}}', M_PRODUIT_PARTIES, 'Parties multipliées à part'),
                E('{{eval:a*(10*b1+b2)}}', M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                E('{{eval:a*(10*b1+b2)/100;d}}', M_VIRGULE_TROP, 'Un chiffre de trop après la virgule')])
        for v in (0, 1)
    ],
    '3c40e59b': [
        (0, 0, [E('{{eval:a*b}}', M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                E('{{eval:a*b/100;d}}', M_VIRGULE_TROP, 'Un chiffre de trop après la virgule')]),
        (1, 0, [E('{{eval:a*b}}', M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                E('{{eval:a*b/10;d}}', M_VIRGULE_MOINS, 'Un chiffre de moins après la virgule')]),
    ],
    'ddbce820': [
        (0, 0, [E('{{if:b>=d|{{eval:a*c/10^b;d}}|{{eval:a*c/10^d;d}}}}', M_UN_FACTEUR, 'Virgule d\'un seul facteur'),
                E('{{eval:a*c/10^(b+d+1);d}}', M_VIRGULE_TROP, 'Un chiffre de trop après la virgule'),
                E('{{eval:a*c}}', M_VIRGULE_OUBLIEE, 'Virgule oubliée')]),
    ],
    '571ca739': [
        (v, 0, [E('{{eval:a*b;d}}', M_PRODUIT_RECOPIE, 'Produit connu recopié'),
                E('{{eval:a*c*b*10;d}}', M_AVANCE_TROP, 'Un rang de trop')])
        for v in (0, 1)
    ],
    '6268eb21': [
        (0, 0, [E('{{eval:c*d:10^(a+b-1);d}}', M_VIRGULE_TROP, 'Un chiffre de trop après la virgule'),
                E('{{eval:c*d:10^(a+b-3);d}}', M_VIRGULE_MOINS, 'Un chiffre de moins après la virgule')]),
    ],
    'f5651c7d': [
        (0, 0, [E('{{eval:2*(A+B)}}', M_PERIMETRE, 'Périmètre'),
                E('{{eval:A+B}}', M_SOMME_COTES, 'Somme des côtés')]),
        (0, 1, [E('{{eval:A*B/10;d}}', M_AIRE_10, 'Divisé par 10'),
                E('{{eval:A*B/1000;d}}', M_AIRE_1000, 'Divisé par 1 000'),
                E('{{eval:A*B}}', M_AIRE_RECOPIE, 'Aire en cm² recopiée')]),
        (1, 0, [E('{{eval:20*(a+b)}}', M_PERIMETRE, 'Périmètre'),
                E('{{eval:10*a*b}}', M_AIRE_10_CM, 'Une seule longueur convertie')]),
        (1, 1, [E('{{eval:a*b/10;d}}', M_AIRE_DECIMALE_M, 'Un chiffre de moins après la virgule'),
                E('{{eval:100*a*b}}', M_AIRE_RECOPIE, 'Aire en cm² recopiée'),
                E('{{eval:a*b/1000;d}}', M_AIRE_DECIMALE_M, 'Un chiffre de trop après la virgule')]),
    ],
    # Calculer astucieusement
    '9826af8b': [
        (v, 0, [E('{{eval:200*a}}', M_LU_5, '0,5 lu comme 5'),
                E('{{eval:80*a}}', M_DOUBLE, 'Double au lieu de la moitié')])
        for v in range(4)
    ],
    '4b543657': [
        (v, 0, [E('{{eval:100*c}}', M_DIX_PAS_CENT, 'Regroupement pris pour 100'),
                E('{{c}}', M_DIX_PAS_UN, 'Regroupement pris pour 1')])
        for v in range(6)
    ],
    '918598f5': [
        (v, 0, [E('{{eval:10*c;d}}', M_CENT_PAS_DIX, 'Regroupement pris pour 10'),
                E('{{eval:1000*c;d}}', M_CENT_PAS_MILLE, 'Regroupement pris pour 1 000'),
                E('{{c}}', M_ZEROS_APRES_100, 'Zéros ajoutés après la virgule')])
        for v in range(6)
    ],
    '341cdac0': [
        (v, 0, [E('{{eval:2*a}}', M_DOUBLE, 'Double au lieu de la moitié'),
                E('{{eval:5*a}}', M_LU_5_A, '0,5 lu comme 5')])
        for v in (0, 1)
    ],
    '04586513': [
        (v, 0, [E('{{eval:(2*(10*a+b))/10;d}}', M_DOUBLE, 'Double au lieu de la moitié'),
                E('{{eval:5*(10*a+b)/10;d}}', M_LU_5_A, '0,5 lu comme 5'),
                E('{{eval:(5*a+b)/10;d}}', M_MOITIE_ENTIERE, 'Moitié de la partie entière seule')])
        for v in (0, 1)
    ],
    'e8db6091': [
        (v, 0, [E('{{eval:(10*a+15)/10;d}}', M_AJOUTE_15, '1,5 ajouté'),
                E('{{eval:(10*a+5)/10;d}}', M_AJOUTE_05, '0,5 ajouté'),
                E('{{eval:15*a}}', M_VIRGULE_15, 'Virgule oubliée')])
        for v in (0, 1)
    ],
    '7607426e': [
        (v, 0, [E('{{eval:(20*a+5)/10;d}}', M_ENTIER_25, '2 × a + 0,5'),
                E('{{eval:25*a}}', M_VIRGULE_25, 'Virgule oubliée'),
                E('{{eval:(10*a+25)/10;d}}', M_AJOUTE_25, '2,5 ajouté')])
        for v in (0, 1)
    ],
    '0fad085e': [
        (v, 0, [E('{{eval:10*t/10^q;d}}', M_FOIS5_SANS_MOITIE, '× 10 sans la moitié'),
                E('{{eval:t/(2*10^q);d}}', M_FOIS5_SANS_10, 'Moitié sans × 10'),
                E('{{eval:5*t}}', M_FOIS5_VIRGULE, 'Virgule oubliée')])
        for v in (0, 1)
    ],
    '4643ed4a': [
        (0, 0, [E('{{eval:10*a*b}}', M_ZERO_PERDU, 'Un zéro perdu'),
                E('{{eval:1000*a*b}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:a*b}}', M_ZEROS_OUBLIES, 'Zéros oubliés')]),
    ],
    # Problèmes
    '32b7a9bc': [
        (0, 0, [E('{{eval:(k+10*j+5)/10;d}}', M_PB_ADDITION, 'Prix et masse additionnés'),
                E('{{eval:(2*j+1)*k/2;d}}', M_PB_TROP, 'Virgule : 10 fois trop'),
                E('{{eval:(2*j+1)*k/200;d}}', M_PB_MOINS, 'Virgule : 10 fois trop peu')]),
        (1, 0, [E('{{eval:(100*L+P)/100;d}}', M_PB_ADDITION, 'Prix et quantité additionnés'),
                E('{{eval:L*P/10;d}}', M_PB_TROP, 'Virgule : 10 fois trop'),
                E('{{eval:L*P/1000;d}}', M_PB_MOINS, 'Virgule : 10 fois trop peu')]),
        (2, 0, [E('{{eval:(k+m)/10;d}}', M_PB_ADDITION, 'Prix et masse additionnés'),
                E('{{eval:m*k/10;d}}', M_PB_TROP, 'Virgule : 10 fois trop'),
                E('{{eval:m*k/1000;d}}', M_PB_MOINS, 'Virgule : 10 fois trop peu')]),
    ],
    # Programmes
    '4aa51892': [
        (1, 0, [E('{{n}}', M_BOUCLE_SEULE, 'Boucle seule'),
                E('{{eval:n+1}}', M_BOUCLE_UNE, 'Une instruction hors boucle oubliée'),
                E('3', M_BOUCLE_LIGNES, 'Lignes écrites comptées')]),
    ],
    'f1295102': [
        (0, 0, [E('{{eval:a*n+b}}', M_DERNIERE, 'Dernière étape oubliée'),
                E('{{eval:c*a*n+b}}', M_ORDRE, 'Étapes dans le désordre')]),
        (1, 0, [E('{{eval:n+a*b-c}}', M_BLOC_TOUT, 'Seul le nombre ajouté multiplié'),
                E('{{eval:(n+a)*b}}', M_DERNIER_BLOC, 'Dernière instruction oubliée')]),
        (2, 0, [E('{{eval:m+b}}', M_DIVISION_OUBLIEE, 'Division oubliée'),
                E('{{eval:(m+10*b)/20;d}}', M_FOIS10_OUBLIE, '× 10 oublié')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponse exacte, message)
# ---------------------------------------------------------------------------------------------


def S(vi, variables, valeur, message):
    return (vi, variables, valeur, message)


VB0 = {'A': 127, 'B': 385}  # 12,7 + 3,85 = 16,55
VB1 = {'n': 7, 'Y': 35}  # 7 + 0,35
VS0 = {'A': 152, 'B': 347}  # 15,2 − 3,47 = 11,73
VS1 = {'n': 10, 'M': 36}  # 10 − 3,6 = 6,4
VS2 = {'a': 8, 'c': 3, 'b': 2, 'd': 4, 'u': 7}  # 8,03 − 2,47 = 5,56
V7D = {'a': 5, 'b': 3, 'd': 2, 'f': 7}  # 5,3 − 2,7 = 2,6
V6A = {'a': 3, 'b': 5, 'd': 7, 'f': 2}  # 13,5 − 7,2 = 6,3
VFF = {'a': 3, 'b': 7, 'd': 8, 'f': 6}  # 3,7 + 8,6 = 12,3
VEC0 = {'w': 34, 'd1': 3, 'd2': 4, 'd3': 5, 'k': 2}  # 34,345 − 2 = 32,345
VEC1 = {'h': 3, 'w': 456, 'd1': 7, 'j': 4, 'k': 3}  # 456,7 − 30 = 426,7 ; N = 456700
V0A = {'a': 3, 'c': 4, 'd': 2, 'h1': 5, 'h2': 6}  # 4,3 + 5,6 + 2,7 = 12,6
V6D0 = {'u': 3, 'D': 25, 'w': 4, 'M': 37}  # 3,25 + 3,7 + 4,75 = 11,7
V6D1 = {'u': 2, 'D': 25, 'w': 1, 's': 3, 'M': 4, 't': 5}  # 2,25 + 3,4 + 1,75 + 5,6 = 13
V85 = {'k': 1, 'A': 46}  # 4,6 + 1,9 = 6,5
VA2 = {'k': 1, 'A': 46}  # 4,6 − 1,9 = 2,7

SPECS = {
    'b586bdf8': [
        S(0, VB0, F(1592, 100), M_PARTIES), S(0, VB0, F(512, 100), M_ALIGNE),
        S(0, VB0, F(1555, 100), M_RETENUE_ADD),
        S(1, VB1, F(42, 100), M_ENTIER),
    ],
    '4b0b03b7': [
        S(0, {'A': 452, 'B': 123}, F(329, 100), M_ALIGNE),  # 45,2 − 1,23 → 3,29
        S(0, VS0, F(1245, 100), M_PARTIES_SOUS), S(0, VS0, F(1273, 100), M_RETENUE_SOUS),
        S(1, VS1, F(76, 10), M_DIXIEMES_RECOPIES), S(1, VS1, F(74, 10), M_RETENUE_ENTIER),
        S(2, VS2, F(644, 100), M_PETIT_GRAND), S(2, VS2, F(566, 100), M_RETENUE_VOISIN),
    ],
    '7d57fb3b': [S(0, V7D, F(34, 10), M_PETIT_GRAND), S(0, V7D, F(36, 10), M_RETENUE_SOUS)],
    '6a16303a': [S(0, V6A, F(143, 10), M_PETIT_GRAND), S(0, V6A, F(163, 10), M_RETENUE_VOISIN)],
    'ff3ee576': [S(0, VFF, F(113, 10), M_RETENUE_DIX), S(0, VFF, F(1113, 100), M_PARTIES)],
    'eca617ae': [
        S(0, VEC0, F(34343, 1000), M_RANG_MILLIEMES), S(0, VEC0, F(34145, 1000), M_RANG_DIXIEMES),
        S(0, VEC0, F(14345, 1000), M_RANG_DIZAINES),
        S(1, VEC1, F(456700 - 3 * 10 ** 3, 1000), M_RANG_VOISIN),
        S(1, VEC1, F(456700 - 3 * 10 ** 5, 1000), M_RANG_VOISIN),
    ],
    '0a93ac99': [
        S(0, V0A, F(116, 10), M_REGROUPE_RETENUE), S(0, V0A, F(117, 10), M_REGROUPE_010),
        S(1, V0A, F(116, 10), M_REGROUPE_RETENUE), S(1, V0A, F(117, 10), M_REGROUPE_010),
    ],
    '6adcd053': [
        S(0, V6D0, F(107, 10), M_REGROUPE_RETENUE), S(0, V6D0, F(837, 100), M_ALIGNE),
        S(1, V6D1, 12, M_REGROUPE_RETENUE_2), S(1, V6D1, 11, M_REGROUPE_RETENUES),
    ],
    '85c1b573': [S(0, V85, F(67, 10), M_COMP_SENS), S(0, V85, F(66, 10), M_COMP_OUBLI),
                 S(0, V85, F(55, 10), M_RETENUE_DIX)],
    'a2ba4759': [S(0, VA2, F(25, 10), M_COMP_SENS_SOUS), S(0, VA2, F(26, 10), M_COMP_OUBLI_SOUS),
                 S(0, VA2, F(37, 10), M_RETENUE_SOUS)],
    'd3348c15': [S(v, {'a': 1, 'b': 1, 'c': '3.2'}, x, m) for v in (0, 1)
                 for x, m in ((32, M_FOIS_10), (F(32, 1000), M_RANG_TROP), (F(302, 100), M_ZERO_GLISSE))],
    '7c1f54d2': [
        S(0, {'a': 2, 'b': 34}, 340, M_FOIS_10), S(0, {'a': 2, 'b': 34}, F(34, 100), M_RANG_TROP),
        S(1, {'a': 3, 'b': 456}, 4560, M_FOIS_10), S(1, {'a': 3, 'b': 456}, F(456, 100), M_RANG_TROP),
    ],
    'bac3e110': [S(v, var, x, m) for v, var, r in ((0, {'a': 2, 'b': 1, 'c': '34.5'}, F(345, 10)), (1, {'c': 45}, F(45)))
                 for x, m in ((r * 100, M_FOIS_100), (r / 10, M_RANG_MOINS), (r / 1000, M_RANG_TROP))],
    '4a097db2': [S(v, var, x, m) for v, var, r in ((0, {'a': 2, 'b': 1, 'c': '34.5'}, F(345, 10)), (1, {'c': 45}, F(45)))
                 for x, m in ((r * 1000, M_FOIS_1000), (r / 100, M_RANG_MOINS), (r / 10000, M_RANG_TROP))],
    'e1b540fa': [S(v, {'a': 2, 'b': '34.5', 'p': 2, 'q': 1}, x, m) for v in (0, 1)
                 for x, m in ((3450, M_FOIS_PUISS), (F(345, 10000), M_RANG_TROP), (F(345, 100), M_RANG_MOINS))],
    'e3d87166': [
        S(1, {'k': 2, 'N': 345}, 10, M_COMPTE_ZEROS), S(1, {'k': 2, 'N': 345}, 1000, M_COMPTE_ZEROS),
        S(1, {'k': 2, 'N': 345}, F(1, 100), M_FACTEUR_RECOPIE),
        S(2, {'k': 2, 'N': 345}, 100, M_DIVISEUR_RECOPIE), S(2, {'k': 2, 'N': 345}, F(1, 1000), M_COMPTE_ZEROS_INV),
        S(2, {'k': 2, 'N': 345}, F(1, 10), M_COMPTE_ZEROS_INV),
        S(3, {'k': 2, 'n': 45}, 4500, M_FOIS_PUISS), S(3, {'k': 2, 'n': 45}, F(45, 1000), M_RANG_TROP),
        S(3, {'k': 2, 'n': 45}, F(45, 10), M_RANG_MOINS),
    ],
    '819df2a9': [S(v, {'a': 1, 'p': 1, 'q': 1, 'b': '3.4'}, x, m) for v in (0, 1)
                 for x, m in ((F(34, 10), M_ZEROS_APRES), (340, M_AVANCE_TROP), (F(34, 100), M_DIVISE_PUISS))],
    '814a46a9': [S(v, {'a': 7, 'b1': 3, 'b2': 6, 'b': '3.6'}, x, m) for v in (0, 1)
                 for x, m in ((F(2142, 100), M_PRODUIT_PARTIES), (252, M_VIRGULE_OUBLIEE), (F(252, 100), M_VIRGULE_TROP))],
    '3c40e59b': [
        S(0, {'a': 7, 'b': 4, 'c': '0.4'}, 28, M_VIRGULE_OUBLIEE),
        S(0, {'a': 7, 'b': 4, 'c': '0.4'}, F(28, 100), M_VIRGULE_TROP),
        S(1, {'a': 7, 'b': 4, 'c': '0.04'}, 28, M_VIRGULE_OUBLIEE),
        S(1, {'a': 7, 'b': 4, 'c': '0.04'}, F(28, 10), M_VIRGULE_MOINS),
    ],
    'ddbce820': [
        S(0, {'a': 2, 'b': 1, 'c': 3, 'd': 1}, F(6, 10), M_UN_FACTEUR),
        S(0, {'a': 2, 'b': 1, 'c': 3, 'd': 1}, F(6, 1000), M_VIRGULE_TROP),
        S(0, {'a': 2, 'b': 1, 'c': 3, 'd': 1}, 6, M_VIRGULE_OUBLIEE),
    ],
    '571ca739': [S(v, {'c': 10, 'b1': 44, 'b2': 6, 'ad1': 1, 'ad2': 38, 'ai1': 1, 'ai2': 18, 'a_dec': 2, 'a_int': 2}, x, m) for v in (0, 1)
                 for x, m in ((F(819748, 1000), M_PRODUIT_RECOPIE), (F(819748, 10), M_AVANCE_TROP))],  # 183,8 × 44,6
    '6268eb21': [
        S(0, {'a': 2, 'b': 2, 'c': 23, 'd': 14}, F(322, 1000), M_VIRGULE_TROP),  # 2,3 × 1,4 = 3,22
        S(0, {'a': 2, 'b': 2, 'c': 23, 'd': 14}, F(322, 10), M_VIRGULE_MOINS),
    ],
    'f5651c7d': [  # deux cases : la réponse juste dans l'autre case
        S(0, {'A': 23, 'B': 14}, [74, F(322, 100)], M_PERIMETRE),
        S(0, {'A': 23, 'B': 14}, [37, F(322, 100)], M_SOMME_COTES),
        S(0, {'A': 23, 'B': 14}, [322, F(322, 10)], M_AIRE_10),
        S(0, {'A': 23, 'B': 14}, [322, F(322, 1000)], M_AIRE_1000),
        S(0, {'A': 23, 'B': 14}, [322, 322], M_AIRE_RECOPIE),
        S(1, {'a': 4, 'b': 3}, [140, F(12, 100)], M_PERIMETRE),
        S(1, {'a': 4, 'b': 3}, [120, F(12, 100)], M_AIRE_10_CM),
        S(1, {'a': 4, 'b': 3}, [1200, F(12, 10)], M_AIRE_DECIMALE_M),
        S(1, {'a': 4, 'b': 3}, [1200, 1200], M_AIRE_RECOPIE),
        S(1, {'a': 4, 'b': 3}, [1200, F(12, 1000)], M_AIRE_DECIMALE_M),
    ],
    '9826af8b': [S(v, {'a': 7}, x, m) for v in range(4) for x, m in ((1400, M_LU_5), (560, M_DOUBLE))],
    '4b543657': [S(v, {'a': '0.25', 'b': 40, 'c': 7}, x, m) for v in range(6)
                 for x, m in ((700, M_DIX_PAS_CENT), (7, M_DIX_PAS_UN))],
    '918598f5': [S(v, {'a': 25, 'b': 4, 'p': 1, 'q': 2, 'c': '3.45'}, x, m) for v in range(6)
                 for x, m in ((F(345, 10), M_CENT_PAS_DIX), (3450, M_CENT_PAS_MILLE), (F(345, 100), M_ZEROS_APRES_100))],
    '341cdac0': [S(v, {'a': 7}, x, m) for v in (0, 1) for x, m in ((14, M_DOUBLE), (35, M_LU_5_A))],
    '04586513': [S(v, {'a': 4, 'b': 6, 'c': '4.6'}, x, m) for v in (0, 1)
                 for x, m in ((F(92, 10), M_DOUBLE), (23, M_LU_5_A), (F(26, 10), M_MOITIE_ENTIERE))],
    'e8db6091': [S(v, {'a': 4}, x, m) for v in (0, 1)
                 for x, m in ((F(55, 10), M_AJOUTE_15), (F(45, 10), M_AJOUTE_05), (60, M_VIRGULE_15))],
    '7607426e': [S(v, {'a': 4}, x, m) for v in (0, 1)
                 for x, m in ((F(85, 10), M_ENTIER_25), (100, M_VIRGULE_25), (F(65, 10), M_AJOUTE_25))],
    '0fad085e': [
        S(0, {'q': 1, 't': 34}, 34, M_FOIS5_SANS_MOITIE), S(0, {'q': 1, 't': 34}, F(17, 10), M_FOIS5_SANS_10),
        S(0, {'q': 1, 't': 34}, 170, M_FOIS5_VIRGULE),
        S(1, {'q': 2, 't': 146}, F(146, 10), M_FOIS5_SANS_MOITIE), S(1, {'q': 2, 't': 146}, F(73, 100), M_FOIS5_SANS_10),
        S(1, {'q': 2, 't': 146}, 730, M_FOIS5_VIRGULE),
    ],
    '4643ed4a': [
        S(0, {'a': 3, 'b': 4}, 120, M_ZERO_PERDU), S(0, {'a': 3, 'b': 4}, 12000, M_ZERO_TROP),
        S(0, {'a': 3, 'b': 4}, 12, M_ZEROS_OUBLIES),
    ],
    '32b7a9bc': [
        S(0, {'f': 0, 'h': 12, 'k': 24, 'pk': 240, 'j': 1}, F(39, 10), M_PB_ADDITION),  # 2,40 € × 1,5 kg = 3,6
        S(0, {'f': 0, 'h': 12, 'k': 24, 'pk': 240, 'j': 1}, 36, M_PB_TROP),
        S(0, {'f': 0, 'h': 12, 'k': 24, 'pk': 240, 'j': 1}, F(36, 100), M_PB_MOINS),
        S(1, {'P': 175, 't': 2, 'L': 20}, F(2175, 100), M_PB_ADDITION),  # 1,75 € × 20 L = 35
        S(1, {'P': 175, 't': 2, 'L': 20}, 350, M_PB_TROP),
        S(1, {'P': 175, 't': 2, 'L': 20}, F(35, 10), M_PB_MOINS),
        S(2, {'h': 12, 'k': 24, 'pk': 240, 'sm': 1, 'm': 5}, F(29, 10), M_PB_ADDITION),  # 2,40 € × 0,5 kg = 1,2
        S(2, {'h': 12, 'k': 24, 'pk': 240, 'sm': 1, 'm': 5}, 12, M_PB_TROP),
        S(2, {'h': 12, 'k': 24, 'pk': 240, 'sm': 1, 'm': 5}, F(12, 100), M_PB_MOINS),
    ],
    '4aa51892': [S(1, {'n': 5}, x, m) for x, m in ((5, M_BOUCLE_SEULE), (6, M_BOUCLE_UNE), (3, M_BOUCLE_LIGNES))],
    'f1295102': [
        S(0, {'n': 4, 'a': 3, 'b': 5, 'c': 2}, 17, M_DERNIERE), S(0, {'n': 4, 'a': 3, 'b': 5, 'c': 2}, 29, M_ORDRE),
        S(1, {'n': 4, 'a': 3, 'b': 2, 'c': 5}, 5, M_BLOC_TOUT), S(1, {'n': 4, 'a': 3, 'b': 2, 'c': 5}, 14, M_DERNIER_BLOC),
        S(2, {'m': 37, 'b': 5}, 42, M_DIVISION_OUBLIEE), S(2, {'m': 37, 'b': 5}, F(87, 20), M_FOIS10_OUBLIE),
    ],
}


def spec_json(vi, variables, valeur, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': [fr(x) for x in valeur] if isinstance(valeur, list) else [fr(valeur)],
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
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
