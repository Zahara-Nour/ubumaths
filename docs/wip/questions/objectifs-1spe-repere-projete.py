"""Écrit les 8 modèles neufs des objectifs « Projeté orthogonal et distance » (7 à 10), géométrie repérée, 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-geometrie-reperee-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-repere-projete.py scripts/questions/1spe-objectifs-repere-projete
"""
import sys

from objectifs_repere_commun import COULEUR, F, OPTIONS, PROJETE, REPERE, U, aff, au_choix, carres, cas, case, choix, col, det, dot, eq, err, fr, groupe, moins, pas_projete, plus, produits, pt, racine, remplace, reponse, tape, tourne, valeur, variation, ve, vec, vides

m = groupe(sys.argv[1], PROJETE)
MH = vec('MH')

# --- Objectif 7 : projeté orthogonal ou non --------------------------------------------------------------------------------------
T7 = 'Dire si un point est le projeté orthogonal d\'un autre sur une droite'
O7 = ['oui', 'non, car $H$ n\'est pas sur $d$', 'non, car $(MH)$ n\'est pas perpendiculaire à $d$']
M7 = {0: ('Oui', 'Vérifie les deux conditions : le point est sur la droite, et l\'angle est droit.'), 1: ('Pas sur la droite', 'Remplace $x$ et $y$ par les coordonnées de $H$ : l\'équation est vérifiée.'), 2: ('Pas perpendiculaire', 'Compare le vecteur formé par les deux points et un vecteur normal : ils sont colinéaires.')}


def cas7(d, p, h):
    n, w, x = d[:2], moins(h, p), valeur(d, h)
    j = 1 if x else 2 if det(w, n) else 0
    assert not x or not det(w, n), 'une seule raison de dire non'
    pas = [f'${remplace(d, h)}={fr(x)}$ : $H$ {"n\'est pas" if x else "est"} sur $d$.']
    if not x:
        y = dot(w, tourne(n))
        pas += [f'{ve(U, tourne(n))} dirige $d$, et {ve(MH, w)}.', f'${MH}\\cdot{U}={produits(w, tourne(n))}={fr(y)}$ : $(MH)$ {"n\'est pas" if y else "est"} perpendiculaire à $d$.']
    return j, [*pas, f'$H$ **{"est" if j == 0 else "n\'est pas"}** le projeté orthogonal de $M$ sur $d$.']


def oui7(d, p, h):
    j, pas = cas7(d, p, h)
    return au_choix(REPERE + f'la droite $d$ d\'équation ${eq(d)}$ et les points {pt("M", p)} et {pt("H", h)}.\n\n$H$ est-il le projeté orthogonal de $M$ sur $d$ ?', O7, j, M7, [], pas, 'Il y a deux conditions à vérifier : l\'une sur la position de $H$, l\'autre sur la direction de $(MH)$.')


def guide7(d, p, h):
    j, pas = cas7(d, p, h)
    n, w = d[:2], moins(h, p)
    u, x = tourne(n), valeur(d, h)
    y = dot(w, u)
    return variation(REPERE + f'la droite $d$ d\'équation ${eq(d)}$, de vecteur directeur {ve(U, u)}, et les points {pt("M", p)} et {pt("H", h)}.\n\nAvec les coordonnées de $H$, le membre de gauche de l\'équation vaut $?$.\n\n${MH}{col(("?", "?"))}$\n\n${MH}\\cdot{U}=?$\n\n$H$ est-il le projeté orthogonal de $M$ sur $d$ ?\n\n' + choix(O7, melanger=False), [],
                     [reponse(fr(x), (fr(x - d[2]), 'Constante oubliée', 'Ajoute aussi la constante de l\'équation.'), (fr(valeur(d, p)), 'Mauvais point', 'Tu as pris les coordonnées de $M$ : prends celles de $H$.')),
                      *(reponse(fr(w[i]), (fr(-w[i]), 'Sens du vecteur', 'Soustrais les coordonnées de $M$ à celles de $H$, dans cet ordre.'), (fr(F(h[i]) + p[i]), 'Somme', 'On soustrait les coordonnées, on ne les ajoute pas.')) for i in (0, 1)),
                      reponse(fr(y), (fr(w[0] * u[0] - w[1] * u[1]), 'Signe', 'On ajoute le produit des abscisses et celui des ordonnées.'), (fr(dot(w, n)), 'Vecteur normal', 'Prends le vecteur directeur donné, pas le vecteur normal.')),
                      case(str(j), [err(str(i), *z) for i, z in M7.items() if i != j])],
                     [pas[0], f'{ve(MH, w)} et ${MH}\\cdot{U}={produits(w, u)}={fr(y)}$.', pas[-1]], 'Premier test : $H$ est-il sur $d$ ? Second test : les vecteurs sont-ils orthogonaux ?')


V7E = [guide7(*x) for x in [((1, 2, -5), (3, 6), (1, 2)), ((2, -1, 3), (4, 1), (0, 3)), ((3, 1, -4), (5, 2), (1, 1)), ((1, -3, 2), (0, 4), (2, -2))]]
m('O7e-guide', T7 + ' : pas à pas', 'Le point est-il sur la droite, puis l\'angle est-il droit ?', '1SPE-328', V7E, vides(V7E), delay=150, options=OPTIONS)
V7 = [oui7(*x) for x in [((2, 1, -4), (5, 4), (1, 2)), ((1, -2, 3), (3, -2), (1, 2)), ((3, -1, 1), (6, -1), (3, 0)), ((1, 1, -5), (6, 3), (3, 2)), ((2, 3, -1), (1, 4), (-1, 1)), ((4, -1, 2), (3, 0), (-1, 1)), ((1, 4, 2), (3, 5), (2, -1))]]
m('O7a-oui-non', T7, 'Trois choix : oui, ou la raison du non.', '1SPE-328', V7, vides(V7), delay=120)

# --- Objectif 8 : coordonnées du projeté ----------------------------------------------------------------------------------------------
T8 = 'Dans le plan, calculer les coordonnées du projeté orthogonal d\'un point sur une droite : cas %d'
HINT = f'$H$ est sur $d$, et ${MH}$ est colinéaire à un vecteur normal à $d$.'


def deux(h, p, autre, *extra):
    """Les deux cases de H ; `autre` : le symétrique."""
    r = []
    for i in (0, 1):
        fixe = [('0' if h[i] else '1', 'Coordonnée modifiée', 'On se déplace parallèlement à un axe : cette coordonnée ne change pas.')] if h[i] == p[i] else []
        r.append(reponse(fr(h[i]), (fr(p[i]), 'Point de départ', 'C\'est une coordonnée de $M$ : le projeté doit être sur la droite.'), (fr(autre[i]), 'Point symétrique', 'Tu es allé deux fois trop loin : arrête-toi sur la droite.'), (fr(h[1 - i]), 'Coordonnées échangées', 'Tu as échangé l\'abscisse et l\'ordonnée.'), *((fr(e[i]), a, b) for e, a, b in extra), *fixe))
    return r


def proj8(h, n, t):
    p, d = cas(h, n, t)
    k = [f'$H({COULEUR % fr(h[0])}\\,;\\,{COULEUR % fr(h[1])})$']
    if all(n):
        pas = [*pas_projete(p, d, h), f'En remplaçant $k$ par ${fr(t)}$ : {k[0]}.']
    else:
        i = 0 if n[0] else 1
        pas = [f'$d$ est parallèle à l\'axe des {"ordonnées" if i == 0 else "abscisses"}, donc $(MH)$ est parallèle à l\'axe des {"abscisses" if i == 0 else "ordonnées"} : $H$ a la même {"ordonnée" if i == 0 else "abscisse"} que $M$.', f'$H$ est sur $d$, donc son {"abscisse" if i == 0 else "ordonnée"} est ${fr(h[i])}$ : {k[0]}.']
    return variation(REPERE + f'la droite $d$ d\'équation ${eq(d)}$ et le point {pt("M", p)}.\n\nLe projeté orthogonal de $M$ sur $d$ est $H(?\\,;\\,?)$.', [], deux(h, p, plus(h, n, t)), pas, HINT)


V8A = [proj8(*x) for x in [((1, 2), (2, 1), -2), ((3, -1), (1, -3), 1), ((3, 2), (1, 0), -4), ((-2, 1), (3, 2), -1), ((0, 4), (2, -1), 2), ((5, -2), (0, 1), 3), ((-1, -3), (1, 4), -1)]]
m('O8a-equation', T8 % 1, 'Équation cartésienne ; parfois une droite parallèle à un axe.', '1SPE-331', V8A, vides(V8A), level=2, delay=210, options=OPTIONS)


def cas_dir(h, u, t, s):
    """H = A + t u et M = H + s n, avec n orthogonal à u."""
    return tuple(map(int, plus(h, u, -t))), tuple(map(int, plus(h, tourne(u), s)))


def donnees(a, u, p, deux_points):
    return REPERE + (f'les points {pt("A", a)}, {pt("B", plus(a, u))} et {pt("M", p)}.' if deux_points else f'la droite $d$ passant par {pt("A", a)} et de vecteur directeur {ve(U, u)}, et le point {pt("M", p)}.')


def pas_dir(a, u, p, t, deux_points):
    v0, dir_ = moins(a, p), vec('AB') if deux_points else U
    return [*([f'{ve(vec("AB"), u)} dirige $(AB)$.'] if deux_points else []), f'$H$ est sur la droite, donc ${vec("AH")}=k{dir_}$ : $H\\left({aff(a[0], u[0])}\\,;\\,{aff(a[1], u[1])}\\right)$ et ${MH}{col((aff(v0[0], u[0]), aff(v0[1], u[1])))}$.', f'${MH}\\cdot{dir_}=0$ donne ${aff(dot(v0, u), dot(u, u)) if dot(v0, u) else fr(dot(u, u)) + "k"}=0$, donc $k={fr(t)}$.']


def proj8b(h, u, t, s, deux_points):
    a, p = cas_dir(h, u, t, s)
    nom = '$(AB)$' if deux_points else '$d$'
    return variation(donnees(a, u, p, deux_points) + f'\n\nLe projeté orthogonal de $M$ sur {nom} est $H(?\\,;\\,?)$.', [], deux(h, p, plus(h, tourne(u), -s), (a, 'Point A', 'C\'est une coordonnée de $A$ : le projeté est un autre point de la droite.')),
                     [*pas_dir(a, u, p, t, deux_points), f'En remplaçant $k$ par ${fr(t)}$ : $H({COULEUR % fr(h[0])}\\,;\\,{COULEUR % fr(h[1])})$.'], f'$H$ est sur la droite, et ${MH}$ est orthogonal à un vecteur directeur de la droite.')


C8 = [((2, 3), (2, 1), 1, 2, True), ((1, -1), (1, -2), 2, 1, False), ((-1, 2), (3, 1), -1, -1, True), ((4, 0), (1, 1), 3, 2, False), ((0, 1), (3, -2), 1, -1, True), ((3, -2), (-1, 3), 1, 1, False)]
V8B = [proj8b(*x) for x in C8]
m('O8b-points', T8 % 2, 'Droite donnée par deux points, ou par un point et un vecteur directeur.', '1SPE-331', V8B, vides(V8B), level=2, delay=240, options=OPTIONS)

# --- Objectif 9 : distance d'un point à une droite --------------------------------------------------------------------------------------
T9 = 'Calculer la distance d\'un point à une droite : cas %d'


def case9(c, *extra):
    return reponse(tape(c), (fr(c), 'Racine oubliée', 'C\'est le carré de la distance : il reste à prendre la racine carrée.'), *extra)


def fin9(h, p):
    w = moins(h, p)
    return [f'Le projeté orthogonal de $M$ est {pt("H", h)}, donc {ve(MH, w)}.', f'La distance est $MH=\\sqrt{{{carres(w)}}}={COULEUR % racine(dot(w, w))}$.']


H9 = 'Cette distance est la plus courte longueur entre $M$ et un point de la droite. Quel est ce point ?'


def dist9(h, n, t):
    p, d = cas(h, n, t)
    c = dot(n, n) * t * t
    return variation(REPERE + f'la droite $d$ d\'équation ${eq(d)}$ et le point {pt("M", p)}.\n\nLa distance de $M$ à $d$ est égale à $?$ (valeur exacte).', [],
                     [case9(c, (fr(abs(valeur(d, p))), 'Membre de gauche', 'C\'est la valeur du membre de gauche de l\'équation en $M$, pas une distance.'), (tape(dot(n, n)), 'Norme du vecteur normal', 'C\'est la norme du vecteur normal : il faut la longueur entre $M$ et son projeté.'))],
                     [*pas_projete(p, d, h), *fin9(h, p)], H9)


V9A = [dist9(*x) for x in [((1, 2), (1, 2), 2), ((3, -1), (3, -1), -1), ((-2, 1), (2, 3), 1), ((0, 4), (1, -1), 3), ((2, -3), (4, 3), 1), ((-1, -1), (2, -1), -3)]]
m('O9a-equation', T9 % 1, 'Droite donnée par une équation.', '1SPE-331', V9A, vides(V9A), level=2, delay=240, options=OPTIONS)


def dist9b(h, u, t, s):
    a, p = cas_dir(h, u, t, s)
    c = dot(u, u) * s * s
    b = plus(a, u)
    return variation(donnees(a, u, p, True) + '\n\nLa distance de $M$ à $(AB)$ est égale à $?$ (valeur exacte).', [],
                     [case9(c, (tape(dot(moins(a, p), moins(a, p))), 'Distance à A', 'C\'est la distance de $M$ à $A$ : il y a un point de la droite plus proche.'), (tape(dot(moins(b, p), moins(b, p))), 'Distance à B', 'C\'est la distance de $M$ à $B$ : il y a un point de la droite plus proche.'))],
                     [*pas_dir(a, u, p, t, True), *fin9(h, p)], H9)


V9B = [dist9b(*x) for x in [((2, 1), (1, 2), 2, 1), ((1, 3), (3, 1), -1, 2), ((-1, 0), (1, -1), 3, -2), ((4, 2), (2, 3), 2, 1), ((0, -2), (2, -1), -2, 2), ((3, 1), (3, -4), 2, 1)]]
m('O9b-deux-points', T9 % 2, 'Droite donnée par deux points.', '1SPE-331', V9B, vides(V9B), level=2, delay=270, options=OPTIONS)

# --- Objectif 10 : symétrique ---------------------------------------------------------------------------------------------------------------
T10 = 'Calculer les coordonnées du symétrique d\'un point par rapport à une droite'
MILIEU = '$H$ est le milieu de $[MM\']$ : chaque coordonnée de $M\'$ est le double de celle de $H$, moins celle de $M$.'


def sym10(h, n, t, guide=False):
    p, d = cas(h, n, t)
    q = plus(h, n, t)
    debut = REPERE + f'la droite $d$ d\'équation ${eq(d)}$ et le point {pt("M", p)}.\n\n'
    cases = [reponse(fr(q[i]), (fr(h[i]), 'Projeté orthogonal', 'C\'est une coordonnée du projeté : continue de l\'autre côté de la droite, à la même distance.'), (fr(p[i]), 'Point de départ', 'C\'est une coordonnée de $M$ : traverse la droite.'), (fr(-p[i]), 'Symétrie par rapport à l\'origine', 'Tu as pris l\'opposé : la symétrie se fait par rapport à la droite.'), (fr(2 * F(p[i]) - h[i]), 'Mauvais sens', 'Tu es parti du mauvais côté : le projeté est entre les deux points.')) for i in (0, 1)]
    fin_ = [MILIEU, f'$x_{{M\'}}=2\\times{fr(h[0]) if h[0] >= 0 else "(" + fr(h[0]) + ")"}-{fr(p[0]) if p[0] >= 0 else "(" + fr(p[0]) + ")"}={COULEUR % fr(q[0])}$ et $y_{{M\'}}=2\\times{fr(h[1]) if h[1] >= 0 else "(" + fr(h[1]) + ")"}-{fr(p[1]) if p[1] >= 0 else "(" + fr(p[1]) + ")"}={COULEUR % fr(q[1])}$.']
    pas = [*pas_projete(p, d, h), f'En remplaçant $k$ par ${fr(t)}$ : {pt("H", h)}.', *fin_]
    if guide:
        return variation(debut + 'Le projeté orthogonal de $M$ sur $d$ est $H(?\\,;\\,?)$.\n\n$H$ est le milieu du segment formé par $M$ et son symétrique $M\'$ par rapport à $d$.\n\nDonc le symétrique est $M\'(?\\,;\\,?)$.', [], [*deux(h, p, q), *cases], pas, 'Calcule d\'abord le projeté. Ensuite, va de $M$ à $H$, puis avance encore d\'autant.')
    return variation(debut + 'Le symétrique de $M$ par rapport à $d$ est $M\'(?\\,;\\,?)$.', [], cases, pas, 'La droite est la médiatrice du segment qui joint $M$ à son symétrique. Quel point de la droite est au milieu ?')


V10E = [sym10(*x, guide=True) for x in [((1, 2), (1, 1), -2), ((2, -1), (2, 1), 1), ((0, 3), (1, -2), 1), ((-1, 1), (3, 1), -1)]]
m('O10e-guide', T10 + ' : pas à pas', 'Le projeté orthogonal, puis le symétrique.', '1SPE-331', V10E, vides(V10E), level=2, delay=240, options=OPTIONS)
V10A = [sym10(*x) for x in [((2, 1), (1, 2), -1), ((1, 3), (1, -1), 2), ((-1, 2), (2, -1), -1), ((3, 0), (1, 3), 1), ((0, -2), (3, 2), -1), ((4, 1), (1, 1), -3)]]
m('O10a-symetrique', T10, 'Droite donnée par une équation.', '1SPE-331', V10A, vides(V10A), level=3, delay=270, options=OPTIONS)
