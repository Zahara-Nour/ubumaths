"""Écrit les 17 modèles neufs des objectifs « Calculer un produit scalaire » (1 à 6), Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-calculer.py scripts/questions/tspe-objectifs-produit-scalaire-calculer
"""
import sys

from objectifs_prodscal_commun import (COULEUR, F, Metrique, PS, U, V, W, au_choix, case, e, err, fr, groupe, norme, par, racine, reponse, var, variation, vec, vides)

modele = groupe(sys.argv[1], PS, ('T_SPE',))
UV = f'{U}\\cdot{V}'
FORMULE = f'${UV}={norme(U)}\\times{norme(V)}\\times\\cos\\theta$, où $\\theta$ est l\'angle entre les deux vecteurs.'

# --- Objectif 1 : avec des longueurs et un angle -------------------------------------------------------------------
T1 = 'Calculer un produit scalaire avec des longueurs et un angle : %s'
H1 = 'Multiplie les deux normes par le cosinus de l\'angle entre les vecteurs.'
COS = {30: (1, 3), 45: (1, 2), 60: (1, 1), 120: (-1, 1), 135: (-1, 2), 150: (-1, 3)}


def cos_tex(t):
    s, r = COS[t]
    return racine(r, F(s, 2))


def angle1(t):
    s, r = COS[t]
    fin = f'\\sqrt{{{r}}}' if r > 1 else ''
    juste = e(('-' if s < 0 else '') + 'a*b/2') + fin
    oppose = e(('' if s < 0 else '-') + 'a*b/2') + fin
    sinus = '{{eval:a*b/2}}' + {1: '\\sqrt{3}', 3: ''}.get(r, '')
    erreurs = [err(oppose, 'Signe du cosinus', 'Le cosinus d\'un angle obtus est négatif.' if s < 0 else 'L\'angle est aigu : son cosinus est positif.'),
               err('{{eval:a*b}}', 'Cosinus oublié', 'Tu as multiplié les deux normes : il manque le cosinus de l\'angle.')]
    if r != 2:
        erreurs.append(err(sinus, 'Sinus au lieu de cosinus', 'C\'est le cosinus de l\'angle qu\'il faut prendre, pas son sinus.'))
    return variation(f'Dans l\'espace, ${norme(U)}={{{{a}}}}$, ${norme(V)}={{{{b}}}}$ et l\'angle entre ${U}$ et ${V}$ mesure ${t}^\\circ$.\n\n${UV}=?$ (valeur exacte)',
                     [var('a', '3|5|7|9'), var('b', '4|6|8')], [case(juste, erreurs)],
                     [FORMULE, f'${UV}={{{{a}}}}\\times{{{{b}}}}\\times{cos_tex(t) if s > 0 else "\\left(" + cos_tex(t) + "\\right)"}={COULEUR % juste}$.'], H1)


AB1 = [{'a': '3', 'b': '4'}, {'a': '5', 'b': '6'}]
modele('O1a-angle-donne', T1 % 'cas 1', 'Angle donné, aigu ou obtus.', 'TSPE-342', [angle1(t) for t in (60, 120, 45, 135, 150)], [AB1] * 5)


def colin1(contraire):
    s = '-' if contraire else ''
    return variation(f'Dans l\'espace, ${U}$ et ${V}$ sont colinéaires, {"de sens contraires" if contraire else "de même sens"}, avec ${norme(U)}={{{{a}}}}$ et ${norme(V)}={{{{b}}}}$.\n\n${UV}=?$',
                     [var('a', '2..9'), var('b', '2..9')], [case(e(s + 'a*b'), [err(e(('' if contraire else '-') + 'a*b'), 'Signe', 'Regarde le sens des vecteurs : l\'angle est de $0^\\circ$ ou de $180^\\circ$.'),
                                                                              err('0', 'Confusion avec orthogonaux', 'Le produit scalaire est nul pour des vecteurs orthogonaux, pas pour des vecteurs colinéaires.')])],
                     [f'Les vecteurs sont {"de sens contraires : l\'angle est de $180^\\circ$, son cosinus vaut $-1$" if contraire else "de même sens : l\'angle est de $0^\\circ$, son cosinus vaut $1$"}.',
                      f'${UV}={s}{{{{a}}}}\\times{{{{b}}}}={COULEUR % e(s + "a*b")}$.'], 'Quel est l\'angle entre deux vecteurs colinéaires ? Son cosinus est très simple.')


def multiple1(negatif):
    s = '-' if negatif else ''
    return variation(f'Dans l\'espace, ${norme(U)}={{{{a}}}}$ et ${V}={s}{{{{k}}}}\\,{U}$.\n\n${UV}=?$', [var('a', '3..7'), var('k', '2..5')],
                     [case(e(s + 'k*a^2'), [err(e(('' if negatif else '-') + 'k*a^2'), 'Signe', 'Vérifie le signe : regarde si les vecteurs ont le même sens.'),
                                            err(e(s + 'k*a'), 'Carré oublié', f'Le produit scalaire d\'un vecteur par lui-même est le carré de sa norme.')])],
                     [f'${UV}={U}\\cdot\\left({s}{{{{k}}}}\\,{U}\\right)={s}{{{{k}}}}\\times{norme(U)}^2$.', f'${UV}={s}{{{{k}}}}\\times{{{{a}}}}^2={COULEUR % e(s + "k*a^2")}$.'],
                     f'Remplace ${V}$, puis sors le coefficient : que vaut ${U}\\cdot{U}$ ?')


modele('O1b-colineaires', T1 % 'cas 2', 'Vecteurs colinéaires, de même sens ou de sens contraires.', 'TSPE-342', [colin1(False), colin1(True), multiple1(False), multiple1(True)],
       [[{'a': '3', 'b': '5'}, {'a': '6', 'b': '4'}]] * 2 + [[{'a': '3', 'k': '2'}, {'a': '5', 'k': '4'}]] * 2)


def origines1(pq, rs, sommet, t, equi=False):
    """Triangle ABC, angle de sommet `sommet` ; le produit PQ · RS se ramène à deux vecteurs qui partent de `sommet`."""
    x, y = (next(c for c in z if c != sommet) for z in (pq, rs))
    retournes = [z for z in (pq, rs) if z[0] != sommet]
    signe = (-1) ** len(retournes)
    s = signe * COS[t][0]
    lx, ly = sommet + x, sommet + y
    norm_ = lambda z: ''.join(sorted(z))
    angle = f'\\widehat{{{x}{sommet}{y}}}'
    if equi:
        donnees = 'Dans l\'espace, $ABC$ est un triangle équilatéral de côté $%s$.' % '{{a}}'
        a = b = '{{a}}'
        prod, variables, jeux = 'a*a/2', [var('a', '4|6|8|10')], [{'a': '4'}, {'a': '6'}]
    else:
        donnees = f'Dans l\'espace, $ABC$ est un triangle tel que ${norm_(lx)}={{{{a}}}}$, ${norm_(ly)}={{{{b}}}}$ et ${angle}={t}^\\circ$.'
        a, b = '{{a}}', '{{b}}'
        prod, variables, jeux = 'a*b/2', [var('a', '3|5|7|9'), var('b', '4|6|8')], AB1
    juste, oppose = (e(('-' if q < 0 else '') + prod) for q in (s, -s))
    tout = e(('-' if s < 0 else '') + prod[:-2])
    passage = (f'${vec(pq)}\\cdot{vec(rs)}={"-" if signe < 0 else ""}{vec(lx)}\\cdot{vec(ly)}$ : on fait partir les deux vecteurs de ${sommet}$.')
    calcul = f'{a}\\times{b}\\times{cos_tex(t) if COS[t][0] > 0 else "\\left(" + cos_tex(t) + "\\right)"}'
    return variation(f'{donnees}\n\n${vec(pq)}\\cdot{vec(rs)}=?$', variables,
                     [case(juste, [err(oppose, 'Angle du triangle pris tel quel' if signe < 0 else 'Signe', 'Fais partir les deux vecteurs du même point avant de lire l\'angle.'),
                                   err(tout, 'Cosinus oublié', 'Il manque la valeur du cosinus de l\'angle.')])],
                     [passage, f'${vec(pq)}\\cdot{vec(rs)}={"-" if signe < 0 else ""}{calcul}={COULEUR % juste}$.'],
                     'Les deux vecteurs partent-ils du même point ? Retourne ceux qu\'il faut : chaque retournement change le signe.'), jeux


V1C = [origines1('AB', 'BC', 'B', 60, True), origines1('AB', 'BC', 'B', 60), origines1('AB', 'BC', 'B', 120), origines1('AB', 'CA', 'A', 60), origines1('BA', 'CA', 'A', 120)]
modele('O1c-origines-differentes', T1 % 'cas 3', 'Vecteurs qui ne partent pas du même point : l\'angle n\'est pas celui du triangle.', 'TSPE-342', [v for v, _ in V1C], [j for _, j in V1C], level=2, delay=75)


def guide1(t, a, b):
    s, r = COS[t]
    sin = {30: F(1, 2), 150: F(1, 2)}.get(t)
    sin = fr(sin) if sin else racine(3, F(1, 2)) if r == 1 else None
    cs = [(racine(r, F(-s, 2)), 'Signe du cosinus', 'Compare l\'angle à un angle droit : le cosinus est positif s\'il est aigu, négatif s\'il est obtus.')]
    if sin:
        cs.append((sin, 'Sinus au lieu de cosinus', 'C\'est le sinus de cet angle, pas son cosinus.'))
    return variation(f'Dans l\'espace, ${norme(U)}={a}$, ${norme(V)}={b}$ et l\'angle entre ${U}$ et ${V}$ mesure ${t}^\\circ$. Donne les valeurs exactes.\n\n$\\cos {t}^\\circ=?$\n\nDonc ${UV}=?$', [],
                     [reponse(cos_tex(t), *cs), reponse(racine(r, F(s * a * b, 2)), (racine(r, F(-s * a * b, 2)), 'Signe', 'Garde le signe du cosinus.'), (str(a * b), 'Cosinus oublié', 'Multiplie aussi par le cosinus que tu viens d\'écrire.'))],
                     [f'$\\cos {t}^\\circ={COULEUR % cos_tex(t)}$.', FORMULE, f'${UV}={a}\\times{b}\\times{cos_tex(t) if s > 0 else "\\left(" + cos_tex(t) + "\\right)"}={COULEUR % racine(r, F(s * a * b, 2))}$.'],
                     'L\'angle est-il aigu ou obtus ? Cela donne le signe du cosinus.')


G1 = [guide1(60, 5, 8), guide1(120, 3, 6), guide1(45, 4, 7), guide1(150, 2, 5)]
modele('O1e-guide', T1 % 'pas à pas', 'Guidé : le cosinus, puis le produit.', 'TSPE-342', G1, vides(G1), delay=75)

# --- Objectif 2 : sur une figure ---------------------------------------------------------------------------------------
T2 = 'Calculer un produit scalaire sur une figure : %s'
H2 = 'Écris les deux vecteurs avec les arêtes $[AB]$, $[AD]$ et $[AE]$, puis développe : beaucoup de produits sont nuls.'
H2T = 'Écris les deux vecteurs avec $\\overrightarrow{AB}$, $\\overrightarrow{AC}$ et $\\overrightarrow{AD}$, puis développe. Quel est l\'angle entre deux de ces arêtes ?'


def sur_figure(fig, pq, rs, hint=H2):
    x = fig.ps(pq, rs)
    n = fig.carre(pq) * fig.carre(rs)
    longueurs = (racine(n), 'Produit des longueurs', 'C\'est le produit des longueurs : il manque le cosinus de l\'angle.')
    oppose = (fr(-x), 'Signe', 'Vérifie le sens de chaque vecteur dans sa décomposition.')
    erreurs = [oppose, longueurs] if x else [longueurs]
    if x and pq[0] != rs[0]:
        erreurs.append(('0', 'Vecteurs crus orthogonaux', 'Ces vecteurs ne sont pas orthogonaux : décompose-les pour le voir.'))
    traits = [z for z in (pq, rs) if sum(c != 0 for c in fig.v(z)) > 1 or fig.tetra and not {*z} <= {*'ABCD'}]
    return variation(fig.intro('vecteurs: ' + pq + ', ' + rs) + f'\n\n${vec(pq)}\\cdot{vec(rs)}=?$', [], [reponse(fr(x), *erreurs)], fig.developper(pq, rs), hint)


def cube(c, *points):
    return Metrique((c, c, c), points)


def tetra(a, *points):
    return Metrique((a, a, a), points, tetra=True)


V2A = [sur_figure(cube(3), 'BA', 'BH'), sur_figure(cube(4), 'AC', 'CF'), sur_figure(cube(6), 'BH', 'EC'), sur_figure(cube(5), 'BD', 'BE'), sur_figure(cube(2), 'AC', 'HF'), sur_figure(cube(3), 'BG', 'HA')]
modele('O2a-cube', T2 % 'cas 1', 'Cube, arêtes et diagonales.', 'TSPE-342', V2A, vides(V2A), delay=120)
V2B = [sur_figure(Metrique(l, [('I', 'milieu', m)]), pq, rs) for l, m, pq, rs in [
    ((5, 3, 2), 'CG', 'AI', 'AF'), ((6, 4, 3), 'AB', 'IG', 'BD'), ((4, 3, 2), 'EF', 'AI', 'AG'), ((5, 4, 2), 'BC', 'EI', 'AC'), ((6, 3, 4), 'GH', 'BI', 'BE')]]
modele('O2b-pave-et-milieu', T2 % 'cas 2', 'Pavé droit, avec un milieu.', 'TSPE-342', V2B, vides(V2B), level=2, delay=150)
V2C = [sur_figure(tetra(6), 'AB', 'BC', H2T), sur_figure(tetra(4), 'AB', 'CD', H2T), sur_figure(tetra(4, ('I', 'milieu', 'CD')), 'AB', 'AI', H2T),
       sur_figure(tetra(6, ('I', 'milieu', 'BC')), 'AI', 'AD', H2T), sur_figure(tetra(4, ('I', 'milieu', 'AB')), 'CI', 'CD', H2T)]
modele('O2c-tetraedre-regulier', T2 % 'cas 3', 'Tétraèdre régulier.', 'TSPE-342', V2C, vides(V2C), level=2, delay=150)


def guide2(c, x, pq, m):
    """x · PQ avec PQ = PM + MQ : un morceau colinéaire à x, l'autre orthogonal."""
    fig = cube(c)
    a, b = pq[0] + m, m + pq[1]
    pa, pb = fig.ps(x, a), fig.ps(x, b)
    assert pb == 0 and pa
    xv = vec(x)
    meme = 'même vecteur' if fig.v(x) == fig.v(a) else 'vecteurs opposés'
    return variation(fig.intro('vecteurs: ' + x + ', ' + pq) + f'\n\nPar la relation de Chasles, ${vec(pq)}={vec(a)}+{vec(b)}$.\n\n${xv}\\cdot{vec(a)}=?$\n\n${xv}\\cdot{vec(b)}=?$\n\nDonc ${xv}\\cdot{vec(pq)}=?$', [],
                     [reponse(fr(pa), (fr(-pa), 'Signe', 'Compare le sens des deux vecteurs.'), ('0', 'Confusion avec orthogonaux', 'Ces vecteurs sont colinéaires, pas orthogonaux.')),
                      reponse('0', (str(c * c), 'Orthogonalité non vue', 'Regarde l\'angle entre ces deux vecteurs : il est droit.')),
                      reponse(fr(pa), (fr(-pa), 'Signe', 'Ajoute les deux résultats en gardant leurs signes.'))],
                     [f'${xv}$ et ${vec(a)}$ sont colinéaires ({meme}) : ${xv}\\cdot{vec(a)}={COULEUR % fr(pa)}$.', f'${xv}$ et ${vec(b)}$ sont orthogonaux : ${xv}\\cdot{vec(b)}={COULEUR % 0}$.', f'${xv}\\cdot{vec(pq)}={fr(pa)}+0={COULEUR % fr(pa)}$.'],
                     f'Dans chaque produit, regarde si les vecteurs sont colinéaires ou orthogonaux.')


G2 = [guide2(3, 'BA', 'BH', 'A'), guide2(4, 'AE', 'EC', 'A'), guide2(5, 'AD', 'BH', 'C'), guide2(2, 'BF', 'HB', 'D')]
modele('O2e-guide', T2 % 'pas à pas', 'Guidé : relation de Chasles, puis deux produits scalaires simples.', 'TSPE-342', G2, vides(G2), delay=90)

# --- Objectif 3 : avec les règles de calcul ---------------------------------------------------------------------------------
T3 = 'Calculer un produit scalaire avec les règles de calcul : cas %d'
H3 = 'Développe comme avec des nombres, puis remplace chaque produit scalaire par sa valeur.'
PQ3 = [var('p', '2..9;±'), var('q', '2..9;±'), var('a', '2..5'), var('b', '2..5')]


def lineaire(gauche, droite, juste, seul, oubli, etape, symetrie=False):
    d = f'${V}\\cdot{U}={{{{p}}}}$ et ${W}\\cdot{U}={{{{q}}}}$' if symetrie else f'${UV}={{{{p}}}}$ et ${U}\\cdot{W}={{{{q}}}}$'
    return variation(f'Dans l\'espace, {d}.\n\n${gauche}\\cdot{droite}=?$', PQ3,
                     [case(e(juste), [err(e(seul), 'Coefficient oublié', 'Un coefficient manque : il multiplie tout le produit scalaire.'), err(e(oubli), 'Signe', 'Vérifie les signes en développant.')])],
                     [f'On développe : ${gauche}\\cdot{droite}={etape}$.', f'${gauche}\\cdot{droite}={COULEUR % e(juste)}$.'], H3, [f'({juste})-({seul}) != 0', f'({juste})-({oubli}) != 0', f'({seul})-({oubli}) != 0'])


V3A = [lineaire(U, f'\\left({{{{a}}}}{V}+{{{{b}}}}{W}\\right)', 'a*p+b*q', 'a*p+q', 'a*p-b*q', '{{a}}\\times{{p;()}}+{{b}}\\times{{q;()}}'),
       lineaire(U, f'\\left({{{{a}}}}{V}-{{{{b}}}}{W}\\right)', 'a*p-b*q', 'a*p-q', 'a*p+b*q', '{{a}}\\times{{p;()}}-{{b}}\\times{{q;()}}'),
       lineaire(f'\\left({V}-{{{{b}}}}{W}\\right)', f'\\left({{{{a}}}}{U}\\right)', 'a*p-a*b*q', 'a*p-b*q', 'a*p+a*b*q', '{{a}}\\times{{p;()}}-{{b}}\\times{{a}}\\times{{q;()}}', True),
       lineaire(f'\\left(-{{{{a}}}}{U}\\right)', f'\\left({V}+{{{{b}}}}{W}\\right)', '-a*p-a*b*q', '-a*p-b*q', 'a*p+a*b*q', '-{{a}}\\times{{p;()}}-{{a}}\\times{{b}}\\times{{q;()}}')]
J3 = [{'p': '3', 'q': '-5', 'a': '2', 'b': '3'}, {'p': '-4', 'q': '7', 'a': '5', 'b': '2'}]
modele('O3a-combinaison', T3 % 1, 'Produit d\'un vecteur par une combinaison de deux vecteurs.', 'TSPE-555', V3A, [J3] * 4, delay=75)
NM = [var('n', '2..5'), var('m', '2..5'), var('p', '1..12;±'), var('a', '2..4')]
CN = 'abs(p) < n*m'


fois = '\\times'


def tete(k, signe=''):
    return '' if k == '1' else '{{a}}' + signe


def suite(k, signe=''):
    return {'1': '+', '-a': '-{{a}}' + signe}[k]


def double(gauche, droite, k, l, r):
    """k‖u‖² + l u·v + r‖v‖² ; k, l, r expressions en a."""
    juste = f'({k})*n^2+({l})*p+({r})*m^2'
    sans_carre = f'({k})*n+({l})*p+({r})*m'
    sans_milieu = f'({k})*n^2+({r})*m^2'
    return variation(f'Dans l\'espace, ${norme(U)}={{{{n}}}}$, ${norme(V)}={{{{m}}}}$ et ${UV}={{{{p}}}}$.\n\n$\\left({gauche}\\right)\\cdot\\left({droite}\\right)=?$', NM,
                     [case(e(juste), [err(e(sans_carre), 'Normes non élevées au carré', 'Le produit scalaire d\'un vecteur par lui-même est le carré de sa norme.'),
                                      err(e(sans_milieu), 'Produits croisés oubliés', f'Il manque les produits de ${U}$ et ${V}$ : développe avec quatre produits.')])],
                     [f'On développe : on obtient ${tete(k)}{norme(U)}^2{{{{eval:{l};+}}}}\\,{UV}{suite(r)}{norme(V)}^2$.',
                      f'${tete(k, fois)}{{{{n}}}}^2{{{{eval:{l};+}}}}{fois}{{{{p;()}}}}{suite(r, fois)}{{{{m}}}}^2={COULEUR % e(juste)}$.'], H3,
                     [CN, f'({l}) != 0', f'({juste})-({sans_carre}) != 0', f'({sans_carre})-({sans_milieu}) != 0'])


V3B = [double(f'{{{{a}}}}{U}+{V}', f'{U}-{{{{a}}}}{V}', 'a', '1-a*a', '-a'), double(f'{{{{a}}}}{U}+{V}', f'{U}+{V}', 'a', 'a+1', '1'),
       double(f'{U}-{{{{a}}}}{V}', f'{U}+{V}', '1', '1-a', '-a'), double(f'{{{{a}}}}{U}-{V}', f'{U}-{V}', 'a', '-a-1', '1')]
J3B = [{'n': '3', 'm': '2', 'p': '-4', 'a': '2'}, {'n': '4', 'm': '5', 'p': '7', 'a': '3'}]
modele('O3b-double-produit', T3 % 2, 'Produit de deux combinaisons, avec des normes à élever au carré.', 'TSPE-555', V3B, [J3B] * 4, level=2, delay=120)

# --- Objectif 4 : norme d'une somme ou d'une différence --------------------------------------------------------------------------
T4 = 'Calculer la norme d\'une somme ou d\'une différence de vecteurs : cas %d'


def norme4(n, m, p, a, b):
    """‖a u + b v‖ ; p = None : u et v orthogonaux."""
    k = 0 if p is None else p
    assert abs(k) < n * m
    x = a * a * n * n + 2 * a * b * k + b * b * m * m
    ecrit = ('' if a == 1 else str(a)) + U + ('+' if b > 0 else '-') + ('' if abs(b) == 1 else str(abs(b))) + V
    donnee = f'${U}$ et ${V}$ sont orthogonaux' if p is None else f'${UV}={p}$'
    sans = a * a * n * n + b * b * m * m
    erreurs = [(str(x), 'Racine oubliée', 'C\'est le carré de la norme : prends la racine carrée.')]
    if k:
        erreurs.append((racine(sans), 'Double produit oublié', f'Il manque le double produit : ces vecteurs ne sont pas orthogonaux.'))
    erreurs.append((str(abs(a) * n + abs(b) * m), 'Normes ajoutées', 'La norme d\'une somme n\'est pas la somme des normes.'))
    sommets = f'{"" if a == 1 else f"{a * a}"}{norme(U)}^2{"+" if a * b > 0 else "-"}{abs(2 * a * b)}\\,{UV}+{"" if b * b == 1 else b * b}{norme(V)}^2'
    calcul = f'{a * a * n * n}' + (f'{"+" if 2 * a * b * k > 0 else "-"}{abs(2 * a * b * k)}' if k else '') + f'+{b * b * m * m}'
    fin = racine(x)
    return variation(f'Dans l\'espace, ${norme(U)}={n}$, ${norme(V)}={m}$ et {donnee}. Donne la valeur exacte.\n\n${norme(ecrit)}=?$', [], [reponse(fin, *erreurs)],
                     [f'On développe le carré : ${norme(ecrit)}^2={sommets}$.', f'${norme(ecrit)}^2={calcul}={x}$.', f'Une norme est positive : ${norme(ecrit)}=\\sqrt{{{x}}}{"=" + fin if fin != f"\\sqrt{{{x}}}" else ""}$.'.replace(('=' + fin + '$.') if fin != f'\\sqrt{{{x}}}' else f'=\\sqrt{{{x}}}$.', f'={COULEUR % fin}$.')],
                     'Calcule d\'abord le carré de cette norme : développe comme une identité remarquable.')


V4A = [norme4(3, 4, -2, 1, 1), norme4(2, 5, 3, 1, -1), norme4(4, 3, None, 1, 1), norme4(3, 2, 4, 1, 1), norme4(5, 4, -8, 1, -1), norme4(2, 6, None, 1, -1)]
modele('O4a-somme-ou-difference', T4 % 1, 'Norme de u + v ou de u − v.', 'TSPE-347', V4A, vides(V4A), delay=90)
V4B = [norme4(3, 2, 1, 2, 1), norme4(2, 1, -1, 2, -3), norme4(1, 3, 2, 3, -1), norme4(2, 2, 3, 1, 2), norme4(2, 1, None, 1, -3)]
modele('O4b-avec-coefficients', T4 % 2, 'Norme d\'une combinaison linéaire de u et de v.', 'TSPE-347', V4B, vides(V4B), level=2, delay=120)

# --- Objectif 5 : à partir de normes ------------------------------------------------------------------------------------------------
T5 = 'Calculer un produit scalaire à partir de normes : cas %d'
TRI = [var('a', '3..8'), var('b', '3..8'), var('c', '3..10')]
CTRI = ['c < a+b', 'c > abs(a-b)', 'c^2-a^2-b^2 != 0']


def normes5(signe, carre=False):
    """signe : +1 pour ‖u + v‖, −1 pour ‖u − v‖ ; carre : la norme donnée est une racine."""
    s = '+' if signe > 0 else '-'
    k = 'c' if carre else 'c^2'
    brut = f'{k}-a^2-b^2' if signe > 0 else f'a^2+b^2-{k}'
    juste, double_, oppose = f'({brut})/2', brut, f'-({brut})/2'
    x = f'{U}{s}{V}'
    c = '\\sqrt{ {{c}} }' if carre else '{{c}}'
    variables = [TRI[0], TRI[1], var('c', '5..90')] if carre else TRI
    conditions = ['c < (a+b)^2', 'c > (a-b)^2', 'c-a^2-b^2 != 0', 'c != 9', 'c != 16', 'c != 25', 'c != 36', 'c != 49', 'c != 64', 'c != 81'] if carre else CTRI
    return variation(f'Dans l\'espace, ${norme(U)}={{{{a}}}}$, ${norme(V)}={{{{b}}}}$ et ${norme(x)}={c}$.\n\n${UV}=?$', variables,
                     [case(e(juste), [err(e(double_), 'Division par 2 oubliée', f'Tu as trouvé le double de ${UV}$ : divise par $2$.'),
                                      err(e(oppose), 'Signe', 'Vérifie les signes en développant le carré de cette norme.')], acceptDecimal=True)],
                     [f'On développe : ${norme(x)}^2={norme(U)}^2{s}2\\,{UV}+{norme(V)}^2$.', f'{"{{c}}" if carre else "{{c}}^2"}'.join(['$', f'={{{{a}}}}^2{s}2\\,{UV}+{{{{b}}}}^2$.']),
                      f'Donc ${UV}={COULEUR % e(juste)}$.'], f'Développe le carré de la norme de ${x}$, puis isole ${UV}$.', conditions)


J5 = [{'a': '4', 'b': '5', 'c': '7'}, {'a': '6', 'b': '3', 'c': '5'}]
J5C = [{'a': '4', 'b': '5', 'c': '51'}, {'a': '6', 'b': '3', 'c': '22'}]
modele('O5a-norme-de-la-somme', T5 % 1, 'On donne la norme de u + v.', 'TSPE-558', [normes5(1), normes5(1, True)], [J5, J5C], delay=90)
modele('O5b-norme-de-la-difference', T5 % 2, 'On donne la norme de u − v.', 'TSPE-558', [normes5(-1), normes5(-1, True)], [J5, J5C], delay=90)


def triangle5(s, x, y, retourner=False):
    """Vecteurs SX et SY (ou XS et SY si `retourner`) ; a = SX, b = SY, c = XY."""
    ecrit = lambda z: ''.join(sorted(z))
    p = x + s if retourner else s + x
    juste = '(c^2-a^2-b^2)/2' if retourner else '(a^2+b^2-c^2)/2'
    oppose = '(a^2+b^2-c^2)/2' if retourner else '(c^2-a^2-b^2)/2'
    lignes = [f'${vec(x + y)}={vec(s + y)}-{vec(s + x)}$, donc ${ecrit(x + y)}^2={ecrit(s + y)}^2-2\\,{vec(s + x)}\\cdot{vec(s + y)}+{ecrit(s + x)}^2$.',
              f'${{{{c}}}}^2={{{{b}}}}^2-2\\,{vec(s + x)}\\cdot{vec(s + y)}+{{{{a}}}}^2$, donc ${vec(s + x)}\\cdot{vec(s + y)}={e("(a^2+b^2-c^2)/2") if retourner else COULEUR % e(juste)}$.']
    if retourner:
        lignes.append(f'${vec(p)}=-{vec(s + x)}$, donc ${vec(p)}\\cdot{vec(s + y)}={COULEUR % e(juste)}$.')
    return variation(f'Dans l\'espace, $ABC$ est un triangle tel que ${ecrit(s + x)}={{{{a}}}}$, ${ecrit(s + y)}={{{{b}}}}$ et ${ecrit(x + y)}={{{{c}}}}$.\n\n${vec(p)}\\cdot{vec(s + y)}=?$', TRI,
                     [case(e(juste), [err(e(oppose), 'Signe', 'Vérifie le sens des vecteurs, puis les signes du développement.'), err(e(juste[:-2]), 'Division par 2 oubliée', 'Tu as trouvé le double du produit scalaire : divise par $2$.')], acceptDecimal=True)],
                     lignes, 'Écris le troisième côté comme une différence de deux vecteurs qui partent du même point, puis développe son carré.', CTRI)


modele('O5c-triangle', T5 % 3, 'On donne les trois longueurs d\'un triangle.', 'TSPE-558', [triangle5('A', 'B', 'C'), triangle5('B', 'A', 'C'), triangle5('B', 'A', 'C', True)], [J5] * 3, level=2, delay=120)

# --- Objectif 6 : choisir l'expression adaptée --------------------------------------------------------------------------------------------
T6 = 'Choisir l\'expression du produit scalaire adaptée aux données : cas %d'
O6 = ['celle avec les coordonnées', 'celle avec trois normes', 'celle avec deux normes et le cosinus d\'un angle', 'la décomposition des vecteurs avec des arêtes perpendiculaires']
M6 = [('Coordonnées', 'L\'énoncé ne donne pas de coordonnées.'), ('Trois normes', 'L\'énoncé ne donne pas les trois normes qu\'il faudrait.'),
      ('Cosinus', 'L\'énoncé ne donne pas l\'angle entre les deux vecteurs.'), ('Décomposition', 'L\'énoncé ne donne pas d\'arêtes perpendiculaires.')]
FIN6 = [f'Les coordonnées donnent directement le produit scalaire : $xx\'+yy\'+zz\'$.', f'On développe le carré d\'une norme : ${norme(U + "+" + V)}^2$ ou ${norme(U + "-" + V)}^2$.',
        f'${UV}={norme(U)}\\times{norme(V)}\\times\\cos\\theta$.', 'On écrit chaque vecteur avec des arêtes perpendiculaires : presque tous les produits sont nuls.']


def expression(donnees, produit, juste):
    m = dict(enumerate(M6))
    if 'rectangle' not in donnees and juste == 3:
        m[2] = ('Cosinus', 'L\'angle entre ces deux vecteurs n\'est pas donné : il faudrait d\'abord le calculer.')
    return au_choix(f'{donnees}\n\nPour calculer ${produit}$, l\'expression qui utilise directement ces données est :', O6, juste, m, [], [FIN6[juste], f'On choisit donc **{O6[juste]}**.'],
                    'Fais la liste de ce que l\'énoncé donne : des coordonnées, des longueurs, un angle, des arêtes perpendiculaires ?')


AB_AC = f'{vec("AB")}\\cdot{vec("AC")}'
V6A = [expression(f'Dans un repère orthonormé de l\'espace, on connaît les coordonnées de ${U}$ et de ${V}$.', UV, 0), expression('Dans un repère orthonormé de l\'espace, on connaît les coordonnées des points $A$, $B$ et $C$.', AB_AC, 0),
       expression(f'Dans l\'espace, on connaît ${norme(U)}$, ${norme(V)}$ et ${norme(U + "+" + V)}$.', UV, 1), expression('Dans l\'espace, $ABC$ est un triangle dont on connaît les longueurs $AB$, $AC$ et $BC$.', AB_AC, 1),
       expression(f'Dans l\'espace, on connaît ${norme(U)}$, ${norme(V)}$ et l\'angle entre ${U}$ et ${V}$.', UV, 2), expression('Dans l\'espace, $ABC$ est un triangle dont on connaît $AB$, $AC$ et l\'angle $\\widehat{BAC}$.', AB_AC, 2)]
modele('O6a-sans-figure', T6 % 1, 'Données sans figure.', 'TSPE-342', V6A, vides(V6A), delay=45)
PYR = '$SABCD$ est une pyramide.\n\n```solide\nforme: pyramide carree 4 4\nsommets: S A B C D\n```\n\n'
V6B = [expression(cube(3).intro('vecteurs: AC, BG'), f'{vec("AC")}\\cdot{vec("BG")}', 3), expression(Metrique((5, 3, 2), [('I', 'milieu', 'CG')]).intro('vecteurs: AI, AF'), f'{vec("AI")}\\cdot{vec("AF")}', 3),
       expression(PYR + 'On connaît $SA=5$, $SB=6$ et $\\widehat{ASB}=40^\\circ$.', f'{vec("SA")}\\cdot{vec("SB")}', 2), expression(PYR + 'On connaît $SA=5$, $SC=6$ et $AC=7$.', f'{vec("SA")}\\cdot{vec("SC")}', 1),
       expression(PYR + 'Dans un repère orthonormé, on connaît les coordonnées de $S$, $A$, $B$ et $C$.', f'{vec("SA")}\\cdot{vec("BC")}', 0)]
modele('O6b-dans-un-solide', T6 % 2, 'Données dans un solide.', 'TSPE-342', V6B, vides(V6B), delay=60)
