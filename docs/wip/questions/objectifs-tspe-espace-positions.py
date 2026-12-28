"""Écrit les 11 modèles neufs des objectifs « Positions relatives » (20 à 24), vecteurs de l'espace, Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-espace-positions.py scripts/questions/tspe-objectifs-espace-positions
"""
import sys

from objectifs_espace_commun import COULEUR, CUBE, F, PAVE, Figure, colineaires, comb, det, mult, rapport, resoudre, variation, vec
from objectifs_suites_commun import case, choix, err, groupe
from objectifs_tspe_suites_ranger import ranger

POS, ESPACE = 'Géométrie > Espace > positions relatives et intersections', 'Géométrie > Espace'
modele = groupe(sys.argv[1], POS, ('T_SPE',))
C, P = Figure(CUBE), Figure(PAVE)
COLORE = COULEUR % '\\text{%s}'


def points(*pts, forme=CUBE):
    return Figure(forme, pts)


def et(m):
    return ', '.join(m[:-1]) + ' et ' + m[-1] if len(m) > 1 else ''.join(m)


def decs(fig, *noms):
    m = [f'${vec(n)}={fig.dec(fig.v(n))}$' for n in dict.fromkeys(noms) if fig.dec(fig.v(n)) != vec(n)]
    return [et(m) + '.'] if m else []


def au_choix(enonce, options, juste, messages, etapes, hint):
    return variation(enonce + '\n\n' + choix(options, melanger=False), [], [case(str(juste), [err(str(i), *m) for i, m in enumerate(messages) if i != juste])], etapes, hint)


# --- Objectif 20 : deux droites --------------------------------------------------------------------------------------------
T20 = 'Décrire la position relative de deux droites : cas %d'
Q20 = ['sécantes', 'strictement parallèles', 'non coplanaires', 'confondues']
M20 = [('Sécantes', 'Se croiser sur le dessin ne suffit pas : ont-elles vraiment un point commun ?'), ('Parallèles', 'Compare leurs vecteurs directeurs : ils ne sont pas colinéaires.'),
       ('Non coplanaires', 'Cherche un plan qui contient les deux droites.'), ('Confondues', 'Elles n\'ont pas tous leurs points en commun.')]


def se_croisent(fig, d, e):
    """Les segments se coupent-ils sur le dessin (perspective cavalière) ?"""
    k, h = (0.35, 1.0) if fig.forme == CUBE else (0.21, 0.4)
    plat = lambda n: (float(fig.p[n][0]) + k * float(fig.p[n][1]), h * float(fig.p[n][2]) + k * float(fig.p[n][1]))
    (a, b), (c, f) = (map(plat, d), map(plat, e))
    cote = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return cote(a, b, c) * cote(a, b, f) <= 0 and cote(c, f, a) * cote(c, f, b) <= 0


def droites(fig, d, e, attendu, raison=None):
    u, v = fig.v(d), fig.v(e)
    if colineaires(u, v):
        juste = 3 if colineaires(u, fig.v(d[0] + e[0])) else 1
        fin = f'${vec(e)}={mult(rapport(u, v), d)}$ : les droites ont la même direction. ${d[0]}$ n\'est pas sur $({e})$ : elles sont ${COLORE % Q20[juste]}$.'
    else:
        juste = 0 if det(u, v, fig.v(d[0] + e[0])) == 0 else 2
        fin = (f'{raison} Leurs vecteurs directeurs ne sont pas colinéaires : elles sont ${COLORE % "sécantes"}$.' if juste == 0
               else f'${d[0]}$, ${d[1]}$ et ${e[0]}$ définissent un plan, et ${e[1]}$ n\'est pas dans ce plan : les droites sont ${COLORE % "non coplanaires"}$.')
    assert Q20[juste] == attendu, (d, e, Q20[juste])
    message = list(M20)
    if juste == 2:
        message[1] = ('Parallèles', 'Compare leurs vecteurs directeurs : ils ne sont pas colinéaires.')
    return au_choix(fig.intro(f'droites: ({d}), ({e})') + f'\n\nLes droites $({d})$ et $({e})$ sont :', Q20, juste, message, [*decs(fig, d, e), fin],
                    'Compare d\'abord les vecteurs directeurs. S\'ils ne sont pas colinéaires, cherche si les deux droites sont dans un même plan.')


def meme_plan(plan):
    return f'Les deux droites sont dans le plan $({plan})$.'


SUR = [(C, 'BG', 'CF', 'sécantes', meme_plan('BCG')), (C, 'BF', 'CD', 'non coplanaires'), (P, 'AG', 'BH', 'sécantes', meme_plan('ABG')), (C, 'EF', 'DH', 'non coplanaires'),
       (C, 'AF', 'DH', 'non coplanaires'), (P, 'EG', 'FH', 'sécantes', meme_plan('EFG')), (C, 'BH', 'CD', 'non coplanaires')]
assert all(se_croisent(f, d, e) for f, d, e, *_ in SUR), [(d, e) for f, d, e, *_ in SUR if not se_croisent(f, d, e)]
modele('O20a-se-croisent-sur-le-dessin', T20 % 1, 'Droites qui se croisent sur le dessin : sécantes ou non coplanaires.', 'TSPE-336', [droites(*s) for s in SUR], [{}] * len(SUR), delay=75)
INC1, INC2 = points(('I', 'milieu', 'AE'), ('J', '1/4', 'BF')), points(('I', '1/4', 'BF'), ('J', '3/4', 'CG'))
HORS = [(C, 'BG', 'AH', 'strictement parallèles'), (INC1, 'IJ', 'AB', 'sécantes', meme_plan('ABF')), (C, 'AE', 'FG', 'non coplanaires'), (P, 'AC', 'EG', 'strictement parallèles'),
        (INC2, 'IJ', 'FG', 'sécantes', meme_plan('BCG')), (P, 'AB', 'DH', 'non coplanaires')]
assert not any(se_croisent(f, d, e) for f, d, e, *_ in HORS), [(d, e) for f, d, e, *_ in HORS if se_croisent(f, d, e)]
modele('O20b-ne-se-croisent-pas', T20 % 2, 'Droites qui ne se croisent pas sur le dessin : parallèles, sécantes hors du solide ou non coplanaires.', 'TSPE-336', [droites(*s) for s in HORS], [{}] * len(HORS), level=2, delay=90)

# --- Objectif 21 : une droite et un plan ---------------------------------------------------------------------------------------
T21 = 'Décrire la position relative d\'une droite et d\'un plan : cas %d'
Q21 = ['sécants', 'strictement parallèles', 'la droite est contenue dans le plan']
M21 = [('Sécants', 'Compare : un vecteur directeur de la droite est aussi un vecteur du plan.'), ('Strictement parallèles', 'Vérifie deux choses : la direction de la droite, puis un point de la droite.'),
       ('Droite contenue dans le plan', 'Un point de la droite n\'est pas dans le plan.')]


def droite_plan(fig, d, plan):
    a, b, c = plan
    x = resoudre(fig.v(a + b), fig.v(a + c), fig.v(d))
    if x is None:
        juste, fin = 0, f'${vec(d)}$ n\'est pas un vecteur du plan $({plan})$ : la droite et le plan sont ${COLORE % "sécants"}$.'
    else:
        egal = comb(x, (a + b, a + c))
        debut = f'${vec(d)}={egal}$ : ' if egal != vec(d) else ''
        dedans = resoudre(fig.v(a + b), fig.v(a + c), fig.v(a + d[0])) is not None
        juste = 2 if dedans else 1
        fin = debut + (f'${vec(d)}$ est un vecteur du plan $({plan})$. ' if debut else '') + (f'${d[0]}$ est dans ce plan : la droite est ${COLORE % "contenue dans le plan"}$.' if dedans else f'${d[0]}$ n\'est pas dans ce plan : ils sont ${COLORE % "strictement parallèles"}$.')
    return juste, au_choix(fig.intro(f'droites: ({d})', f'plans: ({plan})') + f'\n\nPosition relative de la droite $({d})$ et du plan $({plan})$ :', Q21, juste, M21, [fin],
                           'Un vecteur directeur de la droite s\'écrit-il avec deux vecteurs du plan ? Si oui, regarde si un point de la droite est dans le plan.')


def serie21(nom, cas, description, situations, attendus, **autres):
    r = [droite_plan(*s) for s in situations]
    assert [j for j, _ in r] == attendus, [j for j, _ in r]
    modele(nom, T21 % cas, description, 'TSPE-551', [v for _, v in r], [{}] * len(r), **autres)


serie21('O21a-sommets', 1, 'Droites et plans passant par des sommets.', [(C, 'FH', 'BDE'), (C, 'AG', 'BDE'), (P, 'GH', 'ABG'), (C, 'CF', 'BDE'), (P, 'DG', 'ABG'), (C, 'AE', 'BDH')], [1, 0, 2, 1, 0, 1], delay=75)


def ij(i, j, forme=CUBE):
    return points(('I', 'milieu', i), ('J', 'milieu', j), forme=forme)


serie21('O21b-milieux', 2, 'Droite passant par des milieux.', [(ij('AB', 'BC'), 'IJ', 'ACG'), (ij('AB', 'GH'), 'IJ', 'ADH'), (ij('BF', 'DH'), 'IJ', 'BDH'), (ij('AE', 'BC'), 'IJ', 'ABC'), (ij('BF', 'FG', PAVE), 'IJ', 'ADH'), (ij('AB', 'CG'), 'IJ', 'BDH')],
        [1, 1, 2, 0, 1, 0], level=2, delay=120)

# --- Objectif 22 : deux plans -------------------------------------------------------------------------------------------------------
T22 = 'Décrire la position relative de deux plans : cas %d'
Q22 = ['strictement parallèles', 'sécants', 'confondus']
M22 = [('Strictement parallèles', 'Vérifie les directions des deux plans, puis cherche un point commun.'), ('Sécants', 'Compare les directions : deux vecteurs non colinéaires d\'un plan sont aussi des vecteurs de l\'autre.'),
       ('Confondus', 'Cherche un point d\'un plan qui n\'est pas dans l\'autre.')]


def deux_plans(fig, p, q, attendu):
    a, b, c = p
    base = (q[0] + q[1], q[0] + q[2])
    bv = [fig.v(x) for x in base]
    x = {n: resoudre(*bv, fig.v(n)) for n in (a + b, a + c)}
    dehors = next((n for n, y in x.items() if y is None), None)
    if dehors:
        juste, lignes = 1, [f'${vec(dehors)}$ est un vecteur du plan $({p})$, mais pas du plan $({q})$ : les plans sont ${COLORE % "sécants"}$.']
    else:
        egal = [f'${vec(n)}={comb(y, base)}$' for n, y in x.items() if comb(y, base) != vec(n)]
        point = next((n for n in p if resoudre(*bv, fig.v(q[0] + n)) is None), None)
        juste = 0 if point else 2
        lignes = [(et(egal) + ' : ' if egal else '') + 'deux vecteurs non colinéaires du premier plan sont des vecteurs du second. Les plans ont la même direction.',
                  f'${point}$ n\'est pas dans le plan $({q})$ : ils sont ${COLORE % "strictement parallèles"}$.' if point else f'${next(n for n in p if n in q)}$ est dans les deux plans : ils sont ${COLORE % "confondus"}$.']
    assert Q22[juste] == attendu, (p, q, Q22[juste])
    return au_choix(fig.intro() + f'\n\nLes plans $({p})$ et $({q})$ sont :', Q22, juste, M22, lignes, 'Prends deux vecteurs non colinéaires du premier plan : sont-ils des vecteurs du second ?')


modele('O22a-position', T22 % 1, 'Position relative.', 'TSPE-552', [
    deux_plans(C, 'ACH', 'BEG', 'strictement parallèles'), deux_plans(C, 'ACG', 'BDF', 'sécants'), deux_plans(P, 'ABG', 'BGH', 'confondus'), deux_plans(P, 'BFG', 'ADH', 'strictement parallèles'),
    deux_plans(C, 'ABG', 'CDE', 'sécants'), deux_plans(C, 'BDF', 'DFH', 'confondus'), deux_plans(C, 'BDE', 'ABC', 'sécants')], [{}] * 7, delay=90)


def intersection(fig, p, q, juste, autres):
    dans = lambda plan, n: det(fig.v(plan[0] + plan[1]), fig.v(plan[0] + plan[2]), fig.v(plan[0] + n)) == 0
    dedans = lambda plan, d: all(dans(plan, n) for n in d)
    assert dedans(p, juste) and dedans(q, juste) and not any(dedans(p, d) and dedans(q, d) for d in autres), (p, q)

    def message(d):
        for x, y in ((p, q), (q, p)):
            if dedans(x, d):
                return 'Dans un seul plan', f'$({d})$ est dans le plan $({x})$, mais pas dans le plan $({y})$.'
        return 'Hors des deux plans', f'$({d})$ n\'est dans aucun des deux plans.'
    a, b = juste
    return variation(fig.intro(f'plans: ({p}), ({q})') + f'\n\nLes plans $({p})$ et $({q})$ sont sécants selon la droite :\n\n' + choix([f'$({d})$' for d in [juste, *autres]]), [],
                     [case('0', [err(str(i + 1), *message(d)) for i, d in enumerate(autres)])],
                     [f'${a}$ et ${b}$ sont deux points communs aux deux plans.', f'La droite d\'intersection est ${COULEUR % f"({juste})"}$.'], 'Cherche deux points qui sont à la fois dans les deux plans.')


NP1, NP2 = points(('N', 'centre', 'ABCD'), ('P', 'centre', 'EFGH')), points(('N', 'centre', 'ABFE'), ('P', 'centre', 'CDHG'))
modele('O22b-droite-d-intersection', T22 % 2, 'Droite d\'intersection de deux plans sécants.', 'TSPE-552', [
    intersection(C, 'ABG', 'BCE', 'BH', ['BG', 'CE', 'AH', 'BD']), intersection(C, 'BDE', 'ADH', 'DE', ['BD', 'AH', 'BE', 'AD']), intersection(NP1, 'ACG', 'BDH', 'NP', ['AC', 'BD', 'CG', 'NH']),
    intersection(P, 'CDE', 'ACG', 'CE', ['CD', 'AC', 'DE', 'AG']), intersection(C, 'ABG', 'EFG', 'GH', ['FG', 'AB', 'EG', 'BG']), intersection(NP2, 'ADF', 'BCE', 'NP', ['AF', 'BE', 'AD', 'NG'])], [{}] * 6, level=2, delay=90)

# --- Objectif 23 : choisir la méthode ---------------------------------------------------------------------------------------------------
T23 = 'Choisir la méthode pour démontrer dans l\'espace : cas %d'
Q23 = ['deux vecteurs sont colinéaires', 'un vecteur est une combinaison linéaire de deux autres', 'deux vecteurs non colinéaires sont chacun une combinaison linéaire de deux autres', 'trois vecteurs forment une base de l\'espace']
M23 = [('Deux vecteurs colinéaires', 'Une relation entre deux vecteurs donne un alignement ou deux droites parallèles, rien de plus.'),
       ('Un vecteur combinaison de deux autres', 'Une telle relation place un point ou une droite par rapport à un plan : ce n\'est pas ce qu\'on demande.'),
       ('Deux vecteurs combinaisons', 'Il faut deux relations pour deux plans parallèles : ici, une seule suffit.'),
       ('Trois vecteurs d\'une base', 'Trois vecteurs d\'une base ne sont pas coplanaires : cela montre le contraire.')]
M23C = [*M23]
M23C[1] = ('Une seule relation', 'Une seule relation ne suffit pas : il faut deux directions pour un plan.')


def methode(but, juste, explication):
    return au_choix(f'Pour démontrer que {but}, on montre que :', Q23, juste, M23C if juste == 2 else M23, [explication, f'On montre que ${COULEUR % ("\\text{" + Q23[juste].split(" chacun")[0] + "}")}${" chacun une combinaison linéaire de deux autres" if juste == 2 else ""}.' if juste != 1 else f'On montre qu\'${COLORE % "un vecteur est une combinaison"}$ linéaire de deux autres.'],
                    'Traduis avec des vecteurs : combien de vecteurs faut-il, et quelle relation entre eux ?')


def alignes(a, b, c):
    return methode(f'les points ${a}$, ${b}$ et ${c}$ sont alignés', 0, f'${a}$, ${b}$ et ${c}$ sont alignés quand ${vec(a + c)}=k\\,{vec(a + b)}$.')


def paralleles(d, e):
    return methode(f'les droites $({d})$ et $({e})$ sont parallèles', 0, f'Les droites sont parallèles quand ${vec(e)}=k\\,{vec(d)}$.')


modele('O23a-alignement-ou-droites', T23 % 1, 'Alignement ou droites parallèles.', 'TSPE-339', [alignes('A', 'B', 'C'), alignes('I', 'J', 'K'), paralleles('AB', 'CD'), paralleles('IJ', 'EG')], [{}] * 4, noeud=ESPACE, delay=45)


def point_plan(m, p):
    a, b, c = p
    return methode(f'le point ${m}$ est dans le plan $({p})$', 1, f'${m}$ est dans le plan quand ${vec(a + m)}=x\\,{vec(a + b)}+y\\,{vec(a + c)}$.')


def droite_par_plan(d, p):
    a, b, c = p
    return methode(f'la droite $({d})$ est parallèle au plan $({p})$', 1, f'La droite est parallèle au plan quand ${vec(d)}=x\\,{vec(a + b)}+y\\,{vec(a + c)}$.')


modele('O23b-point-ou-droite-et-plan', T23 % 2, 'Point d\'un plan ou droite parallèle à un plan.', 'TSPE-339', [
    point_plan('D', 'ABC'), point_plan('M', 'EFG'), droite_par_plan('DE', 'ABC'), droite_par_plan('IJ', 'BCD'),
    methode('les quatre points $A$, $B$, $C$ et $D$ sont coplanaires', 1, f'Les points sont coplanaires quand, par exemple, ${vec("AD")}=x\\,{vec("AB")}+y\\,{vec("AC")}$.')], [{}] * 5, noeud=ESPACE, delay=45)


def plans_par(p, q):
    a, b, c = p
    d, e, f = q
    return methode(f'les plans $({p})$ et $({q})$ sont parallèles', 2, f'Les plans sont parallèles quand ${vec(a + b)}$ et ${vec(a + c)}$, qui dirigent le premier, s\'écrivent chacun avec ${vec(d + e)}$ et ${vec(d + f)}$.')


modele('O23c-deux-plans', T23 % 3, 'Deux plans parallèles.', 'TSPE-339', [plans_par('ABC', 'DEF'), plans_par('IJK', 'BCD'), plans_par('BDE', 'CFH')], [{}] * 3, noeud=ESPACE, delay=45)

# --- Objectif 24 : démonstration à remettre dans l'ordre -------------------------------------------------------------------------------------
T24 = 'Remettre dans l\'ordre une démonstration de géométrie dans l\'espace : cas %d'


def demi(xy):
    return mult(F(1, 2), xy)


def demo_alignement(a, s, t, x, forme=CUBE):
    """I milieu de [st], sK = 1/3 sx avec sx = sa + st : a, K et I alignés."""
    fig = Figure(forme, [('I', 'milieu', s + t), ('K', '1/3', s + x)])
    assert fig.v(s + x) == tuple(p + q for p, q in zip(fig.v(s + a), fig.v(s + t))) and rapport(fig.v(a + 'I'), fig.v(a + 'K')) == F(2, 3)
    ak, tiers = vec(a + 'K'), '\\dfrac{1}{3}'
    return (fig.intro() + f'\n\nOn veut démontrer que les points ${a}$, $K$ et $I$ sont alignés. Remets les étapes dans l\'ordre.', [
        f'Relation de Chasles : ${ak}={vec(a + s)}+{tiers}{vec(s + x)}$.', f'Or ${vec(s + x)}={vec(s + a)}+{vec(s + t)}$, donc ${ak}=\\dfrac{{2}}{{3}}{vec(a + s)}+{tiers}{vec(s + t)}$.',
        f'On met $\\dfrac{{2}}{{3}}$ en facteur : ${ak}=\\dfrac{{2}}{{3}}\\left({vec(a + s)}+{demi(s + t)}\\right)$.', f'$I$ est le milieu de $[{s}{t}]$, donc ${ak}=\\dfrac{{2}}{{3}}{vec(a + "I")}$.',
        f'Les vecteurs ${ak}$ et ${vec(a + "I")}$ sont colinéaires : les points ${a}$, $K$ et $I$ sont alignés.'])


H24 = 'Commence par la relation de Chasles et finis par la phrase qui conclut.'
ranger(modele, 'O24a-alignement', T24 % 1, 'Un alignement, sur une figure.', 'TSPE-339', H24,
       ['On part de la relation de Chasles, puis on transforme le vecteur jusqu\'à obtenir un multiple de l\'autre.', 'La colinéarité de deux vecteurs qui partent du même point donne l\'alignement.'],
       [demo_alignement('D', 'A', 'B', 'C'), demo_alignement('F', 'B', 'C', 'G'), demo_alignement('B', 'A', 'E', 'F')], noeud=ESPACE, level=2, delay=150)


def demo_parallele(s, t, u, image, forme=CUBE):
    """I et J milieux de [st] et [tu], images dans le plan : (IJ) parallèle au plan."""
    fig = Figure(forme, [('I', 'milieu', s + t), ('J', 'milieu', t + u)])
    a, b, c = image
    assert fig.v(s + t) == fig.v(a + b) and fig.v(t + u) == fig.v(b + c)
    return (fig.intro() + f'\n\nOn veut démontrer que la droite $(IJ)$ est parallèle au plan $({image})$. Remets les étapes dans l\'ordre.', [
        f'Relation de Chasles : ${vec("IJ")}={vec("I" + t)}+{vec(t + "J")}$.', f'$I$ et $J$ sont des milieux, donc ${vec("IJ")}={demi(s + t)}+{demi(t + u)}$.',
        f'Or ${vec(s + t)}={vec(a + b)}$ et ${vec(t + u)}={vec(b + c)}$, donc ${vec("IJ")}={demi(a + b)}+{demi(b + c)}$.', f'Ainsi, ${vec("IJ")}$ est une combinaison linéaire de deux vecteurs du plan $({image})$.',
        f'Conclusion : la droite $(IJ)$ est parallèle au plan $({image})$.'])


ranger(modele, 'O24b-droite-parallele-a-un-plan', T24 % 2, 'Une droite parallèle à un plan, sur une figure.', 'TSPE-339', H24,
       ['On écrit un vecteur directeur de la droite, puis on le transforme jusqu\'à obtenir deux vecteurs du plan.', 'Un vecteur directeur de la droite est une combinaison linéaire de deux vecteurs du plan : la droite est parallèle au plan.'],
       [demo_parallele('A', 'B', 'C', 'EFG'), demo_parallele('B', 'F', 'G', 'AEH'), demo_parallele('C', 'D', 'H', 'BAE')], noeud=ESPACE, level=2, delay=150)
