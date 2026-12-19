"""Ajoute les erreurs prévues à 9 modèles publiés repris dans les séries du chapitre Intégration (Tle compl.),
parties 2 et 3.

Chantier series-tcomp-integration. Phase 0 validée par David (journal, « Erreurs prévues des 21 publiés »). Source :
l'instantané de prod `scripts/questions/tcomp-series-integration-publies/` ; sortie :
`scripts/questions/tcomp-series-integration-erreurs/` (même dossier que les autres parties, ids disjoints).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre : contrôlé à la fin
du script, face à la source.

Une erreur n'est retenue que si elle ne peut égaler ni la bonne réponse ni une autre erreur de la case sur aucun
tirage. Les réponses numériques sont parcourues ici sur TOUS les tirages (valeurs exactes, fractions) ; quand une
erreur tombe sur la bonne réponse (ou sur une autre erreur) pour certains tirages, la case prend, sur ces tirages
seulement, l'erreur suivante de sa liste (réponse ET message, par `{{if}}`). Les réponses symboliques (ln,
exponentielle, intervalles, f(x)) sont distinctes par construction (vérifié à la main, commentaires).

Usage : python3 docs/wip/questions/series-tcomp-integration-erreurs-p23.py
"""
import copy
import itertools
import json
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tcomp-series-integration-publies'
SORTIE = 'scripts/questions/tcomp-series-integration-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_BORNES = ("On retranche la valeur de la primitive en la borne du bas à sa valeur en la borne du haut, pas"
            " l'inverse : ton résultat a le mauvais signe.")
M_DEMI = "Une primitive de x est x au carré divisé par 2 : tu as oublié de diviser par 2."
M_F_POUR_F = ("Tu as calculé avec f au lieu d'une primitive de f : l'intégrale est la différence des valeurs"
              " d'une primitive.")
M_FA_OUBLIE = ("Tu as oublié de retrancher la valeur de la primitive en la borne du bas, qui ne vaut pas 0.")
M_CONSTANTE = ("Une primitive d'une constante k est k fois x, pas k : le terme constant ne disparaît pas de"
               " l'intégrale.")
M_SOMME = "On retranche les valeurs de la primitive aux bornes, on ne les ajoute pas."
M_SANS_M = "Le coefficient de x reste devant : une primitive de k fois x est k fois x au carré divisé par 2."
M_F_EN_B = ("Tu as calculé la valeur de f en la borne du haut : l'intégrale est la différence des valeurs d'une"
            " primitive aux bornes.")
M_RECTANGLE = ("Tu as multiplié la valeur de f en la borne du bas par la longueur : f n'est pas constante, il faut"
               " une primitive.")
M_EXP_SANS_DIV = ("Une primitive de l'exponentielle de a fois x est cette exponentielle divisée par a : tu as"
                  " oublié de diviser.")
M_EXP_MULT = "Il faut diviser par le coefficient de x, pas multiplier : dérive ton résultat pour vérifier."
M_EXP_0 = "En 0, la primitive ne vaut pas 0 : l'exponentielle de 0 vaut 1, il faut la retrancher."
M_LN_1 = "ln 1 vaut 0, pas 1 : il n'y a rien à retrancher en la borne du bas."
M_SANS_A = "Le coefficient reste devant : une primitive de a sur x est a fois ln x."
M_DERIVEE = "Tu as dérivé : l'intégrale se calcule avec une primitive, pas avec la dérivée."
M_U_PRIME_2 = ("Le numérateur est déjà la dérivée du dénominateur : une primitive est ln du dénominateur, sans"
               " facteur 2.")
M_LN_0 = "Tu as oublié de retrancher la valeur de la primitive en 0 : ln de la constante ne vaut pas 0."
M_LN_DIFF = "ln A moins ln B n'est pas ln de A moins B : c'est ln du quotient."
M_UU_2 = ("Avec u égal à x au carré plus la constante, la fonction est 2 fois u′ fois u : une primitive est u au"
          " carré, sans facteur 2.")
M_UU_DEMI = ("Avec u égal à x au carré plus la constante, la fonction est 2 fois u′ fois u, pas u′ fois u : une"
             " primitive est u au carré, pas sa moitié.")

M_AIRE_SIGNE = "On intègre la fonction du dessus moins celle du dessous : une aire est positive."
M_AIRE_DROITE = "Tu as calculé l'aire sous la droite seule : il faut retrancher l'aire sous la parabole."
M_AIRE_PARABOLE = "Tu as calculé l'aire sous la parabole seule : l'aire cherchée est entre les deux courbes."
M_AIRE_EXP = ("Tu as calculé l'aire sous la courbe de l'exponentielle seule : il faut retrancher l'aire sous la"
              " droite.")
M_AIRE_UNE = ("Tu as calculé l'aire entre une seule courbe et l'axe des abscisses : l'aire cherchée est entre les"
              " deux courbes.")
M_PARENTHESES = "Mets g entre parenthèses : f moins g, c'est retrancher tous les termes de g."

M_DER_INTEGRANDE = ("Tu as dérivé la fonction sous l'intégrale : la dérivée de F est la fonction sous l'intégrale"
                    " elle-même, prise en x.")
M_BORNE_FIXE = ("La dérivée de F dépend de x : c'est la fonction sous l'intégrale prise en x, pas en la borne"
                " fixe.")
M_MOINS_FA = ("La borne du bas est fixe : elle ne donne rien en dérivant, la dérivée de F est la fonction sous"
              " l'intégrale prise en x.")
M_DER_INTEGRANDE_2 = ("Tu as dérivé la fonction sous l'intégrale : la dérivée de F est la fonction sous"
                      " l'intégrale elle-même, prise en 2.")
M_EN_1 = "On prend la fonction sous l'intégrale en 2, pas en la borne du bas 1."
M_MOINS_F1 = ("La borne du bas est fixe : elle ne donne rien en dérivant, la dérivée de F en 2 est la fonction"
              " sous l'intégrale prise en 2.")

M_SENS_INVERSE = ("F est croissante là où sa dérivée, la fonction sous l'intégrale, est positive : regarde le signe"
                  " du facteur affine.")
M_ZERO_SIGNE = "Vérifie où s'annule le facteur affine : résous l'équation, attention au signe."
M_BORNE_0 = ("La borne 0 de l'intégrale ne joue aucun rôle : le sens de variation de F vient du signe de sa"
             " dérivée, la fonction sous l'intégrale.")
M_FA_VALEUR = "F(a) n'est pas la valeur de la fonction sous l'intégrale en a : c'est l'intégrale de a à a."
M_PRIMITIVE_A = ("Tu as calculé une primitive en a sans retrancher sa valeur en la borne du bas, qui vaut aussi a :"
                 " les deux bornes sont égales.")
M_PRIMITIVE_0_A = ("Tu as pris 0 pour borne : F(a) est l'intégrale de a à a, les deux bornes sont égales.")
M_RECT_A = ("Tu as multiplié la valeur en a par a : F(a) est l'intégrale de a à a, une bande de largeur nulle.")
M_VALEUR_0 = ("Tu as pris la valeur en 0 de la fonction sous l'intégrale : F(a) est l'intégrale de a à a, une"
              " bande de largeur nulle.")
M_DERIVEE_A = "Tu as dérivé la fonction sous l'intégrale : F(a) est une intégrale entre deux bornes égales."

M_LIM_H = ("Ta réponse dépend encore de h : prends la limite quand h tend vers 0, la borne de droite de"
           " l'encadrement tend vers la valeur de f en x par continuité.")
M_LIM_DERIVEE = ("On ne sait pas que f est dérivable : c'est F que l'on dérive, et sa dérivée en x est donnée par"
                 " l'encadrement.")
M_LIM_0 = ("Le numérateur tend vers 0, mais le dénominateur aussi : la limite se lit sur l'encadrement, pas en"
           " remplaçant h par 0.")
M_FA_PETIT_F = "F(a) est l'intégrale de f entre a et a, pas la valeur de f en a."
M_FA_FB = "F(b) est l'intégrale de f entre a et b ; F(a) est l'intégrale entre a et a."
M_FA_C = "c est l'écart entre G et F, pas la valeur de F en a : F(a) est l'intégrale de f entre a et a."

M_MOY_SIGNE = ("On divise l'intégrale par la longueur de l'intervalle, borne du haut moins borne du bas : ton"
               " résultat a le mauvais signe.")
M_MOY_OUBLI = "Tu as calculé l'intégrale : la valeur moyenne est l'intégrale divisée par la longueur de l'intervalle."
M_MOY_FOIS = "Il faut diviser l'intégrale par la longueur de l'intervalle, pas la multiplier."
M_MOY_TAUX = ("Tu as calculé le taux de variation de f sur l'intervalle : la valeur moyenne est l'intégrale"
              " divisée par la longueur de l'intervalle.")
M_MOY_MILIEU = "Tu as pris le milieu de l'intervalle : on cherche la valeur moyenne de f, pas celle de x."
M_MOY_FB = ("Tu as pris la valeur de f en la borne du haut : la valeur moyenne est l'intégrale divisée par la"
            " longueur de l'intervalle.")
M_MOY_FA = ("Tu as pris la valeur de f en la borne du bas : la valeur moyenne est l'intégrale divisée par la"
            " longueur de l'intervalle.")
M_MOY_BORNES = ("f n'est pas affine : la moyenne de ses valeurs aux bornes n'est pas sa valeur moyenne. Calcule"
                " l'intégrale divisée par la longueur.")
M_MOY_VAL_MILIEU = ("f n'est pas affine : sa valeur au milieu de l'intervalle n'est pas sa valeur moyenne. Calcule"
                    " l'intégrale divisée par la longueur.")
M_MOY_EXP_BORNES = ("L'exponentielle n'est pas affine : la moyenne de ses valeurs aux bornes n'est pas sa valeur"
                    " moyenne. Calcule l'intégrale divisée par la longueur.")
M_MOY_PAR_E = "On divise par la longueur de l'intervalle, la borne du haut moins 1, pas par la borne du haut."

M_ENC_ECHANGE = ("f est croissante : la plus petite valeur est en la borne du bas, la plus grande en la borne du"
                 " haut.")
M_ENC_INTEGRALE = ("Tu as encadré l'intégrale : la valeur moyenne est l'intégrale divisée par la longueur, donc elle"
                   " est encadrée par les valeurs de f.")
M_ENC_INTEGRALE_ECH = ("Tu as encadré l'intégrale, et avec les bornes échangées : la valeur moyenne est encadrée par"
                       " les valeurs de f, la plus petite en bas.")
M_ENC_INTERVALLE = "Les bornes de l'encadrement sont des valeurs de f, pas les bornes de l'intervalle."
M_ENC_MOYENNE = ("La moyenne des deux valeurs extrêmes n'est qu'une valeur possible : l'encadrement le plus précis va"
                 " de la plus petite à la plus grande valeur de f.")

M_DIST_VT_T = ("Tu as multiplié la vitesse finale par la durée : la vitesse n'est pas constante, il faut intégrer.")
M_DIST_VMOY = ("Tu as calculé la vitesse moyenne : la distance est l'intégrale de la vitesse, sans diviser par la"
               " durée.")
M_DIST_VT = "Tu as donné la vitesse à l'instant final : la distance est l'intégrale de la vitesse."
M_DIST_V0 = "La vitesse n'est pas constante : on ne multiplie pas la vitesse initiale par la durée."
M_VOL_TIERS = "Une primitive de t au carré est t au cube divisé par 3 : tu as oublié de diviser par 3."
M_VOL_DEMI = "On divise par le nouvel exposant, 3, pas par 2 : dérive ton résultat pour vérifier."
M_VOL_DMOY = ("Tu as calculé le débit moyen : le volume est l'intégrale du débit, sans diviser par la durée.")
M_VOL_DER = "Tu as dérivé le débit : le volume est son intégrale."
M_VM_VT = ("Tu as donné la vitesse à l'instant final : la vitesse moyenne est l'intégrale de la vitesse divisée"
           " par la durée.")
M_VM_DIST = "Tu as calculé la distance parcourue : divise-la par la durée pour avoir la vitesse moyenne."
M_VM_VT_T = ("La vitesse n'est pas constante : la vitesse moyenne est l'intégrale de la vitesse divisée par la"
             " durée.")
M_VM_B = ("Tu as donné la vitesse initiale : la vitesse moyenne est l'intégrale de la vitesse divisée par la"
          " durée.")

# ---------------------------------------------------------------------------------------------
# Cases numériques : candidates (expression, message, libellé), puis chaque erreur = liste de candidates par
# ordre de préférence. Sur un tirage, l'erreur prend la première candidate qui ne vaut ni la bonne réponse ni une
# erreur déjà placée ; la dernière candidate n'a pas de condition (le balayage vérifie qu'elle convient).
# ---------------------------------------------------------------------------------------------

NUM = {
    ('b52c53d8', 0, 0): {
        'juste': 'm*(b^2-a^2)/2+p*(b-a)',
        'cand': {
            'neg': ('-(m*(b^2-a^2)/2+p*(b-a))', M_BORNES, 'F(a) − F(b)'),
            'demi': ('m*(b^2-a^2)+p*(b-a)', M_DEMI, '½ oublié'),
            'fbfa': ('m*(b-a)', M_F_POUR_F, 'f au lieu de F'),
            'fb': ('m*b^2/2+p*b', M_FA_OUBLIE, 'F(a) oublié'),
            'sansp': ('m*(b^2-a^2)/2', M_CONSTANTE, 'Primitive de la constante'),
            'somme': ('m*(b^2+a^2)/2+p*(b+a)', M_SOMME, 'F(b)+F(a)'),
            'sansm': ('(b^2-a^2)/2+p*(b-a)', M_SANS_M, 'Coefficient oublié'),
            'fbv': ('m*b+p', M_F_EN_B, 'f(b)'),
            'rect': ('(m*a+p)*(b-a)', M_RECTANGLE, 'Rectangle'),
        },
        'slots': [['neg'], ['demi', 'fbv', 'rect'], ['fb', 'sansp', 'rect']],
        # Conditions « candidate ≠ autre » réduites à la main (b − a > 0, m ≠ 0) ; le balayage les rejoue
        'simpl': {
            ('demi', 'J'): 'a+b!=0', ('demi', 'neg'): '3*m*(a+b)+4*p!=0',
            ('fb', 'J'): 'a*(m*a+2*p)!=0', ('fb', 'neg'): '2*m*b^2-m*a^2+4*p*b-2*p*a!=0',
            ('fb', 'demi'): 'm*b^2-2*m*a^2-2*p*a!=0', ('fb', 'fbv'): 'm*b*(b-2)+2*p*(b-1)!=0',
            ('sansp', 'J'): 'p!=0', ('sansp', 'neg'): 'm*(a+b)+p!=0',
        },
    },
    ('b52c53d8', 4, 0): {
        'juste': '2*m+1',
        'cand': {
            'f0': ('(m+1)^2', M_FA_OUBLIE, 'F(0) oublié'),
            'x2': ('4*m+2', M_UU_2, 'Facteur 2 gardé'),
            'demi': ('(2*m+1)/2', M_UU_DEMI, 'u²/2 au lieu de u²'),
        },
        'slots': [['f0'], ['x2'], ['demi']],
    },
    ('164edf6b', 0, 0): {
        'juste': 'k^3/6',
        'cand': {
            'signe': ('-k^3/6', M_AIRE_SIGNE, 'Signe'),
            'droite': ('k^3/2', M_AIRE_DROITE, 'Sous la droite seule'),
            'parabole': ('k^3/3', M_AIRE_PARABOLE, 'Sous la parabole seule'),
        },
        'slots': [['signe'], ['droite'], ['parabole']],
    },
    ('164edf6b', 2, 0): {
        'juste': '8*a^3/3',
        'cand': {
            'signe': ('-8*a^3/3', M_AIRE_SIGNE, 'Signe'),
            'une': ('4*a^3/3', M_AIRE_UNE, 'Une seule courbe'),
            'par': ('-4*a^3/3', M_PARENTHESES, 'Parenthèses oubliées'),
        },
        'slots': [['signe'], ['une'], ['par']],
    },
    ('5e702745', 1, 0): {
        'juste': '0',
        'cand': {
            'fa': ('a^2+c', M_FA_VALEUR, 'f(a)'),
            'ga': ('(a^3+3*c*a)/3', M_PRIMITIVE_A, 'Primitive en a'),
            'der': ('2*a', M_DERIVEE_A, 'Dérivée'),
            'mga': ('-(a^3+3*c*a)/3', M_PRIMITIVE_0_A, 'Primitive en 0 moins en a'),
            'rect': ('a*(a^2+c)', M_RECT_A, 'Rectangle de largeur a'),
            'cst': ('c', M_VALEUR_0, 'Valeur en 0'),
        },
        'slots': [['fa', 'mga'], ['ga', 'rect'], ['der', 'cst']],
    },
    ('76843d15', 0, 0): {
        'juste': 'm*(a+b)/2+p',
        'cand': {
            'neg': ('-(m*(a+b)/2+p)', M_MOY_SIGNE, 'Divisé par a − b'),
            'oubli': ('(m*(a+b)/2+p)*(b-a)', M_MOY_OUBLI, '1/(b − a) oublié'),
            'fois': ('(m*(a+b)/2+p)*(b-a)^2', M_MOY_FOIS, 'Multiplié par b − a'),
            'taux': ('m', M_MOY_TAUX, 'Taux de variation'),
            'milieu': ('(a+b)/2', M_MOY_MILIEU, "Milieu de l'intervalle"),
            'fbv': ('m*b+p', M_MOY_FB, 'f(b)'),
            'fav': ('m*a+p', M_MOY_FA, 'f(a)'),
        },
        'slots': [['neg'], ['oubli', 'fbv'], ['taux', 'fois', 'fav']],
    },
    ('76843d15', 1, 0): {
        'juste': 'k*b^2/3',
        'cand': {
            'oubli': ('k*b^3/3', M_MOY_OUBLI, '1/(b − a) oublié'),
            'bornes': ('k*b^2/2', M_MOY_BORNES, 'Moyenne des valeurs aux bornes'),
            'milieu': ('k*b^2/4', M_MOY_VAL_MILIEU, 'Valeur au milieu'),
        },
        'slots': [['oubli'], ['bornes'], ['milieu']],
    },
    ('7a0b795c', 0, 0): {
        'juste': 'p',
        'cand': {
            'q': ('q', M_ENC_ECHANGE, 'Bornes échangées'),
            'pba': ('p*(b-a)', M_ENC_INTEGRALE, "Encadrement de l'intégrale"),
            'a': ('a', M_ENC_INTERVALLE, "Borne de l'intervalle"),
            'moy': ('(p+q)/2', M_ENC_MOYENNE, 'Moyenne des extrêmes'),
            'qba': ('q*(b-a)', M_ENC_INTEGRALE_ECH, 'Intégrale, bornes échangées'),
        },
        'slots': [['q'], ['pba', 'qba'], ['moy', 'qba']],
    },
    ('7a0b795c', 0, 1): {
        'juste': 'q',
        'cand': {
            'p': ('p', M_ENC_ECHANGE, 'Bornes échangées'),
            'qba': ('q*(b-a)', M_ENC_INTEGRALE, "Encadrement de l'intégrale"),
            'b': ('b', M_ENC_INTERVALLE, "Borne de l'intervalle"),
            'moy': ('(p+q)/2', M_ENC_MOYENNE, 'Moyenne des extrêmes'),
            'pba': ('p*(b-a)', M_ENC_INTEGRALE_ECH, 'Intégrale, bornes échangées'),
        },
        'slots': [['p'], ['qba'], ['moy']],
    },
    ('f26151ff', 0, 0): {
        'juste': 'a*T^2/2+b*T',
        'cand': {
            'vtt': ('(a*T+b)*T', M_DIST_VT_T, 'v(T) × T'),
            'vmoy': ('a*T/2+b', M_DIST_VMOY, 'Vitesse moyenne'),
            'vt': ('a*T+b', M_DIST_VT, 'v(T)'),
            'v0t': ('b*T', M_DIST_V0, 'v(0) × T'),
        },
        'slots': [['vtt'], ['vmoy'], ['vt', 'v0t']],
    },
    ('f26151ff', 1, 0): {
        'juste': 'k*T^3/3',
        'cand': {
            'tiers': ('k*T^3', M_VOL_TIERS, '⅓ oublié'),
            'demi': ('k*T^3/2', M_VOL_DEMI, 'Divisé par 2'),
            'dmoy': ('k*T^2/3', M_VOL_DMOY, 'Débit moyen'),
            'der': ('2*k*T', M_VOL_DER, 'Dérivée'),
        },
        'slots': [['tiers'], ['demi'], ['dmoy', 'der']],
    },
    ('298e2335', 0, 0): {
        'juste': 'a*T/2+b',
        'cand': {
            'vt': ('a*T+b', M_VM_VT, 'v(T)'),
            'dist': ('a*T^2/2+b*T', M_VM_DIST, 'Distance'),
            'vtt': ('(a*T+b)*T', M_VM_VT_T, 'v(T) × T'),
            'b': ('b', M_VM_B, 'v(0)'),
        },
        'slots': [['vt'], ['dist', 'vtt'], ['b']],
    },
}


def construit(cas, var):
    """Erreurs prévues d'une case numérique.

    Erreur k = chaîne de candidates : la candidate i est prise si elle diffère de chacune des valeurs de sa liste
    de comparaison (bonne réponse, candidates des erreurs précédentes) ; la dernière, sans condition. Les listes
    partent complètes puis sont réduites, terme par terme, tant que le balayage de tous les tirages reste bon :
    les gabarits restent sous la limite de 500 caractères.
    """
    cand = cas['cand']
    slots = cas['slots']
    tirs = list(tirages(var))
    vals = [{**{c: evalue(cand[c][0], v) for c in cand}, 'J': evalue(cas['juste'], v)} for v in tirs]
    termes = [[(['J'] + [c for s in slots[:k] for c in s]) for _ in slot[:-1]] for k, slot in enumerate(slots)]

    def choix(x):
        out = []
        for k, slot in enumerate(slots):
            for i, c in enumerate(slot):
                if i == len(slot) - 1 or all(x[c] != x[o] for o in termes[k][i]):
                    out.append(c)
                    break
        return out

    def bon():
        for x in vals:
            vs = [x[c] for c in choix(x)]
            if x['J'] in vs or len(set(vs)) != len(vs):
                return False
        return True

    assert bon(), (cas['juste'], 'aucun choix ne convient sur un tirage')
    for k, slot in enumerate(slots):
        for i in range(len(slot) - 1):
            for o in list(termes[k][i]):
                termes[k][i].remove(o)
                if not bon():
                    termes[k][i].append(o)

    def chaine(k, feuille):
        slot = slots[k]
        out = feuille(slot[-1])
        for i in reversed(range(len(slot) - 1)):
            c = slot[i]
            if not termes[k][i]:
                out = feuille(c)
                continue
            expr = lambda n: cas['juste'] if n == 'J' else cand[n][0]
            simpl = cas.get('simpl', {})
            cond = ' && '.join(simpl.get((c, o), f'{expr(c)}!={expr(o)}') for o in termes[k][i])
            out = f'{{{{if:{cond}|{feuille(c)}|{out}}}}}'
        return out

    out = []
    for k, slot in enumerate(slots):
        reponse = chaine(k, lambda c: '{{eval:' + cand[c][0] + '}}')
        message = chaine(k, lambda c: cand[c][1])
        label = ' / '.join(cand[c][2] for c in slot)
        if len(label) > 80:
            label = cand[slot[0]][2] + ' (ou une autre, selon le tirage)'
        out.append(E(reponse, message, label))
    return out


# ---------------------------------------------------------------------------------------------
# Cases symboliques (écriture de `expectedAnswer`)
# ---------------------------------------------------------------------------------------------

SYM = {
    # ∫₀¹ e^{ax} = (e^a − 1)/a, a = ±2..±4 : e^a − 1, a(e^a − 1), e^a/a, deux à deux distincts et distincts de la
    # bonne réponse (a ≠ 1, e^a ≠ 1).
    ('b52c53d8', 1, 0): [
        E('e^{ {{a}} }-1', M_EXP_SANS_DIV, '1/a oublié'),
        E('{{a}}(e^{ {{a}} }-1)', M_EXP_MULT, 'Multiplié par a'),
        E('{{if:a>0|\\frac{e^{ {{a}} }}{ {{a}} }|-\\frac{e^{ {{a}} }}{ {{eval:-a}} }}}', M_EXP_0, 'F(0) oublié'),
    ],
    # ∫₁ⁿ a/x = a ln n : a ln n − a (≠, a ≥ 1) ; a/n − a < 0 ; ln n seulement si a ≠ 1, sinon (n² − 1)/n² (dérivée
    # prise pour une primitive), rationnel ≠ ln n et ≠ ln n − 1.
    ('b52c53d8', 2, 0): [
        E('{{if:a==1|\\ln({{n}})-1|{{a}}\\ln({{n}})-{{a}}}}', M_LN_1, 'ln 1 = 1'),
        E('-\\frac{ {{eval:a*n-a}} }{ {{n}} }', M_F_POUR_F, 'f au lieu de F'),
        E('{{if:a==1|\\frac{ {{eval:n^2-1}} }{ {{eval:n^2}} }|\\ln({{n}})}}',
          '{{if:a==1|' + M_DERIVEE + '|' + M_SANS_A + '}}', 'a oublié / Dérivée'),
    ],
    # ∫₀¹ 2x/(x² + m) = ln(m+1) − ln m : opposé, double, et ln(m+1) seulement si m ≠ 1 (sinon 0, ln A − ln B pris
    # pour ln(A − B)).
    ('b52c53d8', 3, 0): [
        E('{{if:m==1|-\\ln(2)|\\ln({{m}})-\\ln({{eval:m+1}})}}', M_BORNES, 'Bornes inversées'),
        E('{{if:m==1|2\\ln(2)|2\\ln({{eval:m+1}})-2\\ln({{m}})}}', M_U_PRIME_2, 'Facteur 2 gardé'),
        E('{{if:m==1|0|\\ln({{eval:m+1}})}}', '{{if:m==1|' + M_LN_DIFF + '|' + M_LN_0 + '}}',
          'F(0) oublié / ln(A − B)'),
    ],
    # Aire entre e^x et y = x sur [0 ; b] : e^b − b²/2 − 1. Opposé, e^b − 1, e^b − b²/2 : distincts.
    ('164edf6b', 1, 0): [
        E('{{if:b==1|\\frac{3}{2}-e|3-e^{2}}}', M_AIRE_SIGNE, 'Signe'),
        E('{{if:b==1|e-1|e^{2}-1}}', M_AIRE_EXP, "Sous l'exponentielle seule"),
        E('{{if:b==1|e-\\frac{1}{2}|e^{2}-2}}', M_EXP_0, 'F(0) oublié'),
    ],
    # F′(x) = k e^{−x²} : dérivée de l'intégrande, f(a) (constante), f(x) − f(a) : distinctes (k ≠ 0).
    ('95ee8348', 0, 0): [
        E('{{eval:-2*k}}xe^{-x^{2}}', M_DER_INTEGRANDE, "Dérivée de l'intégrande"),
        E('{{if:a==0|{{k}}|{{k}}e^{ {{eval:-a^2}} }}}', M_BORNE_FIXE, 'f(a)'),
        E('{{k}}e^{-x^{2}}-{{if:a==0|{{k}}|{{k}}e^{ {{eval:-a^2}} }}}', M_MOINS_FA, 'f(x) − f(a)'),
    ],
    # F′(2) = 1/(4 + c) > 0 : −4/(4 + c)² < 0, 1/(1 + c) > 1/(4 + c), 1/(4 + c) − 1/(1 + c) < 0 et ≠ −4/(4 + c)²
    # (3(4 + c) ≠ 4(1 + c) pour c = 5, 12, 21, 32).
    ('95ee8348', 1, 0): [
        E('-\\frac{4}{ {{eval:(4+c)^2}} }', M_DER_INTEGRANDE_2, "Dérivée de l'intégrande"),
        E('\\frac{1}{ {{eval:1+c}} }', M_EN_1, 'F′(1)'),
        E('\\frac{1}{ {{eval:4+c}} }-\\frac{1}{ {{eval:1+c}} }', M_MOINS_F1, 'f(2) − f(1)'),
    ],
    # Intervalle de croissance [a ; +∞[ (s > 0) ou ]−∞ ; a] : sens inversé, −a (a ≠ 0), 0 (a ≠ 0).
    ('5e702745', 0, 0): [
        E('{{if:s>0|]-\\infty;{{a}}]|[{{a}};+\\infty[}}', M_SENS_INVERSE, 'Sens inversé'),
        E('{{if:s>0|[{{eval:-a}};+\\infty[|]-\\infty;{{eval:-a}}]}}', M_ZERO_SIGNE, 'Zéro mal lu'),
        E('{{if:s>0|[0;+\\infty[|]-\\infty;0]}}', M_BORNE_0, 'Borne 0'),
    ],
    ('0b85dc50', 1, 0): [
        E('f(x+h)', M_LIM_H, 'Limite non prise'),
        E("f'(x)", M_LIM_DERIVEE, 'f′(x)'),
        E('0', M_LIM_0, '0 sur 0'),
    ],
    ('0b85dc50', 2, 0): [
        E('f(a)', M_FA_PETIT_F, 'f(a)'),
        E('F(b)', M_FA_FB, 'F(b)'),
        E('c', M_FA_C, 'c'),
    ],
    # Valeur moyenne de exp sur [0 ; b] : e^b − 1, (1 + e^b)/2, e^b/b, distinctes (b = 2..4).
    ('76843d15', 2, 0): [
        E('e^{ {{b}} }-1', M_MOY_OUBLI, '1/(b − a) oublié'),
        E('\\frac{1+e^{ {{b}} }}{2}', M_MOY_EXP_BORNES, 'Moyenne des valeurs aux bornes'),
        E('\\frac{e^{ {{b}} }}{ {{b}} }', M_EXP_0, 'F(0) oublié'),
    ],
    # 1/(e − 1) ≈ 0,582 : 1, 1/e ≈ 0,368, (e + 1)/(2e) ≈ 0,684.
    ('76843d15', 3, 0): [
        E('1', M_MOY_OUBLI, '1/(b − a) oublié'),
        E('\\frac{1}{e}', M_MOY_PAR_E, 'Divisé par e'),
        E('\\frac{e+1}{2e}', M_MOY_BORNES, 'Moyenne des valeurs aux bornes'),
    ],
}

# Specs des cases symboliques : (id8, variation, case) → [(variables, réponse, message)]
SPECS_SYM = {
    ('b52c53d8', 1, 0): [({'a': 3}, 'e^{3}-1', M_EXP_SANS_DIV), ({'a': 3}, '3(e^{3}-1)', M_EXP_MULT),
                         ({'a': -2}, '-\\frac{e^{-2}}{2}', M_EXP_0)],
    ('b52c53d8', 2, 0): [({'a': 3, 'n': 5}, '3\\ln(5)-3', M_LN_1), ({'a': 3, 'n': 5}, '-\\frac{12}{5}', M_F_POUR_F),
                         ({'a': 3, 'n': 5}, '\\ln(5)', M_SANS_A), ({'a': 1, 'n': 4}, '\\frac{15}{16}', M_DERIVEE)],
    ('b52c53d8', 3, 0): [({'m': 3}, '\\ln(3)-\\ln(4)', M_BORNES), ({'m': 3}, '2\\ln(4)-2\\ln(3)', M_U_PRIME_2),
                         ({'m': 3}, '\\ln(4)', M_LN_0), ({'m': 1}, '0', M_LN_DIFF)],
    ('164edf6b', 1, 0): [({'b': 1}, '\\frac{3}{2}-e', M_AIRE_SIGNE), ({'b': 2}, 'e^{2}-1', M_AIRE_EXP),
                         ({'b': 2}, 'e^{2}-2', M_EXP_0)],
    ('95ee8348', 0, 0): [({'a': 1, 'k': 3}, '-6xe^{-x^{2}}', M_DER_INTEGRANDE),
                         ({'a': 1, 'k': 3}, '3e^{-1}', M_BORNE_FIXE),
                         ({'a': 1, 'k': 3}, '3e^{-x^{2}}-3e^{-1}', M_MOINS_FA)],
    ('95ee8348', 1, 0): [({'c': 5}, '-\\frac{4}{81}', M_DER_INTEGRANDE_2), ({'c': 5}, '\\frac{1}{6}', M_EN_1),
                         ({'c': 5}, '\\frac{1}{9}-\\frac{1}{6}', M_MOINS_F1)],
    ('5e702745', 0, 0): [({'s': 1, 'a': 2}, ']-\\infty;2]', M_SENS_INVERSE),
                         ({'s': 1, 'a': 2}, '[-2;+\\infty[', M_ZERO_SIGNE),
                         ({'s': -1, 'a': 2}, ']-\\infty;0]', M_BORNE_0)],
    ('0b85dc50', 1, 0): [({}, 'f(x+h)', M_LIM_H), ({}, "f'(x)", M_LIM_DERIVEE), ({}, '0', M_LIM_0)],
    ('0b85dc50', 2, 0): [({}, 'f(a)', M_FA_PETIT_F), ({}, 'F(b)', M_FA_FB), ({}, 'c', M_FA_C)],
    ('76843d15', 2, 0): [({'b': 3}, 'e^{3}-1', M_MOY_OUBLI), ({'b': 3}, '\\frac{1+e^{3}}{2}', M_MOY_EXP_BORNES),
                         ({'b': 3}, '\\frac{e^{3}}{3}', M_EXP_0)],
    ('76843d15', 3, 0): [({}, '1', M_MOY_OUBLI), ({}, '\\frac{1}{e}', M_MOY_PAR_E),
                         ({}, '\\frac{e+1}{2e}', M_MOY_BORNES)],
}

# ---------------------------------------------------------------------------------------------
# Mini-interprète des gabarits numériques (valeurs exactes) et balayage des tirages
# ---------------------------------------------------------------------------------------------


def evalue(expr, v):
    py = expr.replace('^', '**').replace('&&', ' and ')
    py = re.sub(r'(?<![<>!=])=(?!=)', '==', py)
    return eval(py, {'__builtins__': {}, 'abs': abs}, {k: Fraction(x) for k, x in v.items()})


def fin_accolades(t, i):
    """Indice juste après le `}}` qui ferme le `{{` ouvert en i."""
    prof = 0
    j = i
    while j < len(t):
        if t.startswith('{{', j):
            prof += 1
            j += 2
        elif t.startswith('}}', j):
            prof -= 1
            j += 2
            if prof == 0:
                return j
        else:
            j += 1
    raise ValueError(t)


def decoupe(corps):
    parts, prof, cur = [], 0, ''
    j = 0
    while j < len(corps):
        if corps.startswith('{{', j):
            prof += 1
            cur += '{{'
            j += 2
        elif corps.startswith('}}', j):
            prof -= 1
            cur += '}}'
            j += 2
        elif corps[j] == '|' and prof == 0:
            parts.append(cur)
            cur = ''
            j += 1
        else:
            cur += corps[j]
            j += 1
    parts.append(cur)
    return parts


def resout(t, v):
    """Résout {{if}}, {{eval}} et {{var}} : renvoie (texte, valeur exacte si le texte est un seul eval)."""
    out = ''
    i = 0
    while i < len(t):
        if t.startswith('{{', i):
            j = fin_accolades(t, i)
            corps = t[i + 2:j - 2]
            if corps.startswith('if:'):
                p = decoupe(corps[3:])
                out += resout(p[1] if evalue(p[0], v) else (p[2] if len(p) > 2 else ''), v)
            elif corps.startswith('eval:'):
                out += '\x00' + str(evalue(corps[5:], v)) + '\x00'
            else:
                out += str(v[corps])
            i = j
        else:
            out += t[i]
            i += 1
    return out


def valeur(t, v):
    r = resout(t, v)
    assert r.count('\x00') in (0, 2) and (r.count('\x00') == 0 or r[0] == r[-1] == '\x00'), (t, r)
    return Fraction(r.strip('\x00'))


def latex(x):
    if x.denominator == 1:
        return str(x.numerator)
    s = '-' if x < 0 else ''
    return f'{s}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def plage(expr, v):
    expr = expr.strip()
    if expr.startswith('eval:'):
        return None
    pm = expr.endswith(';±')
    expr = expr.removesuffix(';±')
    if '..' in expr:
        lo, hi = expr.split('..')
        vals = list(range(int(lo), int(hi) + 1))
    else:
        vals = [int(x) for x in expr.split('|')]
    return vals + ([-x for x in vals] if pm else [])


def tirages(variation):
    vars_ = variation.get('variables') or []
    noms = [x['name'] for x in vars_]
    plages = [plage(x['expression'], None) for x in vars_]
    for vals in itertools.product(*plages):
        v = dict(zip(noms, vals))
        if all(evalue(c, v) for c in variation.get('conditions') or []):
            yield v


def balaye(m, vi, ci, cas, erreurs):
    var = m['variations'][vi]
    juste_tpl = var['blanks'][ci]['expectedAnswer']
    n = 0
    vus = {}
    for v in tirages(var):
        n += 1
        juste = valeur(juste_tpl, v)
        assert juste == evalue(cas['juste'], v), (vi, v)
        vals = [valeur(e['answer'], v) for e in erreurs]
        msgs = [resout(e['message'], v) for e in erreurs]
        assert juste not in vals, (m['id'][:8], vi, ci, v, juste, vals)
        assert len(set(vals)) == len(vals), (m['id'][:8], vi, ci, v, vals)
        for k, msg in enumerate(msgs):
            vus.setdefault((k, msg), v)
    return n, vus


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(x) for k, x in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}

IDS = ['b52c53d8', '164edf6b', '95ee8348', '5e702745', '0b85dc50', '76843d15', '7a0b795c', 'f26151ff',
       '298e2335']


def main():
    os.makedirs(SORTIE, exist_ok=True)
    for id8 in IDS:
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            source = json.load(f)
        m = copy.deepcopy(source)
        specs = []
        for (mid, vi, ci), cas in NUM.items():
            if mid != id8:
                continue
            var = m['variations'][vi]
            blank = var['blanks'][ci]
            assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
            erreurs = construit(cas, var)
            for e in erreurs:
                assert len(e['answer']) <= 500 and len(e['message']) <= 500, (id8, vi, ci, e)
            blank['expectedErrors'] = erreurs
            n, vus = balaye(m, vi, ci, cas, erreurs)
            print(f'{id8} v{vi} case {ci + 1} : {n} tirages, {len(vus)} (erreur, message) rencontrés')
            # Une spec par (erreur, message) rencontré : chaque branche des {{if}} est rejouée
            for (k, msg), v in sorted(vus.items(), key=lambda x: x[0][0]):
                rep = latex(valeur(erreurs[k]['answer'], v))
                if len(var['blanks']) > 1:
                    answers = [resout(b['expectedAnswer'], v).replace('\x00', '') for b in var['blanks']]
                    answers[ci] = rep
                else:
                    answers = [rep]
                specs.append(spec_json(vi, v, answers, msg))
        for (mid, vi, ci), erreurs in SYM.items():
            if mid != id8:
                continue
            blank = m['variations'][vi]['blanks'][ci]
            assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
            blank['expectedErrors'] = erreurs
            for v, rep, msg in SPECS_SYM[(mid, vi, ci)]:
                specs.append(spec_json(vi, v, [rep], msg))
        m['testSpecs'] = m.get('testSpecs', []) + specs

        # Contrôle : rien d'autre ne change que les erreurs prévues neuves et les specs ajoutées à la fin
        avant, apres = copy.deepcopy(source), copy.deepcopy(m)
        assert apres['testSpecs'][:len(avant['testSpecs'])] == avant['testSpecs'], id8
        avant.pop('testSpecs')
        apres.pop('testSpecs')
        for va, vb in zip(avant['variations'], apres['variations']):
            for ba, bb in zip(va.get('blanks', []), vb.get('blanks', [])):
                if 'expectedErrors' in bb and 'expectedErrors' not in ba:
                    bb.pop('expectedErrors')
        assert avant == apres, f'{id8} : autre chose que les erreurs prévues a changé'

        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print(len(IDS), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    main()
