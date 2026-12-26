"""Ajoute les erreurs prévues à 13 modèles publiés repris dans les séries du chapitre loi binomiale (Tle compl.).

Chantier series-tcomp-binomiale, partie « Épreuves répétées » (lot 1 sur 3 : -p1, -p2, -p3 écrivent dans le même
dossier de sortie, chacun ses modèles). Phase 0 validée par David. Source : l'instantané de prod
`scripts/questions/tcomp-series-binomiale-publies/` ; sortie : `scripts/questions/tcomp-series-binomiale-erreurs/`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Formules en nombres entiers (a/10 → a*…/1000) : `{{eval:…}}` calcule en flottant.
Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-tcomp-binomiale-erreurs-p1.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-binomiale-publies'
SORTIE = 'scripts/questions/tcomp-series-binomiale-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Nombre d'issues
M_SOMME_ISSUES = ('Tu as additionné les nombres d\'issues de chaque épreuve : pour une succession d\'épreuves,'
                  ' on les multiplie.')
M_EPREUVE_OUBLIEE_ISSUES = 'Tu as oublié une des trois épreuves : chacune multiplie le nombre d\'issues.'
M_2N = 'Tu as multiplié 2 par le nombre d\'épreuves : chaque nouvelle épreuve double le nombre d\'issues.'
M_N_CARRE = 'Tu as élevé le nombre d\'épreuves au carré : chaque nouvelle épreuve double le nombre d\'issues.'
M_NB_SUCCES = ('Tu as compté les nombres de succès possibles : une issue est toute la liste des résultats,'
               ' épreuve par épreuve.')

# Loi de Bernoulli
M_ECHEC_POUR_SUCCES = 'Tu as donné la probabilité de l\'échec : la valeur 1 correspond au succès.'
M_SUCCES_POUR_ECHEC = 'Tu as donné la probabilité du succès : la valeur 0 correspond à l\'échec.'
M_EQUIPROBABLE = ('Tu as supposé les deux valeurs également probables : la probabilité du succès est le'
                  ' paramètre de la loi.')
M_PARAM_ECHEC = 'Tu as lu la probabilité de la valeur 0 : le paramètre est la probabilité du succès.'
M_ESP_ECHEC = 'Tu as pris la probabilité de l\'échec : l\'espérance d\'une loi de Bernoulli est son paramètre.'
M_ESP_DEMI = 'L\'espérance n\'est pas le milieu des deux valeurs : elle dépend de la probabilité du succès.'
M_ESP_VARIANCE = 'Tu as calculé la variance : l\'espérance d\'une loi de Bernoulli est son paramètre.'
M_POURCENTAGE = 'Tu as donné le pourcentage : une probabilité est un nombre entre 0 et 1.'

# Variance
M_VAR_P = 'Tu as donné l\'espérance : la variance multiplie la probabilité du succès par celle de l\'échec.'
M_VAR_Q = 'Tu as donné la probabilité de l\'échec : la variance multiplie aussi par celle du succès.'
M_VAR_P2 = 'Tu as élevé le paramètre au carré : la variance multiplie la probabilité du succès par celle de l\'échec.'
M_VAR_ECART = 'Tu as calculé l\'écart type : la variance n\'a pas de racine carrée.'

# Arbres et chemins
M_PONDERATION_P = 'Tu as recopié la probabilité du succès : une branche d\'échec porte la probabilité contraire.'
M_P_SUR_ECHECS = 'Tu as mis la probabilité du succès sur une branche d\'échec.'
M_ECHANGES = 'Tu as échangé succès et échecs : compte combien de succès et combien d\'échecs contient le chemin.'
M_SOMME_CHEMIN = 'Tu as additionné les probabilités : le long d\'un chemin, on les multiplie.'
M_FACTEUR_OUBLIE = 'Tu as oublié une branche : le chemin compte une pondération par épreuve.'
M_NB_SUCCES_CHEMINS = 'Tu as donné le nombre de succès : compte les chemins qui en contiennent exactement autant.'
M_TOUS_CHEMINS = 'Tu as compté tous les chemins de l\'arbre : garde seulement ceux qui ont le bon nombre de succès.'
M_UN_CHEMIN_NB = 'Il n\'y a pas qu\'un chemin : les succès peuvent tomber à différentes épreuves.'
M_PLUSIEURS_CHEMINS = ('Tu as multiplié par un nombre de chemins : ici, l\'ordre des résultats est imposé, un seul'
                       ' chemin convient.')
M_SUCCES_OUBLIE = 'Tu as oublié la dernière épreuve : le chemin compte une pondération par épreuve.'
M_DEUX_TIRS = 'Tu as oublié la branche de l\'échec : le chemin compte une pondération par tir.'
M_SOMME_EPREUVES = ('Tu as additionné les probabilités : pour des épreuves indépendantes qui se suivent, on les'
                    ' multiplie.')
M_EPREUVE_OUBLIEE = 'Tu as oublié une des épreuves : l\'issue en compte trois, chacune avec sa probabilité.'
M_BOULES_BLANCHES = 'Tu as divisé par le nombre de boules blanches : divise par le nombre total de boules.'
M_SUCCES_SEULS = 'Tu as oublié les échecs : chacun compte aussi dans le produit.'
M_TOUT_SUCCES = 'Tu as mis la probabilité du succès aussi sur les échecs.'

# Répétitions, « au moins un »
M_UN_SEUL_CHEMIN = ('Tu as calculé un seul chemin : plusieurs chemins conduisent à ce résultat, il faut tous'
                    ' les compter.')
M_ECHECS_OUBLIES = 'Tu as oublié les parties perdues : chaque partie compte dans le produit.'
M_AU_MOINS_PN = ('Tu as pris le contraire de « tout gagner » : le contraire de « au moins une » est'
                 ' « aucune ».')
M_OUBLI_UN_MOINS = 'Tu as calculé la probabilité de n\'en gagner aucune : il reste à passer à l\'événement contraire.'
M_NP = 'Tu as multiplié la probabilité par le nombre de parties : passe plutôt par l\'événement contraire.'
M_TOUTES = 'Tu as calculé la probabilité de toutes les gagner : « au moins une » en compte bien plus.'
M_AU_MOINS_POUR_EXACT = 'Tu as calculé la probabilité d\'en gagner au moins une : ici, c\'est exactement une.'

# Deux tirages
M_UN_TIRAGE = 'Tu n\'as compté qu\'un tirage : il faut une boule rouge aux deux tirages.'
M_DOUBLE = 'Tu as multiplié par 2 : pour deux tirages indépendants, on multiplie les deux probabilités.'
M_SANS_REMISE = 'Tu as fait comme si la boule n\'était pas remise : l\'urne est la même aux deux tirages.'
M_EXACTEMENT_UNE = 'Tu as calculé « exactement une » : « au moins une » compte aussi le cas de deux.'
M_CONTRAIRE_UN_TIRAGE = ('Tu as pris le contraire d\'un seul tirage : le contraire de « au moins une » est'
                         ' « aucune sur les deux tirages ».')
M_SOMME_DEUX = 'Tu as additionné les deux tirages : passe plutôt par l\'événement contraire.'
M_AUCUNE = 'Tu as calculé la probabilité de n\'en avoir aucune : il reste à passer à l\'événement contraire.'
M_UN_LANCER = 'Tu n\'as compté qu\'un lancer : il faut atteindre le centre aux deux lancers.'
M_DEUX_FOIS_PLUS = 'Tu as multiplié par 2 : pour deux lancers indépendants, on multiplie les deux probabilités.'
M_AU_MOINS_POUR_DEUX = 'Tu as calculé la probabilité de l\'atteindre au moins une fois : ici, il faut les deux fois.'
M_CONTRAIRE_TOUT = ('Tu as pris le contraire de « deux fois » : le contraire de « au moins une fois » est'
                    ' « aucune fois ».')

# Plusieurs épreuves
M_3P = 'Tu as multiplié la probabilité par 3 : pour des tirs indépendants, on multiplie les probabilités entre elles.'
M_P_SEUL = 'Tu n\'as compté qu\'un tir : il faut atteindre la cible aux trois tirs.'
M_AU_MOINS_UNE_FOIS = 'Tu as calculé la probabilité d\'au moins une réussite : ici, il faut les trois.'
M_UN_SEUL_CHEMIN_TIRS = 'Tu as calculé un seul chemin : la réussite peut venir au premier, au deuxième ou au troisième tir.'
M_DEUX_TIRS_SEULS = 'Tu as oublié une branche : chaque chemin compte les trois tirs.'
M_URNE_SEULE = 'Tu n\'as tenu compte que de l\'urne : l\'issue compte aussi le dé et la pièce.'
M_PIECE_OUBLIEE = 'Tu as oublié la pièce : l\'issue compte trois épreuves.'
M_DE_OUBLIE = 'Tu as oublié le dé : l\'issue compte trois épreuves.'

# Indépendance, série et parallèle
M_PARALLELE = 'Tu as calculé un montage en parallèle : ici, les trois composants doivent fonctionner.'
M_COMPOSANT_OUBLIE = 'Tu as oublié un composant : les trois doivent fonctionner.'
M_DEFAILLANCES_SERIE = 'Tu as calculé la probabilité que les trois tombent en panne : ici, ils doivent fonctionner.'
M_SERIE = 'Tu as calculé un montage en série : ici, un seul composant qui fonctionne suffit.'
M_UN_MOINS_SERIE = ('Tu as pris le contraire de « les trois fonctionnent » : le contraire de « au moins un » est'
                    ' « aucun ».')
M_DEFAILLANCES_PARALLELE = ('Tu as calculé la probabilité que les trois tombent en panne : il reste à passer à'
                            ' l\'événement contraire.')
M_UN_CHEMIN_SAM = 'Tu as calculé un seul chemin : la réussite peut venir à la première, deuxième ou troisième épreuve.'
M_AU_MOINS_SAM = 'Tu as calculé « au moins une » : ici, c\'est exactement une.'
M_SOMME_SAM = 'Tu as additionné les probabilités de réussite : chaque chemin compte aussi les deux échecs.'

# Loi uniforme
M_K_MOINS_UN = 'Tu as oublié une valeur : la valeur de la borne est comprise dans l\'événement.'
M_UNE_VALEUR = 'Tu as calculé la probabilité d\'une seule valeur : compte toutes les valeurs jusqu\'à la borne.'
M_AU_DELA = 'Tu as compté les valeurs au-delà de la borne : ici, ce sont celles jusqu\'à la borne.'
M_B_MOINS_A = 'Tu as fait la différence des bornes : il manque une valeur, les deux bornes sont comprises.'
M_BORNES_EXCLUES = 'Tu as exclu les deux bornes : elles sont comprises dans l\'événement.'
M_BORNE_BASSE = 'Tu as compté depuis 1 : l\'événement commence à la borne de gauche.'

# Espérance de la loi uniforme
M_N_DEMI = 'Tu as pris la moitié de la dernière valeur : l\'espérance est le milieu de la première et de la dernière.'
M_N = 'Tu as donné la plus grande valeur : l\'espérance est la moyenne des valeurs.'
M_SOMME_SANS_DIVISER = 'Tu as fait la somme des valeurs sans diviser par leur nombre.'
M_NUMERO_MOYEN = 'Tu as donné le numéro moyen : le gain est le double du numéro.'
M_GAIN_N = 'Ton numéro moyen est faux : c\'est le milieu du premier et du dernier numéro.'
M_SOMME_GAINS = 'Tu as fait la somme des gains sans diviser par le nombre de faces.'


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

ERREURS = {
    # Univers d'une succession d'épreuves : nombre d'issues
    'bd9b293f': [
        (0, 0, [E('{{eval:(2*w+4)+2+c}}', M_SOMME_ISSUES, 'Somme au lieu du produit'),
                E('{{eval:(2*w+4)*c}}', M_EPREUVE_OUBLIEE_ISSUES, 'Pièce oubliée'),
                E('{{eval:(2*w+4)*2}}', M_EPREUVE_OUBLIEE_ISSUES, 'Urne oubliée')]),
        (1, 0, [E('{{eval:2*n}}', M_2N, '2n au lieu de 2 puissance n'),
                E('{{eval:n^2}}', M_N_CARRE, 'n² au lieu de 2 puissance n'),
                E('{{eval:n+1}}', M_NB_SUCCES, 'Nombres de succès possibles (n + 1)')]),
    ],
    # Loi de Bernoulli (v2 : P(X = 1) et P(X = 0) ; v4 : paramètre lu dans un tableau)
    'ef34cc66': [
        (1, 0, [E('{{eval:(100-a)/100}}', M_ECHEC_POUR_SUCCES, 'p et 1 − p échangés'),
                E('{{eval:1/2}}', M_EQUIPROBABLE, '1/2')]),
        (1, 1, [E('{{eval:a/100}}', M_SUCCES_POUR_ECHEC, 'p et 1 − p échangés'),
                E('{{eval:1/2}}', M_EQUIPROBABLE, '1/2')]),
        (3, 0, [E('{{eval:q/100}}', M_PARAM_ECHEC, 'P(X = 0) au lieu de P(X = 1)'),
                E('{{eval:1/2}}', M_EQUIPROBABLE, '1/2')]),
    ],
    # Espérance d'une loi de Bernoulli
    '4ccf75c2': [
        (1, 0, [E('{{eval:(100-a)/100}}', M_ESP_ECHEC, '1 − p'),
                E('{{eval:1/2}}', M_ESP_DEMI, '1/2'),
                E('{{eval:a*(100-a)/10000}}', M_ESP_VARIANCE, 'p(1 − p) (variance)')]),
        (2, 0, [E('{{t}}', M_POURCENTAGE, 'Pourcentage brut'),
                E('{{eval:(100-t)/100}}', M_ESP_ECHEC, '1 − p'),
                E('{{eval:1/2}}', M_ESP_DEMI, '1/2'),
                E('{{eval:t*(100-t)/10000}}', M_ESP_VARIANCE, 'p(1 − p) (variance)')]),
        (3, 0, [E('{{eval:q/100}}', M_ESP_ECHEC, 'P(X = 0) au lieu de p'),
                E('{{eval:1/2}}', M_ESP_DEMI, '1/2'),
                E('{{eval:q*(100-q)/10000}}', M_ESP_VARIANCE, 'p(1 − p) (variance)')]),
    ],
    # Variance d'une loi de Bernoulli (p = c/q)
    '1043c29e': [
        (0, 0, [E('{{eval:c/q}}', M_VAR_P, 'p (espérance)'),
                E('{{eval:(q-c)/q}}', M_VAR_Q, '1 − p'),
                E('{{eval:c^2/q^2}}', M_VAR_P2, 'p²'),
                E('\\frac{ \\sqrt{ {{eval:c*(q-c)}} } }{ {{q}} }', M_VAR_ECART, 'Racine de p(1 − p) (écart type)')]),
    ],
    # Arbre de trois épreuves de Bernoulli (p = a/10)
    '42bb2d66': [
        (0, 0, [E('{{eval:a/10}}', M_PONDERATION_P, 'p au lieu de 1 − p')]),
        (0, 1, [E('{{eval:a^3/1000}}', M_P_SUR_ECHECS, 'p sur la branche d\'échec (p³)'),
                E('{{eval:a*(10-a)^2/1000}}', M_ECHANGES, 'Succès et échecs échangés'),
                E('{{eval:(10+a)/10}}', M_SOMME_CHEMIN, 'Somme au lieu du produit'),
                E('{{eval:a*(10-a)/100}}', M_FACTEUR_OUBLIE, 'Facteur oublié')]),
        (1, 0, [E('{{j}}', M_NB_SUCCES_CHEMINS, 'Nombre de succès'),
                E('8', M_TOUS_CHEMINS, 'Tous les chemins'),
                E('1', M_UN_CHEMIN_NB, 'Un seul chemin')]),
    ],
    # Répéter une épreuve de Bernoulli (v1 : n épreuves, p = a/10 ; v2 : archer)
    'f2ed0ea0': [
        (0, 0, [E('{{eval:2*n}}', M_2N, '2n chemins'),
                E('{{eval:n+1}}', M_NB_SUCCES, 'Nombres de succès possibles (n + 1)')]),
        (0, 1, [E('{{eval:a^(n-1)*(10-a)/10^n}}', M_ECHANGES, 'Succès et échecs échangés'),
                E('{{eval:n*(10-a)^(n-1)*a/10^n}}', M_PLUSIEURS_CHEMINS, 'Multiplié par le nombre de chemins'),
                E('{{eval:((n-1)*(10-a)+a)/10}}', M_SOMME_CHEMIN, 'Somme au lieu du produit'),
                E('{{eval:(10-a)^(n-1)/10^(n-1)}}', M_SUCCES_OUBLIE, 'Dernier facteur oublié')]),
        (1, 0, [E('{{eval:a^2/100}}', M_DEUX_TIRS, 'Échec oublié'),
                E('{{eval:3*a^2*(10-a)/1000}}', M_PLUSIEURS_CHEMINS, '3 chemins comptés'),
                E('{{eval:a*(10-a)^2/1000}}', M_ECHANGES, 'Succès et échecs échangés')]),
    ],
    # Probabilité d'une issue (x₁, …, xₙ)
    '7e357962': [
        (0, 0, [E('{{eval:(10*(r+b)+6*a*(r+b)+60*r)/(60*(r+b))}}', M_SOMME_EPREUVES, 'Somme au lieu du produit'),
                E('{{eval:a*r/(10*(r+b))}}', M_EPREUVE_OUBLIEE, 'Dé oublié'),
                E('{{eval:a/60}}', M_EPREUVE_OUBLIEE, 'Urne oubliée'),
                E('{{eval:a*r/(60*b)}}', M_BOULES_BLANCHES, 'Rouges sur blanches')]),
        (1, 0, [E('{{eval:a^2*(10-a)^(m+3)/10^(m+5)}}', M_ECHANGES, 'Succès et échecs échangés'),
                E('{{eval:a^(m+3)/10^(m+3)}}', M_SUCCES_SEULS, 'Échecs oubliés'),
                E('{{eval:a^(m+5)/10^(m+5)}}', M_TOUT_SUCCES, 'p partout')]),
    ],
    # Probabilités d'une répétition (n ⩽ 4)
    'd8c9cb60': [
        (0, 0, [E('{{eval:a^j*(10-a)^(3-j)/1000}}', M_UN_SEUL_CHEMIN, 'Un seul chemin'),
                E('{{eval:3*a^(3-j)*(10-a)^j/1000}}', M_ECHANGES, 'Succès et échecs échangés'),
                E('{{eval:a^j/10^j}}', M_ECHECS_OUBLIES, 'Échecs oubliés')]),
        (1, 0, [E('{{eval:1-a^n/10^n}}', M_AU_MOINS_PN, '1 − pⁿ'),
                E('{{eval:(10-a)^n/10^n}}', M_OUBLI_UN_MOINS, '(1 − p)ⁿ sans le contraire'),
                E('{{eval:n*a/10}}', M_NP, 'n × p'),
                E('{{eval:a^n/10^n}}', M_TOUTES, 'pⁿ')]),
        (2, 0, [E('{{eval:a*(10-a)^3/10000}}', M_UN_SEUL_CHEMIN, 'Un seul chemin'),
                E('{{eval:4*a^3*(10-a)/10000}}', M_ECHANGES, 'Succès et échecs échangés'),
                E('{{eval:1-(10-a)^4/10000}}', M_AU_MOINS_POUR_EXACT, 'Au moins une au lieu d\'exactement une')]),
    ],
    # Deux épreuves indépendantes : « au moins une fois »
    'd5780995': [
        (0, 0, [E('{{eval:r/(r+n)}}', M_UN_TIRAGE, 'Un seul tirage'),
                E('{{eval:2*r/(r+n)}}', M_DOUBLE, '2 × p'),
                E('{{eval:r*(r-1)/((r+n)*(r+n-1))}}', M_SANS_REMISE, 'Sans remise')]),
        (0, 1, [E('{{eval:2*r*n/(r+n)^2}}', M_EXACTEMENT_UNE, 'Exactement une'),
                E('{{eval:r/(r+n)}}', M_CONTRAIRE_UN_TIRAGE, 'Contraire d\'un seul tirage'),
                E('{{eval:2*r/(r+n)}}', M_SOMME_DEUX, 'p + p'),
                E('{{eval:n^2/(r+n)^2}}', M_AUCUNE, 'Contraire oublié')]),
        (1, 0, [E('{{eval:2*p/10}}', M_DEUX_FOIS_PLUS, '2 × p'),
                E('{{eval:p/10}}', M_UN_LANCER, 'Un seul lancer'),
                E('{{eval:1-(10-p)^2/100}}', M_AU_MOINS_POUR_DEUX, 'Au moins une fois')]),
        (1, 1, [E('{{eval:2*p/10}}', M_SOMME_DEUX, 'p + p'),
                E('{{eval:(10-p)^2/100}}', M_AUCUNE, 'Contraire oublié'),
                E('{{eval:2*p*(10-p)/100}}', M_EXACTEMENT_UNE, 'Exactement une'),
                E('{{eval:1-p^2/100}}', M_CONTRAIRE_TOUT, '1 − p²')]),
    ],
    # Succession de plusieurs épreuves indépendantes
    'b535b8fd': [
        (0, 0, [E('{{eval:3*k/10}}', M_3P, '3p'),
                E('{{eval:k/10}}', M_P_SEUL, 'p'),
                E('{{eval:1-(10-k)^3/1000}}', M_AU_MOINS_UNE_FOIS, 'Au moins une fois')]),
        (1, 0, [E('{{eval:k*(10-k)^2/1000}}', M_UN_SEUL_CHEMIN_TIRS, 'Un seul chemin'),
                E('{{eval:3*k*(10-k)/100}}', M_DEUX_TIRS_SEULS, '3p(1 − p)'),
                E('{{eval:3*k^2*(10-k)/1000}}', M_ECHANGES, 'Succès et échecs échangés')]),
        (2, 0, [E('{{eval:r/n}}', M_URNE_SEULE, 'Urne seule'),
                E('{{eval:r/(6*n)}}', M_PIECE_OUBLIEE, 'Pièce oubliée'),
                E('{{eval:r/(2*n)}}', M_DE_OUBLIE, 'Dé oublié'),
                E('{{eval:(8*n+12*r)/(12*n)}}', M_SOMME_EPREUVES, 'Somme au lieu du produit')]),
    ],
    # Calculer en utilisant l'indépendance (série, parallèle, exactement une)
    'e82450c7': [
        (0, 0, [E('{{eval:1-(20-x)*(20-y)*(20-z)/8000}}', M_PARALLELE, 'Parallèle au lieu de série'),
                E('{{eval:x*y/400}}', M_COMPOSANT_OUBLIE, 'Composant oublié'),
                E('{{eval:(20-x)*(20-y)*(20-z)/8000}}', M_DEFAILLANCES_SERIE, 'Produit des pannes')]),
        (1, 0, [E('{{eval:x*y*z/8000}}', M_SERIE, 'Série au lieu de parallèle'),
                E('{{eval:1-x*y*z/8000}}', M_UN_MOINS_SERIE, '1 − produit des fiabilités'),
                E('{{eval:(20-x)*(20-y)*(20-z)/8000}}', M_DEFAILLANCES_PARALLELE, 'Contraire oublié')]),
        (2, 0, [E('{{eval:a*(10-b)*(10-c)/1000}}', M_UN_CHEMIN_SAM, 'Un seul chemin'),
                E('{{eval:1-(10-a)*(10-b)*(10-c)/1000}}', M_AU_MOINS_SAM, 'Au moins une'),
                E('{{eval:(a+b+c)/10}}', M_SOMME_SAM, 'Somme des réussites')]),
    ],
    # Loi uniforme sur {1, …, n} : probabilités
    '3cb90b97': [
        (0, 0, [E('{{eval:(k-1)/n}}', M_K_MOINS_UN, '(k − 1)/n'),
                E('{{eval:1/n}}', M_UNE_VALEUR, '1/n'),
                E('{{eval:(n-k)/n}}', M_AU_DELA, '(n − k)/n')]),
        (1, 0, [E('{{eval:(b-a)/n}}', M_B_MOINS_A, '(b − a)/n'),
                E('{{eval:(b-a-1)/n}}', M_BORNES_EXCLUES, '(b − a − 1)/n'),
                E('{{eval:b/n}}', M_BORNE_BASSE, 'b/n')]),
    ],
    # Loi uniforme sur {1, …, n} : espérance
    'b71b4874': [
        (0, 0, [E('{{eval:n/2}}', M_N_DEMI, 'n/2'),
                E('{{n}}', M_N, 'n'),
                E('{{eval:n*(n+1)/2}}', M_SOMME_SANS_DIVISER, 'Somme sans diviser')]),
        (1, 0, [E('{{eval:(n+1)/2}}', M_NUMERO_MOYEN, 'E(X) sans doubler'),
                E('{{n}}', M_GAIN_N, 'Double de n/2'),
                E('{{eval:n*(n+1)}}', M_SOMME_GAINS, 'Somme des gains sans diviser')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur prévue (variables fixées, réponses concrètes)
# ---------------------------------------------------------------------------------------------

def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


V_EF = {'a': 30}
V_42 = {'a': 3}
V_F2 = {'a': 4, 'n': 3}
V_7E = {'a': 3, 'r': 2, 'b': 3, 'f': 4}
V_D5 = {'r': 3, 'n': 2}
V_E8 = {'x': 17, 'y': 18, 'z': 19}

SPECS = {
    'bd9b293f': [
        S(0, {'w': 1, 'c': 3}, ['11'], M_SOMME_ISSUES), S(0, {'w': 1, 'c': 3}, ['18'], M_EPREUVE_OUBLIEE_ISSUES),
        S(0, {'w': 1, 'c': 3}, ['12'], M_EPREUVE_OUBLIEE_ISSUES),
        S(1, {'n': 7}, ['14'], M_2N), S(1, {'n': 7}, ['49'], M_N_CARRE), S(1, {'n': 7}, ['8'], M_NB_SUCCES),
    ],
    'ef34cc66': [
        S(1, V_EF, ['0,7', '0,7'], M_ECHEC_POUR_SUCCES), S(1, V_EF, ['0,5', '0,7'], M_EQUIPROBABLE),
        S(1, V_EF, ['0,3', '0,3'], M_SUCCES_POUR_ECHEC), S(1, V_EF, ['0,3', '0,5'], M_EQUIPROBABLE),
        S(3, {'q': 35}, ['0,35'], M_PARAM_ECHEC), S(3, {'q': 35}, ['0,5'], M_EQUIPROBABLE),
    ],
    '4ccf75c2': [
        S(1, {'a': 42}, ['0,58'], M_ESP_ECHEC), S(1, {'a': 42}, ['0,5'], M_ESP_DEMI),
        S(1, {'a': 42}, ['0,2436'], M_ESP_VARIANCE),
        S(2, {'t': 6}, ['6'], M_POURCENTAGE), S(2, {'t': 6}, ['0,94'], M_ESP_ECHEC), S(2, {'t': 6}, ['0,5'], M_ESP_DEMI),
        S(2, {'t': 6}, ['0,0564'], M_ESP_VARIANCE),
        S(3, {'q': 20}, ['0,2'], M_ESP_ECHEC), S(3, {'q': 20}, ['0,5'], M_ESP_DEMI),
        S(3, {'q': 20}, ['0,16'], M_ESP_VARIANCE),
    ],
    '1043c29e': [
        S(0, {'c': 1, 'q': 4}, ['\\frac{1}{4}'], M_VAR_P), S(0, {'c': 1, 'q': 4}, ['\\frac{3}{4}'], M_VAR_Q),
        S(0, {'c': 1, 'q': 4}, ['\\frac{1}{16}'], M_VAR_P2),
        S(0, {'c': 1, 'q': 4}, ['\\frac{\\sqrt{3}}{4}'], M_VAR_ECART),
    ],
    '42bb2d66': [
        S(0, V_42, ['0,3', '0,063'], M_PONDERATION_P),
        S(0, V_42, ['0,7', '0,027'], M_P_SUR_ECHECS), S(0, V_42, ['0,7', '0,147'], M_ECHANGES),
        S(0, V_42, ['0,7', '1,3'], M_SOMME_CHEMIN), S(0, V_42, ['0,7', '0,21'], M_FACTEUR_OUBLIE),
        S(1, {'a': 4, 'j': 2}, ['2'], M_NB_SUCCES_CHEMINS), S(1, {'a': 4, 'j': 2}, ['8'], M_TOUS_CHEMINS),
        S(1, {'a': 4, 'j': 2}, ['1'], M_UN_CHEMIN_NB),
    ],
    'f2ed0ea0': [
        S(0, V_F2, ['6', '0,144'], M_2N), S(0, V_F2, ['4', '0,144'], M_NB_SUCCES),
        S(0, V_F2, ['8', '0,096'], M_ECHANGES), S(0, V_F2, ['8', '0,432'], M_PLUSIEURS_CHEMINS),
        S(0, V_F2, ['8', '1,6'], M_SOMME_CHEMIN), S(0, V_F2, ['8', '0,36'], M_SUCCES_OUBLIE),
        S(1, {'a': 8}, ['0,64'], M_DEUX_TIRS), S(1, {'a': 8}, ['0,384'], M_PLUSIEURS_CHEMINS),
        S(1, {'a': 8}, ['0,032'], M_ECHANGES),
    ],
    '7e357962': [
        S(0, V_7E, ['\\frac{13}{15}'], M_SOMME_EPREUVES), S(0, V_7E, ['0,12'], M_EPREUVE_OUBLIEE),
        S(0, V_7E, ['0,05'], M_EPREUVE_OUBLIEE), S(0, V_7E, ['\\frac{1}{30}'], M_BOULES_BLANCHES),
        S(1, {'a': 6, 'm': 0}, ['0,02304'], M_ECHANGES), S(1, {'a': 6, 'm': 0}, ['0,216'], M_SUCCES_SEULS),
        S(1, {'a': 6, 'm': 0}, ['0,07776'], M_TOUT_SUCCES),
    ],
    'd8c9cb60': [
        S(0, {'a': 4, 'j': 1}, ['0,144'], M_UN_SEUL_CHEMIN), S(0, {'a': 4, 'j': 1}, ['0,288'], M_ECHANGES),
        S(0, {'a': 4, 'j': 1}, ['0,4'], M_ECHECS_OUBLIES),
        S(1, {'a': 4, 'n': 3}, ['0,936'], M_AU_MOINS_PN), S(1, {'a': 4, 'n': 3}, ['0,216'], M_OUBLI_UN_MOINS),
        S(1, {'a': 4, 'n': 3}, ['1,2'], M_NP), S(1, {'a': 4, 'n': 3}, ['0,064'], M_TOUTES),
        S(2, {'a': 2}, ['0,1024'], M_UN_SEUL_CHEMIN), S(2, {'a': 2}, ['0,0256'], M_ECHANGES),
        S(2, {'a': 2}, ['0,5904'], M_AU_MOINS_POUR_EXACT),
    ],
    'd5780995': [
        S(0, V_D5, ['\\frac{3}{5}', '\\frac{21}{25}'], M_UN_TIRAGE),
        S(0, V_D5, ['\\frac{6}{5}', '\\frac{21}{25}'], M_DOUBLE),
        S(0, V_D5, ['\\frac{3}{10}', '\\frac{21}{25}'], M_SANS_REMISE),
        S(0, V_D5, ['\\frac{9}{25}', '\\frac{12}{25}'], M_EXACTEMENT_UNE),
        S(0, V_D5, ['\\frac{9}{25}', '\\frac{3}{5}'], M_CONTRAIRE_UN_TIRAGE),
        S(0, V_D5, ['\\frac{9}{25}', '\\frac{6}{5}'], M_SOMME_DEUX),
        S(0, V_D5, ['\\frac{9}{25}', '\\frac{4}{25}'], M_AUCUNE),
        S(1, {'p': 3}, ['0,6', '0,51'], M_DEUX_FOIS_PLUS), S(1, {'p': 3}, ['0,3', '0,51'], M_UN_LANCER),
        S(1, {'p': 3}, ['0,51', '0,51'], M_AU_MOINS_POUR_DEUX),
        S(1, {'p': 3}, ['0,09', '0,6'], M_SOMME_DEUX), S(1, {'p': 3}, ['0,09', '0,49'], M_AUCUNE),
        S(1, {'p': 3}, ['0,09', '0,42'], M_EXACTEMENT_UNE), S(1, {'p': 3}, ['0,09', '0,91'], M_CONTRAIRE_TOUT),
    ],
    'b535b8fd': [
        S(0, {'k': 7}, ['2,1'], M_3P), S(0, {'k': 7}, ['0,7'], M_P_SEUL), S(0, {'k': 7}, ['0,973'], M_AU_MOINS_UNE_FOIS),
        S(1, {'k': 4}, ['0,144'], M_UN_SEUL_CHEMIN_TIRS), S(1, {'k': 4}, ['0,72'], M_DEUX_TIRS_SEULS),
        S(1, {'k': 4}, ['0,288'], M_ECHANGES),
        S(2, {'n': 8, 'r': 3}, ['\\frac{3}{8}'], M_URNE_SEULE), S(2, {'n': 8, 'r': 3}, ['\\frac{1}{16}'], M_PIECE_OUBLIEE),
        S(2, {'n': 8, 'r': 3}, ['\\frac{3}{16}'], M_DE_OUBLIE),
        S(2, {'n': 8, 'r': 3}, ['\\frac{25}{24}'], M_SOMME_EPREUVES),
    ],
    'e82450c7': [
        S(0, V_E8, ['0,99925'], M_PARALLELE), S(0, V_E8, ['0,765'], M_COMPOSANT_OUBLIE),
        S(0, V_E8, ['0,00075'], M_DEFAILLANCES_SERIE),
        S(1, V_E8, ['0,72675'], M_SERIE), S(1, V_E8, ['0,27325'], M_UN_MOINS_SERIE),
        S(1, V_E8, ['0,00075'], M_DEFAILLANCES_PARALLELE),
        S(2, {'a': 7, 'b': 4, 'c': 5}, ['0,21'], M_UN_CHEMIN_SAM), S(2, {'a': 7, 'b': 4, 'c': 5}, ['0,91'], M_AU_MOINS_SAM),
        S(2, {'a': 7, 'b': 4, 'c': 5}, ['1,6'], M_SOMME_SAM),
    ],
    '3cb90b97': [
        S(0, {'n': 10, 'k': 4}, ['\\frac{3}{10}'], M_K_MOINS_UN), S(0, {'n': 10, 'k': 4}, ['\\frac{1}{10}'], M_UNE_VALEUR),
        S(0, {'n': 10, 'k': 4}, ['\\frac{3}{5}'], M_AU_DELA),
        S(1, {'n': 12, 'a': 3, 'b': 7}, ['\\frac{1}{3}'], M_B_MOINS_A),
        S(1, {'n': 12, 'a': 3, 'b': 7}, ['\\frac{1}{4}'], M_BORNES_EXCLUES),
        S(1, {'n': 12, 'a': 3, 'b': 7}, ['\\frac{7}{12}'], M_BORNE_BASSE),
    ],
    'b71b4874': [
        S(0, {'n': 10}, ['5'], M_N_DEMI), S(0, {'n': 10}, ['10'], M_N), S(0, {'n': 10}, ['55'], M_SOMME_SANS_DIVISER),
        S(1, {'n': 6}, ['3,5'], M_NUMERO_MOYEN), S(1, {'n': 6}, ['6'], M_GAIN_N), S(1, {'n': 6}, ['42'], M_SOMME_GAINS),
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
