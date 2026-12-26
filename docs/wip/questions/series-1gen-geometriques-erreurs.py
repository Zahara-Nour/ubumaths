"""Ajoute les erreurs prévues (et leurs specs) à 12 modèles publiés repris dans les séries du chapitre
« Évoluer au même taux : les suites géométriques » de 1re générale (chantier
series-1gen-geometriques), exportés dans scripts/questions/1gen-series-geometriques-erreurs/.

Liste validée par David (phase 0, journal docs/wip/series-1gen-geometriques-progress.md). Seules les
cases listées changent : rien d'autre ne change dans les modèles, ni énoncés, ni variables, ni
conditions, ni corrections (les tirages déjà vus restent les mêmes).

Le juge compare la VALEUR. Dans chaque case, la première erreur écrite ne vaut jamais la bonne
réponse ; une erreur suivante qui peut valoir la bonne réponse, ou la valeur d'une erreur écrite
avant elle, sur un tirage est écrite en chaîne `{{if:garde!=0|erreur|repli}}` : la garde est un
produit de différences (la condition refuse `||`), le repli est la valeur de la première erreur de
la case (« doublon inerte » : la première écrite l'emporte, son message est donné). Gardes :
- 0b5c3db6 v1, e8f08a19 v1 case 2 : la différence a(q − 1) vaut q si a = q = 2 (le quotient
  inversé, jamais juste, est écrit en premier) ; 0b5c3db6 v2 : 1 − q vaut q si q = 0,5 ;
- 7314d829 : le rang linéaire L vaut N ou N + 1 en hausse (v1, v3), N ou N − 1 en baisse (v2) ;
- e0f3ac2f, f15045ec v1 : a·q·k vaut a·q^k si q^(k−1) = k (q = 2, k = 2) et a·q^(k−1) si
  q^(k−2) = k (q = 2, k = 4) ; f15045ec v1 : (a·q)^k vaut a·q^k si a = 1.
Vérifié sur tous les tirages par le script verifier-tirages.py du scratchpad de la session.

Idempotent : les `expectedErrors` des cases listées sont réécrites, les specs « Erreur prévue : »
des variations traitées sont remplacées (aucun de ces modèles n'en avait en prod à l'export du
2026-12-17) ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-1gen-geometriques-erreurs.py scripts/questions/1gen-series-geometriques-erreurs
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


# --- Outils ----------------------------------------------------------------------------------------

def e(answer, message, label, specs):
    return {'answer': answer, 'message': message, 'label': label, 'specs': specs}


def si(garde_, oui, non):
    return f'{{{{if:{garde_}!=0|{oui}|{non}}}}}'


def garde(rep, repli, garde_, message, label, specs):
    """Erreur gardée, repli en doublon inerte de la première erreur de la case"""
    return e(si(garde_, rep, repli), message, label, specs)


def ev(expr):
    return f'{{{{eval:{expr}}}}}'


def groupe(entier):
    """Partie entière groupée par trois chiffres (`1\\,150`)"""
    t = str(entier)
    morceaux = []
    while len(t) > 3:
        morceaux.insert(0, t[-3:])
        t = t[:-3]
    morceaux.insert(0, t)
    return '\\,'.join(morceaux)


def nb(x):
    """Nombre tel que l'élève l'écrit : entier, décimal (virgule LaTeX) ou fraction irréductible"""
    x = Fr(x)
    signe = '-' if x < 0 else ''
    x = abs(x)
    if x.denominator == 1:
        return signe + groupe(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        ent = x.numerator // x.denominator
        dec = f'{float(x - ent):.6f}'.rstrip('0')[2:]
        return f'{signe}{groupe(ent)}{{,}}{dec}'
    return f'{signe}\\frac{{{x.numerator}}}{{{x.denominator}}}'


def ecrit(x):
    return x if isinstance(x, str) else nb(x)


def s(vi, variables, justes, ci, reponse, message, desc):
    """Spec d'une erreur : la case ci reçoit l'erreur, les autres cases leur bonne réponse"""
    answers = [ecrit(r) for r in justes]
    answers[ci] = ecrit(reponse)
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def d(x):
    return Fr(str(x))


# id8 → {'cases': [(variation, case, [erreurs])]}
LOT = {}

# --- 0b5c3db6 : raison d'une suite géométrique à termes positifs -------------------------------------
M_0B_DIFF = ("Tu as calculé la différence des deux termes : la raison d'une suite géométrique est le"
             " quotient d'un terme par le précédent.")
M_0B_INV = "Tu as divisé un terme par le suivant : la raison est le quotient d'un terme par le précédent."
M_0B_BAISSE = ("Tu as donné la part qui disparaît d'un terme au suivant : la raison est le quotient d'un"
               " terme par le précédent.")
M_0B_H_TAUX = "Tu as donné le taux d'évolution : la raison est le coefficient multiplicateur de cette hausse."
M_0B_H_100 = "Tu as oublié de diviser le pourcentage par $100$ avant de calculer le coefficient multiplicateur."
M_0B_H_T = "Tu as donné le pourcentage : la raison est le coefficient multiplicateur de cette hausse."
M_0B_B_TAUX = "Tu as donné le taux de baisse : la raison est le coefficient multiplicateur de cette baisse."
M_0B_B_SENS = ("Tu as calculé le coefficient d'une hausse : une baisse se traduit par un coefficient"
               " multiplicateur plus petit que $1$.")
M_0B_B_NEG = ("Tu as donné le taux d'évolution, négatif : la raison est le coefficient multiplicateur de"
              " cette baisse.")
E_0B_INV = ev('1/q')
V_0B1 = {'a': 5, 'k': 3, 'q': 3, 'k1': 4}
V_0B2 = {'a': 40, 'k': 2, 'm': 10, 'q': 0.25, 'k1': 3}
V_0B3 = {'t': 5}
V_0B4 = {'t': 20}


def raison_0b(vi, V, juste, avec_baisse):
    q = d(V['q'])
    a = d(V['a'])
    erreurs = [e(E_0B_INV, M_0B_INV, 'Quotient inversé', [s(vi, V, [juste], 0, 1 / q, M_0B_INV, 'quotient inversé')]),
               garde(ev('a*q-a;d'), E_0B_INV, '(a)*((q)-1)-(q)', M_0B_DIFF, 'Différence des termes',
                     [s(vi, V, [juste], 0, a * q - a, M_0B_DIFF, 'différence des termes')])]
    if avec_baisse:
        erreurs.append(garde(ev('1-q;d'), E_0B_INV, '4*(q)-2', M_0B_BAISSE, 'Taux de baisse',
                             [s(vi, V, [juste], 0, 1 - q, M_0B_BAISSE, '1 − q')]))
    return (vi, 0, erreurs)


LOT['0b5c3db6'] = {'cases': [
    raison_0b(0, V_0B1, 3, False),
    raison_0b(1, V_0B2, Fr(1, 4), True),
    (2, 0, [e(ev('t/100;d'), M_0B_H_TAUX, 'Taux au lieu du coefficient', [s(2, V_0B3, [d('1.05')], 0, d('0.05'), M_0B_H_TAUX, 't/100')]),
            e(ev('1+t'), M_0B_H_100, 'Division par 100 oubliée', [s(2, V_0B3, [d('1.05')], 0, 6, M_0B_H_100, '1 + t')]),
            e('{{t}}', M_0B_H_T, 'Pourcentage', [s(2, V_0B3, [d('1.05')], 0, 5, M_0B_H_T, 't')])]),
    (3, 0, [e(ev('t/100;d'), M_0B_B_TAUX, 'Taux au lieu du coefficient', [s(3, V_0B4, [d('0.8')], 0, d('0.2'), M_0B_B_TAUX, 't/100')]),
            e(ev('1+t/100;d'), M_0B_B_SENS, 'Coefficient de hausse', [s(3, V_0B4, [d('0.8')], 0, d('1.2'), M_0B_B_SENS, '1 + t/100')]),
            e(ev('-t/100;d'), M_0B_B_NEG, 'Taux négatif', [s(3, V_0B4, [d('0.8')], 0, d('-0.2'), M_0B_B_NEG, '−t/100')])]),
]}

# --- 1a82af47 v3 : seuil lu sur un nuage ---------------------------------------------------------------
M_1A_AV = "À ce rang, le point est encore sous la droite : cherche le premier point au-dessus."
M_1A_AP = "Au rang précédent, le point est déjà au-dessus de la droite : cherche le premier point au-dessus."
V_1A = {'n': 4, 'q': 1.5, 's': 4, 'u': 1}
LOT['1a82af47'] = {'cases': [
    (2, 0, [e(ev('n-1'), M_1A_AV, 'Rang précédent', [s(2, V_1A, [4], 0, 3, M_1A_AV, 'n − 1')]),
            e(ev('n+1'), M_1A_AP, 'Rang suivant', [s(2, V_1A, [4], 0, 5, M_1A_AP, 'n + 1')])]),
]}

# --- 27d77564 : intérêts composés ------------------------------------------------------------------------
M_27_SIMPLE = ("Tu as calculé des intérêts simples : à intérêts composés, le capital est multiplié chaque"
               " année par le même coefficient.")
M_27_AN = "Tu as compté une année de moins : le capital est multiplié par le coefficient une fois par année."
M_27_INT = "Tu as donné les intérêts seuls : on demande le capital, intérêts compris."


def interets_27(vi, V, juste, arrondi):
    C, t, n = d(V['C']), d(V['t']), d(V['n'])
    k = 1 + t / 100

    def r(x):
        return Fr(round(x * 100), 100) if arrondi == 2 else Fr(round(x))

    if arrondi == 2:
        def f(expr):
            return ev(f'round(({expr})*100)/100;a2')
    else:
        def f(expr):
            return ev(f'round({expr})')
    return (vi, 0, [
        e(f('C*(1+n*t/100)'), M_27_SIMPLE, 'Intérêts simples',
          [s(vi, V, [juste], 0, r(C * (1 + n * t / 100)), M_27_SIMPLE, 'intérêts simples')]),
        e(f('C*(1+t/100)^(n-1)'), M_27_AN, 'Une année de moins',
          [s(vi, V, [juste], 0, r(C * k ** (int(n) - 1)), M_27_AN, 'une année de moins')]),
        e(f('C*(1+t/100)^n-C'), M_27_INT, 'Intérêts seuls',
          [s(vi, V, [juste], 0, r(C * k ** int(n) - C), M_27_INT, 'intérêts seuls')]),
    ])


V_271 = {'C': 1000, 'n': 5, 't': 3}
V_272 = {'C': 5000, 'n': 10, 't': 2}
LOT['27d77564'] = {'cases': [interets_27(0, V_271, '1\\,159{,}27', 2), interets_27(1, V_272, '6\\,095', 0)]}

# --- 5394f049 : formule du terme général ---------------------------------------------------------------
M_53_PROD0 = ("Tu as multiplié $q$ par $n$ : pour passer de $u_0$ à $u_n$, on multiplie plusieurs fois par"
              " $q$, c'est une puissance.")
M_53_EXP0 = "Vérifie l'exposant : compte les multiplications par $q$ pour passer de $u_0$ à $u_n$."
M_53_DEP1 = "Tu as écrit la formule depuis $u_0$ : compte les multiplications par $q$ pour passer de $u_1$ à $u_n$."
M_53_PROD1 = ("Tu as multiplié $q$ par un nombre : pour passer de $u_1$ à $u_n$, on multiplie plusieurs fois"
              " par $q$, c'est une puissance.")
M_53_EXP1 = "Vérifie l'exposant : compte les multiplications par $q$ pour passer de $u_1$ à $u_n$."
LOT['5394f049'] = {'cases': [
    (0, 0, [e('nq', M_53_PROD0, 'Produit au lieu de puissance', [s(0, {}, ['q^n'], 0, 'nq', M_53_PROD0, 'nq')]),
            e('q^{n-1}', M_53_EXP0, 'Exposant n − 1', [s(0, {}, ['q^n'], 0, 'q^{n-1}', M_53_EXP0, 'q^(n−1)')]),
            e('q^{n+1}', M_53_EXP0, 'Exposant n + 1', [s(0, {}, ['q^n'], 0, 'q^{n+1}', M_53_EXP0, 'q^(n+1)')])]),
    (1, 0, [e('q^n', M_53_DEP1, 'Formule depuis u0', [s(1, {}, ['q^{n-1}'], 0, 'q^n', M_53_DEP1, 'q^n')]),
            e('(n-1)q', M_53_PROD1, 'Produit au lieu de puissance',
              [s(1, {}, ['q^{n-1}'], 0, '(n-1)q', M_53_PROD1, '(n − 1)q')]),
            e('q^{n+1}', M_53_EXP1, 'Exposant n + 1', [s(1, {}, ['q^{n-1}'], 0, 'q^{n+1}', M_53_EXP1, 'q^(n+1)')])]),
]}

# --- 7314d829 : seuil par le calcul ----------------------------------------------------------------------
# Rang linéaire L (pourcentage du départ ajouté ou retiré chaque fois) : v1 c(1 + nt/100) ⩾ c·r, L = ⌈(100r − 100)/t⌉ ;
# v2 q(1 − np/100) < s, L = ⌊100(q − s)/(qp)⌋ + 1 ; v3 v(1 + nt/100) > v·m, L = ⌊(100m − 100)/t⌋ + 1.
M_73_AV = "À ce rang, le seuil n'est pas encore {quoi} : cherche le premier rang où il l'est."
M_73_AP = "Le seuil est déjà {quoi} au rang précédent : cherche le premier rang où il l'est."
M_73_LIN1 = ("Tu as ajouté chaque année le même montant, ${{t}}~\\%$ du capital de départ : à intérêts"
             " composés, le capital est multiplié chaque année par le même coefficient.")
M_73_LIN2 = ("Tu as retiré chaque heure la même quantité : une baisse de ${{p}}~\\%$ par heure multiplie la"
             " quantité chaque heure par le même coefficient.")
M_73_LIN3 = ("Tu as ajouté chaque année le même nombre d'habitants : une hausse de ${{t}}~\\%$ par an multiplie"
             " la population chaque année par le même coefficient.")
L_731 = 'floor((round(100*r)-100+t-1)/t)'
L_732 = '(floor(100*((q)-(s))/((q)*(p)))+1)'
L_733 = '(floor((round(100*m)-100)/t)+1)'
V_731 = {'c': 1000, 't': 8, 'r': 2, 's': 2000, 'n': 10}
V_732 = {'q': 100, 'p': 20, 's': 10, 'n': 11}
V_733 = {'v': 20000, 't': 3, 'm': 1.5, 'w': 30000, 'n': 14}


def seuil_73(vi, V, quoi, L, garde_, m_lin, val_lin, desc_lin):
    N = V['n']
    av, ap = M_73_AV.format(quoi=quoi), M_73_AP.format(quoi=quoi)
    return (vi, 0, [e(ev('n-1'), av, 'Rang précédent', [s(vi, V, [N], 0, N - 1, av, 'n − 1')]),
                    e(ev('n+1'), ap, 'Rang suivant', [s(vi, V, [N], 0, N + 1, ap, 'n + 1')]),
                    garde(ev(L), ev('n-1'), garde_, m_lin, 'Évolution linéaire',
                          [s(vi, V, [N], 0, val_lin, m_lin, desc_lin)])])


LOT['7314d829'] = {'cases': [
    seuil_73(0, V_731, 'atteint', L_731, f'({L_731}-(n))*({L_731}-(n)-1)', M_73_LIN1, 13, 'rang linéaire, capital'),
    seuil_73(1, V_732, 'franchi', L_732, f'({L_732}-(n))*({L_732}-(n)+1)', M_73_LIN2, 5, 'rang linéaire, médicament'),
    seuil_73(2, V_733, 'dépassé', L_733, f'({L_733}-(n))*({L_733}-(n)-1)', M_73_LIN3, 17, 'rang linéaire, population'),
]}

# --- 92120570 v2 : rang où v dépasse u, lu dans le tableur -------------------------------------------
M_92_AV = "À ce rang, $v(n)$ ne dépasse pas encore $u(n)$ : cherche la première colonne où $v(n)>u(n)$."
M_92_AP = "Au rang précédent, on a déjà $v(n)>u(n)$ : cherche la première colonne où c'est vrai."
V_92 = {'N': 5, 'a': 10, 'b': 2, 'r': 10, 'ahi': 13, 'alo': 3, 'rmax': 12}
LOT['92120570'] = {'cases': [
    (1, 0, [e(ev('N-1'), M_92_AV, 'Rang précédent', [s(1, V_92, [5], 0, 4, M_92_AV, 'N − 1')]),
            e(ev('N+1'), M_92_AP, 'Rang suivant', [s(1, V_92, [5], 0, 6, M_92_AP, 'N + 1')])]),
]}

# --- aeb1389d v3, v4 : terme général d'une évolution en pourcentage ----------------------------------
M_AE_H_TAUX = ("Tu as élevé le taux à la puissance $n$ : chaque heure, l'effectif est multiplié par le"
               " coefficient multiplicateur de la hausse.")
M_AE_H_LIN = ("Tu as ajouté chaque heure le même nombre de bactéries : une hausse en pourcentage multiplie"
              " l'effectif chaque heure par le même coefficient.")
M_AE_H_100 = "Tu as oublié de diviser le pourcentage par $100$ dans le coefficient multiplicateur."
M_AE_B_SENS = ("Tu as utilisé le coefficient d'une hausse : la quantité diminue, son coefficient"
               " multiplicateur est plus petit que $1$.")
M_AE_B_TAUX = ("Tu as élevé le taux de baisse à la puissance $n$ : chaque heure, la quantité est multipliée"
               " par le coefficient multiplicateur de la baisse.")
M_AE_B_LIN = ("Tu as retiré chaque heure la même quantité : une baisse en pourcentage multiplie la quantité"
              " chaque heure par le même coefficient.")
V_AE3 = {'k': 50, 't': 5, 'u0': 500}
V_AE4 = {'k': 40, 't': 20, 'u0': 400}
J_AE3 = ['500\\times1{,}05^n']
J_AE4 = ['400\\times0{,}8^n']
LOT['aeb1389d'] = {'cases': [
    (2, 0, [e('{{u0}}\\times{{eval:t/100;d}}^n', M_AE_H_TAUX, 'Taux au lieu du coefficient',
              [s(2, V_AE3, J_AE3, 0, '500\\times0{,}05^n', M_AE_H_TAUX, 'u0 × (t/100)^n')]),
            e('{{u0}}+{{eval:u0*t/100;d}}n', M_AE_H_LIN, 'Évolution linéaire',
              [s(2, V_AE3, J_AE3, 0, '500+25n', M_AE_H_LIN, 'linéaire')]),
            e('{{u0}}\\times{{eval:1+t}}^n', M_AE_H_100, 'Division par 100 oubliée',
              [s(2, V_AE3, J_AE3, 0, '500\\times6^n', M_AE_H_100, 'u0 × (1 + t)^n')])]),
    (3, 0, [e('{{u0}}\\times{{eval:1+t/100;d}}^n', M_AE_B_SENS, 'Coefficient de hausse',
              [s(3, V_AE4, J_AE4, 0, '400\\times1{,}2^n', M_AE_B_SENS, 'u0 × (1 + t/100)^n')]),
            e('{{u0}}\\times{{eval:t/100;d}}^n', M_AE_B_TAUX, 'Taux au lieu du coefficient',
              [s(3, V_AE4, J_AE4, 0, '400\\times0{,}2^n', M_AE_B_TAUX, 'u0 × (t/100)^n')]),
            e('{{u0}}-{{eval:u0*t/100;d}}n', M_AE_B_LIN, 'Évolution linéaire',
              [s(3, V_AE4, J_AE4, 0, '400-80n', M_AE_B_LIN, 'linéaire')])]),
]}

# --- b6753dff v1, v2 : taux lu dans un tableau ----------------------------------------------------------
M_B6_COEF1 = "Tu as donné le coefficient multiplicateur en pourcentage : le taux est ce qui s'ajoute à $100~\\%$."
M_B6_COEF2 = "Tu as donné le coefficient multiplicateur en pourcentage : le taux est ce qui se retire de $100~\\%$."
M_B6_DEC = "Tu as donné le taux en écriture décimale : la réponse est demandée en pourcentage."
M_B6_ECART1 = ("Tu as donné l'augmentation du nombre d'habitants : le taux est cette augmentation rapportée à"
               " la valeur de départ, en pourcentage.")
M_B6_ECART2 = ("Tu as donné la baisse en euros : le taux est cette baisse rapportée à la valeur de départ, en"
               " pourcentage.")
V_B61 = {'c': 1, 't': 4}
V_B62 = {'c': 2, 't': 5}
LOT['b6753dff'] = {'cases': [
    (0, 0, [e(ev('100+t'), M_B6_COEF1, 'Coefficient × 100', [s(0, V_B61, [4], 0, 104, M_B6_COEF1, '100 + t')]),
            e(ev('t/100;d'), M_B6_DEC, 'Taux décimal', [s(0, V_B61, [4], 0, d('0.04'), M_B6_DEC, 't/100')]),
            e(ev('c*100*t'), M_B6_ECART1, 'Écart en valeur', [s(0, V_B61, [4], 0, 400, M_B6_ECART1, 'écart')])]),
    (1, 0, [e(ev('100-t'), M_B6_COEF2, 'Coefficient × 100', [s(1, V_B62, [5], 0, 95, M_B6_COEF2, '100 − t')]),
            e(ev('t/100;d'), M_B6_DEC, 'Taux décimal', [s(1, V_B62, [5], 0, d('0.05'), M_B6_DEC, 't/100')]),
            e(ev('c*100*t'), M_B6_ECART2, 'Écart en valeur', [s(1, V_B62, [5], 0, 1000, M_B6_ECART2, 'écart')])]),
]}

# --- c4887e49 : terme général -----------------------------------------------------------------------------
M_C4_PUISS = ("Tu as élevé le produit à la puissance $n$ : seule la raison est élevée à la puissance, le"
              " premier terme reste en facteur.")
M_C4_EXP0 = "Vérifie l'exposant : le premier terme est $u_0$, pas $u_1$."
M_C4_ARITH = ("Tu as écrit la formule d'une suite arithmétique : une suite géométrique multiplie par la raison"
              " à chaque rang.")
M_C4_EXP1 = "Vérifie l'exposant : le premier terme est $u_1$, pas $u_0$."
M_C4_EXP1B = "Vérifie l'exposant : compte les multiplications par la raison pour passer de $u_1$ à $u_n$."
M_C4_TAUX = ("Tu as élevé le taux à la puissance $n$ : chaque année, la somme est multipliée par le"
             " coefficient multiplicateur.")
M_C4_SIMPLE = ("Tu as calculé des intérêts simples : à intérêts composés, la somme est multipliée chaque année"
               " par le même coefficient.")
M_C4_100 = "Tu as oublié de diviser le taux par $100$ dans le coefficient multiplicateur."
V_C41 = {'a': 3, 'q': 2}
V_C42 = {'a': 5, 'q': 3}
V_C43 = {'c': 1000, 't': 3}
J_C41 = ['3\\times2^n']
J_C42 = ['5\\times3^{n-1}']
J_C43 = ['1000\\times1{,}03^n']
LOT['c4887e49'] = {'cases': [
    (0, 0, [e('({{eval:a*q}})^n', M_C4_PUISS, 'Puissance du produit', [s(0, V_C41, J_C41, 0, '6^n', M_C4_PUISS, '(aq)^n')]),
            e('{{a}}\\times{{q}}^{n-1}', M_C4_EXP0, 'Exposant n − 1',
              [s(0, V_C41, J_C41, 0, '3\\times2^{n-1}', M_C4_EXP0, 'a × q^(n−1)')]),
            e('{{a}}+{{q}}n', M_C4_ARITH, 'Suite arithmétique', [s(0, V_C41, J_C41, 0, '3+2n', M_C4_ARITH, 'a + nq')])]),
    (1, 0, [e('{{a}}\\times{{q}}^n', M_C4_EXP1, 'Exposant n', [s(1, V_C42, J_C42, 0, '5\\times3^n', M_C4_EXP1, 'a × q^n')]),
            e('{{a}}\\times{{q}}^{n+1}', M_C4_EXP1B, 'Exposant n + 1',
              [s(1, V_C42, J_C42, 0, '5\\times3^{n+1}', M_C4_EXP1B, 'a × q^(n+1)')]),
            e('{{a}}+{{q}}(n-1)', M_C4_ARITH, 'Suite arithmétique',
              [s(1, V_C42, J_C42, 0, '5+3(n-1)', M_C4_ARITH, 'a + (n − 1)q')])]),
    (2, 0, [e('{{c}}\\times{{eval:t/100;d}}^n', M_C4_TAUX, 'Taux au lieu du coefficient',
              [s(2, V_C43, J_C43, 0, '1000\\times0{,}03^n', M_C4_TAUX, 'c × (t/100)^n')]),
            e('{{c}}+{{eval:c*t/100;d}}n', M_C4_SIMPLE, 'Intérêts simples',
              [s(2, V_C43, J_C43, 0, '1000+30n', M_C4_SIMPLE, 'intérêts simples')]),
            e('{{c}}\\times{{eval:1+t}}^n', M_C4_100, 'Division par 100 oubliée',
              [s(2, V_C43, J_C43, 0, '1000\\times4^n', M_C4_100, 'c × (1 + t)^n')])]),
]}

# --- e0f3ac2f, f15045ec v1 : u_k = a × q^k ----------------------------------------------------------------
M_UK_MOINS = "Tu as multiplié une fois de moins : de $u_0$ au terme demandé, on multiplie par la raison à chaque rang."
M_UK_PLUS = "Tu as multiplié une fois de trop : de $u_0$ au terme demandé, on multiplie par la raison à chaque rang."
M_UK_PROD = ("Tu as multiplié la raison par le rang : on multiplie par la raison à chaque rang, c'est une"
             " puissance.")
G_UK_PROD = '((q)^((k)-1)-(k))*((q)^((k)-2)-(k))'
E_UK_MOINS = ev('a*q^(k-1);d')
V_E01 = {'a': 5, 'k': 3, 'q': 2}
V_E02 = {'a': 100, 'k': 3, 'q': 1.1}


def recurrence(vi, V, juste):
    a, k, q = d(V['a']), V['k'], d(V['q'])
    return (vi, 0, [e(E_UK_MOINS, M_UK_MOINS, 'Une multiplication de moins',
                      [s(vi, V, [juste], 0, a * q ** (k - 1), M_UK_MOINS, 'a × q^(k−1)')]),
                    e(ev('a*q^(k+1);d'), M_UK_PLUS, 'Une multiplication de trop',
                      [s(vi, V, [juste], 0, a * q ** (k + 1), M_UK_PLUS, 'a × q^(k+1)')]),
                    garde(ev('a*q*k;d'), E_UK_MOINS, G_UK_PROD, M_UK_PROD, 'Produit au lieu de puissance',
                          [s(vi, V, [juste], 0, a * q * k, M_UK_PROD, 'a × q × k')])])


LOT['e0f3ac2f'] = {'cases': [recurrence(0, V_E01, 40), recurrence(1, V_E02, d('133.1'))]}

M_F1_PUISS = "Tu as élevé le produit à la puissance : seule la raison ${{q}}$ est élevée à la puissance $n$."
M_F1_PROD = "Tu as multiplié la raison par le rang : la formule demande une puissance de la raison."
M_F1_EXP = "Vérifie l'exposant : remplace $n$ par le rang demandé."
M_F2_LIN = ("Tu as ajouté chaque année le même nombre d'habitants : la population est multipliée chaque année"
            " par le même coefficient.")
M_F2_PROD = M_F1_PROD
V_F11 = {'a': 3, 'k': 3, 'q': 2}                           # 24 ; (6)^3 = 216, 18, 12
V_F12 = {'c': 1000, 'k': 10, 'q': 1.05}                    # 1629
E_F1_EXP = ev('a*q^(k-1)')
E_F2_EXP = ev('round(c*q^(k-1))')
LOT['f15045ec'] = {'cases': [
    (0, 0, [e(E_F1_EXP, M_F1_EXP, 'Exposant k − 1', [s(0, V_F11, [24], 0, 12, M_F1_EXP, 'a × q^(k−1)')]),
            garde(ev('(a*q)^k'), E_F1_EXP, '(a)-1', M_F1_PUISS, 'Puissance du produit',
                  [s(0, V_F11, [24], 0, 216, M_F1_PUISS, '(a × q)^k')]),
            garde(ev('a*q*k'), E_F1_EXP, G_UK_PROD, M_F1_PROD, 'Produit au lieu de puissance',
                  [s(0, V_F11, [24], 0, 18, M_F1_PROD, 'a × q × k')])]),
    (1, 0, [e(ev('round(c*(1+k*(q-1)))'), M_F2_LIN, 'Évolution linéaire',
              [s(1, V_F12, [1629], 0, 1500, M_F2_LIN, 'linéaire')]),
            e(E_F2_EXP, M_F1_EXP, 'Exposant k − 1', [s(1, V_F12, [1629], 0, 1551, M_F1_EXP, 'c × q^(k−1)')]),
            e(ev('round(c*q*k)'), M_F2_PROD, 'Produit au lieu de puissance',
              [s(1, V_F12, [1629], 0, 10500, M_F2_PROD, 'c × q × k')])]),
]}

# --- e8f08a19 : lire sur le nuage de points ----------------------------------------------------------------
M_E8_U1 = "Tu as lu le terme de rang $1$ : le premier terme $u_0$ est l'ordonnée du point d'abscisse $0$."
M_E8_DIFF = "Tu as calculé la différence de deux termes consécutifs : la raison est leur quotient."
M_E8_INV = "Tu as divisé un terme par le suivant : la raison est le quotient d'un terme par le précédent."
M_E8_KM = "Tu as lu le point d'abscisse ${{eval:k-1}}$ : le terme demandé est l'ordonnée du point d'abscisse ${{k}}$."
M_E8_KP = "Tu as lu le point d'abscisse ${{eval:k+1}}$ : le terme demandé est l'ordonnée du point d'abscisse ${{k}}$."
M_E8_S_AV = "À ce rang, $u_n$ ne dépasse pas encore le seuil : cherche le premier rang où il le dépasse."
M_E8_S_AP = "Au rang précédent, $u_n$ dépasse déjà le seuil : cherche le premier rang où il le dépasse."
M_E8_B_AV = "À ce rang, $u_n$ n'est pas encore sous le seuil : cherche le premier rang où il passe dessous."
M_E8_B_AP = "Au rang précédent, $u_n$ est déjà sous le seuil : cherche le premier rang où il passe dessous."
V_E81 = {'q': 2, 'u': 3}
J_E81 = [3, 2]
V_E82 = {'d': 3, 'k': 2, 'm': 2, 't': 3, 'u': 81}
V_E85 = {'k': 2, 'q': 2, 's': 6, 'u': 2}
V_E86 = {'d': 2, 'k': 3, 'm': 2, 's': 6, 't': 4, 'u': 32}
E_E8_INV = ev('1/q')
LOT['e8f08a19'] = {'cases': [
    (0, 0, [e(ev('u*q'), M_E8_U1, 'u1 lu pour u0', [s(0, V_E81, J_E81, 0, 6, M_E8_U1, 'u(1) lu pour u(0)')])]),
    (0, 1, [e(E_E8_INV, M_E8_INV, 'Quotient inversé', [s(0, V_E81, J_E81, 1, Fr(1, 2), M_E8_INV, 'quotient inversé')]),
            garde(ev('u*q-u'), E_E8_INV, '(u)*((q)-1)-(q)', M_E8_DIFF, 'Différence des termes',
                  [s(0, V_E81, J_E81, 1, 3, M_E8_DIFF, 'différence u(1) − u(0)')])]),
    (1, 0, [e(ev('u/d^(k-1)'), M_E8_KM, 'Rang précédent', [s(1, V_E82, [9], 0, 27, M_E8_KM, 'u(k − 1)')]),
            e(ev('u/d^(k+1)'), M_E8_KP, 'Rang suivant', [s(1, V_E82, [9], 0, 3, M_E8_KP, 'u(k + 1)')])]),
    (4, 0, [e(ev('k-1'), M_E8_S_AV, 'Rang précédent', [s(4, V_E85, [2], 0, 1, M_E8_S_AV, 'k − 1')]),
            e(ev('k+1'), M_E8_S_AP, 'Rang suivant', [s(4, V_E85, [2], 0, 3, M_E8_S_AP, 'k + 1')])]),
    (5, 0, [e(ev('k-1'), M_E8_B_AV, 'Rang précédent', [s(5, V_E86, [3], 0, 2, M_E8_B_AV, 'k − 1')]),
            e(ev('k+1'), M_E8_B_AP, 'Rang suivant', [s(5, V_E86, [3], 0, 4, M_E8_B_AP, 'k + 1')])]),
]}


# --- Messages des specs tels que le juge les rend --------------------------------------------------
# Variables résolues et LaTeX réécrit à la résolution : recopiés du message « obtenu » de
# `pnpm question:specs`, par modèle et description de spec.
OBTENUS = {
    '7314d829': {
        'rang linéaire, capital':
            "Tu as ajouté chaque année le même montant, $8~\\%$ du capital de départ : à intérêts composés, le"
            " capital est multiplié chaque année par le même coefficient.",
        'rang linéaire, médicament':
            "Tu as retiré chaque heure la même quantité : une baisse de $20~\\%$ par heure multiplie la quantité"
            " chaque heure par le même coefficient.",
        'rang linéaire, population':
            "Tu as ajouté chaque année le même nombre d'habitants : une hausse de $3~\\%$ par an multiplie la"
            " population chaque année par le même coefficient.",
    },
    '92120570': {
        'N − 1':
            "À ce rang, $v\\left( n \\right)$ ne dépasse pas encore $u\\left( n \\right)$ : cherche la première"
            " colonne où $v\\left( n \\right) > u\\left( n \\right)$.",
        'N + 1':
            "Au rang précédent, on a déjà $v\\left( n \\right) > u\\left( n \\right)$ : cherche la première"
            " colonne où c'est vrai.",
    },
    'e8f08a19': {
        'u(k − 1)': "Tu as lu le point d'abscisse $1$ : le terme demandé est l'ordonnée du point d'abscisse $2$.",
        'u(k + 1)': "Tu as lu le point d'abscisse $3$ : le terme demandé est l'ordonnée du point d'abscisse $2$.",
    },
    'f15045ec': {
        '(a × q)^k': 'Tu as élevé le produit à la puissance : seule la raison $2$ est élevée à la puissance $n$.',
    },
}


# --- Écriture ----------------------------------------------------------------------------------------

def chemin_de(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


def ecrire(chemin, m):
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


for id8, lot in LOT.items():
    chemin = chemin_de(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    cases = lot['cases']
    nouvelles = [sp for _, _, erreurs in cases for x in erreurs for sp in x['specs']]
    for sp in nouvelles:
        desc = sp['description'][len(PREFIXE):]
        if desc in OBTENUS.get(id8, {}):
            sp['expected']['expectedErrorMessage'] = OBTENUS[id8][desc]
    traitees = {vi for vi, _, _ in cases}
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp.get('variationIndex', 0) in traitees)]
    total = 0
    for vi, ci, erreurs in cases:
        case = m['variations'][vi]['blanks'][ci]
        if 'pool' in case:
            raise SystemExit(f'{id8} v{vi + 1} case {ci + 1} : case choix')
        case['expectedErrors'] = [{'answer': x['answer'], 'message': x['message'], 'label': x['label']}
                                  for x in erreurs]
        for x in erreurs:
            if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                raise SystemExit(f"{id8} v{vi + 1} case {ci + 1} : erreur trop longue ({x['label']})")
            if '$i$' in x['message'] or '$e^x$' in x['message']:
                raise SystemExit(f"{id8} : $i$ ou $e^x$ dans un message")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    ecrire(chemin, m)
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
