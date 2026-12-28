"""Écrit les 11 modèles neufs des objectifs « Droites et alignement » (6 à 9), vecteurs de l'espace, Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-espace-droites.py scripts/questions/tspe-objectifs-espace-droites
"""
import sys

from objectifs_espace_commun import (COULEUR, CUBE, F, PAVE, REPERE, Figure, cocher_noms, col, colineaires, e, eg, moins, mult, nul,
                                     oui_non, plus, qcm_points, rapport, triplet, variation, vec)
from objectifs_suites_commun import case, choix, err, groupe, var

COLIN = 'Géométrie > Espace > colinéarité et alignement'
modele = groupe(sys.argv[1], COLIN, ('T_SPE',))
C, P = Figure(CUBE), Figure(PAVE)
COLORE = COULEUR % '\\text{%s}'

# --- Objectif 6 : reconnaître un vecteur directeur -------------------------------------------------------------------
T6 = 'Reconnaître un vecteur directeur d\'une droite : cas %d'
H6 = 'Un vecteur directeur de la droite est colinéaire au vecteur qui joint deux points de la droite. Son sens et sa longueur n\'ont pas d\'importance.'
Q6 = 'Parmi ces vecteurs, ceux qui dirigent la droite $(%s)$ sont :'


def directeurs(fig, d, bons, faux):
    w = fig.v(d)
    assert all(colineaires(w, fig.v(x)) for x in bons) and not any(colineaires(w, fig.v(x)) for x in faux), (d, bons, faux)

    def message(x):
        if set(x) & set(d):
            return 'Vecteur qui touche la droite', f'${vec(x)}$ a un point sur la droite, mais pas sa direction.'
        return 'Autre direction', f'${vec(x)}$ n\'est pas colinéaire à ${vec(d)}$.'
    lignes = [f'Un vecteur directeur de $({d})$ est un vecteur colinéaire à ${vec(d)}$.']
    if not {*d} <= {*'ABCDEFGH'}:
        lignes.append(eg(vec(d), fig.dec(w)) + '.')
        lignes += [f'${vec(x)}={fig.dec(fig.v(x))}={mult(rapport(w, fig.v(x)), d)}$.' if vec(x) != fig.dec(fig.v(x)) else f'${vec(x)}={mult(rapport(w, fig.v(x)), d)}$.' for x in bons]
    else:
        lignes.append(' et '.join(eg(vec(x), mult(rapport(w, fig.v(x)), d)) for x in bons) + '.')
    lignes.append(f'Les vecteurs directeurs sont ${COULEUR % vec(bons[0])}$ et ${COULEUR % vec(bons[1])}$.')
    return cocher_noms(fig.intro(f'droites: ({d})') + '\n\n' + Q6 % d, bons, faux, message, lignes, H6)


modele('O6a-deux-sommets', T6 % 1, 'Droite passant par deux sommets.', 'TSPE-328',
       [directeurs(C, 'AC', ['EG', 'CA'], ['BD', 'AB', 'AG']), directeurs(P, 'BC', ['FG', 'HE'], ['BF', 'AC', 'EF']),
        directeurs(C, 'DE', ['CF', 'ED'], ['AH', 'DF', 'CE']), directeurs(C, 'BG', ['AH', 'GB'], ['CF', 'BH', 'AG']),
        directeurs(P, 'EF', ['HG', 'CD'], ['FG', 'EG', 'AE']), directeurs(C, 'BD', ['FH', 'DB'], ['AC', 'BH', 'AD'])], [{}] * 6, delay=75)


def milieux(i, j, forme=CUBE):
    return Figure(forme, [('I', 'milieu', i), ('J', 'milieu', j)])


modele('O6b-deux-milieux', T6 % 2, 'Droite passant par deux milieux.', 'TSPE-328',
       [directeurs(milieux('AB', 'BC'), 'IJ', ['EG', 'CA'], ['BD', 'IB', 'AG']), directeurs(milieux('AE', 'EH'), 'IJ', ['BG', 'HA'], ['DE', 'IE', 'AG']),
        directeurs(milieux('AB', 'BF', PAVE), 'IJ', ['DG', 'FA'], ['BE', 'AG', 'IB']), directeurs(milieux('AB', 'GH'), 'IJ', ['AH', 'GB'], ['AG', 'DE', 'BH']),
        directeurs(milieux('BF', 'DH'), 'IJ', ['BD', 'HF'], ['AC', 'BH', 'IF']), directeurs(milieux('AD', 'FG', PAVE), 'IJ', ['DG', 'FA'], ['AG', 'BE', 'EF'])],
       [{}] * 6, level=2, delay=90)

A = [var('ax', '1..5;±'), var('ay', '1..5;±'), var('az', '1..5;±')]
U = [var('u', '1..4;±'), var('v', '1..4;±'), var('w', '1..4;±')]
HORS = 'ax*v - ay*u != 0'  # A et le vecteur (u, v, w) ne sont pas colinéaires


def deux_points(m):
    """k AB et −m AB conviennent ; pièges : somme des coordonnées, coordonnées de B, un signe changé."""
    enonce = (REPERE + 'les points $A' + triplet('{{ax}}', '{{ay}}', '{{az}}') + '$ et $B' + triplet(e('ax+u'), e('ay+v'), e('az+w')) + '$.\n\n'
              + 'Parmi ces vecteurs, donnés par leurs coordonnées, ceux qui dirigent la droite $(AB)$ sont :')
    options = [col(e('k*u'), e('k*v'), e('k*w')), col(e(f'-{m}*u'), e(f'-{m}*v'), e(f'-{m}*w')), col(e('2*ax+u'), e('2*ay+v'), e('2*az+w')),
               col(e('ax+u'), e('ay+v'), e('az+w')), col('{{u}}', '{{v}}', e('-w'))]
    return variation(enonce + '\n\n' + choix([f'${o}$' for o in options], plusieurs=True), [*A, *U, var('k', '2..3')],
                     [case('0;1', [err('2', 'Coordonnées ajoutées', 'Les coordonnées de $A$ et $B$ se soustraient, elles ne s\'ajoutent pas.'),
                                   err('3', 'Coordonnées du point B', 'Ce sont les coordonnées du point $B$, pas celles d\'un vecteur de la droite.'),
                                   err('4', 'Troisième coordonnée', 'Vérifie la troisième coordonnée : son signe ne convient pas.')])],
                     [f'${vec("AB")}{col("{{ux}}", "{{vx}}", "{{wx}}")}$ : on retranche les coordonnées de $A$ à celles de $B$.'.replace('{{ux}}', '{{u}}').replace('{{vx}}', '{{v}}').replace('{{wx}}', '{{w}}'),
                      f'Les vecteurs directeurs sont colinéaires à ${vec("AB")}$ : ${COULEUR % options[0]}={{{{k}}}}{vec("AB")}$ et ${COULEUR % options[1]}={"-" if m == 1 else f"-{m}"}{vec("AB")}$.'],
                     'Calcule d\'abord les coordonnées de $\\overrightarrow{AB}$, puis cherche les vecteurs qui en sont un multiple sur les trois coordonnées.', [HORS])


VAL6 = [[{'ax': '1', 'ay': '-2', 'az': '3', 'u': '2', 'v': '1', 'w': '-3', 'k': '2'}, {'ax': '-4', 'ay': '5', 'az': '2', 'u': '-1', 'v': '3', 'w': '4', 'k': '3'}]] * 2
modele('O6c-coordonnees-de-deux-points', T6 % 3, 'Droite donnée par les coordonnées de deux points.', 'TSPE-328', [deux_points(1), deux_points(2)], VAL6, level=2, delay=120)

# --- Objectif 7 : deux vecteurs colinéaires ou non ----------------------------------------------------------------------
T7 = 'Dire si deux vecteurs de l\'espace sont colinéaires : cas %d'
COL = ['colinéaires', 'non colinéaires']
Q7 = 'Les vecteurs $\\vec{u}$ et $\\vec{v}$ sont :'
H7 = 'Cherche un réel $k$ avec la première coordonnée, puis vérifie qu\'il convient pour les deux autres.'
OUBLI = ('Colinéaires', 'Même nombre pour les trois : il existe un réel qui convient à chaque fois.')
TROIS = ('Une seule vérification manque', 'Vérifie les trois : le nombre qui convient au début ne convient pas partout.')


def couple(ecrire, u, v, juste, etape, variables, conditions, intro, hint):
    """`ecrire(nom, coordonnées)` : la façon de donner les deux vecteurs."""
    fin = '$\\vec{u}$ et $\\vec{v}$ sont $%s$.' % (COLORE % COL[juste])
    return oui_non(f'{intro}{ecrire("u", u)} et {ecrire("v", v)}.\n\n{Q7}', COL, juste, TROIS if juste else OUBLI, variables, [*etape, fin], hint, conditions)


def cas7(ecrire, plage, intro, hint, mot):
    """Quatre cas : k entier, k fractionnaire, la dernière échoue, celle du milieu échoue."""
    abc = [var('a', plage), var('b', plage), var('c', plage)]
    k = var('k', '2..3;±')
    un = f'{mot[0]} donne $\\vec{{v}}=%s\\vec{{u}}$ si les vecteurs sont colinéaires.'
    ok = f'Ce nombre convient aussi pour les deux autres {mot[1]} : $\\vec{{v}}=%s\\vec{{u}}$.'
    kabc = [e('k*a'), e('k*b'), e('k*c')]
    return [
        couple(ecrire, ['{{a}}', '{{b}}', '{{c}}'], kabc, 0, [un % '{{k}}', ok % '{{k}}'], [*abc, k], None, intro, hint),
        couple(ecrire, [e('2*a'), e('2*b'), e('2*c')], [e('q*a'), e('q*b'), e('q*c')], 0, [un % '{{if:q<0|-|}}\\dfrac{ {{eval:abs(q)}} }{2}', ok % '{{if:q<0|-|}}\\dfrac{ {{eval:abs(q)}} }{2}'], [*abc, var('q', '3|5|-3|-5')], None, intro, hint),
        couple(ecrire, ['{{a}}', '{{b}}', '{{c}}'], [*kabc[:2], e('k*c+d')], 1, [un % '{{k}}', f'{mot[2]} : ${{{{k}}}}\\times{{{{c;()}}}}={{{{eval:k*c}}}}$, et non ${{{{eval:k*c+d}}}}$.'], [*abc, k, var('d', '1..2;±')], ['abs(k*c+d) > 1'], intro, hint),
        couple(ecrire, ['{{a}}', '{{b}}', '{{c}}'], [kabc[0], e('-k*b'), kabc[2]], 1, [un % '{{k}}', f'{mot[3]} : ${{{{k}}}}\\times{{{{b;()}}}}={{{{eval:k*b}}}}$, et non ${{{{eval:-k*b}}}}$.'], [*abc, k], None, intro, hint)]


def en_colonne(nom, x):
    return f'$\\vec{{{nom}}}{col(*x)}$'


def en_combinaison(nom, x):
    b, c = (y.replace('}}', ';+}}') for y in x[1:])
    return f'$\\vec{{{nom}}}={x[0]}\\vec{{r}}{b}\\vec{{s}}{c}\\vec{{t}}$'


VAL7 = [[{'a': '2', 'b': '-3', 'c': '4', 'k': '-2'}, {'a': '-5', 'b': '3', 'c': '2', 'k': '3'}], [{'a': '3', 'b': '2', 'c': '-4', 'q': '3'}, {'a': '-2', 'b': '5', 'c': '3', 'q': '-5'}],
        [{'a': '2', 'b': '-3', 'c': '4', 'k': '-2', 'd': '1'}, {'a': '-5', 'b': '3', 'c': '2', 'k': '3', 'd': '-2'}], [{'a': '2', 'b': '-3', 'c': '4', 'k': '-2'}, {'a': '4', 'b': '2', 'c': '-5', 'k': '3'}]]
modele('O7a-coordonnees', T7 % 1, 'Avec des coordonnées ; pour certains tirages, seule une coordonnée échoue.', 'TSPE-550',
       cas7(en_colonne, '2..5;±', REPERE + 'les vecteurs ', H7, ('La première coordonnée', 'coordonnées', 'La troisième coordonnée ne convient pas', 'La deuxième coordonnée ne convient pas')), VAL7, delay=75)
modele('O7b-combinaisons-lineaires', T7 % 2, 'Avec deux combinaisons linéaires de trois vecteurs non coplanaires.', 'TSPE-550',
       cas7(en_combinaison, '2..5;±', '$\\vec{r}$, $\\vec{s}$ et $\\vec{t}$ sont trois vecteurs non coplanaires. On pose ', 'Compare les coefficients de $\\vec{r}$, puis ceux de $\\vec{s}$ et de $\\vec{t}$ : faut-il multiplier par le même nombre ?',
            ('Le coefficient de $\\vec{r}$', 'coefficients', 'Le coefficient de $\\vec{t}$ ne convient pas', 'Le coefficient de $\\vec{s}$ ne convient pas')), VAL7, level=2, delay=90)

# --- Objectif 8 : trois points alignés ou non ------------------------------------------------------------------------------
T8 = 'Dire si trois points de l\'espace sont alignés : %s'
ALI = ['alignés', 'non alignés']


def points8(facteurs, defaut, juste, variables, etapes, conditions=None):
    """AB = p (u, v, w) ; AC = q (u, v, w) + défaut."""
    p, q = facteurs
    ab = [e(f'{p}*{x}') for x in 'uvw']
    ac = [e(f'{q}*{x}+({d})') for x, d in zip('uvw', defaut)]
    enonce = (REPERE + 'les points $A' + triplet('{{ax}}', '{{ay}}', '{{az}}') + '$, $B' + triplet(*(e(f'a{c}+{p}*{x}') for c, x in zip('xyz', 'uvw'))) + '$ et $C'
              + triplet(*(e(f'a{c}+{q}*{x}+({d})') for c, x, d in zip('xyz', 'uvw', defaut))) + '$.\n\nLes points $A$, $B$ et $C$ sont :')
    return oui_non(enonce, ALI, juste, ('Une seule vérification manque', 'Vérifie les trois coordonnées de $\\overrightarrow{AB}$ et de $\\overrightarrow{AC}$.') if juste else ('Alignés', 'Compare $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$ : le même nombre convient pour les trois coordonnées.'),
                   [*A, *U, *variables], [f'${vec("AB")}{col(*ab)}$ et ${vec("AC")}{col(*ac)}$.', *etapes, f'Les points $A$, $B$ et $C$ sont ${COLORE % ALI[juste]}$.'],
                   'Calcule les coordonnées de $\\overrightarrow{AB}$ et de $\\overrightarrow{AC}$, puis regarde si ces vecteurs sont colinéaires.', conditions)


AUV = {'ax': '1', 'ay': '-2', 'az': '3', 'u': '2', 'v': '1', 'w': '-3'}
AUV2 = {'ax': '-4', 'ay': '5', 'az': '2', 'u': '-1', 'v': '3', 'w': '4'}
K = var('k', '2..3;±')
modele('O8a-coordonnees', T8 % 'cas 1', 'Avec des coordonnées.', 'TSPE-550', [
    points8(('1', 'k'), '000', 0, [K], [f'${vec("AC")}={{{{k}}}}{vec("AB")}$ : les vecteurs sont colinéaires.']),
    points8(('2', '3'), '000', 0, [], [f'${vec("AC")}=\\dfrac{{3}}{{2}}{vec("AB")}$ : les vecteurs sont colinéaires.']),
    points8(('1', 'k'), '00d', 1, [K, var('d', '1..2;±')], [f'Les deux premières coordonnées donnent $k={{{{k}}}}$, mais ${{{{k}}}}\\times{{{{w;()}}}}={{{{eval:k*w}}}}$, et non ${{{{eval:k*w+d}}}}$ : les vecteurs ne sont pas colinéaires.']),
    points8(('1', 'k'), '0d0', 1, [K, var('d', '1..2;±')], [f'La première coordonnée donne $k={{{{k}}}}$, mais ${{{{k}}}}\\times{{{{v;()}}}}={{{{eval:k*v}}}}$, et non ${{{{eval:k*v+d}}}}$ : les vecteurs ne sont pas colinéaires.'])],
       [[{**x, 'k': k} for x, k in ((AUV, '2'), (AUV2, '-3'))], [AUV, AUV2], [{**x, 'k': k, 'd': d} for x, k, d in ((AUV, '2', '1'), (AUV2, '-3', '-2'))], [{**x, 'k': k, 'd': d} for x, k, d in ((AUV, '2', '-1'), (AUV2, '-3', '2'))]], level=2, delay=120)


def alignes(fig, a, b, c):
    """« Les points a, b, c sont : » ; vecteurs comparés : ab et ac."""
    u, v = fig.v(a + b), fig.v(a + c)
    juste = 0 if colineaires(u, v) else 1
    lignes = [f'${vec(a + b)}={fig.dec(u)}$.' if vec(a + b) != fig.dec(u) else '', f'${vec(a + c)}={fig.dec(v)}$.' if vec(a + c) != fig.dec(v) else '']
    fin = f'${vec(a + c)}={mult(rapport(u, v), a + b)}$ : les vecteurs sont colinéaires.' if juste == 0 else 'Aucun réel ne convient pour tous les coefficients : les vecteurs ne sont pas colinéaires.'
    message = ('Lecture du dessin', 'Le dessin ne suffit pas : décompose les deux vecteurs et compare les coefficients.')
    return oui_non(fig.intro() + f'\n\nLes points ${a}$, ${b}$ et ${c}$ sont :', ALI, juste, message, [], [*(x for x in lignes if x), fin, f'Les points ${a}$, ${b}$ et ${c}$ sont ${COLORE % ALI[juste]}$.'],
                   f'Exprime ${vec(a + b)}$ et ${vec(a + c)}$ en fonction de $\\overrightarrow{{AB}}$, $\\overrightarrow{{AD}}$ et $\\overrightarrow{{AE}}$.')


def deux(i, k, forme=CUBE):
    return Figure(forme, [('I', *i), ('K', *k)])


modele('O8b-figure', T8 % 'cas 2', 'Points définis sur une figure par des égalités de vecteurs.', 'TSPE-339', [
    alignes(deux(('milieu', 'AB'), ('1/3', 'AC')), 'D', 'K', 'I'), alignes(deux(('milieu', 'AB'), ('1/4', 'AC')), 'D', 'K', 'I'),
    alignes(deux(('centre', 'EFGH'), ('2/3', 'CE')), 'A', 'K', 'I'), alignes(deux(('centre', 'ABCD'), ('1/4', 'BH')), 'F', 'K', 'I'),
    alignes(deux(('centre', 'ABCD'), ('1/3', 'BH')), 'F', 'K', 'I'), alignes(deux(('milieu', 'BC'), ('1/4', 'BG')), 'F', 'K', 'I')],
       [{}] * 6, noeud='Géométrie > Espace', level=2, delay=150)


def guide8(i, k, a, forme=CUBE):
    """AI et AK dans deux arêtes, puis le réel : trois points alignés, dans une face."""
    fig = deux(('milieu', i), ('1/3', k), forme)
    vi, vk = fig.v(a + 'I'), fig.v(a + 'K')
    x, y = [j for j in range(3) if vi[j]]
    n = fig.base

    def cases(v, oubli):
        r = []
        for j in (x, y):
            faux = [err(str(-v[j]), 'Signe', f'Vérifie le sens du déplacement : compare-le à celui de ${vec(n[j])}$.')]
            if F(v[j]).denominator != 1:
                faux.append(err('1' if v[j] > 0 else '-1', 'Fraction oubliée', oubli))
            r.append(case(str(v[j]), faux))
        return r
    t = rapport(vi, vk)
    egalite = lambda v, q: f'${vec(a + q)}=?\\,{vec(n[x])}+?\\,{vec(n[y])}$'
    enonce = (fig.intro() + '\n\n' + egalite(vi, 'I') + '\n\n' + egalite(vk, 'K') + f'\n\nDonc ${vec(a + "K")}=?\\,{vec(a + "I")}$ : les points ${a}$, $K$ et $I$ sont alignés.')
    return variation(enonce, [], [*cases(vi, '$I$ est un milieu : on ne parcourt que la moitié de l\'arête.'), *cases(vk, 'Remplace le vecteur de la diagonale par le tiers de la somme des deux arêtes.'), case(str(t), [err(str(1 / t), 'Inverse', f'Tu as écrit ${vec(a + "I")}$ en fonction de ${vec(a + "K")}$ : c\'est l\'inverse.')])],
                     [f'${vec(a + "I")}={fig.dec(vi)}$.', f'${vec(a + "K")}={vec(a + k[0])}+\\dfrac{{1}}{{3}}{vec(k)}={fig.dec(vk)}$.', f'Donc ${vec(a + "K")}={COULEUR % mult(t, a + "I")}$ : les points ${a}$, $K$ et $I$ sont alignés.'],
                     f'Pars de ${a}$ et passe par ${k[0]}$ : relation de Chasles.')


modele('O8e-alignement-guide', T8 % 'pas à pas', 'Guidé : les deux vecteurs, puis le réel.', 'TSPE-339',
       [guide8('AB', 'AC', 'D'), guide8('BC', 'BG', 'F'), guide8('AE', 'AF', 'B', PAVE), guide8('CD', 'CA', 'B')], [{}] * 4, noeud='Géométrie > Espace', level=2, delay=180)

# --- Objectif 9 : point d'une droite donnée par un point et un vecteur directeur --------------------------------------------
T9 = 'Dire si un point appartient à une droite donnée par un point et un vecteur : %s'
DROITE = REPERE + 'la droite $d$ qui passe par $A' + triplet('{{ax}}', '{{ay}}', '{{az}}') + '$ et de vecteur directeur $\\vec{u}' + col('{{u}}', '{{v}}', '{{w}}') + '$.'


def points9(m):
    options = [triplet(*(e(f'a{c}+k*{x}') for c, x in zip('xyz', 'uvw'))), triplet(*(e(f'a{c}-{m}*{x}') for c, x in zip('xyz', 'uvw'))),
               triplet('{{u}}', '{{v}}', '{{w}}'), triplet(*(e(f'2*a{c}+{x}') for c, x in zip('xyz', 'uvw'))), triplet(e('ax+u'), e('ay+v'), e('az+w+d'))]
    return variation(DROITE + '\n\nParmi ces points, donnés par leurs coordonnées, ceux de la droite $d$ sont :\n\n' + choix([f'${o}$' for o in options], plusieurs=True), [*A, *U, var('k', '2..3'), var('d', '1..2;±')],
                     [case('0;1', [err('2', 'Coordonnées du vecteur', 'Ce sont les coordonnées du vecteur directeur, pas celles d\'un point de la droite.'),
                                   err('3', 'Point et vecteur échangés', 'On part de $A$ et on ajoute un multiple de $\\vec{u}$, pas l\'inverse.'),
                                   err('4', 'Troisième coordonnée', 'Vérifie la troisième coordonnée : elle ne convient pas.')])],
                     ['$M$ est sur $d$ quand $\\overrightarrow{AM}$ est colinéaire à $\\vec{u}$.',
                      f'${COULEUR % options[0]}$ : $\\overrightarrow{{AM}}={{{{k}}}}\\vec{{u}}$.', f'${COULEUR % options[1]}$ : $\\overrightarrow{{AM}}={"-" if m == 1 else f"-{m}"}\\vec{{u}}$.', 'Pour les autres points, $\\overrightarrow{AM}$ n\'est pas colinéaire à $\\vec{u}$.'],
                     'Pour chaque point $M$, calcule les coordonnées de $\\overrightarrow{AM}$ et compare-les à celles de $\\vec{u}$.', [HORS])


VAL9 = [[{**AUV, 'k': '2', 'd': '1'}, {**AUV2, 'k': '3', 'd': '-2'}]] * 2
modele('O9a-coordonnees', T9 % 'cas 1', 'Avec des coordonnées.', 'TSPE-329', [points9(1), points9(2)], VAL9, level=2, delay=120)


def sur_droite(fig, a, u, m, autres):
    """La droite passe par a, dirigée par u : elle passe aussi par m."""
    assert colineaires(fig.v(a + m), fig.v(u)) and not any(colineaires(fig.v(a + x), fig.v(u)) for x in autres), (a, u, m, autres)
    k = rapport(fig.v(u), fig.v(a + m))

    def message(x):
        if x in u:
            return 'Extrémité du vecteur', f'${x}$ est une extrémité de ${vec(u)}$, mais ${vec(a + x)}$ n\'a pas sa direction.'
        return 'Autre direction', f'${vec(a + x)}$ n\'est pas colinéaire à ${vec(u)}$.'
    return qcm_points(fig.intro('vecteurs: ' + u) + f'\n\nLa droite qui passe par ${a}$ et de vecteur directeur ${vec(u)}$ passe aussi par :', m, autres, message,
                      [f'On cherche un point $M$ tel que ${vec(a + "M")}$ soit colinéaire à ${vec(u)}$.', f'${vec(a + m)}={mult(k, u)}$ : la droite passe par ${COULEUR % m}$.'],
                      f'Fais partir de ${a}$ une flèche colinéaire à ${vec(u)}$, dans un sens ou dans l\'autre.')


modele('O9b-figure', T9 % 'cas 2', 'Sur une figure.', 'TSPE-329', [
    sur_droite(C, 'E', 'AC', 'G', ['C', 'H', 'F', 'B']), sur_droite(P, 'E', 'CF', 'D', ['F', 'C', 'A', 'H']), sur_droite(C, 'H', 'DB', 'F', ['B', 'G', 'E', 'D']),
    sur_droite(milieux('AB', 'BC'), 'I', 'AC', 'J', ['C', 'D', 'B', 'G']), sur_droite(milieux('AE', 'EH'), 'I', 'BG', 'J', ['G', 'H', 'D', 'F']), sur_droite(milieux('BF', 'DH', PAVE), 'I', 'BD', 'J', ['D', 'H', 'A', 'E'])],
       [{}] * 6, delay=75)


def guide9():
    xyz = [e(f'a{c}+k*{x}') for c, x in zip('xyz', 'uvw')]
    am = [e(f'k*{x}') for x in 'uvw']
    return variation(DROITE + f' On donne aussi le point $M{triplet(*xyz)}$.\n\n$\\overrightarrow{{AM}}$ a pour coordonnées $(?\\,;\\,?\\,;\\,?)$.\n\nDonc $\\overrightarrow{{AM}}=?\\,\\vec{{u}}$ : $M$ est sur la droite $d$.', [*A, *U, K],
                     [case(x, [err(f'{{{{eval:-k*{n}}}}}', 'Sens du vecteur', 'On retranche les coordonnées de $A$ à celles de $M$.')]) for x, n in zip(am, 'uvw')]
                     + [case('{{k}}', [err('{{eval:-k}}', 'Signe', 'Vérifie le signe avec chaque coordonnée.')])],
                     [f'${vec("AM")}{col(*am)}$ : on retranche les coordonnées de $A$ à celles de $M$.', f'${vec("AM")}={COULEUR % "{{k}}"}\\,\\vec{{u}}$ : ce nombre convient pour les trois coordonnées, donc $M$ est sur $d$.'],
                     'Pour les coordonnées de $\\overrightarrow{AM}$ : celles de $M$ moins celles de $A$.')


modele('O9e-point-guide', T9 % 'pas à pas', 'Guidé : le vecteur, puis le réel.', 'TSPE-329', [guide9()], [[{**AUV, 'k': '2'}, {**AUV2, 'k': '-3'}]], delay=120)
