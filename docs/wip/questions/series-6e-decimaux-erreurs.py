"""Ajoute les erreurs prévues aux 16 modèles publiés repris dans les séries du chapitre des décimaux (6e).

Chantier series-6e-decimaux, section « Erreurs prévues des modèles publiés » du journal ; phase 0 validée par
David le 2026-12-13. Source : l'instantané de prod `scripts/questions/6e-series-decimaux-publies/` (export du
2026-12-13) ; sortie : `scripts/questions/6e-series-decimaux-erreurs/`, lot `decimaux-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Formules en nombres entiers (x = N/1000…) : `floor(x*10)` en flottant se trompe (0,29 × 100 = 28,99…).
Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-6e-decimaux-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/6e-series-decimaux-publies'
SORTIE = 'scripts/questions/6e-series-decimaux-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_INV_BAS = 'Tu as inversé les bornes : la borne de gauche est la plus petite.'
M_INV_HAUT = 'Tu as inversé les bornes : la borne de droite est la plus grande.'
M_RECOPIE_ENC = 'Tu as recopié le nombre : la borne s\'arrête au rang demandé.'
M_ENC_UNITE = 'Tu as encadré à l\'unité : relis la précision demandée.'
M_ENC_DIXIEME = 'Tu as encadré au dixième : ici, on demande le centième.'
M_PLUS_UN = 'Tu as ajouté 1 au dernier chiffre du nombre : la borne s\'arrête au rang demandé.'
M_RETENUE_ENC = 'Après 9 dixièmes vient l\'unité suivante : 10 dixièmes font 1 unité.'

M_ZERO_TROP = 'Tu as mis un zéro de trop : d\'un rang au suivant, on multiplie par 10.'
M_ZERO_MOINS = 'Il manque un zéro : compte les rangs qui séparent les deux unités.'
M_DIVISE = 'Tu as divisé : une grande unité contient plusieurs petites unités.'
M_MULTIPLIE = 'Tu as multiplié : il faut moins de grandes unités que de petites.'
M_RECOPIE_CONV = 'Tu as recopié le nombre : il faut le convertir dans l\'autre unité.'
M_UN_ZERO_SEUL = 'Tu n\'as enlevé qu\'un zéro : compte les rangs qui séparent les deux unités.'
M_TOUT_RECOPIE = 'Tu as recopié tout le nombre : fais des paquets de 10 pour passer à l\'unité supérieure.'
M_INVERSE_CHIFFRES = 'Tu as inversé les deux chiffres : les paquets de 10 vont dans la plus grande unité.'
M_FRAC_TROP = 'Tu as mis un zéro de trop après la virgule.'
M_FRAC_MOINS = 'Il manque un zéro après la virgule.'
M_FRAC_DENOM = 'Tu as écrit le dénominateur : ce nombre est plus petit que 1.'
M_FRAC_DIVISE = 'Tu as divisé au lieu de multiplier : le numérateur est plus grand que 1.'

M_TRONQUE = 'Tu as tronqué : regarde le chiffre suivant pour prendre la valeur la plus proche.'
M_EXCES = 'Tu as pris la valeur du dessus : le chiffre suivant est plus petit que 5.'
M_MAUVAIS_RANG = 'Tu as arrondi au mauvais rang : relis la précision demandée.'
M_UNITE_DECIMALES = 'Tu as gardé des chiffres après la virgule : l\'arrondi à l\'unité est un nombre entier.'
M_ARR_RETENUE = 'Attention à la retenue : après 9 unités vient la dizaine suivante.'
M_ARR_510 = 'Après 9 dixièmes vient l\'unité suivante : on ne peut pas écrire 10 dixièmes.'
M_ARR_CENTIEMES = 'Tu as gardé les centièmes : l\'arrondi au dixième n\'a qu\'un chiffre après la virgule.'

M_PAS_CENTIEME = 'Ici, chaque petit intervalle vaut un dixième, pas un centième.'
M_PAS_UNITE = 'Chaque petit intervalle ne vaut pas une unité : l\'unité est partagée en plusieurs parts.'
M_TRAITS = ('Tu as compté les graduations, celle de départ comprise : compte plutôt les bonds d\'une'
            ' graduation à la suivante.')
M_PAS_DIXIEME_2 = 'Ici, chaque petit intervalle vaut un centième : le dixième est partagé en 10.'
M_PAS_MILLIEME_2 = 'Ici, chaque petit intervalle vaut un centième, pas un millième.'
M_PAS_CENTIEME_3 = 'Ici, chaque petit intervalle vaut un millième : le centième est partagé en 10.'
M_PAS_PARTS = 'Ici, l\'unité n\'est pas partagée en 10 : compte en combien de parts elle est partagée.'

M_CHIFFRE_SEUL = 'Tu as donné le chiffre de ce rang : le nombre compte aussi tout ce qui est à sa gauche.'
M_TROP_TOT = 'Tu t\'es arrêté un rang trop tôt : garde les chiffres jusqu\'au rang demandé.'
M_TROP_LOIN = 'Tu es allé un rang trop loin : arrête-toi au rang demandé.'
M_DIVISION_EXACTE = 'On compte un nombre entier de paquets : pas de virgule dans la réponse.'
M_PARTIE_DEC = 'Tu n\'as compté que les chiffres après la virgule : les unités contiennent aussi des dixièmes.'
M_GAUCHE = 'Tu as pris le chiffre du rang juste à gauche.'
M_DROITE = 'Tu as pris le chiffre du rang juste à droite.'
M_SYMETRIQUE = ('Tu as confondu les rangs de part et d\'autre de la virgule : les dizaines sont avant,'
                ' les dixièmes après.')
M_NOMBRE_DE = 'Tu as donné le nombre de paquets de ce rang : on demande un seul chiffre.'
M_VALEUR_CHIFFRE = 'Tu as donné le chiffre seul : dis combien d\'unités il représente, selon son rang.'

M_CLASSES = 'Chaque classe s\'écrit avec trois chiffres : complète-la avec des zéros, même vide.'
M_TROIS_TROP = 'Tu as mis trois zéros de trop.'
M_TROIS_MOINS = 'Il manque trois zéros : une classe compte trois chiffres.'
M_DEUX_ZEROS = 'Une classe compte trois chiffres : il faut trois zéros, pas deux.'

M_ZERO_OUBLIE = 'Tu as oublié un zéro : chaque chiffre doit être à son rang (dixièmes, centièmes, millièmes).'
M_RANG_LOIN = 'Tu as placé le dernier chiffre un rang trop loin : relis le rang annoncé.'


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

DIX_X_V1 = '{{eval:(N+1)/1000;d}}'

ERREURS = {
    # Encadrer un nombre décimal (x = N/1000 ; v2 : x en …9d)
    '030e3554': [
        (0, 0, [E('{{h}}', M_INV_BAS, 'Bornes inversées'), E('{{x}}', M_RECOPIE_ENC, 'Nombre recopié'),
                E('{{a}}', M_ENC_UNITE, 'Encadré à l\'unité')]),
        (0, 1, [E('{{g}}', M_INV_HAUT, 'Bornes inversées'), E(DIX_X_V1, M_PLUS_UN, '1 ajouté au dernier chiffre'),
                E('{{eval:a+1}}', M_ENC_UNITE, 'Encadré à l\'unité')]),
        (1, 0, [E('{{h}}', M_INV_BAS, 'Bornes inversées'), E('{{x}}', M_RECOPIE_ENC, 'Nombre recopié'),
                E('{{a}}', M_ENC_UNITE, 'Encadré à l\'unité')]),
        (1, 1, [E('{{g}}', M_INV_HAUT, 'Bornes inversées'),
                E('{{if:k==1|{{eval:a+0.1;d}}|{{h}}}}', M_RETENUE_ENC, 'Retenue oubliée (« 5,10 »)'),
                E('{{if:k==1|{{eval:(100*a+90+d+1)/100;d}}|{{eval:(1000*a+100*b+90+d+1)/1000;d}}}}', M_PLUS_UN,
                  '1 ajouté au dernier chiffre')]),
    ],
    # Encadrer au dixième (CM2) : d = a,bc
    '32724446': [
        (0, 0, [E('{{eval:(10*a+b+1)/10;d}}', M_INV_BAS, 'Bornes inversées'),
                E('{{eval:(100*a+10*b+c)/100;d}}', M_RECOPIE_ENC, 'Nombre recopié'),
                E('{{a}}', M_ENC_UNITE, 'Encadré à l\'unité')]),
        (0, 1, [E('{{eval:(10*a+b)/10;d}}', M_INV_HAUT, 'Bornes inversées'),
                E('{{eval:(100*a+10*b+c+1)/100;d}}', M_PLUS_UN, '1 ajouté au dernier chiffre'),
                E('{{eval:a+1}}', M_ENC_UNITE, 'Encadré à l\'unité')]),
    ],
    # Encadrer au centième (CM2) : f = a,bcd
    '6379fa20': [
        (0, 0, [E('{{eval:(100*a+10*b+c+1)/100;d}}', M_INV_BAS, 'Bornes inversées'),
                E('{{eval:(1000*a+100*b+10*c+d)/1000;d}}', M_RECOPIE_ENC, 'Nombre recopié'),
                E('{{eval:(10*a+b)/10;d}}', M_ENC_DIXIEME, 'Encadré au dixième')]),
        (0, 1, [E('{{eval:(100*a+10*b+c)/100;d}}', M_INV_HAUT, 'Bornes inversées'),
                E('{{eval:(1000*a+100*b+10*c+d+1)/1000;d}}', M_PLUS_UN, '1 ajouté au dernier chiffre'),
                E('{{eval:(10*a+b+1)/10;d}}', M_ENC_DIXIEME, 'Encadré au dixième')]),
    ],
    # Unités, dixièmes, centièmes, millièmes (CM2)
    '25b269de': [
        (0, 0, [E('{{eval:10^(p+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:10^(p-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{eval:10^(-p);d}}', M_DIVISE, 'Division au lieu de multiplication')]),
        (1, 0, [E('{{eval:k*10^(p+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:k*10^(p-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{eval:k*10^(-p);d}}', M_DIVISE, 'Division au lieu de multiplication')]),
        (2, 0, [E('{{eval:k*10^(2*p)}}', M_MULTIPLIE, 'Multiplication au lieu de division'),
                E('{{eval:k*10^p}}', M_RECOPIE_CONV, 'Nombre recopié'),
                E('{{eval:k*10^(p-1)}}', M_UN_ZERO_SEUL, 'Un seul zéro enlevé')]),
        (3, 0, [E('{{n}}', M_TOUT_RECOPIE, 'Nombre recopié'),
                E('{{r}}', M_INVERSE_CHIFFRES, 'Chiffres inversés')]),
        (3, 1, [E('{{n}}', M_TOUT_RECOPIE, 'Nombre recopié'),
                E('{{t}}', M_INVERSE_CHIFFRES, 'Chiffres inversés')]),
    ],
    # Liens entre les unités de numération (v1 à v5)
    '2c5bae8f': [
        (0, 0, [E('{{eval:10^(p+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:10^(p-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{eval:10^(-p);d}}', M_DIVISE, 'Division au lieu de multiplication')]),
        (1, 0, [E('{{eval:k*10^(p+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:k*10^(p-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{eval:k*10^(-p);d}}', M_DIVISE, 'Division au lieu de multiplication')]),
        (2, 0, [E('{{eval:k*10^(2*p)}}', M_MULTIPLIE, 'Multiplication au lieu de division'),
                E('{{eval:k*10^p}}', M_RECOPIE_CONV, 'Nombre recopié'),
                E('{{eval:k*10^(p-1)}}', M_UN_ZERO_SEUL, 'Un seul zéro enlevé')]),
        (3, 0, [E('{{eval:10^(-m-1);d}}', M_FRAC_TROP, 'Un zéro de trop après la virgule'),
                E('{{eval:10^(1-m);d}}', M_FRAC_MOINS, 'Un zéro de moins après la virgule'),
                E('{{eval:10^m}}', M_FRAC_DENOM, 'Dénominateur recopié')]),
        (4, 0, [E('{{eval:10^(b-a+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:10^(b-a-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{eval:10^(a-b);d}}', M_FRAC_DIVISE, 'Division au lieu de multiplication')]),
    ],
    # Arrondir un quotient, arrondir π
    '36991abb': [
        (0, 0, [E('{{eval:floor(a*10^k/3)/10^k;d}}', M_TRONQUE, 'Troncature'),
                E('{{eval:(floor(a*10^k/3)+1)/10^k;d}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:round(a*10^(3-k)/3)/10^(3-k);d}}', M_MAUVAIS_RANG, 'Mauvais rang')]),
        (1, 0, [E('{{eval:floor(a*10^k/9)/10^k;d}}', M_TRONQUE, 'Troncature'),
                E('{{eval:(floor(a*10^k/9)+1)/10^k;d}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:round(a*10^(3-k)/9)/10^(3-k);d}}', M_MAUVAIS_RANG, 'Mauvais rang')]),
        (2, 0, [E('{{if:k==0|4|{{if:k==1|3.2|3.15}}}}', M_EXCES, 'Valeur du dessus'),
                E('{{if:k==0|3.1|{{if:k==1|3.14|3.1}}}}', M_MAUVAIS_RANG, 'Mauvais rang')]),
    ],
    # Repérer un point par un nombre décimal (CM2)
    '4a2edffb': [
        (0, 0, [E('{{eval:(100*q+k)/100;d}}', M_PAS_CENTIEME, 'Intervalle lu 0,01'),
                E('{{eval:q+k}}', M_PAS_UNITE, 'Intervalle lu 1'),
                E('{{eval:(10*q+k+1)/10;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
        (1, 0, [E('{{eval:(10*a+b+k)/10;d}}', M_PAS_DIXIEME_2, 'Intervalle lu 0,1'),
                E('{{eval:(1000*a+100*b+k)/1000;d}}', M_PAS_MILLIEME_2, 'Intervalle lu 0,001'),
                E('{{eval:(100*a+10*b+k+1)/100;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
        (2, 0, [E('{{eval:(100*a+c+k)/100;d}}', M_PAS_CENTIEME_3, 'Intervalle lu 0,01'),
                E('{{eval:(1000*a+10*c+k+1)/1000;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
    ],
    # Repérer un nombre décimal (v1 à v3)
    '8adac6d1': [
        (0, 0, [E('{{eval:(100*n+k)/100;d}}', M_PAS_CENTIEME, 'Intervalle lu 0,01'),
                E('{{eval:n+k}}', M_PAS_UNITE, 'Intervalle lu 1'),
                E('{{eval:(10*n+k+1)/10;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
        (1, 0, [E('{{eval:(10*a+b+k)/10;d}}', M_PAS_DIXIEME_2, 'Intervalle lu 0,1'),
                E('{{eval:(1000*a+100*b+k)/1000;d}}', M_PAS_MILLIEME_2, 'Intervalle lu 0,001'),
                E('{{eval:(100*a+10*b+k+1)/100;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
        (2, 0, [E('{{eval:k/10;d}}', M_PAS_PARTS, 'Intervalle lu 0,1'),
                E('{{k}}', M_PAS_UNITE, 'Intervalle lu 1'),
                E('{{eval:(k+1)/q;d}}', M_TRAITS, 'Graduations comptées au lieu des intervalles')]),
    ],
    # Le nombre de dizaines, de centièmes… (v1, v2)
    '4bcbbaae': [
        (0, 0, [E('{{eval:mod(floor(n/10^k),10)}}', M_CHIFFRE_SEUL, 'Chiffre du rang au lieu du nombre'),
                E('{{eval:floor(n/10^(k+1))}}', M_TROP_TOT, 'Arrêté un rang trop tôt'),
                E('{{eval:floor(n/10^(k-1))}}', M_TROP_LOIN, 'Allé un rang trop loin'),
                E('{{eval:n/10^k;d}}', M_DIVISION_EXACTE, 'Division exacte (virgule)')]),
        (1, 0, [E('{{eval:mod(floor(N/10^(m-k)),10)}}', M_CHIFFRE_SEUL, 'Chiffre du rang au lieu du nombre'),
                E('{{eval:mod(floor(N/10^(m-k)),10^k)}}', M_PARTIE_DEC, 'Partie décimale seule'),
                E('{{eval:N/10^(m-k);d}}', M_DIVISION_EXACTE, 'Division exacte (virgule)')]),
    ],
    # Le chiffre d'un rang (v1, v2)
    '4d825d44': [
        (0, 0, [E('{{eval:mod(floor(n/10^(r+1)),10)}}', M_GAUCHE, 'Rang de gauche'),
                E('{{eval:mod(floor(n/10^(r-1)),10)}}', M_DROITE, 'Rang de droite'),
                E('{{eval:floor(n/10^r)}}', M_NOMBRE_DE, 'Nombre de … au lieu du chiffre')]),
        (1, 0, [E('{{eval:mod(floor(N/10^(t+1)),10)}}', M_GAUCHE, 'Rang de gauche'),
                E('{{eval:mod(floor(N/10^(t-1)),10)}}', M_DROITE, 'Rang de droite'),
                E('{{eval:mod(floor(N/10^(6-t)),10)}}', M_SYMETRIQUE, 'Dizaines et dixièmes confondus')]),
    ],
    # Connaître la position décimale (CM2) : j = h g f d , c b a
    '5cc22ecd': [
        (0, 0, [E('{{b}}', M_GAUCHE, 'Rang de gauche'), E('{{h}}', M_SYMETRIQUE, 'Millièmes et milliers confondus')]),
        (1, 0, [E('{{c}}', M_GAUCHE, 'Rang de gauche'), E('{{a}}', M_DROITE, 'Rang de droite'),
                E('{{g}}', M_SYMETRIQUE, 'Centièmes et centaines confondus')]),
        (2, 0, [E('{{d}}', M_GAUCHE, 'Rang de gauche'), E('{{b}}', M_DROITE, 'Rang de droite'),
                E('{{f}}', M_SYMETRIQUE, 'Dixièmes et dizaines confondus')]),
        (3, 0, [E('{{f}}', M_GAUCHE, 'Rang de gauche'), E('{{c}}', M_DROITE, 'Rang de droite')]),
        (4, 0, [E('{{g}}', M_GAUCHE, 'Rang de gauche'), E('{{d}}', M_DROITE, 'Rang de droite'),
                E('{{c}}', M_SYMETRIQUE, 'Dizaines et dixièmes confondus')]),
        (5, 0, [E('{{h}}', M_GAUCHE, 'Rang de gauche'), E('{{f}}', M_DROITE, 'Rang de droite'),
                E('{{b}}', M_SYMETRIQUE, 'Centaines et centièmes confondus')]),
        (6, 0, [E('{{g}}', M_DROITE, 'Rang de droite'), E('{{a}}', M_SYMETRIQUE, 'Milliers et millièmes confondus')]),
    ],
    # La valeur d'un chiffre (CM2, v1, v2)
    '8e1f6003': [
        (0, 0, [E('{{eval:mod(floor(n/10^(r+1)),10)}}', M_GAUCHE, 'Rang de gauche'),
                E('{{eval:mod(floor(n/10^(r-1)),10)}}', M_DROITE, 'Rang de droite'),
                E('{{eval:floor(n/10^r)}}', M_NOMBRE_DE, 'Nombre de … au lieu du chiffre')]),
        (1, 0, [E('{{eval:ch*10^(r+1)}}', M_ZERO_TROP, 'Un zéro de trop'),
                E('{{eval:ch*10^(r-1)}}', M_ZERO_MOINS, 'Un zéro de moins'),
                E('{{ch}}', M_VALEUR_CHIFFRE, 'Chiffre seul')]),
    ],
    # Grands nombres jusqu'aux milliards (v1, v2)
    '8d7edbde': [
        (0, 0, [E('{{eval:((G*10^sM+M)*10^sK+K)*10^sU+U}}', M_CLASSES, 'Classes écrites sans leurs zéros')]),
        (1, 0, [E('{{eval:k*f*1000}}', M_TROIS_TROP, 'Trois zéros de trop'),
                E('{{eval:k*f/1000}}', M_TROIS_MOINS, 'Trois zéros de moins'),
                E('{{eval:k*100}}', M_DEUX_ZEROS, 'Deux zéros au lieu de trois')]),
    ],
    # Lire et écrire un nombre décimal (CM2, v1, v2)
    'bc2cc245': [
        (0, 0, [E('{{if:n<10|{{eval:a+n/10;d}}|{{if:n<100|{{eval:a+n/100;d}}|{{eval:a+n/1000;d}}}}}}',
                  M_ZERO_OUBLIE, 'Zéro oublié'),
                E('{{if:p<3|{{eval:a+n/(10*d);d}}|{{x}}}}', M_RANG_LOIN, 'Dernier chiffre un rang trop loin')]),
        (1, 0, [E('{{if:t==0|{{eval:a+(10*u+v)/100;d}}|{{eval:a+(10*t+v)/100;d}}}}', M_ZERO_OUBLIE,
                  'Zéro oublié')]),
    ],
    # Arrondir un nombre décimal à l'unité (CM2, v1, v2)
    'e28629a0': [
        (0, 0, [E('{{a}}', M_TRONQUE, 'Troncature'), E('{{eval:a+1}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:(10*a+round(D/10^(k-1)))/10;d}}', M_UNITE_DECIMALES, 'Chiffres après la virgule')]),
        (1, 0, [E('{{a}}', M_TRONQUE, 'Troncature'), E('{{eval:a+1}}', M_EXCES, 'Valeur du dessus'),
                E('{{if:g==2|{{eval:a-9}}|{{v}}}}', M_ARR_RETENUE, 'Retenue oubliée (39,7 → 30)')]),
    ],
    # Arrondir un nombre décimal (v1 à v4)
    'e75cb1a3': [
        (0, 0, [E('{{a}}', M_TRONQUE, 'Troncature'), E('{{eval:a+1}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:(10*a+round(D/10))/10;d}}', M_UNITE_DECIMALES, 'Chiffres après la virgule')]),
        (1, 0, [E('{{eval:a+floor(D/100)/10;d}}', M_TRONQUE, 'Troncature'),
                E('{{eval:a+(floor(D/100)+1)/10;d}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:a+round(D/10)/100;d}}', M_MAUVAIS_RANG, 'Arrondi au centième'),
                E('{{eval:a+round(D/1000)}}', M_MAUVAIS_RANG, 'Arrondi à l\'unité')]),
        (2, 0, [E('{{eval:a+floor(D/10)/100;d}}', M_TRONQUE, 'Troncature'),
                E('{{eval:a+(floor(D/10)+1)/100;d}}', M_EXCES, 'Valeur du dessus'),
                E('{{eval:a+round(D/100)/10;d}}', M_MAUVAIS_RANG, 'Arrondi au dixième')]),
        (3, 0, [E('{{eval:a+0.1;d}}', M_ARR_510, 'Retenue oubliée (« 5,10 »)'),
                E('{{eval:a+0.9;d}}', M_TRONQUE, 'Troncature'),
                E('{{eval:(100*a+90+d)/100;d}}', M_ARR_CENTIEMES, 'Centièmes gardés')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Specs : (variation, variables, réponses, message) — une par erreur prévue
# ---------------------------------------------------------------------------------------------

def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


V030_1 = {'k': 1, 'a': 3, 'D': 472}
V030_2 = {'k': 1, 'a': 5, 'b': 0, 'd': 6}
V327 = {'a': 3, 'b': 4, 'c': 7}
V637 = {'a': 2, 'b': 3, 'c': 4, 'd': 7}
V5CC = {'a': 7, 'b': 6, 'c': 5, 'd': 4, 'f': 3, 'g': 2, 'h': 1}
V8D7 = {'G': 3, 'sM': 2, 'M1': 1, 'M2': 40, 'M3': 100, 'sK': 0, 'K1': 1, 'K2': 10, 'K3': 100, 'sU': 1,
        'U1': 7, 'U2': 10, 'U3': 100}

SPECS = {
    '030e3554': [
        S(0, V030_1, ['3,5', '3,5'], M_INV_BAS), S(0, V030_1, ['3,472', '3,5'], M_RECOPIE_ENC),
        S(0, V030_1, ['3', '3,5'], M_ENC_UNITE),
        S(0, V030_1, ['3,4', '3,4'], M_INV_HAUT), S(0, V030_1, ['3,4', '3,473'], M_PLUS_UN),
        S(0, V030_1, ['3,4', '4'], M_ENC_UNITE),
        S(1, V030_2, ['6', '6'], M_INV_BAS), S(1, V030_2, ['5,96', '6'], M_RECOPIE_ENC),
        S(1, V030_2, ['5', '6'], M_ENC_UNITE),
        S(1, V030_2, ['5,9', '5,9'], M_INV_HAUT), S(1, V030_2, ['5,9', '5,1'], M_RETENUE_ENC),
        S(1, V030_2, ['5,9', '5,97'], M_PLUS_UN),
    ],
    '32724446': [
        S(0, V327, ['3,5', '3,5'], M_INV_BAS), S(0, V327, ['3,47', '3,5'], M_RECOPIE_ENC),
        S(0, V327, ['3', '3,5'], M_ENC_UNITE),
        S(0, V327, ['3,4', '3,4'], M_INV_HAUT), S(0, V327, ['3,4', '3,48'], M_PLUS_UN),
        S(0, V327, ['3,4', '4'], M_ENC_UNITE),
    ],
    '6379fa20': [
        S(0, V637, ['2,35', '2,35'], M_INV_BAS), S(0, V637, ['2,347', '2,35'], M_RECOPIE_ENC),
        S(0, V637, ['2,3', '2,35'], M_ENC_DIXIEME),
        S(0, V637, ['2,34', '2,34'], M_INV_HAUT), S(0, V637, ['2,34', '2,348'], M_PLUS_UN),
        S(0, V637, ['2,34', '2,4'], M_ENC_DIXIEME),
    ],
    '25b269de': [
        S(0, {'u': 2, 'w': 0}, ['1000'], M_ZERO_TROP), S(0, {'u': 2, 'w': 0}, ['10'], M_ZERO_MOINS),
        S(0, {'u': 2, 'w': 0}, ['0,01'], M_DIVISE),
        S(1, {'k': 3, 'u': 2, 'w': 0}, ['3000'], M_ZERO_TROP), S(1, {'k': 3, 'u': 2, 'w': 0}, ['30'], M_ZERO_MOINS),
        S(1, {'k': 3, 'u': 2, 'w': 0}, ['0,03'], M_DIVISE),
        S(2, {'k': 4, 'u': 2, 'w': 0}, ['40000'], M_MULTIPLIE), S(2, {'k': 4, 'u': 2, 'w': 0}, ['400'], M_RECOPIE_CONV),
        S(2, {'k': 4, 'u': 2, 'w': 0}, ['40'], M_UN_ZERO_SEUL),
        S(3, {'w': 1, 't': 4, 'r': 7}, ['47', '7'], M_TOUT_RECOPIE),
        S(3, {'w': 1, 't': 4, 'r': 7}, ['7', '7'], M_INVERSE_CHIFFRES),
        S(3, {'w': 1, 't': 4, 'r': 7}, ['4', '47'], M_TOUT_RECOPIE),
        S(3, {'w': 1, 't': 4, 'r': 7}, ['4', '4'], M_INVERSE_CHIFFRES),
    ],
    '2c5bae8f': [
        S(0, {'u': 3, 'w': 1}, ['1000'], M_ZERO_TROP), S(0, {'u': 3, 'w': 1}, ['10'], M_ZERO_MOINS),
        S(0, {'u': 3, 'w': 1}, ['0,01'], M_DIVISE),
        S(1, {'k': 3, 'u': 3, 'w': 1}, ['3000'], M_ZERO_TROP), S(1, {'k': 3, 'u': 3, 'w': 1}, ['30'], M_ZERO_MOINS),
        S(1, {'k': 3, 'u': 3, 'w': 1}, ['0,03'], M_DIVISE),
        S(2, {'k': 4, 'u': 3, 'w': 1}, ['40000'], M_MULTIPLIE), S(2, {'k': 4, 'u': 3, 'w': 1}, ['400'], M_RECOPIE_CONV),
        S(2, {'k': 4, 'u': 3, 'w': 1}, ['40'], M_UN_ZERO_SEUL),
        S(3, {'m': 2}, ['0,001'], M_FRAC_TROP), S(3, {'m': 2}, ['0,1'], M_FRAC_MOINS),
        S(3, {'m': 2}, ['100'], M_FRAC_DENOM),
        S(4, {'a': 1, 'b': 3}, ['1000'], M_ZERO_TROP), S(4, {'a': 1, 'b': 3}, ['10'], M_ZERO_MOINS),
        S(4, {'a': 1, 'b': 3}, ['0,01'], M_FRAC_DIVISE),
    ],
    '36991abb': [
        S(0, {'a': 2, 'k': 1}, ['0,6'], M_TRONQUE), S(0, {'a': 1, 'k': 1}, ['0,4'], M_EXCES),
        S(0, {'a': 1, 'k': 1}, ['0,33'], M_MAUVAIS_RANG),
        S(1, {'a': 5, 'k': 1}, ['0,5'], M_TRONQUE), S(1, {'a': 1, 'k': 1}, ['0,2'], M_EXCES),
        S(1, {'a': 1, 'k': 1}, ['0,11'], M_MAUVAIS_RANG),
        S(2, {'k': 1}, ['3,2'], M_EXCES), S(2, {'k': 1}, ['3,14'], M_MAUVAIS_RANG),
    ],
    '4a2edffb': [
        S(0, {'q': 2, 'k': 3}, ['2,03'], M_PAS_CENTIEME), S(0, {'q': 2, 'k': 3}, ['5'], M_PAS_UNITE),
        S(0, {'q': 2, 'k': 3}, ['2,4'], M_TRAITS),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['4,1'], M_PAS_DIXIEME_2),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['3,407'], M_PAS_MILLIEME_2),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['3,48'], M_TRAITS),
        S(2, {'a': 3, 'c': 45, 'k': 6}, ['3,51'], M_PAS_CENTIEME_3),
        S(2, {'a': 3, 'c': 45, 'k': 6}, ['3,457'], M_TRAITS),
    ],
    '8adac6d1': [
        S(0, {'n': 2, 'k': 3}, ['2,03'], M_PAS_CENTIEME), S(0, {'n': 2, 'k': 3}, ['5'], M_PAS_UNITE),
        S(0, {'n': 2, 'k': 3}, ['2,4'], M_TRAITS),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['4,1'], M_PAS_DIXIEME_2),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['3,407'], M_PAS_MILLIEME_2),
        S(1, {'a': 3, 'b': 4, 'k': 7}, ['3,48'], M_TRAITS),
        S(2, {'q': 4, 'k': 3}, ['0,3'], M_PAS_PARTS), S(2, {'q': 4, 'k': 3}, ['3'], M_PAS_UNITE),
        S(2, {'q': 4, 'k': 3}, ['1'], M_TRAITS),
    ],
    '4bcbbaae': [
        S(0, {'c': 4, 'n': 4567, 'k': 1}, ['6'], M_CHIFFRE_SEUL),
        S(0, {'c': 4, 'n': 4567, 'k': 1}, ['45'], M_TROP_TOT),
        S(0, {'c': 4, 'n': 4567, 'k': 1}, ['4567'], M_TROP_LOIN),
        S(0, {'c': 4, 'n': 4567, 'k': 1}, ['456,7'], M_DIVISION_EXACTE),
        S(1, {'d': 3, 'N': 347, 'm': 2, 'k': 1}, ['4'], M_CHIFFRE_SEUL),
        S(1, {'d': 3, 'N': 347, 'm': 2, 'k': 2}, ['47'], M_PARTIE_DEC),
        S(1, {'d': 3, 'N': 347, 'm': 2, 'k': 1}, ['34,7'], M_DIVISION_EXACTE),
    ],
    '4d825d44': [
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['8'], M_GAUCHE),
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['6'], M_DROITE),
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['35281'], M_NOMBRE_DE),
        S(1, {'p': 234, 'q': 567, 't': 2}, ['4'], M_GAUCHE),
        S(1, {'p': 234, 'q': 567, 't': 2}, ['6'], M_DROITE),
        S(1, {'p': 234, 'q': 567, 't': 2}, ['3'], M_SYMETRIQUE),
    ],
    '5cc22ecd': [
        S(0, V5CC, ['6'], M_GAUCHE), S(0, V5CC, ['1'], M_SYMETRIQUE),
        S(1, V5CC, ['5'], M_GAUCHE), S(1, V5CC, ['7'], M_DROITE), S(1, V5CC, ['2'], M_SYMETRIQUE),
        S(2, V5CC, ['4'], M_GAUCHE), S(2, V5CC, ['6'], M_DROITE), S(2, V5CC, ['3'], M_SYMETRIQUE),
        S(3, V5CC, ['3'], M_GAUCHE), S(3, V5CC, ['5'], M_DROITE),
        S(4, V5CC, ['2'], M_GAUCHE), S(4, V5CC, ['4'], M_DROITE), S(4, V5CC, ['5'], M_SYMETRIQUE),
        S(5, V5CC, ['1'], M_GAUCHE), S(5, V5CC, ['3'], M_DROITE), S(5, V5CC, ['6'], M_SYMETRIQUE),
        S(6, V5CC, ['2'], M_DROITE), S(6, V5CC, ['7'], M_SYMETRIQUE),
    ],
    '8e1f6003': [
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['8'], M_GAUCHE),
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['6'], M_DROITE),
        S(0, {'c': 7, 'n': 3528164, 'r': 2}, ['35281'], M_NOMBRE_DE),
        S(1, {'c': 6, 'n': 352761, 'r': 4}, ['500000'], M_ZERO_TROP),
        S(1, {'c': 6, 'n': 352761, 'r': 4}, ['5000'], M_ZERO_MOINS),
        S(1, {'c': 6, 'n': 352761, 'r': 4}, ['5'], M_VALEUR_CHIFFRE),
    ],
    '8d7edbde': [
        S(0, V8D7, ['3407'], M_CLASSES),
        S(1, {'k': 5, 'w': 0}, ['5000000'], M_TROIS_TROP), S(1, {'k': 5, 'w': 0}, ['5'], M_TROIS_MOINS),
        S(1, {'k': 5, 'w': 0}, ['500'], M_DEUX_ZEROS),
    ],
    'bc2cc245': [
        S(0, {'a': 3, 'c': 20007, 'd': 100, 'n': 7, 'p': 2, 'x': '3.07'}, ['3,7'], M_ZERO_OUBLIE),
        S(0, {'a': 3, 'c': 20007, 'd': 100, 'n': 7, 'p': 2, 'x': '3.07'}, ['3,007'], M_RANG_LOIN),
        S(1, {'a': 3, 't': 2, 'u': 0, 'v': 5}, ['3,25'], M_ZERO_OUBLIE),
    ],
    'e28629a0': [
        S(0, {'a': 12, 'k': 2, 'D': 73}, ['12'], M_TRONQUE),
        S(0, {'a': 12, 'k': 2, 'D': 37}, ['13'], M_EXCES),
        S(0, {'a': 12, 'k': 2, 'D': 37}, ['12,4'], M_UNITE_DECIMALES),
        S(1, {'g': 2, 'b': 34, 'j': 0, 't': 7}, ['39'], M_TRONQUE),
        S(1, {'g': 1, 'b': 12, 'j': 0, 't': 7}, ['13'], M_EXCES),
        S(1, {'g': 2, 'b': 34, 'j': 0, 't': 7}, ['30'], M_ARR_RETENUE),
    ],
    'e75cb1a3': [
        S(0, {'a': 12, 'D': 73}, ['12'], M_TRONQUE), S(0, {'a': 12, 'D': 37}, ['13'], M_EXCES),
        S(0, {'a': 12, 'D': 37}, ['12,4'], M_UNITE_DECIMALES),
        S(1, {'a': 12, 'D': 367}, ['12,3'], M_TRONQUE), S(1, {'a': 12, 'D': 327}, ['12,4'], M_EXCES),
        S(1, {'a': 12, 'D': 327}, ['12,33'], M_MAUVAIS_RANG), S(1, {'a': 12, 'D': 327}, ['12'], M_MAUVAIS_RANG),
        S(2, {'a': 12, 'D': 347}, ['12,34'], M_TRONQUE), S(2, {'a': 12, 'D': 342}, ['12,35'], M_EXCES),
        S(2, {'a': 12, 'D': 347}, ['12,3'], M_MAUVAIS_RANG),
        S(3, {'a': 5, 'd': 6}, ['5,1'], M_ARR_510), S(3, {'a': 5, 'd': 6}, ['5,9'], M_TRONQUE),
        S(3, {'a': 5, 'd': 6}, ['5,96'], M_ARR_CENTIEMES),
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
