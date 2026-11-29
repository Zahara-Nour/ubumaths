"""Écrit les modèles neufs N1, N2 et N3 du chantier idees-2de-geometrie dans
scripts/questions/idees-2de-geometrie-neufs/ (le même dossier reçoit d'autres fichiers, écrits
par un autre script : celui-ci ne les écrit ni ne les supprime).

Phase 0 validée par David le 2026-11-29 (« je te suis », journal
docs/wip/idees-2de-geometrie-progress.md, section « Modèles neufs », fiches N1 à N3) :
- N1 « Quatrième sommet d'un parallélogramme » : deux cases D(? ; ?), corrigé par
  AB = DC puis par le milieu commun des diagonales ; (a) entiers, (b) décimaux à un chiffre,
  (c) parallélogramme nommé ABDC, (d) chasse au trésor (TEGM).
- N2 « Parallélogramme, trapèze ou ni l'un ni l'autre ? » : les cases qui portent la preuve,
  puis un choix à trois (jamais de Oui / Non au hasard) ; (a) milieux des diagonales,
  (b) vecteurs AB et DC, (c) déterminants (trapèze ou ni l'un ni l'autre, parallélogramme
  écarté au tirage).
- N3 « Nature d'un triangle ou d'un parallélogramme » : carrés des longueurs en cases, puis un
  choix ; (a) triangle (rectangle en A / isocèle en A / les deux / aucun), (b) parallélogramme
  donné, choix à plusieurs bonnes réponses (un carré se coche aussi losange et rectangle),
  (c) quadrilatère donné, la preuve passe par le milieu commun des diagonales.

Rangement : point 2-494 (porté par la notion « Géométrie > Vecteurs ») pour les trois ; nœuds
« égalité de vecteurs » (N1), « colinéarité » (N2), « norme » (N3). Niveaux 1, 2, 3 PROVISOIRES :
à relever en prod avant la migration.

Bornes (bornes/lycee/2de.md) : vecteurs dans un repère orthogonal ; norme, distance et
déterminant en repère orthonormé → N1 dit « un repère », N2 et N3 « un repère orthonormé »
(N2 : le corrigé et la variation (c) passent par le déterminant).

Hasard CONSTRUIT (genre tiré à égalité, aucune condition qui dépend du genre) :
- N1 : AB = u (|u_x|, |u_y| de 3 à 5), BC = v (de −5 à 5) ; A est tiré dans la plage qui garde
  A, B, C, D dans [−5 ; 5] (lo/hi calculés). Seule condition : |det(u, v)| ⩾ 4 (A, B, C non
  alignés, parallélogramme pas trop aplati), sans genre à biaiser. (b) même chose en
  dixièmes, affichés par `;d` ; la réponse attendue est écrite sans `;d` (décimal et fraction
  acceptés).
- N2 : AB = 2w, AD = 2z (w, z de −2 à 2, non colinéaires) ; C = A + 2w + 2z + s avec
  s = 0 (parallélogramme), s = ±w (trapèze, (AB) ∥ (DC), DC = w ou 3w), s = ±z (trapèze,
  (AD) ∥ (BC)), s = ε₁w + ε₂z avec (ε₁, ε₂) ∈ {(1, 1), (1, −1), (−1, 1)} (ni l'un ni l'autre :
  DC et BC ne sont colinéaires ni à w ni à z ; (−1, −1) écarté car B, C, D seraient alignés).
  Dans la base (w, z), C a des coordonnées dans {1 ; 2 ; 3}² hors (1 ; 1) : ABCD est toujours
  convexe. Condition de cadre (A, B, C, D dans [−5 ; 5]) commune à tous les genres : elle
  écarte un peu plus souvent « ni l'un ni l'autre » (sur 3 000 tirages de (c) : trapèzes
  1 586, ni l'un ni l'autre 1 414 ; (a) et (b) : un tiers chacun).
- N3 : AB = u, AC (ou AD) = v. Genres : rectangle en A u = k·w, v = ±(3 − k)·rot(w) ;
  isocèle u = (±p ; ±q) avec (p ; q) dans {(1 ; 2), (2 ; 1), (1 ; 3), (3 ; 1), (2 ; 3), (3 ; 2)},
  v = une des quatre « symétries » (q ; p), (−q ; −p), (p ; −q), (−p ; q) (même norme, ni
  colinéaire ni orthogonal) ; rectangle isocèle v = ±k·rot(w) ; aucun v = ±m·rot(w) ± w
  (|v|² = (m² + 1)|w|² ≠ k²|w|², produit scalaire ±k|w|² ≠ 0). Le parallélogramme de (b) et (c)
  est ABCD avec C = A + u + v : mêmes genres (rectangle, losange, carré, quelconque). Les
  largeurs restent ≤ 10 : tout tient dans [−5 ; 5] sans condition. Un équilatéral n'est jamais
  tiré (impossible en coordonnées entières).

Pièges :
- `e` est la constante d'Euler : aucune variable ne s'appelle e.
- Une case choix n'a pas d'erreurs prévues ; « carré coché seul » est une spec (½ point,
  `unoptimal_form`, un bon choix oublié).
- Messages d'erreur : écrits sous leur forme réécrite (la spec compare le message résolu).
- Erreurs prévues : seulement de vraies erreurs (2 sur certaines cases, sans en inventer).

Usage : python3 docs/wip/questions/idees-2de-geometrie-neufs-a.py scripts/questions/idees-2de-geometrie-neufs
"""
import json
import os
import re
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
SECOND = '\\textcolor{{{color:primary.1}}}'
POINT = '2-494'
VECTEURS = 'Géométrie > Vecteurs'
REPERE = 'Dans un repère $(O\\,;\\vec{i},\\vec{j})$'
REPERE_ON = 'Dans un repère orthonormé $(O\\,;\\vec{i},\\vec{j})$'

# Réécritures de la résolution, relevées par create-questions (la spec compare le message
# résolu).
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def resoudre(texte, v):
    return rw(re.sub(r'\{\{(\w+)\}\}', lambda mo: str(v[mo.group(1)]), texte))


def spec(desc, vi, variables_, status, answers, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = resoudre(message, variables_)
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(x) for k, x in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, level, delay, noeud, variations, specs):
    return {'rangement': {'noeud': VECTEURS + ' > ' + noeud, 'point': POINT}, 'title': title,
            'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
            'status': 'draft', 'shared': {'blankDefaults': {'acceptDecimal': True}},
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(lignes, plusieurs=False):
    tete = ['plusieurs: oui'] if plusieurs else []
    return bloc('choix', *(tete + ['melanger: non'] + ['- ' + ligne for ligne in lignes]))


def c1(t):
    return PRIMAIRE + '{' + t + '}'


def c2(t):
    return SECOND + '{' + t + '}'


def si(cond, oui, non=''):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


def parmi(indice, valeurs):
    """{{if:i==0|v0|{{if:i==1|v1|…}}}} : valeur numéro `indice` d'une liste."""
    expr = str(valeurs[-1])
    for n in range(len(valeurs) - 2, -1, -1):
        expr = '{{if:' + indice + '==' + str(n) + '|' + str(valeurs[n]) + '|' + expr + '}}'
    return expr


def ev(expr, mod=''):
    return '{{eval:' + expr + (';' + mod if mod else '') + '}}'


def vec(ab):
    return '\\overrightarrow{' + ab + '}'


def colonne(a, b):
    return '\\begin{pmatrix}' + a + '\\\\' + b + '\\end{pmatrix}'


def pt(nom, x, y):
    return nom + '(' + x + '\\,;\\,' + y + ')'


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def cadre(nom, offsets, borne):
    """Variables lo<nom>, hi<nom> et <nom> : <nom> tiré pour que <nom> + chaque décalage reste
    dans [−borne ; borne]. `offsets` : expressions des décalages (0 compris). hi est gardé
    ≥ lo (la plage reste lisible) ; la condition rendue écarte un tirage qui ne tient pas."""
    mn = offsets[0]
    mx = offsets[0]
    for o in offsets[1:]:
        mn = 'min(' + mn + ',' + o + ')'
        mx = 'max(' + mx + ',' + o + ')'
    lo = str(-borne) + '-(' + mn + ')'
    hi = str(borne) + '-(' + mx + ')'
    return ([var('lo' + nom, 'eval:' + lo), var('hi' + nom, 'eval:max(lo' + nom + ',' + hi + ')'),
             var(nom, '{{lo' + nom + '}}..{{hi' + nom + '}}')],
            '(' + mx + ')-(' + mn + ') <= ' + str(2 * borne))


def fmt(n):
    """Nombre (entier ou Fraction) écrit comme une réponse de spec : 3, -0.8."""
    from fractions import Fraction
    n = Fraction(n)
    if n.denominator == 1:
        return str(n.numerator)
    s = '%.6f' % float(n)
    return s.rstrip('0').rstrip('.')


# Messages communs (cases de longueurs, milieux, vecteurs)
M_PAS_CARRE = ('Tu n\'as pas élevé les écarts au carré : on additionne les carrés des écarts de '
               'coordonnées.')
M_CARRE_SOMME = ('Tu as élevé au carré la somme des écarts : il faut additionner les carrés des '
                 'écarts, un par coordonnée.')
M_SOMMES = ('Tu as additionné les coordonnées des deux points : ce sont leurs différences qu\'on '
            'élève au carré.')
M_DEMI_DIFF = ('Le milieu a pour coordonnées la demi-somme des coordonnées, pas la '
               'demi-différence.')
M_SOMME_MILIEU = 'N\'oublie pas de diviser la somme des coordonnées par $2$.'


def m_vec_envers(xy):
    return ('Tu as calculé les coordonnées de $' + vec(xy[::-1]) + '$ : on retranche celles de '
            'l\'origine $' + xy[0] + '$ à celles de l\'extrémité $' + xy[1] + '$.')


M_VEC_SOMME = ('On retranche les coordonnées de l\'origine à celles de l\'extrémité, on ne les '
               'additionne pas.')


def carre_case(p, q):
    """Case XY² ; p, q : noms de variables des deux points (ex. 'a', 'b' → ax, ay, bx, by)."""
    dx = '(' + q + 'x-' + p + 'x)'
    dy = '(' + q + 'y-' + p + 'y)'
    return case(ev(dx + '^2+' + dy + '^2'), [
        erreur(ev(dx + '+' + dy), M_PAS_CARRE, 'Écarts non élevés au carré'),
        erreur(ev('(' + dx + '+' + dy + ')^2'), M_CARRE_SOMME, 'Carré de la somme des écarts'),
        erreur(ev('(' + p + 'x+' + q + 'x)^2+(' + p + 'y+' + q + 'y)^2'), M_SOMMES,
               'Sommes au lieu de différences')])


def carre_erreurs(P, Q):
    """Valeurs (juste, E1, E2, E3) d'une case XY² pour des points P, Q (couples)."""
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    return (dx * dx + dy * dy, dx + dy, (dx + dy) ** 2,
            (P[0] + Q[0]) ** 2 + (P[1] + Q[1]) ** 2)


def milieu_cases(p, q):
    out = []
    for axe in ('x', 'y'):
        out.append(case(ev('(' + p + axe + '+' + q + axe + ')/2'), [
            erreur(ev('(' + q + axe + '-' + p + axe + ')/2'), M_DEMI_DIFF, 'Demi-différence'),
            erreur(ev(p + axe + '+' + q + axe), M_SOMME_MILIEU, 'Somme non divisée par 2')]))
    return out


def milieu_texte(nom, p, q, P, Q):
    """K( (xP + xQ)/2 ; … ) = K(… ; …) ; p, q : variables, P, Q : lettres affichées."""
    return ('$' + nom + '\\left(\\dfrac{ {{' + p + 'x}}+{{' + q + 'x;()}} }{2}\\,;\\,\\dfrac{ {{'
            + p + 'y}}+{{' + q + 'y;()}} }{2}\\right)$, soit $' + nom + '('
            + ev('(' + p + 'x+' + q + 'x)/2', 'd') + '\\,;\\,' + ev('(' + p + 'y+' + q + 'y)/2', 'd')
            + ')$')


def carre_texte(nom, p, q):
    """XY² = (xQ − xP)² + (yQ − yP)² = … ; p, q : variables."""
    dx = '{{eval:' + q + 'x-' + p + 'x;()}}'
    dy = '{{eval:' + q + 'y-' + p + 'y;()}}'
    return ('$' + nom + '^2=\\left({{' + q + 'x}}-{{' + p + 'x;()}}\\right)^2+\\left({{' + q
            + 'y}}-{{' + p + 'y;()}}\\right)^2=' + dx + '^2+' + dy + '^2='
            + ev('(' + q + 'x-' + p + 'x)^2+(' + q + 'y-' + p + 'y)^2') + '$')


# =============================================================================================
# N1 — quatrième sommet d'un parallélogramme (égalité de vecteurs)
# =============================================================================================
# Construction : A(ax ; ay), B = A + u, C = A + u + v, D = A + v (ABCD parallélogramme),
# u = (ux ; uy), v = (vx ; vy). sc = 1 (entiers) ou 10 (dixièmes, affichés /10).
# Chaque variation donne trois points connus et cherche le quatrième W = P + Q − R, R étant le
# sommet opposé à W.

def n1_vars(sc):
    b = 5 * sc
    vs = [var('ux', str(3 * sc) + '..' + str(5 * sc) + ';±'),
          var('uy', str(3 * sc) + '..' + str(5 * sc) + ';±'),
          var('vx', str(-b) + '..' + str(b)), var('vy', str(-b) + '..' + str(b))]
    cx_, condx = cadre('ax', ['0', 'ux', 'ux+vx', 'vx'], b)
    cy_, condy = cadre('ay', ['0', 'uy', 'uy+vy', 'vy'], b)
    vs += cx_ + cy_
    vs += [var('bx', 'eval:ax+ux'), var('by', 'eval:ay+uy'),
           var('cx', 'eval:ax+ux+vx'), var('cy', 'eval:ay+uy+vy'),
           var('dx', 'eval:ax+vx'), var('dy', 'eval:ay+vy')]
    # |det(u, v)| = aire du parallélogramme : au moins 4 (400 en dixièmes au carré), pour écarter
    # les parallélogrammes très aplatis (A et C presque confondus)
    return vs, ['abs(ux*vy-uy*vx) >= ' + str(4 * sc * sc), condx, condy]


def n1_points(v):
    ax, ay, ux, uy, vx, vy = v['ax'], v['ay'], v['ux'], v['uy'], v['vx'], v['vy']
    return {'a': (ax, ay), 'b': (ax + ux, ay + uy), 'c': (ax + ux + vx, ay + uy + vy),
            'd': (ax + vx, ay + vy)}


def n1_variation(sc, nom_para, lettres, connus, w, eq, forme, intro, question, hint):
    """
    nom_para : 'ABCD' ; lettres : lettre affichée → point de construction ('a'…'d') ;
    connus : les trois lettres affichées dans l'énoncé (ordre d'affichage) ; w : lettre cherchée ;
    eq : (X, Y, Z) de l'égalité ; forme 'origine' : XY = WZ (W = Z − (Y − X)), 'extremite' :
    XY = ZW (W = Z + (Y − X)).
    """
    X, Y, Z = eq

    def var_(lettre, axe):
        return lettres[lettre] + axe

    def aff(lettre, axe, par=False):
        nom = var_(lettre, axe)
        if sc == 1:
            return '{{' + nom + (';()' if par else '') + '}}'
        return ev(nom + '/10', 'd;()' if par else 'd')

    def E(expr, par=False):
        return ev(expr if sc == 1 else '(' + expr + ')/10', 'd;()' if par else 'd')

    def EA(expr):
        # Réponse attendue sans `;d` : écriture décimale ET fraction acceptées
        return ev(expr if sc == 1 else '(' + expr + ')/10')

    signe = '-' if forme == 'origine' else '+'
    # W = Z ∓ (Y − X)

    def bon(axe):
        return (var_(Z, axe) + signe + '(' + var_(Y, axe) + '-' + var_(X, axe) + ')')

    def envers(axe):
        autre = '+' if signe == '-' else '-'
        return var_(Z, axe) + autre + '(' + var_(Y, axe) + '-' + var_(X, axe) + ')'

    # Sommet opposé à W (R), et l'autre sommet opposé faux (R2) : W = P + Q − R
    if forme == 'origine':
        R, PQ = Y, (X, Z)
        env_oppose = X  # Z + Y − X : opposé à X
    else:
        R, PQ = X, (Z, Y)
        env_oppose = Y  # Z − Y + X : opposé à Y
    R2 = [l for l in connus if l not in (R, env_oppose)][0]
    P2 = [l for l in connus if l != R2]

    def faux_oppose(axe):
        return var_(P2[0], axe) + '+' + var_(P2[1], axe) + '-' + var_(R2, axe)

    m_env = ('Attention à l\'ordre des lettres : $' + egalite_texte(eq, w, forme) + '$, et non $'
             + egalite_texte(eq, w, 'extremite' if forme == 'origine' else 'origine') + '$.')
    m_opp = ('Avec ce point, $' + w + '$ serait le sommet opposé à $' + R2 + '$ : dans $'
             + nom_para + '$, le sommet opposé à $' + w + '$ est $' + R + '$.')

    def m_par(axe):
        return ('Attention aux parenthèses : $' + axe + '_' + w + ' = ' + axe + '_' + Z
                + ' - \\left( ' + axe + '_' + Y + ' - ' + axe + '_' + X + ' \\right)$.')

    blanks = []
    for axe in ('x', 'y'):
        errs = [erreur(EA(envers(axe)), m_env, 'Égalité de vecteurs à l\'envers')]
        if forme == 'origine':
            # l'erreur « envers » est aussi un sommet opposé faux : on ne double pas
            errs.append(erreur(EA(faux_oppose(axe)), m_opp, 'Mauvais sommet opposé'))
            errs.append(erreur(EA(var_(Z, axe) + '-' + var_(Y, axe) + '-' + var_(X, axe)),
                               m_par(axe), 'Parenthèses oubliées'))
        else:
            errs.append(erreur(EA(faux_oppose(axe)), m_opp, 'Mauvais sommet opposé'))
        blanks.append(case(EA(bon(axe)), errs))

    pts = ', '.join('$' + pt(l, aff(l, 'x'), aff(l, 'y')) + '$' for l in connus[:-1])
    pts += ' et $' + pt(connus[-1], aff(connus[-1], 'x'), aff(connus[-1], 'y')) + '$'
    stmt = (intro.replace('<PTS>', pts) + '\n\n' + question + '\n\n$$' + w
            + '(?\\,;\\,?)$$')

    ux_ = E(var_(Y, 'x') + '-' + var_(X, 'x'))
    uy_ = E(var_(Y, 'y') + '-' + var_(X, 'y'))
    ux_p = E(var_(Y, 'x') + '-' + var_(X, 'x'), par=True)
    uy_p = E(var_(Y, 'y') + '-' + var_(X, 'y'), par=True)
    if forme == 'origine':
        autre = vec(w + Z) + colonne('x_' + Z + '-x_' + w, 'y_' + Z + '-y_' + w)
        op = '-'
    else:
        autre = vec(Z + w) + colonne('x_' + w + '-x_' + Z, 'y_' + w + '-y_' + Z)
        op = '+'
    resol = ('$' + autre + '$ a les mêmes coordonnées, donc $x_' + w + '=x_' + Z + op + ux_p
             + '=' + aff(Z, 'x') + op + ux_p + '=' + E(bon('x')) + '$ et $y_' + w + '=y_' + Z + op
             + uy_p + '=' + aff(Z, 'y') + op + uy_p + '=' + E(bon('y')) + '$.')
    p1, p2 = sorted(PQ, key=lambda l: nom_para.index(l))
    steps = [
        '$' + nom_para + '$ est un parallélogramme si et seulement si $'
        + egalite_texte(eq, w, forme) + '$.',
        '$' + vec(X + Y) + colonne(aff(Y, 'x') + '-' + aff(X, 'x', True),
                                   aff(Y, 'y') + '-' + aff(X, 'y', True))
        + '$, soit $' + vec(X + Y) + colonne(ux_, uy_) + '$.',
        resol + ' D\'où $' + c1(pt(w, E(bon('x')), E(bon('y')))) + '$.',
        'Autre méthode : les diagonales $[' + p1 + p2 + ']$ et $[' + R + w + ']$ d\'un '
        'parallélogramme ont le même milieu $K$, avec $K\\left(\\dfrac{' + aff(p1, 'x') + '+'
        + aff(p2, 'x', True) + '}{2}\\,;\\,\\dfrac{' + aff(p1, 'y') + '+' + aff(p2, 'y', True)
        + '}{2}\\right)$. $' + w + '$ est le symétrique de $' + R + '$ par rapport à $K$ : $x_'
        + w + ' = 2x_K - x_' + R + '$ et $y_' + w + ' = 2y_K - y_' + R + '$, on retrouve $'
        + pt(w, E(bon('x')), E(bon('y'))) + '$.',
    ]
    variables, conditions = n1_vars(sc)
    v = variation(stmt, variables, blanks, steps, hint, conditions)
    v['_meta'] = {'sc': sc, 'lettres': lettres, 'eq': eq, 'forme': forme, 'w': w,
                  'R2': R2, 'P2': P2, 'm_env': m_env, 'm_opp': m_opp,
                  'm_par': (m_par('x'), m_par('y'))}
    return v


def egalite_texte(eq, w, forme):
    X, Y, Z = eq
    if forme == 'origine':
        return vec(X + Y) + ' = ' + vec(w + Z)
    return vec(X + Y) + ' = ' + vec(Z + w)


def n1_specs(vi, var_, base, ecritures=()):
    """Specs d'une variation : juste, écritures acceptées, chaque erreur prévue (abscisse et
    ordonnée), vérifiée distincte de la bonne réponse."""
    meta = var_['_meta']
    sc = meta['sc']
    P = n1_points(base)
    # le tirage de la spec est un tirage possible du générateur
    assert all(abs(c) <= 5 * sc for Q in P.values() for c in Q), base
    assert abs(base['ux'] * base['vy'] - base['uy'] * base['vx']) >= 4 * sc * sc, base
    assert 3 * sc <= abs(base['ux']) <= 5 * sc and 3 * sc <= abs(base['uy']) <= 5 * sc, base
    L = meta['lettres']

    def c(lettre, k):
        return P[L[lettre]][k]

    X, Y, Z = meta['eq']
    sg = -1 if meta['forme'] == 'origine' else 1
    bon = [c(Z, k) + sg * (c(Y, k) - c(X, k)) for k in (0, 1)]
    env = [c(Z, k) - sg * (c(Y, k) - c(X, k)) for k in (0, 1)]
    p0, p1_ = meta['P2']
    opp = [c(p0, k) + c(p1_, k) - c(meta['R2'], k) for k in (0, 1)]
    erreurs = [('égalité à l\'envers', env, (meta['m_env'], meta['m_env'])),
               ('mauvais sommet opposé', opp, (meta['m_opp'], meta['m_opp']))]
    if meta['forme'] == 'origine':
        par = [c(Z, k) - c(Y, k) - c(X, k) for k in (0, 1)]
        erreurs.append(('parenthèses oubliées', par, meta['m_par']))

    def f(n):
        from fractions import Fraction
        return fmt(Fraction(n, sc))

    w = meta['w']
    out = [spec('Juste : ' + w + '(' + f(bon[0]) + ' ; ' + f(bon[1]) + ')', vi, base, 'correct',
                [f(bon[0]), f(bon[1])])]
    for ecr in ecritures:
        out.append(spec('Juste, autre écriture : ' + ' ; '.join(ecr), vi, base, 'correct',
                        list(ecr)))
    for nom, vals, (mx, my) in erreurs:
        assert vals[0] != bon[0] and vals[1] != bon[1], (vi, nom, base)
        out.append(spec('Erreur : ' + nom + ' (abscisse)', vi, base, 'incorrect',
                        [f(vals[0]), f(bon[1])], mx))
        out.append(spec('Erreur : ' + nom + ' (ordonnée)', vi, base, 'incorrect',
                        [f(bon[0]), f(vals[1])], my))
    return out


def n1_base(ux, uy, vx, vy, ax, ay):
    return {'ux': ux, 'uy': uy, 'vx': vx, 'vy': vy, 'ax': ax, 'ay': ay}


ABCD = {'A': 'a', 'B': 'b', 'C': 'c', 'D': 'd'}
INTRO_N1 = REPERE + ', on considère les points <PTS>.'
HINT_ABCD = ('$ABCD$ est un parallélogramme si et seulement si $' + vec('AB') + ' = '
             + vec('DC') + '$ : écris cette égalité coordonnée par coordonnée.')

n1, n1s = [], []

# --- V0 : ABCD, coordonnées entières ; AB = DC, D = C − (B − A).
n1.append(n1_variation(
    1, 'ABCD', ABCD, ['A', 'B', 'C'], 'D', ('A', 'B', 'C'), 'origine', INTRO_N1,
    'Donne les coordonnées du point $D$ tel que $ABCD$ soit un parallélogramme.', HINT_ABCD))
n1s += n1_specs(0, n1[0], n1_base(3, -4, 2, 3, -2, 1))
n1s += n1_specs(0, n1[0], n1_base(-5, 3, -2, -4, 4, -1))

# --- V1 : ABCD, décimaux à un chiffre (dixièmes).
n1.append(n1_variation(
    10, 'ABCD', ABCD, ['A', 'B', 'C'], 'D', ('A', 'B', 'C'), 'origine', INTRO_N1,
    'Donne les coordonnées du point $D$ tel que $ABCD$ soit un parallélogramme.', HINT_ABCD))
n1s += n1_specs(1, n1[1], n1_base(37, -42, 15, 28, -23, 16),
                ecritures=[('-\\frac{4}{5}', '\\frac{22}{5}')])

# --- V2 : ABDC ; l'ordre des lettres change le sommet cherché. Construction : A = a, B = b,
# C (énoncé) = d, D (énoncé) = c ; AB = CD, D = C + (B − A).
ABDC = {'A': 'a', 'B': 'b', 'D': 'c', 'C': 'd'}
n1.append(n1_variation(
    1, 'ABDC', ABDC, ['A', 'B', 'C'], 'D', ('A', 'B', 'C'), 'extremite', INTRO_N1,
    'Donne les coordonnées du point $D$ tel que $ABDC$ soit un parallélogramme. Attention à '
    'l\'ordre des lettres.',
    '$ABDC$ est un parallélogramme si et seulement si $' + vec('AB') + ' = ' + vec('CD')
    + '$ : suis l\'ordre des lettres pour écrire l\'égalité.'))
n1s += n1_specs(2, n1[2], n1_base(4, 3, -1, -6, -3, 2))
n1s += n1_specs(2, n1[2], n1_base(-3, -5, 5, 2, -1, 3))

# --- V3 : chasse au trésor, TEGM. Construction : E = a, G = b, M = c, T = d ;
# TE = MG, T = E − (G − M).
TEGM = {'E': 'a', 'G': 'b', 'M': 'c', 'T': 'd'}
n1.append(n1_variation(
    1, 'TEGM', TEGM, ['M', 'G', 'E'], 'T', ('M', 'G', 'E'), 'origine',
    'Pour une chasse au trésor, on a tracé un repère $(O\\,;\\vec{i},\\vec{j})$ sur le plan '
    'd\'une ferme. La maison, la grange et l\'écurie sont aux points <PTS>.',
    'Le trésor est caché au point $T$ tel que $TEGM$ soit un parallélogramme. Donne les '
    'coordonnées de $T$.',
    '$TEGM$ est un parallélogramme si et seulement si $' + vec('MG') + ' = ' + vec('TE')
    + '$ : écris cette égalité coordonnée par coordonnée.'))
n1s += n1_specs(3, n1[3], n1_base(3, 4, -5, 2, 1, -5))

for v_ in n1:
    del v_['_meta']

ecrire('n1-quatrieme-sommet-parallelogramme', modele(
    'Quatrième sommet d\'un parallélogramme',
    'Calculer les coordonnées du quatrième sommet d\'un parallélogramme par l\'égalité de deux '
    'vecteurs (ou le milieu commun des diagonales) : entiers, décimaux, parallélogramme ABDC, '
    'chasse au trésor ; pièges : égalité de vecteurs à l\'envers, mauvais sommet opposé, '
    'parenthèses oubliées',
    1, 120, 'égalité de vecteurs', n1, n1s))


# =============================================================================================
# N2 — parallélogramme, trapèze ou ni l'un ni l'autre ? (colinéarité)
# =============================================================================================
# AB = u = 2w, AD = v = 2z ; C = A + u + v + s. gen : 0 parallélogramme, 1 trapèze (AB) ∥ (DC),
# 2 ni l'un ni l'autre, 3 trapèze (AD) ∥ (BC). Choix : 0, 1, 2 (gen 3 → 1).

CHOIX_N2 = ['$ABCD$ est un parallélogramme.', '$ABCD$ est un trapèze, mais pas un '
            'parallélogramme.', '$ABCD$ n\'est ni un parallélogramme, ni un trapèze.']
NI = [(1, 1), (1, -1), (-1, 1)]


def n2_vars(gen):
    vs = [var('w1', '-2..2'), var('w2', '-2..2'), var('z1', '-2..2'), var('z2', '-2..2')]
    vs += gen
    vs += [var('dl', '1|-1'), var('ni', '0..2'),
           var('ea', parmi('ni', [a for a, _ in NI])), var('eb', parmi('ni', [b for _, b in NI])),
           var('s1', parmi('gen', ['0', ev('dl*w1'), ev('ea*w1+eb*z1'), ev('dl*z1')])),
           var('s2', parmi('gen', ['0', ev('dl*w2'), ev('ea*w2+eb*z2'), ev('dl*z2')])),
           var('u1', 'eval:2*w1'), var('u2', 'eval:2*w2'),
           var('v1', 'eval:2*z1'), var('v2', 'eval:2*z2')]
    cx_, condx = cadre('ax', ['0', 'u1', 'v1', 'u1+v1+s1'], 5)
    cy_, condy = cadre('ay', ['0', 'u2', 'v2', 'u2+v2+s2'], 5)
    vs += cx_ + cy_
    vs += [var('bx', 'eval:ax+u1'), var('by', 'eval:ay+u2'),
           var('cx', 'eval:ax+u1+v1+s1'), var('cy', 'eval:ay+u2+v2+s2'),
           var('dx', 'eval:ax+v1'), var('dy', 'eval:ay+v2'),
           var('dc1', 'eval:u1+s1'), var('dc2', 'eval:u2+s2'),
           var('bc1', 'eval:v1+s1'), var('bc2', 'eval:v2+s2'),
           var('det1', 'eval:u1*(u2+s2)-u2*(u1+s1)'), var('det2', 'eval:v1*(v2+s2)-v2*(v1+s1)'),
           var('rep', parmi('gen', [0, 1, 2, 1]))]
    return vs, ['w1*z2-w2*z1 != 0', condx, condy]


def n2_points(b):
    gen, w1, w2, z1, z2 = b['gen'], b['w1'], b['w2'], b['z1'], b['z2']
    ea, eb = NI[b['ni']]
    s = [(0, 0), (b['dl'] * w1, b['dl'] * w2), (ea * w1 + eb * z1, ea * w2 + eb * z2),
         (b['dl'] * z1, b['dl'] * z2)][gen]
    ax, ay = b['ax'], b['ay']
    A = (ax, ay)
    B = (ax + 2 * w1, ay + 2 * w2)
    D = (ax + 2 * z1, ay + 2 * z2)
    C = (ax + 2 * w1 + 2 * z1 + s[0], ay + 2 * w2 + 2 * z2 + s[1])
    for P in (A, B, C, D):
        assert -5 <= P[0] <= 5 and -5 <= P[1] <= 5, b
    return {'a': A, 'b': B, 'c': C, 'd': D}


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(P, Q):
    return (P[0] - Q[0], P[1] - Q[1])


def n2_base(gen, w1, w2, z1, z2, dl, ni, ax, ay, extra=None):
    b = {'gen': gen, 'w1': w1, 'w2': w2, 'z1': z1, 'z2': z2, 'dl': dl, 'ni': ni, 'ax': ax,
         'ay': ay}
    P = n2_points(b)
    AB, DC, AD, BC = sub(P['b'], P['a']), sub(P['c'], P['d']), sub(P['d'], P['a']), sub(P['c'], P['b'])
    # le genre annoncé est bien celui de la figure
    para = AB == DC
    t1 = det(AB, DC) == 0
    t2 = det(AD, BC) == 0
    assert {0: para, 1: t1 and not para, 2: not t1 and not t2, 3: t2 and not para}[gen], b
    if extra:
        b.update(extra)
    return b, P


def n2_rep(gen):
    return [0, 1, 2, 1][gen]


PTS_N2 = ('$' + pt('A', '{{ax}}', '{{ay}}') + '$, $' + pt('B', '{{bx}}', '{{by}}') + '$, $'
          + pt('C', '{{cx}}', '{{cy}}') + '$ et $' + pt('D', '{{dx}}', '{{dy}}') + '$')
INTRO_N2 = REPERE_ON + ', on considère les points ' + PTS_N2 + '.'


def det_texte(nom1, nom2, x1, y1, x2, y2, res):
    return ('$\\det\\left(' + vec(nom1) + ',' + vec(nom2) + '\\right)={{' + x1 + '}}\\times{{'
            + y2 + ';()}}-{{' + y1 + ';()}}\\times{{' + x2 + ';()}}={{' + res + '}}$')


DETS_N2 = ('$' + vec('AB') + colonne('{{u1}}', '{{u2}}') + '$ et $' + vec('DC')
           + colonne('{{dc1}}', '{{dc2}}') + '$ : ' + det_texte('AB', 'DC', 'u1', 'u2', 'dc1', 'dc2',
                                                              'det1')
           + ' ; $' + vec('AD') + colonne('{{v1}}', '{{v2}}') + '$ et $' + vec('BC')
           + colonne('{{bc1}}', '{{bc2}}') + '$ : ' + det_texte('AD', 'BC', 'v1', 'v2', 'bc1', 'bc2',
                                                              'det2') + '.')
CONCL_N2 = parmi('gen', [
    'Un parallélogramme est aussi un trapèze : la réponse la plus précise est $'
    + c1('\\text{parallélogramme}') + '$.',
    '$\\det\\left(' + vec('AB') + ',' + vec('DC') + '\\right)=0$ : $(AB)\\parallel(DC)$. $ABCD$ '
    'a deux côtés opposés parallèles sans être un parallélogramme : c\'est un $'
    + c1('\\text{trapèze}') + '$.',
    'Aucun des deux déterminants n\'est nul : $ABCD$ n\'a pas deux côtés opposés parallèles, ce '
    'n\'est $' + c1('\\text{ni un parallélogramme, ni un trapèze}') + '$.',
    '$\\det\\left(' + vec('AD') + ',' + vec('BC') + '\\right)=0$ : $(AD)\\parallel(BC)$. $ABCD$ '
    'a deux côtés opposés parallèles sans être un parallélogramme : c\'est un $'
    + c1('\\text{trapèze}') + '$.'])
QUESTION_CHOIX_N2 = 'Quelle est la nature du quadrilatère $ABCD$ ?\n\n' + choix(CHOIX_N2)

n2, n2s = [], []
GEN3 = [var('gen', '0..2')]

# --- V0 : milieux des diagonales, puis le choix.
variables, conditions = n2_vars(GEN3)
n2.append(variation(
    INTRO_N2 + '\n\n**1.** Calcule les coordonnées du milieu $I$ de la diagonale $[AC]$ et du '
    'milieu $J$ de la diagonale $[BD]$.\n\n$I(?\\,;\\,?)$ et $J(?\\,;\\,?)$\n\n**2.** '
    + QUESTION_CHOIX_N2,
    variables, milieu_cases('a', 'c') + milieu_cases('b', 'd') + [case('{{rep}}')],
    [milieu_texte('I', 'a', 'c', 'A', 'C') + ' ; ' + milieu_texte('J', 'b', 'd', 'B', 'D') + '.',
     si('gen==0', '$I$ et $J$ sont confondus : les diagonales de $ABCD$ ont le même milieu, '
        'donc $ABCD$ est un parallélogramme.',
        '$I$ et $J$ sont distincts : les diagonales n\'ont pas le même milieu, $ABCD$ n\'est '
        'pas un parallélogramme. A-t-il deux côtés opposés parallèles ? ' + DETS_N2),
     CONCL_N2],
    'Un quadrilatère est un parallélogramme si et seulement si ses diagonales ont le même '
    'milieu. Sinon, cherche deux côtés opposés parallèles (vecteurs colinéaires).',
    conditions))


def n2_specs_v0(b, P):
    out = []
    I = ((P['a'][0] + P['c'][0]) / 2, (P['a'][1] + P['c'][1]) / 2)
    J = ((P['b'][0] + P['d'][0]) / 2, (P['b'][1] + P['d'][1]) / 2)
    juste = [fmt_f(I[0]), fmt_f(I[1]), fmt_f(J[0]), fmt_f(J[1]), str(n2_rep(b['gen']))]
    out.append(spec('V0 genre ' + str(b['gen']) + ' : juste', 0, b, 'correct', juste))
    # demi-différence sur x_I, somme non divisée sur y_J
    dd = fmt_f((P['c'][0] - P['a'][0]) / 2)
    if dd != juste[0]:
        out.append(spec('Erreur : demi-différence (x_I)', 0, b, 'incorrect',
                        [dd] + juste[1:], M_DEMI_DIFF))
    sm = fmt_f(P['b'][1] + P['d'][1])
    if sm != juste[3]:
        out.append(spec('Erreur : somme non divisée par 2 (y_J)', 0, b, 'incorrect',
                        juste[:3] + [sm, juste[4]], M_SOMME_MILIEU))
    for faux in range(3):
        if faux != n2_rep(b['gen']):
            out.append(spec('Erreur : choix ' + str(faux), 0, b, 'incorrect',
                            juste[:4] + [str(faux)]))
    return out


def fmt_f(x):
    from fractions import Fraction
    return fmt(Fraction(x).limit_denominator(100))


# Tirages des specs : un par genre (vérifiés par n2_base)
B_PARA = n2_base(0, 1, 2, 2, -1, 1, 0, -2, -3)
B_TRAP = n2_base(1, 1, -1, 1, 2, 1, 0, -3, 0)
B_NI = n2_base(2, 2, 0, 1, 2, 1, 1, -4, -3)
B_TRAP2 = n2_base(3, -1, 2, 2, 1, -1, 0, 1, -5)
B_NI2 = n2_base(2, 1, 1, -2, 1, 1, 2, 2, -4)
for b, P in (B_PARA, B_TRAP, B_NI):
    n2s += n2_specs_v0(b, P)
n2s.append(spec('V0 : écriture fractionnaire acceptée', 0, B_TRAP[0], 'correct',
                [fmt_f((B_TRAP[1]['a'][0] + B_TRAP[1]['c'][0]) / 2),
                 '\\frac{' + str(B_TRAP[1]['a'][1] + B_TRAP[1]['c'][1]) + '}{2}',
                 fmt_f((B_TRAP[1]['b'][0] + B_TRAP[1]['d'][0]) / 2),
                 fmt_f((B_TRAP[1]['b'][1] + B_TRAP[1]['d'][1]) / 2), '1']))

# --- V1 : vecteurs AB et DC, puis le choix.
variables, conditions = n2_vars(GEN3)


def vec_cases(p, q, nom):
    out = []
    for axe in ('x', 'y'):
        out.append(case(ev(q + axe + '-' + p + axe), [
            erreur(ev(p + axe + '-' + q + axe), m_vec_envers(nom), 'Vecteur à l\'envers'),
            erreur(ev(p + axe + '+' + q + axe), M_VEC_SOMME, 'Somme au lieu de différence')]))
    return out


n2.append(variation(
    INTRO_N2 + '\n\n**1.** Calcule les coordonnées des vecteurs $' + vec('AB') + '$ et $'
    + vec('DC') + '$.\n\n$' + vec('AB') + '\\begin{pmatrix}?\\\\?\\end{pmatrix}$ et $'
    + vec('DC') + '\\begin{pmatrix}?\\\\?\\end{pmatrix}$\n\n**2.** ' + QUESTION_CHOIX_N2,
    variables, vec_cases('a', 'b', 'AB') + vec_cases('d', 'c', 'DC') + [case('{{rep}}')],
    ['$' + vec('AB') + colonne('{{bx}}-{{ax;()}}', '{{by}}-{{ay;()}}') + '$, soit $' + vec('AB')
     + colonne('{{u1}}', '{{u2}}') + '$ ; $' + vec('DC') + colonne('{{cx}}-{{dx;()}}',
                                                                   '{{cy}}-{{dy;()}}')
     + '$, soit $' + vec('DC') + colonne('{{dc1}}', '{{dc2}}') + '$.',
     si('gen==0', '$' + vec('AB') + ' = ' + vec('DC') + '$ : $ABCD$ est un parallélogramme.',
        '$' + vec('AB') + ' \\neq ' + vec('DC') + '$ : $ABCD$ n\'est pas un parallélogramme. '
        'A-t-il deux côtés opposés parallèles ? ' + DETS_N2),
     CONCL_N2],
    '$ABCD$ est un parallélogramme si et seulement si $' + vec('AB') + ' = ' + vec('DC')
    + '$. Deux côtés opposés sont parallèles quand leurs vecteurs sont colinéaires.',
    conditions))


def n2_specs_v1(b, P):
    AB, DC = sub(P['b'], P['a']), sub(P['c'], P['d'])
    juste = [str(AB[0]), str(AB[1]), str(DC[0]), str(DC[1]), str(n2_rep(b['gen']))]
    out = [spec('V1 genre ' + str(b['gen']) + ' : juste', 1, b, 'correct', juste)]
    if AB[0] != 0:
        out.append(spec('Erreur : BA au lieu de AB (abscisse)', 1, b, 'incorrect',
                        [str(-AB[0])] + juste[1:], m_vec_envers('AB')))
    if DC[1] != 0:
        out.append(spec('Erreur : CD au lieu de DC (ordonnée)', 1, b, 'incorrect',
                        juste[:3] + [str(-DC[1]), juste[4]], m_vec_envers('DC')))
    s = P['a'][1] + P['b'][1]
    if s != AB[1]:
        out.append(spec('Erreur : somme au lieu de différence', 1, b, 'incorrect',
                        [juste[0], str(s)] + juste[2:], M_VEC_SOMME))
    for faux in range(3):
        if faux != n2_rep(b['gen']):
            out.append(spec('Erreur : choix ' + str(faux), 1, b, 'incorrect',
                            juste[:4] + [str(faux)]))
    return out


for b, P in (B_PARA, B_TRAP, B_NI2):
    n2s += n2_specs_v1(b, P)

# --- V2 : trapèze ou ni l'un ni l'autre (parallélogramme écarté), déterminants.
# tr : 0 trapèze, 1 ni l'un ni l'autre (à égalité) ; cote : (AB) ∥ (DC) ou (AD) ∥ (BC).
GEN_V2 = [var('tr', '0..1'), var('cote', '0..1'),
          var('gen', '{{if:tr==1|2|{{if:cote==0|1|3}}}}')]
variables, conditions = n2_vars(GEN_V2)


def det_cases(x1, y1, x2, y2, nom1, nom2):
    m_ordre = ('Tu as fait les produits en croix dans l\'autre ordre : pour $' + vec(nom1)
               + colonne('x', 'y') + '$ et $' + vec(nom2) + colonne('x\'', 'y\'')
               + '$, le déterminant vaut $xy\' - yx\'$.')
    return case(ev(x1 + '*' + y2 + '-' + y1 + '*' + x2), [
        erreur(ev(y1 + '*' + x2 + '-' + x1 + '*' + y2), m_ordre, 'Produits en croix inversés'),
        erreur(ev(x1 + '*' + y2 + '+' + y1 + '*' + x2), M_DET_SOMME, 'Somme au lieu de différence')
    ]), m_ordre


M_DET_SOMME = 'Le déterminant est une différence de produits en croix, pas une somme.'
CASE_DET1, M_ORDRE1 = det_cases('u1', 'u2', 'dc1', 'dc2', 'AB', 'DC')
CASE_DET2, M_ORDRE2 = det_cases('v1', 'v2', 'bc1', 'bc2', 'AD', 'BC')
n2.append(variation(
    INTRO_N2 + '\n\n**1.** Calcule les déterminants suivants.\n\n$\\det\\left(' + vec('AB') + ','
    + vec('DC') + '\\right)=?$ et $\\det\\left(' + vec('AD') + ',' + vec('BC') + '\\right)=?$\n\n'
    '**2.** ' + QUESTION_CHOIX_N2,
    variables, [CASE_DET1, CASE_DET2, case('{{rep}}')],
    [DETS_N2,
     'Dans un parallélogramme, les côtés opposés sont parallèles deux à deux : les deux '
     'déterminants seraient nuls. Ce n\'est pas le cas, donc $ABCD$ n\'est pas un '
     'parallélogramme.',
     CONCL_N2],
    'Deux vecteurs sont colinéaires si et seulement si leur déterminant est nul. Un trapèze a '
    'deux côtés opposés parallèles.',
    conditions))


def n2_specs_v2(b, P):
    AB, DC, AD, BC = sub(P['b'], P['a']), sub(P['c'], P['d']), sub(P['d'], P['a']), sub(P['c'], P['b'])
    d1, d2 = det(AB, DC), det(AD, BC)
    juste = [str(d1), str(d2), str(n2_rep(b['gen']))]
    out = [spec('V2 genre ' + str(b['gen']) + ' : juste', 2, b, 'correct', juste)]
    if d1 != 0:
        out.append(spec('Erreur : produits en croix inversés (1er)', 2, b, 'incorrect',
                        [str(-d1), juste[1], juste[2]], M_ORDRE1))
    if d2 != 0:
        out.append(spec('Erreur : produits en croix inversés (2e)', 2, b, 'incorrect',
                        [juste[0], str(-d2), juste[2]], M_ORDRE2))
    sm = AB[0] * DC[1] + AB[1] * DC[0]
    if sm != d1:
        out.append(spec('Erreur : somme des produits en croix', 2, b, 'incorrect',
                        [str(sm), juste[1], juste[2]], M_DET_SOMME))
    for faux in range(3):
        if faux != n2_rep(b['gen']):
            out.append(spec('Erreur : choix ' + str(faux), 2, b, 'incorrect',
                            juste[:2] + [str(faux)]))
    return out


def avec_v2(bp):
    b, P = bp
    g = b['gen']
    b = dict(b)
    b.update({'tr': 1 if g == 2 else 0, 'cote': 1 if g == 3 else 0})
    return b, P


for bp in (B_TRAP, B_NI, B_TRAP2):
    n2s += n2_specs_v2(*avec_v2(bp))

ecrire('n2-quadrilatere-nature-repere', modele(
    'Parallélogramme, trapèze ou ni l\'un ni l\'autre ?',
    'Dans un repère orthonormé, reconnaître si un quadrilatère est un parallélogramme, un '
    'trapèze ou ni l\'un ni l\'autre, la preuve d\'abord en cases : milieux des diagonales, '
    'vecteurs AB et DC, ou déterminants ; pièges : milieu par une différence, vecteur à '
    'l\'envers (CD pour DC), produits en croix inversés',
    2, 240, 'colinéarité', n2, n2s))


# =============================================================================================
# N3 — nature d'un triangle ou d'un parallélogramme (norme)
# =============================================================================================
# AB = u, AC (triangle) ou AD (parallélogramme ABCD, C = A + u + v) = v.
# gen 0 : rectangle en A / rectangle ; 1 : isocèle en A / losange ; 2 : les deux / carré ;
# 3 : aucun / parallélogramme quelconque.

LOS = [(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)]


def n3_vars(para):
    R1 = parmi('ta', ['{{u2}}', ev('-u2'), '{{u1}}', ev('-u1')])
    R2 = parmi('ta', ['{{u1}}', ev('-u1'), ev('-u2'), '{{u2}}'])
    vs = [var('gen', '0..3'), var('w1', '-2..2'), var('w2', '-2..2'), var('kk', '1..2'),
          var('mm', '1..2'), var('sg', '1|-1'), var('ep', '1|-1'), var('li', '0..5'),
          var('sl1', '1|-1'), var('sl2', '1|-1'), var('ta', '0..3'),
          var('pp', parmi('li', [p for p, _ in LOS])), var('qq', parmi('li', [q for _, q in LOS])),
          var('u1', parmi('gen', [ev('kk*w1'), ev('sl1*pp'), ev('kk*w1'), ev('kk*w1')])),
          var('u2', parmi('gen', [ev('kk*w2'), ev('sl2*qq'), ev('kk*w2'), ev('kk*w2')])),
          var('v1', parmi('gen', [ev('sg*(3-kk)*(-w2)'), R1, ev('sg*kk*(-w2)'),
                                  ev('sg*mm*(-w2)+ep*w1')])),
          var('v2', parmi('gen', [ev('sg*(3-kk)*w1'), R2, ev('sg*kk*w1'), ev('sg*mm*w1+ep*w2')])),
          var('frect', parmi('gen', [1, 0, 1, 0])), var('fiso', parmi('gen', [0, 1, 1, 0]))]
    if para:
        cx_, condx = cadre('ax', ['0', 'u1', 'v1', 'u1+v1'], 5)
        cy_, condy = cadre('ay', ['0', 'u2', 'v2', 'u2+v2'], 5)
        vs += cx_ + cy_ + [
            var('bx', 'eval:ax+u1'), var('by', 'eval:ay+u2'),
            var('cx', 'eval:ax+u1+v1'), var('cy', 'eval:ay+u2+v2'),
            var('dx', 'eval:ax+v1'), var('dy', 'eval:ay+v2'),
            var('ab2', 'eval:u1^2+u2^2'), var('ad2', 'eval:v1^2+v2^2'),
            var('ac2', 'eval:(u1+v1)^2+(u2+v2)^2'), var('bd2', 'eval:(v1-u1)^2+(v2-u2)^2'),
            var('rep', parmi('gen', ['1', '0', '0;1;2', '3']))]
    else:
        cx_, condx = cadre('ax', ['0', 'u1', 'v1'], 5)
        cy_, condy = cadre('ay', ['0', 'u2', 'v2'], 5)
        vs += cx_ + cy_ + [
            var('bx', 'eval:ax+u1'), var('by', 'eval:ay+u2'),
            var('cx', 'eval:ax+v1'), var('cy', 'eval:ay+v2'),
            var('ab2', 'eval:u1^2+u2^2'), var('ac2', 'eval:v1^2+v2^2'),
            var('bc2', 'eval:(v1-u1)^2+(v2-u2)^2')]
    return vs, ['w1*w1+w2*w2 != 0', condx, condy]


def n3_uv(b):
    gen, w1, w2, kk, mm, sg, ep = (b[k] for k in ('gen', 'w1', 'w2', 'kk', 'mm', 'sg', 'ep'))
    if gen == 1:
        p, q = LOS[b['li']]
        u = (b['sl1'] * p, b['sl2'] * q)
        v = [(u[1], u[0]), (-u[1], -u[0]), (u[0], -u[1]), (-u[0], u[1])][b['ta']]
    else:
        u = (kk * w1, kk * w2)
        v = {0: (sg * (3 - kk) * -w2, sg * (3 - kk) * w1), 2: (sg * kk * -w2, sg * kk * w1),
             3: (sg * mm * -w2 + ep * w1, sg * mm * w1 + ep * w2)}[gen]
    # invariants du genre
    dot = u[0] * v[0] + u[1] * v[1]
    n_u, n_v = u[0] ** 2 + u[1] ** 2, v[0] ** 2 + v[1] ** 2
    assert det(u, v) != 0
    assert (dot == 0) == (gen in (0, 2)) and (n_u == n_v) == (gen in (1, 2)), b
    return u, v


def n3_base(gen, ax, ay, w1=1, w2=2, kk=1, mm=1, sg=1, ep=1, li=0, sl1=1, sl2=1, ta=0):
    return {'gen': gen, 'w1': w1, 'w2': w2, 'kk': kk, 'mm': mm, 'sg': sg, 'ep': ep, 'li': li,
            'sl1': sl1, 'sl2': sl2, 'ta': ta, 'ax': ax, 'ay': ay}


def n3_points(b, para):
    u, v = n3_uv(b)
    A = (b['ax'], b['ay'])
    B = (A[0] + u[0], A[1] + u[1])
    if para:
        P = {'a': A, 'b': B, 'c': (B[0] + v[0], B[1] + v[1]), 'd': (A[0] + v[0], A[1] + v[1])}
    else:
        P = {'a': A, 'b': B, 'c': (A[0] + v[0], A[1] + v[1])}
    for Q in P.values():
        assert -5 <= Q[0] <= 5 and -5 <= Q[1] <= 5, b
    return P


def carre_specs(vi, b, P, cases_, juste, idx, p, q):
    """Specs des trois erreurs prévues sur la case numéro idx (longueur pq²)."""
    j, e1, e2, e3 = carre_erreurs(P[p], P[q])
    out = []
    vus = []  # deux erreurs de même valeur : seul le premier message est rendu
    for nom, val, msg in (('écarts non élevés au carré', e1, M_PAS_CARRE),
                          ('carré de la somme des écarts', e2, M_CARRE_SOMME),
                          ('sommes au lieu de différences', e3, M_SOMMES)):
        if val != j and val not in vus:
            vus.append(val)
            rep = list(juste)
            rep[idx] = str(val)
            out.append(spec('Erreur : ' + nom + ' (' + (p + q).upper() + '²)', vi, b,
                            'incorrect', rep, msg))
    return out


n3, n3s = [], []
PTS3 = ('$' + pt('A', '{{ax}}', '{{ay}}') + '$, $' + pt('B', '{{bx}}', '{{by}}') + '$ et $'
        + pt('C', '{{cx}}', '{{cy}}') + '$')
PTS4 = ('$' + pt('A', '{{ax}}', '{{ay}}') + '$, $' + pt('B', '{{bx}}', '{{by}}') + '$, $'
        + pt('C', '{{cx}}', '{{cy}}') + '$ et $' + pt('D', '{{dx}}', '{{dy}}') + '$')
RAPPEL = ('En repère orthonormé, $AB^2=\\left(x_B-x_A\\right)^2+\\left(y_B-y_A\\right)^2$ (on '
          'compare les carrés des longueurs : pas de racine à calculer).')

# --- V0 : triangle ABC.
variables, conditions = n3_vars(False)
CHOIX_TRI = ['Le triangle $ABC$ est rectangle en $A$, mais pas isocèle en $A$.',
             'Le triangle $ABC$ est isocèle en $A$, mais pas rectangle en $A$.',
             'Le triangle $ABC$ est rectangle et isocèle en $A$.',
             'Le triangle $ABC$ n\'est ni rectangle en $A$, ni isocèle en $A$.']
n3.append(variation(
    REPERE_ON + ', on considère les points ' + PTS3 + '.\n\n**1.** Calcule les carrés des '
    'longueurs $AB^2$, $AC^2$ et $BC^2$.\n\n$AB^2=?$, $AC^2=?$ et $BC^2=?$\n\n**2.** Que '
    'peut-on dire du triangle $ABC$ ?\n\n' + choix(CHOIX_TRI),
    variables, [carre_case('a', 'b'), carre_case('a', 'c'), carre_case('b', 'c'),
                case('{{gen}}')],
    [RAPPEL + ' ' + carre_texte('AB', 'a', 'b') + ' ; ' + carre_texte('AC', 'a', 'c') + ' ; '
     + carre_texte('BC', 'b', 'c') + '.',
     si('fiso==1', '$AB^2=AC^2$, donc $AB=AC$ : le triangle est isocèle en $A$.',
        '$AB^2\\neq AC^2$, donc $AB\\neq AC$ : le triangle n\'est pas isocèle en $A$.'),
     '$AB^2+AC^2={{ab2}}+{{ac2}}=' + ev('ab2+ac2') + '$ et $BC^2={{bc2}}$. '
     + si('frect==1', 'Ils sont égaux : d\'après la réciproque du théorème de Pythagore, le '
          'triangle est rectangle en $A$.',
          'Ils sont différents : d\'après le théorème de Pythagore, le triangle n\'est pas '
          'rectangle en $A$.'),
     'Conclusion : ' + parmi('gen', [
         '$ABC$ est $' + c1('\\text{rectangle en }A') + '$, mais pas isocèle en $A$.',
         '$ABC$ est $' + c1('\\text{isocèle en }A') + '$, mais pas rectangle en $A$.',
         '$ABC$ est $' + c1('\\text{rectangle et isocèle en }A') + '$.',
         '$ABC$ n\'est $' + c1('\\text{ni rectangle en }A\\text{, ni isocèle en }A') + '$.'])],
    'Compare $AB^2$ et $AC^2$ pour savoir si le triangle est isocèle en $A$. Pour l\'angle droit '
    'en $A$, pense à la réciproque du théorème de Pythagore.',
    conditions))

TRI = [n3_base(0, -2, -1, w1=2, w2=1, kk=1, sg=1),
       n3_base(1, 1, -3, li=2, sl1=-1, sl2=1, ta=0),
       n3_base(2, 0, -2, w1=1, w2=2, kk=2, sg=-1),
       n3_base(3, -3, 0, w1=2, w2=-1, kk=1, mm=2, sg=1, ep=-1)]
for b in TRI:
    P = n3_points(b, False)
    juste = [str(carre_erreurs(P['a'], P['b'])[0]), str(carre_erreurs(P['a'], P['c'])[0]),
             str(carre_erreurs(P['b'], P['c'])[0]), str(b['gen'])]
    n3s.append(spec('V0 genre ' + str(b['gen']) + ' : juste', 0, b, 'correct', juste))
    for faux in range(4):
        if faux != b['gen']:
            n3s.append(spec('V0 genre ' + str(b['gen']) + ', choix ' + str(faux), 0, b,
                            'incorrect', juste[:3] + [str(faux)]))
    if b['gen'] in (0, 3):
        n3s += carre_specs(0, b, P, None, juste, 0, 'a', 'b')
        n3s += carre_specs(0, b, P, None, juste, 2, 'b', 'c')
    else:
        n3s += carre_specs(0, b, P, None, juste, 1, 'a', 'c')

# --- V1 : parallélogramme ABCD donné ; diagonales et deux côtés consécutifs, choix multiple.
CHOIX_PARA = ['$ABCD$ est un losange.', '$ABCD$ est un rectangle.', '$ABCD$ est un carré.',
              'Aucun des trois.']
CONCL_PARA = 'Conclusion : ' + parmi('gen', [
    '$ABCD$ est un $' + c1('\\text{rectangle}') + '$, pas un losange, donc pas un carré.',
    '$ABCD$ est un $' + c1('\\text{losange}') + '$, pas un rectangle, donc pas un carré.',
    '$ABCD$ est à la fois un losange et un rectangle : c\'est un $' + c1('\\text{carré}')
    + '$. On coche les trois réponses : losange, rectangle et carré.',
    '$ABCD$ n\'est ni un losange, ni un rectangle (donc pas un carré) : $'
    + c1('\\text{aucun des trois}') + '$.'])
LOSANGE = si('fiso==1', '$AB^2=AD^2$ : deux côtés consécutifs ont la même longueur, le '
             'parallélogramme $ABCD$ est un losange.',
             '$AB^2\\neq AD^2$ : deux côtés consécutifs n\'ont pas la même longueur, $ABCD$ '
             'n\'est pas un losange.')
variables, conditions = n3_vars(True)
n3.append(variation(
    REPERE_ON + ', on considère le parallélogramme $ABCD$ avec ' + PTS4 + '.\n\n**1.** Calcule '
    'les carrés des longueurs des diagonales, $AC^2$ et $BD^2$, puis ceux de deux côtés '
    'consécutifs, $AB^2$ et $AD^2$.\n\n$AC^2=?$, $BD^2=?$, $AB^2=?$ et $AD^2=?$\n\n**2.** Coche '
    'toutes les bonnes réponses.\n\n' + choix(CHOIX_PARA, plusieurs=True),
    variables, [carre_case('a', 'c'), carre_case('b', 'd'), carre_case('a', 'b'),
                carre_case('a', 'd'), case('{{rep}}')],
    [RAPPEL + ' ' + carre_texte('AC', 'a', 'c') + ' ; ' + carre_texte('BD', 'b', 'd') + ' ; '
     + carre_texte('AB', 'a', 'b') + ' ; ' + carre_texte('AD', 'a', 'd') + '.',
     si('frect==1', '$AC^2=BD^2$ : les diagonales ont la même longueur, le parallélogramme '
        '$ABCD$ est un rectangle.',
        '$AC^2\\neq BD^2$ : les diagonales n\'ont pas la même longueur, $ABCD$ n\'est pas un '
        'rectangle.'),
     LOSANGE, CONCL_PARA],
    'Un parallélogramme dont les diagonales ont la même longueur est un rectangle ; un '
    'parallélogramme qui a deux côtés consécutifs de même longueur est un losange.',
    conditions))

PARA = [n3_base(0, -3, -2, w1=2, w2=1, kk=1, sg=1),
        n3_base(1, -2, -1, li=4, sl1=1, sl2=1, ta=2),
        n3_base(2, 1, -3, w1=1, w2=2, kk=1, sg=-1),
        n3_base(3, -1, -4, w1=2, w2=0, kk=2, mm=1, sg=1, ep=1)]
REP_PARA = ['1', '0', '0;1;2', '3']
for b in PARA:
    P = n3_points(b, True)
    juste = [str(carre_erreurs(P['a'], P['c'])[0]), str(carre_erreurs(P['b'], P['d'])[0]),
             str(carre_erreurs(P['a'], P['b'])[0]), str(carre_erreurs(P['a'], P['d'])[0]),
             REP_PARA[b['gen']]]
    g = b['gen']
    n3s.append(spec('V1 genre ' + str(g) + ' : juste', 1, b, 'correct', juste))
    if g == 2:
        n3s.append(spec('V1 carré : ordre de coche différent', 1, b, 'correct',
                        juste[:4] + ['2;0;1']))
        n3s.append(spec('V1 carré coché seul (losange et rectangle oubliés)', 1, b,
                        'unoptimal_form', juste[:4] + ['2']))
        n3s.append(spec('V1 carré : losange et rectangle sans carré', 1, b, 'unoptimal_form',
                        juste[:4] + ['0;1']))
        n3s.append(spec('V1 carré : aucun des trois', 1, b, 'incorrect', juste[:4] + ['3']))
    elif g == 1:
        n3s.append(spec('V1 losange : carré coché à tort', 1, b, 'incorrect',
                        juste[:4] + ['0;2']))
        n3s.append(spec('V1 losange : rectangle', 1, b, 'incorrect', juste[:4] + ['1']))
    elif g == 0:
        n3s.append(spec('V1 rectangle : losange', 1, b, 'incorrect', juste[:4] + ['0']))
        n3s.append(spec('V1 rectangle : carré coché à tort', 1, b, 'incorrect',
                        juste[:4] + ['1;2']))
    else:
        n3s.append(spec('V1 quelconque : rectangle', 1, b, 'incorrect', juste[:4] + ['1']))
    n3s += carre_specs(1, b, P, None, juste, [0, 1, 2, 3][g], *[('a', 'c'), ('b', 'd'),
                                                              ('a', 'b'), ('a', 'd')][g])

# --- V2 : quadrilatère donné ; milieu commun des diagonales, puis AB², AD², BD² et le choix.
variables, conditions = n3_vars(True)
n3.append(variation(
    REPERE_ON + ', on considère les points ' + PTS4 + '.\n\n**1.** Calcule les coordonnées du '
    'milieu $I$ de $[AC]$ et du milieu $J$ de $[BD]$.\n\n$I(?\\,;\\,?)$ et $J(?\\,;\\,?)$\n\n'
    '**2.** Calcule $AB^2$, $AD^2$ et $BD^2$.\n\n$AB^2=?$, $AD^2=?$ et $BD^2=?$\n\n**3.** Le '
    'quadrilatère $ABCD$ est un parallélogramme. Coche toutes les bonnes réponses.\n\n'
    + choix(CHOIX_PARA, plusieurs=True),
    variables, milieu_cases('a', 'c') + milieu_cases('b', 'd')
    + [carre_case('a', 'b'), carre_case('a', 'd'), carre_case('b', 'd'), case('{{rep}}')],
    [milieu_texte('I', 'a', 'c', 'A', 'C') + ' ; ' + milieu_texte('J', 'b', 'd', 'B', 'D')
     + '. $I$ et $J$ sont confondus : les diagonales ont le même milieu, $ABCD$ est un '
     'parallélogramme.',
     RAPPEL + ' ' + carre_texte('AB', 'a', 'b') + ' ; ' + carre_texte('AD', 'a', 'd') + ' ; '
     + carre_texte('BD', 'b', 'd') + '.',
     LOSANGE,
     '$AB^2+AD^2={{ab2}}+{{ad2}}=' + ev('ab2+ad2') + '$ et $BD^2={{bd2}}$. '
     + si('frect==1', 'Ils sont égaux : d\'après la réciproque du théorème de Pythagore, '
          '$\\widehat{BAD}$ est droit. Un parallélogramme qui a un angle droit est un rectangle.',
          'Ils sont différents : $\\widehat{BAD}$ n\'est pas droit, le parallélogramme $ABCD$ '
          'n\'est pas un rectangle.'),
     CONCL_PARA],
    'Un quadrilatère dont les diagonales ont le même milieu est un parallélogramme. Compare '
    'ensuite $AB^2$ et $AD^2$, puis $AB^2+AD^2$ et $BD^2$.',
    conditions))
n3[2]['statement'] = n3[2]['statement'].replace(
    '**3.** Le quadrilatère $ABCD$ est un parallélogramme. Coche',
    '**3.** Que peut-on dire du parallélogramme $ABCD$ ? Coche')

PARA2 = [n3_base(0, -1, -3, w1=-1, w2=2, kk=2, sg=1),
         n3_base(1, -3, 0, li=1, sl1=1, sl2=-1, ta=3),
         n3_base(2, -2, -1, w1=2, w2=1, kk=1, sg=1),
         n3_base(3, 0, 3, w1=1, w2=-1, kk=2, mm=2, sg=-1, ep=1)]
for b in PARA2:
    P = n3_points(b, True)
    I = ((P['a'][0] + P['c'][0]) / 2, (P['a'][1] + P['c'][1]) / 2)
    J = ((P['b'][0] + P['d'][0]) / 2, (P['b'][1] + P['d'][1]) / 2)
    juste = [fmt_f(I[0]), fmt_f(I[1]), fmt_f(J[0]), fmt_f(J[1]),
             str(carre_erreurs(P['a'], P['b'])[0]), str(carre_erreurs(P['a'], P['d'])[0]),
             str(carre_erreurs(P['b'], P['d'])[0]), REP_PARA[b['gen']]]
    g = b['gen']
    n3s.append(spec('V2 genre ' + str(g) + ' : juste', 2, b, 'correct', juste))
    if g == 2:
        n3s.append(spec('V2 carré coché seul', 2, b, 'unoptimal_form', juste[:7] + ['2']))
    else:
        n3s.append(spec('V2 genre ' + str(g) + ' : carré coché', 2, b, 'incorrect',
                        juste[:7] + ['2']))
    dd = fmt_f((P['c'][0] - P['a'][0]) / 2)
    if dd != juste[0]:
        n3s.append(spec('V2 : demi-différence (x_I)', 2, b, 'incorrect', [dd] + juste[1:],
                        M_DEMI_DIFF))
    sm = fmt_f(P['b'][1] + P['d'][1])
    if sm != juste[3]:
        n3s.append(spec('V2 : somme non divisée (y_J)', 2, b, 'incorrect',
                        juste[:3] + [sm] + juste[4:], M_SOMME_MILIEU))
    n3s += carre_specs(2, b, P, None, juste, [4, 5, 6, 4][g], *[('a', 'b'), ('a', 'd'),
                                                              ('b', 'd'), ('a', 'b')][g])

ecrire('n3-nature-triangle-parallelogramme', modele(
    'Nature d\'un triangle ou d\'un parallélogramme',
    'Dans un repère orthonormé, calculer des carrés de longueurs pour dire si un triangle est '
    'rectangle ou isocèle en A, ou si un parallélogramme est un losange, un rectangle ou un '
    'carré (plusieurs réponses : un carré est aussi losange et rectangle) ; pièges : écarts non '
    'élevés au carré, carré de la somme des écarts, carré coché seul',
    3, 300, 'norme', n3, n3s))
