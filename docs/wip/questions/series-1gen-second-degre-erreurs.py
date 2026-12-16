"""Ajoute les erreurs prévues (et leurs specs) à 12 modèles publiés repris dans les séries du chapitre
« Trouver un sommet : les fonctions du second degré » de 1re générale (chantier
series-1gen-second-degre), exportés dans scripts/questions/1gen-series-second-degre-erreurs/.

Liste validée par David (phase 0, journal docs/wip/series-1gen-second-degre-progress.md, section
« Phase 0 des erreurs prévues des 12 modèles publiés »). Seules les cases listées changent : rien
d'autre ne change dans les modèles, ni énoncés, ni variables, ni conditions, ni corrections (les
tirages déjà vus restent les mêmes). Les cases d'un tableau à compléter (e539088a, 82e40d16,
5397c20f) reçoivent une entrée `blanks` par cellule cachée (`expectedAnswer: ''`, la réponse vient
du tableau) ; seules les cases valeur portent des erreurs.

Le juge compare la VALEUR. Dans chaque case, la première erreur écrite ne vaut jamais la bonne
réponse ; une erreur suivante qui peut valoir la bonne réponse, ou la valeur d'une erreur écrite
avant elle, sur un tirage est écrite en chaîne `{{if:garde!=0|erreur|repli}}` : la garde est un
produit de différences (la condition refuse `||`), en entiers, le repli est la valeur de la
première erreur de la case (« doublon inerte » : la première écrite l'emporte, son message est
donné). Quand la première erreur elle-même peut valoir la bonne réponse (493adeb4 v1, 56b1803f v3,
e539088a v1 : abscisse nulle), elle se replie sur le demi-écart des racines, jamais juste, avec son
message. Exceptions assumées (pas de repli faux possible), ignorées par le juge
(`expected-errors.ts` : une réponse juste n'est jamais une erreur) et par le QCM (`usableErrors`) :
5397c20f, l'opposé d'une racine nulle (v1 à v3) et l'ordonnée à l'origine d'une droite qui passe
par O (v3). 0113c53d v3 et v4 (a = ±1) : −b/2 vaut toujours la bonne réponse ou b/(2a), il n'est
pas écrit (deux erreurs).
Vérifié sur les tirages (générateur et juge de l'appli) par le script verifier-erreurs.mts du
scratchpad de la session.

Idempotent : les `expectedErrors` des cases listées sont réécrites, les specs « Erreur prévue : »
des variations traitées sont remplacées (aucun de ces modèles n'en avait en prod à l'export du
2026-12-16) ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-1gen-second-degre-erreurs.py scripts/questions/1gen-series-second-degre-erreurs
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
    """Erreur gardée, repli en doublon inerte de la première erreur de la case (son message n'est
    jamais lu : la première écrite l'emporte)"""
    return e(si(garde_, rep, repli), message, label, specs)


def ev(expr):
    return f'{{{{eval:{expr}}}}}'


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


def fact(a, p, q):
    """a(x − p)(x − q) écrit par l'élève"""
    def f(r):
        return 'x' if r == 0 else (f'(x-{r})' if r > 0 else f'(x+{-r})')
    c = '' if a == 1 else ('-' if a == -1 else str(a))
    return f'{c}{f(p)}{f(q)}'


def intervalle(g, a, b, d):
    return f'{g}{a};{b}{d}'


# id8 → {'cases': [(variation, case, [erreurs])], 'tableaux': {variation: nombre de cellules}}
LOT = {}

# --- Messages communs --------------------------------------------------------------------------------
M_DIV2 = "Tu as additionné les racines sans diviser par $2$ : l'axe passe par leur milieu."
M_DEMI = "Tu as pris la moitié de l'écart entre les racines : l'axe passe par leur milieu."
M_SIGNES = "Attention aux signes : le facteur $(x-x_1)$ s'annule en $x_1$, pas en $-x_1$."

# --- f81b8735 : axe de symétrie, sans formule ---------------------------------------------------------
# v1 a(x − r)(x − s), axe (r + s)/2, r + s ≠ 0 : −(r + s)/2 et r + s jamais justes ; (s − r)/2 vaut
# l'axe si r = 0, son opposé si s = 0, r + s si s = −3r.
M_F8_V2C = ("Tu as donné l'ordonnée à l'origine : la parabole est symétrique par rapport à l'axe des"
            " ordonnées, d'équation $x=0$.")
M_F8_V2MC = "L'axe ne dépend pas du terme constant : deux nombres opposés ont la même image, l'axe est $x=0$."
M_F8_V2A = "Tu as donné le coefficient de $x^2$ : il dit l'orientation de la parabole, pas son axe."
M_F8_U = "Le facteur $({{u}}-x)$ s'annule en ${{u}}$, pas en ${{eval:-u}}$."
M_F8_V = "Le facteur $(x{{eval:v;+}})$ s'annule en ${{eval:-v}}$, pas en ${{v}}$."
V_F80 = {'a': 2, 'r': 1, 's': 5}               # axe 3
V_F81 = {'a': -3, 'c': 5}                      # axe 0
V_F82 = {'k': 2, 'u': 5, 'v': 1}               # axe 2
E_F8_SIG = ev('-(r+s)/2')
E_F8_U = ev('(-u-v)/2')
LOT['f81b8735'] = {'cases': [
    (0, 0, [e(E_F8_SIG, M_SIGNES, 'Signes des racines', [s(0, V_F80, [3], 0, -3, M_SIGNES, 'signes des racines')]),
            e(ev('r+s'), M_DIV2, 'Division par 2 oubliée', [s(0, V_F80, [3], 0, 6, M_DIV2, 'r + s')]),
            garde(ev('(s-r)/2'), E_F8_SIG, '(r)*(s)*((s)+3*(r))', M_DEMI, 'Demi-écart',
                  [s(0, V_F80, [3], 0, 2, M_DEMI, 'demi-écart')])]),
    (1, 0, [e('{{c}}', M_F8_V2C, 'Terme constant', [s(1, V_F81, [0], 0, 5, M_F8_V2C, 'terme constant')]),
            e(ev('-c'), M_F8_V2MC, 'Opposé du terme constant', [s(1, V_F81, [0], 0, -5, M_F8_V2MC, 'opposé de c')]),
            garde('{{a}}', '{{c}}', '((a)-(c))*((a)+(c))', M_F8_V2A, 'Coefficient de x²',
                  [s(1, V_F81, [0], 0, -3, M_F8_V2A, 'coefficient de x²')])]),
    (2, 0, [e(E_F8_U, M_F8_U, 'Racine de u − x', [s(2, V_F82, [2], 0, -3, M_F8_U, 'racine de u − x lue −u')]),
            e(ev('(u+v)/2'), M_F8_V, 'Racine de x + v', [s(2, V_F82, [2], 0, 3, M_F8_V, 'racine de x + v lue v')]),
            garde(ev('u-v'), E_F8_U, '((v)-3*(u))*((u)-3*(v))', M_DIV2, 'Division par 2 oubliée',
                  [s(2, V_F82, [2], 0, 4, M_DIV2, 'u − v')])]),
]}


# --- Sommet par la symétrie : 493adeb4 v1, 56b1803f v3, e539088a v1 -----------------------------------
# f(x) = a(x − r)(x − s), abscisse α = milieu, demi-écart h (≥ 1), ordonnée −a·h².
# Abscisse : −α (juste si α = 0 → repli sur h, jamais juste, son message) ; r + s = 2α (juste ou égale
# à −α si α = 0) ; h (juste si h = α, égale à −α si h = −α, à 2α si h = 2α ; égale au repli si α = 0).
# Ordonnée : a·h² jamais juste ; −h² juste si a = 1, égale à a·h² si a = −1 ; f(0) = a·r·s juste si
# α = 0, jamais a·h², égale à −h² si a·r·s = −h².
M_SO_SIG = "Attention au signe : l'abscisse du sommet est le milieu des racines ${{r}}$ et ${{s}}$."
M_SO_DIV2 = "Tu as additionné les racines sans diviser par $2$ : le sommet est sur l'axe, au milieu des racines."
M_SO_DEMI = "Tu as pris la moitié de l'écart entre les racines : l'abscisse du sommet est leur milieu."
M_SO_OSIG = "Attention au signe : l'ordonnée du sommet est l'image de son abscisse, calcule-la facteur par facteur."
M_SO_COEF = "Tu as oublié le coefficient ${{a}}$ devant les parenthèses : l'ordonnée du sommet est l'image de son abscisse."
M_SO_F0 = "Tu as calculé l'image de $0$ : l'ordonnée du sommet est l'image de son abscisse ${{%s}}$."


def sommet(vi, al, h, V, justes, ca, co, img0):
    """Cases ca (abscisse, variable al) et co (ordonnée −a·h²) ; img0 = a·r·s en entiers"""
    J = justes
    A, H = V[al], V[h]
    E1 = si(al, ev(f'-({al})'), '{{%s}}' % h)
    M1 = si(al, M_SO_SIG, M_SO_DEMI)
    M_F0 = M_SO_F0 % al
    O1 = ev(f'a*({h})^2')
    a, r, s_ = V['a'], V['r'], V['s']
    return [
        (vi, ca, [e(E1, M1, 'Signe de l\'abscisse', [s(vi, V, J, ca, -A, M_SO_SIG, 'signe de l\'abscisse')]),
                  garde(ev(f'2*({al})'), E1, al, M_SO_DIV2, 'Division par 2 oubliée',
                        [s(vi, V, J, ca, 2 * A, M_SO_DIV2, 'somme des racines')]),
                  garde('{{%s}}' % h, E1, f'({al})*(({h})-({al}))*(({h})+({al}))*(({h})-2*({al}))', M_SO_DEMI,
                        'Demi-écart', [s(vi, V, J, ca, H, M_SO_DEMI, 'demi-écart')])]),
        (vi, co, [e(O1, M_SO_OSIG, 'Signe de l\'ordonnée', [s(vi, V, J, co, a * H * H, M_SO_OSIG, 'signe de l\'ordonnée')]),
                  garde(ev(f'-({h})^2'), O1, '((a)-1)*((a)+1)', M_SO_COEF, 'Coefficient oublié',
                        [s(vi, V, J, co, -H * H, M_SO_COEF, 'coefficient oublié')]),
                  garde(ev(img0), O1, f'({al})*(({img0})+({h})^2)', M_F0, 'Image de 0',
                        [s(vi, V, J, co, a * r * s_, M_F0, 'image de 0')])]),
    ]


# Forme ax² + c : abscisse 0 (c, −c jamais justes ; a gardé), ordonnée c (−c jamais ; a + c = f(1)
# égale à −c si a = −2c ; a égal à c ou −c).
M_AC_XC = "Tu as donné l'ordonnée du sommet : son abscisse est $0$, sur l'axe des ordonnées."
M_AC_XMC = "Le sommet est sur l'axe de symétrie, l'axe des ordonnées : son abscisse est $0$."
M_AC_XA = "Tu as donné le coefficient de $x^2$ : le sommet est sur l'axe des ordonnées, son abscisse est $0$."
M_AC_YMC = "Attention au signe : l'ordonnée du sommet est l'image de $0$, le terme constant."
M_AC_Y1 = "Tu as calculé l'image de $1$ : l'ordonnée du sommet est l'image de $0$."
M_AC_YA = "Tu as donné le coefficient de $x^2$ : l'ordonnée du sommet est l'image de $0$."


def sommet_ac(vi, V, justes, ca, co):
    a, c = V['a'], V['c']
    return [
        (vi, ca, [e('{{c}}', M_AC_XC, 'Ordonnée du sommet', [s(vi, V, justes, ca, c, M_AC_XC, 'ordonnée du sommet')]),
                  e(ev('-c'), M_AC_XMC, 'Opposé du terme constant', [s(vi, V, justes, ca, -c, M_AC_XMC, 'opposé de c')]),
                  garde('{{a}}', '{{c}}', '((a)-(c))*((a)+(c))', M_AC_XA, 'Coefficient de x²',
                        [s(vi, V, justes, ca, a, M_AC_XA, 'coefficient de x²')])]),
        (vi, co, [e(ev('-c'), M_AC_YMC, 'Signe de l\'ordonnée', [s(vi, V, justes, co, -c, M_AC_YMC, 'opposé de c')]),
                  garde(ev('a+c'), ev('-c'), '(a)+2*(c)', M_AC_Y1, 'Image de 1',
                        [s(vi, V, justes, co, a + c, M_AC_Y1, 'image de 1')]),
                  garde('{{a}}', ev('-c'), '((a)-(c))*((a)+(c))', M_AC_YA, 'Coefficient de x²',
                        [s(vi, V, justes, co, a, M_AC_YA, 'coefficient de x²')])]),
    ]


V_49 = {'a': 2, 'r': 1, 'h': 2, 's': 5, 'al': 3}           # S(3 ; −8)
V_49AC = {'a': -1, 'c': 4}                                  # S(0 ; 4)
LOT['493adeb4'] = {'cases': sommet(0, 'al', 'h', V_49, [3, -8], 0, 1, '(a)*(r)*(s)') + sommet_ac(1, V_49AC, [0, 4], 0, 1)}

V_56 = {'a': 2, 'h': 1, 'd': 3, 'r': -2, 's': 4}            # S(1 ; −18)
LOT['56b1803f'] = {'cases': sommet(2, 'h', 'd', V_56, [1, -18], 0, 1, '(a)*((h)^2-(d)^2)')}

V_E5 = {'a': 2, 'r': 1, 'h': 2, 's': 5, 'al': 3, 'be': -8}
LOT['e539088a'] = {'cases': sommet(0, 'al', 'h', V_E5, [3, '↘', -8, '↗'], 0, 2, '(a)*(r)*(s)')
                   + sommet_ac(1, V_49AC, [0, '↗', 4, '↘'], 0, 2),
                   'tableaux': {0: 4, 1: 4}}

# --- f95f05a0 : f(x) = c, puis l'axe et le sommet -----------------------------------------------------
# b = −2a·α, β = c − a·α². Case 1 (2α) : −2α jamais ; −b = 2aα juste si a = 1, égale à −2α si a = −1 ;
# α jamais égale à 2α, −2α, 2aα. Cases 2, 3 (α) : 2α, −α jamais ; −b/2 = aα juste si a = 1, égale à −α
# si a = −1, à 2α si a = 2. Case 4 (β) : c jamais ; −β juste si β = 0, égale à c si a·α² = 2c ; c + a·α²
# jamais juste ni égale à c, égale à −β si c = 0. v2 (α) : c égale à α, 2α ou −α.
M_F9_SSIG = "Attention au signe : en résolvant $ax+b=0$, le terme constant change de signe."
M_F9_SDIV = "Tu as oublié de diviser par le coefficient de $x$ en résolvant $ax+b=0$."
M_F9_SAXE = ("Tu as donné l'axe de symétrie : la seconde solution est le symétrique de $0$ par rapport"
             " à l'axe.")
M_F9_AMIL = "Tu as donné la seconde solution : l'axe passe par le milieu de $0$ et de cette solution."
M_F9_ASIG = "Attention au signe : l'axe passe par le milieu de $0$ et de la seconde solution."
M_F9_ACOEF = ("Tu as divisé $-b$ par $2$ sans le coefficient de $x^2$ : l'axe passe par le milieu de $0$ et"
              " de la seconde solution.")
M_F9_SMIL = "Tu as donné la seconde solution : le sommet est sur l'axe, au milieu de $0$ et de cette solution."
M_F9_SSIG2 = "Attention au signe : le sommet est sur l'axe, au milieu de $0$ et de la seconde solution."
M_F9_BC = "Tu as donné l'image de $0$ : l'ordonnée du sommet est l'image de son abscisse."
M_F9_BSIG = "Attention au signe : calcule l'image de l'abscisse du sommet."
M_F9_BX = "Tu as oublié le terme en $x$ : calcule l'image de l'abscisse du sommet avec ses trois termes."
M_F9_V2C = "Tu as donné le terme constant : résous l'équation, puis prends le milieu de ses deux solutions."
V_F9 = {'a': -2, 'al': 1, 'b': 4, 'c': 3, 'be': 5}         # solutions 0 et 2, axe 1, S(1 ; 5)
J_F9 = [2, 1, 1, 5]


def axe_f9(vi, ci, justes, m_mil, m_sig):
    return (vi, ci, [e(ev('2*al'), m_mil, 'Milieu oublié', [s(vi, V_F9, justes, ci, 2, m_mil, 'seconde solution')]),
                     e(ev('-al'), m_sig, 'Signe', [s(vi, V_F9, justes, ci, -1, m_sig, 'opposé de α')]),
                     garde(ev('-b/2'), ev('2*al'), '((a)-1)*((a)+1)*((a)-2)', M_F9_ACOEF, 'Coefficient oublié',
                           [s(vi, V_F9, justes, ci, -2, M_F9_ACOEF, '−b/2')])])


LOT['f95f05a0'] = {'cases': [
    (0, 0, [e(ev('-2*al'), M_F9_SSIG, 'Signe de la solution', [s(0, V_F9, J_F9, 0, -2, M_F9_SSIG, 'signe de la solution')]),
            garde(ev('-b'), ev('-2*al'), '((a)-1)*((a)+1)', M_F9_SDIV, 'Division oubliée',
                  [s(0, V_F9, J_F9, 0, -4, M_F9_SDIV, '−b')]),
            e('{{al}}', M_F9_SAXE, 'Axe au lieu de la solution', [s(0, V_F9, J_F9, 0, 1, M_F9_SAXE, 'axe')])]),
    axe_f9(0, 1, J_F9, M_F9_AMIL, M_F9_ASIG),
    axe_f9(0, 2, J_F9, M_F9_SMIL, M_F9_SSIG2),
    (0, 3, [e('{{c}}', M_F9_BC, 'Image de 0', [s(0, V_F9, J_F9, 3, 3, M_F9_BC, 'image de 0')]),
            garde(ev('-be'), '{{c}}', '(be)*((a)*(al)^2-2*(c))', M_F9_BSIG, 'Signe de l\'ordonnée',
                  [s(0, V_F9, J_F9, 3, -5, M_F9_BSIG, 'opposé de β')]),
            garde(ev('c+a*al^2'), '{{c}}', 'c', M_F9_BX, 'Terme en x oublié',
                  [s(0, V_F9, J_F9, 3, 1, M_F9_BX, 'terme en x oublié')])]),
    (1, 0, [e(ev('2*al'), M_F9_AMIL, 'Milieu oublié', [s(1, V_F9, [1], 0, 2, M_F9_AMIL, 'seconde solution')]),
            e(ev('-al'), M_F9_ASIG, 'Signe', [s(1, V_F9, [1], 0, -1, M_F9_ASIG, 'opposé de α')]),
            garde('{{c}}', ev('2*al'), '((c)-(al))*((c)-2*(al))*((c)+(al))', M_F9_V2C, 'Terme constant',
                  [s(1, V_F9, [1], 0, 3, M_F9_V2C, 'terme constant')])]),
]}

# --- 0113c53d : variations et extremum (−b/2a, déjà dans le modèle) ------------------------------------
# Case 1 (−b/2a), b ≠ 0 : b/(2a), −b/a jamais justes ni égales ; −b/2 juste si a = 1, égale à b/(2a)
# si a = −1, à −b/a si a = 2 (v1, v2 seulement : en v3, v4, a = ±1, toujours juste ou en double).
# Case 5 (extremum m = c − b²/(4a)), en entiers 4a·m = 4ac − b² : c jamais ; −m juste si 4ac = b²,
# égale à c si b² = 8ac ; c + b²/(4a) jamais juste ni égale à c, égale à −m si c = 0.
M_01_SIG = "Attention au signe : l'abscisse du sommet est $-\\dfrac{b}{2a}$."
M_01_2 = "Tu as oublié le $2$ : l'abscisse du sommet est $-\\dfrac{b}{2a}$."
M_01_A = "Tu as oublié de diviser par $a$ : l'abscisse du sommet est $-\\dfrac{b}{2a}$."
M_01_C = "Tu as donné l'image de $0$ : l'extremum est l'image de l'abscisse du sommet."
M_01_MSIG = "Attention au signe : l'extremum est l'image de l'abscisse du sommet."
M_01_B2 = "Attention au signe : l'extremum vaut $c-\\dfrac{b^2}{4a}$, l'image de l'abscisse du sommet."
V_010 = {'a': 3, 'h': 1, 'k': 2, 'b': -6, 'c': 5}          # 3x² − 6x + 5 : min 2 en 1
V_011 = {'a': -2, 'h': 1, 'k': 3, 'b': 4, 'c': 1}          # −2x² + 4x + 1 : max 3 en 1
V_012 = {'a': 1, 'b': 3, 'c': 1}                           # x² + 3x + 1 : min −5/4 en −3/2
V_013 = {'a': -1, 'b': 5, 'c': -2}                         # −x² + 5x − 2 : max 17/4 en 5/2
SENS = {0: ['décroissante', 'croissante', 'minimum'], 1: ['croissante', 'décroissante', 'maximum'],
        2: ['décroissante', 'croissante', 'minimum'], 3: ['croissante', 'décroissante', 'maximum']}


def var_01(vi, V, avec_b2):
    a, b, c = V['a'], V['b'], V['c']
    al = Fr(-b, 2 * a)
    m = c - Fr(b * b, 4 * a)
    J = [al] + SENS[vi] + [m]
    E1 = ev('b/(2*a)')
    abs_ = [e(E1, M_01_SIG, 'Signe', [s(vi, V, J, 0, -al, M_01_SIG, 'b/(2a)')]),
            e(ev('-b/a'), M_01_2, '2 oublié', [s(vi, V, J, 0, 2 * al, M_01_2, '−b/a')])]
    if avec_b2:
        abs_.append(garde(ev('-b/2'), E1, '((a)-1)*((a)+1)*((a)-2)', M_01_A, 'a oublié',
                          [s(vi, V, J, 0, Fr(-b, 2), M_01_A, '−b/2')]))
    return [(vi, 0, abs_),
            (vi, 4, [e('{{c}}', M_01_C, 'Image de 0', [s(vi, V, J, 4, c, M_01_C, 'image de 0')]),
                     garde(ev('-(c-b^2/(4*a))'), '{{c}}', '(4*(a)*(c)-(b)^2)*((b)^2-8*(a)*(c))', M_01_MSIG,
                           'Signe de l\'extremum', [s(vi, V, J, 4, -m, M_01_MSIG, 'opposé de l\'extremum')]),
                     garde(ev('c+b^2/(4*a)'), '{{c}}', 'c', M_01_B2, 'Signe de b²/4a',
                           [s(vi, V, J, 4, c + Fr(b * b, 4 * a), M_01_B2, 'c + b²/(4a)')])])]


LOT['0113c53d'] = {'cases': var_01(0, V_010, True) + var_01(1, V_011, True) + var_01(2, V_012, False)
                   + var_01(3, V_013, False)}

# --- aab8e41c : polynôme s'annulant en deux réels -------------------------------------------------------
# v1 (r + s ≠ 0, r, s ≠ 0) : a(x + r)(x + s) jamais juste ; (x − r)(x − s) juste si a = 1 ;
# a(x − r)(x + s) jamais juste (s ≠ 0) ni égal aux deux autres.
# v2 (a, P(0) = a·r·s, r < s) : −a jamais ; a·r·s jamais juste (r·s = 1 impossible), égal à −a si
# r·s = −1 ; a·r·s − r·s = r·s(a − 1) juste si r·s(a − 1) = a, égal à −a si r·s(a − 1) = −a.
M_AA_SIG = "Un polynôme qui s'annule en ${{r}}$ a un facteur $(x{{eval:-r;+}})$ : attention aux signes."
M_AA_A = "Le coefficient de $x^2$ doit valoir ${{a}}$ : écris-le devant les parenthèses."
M_AA_S = "Attention au signe du second facteur : il doit s'annuler en ${{s}}$."
M_AA_MA = "Attention aux signes : en remplaçant $x$ par $0$, chaque facteur devient l'opposé d'une racine."
M_AA_P0 = "Tu as donné l'image de $0$ : divise-la par le produit des deux facteurs en $0$ pour trouver $a$."
M_AA_SOUS = "Tu as soustrait au lieu de diviser : l'image de $0$ est le produit de $a$ par les deux facteurs en $0$."
V_AA0 = {'a': 2, 'r': -1, 's': 3}                          # 2(x + 1)(x − 3)
V_AA1 = {'a': 2, 'r': -2, 's': 3}                          # P(0) = −12, a = 2
E_AA = ev('a*(x+r)*(x+s)')
LOT['aab8e41c'] = {'cases': [
    (0, 0, [e(E_AA, M_AA_SIG, 'Signes des racines', [s(0, V_AA0, [fact(2, -1, 3)], 0, fact(2, 1, -3), M_AA_SIG, 'signes des racines')]),
            garde(ev('(x-r)*(x-s)'), E_AA, '(a)-1', M_AA_A, 'Coefficient a oublié',
                  [s(0, V_AA0, [fact(2, -1, 3)], 0, fact(1, -1, 3), M_AA_A, 'a oublié')]),
            e(ev('a*(x-r)*(x+s)'), M_AA_S, 'Signe d\'une racine',
              [s(0, V_AA0, [fact(2, -1, 3)], 0, fact(2, -1, -3), M_AA_S, 'signe de la seconde racine')])]),
    (1, 0, [e(ev('-a'), M_AA_MA, 'Signe', [s(1, V_AA1, [2], 0, -2, M_AA_MA, 'opposé de a')]),
            garde(ev('a*r*s'), ev('-a'), '(r)*(s)+1', M_AA_P0, 'Image de 0 recopiée',
                  [s(1, V_AA1, [2], 0, -12, M_AA_P0, 'image de 0')]),
            garde(ev('a*r*s-r*s'), ev('-a'), '((r)*(s)*((a)-1)-(a))*((r)*(s)*((a)-1)+(a))', M_AA_SOUS,
                  'Soustraction au lieu de division', [s(1, V_AA1, [2], 0, -6, M_AA_SOUS, 'P(0) − r·s')])]),
]}

# --- 9adefa88 v1 : factoriser connaissant les racines (r ≠ −s, r, s ≠ 0) -------------------------------
# a(x + r)(x + s) jamais juste ; (x − r)(x − s) juste si a = 1 ; a(x + r)(x − s) jamais juste ni égal
# aux deux autres.
M_9A_R = "Attention au signe du premier facteur : il doit s'annuler en ${{r}}$."
M_9A_A = "Le coefficient de $x^2$ de $P$ vaut ${{a}}$ : écris-le devant les parenthèses."
V_9A = {'a': 2, 'r': -3, 's': 1, 'b': 4, 'c': -6}         # 2(x + 3)(x − 1)
J_9A = [fact(2, -3, 1)]
LOT['9adefa88'] = {'cases': [
    (0, 0, [e(E_AA, M_AA_SIG, 'Signes des racines', [s(0, V_9A, J_9A, 0, fact(2, 3, -1), M_AA_SIG, 'signes des racines')]),
            garde(ev('(x-r)*(x-s)'), E_AA, '(a)-1', M_9A_A, 'Coefficient a oublié',
                  [s(0, V_9A, J_9A, 0, fact(1, -3, 1), M_9A_A, 'a oublié')]),
            e(ev('a*(x+r)*(x-s)'), M_9A_R, 'Signe d\'une racine',
              [s(0, V_9A, J_9A, 0, fact(2, 3, 1), M_9A_R, 'signe de la première racine')])]),
]}

# --- 82e40d16 : tableau de signes d'une forme factorisée (racines, deux erreurs par case) -------------
# v2 a(x − r)(x − s), r < s : case 1 (r) : s jamais ; −s juste si r + s = 0, égale à s si s = 0.
# Case 2 (s) : r jamais ; −r juste si r + s = 0, égale à r si r = 0.
# v3 k(u − x)(x + v), racines −v < u : case 1 (−v) : u jamais ; −u juste si u = v. Case 2 (u) : −v
# jamais ; v juste si u = v.
M_82_ORD = "Les valeurs de $x$ se rangent dans l'ordre croissant : la plus petite racine d'abord."
V_822 = {'a': 2, 'r': -1, 's': 3}
J_822 = [-1, 3, '+', 'z', '-', 'z', '+']
V_823 = {'k': 2, 'm': -2, 'u': 3, 'v': 1}
J_823 = [-1, 3, '-', 'z', '+', 'z', '-']
LOT['82e40d16'] = {'cases': [
    (1, 0, [e('{{s}}', M_82_ORD, 'Ordre des racines', [s(1, V_822, J_822, 0, 3, M_82_ORD, 'ordre inversé, case 1')]),
            garde(ev('-s'), '{{s}}', '((r)+(s))*(s)', M_SIGNES, 'Signes des racines',
                  [s(1, V_822, J_822, 0, -3, M_SIGNES, 'signes opposés, case 1')])]),
    (1, 1, [e('{{r}}', M_82_ORD, 'Ordre des racines', [s(1, V_822, J_822, 1, -1, M_82_ORD, 'ordre inversé, case 2')]),
            garde(ev('-r'), '{{r}}', '((r)+(s))*(r)', M_SIGNES, 'Signes des racines',
                  [s(1, V_822, J_822, 1, 1, M_SIGNES, 'signes opposés, case 2')])]),
    (2, 0, [e('{{u}}', M_82_ORD, 'Ordre des racines', [s(2, V_823, J_823, 0, 3, M_82_ORD, 'ordre inversé, case 1')]),
            garde(ev('-u'), '{{u}}', '(u)-(v)', M_F8_U, 'Racine de u − x',
                  [s(2, V_823, J_823, 0, -3, M_F8_U, 'racine de u − x lue −u')])]),
    (2, 1, [e(ev('-v'), M_82_ORD, 'Ordre des racines', [s(2, V_823, J_823, 1, -1, M_82_ORD, 'ordre inversé, case 2')]),
            garde('{{v}}', ev('-v'), '(u)-(v)', M_F8_V, 'Racine de x + v',
                  [s(2, V_823, J_823, 1, 1, M_F8_V, 'racine de x + v lue v')])]),
], 'tableaux': {1: 7, 2: 7}}

# --- afe51ac4 v3 : P(x) ≤ 0, S = ? -----------------------------------------------------------------------
# Crochets ouverts et région inverse jamais justes ni égales ; [−s ; −r] (ou son extérieur si a < 0)
# juste si r + s = 0.
M_AF_OUV = "L'inégalité est large : les deux racines sont des solutions."
M_AF_INV = ("Un trinôme est du signe de $a$ à l'extérieur des racines et du signe contraire entre elles :"
            " ici $a={{a}}$.")
INF = '\\infty'
E_AF_OUV = (f'{{{{if:a>0|]{{{{r}}}};{{{{s}}}}[|]-{INF};{{{{r}}}}[\\cup]{{{{s}}}};+{INF}[}}}}')
E_AF_INV = (f'{{{{if:a>0|]-{INF};{{{{r}}}}]\\cup[{{{{s}}}};+{INF}[|[{{{{r}}}};{{{{s}}}}]}}}}')
E_AF_SIG = (f'{{{{if:a>0|[{{{{eval:-s}}}};{{{{eval:-r}}}}]|]-{INF};{{{{eval:-s}}}}]\\cup[{{{{eval:-r}}}};+{INF}[}}}}')
V_AF = {'a': 2, 'r': -1, 's': 3}
J_AF = ['[-1;3]']
LOT['afe51ac4'] = {'cases': [
    (2, 0, [e(E_AF_OUV, M_AF_OUV, 'Racines exclues', [s(2, V_AF, J_AF, 0, ']-1;3[', M_AF_OUV, 'crochets ouverts')]),
            e(E_AF_INV, M_AF_INV, 'Région inverse',
              [s(2, V_AF, J_AF, 0, ']-\\infty;-1]\\cup[3;+\\infty[', M_AF_INV, 'région inverse')]),
            garde(E_AF_SIG, E_AF_OUV, '(r)+(s)', M_SIGNES, 'Signes des racines',
                  [s(2, V_AF, J_AF, 0, '[-3;1]', M_SIGNES, 'signes des racines')])]),
]}

# --- 33dffa7a v2 : f(x) ≥ 0 lu sur la courbe, f définie sur [r − 1 ; t + 1] -----------------------------
# Trois ensembles toujours différents de la réponse et entre eux.
M_33_OUV = ("L'inégalité est large : les valeurs où $f$ s'annule sont des solutions, comme les bornes où $f$"
            " est positive.")
M_33_INV = ("Tu as donné l'ensemble où $f$ est négative : $f(x)\\geqslant0$ là où la courbe est au-dessus de"
            " l'axe des abscisses ou le coupe.")
M_33_DEF = ("$f$ n'est définie que sur $\\left[{{eval:r-1}}\\,;{{eval:t+1}}\\right]$ : les solutions restent"
            " dans cet intervalle.")
R1, T1 = '{{eval:r-1}}', '{{eval:t+1}}'
E_33_OUV = f'{{{{if:a>0|]{{{{r}}}};{{{{s}}}}[\\cup]{{{{t}}}};{T1}[|]{R1};{{{{r}}}}[\\cup]{{{{s}}}};{{{{t}}}}[}}}}'
E_33_INV = f'{{{{if:a>0|[{R1};{{{{r}}}}]\\cup[{{{{s}}}};{{{{t}}}}]|[{{{{r}}}};{{{{s}}}}]\\cup[{{{{t}}}};{T1}]}}}}'
E_33_DEF = f'{{{{if:a>0|[{{{{r}}}};{{{{s}}}}]\\cup[{{{{t}}}};+{INF}[|]-{INF};{{{{r}}}}]\\cup[{{{{s}}}};{{{{t}}}}]}}}}'
V_33 = {'a': 1, 'd': 2, 'g': 3, 'r': -2, 's': 0, 't': 3}
J_33 = ['[-2;0]\\cup[3;4]']
LOT['33dffa7a'] = {'cases': [
    (1, 0, [e(E_33_OUV, M_33_OUV, 'Crochets ouverts', [s(1, V_33, J_33, 0, ']-2;0[\\cup]3;4[', M_33_OUV, 'crochets ouverts')]),
            e(E_33_INV, M_33_INV, 'Ensemble de f(x) ≤ 0',
              [s(1, V_33, J_33, 0, '[-3;-2]\\cup[0;3]', M_33_INV, 'ensemble de f(x) ≤ 0')]),
            e(E_33_DEF, M_33_DEF, 'Ensemble de définition oublié',
              [s(1, V_33, J_33, 0, '[-2;0]\\cup[3;+\\infty[', M_33_DEF, 'prolongé à l\'infini')])]),
]}

# --- 5397c20f : tableau de signes lu sur la courbe (racines) --------------------------------------------
# v1 (cubique) : l'opposé de chaque racine, juste quand la racine est nulle (assumé, ignoré par le juge).
# v2 (parabole) : abscisse du sommet (r + s)/2 jamais juste ; −r juste si r = 0, égale au sommet si
# s = −3r (de même −s si r = −3s). v3 (droite a(x − r)) : −r juste si r = 0 (assumé) ; ordonnée à
# l'origine −a·r juste si r = 0 (assumé) ou a = −1, égale à −r si a = 1.
M_53_SIG = "Attention au signe : lis l'abscisse du point où la courbe coupe l'axe des abscisses."
M_53_SOM = ("Tu as donné l'abscisse du sommet : on demande les abscisses des points où la parabole coupe"
            " l'axe des abscisses.")
M_53_ORD = ("Tu as lu l'ordonnée à l'origine : $f$ s'annule à l'abscisse du point où la droite coupe l'axe"
            " des abscisses.")
V_531 = {'a': 1, 'd': 2, 'g': 3, 'r': -3, 's': -1, 't': 2}
J_531 = [-3, -1, 2, '-', 'z', '+', 'z', '-', 'z', '+']
V_532 = {'a': 1, 'd': 3, 'r': -1, 's': 2}
J_532 = [-1, 2, '+', 'z', '-', 'z', '+']
V_533 = {'a': 2, 'r': 1}
J_533 = [1, '-', 'z', '+']
E_53_SOM = ev('(r+s)/2')
LOT['5397c20f'] = {'cases': [
    (0, 0, [e(ev('-r'), M_53_SIG, 'Signe de la racine', [s(0, V_531, J_531, 0, 3, M_53_SIG, 'opposé de r')])]),
    (0, 1, [e(ev('-s'), M_53_SIG, 'Signe de la racine', [s(0, V_531, J_531, 1, 1, M_53_SIG, 'opposé de s')])]),
    (0, 2, [e(ev('-t'), M_53_SIG, 'Signe de la racine', [s(0, V_531, J_531, 2, -2, M_53_SIG, 'opposé de t')])]),
    (1, 0, [e(E_53_SOM, M_53_SOM, 'Abscisse du sommet', [s(1, V_532, J_532, 0, Fr(1, 2), M_53_SOM, 'sommet, case 1')]),
            garde(ev('-r'), E_53_SOM, '(r)*(3*(r)+(s))', M_53_SIG, 'Signe de la racine',
                  [s(1, V_532, J_532, 0, 1, M_53_SIG, 'opposé de r')])]),
    (1, 1, [e(E_53_SOM, M_53_SOM, 'Abscisse du sommet', [s(1, V_532, J_532, 1, Fr(1, 2), M_53_SOM, 'sommet, case 2')]),
            garde(ev('-s'), E_53_SOM, '(s)*((r)+3*(s))', M_53_SIG, 'Signe de la racine',
                  [s(1, V_532, J_532, 1, -2, M_53_SIG, 'opposé de s')])]),
    (2, 0, [e(ev('-r'), M_53_SIG, 'Signe de la racine', [s(2, V_533, J_533, 0, -1, M_53_SIG, 'opposé de r')]),
            garde(ev('-a*r'), ev('-r'), '((a)-1)*((a)+1)', M_53_ORD, 'Ordonnée à l\'origine',
                  [s(2, V_533, J_533, 0, -2, M_53_ORD, 'ordonnée à l\'origine')])]),
], 'tableaux': {0: 10, 1: 7, 2: 4}}


# --- Messages des specs tels que le juge les rend --------------------------------------------------
# Variables résolues et LaTeX réécrit à la résolution (`$x=0$` → `$x = 0$`, `(x-a)` → `\left( x - a \right)`) :
# recopiés du message « obtenu » de `pnpm question:specs`, par modèle et description de spec.
OBTENUS = {
    '33dffa7a': {
        "prolongé à l'infini":
            "$f$ n'est définie que sur $\\left[-3\\,;4\\right]$ : les solutions restent dans cet intervalle.",
    },
    '493adeb4': {
        "signe de l'abscisse":
            "Attention au signe : l'abscisse du sommet est le milieu des racines $1$ et $5$.",
        'coefficient oublié':
            "Tu as oublié le coefficient $2$ devant les parenthèses : l'ordonnée du sommet est l'image de son abscisse.",
        'image de 0':
            "Tu as calculé l'image de $0$ : l'ordonnée du sommet est l'image de son abscisse $3$.",
    },
    '56b1803f': {
        "signe de l'abscisse":
            "Attention au signe : l'abscisse du sommet est le milieu des racines $-2$ et $4$.",
        'coefficient oublié':
            "Tu as oublié le coefficient $2$ devant les parenthèses : l'ordonnée du sommet est l'image de son abscisse.",
        'image de 0':
            "Tu as calculé l'image de $0$ : l'ordonnée du sommet est l'image de son abscisse $1$.",
    },
    '82e40d16': {
        'signes opposés, case 1':
            "Attention aux signes : le facteur $\\left( x - x_1 \\right)$ s'annule en $x_1$, pas en $-x_1$.",
        'signes opposés, case 2':
            "Attention aux signes : le facteur $\\left( x - x_1 \\right)$ s'annule en $x_1$, pas en $-x_1$.",
        'racine de u − x lue −u':
            "Le facteur $\\left( 3 - x \\right)$ s'annule en $3$, pas en $-3$.",
        'racine de x + v lue v':
            "Le facteur $\\left( x + 1 \\right)$ s'annule en $-1$, pas en $1$.",
    },
    '9adefa88': {
        'signes des racines':
            "Un polynôme qui s'annule en $-3$ a un facteur $\\left( x + 3 \\right)$ : attention aux signes.",
        'a oublié':
            'Le coefficient de $x^2$ de $P$ vaut $2$ : écris-le devant les parenthèses.',
        'signe de la première racine':
            "Attention au signe du premier facteur : il doit s'annuler en $-3$.",
    },
    'aab8e41c': {
        'signes des racines':
            "Un polynôme qui s'annule en $-1$ a un facteur $\\left( x + 1 \\right)$ : attention aux signes.",
        'a oublié':
            'Le coefficient de $x^2$ doit valoir $2$ : écris-le devant les parenthèses.',
        'signe de la seconde racine':
            "Attention au signe du second facteur : il doit s'annuler en $3$.",
    },
    'afe51ac4': {
        'région inverse':
            "Un trinôme est du signe de $a$ à l'extérieur des racines et du signe contraire entre elles : ici $a = 2$.",
        'signes des racines':
            "Attention aux signes : le facteur $\\left( x - x_1 \\right)$ s'annule en $x_1$, pas en $-x_1$.",
    },
    'e539088a': {
        "signe de l'abscisse":
            "Attention au signe : l'abscisse du sommet est le milieu des racines $1$ et $5$.",
        'coefficient oublié':
            "Tu as oublié le coefficient $2$ devant les parenthèses : l'ordonnée du sommet est l'image de son abscisse.",
        'image de 0':
            "Tu as calculé l'image de $0$ : l'ordonnée du sommet est l'image de son abscisse $3$.",
    },
    'f81b8735': {
        'signes des racines':
            "Attention aux signes : le facteur $\\left( x - x_1 \\right)$ s'annule en $x_1$, pas en $-x_1$.",
        'terme constant':
            "Tu as donné l'ordonnée à l'origine : la parabole est symétrique par rapport à l'axe des ordonnées, d'équation $x = 0$.",
        'opposé de c':
            "L'axe ne dépend pas du terme constant : deux nombres opposés ont la même image, l'axe est $x = 0$.",
        'racine de u − x lue −u':
            "Le facteur $\\left( 5 - x \\right)$ s'annule en $5$, pas en $-5$.",
        'racine de x + v lue v':
            "Le facteur $\\left( x + 1 \\right)$ s'annule en $-1$, pas en $1$.",
    },
    'f95f05a0': {
        'signe de la solution':
            'Attention au signe : en résolvant $a x + b = 0$, le terme constant change de signe.',
        '−b':
            'Tu as oublié de diviser par le coefficient de $x$ en résolvant $a x + b = 0$.',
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
    # Tableaux à compléter : une entrée par cellule cachée, réponse lue dans le tableau
    for vi, n in lot.get('tableaux', {}).items():
        v = m['variations'][vi]
        if not v.get('blanks'):
            v['blanks'] = [{'expectedAnswer': ''} for _ in range(n)]
        if len(v['blanks']) != n:
            raise SystemExit(f'{id8} v{vi + 1} : {len(v["blanks"])} cases, {n} attendues')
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
            if '$i$' in x['message']:
                raise SystemExit(f"{id8} : $i$ dans un message")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    ecrire(chemin, m)
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
