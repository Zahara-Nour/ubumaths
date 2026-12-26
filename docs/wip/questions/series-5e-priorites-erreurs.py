"""Ajoute les erreurs prévues (et leurs specs) aux 17 modèles publiés repris dans les séries du chapitre
« Les priorités opératoires » de 5e (16 modèles de 5e, 78feafed de 4e) : toutes les variations, chaque
case à saisie. Chantier series-5e-priorites, section « Erreurs prévues des modèles publiés : phase 0 »
du journal ; validée par David le 2026-12-18.

Source : l'instantané de prod `scripts/questions/5e-series-priorites-publies/` (export du 2026-12-18) ;
sortie : `scripts/questions/5e-series-priorites-erreurs/`, lot `priorites-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases (aucune n'en avait) et les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message). Ni énoncés, ni variables, ni conditions, ni réponses, ni corrections, ni
specs existantes (les tirages déjà vus restent les mêmes).

Écriture d'une case : une réponse et des « places » d'erreurs (trois par case). Une place a une ou plusieurs
candidates : la première qui diffère de la bonne réponse et des premières candidates des places précédentes
est prise (`{{if:garde!=0|candidate|suivante}}`, la garde est un produit de différences : la condition
refuse `||`). Quand aucune candidate d'une place ne convient sur un tirage, la place reprend la première
erreur de la case (« doublon inerte » : même valeur, même message, déjà vue par l'élève). `verifier()`
parcourt TOUS les tirages de chaque variation (variables et conditions du modèle) et contrôle : aucune
erreur effective n'égale la bonne réponse ; deux erreurs de même valeur ont le même message ; les gardes
calculées en flottants (comme le fait le navigateur) donnent le même verdict que le calcul exact.

Modèles à valeurs décimales : les expressions sont écrites en entiers « à l'échelle » (centimes, dixièmes)
et divisées à la fin (`/100;d`), pour que les gardes ne comparent jamais des décimaux.

Cases sans trois erreurs : aucune (chaque case en porte trois). Messages sans variable : un message prévu
rend `0.8` pour un `eval;d` (point au lieu de virgule).

Usage : python3 docs/wip/questions/series-5e-priorites-erreurs.py
"""
import copy
import json
import os
import re
from math import gcd
from fractions import Fraction as Fr
from itertools import islice, product

SOURCE = 'scripts/questions/5e-series-priorites-publies'
SORTIE = 'scripts/questions/5e-series-priorites-erreurs'
PREFIXE = 'Erreur prévue'

# ---------------------------------------------------------------------------------------------
# Évaluation (exacte pour la vérité, en flottants pour imiter les gardes du navigateur)
# ---------------------------------------------------------------------------------------------

NOMBRE = re.compile(r'(?<![\w.])(\d+(?:\.\d+)?)')


def ev(expr, t):
    return eval(NOMBRE.sub(lambda m: "Fr('%s')" % m.group(1), expr), {'Fr': Fr}, t)


def evf(expr, t):
    return eval(NOMBRE.sub(lambda m: m.group(1) + ('' if '.' in m.group(1) else '.0'), expr), {},
                {k: float(v) for k, v in t.items()})


def R(a, b):
    return range(a, b + 1)


def dec(x):
    """Variable de spec : « 5.8 » ou « 5 »"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = 0
    while (x * 10 ** d).denominator != 1:
        d += 1
        assert d < 8, x
    n = x * 10 ** d
    s = str(abs(n.numerator)).rjust(d + 1, '0')
    return ('-' if x < 0 else '') + s[:-d] + '.' + s[-d:]


def groupe(s):
    morceaux = []
    while len(s) > 3:
        morceaux.insert(0, s[-3:])
        s = s[:-3]
    morceaux.insert(0, s)
    return '\\,'.join(morceaux)


def typed(x):
    """Ce que l'élève tape pour la valeur x (virgule `{,}`, tranches de trois)"""
    x = Fr(x)
    neg = '-' if x < 0 else ''
    x = abs(x)
    s = dec(x)
    if '.' not in s:
        return neg + groupe(s)
    e, d = s.split('.')
    d = '\\,'.join(d[i:i + 3] for i in range(0, len(d), 3))
    return neg + groupe(e) + '{,}' + d


# ---------------------------------------------------------------------------------------------
# Tirages (énumérés : toutes les valeurs des variables, conditions comprises)
# ---------------------------------------------------------------------------------------------

def digits(p, q):
    """Valeurs de `digits:p.q` : p chiffres avant la virgule (le premier non nul), q après"""
    return [Fr(k, 10 ** q) for k in range(10 ** (p + q - 1), 10 ** (p + q))]


def t_8e_0():
    for a, b, c in product(R(2, 20), R(2, 9), R(2, 9)):
        yield dict(a=a, b=b, c=c)


def t_8e_1():
    for a, b, c in product(R(10, 30), R(1, 9), R(1, 9)):
        if a > b + c:
            yield dict(a=a, b=b, c=c)


def t_5007_0():
    for X, c, Y in product(R(11, 99), R(2, 9), R(11, 99)):
        if X % 10 and Y % 10:
            yield dict(X=X, c=c, Y=Y, x=Fr(X, 10), y=Fr(Y, 10))


def t_5007_1():
    for a, Y, Z in product(R(10, 30), R(11, 99), R(11, 99)):
        if Y % 10 and Z % 10 and 10 * a > Y + Z:
            yield dict(a=a, Y=Y, Z=Z, y=Fr(Y, 10), z=Fr(Z, 10))


def t_abc():
    for a, b, c in product(R(2, 9), repeat=3):
        yield dict(a=a, b=b, c=c)


def t_abcd(ar=(2, 9)):
    for a, b, c, d in product(R(*ar), R(2, 9), R(2, 9), R(2, 9)):
        yield dict(a=a, b=b, c=c, d=d)


def t_7d_4():
    for a, b, c, d in product(R(2, 9), repeat=4):
        yield dict(a=a, b=b, c=c, d=d)


def t_e5_1():
    for a in R(2, 8):
        for b in R(2, 9):
            for c in R(a + 1, 9):
                yield dict(a=a, b=b, c=c)


def t_49e():
    for a, b, c in product(R(2, 9), R(2, 9), (Fr(1, 10), Fr(1, 100))):
        yield dict(a=a, b=b, c=c)


def t_9c(vi):
    # a : m chiffres avant la virgule, q après ; b : 0,1 ; 0,01 ou 0,001 ; c = c1 / 1000
    for b in (Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
        if vi == 0:
            for c1 in list(R(1, 9)) + list(R(11, 99)) + list(R(101, 999)):
                yield dict(c=Fr(c1, 1000), c1=c1, b=b)
        else:
            for m, q in product(R(1, 2), R(0, 3)):
                for a in digits(m, q) if q else [Fr(k) for k in R(10 ** (m - 1), 10 ** m - 1)]:
                    if (a * 10 ** q) % 10 and a >= 10 ** (m - 1):
                        yield dict(a=a, b=b, m=m, q=q)


def t_0533():
    for a in digits(1, 1):
        if (a * 10) % 10:
            for b in R(2, 8):
                yield dict(a=a, b=b)


def t_98c():
    for p, q in product(R(1, 2), R(1, 2)):
        for a in digits(p, q):
            if (a * 10 ** q) % 10:
                for b in R(2, 98):
                    yield dict(a=a, b=b, p=p, q=q)


def t_a869():
    for a in R(2, 8):
        for b in digits(1, 1):
            if (b * 10) % 10:
                yield dict(a=a, b=b)


def t_2de():
    for a, b, c in product(R(2, 9), repeat=3):
        if b != a and c != a and gcd(b, c) == 1:  # `cd(b)` : c sans diviseur commun avec b
            yield dict(a=a, b=b, c=c)


def t_c2_0():
    for n, p, q in product(R(2, 6), R(11, 49), R(15, 99)):
        if q % 10:
            yield dict(n=n, p=p, q=q, P=10 * p + 5, Q=10 * q, T=n * (10 * p + 5))


def t_c2_1():
    for n, p, B in product(R(2, 5), R(17, 78), (10, 20)):
        P = 5 * p
        if 100 * B - n * P >= 100:
            yield dict(n=n, p=p, B=B, P=P, T=n * P)


def t_c2_2():
    for k, B, s in product(R(2, 4), (20, 30, 40, 50), R(30, 198)):
        S = 5 * s
        R_ = k * S
        D = 100 * B - R_
        if D >= 150:
            yield dict(k=k, B=B, s=s, S=S, R=R_, D=D)


def t_c2_3():
    for l, n, m in product(R(15, 48), R(2, 4), R(2, 9)):
        L = 10 * l
        M = 10 * m + 5
        if l % 10 and L - n * M >= 20:
            yield dict(l=l, L=L, n=n, m=m, M=M, C=n * M)


def t_556_0():
    for n, a, b in product(R(2, 12), R(1, 9), R(2, 6)):
        yield dict(n=n, a=a, b=b)


def t_556_1():
    for n, a in product(R(2, 12), R(2, 9)):
        yield dict(n=n, a=a)


def t_556_2():
    for n, da, b in product(R(2, 9), R(1, 8), R(1, 12)):
        if b != da:
            yield dict(n=n, da=da, a=n + da, b=b)


def t_c7_01():
    for a, b, c in product(R(2, 9), repeat=3):
        if a != b:
            yield dict(a=a, b=b, c=c)


def t_c7_2():
    for c, q, b in product(R(2, 6), R(2, 9), R(2, 9)):
        yield dict(c=c, q=q, b=b, a=c * q + b)


def t_c7_3():
    for b, q, c in product(R(2, 9), R(4, 9), R(1, 3)):
        yield dict(b=b, q=q, c=c, a=b * q)


def t_091_0():
    for n, a, b in product(R(2, 9), repeat=3):
        if n != a:
            yield dict(n=n, a=a, b=b)


def t_091_1():
    for n, a, b, c in product(R(2, 9), R(2, 5), R(1, 9), R(2, 5)):
        if n != a and a != c:
            yield dict(n=n, a=a, b=b, c=c)


def t_091_2():
    for a, n, b, c in product(R(1, 5), R(6, 12), R(2, 5), R(1, 9)):
        if b != c:
            yield dict(a=a, n=n, b=b, c=c)


def t_d98_0():
    for a, b, c in product(R(2, 6), R(2, 5), R(1, 4)):
        yield dict(a=a, b=b, c=c)


def t_d98_1():
    for a, b, c, d in product(R(2, 5), R(2, 4), R(2, 4), R(3, 6)):
        if a != c:
            yield dict(a=a, b=b, c=c, d=d)


def t_d98_2():
    for b, c, a in product(R(2, 4), R(5, 9), (30, 40, 50)):
        if b * c < a:
            yield dict(a=a, b=b, c=c)


def t_d98_3():
    for a, b, c in product(R(5, 15), R(5, 15), R(3, 7)):
        if a != b:
            yield dict(a=a, b=b, c=c)


def t_78f():
    for a in R(2, 9):
        for b in R(4, 9):
            if b == a:
                continue
            for c in R(2, b - 1):
                if c != a:
                    yield dict(a=a, b=b, c=c)


# ---------------------------------------------------------------------------------------------
# Messages (sans variable)
# ---------------------------------------------------------------------------------------------

M_GAUCHE = 'Tu as calculé de gauche à droite. La multiplication se fait avant l\'addition.'
M_PRODUIT_SEUL = 'Tu t\'es arrêté au produit : il reste à l\'ajouter au premier nombre.'
M_FOIS_PLUS = 'Tu as lu la multiplication comme une addition : elle se fait avant l\'addition.'
M_PLUS_FOIS = 'Tu as tout multiplié. Seuls les nombres reliés par un signe de multiplication se multiplient.'
M_PARENTHESE_OUBLIEE = 'Tu as oublié la parenthèse : son résultat se retire en entier.'
M_UN_TERME = 'Tu n\'as retiré qu\'un seul nombre de la parenthèse : il faut retirer la somme des deux.'
M_PAREN_AJOUTEE = 'Tu as ajouté la parenthèse. Le signe moins demande de retirer son résultat.'
M_DEUX_PRODUITS = 'Tu as ajouté un nombre au premier produit avant de multiplier. Calcule les deux produits.'
M_PRODUIT_OUBLIE = 'Tu as oublié un produit : calcule les deux produits, puis additionne-les.'
M_SOMME_AU_LIEU = 'Tu as additionné au lieu de multiplier : calcule les deux produits, puis additionne-les.'
M_DIV_OUBLIEE = 'Tu as oublié la division : elle se calcule avant l\'addition ou la soustraction.'
M_SOUS_ENVERS = 'Tu as soustrait dans le mauvais sens : on retire le deuxième nombre du premier.'
M_DIVISEUR_QUOTIENT = 'Tu as pris le diviseur pour le résultat de la division : calcule le quotient.'
M_SOUS_RIEN = 'Tu n\'as rien retiré : il reste le produit à soustraire.'
M_GAUCHE_SOUS = 'Tu as calculé de gauche à droite. La multiplication se fait avant la soustraction.'
M_PRODUIT_APRES = 'Le produit se retire du premier nombre : il ne multiplie pas ce qui précède.'
M_DIV_SEULE = 'Tu t\'es arrêté à la division : il reste à multiplier.'
M_DIV_FOIS = 'Tu as multiplié au lieu de diviser : le signe de division demande de diviser.'
M_SOUS_PUIS_ADD = 'Tu as retiré la somme des deux derniers nombres. De gauche à droite : retire, puis ajoute.'
M_ORDRE_SOUS = 'Tu as inversé la soustraction : on retire le deuxième nombre du premier.'
M_ADD_OUBLIEE = 'Tu as oublié la dernière opération.'
M_PREMIERE_ETAPE = 'Tu t\'es arrêté après la première opération : il en reste une à faire.'

M_DIV_ENTIER = ('Tu as divisé comme si le diviseur était entier : rends-le entier en multipliant les deux'
                ' nombres par la même puissance de dix.')
M_RANG_GRAND = 'Ton quotient est dix fois trop grand : revois le décalage de la virgule.'
M_RANG_PETIT = 'Ton quotient est dix fois trop petit : revois le décalage de la virgule.'
M_RANG_PETIT2 = 'Ton quotient est beaucoup trop petit : revois le décalage de la virgule.'
M_DIV_COMME_FOIS = 'Tu as multiplié au lieu de diviser : diviser par un nombre plus petit que un agrandit.'
M_RANG_GRAND_DIV = M_RANG_GRAND
M_RANG_PETIT_DIV = M_RANG_PETIT

M_UN_PRODUIT = 'Tu n\'as calculé qu\'un seul des deux produits : le calcul demande les deux.'
M_FACTEUR_AJOUTE = 'Tu as additionné le facteur commun : il se multiplie à chaque terme.'
M_ZERO_PLUS = 'Ton résultat est trop grand : il y a un zéro de trop.'
M_ZERO_DIX = 'Ton résultat est dix fois trop petit : il manque la multiplication par le nombre rond.'
M_FACTEUR_OUBLIE = 'Tu as oublié le facteur commun : il reste devant la parenthèse.'
M_FACTEUR_DEUX = 'Tu as écrit le facteur commun deux fois : dans la parenthèse, il ne reste que les autres facteurs.'
M_SIGNE_FACT_PLUS = 'Tu as changé le signe : l\'expression est une somme, la parenthèse garde le signe plus.'
M_SIGNE_FACT_MOINS = ('Tu as changé le signe : l\'expression est une différence, la parenthèse garde le'
                      ' signe moins.')

M_PROBLEME_PRODUIT_OUBLIE = 'Tu as oublié le nombre d\'articles : le prix d\'un article se multiplie par ce nombre.'
M_PROBLEME_PREMIERE_ETAPE = 'Tu t\'es arrêté après la première étape : il reste à ajouter la trousse.'
M_PROBLEME_TOUT_FOIS = 'Tu as multiplié aussi le prix de la trousse : elle n\'est achetée qu\'une fois.'
M_PRIX_PAYE = 'Tu as donné le prix des baguettes : la question demande ce que la boulangère rend.'
M_UN_SEUL = 'Tu n\'as retiré le prix que d\'une seule baguette : retire le prix de toutes.'
M_AJOUT_BILLET = 'Tu as ajouté le prix au billet : ce qu\'on rend est la différence.'
M_RESTE_NON_PARTAGE = 'Tu as donné ce qui reste sans le partager : chaque ami en reçoit une part.'
M_DEPENSE = 'Tu as donné la dépense du goûter : cherche la part de chaque ami sur ce qui reste.'
M_PARTAGE_AVANT = 'Tu as partagé avant de retirer la dépense : retire-la d\'abord, puis partage.'
M_TOTAL = 'Tu as donné la somme de départ : retire la dépense, puis partage ce qui reste.'
M_COUPEE = 'Tu as donné la longueur coupée : la question demande la longueur qui reste.'
M_UN_MORCEAU = 'Tu n\'as retiré qu\'un seul morceau : retire tous les morceaux coupés.'
M_RUBAN_AJOUT = 'Tu as ajouté la longueur coupée : ce qui reste est la différence.'

M_PROG_PLUS_APRES = 'Tu as multiplié avant d\'additionner : la parenthèse se calcule en premier.'
M_PROG_X_OUBLIE = 'Tu as oublié la valeur de $x$ dans le second terme du programme.'
M_PROG_ARRET = 'Tu t\'es arrêté avant la dernière opération du programme.'
M_PROG_X_SEUL = 'Tu as oublié la valeur de $x$ : le programme l\'additionne d\'abord.'
M_PROG_DEUX_X = 'Tu as additionné deux fois $x$ avant de multiplier : seul le second terme se multiplie.'
M_PROG_SIGNE = 'Tu as soustrait dans le mauvais sens : le programme retire le nombre de $x$.'
M_PROG_B_SOUS = 'Tu as soustrait le dernier nombre au lieu de l\'ajouter : relis le programme.'
M_PROG_B_OUBLIE = 'Tu as oublié la dernière opération du programme.'
M_PROG_MULTI_X = 'Tu as ajouté le nombre à $x$ : le programme multiplie $x$ par ce nombre.'

M_EXPR_SANS_PAREN = 'Il manque des parenthèses : sans elles, la multiplication se ferait avant l\'addition.'
M_EXPR_PAREN_MAL = 'Tes parenthèses ne sont pas au bon endroit : elles entourent ce qui se calcule en premier.'
M_EXPR_TOUT_SOMME = 'Tu as tout additionné : relis l\'énoncé, une opération est une multiplication.'
M_EXPR_TOUT_PRODUIT = 'Tu as tout multiplié : relis l\'énoncé, une opération est une addition.'
M_EXPR_ORDRE = 'Tu as écrit les nombres dans l\'ordre inverse : ici l\'ordre compte.'
M_EXPR_DERNIERE = 'Il manque une opération de l\'énoncé : écris-la à la suite des autres.'
M_EXPR_OP_CHANGEE = 'Tu as remplacé une opération par une autre : relis l\'énoncé opération par opération.'
M_EXPR_NOMBRES = 'Tu as mélangé les nombres de l\'énoncé : reprends-les dans l\'ordre où ils sont donnés.'
M_EXPR_PAREN_DIV = 'Tes parenthèses entourent trop de nombres : la division ne porte que sur le nombre qui suit.'

# ---------------------------------------------------------------------------------------------
# Cases
# ---------------------------------------------------------------------------------------------
# Une case : dict(id8, vi, kind, rep, vars, tirages, places, scale=1, dec=False, ops='latex').
#   kind : 'num' (réponse = nombre, écrit `{{eval:(expr)/scale;d}}`) ; 'expr' (réponse = expression).
#   place : liste de candidates (e, message, label[, garde]) ; `tx` : forme écrite à la main (modèle
#   d'écriture, variables en `{{x}}`) pour les réponses de la forme a(b+c).


def C(e, m, label, g=None, tx=None, auto=False):
    """auto : la garde écrite à la main s'ajoute à la garde calculée (sinon elle la remplace)"""
    return dict(e=e, m=m, label=label, g=g, tx=tx, auto=auto)


CASES = []


def case(id8, vi, kind, rep, vars_, tirages, places, **kw):
    CASES.append(dict(id8=id8, vi=vi, kind=kind, rep=rep, vars=vars_, tirages=tirages, places=places,
                      scale=kw.get('scale', 1), dec=kw.get('dec', False), ops=kw.get('ops', 'latex')))


# --- 8e571049 : Enchaîner des opérations (5 + 3 × 4 ; 20 − (6 + 3)) -------------------------------
case('8e571049', 0, 'num', 'a+b*c', 'abc', t_8e_0, [
    [C('(a+b)*c', M_GAUCHE, 'Calcul de gauche à droite')],
    [C('b*c', M_PRODUIT_SEUL, 'Premier terme oublié')],
    [C('a+b+c', M_FOIS_PLUS, 'Multiplication lue comme une addition'),
     C('a*b*c', M_PLUS_FOIS, 'Addition lue comme une multiplication')]])
case('8e571049', 1, 'num', 'a-b-c', 'abc', t_8e_1, [
    [C('a-b+c', M_PARENTHESE_OUBLIEE, 'Parenthèses oubliées')],
    [C('a-b', M_UN_TERME, 'Un seul terme retiré')],
    [C('a+b+c', M_PAREN_AJOUTEE, 'Parenthèse additionnée')]])

# --- 5007877e : même chose avec des décimaux (échelle 100 pour v0, 10 pour v1) ---------------------
case('5007877e', 0, 'num', '10*(X+c*Y)', 'XcYxy', t_5007_0, [
    [C('(X+10*c)*Y', M_GAUCHE, 'Calcul de gauche à droite')],
    [C('10*c*Y', M_PRODUIT_SEUL, 'Premier terme oublié')],
    [C('10*(X+Y+10*c)', M_FOIS_PLUS, 'Multiplication lue comme une addition'),
     C('X*c*Y', M_PLUS_FOIS, 'Addition lue comme une multiplication')]], scale=100, dec=True)
case('5007877e', 1, 'num', '10*a-Y-Z', 'aYZyz', t_5007_1, [
    [C('10*a-Y+Z', M_PARENTHESE_OUBLIEE, 'Parenthèses oubliées')],
    [C('10*a-Y', M_UN_TERME, 'Un seul terme retiré')],
    [C('10*a+Y+Z', M_PAREN_AJOUTEE, 'Parenthèse additionnée')]], scale=10, dec=True)

# --- 2250fe9f : Calculer une expression sans parenthèses -------------------------------------------
case('2250fe9f', 0, 'num', 'a+b*c', 'abc', t_abc, [
    [C('(a+b)*c', M_GAUCHE, 'Calcul de gauche à droite')],
    [C('b*c', M_PRODUIT_SEUL, 'Premier terme oublié')],
    [C('a+b+c', M_FOIS_PLUS, 'Multiplication lue comme une addition'),
     C('a*b*c', M_PLUS_FOIS, 'Addition lue comme une multiplication')]])
case('2250fe9f', 1, 'num', 'b*c+a', 'abc', t_abc, [
    [C('b*(c+a)', M_GAUCHE, 'Calcul de droite à gauche')],
    [C('b*c', M_PRODUIT_SEUL, 'Terme oublié')],
    [C('a+b+c', M_FOIS_PLUS, 'Multiplication lue comme une addition'),
     C('a*b*c', M_PLUS_FOIS, 'Addition lue comme une multiplication')]])
case('2250fe9f', 2, 'num', 'c', 'abc', t_abc, [
    [C('(a*b+c-a)*b', M_GAUCHE_SOUS, 'Calcul de gauche à droite')],
    [C('a*b+c-a', M_PRODUIT_APRES, 'Soustraction sans le produit')],
    [C('a*b+c', M_SOUS_RIEN, 'Rien retiré')]])
case('2250fe9f', 3, 'num', 'd', 'abcd', t_abcd, [
    [C('b+d-b*c', M_DIV_OUBLIEE, 'Division oubliée')],
    [C('b-(b+d)', M_SOUS_ENVERS, 'Soustraction à l\'envers')],
    [C('b+d-c', M_DIVISEUR_QUOTIENT, 'Diviseur pris pour le quotient'),
     C('b+d', M_SOUS_RIEN, 'Rien retiré')]])
case('2250fe9f', 4, 'num', 'a+b', 'abcd', t_abcd, [
    [C('a+b*c', M_DIV_OUBLIEE, 'Division oubliée')],
    [C('a+c', M_DIVISEUR_QUOTIENT, 'Diviseur pris pour le quotient')],
    [C('b', M_PRODUIT_SEUL, 'Premier terme oublié')]])
case('2250fe9f', 5, 'num', 'b+a', 'abcd', t_abcd, [
    [C('b*c+a', M_DIV_OUBLIEE, 'Division oubliée')],
    [C('c+a', M_DIVISEUR_QUOTIENT, 'Diviseur pris pour le quotient')],
    [C('b', M_ADD_OUBLIEE, 'Dernier terme oublié')]])

# --- 7d004582 : deux produits ----------------------------------------------------------------------
case('7d004582', 0, 'num', 'a*b+c*d', 'abcd', lambda: t_abcd((2, 5)), [
    [C('(a*b+c)*d', M_DEUX_PRODUITS, 'Un seul produit calculé')],
    [C('a*b', M_PRODUIT_OUBLIE, 'Second produit oublié')],
    [C('a*b+c+d', M_SOMME_AU_LIEU, 'Second produit lu comme une somme')]])
case('7d004582', 1, 'num', 'a*b+c', 'abcd', lambda: t_abcd((2, 5)), [
    [C('a*b+c*d', M_DIV_OUBLIEE, 'Division oubliée')],
    [C('a*b', M_PRODUIT_OUBLIE, 'Second terme oublié')],
    [C('a*b+d', M_DIVISEUR_QUOTIENT, 'Diviseur pris pour le quotient')]])
case('7d004582', 2, 'num', 'c+a*b', 'abcd', lambda: t_abcd((2, 5)), [
    [C('c*d+a*b', M_DIV_OUBLIEE, 'Division oubliée')],
    [C('a*b', M_PRODUIT_OUBLIE, 'Premier terme oublié')],
    [C('d+a*b', M_DIVISEUR_QUOTIENT, 'Diviseur pris pour le quotient')]])
case('7d004582', 3, 'num', 'c+a', 'abcd', t_7d_4, [
    [C('c*d+a*b', M_DIV_OUBLIEE, 'Divisions oubliées')],
    [C('c+a*b', M_PREMIERE_ETAPE, 'Une seule division effectuée')],
    [C('d+b', M_DIVISEUR_QUOTIENT, 'Diviseurs pris pour les quotients')]])
case('7d004582', 4, 'num', 'a+b+1', 'abcd', t_7d_4, [
    [C('(a+1)*(b+1)-a', M_UN_PRODUIT, 'Un seul produit retiré')],
    [C('(a+1)*(b+1)', M_SOUS_RIEN, 'Rien retiré')],
    [C('((a+1)*(b+1)-a)*b', M_PRODUIT_APRES, 'Calcul de gauche à droite')]])

# --- e5cf940b : à priorité égale -------------------------------------------------------------------
case('e5cf940b', 0, 'num', 'b*c', 'abc', t_abc, [
    [C('b', M_DIV_SEULE, 'Division seule')],
    [C('a*b*c', M_DIV_FOIS, 'Division lue comme une multiplication')],
    [C('b+c', M_FOIS_PLUS, 'Multiplication lue comme une addition')]])
case('e5cf940b', 1, 'num', 'c-a+b', 'abc', t_e5_1, [
    [C('c-a-b', M_SOUS_PUIS_ADD, 'Parenthèses imaginées')],
    [C('c-a', M_ADD_OUBLIEE, 'Dernière opération oubliée')],
    [C('a-c+b', M_ORDRE_SOUS, 'Soustraction à l\'envers')]])

# --- 49e31496 / 9c7978da : diviser par un décimal --------------------------------------------------
case('49e31496', 0, 'num', 'b', 'abc', t_49e, [
    [C('b*c', M_DIV_ENTIER, 'Diviseur traité comme un entier')],
    [C('b*10', M_RANG_GRAND_DIV, 'Quotient dix fois trop grand')],
    [C('b/10', M_RANG_PETIT_DIV, 'Quotient dix fois trop petit', g='c-0.1'),
     C('b/100', M_RANG_PETIT2, 'Quotient cent fois trop petit')]], dec=True)
case('9c7978da', 0, 'num', 'c/b', 'cb', lambda: t_9c(0), [
    [C('c*b', M_DIV_COMME_FOIS, 'Division lue comme une multiplication')],
    [C('c/b*10', M_RANG_GRAND, 'Quotient dix fois trop grand')],
    [C('c/b/10', M_RANG_PETIT, 'Quotient dix fois trop petit')]], dec=True)
case('9c7978da', 1, 'num', 'a/b', 'ab', lambda: t_9c(1), [
    [C('a*b', M_DIV_COMME_FOIS, 'Division lue comme une multiplication')],
    [C('a/b*10', M_RANG_GRAND, 'Quotient dix fois trop grand')],
    [C('a/b/10', M_RANG_PETIT, 'Quotient dix fois trop petit')]], dec=True)

# --- distributivité --------------------------------------------------------------------------------
case('053391dc', None, 'num', '10*a', 'ab', t_0533, [
    [C('b*a', M_UN_PRODUIT, 'Un seul produit')],
    [C('a+10', M_FACTEUR_AJOUTE, 'Facteur commun ajouté', g='b-5'),
     C('100*a', M_ZERO_PLUS, 'Zéro de trop')],
    [C('a', M_ZERO_DIX, 'Zéro de moins')]], dec=True)
case('98c41bde', None, 'num', '100*a', 'ab', t_98c, [
    [C('b*a', M_UN_PRODUIT, 'Un seul produit', g='(b-10)*(b-9)*(b-17)*(b-41)*(b-81)'),
     C('(100-b)*a', M_UN_PRODUIT, 'Un seul produit')],
    [C('a+100', M_FACTEUR_AJOUTE, 'Facteur commun ajouté')],
    [C('10*a', M_ZERO_DIX, 'Zéro de moins')]], dec=True)
case('a869c2c1', None, 'num', '10*a', 'ab', t_a869, [
    [C('a', M_ZERO_DIX, 'Zéro de moins')],
    [C('100*a', M_ZERO_PLUS, 'Zéro de trop')],
    [C('b*a', M_UN_PRODUIT, 'Un seul produit')]], dec=True)

# --- 2de1b93d : factoriser -------------------------------------------------------------------------
for vi in range(8):
    plus = vi < 4
    s = '+' if plus else '-'
    s2 = '-' if plus else '+'
    case('2de1b93d', vi, 'expr', 'a*(b%sc)' % s, 'abc', t_2de, [
        [C('b%sc' % s, M_FACTEUR_OUBLIE, 'Facteur commun oublié', tx='({{b}}%s{{c}})' % s)],
        [C('a*(a*b%sa*c)' % s, M_FACTEUR_DEUX, 'Facteur écrit deux fois',
           tx='{{a}}({{a}}\\times{{b}}%s{{a}}\\times{{c}})' % s)],
        [C('a*(b%sc)' % s2, M_SIGNE_FACT_PLUS if plus else M_SIGNE_FACT_MOINS, 'Signe changé',
           tx='{{a}}({{b}}%s{{c}})' % s2)]])

# --- c241cf63 : problèmes à deux opérations (centimes) ----------------------------------------------
case('c241cf63', 0, 'num', 'n*P+Q', 'nPQTpq', t_c2_0, [
    [C('P+Q', M_PROBLEME_PRODUIT_OUBLIE, 'Produit oublié')],
    [C('n*P', M_PROBLEME_PREMIERE_ETAPE, 'Première étape seule')],
    [C('n*(P+Q)', M_PROBLEME_TOUT_FOIS, 'Trousse multipliée aussi')]], scale=100, dec=True)
case('c241cf63', 1, 'num', '100*B-n*P', 'nPBTp', t_c2_1, [
    [C('100*B-P', M_UN_SEUL, 'Une seule baguette retirée')],
    [C('n*P', M_PRIX_PAYE, 'Prix payé donné')],
    [C('100*B+n*P', M_AJOUT_BILLET, 'Prix ajouté au billet')]], scale=100, dec=True)
case('c241cf63', 2, 'num', 'S', 'kBsSRD', t_c2_2, [
    [C('R', M_RESTE_NON_PARTAGE, 'Reste non partagé')],
    [C('D', M_DEPENSE, 'Dépense donnée')],
    [C('100*B/k', M_PARTAGE_AVANT, 'Partage avant de retirer', g='k-3', auto=True),
     C('100*B', M_TOTAL, 'Somme de départ donnée')]], scale=100, dec=True)
case('c241cf63', 3, 'num', 'L-n*M', 'lLnmMC', t_c2_3, [
    [C('L-M', M_UN_MORCEAU, 'Un seul morceau retiré')],
    [C('n*M', M_COUPEE, 'Longueur coupée donnée')],
    [C('L+n*M', M_RUBAN_AJOUT, 'Longueur coupée ajoutée')]], scale=100, dec=True)

# --- 55615796 : prévoir la valeur d'une expression (bloc scratch intact) ------------------------------
case('55615796', 0, 'num', '(n+a)*b', 'nab', t_556_0, [
    [C('n+a*b', M_PROG_PLUS_APRES, 'Multiplication avant l\'addition')],
    [C('n+a', M_PROG_ARRET, 'Dernière opération oubliée')],
    [C('a*b', M_PROG_X_SEUL, 'Valeur de x oubliée')]])
case('55615796', 1, 'num', 'n+n*a', 'na', t_556_1, [
    [C('(n+n)*a', M_PROG_DEUX_X, 'Addition avant la multiplication')],
    [C('n*a', M_PROG_X_OUBLIE, 'x oublié dans le second terme')],
    [C('n+a', M_PROG_MULTI_X, 'x ajouté au nombre au lieu de le multiplier')]])
case('55615796', 2, 'num', 'n-a+b', 'nadab', t_556_2, [
    [C('a-n+b', M_PROG_SIGNE, 'Soustraction à l\'envers')],
    [C('n-a-b', M_PROG_B_SOUS, 'Dernier nombre soustrait')],
    [C('n-a', M_PROG_B_OUBLIE, 'Dernière opération oubliée')]])

# --- c7fc49c4 : traduire une succession d'opérations --------------------------------------------------
case('c7fc49c4', 0, 'expr', '(b+a)*c', 'abc', t_c7_01, [
    [C('b+a*c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('a+b*c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées, nombres inversés')],
    [C('b+a+c', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une addition'),
     C('a*b*c', M_EXPR_TOUT_PRODUIT, 'Addition lue comme une multiplication')]])
case('c7fc49c4', 1, 'expr', 'a*b+c', 'abc', t_c7_01, [
    [C('a*(b+c)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('a+b+c', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une addition')],
    [C('a*b*c', M_EXPR_TOUT_PRODUIT, 'Addition lue comme une multiplication')]])
case('c7fc49c4', 2, 'expr', '(a-b)/c', 'abcq', t_c7_2, [
    [C('a-b/c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('(b-a)/c', M_EXPR_ORDRE, 'Soustraction à l\'envers')],
    [C('a/c-b', M_EXPR_PAREN_MAL, 'Division avant la soustraction')]])
case('c7fc49c4', 3, 'expr', 'a/b-c', 'abcq', t_c7_3, [
    [C('(a-c)/b', M_EXPR_PAREN_MAL, 'Soustraction avant la division')],
    [C('c-a/b', M_EXPR_ORDRE, 'Soustraction à l\'envers')],
    [C('a/b+c', M_EXPR_OP_CHANGEE, 'Soustraction lue comme une addition')]])

# --- 091c2784 : traduire un programme de calcul -------------------------------------------------------
case('091c2784', 0, 'expr', '(n+a)*b', 'nab', t_091_0, [
    [C('n+a*b', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('n*(a+b)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées'),
     C('n*a+b', M_EXPR_OP_CHANGEE, 'Opérations échangées')],
    [C('n+a+b', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une addition')]])
case('091c2784', 1, 'expr', '(n*a+b)*c', 'nabc', t_091_1, [
    [C('n*a+b*c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('n*(a+b)*c', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('n*a+b', M_EXPR_DERNIERE, 'Dernière étape oubliée')]])
case('091c2784', 2, 'expr', '(n-a)*b+c', 'nabc', t_091_2, [
    [C('n-a*b+c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('(n-a)*(b+c)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('(n-a)*b', M_EXPR_DERNIERE, 'Dernière étape oubliée')]])

# --- d9811133 : traduire un problème en une seule expression ----------------------------------------
case('d9811133', 0, 'expr', 'a*b+c', 'abc', t_d98_0, [
    [C('a*(b+c)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('a*b', M_EXPR_DERNIERE, 'Dernier achat oublié')],
    [C('a+b+c', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une addition')]])
case('d9811133', 1, 'expr', 'a*b+c*d', 'abcd', t_d98_1, [
    [C('a*b+c+d', M_EXPR_TOUT_SOMME, 'Second produit lu comme une somme')],
    [C('a*b', M_EXPR_DERNIERE, 'Second achat oublié')],
    [C('(a*b+c)*d', M_EXPR_PAREN_MAL, 'Calcul de gauche à droite')]])
case('d9811133', 2, 'expr', 'a-b*c', 'abc', t_d98_2, [
    [C('(a-b)*c', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('b*c-a', M_EXPR_ORDRE, 'Soustraction à l\'envers')],
    [C('a-b-c', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une soustraction')]])
case('d9811133', 3, 'expr', '(a+b)*c', 'abc', t_d98_3, [
    [C('a+b*c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('a+b+c', M_EXPR_TOUT_SOMME, 'Multiplication lue comme une addition')],
    [C('a*c+b', M_EXPR_NOMBRES, 'Un seul des deux nombres multiplié')]])

# --- 78feafed : traduire une phrase en expression ----------------------------------------------------
case('78feafed', 0, 'expr', 'a*c+b', 'abc', t_78f, [
    [C('a*(c+b)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')],
    [C('a+c*b', M_EXPR_NOMBRES, 'Nombres mélangés')],
    [C('a*c*b', M_EXPR_TOUT_PRODUIT, 'Somme lue comme un produit')]], ops='ascii')
case('78feafed', 1, 'expr', 'a*(b-c)', 'abc', t_78f, [
    [C('a*b-c', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('a*(c-b)', M_EXPR_ORDRE, 'Différence à l\'envers')],
    [C('a*(b+c)', M_EXPR_OP_CHANGEE, 'Différence lue comme une somme')]], ops='ascii')
case('78feafed', 2, 'expr', 'a-b/c', 'abc', t_78f, [
    [C('(a-b)/c', M_EXPR_PAREN_DIV, 'Parenthèses mal placées')],
    [C('b/c-a', M_EXPR_ORDRE, 'Différence à l\'envers', g='(a*(1+c)-2*b)*(b-a*c)')],
    [C('a-b*c', M_EXPR_OP_CHANGEE, 'Quotient lu comme un produit')]], ops='ascii')
case('78feafed', 3, 'expr', '(a+c)/b', 'abc', t_78f, [
    [C('a+c/b', M_EXPR_SANS_PAREN, 'Parenthèses oubliées')],
    [C('(a+c)*b', M_EXPR_OP_CHANGEE, 'Quotient lu comme un produit')],
    [C('a/(b+c)', M_EXPR_PAREN_MAL, 'Parenthèses mal placées')]], ops='ascii')


# ---------------------------------------------------------------------------------------------
# Chaînes de candidates, gabarits, vérification
# ---------------------------------------------------------------------------------------------

def refs_de(cs, s):
    """Expressions contre lesquelles la place s est gardée : la réponse et les premières candidates des places précédentes"""
    return [cs['rep']] + [cs['places'][j][0]['e'] for j in range(s)]


def garde(cs, s, i):
    """Garde de la candidate i de la place s : (texte de la condition ou None, fonction du tirage)"""
    cand = cs['places'][s][i]
    derniere = i == len(cs['places'][s]) - 1
    if cand['g'] is not None and not cand['auto']:
        g = cand['g']
        return g, lambda t, g=g: ev(g, t) != 0, lambda t, g=g: evf(g, t) != 0
    if s == 0 and derniere:
        return None, None, None
    refs = refs_de(cs, s)
    g = '*'.join('((' + cand['e'] + ')-(' + r + '))' for r in refs)
    exact = lambda t: all(ev(cand['e'], t) != ev(r, t) for r in refs)
    flottant = lambda t: evf(g, t) != 0
    if cand['g'] is not None:
        h = cand['g']
        g2 = '(' + h + ')*' + g
        return g2, lambda t: ev(h, t) != 0 and exact(t), lambda t: evf(h, t) != 0 and flottant(t)
    return g, exact, flottant


def choisir(cs, s, t):
    """(indice de la candidate prise, ou None pour le repli sur la première erreur de la case)"""
    for i, cand in enumerate(cs['places'][s]):
        g, exact, flottant = garde(cs, s, i)
        if g is None:
            return i
        ve, vf = exact(t), flottant(t)
        assert ve == vf, ('garde flottante différente', cs['id8'], cs['vi'], t, cand['e'])
        if ve:
            return i
    return None


def effectif(cs, s, t):
    """(valeur, message) de la place s sous le tirage t"""
    i = choisir(cs, s, t)
    if i is None:
        j = choisir(cs, 0, t)
        c = cs['places'][0][j]
    else:
        c = cs['places'][s][i]
    return ev(c['e'], t), c['m'], (s, i if i is not None else None)


def verifier():
    for cs in CASES:
        if os.environ.get('SAUF') and cs['id8'] in os.environ['SAUF'].split(','):
            continue
        n = 0
        usages = {}
        tirages = cs['tirages']()
        if os.environ.get('RAPIDE') and cs['id8'] in ('98c41bde', '9c7978da'):
            tirages = islice(tirages, 0, None, 37)  # réglage pour itérer ; la vérification finale est complète
        for t0 in tirages:
            t = {k: Fr(v) for k, v in t0.items()}  # exact : jamais de division flottante en Python
            n += 1
            r = ev(cs['rep'], t)
            effs = [effectif(cs, s, t) for s in range(len(cs['places']))]
            vus = {}
            for v, m, _ in effs:
                assert v != r, ('erreur égale à la réponse', cs['id8'], cs['vi'], t, v)
                assert vus.get(v, m) == m, ('même valeur, messages différents', cs['id8'], cs['vi'], t)
                vus[v] = m
            distinctes = len(vus) == len(effs)
            for s, (v, m, (ss, i)) in enumerate(effs):
                if i is None:
                    continue
                cle = (s, i)
                meilleur = usages.get(cle)
                if meilleur is None or (distinctes and not meilleur[1]):
                    usages[cle] = (t, distinctes)
        cs['usages'] = usages
        cs['n'] = n
        for s, place in enumerate(cs['places']):
            for i in range(len(place)):
                assert (s, i) in usages, ('candidate jamais utilisée', cs['id8'], cs['vi'], s, i)
                if not usages[(s, i)][1]:
                    print('  (spec sans tirage distinct)', cs['id8'], cs['vi'], s, i)
        print('%-9s v%-4s %7d tirages ok' % (cs['id8'], cs['vi'], n))


# Gabarits ------------------------------------------------------------------------------------

def ecrire(cs, e):
    """Une expression sous forme de réponse tapée : `{{a}}\\times{{b}}` (ou ASCII pour 78feafed)"""
    out = re.sub(r'(?<![\w{])([A-Za-z])(?![\w}])', lambda m: '{{' + m.group(1) + '}}', e)
    if cs['ops'] == 'ascii':
        return out.replace('/', ':')
    return out.replace('*', '\\times').replace('/', '\\div')


def modele_valeur(cs, cand):
    if cs['kind'] == 'expr':
        return cand['tx'] if cand['tx'] else ecrire(cs, cand['e'])
    e = cand['e']
    if cs['scale'] != 1:
        e = '(' + e + ')/' + str(cs['scale'])
    return '{{eval:' + e + (';d' if cs['dec'] else '') + '}}'


def gabarit(cs, s, champ):
    """champ 'v' : réponse ; 'm' : message"""
    place = cs['places'][s]
    premiere = cs['places'][0][-1] if s != 0 else None

    def texte(c):
        return modele_valeur(cs, c) if champ == 'v' else c['m']

    if s == 0:
        out = texte(place[-1])
        for i in range(len(place) - 2, -1, -1):
            g = garde(cs, 0, i)[0]
            out = '{{if:' + g + '!=0|' + texte(place[i]) + '|' + out + '}}'
        return out
    # place suivante : le repli est la première erreur de la case (sa chaîne)
    out = gabarit(cs, 0, champ)
    for i in range(len(place) - 1, -1, -1):
        g = garde(cs, s, i)[0]
        out = '{{if:' + g + '!=0|' + texte(place[i]) + '|' + out + '}}'
    return out


def erreurs_de(cs):
    return [{'answer': gabarit(cs, s, 'v'), 'message': gabarit(cs, s, 'm'),
             'label': cs['places'][s][0]['label']}
            for s in range(len(cs['places']))]


# Specs ---------------------------------------------------------------------------------------

def tape(cs, cand, t):
    if cs['kind'] == 'num':
        return typed(Fr(ev(cand['e'], t)) / cs['scale'])
    m = modele_valeur(cs, cand)
    return re.sub(r'\{\{(\w)\}\}', lambda x: dec(t[x.group(1)]), m)


def spec(vi, variables, answer, message, desc):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: dec(v) for k, v in variables.items()},
            'answers': [answer], 'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def specs_de(cs):
    out = []
    vis = [cs['vi']] if cs['vi'] is not None else None
    for s, place in enumerate(cs['places']):
        for i, cand in enumerate(place):
            t, _ = cs['usages'][(s, i)]
            v = ev(cand['e'], t)
            variables = {k: t[k] for k in t if k in cs['vars'] or len(k) > 1 and k in cs['vars']}
            if cs['kind'] == 'num':
                assert isinstance(v, (int, Fr)), (cs['id8'], cs['vi'], cand['e'], t, type(v))
                try:
                    val = typed(Fr(v) / cs['scale'])
                except AssertionError:
                    raise AssertionError((cs['id8'], cs['vi'], cand['e'], t, v))
            else:
                val = tape(cs, cand, t)
            desc = '%s (%s) : %s' % (PREFIXE, cand['label'], val)
            out.append((s, i, variables, val, cand['m'], desc, t))
    return out


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------

def noms_variation(m, vi):
    noms = [x['name'] for x in (m.get('shared') or {}).get('variables', [])]
    noms += [x['name'] for x in (m['variations'][vi].get('variables') or []) if
             not x['name'].startswith('expression')]
    return noms


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    par_modele = {}
    for cs in CASES:
        par_modele.setdefault(cs['id8'], []).append(cs)
    bilan = {}
    for id8, css in par_modele.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        m = copy.deepcopy(m)
        nspecs = 0
        for cs in css:
            vis = [cs['vi']] if cs['vi'] is not None else list(range(len(m['variations'])))
            for vi in vis:
                v = m['variations'][vi]
                assert len(v['blanks']) == 1, (id8, vi)
                blank = v['blanks'][0]
                assert 'expectedErrors' not in blank, (id8, vi)
                blank['expectedErrors'] = erreurs_de(cs)
                noms = noms_variation(m, vi)
                for s, i, variables, val, msg, desc, t in specs_de(cs):
                    variables = {k: x for k, x in t.items() if k in noms}
                    m.setdefault('testSpecs', []).append(spec(vi, variables, val, msg, desc))
                    nspecs += 1
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        bilan[id8] = (sum(len(c['places']) for c in css) , nspecs)
    for id8, (ne, ns) in bilan.items():
        print(id8, ne, 'erreurs,', ns, 'specs')
    print(len(par_modele), 'modèles écrits dans', SORTIE)


main()
