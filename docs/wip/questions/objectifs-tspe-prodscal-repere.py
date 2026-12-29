"""Écrit les 11 modèles neufs des objectifs « Dans un repère orthonormé » (7 à 10), produit scalaire, Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-repere.py scripts/questions/tspe-objectifs-produit-scalaire-repere
"""
import itertools
import sys

from objectifs_prodscal_commun import (COLORE, COULEUR, F, Metrique, PS, REPERE, U, V, W, au_choix, carres, case, col, dot, e, err, fr, groupe, moins, norme, produits, pt, racine, reponse, triplet, var, variation, ve, vec, vides)

modele = groupe(sys.argv[1], PS, ('T_SPE',))
UV = f'{U}\\cdot{V}'


# --- Objectif 7 : base ou repère orthonormé ou non ------------------------------------------------------------------
T7 = 'Dire si une base ou un repère de l\'espace est orthonormé : cas %d'
O7 = ['orthonormé%s', 'orthogonal%s, mais pas orthonormé%s', 'ni orthonormé%s, ni orthogonal%s']
H7 = 'Deux vérifications : les vecteurs sont-ils orthogonaux deux à deux ? Sont-ils tous de norme $1$ ?'


def verdict(gram):
    if any(gram[i][j] for i, j in itertools.combinations(range(3), 2)):
        return 2
    return 0 if all(gram[i][i] == 1 for i in range(3)) else 1


def choix7(enonce, juste, feminin, etapes):
    f = 'e' if feminin else ''
    options = [o.replace('%s', f) for o in O7]
    m = {0: ('Orthonormé', 'Vérifie les deux conditions : angles droits et normes égales à $1$.'), 1: ('Orthogonal seulement', 'Vérifie les angles droits, puis chaque norme.'), 2: ('Pas orthogonal', 'Vérifie à nouveau les angles : ils sont droits.')}
    return au_choix(enonce, options, juste, m, [], [*etapes, f'{"La base" if feminin else "Le repère"} est ${COLORE % options[juste]}$.'], H7)


def figure7(fig, vecteurs, repere=False):
    g = [[fig.ps(a, b) for b in vecteurs] for a in vecteurs]
    juste = verdict(g)
    noms = '\\,;\\,'.join(vec(x) for x in vecteurs)
    if repere:
        assert len({x[0] for x in vecteurs}) == 1
        objet = f'Le repère $({vecteurs[0][0]}\\,;\\,{noms})$ est :'
    else:
        objet = f'La base $({noms})$ est :'
    if juste == 2:
        i, j = next((i, j) for i, j in itertools.combinations(range(3), 2) if g[i][j])
        etapes = [f'${vec(vecteurs[i])}$ et ${vec(vecteurs[j])}$ ne sont pas orthogonaux.']
    else:
        etapes = ['Les trois vecteurs sont orthogonaux deux à deux.']
        if juste == 0:
            etapes.append('Leurs trois normes sont égales à $1$.')
        else:
            k = next(k for k in range(3) if g[k][k] != 1)
            etapes.append(f'Mais ${"".join(vecteurs[k])}={racine(g[k][k])}$ : ce vecteur n\'est pas de norme $1$.')
    return choix7(fig.intro('vecteurs: ' + ', '.join(vecteurs)) + '\n\n' + objet, juste, not repere, etapes)


def cube(c, *points):
    return Metrique((c, c, c), points)


V7A = [figure7(cube(1), ['BA', 'BC', 'BF']), figure7(cube(2), ['DA', 'DC', 'DH'], True), figure7(cube(1), ['AB', 'AC', 'AE'], True),
       figure7(cube(2, ('I', 'milieu', 'AB'), ('J', 'milieu', 'AD'), ('K', 'milieu', 'AE')), ['AI', 'AJ', 'AK'], True),
       figure7(Metrique((2, 1, 1)), ['CB', 'CD', 'CG']), figure7(cube(1), ['BD', 'BC', 'BF'])]
modele('O7a-figure', T7 % 1, 'Sur un cube ou un pavé droit.', 'TSPE-344', V7A, vides(V7A), delay=60)


def coordonnees7(vecteurs):
    """`vecteurs` : [(diviseur, (x, y, z))…] : le vecteur 1/diviseur × (x, y, z)."""
    vs = [tuple(F(x, d) for x in v) for d, v in vecteurs]
    g = [[dot(a, b) for b in vs] for a in vs]
    juste = verdict(g)
    ecrit = lambda n, d, v: f'${n}{"=" if d > 1 else ""}{"" if d == 1 else f"\\dfrac{{1}}{{{d}}}"}{col(*v)}$'
    noms = (U, V, W)
    enonce = REPERE + 'les vecteurs ' + ecrit(noms[0], *vecteurs[0]) + ', ' + ecrit(noms[1], *vecteurs[1]) + ' et ' + ecrit(noms[2], *vecteurs[2]) + f'.\n\nLa base $({U}\\,;\\,{V}\\,;\\,{W})$ est :'
    if juste == 2:
        i, j = next((i, j) for i, j in itertools.combinations(range(3), 2) if g[i][j])
        etapes = [f'${noms[i]}\\cdot{noms[j]}={fr(g[i][j])}$ : ces deux vecteurs ne sont pas orthogonaux.']
    else:
        etapes = [f'Les produits scalaires ${UV}$, ${U}\\cdot{W}$ et ${V}\\cdot{W}$ sont nuls : les vecteurs sont orthogonaux deux à deux.']
        if juste == 0:
            etapes.append(f'${norme(U)}={norme(V)}={norme(W)}=1$.')
        else:
            k = next(k for k in range(3) if g[k][k] != 1)
            etapes.append(f'Mais ${norme(noms[k])}={racine(g[k][k])}$ : ce vecteur n\'est pas de norme $1$.')
    return choix7(enonce, juste, True, etapes)


V7B = [coordonnees7(x) for x in [
    [(3, (2, 1, 2)), (3, (-2, 2, 1)), (3, (1, 2, -2))], [(1, (1, 1, 0)), (1, (1, -1, 0)), (1, (0, 0, 1))], [(5, (3, 4, 0)), (5, (4, 3, 0)), (1, (0, 0, 1))],
    [(7, (2, 3, 6)), (7, (3, -6, 2)), (7, (6, 2, -3))], [(5, (0, 3, 4)), (5, (0, -4, 3)), (1, (2, 0, 0))], [(3, (1, 2, 2)), (3, (2, 1, -2)), (3, (2, 2, 1))]]]
modele('O7b-coordonnees', T7 % 2, 'Avec des coordonnées.', 'TSPE-344', V7B, vides(V7B), level=2, delay=150)

# --- Objectif 8 : produit scalaire avec des coordonnées ----------------------------------------------------------------
T8 = 'Calculer un produit scalaire avec des coordonnées : cas %d'
H8 = 'Dans un repère orthonormé : $xx\'+yy\'+zz\'$. Garde le signe de chaque coordonnée.'
UU = [var(f'u{i}', '1..6;±') for i in (1, 2, 3)]
VV = [var(f'v{i}', '1..6;±') for i in (1, 2, 3)]
CU, CV = col('{{u1}}', '{{u2}}', '{{u3}}'), col('{{v1}}', '{{v2}}', '{{v3}}')
P8 = 'u1*v1+u2*v2+u3*v3'


def deux_vecteurs(nul=False):
    p = 'u1*v1+u3*v3' if nul else P8
    v2 = '0' if nul else '{{v2}}'
    somme_ = 'u1+u2+u3+v1+v3' if nul else 'u1+u2+u3+v1+v2+v3'
    variables = [*UU, VV[0], VV[2]] if nul else [*UU, *VV]
    faux = 'u1*v1+u2+u3*v3' if nul else 'u1*v1+u2*v2'
    erreur = err(e(faux), 'Produit par zéro', 'Un produit par $0$ est nul.') if nul else err(e(faux), 'Troisième coordonnée oubliée', 'Dans l\'espace, il y a trois produits à ajouter.')
    return variation(REPERE + f'les vecteurs ${U}{CU}$ et ${V}{col("{{v1}}", v2, "{{v3}}")}$.\n\n${UV}=?$', variables,
                     [case(e(p), [erreur, err(e(somme_), 'Coordonnées ajoutées', 'On multiplie les coordonnées qui se correspondent, puis on ajoute les produits.')])],
                     [f'${UV}={{{{u1}}}}\\times{{{{v1;()}}}}+{{{{u2;()}}}}\\times{v2.replace("}}", ";()}}")}+{{{{u3;()}}}}\\times{{{{v3;()}}}}$.', f'${UV}={COULEUR % e(p)}$.'], H8, [f'({p})-({faux}) != 0', f'({p})-({somme_}) != 0', f'({faux})-({somme_}) != 0'])


J8 = {'u1': '2', 'u2': '-3', 'u3': '4', 'v1': '6', 'v2': '1', 'v3': '-2'}
J8B = {'u1': '-1', 'u2': '6', 'u3': '-5', 'v1': '3', 'v2': '-2', 'v3': '4'}
sans = lambda j, *cles: {k: v for k, v in j.items() if k not in cles}
modele('O8a-deux-vecteurs', T8 % 1, 'Deux vecteurs donnés.', 'TSPE-345', [deux_vecteurs(), deux_vecteurs(True)], [[J8, J8B], [sans(J8, 'v2'), sans(J8B, 'v2')]], delay=60)

AX = [var('ax', '-4..4'), var('ay', '-4..4'), var('az', '-4..4')]
CX = [var('cx', '-4..4'), var('cy', '-4..4'), var('cz', '-4..4')]
PETIT = [var(f'{x}{i}', '1..4;±') for x in 'uv' for i in (1, 2, 3)]


def entre_points(meme):
    """AB · CD, ou AB · AC si `meme`."""
    s = 'a' if meme else 'c'
    b = [e(f'a{x}+u{i}') for i, x in enumerate('xyz', 1)]
    d = [e(f'{s}{x}+v{i}') for i, x in enumerate('xyz', 1)]
    nom = 'C' if meme else 'D'
    second = vec('AC' if meme else 'CD')
    points = f'$A{triplet("{{ax}}", "{{ay}}", "{{az}}")}$, $B{triplet(*b)}$' + ('' if meme else f', $C{triplet("{{cx}}", "{{cy}}", "{{cz}}")}$') + f' et ${nom}{triplet(*d)}$'
    faux = '+'.join(f'(a{x}+u{i})*({s}{x}+v{i})' for i, x in enumerate('xyz', 1))
    g = f'{vec("AB")}\\cdot{second}'
    return variation(REPERE + f'les points {points}.\n\n${g}=?$', [*AX, *([] if meme else CX), *PETIT],
                     [case(e(P8), [err(e(faux), 'Coordonnées des points', 'Calcule d\'abord les coordonnées des deux vecteurs : arrivée moins départ.'), err(e('-(' + P8 + ')'), 'Sens d\'un vecteur', 'Vérifie le sens de chaque vecteur : arrivée moins départ.')])],
                     [f'${vec("AB")}{CU}$ et ${second}{CV}$.', f'On ajoute les trois produits : ${{{{u1}}}}\\times{{{{v1;()}}}}$, ${{{{u2}}}}\\times{{{{v2;()}}}}$ et ${{{{u3}}}}\\times{{{{v3;()}}}}$.', f'${g}={COULEUR % e(P8)}$.'],
                     'Calcule d\'abord les coordonnées des deux vecteurs : arrivée moins départ.', [f'{P8} != 0', f'({faux})-({P8}) != 0', f'({faux})+({P8}) != 0'])


JP = [{'ax': '1', 'ay': '-2', 'az': '3', 'u1': '2', 'u2': '3', 'u3': '-1', 'v1': '-4', 'v2': '1', 'v3': '2'}, {'ax': '-3', 'ay': '0', 'az': '2', 'u1': '1', 'u2': '-4', 'u3': '3', 'v1': '2', 'v2': '-2', 'v3': '1'}]
modele('O8b-entre-des-points', T8 % 2, 'Vecteurs entre des points.', 'TSPE-345', [entre_points(False), entre_points(True)],
       [[{**j, 'cx': '2', 'cy': '4', 'cz': '-1'} for j in JP], JP], level=2, delay=120)


def combinaison8(signe, gauche=False):
    """u·(v ± k w), ou (v ± k w)·u."""
    s = '+' if signe > 0 else '-'
    p, q = P8, 'u1*w1+u2*w2+u3*w3'
    juste, oubli, oppose = f'{p}{s}k*({q})', f'{p}{s}({q})', f'{p}{"-" if signe > 0 else "+"}k*({q})'
    comb = f'\\left({V}{s}{{{{k}}}}{W}\\right)'
    g = f'{comb}\\cdot{U}' if gauche else f'{U}\\cdot{comb}'
    coord = [e(f'v{i}{s}k*w{i}') for i in (1, 2, 3)]
    return variation(REPERE + f'les vecteurs ${U}{CU}$, ${V}{CV}$ et ${W}{col("{{w1}}", "{{w2}}", "{{w3}}")}$.\n\n${g}=?$', [*PETIT, *(var(f'w{i}', '1..4;±') for i in (1, 2, 3)), var('k', '2..4')],
                     [case(e(juste), [err(e(oubli), 'Coefficient oublié', f'Le coefficient multiplie toutes les coordonnées de ${W}$.'), err(e(oppose), 'Signe', 'Vérifie le signe devant le second vecteur de la parenthèse.')])],
                     [f'${V}{s}{{{{k}}}}{W}$ a pour coordonnées ${col(*coord)}$.', 'On ajoute les trois produits : ' + ', '.join(f'${{{{u{i}}}}}\\times{c.replace("}}", ";()}}")}$' for i, c in enumerate(coord[:2], 1)) + f' et ${{{{u3}}}}\\times{coord[2].replace("}}", ";()}}")}$.', f'${g}={COULEUR % e(juste)}$.'],
                     'Calcule d\'abord les coordonnées de la combinaison entre parenthèses.', [f'{q} != 0'])


JC = [{'u1': '1', 'u2': '-2', 'u3': '3', 'v1': '4', 'v2': '1', 'v3': '-1', 'w1': '2', 'w2': '3', 'w3': '1', 'k': '2'}, {'u1': '-3', 'u2': '2', 'u3': '1', 'v1': '1', 'v2': '-4', 'v3': '2', 'w1': '-1', 'w2': '2', 'w3': '4', 'k': '3'}]
modele('O8c-combinaison', T8 % 3, 'Produit scalaire avec une combinaison linéaire.', 'TSPE-345', [combinaison8(-1), combinaison8(1), combinaison8(-1, True)], [JC] * 3, level=2, delay=120)

# --- Objectif 9 : norme d'un vecteur ----------------------------------------------------------------------------------------
T9 = 'Calculer la norme d\'un vecteur de l\'espace : cas %d'
H9 = 'Ajoute les carrés des trois coordonnées, puis prends la racine carrée. Un carré est toujours positif.'


def erreurs9(x):
    n = dot(x, x)
    signes = sum(F(a) * abs(F(a)) for a in x)
    r = [(fr(n), 'Racine oubliée', 'C\'est le carré de la longueur : prends la racine carrée.'), (fr(sum(abs(F(a)) for a in x)), 'Racine prise terme à terme', 'La racine d\'une somme n\'est pas la somme des racines : ajoute les carrés d\'abord.')]
    return ([(racine(signes), 'Carré d\'un nombre négatif', 'Le carré d\'un nombre négatif est positif : les trois carrés s\'ajoutent.')] if 0 < signes != n else []) + r


def fin9(gauche, x):
    n = dot(x, x)
    r = racine(n)
    brut = f'\\sqrt{{{fr(n)}}}'
    return f'${gauche}=\\sqrt{{{carres(x)}}}={"" if r == brut else brut + "="}{COULEUR % r}$.'


def norme9(x):
    return variation(REPERE + f'le vecteur {ve(U, x)}. Donne la valeur exacte.\n\n${norme(U)}=?$', [], [reponse(racine(dot(x, x)), *erreurs9(x))], [fin9(norme(U), x)], H9)


V9A = [norme9(x) for x in [(3, -1, 2), (-2, 1, 2), (-4, 2, -2), (5, 0, -3), (-1, -5, 1), (6, -2, 3)]]
modele('O9a-vecteur-donne', T9 % 1, 'Vecteur donné, avec des coordonnées négatives.', 'TSPE-557', V9A, vides(V9A), delay=60)


def norme_comb(a, u, b, v):
    x = tuple(a * p + b * q for p, q in zip(u, v))
    autre = tuple(a * p - b * q for p, q in zip(u, v))
    t = ('' if a == 1 else str(a)) + U + ('+' if b > 0 else '-') + ('' if abs(b) == 1 else str(abs(b))) + V
    return variation(REPERE + f'les vecteurs {ve(U, u)} et {ve(V, v)}. Donne la valeur exacte.\n\n${norme(t)}=?$', [],
                     [reponse(racine(dot(x, x)), (racine(dot(autre, autre)), 'Signe', 'Vérifie le signe entre les deux vecteurs.'), *erreurs9(x))],
                     [f'${t}$ a pour coordonnées ${col(*x)}$.', fin9(norme(t), x)], 'Calcule d\'abord les coordonnées de la combinaison, puis sa norme.')


V9B = [norme_comb(*x) for x in [(2, (1, -1, 2), -1, (3, 1, 1)), (1, (2, 0, -1), 2, (-1, 1, 2)), (3, (1, 0, -1), -1, (1, -2, 0)), (1, (4, -2, 1), -2, (1, 1, 2)), (2, (-1, 2, 0), 3, (1, -1, 1))]]
modele('O9b-combinaison', T9 % 2, 'Norme d\'une combinaison linéaire de deux vecteurs.', 'TSPE-557', V9B, vides(V9B), level=2, delay=120)

# --- Objectif 10 : distance entre deux points ----------------------------------------------------------------------------------
T10 = 'Calculer la distance entre deux points de l\'espace : %s'
H10 = 'Calcule d\'abord les coordonnées de $\\overrightarrow{AB}$, puis sa norme.'


def distance(a, b):
    x = moins(b, a)
    s = tuple(F(p) + F(q) for p, q in zip(a, b))
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}. Donne la valeur exacte.\n\n$AB=?$', [],
                     [reponse(racine(dot(x, x)), (racine(dot(s, s)), 'Coordonnées ajoutées', 'On soustrait les coordonnées : arrivée moins départ.'), *erreurs9(x))],
                     [f'{ve(vec("AB"), x)}.', fin9('AB', x)], H10)


V10A = [distance(*x) for x in [((1, -2, 3), (4, 0, 2)), ((-1, 2, 0), (1, -2, 4)), ((2, 1, -3), (-1, 4, 0)), ((0, 5, -1), (3, 3, -7)), ((-2, -1, 4), (3, 0, 2)), ((4, -3, 1), (2, 1, -1))]]
modele('O10a-deux-points', T10 % 'cas 1', 'Distance entre deux points.', 'TSPE-346', V10A, vides(V10A), delay=90)

O10 = ['équilatéral', 'isocèle, mais pas rectangle', 'rectangle, mais pas isocèle', 'rectangle et isocèle']


def triangle10(a, b, c):
    d = {'AB': dot(moins(b, a), moins(b, a)), 'AC': dot(moins(c, a), moins(c, a)), 'BC': dot(moins(c, b), moins(c, b))}
    x, y, z = sorted(d.values())
    droit, egaux = x + y == z, len({x, y, z})
    assert droit or egaux < 3
    juste = 0 if egaux == 1 else 3 if droit and egaux == 2 else 2 if droit else 1
    lignes = ['On calcule les carrés des trois longueurs : ' + ', '.join(f'${k}^2={v}$' for k, v in d.items()) + '.']
    if juste == 0:
        lignes.append('Les trois longueurs sont égales.')
    else:
        petits = [k for k in d if d[k] != z] if droit else []
        if droit:
            grand = next(k for k in d if d[k] == z)
            lignes.append(f'${grand}^2={petits[0]}^2+{petits[1]}^2$ : le triangle est rectangle.' + (' Deux longueurs sont égales : il est aussi isocèle.' if egaux == 2 else ' Aucune longueur n\'est égale à une autre.'))
        else:
            k1, k2 = next((p, q) for p, q in itertools.combinations(d, 2) if d[p] == d[q])
            lignes.append(f'${k1}={k2}$ : le triangle est isocèle. L\'égalité de Pythagore n\'est pas vérifiée.')
    m = {0: ('Équilatéral', 'Compare les trois longueurs : elles ne sont pas toutes égales.'), 1: ('Isocèle seulement', 'Compare les longueurs, puis teste l\'égalité de Pythagore.'),
         2: ('Rectangle seulement', 'Teste l\'égalité de Pythagore, puis compare les longueurs.'), 3: ('Rectangle et isocèle', 'Il faut deux longueurs égales et l\'égalité de Pythagore.')}
    return au_choix(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}.\n\nLe triangle $ABC$ est :', O10, juste, m, [], [*lignes, f'Le triangle $ABC$ est ${COLORE % O10[juste]}$.'],
                    'Calcule les carrés des trois longueurs, puis compare-les.')


V10B = [triangle10(*x) for x in [((2, 0, 1), (1, 1, 1), (1, 0, 2)), ((1, 0, 2), (3, 1, 2), (1, 2, 3)), ((0, 1, 1), (2, 1, 2), (-1, 3, 3)), ((1, 1, 0), (2, 3, 2), (3, -1, 1)), ((0, 2, -1), (1, 1, 1), (2, 3, 0)), ((1, 2, 3), (2, 2, 1), (3, 0, 4))]]
modele('O10b-nature-d-un-triangle', T10 % 'cas 2', 'Nature d\'un triangle par ses trois longueurs.', 'TSPE-346', V10B, vides(V10B), level=2, delay=150)


def inconnue(a, b, rang, d2):
    """B a une coordonnée inconnue m ; AB² = d2 ; deux solutions entières."""
    reste = sum((F(b[i]) - F(a[i])) ** 2 for i in range(3) if i != rang)
    k = F(d2) - reste
    r = int(k ** 0.5 + 0.5)
    assert r * r == k and r
    s1, s2 = a[rang] - r, a[rang] + r
    bb = [fr(x) if i != rang else 'm' for i, x in enumerate(b)]
    ens = lambda *x: '\\left\\{' + '\\,;\\,'.join(str(y) for y in x) + '\\right\\}'
    ecart = 'm' if a[rang] == 0 else f'(m{"-" if a[rang] > 0 else "+"}{abs(a[rang])})'
    c = case(ens(s1, s2), [err(ens(s2), 'Une seule solution', 'Un carré positif a deux racines : il manque une solution.'), err(ens(r, -r), 'Coordonnée de A oubliée', 'Tu as trouvé l\'écart avec la coordonnée de $A$, pas $m$.')] if a[rang] else
             [err(ens(s2), 'Une seule solution', 'Un carré positif a deux racines : il manque une solution.')], answerKind='intervalles')
    return variation(REPERE + f'les points {pt("A", a)} et $B{triplet(*bb)}$, où $m$ est un réel. On donne $AB={racine(d2)}$.\n\nL\'ensemble des valeurs possibles de $m$ est $S=?$.', [], [c],
                     [f'$AB^2={ecart}^2+{fr(reste)}$ et $AB^2={d2}$.', f'Donc ${ecart}^2={fr(k)}$, soit ${ecart.strip("()")}={r}$ ou ${ecart.strip("()")}=-{r}$.', f'$S={COULEUR % ens(s1, s2)}$.'], 'Écris $AB^2$ en fonction de $m$, puis résous l\'équation. N\'oublie pas les deux racines.')


V10C = [inconnue((1, 2, -1), (0, 3, 1), 0, 21 - 7), inconnue((3, -1, 2), (1, 0, 4), 1, 17), inconnue((2, 0, 1), (4, 0, 0), 1, 14), inconnue((-1, 4, 2), (0, 2, 0), 2, 21), inconnue((0, 1, -3), (1, 3, 0), 2, 9)]
modele('O10c-coordonnee-inconnue', T10 % 'cas 3', 'Coordonnée inconnue d\'un point à une distance donnée ; deux solutions.', 'TSPE-346', V10C, vides(V10C), level=2, delay=150)


def guide10(a, b):
    x = moins(b, a)
    n = dot(x, x)
    cs = [reponse(fr(c), (fr(-c), 'Sens du vecteur', 'On retranche les coordonnées de $A$ à celles de $B$.'), (fr(F(p) + F(q)), 'Coordonnées ajoutées', 'On soustrait, on n\'ajoute pas.')) for c, p, q in zip(x, a, b)]
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}. Donne les valeurs exactes.\n\n{vec("AB").join("$$")} a pour coordonnées $(?\\,;\\,?\\,;\\,?)$.\n\nDonc $AB^2=?$ et $AB=?$.', [],
                     [*cs, reponse(fr(n), (fr(sum(abs(c) for c in x)), 'Carrés oubliés', 'Ajoute les carrés des coordonnées.')), reponse(racine(n), (fr(n), 'Racine oubliée', 'Prends la racine carrée de $AB^2$.'), (fr(n / 2), 'Moitié au lieu de racine', 'La racine carrée n\'est pas la moitié.'))],
                     [f'{ve(vec("AB"), x)} : arrivée moins départ.', f'$AB^2={carres(x)}={COULEUR % fr(n)}$.', f'$AB={COULEUR % racine(n)}$.'], 'Pour les coordonnées de $\\overrightarrow{AB}$ : celles de $B$ moins celles de $A$.')


V10E = [guide10((2, 1, -1), (4, 0, 1)), guide10((-1, 3, 2), (2, 1, 3)), guide10((0, -2, 5), (-4, 1, 5)), guide10((3, 1, -2), (1, 3, 0))]
modele('O10e-guide', T10 % 'pas à pas', 'Guidé : le vecteur, le carré, la distance.', 'TSPE-346', V10E, vides(V10E), delay=120)
