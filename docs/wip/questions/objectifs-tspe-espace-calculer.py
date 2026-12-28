"""Écrit les 16 modèles neufs des objectifs « Calculer avec des vecteurs » (1 à 5), vecteurs de l'espace, Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-espace-calculer.py scripts/questions/tspe-objectifs-espace-calculer
"""
import sys

from objectifs_espace_commun import COULEUR, CUBE, F, PAVE, Figure, coefficients, comb, eg, moins, mult, plus, qcm_points, somme_src, vec
from objectifs_suites_commun import case, choix, err, groupe, spec, variation

VECT, DECOMP = 'Géométrie > Espace > vecteurs de l\'espace', 'Géométrie > Espace > coplanarité et décomposition'
modele = groupe(sys.argv[1], VECT, ('T_SPE',))

# --- Objectif 1 : représenter une combinaison linéaire ------------------------------------------------------------
T1 = 'Représenter une combinaison linéaire de vecteurs sur un solide : cas %d'
H1 = 'Pars de l\'origine et mets les vecteurs bout à bout : remplace chacun par un vecteur égal qui part du point où tu es.'


def tracer(fig, termes, origine):
    """La variation et ses specs : bonne flèche, sens inversé, dernier vecteur oublié."""
    points, lignes = [origine], []
    for k, n in termes:
        suivant = fig.nom(plus(fig.p[points[-1]], fig.v(n), k))
        assert suivant, (termes, origine, points)
        points.append(suivant)
        pas = points[-2] + suivant
        lignes.append(f'${vec(pas)}$' if (F(k), n) == (1, pas) else eg(mult(k, n), vec(pas)))
    fin = points[-1]
    v = variation(fig.intro('tracer: vecteur ' + somme_src(termes) + ' depuis ' + origine).replace('\n\n```solide', f' Représente le vecteur ${"".join(m if i == 0 or m[0] == "-" else "+" + m for i, m in enumerate(mult(k, n) for k, n in termes))}$ en partant de ${origine}$.\n\nTouche l\'extrémité de la flèche : son origine est déjà posée.\n\n```solide'),
                  [], [], [f'On part de ${origine}$ et on met les vecteurs bout à bout : ' + ', puis '.join(lignes) + '.', f'On arrive en ${fin}$ : la flèche va de ${origine}$ à ${fin}$, c\'est ${COULEUR % vec(origine + fin)}$.'], H1)
    return v, [('Bonne flèche', f'{origine}/{fin}', 'correct'), ('Sens inversé', f'{fin}/{origine}', 'incorrect'), ('Dernier vecteur oublié', f'{origine}/{points[-2]}', 'incorrect')]


def modele_tracer(nom, cas, description, situations, **autres):
    vs = [tracer(*s) for s in situations]
    modele(nom, T1 % cas, description, 'TSPE-334', [v for v, _ in vs], [{}] * len(vs),
           en_plus=[spec(d, i, r, s, {}) for i, (_, ss) in enumerate(vs) for d, r, s in ss], **autres)


C, P = Figure(CUBE), Figure(PAVE)
modele_tracer('O1a-somme-difference-aretes', 1, 'Somme et différence d\'arêtes.',
              [(C, [(1, 'AB'), (-1, 'AE')], 'E'), (P, [(1, 'AD'), (-1, 'AB')], 'B'), (C, [(-1, 'AD'), (-1, 'AE')], 'G'),
               (C, [(1, 'AB'), (1, 'AD'), (-1, 'AE')], 'E'), (P, [(-1, 'AB'), (1, 'AD'), (1, 'AE')], 'B'), (C, [(1, 'AB'), (-1, 'AD'), (-1, 'AE')], 'H')])
modele_tracer('O1b-autres-aretes', 2, 'Vecteurs donnés par d\'autres arêtes que celles du point de départ.',
              [(C, [(1, 'BF'), (1, 'HG')], 'A'), (P, [(1, 'CB'), (1, 'EF')], 'D'), (C, [(1, 'GF'), (1, 'DH')], 'C'),
               (C, [(1, 'AB'), (-1, 'CG')], 'E'), (P, [(1, 'EH'), (-1, 'BA')], 'A'), (C, [(1, 'GC'), (-1, 'FG')], 'H')], level=2)
MIL = Figure(CUBE, [('I', 'milieu', 'AB'), ('J', 'milieu', 'CD'), ('K', 'milieu', 'EF'), ('L', 'milieu', 'GH')])
TIERS = Figure(PAVE, [('I', '1/3', 'EF'), ('J', '2/3', 'EF'), ('K', '1/3', 'DC'), ('L', '2/3', 'DC')])
D2, D3 = F(1, 2), F(1, 3)
modele_tracer('O1c-coefficients-fractionnaires', 3, 'Coefficients fractionnaires.',
              [(MIL, [(1, 'AD'), (D2, 'AB')], 'A'), (MIL, [(1, 'AE'), (-D2, 'AB')], 'B'), (MIL, [(-D2, 'HG'), (1, 'AE')], 'C'),
               (TIERS, [(1, 'AE'), (D3, 'AB')], 'A'), (TIERS, [(1, 'AD'), (-D3, 'AB')], 'B'), (TIERS, [(1, 'AE'), (-2 * D3, 'AB')], 'B')], level=2)

# --- Objectif 2 : image d'un point par une translation -------------------------------------------------------------
T2 = 'Trouver l\'image d\'un point par une translation : %s'
H2 = 'L\'image de $%s$ est le point $M$ tel que $\\overrightarrow{%sM}$ soit égal au vecteur de la translation.'
ORDRE = 'ABCDEFGH'


def autres_points(juste, prioritaires, exclus):
    r = []
    for x in [*prioritaires, *ORDRE]:
        if x and x != juste and x not in exclus and x not in r:
            r.append(x)
    return r[:4]


def image(fig, u, p):
    q, inverse = fig.nom(plus(fig.p[p], fig.v(u))), fig.nom(moins(fig.p[p], fig.v(u)))

    def message(x):
        if x == inverse:
            return 'Sens inversé', f'C\'est l\'image par la translation de vecteur ${vec(u[::-1])}$ : le sens compte.'
        if x == u[1]:
            return 'Extrémité du vecteur', f'${x}$ est l\'image de ${u[0]}$, pas celle de ${p}$.'
        return 'Autre sommet', f'${vec(p + x)}$ n\'est pas égal à ${vec(u)}$.'
    return qcm_points(fig.intro('vecteurs: ' + u) + f'\n\nL\'image de ${p}$ par la translation de vecteur ${vec(u)}$ est :', q, autres_points(q, [inverse, u[1]], [p]), message,
                      [f'On cherche le point $M$ tel que ${vec(p + "M")}={vec(u)}$.', f'${vec(p + q)}={vec(u)}$ : l\'image de ${p}$ est ${COULEUR % q}$.'], H2 % (p, p))


modele('O2a-image-d-un-sommet', T2 % 'cas 1', 'Image d\'un sommet.', 'TSPE-549',
       [image(C, 'DH', 'B'), image(P, 'FE', 'G'), image(C, 'AF', 'D'), image(C, 'HA', 'G'), image(P, 'BD', 'F'), image(C, 'CH', 'B')], [{}] * 6, delay=45)


def antecedent(fig, u, q):
    p, trop = fig.nom(moins(fig.p[q], fig.v(u))), fig.nom(plus(fig.p[q], fig.v(u)))

    def message(x):
        if x == trop:
            return 'Image au lieu du point de départ', f'C\'est l\'image de ${q}$. On cherche le point dont ${q}$ est l\'image.'
        if x == u[0]:
            return 'Origine du vecteur', f'L\'image de ${x}$ est ${u[1]}$, pas ${q}$.'
        return 'Autre sommet', f'${vec(x + q)}$ n\'est pas égal à ${vec(u)}$.'
    return qcm_points(fig.intro('vecteurs: ' + u) + f'\n\n${q}$ est l\'image du point $M$ par la translation de vecteur ${vec(u)}$. Le point $M$ est :', p, autres_points(p, [trop, u[0]], [q]), message,
                      [f'$M$ vérifie ${vec("M" + q)}={vec(u)}$ : la flèche arrive en ${q}$.', f'${vec(p + q)}={vec(u)}$, donc $M={COULEUR % p}$.'], f'La flèche part de $M$ et arrive en ${q}$ : dans quel sens vas-tu pour revenir à $M$ ?')


modele('O2b-point-de-depart', T2 % 'cas 2', 'Retrouver le point de départ.', 'TSPE-549',
       [antecedent(C, 'AB', 'G'), antecedent(P, 'BA', 'H'), antecedent(C, 'AF', 'G'), antecedent(C, 'BD', 'H'), antecedent(P, 'DB', 'F'), antecedent(C, 'DA', 'F')], [{}] * 6, delay=60)


def deux(fig, u, w, p):
    m = fig.nom(plus(fig.p[p], fig.v(u)))
    q = fig.nom(plus(fig.p[m], fig.v(w)))
    seul = fig.nom(plus(fig.p[p], fig.v(w)))

    def message(x):
        if x == m:
            return 'Première translation seulement', f'${x}$ est l\'image de ${p}$ par la première translation : il reste la seconde.'
        if x == seul:
            return 'Seconde translation seulement', f'${x}$ est l\'image de ${p}$ par la seconde translation seulement.'
        return 'Autre sommet', f'${vec(p + x)}$ n\'est pas la somme des deux vecteurs.'
    return qcm_points(fig.intro('vecteurs: ' + u + ', ' + w) + f'\n\nOn applique à ${p}$ la translation de vecteur ${vec(u)}$, puis au point obtenu la translation de vecteur ${vec(w)}$. On arrive en :', q, autres_points(q, [m, seul], [p]), message,
                      [f'${vec(p + m)}={vec(u)}$ : la première translation mène de ${p}$ à ${m}$.', f'${vec(m + q)}={vec(w)}$ : la seconde mène de ${m}$ à ${COULEUR % q}$.'], f'Place d\'abord l\'image de ${p}$ par la première translation, puis repars de ce point.')


modele('O2c-deux-translations', T2 % 'cas 3', 'Deux translations à la suite.', 'TSPE-549',
       [deux(C, 'CG', 'EF', 'A'), deux(P, 'EF', 'CB', 'H'), deux(C, 'BF', 'CB', 'D'), deux(C, 'AF', 'BC', 'A'), deux(P, 'GC', 'BA', 'F'), deux(C, 'FH', 'GC', 'F')], [{}] * 6, delay=60)


def image_guidee(fig, u, p):
    """Deux choix : l'égalité que vérifie l'image, puis l'image."""
    q = fig.nom(plus(fig.p[p], fig.v(u)))
    x, y = u
    base = image(fig, u, p)
    egalites = [f'${vec(p + "M")}={vec(u)}$', f'${vec("M" + p)}={vec(u)}$', f'${vec(p + "M")}={vec(y + x)}$']
    inv = 'La flèche va du point de départ vers son image, dans le sens du vecteur.'
    bloc = base['statement'][base['statement'].index('```choix'):]
    enonce = fig.intro('vecteurs: ' + u) + f'\n\n$M$ est l\'image de ${p}$ par la translation de vecteur ${vec(u)}$. Donc :\n\n' + choix(egalites) + '\n\nLe point $M$ est :\n\n' + bloc
    return variation(enonce, [], [case('0', [err('1', 'Origine et image échangées', inv), err('2', 'Sens du vecteur', inv)]), *base['blanks']], [f'$M$ est l\'image de ${p}$ : ${vec(p + "M")}={vec(u)}$.', base['correction']['steps'][1]],
                     f'Une translation déplace tous les points de la même façon : fais partir de ${p}$ une flèche égale à ${vec(u)}$.')


modele('O2e-image-guidee', T2 % 'pas à pas', 'Guidé : l\'égalité de vecteurs, puis l\'image.', 'TSPE-549',
       [image_guidee(C, 'AE', 'C'), image_guidee(P, 'EG', 'A'), image_guidee(C, 'AH', 'B'), image_guidee(C, 'GD', 'F')], [{}] * 4, delay=60)

# --- Objectif 3 : exprimer un vecteur en fonction des arêtes ----------------------------------------------------------
T3 = 'Exprimer un vecteur en fonction des arêtes d\'un cube ou d\'un pavé : cas %d'
H3 = 'Va du premier point au second en suivant les arêtes. Un trajet dans le sens contraire d\'un vecteur donne un signe moins.'
ARETES = 'marquer: arete AB, arete AD, arete AE'
modele('O3a-diagonale-de-face', T3 % 1, 'Diagonale d\'une face.', 'TSPE-335',
       [coefficients(f, pq, H3, lignes=[f'segments: [{pq}]']) for f, pq in [(C, 'BD'), (P, 'EB'), (C, 'CF'), (C, 'HC'), (P, 'GD'), (C, 'FC')]], [{}] * 6, noeud=DECOMP)
modele('O3b-grande-diagonale', T3 % 2, 'Grande diagonale.', 'TSPE-335',
       [coefficients(f, pq, H3, lignes=[f'segments: [{pq}]']) for f, pq in [(C, 'EC'), (P, 'HB'), (C, 'DF'), (C, 'CE'), (P, 'FD'), (C, 'BH')]], [{}] * 6, noeud=DECOMP)

# --- Objectif 4 : avec des milieux ou des points sur les arêtes ------------------------------------------------------------
T4 = 'Exprimer un vecteur dans une figure avec des points sur les arêtes : %s'
H4 = 'Passe par les sommets : relation de Chasles, puis écris chaque morceau d\'arête avec $\\overrightarrow{AB}$, $\\overrightarrow{AD}$ ou $\\overrightarrow{AE}$.'
H4T = 'Passe par le point $A$ : relation de Chasles, puis écris chaque vecteur avec $\\overrightarrow{AB}$, $\\overrightarrow{AC}$ et $\\overrightarrow{AD}$.'


def cube(*points, forme=CUBE):
    return Figure(forme, points)


modele('O4a-un-milieu', T4 % 'cas 1', 'Un milieu dans un cube ou un pavé.', 'TSPE-335',
       [coefficients(cube(('I', 'milieu', s), forme=f), pq, H4) for f, s, pq in [(CUBE, 'BF', 'DI'), (CUBE, 'AB', 'GI'), (PAVE, 'GH', 'BI'), (CUBE, 'AD', 'FI'), (PAVE, 'CG', 'EI')]], [{}] * 5, noeud=DECOMP, level=2, delay=90)
modele('O4b-deux-points', T4 % 'cas 2', 'Deux points placés sur des arêtes.', 'TSPE-335',
       [coefficients(cube(i, j, forme=f), 'IJ', H4) for f, i, j in [
           (CUBE, ('I', 'milieu', 'AE'), ('J', 'milieu', 'FG')), (PAVE, ('I', '1/3', 'AB'), ('J', 'milieu', 'CG')),
           (CUBE, ('I', 'milieu', 'BC'), ('J', '1/4', 'EF')), (CUBE, ('I', '2/3', 'DH'), ('J', '1/3', 'BF')),
           (CUBE, ('I', '1/4', 'DC'), ('J', 'milieu', 'FG'))]], [{}] * 5, noeud=DECOMP, level=2, delay=120)


def tetra(*points):
    return Figure(points=points, tetra=True)


modele('O4c-tetraedre', T4 % 'cas 3', 'Un tétraèdre.', 'TSPE-335',
       [coefficients(tetra(*pts), pq, H4T) for pts, pq in [
           ([('I', 'milieu', 'AB'), ('J', 'milieu', 'CD')], 'IJ'), ([('I', 'milieu', 'BC'), ('J', 'milieu', 'AD')], 'IJ'),
           ([('I', 'milieu', 'CD')], 'BI'), ([('I', 'milieu', 'BD')], 'CI'), ([('G', 'centre', 'BCD')], 'DG')]], [{}] * 5, noeud=DECOMP, level=2, delay=120)


def guide4(f, arete, p):
    """D'abord le milieu dans la relation de Chasles, puis les trois coefficients."""
    fig = cube(('I', 'milieu', arete), forme=f)
    fin = coefficients(fig, p + 'I', H4)
    s = arete[0]
    ligne = '\n\n'.join(fin['statement'].split('\n\n')[-2:])
    enonce = fig.intro() + f'\n\nPar la relation de Chasles, ${vec(p + "I")}={vec(p + s)}+?\\,{vec(arete)}$.\n\nDonc {ligne}'
    demi = case('1/2', [err('2', 'Inverse', f'$I$ est au milieu : ${vec(s + "I")}$ est plus court que ${vec(arete)}$.'), err('1', 'Arête entière', '$I$ est au milieu : on ne parcourt que la moitié de l\'arête.'), err('-1/2', 'Signe', f'De ${s}$ à $I$, on va dans le sens de ${vec(arete)}$.')], acceptDecimal=True)
    return variation(enonce, [], [demi, *fin['blanks']], [f'$I$ est le milieu de $[{arete}]$ : ${vec(p + "I")}={vec(p + s)}+\\dfrac{{1}}{{2}}{vec(arete)}$.', f'${vec(p + s)}={fig.dec(fig.v(p + s))}$ et ${vec(arete)}={fig.dec(fig.v(arete))}$.', f'Donc ${vec(p + "I")}={COULEUR % fig.dec(fig.v(p + "I"))}$.'],
                     'Écris le premier vecteur avec les arêtes, puis ajoute la moitié de l\'autre.')


modele('O4e-milieu-guide', T4 % 'pas à pas', 'Guidé : relation de Chasles, puis les coefficients.', 'TSPE-335',
       [guide4(CUBE, 'CG', 'A'), guide4(PAVE, 'FG', 'A'), guide4(CUBE, 'HG', 'A'), guide4(CUBE, 'BC', 'E')], [{}] * 4, noeud=DECOMP, delay=120)

# --- Objectif 5 : point défini par une égalité de vecteurs --------------------------------------------------------------------
T5 = 'Trouver le point défini par une égalité de vecteurs : %s'


def point_defini(fig, gauche, termes, candidats, hint):
    """`gauche` : 'AM' ou 'MB' ; `termes` : [(coef, 'AB')…] ; chaque mauvais point reçoit l'égalité qu'il vérifie."""
    v = (F(0),) * 3
    for k, n in termes:
        v = plus(v, fig.v(n), k)
    depart = gauche[0] != 'M'
    fixe = gauche.replace('M', '')
    m = fig.nom(plus(fig.p[fixe], v) if depart else moins(fig.p[fixe], v))
    assert m in candidats, (gauche, termes, m)
    droite = ''.join(t if i == 0 or t[0] == '-' else '+' + t for i, t in enumerate(mult(k, n) for k, n in termes))
    xy = (lambda x: fixe + x) if depart else (lambda x: x + fixe)

    def message(x):
        assert x != fixe
        return 'Autre égalité', f'Avec ce point, on aurait ${vec(gauche)}={fig.dec(fig.v(xy(x)))}$.'
    etapes = ([f'On part de ${fixe}$ et on met les vecteurs bout à bout.'] if depart else [f'Ici, la flèche arrive en ${fixe}$ : ${vec(fixe + "M")}={fig.dec(tuple(-x for x in v))}$.'])
    c = fig.chemin(fixe, m)
    if len(c) > 2:
        etapes.append(f'On passe par ' + ', puis '.join(f'${x}$' for x in c[1:-1]) + '.')
    return qcm_points(fig.intro() + f'\n\nLe point $M$ vérifie ${vec(gauche)}={droite}$. C\'est le point :', m, [x for x in candidats if x != m][:4], message, [*etapes, f'On arrive en ${COULEUR % m}$.'], hint)


H5A = 'Pars du point connu et mets les vecteurs bout à bout.'
H5B = 'La flèche part de $M$ : écris d\'abord l\'égalité avec le vecteur qui part du point connu.'
SIX = cube(('I', 'milieu', 'BF'), ('J', 'milieu', 'CG'), ('K', 'milieu', 'EF'), ('L', 'milieu', 'GH'), ('N', 'centre', 'ABCD'), ('P', 'centre', 'EFGH'))
modele('O5a-depart-connu', T5 % 'cas 1', 'L\'égalité part d\'un point connu.', 'TSPE-327',
       [point_defini(SIX, 'AM', [(1, 'AB'), (D2, 'AE')], 'IJKLP', H5A), point_defini(SIX, 'AM', [(D2, 'AB'), (1, 'AD'), (1, 'AE')], 'LKJPN', H5A),
        point_defini(SIX, 'DM', [(1, 'AB'), (D2, 'AE')], 'JILKN', H5A), point_defini(SIX, 'BM', [(D2, 'AD'), (-D2, 'AB')], 'NIJPK', H5A),
        point_defini(SIX, 'CM', [(1, 'AE'), (-D2, 'AB')], 'LJPKN', H5A)], [{}] * 5, level=2)
QUATRE = cube(('I', 'milieu', 'AB'), ('J', 'milieu', 'AD'), ('K', 'milieu', 'BF'))
modele('O5b-m-a-l-origine', T5 % 'cas 2', 'M est l\'origine du vecteur : le sens est à inverser.', 'TSPE-327',
       [point_defini(QUATRE, 'MC', [(1, 'AB')], 'DBAIJ', H5B), point_defini(QUATRE, 'MB', [(D2, 'AB')], 'IAKDJ', H5B),
        point_defini(QUATRE, 'MH', [(1, 'AD'), (-1, 'AB')], 'FEGCK', H5B), point_defini(QUATRE, 'MB', [(-D2, 'AE')], 'KFIAC', H5B),
        point_defini(QUATRE, 'MC', [(1, 'AB'), (D2, 'AD')], 'JDIAB', H5B)], [{}] * 5, level=2)


def guide5(f, arete, k, gauche):
    """AM = (arête AB, AD ou AE) + k × (autre arête) : où mène le premier vecteur, puis où est M."""
    fig = Figure(f)
    un, deux_ = arete, gauche
    s = un[1]
    fin = fig.nom(plus(fig.p[s], fig.v(deux_)))
    autre = deux_[1]
    faux = [f'le milieu de $[A{autre}]$', f'le milieu de $[{autre}{fin}]$', f'le milieu de $[A{s}]$']
    enonce = (fig.intro('marquer: arete ' + un + ', arete ' + deux_) + f'\n\nLe point $M$ vérifie ${vec("AM")}={vec(un)}+\\dfrac{{1}}{{2}}{vec(deux_)}$. En partant de $A$, le vecteur ${vec(un)}$ mène en :\n\n'
              + choix([f'${s}$', f'${autre}$', f'${fin}$']) + '\n\nLe point $M$ est :\n\n' + choix([f'le milieu de $[{s}{fin}]$', *faux]))
    return variation(enonce, [], [case('0', [err('1', 'Autre arête', f'${vec("A" + autre)}$ est l\'autre vecteur.'), err('2', 'Somme entière', f'${vec("A" + fin)}={vec(un)}+{vec(deux_)}$ : tu as déjà ajouté tout le second vecteur.')]),
                                  case('0', [err('1', 'Premier vecteur oublié', f'Tu es parti de $A$ : il faut partir de ${s}$, où mène ${vec(un)}$.'), err('2', 'Vecteurs échangés', f'C\'est la moitié de ${vec(deux_)}$ qu\'on ajoute, pas celle de ${vec(un)}$.'), err('3', 'Second vecteur oublié', f'Il faut aller jusqu\'en ${s}$, puis ajouter la moitié de ${vec(deux_)}$.')])],
                     [f'En partant de $A$, ${vec(un)}$ mène en ${s}$.', f'${vec(deux_)}={vec(s + fin)}$ : on ajoute la moitié de ${vec(s + fin)}$.', f'$M$ est ${COULEUR % ("\\text{le milieu de }[" + s + fin + "]")}$.'],
                     'Fais le trajet : le premier vecteur en entier, puis la moitié du second à partir du point où tu es.')


modele('O5e-point-guide', T5 % 'pas à pas', 'Guidé : le trajet, puis le point.', 'TSPE-327',
       [guide5(CUBE, 'AB', D2, 'AE'), guide5(PAVE, 'AE', D2, 'AB'), guide5(CUBE, 'AD', D2, 'AB'), guide5(CUBE, 'AE', D2, 'AD')], [{}] * 4, delay=75)
