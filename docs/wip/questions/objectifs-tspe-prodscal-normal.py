"""Écrit les 10 modèles neufs des objectifs « Vecteur normal et plans » (17 à 20), produit scalaire, Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-normal.py scripts/questions/tspe-objectifs-produit-scalaire-normal
"""
import sys

from objectifs_espace_commun import cocher_noms, colineaires, det, oui_non, plus
from objectifs_prodscal_commun import (COLORE, COULEUR, F, Metrique, NORMAL, ORTHO, REPERE, au_choix, case, choix, dot, err, fr, groupe, moins, produits, pt, reponse, variation, ve, vec, vides)

modele, ortho = groupe(sys.argv[1], NORMAL, ('T_SPE',)), groupe(sys.argv[1], ORTHO, ('T_SPE',))
N, N1, N2 = '\\vec{n}', '\\vec{n_1}', '\\vec{n_2}'


def cube(c, *points):
    return Metrique((c, c, c), points)


C = cube(4)
CO = cube(4, ('O', 'centre', 'ABCDEFGH'))

# --- Objectif 17 : vecteur normal ou non ---------------------------------------------------------------------------------
T17 = 'Dire si un vecteur est normal à un plan : cas %d'
O17 = ['normal au plan $(ABC)$', 'non normal au plan $(ABC)$']


def normal17(a, u, v, n):
    b, c = plus(a, u), plus(a, v)
    x, y = dot(n, u), dot(n, v)
    j = 0 if x == y == 0 else 1
    fin = 'Il est orthogonal à deux vecteurs non colinéaires du plan : il est ' if j == 0 else 'Les deux produits scalaires ne sont pas nuls tous les deux : il est '
    return oui_non(REPERE + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)} et le vecteur {ve(N, n)}.\n\nLe vecteur ${N}$ est :', O17, j,
                   ('Calcul à revoir', 'Refais les deux produits scalaires : ils sont nuls.') if j == 0 else ('Un seul calcul', 'Il faut deux produits scalaires nuls : vérifie les deux.'), [],
                   [f'{ve(vec("AB"), u)} et {ve(vec("AC"), v)}.', f'${N}\\cdot{vec("AB")}={produits(n, u)}={fr(x)}$.', f'${N}\\cdot{vec("AC")}={produits(n, v)}={fr(y)}$.', fin + f'${COLORE % ("normal au plan" if j == 0 else "non normal au plan")}$.'],
                   'Compare ce vecteur à deux vecteurs non colinéaires du plan, par exemple $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$.')


V17A = [normal17(*x) for x in [((1, 0, 2), (1, 1, 0), (0, 2, 1), (1, -1, 2)), ((0, 1, -1), (2, 1, 1), (1, 0, 3), (1, -3, 1)), ((2, -1, 0), (1, 3, 1), (2, 0, -1), (3, -3, 6)),
                               ((-1, 2, 1), (3, 0, 1), (1, 1, 1), (1, 2, -3)), ((1, 1, 1), (2, -1, 0), (0, 3, 1), (1, 2, -6)), ((3, 0, 1), (1, 1, -1), (-1, 2, 0), (1, 1, 1))]]
modele('O17a-coordonnees', T17 % 1, 'Avec des coordonnées ; plan donné par trois points.', 'TSPE-349', V17A, vides(V17A), delay=120)


def coche17(plan, normal, bons, faux):
    fig = CO if any('O' in x for x in bons + faux) else C
    u, v, n = fig.v(plan[:2]), fig.v(plan[0] + plan[2]), fig.v(normal)
    assert dot(n, u) == dot(n, v) == 0 and all(colineaires(fig.v(b), n) for b in bons) and not any(colineaires(fig.v(x), n) for x in faux)
    a, b = vec(plan[:2]), vec(plan[0] + plan[2])

    def message(x):
        return ('Vecteur du plan', 'Ce vecteur a la direction d\'une droite du plan : il n\'est pas normal.') if det(u, v, fig.v(x)) == 0 else ('Pas orthogonal au plan', 'Ce vecteur n\'est pas orthogonal à deux directions du plan.')

    return cocher_noms(fig.intro(f'plans: ({plan})') + f'\n\nLes vecteurs normaux au plan $({plan})$ sont :', bons, faux, message,
                       [f'${vec(normal)}\\cdot{a}=0$ et ${vec(normal)}\\cdot{b}=0$ : ${vec(normal)}$ est normal au plan.', 'Les vecteurs normaux sont tous les vecteurs non nuls colinéaires à celui-ci : ' + ' et '.join(f'${COULEUR % vec(b)}$' for b in bons) + '.'],
                       'Un vecteur normal est orthogonal à deux directions du plan. Tous les vecteurs normaux sont colinéaires.')


V17B = [coche17('ABC', 'AE', ['EA', 'CG'], ['AC', 'BG', 'EC']), coche17('ACG', 'BD', ['DB', 'HF'], ['AC', 'AE', 'BG']), coche17('ABG', 'DE', ['ED', 'CF'], ['BG', 'AD', 'CE']),
        coche17('BDG', 'EC', ['EC', 'CO'], ['AE', 'BG', 'BH']), coche17('CDH', 'AD', ['BC', 'HE'], ['DC', 'CH', 'BD']), coche17('BCH', 'AF', ['FA', 'GD'], ['BE', 'AB', 'BC'])]
modele('O17b-figure', T17 % 2, 'Sur une figure ; cocher tous les vecteurs normaux.', 'TSPE-349', V17B, vides(V17B), level=2, delay=90)

# --- Objectif 18 : point d'un plan ou non ---------------------------------------------------------------------------------------
T18 = 'Dire si un point appartient à un plan donné par un vecteur normal : cas %d'
O18 = ['appartient au plan $\\mathcal{P}$', 'n\'appartient pas au plan $\\mathcal{P}$']
H18 = 'Un point $M$ est dans le plan quand $\\overrightarrow{AM}$ est orthogonal au vecteur normal, où $A$ est un point connu du plan.'
M18 = [('Calcul à revoir', 'Refais le produit scalaire : il est nul.'), ('Condition non vérifiée', 'Refais le produit scalaire : il n\'est pas nul.')]


def dans18(a, n, m):
    x = moins(m, a)
    p = dot(x, n)
    j = 0 if p == 0 else 1
    return oui_non(REPERE + f'le plan $\\mathcal{{P}}$ passant par {pt("A", a)} et de vecteur normal {ve(N, n)}, et le point {pt("M", m)}.\n\nLe point $M$ :', O18, j, M18[j], [],
                   [f'{ve(vec("AM"), x)}.', f'${vec("AM")}\\cdot{N}={produits(x, n)}={fr(p)}$ : {"il est nul" if j == 0 else "il n\'est pas nul"}.', f'Donc $M$ ${COLORE % ("appartient" if j == 0 else "n\'appartient pas")}$ au plan $\\mathcal{{P}}$.'], H18)


V18A = [dans18(*x) for x in [((1, 2, 0), (2, -1, 3), (3, 3, -1)), ((0, -1, 2), (1, 2, -2), (2, 1, 5)), ((-1, 0, 3), (4, 1, -1), (0, -2, 5)), ((2, 1, 1), (1, -3, 2), (4, 1, -1)), ((3, 2, -1), (2, 0, 5), (-2, 4, 1)), ((1, 1, 4), (3, 2, 1), (2, -1, 4))]]
modele('O18a-coordonnees', T18 % 1, 'Avec des coordonnées.', 'TSPE-560', V18A, vides(V18A), delay=75)


def dans18f(fig, p, n, m):
    x = fig.ps(p + m, n)
    j = 0 if x == 0 else 1
    return oui_non(fig.intro(f'vecteurs: {n}') + f'\n\n$\\mathcal{{P}}$ est le plan passant par ${p}$ et de vecteur normal ${vec(n)}$.\n\nLe point ${m}$ :', O18, j, M18[j], [],
                   [*fig.developper(p + m, n)[:-1], f'${vec(p + m)}\\cdot{vec(n)}={fr(x)}$ : {"il est nul" if j == 0 else "il n\'est pas nul"}.', f'Donc ${m}$ ${COLORE % ("appartient" if j == 0 else "n\'appartient pas")}$ au plan $\\mathcal{{P}}$.'],
                   f'Le point ${m}$ est dans le plan quand ${vec(p + m)}$ est orthogonal au vecteur normal.')


V18B = [dans18f(C, 'B', 'EC', 'G'), dans18f(C, 'A', 'BD', 'G'), dans18f(C, 'C', 'BH', 'D'), dans18f(C, 'E', 'CF', 'B'), dans18f(cube(4, ('I', 'milieu', 'AB'), ('J', 'milieu', 'FG')), 'I', 'BD', 'J'), dans18f(cube(4, ('I', 'milieu', 'EH')), 'B', 'CF', 'I'), dans18f(cube(4, ('I', 'milieu', 'BC')), 'A', 'BD', 'I')]
modele('O18b-figure', T18 % 2, 'Sur une figure.', 'TSPE-560', V18B, vides(V18B), level=2, delay=90)

# --- Objectif 19 : deux plans perpendiculaires ou non -------------------------------------------------------------------------------
T19 = 'Dire si deux plans sont perpendiculaires : %s'
O19 = ['perpendiculaires', 'parallèles', 'sécants, mais pas perpendiculaires']
H19 = 'Compare un vecteur normal de chaque plan : orthogonaux, colinéaires, ou ni l\'un ni l\'autre ?'
M19 = {0: ('Perpendiculaires', 'Calcule le produit scalaire de deux vecteurs normaux : il n\'est pas nul.'), 1: ('Parallèles', 'Les vecteurs normaux ne sont pas colinéaires.'), 2: ('Sécants seulement', 'Compare à nouveau les vecteurs normaux : ils sont orthogonaux ou colinéaires.')}


def verdict19(p, u, v):
    return 0 if p == 0 else 1 if colineaires(u, v) else 2


def fin19(j, p, a, b, k):
    r = [f'${a}\\cdot{b}={p}$.']
    if j == 1:
        r = [f'${b}={"" if k == 1 else "-" if k == -1 else fr(k)}{a}$ : les vecteurs normaux sont colinéaires.']
    if j == 2:
        r.append('Ils ne sont ni orthogonaux, ni colinéaires.')
    return [*r, f'Les plans sont ${COLORE % O19[j]}$.']


def rap(u, v):
    i = next(i for i in range(3) if u[i])
    return F(v[i]) / F(u[i])


def plans19(u, v):
    j = verdict19(dot(u, v), u, v)
    return au_choix(REPERE + f'deux plans distincts : $\\mathcal{{P}}_1$ de vecteur normal {ve(N1, u)} et $\\mathcal{{P}}_2$ de vecteur normal {ve(N2, v)}.\n\nCes plans sont :', O19, j, M19, [], fin19(j, f'{produits(u, v)}={fr(dot(u, v))}', N1, N2, rap(u, v)), H19)


V19A = [plans19(*x) for x in [((2, 1, -1), (1, 3, 5)), ((1, -2, 3), (-2, 4, -6)), ((1, 1, 2), (3, -1, 1)), ((4, 0, -3), (3, 5, 4)), ((3, -6, 9), (2, -4, 6)), ((1, 2, -1), (2, 1, 1)), ((-1, 2, 2), (2, 3, -2))]]
ortho('O19a-vecteurs-normaux', T19 % 'cas 1', 'Avec les vecteurs normaux.', 'TSPE-351', V19A, vides(V19A), delay=60)
NORMAUX = {'ABC': 'AE', 'EFG': 'CG', 'BCF': 'AB', 'ACG': 'BD', 'BDH': 'AC', 'BDG': 'EC', 'ABG': 'DE', 'CDE': 'BG', 'AFH': 'EC', 'ADF': 'BE'}


def figure19(p, q):
    a, b = NORMAUX[p], NORMAUX[q]
    for plan, n in ((p, a), (q, b)):
        assert C.ps(n, plan[:2]) == C.ps(n, plan[0] + plan[2]) == 0
    x = C.ps(a, b)
    j = verdict19(x, C.v(a), C.v(b))
    dit = f'${vec(a)}$ est normal au plan $({p})$' + (f' et au plan $({q})$.' if a == b else f' et ${vec(b)}$ est normal au plan $({q})$.')
    suite = ['Ils ont un même vecteur normal.', f'Les plans sont ${COLORE % O19[1]}$.'] if a == b else [*(C.developper(a, b)[:-1] if j != 1 else []), *fin19(j, fr(x), vec(a), vec(b), rap(C.v(a), C.v(b)))]
    return au_choix(C.intro(f'plans: ({p}), ({q})') + f'\n\nLes plans $({p})$ et $({q})$ sont :', O19, j, M19, [], [dit, *suite], 'Trouve dans le cube un vecteur normal à chaque plan, puis compare-les.')


V19B = [figure19('ACG', 'BDG'), figure19('ABC', 'ABG'), figure19('BDG', 'AFH'), figure19('ACG', 'BDH'), figure19('ABC', 'BDG'), figure19('ABG', 'BCF'), figure19('ABG', 'CDE')]
ortho('O19b-figure', T19 % 'cas 2', 'Sur une figure.', 'TSPE-353', V19B, vides(V19B), level=2, delay=120)


def guide19(u, v):
    p, j = dot(u, v), verdict19(dot(u, v), u, v)
    ks = [F(b, a) for a, b in zip(u, v)]
    q = [f'$\\dfrac{{{b}}}{{{a}}}=?$' for a, b in zip(u, v)]
    return variation(REPERE + f'deux plans distincts : $\\mathcal{{P}}_1$ de vecteur normal {ve(N1, u)} et $\\mathcal{{P}}_2$ de vecteur normal {ve(N2, v)}.\n\n${N1}\\cdot{N2}=?$\n\nOn compare les quotients des coordonnées :\n\n{q[0]}\n\n{q[1]}\n\n{q[2]}\n\nCes plans sont :\n\n' + choix(O19, melanger=False), [],
                     [reponse(fr(p), (fr(sum(abs(a * b) for a, b in zip(u, v))), 'Signes oubliés', 'Garde le signe de chaque produit.'), (fr(u[0] * v[0]), 'Un seul produit', 'Il y a trois produits à ajouter.')), *(reponse(str(k), (str(-k), 'Signe', 'Vérifie le signe du quotient.')) for k in ks),
                      case(str(j), [err(str(i), *m) for i, m in M19.items() if i != j])],
                     [f'${N1}\\cdot{N2}={produits(u, v)}={COULEUR % fr(p)}$.', 'Les quotients valent ' + ', '.join(f'${COULEUR % fr(k)}$' for k in ks) + (' : ils sont égaux, les vecteurs normaux sont colinéaires.' if j == 1 else ' : ils ne sont pas tous égaux.'), f'Les plans sont ${COLORE % O19[j]}$.'],
                     'Produit scalaire nul : vecteurs orthogonaux. Quotients tous égaux : vecteurs colinéaires.')


V19E = [guide19((1, 2, -1), (3, -1, 1)), guide19((1, -2, 2), (3, -6, 6)), guide19((2, 1, 1), (2, 3, 1)), guide19((1, 1, -2), (-4, -4, 8))]
ortho('O19e-guide', T19 % 'pas à pas', 'Guidé : produit scalaire et quotients des vecteurs normaux.', 'TSPE-353', V19E, vides(V19E), delay=120)

# --- Objectif 20 : ensembles de points --------------------------------------------------------------------------------------------------
T20 = 'Reconnaître un ensemble de points de l\'espace : %s'
O20 = ['le plan médiateur de $[AB]$', 'le plan passant par $A$ et de vecteur normal $\\overrightarrow{AB}$', 'une sphère de centre $A$', 'la sphère de diamètre $[AB]$']
M20 = {0: ('Plan médiateur', 'Le plan médiateur contient le milieu du segment : vérifie-t-il la condition ?'), 1: ('Plan passant par A', 'Teste la condition au point $A$, puis cherche un angle droit en $A$.'), 2: ('Sphère de centre A', 'Sur cette sphère, seule la distance $AM$ compte.'), 3: ('Sphère de diamètre [AB]', 'Cette sphère contient $A$ et $B$ : vérifient-ils la condition ?')}


def lieu(condition, j, raison, avant='$A$ et $B$ sont deux points distincts de l\'espace.'):
    return au_choix(f'{avant} On considère l\'ensemble des points $M$ de l\'espace tels que :\n\n$${condition}$$\n\nCet ensemble est :', O20, j, M20, [], [raison, f'Cet ensemble est **{O20[j]}**.'], 'Teste la condition avec $M=A$, avec $M=B$, puis avec le milieu de $[AB]$.')


MA, MB, AM, BM, AB, IM = map(vec, ('MA', 'MB', 'AM', 'BM', 'AB', 'IM'))
V20A = [lieu('MA=MB', 0, 'Ce sont les points à égale distance de $A$ et de $B$.'), lieu('MA^2+MB^2=AB^2', 3, 'Par la réciproque de Pythagore, l\'angle en $M$ est droit (ou $M$ est en $A$ ou en $B$).'), lieu('AM=AB', 2, 'La distance de $M$ à $A$ est constante : elle vaut $AB$.'),
        lieu('MB^2=MA^2+AB^2', 1, 'Par la réciproque de Pythagore, l\'angle en $A$ est droit (ou $M$ est en $A$) : $\\overrightarrow{AM}$ est orthogonal à $\\overrightarrow{AB}$.'), lieu('MA^2-MB^2=0', 0, '$MA^2=MB^2$ équivaut à $MA=MB$ : $M$ est à égale distance de $A$ et de $B$.')]
modele('O20a-distances', T20 % 'cas 1', 'Condition sur des distances.', 'TSPE-358', V20A, vides(V20A), level=2, delay=75)
V20B = [lieu(f'{AM}\\cdot{AB}=0', 1, f'${AM}$ est orthogonal à ${AB}$ : c\'est la définition de ce plan.'), lieu(f'{MA}\\cdot{MB}=0', 3, 'L\'angle en $M$ est droit (ou $M$ est en $A$ ou en $B$).'),
        lieu(f'{IM}\\cdot{AB}=0', 0, f'C\'est le plan passant par le milieu $I$ et de vecteur normal ${AB}$.', '$A$ et $B$ sont deux points distincts de l\'espace et $I$ est le milieu de $[AB]$.'), lieu(f'{AM}\\cdot{AM}=9', 2, '$AM^2=9$ équivaut à $AM=3$ : la distance de $M$ à $A$ est constante.'),
        lieu(f'\\left({MA}+{MB}\\right)\\cdot{AB}=0', 0, f'Avec $I$ milieu de $[AB]$, ${MA}+{MB}=2{vec("MI")}$ : la condition devient ${vec("MI")}\\cdot{AB}=0$.')]
modele('O20b-produit-scalaire', T20 % 'cas 2', 'Condition sur un produit scalaire.', 'TSPE-358', V20B, vides(V20B), level=2, delay=90)


def guide20(f, valeurs, j, d):
    a, b, i = valeurs
    m = 'Remplace $M$ par ce point, puis calcule.'
    cs = [reponse(fr(x), *([(fr(-x), 'Signe', 'Vérifie le signe : regarde le sens des vecteurs et l\'ordre de la soustraction.')] if x else [(str(d * d), 'Calcul à revoir', m)]), (fr(d * d if x != d * d else d), 'Valeur à revoir', m)) for x in valeurs]
    bons = [n for n, x in zip(('A', 'B', 'I'), valeurs) if x == 0]
    return variation(f'Dans l\'espace, $AB={d}$ et $I$ est le milieu de $[AB]$. On cherche l\'ensemble des points $M$ tels que :\n\n$${f}=0$$\n\nOn calcule d\'abord le membre de gauche pour trois points.\n\nPour $M=A$ : $?$\n\nPour $M=B$ : $?$\n\nPour $M=I$ : $?$\n\nL\'ensemble cherché est :\n\n' + choix(O20, melanger=False), [],
                     [*cs, case(str(j), [err(str(k), *x) for k, x in M20.items() if k != j])],
                     [f'On trouve ${COULEUR % fr(a)}$ pour $A$, ${COULEUR % fr(b)}$ pour $B$ et ${COULEUR % fr(i)}$ pour $I$.', 'L\'ensemble contient donc ' + ' et '.join(f'${n}$' for n in bons) + f', mais pas {"les autres" if len(bons) == 1 else "le milieu"}.', f'C\'est **{O20[j]}**.'],
                     'Un point est dans l\'ensemble quand le calcul donne $0$. Quels points parmi $A$, $B$ et $I$ sont dans chaque ensemble proposé ?')


V20E = [guide20(f'{MA}\\cdot{MB}', (0, 0, -4), 3, 4), guide20(f'{AM}\\cdot{AB}', (0, 36, 18), 1, 6), guide20('MA^2-MB^2', (-4, 4, 0), 0, 2), guide20('AM^2-16', (-16, 0, -12), 2, 4)]
modele('O20e-guide', T20 % 'pas à pas', 'Guidé : tester la condition en trois points.', 'TSPE-358', V20E, vides(V20E), delay=120)
