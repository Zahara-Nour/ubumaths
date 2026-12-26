"""Ajoute les erreurs prévues à 19 modèles publiés repris dans les séries du chapitre du logarithme (Tle compl.).

Chantier series-tcomp-logarithme. Phase 0 validée par David le 2026-12-13 (journal, « Lot des modèles : phase 0 »,
« Erreurs prévues des publiés »). Source : l'instantané de prod `scripts/questions/tcomp-series-logarithme-publies/` ;
sortie : `scripts/questions/tcomp-series-logarithme-erreurs/`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution. Une erreur n'est retenue que si elle ne
peut égaler la bonne réponse sur aucun tirage ; d'où, sur quelques cases, moins de trois erreurs (listées dans le
journal).

Usage : python3 docs/wip/questions/series-tcomp-logarithme-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-logarithme-publies'
SORTIE = 'scripts/questions/tcomp-series-logarithme-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_DOMAINE = "ln x n'a de sens que pour x strictement positif : l'ensemble des solutions ne contient que des réels" \
            ' strictement positifs.'
M_SENS_LN = 'La fonction ln est croissante : elle garde le sens de l\'inégalité. Vérifie de quel côté sont les' \
            ' solutions.'
M_CROCHET_STRICT = "L'inégalité est stricte : la borne est exclue."
M_CROCHET_LARGE = "L'inégalité est large : la borne est incluse."
M_EXP_OUBLIEE_INEQ = 'Pour te débarrasser de ln, applique exp aux deux membres : la borne est une puissance de e.'
M_COND_LN_U = "Le logarithme n'existe que si l'expression entre parenthèses est strictement positive : ajoute cette" \
              ' condition.'
M_LN_NEG_ZERO = 'ln X est négatif ou nul quand X est entre 0 et 1, pas quand X est négatif : ln 1 = 0.'

M_EXP_K = 'ln et exp se compensent : ln de e puissance k redonne k, sans exponentielle.'
M_LN_E_UN = 'ln e vaut 1, mais ici il s\'agit de e puissance k : le logarithme redonne l\'exposant.'
M_KE = "Le logarithme ne multiplie pas par e : il redonne l'exposant."
M_LN_K = 'exp et ln se compensent : e puissance ln k redonne k, sans logarithme.'
M_EXP_DE_K = 'Tu as remplacé ln k par k : e puissance ln k vaut k lui-même.'
M_UN = 'exp et ln se compensent : le résultat est le nombre de départ, pas 1.'
M_N_LN_B = "Il reste à appliquer exp : e puissance n ln b, c'est b puissance n."
M_BE_N = 'n ln b est le logarithme de b puissance n : e puissance n ln b vaut b puissance n.'
M_SIGNE_INV = "1 sur e puissance k, c'est e puissance moins k : le logarithme vaut moins k."
M_INVERSE_LN = 'Le logarithme redonne l\'exposant, pas un inverse : 1 sur e puissance k, c\'est e puissance moins k.'
M_MOINS_INVERSE = 'Le logarithme de e puissance moins k vaut moins k, pas moins un sur k.'
M_MOINS_K = "e puissance moins ln k, c'est 1 sur e puissance ln k, donc 1 sur k."
M_K_SEUL = 'Le signe moins de l\'exposant a disparu : e puissance moins ln k vaut 1 sur k.'
M_MOINS_INV_K = "e puissance moins ln k est positif : c'est 1 sur k."

M_DIVISE = 'Pour isoler t, on divise par le coefficient de t : ici, diviser par 1 sur la durée revient à multiplier.'
M_SIGNE_T = 'Une durée est positive : en divisant par un nombre négatif, vérifie le signe des deux membres.'
M_MASSE = 'Divise d\'abord les deux membres par la masse de départ : il reste e puissance moins kt égal à 1 sur 2.'
M_LAMBDA_MULT = 'Isole lambda : on divise ln 2 par la demi-vie, on ne multiplie pas.'
M_LAMBDA_INV = 'Le quotient est renversé : lambda fois la demi-vie vaut ln 2.'
M_LAMBDA_SIGNE = 'Lambda est strictement positif : vérifie le signe.'
M_LN_OUBLIE = 'e puissance X égal à un nombre ne donne pas X égal à ce nombre : applique ln.'
M_SEUIL_NON_DIVISE = 'Divise d\'abord les deux membres par le nombre de départ : on cherche un coefficient'\
                     ' multiplicateur.'

M_EXP_LN_X = 'e puissance ln x vaut x : exp et ln se compensent.'
M_DERIVEE_LN_INVERSEE = 'ln\'(x) fois x vaut 1 : on divise 1 par x, on ne multiplie pas.'
M_DERIVEE_INVERSE = 'Tu as dérivé 1 sur x : on cherche ln\'(x) lui-même, qui vaut 1 sur x.'
M_LN_X = 'ln\'(x) fois x vaut 1 : isole ln\'(x) en divisant par x.'

M_SANS_PLUS_UN = 'Au rang trouvé par la partie entière, le seuil n\'est pas encore atteint : il faut l\'entier suivant.'
M_LINEAIRE = 'Les probabilités d\'échec se multiplient d\'un essai à l\'autre : la probabilité d\'au moins un succès' \
             ' n\'est pas n fois p.'
M_P_POUR_ECHEC = 'Aucun succès sur n essais a pour probabilité 1 moins p, puissance n : p est la probabilité du succès.'

M_EXP_B = 'Pour résoudre e puissance x égal à b, applique ln : x vaut ln b.'
M_B_SUR_E = 'Diviser par e ne défait pas l\'exponentielle : applique ln aux deux membres.'
M_B_SEUL = 'L\'exponentielle a disparu sans être défaite : applique ln aux deux membres.'
M_SIGNE_B = 'En passant la constante de l\'autre côté, son signe change.'
M_DIVISION_PARTIELLE = 'Il faut diviser tout le membre de droite par le coefficient de x, constante comprise.'
M_LN_K_OUBLIE = 'Applique ln aux deux membres : le membre de droite devient ln k.'

M_SOMME_EXP = 'Pour un quotient d\'exponentielles, on soustrait les exposants.'
M_QUOTIENT_INVERSE = 'Exposant du numérateur moins exposant du dénominateur, dans cet ordre.'
M_SIGNE_D = 'Le signe moins porte sur tout l\'exposant du dénominateur, constante comprise.'
M_PRODUIT_EXP = 'Pour un produit d\'exponentielles, on additionne les exposants, on ne les multiplie pas.'
M_SIGNE_EXPOSANT = 'Vérifie le signe des exposants : on additionne les deux exposants tels qu\'ils sont écrits.'
M_D_OUBLIE = 'La constante de l\'exposant a disparu : on additionne les exposants en entier.'

M_SENS_EXP = 'exp est croissante : elle garde le sens de l\'inégalité. Vérifie de quel côté sont les solutions.'
M_SENS_A_NEG = 'Tu divises par le coefficient de x, qui est négatif : le sens de l\'inégalité change.'

M_C_PLUS_B = 'En passant la constante de l\'autre côté, son signe change.'
M_DIVISION_B = 'Il faut diviser tout le membre de droite par le coefficient de x, constante comprise.'
M_B_MOINS_C = 'Exposant de gauche égal à exposant de droite : vérifie l\'ordre de la soustraction.'
M_SIGNE_DIFF = 'En regroupant les termes, vérifie les signes : la solution a le signe opposé.'
M_C_OUBLIE = 'Le terme en x du membre de droite passe aussi à gauche : divise par la différence des coefficients.'
M_DIVISION_OUBLIEE = 'Il reste à diviser par le coefficient de x.'
M_INVERSE_SIGNE = '1 sur e puissance u, c\'est e puissance moins u : tout l\'exposant change de signe.'

M_CONSTANTE_GARDEE = 'La dérivée d\'une constante est nulle.'
M_LN_NON_DERIVE = 'ln x se dérive aussi : sa dérivée est 1 sur x.'
M_PRODUIT_DERIVEES = 'La dérivée d\'un produit n\'est pas le produit des dérivées : utilise u\'v + uv\'.'
M_TERME_OUBLIE_PRODUIT = 'La formule du produit a deux termes : u\'v + uv\'.'
M_X_NON_DERIVE = 'Dans u\'v + uv\', il faut dériver aussi le facteur x.'
M_NUMERATEUR_ORDRE = 'Numérateur de la formule du quotient : u\'v moins uv\', dans cet ordre.'
M_QUOTIENT_DERIVEES = 'La dérivée d\'un quotient n\'est pas le quotient des dérivées.'
M_DENOMINATEUR = 'Le dénominateur de la formule du quotient est v au carré.'
M_U_PRIME_OUBLIE = 'Dérivée de u au carré : 2 fois u\' fois u ; il manque u\', la dérivée de ln x.'
M_U_OUBLIE = 'Dérivée de u au carré : 2 fois u\' fois u ; il manque le facteur ln x.'
M_CARRE_DERIVEE = 'On ne met pas la dérivée au carré : la dérivée de u au carré est 2 fois u\' fois u.'

M_SENS_VAR = 'Regarde le signe de la dérivée : elle est positive de l\'autre côté de la valeur où elle s\'annule.'
M_INVERSE_A = 'La dérivée s\'annule quand x est égal à a : vérifie le quotient.'
M_EXP_A = 'La dérivée s\'annule pour x égal à a, pas pour ln x égal à a.'
M_DOMAINE_VAR = 'La fonction n\'est définie que pour x strictement positif.'
M_RAPPORT_INVERSE = 'La dérivée s\'annule quand a divisé par x vaut b : x vaut a sur b.'
M_EXP_OUBLIEE_VAR = 'ln x supérieur ou égal à a moins 1 donne x supérieur ou égal à e puissance a moins 1 : applique exp.'
M_PLUS_UN_OUBLIE = 'La dérivée de x ln x est ln x + 1 : n\'oublie pas le 1.'
M_LIM_0_SIGNE = 'Près de 0, ln x tend vers moins l\'infini : le terme en ln x l\'emporte, avec le signe de son' \
                ' coefficient.'
M_LIM_0_CONSTANTE = 'ln x ne tend pas vers 0 quand x tend vers 0 : il tend vers moins l\'infini.'
M_LIM_INF_SIGNE = 'En plus l\'infini, ln x sur x tend vers 0 : le terme en x l\'emporte, avec le signe de son' \
                  ' coefficient.'
M_LIM_INF_ZERO = 'C\'est ln x sur x qui tend vers 0, pas la fonction : mets x en facteur.'

M_LIM_SIGNE_A = 'ln x tend vers moins l\'infini : multiplié par le coefficient, le signe dépend de celui-ci.'
M_LIM_B = 'ln x ne tend pas vers 0 quand x tend vers 0 : il tend vers moins l\'infini.'

M_UN_TOUR_DE_MOINS = 'La boucle fait un tour de plus : k va de 1 à n compris.'
M_UN_TOUR_DE_PLUS = 'La boucle s\'arrête au tour n : range(1, n + 1) va de 1 à n.'
M_DERNIER_TERME = 'La variable s accumule les termes : on renvoie leur somme, pas le dernier.'
M_FACTEUR_2N = 'La fonction renvoie 2 puissance n fois (x moins 1) : n\'oublie pas le facteur.'
M_UNE_RACINE_DE_MOINS = 'La boucle prend n racines carrées : compte les tours.'

M_A_E = 'ln x égal à a donne x égal à e puissance a.'
M_EXP_SIGNE = 'ln x égal à a donne x égal à e puissance a, pas e puissance moins a.'
M_LOG_DECIMAL = 'Le logarithme népérien est la réciproque de exp, pas de 10 puissance x.'
M_EXP_OUBLIEE_EQ = 'Applique exp aux deux membres : le membre de droite devient e puissance c.'
M_DIVISION_A_OUBLIEE = 'Il reste à diviser par le coefficient de x.'
M_SUR_DEUX = '2 ln x, c\'est ln de x au carré : x au carré vaut a.'
M_AU_CARRE = '2 ln x, c\'est ln de x au carré : x vaut racine de a.'
M_RACINE_NEGATIVE = 'ln x n\'existe que pour x strictement positif : la solution négative ne convient pas.'

M_QUOTIENT_INVERSE_SEUIL = 'On divise ln du seuil par ln q, dans cet ordre.'
M_SIMPLE = 'Les intérêts sont composés : le capital est multiplié chaque année, il ne gagne pas t % du départ.'

M_PUISSANCE_AU_LIEU_EXPOSANT = 'On demande le coefficient de ln 2 (ou de ln 3), c\'est-à-dire l\'exposant.'
M_SOMME_DES_NOMBRES = 'ln a + ln b, c\'est ln(ab) : on multiplie les nombres, on ne les additionne pas.'
M_PRODUIT_DES_TROIS = 'Soustraire ln c, c\'est diviser par c.'
M_SOUSTRACTION = 'ln a + ln b moins ln c, c\'est ln de ab sur c : on divise par c, on ne soustrait pas.'
M_SIGNE_INVERSE_PUISSANCE = 'ln(1/x) vaut moins ln x : le coefficient est négatif.'
M_INVERSE_COEFF = 'ln de a puissance n vaut n ln a : le coefficient est n, pas un inverse.'
M_MOINS_INVERSE_COEFF = 'ln de 1 sur a puissance n vaut moins n ln a.'
M_DEUX = 'Racine de a, c\'est a puissance un demi : le coefficient est un demi.'
M_MOINS_DEMI = 'ln racine de a est positif quand a dépasse 1 : le coefficient est un demi.'
M_LN_DIFFERENCE = 'Un quotient de logarithmes n\'est pas le logarithme d\'un quotient : écris ln de a puissance n' \
                  ' comme n ln a.'
M_INVERSE_N = 'ln de a puissance n vaut n ln a : le quotient vaut n.'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

E_LN = '{{if:a==0|1|e^{ {{a}} }}}'
R_6A = '{{eval:(c-b)/a}}'
R_6A_B = '{{eval:(c+b)/a}}'
INF_OPP = '{{if:a>0|-\\infty|+\\infty}}'
E_7F = '{{if:a==2|e|e^{ {{eval:a-1}} }}}'

ERREURS = {
    '14036c68': [
        (0, 0, [E(']-\\infty;' + E_LN + '[', M_DOMAINE, 'x > 0 oublié'),
                E(']' + E_LN + ';+\\infty[', M_SENS_LN, 'Sens contraire'),
                E(']0;' + E_LN + ']', M_CROCHET_STRICT, 'Crochet')]),
        (1, 0, [E(']0;' + E_LN + ']', M_SENS_LN, 'Sens contraire'),
                E(']' + E_LN + ';+\\infty[', M_CROCHET_LARGE, 'Crochet'),
                E('[{{a}};+\\infty[', M_EXP_OUBLIEE_INEQ, 'exp oubliée')]),
        (2, 0, [E(']-\\infty;{{eval:(1-b)/a}}]', M_COND_LN_U, 'Condition oubliée'),
                E(']{{eval:-b/a}};{{eval:(1-b)/a}}[', M_CROCHET_LARGE, 'Crochet'),
                E(']-\\infty;{{eval:-b/a}}]', M_LN_NEG_ZERO, 'ln X ⩽ 0 lu X ⩽ 0')]),
    ],
    '1a57c0a4': [
        (0, 0, [E('e^{ {{k}} }', M_EXP_K, 'exp gardée'), E('1', M_LN_E_UN, 'ln e = 1'),
                E('{{k}}e', M_KE, 'k e')]),
        (1, 0, [E('\\ln {{k}}', M_LN_K, 'ln gardé'), E('e^{ {{k}} }', M_EXP_DE_K, 'e puissance k'),
                E('1', M_UN, '1')]),
        (2, 0, [E('{{n}}\\ln {{b}}', M_N_LN_B, 'exp oubliée'), E('{{b}}e^{ {{n}} }', M_BE_N, 'b eⁿ')]),
        (3, 0, [E('{{k}}', M_SIGNE_INV, 'Signe'), E('\\dfrac{1}{ {{k}} }', M_INVERSE_LN, 'Inverse'),
                E('-\\dfrac{1}{ {{k}} }', M_MOINS_INVERSE, 'Moins l\'inverse')]),
        (4, 0, [E('{{eval:-k}}', M_MOINS_K, '−k'), E('{{k}}', M_K_SEUL, 'k'),
                E('-\\dfrac{1}{ {{k}} }', M_MOINS_INV_K, '−1/k')]),
    ],
    '28ede1b8': [
        (0, 0, [E('\\dfrac{\\ln 2}{ {{duree}} }', M_DIVISE, 'Multiplié par k'),
                E('-{{duree}}\\ln 2', M_SIGNE_T, 'Signe'),
                E('{{duree}}\\ln {{eval:m0/2}}', M_MASSE, 'Masse non divisée')]),
        (1, 0, [E('{{duree}}\\ln 2', M_LAMBDA_MULT, 'Multiplié'),
                E('\\dfrac{ {{duree}} }{\\ln 2}', M_LAMBDA_INV, 'Quotient inversé'),
                E('-\\dfrac{\\ln 2}{ {{duree}} }', M_LAMBDA_SIGNE, 'Signe')]),
        (2, 0, [E('\\dfrac{\\ln {{fois}}}{ {{duree}} }', M_DIVISE, 'Multiplié par k'),
                E('{{eval:duree*fois}}', M_LN_OUBLIE, 'ln oublié'),
                E('{{duree}}\\ln {{eval:n0*fois}}', M_SEUIL_NON_DIVISE, 'Seuil non divisé')]),
    ],
    '2d8d1efd': [
        (0, 0, [E('1', M_EXP_LN_X, '1'), E('e^{x}', M_EXP_LN_X, 'eˣ'), E('\\ln x', M_EXP_LN_X, 'ln x')]),
        (2, 0, [E('x', M_DERIVEE_LN_INVERSEE, 'Multiplié'),
                E('-\\dfrac{1}{x^{2}}', M_DERIVEE_INVERSE, 'Dérivée de 1/x'),
                E('\\ln x', M_LN_X, 'ln x')]),
    ],
    '4ee9a359': [
        (vi, 0, [E('{{if:k==0|58}}{{if:k==1|21}}{{if:k==2|28}}{{if:k==3|14}}{{if:k==4|13}}{{if:k==5|20}}'
                   '{{if:k==6|6}}{{if:k==7|8}}', M_SANS_PLUS_UN, 'Sans + 1'),
                 E('{{if:k==0|19}}{{if:k==1|9}}{{if:k==2|10}}{{if:k==3|6}}{{if:k==4|5}}{{if:k==5|5}}'
                   '{{if:k==6|3}}{{if:k==7|4}}', M_LINEAIRE, 'n fois p'),
                 E('{{if:k==0|1}}{{if:k==1|2}}{{if:k==2|2}}{{if:k==3|2}}{{if:k==4|2}}{{if:k==5|3}}'
                   '{{if:k==6|2}}{{if:k==7|3}}', M_P_POUR_ECHEC, 'pⁿ au lieu de (1 − p)ⁿ')])
        for vi in (0, 1)
    ],
    '66f033c1': [
        (0, 0, [E('e^{ {{b}} }', M_EXP_B, 'eᵇ'), E('\\dfrac{ {{b}} }{e}', M_B_SUR_E, 'b/e'),
                E('{{b}}', M_B_SEUL, 'b')]),
        (1, 0, [E('\\dfrac{\\ln {{k}}{{b;+}}}{ {{a}} }', M_SIGNE_B, 'Signe de b'),
                E('\\dfrac{\\ln {{k}}}{ {{a}} }{{eval:-b;+}}', M_DIVISION_PARTIELLE, 'Division partielle'),
                E('\\dfrac{ {{k}}{{eval:-b;+}} }{ {{a}} }', M_LN_K_OUBLIE, 'ln oublié')]),
    ],
    '6137a555': [
        (0, 0, [E('e^{ {{eval:p+q}} }', M_SOMME_EXP, 'Somme'), E('e^{ {{eval:q-p}} }', M_QUOTIENT_INVERSE,
                                                                  'Quotient inversé')]),
        (1, 0, [E('e^{ {{eval:(a+c)*x+b+d}} }', M_SOMME_EXP, 'Somme'),
                E('e^{ {{eval:(a-c)*x+b+d}} }', M_SIGNE_D, 'Signe de la constante'),
                E('e^{ {{eval:(c-a)*x+d-b}} }', M_QUOTIENT_INVERSE, 'Quotient inversé')]),
        (2, 0, [E('e^{ {{eval:c*x+p+d}} }', M_SOMME_EXP, 'Somme'),
                E('e^{ {{eval:c*x-p+d}} }', M_QUOTIENT_INVERSE, 'Quotient inversé'),
                E('e^{ {{eval:-c*x+p+d}} }', M_SIGNE_D, 'Signe de la constante')]),
    ],
    'e6b429b4': [
        (0, 0, [E('e^{ {{eval:p-q}} }', M_SIGNE_EXPOSANT, 'Signe')]),
        (1, 0, [E('e^{ {{eval:a*c*x^2+a*d*x}} }', M_PRODUIT_EXP, 'Exposants multipliés'),
                E('e^{ {{eval:(a+c)*x-d}} }', M_SIGNE_EXPOSANT, 'Signe de la constante'),
                E('e^{ {{eval:(a+c)*x}} }', M_D_OUBLIE, 'Constante oubliée')]),
    ],
    '6a5e58da': [
        (0, 0, [E(']' + R_6A + ';+\\infty[', M_SENS_EXP, 'Sens contraire'),
                E(']-\\infty;' + R_6A + ']', M_CROCHET_STRICT, 'Crochet'),
                E(']-\\infty;' + R_6A_B + '[', M_C_PLUS_B, 'Signe de b')]),
        (1, 0, [E(']-\\infty;' + R_6A + ']', M_SENS_EXP, 'Sens contraire'),
                E(']' + R_6A + ';+\\infty[', M_CROCHET_LARGE, 'Crochet'),
                E('[' + R_6A_B + ';+\\infty[', M_C_PLUS_B, 'Signe de b')]),
        (2, 0, [E(']-\\infty;' + R_6A + '[', M_SENS_A_NEG, 'Sens non changé'),
                E('[' + R_6A + ';+\\infty[', M_CROCHET_STRICT, 'Crochet'),
                E(']' + R_6A_B + ';+\\infty[', M_C_PLUS_B, 'Signe de b')]),
        (3, 0, [E('[' + R_6A + ';+\\infty[', M_SENS_A_NEG, 'Sens non changé'),
                E(']-\\infty;' + R_6A + '[', M_CROCHET_LARGE, 'Crochet'),
                E(']-\\infty;' + R_6A_B + ']', M_C_PLUS_B, 'Signe de b')]),
    ],
    '6fe11613': [
        (vi, 0, [E('{{eval:(c+b)/a}}', M_C_PLUS_B, 'Signe de b'),
                 E('{{eval:c/a-b}}', M_DIVISION_B, 'Division partielle'),
                 E('{{eval:(b-c)/a}}', M_B_MOINS_C, 'Ordre de la soustraction')])
        for vi in (0, 1)
    ],
    '7179a3b5': [
        (0, 0, [E('{{eval:(b-d)/(a-c)}}', M_SIGNE_DIFF, 'Signe'),
                E('{{eval:(d-b)/a}}', M_C_OUBLIE, 'Terme en x de droite oublié'),
                E('{{eval:d-b}}', M_DIVISION_OUBLIEE, 'Division oubliée')]),
        (1, 0, [E('{{eval:(b+d)/(a+c)}}', M_INVERSE_SIGNE, 'Signe'),
                E('{{eval:-(b+d)}}', M_DIVISION_OUBLIEE, 'Division oubliée')]),
    ],
    '723779c8': [
        (0, 0, [E('{{if:a>0|\\dfrac{ {{a}} }{x}|-\\dfrac{ {{eval:-a}} }{x}}}{{b;+}}{{c;+}}', M_CONSTANTE_GARDEE,
                  'Constante gardée'),
                E('{{a}}\\ln x{{b;+}}', M_LN_NON_DERIVE, 'ln non dérivé')]),
        (1, 0, [E('\\dfrac{1}{x}', M_PRODUIT_DERIVEES, 'Produit des dérivées'),
                E('\\ln x', M_X_NON_DERIVE, 'Terme oublié'),
                E('\\ln x+x', M_TERME_OUBLIE_PRODUIT, 'ln x + x')]),
        (2, 0, [E('\\dfrac{\\ln x-1}{x^{2}}', M_NUMERATEUR_ORDRE, 'Ordre du numérateur'),
                E('\\dfrac{1}{x}', M_QUOTIENT_DERIVEES, 'Quotient des dérivées'),
                E('\\dfrac{1-\\ln x}{x}', M_DENOMINATEUR, 'Dénominateur')]),
        (3, 0, [E('2\\ln x', M_U_PRIME_OUBLIE, 'u′ oublié'), E('\\dfrac{2}{x}', M_U_OUBLIE, 'u oublié'),
                E('\\dfrac{1}{x^{2}}', M_CARRE_DERIVEE, 'Dérivée au carré')]),
    ],
    '7f13ca89': [
        (0, 0, [E(']0;{{a}}]', M_SENS_VAR, 'Sens contraire'),
                E('[\\dfrac{1}{ {{a}} };+\\infty[', M_INVERSE_A, 'Inverse de a'),
                E('[e^{ {{a}} };+\\infty[', M_EXP_A, 'e puissance a')]),
        (1, 0, [E('[{{a}};+\\infty[', M_SENS_VAR, 'Sens contraire'),
                E(']-\\infty;{{a}}]', M_DOMAINE_VAR, 'Domaine oublié'),
                E(']0;\\dfrac{1}{ {{a}} }]', M_INVERSE_A, 'Inverse de a')]),
        (2, 0, [E(']0;{{eval:b/a}}]', M_RAPPORT_INVERSE, 'Rapport inversé'),
                E('[{{eval:a/b}};+\\infty[', M_SENS_VAR, 'Sens contraire'),
                E(']-\\infty;{{eval:a/b}}]', M_DOMAINE_VAR, 'Domaine oublié')]),
        (3, 0, [E('[{{eval:a-1}};+\\infty[', M_EXP_OUBLIEE_VAR, 'exp oubliée'),
                E(']0;' + E_7F + ']', M_SENS_VAR, 'Sens contraire'),
                E('[e^{ {{a}} };+\\infty[', M_PLUS_UN_OUBLIE, '+ 1 oublié')]),
        (4, 3, [E(INF_OPP, M_LIM_0_SIGNE, 'Signe'), E('{{b}}', M_LIM_0_CONSTANTE, 'b')]),
        (4, 7, [E(INF_OPP, M_LIM_INF_SIGNE, 'Signe'), E('0', M_LIM_INF_ZERO, '0')]),
    ],
    'a6b6db45': [
        (0, 0, [E('{{if:a>0|+\\infty|-\\infty}}', M_LIM_SIGNE_A, 'Signe'), E('{{b}}', M_LIM_B, 'b')]),
    ],
    'baf6dc34': [
        (0, 0, [E('{{eval:1/2+floor((n-1)/2)/12+floor((n-1)/3)/30}}', M_UN_TOUR_DE_MOINS, 'Un tour de moins'),
                E('{{eval:1/2+1/12+1/30+floor(n/3)/56}}', M_UN_TOUR_DE_PLUS, 'Un tour de plus'),
                E('{{eval:1/((2*n-1)*(2*n))}}', M_DERNIER_TERME, 'Dernier terme seul')]),
    ],
    'f455700a': [
        (0, 0, [E('{{eval:q-1}}', M_FACTEUR_2N, 'Facteur 2ⁿ oublié'),
                E('{{eval:2^n*(q^2-1)}}', M_UNE_RACINE_DE_MOINS, 'Une racine de moins')]),
    ],
    'd3301f2d': [
        (0, 0, [E('e^{ {{eval:-a}} }', M_EXP_SIGNE, 'Signe'), E('10^{ {{a}} }', M_LOG_DECIMAL, '10 puissance a')]),
        (1, 0, [E('\\dfrac{ {{if:c==1|e|e^{ {{c}} }}}{{b;+}} }{ {{a}} }', M_SIGNE_B, 'Signe de b'),
                E('\\dfrac{ {{eval:c-b}} }{ {{a}} }', M_EXP_OUBLIEE_EQ, 'exp oubliée'),
                E('{{if:c==1|e|e^{ {{c}} }}}{{eval:-b;+}}', M_DIVISION_A_OUBLIEE, 'Division oubliée')]),
        (2, 0, [E('\\dfrac{ {{a}} }{2}', M_SUR_DEUX, 'a/2'), E('{{eval:a^2}}', M_AU_CARRE, 'a²'),
                E('-\\sqrt{ {{a}} }', M_RACINE_NEGATIVE, 'Racine négative')]),
    ],
    'f1963ef2': [
        (0, 0, [E('{{eval:floor(x)}}', M_SANS_PLUS_UN, 'Sans + 1'),
                E('{{eval:floor(1/x)+1}}', M_QUOTIENT_INVERSE_SEUIL, 'Quotient inversé')]),
        (1, 0, [E('{{eval:floor(x)}}', M_SANS_PLUS_UN, 'Sans + 1'),
                E('{{eval:floor(1/x)+1}}', M_QUOTIENT_INVERSE_SEUIL, 'Quotient inversé'),
                E('{{eval:-floor(-100/t)}}', M_SIMPLE, 'Intérêts simples')]),
        (2, 0, [E('{{eval:floor(x)}}', M_SANS_PLUS_UN, 'Sans + 1'),
                E('{{eval:floor(1/x)+1}}', M_QUOTIENT_INVERSE_SEUIL, 'Quotient inversé')]),
    ],
    'ffd5c051': [
        (0, 0, [E('{{eval:2^p}}', M_PUISSANCE_AU_LIEU_EXPOSANT, '2 puissance p')]),
        (0, 1, [E('{{eval:3^q}}', M_PUISSANCE_AU_LIEU_EXPOSANT, '3 puissance q')]),
        (1, 0, [E('{{eval:a+b-c}}', M_SOMME_DES_NOMBRES, 'Somme'), E('{{eval:a*b*c}}', M_PRODUIT_DES_TROIS,
                                                                       'Produit des trois'),
                E('{{eval:a*b-c}}', M_SOUSTRACTION, 'Soustraction')]),
        (2, 0, [E('{{n}}', M_SIGNE_INVERSE_PUISSANCE, 'Signe'), E('\\dfrac{1}{ {{n}} }', M_INVERSE_COEFF, '1/n'),
                E('-\\dfrac{1}{ {{n}} }', M_MOINS_INVERSE_COEFF, '−1/n')]),
        (3, 0, [E('2', M_DEUX, '2'), E('-\\dfrac{1}{2}', M_MOINS_DEMI, '−1/2')]),
        (4, 0, [E('\\ln {{eval:a^(n-1)}}', M_LN_DIFFERENCE, 'ln du quotient'),
                E('\\dfrac{1}{ {{n}} }', M_INVERSE_N, '1/n')]),
    ],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V14_2 = {'a': 2, 'b': -3}       # ]3/2 ; 2]
V6A = {'a': 2, 'b': 1, 'c': 4}   # r = 3/2
V6A_N = {'a': -2, 'b': 1, 'c': 6}  # r = −5/2
SPECS = {
    '14036c68': [
        (0, {'a': 2}, [']-\\infty;e^{2}['], M_DOMAINE), (0, {'a': 2}, [']e^{2};+\\infty['], M_SENS_LN),
        (0, {'a': 2}, [']0;e^{2}]'], M_CROCHET_STRICT),
        (1, {'a': 3}, [']0;e^{3}]'], M_SENS_LN), (1, {'a': 3}, [']e^{3};+\\infty['], M_CROCHET_LARGE),
        (1, {'a': 3}, ['[3;+\\infty['], M_EXP_OUBLIEE_INEQ),
        (2, V14_2, [']-\\infty;2]'], M_COND_LN_U), (2, V14_2, [']\\frac{3}{2};2['], M_CROCHET_LARGE),
        (2, V14_2, [']-\\infty;\\frac{3}{2}]'], M_LN_NEG_ZERO),
    ],
    '1a57c0a4': [
        (0, {'k': 5}, ['e^{5}'], M_EXP_K), (0, {'k': 5}, ['1'], M_LN_E_UN), (0, {'k': 5}, ['5e'], M_KE),
        (1, {'k': 7}, ['\\ln 7'], M_LN_K), (1, {'k': 7}, ['e^{7}'], M_EXP_DE_K), (1, {'k': 7}, ['1'], M_UN),
        (2, {'n': 2, 'b': 3}, ['2\\ln 3'], M_N_LN_B), (2, {'n': 2, 'b': 3}, ['3e^{2}'], M_BE_N),
        (3, {'k': 4}, ['4'], M_SIGNE_INV), (3, {'k': 4}, ['\\frac{1}{4}'], M_INVERSE_LN),
        (3, {'k': 4}, ['-\\frac{1}{4}'], M_MOINS_INVERSE),
        (4, {'k': 5}, ['-5'], M_MOINS_K), (4, {'k': 5}, ['5'], M_K_SEUL), (4, {'k': 5}, ['-\\frac{1}{5}'], M_MOINS_INV_K),
    ],
    '28ede1b8': [
        (0, {'duree': 25, 'm0': 200}, ['\\frac{\\ln 2}{25}'], M_DIVISE),
        (0, {'duree': 25, 'm0': 200}, ['-25\\ln 2'], M_SIGNE_T),
        (0, {'duree': 25, 'm0': 200}, ['25\\ln 100'], M_MASSE),
        (1, {'duree': 8}, ['8\\ln 2'], M_LAMBDA_MULT), (1, {'duree': 8}, ['\\frac{8}{\\ln 2}'], M_LAMBDA_INV),
        (1, {'duree': 8}, ['-\\frac{\\ln 2}{8}'], M_LAMBDA_SIGNE),
        (2, {'duree': 20, 'n0': 1000, 'fois': 3}, ['\\frac{\\ln 3}{20}'], M_DIVISE),
        (2, {'duree': 20, 'n0': 1000, 'fois': 3}, ['60'], M_LN_OUBLIE),
        (2, {'duree': 20, 'n0': 1000, 'fois': 3}, ['20\\ln 3000'], M_SEUIL_NON_DIVISE),
    ],
    '2d8d1efd': [
        (0, {}, ['1'], M_EXP_LN_X), (0, {}, ['e^{x}'], M_EXP_LN_X), (0, {}, ['\\ln x'], M_EXP_LN_X),
        (2, {}, ['x'], M_DERIVEE_LN_INVERSEE), (2, {}, ['-\\frac{1}{x^{2}}'], M_DERIVEE_INVERSE),
        (2, {}, ['\\ln x'], M_LN_X),
    ],
    '4ee9a359': [
        (0, {'k': 1}, ['21'], M_SANS_PLUS_UN), (0, {'k': 1}, ['9'], M_LINEAIRE), (0, {'k': 1}, ['2'], M_P_POUR_ECHEC),
        (1, {'k': 5}, ['20'], M_SANS_PLUS_UN), (1, {'k': 5}, ['5'], M_LINEAIRE), (1, {'k': 5}, ['3'], M_P_POUR_ECHEC),
    ],
    '66f033c1': [
        (0, {'b': 5}, ['e^{5}'], M_EXP_B), (0, {'b': 5}, ['\\frac{5}{e}'], M_B_SUR_E), (0, {'b': 5}, ['5'], M_B_SEUL),
        (1, {'a': 3, 'b': -2, 'k': 5}, ['\\frac{\\ln 5-2}{3}'], M_SIGNE_B),
        (1, {'a': 3, 'b': -2, 'k': 5}, ['\\frac{\\ln 5}{3}+2'], M_DIVISION_PARTIELLE),
        (1, {'a': 3, 'b': -2, 'k': 5}, ['\\frac{7}{3}'], M_LN_K_OUBLIE),
    ],
    '6137a555': [
        (0, {'p': 2, 'q': -3}, ['e^{-1}'], M_SOMME_EXP), (0, {'p': 2, 'q': -3}, ['e^{-5}'], M_QUOTIENT_INVERSE),
        (1, {'a': 3, 'b': 1, 'c': 1, 'd': -2}, ['e^{4x-1}'], M_SOMME_EXP),
        (1, {'a': 3, 'b': 1, 'c': 1, 'd': -2}, ['e^{2x-1}'], M_SIGNE_D),
        (1, {'a': 3, 'b': 1, 'c': 1, 'd': -2}, ['e^{-2x-3}'], M_QUOTIENT_INVERSE),
        (2, {'c': 3, 'd': -1, 'p': 2}, ['e^{3x+1}'], M_SOMME_EXP),
        (2, {'c': 3, 'd': -1, 'p': 2}, ['e^{3x-3}'], M_QUOTIENT_INVERSE),
        (2, {'c': 3, 'd': -1, 'p': 2}, ['e^{-3x+1}'], M_SIGNE_D),
    ],
    'e6b429b4': [
        (0, {'p': 2, 'q': -5}, ['e^{7}'], M_SIGNE_EXPOSANT),
        (1, {'a': 2, 'c': 1, 'd': -3}, ['e^{2x^{2}-6x}'], M_PRODUIT_EXP),
        (1, {'a': 2, 'c': 1, 'd': -3}, ['e^{3x+3}'], M_SIGNE_EXPOSANT),
        (1, {'a': 2, 'c': 1, 'd': -3}, ['e^{3x}'], M_D_OUBLIE),
    ],
    '6a5e58da': [
        (0, V6A, [']\\frac{3}{2};+\\infty['], M_SENS_EXP), (0, V6A, [']-\\infty;\\frac{3}{2}]'], M_CROCHET_STRICT),
        (0, V6A, [']-\\infty;\\frac{5}{2}['], M_C_PLUS_B),
        (1, V6A, [']-\\infty;\\frac{3}{2}]'], M_SENS_EXP), (1, V6A, [']\\frac{3}{2};+\\infty['], M_CROCHET_LARGE),
        (1, V6A, ['[\\frac{5}{2};+\\infty['], M_C_PLUS_B),
        (2, V6A_N, [']-\\infty;-\\frac{5}{2}['], M_SENS_A_NEG), (2, V6A_N, ['[-\\frac{5}{2};+\\infty['], M_CROCHET_STRICT),
        (2, V6A_N, [']-\\frac{7}{2};+\\infty['], M_C_PLUS_B),
        (3, V6A_N, ['[-\\frac{5}{2};+\\infty['], M_SENS_A_NEG), (3, V6A_N, [']-\\infty;-\\frac{5}{2}['], M_CROCHET_LARGE),
        (3, V6A_N, [']-\\infty;-\\frac{7}{2}]'], M_C_PLUS_B),
    ],
    '6fe11613': [
        (0, {'a': 4, 'b': 1, 'c': 7}, ['2'], M_C_PLUS_B), (0, {'a': 4, 'b': 1, 'c': 7}, ['\\frac{3}{4}'], M_DIVISION_B),
        (0, {'a': 4, 'b': 1, 'c': 7}, ['-\\frac{3}{2}'], M_B_MOINS_C),
        (1, {'a': -2, 'b': 3, 'c': -4}, ['\\frac{1}{2}'], M_C_PLUS_B),
        (1, {'a': -2, 'b': 3, 'c': -4}, ['-1'], M_DIVISION_B),
        (1, {'a': -2, 'b': 3, 'c': -4}, ['-\\frac{7}{2}'], M_B_MOINS_C),
    ],
    '7179a3b5': [
        (0, {'a': 3, 'b': -2, 'c': 1, 'd': 5}, ['-\\frac{7}{2}'], M_SIGNE_DIFF),
        (0, {'a': 3, 'b': -2, 'c': 1, 'd': 5}, ['\\frac{7}{3}'], M_C_OUBLIE),
        (0, {'a': 3, 'b': -2, 'c': 1, 'd': 5}, ['7'], M_DIVISION_OUBLIEE),
        (1, {'a': 2, 'b': 1, 'c': 1, 'd': 3}, ['\\frac{4}{3}'], M_INVERSE_SIGNE),
        (1, {'a': 2, 'b': 1, 'c': 1, 'd': 3}, ['-4'], M_DIVISION_OUBLIEE),
    ],
    '723779c8': [
        (0, {'a': 3, 'b': -2, 'c': 5}, ['\\frac{3}{x}-2+5'], M_CONSTANTE_GARDEE),
        (0, {'a': 3, 'b': -2, 'c': 5}, ['3\\ln x-2'], M_LN_NON_DERIVE),
        (1, {'z': 1}, ['\\frac{1}{x}'], M_PRODUIT_DERIVEES), (1, {'z': 1}, ['\\ln x'], M_X_NON_DERIVE),
        (1, {'z': 1}, ['\\ln x+x'], M_TERME_OUBLIE_PRODUIT),
        (2, {'z': 1}, ['\\frac{\\ln x-1}{x^2}'], M_NUMERATEUR_ORDRE), (2, {'z': 1}, ['\\frac{1}{x}'], M_QUOTIENT_DERIVEES),
        (2, {'z': 1}, ['\\frac{1-\\ln x}{x}'], M_DENOMINATEUR),
        (3, {'z': 1}, ['2\\ln x'], M_U_PRIME_OUBLIE), (3, {'z': 1}, ['\\frac{2}{x}'], M_U_OUBLIE),
        (3, {'z': 1}, ['\\frac{1}{x^2}'], M_CARRE_DERIVEE),
    ],
    '7f13ca89': [
        (0, {'a': 3}, [']0;3]'], M_SENS_VAR), (0, {'a': 3}, ['[\\frac{1}{3};+\\infty['], M_INVERSE_A),
        (0, {'a': 3}, ['[e^{3};+\\infty['], M_EXP_A),
        (1, {'a': 3}, ['[3;+\\infty['], M_SENS_VAR), (1, {'a': 3}, [']-\\infty;3]'], M_DOMAINE_VAR),
        (1, {'a': 3}, [']0;\\frac{1}{3}]'], M_INVERSE_A),
        (2, {'a': 3, 'b': 2}, [']0;\\frac{2}{3}]'], M_RAPPORT_INVERSE),
        (2, {'a': 3, 'b': 2}, ['[\\frac{3}{2};+\\infty['], M_SENS_VAR),
        (2, {'a': 3, 'b': 2}, [']-\\infty;\\frac{3}{2}]'], M_DOMAINE_VAR),
        (3, {'a': 3}, ['[2;+\\infty['], M_EXP_OUBLIEE_VAR), (3, {'a': 3}, [']0;e^{2}]'], M_SENS_VAR),
        (3, {'a': 3}, ['[e^{3};+\\infty['], M_PLUS_UN_OUBLIE),
        (4, {'A': 2, 'a': 2, 'b': -1, 'k': -6, 's': 1, 'x0': 3},
         ['3', '-', '+', '-\\infty', '↘', '5-6\\ln3', '↗', '+\\infty'], M_LIM_0_SIGNE),
        (4, {'A': 2, 'a': 2, 'b': -1, 'k': -6, 's': 1, 'x0': 3},
         ['3', '-', '+', '-1', '↘', '5-6\\ln3', '↗', '+\\infty'], M_LIM_0_CONSTANTE),
        (4, {'A': 2, 'a': 2, 'b': -1, 'k': -6, 's': 1, 'x0': 3},
         ['3', '-', '+', '+\\infty', '↘', '5-6\\ln3', '↗', '-\\infty'], M_LIM_INF_SIGNE),
        (4, {'A': 2, 'a': 2, 'b': -1, 'k': -6, 's': 1, 'x0': 3},
         ['3', '-', '+', '+\\infty', '↘', '5-6\\ln3', '↗', '0'], M_LIM_INF_ZERO),
    ],
    'a6b6db45': [
        (0, {'a': 3, 'b': 1}, ['+\\infty'], M_LIM_SIGNE_A), (0, {'a': 3, 'b': 1}, ['1'], M_LIM_B),
    ],
    'baf6dc34': [
        (0, {'n': 3, 'r': '37/60'}, ['\\frac{7}{12}'], M_UN_TOUR_DE_MOINS),
        (0, {'n': 2, 'r': '7/12'}, ['\\frac{37}{60}'], M_UN_TOUR_DE_PLUS),
        (0, {'n': 3, 'r': '37/60'}, ['\\frac{1}{30}'], M_DERNIER_TERME),
    ],
    'f455700a': [
        (0, {'n': 1, 'q': 3, 'r': 4, 'x': 9}, ['2'], M_FACTEUR_2N),
        (0, {'n': 1, 'q': 3, 'r': 4, 'x': 9}, ['16'], M_UNE_RACINE_DE_MOINS),
    ],
    'd3301f2d': [
        (0, {'a': 3}, ['e^{-3}'], M_EXP_SIGNE), (0, {'a': 3}, ['10^{3}'], M_LOG_DECIMAL),
        (1, {'a': 2, 'b': 1, 'c': 3}, ['\\frac{e^3+1}{2}'], M_SIGNE_B),
        (1, {'a': 2, 'b': 1, 'c': 3}, ['1'], M_EXP_OUBLIEE_EQ),
        (1, {'a': 2, 'b': 1, 'c': 3}, ['e^{3}-1'], M_DIVISION_A_OUBLIEE),
        (2, {'a': 5}, ['\\frac{5}{2}'], M_SUR_DEUX), (2, {'a': 5}, ['25'], M_AU_CARRE),
        (2, {'a': 5}, ['-\\sqrt{5}'], M_RACINE_NEGATIVE),
    ],
    'f1963ef2': [
        (0, {'k': 8, 't': 2, 'x': '20.637702317032343'}, ['20'], M_SANS_PLUS_UN),
        (0, {'k': 8, 't': 2, 'x': '20.637702317032343'}, ['1'], M_QUOTIENT_INVERSE_SEUIL),
        (1, {'c': 1000, 't': 5, 'x': '14.206699082890461'}, ['14'], M_SANS_PLUS_UN),
        (1, {'c': 1000, 't': 5, 'x': '14.206699082890461'}, ['1'], M_QUOTIENT_INVERSE_SEUIL),
        (1, {'c': 1000, 't': 5, 'x': '14.206699082890461'}, ['20'], M_SIMPLE),
        (2, {'m': 3, 'c': 20, 'k': 5, 'x': '4.321928094887363'}, ['4'], M_SANS_PLUS_UN),
        (2, {'m': 3, 'c': 20, 'k': 5, 'x': '4.321928094887363'}, ['1'], M_QUOTIENT_INVERSE_SEUIL),
    ],
    'ffd5c051': [
        (0, {'p': 3, 'q': 2}, ['8', '2'], M_PUISSANCE_AU_LIEU_EXPOSANT),
        (0, {'p': 3, 'q': 2}, ['3', '9'], M_PUISSANCE_AU_LIEU_EXPOSANT),
        (1, {'a': 6, 'b': 5, 'c': 3, 'm': 2}, ['8'], M_SOMME_DES_NOMBRES),
        (1, {'a': 6, 'b': 5, 'c': 3, 'm': 2}, ['90'], M_PRODUIT_DES_TROIS),
        (1, {'a': 6, 'b': 5, 'c': 3, 'm': 2}, ['27'], M_SOUSTRACTION),
        (2, {'a': 2, 'n': 3}, ['3'], M_SIGNE_INVERSE_PUISSANCE), (2, {'a': 2, 'n': 3}, ['\\frac{1}{3}'], M_INVERSE_COEFF),
        (2, {'a': 2, 'n': 3}, ['-\\frac{1}{3}'], M_MOINS_INVERSE_COEFF),
        (3, {'a': 5}, ['2'], M_DEUX), (3, {'a': 5}, ['-\\frac{1}{2}'], M_MOINS_DEMI),
        (4, {'a': 2, 'n': 3}, ['\\ln 4'], M_LN_DIFFERENCE), (4, {'a': 2, 'n': 3}, ['\\frac{1}{3}'], M_INVERSE_N),
    ],
}


def spec_json(vi, variables, answers, message):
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
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
