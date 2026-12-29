"""Écrit les 9 modèles neufs des objectifs « Systèmes d'équations » (11 à 14), équations dans l'espace, Tle spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-tspe-equations-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-equations-systemes.py scripts/questions/tspe-objectifs-equations-systemes
"""
import sys

from objectifs_equations_commun import (COULEUR, F, N, P, POSITIONS, Q, REPERE, SYSTEMES, U, aff, au_choix, colineaires, droites, fr, groupe, lineaire, moins, plus, position, pt, rapport, rep, reponse, systeme, variation, ve, vec, vides)
from objectifs_espace_commun import det, triplet
from objectifs_suites_commun import case, choix, err

modele, interp = groupe(sys.argv[1], SYSTEMES, ('T_SPE',)), groupe(sys.argv[1], POSITIONS, ('T_SPE',))
V, W, T = '\\vec{v}', '\\vec{w}', '\\vec{t}'
ABC_ = ('a', 'b', 'c')


def lignes(vecteurs, second, noms=ABC_):
    """Une ligne par coordonnée : a u + b v + c w = second."""
    return [f'{lineaire(c, noms)}={fr(s)}' for c, s in zip(zip(*vecteurs), second)]


def quel_systeme(enonce, juste, faux, etapes, hint):
    """La bonne option d'abord (mélangées à l'écran) ; `faux` : (lignes, nom, message)."""
    options = [systeme(juste), *(systeme(x) for x, *_ in faux)]
    assert len(set(options)) == len(options), options
    return variation(enonce + '\n\nLe système qui traduit ce problème est :\n\n' + choix([f'${o}$' for o in options]), [],
                     [case('0', [err(str(i + 1), n, m) for i, (_, n, m) in enumerate(faux)])], [*etapes, f'Le système est ${COULEUR % options[0]}$.'], hint)


# --- Objectif 11 : écrire le système -----------------------------------------------------------------------------------------------
T11 = 'Écrire le système qui traduit un problème de géométrie dans l\'espace : cas %d'


def base11(u, v, w, t):
    assert det(u, v, w)
    return quel_systeme(REPERE.replace(' orthonormé', '') + f'les vecteurs {ve(U, u)}, {ve(V, v)}, {ve(W, w)} et {ve(T, t)}.\n\n$({U},{V},{W})$ est une base de l\'espace. On cherche les coordonnées $(a\\,;\\,b\\,;\\,c)$ de ${T}$ dans cette base.', lignes((u, v, w), t),
                        [(lignes(list(zip(u, v, w)), t), 'Lignes et colonnes échangées', 'Chaque ligne du système traduit une coordonnée : la première ligne ne contient que des coordonnées $x$.'), (lignes((u, v, w), (0, 0, 0)), 'Second membre nul', f'La combinaison doit donner ${T}$, pas le vecteur nul.'),
                         (lignes((t, v, w), u), 'Vecteurs échangés', f'C\'est ${T}$ qui doit s\'écrire en fonction des trois autres.')],
                        [f'On cherche $a$, $b$ et $c$ tels que $a{U}+b{V}+c{W}={T}$.', 'On écrit cette égalité pour chaque coordonnée.'], f'Écris ${T}$ comme une combinaison des trois vecteurs de la base.')


V11A = [base11(*x) for x in [((1, 2, 0), (3, -1, 1), (0, 1, 4), (5, 2, -1)), ((2, 0, 1), (1, 3, -1), (-1, 1, 2), (4, 5, 1)), ((1, -1, 2), (0, 2, 3), (4, 1, 1), (3, -2, 6)), ((3, 1, 1), (-2, 0, 1), (1, 4, 2), (2, 5, 3)), ((1, 0, 3), (2, 1, -1), (0, 5, 2), (-1, 4, 2))]]
modele('O11a-coordonnees-dans-une-base', T11 % 1, 'Coordonnées d\'un vecteur dans une base.', 'TSPE-566', V11A, vides(V11A), delay=90)


def plan11(a, b, c, d):
    ab, ac, ad = moins(b, a), moins(c, a), moins(d, a)
    assert not colineaires(ab, ac)
    j = lignes((ab, ac), ad, 'ab')
    return quel_systeme(REPERE.replace(' orthonormé', '') + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)} et {pt("D", d)}.\n\n$A$, $B$ et $C$ ne sont pas alignés. On veut savoir si $D$ est dans le plan $(ABC)$ : les inconnues sont deux réels $a$ et $b$.', j,
                        [(lignes((b, c), d, 'ab'), 'Coordonnées des points', f'Il faut les coordonnées des vecteurs ${vec("AB")}$, ${vec("AC")}$ et ${vec("AD")}$, pas celles des points.'), (lignes((ab, ac), d, 'ab'), 'Point D au lieu du vecteur', f'Au second membre, il faut les coordonnées de ${vec("AD")}$, pas celles de $D$.'),
                         (lignes((ab, ac), (0, 0, 0), 'ab'), 'Second membre nul', f'La combinaison doit donner ${vec("AD")}$, pas le vecteur nul.')],
                        [f'$D$ est dans le plan $(ABC)$ quand il existe $a$ et $b$ tels que ${vec("AD")}=a{vec("AB")}+b{vec("AC")}$.', f'{ve(vec("AB"), ab)}, {ve(vec("AC"), ac)} et {ve(vec("AD"), ad)}.'], f'Deux vecteurs non colinéaires dirigent le plan : ${vec("AB")}$ et ${vec("AC")}$.')


V11B = [plan11(*x) for x in [((1, 0, 2), (3, 1, 1), (0, 2, 5), (4, -1, 3)), ((2, -1, 1), (1, 3, 2), (4, 0, -1), (0, 5, 2)), ((-1, 2, 0), (2, 3, 1), (1, -1, 4), (3, 0, 2)), ((1, 1, -2), (0, 4, 1), (3, 2, 0), (2, -3, 5)), ((3, 0, 1), (5, 2, 0), (1, 1, 4), (2, 3, -1))]]
modele('O11b-point-d-un-plan', T11 % 2, 'Point d\'un plan défini par trois points.', 'TSPE-567', V11B, vides(V11B), level=2, delay=120)


def droites11(a, u, b, v):
    def l(p, q):
        return [f'{aff(x, k, p)}={aff(y, m, q)}' for x, k, y, m in zip(a, u, b, v)]
    return quel_systeme(REPERE.replace(' orthonormé', '') + droites((a, u), (b, v), 't', 't') + '\n\nOn cherche les points communs à $d$ et $d\'$.', l('t', 's'),
                        [(l('t', 't'), 'Un seul paramètre', 'Un point commun n\'a pas forcément le même paramètre sur les deux droites : il faut deux lettres.'), ([f'{aff(0, k, "t")}={aff(0, m, "s")}' for k, m in zip(u, v)], 'Points oubliés', 'Il faut égaler les coordonnées complètes, avec les termes constants.'),
                         ([f'{aff(k, x, "t")}={aff(m, y, "s")}' for x, k, y, m in zip(a, u, b, v)], 'Point et vecteur échangés', 'Recopie les lignes des représentations : le paramètre multiplie les coordonnées du vecteur.')],
                        ['Le paramètre d\'un point commun peut être différent sur chaque droite : on le note $t$ sur $d$ et $s$ sur $d\'$.', 'On égale les coordonnées, ligne par ligne.'], 'Le même point peut-il avoir deux paramètres différents, un sur chaque droite ?')


V11C = [droites11(*x) for x in [((1, 2, -1), (2, -1, 3), (3, 0, 1), (1, 4, -2)), ((0, 3, 2), (1, 1, -2), (4, -1, 5), (-1, 2, 1)), ((2, -3, 1), (3, 2, 1), (1, 5, -2), (2, -1, 4)), ((4, 1, 3), (-1, 3, 2), (2, 6, 0), (1, -2, 5)), ((-2, 1, 5), (4, -1, 1), (3, 2, 1), (-1, 3, 2))]]
modele('O11c-droites', T11 % 3, 'Intersection de deux droites écrites avec le même paramètre.', 'TSPE-567', V11C, vides(V11C), level=2, delay=90)

# --- Objectif 12 : base ou non --------------------------------------------------------------------------------------------------------
O12 = ['forment une base de l\'espace', 'ne forment pas une base : deux d\'entre eux sont colinéaires', 'ne forment pas une base : ils sont coplanaires, mais deux à deux non colinéaires']
M12 = {0: ('Une base', 'Cherche une relation entre les trois vecteurs : il y en a une.'), 1: ('Deux vecteurs colinéaires', 'Compare les vecteurs deux par deux : aucun n\'est un multiple d\'un autre.'), 2: ('Coplanaires', 'Compare d\'abord les vecteurs deux par deux, puis cherche si l\'un est une combinaison des deux autres.')}


def base12(u, v, w, raison):
    paires = [(U, V, u, v), (U, W, u, w), (V, W, v, w)]
    col = [(a, b, rapport(x, y)) for a, b, x, y in paires if colineaires(x, y)]
    j = 1 if col else 2 if det(u, v, w) == 0 else 0
    s = systeme(lignes((u, v, w), (0, 0, 0)))
    if j == 1:
        a, b, k = col[0]
        r = [f'${b}={"-" if k == -1 else fr(k)}{a}$ : ces deux vecteurs sont colinéaires.']
    else:
        r = [f'$a{U}+b{V}+c{W}=\\vec{{0}}$ donne ${s}$.', raison]
    return au_choix(REPERE.replace(' orthonormé', '') + f'les vecteurs {ve(U, u)}, {ve(V, v)} et {ve(W, w)}.\n\nCes trois vecteurs :', O12, j, M12, [], [*r, f'Ces vecteurs **{O12[j]}**.'], f'Regarde d\'abord si deux vecteurs sont colinéaires. Sinon, résous le système donné par $a{U}+b{V}+c{W}=\\vec{{0}}$.')


NUL = 'La seule solution est $a=b=c=0$.'
V12 = [base12((1, 0, 2), (0, 1, 1), (0, 0, 3), 'La première ligne donne $a=0$, la deuxième $b=0$, puis la troisième $c=0$. ' + NUL), base12((1, 2, -1), (0, 1, 3), (2, 5, 1), f'$a=2$, $b=1$, $c=-1$ est une solution : ${W}=2{U}+{V}$.'), base12((2, -4, 6), (1, 3, 1), (-1, 2, -3), ''),
       base12((1, 1, 0), (1, -1, 0), (0, 2, 1), 'La troisième ligne donne $c=0$. Il reste $a+b=0$ et $a-b=0$, donc $a=b=0$. ' + NUL), base12((1, 0, 1), (0, 1, -1), (3, -2, 5), f'$a=3$, $b=-2$, $c=-1$ est une solution : ${W}=3{U}-2{V}$.'), base12((2, 1, 0), (0, 3, 1), (1, 0, 0), 'La troisième ligne donne $b=0$, la deuxième $a=0$, puis la première $c=0$. ' + NUL),
       base12((1, -1, 2), (3, 0, 1), (4, -1, 3), f'$a=1$, $b=1$, $c=-1$ est une solution : ${W}={U}+{V}$.')]
modele('O12a-base', 'Dire si trois vecteurs forment une base, avec leurs coordonnées', 'Une base, deux vecteurs colinéaires, ou trois vecteurs coplanaires deux à deux non colinéaires.', 'TSPE-371', V12, vides(V12), level=2, delay=150)

# --- Objectif 13 : coordonnées dans une base -----------------------------------------------------------------------------------------------
T13 = 'Calculer les coordonnées d\'un vecteur dans une base : cas %d'


def dans_base(u, v, w, r, etapes):
    t = tuple(sum(k * F(x[i]) for k, x in zip(r, (u, v, w))) for i in range(3))
    assert det(u, v, w)
    return variation(REPERE.replace(' orthonormé', '') + f'les vecteurs {ve(U, u)}, {ve(V, v)}, {ve(W, w)} et {ve(T, t)}.\n\n$({U},{V},{W})$ est une base de l\'espace. Dans cette base, les coordonnées de ${T}$ sont $(?\\,;\\,?\\,;\\,?)$.', [],
                     [reponse(str(k), (fr(x), 'Coordonnées du repère', f'Ce sont les coordonnées de ${T}$ dans le repère de départ, pas dans la base demandée.'), (str(-k), 'Signe', 'Vérifie ce nombre dans les trois lignes du système.')) for k, x in zip(r, t)],
                     [f'$a{U}+b{V}+c{W}={T}$ donne ${systeme(lignes((u, v, w), t))}$.', etapes, f'Les coordonnées cherchées sont ${COULEUR % triplet(*r)}$.'], f'Écris le système donné par $a{U}+b{V}+c{W}={T}$.')


V13A = [dans_base((1, 2, 1), (0, 1, 3), (0, 0, 2), (3, -1, 2), 'La première ligne donne $a=3$. La deuxième donne alors $b=-1$, puis la troisième $c=2$.'), dans_base((2, 1, 0), (1, 0, 0), (0, 3, 1), (1, 4, -2), 'La troisième ligne donne $c=-2$. La deuxième donne alors $a=1$, puis la première $b=4$.'),
        dans_base((0, 1, 4), (0, 0, 1), (3, 2, 1), (-1, 5, 2), 'La première ligne donne $c=2$. La deuxième donne alors $a=-1$, puis la troisième $b=5$.'), dans_base((1, 3, 0), (2, 1, 1), (1, 0, 0), (2, -3, 1), 'La troisième ligne donne $b=-3$. La deuxième donne alors $a=2$, puis la première $c=1$.'), dans_base((0, 2, 0), (1, 1, 0), (2, -1, 1), (4, 1, -3), 'La troisième ligne donne $c=-3$. La première donne alors $b=1$, puis la deuxième $a=4$.')]
modele('O13a-de-proche-en-proche', T13 % 1, 'Le système se résout ligne par ligne.', 'TSPE-566', V13A, vides(V13A), delay=150)
V13B = [dans_base((1, 1, 0), (1, -1, 0), (0, 0, 2), (3, -1, 2), 'En ajoutant les deux premières lignes, on obtient $2a=6$, donc $a=3$, puis $b=-1$. La troisième ligne donne $c=2$.'), dans_base((2, 0, 1), (1, 0, -1), (0, 1, 0), (1, 4, -2), 'En ajoutant la première et la troisième ligne, on obtient $3a=3$, donc $a=1$, puis $b=4$. La deuxième ligne donne $c=-2$.'),
        dans_base((0, 1, 3), (0, 2, -2), (1, 0, 0), (2, -3, 5), 'En ajoutant les deux dernières lignes, on obtient $4a=8$, donc $a=2$, puis $b=-3$. La première ligne donne $c=5$.'), dans_base((1, 2, 1), (3, -3, 0), (0, 0, 1), (-2, 1, 4), 'En ajoutant les deux premières lignes, on obtient $3a=-6$, donc $a=-2$, puis $b=1$. La troisième ligne donne $c=4$.'), dans_base((1, 0, 1), (1, 1, -1), (0, 2, 0), (4, 2, -3), 'En ajoutant la première et la troisième ligne, on obtient $2a=8$, donc $a=4$, puis $b=2$. La deuxième ligne donne $c=-3$.')]
modele('O13b-combiner-deux-lignes', T13 % 2, 'Il faut combiner deux lignes du système.', 'TSPE-566', V13B, vides(V13B), level=2, delay=180)

# --- Objectif 14 : interpréter les solutions -------------------------------------------------------------------------------------------------
T14 = 'Interpréter géométriquement les solutions d\'un système : cas %d'


def interprete(enonce, options, j, messages, raison, hint):
    return au_choix(enonce, options, j, messages, [], [raison, f'Conclusion : **{options[j].replace(f"à ${P}$", "au plan").replace(f"${P}$", "le plan").replace("$d$ et $d'" + "$", "les droites").replace("$d$", "la droite")}**.'], hint)


O14A = [f'$d$ et ${P}$ ont un seul point commun', f'$d$ est strictement parallèle à ${P}$', f'$d$ est contenue dans ${P}$']
M14A = {0: ('Un seul point commun', 'Il faut une seule valeur de $t$ : compte les solutions.'), 1: ('Strictement parallèle', 'Il faudrait que l\'équation n\'ait aucune solution.'), 2: ('Contenue dans le plan', 'Il faudrait que toutes les valeurs de $t$ conviennent.')}


def inter_dp(equation, j, raison):
    return interprete(f'On cherche les points communs à une droite $d$, donnée par une représentation paramétrique de paramètre $t$, et à un plan ${P}$. En remplaçant $x$, $y$ et $z$ dans l\'équation de ${P}$, on obtient :\n\n$${equation}$$\n\nOn peut en déduire que :', O14A, j, M14A, raison, 'Combien de valeurs de $t$ conviennent ? Chacune donne un point commun.')


V14A = [inter_dp('0t+3=0', 1, 'Aucune valeur de $t$ ne convient : il n\'y a aucun point commun.'), inter_dp('2t-6=0', 0, 'Une seule valeur convient, $t=3$ : elle donne un seul point commun.'), inter_dp('0t=0', 2, 'Toutes les valeurs de $t$ conviennent : tous les points de la droite sont dans le plan.'), inter_dp('5t=0', 0, 'Une seule valeur convient, $t=0$ : elle donne un seul point commun.'), inter_dp('4+3t=3t-1', 1, 'L\'équation devient $4=-1$ : aucune valeur de $t$ ne convient, il n\'y a aucun point commun.'), inter_dp('2t+5=5+2t', 2, 'L\'égalité est vraie pour toutes les valeurs de $t$ : tous les points de la droite sont dans le plan.')]
interp('O14a-droite-et-plan', T14 % 1, 'Une droite et un plan.', 'TSPE-568', V14A, vides(V14A), delay=60)
O14B = ['$d$ et $d\'$ sont sécantes', '$d$ et $d\'$ sont strictement parallèles', '$d$ et $d\'$ sont confondues', '$d$ et $d\'$ ne sont pas coplanaires']
M14B = {0: ('Sécantes', 'Il faudrait un seul couple solution.'), 1: ('Strictement parallèles', 'Il faudrait aucune solution et des vecteurs directeurs colinéaires.'), 2: ('Confondues', 'Il faudrait une infinité de solutions.'), 3: ('Non coplanaires', 'Il faudrait aucune solution et des vecteurs directeurs non colinéaires.')}


def inter_dd(solutions, vecteurs, j, raison):
    return interprete(f'On cherche les points communs à deux droites $d$ et $d\'$, données par des représentations paramétriques de paramètres $t$ et $s$. Leurs vecteurs directeurs {vecteurs} colinéaires. Le système d\'inconnues $t$ et $s$ {solutions}.\n\nOn peut en déduire que :', O14B, j, M14B, raison, 'Compte les points communs, puis regarde les vecteurs directeurs.')


V14B = [inter_dd('a un seul couple solution, $(2\\,;\\,-1)$', 'ne sont pas', 0, 'Il y a un seul point commun.'), inter_dd('n\'a aucune solution', 'ne sont pas', 3, 'Il n\'y a aucun point commun et les directions sont différentes.'), inter_dd('n\'a aucune solution', 'sont', 1, 'Il n\'y a aucun point commun et les droites ont la même direction.'), inter_dd('a une infinité de solutions', 'sont', 2, 'Il y a une infinité de points communs.'), inter_dd('a un seul couple solution, $(0\\,;\\,0)$', 'ne sont pas', 0, 'Le couple $(0\\,;\\,0)$ est bien une solution : il donne un seul point commun.')]
interp('O14b-deux-droites', T14 % 2, 'Deux droites.', 'TSPE-568', V14B, vides(V14B), delay=60)
O14C = [f'${P}$ et ${Q}$ sont sécants selon une droite', f'${P}$ et ${Q}$ sont strictement parallèles', f'${P}$ et ${Q}$ sont confondus']
M14C = {0: ('Sécants', 'Il faudrait que les solutions décrivent une droite, avec un seul paramètre.'), 1: ('Strictement parallèles', 'Il faudrait que le système n\'ait aucune solution.'), 2: ('Confondus', 'Il faudrait que tous les points d\'un plan soient aussi dans l\'autre.')}


def inter_pp(solutions, j, raison):
    v = au_choix(f'On cherche les points communs à deux plans ${P}$ et ${Q}$ avec le système formé par leurs équations. {solutions}\n\nOn peut en déduire que :', O14C, j, M14C, [], [raison, 'Conclusion : les plans sont **' + ['sécants selon une droite', 'strictement parallèles', 'confondus'][j] + '**.'], 'Les solutions sont les points communs. Quel ensemble forment-elles ?')
    return v


V14C = [inter_pp('Les solutions sont les triplets $(1+2t\\,;\\,t\\,;\\,3-t)$, avec $t$ réel.', 0, 'On reconnaît une représentation paramétrique : les points communs forment la droite passant par $(1\\,;\\,0\\,;\\,3)$ et dirigée par $\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$.'), inter_pp('Le système n\'a aucune solution.', 1, 'Les deux plans n\'ont aucun point commun.'),
        inter_pp('Les deux équations sont équivalentes.', 2, 'Tout point d\'un plan est aussi dans l\'autre.'), inter_pp('Les solutions sont les triplets $(4\\,;\\,-t\\,;\\,t)$, avec $t$ réel.', 0, 'On reconnaît une représentation paramétrique : les points communs forment la droite passant par $(4\\,;\\,0\\,;\\,0)$ et dirigée par $\\begin{pmatrix}0\\\\-1\\\\1\\end{pmatrix}$.'), inter_pp('En combinant les deux équations, on obtient $0=5$.', 1, 'Cette égalité est fausse : le système n\'a aucune solution, donc les plans n\'ont aucun point commun.')]
interp('O14c-deux-plans', T14 % 3, 'Deux plans.', 'TSPE-568', V14C, vides(V14C), delay=60)
