"""Briques communes aux scripts `objectifs-1spe-prodscal-<groupe>.py` (produit scalaire dans le plan, 1re spé).

`Plan` porte une figure usuelle : points repérés dans la base (AB, AD) ou (AB, AC), produits scalaires écrits comme des
expressions en a et b, corrections calculées. Rien n'est écrit à la main dans les réponses.
"""
from math import cos, pi, sin

from objectifs_espace_commun import COULEUR, F, e, fr, variation, vec
from objectifs_prodscal_commun import U, V, W, au_choix, norme, par, racine, reponse, sans_doublon, somme, vides
from objectifs_suites_commun import case, choix, distinctes, err, groupe, spec, var

PS = 'Géométrie > Produit scalaire'
EXPR = PS + ' > expressions du produit scalaire'
ANGLES = PS + ' > angles et longueurs'
PROPRIETES = PS + ' > propriétés'
LIEUX = PS + ' > lieux de points'
UV = f'{U}\\cdot{V}'
AB_AC = f'{vec("AB")}\\cdot{vec("AC")}'


def ps(pq, rs):
    return f'{vec(pq)}\\cdot{vec(rs)}'


def ecrit(xy):
    """Une longueur : `CB` → `BC`."""
    return ''.join(sorted(xy))


# Figures

def n2(x):
    t = f'{float(x):.2f}'.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t


def cote(p, centre):
    """La place de l'étiquette d'un point : à l'opposé du centre de la figure."""
    dx, dy = p[0] - centre[0], p[1] - centre[1]
    m = max(abs(dx), abs(dy)) or 1
    v = 'haut' if dy > 0.4 * m else 'bas' if dy < -0.4 * m else ''
    h = 'droite' if dx > 0.4 * m else 'gauche' if dx < -0.4 * m else ''
    return '-'.join(x for x in (v, h) if x) or 'haut'


def figure(points, traits, description, grille=False, etiquettes=None, marge=1.0, taille='moyenne', centre=None):
    """Bloc figure : `points` {nom: (x, y)}, `traits` lignes du langage de figure écrites après les points."""
    xs, ys = [p[0] for p in points.values()], [p[1] for p in points.values()]
    centre = centre or ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    f = [min(xs) - marge, max(xs) + marge, min(ys) - marge, max(ys) + marge]
    lignes = [f'{nom} = point({n2(x)}, {n2(y)}, etiquette="{(etiquettes or {}).get(nom) or cote((x, y), centre)}")' for nom, (x, y) in points.items()]
    return ('```figure\nfenetre: ' + ' ; '.join(n2(x) for x in f) + f'\ntaille: {taille}\n' + ('grille: oui\n' if grille else '')
            + f'description: {description}\n---\n' + '\n'.join(lignes + list(traits)) + '\n```')


def longueur(p, q, texte, points, dehors=None):
    """Les lignes qui écrivent `texte` au milieu de [PQ], du côté opposé à `dehors` (un point), écart de 0.35."""
    (x1, y1), (x2, y2) = points[p], points[q]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = y1 - y2, x2 - x1
    n = (nx * nx + ny * ny) ** 0.5
    nx, ny = nx / n, ny / n
    if dehors and (dehors[0] - mx) * nx + (dehors[1] - my) * ny > 0:
        nx, ny = -nx, -ny
    m = f'm{p}{q}'
    return [f'{m} = point({n2(mx + 0.4 * nx)}, {n2(my + 0.4 * ny)}, visible=faux)', f'texte({m}, "{texte}", dx=0, dy=0, ancre="centre")']


# Produits scalaires écrits avec a et b

def poly(p):
    """{'a^2': 1/2, 'a*b': -1} → expression calculable."""
    return '+'.join(f'({k})*{x}' for x, k in p.items() if k) or '0'


class Plan:
    """Une figure usuelle ABCD ou ABC. `base` : les deux côtés de référence ; `angle` : leur angle ; `egaux` : même longueur a."""

    def __init__(self, base, dessin, angle=90, egaux=True, points=()):
        self.base, self.angle, self.egaux = base, angle, egaux
        self.dessin = dessin
        o, i, j = base[0][0], base[0][1], base[1][1]
        self.p = {o: (F(0), F(0)), i: (F(1), F(0)), j: (F(0), F(1))}
        self.sommets = [o, i, j]
        if base[1] == 'AD':
            self.p['C'] = (F(1), F(1))
            self.sommets = [o, i, 'C', j]
        self.milieux = list(points)
        for nom, sur in points:
            q = [self.p[x] for x in sur]
            self.p[nom] = tuple(sum(z[k] for z in q) / 2 for k in (0, 1))

    def v(self, xy):
        return tuple(b - a for a, b in zip(self.p[xy[0]], self.p[xy[1]]))

    def croise(self):
        return {90: F(0), 60: F(1, 2), 120: F(-1, 2)}[self.angle]

    def ps(self, pq, rs):
        u, v = self.v(pq), self.v(rs)
        x, y, z = u[0] * v[0], u[1] * v[1], (u[0] * v[1] + u[1] * v[0]) * self.croise()
        return {'a^2': x + y + z} if self.egaux else {'a^2': x, 'b^2': y, 'a*b': z}

    def dec(self, xy):
        t = ''
        for k, n in zip(self.v(xy), self.base):
            if k:
                m = ('' if k == 1 else '-' if k == -1 else fr(k)) + vec(n)
                t += m if not t or m[0] == '-' else '+' + m
        return t

    def bloc(self, description, *vecteurs):
        d1, d2 = self.dessin
        q = {n: (float(x) * d1[0] + float(y) * d2[0], float(x) * d1[1] + float(y) * d2[1]) for n, (x, y) in self.p.items()}
        centre = (sum(q[s][0] for s in self.sommets) / len(self.sommets), sum(q[s][1] for s in self.sommets) / len(self.sommets))
        s = self.sommets
        cotes = {frozenset((s[i], s[(i + 1) % len(s)])) for i in range(len(s))}
        traits = [f'polygone({", ".join(s)})']
        if self.angle == 90:
            traits.append(f'angle({s[1]}, {s[0]}, {s[-1]}, marque="carre")')
        for nom, sur in self.milieux:
            traits += [f'marque_segment({sur[0]}, {nom}, traits=2)', f'marque_segment({nom}, {sur[1]}, traits=2)']
        sur_cote = [frozenset(z) for c in cotes for z in [tuple(c)]]
        for xy in dict.fromkeys(ecrit(z) for z in vecteurs):
            porte = any({*xy} <= {*sur, nom} for nom, sur in self.milieux)
            if frozenset(xy) not in sur_cote and not porte:
                traits.append(f'segment({xy[0]}, {xy[1]})')
        if self.angle != 90 and self.base[1] == 'AD':
            traits.append(f'angle({s[1]}, {s[0]}, {s[-1]})')
        return figure(q, traits, description, centre=centre)

    def developper(self, pq, rs):
        """Correction de PQ · RS : décomposition sur les deux côtés, développement, valeur."""
        u, v = self.v(pq), self.v(rs)
        dits = list(dict.fromkeys(f'${vec(x)}={self.dec(x)}$' for x in (pq, rs) if vec(x) != self.dec(x)))
        r = [' et '.join(dits) + '.'] if dits else []
        m, n = self.base
        a, b = '{{a}}', '{{a}}' if self.egaux else '{{b}}'
        termes = [(u[0] * v[0], f'{m}^2', f'{a}^2'), (u[1] * v[1], f'{n}^2', f'{b}^2')]
        k = u[0] * v[1] + u[1] * v[0]
        if self.angle == 90:
            r.append(f'Les côtés $[{m}]$ et $[{n}]$ sont perpendiculaires : ${ps(m, n)}=0$.')
        elif k:
            demi = '\\dfrac{1}{2}' if self.angle == 60 else '\\left(-\\dfrac{1}{2}\\right)'
            valeur = e(('' if self.angle == 60 else '-') + ('a^2/2' if self.egaux else 'a*b/2'))
            r.append(f'$\\cos {self.angle}^\\circ={"" if self.angle == 60 else "-"}\\dfrac{{1}}{{2}}$, donc ${ps(m, n)}={a}\\times{b}\\times{demi}={valeur}$.')
            termes.append((k, ps(m, n), valeur if self.angle == 60 else f'\\left({valeur}\\right)'))
        termes = [t for t in termes if t[0]]
        g, fin = ps(pq, rs), COULEUR % e(poly(self.ps(pq, rs)))
        if not termes:
            return [*r, f'Donc ${g}={fin}$.']
        ec = somme([('' if c == 1 else '-' if c == -1 else fr(c)) + ('\\,' if abs(c) != 1 and 'vec' not in x and 'arrow' in x else '') + x for c, x, _ in termes])
        nb = somme([('' if c == 1 else '-' if c == -1 else fr(c) + '\\times ') + x for c, _, x in termes])
        if ec == g:
            return r + [f'Donc ${g}={fin}$.']
        return [*r, f'${g}={ec}$.', f'${g}={nb}={fin}$.']


def dans_plan(plan, donnees, description, pq, rs, hint, variables, conditions=()):
    """« PQ · RS = ? » dans une figure usuelle ; erreurs : signe, orthogonalité supposée ou non vue, produit de longueurs."""
    p = {k: x for k, x in plan.ps(pq, rs).items() if x}
    juste = poly(p)
    if p:
        oppose = poly({k: -x for k, x in p.items()})
        erreurs = [err(e(oppose), 'Signe', 'Vérifie le sens de chaque vecteur : un vecteur retourné change le signe.'),
                   err('0', 'Vecteurs crus orthogonaux', 'Ces deux vecteurs ne sont pas orthogonaux : leur produit scalaire n\'est pas nul.')]
        double = poly({k: 2 * x for k, x in p.items()})
        if any(x.denominator > 1 for x in p.values()):
            erreurs.append(err(e(double), 'Moitié oubliée', 'Il manque une division par $2$ : relis la place du milieu ou la valeur du cosinus.'))
        conditions = [*conditions, *([f'{juste} != 0'] if len(p) > 1 else [])]
    else:
        erreurs = [err(e('a^2'), 'Orthogonalité non vue', 'Regarde l\'angle entre ces deux vecteurs : il est droit.')]
        if not plan.egaux:
            erreurs.append(err(e('a*b'), 'Produit des longueurs', 'Tu as multiplié les longueurs : il manque le cosinus de l\'angle.'))
    return variation(f'{donnees}\n\n{plan.bloc(description, pq, rs)}\n\n${ps(pq, rs)}=?$', variables,
                     [case(e(juste), erreurs)], plan.developper(pq, rs), hint, conditions or None)


def polaire(r, t):
    return (r * cos(t * pi / 180), r * sin(t * pi / 180))


# Fonctions reprises des générateurs de Tle spé : même question, dans le plan

def reprendre(fichier, noms, espace_noms):
    """Rend les fonctions `noms` d'un script de Tle, sans « Dans l'espace, » ni « de l'espace »."""
    import ast
    import os
    source = open(os.path.join(os.path.dirname(__file__), fichier), encoding='utf-8').read()
    arbre = ast.parse(source)
    garde = [n for n in arbre.body if isinstance(n, ast.FunctionDef) and n.name in noms
             or isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in noms for t in n.targets)]
    code = '\n\n'.join(ast.get_source_segment(source, n) for n in garde)
    for avant in ("Dans l\\'espace, ", "Dans un repère orthonormé de l\\'espace, "):
        code = code.replace(avant, '' if avant.startswith("Dans l") else 'Dans un repère orthonormé, ')
    exec(code, espace_noms)
    return [espace_noms[n] for n in noms]


# Coordonnées du plan

def co(nom, u):
    """« u de coordonnées (x ; y) » en colonne ; `nom` déjà écrit en LaTeX."""
    return f'${nom}\\begin{{pmatrix}}{fr(u[0])}\\\\{fr(u[1])}\\end{{pmatrix}}$'


def pt(nom, p):
    return f'${nom}({fr(p[0])}\\,;{fr(p[1])})$'


def moins(q, p):
    return (F(q[0]) - F(p[0]), F(q[1]) - F(p[1]))


def dot(u, v):
    return F(u[0]) * F(v[0]) + F(u[1]) * F(v[1])


def produits(u, v):
    """« 2×3+(-1)×4 »."""
    return f'{fr(u[0])}\\times{par(v[0])}+{par(u[1])}\\times{par(v[1])}'


def carre(u):
    return dot(u, u)


def carres(u):
    return f'{par(u[0])}^2+{par(u[1])}^2'


def liste(points):
    """« A(…), B(…) et C(…) »."""
    t = [pt(n, p) for n, p in points.items()]
    return ', '.join(t[:-1]) + ' et ' + t[-1]


def oui_non(enonce, calculs, sujet, options, juste, etapes, hint, message, variables=(), conditions=None):
    """Un ou plusieurs calculs à écrire, puis une conclusion à choisir (« Donc … sont : »), mêmes choix dans le même ordre."""
    autres = [err(str(i), 'Conclusion', message) for i in range(len(options)) if i != juste]
    return variation(f'{enonce}\n\n{sujet} :\n\n{choix(options, melanger=False)}', list(variables), [*calculs, case(str(juste), autres)],
                     [*etapes, f'{sujet} **{options[juste]}**.'], hint, conditions)


def angle(abc):
    return f'\\widehat{{{abc}}}'
