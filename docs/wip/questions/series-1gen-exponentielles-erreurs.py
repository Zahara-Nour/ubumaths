"""Ajoute les erreurs prévues (et leurs specs) à 8 modèles publiés repris dans les séries du chapitre
« Fonctions exponentielles » de 1re générale (chantier series-1gen-exponentielles), exportés dans
scripts/questions/1gen-series-exponentielles-erreurs/.

Liste validée par David (phase 0 « Erreurs prévues des modèles publiés », journal
docs/wip/series-1gen-exponentielles-progress.md). Seules les cases listées changent : rien d'autre ne
change dans les modèles, ni énoncés, ni variables, ni conditions, ni corrections (les tirages déjà vus
restent les mêmes).

Le juge compare la VALEUR (à la précision de la case : arrondi, ou tolérance des lectures graphiques).
Une erreur qui peut valoir la bonne réponse (ou tomber dans sa tolérance), ou valoir une erreur écrite
avant elle, sur un tirage est écrite `{{if:condition|erreur|repli}}` : le repli est une erreur de la
case toujours valable (« doublon inerte » : la première écrite l'emporte, son message est donné). Les
gardes sont listées dans GARDES plus bas. Vérifié sur TOUS les tirages par le script
verifier-erreurs.py du scratchpad de la session (il importe ce fichier : `resoudre`, `LOT`).

Idempotent : les `expectedErrors` des cases listées sont réécrites, les specs « Erreur prévue : » des
variations traitées sont remplacées ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-1gen-exponentielles-erreurs.py scripts/questions/1gen-series-exponentielles-erreurs
"""
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

PREFIXE = 'Erreur prévue : '


# --- Résolution d'un gabarit (variables, {{eval:…}}, {{if:…}}) en Python --------------------------------
# Sert aux réponses des specs et au script de vérification ; le moteur fait foi (question:specs).

def jsround(x):
    return math.floor(x + 0.5)


def py(expr):
    """Expression du moteur → expression Python"""
    t = expr.replace('^', '**').replace('ln(', 'log(')
    t = re.sub(r'\bround\(', 'jsround(', t)
    return t


ENV = {'log': math.log, 'floor': math.floor, 'sqrt': math.sqrt, 'jsround': jsround, 'abs': abs}


def valeur(expr, V):
    return eval(py(expr), dict(ENV), dict(V))


def groupe(entier):
    t = str(entier)
    morceaux = []
    while len(t) > 3:
        morceaux.insert(0, t[-3:])
        t = t[:-3]
    morceaux.insert(0, t)
    return '\\,'.join(morceaux)


def nb(x, chiffres=None):
    """Nombre en LaTeX : virgule `{,}` ; `chiffres` = exactement N décimales (format `;aN`)"""
    if chiffres is not None:
        x = Fr(jsround(Fr(repr(float(x))) * 10 ** chiffres), 10 ** chiffres)
    else:
        x = Fr(repr(round(float(x), 10))) if not isinstance(x, Fr) else x
    signe = '-' if x < 0 else ''
    x = abs(x)
    ent = x.numerator // x.denominator
    reste = x - ent
    if chiffres:
        dec = str(int(reste * 10 ** chiffres)).rjust(chiffres, '0')
        return f'{signe}{groupe(ent)}{{,}}{dec}'
    if reste == 0:
        return signe + groupe(ent)
    dec = f'{float(reste):.10f}'.rstrip('0')[2:]
    return f'{signe}{groupe(ent)}{{,}}{dec}'


def accolade_fermante(t, i):
    """Indice juste après le `}}` qui ferme le `{{` ouvert en i"""
    prof = 0
    k = i
    while k < len(t):
        if t[k] == '{':
            prof += 1
        elif t[k] == '}':
            prof -= 1
            if prof == 0:
                return k + 1
        k += 1
    raise ValueError('accolades : ' + t)


def decoupe(inner):
    parts, prof, cur = [], 0, ''
    for c in inner:
        if c == '{':
            prof += 1
        if c == '}':
            prof -= 1
        if c == '|' and prof == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += c
    parts.append(cur)
    return parts


def condition(cond, V):
    c = cond.replace('!=', ' != ').replace('<>', '!=')
    return bool(eval(py(c), dict(ENV), dict(V)))


def resoudre(t, V):
    """Gabarit → LaTeX, sur le tirage V"""
    out = ''
    i = 0
    while i < len(t):
        if t.startswith('{{', i) and not t.startswith('{{{', i):
            fin = accolade_fermante(t, i)
            inner = t[i + 2:fin - 2]
            if inner.startswith('if:'):
                parts = decoupe(inner[3:])
                out += resoudre(parts[1] if condition(parts[0], V) else (parts[2] if len(parts) > 2 else ''), V)
            elif inner.startswith('eval:'):
                corps = inner[5:]
                fmt = None
                if ';' in corps:
                    corps, fmt = corps.rsplit(';', 1)
                v = valeur(corps, V)
                if fmt and fmt.startswith('a'):
                    out += nb(v, int(fmt[1:]))
                else:
                    out += nb(v)
            else:
                out += nb(V[inner]) if isinstance(V[inner], (int, float)) else str(V[inner])
            i = fin
        else:
            out += t[i]
            i += 1
    return out


def tirage(variables, base):
    """Variables de la spec : `base` + variables calculées (`eval:`), dans l'ordre du modèle"""
    V = {}
    for var in variables:
        nom, ex = var['name'], var['expression']
        if ex.startswith('eval:'):
            V[nom] = valeur(ex[5:], V)
        else:
            V[nom] = base[nom]
    return V


def texte_variable(v):
    if isinstance(v, float) and v == int(v):
        v = int(v)
    return str(v)


# --- Erreurs ---------------------------------------------------------------------------------------

def e(answer, message, label, base, desc, autres=()):
    """Erreur prévue + sa spec, sur le tirage `base` (variables tirées) ; `autres` : specs de plus
    [(tirage, description)], pour une autre branche d'un `{{if}}`"""
    return {'answer': answer, 'message': message, 'label': label, 'specs': [(base, desc), *autres]}


def si(cond, oui, repli):
    return f'{{{{if:{cond}|{oui}|{repli}}}}}'


def ev(expr):
    return f'{{{{eval:{expr}}}}}'


def ar(expr, n):
    """Arrondi à n décimales, écrit avec n décimales (comme la bonne réponse de la case)"""
    return f'{{{{eval:round({10 ** n}*({expr}))/{10 ** n};a{n}}}}}'


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- e4e65a69 : calculer a^x (exposant non entier) -------------------------------------------------------
M_E4_PROD = "Tu as multiplié la base par l'exposant : une puissance n'est pas un produit, calcule-la avec la touche de puissance."
M_E4_ECH = "Tu as échangé la base et l'exposant : dans $f$, la variable est en exposant."
M_E4_ENT = ("Tu as gardé seulement la partie entière de l'exposant : il n'est pas entier, calcule la puissance"
            " avec la touche de puissance.")
M_E4_SIMPLE = ("Tu as calculé des intérêts simples : à intérêts composés, remplace $x$ dans $V(x)$ et calcule la"
               " puissance à la calculatrice.")
M_E4_ANS = "Tu as gardé seulement les années entières : remplace $x$ par sa valeur, fraction d'année comprise, dans $V(x)$."
M_E4_INT = "Tu as donné les intérêts seuls : on demande la valeur du placement, capital compris."
M_E4_DV = "Tu as compté seulement les demi-vies entières : remplace $x$ par sa valeur dans $N(x)$."
M_E4_DES = "Tu as donné le nombre de noyaux désintégrés : on demande le nombre de noyaux qui restent."
M_E4_DIV = ("Tu as divisé par $2x$ : à chaque demi-vie, le nombre de noyaux est multiplié par $0{,}5$, c'est une"
            " puissance.")
B_E41 = {'a': 2, 'x': 1.5}
B_E42 = {'c': 1000, 't': 2, 'x': 2.5}
B_E43 = {'n': 1000, 'x': 1.5}
LOT['e4e65a69'] = [
    (0, 0, [e(ar('a*x', 2), M_E4_PROD, 'Produit au lieu de puissance', B_E41, 'a × x'),
            e(si('a != x', ar('x^a', 2), ar('a*x', 2)), M_E4_ECH, 'Base et exposant échangés', B_E41, 'x^a'),
            e(si('a*x != a^(floor(x))', ar('a^(floor(x))', 2), ar('a*x', 2)), M_E4_ENT, 'Exposant entier', B_E41,
              'a^⌊x⌋')]),
    (1, 0, [e(ar('c*(1+x*t/100)', 2), M_E4_SIMPLE, 'Intérêts simples', B_E42, 'intérêts simples'),
            e(ar('c*(1+t/100)^(floor(x))', 2), M_E4_ANS, 'Années entières', B_E42, 'années entières'),
            e(ar('c*(1+t/100)^x-c', 2), M_E4_INT, 'Intérêts seuls', B_E42, 'intérêts seuls')]),
    (2, 0, [e(ev('round(n*0.5^(floor(x)))'), M_E4_DV, 'Demi-vies entières', B_E43, 'demi-vies entières'),
            e(ev('round(n-n*0.5^x)'), M_E4_DES, 'Noyaux désintégrés', B_E43, 'noyaux désintégrés'),
            e(si('x != 0.5', ev('round(n/(2*x))'), ev('round(n*0.5^(floor(x)))')), M_E4_DIV, 'Division par 2x',
              B_E43, 'n ÷ (2x)')]),
]

# --- 60971c9a : une seule puissance -------------------------------------------------------------------
M_60_P_PROD = "Tu as multiplié les exposants : pour un produit de puissances de même base, on ajoute les exposants."
M_60_P_DIFF = "Tu as soustrait les exposants : pour un produit de puissances de même base, on les ajoute."
M_60_P_BASE = ("Tu as multiplié les bases : pour un produit de puissances de même base, la base reste la même et on"
               " ajoute les exposants.")
M_60_Q_DIV = "Tu as divisé les exposants : pour un quotient de puissances de même base, on soustrait les exposants."
M_60_Q_SOM = "Tu as ajouté les exposants : pour un quotient de puissances de même base, on les soustrait."
M_60_Q_BASE = "Tu as divisé les bases : la base reste la même, et on soustrait les exposants."
M_60_E_SOM = "Tu as ajouté les exposants : pour la puissance d'une puissance, on multiplie les exposants."
M_60_E_PUI = ("Tu as élevé l'exposant à la puissance : pour la puissance d'une puissance, on multiplie les"
              " exposants.")
M_60_E_BASE = ("Tu as multiplié la base par l'exposant extérieur : la base reste la même, et on multiplie les"
               " exposants.")
M_60_M_EXP = "Tu as ajouté les exposants : les deux puissances ont le même exposant, on le garde et on multiplie les nombres."
M_60_M_SOM = "Tu as additionné les nombres : pour un produit de puissances de même exposant, on multiplie les nombres."
M_60_M_CAR = "Tu as multiplié les exposants : les deux puissances ont le même exposant, on le garde et on multiplie les nombres."
B_601 = {'a': 2, 'm': 1.5, 'p': 2}
B_602 = {'a': 3, 'm': 3, 'p': 1}
B_603 = {'a': 3, 'm': 2.5, 'k': 2}
B_604 = {'a': 2, 'b': 3, 'm': 1.5}
E_60_E_SOM = '{{a}}^{ {{eval:m+k;d}} }'
E_60_M_EXP = '{{eval:a*b;d}}^{ {{eval:2*m;d}} }'
LOT['60971c9a'] = [
    (0, 0, [e('{{a}}^{ {{eval:m*p;d}} }', M_60_P_PROD, 'Exposants multipliés', B_601, 'a^(m × p)'),
            e('{{a}}^{ {{eval:m-p;d}} }', M_60_P_DIFF, 'Exposants soustraits', B_601, 'a^(m − p)'),
            e('{{eval:a^2;d}}^{ {{eval:m+p;d}} }', M_60_P_BASE, 'Bases multipliées', B_601, '(a²)^(m + p)')]),
    (1, 0, [e('{{a}}^{\\frac{ {{m}} }{ {{p}} }}', M_60_Q_DIV, 'Exposants divisés', B_602, 'a^(m ÷ p)'),
            e('{{a}}^{ {{eval:m+p;d}} }', M_60_Q_SOM, 'Exposants ajoutés', B_602, 'a^(m + p)'),
            e('1^{ {{eval:m-p;d}} }', M_60_Q_BASE, 'Bases divisées', B_602, '1^(m − p)')]),
    (2, 0, [e(E_60_E_SOM, M_60_E_SOM, 'Exposants ajoutés', B_603, 'a^(m + k)'),
            e('{{a}}^{ {{eval:m^k;d}} }', M_60_E_PUI, "Puissance de l'exposant", B_603, 'a^(m^k)'),
            e(si('k*a != a^k and k^m != a^k', '{{eval:k*a;d}}^{ {{m}} }', E_60_E_SOM), M_60_E_BASE,
              'Base multipliée', B_603, '(k × a)^m')]),
    (3, 0, [e(E_60_M_EXP, M_60_M_EXP, 'Exposants ajoutés', B_604, '(a × b)^(2m)'),
            e(si('a+b != a*b', '{{eval:a+b;d}}^{ {{m}} }', E_60_M_EXP), M_60_M_SOM, 'Nombres additionnés', B_604,
              '(a + b)^m'),
            e('{{eval:a*b;d}}^{ {{eval:m^2;d}} }', M_60_M_CAR, 'Exposants multipliés', B_604, '(a × b)^(m²)')]),
]

# --- 3a8ef5f7 : exposant 1/n ---------------------------------------------------------------------------
M_3A_PUI = "Tu as élevé à la puissance ${{n}}$ : cherche au contraire le nombre positif dont la puissance ${{n}}$-ième vaut ${{b}}$."
M_3A_DIV = "Tu as divisé par ${{n}}$ : cherche le nombre positif dont la puissance ${{n}}$-ième vaut ${{b}}$."
M_3A_RAC = ("Tu as pris la racine carrée : ici, cherche le nombre positif dont la puissance ${{n}}$-ième, et non le"
            " carré, vaut ${{b}}$.")
M_3A_3_PUI = ("Tu as oublié l'exposant $\\frac{1}{ {{n}} }$ : on multiplie les exposants, et"
              " $\\frac{1}{ {{n}} }\\times{{n}}=1$.")
M_3A_3_UN = "Tu as donné l'exposant : il vaut $1$, et un nombre à la puissance $1$ est ce nombre lui-même."
M_3A_3_DIV = "Tu as divisé par ${{n}}$ : on multiplie les exposants, et $\\frac{1}{ {{n}} }\\times{{n}}=1$."
B_3A1 = {'r': 2, 'n': 3}
B_3A2 = {'b': 10, 'n': 3}
B_3A3 = {'a': 5, 'n': 3}
E_3A1_PUI = '{{b}}^{ {{n}} }'
E_3A2_PUI = ev('b^n')
E_3A3_PUI = '{{a}}^{ {{n}} }'
LOT['3a8ef5f7'] = [
    (0, 0, [e(E_3A1_PUI, M_3A_PUI, 'Puissance n-ième', B_3A1, 'b^n'),
            e(si('b != n*r', '\\frac{ {{b}} }{ {{n}} }', E_3A1_PUI), M_3A_DIV, 'Division par n', B_3A1, 'b ÷ n'),
            e(si('n != 2 and b != n^2', '\\sqrt{ {{b}} }', E_3A1_PUI), M_3A_RAC, 'Racine carrée', B_3A1, '√b')]),
    (1, 0, [e(E_3A2_PUI, M_3A_PUI, 'Puissance n-ième', B_3A2, 'b^n'),
            e(ar('b/n', 2), M_3A_DIV, 'Division par n', B_3A2, 'b ÷ n'),
            e(si('n != 2 and b != n^2', ar('b^0.5', 2), E_3A2_PUI), M_3A_RAC, 'Racine carrée', B_3A2, '√b')]),
    (2, 0, [e(E_3A3_PUI, M_3A_3_PUI, 'Puissance n-ième', B_3A3, 'a^n'),
            e('1', M_3A_3_UN, 'Exposant 1', B_3A3, '1'),
            e(si('a != n', '\\frac{ {{a}} }{ {{n}} }', E_3A3_PUI), M_3A_3_DIV, 'Division par n', B_3A3, 'a ÷ n')]),
]

# --- f84e23a3 : taux moyen --------------------------------------------------------------------------------
M_F8_DIV = ("Tu as divisé le taux global par ${{n}}$ : les évolutions se multiplient, le taux moyen vérifie"
            " $(1+t_m)^{ {{n}} }=CM$, où $CM$ est le coefficient multiplicateur global.")
M_F8_COEF = "Tu as donné le coefficient multiplicateur moyen en pourcentage : retranche $1$ avant de multiplier par $100$."
M_F8_GLOB = ("Tu as donné le taux global sur les ${{n}}$ ans : on demande le taux moyen par an, qui vérifie"
             " $(1+t_m)^{ {{n}} }=CM$, où $CM$ est le coefficient multiplicateur global.")
M_F8_3_DIV = ("Tu as divisé le taux annuel par $12$ : les évolutions se multiplient, le taux mensuel vérifie"
              " $(1+t_m)^{12}=1+\\dfrac{ {{t}} }{100}$.")
M_F8_3_GLOB = "Tu as donné le taux annuel : le taux mensuel vérifie $(1+t_m)^{12}=1+\\dfrac{ {{t}} }{100}$."
B_F81 = {'v': 12000, 'm': 1.2, 'n': 4}
B_F82 = {'g': 50, 'n': 5}
B_F83 = {'t': 6}
LOT['f84e23a3'] = [
    (0, 0, [e(ar('100*(m-1)/n', 2), M_F8_DIV, 'Taux global divisé', B_F81, 'taux global ÷ n'),
            e(ar('100*m^(1/n)', 2), M_F8_COEF, 'Coefficient moyen × 100', B_F81, 'coefficient moyen × 100'),
            e(ar('100*(m-1)', 2), M_F8_GLOB, 'Taux global', B_F81, 'taux global')]),
    (1, 0, [e(ar('g/n', 2), M_F8_DIV, 'Taux global divisé', B_F82, 'taux global ÷ n'),
            e(ar('100*(1+g/100)^(1/n)', 2), M_F8_COEF, 'Coefficient moyen × 100', B_F82, 'coefficient moyen × 100'),
            e(ar('g', 2), M_F8_GLOB, 'Taux global', B_F82, 'taux global')]),
    (2, 0, [e(ar('t/12', 3), M_F8_3_DIV, 'Taux annuel divisé', B_F83, 't ÷ 12'),
            e(ar('100*(1+t/100)^(1/12)', 3), M_F8_COEF, 'Coefficient mensuel × 100', B_F83,
              'coefficient mensuel × 100'),
            e(ar('t', 3), M_F8_3_GLOB, 'Taux annuel', B_F83, 'taux annuel')]),
]

# --- a439df84 : taux moyen de plusieurs évolutions ----------------------------------------------------------
CM_A4 = ['(1+a/100)*(1-b/100)', '(1+a/100)*(1+b/100)*(1-c/100)', '(1+a/100)*(1-b/100)*(1+c/100)*(1-d/100)']
MOY_A4 = ['(a-b)/2', '(a+b-c)/3', '(a-b+c-d)/4']
B_A4 = [{'a': 20, 'b': 10}, {'a': 10, 'b': 20, 'c': 10}, {'a': 20, 'b': 10, 'c': 30, 'd': 5}]


def m_a4_moy(n):
    return ("Tu as fait la moyenne des taux : les évolutions se multiplient, le taux moyen vérifie"
            f" $(1+t_m)^{{{n}}}=CM$, où $CM$ est le coefficient multiplicateur global.")


def m_a4_glob(n):
    return f"Tu as donné le taux global : on demande le taux moyen, qui vérifie $(1+t_m)^{{{n}}}=CM$."


def taux_a4(vi):
    n = vi + 2
    cm = CM_A4[vi]
    juste = f'100*(({cm})^(1/{n})-1)'
    glob = f'100*(({cm})-1)'
    # taux global = taux moyen si CM = 1 : comparé aux valeurs arrondies, comme le juge
    moy = MOY_A4[vi]
    garde_glob = f'round(100*{glob}) != round(100*{juste}) and round(100*{glob}) != round(100*({moy}))'
    return (vi, 0, [e(ar(MOY_A4[vi], 2), m_a4_moy(n), 'Moyenne des taux', B_A4[vi], 'moyenne des taux'),
                    e(si(garde_glob, ar(glob, 2), ar(MOY_A4[vi], 2)), m_a4_glob(n), 'Taux global', B_A4[vi],
                      'taux global'),
                    e(ar(f'100*({cm})^(1/{n})', 2), M_F8_COEF, 'Coefficient moyen × 100', B_A4[vi],
                      'coefficient moyen × 100')])


LOT['a439df84'] = [taux_a4(0), taux_a4(1), taux_a4(2)]

# --- 4de7638a : modéliser par k × a^x -------------------------------------------------------------------------
M_4D1_SENS = ("Tu as utilisé le coefficient d'une hausse : perdre ${{p}}~\\%$ par heure, c'est multiplier par"
              " $1-\\dfrac{ {{p}} }{100}$ chaque heure.")
M_4D1_TAUX = ("Tu as pris le taux comme coefficient : perdre ${{p}}~\\%$, c'est multiplier par"
              " $1-\\dfrac{ {{p}} }{100}$.")
M_4D1_LIN = ("Tu as retiré chaque heure la même quantité : une baisse en pourcentage multiplie la quantité chaque"
             " heure par le même coefficient.")
M_4D2_TAUX = "Tu as pris le taux comme coefficient : augmenter de ${{p}}~\\%$, c'est multiplier par $1+\\dfrac{ {{p}} }{100}$."
M_4D2_LIN = ("Tu as ajouté chaque année le même nombre d'habitants : une hausse en pourcentage multiplie la"
             " population chaque année par le même coefficient.")
M_4D2_100 = "Tu as oublié de diviser le pourcentage par $100$ dans le coefficient multiplicateur."
M_4D3_DEUX = "Tu as multiplié par $2$ : diviser par $2$ chaque heure, c'est multiplier par $0{,}5$ chaque heure."
M_4D3_PROD = "Tu as écrit un produit par $t$ : le nombre est multiplié par $0{,}5$ à chaque heure, $t$ est en exposant."
M_4D3_DEP = "Tu as oublié le nombre de noyaux au départ : il multiplie la puissance, car $N(0)={{q}}$."
M_4D4_ECH = "Tu as échangé la base et l'exposant : le nombre d'étapes $x$ est en exposant."
M_4D4_PROD = "Tu as écrit un produit : le nombre est multiplié par ${{k}}$ à chaque étape, $x$ est en exposant."
M_4D4_EXP = "Vérifie l'exposant : au départ, une seule personne connaît la rumeur, donc $f(0)=1$."
B_4D1 = {'q': 100, 'p': 20}
B_4D2 = {'q': 5000, 'p': 3}
B_4D3 = {'q': 1000}
B_4D4 = {'k': 3}
LOT['4de7638a'] = [
    (0, 0, [e('{{q}}\\times{{eval:1+p/100;d}}^t', M_4D1_SENS, 'Coefficient de hausse', B_4D1, 'q × (1 + p/100)^t'),
            e('{{q}}\\times{{eval:p/100;d}}^t', M_4D1_TAUX, 'Taux au lieu du coefficient', B_4D1, 'q × (p/100)^t'),
            e('{{q}}\\times(1-{{eval:p/100;d}}t)', M_4D1_LIN, 'Évolution linéaire', B_4D1, 'linéaire')]),
    (1, 0, [e('{{q}}\\times{{eval:p/100;d}}^x', M_4D2_TAUX, 'Taux au lieu du coefficient', B_4D2, 'q × (p/100)^x'),
            e('{{q}}\\times(1+{{eval:p/100;d}}x)', M_4D2_LIN, 'Évolution linéaire', B_4D2, 'linéaire'),
            e('{{q}}\\times{{eval:1+p}}^x', M_4D2_100, 'Division par 100 oubliée', B_4D2, 'q × (1 + p)^x')]),
    (2, 0, [e('{{q}}\\times2^t', M_4D3_DEUX, 'Multiplié par 2', B_4D3, 'q × 2^t'),
            e('{{q}}\\times0{,}5t', M_4D3_PROD, 'Produit au lieu de puissance', B_4D3, 'q × 0,5 × t'),
            e('0{,}5^t', M_4D3_DEP, 'Nombre de départ oublié', B_4D3, '0,5^t')]),
    (3, 0, [e('x^{ {{k}} }', M_4D4_ECH, 'Base et exposant échangés', B_4D4, 'x^k'),
            e('{{k}}x', M_4D4_PROD, 'Produit au lieu de puissance', B_4D4, 'k × x'),
            e('{{k}}^{x-1}', M_4D4_EXP, 'Exposant x − 1', B_4D4, 'k^(x − 1)')]),
]

# --- 1a82af47 v1, v2 : seuil lu sur la courbe (tolérance 0,25) --------------------------------------------
# R = bonne réponse (arrondie au centième comme la case) ; une erreur à 0,25 ou moins de R serait jugée juste.
R_1A = 'round(100*(ln(s/k)/ln(a)))/100'
M_1A_SEUIL = ("Tu as recopié le seuil ${{s}}$, une ordonnée : lis l'abscisse du point d'intersection de la courbe"
              " et de la droite.")
M_1A_PREC = ("Tu t'es arrêté à la graduation entière précédente : lis l'abscisse du point d'intersection à une"
             " demi-graduation près.")
M_1A_SUIV = ("Tu es allé jusqu'à la graduation entière suivante : lis l'abscisse du point d'intersection à une"
             " demi-graduation près.")
# Graduation entière : la précédente ⌊R⌋, sauf si elle est dans la tolérance (R − ⌊R⌋ ⩽ 0,25) : alors la
# suivante ⌊R⌋ + 1, toujours hors tolérance ; écrite EN PREMIER, car toujours valable. Le seuil s, à 0,25 ou
# moins de R ou égal à l'une de ces graduations, prend le repli (doublon inerte de la graduation).
G_1A = f'{R_1A}-floor({R_1A})>0.255'
E_1A_GRAD = si(G_1A, ev(f'floor({R_1A})'), ev(f'floor({R_1A})+1'))
M_1A_GRAD = si(G_1A, M_1A_PREC, M_1A_SUIV)
E_1A_SEUIL = si(f'abs(s-{R_1A})>0.255 and (s-floor({R_1A}))*(s-floor({R_1A})-1) != 0', '{{s}}', E_1A_GRAD)
B_1A1 = {'k': 1, 'a': 1.5, 's': 5}     # R = 3,97 : graduation 3, seuil 5
B_1A1S = {'k': 2, 'a': 1.4, 's': 4}    # R = 2,06 : graduation suivante 3
B_1A2 = {'k': 16, 'a': 0.5, 's': 5}    # R = 1,68 : graduation 1, seuil 5
B_1A2S = {'k': 16, 'a': 0.5, 's': 4}   # R = 2 : graduation suivante 3


def seuil_1a(vi, B, BS):
    return (vi, 0, [e(E_1A_GRAD, M_1A_GRAD, 'Graduation entière', B, 'graduation entière précédente',
                      [(BS, 'graduation entière suivante')]),
                    e(E_1A_SEUIL, M_1A_SEUIL, 'Seuil recopié', B, 'seuil recopié')])


LOT['1a82af47'] = [seuil_1a(0, B_1A1, B_1A1S), seuil_1a(1, B_1A2, B_1A2S)]

# --- fc27769e : lire sur la courbe (tolérance 0,5 puis 0,25) -----------------------------------------------
M_FC1_M = "Tu as lu l'ordonnée du point d'abscisse ${{eval:x-1}}$ : monte depuis ${{x}}$ sur l'axe des abscisses jusqu'à la courbe."
M_FC1_P = "Tu as lu l'ordonnée du point d'abscisse ${{eval:x+1}}$ : monte depuis ${{x}}$ sur l'axe des abscisses jusqu'à la courbe."
M_FC2_Y = ("Tu as recopié l'ordonnée ${{y}}$ : pars de ${{y}}$ sur l'axe des ordonnées, va jusqu'à la courbe, puis"
           " lis l'abscisse du point.")
M_FC2_ENT = ("Tu t'es arrêté à la graduation entière précédente : lis l'abscisse du point d'ordonnée ${{y}}$ à"
             " une demi-graduation près.")
M_FC2_IM = "Tu as lu l'image de ${{y}}$ : on cherche l'abscisse du point de la courbe d'ordonnée ${{y}}$."
M_FC3_UN = ("Tu as lu l'ordonnée du point d'abscisse $0$, par lequel passe toute courbe de ce type : lis celle du"
            " point d'abscisse $1$, car $f(1)=a$.")
M_FC3_CAR = "Tu as lu l'ordonnée du point d'abscisse $2$, qui vaut $a^2$ : lis celle du point d'abscisse $1$, car $f(1)=a$."
# v2 : X = bonne réponse (arrondie au centième comme la case). y recopié est valable sauf sur le tirage
# k = 16, a = 0,7, y = 4 (X = 3,89), où f(y) l'est aussi : la graduation entière précédente ⌊X⌋ le remplace
# (message adapté) ; f(y) lu, seulement si y ⩽ 6 (courbe sur [0 ; 6]) et hors tolérance de X et de y.
X_FC = 'round(100*ln(y/k)/ln(a))/100'
F_FC = 'round(10*k*a^y)/10'
G_FC_Y = f'abs(y-{X_FC})>0.255'
E_FC_Y = si(G_FC_Y, '{{y}}', ev(f'floor({X_FC})'))
M_FC_Y = si(G_FC_Y, M_FC2_Y, M_FC2_ENT)
G_FC_IM = f'y<=6 and abs({F_FC}-{X_FC})>0.255 and abs({F_FC}-y)>0.255'
B_FC1 = {'k': 1, 'a': 1.5, 'x': 4}
B_FC2 = {'k': 16, 'a': 0.5, 'y': 4}
B_FC2E = {'k': 16, 'a': 0.7, 'y': 4}
B_FC3 = {'a': 1.5}
LOT['fc27769e'] = [
    (0, 0, [e(ev('round(10*k*a^(x-1))/10;d'), M_FC1_M, 'Abscisse précédente', B_FC1, 'f(x − 1)'),
            e(ev('round(10*k*a^(x+1))/10;d'), M_FC1_P, 'Abscisse suivante', B_FC1, 'f(x + 1)')]),
    (1, 0, [e(E_FC_Y, M_FC_Y, 'Ordonnée recopiée', B_FC2, 'y recopié', [(B_FC2E, 'graduation entière précédente')]),
            e(si(G_FC_IM, ev(F_FC + ';d'), E_FC_Y), M_FC2_IM, 'Image lue', B_FC2, 'f(y) lu')]),
    (2, 0, [e('1', M_FC3_UN, "Point d'abscisse 0", B_FC3, 'f(0) lu'),
            e(si('a != 0.5', ev('a^2;d'), '1'), M_FC3_CAR, "Point d'abscisse 2", B_FC3, 'f(2) lu')]),
]


# --- Messages des specs tels que le juge les rend --------------------------------------------------
# LaTeX réécrit à la résolution : recopiés du message « obtenu » de `pnpm question:specs`, par modèle
# et description de spec. Les autres messages : résolus par `resoudre` sur le tirage de la spec.
OBTENUS = {
    'e4e65a69': {
        'intérêts simples':
            'Tu as calculé des intérêts simples : à intérêts composés, remplace $x$ dans $V \\left( x \\right)$ et calcule la puissance à la calculatrice.',
        'années entières':
            "Tu as gardé seulement les années entières : remplace $x$ par sa valeur, fraction d'année comprise, dans $V \\left( x \\right)$.",
        'demi-vies entières':
            'Tu as compté seulement les demi-vies entières : remplace $x$ par sa valeur dans $N \\left( x \\right)$.',
        'n ÷ (2x)':
            "Tu as divisé par $2 x$ : à chaque demi-vie, le nombre de noyaux est multiplié par $0{,}5$, c'est une puissance.",
    },
    'f84e23a3': {
        'taux global ÷ n (v1)':
            'Tu as divisé le taux global par $4$ : les évolutions se multiplient, le taux moyen vérifie $\\left( 1 + t_m \\right)^4 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global (v1)':
            'Tu as donné le taux global sur les $4$ ans : on demande le taux moyen par an, qui vérifie $\\left( 1 + t_m \\right)^4 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global ÷ n (v2)':
            'Tu as divisé le taux global par $5$ : les évolutions se multiplient, le taux moyen vérifie $\\left( 1 + t_m \\right)^5 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global (v2)':
            'Tu as donné le taux global sur les $5$ ans : on demande le taux moyen par an, qui vérifie $\\left( 1 + t_m \\right)^5 = CM$, où $CM$ est le coefficient multiplicateur global.',
        't ÷ 12':
            'Tu as divisé le taux annuel par $12$ : les évolutions se multiplient, le taux mensuel vérifie $\\left( 1 + t_m \\right)^{12} = 1 + \\dfrac{6}{100}$.',
        'taux annuel':
            'Tu as donné le taux annuel : le taux mensuel vérifie $\\left( 1 + t_m \\right)^{12} = 1 + \\dfrac{6}{100}$.',
    },
    'a439df84': {
        'moyenne des taux (v1)':
            'Tu as fait la moyenne des taux : les évolutions se multiplient, le taux moyen vérifie $\\left( 1 + t_m \\right)^2 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global (v1)':
            'Tu as donné le taux global : on demande le taux moyen, qui vérifie $\\left( 1 + t_m \\right)^2 = CM$.',
        'moyenne des taux (v2)':
            'Tu as fait la moyenne des taux : les évolutions se multiplient, le taux moyen vérifie $\\left( 1 + t_m \\right)^3 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global (v2)':
            'Tu as donné le taux global : on demande le taux moyen, qui vérifie $\\left( 1 + t_m \\right)^3 = CM$.',
        'moyenne des taux (v3)':
            'Tu as fait la moyenne des taux : les évolutions se multiplient, le taux moyen vérifie $\\left( 1 + t_m \\right)^4 = CM$, où $CM$ est le coefficient multiplicateur global.',
        'taux global (v3)':
            'Tu as donné le taux global : on demande le taux moyen, qui vérifie $\\left( 1 + t_m \\right)^4 = CM$.',
    },
    '4de7638a': {
        'q × (1 + p/100)^t':
            "Tu as utilisé le coefficient d'une hausse : perdre $20~\\%$ par heure, c'est multiplier par $1 - \\dfrac{20}{100}$ chaque heure.",
        'q × (p/100)^t':
            "Tu as pris le taux comme coefficient : perdre $20~\\%$, c'est multiplier par $1 - \\dfrac{20}{100}$.",
        'q × (p/100)^x':
            "Tu as pris le taux comme coefficient : augmenter de $3~\\%$, c'est multiplier par $1 + \\dfrac{3}{100}$.",
        '0,5^t':
            'Tu as oublié le nombre de noyaux au départ : il multiplie la puissance, car $N \\left( 0 \\right) = 1000$.',
        'k^(x − 1)':
            "Vérifie l'exposant : au départ, une seule personne connaît la rumeur, donc $f\\left( 0 \\right) = 1$.",
    },
    'fc27769e': {
        'f(0) lu':
            "Tu as lu l'ordonnée du point d'abscisse $0$, par lequel passe toute courbe de ce type : lis celle du point d'abscisse $1$, car $f\\left( 1 \\right) = a$.",
        'f(2) lu':
            "Tu as lu l'ordonnée du point d'abscisse $2$, qui vaut $a^2$ : lis celle du point d'abscisse $1$, car $f\\left( 1 \\right) = a$.",
    },
}


# --- Écriture ----------------------------------------------------------------------------------------

def specs_de(id8, m, vi, ci, erreurs, repetees):
    var = m['variations'][vi]
    variables = var.get('variables') or m.get('shared', {}).get('variables', [])
    nb_cases = len(var['blanks'])
    out = []
    for x in erreurs:
        for base, desc in x['specs']:
            # description répétée dans plusieurs variations du modèle : la variation la distingue
            if desc in repetees:
                desc = f'{desc} (v{vi + 1})'
            V = tirage(variables, base)
            answers = []
            for k in range(nb_cases):
                answers.append(resoudre(x['answer'], V) if k == ci
                               else resoudre(var['blanks'][k]['expectedAnswer'], V))
            message = OBTENUS.get(id8, {}).get(desc) or resoudre(x['message'], V)
            out.append({'description': PREFIXE + desc, 'variationIndex': vi,
                        'variables': {k: texte_variable(v) for k, v in base.items()},
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': message}})
    return out


def chemin_de(dossier, id8):
    chemin = os.path.join(dossier, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


def ecrire(chemin, m):
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


def main(dossier):
    for id8, cases in LOT.items():
        chemin = chemin_de(dossier, id8)
        with open(chemin, encoding='utf-8') as f:
            m = json.load(f)
        nouvelles = []
        total = 0
        vues = {}
        for vi, _, erreurs in cases:
            for x in erreurs:
                for _, desc in x['specs']:
                    vues.setdefault(desc, set()).add(vi)
        repetees = {desc for desc, vis in vues.items() if len(vis) > 1}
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
                    raise SystemExit(f'{id8} : $i$ ou $e^x$ dans un message')
            total += len(erreurs)
            nouvelles += specs_de(id8, m, vi, ci, erreurs, repetees)
        traitees = {vi for vi, _, _ in cases}
        specs = [sp for sp in m.get('testSpecs', [])
                 if not (sp['description'].startswith(PREFIXE) and sp.get('variationIndex', 0) in traitees)]
        m['testSpecs'] = specs + nouvelles
        ecrire(chemin, m)
        print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')


if __name__ == '__main__':
    main(sys.argv[1])
