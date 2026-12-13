"""Ajoute les erreurs prévues à 13 modèles publiés repris dans le chapitre de loi binomiale (Terminale maths
complémentaires) : arbres pondérés, probabilités conditionnelles (2de, 1re spé) et espérance (1re spé).

Chantier series-tcomp-binomiale, partie 3 des erreurs prévues (les parties 1 et 2 sont dans `-p1.py` et `-p2.py`,
pour d'autres modèles, même dossier de sortie). Phase 0 validée par David : arbres (branche recopiée au lieu de son
complément, somme au lieu du produit, un seul chemin au lieu de la somme des chemins) ; conditionnement (P_A(B) au
lieu de P_B(A), division par l'effectif total, P(A ∩ B) seule, conditionnement inversé) ; espérance (moyenne des
valeurs sans les probabilités, somme des probabilités, terme oublié).

Source : l'instantané de prod `scripts/questions/tcomp-series-binomiale-publies/` ; sortie :
`scripts/questions/tcomp-series-binomiale-erreurs/`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, ajoutée à la fin, avec son message). Rien d'autre.

Chaque erreur s'écrit comme une expression `{{eval:…}}` (format `;a2`/`;a3` pour les réponses arrondies, arrondies
de la même façon que la bonne réponse). Les réponses des specs sont CALCULÉES ici, en fractions exactes, à partir de
la même expression (et de la bonne réponse des autres cases) : pas de calcul à la main. Messages sans formule, pour
qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-tcomp-binomiale-erreurs-p3.py
"""
import copy
import json
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tcomp-series-binomiale-publies'
SORTIE = 'scripts/questions/tcomp-series-binomiale-erreurs'


def E(expr, message, label, fmt=None):
    """Erreur prévue : `expr` est l'expression de `{{eval:…}}` ; `fmt` = 'a2' ou 'a3' pour une réponse arrondie."""
    answer = '{{eval:' + expr + (';' + fmt if fmt else '') + '}}'
    return {'answer': answer, 'message': message, 'label': label}


def S(vi, variables):
    """Variables de la spec d'une variation : une spec `incorrect` par erreur prévue de ses cases."""
    return (vi, variables)


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Arbres : compléter une branche
M_RECOPIE_RACINE = 'Tu as recopié la branche voisine : les deux branches issues de la racine ont une somme égale à 1.'
M_RECOPIE_VOISINE = 'Tu as recopié la branche voisine : les branches issues d\'un même nœud ont une somme égale à 1.'
M_SECOND_NIVEAU = ('Tu as utilisé une branche du second niveau : la branche manquante part de la racine, à côté de'
                   ' celle de A.')
M_BRANCHE_SOUS_ABARRE = ('Tu as recopié une branche issue de l\'évènement contraire de A : la branche manquante part de'
                         ' la racine.')
M_COMPLEMENT_A = ('Tu as pris le complément de la probabilité de A : la branche manquante se complète avec sa voisine,'
                  ' issue du même nœud.')
M_SOUSTRACTION = ('Ta soustraction est fausse : en complétant chaque chiffre à 10, tu as compté un dixième de trop.')
M_PREMIER_NIVEAU = ('Tu as donné une branche du premier niveau : la branche manquante part de l\'évènement contraire'
                    ' de A.')
M_AUTRE_NOEUD = ('Tu as complété la branche issue de A : la branche manquante part de l\'évènement contraire de A.')

# Arbres : chemins et probabilités totales
M_SOMME_CHEMIN = 'Tu as additionné les probabilités le long du chemin : on les multiplie.'
M_SECONDE_SEULE = ('Tu n\'as gardé que la seconde branche du chemin : il faut la multiplier par la probabilité de la'
                   ' première.')
M_AUTRE_CHEMIN = 'Tu as suivi un autre chemin de l\'arbre : relis les deux évènements de l\'intersection demandée.'
M_TOUS_CHEMINS = ('Tu as additionné les chemins qui mènent au même évènement : on ne demande qu\'un chemin, celui de'
                  ' l\'intersection.')
M_UN_CHEMIN = ('Tu n\'as gardé qu\'un des deux chemins qui mènent à cet évènement : additionne les probabilités des'
               ' deux chemins.')
M_COND_ADDITIONNEES = ('Tu as additionné les probabilités conditionnelles : chacune doit d\'abord être multipliée par'
                       ' la probabilité de la branche du premier niveau.')
M_CONTRAIRE_TOTAL = 'Tu as calculé la probabilité de l\'évènement contraire de celui qui est demandé.'

# Construire l'arbre
M_UNE_MACHINE = ('Tu n\'as compté qu\'une des deux machines : les pièces défectueuses viennent des deux, additionne'
                 ' les deux chemins.')
M_TAUX_ADDITIONNES = ('Tu as additionné les deux pourcentages : chacun doit d\'abord être multiplié par la part de la'
                      ' production qu\'il concerne.')
M_TAUX_MOYENNE = ('Tu as fait la moyenne des deux pourcentages : chacun doit être pondéré par la part de la'
                  ' production qu\'il concerne.')
M_UN_GROUPE = ('Tu n\'as compté que les élèves qui ont révisé : ceux qui n\'ont pas révisé peuvent aussi avoir la'
               ' moyenne, additionne les deux chemins.')
M_COND_PRISE = ('Tu as donné la proportion de réussite parmi ceux qui ont révisé : on demande la probabilité pour un'
                ' élève pris dans tout le lycée.')
M_MOYENNE_GROUPES = ('Tu as fait la moyenne des deux pourcentages : chacun doit être pondéré par la part des élèves'
                     ' qu\'il concerne.')

# Conditionnement inversé (arbre)
M_LU_SUR_ARBRE = ('Tu as recopié une probabilité lue sur l\'arbre : elle est conditionnée dans l\'autre sens, il faut'
                  ' inverser le conditionnement.')
M_INTERSECTION = ('Tu as donné la probabilité de l\'intersection : il reste à la diviser par la probabilité de'
                  ' l\'évènement qui sert de condition.')
M_DENOMINATEUR = ('Tu as calculé la probabilité de l\'évènement qui sert de condition : c\'est le dénominateur du'
                  ' calcul, pas la réponse.')

# Tableaux croisés
M_TC_INVERSE_B = ('Tu as divisé par le total de la ligne de A : sachant B, on ne garde que la colonne de B.')
M_TC_TOTAL = ('Tu as divisé par l\'effectif total : sachant l\'évènement donné, on ne garde que sa ligne ou sa'
              ' colonne.')
M_TC_SANS_CONDITION_A = ('Tu as calculé la probabilité de A sur tout l\'effectif : sachant B, on ne garde que la'
                         ' colonne de B.')
M_TC_INVERSE_A = ('Tu as divisé par le total de la colonne de B : sachant A, on ne garde que la ligne de A.')
M_TC_SANS_CONDITION_B = ('Tu as calculé la probabilité de B sur tout l\'effectif : sachant A, on ne garde que la ligne'
                         ' de A.')
M_TC_INVERSE_ABARRE = ('Tu as divisé par le total de la colonne de B : sachant l\'évènement contraire de A, on ne'
                       ' garde que sa ligne.')
M_TC_CONTRAIRE = ('Tu as pris le complément de la réponse précédente : changer de condition ne donne pas'
                  ' l\'évènement contraire.')

# Dépistage, contrôle qualité
M_FAUX_POSITIFS_OUBLIES = 'Tu as oublié les faux positifs : un test peut aussi être positif chez une personne saine.'
M_TAUX_TEST_ADDITIONNES = ('Tu as additionné les deux pourcentages de tests positifs : chacun doit d\'abord être'
                           ' multiplié par la part des malades ou des personnes saines.')
M_NEGATIF_PRIS = ('Chez les personnes saines, le pourcentage donné est celui des tests négatifs : prends son'
                  ' complément pour les tests positifs.')
M_SENSIBILITE = ('Tu as donné la probabilité d\'un test positif chez un malade : on demande l\'inverse, la'
                 ' probabilité d\'être malade sachant que le test est positif.')
M_PREVALENCE = ('Tu as donné la proportion de malades dans la population : sachant que le test est positif, cette'
                ' proportion change.')
M_SAIN_AU_LIEU = ('Tu as calculé la probabilité de ne pas être malade sachant le test positif : on demande celle'
                  ' d\'être malade.')
M_FAUX_POS_COND = ('Tu as donné la probabilité d\'un test positif chez une personne saine : on demande l\'inverse, la'
                   ' probabilité d\'être saine sachant que le test est positif.')
M_MALADE_AU_LIEU = ('Tu as calculé la probabilité d\'être malade sachant le test positif : on demande celle de ne pas'
                    ' l\'être.')
M_SAIN_ET_POSITIF = ('Tu as donné la probabilité d\'être sain et positif : il reste à diviser par la probabilité d\'un'
                     ' test positif.')

M_TAB_TOTAL_M = ('Tu as divisé par l\'effectif total : sachant que la personne est malade, on ne garde que la ligne'
                 ' des malades.')
M_TAB_PAR_POSITIFS = ('Tu as divisé par le nombre de tests positifs : ici, la condition est d\'être malade.')
M_TAB_NEGATIFS = ('Tu as pris la case des tests négatifs : la sensibilité compte les malades dont le test est'
                  ' positif.')
M_TAB_PAR_MALADES = ('Tu as divisé par le nombre de malades : ici, la condition est d\'avoir un test positif.')
M_TAB_TOTAL_T = ('Tu as divisé par l\'effectif total : sachant que le test est positif, on ne garde que la colonne'
                 ' des tests positifs.')
M_TAB_NON_MALADES = ('Tu as compté les personnes non malades parmi les tests positifs : on demande la probabilité'
                     ' d\'être malade.')
M_FAUX_NEGATIFS = ('Tu as donné les faux négatifs : un faux positif est une personne non malade dont le test est'
                   ' positif.')
M_TOUS_POSITIFS = ('Tu as compté tous les tests positifs : les malades dont le test est positif ne sont pas des faux'
                   ' positifs.')
M_VRAIS_NEGATIFS = ('Tu as pris les personnes non malades dont le test est négatif : un faux positif a un test'
                    ' positif.')
M_TAB_PAR_NON_MALADES = ('Tu as divisé par le nombre de personnes non malades : ici, la condition est d\'avoir un'
                         ' test positif.')
M_TAB_MALADE_AU_LIEU = ('Tu as calculé la probabilité d\'être malade sachant le test positif : on demande celle de ne'
                        ' pas l\'être.')

M_CQ_UN_CHEMIN = ('Tu n\'as gardé qu\'un des deux chemins qui mènent à un défaut : ceux de A et ceux de B comptent,'
                  ' additionne les deux.')
M_CQ_MOYENNE = ('Tu as fait la moyenne des deux pourcentages de défauts : chacun doit être pondéré par la part de A'
                ' ou de B.')
M_CQ_SOMME = ('Tu as additionné les deux pourcentages de défauts : chacun doit d\'abord être multiplié par la part de'
              ' A ou de B.')
M_CQ_INVERSE = ('Tu as donné la probabilité d\'un défaut chez cette provenance : on demande l\'inverse, la'
                ' probabilité de la provenance sachant le défaut.')
M_CQ_INVERSE_SANS = ('Tu as donné la probabilité qu\'une pièce de A soit sans défaut : on demande l\'inverse, la'
                     ' probabilité de venir de A sachant que la pièce est sans défaut.')
M_CQ_PART = ('Tu as donné la part de cette provenance dans tout le stock : sachant l\'information sur le défaut,'
             ' cette part change.')
M_CQ_AUTRE_PROVENANCE = 'Tu as calculé la probabilité de l\'autre provenance : relis laquelle est demandée.'
M_CQ_MAUVAISE_CONDITION = ('Tu as calculé la probabilité sachant que la pièce est défectueuse : ici, elle ne l\'est'
                           ' pas.')

# « Parmi les… »
M_PARMI_ECHANGE = ('Tu as divisé par l\'effectif de l\'autre groupe : on choisit seulement parmi le groupe donné après'
                   ' « parmi ».')
M_PARMI_TOTAL = ('Tu as divisé par l\'effectif total : on choisit seulement parmi le groupe donné après « parmi ».')
M_PARMI_SANS_CONDITION = ('Tu as calculé une proportion sur l\'ensemble des élèves : on choisit seulement parmi le'
                          ' groupe donné après « parmi ».')
M_PARMI_LU = ('Tu as recopié le pourcentage du tableau : il est calculé sur l\'ensemble des élèves, pas seulement'
              ' parmi le groupe donné.')

# Espérance
M_MOYENNE_VALEURS = ('Tu as fait la moyenne des valeurs sans tenir compte de leurs probabilités : chaque valeur doit'
                     ' être multipliée par sa probabilité.')
M_SOMME_PROBAS = ('Tu as additionné les probabilités, dont la somme vaut toujours 1 : l\'espérance additionne les'
                  ' produits de chaque valeur par sa probabilité.')
M_TERME_OUBLIE = 'Tu as oublié un terme de la somme : chaque valeur du tableau compte, avec sa probabilité.'
M_MOYENNE_GAINS = ('Tu as fait la moyenne des gains sans tenir compte des probabilités : chaque gain doit être'
                   ' multiplié par sa probabilité.')
M_EFFECTIFS = ('Tu as multiplié les gains par des effectifs : il faut les multiplier par des probabilités, donc'
               ' diviser par le nombre total d\'issues.')
M_GAIN_OUBLIE = 'Tu as oublié un des gains : chaque issue qui rapporte des points compte dans la somme.'
M_FACES_45 = ('Tu as compté le 4 et le 5 comme une seule issue : chacune a une chance sur six, il faut compter leur'
              ' gain deux fois.')


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

L_RECOPIE = 'Branche voisine recopiée'
L_SOMME = 'Somme au lieu du produit'

# Bonne réponse de P(D) (contrôle qualité, dépistage) : expression commune
PD_CQ = '(a*u+(100-a)*w)'
PT_DEP = '(p*s+(100-p)*(100-t))'

ERREURS = {
    # Compléter une branche d'un arbre pondéré
    '9d7c4d98': [
        (0, 0, [E('a/10', M_RECOPIE_RACINE, 'P(A) recopiée'),
                E('(10-b)/10', M_SECOND_NIVEAU, 'Branche du second niveau (issue de A) recopiée'),
                E('c/10', M_BRANCHE_SOUS_ABARRE, 'Branche du second niveau (issue de Ā) recopiée')]),
        (1, 0, [E('(10*t+u)/100', M_RECOPIE_VOISINE, L_RECOPIE),
                E('(10-a)/10', M_COMPLEMENT_A, 'Complément de P(A) au lieu de P_A(B)'),
                E('(110-10*t-u)/100', M_SOUSTRACTION, 'Soustraction chiffre à chiffre (1 − 0,32 = 0,78)')]),
        (2, 0, [E('m/q', M_RECOPIE_VOISINE, L_RECOPIE),
                E('(d-n)/d', M_PREMIER_NIVEAU, 'P(Ā) donnée au lieu de la branche issue de Ā'),
                E('(s-r)/s', M_AUTRE_NOEUD, 'Branche issue de A au lieu de Ā')]),
    ],
    # Probabilité d'un chemin
    '1cfc575d': [
        (0, 0, [E('(a+b)/10', M_SOMME_CHEMIN, L_SOMME),
                E('b/10', M_SECONDE_SEULE, 'Probabilité conditionnelle seule'),
                E('(a*b+(10-a)*c)/100', M_TOUS_CHEMINS, 'Tous les chemins vers B (P(B))')]),
        (1, 0, [E('(10*(10-a)+100-10*t-u)/100', M_SOMME_CHEMIN, L_SOMME),
                E('(100-10*t-u)/100', M_SECONDE_SEULE, 'Probabilité conditionnelle seule'),
                E('a*c/100', M_AUTRE_CHEMIN, 'Chemin A puis B au lieu de Ā puis B̄')]),
        (2, 0, [E('n/d+(s-r)/s', M_SOMME_CHEMIN, L_SOMME),
                E('(s-r)/s', M_SECONDE_SEULE, 'Probabilité conditionnelle seule'),
                E('n*r/(d*s)', M_AUTRE_CHEMIN, 'Chemin A puis B au lieu de A puis B̄')]),
    ],
    # Formule des probabilités totales
    '5ba712bc': [
        (0, 0, [E('a*b/100', M_UN_CHEMIN, 'Un seul chemin (A puis B)'),
                E('(10-a)*c/100', M_UN_CHEMIN, 'Un seul chemin (Ā puis B)'),
                E('(b+c)/10', M_COND_ADDITIONNEES, 'Probabilités conditionnelles additionnées')]),
        (1, 0, [E('(10-a)*(100-10*t-u)/1000', M_UN_CHEMIN, 'Un seul chemin (Ā puis B̄)'),
                E('(10*a*c+(10-a)*(10*t+u))/1000', M_CONTRAIRE_TOTAL, 'P(B) au lieu de P(B̄)'),
                E('(10*(10-c)+100-10*t-u)/100', M_COND_ADDITIONNEES, 'Probabilités conditionnelles additionnées')]),
        (2, 0, [E('n*r/(d*s)', M_UN_CHEMIN, 'Un seul chemin (A puis B)'),
                E('(d-n)*m/(d*q)', M_UN_CHEMIN, 'Un seul chemin (Ā puis B)'),
                E('(r+m)/s', M_COND_ADDITIONNEES, 'Probabilités conditionnelles additionnées')]),
    ],
    # Construire un arbre à partir d'un énoncé
    '6dd2f133': [
        (0, 0, [E('k*da/1000', M_UNE_MACHINE, 'Un seul chemin (machine A)'),
                E('(da+db)/100', M_TAUX_ADDITIONNES, 'Pourcentages additionnés'),
                E('(da+db)/200', M_TAUX_MOYENNE, 'Moyenne des pourcentages sans pondérer')]),
        (1, 0, [E('k*m/100', M_UN_GROUPE, 'Un seul chemin (élèves qui ont révisé)'),
                E('m/10', M_COND_PRISE, 'P_R(M) prise pour P(M)'),
                E('(m+n)/20', M_MOYENNE_GROUPES, 'Moyenne des pourcentages sans pondérer')]),
    ],
    # Probabilité « inverse » à partir d'un arbre
    '69a05f98': [
        (0, 0, [E('b/10', M_LU_SUR_ARBRE, 'P_A(B) au lieu de P_B(A)'),
                E('a*b/100', M_INTERSECTION, 'P(A ∩ B) sans diviser'),
                E('(a*b+(10-a)*c)/100', M_DENOMINATEUR, 'P(B) au lieu de P_B(A)')]),
        (1, 0, [E('(10-c)/10', M_LU_SUR_ARBRE, 'P_Ā(B̄) au lieu de P_B̄(Ā)'),
                E('(10-a)*(10-c)/100', M_INTERSECTION, 'P(Ā ∩ B̄) sans diviser'),
                E('(a*(10-b)+(10-a)*(10-c))/100', M_DENOMINATEUR, 'P(B̄) au lieu de P_B̄(Ā)')]),
        (2, 0, [E('r/s', M_LU_SUR_ARBRE, 'P_A(B) au lieu de P_B(A)'),
                E('n*r/(d*s)', M_INTERSECTION, 'P(A ∩ B) sans diviser'),
                E('(n*r+(d-n)*m)/(d*s)', M_DENOMINATEUR, 'P(B) au lieu de P_B(A)')]),
    ],
    # Tableau croisé : P_B(A)
    'f3e68e4b': [
        (0, 0, [E('a/(a+b)', M_TC_INVERSE_B, 'P_A(B) au lieu de P_B(A)'),
                E('a/(a+b+c+d)', M_TC_TOTAL, 'Division par l\'effectif total (P(A ∩ B))'),
                E('(a+b)/(a+b+c+d)', M_TC_SANS_CONDITION_A, 'P(A) sans condition')]),
    ],
    # Tableau croisé : P_A(B) et P_Ā(B)
    '4016b05c': [
        (vi, ci, errs) for vi in (0, 1) for ci, errs in (
            (0, [E('a/(a+b+c+d)', M_TC_TOTAL, 'Division par l\'effectif total (P(A ∩ B))'),
                 E('a/(a+c)', M_TC_INVERSE_A, 'P_B(A) au lieu de P_A(B)'),
                 E('(a+c)/(a+b+c+d)', M_TC_SANS_CONDITION_B, 'P(B) sans condition')]),
            (1, [E('c/(a+b+c+d)', M_TC_TOTAL, 'Division par l\'effectif total (P(Ā ∩ B))'),
                 E('c/(a+c)', M_TC_INVERSE_ABARRE, 'P_B(Ā) au lieu de P_Ā(B)'),
                 E('b/(a+b)', M_TC_CONTRAIRE, '1 − P_A(B) au lieu de P_Ā(B)')]),
        )
    ],
    # Test de dépistage
    'a9c71276': [
        (0, 0, [E('p*s/10000', M_FAUX_POSITIFS_OUBLIES, 'Un seul chemin (malades)'),
                E('(s+100-t)/100', M_TAUX_TEST_ADDITIONNES, 'Pourcentages additionnés'),
                E('(p*s+(100-p)*t)/10000', M_NEGATIF_PRIS, 'Pourcentage de tests négatifs pris pour les positifs')]),
        (0, 1, [E('s/100', M_SENSIBILITE, 'P_M(T) au lieu de P_T(M)', 'a2'),
                E('p/100', M_PREVALENCE, 'P(M) au lieu de P_T(M)', 'a2'),
                E('round(100*(100-p)*(100-t)/' + PT_DEP + ')/100', M_SAIN_AU_LIEU, 'P_T(M̄) au lieu de P_T(M)', 'a2')]),
        (1, 0, [E('p*s/10000', M_FAUX_POSITIFS_OUBLIES, 'Un seul chemin (malades)'),
                E('(s+100-t)/100', M_TAUX_TEST_ADDITIONNES, 'Pourcentages additionnés'),
                E('(p*s+(100-p)*t)/10000', M_NEGATIF_PRIS, 'Pourcentage de tests négatifs pris pour les positifs')]),
        (1, 1, [E('(100-t)/100', M_FAUX_POS_COND, 'P_M̄(T) au lieu de P_T(M̄)', 'a2'),
                E('round(100*p*s/' + PT_DEP + ')/100', M_MALADE_AU_LIEU, 'P_T(M) au lieu de P_T(M̄)', 'a2'),
                E('round((100-p)*(100-t)/100)/100', M_SAIN_ET_POSITIF, 'P(M̄ ∩ T) sans diviser', 'a2')]),
    ],
    # Faux positifs : P_M(T) ou P_T(M)
    '94b22887': [
        (0, 0, [E('(vp)/10000', M_TAB_TOTAL_M, 'Division par l\'effectif total'),
                E('(vp)/(tp)', M_TAB_PAR_POSITIFS, 'P_T(M) au lieu de P_M(T)'),
                E('(fn)/(m)', M_TAB_NEGATIFS, 'Tests négatifs au lieu de positifs')]),
        (0, 1, [E('(vp)/(m)', M_TAB_PAR_MALADES, 'P_M(T) au lieu de P_T(M)'),
                E('(vp)/10000', M_TAB_TOTAL_T, 'Division par l\'effectif total'),
                E('(fp)/(tp)', M_TAB_NON_MALADES, 'P_T(M̄) au lieu de P_T(M)')]),
        (1, 0, [E('fn', M_FAUX_NEGATIFS, 'Faux négatifs au lieu des faux positifs'),
                E('tp', M_TOUS_POSITIFS, 'Tous les tests positifs'),
                E('vn', M_VRAIS_NEGATIFS, 'Vrais négatifs au lieu des faux positifs')]),
        (1, 1, [E('(fp)/(nm)', M_TAB_PAR_NON_MALADES, 'P_M̄(T) au lieu de P_T(M̄)'),
                E('(fp)/10000', M_TAB_TOTAL_T, 'Division par l\'effectif total'),
                E('(vp)/(tp)', M_TAB_MALADE_AU_LIEU, 'P_T(M) au lieu de P_T(M̄)')]),
    ],
    # Contrôle qualité : d'où vient la pièce défectueuse ?
    '2c116f4d': [
        (vi, 0, [E('a*u/10000', M_CQ_UN_CHEMIN, 'Un seul chemin (provenance A)'),
                 E('(u+w)/200', M_CQ_MOYENNE, 'Moyenne des pourcentages sans pondérer'),
                 E('(u+w)/100', M_CQ_SOMME, 'Pourcentages additionnés')]) for vi in (0, 1, 2)
    ] + [
        (0, 1, [E('u/100', M_CQ_INVERSE, 'P_A(D) au lieu de P_D(A)', 'a2'),
                E('a/100', M_CQ_PART, 'P(A) au lieu de P_D(A)', 'a2'),
                E('round(100*(100-a)*w/' + PD_CQ + ')/100', M_CQ_AUTRE_PROVENANCE, 'P_D(B) au lieu de P_D(A)',
                  'a2')]),
        (1, 1, [E('w/100', M_CQ_INVERSE, 'P_B(D) au lieu de P_D(B)', 'a2'),
                E('(100-a)/100', M_CQ_PART, 'P(B) au lieu de P_D(B)', 'a2'),
                E('round(100*a*u/' + PD_CQ + ')/100', M_CQ_AUTRE_PROVENANCE, 'P_D(A) au lieu de P_D(B)', 'a2')]),
        (2, 1, [E('(100-u)/100', M_CQ_INVERSE_SANS, 'P_A(D̄) au lieu de P_D̄(A)', 'a3'),
                E('a/100', M_CQ_PART, 'P(A) au lieu de P_D̄(A)', 'a3'),
                E('round(1000*a*u/' + PD_CQ + ')/1000', M_CQ_MAUVAISE_CONDITION, 'P_D(A) au lieu de P_D̄(A)',
                  'a3')]),
    ],
    # « Parmi les… » : tableau croisé ou sondage
    '77d6fedc': [
        (0, 0, [E('sd/(sd+se)', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('sd/(sd+pd+td+se+pe+te)', M_PARMI_TOTAL, 'Division par l\'effectif total'),
                E('(sd+se)/(sd+pd+td+se+pe+te)', M_PARMI_SANS_CONDITION, 'Proportion de secondes sans condition')]),
        (0, 1, [E('sd/(sd+pd+td)', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('sd/(sd+pd+td+se+pe+te)', M_PARMI_TOTAL, 'Division par l\'effectif total'),
                E('(sd+pd+td)/(sd+pd+td+se+pe+te)', M_PARMI_SANS_CONDITION,
                  'Proportion de demi-pensionnaires sans condition')]),
        (1, 0, [E('c/b', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('c/N', M_PARMI_TOTAL, 'Division par l\'effectif total'),
                E('l/N', M_PARMI_SANS_CONDITION, 'Proportion d\'élèves à plus de 10 km sans condition')]),
        (1, 1, [E('c/l', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('c/N', M_PARMI_TOTAL, 'Division par l\'effectif total'),
                E('b/N', M_PARMI_SANS_CONDITION, 'Proportion d\'élèves qui prennent le bus sans condition')]),
        (2, 0, [E('x1/(x1+x2)', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('x1/100', M_PARMI_LU, 'Pourcentage du tableau recopié (intersection)'),
                E('(x1+x2)/100', M_PARMI_SANS_CONDITION, 'Proportion de filles sans condition')]),
        (2, 1, [E('x1/(x1+x3)', M_PARMI_ECHANGE, 'Probabilité de l\'autre question (conditionnement inversé)'),
                E('x1/100', M_PARMI_LU, 'Pourcentage du tableau recopié (intersection)'),
                E('(x1+x3)/100', M_PARMI_SANS_CONDITION, 'Proportion de sportifs en club sans condition')]),
    ],
    # Espérance à partir de la loi
    '8354a0e7': [
        (0, 0, [E('(x1+x2+x3+x4)/4', M_MOYENNE_VALEURS, 'Moyenne des valeurs sans les probabilités'),
                E('1', M_SOMME_PROBAS, 'Somme des probabilités'),
                E('(S-a*(x1))/10', M_TERME_OUBLIE, 'Terme de la première valeur oublié')]),
        (1, 0, [E('(x1+x2+x3)/3', M_MOYENNE_VALEURS, 'Moyenne des valeurs sans les probabilités'),
                E('1', M_SOMME_PROBAS, 'Somme des probabilités'),
                E('(S-a*(x1))/12', M_TERME_OUBLIE, 'Terme de la première valeur oublié')]),
        (2, 0, [E('3/2', M_MOYENNE_VALEURS, 'Moyenne des valeurs sans les probabilités'),
                E('1', M_SOMME_PROBAS, 'Somme des probabilités'),
                E('(b+2*c)/10', M_TERME_OUBLIE, 'Terme de la dernière valeur oublié')]),
    ],
    # Espérance à partir d'un énoncé
    '6fbc355c': [
        (0, 0, [E('(gr+gv)/3', M_MOYENNE_GAINS, 'Moyenne des gains sans les probabilités'),
                E('r*gr+v*gv', M_EFFECTIFS, 'Effectifs pris pour des probabilités'),
                E('r*gr/N', M_GAIN_OUBLIE, 'Gain des boules vertes oublié')]),
        (1, 0, [E('(a+b)/6', M_FACES_45, 'Faces 4 et 5 comptées une seule fois'),
                E('(a+b)/3', M_MOYENNE_GAINS, 'Moyenne des gains sans les probabilités'),
                E('a/6', M_GAIN_OUBLIE, 'Gain des faces 4 et 5 oublié')]),
        (2, 0, [E('4*a+12*b', M_EFFECTIFS, 'Effectifs pris pour des probabilités'),
                E('(a+b)/3', M_MOYENNE_GAINS, 'Moyenne des gains sans les probabilités'),
                E('4*a/N', M_GAIN_OUBLIE, 'Gain des figures oublié')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Variables des specs (une spec par erreur prévue de la variation) ; variables dérivées recalculées
# ---------------------------------------------------------------------------------------------

V94 = {'m': 200, 's': 95, 'sp': 95, 'fn': 10, 'fp': 490, 'nm': 9800, 'tp': 680, 'vn': 9310, 'vp': 190}

SPECS = {
    '9d7c4d98': [S(0, {'a': 3, 'b': 6, 'c': 2}), S(1, {'a': 4, 'c': 7, 't': 3, 'u': 2}),
                 S(2, {'d': 5, 'm': 3, 'n': 2, 'q': 7, 'r': 2, 's': 3})],
    '1cfc575d': [S(0, {'a': 3, 'b': 6, 'c': 2}), S(1, {'a': 4, 'c': 7, 't': 3, 'u': 2}),
                 S(2, {'d': 5, 'm': 3, 'n': 2, 'q': 7, 'r': 2, 's': 3})],
    '5ba712bc': [S(0, {'a': 3, 'b': 6, 'c': 2}), S(1, {'a': 4, 'c': 7, 't': 3, 'u': 2}),
                 S(2, {'d': 5, 'm': 5, 'n': 2, 'q': 7, 'r': 3, 's': 7})],
    '6dd2f133': [S(0, {'k': 3, 'da': 5, 'db': 2}), S(1, {'k': 7, 'm': 8, 'n': 3})],
    '69a05f98': [S(0, {'a': 3, 'b': 6, 'c': 2}), S(1, {'a': 3, 'b': 6, 'c': 2}),
                 S(2, {'d': 5, 'm': 5, 'n': 2, 'q': 7, 'r': 3, 's': 7})],
    'f3e68e4b': [S(0, {'a': 12, 'b': 24, 'c': 18, 'd': 46})],
    '4016b05c': [S(0, {'a': 12, 'b': 28, 'c': 15, 'd': 45}), S(1, {'a': 12, 'b': 28, 'c': 15, 'd': 45})],
    'a9c71276': [S(0, {'p': 5, 's': 90, 't': 95}), S(1, {'p': 10, 's': 80, 't': 90})],
    '94b22887': [S(0, V94), S(1, V94)],
    '2c116f4d': [S(0, {'a': 60, 'u': 3, 'w': 5}), S(1, {'a': 75, 'u': 2, 'w': 9}), S(2, {'a': 60, 'u': 3, 'w': 5})],
    '77d6fedc': [S(0, {'k': 30, 'm': 35, 'n': 25, 'x': 40, 'y': 50, 'z': 45}),
                 S(1, {'g': 30, 'h': 80, 'q': 50, 'r': 100}), S(2, {'f': 9, 'o': 12, 'v': 15})],
    '8354a0e7': [S(0, {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'd1': 1, 'd2': 2, 'd3': 3, 'x1': -2}),
                 S(1, {'a': 3, 'b': 5, 'c': 4, 'd1': 2, 'd2': 3, 'x1': -3}),
                 S(2, {'a': 3, 'b': 4, 'c': 2, 'd': 1})],
    '6fbc355c': [S(0, {'b': 2, 'r': 3, 'v': 5, 'gr': 6, 'gv': 2}), S(1, {'a': 7, 'b': 3}),
                 S(2, {'N': 52, 'a': 6, 'b': 2})],
}


# ---------------------------------------------------------------------------------------------
# Calcul des réponses concrètes des specs (fractions exactes)
# ---------------------------------------------------------------------------------------------

EVAL = re.compile(r'^\{\{eval:(.*?)(?:;(a\d))?\}\}$')
VAR = re.compile(r'^\{\{(\w+)\}\}$')


def py_value(expr, env):
    """Valeur exacte d'une expression `{{eval:…}}` (fractions ; `^` → `**`)."""
    return eval(expr.replace('^', '**'), {'__builtins__': {}, 'round': py_round, 'abs': abs}, dict(env))


def py_round(x):
    """Arrondi au plus proche ; une demi-valeur est refusée (convention d'arrondi du moteur non reproduite)."""
    x = Fraction(x)
    assert (x * 2).denominator != 1 or x.denominator == 1, f'arrondi d\'une demi-valeur : {x}'
    return Fraction(round(x))


def derived_env(variation, given):
    """Variables de la spec + variables dérivées (`eval:…` / `{{eval:…}}`) calculées dans l'ordre."""
    env = {k: Fraction(v) for k, v in given.items()}
    for var in variation.get('variables', []):
        name, expr = var['name'], var['expression']
        if name in env:
            continue
        m = re.match(r'^(?:eval:(.*)|\{\{eval:(.*)\}\})$', expr)
        assert m, f'variable {name} à fournir dans la spec ({expr})'
        env[name] = Fraction(py_value(m.group(1) or m.group(2), env))
    return env


def latex_of(answer, env):
    """Réponse concrète (LaTeX) qu'un élève taperait pour le gabarit `answer`."""
    m = VAR.match(answer)
    if m:
        return latex_exact(env[m.group(1)]), env[m.group(1)]
    m = EVAL.match(answer)
    assert m, f'gabarit non pris en charge : {answer}'
    value = Fraction(py_value(m.group(1), env))
    if m.group(2):
        digits = int(m.group(2)[1:])
        scaled = value * 10 ** digits
        assert scaled.denominator == 1, f'valeur arrondie non décimale : {value}'
        n = int(scaled)
        s = str(abs(n)).rjust(digits + 1, '0')
        text = s[:-digits] + '{,}' + s[-digits:]
        return ('-' if n < 0 else '') + text, value
    return latex_exact(value), value


def latex_exact(value):
    value = Fraction(value)
    sign = '-' if value < 0 else ''
    value = abs(value)
    if value.denominator == 1:
        return sign + str(value.numerator)
    return sign + '\\frac{' + str(value.numerator) + '}{' + str(value.denominator) + '}'


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def specs_of(m, id8):
    out = []
    cases = ERREURS[id8]
    for vi, given in SPECS[id8]:
        variation = m['variations'][vi]
        env = derived_env(variation, given)
        blanks = variation['blanks']
        rights = [latex_of(b['expectedAnswer'], env) for b in blanks]
        for cvi, ci, erreurs in cases:
            if cvi != vi:
                continue
            seen = []
            for err in erreurs:
                text, value = latex_of(err['answer'], env)
                assert value != rights[ci][1], f'{id8} v{vi + 1} case {ci + 1} : « {err["label"]} » vaut la réponse'
                # Deux erreurs de même valeur : la première l'emporte, la spec de la seconde serait rouge
                assert value not in seen, f'{id8} v{vi + 1} case {ci + 1} : « {err["label"]} » vaut une erreur précédente'
                seen.append(value)
                answers = [r[0] for r in rights]
                answers[ci] = text
                out.append(spec_json(vi, given, answers, err['message']))
    return out


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        for err in erreurs:
            assert len(err['label']) <= 80, err['label']
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + specs_of(m, id8)
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
