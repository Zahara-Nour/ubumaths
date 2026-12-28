"""Briques communes aux scripts `objectifs-tspe-prodscal-<groupe>.py` (produit scalaire dans l'espace, Tle spé).

`Metrique` ajoute des longueurs à une figure de `objectifs_espace_commun` : produits scalaires, longueurs et corrections
sont calculés, jamais écrits à la main. Les racines sont exactes : `racine(12)` = `2\\sqrt{3}`.
"""
from math import isqrt

from objectifs_espace_commun import COULEUR, CUBE, F, Figure, col, comb, e, fr, triplet, variation, vec
from objectifs_suites_commun import case, choix, err, groupe, spec, var
from objectifs_tspe_suites_ranger import ranger

ESPACE = 'Géométrie > Orthogonalité et distances dans l\'espace'
PS = ESPACE + ' > produit scalaire dans l\'espace'
ORTHO = ESPACE + ' > orthogonalité de droites et plans'
PROJETE = ESPACE + ' > projeté orthogonal'
ANGLES = ESPACE + ' > angles'
NORMAL = ESPACE + ' > vecteur normal et équation cartésienne'
COLORE = COULEUR % '\\text{%s}'
U, V, W = '\\vec{u}', '\\vec{v}', '\\vec{w}'
REPERE = 'Dans l\'espace muni d\'un repère orthonormé, on considère '


def norme(x):
    return '\\|' + x + '\\|'


def racine(n, k=1):
    """k√n simplifié, n rationnel positif."""
    n, k = F(n), F(k)
    p, q = n.numerator, n.denominator
    k, r = k / q, p * q
    for d in range(isqrt(r), 1, -1):
        if r and r % (d * d) == 0:
            k, r = k * d, r // (d * d)
            break
    if not r or not k:
        return '0'
    if r == 1:
        return fr(k)
    if k.denominator == 1:
        return ('' if k == 1 else '-' if k == -1 else str(k)) + '\\sqrt{%d}' % r
    return ('-' if k < 0 else '') + '\\dfrac{%s\\sqrt{%d}}{%d}' % ('' if abs(k.numerator) == 1 else abs(k.numerator), r, k.denominator)


def par(x):
    """Entre parenthèses si négatif."""
    t = fr(x)
    return f'({t})' if t[0] == '-' else t


def somme(termes):
    """« 9-4+0 » à partir de morceaux déjà écrits."""
    return ''.join(t if i == 0 or t[0] == '-' else '+' + t for i, t in enumerate(termes))


class Metrique(Figure):
    """Une figure et ses longueurs : cube (c, c, c), pavé (AB, AD, AE), ou tétraèdre régulier d'arête c."""

    def __init__(self, longueurs, points=(), tetra=False):
        a, b, c = longueurs
        forme = CUBE if a == b == c else ('pavé droit', f'pave {a} {b} {c}')
        super().__init__(forme, points, tetra)
        self.l = longueurs

    def ps(self, u, v):
        u, v = (self.v(x) if isinstance(x, str) else x for x in (u, v))
        r = sum(F(x) * F(y) * n * n for x, y, n in zip(u, v, self.l))
        if self.tetra:
            r += sum(F(u[i]) * F(v[j]) * self.l[0] ** 2 / 2 for i in range(3) for j in range(3) if i != j)
        return r

    def carre(self, xy):
        return self.ps(xy, xy)

    def intro(self, *lignes):
        t = super().intro(*lignes)
        a, b, c = self.l
        if self.tetra:
            return t.replace('est un tétraèdre.', f'est un tétraèdre régulier d\'arête ${a}$.', 1)
        if a == b == c:
            return t.replace('est un cube.', f'est un cube d\'arête ${a}$.', 1)
        return t.replace('est un pavé droit.', f'est un pavé droit avec $AB={a}$, $AD={b}$ et $AE={c}$.', 1)

    def developper(self, pq, rs):
        """Les lignes de correction de PQ · RS : décomposition, développement, valeur."""
        u, v = self.v(pq), self.v(rs)
        dits = list(dict.fromkeys(f'${vec(x)}={self.dec(w)}$' for x, w in ((pq, u), (rs, v)) if vec(x) != self.dec(w)))
        r = [' et '.join(dits) + '.'] if dits else []
        termes = [(F(u[i]) * F(v[i]), f'{self.base[i]}^2', F(self.l[i]) ** 2) for i in range(3)]
        if self.tetra:
            a = self.l[0]
            r.append(f'Les faces sont des triangles équilatéraux : deux de ces arêtes ont pour produit scalaire ${a}\\times{a}\\times\\cos 60^\\circ={fr(F(a * a, 2))}$.')
            termes += [(F(u[i]) * F(v[j]) + F(u[j]) * F(v[i]), f'{vec(self.base[i])}\\cdot{vec(self.base[j])}', F(a * a, 2)) for i in range(3) for j in range(i + 1, 3)]
        else:
            r.append('Les arêtes $[AB]$, $[AD]$ et $[AE]$ sont perpendiculaires deux à deux : seuls les carrés restent.')
        termes = [t for t in termes if t[0]]
        gauche = f'{vec(pq)}\\cdot{vec(rs)}'
        if not termes:
            return [*r, f'Donc ${gauche}={COULEUR % 0}$.']
        ecrit = somme([('' if k == 1 else '-' if k == -1 else fr(k)) + x for k, x, _ in termes])
        nombres = somme([fr(k * n) for k, _, n in termes])
        fin = COULEUR % fr(self.ps(pq, rs))
        return [*r, f'${gauche}={ecrit}={fin}$.' if len(termes) == 1 else f'${gauche}={ecrit}={nombres}={fin}$.']


def sans_doublon(juste, erreurs):
    """Garde les erreurs prévues de valeurs différentes, et différentes de la bonne réponse."""
    vus, r = {juste}, []
    for x in erreurs:
        if x['answer'] not in vus:
            vus.add(x['answer'])
            r.append(x)
    return r


def reponse(juste, *erreurs):
    """Une case à valeur calculée ; `erreurs` : (valeur, nom, message)."""
    return case(juste, sans_doublon(juste, [err(*x) for x in erreurs]), acceptDecimal=True)


def au_choix(enonce, options, juste, messages, variables, etapes, hint, conditions=None):
    """Mêmes choix, dans le même ordre, pour toutes les situations de l'objectif ; `messages` : {indice: (nom, message)}."""
    return variation(enonce + '\n\n' + choix(options, melanger=False), variables,
                     [case(str(juste), [err(str(i), *m) for i, m in messages.items() if i != juste])], etapes, hint, conditions)


def vides(vs):
    return [{}] * len(vs)


# Coordonnées écrites en nombres

def dot(u, v):
    return sum(F(a) * F(b) for a, b in zip(u, v))


def produits(u, v):
    """« 2×3+(-1)×4+0×5 »."""
    return '+'.join(f'{fr(a) if i == 0 else par(a)}\\times{par(b)}' for i, (a, b) in enumerate(zip(u, v)))


def carres(u):
    return '+'.join(f'{par(a)}^2' for a in u)


def moins(q, p):
    return tuple(F(a) - F(b) for a, b in zip(q, p))


def pt(nom, x):
    return f'${nom}{triplet(*(fr(a) for a in x))}$'


def ve(nom, x):
    return f'${nom}{col(*(fr(a) for a in x))}$'
