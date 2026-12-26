"""Ajoute les erreurs prévues à 7 modèles publiés repris dans les séries du chapitre Lois à densité (Tle compl.).

Chantier series-tcomp-densite, lot densite-erreurs-tcomp (pistes validées par David). Source : l'instantané de
prod `scripts/questions/tcomp-series-densite-publies/` ; sortie : `scripts/questions/tcomp-series-densite-erreurs/`
(même dossier que l'autre partie du lot, ids disjoints).

Seuls changent : `expectedErrors` des cases traitées et les `testSpecs` (une spec `incorrect` par erreur et par
branche rencontrée, avec son message, ajoutée à la fin). Rien d'autre : contrôlé à la fin du script, face à la
source.

Chaque erreur est une chaîne de candidates : `{{if:condition|candidate|suite}}`, la dernière sans condition. Toutes
sont évaluées ici sur TOUS les tirages (énumération complète des variables et des conditions) : sur aucun tirage une
erreur ne vaut la bonne réponse ni une autre erreur de la même case, après l'arrondi demandé quand la case en a un.
Chaque gabarit de réponse est aussi relu (LaTeX résolu → nombre) et comparé à son expression de contrôle.

Seule exception à l'énumération : 2bf630e5 v0, six tirages de 11..99 (≈ 3·10¹² tirages). La bonne réponse et les
erreurs n'y dépendent que de (pt, nb) : le balayage parcourt les 35 couples (pt, nb) atteignables, et le nombre de
tirages qu'ils couvrent est compté exactement.

Usage : python3 docs/wip/questions/series-tcomp-densite-erreurs-p23.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tcomp-series-densite-publies'
SORTIE = 'scripts/questions/tcomp-series-densite-erreurs'


# ---------------------------------------------------------------------------------------------
# Écriture des erreurs : C = candidate (condition, gabarit de réponse, expression de contrôle, message, libellé)
# ---------------------------------------------------------------------------------------------

def C(cond, answer, py, message, label):
    return {'cond': cond, 'answer': answer, 'py': py, 'message': message, 'label': label}


def X(expr, message, label, fmt=''):
    """Candidate calculée, sans condition : `{{eval:expr}}`."""
    return C(None, '{{eval:' + expr + fmt + '}}', expr, message, label)


def G(cond, cand):
    """La même candidate, prise seulement si la condition est vraie."""
    return {**cand, 'cond': cond}


# ---------------------------------------------------------------------------------------------
# Messages (texte seul : ni `$`, ni exponentielle écrite en formule, ni décimal calculé)
# ---------------------------------------------------------------------------------------------

# c6b5894c — loi exponentielle : probabilités
M_EXP_COMPLEMENT_LEQ = ("Tu as calculé la probabilité que X dépasse t : P(X ⩽ t) vaut 1 moins l'exponentielle de"
                        " −λt.")
M_EXP_DENSITE = ("Tu as calculé la densité en t, pas une probabilité : P(X ⩽ t) est l'aire sous la densité entre 0"
                 " et t, soit 1 moins l'exponentielle de −λt.")
M_EXP_SIGNE_LEQ = "Il manque le signe moins dans l'exposant : P(X ⩽ t) vaut 1 moins l'exponentielle de −λt."
M_EXP_COMPLEMENT_GEQ = ("Tu as calculé la probabilité que X soit inférieur à t : fonctionner encore, c'est X ⩾ t, de"
                        " probabilité l'exponentielle de −λt.")
M_EXP_DENSITE_GEQ = ("Tu as calculé la densité en t, pas une probabilité : P(X ⩾ t) vaut l'exponentielle de −λt,"
                     " sans facteur λ.")
M_EXP_SIGNE_GEQ = ("Il manque le signe moins dans l'exposant : une probabilité ne dépasse pas 1, P(X ⩾ t) vaut"
                   " l'exponentielle de −λt.")
M_EXP_BORNES = ("On retranche P(X ⩽ s) à P(X ⩽ t), pas l'inverse : ton résultat a le mauvais signe.")
M_EXP_FT_SEUL = "Tu as calculé P(X ⩽ t) : retranche P(X ⩽ s), la probabilité que X soit avant s."
M_EXP_HORS = ("Tu as calculé la probabilité que X soit en dehors de l'intervalle : on veut s ⩽ X ⩽ t, sans passer"
              " au complémentaire.")

# 89e16891 — loi uniforme sur [a ; b] : probabilités
M_UNI_NON_DIVISE = ("Tu as donné la longueur de l'intervalle : divise-la par la longueur de [a ; b], b − a.")
M_UNI_BORNE_D = ("Tu as pris la borne d au lieu de la longueur d − c : la probabilité est la longueur de [c ; d]"
                 " divisée par celle de [a ; b].")
M_UNI_SUR_B = "Tu as divisé par la borne b : on divise par la longueur de [a ; b], soit b − a."
M_UNI_HORS = ('Tu as calculé la probabilité que X soit en dehors de [c ; d], pas dedans.')
M_UNI_FD = ("Tu as calculé P(X ⩽ d) : retranche la partie avant c, la probabilité est la longueur de [c ; d]"
            " divisée par celle de [a ; b].")
M_UNI_INVERSE = ('Tu as divisé dans le mauvais sens : une probabilité ne dépasse pas 1.')
M_UNI_FC = ('Tu as calculé P(X ⩽ c) : on veut c ⩽ X ⩽ d, la longueur de [c ; d] sur celle de [a ; b].')
M_UNI_DENSITE_INTERVALLE = ('Tu as donné la valeur de la densité : la probabilité est une aire, longueur fois hauteur.')
M_UNI_COMPLEMENT = ("Tu as calculé P(X ⩽ c) : on veut X ⩾ c, la longueur de [c ; b] divisée par celle de"
                    " [a ; b].")
M_UNI_A_C_NON_DIVISE = ("Tu as pris la longueur de [a ; c], sans diviser : on veut X ⩾ c, la longueur de [c ; b]"
                        " divisée par celle de [a ; b].")
M_UNI_DENSITE = ("Tu as donné la valeur de la densité : pour une loi à densité, la probabilité d'une valeur isolée"
                 " est nulle.")
M_UNI_PLUS_PETIT = ("Tu as calculé P(X ⩽ c) : pour une loi à densité, la probabilité d'une valeur isolée est"
                    " nulle.")
M_UNI_PLUS_GRAND = ("Tu as calculé P(X ⩾ c) : pour une loi à densité, la probabilité d'une valeur isolée est"
                    " nulle.")
M_UNI_UN_SUR_B = ("Tu as divisé 1 par b : de toute façon, pour une loi à densité, la probabilité d'une valeur"
                  " isolée est nulle.")
M_UNI_DISCRET = ("X n'est pas une loi uniforme discrète sur des entiers : pour une loi à densité, la probabilité"
                 " d'une valeur isolée est nulle.")

# 63ee5d66 — loi exponentielle : durée moyenne
M_MOY_LAMBDA = "λ est le paramètre de la loi : l'espérance est 1 divisé par λ."
M_MOY_MEDIANE = ("Tu as calculé la médiane, ln 2 divisé par λ : la durée moyenne est l'espérance, 1 divisé par λ.")
M_MOY_CARRE = "Tu as divisé par λ au carré : l'espérance est 1 divisé par λ."

# 88202a40 — absence de mémoire
M_MEM_OUBLI = ("La loi exponentielle est sans mémoire : sachant X > s, la probabilité de durer t de plus est P(X > t),"
               " pas P(X > s + t).")
M_MEM_COMPLEMENT = ("Tu as calculé la probabilité de tomber en panne pendant les t ans : on veut qu'il fonctionne"
                    " encore, P(X > t).")
M_MEM_S = ("Tu as calculé la probabilité de durer s ans : la probabilité cherchée porte sur les t ans de plus,"
           " c'est P(X > t).")
M_MEM_DENSITE = ("Tu as multiplié par λ, comme pour la densité : une probabilité de la forme P(X > t) vaut"
                 " l'exponentielle de −λt, sans facteur λ.")

# d9ac0141 — loi uniforme sur [0 ; b] : fonction de répartition
M_REP_HAUTEUR_OUBLIEE = ("Tu as pris la longueur du rectangle seule : son aire est la longueur c fois la hauteur"
                         " 1 divisé par b.")
M_REP_HAUTEUR = ("Tu as donné la hauteur du rectangle, la valeur de la densité : F(c) est l'aire du rectangle,"
                 " longueur fois hauteur.")
M_REP_INVERSE = "Tu as divisé b par c : F(c) est c divisé par b, une probabilité ne dépasse pas 1."
M_REP_COMPLEMENT = ("Tu as calculé P(X > c) : F(c) est P(X ⩽ c), l'aire à gauche de c.")
M_REP_FOIS_B = ("Tu as multiplié par b : la hauteur du rectangle est 1 divisé par b, F(c) est c divisé par b.")

# 441d7ed2 — loi uniforme : temps d'attente moyen
M_ATT_DEMI_LONGUEUR = ("Tu as pris la moitié de la longueur de l'intervalle : l'espérance est son milieu, a plus b"
                       " divisé par 2.")
M_ATT_INTEGRALE = ("Tu as intégré x sans diviser par la longueur b − a : l'espérance est l'intégrale de x fois la"
                   " densité, soit a plus b divisé par 2.")
M_ATT_B_DEMI = "Tu as oublié la borne a : l'espérance est le milieu de l'intervalle, a plus b divisé par 2."
M_ATT_DENSITE = ("Tu as donné la valeur de la densité : le temps moyen est l'espérance, le milieu de l'intervalle,"
                 " a plus b divisé par 2.")
M_ATT_SOMME = "Tu as oublié de diviser par 2 : l'espérance est le milieu de l'intervalle, a plus b divisé par 2."

# 2bf630e5 — simuler un échantillon de Bernoulli
M_BER_FREQUENCE = ("La fonction renvoie c, le nombre de 1 : elle ne divise pas par n, ce n'est pas une fréquence.")
M_BER_TOURS = ("c n'augmente pas à chaque tour : seulement quand random() renvoie un nombre inférieur à p.")
M_BER_ECHECS = ("Tu as compté les nombres supérieurs à p : c augmente quand random() renvoie un nombre inférieur"
                " à p.")
M_BER_NP = ("Tu as calculé n fois p, le nombre moyen de 1 : la fonction compte les 1 de cet échantillon-là.")
M_BER_DECIMAUX = ("Compare les décimaux chiffre à chiffre : 0,42 est plus petit que 0,5, même si 42 est plus grand"
                  " que 5.")


# ---------------------------------------------------------------------------------------------
# Erreurs : (id8, variation, case) → nature des valeurs, bonne réponse (contrôle), [chaînes de candidates]
#   nature : 'exacte' (rationnels), 'reelle' (exponentielles, ln : comparées à 1e-9), 'a3' (arrondies au millième)
# ---------------------------------------------------------------------------------------------

D = ';d'
A3 = ';a3'
EXP_X = 'e^{-{{eval:k*t/10;d}} }'     # exponentielle de −λt, écrite comme la bonne réponse (espace : un
#                                       `}}}` dans un {{if}} fermerait l'accolade de l'exposant)
EXP_S = 'e^{-{{eval:k*s/10;d}} }'

ERREURS = {
    # P(X ⩽ t) = 1 − e^{−λt}, λ = k/10 : e^{−λt}, λe^{−λt}, 1 − e^{λt}. Distinctes : λ ≠ 1 ; 1 − e^{λt} < 0 ; et
    # 1 − e^{−x} = λe^{−x} donnerait x = ln(1 + λ), irrationnel (balayage numérique en plus).
    ('c6b5894c', 0, 0): ('reelle', '1-exp(-k*t/10)', [
        [C(None, EXP_X, 'exp(-k*t/10)', M_EXP_COMPLEMENT_LEQ, 'P(X ⩾ t)')],
        [C(None, '{{eval:k/10;d}}' + EXP_X, 'k/10*exp(-k*t/10)', M_EXP_DENSITE, 'Densité')],
        [C(None, '1-e^{ {{eval:k*t/10;d}} }', '1-exp(k*t/10)', M_EXP_SIGNE_LEQ, 'Signe de l\'exposant')],
    ]),
    # P(X ⩾ t) ≈ e^{−λt}, au millième : erreurs arrondies au millième elles aussi.
    ('c6b5894c', 1, 0): ('a3', 'round(1000*exp(-k*t/10))/1000', [
        [X('round(1000*(1-exp(-k*t/10)))/1000', M_EXP_COMPLEMENT_GEQ, 'P(X ⩽ t)', A3)],
        [X('round(100*k*exp(-k*t/10))/1000', M_EXP_DENSITE_GEQ, 'Densité', A3)],
        [X('round(1000*exp(k*t/10))/1000', M_EXP_SIGNE_GEQ, 'Signe de l\'exposant', A3)],
    ]),
    # P(s ⩽ X ⩽ t) = e^{−λs} − e^{−λt} > 0 : opposé, 1 − e^{−λt}, 1 − e^{−λs} + e^{−λt} (Lindemann–Weierstrass :
    # aucune égalité possible entre ces combinaisons d'exponentielles de rationnels distincts).
    ('c6b5894c', 2, 0): ('reelle', 'exp(-k*s/10)-exp(-k*t/10)', [
        [C(None, EXP_X + '-' + EXP_S, 'exp(-k*t/10)-exp(-k*s/10)', M_EXP_BORNES, 'Bornes échangées')],
        [C(None, '1-' + EXP_X, '1-exp(-k*t/10)', M_EXP_FT_SEUL, 'F(t) seul')],
        [C(None, '1-' + EXP_S + '+' + EXP_X, '1-exp(-k*s/10)+exp(-k*t/10)', M_EXP_HORS, 'Complémentaire')],
    ]),
    # (d − c)/(b − a) : d − c ; d/(b − a), sinon (d − a)/(b − a) quand d/(b − a) = d − c (a ≠ 0 seulement) ;
    # (d − c)/b si a ≠ 0 (sinon c'est la bonne réponse), sinon (b − a)/(d − c) sauf s'il vaut d − c, sinon
    # 1 − (d − c)/(b − a) sauf s'il vaut d/(b − a), sinon c/(b − a) sauf s'il vaut la bonne réponse,
    # sinon 1/(b − a) (seul tirage : [0 ; 9], [3 ; 6]). Gardes rejouées au balayage.
    ('89e16891', 0, 0): ('exacte', '(d-c)/(b-a)', [
        [X('d-c', M_UNI_NON_DIVISE, 'Non divisé')],
        [G('d!=(d-c)*(b-a)', X('d/(b-a)', M_UNI_BORNE_D, 'd au lieu de d − c')),
         X('(d-a)/(b-a)', M_UNI_FD, 'P(X ⩽ d)')],
        [G('a!=0', X('(d-c)/b', M_UNI_SUR_B, 'Divisé par b')),
         G('(d-c)^2!=b-a', X('(b-a)/(d-c)', M_UNI_INVERSE, 'Quotient inversé')),
         G('2*d-c!=b', X('1-(d-c)/(b-a)', M_UNI_HORS, 'Complémentaire')),
         G('d!=2*c', X('c/(b-a)', M_UNI_FC, 'P(X ⩽ c)')),
         X('1/(b-a)', M_UNI_DENSITE_INTERVALLE, 'Densité')],
    ]),
    # (b − c)/(b − a), 2c ≠ a + b : complémentaire ; b − c ; (b − c)/b si a ≠ 0 et s'il ne vaut pas le
    # complémentaire, sinon c − a (longueur de [a ; c] non divisée : entier, ≠ b − c par la condition).
    ('89e16891', 1, 0): ('exacte', '(b-c)/(b-a)', [
        [X('(c-a)/(b-a)', M_UNI_COMPLEMENT, 'Complémentaire')],
        [X('b-c', M_UNI_NON_DIVISE, 'Non divisé')],
        [G('a!=0 && (b-c)*(b-a)!=b*(c-a)', X('(b-c)/b', M_UNI_SUR_B, 'Divisé par b')),
         X('c-a', M_UNI_A_C_NON_DIVISE, 'Longueur de [a ; c]')],
    ]),
    # P(X = c) = 0 : densité 1/(b − a) ; P(X ⩽ c), ou P(X ⩾ c) si c − a = 1 ; 1/b si différent des deux autres,
    # sinon 1/(b − a + 1) (lecture discrète : ≠ 1/(b − a), et ≠ (c − a)/(b − a), (b − c)/(b − a) car ≥ 1/(b − a)).
    ('89e16891', 2, 0): ('exacte', '0', [
        [X('1/(b-a)', M_UNI_DENSITE, 'Densité')],
        [G('c-a!=1', X('(c-a)/(b-a)', M_UNI_PLUS_PETIT, 'P(X ⩽ c)')),
         X('(b-c)/(b-a)', M_UNI_PLUS_GRAND, 'P(X ⩾ c)')],
        [G('a!=0 && b-a!=b*(c-a) && b-a!=b*(b-c)', X('1/b', M_UNI_UN_SUR_B, '1/b')),
         X('1/(b-a+1)', M_UNI_DISCRET, 'Lecture discrète')],
    ]),
    # E(X) = 1/λ = 100/k : λ, ln 2/λ (médiane, valeur exacte comme la bonne réponse : 100/k écrit en décimal),
    # 1/λ². λ = 1/λ et 1/λ² = 1/λ demanderaient k = 100.
    ('63ee5d66', 0, 0): ('reelle', '100/k', [
        [X('k/100', M_MOY_LAMBDA, 'λ', D)],
        [C(None, '{{eval:100/k;d}}\\ln(2)', '100/k*log(2)', M_MOY_MEDIANE, 'Médiane')],
        [X('10000/k^2', M_MOY_CARRE, '1/λ²')],
    ]),
    # P_{X>s}(X > s + t) = e^{−λt} : e^{−λ(s + t)}, 1 − e^{−λt}, e^{−λs} si s ≠ t, sinon λe^{−λt}.
    ('88202a40', 0, 0): ('reelle', 'exp(-k*t/10)', [
        [C(None, 'e^{-{{eval:k*(s+t)/10;d}} }', 'exp(-k*(s+t)/10)', M_MEM_OUBLI, 'Sans mémoire oublié')],
        [C(None, '1-' + EXP_X, '1-exp(-k*t/10)', M_MEM_COMPLEMENT, 'Complémentaire')],
        [C('s!=t', EXP_S, 'exp(-k*s/10)', M_MEM_S, 'P(X > s)'),
         C(None, '{{eval:k/10;d}}' + EXP_X, 'k/10*exp(-k*t/10)', M_MEM_DENSITE, 'Densité')],
    ]),
    # F(c) = c/b : c ; 1/b si c ≠ 1, sinon b/c ; 1 − c/b si 2c ≠ b et c ≠ b − 1 (sinon il vaut c/b ou 1/b),
    # sinon c·b.
    ('d9ac0141', 0, 0): ('exacte', 'c/b', [
        [X('c', M_REP_HAUTEUR_OUBLIEE, 'Hauteur oubliée')],
        [G('c!=1', X('1/b', M_REP_HAUTEUR, 'Hauteur')),
         X('b/c', M_REP_INVERSE, 'b/c')],
        [G('2*c!=b && c!=b-1', X('1-c/b', M_REP_COMPLEMENT, 'P(X > c)')),
         X('c*b', M_REP_FOIS_B, 'Multiplié par b')],
    ]),
    # (a + b)/2 : (b − a)/2 si a ≠ 0, sinon (b² − a²)/2 ; b/2 si a ≠ 0, sinon 1/(b − a) ; a + b.
    ('441d7ed2', 0, 0): ('exacte', '(a+b)/2', [
        [G('a!=0', X('(b-a)/2', M_ATT_DEMI_LONGUEUR, 'Demi-longueur')),
         X('(b^2-a^2)/2', M_ATT_INTEGRALE, 'Intégrale de x')],
        [G('a!=0', X('b/2', M_ATT_B_DEMI, 'a oublié')),
         X('1/(b-a)', M_ATT_DENSITE, 'Densité')],
        [X('a+b', M_ATT_SOMME, 'Non divisé par 2')],
    ]),
    # Nombre de random() < p parmi six (nb de 1 à 5, les r jamais multiples de 10, donc jamais égaux à p : « ⩽ au
    # lieu de < » ne change jamais la réponse, piste écartée) : fréquence nb/6 ; 6 (compté à chaque tour) ;
    # échecs 6 − nb si nb ≠ 3, sinon n·p si pt ≠ 5, sinon 0 (décimaux comparés comme des entiers : 0,r > 0,pt).
    ('2bf630e5', 0, 0): ('exacte', 'nb', [
        [X('nb/6', M_BER_FREQUENCE, 'Fréquence')],
        [X('6', M_BER_TOURS, 'Chaque tour')],
        [G('nb!=3', X('6-nb', M_BER_ECHECS, 'Échecs')),
         G('pt!=5', X('6*pt/10', M_BER_NP, 'n × p', D)),
         X('0', M_BER_DECIMAUX, 'Décimaux comparés comme des entiers')],
    ]),
}


# ---------------------------------------------------------------------------------------------
# Évaluation (même syntaxe que le moteur pour ce qui sert ici)
# ---------------------------------------------------------------------------------------------

def _round(x):
    return math.floor(float(x) + 0.5)  # Math.round du moteur : demi vers le haut


def _mod(a, b):
    return a % b


FONCTIONS = {'exp': lambda x: math.exp(float(x)), 'log': lambda x: math.log(float(x)), 'abs': abs,
             'floor': lambda x: math.floor(float(x)), 'round': _round, 'mod': _mod, 'min': min, 'max': max}


def _py(expr):
    expr = expr.replace('^', '**').replace('&&', ' and ').replace('||', ' or ')
    return re.sub(r'(?<![\w.])(\d+)(?![\w.])', r'F(\1)', expr)  # calcul exact sur les entiers


def valeur(expr, env):
    v = eval(_py(expr), {'__builtins__': {}, 'F': Fraction, **FONCTIONS}, dict(env))
    return Fraction(v) if isinstance(v, int) else v


def _fermante(s, i):
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separe(corps):
    parts, prof, cur, i = [], 0, '', 0
    while i < len(corps):
        if corps.startswith('{{', i):
            prof += 1
            cur += '{{'
            i += 2
        elif corps.startswith('}}', i):
            prof -= 1
            cur += '}}'
            i += 2
        elif corps.startswith('||', i):
            cur += '||'
            i += 2
        elif corps[i] == '|' and prof == 0:
            parts.append(cur)
            cur = ''
            i += 1
        else:
            cur += corps[i]
            i += 1
    parts.append(cur)
    return parts


def _decimal(v, n_min=0):
    """Écriture décimale française d'un rationnel décimal (`;d`)."""
    v = Fraction(v)
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    assert d == 1, ('pas décimal', v)
    s = ('%.12f' % float(abs(v))).rstrip('0').rstrip('.')
    return ('-' if v < 0 else '') + s.replace('.', ',')


def _format(v, fmt):
    if fmt == 'd':
        return _decimal(v)
    if fmt == 'a3':
        n = _round(Fraction(v) * 1000 if not isinstance(v, float) else v * 1000)
        signe = '-' if n < 0 else ''
        n = abs(n)
        return f'{signe}{n // 1000},{n % 1000:03d}'
    assert fmt == '', fmt
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = '-' if v < 0 else ''
    return f'{s}\\frac{{{abs(v.numerator)}}}{{{v.denominator}}}'


def resout(t, env):
    """Gabarit → LaTeX résolu ({{if}}, {{eval}}, {{var}})."""
    out, i = '', 0
    while i < len(t):
        if t.startswith('{{', i):
            j = _fermante(t, i)
            corps = t[i + 2:j - 2]
            if corps.startswith('if:'):
                p = _separe(corps[3:])
                out += resout(p[1] if valeur(p[0], env) else (p[2] if len(p) > 2 else ''), env)
            elif corps.startswith('eval:'):
                expr, _, fmt = corps[5:].partition(';')
                out += _format(valeur(expr, env), fmt)
            else:
                out += _format(env[corps.strip()], '')
            i = j
        else:
            out += t[i]
            i += 1
    return out


def lit_latex(s):
    """LaTeX résolu (formes de ce script seulement) → nombre, pour relire chaque gabarit."""
    s = s.replace(' ', '').replace('{,}', '.').replace(',', '.')
    while '\\frac' in s:
        s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'e\^\{([^{}]*)\}', r'E(\1)', s)
    s = s.replace('\\ln(', 'L(')
    s = re.sub(r'(\d|\))(E|L|\()', r'\1*\2', s)
    return eval(s, {'__builtins__': {}, 'E': math.exp, 'L': math.log})


# ---------------------------------------------------------------------------------------------
# Tirages : énumération complète des variables d'une variation
# ---------------------------------------------------------------------------------------------

def tirages(variation):
    variables = variation.get('variables') or []
    conditions = variation.get('conditions') or []

    def domaine(e, env):
        if e.startswith('eval:'):
            return None
        e = resout(e, env)
        if '..' in e:
            lo, hi = e.split('..')
            return list(range(int(lo), int(hi) + 1))
        return [int(x) for x in e.split('|')]

    def rec(i, env):
        if i == len(variables):
            if all(valeur(c, env) for c in conditions):
                yield dict(env)
            return
        v = variables[i]
        dom = domaine(v['expression'], env)
        if dom is None:
            yield from rec(i + 1, {**env, v['name']: valeur(v['expression'][5:], env)})
            return
        for x in dom:
            yield from rec(i + 1, {**env, v['name']: Fraction(x)})

    return rec(0, {})


def tirages_bernoulli(variation):
    """2bf630e5 v0 : les couples (pt, nb) atteignables, avec le nombre exact de tirages de chacun."""
    noms = [v['name'] for v in variation['variables']]
    assert noms == ['pt', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'nb'], noms
    r_ok = [r for r in range(11, 100) if r % 10 != 0]
    for pt in range(2, 9):
        bas = sum(1 for r in r_ok if r < 10 * pt)
        haut = len(r_ok) - bas
        for nb in range(1, 6):
            n = math.comb(6, nb) * bas ** nb * haut ** (6 - nb)
            if n:
                # un tirage témoin, pour la spec : nb valeurs sous 10·pt puis 6 − nb au-dessus
                rs = [11] * nb + [99] * (6 - nb)
                env = {'pt': Fraction(pt), **{f'r{i + 1}': Fraction(r) for i, r in enumerate(rs)}}
                env['nb'] = valeur(variation['variables'][-1]['expression'][5:], env)
                assert env['nb'] == nb
                assert all(valeur(c, env) for c in variation['conditions'])
                yield env, n


# ---------------------------------------------------------------------------------------------
# Construction des erreurs et balayage
# ---------------------------------------------------------------------------------------------

def gabarit(chaine, cle):
    def morceau(x):
        # une accolade d'exposant collée au `}}` d'un {{if}} serait lue comme sa fermeture : `} }}`
        return x + ' ' if len(chaine) > 1 and x.endswith('}') and not x.endswith('}}') else x

    out = morceau(chaine[-1][cle])
    assert chaine[-1]['cond'] is None
    for c in reversed(chaine[:-1]):
        assert c['cond'] and '||' not in c['cond'], c
        out = '{{if:' + c['cond'] + '|' + morceau(c[cle]) + '|' + out + '}}'
    return out


def choisie(chaine, env):
    for c in chaine:
        if c['cond'] is None or valeur(c['cond'], env):
            return c
    raise AssertionError


def compare(nature, x):
    if nature == 'reelle':
        return round(float(x), 9)
    if nature == 'a3':
        return Fraction(_round(float(x) * 1000), 1000)
    return Fraction(x)


def balaye(id8, vi, ci, variation, nature, juste, chaines):
    bonne = variation['blanks'][ci]['expectedAnswer']
    vus = {}
    n = 0
    source = tirages_bernoulli(variation) if id8 == '2bf630e5' else ((e, 1) for e in tirages(variation))
    for env, poids in source:
        n += poids
        j = valeur(juste, env)
        assert abs(lit_latex(resout(bonne, env)) - float(j)) < 1e-9, (id8, vi, bonne, env)
        vals = [compare(nature, j)]
        for k, ch in enumerate(chaines):
            c = choisie(ch, env)
            x = valeur(c['py'], env)
            lu = lit_latex(resout(c['answer'], env))
            assert abs(lu - float(x)) < 1e-9, (id8, vi, c['label'], env, lu, x)
            # le gabarit complet (avec ses {{if}}) donne la même chose que la candidate choisie
            assert resout(gabarit(ch, 'answer'), env).strip() == resout(c['answer'], env).strip()
            assert resout(gabarit(ch, 'message'), env) == c['message']
            vals.append(compare(nature, x))
            vus.setdefault((k, c['label']), env)
        for i, i2 in itertools.combinations(range(len(vals)), 2):
            assert vals[i] != vals[i2], (id8, vi, ci, 'bonne' if i == 0 else chaines[i - 1], i2,
                                        {k: str(v) for k, v in env.items()}, vals)
    return n, vus


# ---------------------------------------------------------------------------------------------
# Specs : une par (erreur, branche rencontrée), sur le premier tirage qui la prend
# ---------------------------------------------------------------------------------------------

def variables_spec(variation, env):
    """Variables à fixer : celles tirées dans une plage (pas les calculées)."""
    out = {}
    for v in variation.get('variables') or []:
        e = v['expression']
        if e.startswith('eval:') or ('..' not in e and '|' not in e):
            continue
        out[v['name']] = str(env[v['name']])
    return out


def specs(id8, vi, ci, variation, chaines, vus):
    out = []
    for (k, label), env in sorted(vus.items(), key=lambda x: x[0][0]):
        c = next(c for c in chaines[k] if c['label'] == label)
        reponses = [resout(b['expectedAnswer'], env) for b in variation['blanks']]
        reponses[ci] = resout(c['answer'], env)
        out.append({'description': 'Erreur prévue : ' + c['message'], 'variationIndex': vi,
                    'variables': variables_spec(variation, env), 'answers': reponses,
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': c['message']}})
    return out


# ---------------------------------------------------------------------------------------------
# Contrôle : rien d'autre ne change que les expectedErrors ajoutées et les specs ajoutées à la fin
# ---------------------------------------------------------------------------------------------

def controle(source, sortie, id8, cases):
    s = copy.deepcopy(sortie)
    for vi, ci in cases:
        assert not source['variations'][vi]['blanks'][ci].get('expectedErrors'), (id8, vi, ci)
        del s['variations'][vi]['blanks'][ci]['expectedErrors']
    n = len(source.get('testSpecs', []))
    assert s['testSpecs'][:n] == source.get('testSpecs', []), id8
    assert all(t['expected']['status'] == 'incorrect' and t['expected']['expectedErrorMessage']
               for t in s['testSpecs'][n:]), id8
    s['testSpecs'] = s['testSpecs'][:n]
    if 'testSpecs' not in source:
        del s['testSpecs']
    assert s == source, f'{id8} : autre chose a changé'


def main():
    os.makedirs(SORTIE, exist_ok=True)
    ids = sorted({k[0] for k in ERREURS}, key=[k[0] for k in ERREURS].index)
    for id8 in ids:
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            source = json.load(f)
        m = copy.deepcopy(source)
        ajout = []
        cases = []
        for (mid, vi, ci), (nature, juste, chaines) in ERREURS.items():
            if mid != id8:
                continue
            variation = m['variations'][vi]
            n, vus = balaye(id8, vi, ci, variation, nature, juste, chaines)
            erreurs = []
            for ch in chaines:
                e = {'answer': gabarit(ch, 'answer'), 'message': gabarit(ch, 'message'),
                     'label': ' / '.join(c['label'] for c in ch)}
                if len(e['label']) > 80:
                    e['label'] = ch[0]['label'] + ' (ou une autre, selon le tirage)'
                assert len(e['answer']) <= 500 and len(e['message']) <= 500, (id8, vi, ci, e)
                erreurs.append(e)
            variation['blanks'][ci]['expectedErrors'] = erreurs
            ajout += specs(id8, vi, ci, variation, chaines, vus)
            cases.append((vi, ci))
            print(f'{id8} v{vi} case {ci + 1} : {len(chaines)} erreurs, {n} tirages, {len(vus)} branches rejouées')
        m['testSpecs'] = m.get('testSpecs', []) + ajout
        controle(source, m, id8, cases)
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print(len(ids), 'modèles écrits dans', SORTIE, '— contrôle face à la source : vert')


if __name__ == '__main__':
    main()
