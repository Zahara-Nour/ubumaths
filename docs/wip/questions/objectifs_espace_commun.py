"""Briques communes aux scripts `objectifs-tspe-espace-<groupe>.py` (vecteurs de l'espace, Tle spé).

Tout est calculé à partir des coordonnées dans la base (AB, AD, AE) du cube, ou (AB, AC, AD) du tétraèdre :
réponses, chemins de Chasles des corrections, messages des mauvaises réponses. Une situation = une variation.
"""
import re
from collections import deque
from fractions import Fraction as F

from objectifs_suites_commun import case, choix, err, variation as _variation

SOMMETS = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 0), 'D': (0, 1, 0), 'E': (0, 0, 1), 'F': (1, 0, 1), 'G': (1, 1, 1), 'H': (0, 1, 1)}
BASE = ('AB', 'AD', 'AE')
COULEUR = '\\textcolor{{{color:primary.0}}}{ %s }'
CUBE, PAVE = ('cube', 'cube 4'), ('pavé droit', 'pave 5 3 2')
TETRA = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (0, 1, 0), 'D': (0, 0, 1)}
BASE_T = ('AB', 'AC', 'AD')


def variation(enonce, variables, cases, etapes, hint, conditions=None):
    """Espace insécable devant « : » et « ; » : sur téléphone, le signe passait seul à la ligne."""
    def lier(t):
        return re.sub(r' (?=[:;](\s|$))', '\u00a0', t)
    return _variation(lier(enonce), variables, cases, [lier(x) for x in etapes], lier(hint), conditions)


# Calculs

def plus(p, v, k=1):
    return tuple(F(a) + F(k) * F(b) for a, b in zip(p, v))


def moins(q, p):
    return plus(q, p, -1)


def nul(v):
    return all(x == 0 for x in v)


def colineaires(u, v):
    return all(u[i] * v[j] == u[j] * v[i] for i in range(3) for j in range(3))


def det(u, v, w):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - v[0] * (u[1] * w[2] - u[2] * w[1]) + w[0] * (u[1] * v[2] - u[2] * v[1]))


class Figure:
    """Un cube, un pavé ou un tétraèdre, avec des points de plus : `points` = [('I', 'milieu', 'AB'), ('J', '1/3', 'FG'), ('O', 'centre', 'ABCD')]."""

    def __init__(self, forme=CUBE, points=(), tetra=False):
        self.tetra, self.points, self.base = tetra, list(points), BASE_T if tetra else BASE
        self.forme = ('tétraèdre', 'pyramide triangle 4 3.27') if tetra else forme
        self.p = dict(TETRA if tetra else SOMMETS)
        for nom, genre, sur in self.points:
            q = [self.p[x] for x in sur]
            if genre in ('milieu', 'centre'):
                self.p[nom] = tuple(sum(F(a[i]) for a in q) / len(q) for i in range(3))
            else:
                self.p[nom] = plus(q[0], moins(q[1], q[0]), F(genre))

    def v(self, xy):
        return moins(self.p[xy[1]], self.p[xy[0]])

    def nom(self, point):
        return next((n for n, q in self.p.items() if tuple(map(F, q)) == tuple(map(F, point))), None)

    def bloc(self, *lignes):
        r = ['```solide', 'forme: ' + self.forme[1], 'sommets: ' + ' '.join(TETRA if self.tetra else SOMMETS)]
        if self.points:
            r.append('points: ' + ', '.join(f'{n} {g} {s}' if g in ('milieu', 'centre') else f'{n} tel que {s[0]}{n} = {g} {s}' for n, g, s in self.points))
        return '\n'.join([*r, *lignes, '```'])

    def intro(self, *lignes):
        """« ABCDEFGH est un cube… », la nature des points de plus, puis la figure."""
        t = ('$ABCD$ est un tétraèdre.' if self.tetra else f'$ABCDEFGH$ est un {self.forme[0]}.')
        if self.points:
            t += ' ' + self.definitions()
        return t + '\n\n' + self.bloc(*lignes)

    def definitions(self):
        r = []
        if len(self.points) > 2 and all(g == 'milieu' for _, g, _ in self.points):
            return f'{liste([n for n, _, _ in self.points])} sont les milieux respectifs de {liste([f"[{s}]" for _, _, s in self.points])}.'
        for n, g, s in self.points:
            if g == 'milieu':
                r.append(f'${n}$ est le milieu de $[{s}]$')
            elif g == 'centre':
                r.append(f'${n}$ est le centre de gravité du triangle ${s}$' if len(s) == 3 else f'${n}$ est le centre du {self.forme[0]}' if len(s) == 8 else f'${n}$ est le centre de la face ${s}$')
            else:
                r.append(f'${n}$ est le point tel que {eg(vec(s[0] + n), mult(F(g), s))}')
        return ('. '.join(x for x in [', '.join(r[:-1]), ''] if x) + ' et ' + r[-1] if len(r) > 1 else r[0]) + '.'

    def dec(self, v):
        return comb(v, self.base)

    def chemin(self, p, q):
        """Plus court chemin de p à q par des points nommés, un pas = parallèle à une arête."""
        file, vus = deque([[p]]), {p}
        while file:
            c = file.popleft()
            if c[-1] == q:
                return c
            for n in self.p:
                if n not in vus and sum(x != 0 for x in self.v(c[-1] + n)) == 1:
                    vus.add(n)
                    file.append([*c, n])
        raise ValueError((p, q))

    def chasles(self, pq):
        """Les lignes de correction : le chemin, chaque pas traduit dans la base, le résultat."""
        if self.tetra:
            p, q = pq
            if p == 'A':
                return [f'${vec(pq)}={COULEUR % self.dec(self.v(pq))}$.']
            morceaux = [f'${vec("A" + x)}={self.dec(self.v("A" + x))}$' for x in (p, q) if x not in TETRA]
            return [f'${vec(pq)}={vec(p + "A")}+{vec("A" + q)}$ (relation de Chasles).', *([' et '.join(morceaux) + '.'] if morceaux else []), f'Donc ${vec(pq)}={COULEUR % self.dec(self.v(pq))}$.']
        c = self.chemin(*pq)
        pas = [a + b for a, b in zip(c, c[1:])]
        if len(pas) == 1:
            return [f'${vec(pq)}={COULEUR % self.dec(self.v(pq))}$.']
        r = ['Par la relation de Chasles, $' + vec(pq) + '=' + '+'.join(vec(x) for x in pas) + '$.']
        trad = [f'${vec(x)}={self.dec(self.v(x))}$' for x in pas if vec(x) != self.dec(self.v(x))]
        if trad:
            r.append(', '.join(trad) + '.')
        return [*r, f'Donc ${vec(pq)}={COULEUR % self.dec(self.v(pq))}$.']


# Écriture

def liste(noms, mot='et'):
    """`$A$, $B$ et $C$`."""
    t = [f'${n}$' for n in noms]
    return ', '.join(t[:-1]) + f' {mot} ' + t[-1] if len(t) > 1 else t[0]


def vec(xy):
    return '\\overrightarrow{' + xy + '}'


def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else ('-' if x < 0 else '') + '\\dfrac{%d}{%d}' % (abs(x.numerator), x.denominator)


def rep(x):
    """Réponse tapée : 1/2, −1/3, 2."""
    return str(F(x))


def mult(k, xy):
    k = F(k)
    return ('' if k == 1 else '-' if k == -1 else fr(k)) + vec(xy)


def comb(coefs, noms):
    t = ''
    for k, n in zip(coefs, noms):
        if k:
            m = mult(k, n)
            t += m if not t or m[0] == '-' else '+' + m
    return t or '\\vec{0}'


def eg(a, b):
    return f'${a}={b}$'


def somme_src(termes):
    """La combinaison dans la syntaxe de `tracer:` : `AB - 1/2 AE`."""
    t = ''
    for k, n in termes:
        k = F(k)
        signe = ('-' if k < 0 else '') if not t else (' - ' if k < 0 else ' + ')
        t += signe + ('' if abs(k) == 1 else f'{abs(k)} ') + n
    return t


# Situations

def qcm_points(enonce, juste, autres, message, etapes, hint):
    """Un point à trouver : la bonne option d'abord (mélangées à l'écran) ; `message(point)` = (nom, message)."""
    assert juste not in autres and len(set(autres)) == len(autres)
    return variation(enonce + '\n\n' + choix([f'${x}$' for x in [juste, *autres]]), [],
                     [case('0', [err(str(i + 1), *message(x)) for i, x in enumerate(autres)])], etapes, hint)


def coefficients(fig, pq, hint, avant='', lignes=()):
    """« Complète : PQ = ? AB + ? AD + ? AE » ; erreurs : signe, coefficient oublié ou en trop, moitié oubliée."""
    v, cases = fig.v(pq), []
    for x, n in zip(v, fig.base):
        n = f'${vec(n)}$'
        if x == 0:
            e = [err('1', 'Vecteur en trop', f'{n} ne sert pas ici : son coefficient est $0$.')]
        else:
            e = [err(rep(-x), 'Signe', f'Vérifie le sens du déplacement : compare-le à celui de {n}.'), err('0', 'Vecteur oublié', f'On se déplace aussi dans la direction de {n}.')]
            if F(x).denominator != 1:
                e.append(err('1' if x > 0 else '-1', 'Point pris pour un sommet', f'On ne parcourt qu\'une partie de {n}.'))
        cases.append(case(rep(x), e, acceptDecimal=True))
    a, b, c = fig.base
    return variation(fig.intro(*lignes) + '\n\n' + avant + f'${vec(pq)}=a\\,{vec(a)}+b\\,{vec(b)}+c\\,{vec(c)}$, avec :\n\n$a=?$, $b=?$ et $c=?$', [], cases, fig.chasles(pq), hint)


# Coordonnées

REPERE = 'Dans l\'espace muni d\'un repère, on considère '


def e(expression):
    return '{{eval:' + expression + '}}'


def col(a, b, c):
    return '\\begin{pmatrix}%s\\\\%s\\\\%s\\end{pmatrix}' % (a, b, c)


def triplet(a, b, c):
    return f'({a}\\,;\\,{b}\\,;\\,{c})'


def oui_non(enonce, options, juste, message, variables, etapes, hint, conditions=None):
    """Deux choix, dans le même ordre partout ; `message` : ce que l'autre choix oublie."""
    return variation(enonce + '\n\n' + choix(options, melanger=False), variables,
                     [case(str(juste), [err(str(1 - juste), *message)])], etapes, hint, conditions)


def cocher_noms(avant, bons, faux, message, etapes, hint, ecrire=lambda x: f'${vec(x)}$'):
    """« Parmi ces vecteurs, ceux qui… sont : » : deux bons, puis les faux ; `message(nom)` = (nom, message)."""
    assert len(bons) == 2 and len({*bons, *faux}) == 2 + len(faux)
    return variation(avant + '\n\n' + choix([ecrire(x) for x in [*bons, *faux]], plusieurs=True), [],
                     [case('0;1', [err(str(i + 2), *message(x)) for i, x in enumerate(faux)])], etapes, hint)


def rapport(u, v):
    """k tel que v = k u."""
    i = next(i for i in range(3) if u[i])
    assert colineaires(u, v)
    return F(v[i]) / F(u[i])


def resoudre(u, v, w):
    """(a, b) tels que w = a u + b v ; None si w n'est pas dans leur plan (u et v non colinéaires)."""
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d = u[i] * v[j] - u[j] * v[i]
        if d:
            a, b = F(w[i] * v[j] - w[j] * v[i]) / d, F(u[i] * w[j] - u[j] * w[i]) / d
            return (a, b) if plus(plus((0, 0, 0), u, a), v, b) == tuple(map(F, w)) else None
    raise ValueError('vecteurs colinéaires')
