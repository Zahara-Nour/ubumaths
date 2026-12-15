"""Ajoute les erreurs prévues (et leurs specs) à 9 modèles publiés repris dans les séries du chapitre
de statistiques à deux variables de 1re générale (chantier series-1gen-ajustement), exportés dans
scripts/questions/1gen-series-ajustement-publies/, et corrige l'énoncé de ffabe2ce (v1 à v3 :
`${Y}$` affichait « Y » au lieu de l'année, écart V307 → `${{Y}}$`).

Liste validée par David (phase 0, journal docs/wip/series-1gen-ajustement-progress.md, section
« Erreurs prévues des modèles publiés repris »). Seules les cases listées changent, plus l'énoncé de
ffabe2ce ; rien d'autre ne change dans les modèles : ni variables, ni conditions, ni corrections, ni
le reste des énoncés (les tirages déjà vus restent les mêmes).

Le juge compare la VALEUR. Dans chaque case, la première erreur écrite ne vaut jamais la bonne
réponse ; une erreur suivante qui peut valoir la bonne réponse, ou la valeur d'une erreur écrite
avant elle, sur un tirage est écrite en chaîne `{{if:garde!=0|erreur|repli}}` : la garde est un
produit de différences (la condition refuse `||`), en entiers (pas de comparaison de décimaux), le
repli est la valeur de la première erreur de la case (« doublon inerte » : la première écrite
l'emporte, son message est donné). Seule exception : 3fec6b41 v6, où aucune erreur d'arrondi n'est
sûre ; la première (troncature) se replie sur la valeur non arrondie, jamais juste.
Vérifié sur les tirages (générateur et juge de l'appli) par le script verifier-erreurs.mts du
scratchpad de la session : 0 collision, chaque erreur déclenche son message, les doublons ne
viennent que des replis.

Idempotent : les `expectedErrors` des cases listées sont réécrites, les specs « Erreur prévue : »
des variations traitées sont remplacées (aucun de ces modèles n'en avait en prod à l'export du
2026-12-15) ; les specs déjà publiées restent. Le remplacement de l'énoncé de ffabe2ce ne fait rien
s'il est déjà fait.

Usage : python3 docs/wip/questions/series-1gen-ajustement-publies.py scripts/questions/1gen-series-ajustement-publies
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


def chaine(*options):
    """Erreur gardée : options (garde, réponse, message), la dernière sans garde ; message None =
    celui de l'option précédente (repli en doublon inerte, son message n'est jamais lu)"""
    *gardees, (_, rep, msg) = options
    for garde, r, m in reversed(gardees):
        rep = f'{{{{if:{garde}!=0|{r}|{rep}}}}}'
        if msg is None or msg == m:
            msg = m
        else:
            msg = f'{{{{if:{garde}!=0|{m}|{msg}}}}}'
    return rep, msg


def garde(rep, repli, garde_, message, label, specs):
    """Erreur gardée, repli en doublon inerte de la première erreur de la case"""
    return e(*chaine((garde_, rep, message), (None, repli, None)), label, specs)


def nb(x):
    """Nombre tel que l'élève l'écrit : entier, décimal (virgule LaTeX) ou fraction irréductible"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return f'{float(x):.6f}'.rstrip('0').replace('.', '{,}')
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def s(vi, variables, justes, ci, reponse, message, desc):
    """Spec d'une erreur : la case ci reçoit l'erreur, les autres cases leur bonne réponse"""
    answers = [nb(r) for r in justes]
    answers[ci] = nb(reponse)
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- 2405ca31 : tableau croisé 2 × 2 d'après 12 individus --------------------------------------------
# Cases oo on / no nn (ligne 1 / ligne 2) ; toutes ≥ 1, somme 12. Une case : le total de sa ligne
# (jamais juste), la voisine de la ligne (gardée), la voisine de la colonne (gardée). Un total :
# une case seule, celle que montre le tableau (jamais juste), le total de même rang de l'autre sens
# (ligne pour colonne), le complément à 12 (le total de l'autre colonne ou ligne).
M_24_TL = "Tu as donné le total de la ligne : on ne demande qu'une case."
M_24_VL = "Tu as compté la case voisine sur la même ligne : vérifie la colonne."
M_24_VC = "Tu as compté la case voisine dans la même colonne : vérifie la ligne."
M_24_UNE_C = "Un total de colonne est la somme de toutes les cases de la colonne, pas une seule."
M_24_UNE_L = "Un total de ligne est la somme de toutes les cases de la ligne, pas une seule."
M_24_AUTRE_C = "Tu as donné le total d'une ligne : on demande le total d'une colonne."
M_24_AUTRE_L = "Tu as donné le total d'une colonne : on demande le total d'une ligne."
M_24_COMP_C = "Tu as calculé le total de l'autre colonne."
M_24_COMP_L = "Tu as calculé le total de l'autre ligne."


def individus(oo, on, no, nn):
    """Variables x1…x12, y1…y12 d'un tirage de cases oo, on, no, nn"""
    xy = [(1, 1)] * oo + [(1, 0)] * on + [(0, 1)] * no + [(0, 0)] * nn
    v = {}
    for i, (x, y) in enumerate(xy, 1):
        v[f'x{i}'] = x
        v[f'y{i}'] = y
    return v


def case_24(vi, ci, x, y, z, V, justes, vals, nom):
    """Erreurs d'une case de valeur x : voisine de ligne y, voisine de colonne z ; vals = valeurs"""
    X, Y, Z = (vals[k] for k in (x, y, z))
    tl = f'{{{{eval:{x}+{y}}}}}'
    return (vi, ci, [
        e(tl, M_24_TL, 'Total de la ligne', [s(vi, V, justes, ci, X + Y, M_24_TL, f'{nom} : total de la ligne')]),
        garde(f'{{{{{y}}}}}', tl, f'({y})-({x})', M_24_VL, 'Voisine de la ligne',
              [s(vi, V, justes, ci, Y, M_24_VL, f'{nom} : case voisine de la ligne')]),
        garde(f'{{{{{z}}}}}', tl, f'(({z})-({x}))*(({z})-({y}))*(({z})-({x})-({y}))', M_24_VC,
              'Voisine de la colonne', [s(vi, V, justes, ci, Z, M_24_VC, f'{nom} : case voisine de la colonne')])])


def total_24(vi, ci, a, b, une, autre, colonne, V, justes, vals, nom):
    """Erreurs d'un total a + b : une = la case visible, autre = (c, d) total de même rang de
    l'autre sens ; complément 12 − a − b"""
    T = vals[a] + vals[b]
    U = vals[une]
    A = vals[autre[0]] + vals[autre[1]]
    rep_autre = f'{{{{eval:{autre[0]}+{autre[1]}}}}}'
    rep_comp = f'{{{{eval:12-{a}-{b}}}}}'
    m_une, m_autre, m_comp = ((M_24_UNE_C, M_24_AUTRE_C, M_24_COMP_C) if colonne
                              else (M_24_UNE_L, M_24_AUTRE_L, M_24_COMP_L))
    une_ = f'{{{{{une}}}}}'
    return (vi, ci, [
        e(une_, m_une, 'Une seule case', [s(vi, V, justes, ci, U, m_une, f'{nom} : une seule case')]),
        garde(rep_autre, une_, f'(({autre[0]})+({autre[1]})-({a})-({b}))*(({autre[0]})+({autre[1]})-({une}))',
              m_autre, 'Ligne et colonne confondues', [s(vi, V, justes, ci, A, m_autre, f'{nom} : autre total')]),
        garde(rep_comp, une_,
              f'(12-2*(({a})+({b})))*(12-({a})-({b})-({une}))*(12-({a})-({b})-({autre[0]})-({autre[1]}))',
              m_comp, 'Complément à 12', [s(vi, V, justes, ci, 12 - T, m_comp, f'{nom} : complément à 12')])])


T1 = {'oo': 1, 'on': 2, 'no': 4, 'nn': 5}     # v1, v2
V_241 = individus(**T1)
T3 = {'oo': 1, 'on': 2, 'no': 3, 'nn': 6}     # v3
V_243 = individus(**T3)
J_240 = [T1['oo'], T1['on'], T1['no'], T1['nn']]
J_241 = [T1['oo'], T1['nn'], T1['oo'] + T1['no'], T1['oo'] + T1['on']]
J_242 = [T3['on'], T3['no'], T3['on'] + T3['nn'], T3['no'] + T3['nn']]
LOT['2405ca31'] = [
    case_24(0, 0, 'oo', 'on', 'no', V_241, J_240, T1, 'filles externes'),
    case_24(0, 1, 'on', 'oo', 'nn', V_241, J_240, T1, 'filles demi-pensionnaires'),
    case_24(0, 2, 'no', 'nn', 'oo', V_241, J_240, T1, 'garçons externes'),
    case_24(0, 3, 'nn', 'no', 'on', V_241, J_240, T1, 'garçons demi-pensionnaires'),
    case_24(1, 0, 'oo', 'on', 'no', V_241, J_241, T1, 'majeurs en compétition'),
    case_24(1, 1, 'nn', 'no', 'on', V_241, J_241, T1, 'mineurs hors compétition'),
    total_24(1, 2, 'oo', 'no', 'no', ('oo', 'on'), True, V_241, J_241, T1, 'total en compétition'),
    total_24(1, 3, 'oo', 'on', 'on', ('oo', 'no'), False, V_241, J_241, T1, 'total des majeurs'),
    case_24(2, 0, 'on', 'oo', 'nn', V_243, J_242, T3, 'carte sans promotion'),
    case_24(2, 1, 'no', 'nn', 'oo', V_243, J_242, T3, 'espèces avec promotion'),
    total_24(2, 2, 'on', 'nn', 'nn', ('no', 'nn'), True, V_243, J_242, T3, 'total sans promotion'),
    total_24(2, 3, 'no', 'nn', 'nn', ('on', 'nn'), False, V_243, J_242, T3, 'total en espèces'),
]

# --- 3fec6b41 : ajustement affine (v1, v2 Mayer ; v6 arrondis au centième) ---------------------------
# v1 : ȳ₁ = g1, x̄₁ = 2, a = k ; ȳ₁/x̄₁ = g1/2 vaut k (g1 = 2k) ou 3k (g1 = 6k) → gardée.
# v2 : ȳ₁ = g1, x̄₁ = 2,5, a = k ; ȳ₁/x̄₁ = 2g1/5 vaut 4k si g1 = 10k → gardée (jamais k).
M_3F_DIV = "Tu n'as pas divisé l'écart des ordonnées des points moyens par l'écart de leurs abscisses."
M_3F_SIGNE = "Vérifie le signe : on calcule l'écart du second point moyen moins le premier."
M_3F_ORIG = "La droite ne passe pas par l'origine : $a$ se calcule avec les deux points moyens."
M_3F_B = "Tu as pris l'ordonnée du premier point moyen : $b$ est l'ordonnée à l'origine de la droite."
M_3F_BSIGNE = "Vérifie le signe : le premier point moyen est sur la droite, donc $b=\\overline{y}_1-a\\overline{x}_1$."
M_3F_X1 = "L'abscisse du premier point moyen est ${{X}}$ : la moyenne des $x$ du premier groupe."
V_3F0 = {'g1': 8, 'k': 2, 'p1': 2, 'q1': 1, 'p2': 1, 'q2': 0}       # a = 2, b = 4
V_3F1 = {'g1': 10, 'k': 3, 'p1': 2, 'q1': 1, 'p2': 3, 'q2': 0}      # a = 3, b = 2,5
J_3F0 = [2, 4]
J_3F1 = [3, Fr(5, 2)]
M_3F_X1_0 = M_3F_X1.replace('{{X}}', '2')
M_3F_X1_1 = M_3F_X1.replace('{{X}}', '2{,}5')

# v6 : en entiers (dix-millièmes), arrondi r = round(A/100)·100. Troncature : égale à l'arrondi si
# le chiffre suivant est < 5 → repli sur la valeur non arrondie (jamais juste, A n'étant pas un
# multiple de 100). Dixième : égal à l'arrondi si son dernier chiffre est 0, à la troncature si
# floor(A/100) = 10·round(A/1000). Millième : égal à l'arrondi si son dernier chiffre est 0, à la
# valeur non arrondie si A est un multiple de 10 (troncature non prise) ; jamais au dixième ni à la
# troncature sinon (trois décimales).
M_3F_TR = "Tu as tronqué : pour arrondir au centième, regarde le chiffre des millièmes."
M_3F_EX = "Tu as recopié la valeur de la calculatrice : arrondis-la au centième."
M_3F_DX = "Tu as arrondi au dixième : on demande le centième, deux chiffres après la virgule."
M_3F_MI = "Tu as arrondi au millième : on demande le centième, deux chiffres après la virgule."


def arrondis_3f(X):
    """Les trois erreurs d'arrondi de la case de variable X"""
    gt = f'floor(mod({X},100)/50)'
    e1 = chaine((gt, f'{{{{eval:floor({X}/100)/100}}}}', M_3F_TR), (None, f'{{{{eval:{X}/10000}}}}', M_3F_EX))
    dx = f'{{{{eval:round({X}/1000)/10}}}}'
    mi = f'{{{{eval:round({X}/10)/1000}}}}'
    g_dx = f'mod(round({X}/100),10)*(round({X}/1000)*10-floor({X}/100))'
    g_mi = f'mod(round({X}/10),10)*(mod({X},10)+{gt})'
    return e1, (dx, g_dx), (mi, g_mi)


def v6_3f():
    cases = []
    for ci, X in ((0, 'A'), (1, 'B')):
        e1, (dx, g_dx), (mi, g_mi) = arrondis_3f(X)
        # Tirage où tout se déclenche (troncature ≠ arrondi), et un où la troncature est l'arrondi
        V = {'A': 23471, 'B': 150873}
        Vex = {'A': 23421, 'B': 150823}
        J = [Fr(round(V['A'] / 100), 100), Fr(round(V['B'] / 100), 100)]
        Jex = [Fr(round(Vex['A'] / 100), 100), Fr(round(Vex['B'] / 100), 100)]
        n = V[X]
        cases.append((5, ci, [
            e(*e1, 'Troncature', [s(5, V, J, ci, Fr(n // 100, 100), M_3F_TR, f'{X} tronqué au centième'),
                                  s(5, Vex, Jex, ci, Fr(Vex[X], 10000), M_3F_EX, f'{X} non arrondi')]),
            garde(dx, e1[0], g_dx, M_3F_DX, 'Arrondi au dixième',
                  [s(5, V, J, ci, Fr(round(n / 1000), 10), M_3F_DX, f'{X} arrondi au dixième')]),
            garde(mi, e1[0], g_mi, M_3F_MI, 'Arrondi au millième',
                  [s(5, V, J, ci, Fr(round(n / 10), 1000), M_3F_MI, f'{X} arrondi au millième')])]))
    return cases


LOT['3fec6b41'] = [
    (0, 0, [e('{{eval:3*k}}', M_3F_DIV, 'Écart non divisé', [s(0, V_3F0, J_3F0, 0, 6, M_3F_DIV, '3k')]),
            e('{{eval:-k}}', M_3F_SIGNE, 'Signe', [s(0, V_3F0, J_3F0, 0, -2, M_3F_SIGNE, '−k')]),
            garde('{{eval:g1/2}}', '{{eval:3*k}}', '((g1)-2*(k))*((g1)-6*(k))', M_3F_ORIG,
                  'Droite par l’origine', [s(0, V_3F0, J_3F0, 0, 4, M_3F_ORIG, 'ȳ₁/x̄₁')])]),
    (0, 1, [e('{{g1}}', M_3F_B, 'b pris pour ȳ₁', [s(0, V_3F0, J_3F0, 1, 8, M_3F_B, 'ȳ₁')]),
            e('{{eval:g1+2*k}}', M_3F_BSIGNE, 'Signe', [s(0, V_3F0, J_3F0, 1, 12, M_3F_BSIGNE, 'ȳ₁ + 2a')]),
            e('{{eval:g1-k}}', M_3F_X1_0, 'x̄₁ pris pour 1', [s(0, V_3F0, J_3F0, 1, 6, M_3F_X1_0, 'ȳ₁ − a')])]),
    (1, 0, [e('{{eval:4*k}}', M_3F_DIV, 'Écart non divisé', [s(1, V_3F1, J_3F1, 0, 12, M_3F_DIV, '4k')]),
            e('{{eval:-k}}', M_3F_SIGNE, 'Signe', [s(1, V_3F1, J_3F1, 0, -3, M_3F_SIGNE, '−k')]),
            garde('{{eval:2*g1/5}}', '{{eval:4*k}}', '(g1)-10*(k)', M_3F_ORIG,
                  'Droite par l’origine', [s(1, V_3F1, J_3F1, 0, 4, M_3F_ORIG, 'ȳ₁/x̄₁')])]),
    (1, 1, [e('{{g1}}', M_3F_B, 'b pris pour ȳ₁', [s(1, V_3F1, J_3F1, 1, 10, M_3F_B, 'ȳ₁')]),
            e('{{eval:g1+5*k/2}}', M_3F_BSIGNE, 'Signe', [s(1, V_3F1, J_3F1, 1, Fr(35, 2), M_3F_BSIGNE, 'ȳ₁ + 2,5a')]),
            e('{{eval:g1-2*k}}', M_3F_X1_1, 'x̄₁ pris pour 2', [s(1, V_3F1, J_3F1, 1, 4, M_3F_X1_1, 'ȳ₁ − 2a')])]),
] + v6_3f()

# --- 62105594 : fréquence marginale (effectif total 200) --------------------------------------------
# v1 : la part parmi les filles peut valoir la bonne réponse ou l'effectif t2 → gardée.
M_62_EFF = "Tu as donné l'effectif : divise-le par l'effectif total, puis exprime-le en pourcentage."
M_62_FREQ = "Tu as donné la fréquence : on demande un pourcentage, multiplie par $100$."
M_62_FIL = "Tu as calculé la part parmi les filles seulement : on demande la part parmi tous les élèves."
M_62_FG = "Tu as divisé par le nombre de garçons : la fréquence se calcule sur l'effectif total."
M_62_EFF2 = "Tu as donné l'effectif des filles : divise-le par l'effectif total."
M_62_POUR = "Tu as donné un pourcentage : une fréquence est un nombre entre $0$ et $1$."
V_62 = {'f1': 30, 'f2': 34, 'f3': 16, 'g1': 25, 'g2': 30}     # t2 = 64, tf = 80
LOT['62105594'] = [
    (0, 0, [e('{{t2}}', M_62_EFF, 'Effectif', [s(0, V_62, [32], 0, 64, M_62_EFF, 'effectif t₂')]),
            e('{{eval:(t2)/200}}', M_62_FREQ, 'Fréquence au lieu du pourcentage',
              [s(0, V_62, [32], 0, Fr(32, 100), M_62_FREQ, 'fréquence t₂/200')]),
            garde('{{eval:100*(f2)/(tf)}}', '{{t2}}', '(200*(f2)-(tf)*(t2))*(100*(f2)-(tf)*(t2))', M_62_FIL,
                  'Parmi les filles', [s(0, V_62, [32], 0, Fr(85, 2), M_62_FIL, 'part parmi les filles')])]),
    (1, 0, [e('{{eval:(tf)/(tg)}}', M_62_FG, 'Filles ÷ garçons', [s(1, V_62, [Fr(2, 5)], 0, Fr(2, 3), M_62_FG, 'tf/tg')]),
            e('{{tf}}', M_62_EFF2, 'Effectif', [s(1, V_62, [Fr(2, 5)], 0, 80, M_62_EFF2, 'effectif tf')]),
            e('{{eval:100*(tf)/(nt)}}', M_62_POUR, 'Pourcentage', [s(1, V_62, [Fr(2, 5)], 0, 40, M_62_POUR, '100 × fréquence')])]),
]

# --- 89e928a4 : compléter un tableau croisé 2 × 3 (cases de 8 à 60) ---------------------------------
M_89_T3 = "Tu as donné le total des internes : retranches-en les garçons internes."
M_89_UNE = "Tu n'as retranché qu'une case : retranche du total des filles les deux autres cases."
M_89_G3 = "Tu as donné les garçons internes : on demande les filles internes."
M_89_NT = "Tu as donné l'effectif total : le total des garçons est la somme de la ligne Garçons."
M_89_DEUX_G = "Tu as oublié une case : le total des garçons est la somme des trois cases de sa ligne."
M_89_TF = "Tu as donné le total des filles : on demande celui des garçons."
M_89_NT2 = "Tu as donné l'effectif total : le total des filles est la somme de la ligne Filles."
M_89_DEUX_F = "Tu as oublié une case : le total des filles est la somme des trois cases de sa ligne."
M_89_TG = "Tu as donné le total des garçons : on demande celui des filles."
M_89_TG2 = "Tu as donné le total des garçons : retranches-en les deux autres cases de la ligne."
M_89_UNE2 = "Tu n'as retranché qu'une case : retranche du total des garçons les deux autres cases."
M_89_F1 = "Tu as donné les filles externes : on demande les garçons externes."
M_89_F1S = "Tu as compté les filles externes seulement : ajoute les garçons externes."
M_89_TF2 = "Tu as donné le total des filles : on demande le total de la colonne Externe."
M_89_NTT = "Tu n'as retranché qu'une colonne : retranche de l'effectif total les deux autres colonnes."
V_890 = {'f1': 40, 'f2': 55, 'f3': 15, 'g1': 35, 'g2': 45, 'g3': 20}  # tf 110, tg 100, nt 210
V_891 = {'f1': 40, 'f2': 50, 'f3': 15, 'g1': 35, 'g2': 45, 'g3': 20}  # tf 105, t1 75, t2 95, nt 205
J_890 = [15, 100]
J_891 = [105, 35, 75]
LOT['89e928a4'] = [
    (0, 0, [e('{{t3}}', M_89_T3, 'Total des internes', [s(0, V_890, J_890, 0, 35, M_89_T3, 'total des internes')]),
            garde('{{eval:(tf)-(f1)}}', '{{t3}}', '(g3)-(f2)', M_89_UNE, 'Une seule case retranchée',
                  [s(0, V_890, J_890, 0, 70, M_89_UNE, 'total des filles − une case')]),
            garde('{{g3}}', '{{t3}}', '((g3)-(f3))*((g3)-(f2)-(f3))', M_89_G3, 'Garçons internes',
                  [s(0, V_890, J_890, 0, 20, M_89_G3, 'garçons internes')])]),
    (0, 1, [e('{{nt}}', M_89_NT, 'Effectif total', [s(0, V_890, J_890, 1, 210, M_89_NT, 'effectif total')]),
            e('{{eval:(g1)+(g2)}}', M_89_DEUX_G, 'Deux cases', [s(0, V_890, J_890, 1, 80, M_89_DEUX_G, 'deux cases')]),
            garde('{{tf}}', '{{nt}}', '((tf)-(tg))*((tf)-(g1)-(g2))', M_89_TF, 'Total des filles',
                  [s(0, V_890, J_890, 1, 110, M_89_TF, 'total des filles')])]),
    (1, 0, [e('{{nt}}', M_89_NT2, 'Effectif total', [s(1, V_891, J_891, 0, 205, M_89_NT2, 'effectif total')]),
            e('{{eval:(f1)+(f2)}}', M_89_DEUX_F, 'Deux cases', [s(1, V_891, J_891, 0, 90, M_89_DEUX_F, 'deux cases')]),
            garde('{{tg}}', '{{nt}}', '((tg)-(tf))*((tg)-(f1)-(f2))', M_89_TG, 'Total des garçons',
                  [s(1, V_891, J_891, 0, 100, M_89_TG, 'total des garçons')])]),
    (1, 1, [e('{{tg}}', M_89_TG2, 'Total des garçons', [s(1, V_891, J_891, 1, 100, M_89_TG2, 'total des garçons')]),
            e('{{eval:(tg)-(g2)}}', M_89_UNE2, 'Une seule case retranchée',
              [s(1, V_891, J_891, 1, 55, M_89_UNE2, 'total des garçons − une case')]),
            garde('{{f1}}', '{{tg}}', '((f1)-(g1))*((f1)-(g1)-(g3))*((f1)-(tg))', M_89_F1, 'Filles externes',
                  [s(1, V_891, J_891, 1, 40, M_89_F1, 'filles externes')])]),
    (1, 2, [e('{{f1}}', M_89_F1S, 'Filles externes seules', [s(1, V_891, J_891, 2, 40, M_89_F1S, 'filles externes seules')]),
            e('{{eval:(nt)-(t2)}}', M_89_NTT, 'Une seule colonne retranchée',
              [s(1, V_891, J_891, 2, 110, M_89_NTT, 'effectif total − une colonne')]),
            garde('{{tf}}', '{{f1}}', '((tf)-(t1))*((tf)-(nt)+(t2))', M_89_TF2, 'Total des filles',
                  [s(1, V_891, J_891, 2, 105, M_89_TF2, 'total des filles')])]),
]

# --- 9852d62c : diagramme circulaire (v1 angle, v2 effectif d'après l'angle) ------------------------
# L'effectif bm (v1) et 3,6·cm (v2) valent le pourcentage ou l'angle quand l'effectif total dm = 100.
M_98_POUR = "Tu as calculé un pourcentage : le disque entier fait $360^\\circ$, pas $100$."
M_98_DEMI = "Le disque entier fait $360^\\circ$, pas $180^\\circ$."
M_98_EFF = "Tu as donné l'effectif : l'angle d'un secteur est proportionnel à l'effectif, le tout faisant $360^\\circ$."
M_98_ANG = "Tu as donné l'angle : l'effectif lui est proportionnel, $360^\\circ$ pour tous les élèves."
M_98_PART = "Tu as calculé la part des élèves : multiplie-la par l'effectif total."
M_98_POUR2 = "L'angle n'est pas un pourcentage : le disque entier fait $360^\\circ$, pas $100$."
V_980 = {'d': 12, 'm': 2, 'a': 2, 'b': 3, 'c': 4}     # 90°
V_981 = {'d': 12, 'm': 3, 'a': 2, 'b': 1, 'c': 5}     # 15 élèves, 150°
LOT['9852d62c'] = [
    (0, 0, [e('{{eval:100*b/d}}', M_98_POUR, 'Pourcentage', [s(0, V_980, [90], 0, 25, M_98_POUR, 'pourcentage')]),
            e('{{eval:180*b/d}}', M_98_DEMI, 'Demi-tour', [s(0, V_980, [90], 0, 45, M_98_DEMI, '180 × part')]),
            garde('{{eval:b*m}}', '{{eval:100*b/d}}', '(d)*(m)-100', M_98_EFF, 'Effectif',
                  [s(0, V_980, [90], 0, 6, M_98_EFF, 'effectif')])]),
    (1, 0, [e('{{eval:360*c/d}}', M_98_ANG, 'Angle', [s(1, V_981, [15], 0, 150, M_98_ANG, 'angle')]),
            e('{{eval:c/d}}', M_98_PART, 'Part seule', [s(1, V_981, [15], 0, Fr(5, 12), M_98_PART, 'part seule')]),
            garde('{{eval:36*c*m/10}}', '{{eval:360*c/d}}', '(d)*(m)-100', M_98_POUR2, 'Angle pris pour un pourcentage',
                  [s(1, V_981, [15], 0, 54, M_98_POUR2, 'angle pris pour un pourcentage')])]),
]

# --- 9bedbaf4 : comparer deux groupes (v1 % des filles à vélo, v4 garçons en bus) -------------------
M_9B_TOUS = "Tu as divisé par l'effectif de tous les élèves : on demande le pourcentage parmi les filles."
M_9B_CYC = "Tu as calculé la part des filles parmi les cyclistes : on demande la part des cyclistes parmi les filles."
M_9B_EFF = "Tu as donné l'effectif : rapporte-le au nombre de filles, en pourcentage."
M_9B_POUR = "Tu as recopié le pourcentage : applique-le au nombre de garçons, ${{T2}}$."
M_9B_PAS = "Tu as compté les garçons qui ne viennent pas en bus."
M_9B_FIL = "Tu as lu le diagramme des filles : on demande les garçons."
V_9B0 = {'T1': 20, 'f1': 6, 'f2': 9, 'T2': 20, 'g1': 10, 'g2': 8}     # 30 %
V_9B3 = {'T1': 20, 'f1': 6, 'f2': 9, 'T2': 25, 'g1': 10, 'g2': 8}     # 8 garçons
LOT['9bedbaf4'] = [
    (0, 0, [e('{{eval:100*f1/(T1+T2)}}', M_9B_TOUS, 'Tous les élèves',
              [s(0, V_9B0, [30], 0, 15, M_9B_TOUS, '% sur tous les élèves')]),
            garde('{{eval:100*f1/(f1+g1)}}', '{{eval:100*f1/(T1+T2)}}', '(T1)-(f1)-(g1)', M_9B_CYC,
                  'Parmi les cyclistes', [s(0, V_9B0, [30], 0, Fr(75, 2), M_9B_CYC, 'part parmi les cyclistes')]),
            garde('{{f1}}', '{{eval:100*f1/(T1+T2)}}', '(T1)+(T2)-100', M_9B_EFF, 'Effectif',
                  [s(0, V_9B0, [30], 0, 6, M_9B_EFF, 'effectif')])]),
    (3, 0, [e('{{eval:100*g2/T2}}', M_9B_POUR, 'Pourcentage recopié',
              [s(3, V_9B3, [8], 0, 32, M_9B_POUR.replace('{{T2}}', '25'), 'pourcentage lu')]),
            garde('{{eval:T2-g2}}', '{{eval:100*g2/T2}}', '((T2)-2*(g2))*((T2)*(T2)-(T2)*(g2)-100*(g2))', M_9B_PAS,
                  'Pas en bus', [s(3, V_9B3, [8], 0, 17, M_9B_PAS, 'garçons pas en bus')]),
            garde('{{f2}}', '{{eval:100*g2/T2}}', '((f2)-(g2))*((f2)*(T2)-100*(g2))*((f2)-(T2)+(g2))', M_9B_FIL,
                  'Filles en bus', [s(3, V_9B3, [8], 0, 9, M_9B_FIL, 'filles en bus')])]),
]

# --- b6ab5599 : tableau croisé et fréquence conditionnelle (fi = ar, pf = 5r) ------------------------
# pf vaut fi si a = 5 ; fx vaut fi si r = 10 ; ti − fx vaut gi si fi = fx (r = 10).
M_B6_REC = "Tu as recopié le pourcentage : calcule ${{pf}}\\,\\%$ du nombre de filles."
M_B6_NT = "Le pourcentage porte sur les filles : calcule ${{pf}}\\,\\%$ de ${{tf}}$, pas de tout le lycée."
M_B6_FX = "Tu as calculé les filles externes : ${{pf}}\\,\\%$ des filles sont internes."
M_B6_TI = "Tu as donné le total des internes : retranches-en les filles internes."
M_B6_TIFX = "Tu as retranché les filles externes : retranche les filles internes."
M_B6_GX = "Tu as donné les garçons externes : on demande les garçons internes."
M_B6_TX = "Tu as donné le total des externes : retranches-en les filles externes."
M_B6_TG = "Tu as donné le total des garçons : retranches-en les garçons internes."
M_B6_FX2 = "Tu as donné les filles externes : on demande les garçons externes."
V_B6 = {'a': 3, 'r': 8, 'b': 5, 'gi': 30}     # pf 40, tf 60, fi 24, fx 36, tg 100, gx 70, ti 54, tx 106
J_B6 = [24, 30, 70]


def b6(m):
    return m.replace('{{pf}}', '40').replace('{{tf}}', '60')


LOT['b6ab5599'] = [
    (0, 0, [e('{{eval:(pf)*(nt)/100}}', M_B6_NT, 'Pourcentage de tout le lycée',
              [s(0, V_B6, J_B6, 0, 64, b6(M_B6_NT), 'pf % de l’effectif total')]),
            garde('{{pf}}', '{{eval:(pf)*(nt)/100}}', '(a)-5', M_B6_REC, 'Pourcentage recopié',
                  [s(0, V_B6, J_B6, 0, 40, b6(M_B6_REC), 'pourcentage recopié')]),
            garde('{{fx}}', '{{eval:(pf)*(nt)/100}}', '((r)-10)*((fx)-(pf))*(100*(fx)-(pf)*(nt))', M_B6_FX,
                  'Filles externes', [s(0, V_B6, J_B6, 0, 36, b6(M_B6_FX), 'filles externes')])]),
    (0, 1, [e('{{ti}}', M_B6_TI, 'Total des internes', [s(0, V_B6, J_B6, 1, 54, M_B6_TI, 'total des internes')]),
            garde('{{eval:(ti)-(fx)}}', '{{ti}}', '(r)-10', M_B6_TIFX, 'Filles externes retranchées',
                  [s(0, V_B6, J_B6, 1, 18, M_B6_TIFX, 'total des internes − filles externes')]),
            garde('{{gx}}', '{{ti}}', '((tg)-2*(gi))*((gx)-(ti))*((gx)-(ti)+(fx))', M_B6_GX, 'Garçons externes',
                  [s(0, V_B6, J_B6, 1, 70, M_B6_GX, 'garçons externes')])]),
    (0, 2, [e('{{tx}}', M_B6_TX, 'Total des externes', [s(0, V_B6, J_B6, 2, 106, M_B6_TX, 'total des externes')]),
            garde('{{tg}}', '{{tx}}', '(tg)-(tx)', M_B6_TG, 'Total des garçons',
                  [s(0, V_B6, J_B6, 2, 100, M_B6_TG, 'total des garçons')]),
            garde('{{fx}}', '{{tx}}', '((fx)-(gx))*((fx)-(tg))', M_B6_FX2, 'Filles externes',
                  [s(0, V_B6, J_B6, 2, 36, M_B6_FX2, 'filles externes')])]),
]

# --- eb0dcd85 : lire un tableau croisé (cases de 8 à 60) --------------------------------------------
M_EB_T2 = "Tu as donné le total de la colonne : on demande les filles seulement."
M_EB_TF = "Tu as donné le total des filles : on demande seulement les demi-pensionnaires."
M_EB_G2 = "Tu as lu la case des garçons : les filles sont sur la ligne Filles."
M_EB_F3 = "Tu as compté les filles internes seulement : ajoute les garçons internes."
M_EB_NT = "Tu as donné l'effectif total : on demande les internes seulement."
M_EB_G3 = "Tu as compté les garçons internes seulement : ajoute les filles internes."
M_EB_TFS = "Tu as compté les filles seulement : ajoute les garçons."
M_EB_COL = "Tu as oublié une colonne : additionne les six cases du tableau."
M_EB_TGS = "Tu as compté les garçons seulement : ajoute les filles."
V_EB = {'f1': 40, 'f2': 55, 'f3': 15, 'g1': 35, 'g2': 45, 'g3': 20}   # t2 100, tf 110, t3 35, nt 210
LOT['eb0dcd85'] = [
    (0, 0, [e('{{t2}}', M_EB_T2, 'Total de la colonne', [s(0, V_EB, [55], 0, 100, M_EB_T2, 'total de la colonne')]),
            garde('{{tf}}', '{{t2}}', '(tf)-(t2)', M_EB_TF, 'Total des filles',
                  [s(0, V_EB, [55], 0, 110, M_EB_TF, 'total des filles')]),
            garde('{{g2}}', '{{t2}}', '((g2)-(f2))*((g2)-(tf))', M_EB_G2, 'Garçons',
                  [s(0, V_EB, [55], 0, 45, M_EB_G2, 'garçons demi-pensionnaires')])]),
    (1, 0, [e('{{f3}}', M_EB_F3, 'Filles seules', [s(1, V_EB, [35], 0, 15, M_EB_F3, 'filles internes')]),
            e('{{nt}}', M_EB_NT, 'Effectif total', [s(1, V_EB, [35], 0, 210, M_EB_NT, 'effectif total')]),
            garde('{{g3}}', '{{f3}}', '(g3)-(f3)', M_EB_G3, 'Garçons seuls',
                  [s(1, V_EB, [35], 0, 20, M_EB_G3, 'garçons internes')])]),
    (2, 0, [e('{{tf}}', M_EB_TFS, 'Filles seules', [s(2, V_EB, [210], 0, 110, M_EB_TFS, 'total des filles')]),
            garde('{{eval:(t1)+(t2)}}', '{{tf}}', '(t1)+(t2)-(tf)', M_EB_COL, 'Une colonne oubliée',
                  [s(2, V_EB, [210], 0, 175, M_EB_COL, 'deux colonnes')]),
            garde('{{tg}}', '{{tf}}', '((tg)-(tf))*((tg)-(t1)-(t2))', M_EB_TGS, 'Garçons seuls',
                  [s(2, V_EB, [210], 0, 100, M_EB_TGS, 'total des garçons')])]),
]

# --- ed96107e : fréquence conditionnelle (v1 % de garçons demi-pensionnaires, v2 filles externes) ----
# v1 : g2 = kq, pg = 5q ; g2 vaut pg si k = 5 ; la part parmi les demi-pensionnaires vaut pg si
# t2 = tg ; g2 vaut 100g2/nt si nt = 100, 100g2/t2 si t2 = 100.
M_ED_NT = "Tu as divisé par l'effectif total : on demande le pourcentage parmi les garçons."
M_ED_DP = ("Tu as calculé la part des garçons parmi les demi-pensionnaires : on demande la part des"
           " demi-pensionnaires parmi les garçons.")
M_ED_EFF = "Tu as donné l'effectif : rapporte-le au nombre de garçons, en pourcentage."
M_ED_NT2 = "Tu as divisé par l'effectif total : on demande la fréquence parmi les externes."
M_ED_TF = "Tu as divisé par le nombre de filles : on demande la part des filles parmi les externes."
M_ED_G = "Tu as calculé la fréquence des garçons : on demande celle des filles."
V_ED0 = {'f1': 30, 'f2': 12, 'f3': 38, 'k': 4, 'q': 9, 'g1': 20}     # tg 80, g2 36, t2 48, nt 160 : 45 %
V_ED1 = {'f1': 30, 'f2': 20, 'f3': 10, 'g1': 20, 'g2': 36, 'g3': 24}  # t1 50, tf 60, nt 140 : 3/5
J_ED1 = [Fr(3, 5)]
LOT['ed96107e'] = [
    (0, 0, [e('{{eval:100*(g2)/(nt)}}', M_ED_NT, 'Effectif total', [s(0, V_ED0, [45], 0, Fr(45, 2), M_ED_NT, '÷ effectif total')]),
            garde('{{eval:100*(g2)/(t2)}}', '{{eval:100*(g2)/(nt)}}', '(t2)-(tg)', M_ED_DP, 'Parmi les demi-pensionnaires',
                  [s(0, V_ED0, [45], 0, 75, M_ED_DP, 'part parmi les demi-pensionnaires')]),
            garde('{{g2}}', '{{eval:100*(g2)/(nt)}}', '((k)-5)*((nt)-100)*((t2)-100)', M_ED_EFF, 'Effectif',
                  [s(0, V_ED0, [45], 0, 36, M_ED_EFF, 'effectif')])]),
    (1, 0, [e('{{eval:(f1)/(nt)}}', M_ED_NT2, 'Effectif total', [s(1, V_ED1, J_ED1, 0, Fr(3, 14), M_ED_NT2, '÷ effectif total')]),
            garde('{{eval:(f1)/(tf)}}', '{{eval:(f1)/(nt)}}', '(tf)-(t1)', M_ED_TF, 'Parmi les filles',
                  [s(1, V_ED1, J_ED1, 0, Fr(1, 2), M_ED_TF, 'filles externes ÷ filles')]),
            garde('{{eval:(g1)/(t1)}}', '{{eval:(f1)/(nt)}}', '((g1)*(tf)-(f1)*(t1))*((g1)*(nt)-(f1)*(t1))', M_ED_G,
                  'Fréquence des garçons', [s(1, V_ED1, J_ED1, 0, Fr(2, 5), M_ED_G, 'garçons externes ÷ externes')])]),
]


# --- Énoncé de ffabe2ce (V307) -----------------------------------------------------------------------

def enonce_ffabe2ce(m):
    n = 0
    for v in m['variations'][:3]:
        if '${Y}$' in v['statement']:
            v['statement'] = v['statement'].replace('${Y}$', '${{Y}}$')
            n += 1
    for v in m['variations']:
        if '${Y}$' in v['statement']:
            raise SystemExit('ffabe2ce : ${Y}$ hors des variations 1 à 3')
    return n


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


for id8, cases in LOT.items():
    chemin = chemin_de(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = [sp for _, _, erreurs in cases for x in erreurs for sp in x['specs']]
    # Specs « Erreur prévue : » des variations traitées : celles d'un passage précédent, remplacées
    traitees = {vi for vi, _, _ in cases}
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp.get('variationIndex', 0) in traitees)]
    total = 0
    for vi, ci, erreurs in cases:
        case = m['variations'][vi]['blanks'][ci]
        case['expectedErrors'] = [{'answer': x['answer'], 'message': x['message'], 'label': x['label']}
                                  for x in erreurs]
        for x in erreurs:
            if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                raise SystemExit(f"{id8} v{vi + 1} case {ci + 1} : erreur trop longue ({x['label']})")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    ecrire(chemin, m)
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')

chemin = chemin_de('ffabe2ce')
with open(chemin, encoding='utf-8') as f:
    m = json.load(f)
n = enonce_ffabe2ce(m)
ecrire(chemin, m)
print('ffabe2ce', n, 'énoncés corrigés')
