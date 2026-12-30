"""Écrit les 12 modèles neufs du groupe « Résoudre un problème de géométrie » (objectifs 26 à 30).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g6.py scripts/questions/2de-objectifs-vecteurs-problemes
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], VEC, N)


def P(nom, c):
    return f'${point(nom, E(c[0]), E(c[1]))}$'


def liste(mots):
    return ', '.join(mots[:-1]) + ' et ' + mots[-1]


def ecart(m, pts, i):
    return f'({pts[m[1]][i]})-({pts[m[0]][i]})'


def vect(m, pts):
    return f'{v(m)}{col(E(ecart(m, pts, 0)), E(ecart(m, pts, 1)))}'


def carre(m, pts):
    return f'({ecart(m, pts, 0)})^2+({ecart(m, pts, 1)})^2'


def ligne_carre(m, pts):
    return f'{m}^2={E(ecart(m, pts, 0), "()")}^2+{E(ecart(m, pts, 1), "()")}^2={E(carre(m, pts))}'


# --- Objectif 26 : quatrième sommet ---------------------------------------------------------------------------
AUTRE = 'Mauvais sommet opposé', 'Ce point donne un parallélogramme, mais les lettres n\'y sont pas dans cet ordre : fais un dessin.'
ENVERS = 'Vecteur à l\'envers', 'L\'un des deux vecteurs est à l\'envers : suis l\'ordre des lettres en tournant autour de la figure.'


def sommet(quad, inconnu):
    i = quad.index(inconnu)
    suivant, oppose, avant = (quad[(i + k) % 4] for k in (1, 2, 3))
    pts = {n: (n.lower() + 'x', n.lower() + 'y') for n in 'ABCD'}
    connus = [n for n in 'ABCD' if n != inconnu]
    n, o, a = pts[suivant], pts[oppose], pts[avant]
    x, y = (f'{n[j]}+{a[j]}-{o[j]}' for j in (0, 1))
    cases, conds = couple(x, y, [(f'{n[0]}+{o[0]}-{a[0]}', f'{n[1]}+{o[1]}-{a[1]}', *ENVERS), (f'{a[0]}+{o[0]}-{n[0]}', f'{a[1]}+{o[1]}-{n[1]}', *AUTRE)])
    u, w = inconnu + suivant, avant + oppose
    return variation(REPERE + f'les points {liste([P(c, pts[c]) for c in connus])}.\n\nDonne les coordonnées du point ${inconnu}$ tel que ${quad}$ soit un parallélogramme.\n\n$${inconnu}(?\\,;\\,?)$$',
                     [var(z, '-6..6') for c in connus for z in pts[c]], cases,
                     [f'${quad}$ est un parallélogramme quand ${v(u)}={v(w)}$.', f'On calcule ${vect(w, pts)}$.']
                     + [f'${z}_{suivant}-{z}_{inconnu}={E(ecart(w, pts, j))}$, donc ${z}_{inconnu}={E(n[j])}-{E(ecart(w, pts, j), "()")}={E(b)}$.' for j, (z, b) in enumerate([('x', x), ('y', y)])],
                     f'Fais un dessin et place les lettres ${quad}$ dans l\'ordre : quel vecteur est égal à ${v(u)}$ ?',
                     conds + [f'abs(({n[0]}-{o[0]})*({a[1]}-{o[1]})-({n[1]}-{o[1]})*({a[0]}-{o[0]})) >= 4'])


JS = {'ax': 1, 'ay': -2, 'bx': 4, 'by': 1, 'cx': 3, 'cy': 5, 'dx': -2, 'dy': 4}
sans = lambda c: {k: x for k, x in JS.items() if k[0] != c}
modele('O26a-quatrieme-sommet', 'Trouver le quatrième sommet d\'un parallélogramme : cas 1', None, '2-493', [sommet('ABCD', 'D')], [sans('d')], delay=90)
modele('O26b-sommet-autre-ordre', 'Trouver le quatrième sommet d\'un parallélogramme : cas 2', None, '2-493',
       [sommet('ABDC', 'D'), sommet('ABCD', 'B'), sommet('ABCD', 'A')], [sans('d'), sans('b'), sans('a')], delay=120)

# --- Objectif 27 : nature d'un triangle -----------------------------------------------------------------------
PQ = [var('ax', '-3..3'), var('ay', '-3..3'), var('p', '1..3;±'), var('q', '1..3;±')]
JQ = {'ax': 1, 'ay': -2, 'p': 3, 'q': 1}
TRI = ['isocèle, mais pas rectangle', 'rectangle, mais pas isocèle', 'rectangle et isocèle', 'ni isocèle, ni rectangle']
VRAI = [(1, 0), (0, 1), (1, 1), (0, 0)]
# Genre : second côté de l'angle au sommet, variables, conditions, valeurs, indice de la bonne réponse
GENRES = {
    'rect': ('-k*q', 'k*p', [var('k', '2|-2|3')], [], {'k': -2}, 1),
    'deux': ('-k*q', 'k*p', [var('k', '1|-1')], [], {'k': 1}, 2),
    'iso': ('k*q', 'k*p', [var('k', '1|-1')], ['abs(p) != abs(q)'], {'k': 1}, 0),
    'rien': ('-q', 'p+k', [var('k', '1|-1')], [], {'k': 1}, 3),
}


def triangle(genre, s):
    wx, wy, plus, conditions, jeu, juste = GENRES[genre]
    x, y = [n for n in 'ABC' if n != s]
    pts = {s: ('ax', 'ay'), x: ('ax+p', 'ay+q'), y: (f'ax+{wx}'.replace('+-', '-'), f'ay+{wy}')}
    cotes = [''.join(sorted(m)) for m in (s + x, s + y, x + y)]
    a, b, c = (carre(m, pts) for m in cotes)
    if genre == 'rien':
        conditions = [f'({i}) - ({j}) != 0' for i, j in ((a, b), (a, c), (b, c), (f'({a})+({b})', c), (f'({a})+({c})', b), (f'({b})+({c})', a))]
    iso, rect = VRAI[juste]
    erreurs = {}
    for i, (oi, orr) in enumerate(VRAI):
        if i == juste:
            continue
        if orr != rect:
            erreurs[i] = ('Angle droit manqué', 'Compare le plus grand carré à la somme des deux autres : ils sont égaux.') if rect else ('Angle droit inventé', 'Le plus grand carré n\'est pas égal à la somme des deux autres : pas d\'angle droit.')
        else:
            erreurs[i] = ('Côtés égaux manqués', 'Compare les trois longueurs : deux côtés sont égaux.') if iso else ('Côtés égaux inventés', 'Compare les trois longueurs : elles sont toutes différentes.')
    fin = [f'${cotes[0]}^2={cotes[1]}^2$ : triangle isocèle en ${s}$.' if iso else 'Les trois longueurs sont différentes : le triangle n\'est pas isocèle.',
           f'${cotes[0]}^2+{cotes[1]}^2={cotes[2]}^2$ : triangle rectangle en ${s}$.' if rect else 'Le plus grand carré n\'est pas la somme des deux autres : le triangle n\'est pas rectangle.']
    return qcm(ORTHO + f'les points {liste([P(n, pts[n]) for n in "ABC"])} du plan.\n\nQuelle est la nature du triangle $ABC$ ?', TRI, juste, erreurs, PQ + plus, [f'${ligne_carre(m, pts)}$.' for m in cotes] + fin,
               'Calcule les carrés des trois longueurs ; compare-les, puis pense au théorème de Pythagore.', conditions)


def triangles(nom, titre, cas):
    modele(nom, titre, None, '2-493', [triangle(*c) for c in cas], [{**JQ, **GENRES[g][4]} for g, _ in cas], delay=150)


triangles('O27a-triangle-rectangle', 'Trouver la nature d\'un triangle : cas 1', [('rect', 'A'), ('deux', 'B'), ('rect', 'C'), ('deux', 'C')])
triangles('O27b-triangle-non-rectangle', 'Trouver la nature d\'un triangle : cas 2', [('iso', 'B'), ('rien', 'A'), ('iso', 'C'), ('rien', 'B')])

# --- Objectif 28 : nature d'un quadrilatère -------------------------------------------------------------------
QUA = ['trapèze', 'parallélogramme', 'rectangle', 'losange', 'carré', 'aucun de ces quadrilatères']
PRECIS = {'carré': QUA[:4], 'rectangle': QUA[:2], 'losange': QUA[:2], 'parallélogramme': QUA[:1], 'trapèze': [], QUA[5]: []}
NON = {
    'trapèze': 'Aucun côté n\'est parallèle au côté opposé : calcule les déterminants.',
    'parallélogramme': 'Deux côtés opposés ne donnent pas le même vecteur : compare leurs coordonnées.',
    'rectangle': 'Il n\'y a pas d\'angle droit : compare les carrés des longueurs.',
    'losange': 'Deux côtés qui se suivent n\'ont pas la même longueur.',
    'carré': 'Un carré est à la fois un rectangle et un losange : ce n\'est pas le cas ici.',
    QUA[5]: 'Regarde les côtés opposés : au moins deux sont parallèles.',
}
RS = [var('r', '1..4;±'), var('s', '1..4;±')]
DET = 'abs(p*s-q*r) >= 6'


def quadri(nature, wx, wy, cx, cy, plus, conditions, etapes):
    pts = {'A': ('ax', 'ay'), 'B': ('ax+p', 'ay+q'), 'C': (f'ax+{cx}', f'ay+{cy}'), 'D': (f'ax+{wx}', f'ay+{wy}')}
    juste = QUA.index(nature)
    erreurs = {i: ('Pas assez précis', 'C\'est vrai, mais une autre réponse est plus précise.') if o in PRECIS[nature] else (f'{o.capitalize()} à tort', NON[o]) for i, o in enumerate(QUA) if i != juste}
    return qcm(ORTHO + f'les points {liste([P(n, pts[n]) for n in "ABCD"])}.\n\nQuelle est la nature du quadrilatère $ABCD$ ? Choisis la réponse la plus précise.', QUA, juste, erreurs, PQ + plus, etapes(pts),
               'Compare d\'abord les vecteurs des côtés opposés ; ensuite, s\'il le faut, les longueurs.', conditions)


def det(m, n, pts):
    return f'({ecart(m, pts, 0)})*({ecart(n, pts, 1)})-({ecart(m, pts, 1)})*({ecart(n, pts, 0)})'


def par(nature, losange, rectangle):
    def etapes(pts):
        return [f'${vect("AB", pts)}$ et ${vect("DC", pts)}$ : ces vecteurs sont égaux, $ABCD$ est un parallélogramme.', f'${ligne_carre("AB", pts)}$.', f'${ligne_carre("AD", pts)}$.', f'${ligne_carre("BD", pts)}$.',
                '$AB=AD$ : c\'est un losange.' if losange else '$AB\\neq AD$ : ce n\'est pas un losange.',
                '$AB^2+AD^2=BD^2$ : il y a un angle droit, c\'est un rectangle.' if rectangle else '$AB^2+AD^2\\neq BD^2$ : ce n\'est pas un rectangle.'] + (['À la fois losange et rectangle : c\'est un carré.'] if losange and rectangle else [])
    return etapes


def trap(m, n):
    return lambda pts: [f'${vect(m, pts)}$ et ${vect(n, pts)}$.', 'Ces vecteurs sont colinéaires, mais pas égaux : deux côtés sont parallèles, sans avoir la même longueur.', 'C\'est un trapèze, pas un parallélogramme.']


def rien(pts):
    return [f'${vect(m, pts)}$ et ${vect(n, pts)}$ : leur déterminant vaut ${E(det(m, n, pts))}$, pas zéro.' for m, n in (('AB', 'DC'), ('AD', 'BC'))] + ['Aucun côté n\'est parallèle au côté opposé.']


K = lambda e: [var('k', e)]
modele('O28a-quadrilatere-paralleles', 'Trouver la nature d\'un quadrilatère : cas 1', None, '2-493',
       [quadri('parallélogramme', 'r', 's', 'p+r', 'q+s', RS, [DET, 'p*r+q*s != 0', 'p^2+q^2 != r^2+s^2'], par('parallélogramme', False, False)),
        quadri('trapèze', 'r', 's', 'r+k*p', 's+k*q', RS + K('2|3'), [DET], trap('AB', 'DC')),
        quadri('trapèze', 'r', 's', 'p+k*r', 'q+k*s', RS + K('2'), [DET], trap('AD', 'BC')),
        quadri(QUA[5], 'r', 's', 'r+2*p', 's+2*q+1', RS, [DET, 's+q+1 != 0', '(r)*(s+q+1)-(s)*(r+p) != 0'], rien)],
       [{**JQ, 'r': -1, 's': 4}, {**JQ, 'r': -1, 's': 4, 'k': 2}, {**JQ, 'r': -1, 's': 4, 'k': 2}, {**JQ, 'r': -1, 's': 4}], delay=180)
modele('O28b-rectangle-losange-carre', 'Trouver la nature d\'un quadrilatère : cas 2', None, '2-493',
       [quadri('rectangle', '(-k*q)', 'k*p', 'p-k*q', 'q+k*p', K('2|-2|3'), [], par('rectangle', False, True)),
        quadri('losange', 'k*q', 'k*p', 'p+k*q', 'q+k*p', K('1|-1'), ['abs(p) != abs(q)'], par('losange', True, False)),
        quadri('carré', '(-k*q)', 'k*p', 'p-k*q', 'q+k*p', K('1|-1'), [], par('carré', True, True))],
       [{**JQ, 'k': 2}, {**JQ, 'k': -1}, {**JQ, 'k': 1}], delay=180)

# --- Objectif 29 : cercle, médiatrice -------------------------------------------------------------------------
NOMS = 'CDEFG'


def cocher_points(donnees, lieu, base, options, etapes, hint, variables, conditions):
    pts = {NOMS[i]: (f'{base[0]}+({o[0]})', f'{base[1]}+({o[1]})') for i, o in enumerate(options)}
    justes = [i for i, o in enumerate(options) if o[2] is None]
    return cocher(ORTHO + donnees + f'\n\nCoche **tous** les points qui sont sur {lieu}.', [P(n, pts[n]) for n in pts], justes, {i: o[2] for i, o in enumerate(options) if o[2]}, variables,
                  etapes(pts) + ['Les points cherchés sont ' + liste([f'${NOMS[i]}$' for i in justes]) + '.'], hint, conditions, melanger=False)


PC = [var('ax', '-3..3'), var('ay', '-3..3'), var('p', '1..5;±'), var('q', '1..5;±')]
SOM = ('p+q', '0', ('Écarts ajoutés', 'La distance n\'est pas la somme des deux écarts : calcule la racine carrée de la somme de leurs carrés.'))
PRO = ('-p', 'q+1', ('Presque', 'Ce point est tout près du cercle, mais il n\'est pas à la bonne distance du centre.'))
DBL = ('2*p', '2*q', ('Deux fois trop loin', 'Ce point est aligné avec le centre et $B$, mais deux fois trop loin du centre.'))


def cercle(options):
    return cocher_points(f'les points {P("A", ("ax", "ay"))} et {P("B", ("ax+p", "ay+q"))}.', 'le cercle de centre $A$ qui passe par $B$', ('ax', 'ay'), options,
                         lambda pts: [f'Carré du rayon : ${ligne_carre("AB", {"A": ("ax", "ay"), "B": ("ax+p", "ay+q")})}$.'] + [f'${ligne_carre("A" + n, {"A": ("ax", "ay"), **pts})}$.' for n in pts],
                         'Un point est sur le cercle quand sa distance au centre est égale au rayon : compare les carrés.', PC, ['abs(p) != abs(q)', 'p+q != 0'])


JC = {'ax': 1, 'ay': -2, 'p': 3, 'q': 2}
modele('O29a-points-cercle', 'Dire si un point est sur un cercle ou sur une médiatrice : cas 1', None, '2-493',
       [cercle([SOM, ('-q', 'p', None), PRO, ('p', '-q', None), DBL]), cercle([('-p', '-q', None), DBL, ('q', 'p', None), ('-q', '-p', None), PRO]), cercle([PRO, SOM, DBL, ('q', '-p', None), ('-p', 'q', None)])], [JC] * 3, delay=180)
PM = [var('mx', '-3..3'), var('my', '-3..3'), var('p', '1..3;±'), var('q', '1..3;±')]
ALI = ('2*p', '2*q', ('Sur la droite du segment', 'Ce point est aligné avec $A$ et $B$ : il est plus près de l\'un que de l\'autre.'))
PRM = ('-q', 'p+1', ('Presque', 'Ce point est tout près de la médiatrice, mais ses deux distances sont différentes.'))
SGM = ('q', 'p', ('Signe', 'Vérifie les deux distances : elles ne sont pas égales.'))


def mediatrice(options):
    ab = {'A': ('mx-p', 'my-q'), 'B': ('mx+p', 'my+q')}
    return cocher_points(f'les points {P("A", ab["A"])} et {P("B", ab["B"])}.', 'la médiatrice du segment $[AB]$', ('mx', 'my'), options,
                         lambda pts: ['Un point est sur la médiatrice quand il est à la même distance de $A$ et de $B$.'] + [f'${n}A^2={E(carre(n + "A", {**ab, **pts}))}$ et ${n}B^2={E(carre(n + "B", {**ab, **pts}))}$.' for n in pts],
                         'Pour chaque point, calcule les carrés de ses distances à $A$ et à $B$, puis compare-les.', PM, ['abs(p) != abs(q)'])


JM = {'mx': 1, 'my': -2, 'p': 3, 'q': 2}
modele('O29b-points-mediatrice', 'Dire si un point est sur un cercle ou sur une médiatrice : cas 2', None, '2-493',
       [mediatrice([ALI, ('-q', 'p', None), SGM, ('0', '0', None), PRM]), mediatrice([('q', '-p', None), PRM, ALI, ('-2*q', '2*p', None), SGM]), mediatrice([SGM, ('0', '0', None), ('2*q', '-2*p', None), PRM, ('-q', 'p', None)])], [JM] * 3, delay=180)

# --- Objectif 30 : choisir la méthode -------------------------------------------------------------------------
METH = ['comparer des longueurs', 'calculer un déterminant', 'montrer que deux vecteurs sont égaux', 'utiliser la relation de Chasles']
LON, DETE, EGA, CHA = range(4)
L, V, J = alphabet('ABCDMI', 'EFGHNJ', 'RSTUPK')
POURQUOI = {
    LON: 'Des longueurs ne disent rien de la direction : elles ne suffisent pas ici.',
    DETE: 'Un déterminant nul dit seulement que deux vecteurs ont la même direction : ce n\'est pas ce qu\'on cherche ici.',
    EGA: 'Ici, on n\'a pas besoin de deux vecteurs égaux.',
    CHA: 'La relation de Chasles sert à transformer une somme de vecteurs ; ici, on a des coordonnées et rien à transformer.',
}
SANSCO = 'Il n\'y a ni coordonnées ni longueurs : on ne peut que transformer l\'écriture des vecteurs.'


def methode(cadre, but, juste, raison):
    return qcm(f'{cadre} On veut démontrer que {but}.\n\nQuelle est la méthode la plus directe ?', METH, juste, {i: (METH[i].capitalize(), SANSCO if juste == CHA else POURQUOI[i]) for i in range(4) if i != juste}, [J], raison,
               'Que veut-on démontrer : une direction, une longueur, un même déplacement, une égalité avec des sommes ?', melanger=False)


CO = 'Dans un repère orthonormé, on connaît les coordonnées des points.'
SANS = 'Sur une figure sans repère, on n\'a aucune coordonnée.'


def methodes(nom, n, cas, noeud=VEC, pt_='2-493'):
    modele(nom, f'Choisir la méthode adaptée : cas {n}', None, pt_, cas, [[{'j': i % 3}] for i in range(len(cas))], noeud=noeud, delay=45)


methodes('O30a-methode-determinant', 1, [
    methode(CO, f'les points ${L("A")}$, ${L("B")}$ et ${L("C")}$ sont alignés', DETE, [f'Les points sont alignés quand ${V("AB")}$ et ${V("AC")}$ sont colinéaires.', 'On calcule leur déterminant : il doit être nul.']),
    methode(CO, f'les droites $({L("AB")})$ et $({L("CD")})$ sont parallèles', DETE, [f'Les droites sont parallèles quand ${V("AB")}$ et ${V("CD")}$ sont colinéaires.', 'On calcule leur déterminant : il doit être nul.']),
    methode(CO, f'le point ${L("M")}$ est sur la droite $({L("AB")})$', DETE, [f'Le point est sur la droite quand ${V("AM")}$ et ${V("AB")}$ sont colinéaires.', 'On calcule leur déterminant : il doit être nul.'])])
methodes('O30b-methode-vecteurs-egaux', 2, [
    methode(CO, f'le quadrilatère ${L("ABCD")}$ est un parallélogramme', EGA, [f'${L("ABCD")}$ est un parallélogramme quand ${V("AB")}={V("DC")}$.', 'On compare les coordonnées de ces deux vecteurs.']),
    methode(CO, f'le point ${L("I")}$ est le milieu du segment $[{L("AB")}]$', EGA, [f'${L("I")}$ est le milieu quand ${V("AI")}={V("IB")}$.', 'On compare les coordonnées de ces deux vecteurs.']),
    methode(CO, f'la translation qui transforme ${L("A")}$ en ${L("B")}$ transforme aussi ${L("C")}$ en ${L("D")}$', EGA, [f'C\'est la même translation quand ${V("AB")}={V("CD")}$.', 'On compare les coordonnées de ces deux vecteurs.'])])
methodes('O30c-methode-longueurs', 3, [
    methode(CO, f'le triangle ${L("ABC")}$ est rectangle en ${L("A")}$', LON, [f'On calcule ${L("AB")}^2$, ${L("AC")}^2$ et ${L("BC")}^2$.', 'On conclut avec la réciproque du théorème de Pythagore.']),
    methode(CO, f'le triangle ${L("ABC")}$ est isocèle en ${L("A")}$', LON, [f'Le triangle est isocèle en ${L("A")}$ quand ${L("AB")}={L("AC")}$ : ce sont deux longueurs.']),
    methode(CO, f'le point ${L("C")}$ est sur le cercle de centre ${L("A")}$ qui passe par ${L("B")}$', LON, [f'Le point est sur le cercle quand ${L("AC")}={L("AB")}$ : ce sont deux longueurs.']),
    methode(CO, f'le point ${L("M")}$ est sur la médiatrice du segment $[{L("AB")}]$', LON, [f'Le point est sur la médiatrice quand ${L("MA")}={L("MB")}$ : ce sont deux longueurs.'])])
methodes('O30d-methode-chasles', 4, [
    methode(SANS + f' Le point ${L("I")}$ est le milieu du segment $[{L("AB")}]$.', f'${V("MA")}+{V("MB")}=2\\,{V("MI")}$', CHA, [f'On passe par ${L("I")}$ : ${V("MA")}={V("MI")}+{V("IA")}$ et ${V("MB")}={V("MI")}+{V("IB")}$.', f'Comme ${V("IA")}+{V("IB")}=\\vec{{0}}$, on trouve $2\\,{V("MI")}$.']),
    methode(SANS, f'${V("AB")}+{V("CD")}={V("AD")}+{V("CB")}$', CHA, [f'On passe par ${L("D")}$ : ${V("AB")}={V("AD")}+{V("DB")}$.', f'Et ${V("CD")}+{V("DB")}={V("CB")}$.']),
    methode(SANS, f'${V("MA")}-{V("MB")}={V("BA")}$', CHA, [f'Retrancher ${V("MB")}$, c\'est ajouter ${V("BM")}$.', f'Et ${V("BM")}+{V("MA")}={V("BA")}$.'])], noeud=SOMME, pt_='2-297')
