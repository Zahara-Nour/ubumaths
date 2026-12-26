"""Ajoute les erreurs prévues (et leurs specs) aux 18 modèles publiés repris dans les séries du
chantier series-seconde-information, exportés dans scripts/questions/2-series-information-publies/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-information-progress.md, section
« Lot des modèles : phase 0 », « Publiés à compléter ». Seules les cases d'écriture en reçoivent
(ni choix, ni étapes à ranger). Le juge compare la valeur : une erreur qui peut valoir la réponse
juste pour un tirage n'est pas retenue (écarts à la phase 0 dits au journal).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-seconde-information-publies.py scripts/questions/2-series-information-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- afbfa8c6 : pourcentages de pourcentages, effectifs ----------------------------------------
M_AF_P2 = ("Tu as pris le premier pourcentage du nombre d'habitants, mais pas le second : il faut"
           " encore en prendre le pourcentage demandé.")
M_AF_P1 = ("Le second pourcentage porte sur ceux qui ont un emploi, pas sur tous les habitants :"
           " calcule d'abord le nombre d'habitants qui ont un emploi.")
M_AF_ADD = ("On n'ajoute pas les pourcentages : on prend un pourcentage d'un pourcentage, on"
            " multiplie.")
V_AF0 = {'n': 5000, 'p1': 60, 'p2': 30}
M_AF_ADD3 = ("On n'ajoute pas les pourcentages : chacun porte sur le groupe précédent, on"
             " multiplie les proportions.")
M_AF_SANS1 = ("Les internes sont un pourcentage des filles, pas de tous les élèves : multiplie"
              " aussi par la proportion de filles.")
M_AF_SANS3 = ("Tu t'es arrêté aux filles internes : il faut encore prendre le pourcentage de celles"
              " qui font du sport.")
V_AF1 = {'p1': 50, 'p2': 20, 'p3': 50}
LOT['afbfa8c6'] = [
    (0, 0, [e('{{eval:(n)*(p1)/100}}', M_AF_P2, 'Second pourcentage oublié'),
            e('{{eval:(n)*(p2)/100}}', M_AF_P1, 'Premier pourcentage oublié'),
            e('{{eval:(n)*((p1)+(p2))/100}}', M_AF_ADD, 'Pourcentages ajoutés')],
     [s(0, V_AF0, '3000', M_AF_P2, '3000'), s(0, V_AF0, '1500', M_AF_P1, '1500'),
      s(0, V_AF0, '4500', M_AF_ADD, '4500')]),
    (1, 0, [e('{{eval:(p1)+(p2)+(p3)}}', M_AF_ADD3, 'Pourcentages ajoutés'),
            e('{{eval:(p2)*(p3)/100;d}}', M_AF_SANS1, 'Proportion de filles oubliée'),
            e('{{eval:(p1)*(p2)/100;d}}', M_AF_SANS3, 'Dernier pourcentage oublié')],
     [s(1, V_AF1, '120', M_AF_ADD3, '120 %'), s(1, V_AF1, '10', M_AF_SANS1, '10 %'),
      s(1, {'p1': 50, 'p2': 20, 'p3': 80}, '10', M_AF_SANS3, '10 % (p₃ = 80)')]),
]

# --- 5ffcde13 : comparer deux quantités par leur différence --------------------------------------
M_5F_ORD = "On demande (prix A) − (prix B), dans cet ordre : tu as calculé (prix B) − (prix A)."
M_5F_INS = "Le tarif A a aussi des frais d'inscription : ajoute-les au prix A."
M_5F_HEU = "Le prix A comprend aussi le prix des heures : inscription + tarif horaire × durée."
V_5F = {'f': 12, 'a': 2, 'g': 3, 'b': 5, 'h': 5, 'pos': 0, 'neg': 1, 'idx': 0}
M_5F_ORD1 = ("On demande (distance de Léa) − (distance de Tom), dans cet ordre : tu as calculé"
             " l'inverse.")
M_5F_TOUR = "Léa fait plusieurs tours : sa distance est le nombre de tours × la longueur de la piste."
M_5F_SOUS = "Tu as donné la distance de Léa : il faut encore lui soustraire celle de Tom."
V_5F1 = {'n': 4, 't': 400, 'dw': 2, 'tom': 1800, 'pos': 0, 'neg': 1, 'idx': 1}
LOT['5ffcde13'] = [
    (0, 0, [e('{{eval:(g)*(h)-(f)}}', M_5F_ORD, 'Ordre inversé'),
            e('{{eval:-(g)*(h)}}', M_5F_INS, 'Inscription oubliée'),
            e('{{eval:(f)-(b)*(h)}}', M_5F_HEU, 'Heures du tarif A oubliées')],
     [s(0, V_5F, ['3', '0'], M_5F_ORD, '3'), s(0, V_5F, ['-15', '0'], M_5F_INS, '−15'),
      s(0, V_5F, ['-13', '0'], M_5F_HEU, '−13')]),
    (1, 0, [e('{{eval:(tom)-(n)*(t)}}', M_5F_ORD1, 'Ordre inversé'),
            e('{{eval:(t)-(tom)}}', M_5F_TOUR, 'Un seul tour'),
            e('{{eval:(n)*(t)}}', M_5F_SOUS, 'Rien soustrait')],
     [s(1, V_5F1, ['200', '1'], M_5F_ORD1, '200'), s(1, V_5F1, ['-1400', '1'], M_5F_TOUR, '−1400'),
      s(1, V_5F1, ['1600', '1'], M_5F_SOUS, '1600')]),
]

# --- 313ae1a2 : comparer deux quantités par leur rapport -----------------------------------------
M_31_INV = "Le rapport demandé a la quantité de A au numérateur : tu as calculé l'inverse."
M_31_DIF = "Tu as calculé la différence des deux quantités : on demande leur rapport (un quotient)."
LOT['313ae1a2'] = [
    (0, 0, [e('{{eval:20/(r)}}', M_31_INV, 'Rapport renversé'),
            e('{{eval:((r)-20)*(w)}}', M_31_DIF, 'Différence')],
     [s(0, {'r': 30, 't': 0, 'w': 4}, ['\\frac{2}{3}', '0'], M_31_INV, '2/3'),
      s(0, {'r': 30, 't': 0, 'w': 4}, ['40', '0'], M_31_DIF, '40')]),
    (1, 0, [e('{{eval:20/(r)}}', M_31_INV, 'Rapport renversé'),
            e('{{eval:((r)-20)*(w)*50}}', M_31_DIF, 'Différence')],
     [s(1, {'r': 30, 't': 0, 'w': 4}, ['\\frac{2}{3}', '0'], M_31_INV, '2/3'),
      s(1, {'r': 30, 't': 0, 'w': 4}, ['2000', '0'], M_31_DIF, '2000')]),
]

# --- 52516a54 : interpréter une différence ------------------------------------------------------
M_52_SENS = "x − y est l'écart de Paul à Zoé : le salaire de Paul est y + (x − y)."
M_52_DIF = "Tu as donné l'écart entre les deux salaires : ajoute-le au salaire de Zoé."
M_52_SENS1 = "L − T est l'écart de Léa à Tom : le score de Léa est T + (L − T)."
M_52_DIF1 = "Tu as donné l'écart entre les deux scores : ajoute-le au score de Tom."
LOT['52516a54'] = [
    (0, 1, [e('{{eval:(y)-10*(d)}}', M_52_SENS, 'Sens inversé'),
            e('{{eval:10*(d)}}', M_52_DIF, 'La différence seule')],
     [s(0, {'d': -12, 't': 1, 'y': 1800}, ['1', '1920'], M_52_SENS, '1920'),
      s(0, {'d': -12, 't': 1, 'y': 1800}, ['1', '-120'], M_52_DIF, '−120')]),
    (1, 1, [e('{{eval:(s)-(d)}}', M_52_SENS1, 'Sens inversé'),
            e('{{d}}', M_52_DIF1, 'La différence seule')],
     [s(1, {'d': 25, 's': 140, 't': 0}, ['0', '115'], M_52_SENS1, '115'),
      s(1, {'d': 25, 's': 140, 't': 0}, ['0', '25'], M_52_DIF1, '25')]),
]

# --- 1d25a492 : interpréter un rapport ----------------------------------------------------------
M_1D_DEC = "Tu as donné le taux en écriture décimale : écris-le en pourcentage (multiplie par 100)."
M_1D_M = ("Multiplier par ce nombre, c'est garder 100 % et ajouter la hausse : le pourcentage"
          " d'augmentation est le coefficient moins 1, écrit en pourcentage.")
M_1D_COEF = "Tu as recopié le coefficient : le pourcentage d'augmentation est (coefficient − 1) × 100."
LOT['1d25a492'] = [
    (0, 1, [e('{{eval:abs((q)-100)/100;d}}', M_1D_DEC, 'Taux en écriture décimale')],
     [s(0, {'q': 80, 't': 1}, ['1', '0{,}2'], M_1D_DEC, '0,2')]),
    (1, 0, [e('{{m}}', M_1D_M, 'Coefficient lu en pourcentage'),
            e('{{eval:(m)/100;d}}', M_1D_COEF, 'Coefficient recopié')],
     [s(1, {'m': 150}, '150', M_1D_M, '150'), s(1, {'m': 150}, '1{,}5', M_1D_COEF, '1,5')]),
]

# --- e12e58cb / d98aa53a : coefficient d'une hausse, d'une baisse -------------------------------
M_E1_TAUX = "Tu as donné le taux : le coefficient multiplicateur d'une hausse est 1 + taux."
M_E1_100 = "Le pourcentage s'écrit sur 100 : 7 %, c'est 0,07, et le coefficient est 1 + 0,07."
M_E1_BAI = "C'est une augmentation : le coefficient est plus grand que 1, on ajoute le taux à 1."
LOT['e12e58cb'] = [
    (0, 0, [e('{{eval:a/100;d}}', M_E1_TAUX, 'Taux seul'),
            e('{{eval:1+a}}', M_E1_100, 'Pourcentage non divisé'),
            e('{{eval:1-a/100;d}}', M_E1_BAI, 'Coefficient de baisse')],
     [s(0, {'a': 7}, '0{,}07', M_E1_TAUX, '0,07'), s(0, {'a': 7}, '8', M_E1_100, '8'),
      s(0, {'a': 7}, '0{,}93', M_E1_BAI, '0,93')]),
]
M_D9_HAU = "C'est une diminution : le coefficient est plus petit que 1, on retranche le taux de 1."
M_D9_100 = "Le pourcentage s'écrit sur 100 : 7 %, c'est 0,07, et le coefficient est 1 − 0,07."
LOT['d98aa53a'] = [
    (0, 0, [e('{{eval:1+a/100;d}}', M_D9_HAU, 'Coefficient de hausse'),
            e('{{eval:1-a}}', M_D9_100, 'Pourcentage non divisé')],
     [s(0, {'a': 71}, '1{,}71', M_D9_HAU, '1,71'), s(0, {'a': 7}, '-6', M_D9_100, '−6')]),
]

# --- 2562438e / e05bb79b : pourcentage d'une hausse, d'une baisse -------------------------------
M_25_COEF = ("Tu as écrit le coefficient en pourcentage : il contient les 100 % de départ. Le"
             " pourcentage d'augmentation est (coefficient − 1) × 100.")
M_25_SIG = "Le coefficient est plus grand que 1 : c'est une augmentation, le pourcentage est positif."
LOT['2562438e'] = [
    (0, 0, [e('{{eval:100+a}}%', M_25_COEF, 'Coefficient × 100'),
            e('{{eval:-a}}%', M_25_SIG, 'Signe')],
     [s(0, {'a': 34}, '134\\%', M_25_COEF, '134 %'), s(0, {'a': 34}, '-34\\%', M_25_SIG, '−34 %')]),
]
M_E0_COEF = ("Tu as écrit le coefficient en pourcentage : c'est ce qui reste. Le pourcentage de"
             " diminution est ce qu'on a perdu, (1 − coefficient) × 100.")
LOT['e05bb79b'] = [
    (0, 0, [e('{{eval:100-a}}%', M_E0_COEF, 'Coefficient × 100')],
     [s(0, {'a': 34}, '66\\%', M_E0_COEF, '66 %')]),
]

# --- de146ac1 : variation absolue -----------------------------------------------------------------
M_DE_ORD = "La variation absolue est V₂ − V₁, arrivée moins départ : tu as calculé V₁ − V₂."
M_DE_FIN = "Tu as donné le nouveau prix : la variation absolue est la différence des deux prix."
LOT['de146ac1'] = [
    (0, 0, [e('{{eval:(v1)-(v2)}}', M_DE_ORD, 'Ordre inversé'),
            e('{{v2}}', M_DE_FIN, 'Valeur finale')],
     [s(0, {'d': -15, 'v1': 120, 'v2': 105}, '15', M_DE_ORD, '15'),
      s(0, {'d': -15, 'v1': 120, 'v2': 105}, '105', M_DE_FIN, '105')]),
]

# --- c4372fd8 : appliquer une évolution ---------------------------------------------------------
M_C4_HAU = "Tu as calculé la hausse seule : ajoute-la au prix de départ (ou multiplie par 1 + t)."
M_C4_PLUS = "Le pourcentage n'est pas un nombre d'euros : t % du prix, c'est prix × t ÷ 100."
M_C4_BAI = "Le prix augmente : multiplie par 1 + t, pas par 1 − t."
M_C4_BAIS = "Tu as calculé la baisse seule : retire-la du prix de départ (ou multiplie par 1 − t)."
M_C4_MOINS = "Le pourcentage n'est pas un nombre d'euros : t % du prix, c'est prix × t ÷ 100."
M_C4_HAUS = "Le prix baisse : multiplie par 1 − t, pas par 1 + t."
V_C4 = {'k': 8, 't': 15, 'v': 80}
LOT['c4372fd8'] = [
    (0, 0, [e('{{eval:v*t/100;d}}', M_C4_HAU, 'La hausse seule'),
            e('{{eval:v+t}}', M_C4_PLUS, 'Pourcentage ajouté en euros'),
            e('{{eval:v*(1-t/100);d}}', M_C4_BAI, 'Baisse au lieu de hausse')],
     [s(0, V_C4, '12', M_C4_HAU, '12'), s(0, V_C4, '95', M_C4_PLUS, '95'),
      s(0, V_C4, '68', M_C4_BAI, '68')]),
    (1, 0, [e('{{eval:v*t/100;d}}', M_C4_BAIS, 'La baisse seule'),
            e('{{eval:v-t}}', M_C4_MOINS, 'Pourcentage retiré en euros'),
            e('{{eval:v*(1+t/100);d}}', M_C4_HAUS, 'Hausse au lieu de baisse')],
     [s(1, V_C4, '12', M_C4_BAIS, '12'), s(1, V_C4, '65', M_C4_MOINS, '65'),
      s(1, V_C4, '92', M_C4_HAUS, '92')]),
]

# --- 1c443c35 : retrouver la valeur initiale -----------------------------------------------------
M_1C_RET = ("Les t % portaient sur le prix de départ, pas sur le prix d'arrivée : on ne les retire"
            " pas du nouveau prix, on divise le nouveau prix par le coefficient 1 + t.")
M_1C_EUR = "Le pourcentage n'est pas un nombre d'euros : divise le nouveau prix par 1 + t."
M_1C_AJ = ("Les t % portaient sur le prix de départ, pas sur le prix d'arrivée : on ne les ajoute"
           " pas au nouveau prix, on divise le nouveau prix par le coefficient 1 − t.")
M_1C_EUR1 = "Le pourcentage n'est pas un nombre d'euros : divise le nouveau prix par 1 − t."
LOT['1c443c35'] = [
    (0, 0, [e('{{eval:p*(1-t/100);d}}', M_1C_RET, 't % retirés du nouveau prix'),
            e('{{eval:p-t;d}}', M_1C_EUR, 'Pourcentage retiré en euros')],
     [s(0, {'k': 8, 'p': 96, 't': 20, 'v': 80}, '76{,}8', M_1C_RET, '76,8'),
      s(0, {'k': 8, 'p': 96, 't': 20, 'v': 80}, '76', M_1C_EUR, '76')]),
    (1, 0, [e('{{eval:p*(1+t/100);d}}', M_1C_AJ, 't % ajoutés au nouveau prix'),
            e('{{eval:p+t;d}}', M_1C_EUR1, 'Pourcentage ajouté en euros')],
     [s(1, {'k': 8, 'p': 64, 't': 20, 'v': 80}, '76{,}8', M_1C_AJ, '76,8'),
      s(1, {'k': 8, 'p': 64, 't': 20, 'v': 80}, '84', M_1C_EUR1, '84')]),
]

# --- 2dec310f : coefficients successifs ---------------------------------------------------------
M_2D_TAUX = "Les évolutions s'enchaînent : on multiplie les coefficients, on n'ajoute pas les taux."
M_2D_SOUS = "Le coefficient global est c₁ × k : on trouve k en divisant, pas en soustrayant les taux."
M_2D_MUL = "Le coefficient global est c₁ × k : on trouve k en divisant par c₁, pas en multipliant."
LOT['2dec310f'] = [
    (0, 0, [e('{{eval:(c1)+(c2)-1;d}}', M_2D_TAUX, 'Taux ajoutés')],
     [s(0, {'c1': 1.2, 'c2': 0.75}, '0{,}95', M_2D_TAUX, '0,95')]),
    (1, 0, [e('{{eval:(c1)*(c2)-(c1)+1;d}}', M_2D_SOUS, 'Taux soustraits'),
            e('{{eval:(c1)*(c1)*(c2);d}}', M_2D_MUL, 'Multiplié par c₁')],
     [s(1, {'c1': 1.2, 'c2': 0.75}, '0{,}7', M_2D_SOUS, '0,7'),
      s(1, {'c1': 1.2, 'c2': 0.75}, '1{,}08', M_2D_MUL, '1,08')]),
]

# --- 36abc642 : composer deux évolutions ---------------------------------------------------------
M_36_C_TAUX = "On n'ajoute pas les taux : on multiplie les coefficients des deux évolutions."
M_36_C_SOM = "On multiplie les coefficients des deux évolutions, on ne les ajoute pas."
M_36_T_TAUX = "On n'ajoute pas les taux : le taux global est le coefficient global moins 1."
M_36_T_COEF = "Tu as écrit le coefficient en pourcentage : le taux global est (coefficient − 1) × 100."
ERR_36 = {  # variation → (signe de a, signe de b)
    0: ('+', '-'), 1: ('-', '+'), 2: ('+', '+')}
SPEC_36 = {  # a = 10, b = 20 : coefficient, taux, taux ajoutés (coef.), somme, taux ajoutés, × 100
    0: ('0{,}88', '-12', '0{,}9', '1{,}9', '-10', '88'),
    1: ('1{,}08', '+8', '1{,}1', '2{,}1', '10', '108'),
    2: ('1{,}32', '+32', '1{,}3', '2{,}3', '30', '132')}
LOT['36abc642'] = []
for vi, (sa, sb) in ERR_36.items():
    c1 = '(1' + sa + 'a/100)'
    c2 = '(1' + sb + 'b/100)'
    taux = '(' + sa + 'a' + sb + 'b)'
    co, ta, ct, cs, tt, tc = SPEC_36[vi]
    v = {'a': 10, 'b': 20}
    LOT['36abc642'] += [
        (vi, 0, [e('{{eval:1+' + taux + '/100;d}}', M_36_C_TAUX, 'Taux ajoutés'),
                 e('{{eval:' + c1 + '+' + c2 + ';d}}', M_36_C_SOM, 'Coefficients ajoutés')],
         [s(vi, v, [ct, ta], M_36_C_TAUX, ct), s(vi, v, [cs, ta], M_36_C_SOM, cs)]),
        (vi, 1, [e('{{eval:' + taux + ';d}}', M_36_T_TAUX, 'Taux ajoutés'),
                 e('{{eval:100*' + c1 + '*' + c2 + ';d}}', M_36_T_COEF, 'Coefficient × 100')],
         [s(vi, v, [co, tt], M_36_T_TAUX, tt), s(vi, v, [co, tc], M_36_T_COEF, tc)]),
    ]

# --- 7a763528 : coefficient réciproque ----------------------------------------------------------
M_7A_OPP = ("Prendre l'opposé du taux ne ramène pas au départ : le coefficient réciproque est"
            " l'inverse, 1 ÷ coefficient.")
M_7A_REC = "Tu as recopié le coefficient : pour revenir au départ, on multiplie par son inverse."
LOT['7a763528'] = [
    (vi, 0, [e('{{eval:1-(t)/100;d}}', M_7A_OPP, 'Opposé du taux'),
             e('{{eval:1+(t)/100;d}}', M_7A_REC, 'Coefficient recopié')],
     [s(vi, {'t': 25}, '0{,}75', M_7A_OPP, '0,75'), s(vi, {'t': 25}, '1{,}25', M_7A_REC, '1,25')])
    for vi in (0, 1)
]

# --- bbd511cb : taux réciproque -----------------------------------------------------------------
M_BB_OPP = ("Le taux opposé ne ramène pas au départ : il porte sur la nouvelle valeur. Le"
            " coefficient réciproque est l'inverse du coefficient.")
M_BB_MEME = ("Pour revenir à la valeur de départ après une {{if:s==0|hausse|baisse}}, il faut une"
             " {{if:s==0|baisse|hausse}} : le taux est {{if:s==0|négatif|positif}}.")
M_BB_MEME_H = "Pour revenir à la valeur de départ après une hausse, il faut une baisse : le taux est négatif."
M_BB_MEME_B = "Pour revenir à la valeur de départ après une baisse, il faut une hausse : le taux est positif."
LOT['bbd511cb'] = [
    (0, 0, [e('{{eval:-t}}%', M_BB_OPP, 'Opposé du taux'), e('{{t}}%', M_BB_MEME_H, 'Même taux')],
     [s(0, {'t': 25}, '-25\\%', M_BB_OPP, '−25 %'), s(0, {'t': 25}, '25\\%', M_BB_MEME_H, '25 %')]),
    (1, 0, [e('{{t}}%', M_BB_OPP, 'Opposé du taux'), e('{{eval:-t}}%', M_BB_MEME_B, 'Même taux')],
     [s(1, {'t': 20}, '20\\%', M_BB_OPP, '20 %'), s(1, {'t': 20}, '-20\\%', M_BB_MEME_B, '−20 %')]),
    (2, 0, [e('{{eval:-t}}%', M_BB_OPP, 'Opposé du taux'), e('{{t}}%', M_BB_MEME_H, 'Même taux')],
     [s(2, {'t': 10}, '-10\\%', M_BB_OPP, '−10 %'), s(2, {'t': 10}, '10\\%', M_BB_MEME_H, '10 %')]),
]

# --- 8b59ca4b : évolution répétée ---------------------------------------------------------------
M_8B_NT = ("Les évolutions se composent : on multiplie n fois par le coefficient, on ne multiplie"
           " pas le taux par n.")
M_8B_NC = "n évolutions successives : le coefficient est élevé à la puissance n, pas multiplié par n."
M_8B_100 = "Le taux s'écrit sur 100 : t %, c'est t ÷ 100, et le coefficient est 1 ± t ÷ 100."
LOT['8b59ca4b'] = [
    (0, 0, [e('{{eval:1+(n)*(t)/100;d}}', M_8B_NT, 'Taux multiplié par n'),
            e('{{eval:(n)*(1+t/100);d}}', M_8B_NC, 'Coefficient multiplié par n'),
            e('{{eval:1+t}}^{ {{n}} }', M_8B_100, 'Pourcentage non divisé')],
     [s(0, {'n': 5, 't': 3}, '1{,}15', M_8B_NT, '1,15'), s(0, {'n': 5, 't': 3}, '5{,}15', M_8B_NC, '5,15'),
      s(0, {'n': 5, 't': 3}, '4^5', M_8B_100, '4⁵')]),
    (1, 0, [e('{{eval:1-(n)*(t)/100;d}}', M_8B_NT, 'Taux multiplié par n'),
            e('{{eval:(n)*(1-t/100);d}}', M_8B_NC, 'Coefficient multiplié par n'),
            e('{{eval:1-t}}^{ {{n}} }', M_8B_100, 'Pourcentage non divisé')],
     [s(1, {'n': 5, 't': 3}, '0{,}85', M_8B_NT, '0,85'), s(1, {'n': 5, 't': 3}, '4{,}85', M_8B_NC, '4,85'),
      s(1, {'n': 5, 't': 3}, '(-2)^5', M_8B_100, '(−2)⁵')]),
]

# --- 2ffa6d80 : boucle bornée -------------------------------------------------------------------
# t = 0 : range(n), somme de i ; t = 1 : range(1, n + 1), somme de i ; t = 2 : range(n), ajout de k
M_2F_PLUS = ('{{if:t==1|range(1, n + 1) donne les entiers de 1 à n : n est le dernier, il n\'y a pas'
             ' de tour de plus.|range(n) donne n valeurs, de 0 à n − 1 : n n\'est pas compris.}}')
M_2F_MOINS = ('{{if:t==1|range(1, n + 1) va jusqu\'à n compris : n est le dernier entier'
              ' ajouté.|range(n) fait n tours exactement : compte-les, de 0 à n − 1.}}')
M_2F_PLUS0 = 'range(n) donne n valeurs, de 0 à n − 1 : n n\'est pas compris.'
M_2F_PLUS1 = 'range(1, n + 1) donne les entiers de 1 à n : n est le dernier, il n\'y a pas de tour de plus.'
M_2F_MOINS0 = 'range(n) fait n tours exactement : compte-les, de 0 à n − 1.'
M_2F_MOINS1 = 'range(1, n + 1) va jusqu\'à n compris : n est le dernier entier ajouté.'
SEL = '(1-min(abs((t)-{k}),1))'
E_PLUS = ('{{eval:' + SEL.format(k=0) + '*((n)*((n)+1)/2)+' + SEL.format(k=1) + '*(((n)+1)*((n)+2)/2)+'
          + SEL.format(k=2) + '*((k)*((n)+1))}}')
E_MOINS = ('{{eval:' + SEL.format(k=0) + '*(((n)-1)*((n)-2)/2)+' + SEL.format(k=1) + '*((n)*((n)-1)/2)+'
           + SEL.format(k=2) + '*((k)*((n)-1))}}')
M_2F_Q1 = "La boucle multiplie x par q à chaque tour : n tours, donc n multiplications, pas n − 1."
M_2F_Q2 = "range(n) fait n tours, pas n + 1 : x est multiplié n fois par q."
M_2F_QN = "À chaque tour, x est multiplié par q : au bout de n tours, x = a × qⁿ, pas a × q × n."
V_2F1 = {'a': 2, 'q': 3, 'n': 4, 'rep': 162}
LOT['2ffa6d80'] = [
    (0, 0, [e(E_PLUS, M_2F_PLUS, 'Un tour de trop'), e(E_MOINS, M_2F_MOINS, 'Un tour de moins')],
     [s(0, {'t': 0, 'n': 5, 'k': 3, 'rep': 10}, '15', M_2F_PLUS0, '15 (t = 0)'),
      s(0, {'t': 0, 'n': 5, 'k': 3, 'rep': 10}, '6', M_2F_MOINS0, '6 (t = 0)'),
      s(0, {'t': 1, 'n': 5, 'k': 3, 'rep': 15}, '21', M_2F_PLUS1, '21 (t = 1)'),
      s(0, {'t': 1, 'n': 5, 'k': 3, 'rep': 15}, '10', M_2F_MOINS1, '10 (t = 1)'),
      s(0, {'t': 2, 'n': 5, 'k': 3, 'rep': 15}, '18', M_2F_PLUS0, '18 (t = 2)'),
      s(0, {'t': 2, 'n': 5, 'k': 3, 'rep': 15}, '12', M_2F_MOINS0, '12 (t = 2)')]),
    (1, 0, [e('{{eval:(a)*(q)^((n)-1)}}', M_2F_Q1, 'Un tour de moins'),
            e('{{eval:(a)*(q)^((n)+1)}}', M_2F_Q2, 'Un tour de trop'),
            e('{{eval:(a)*(q)*(n)}}', M_2F_QN, 'Multiplié par n')],
     [s(1, V_2F1, '54', M_2F_Q1, '54'), s(1, V_2F1, '486', M_2F_Q2, '486'),
      s(1, V_2F1, '24', M_2F_QN, '24')]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = [sp for c in cases for sp in c[3]]
    couverts = {(sp['variationIndex'], tuple(sp['answers'])) for sp in nouvelles}
    specs = [sp for sp in m.get('testSpecs', [])
             if not sp['description'].startswith(PREFIXE)
             and not (sp['expected']['status'] == 'incorrect'
                      and (sp['variationIndex'], tuple(sp['answers'])) in couverts)]
    for vi, ci, erreurs, _ in cases:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, sum(len(c[2]) for c in cases), 'erreurs prévues')
