"""Briques communes aux scripts `objectifs-tspe-equations-<groupe>.py` (équations dans l'espace, Tle spé).

Une droite = (point, vecteur directeur), un plan = (a, b, c, d) pour ax + by + cz + d = 0. Tout ce qui est écrit
(représentations, équations, réponses, corrections, erreurs prévues) est calculé à partir de ces nombres.
"""
from objectifs_espace_commun import F, colineaires, fr, plus, rapport, variation, vec
from objectifs_prodscal_commun import COLORE, COULEUR, NORMAL, ORTHO, PROJETE, REPERE, au_choix, dot, moins, par, produits, pt, reponse, sans_doublon, ve, vides
from objectifs_suites_commun import case, choix, err, groupe

DROITE = 'Géométrie > Espace > représentation paramétrique'
POSITIONS = 'Géométrie > Espace > positions relatives et intersections'
SYSTEMES = 'Géométrie > Espace'
P, Q = '\\mathcal{P}', '\\mathcal{Q}'
U, N = '\\vec{u}', '\\vec{n}'
AXES = 'xyz'
OPTIONS = {'constraints': {'products': 'off'}}


def aff(c, k, p='t', inverse=False):
    """« 3-2t » ; `inverse` : « -2t+3 »."""
    c, k = F(c), F(k)
    if not k:
        return fr(c)
    m = ('' if abs(k) == 1 else fr(abs(k))) + p
    if not c:
        return ('-' if k < 0 else '') + m
    if inverse:
        return ('-' if k < 0 else '') + m + ('-' if c < 0 else '+') + fr(abs(c))
    return fr(c) + ('-' if k < 0 else '+') + m


def tape(c, k, p='t'):
    """Le même, tapé au clavier (réponse attendue, erreur prévue)."""
    c, k = F(c), F(k)
    if not k:
        return str(c)
    m = p if k == 1 else '-' + p if k == -1 else f'{k}{p}' if k.denominator == 1 else f'({k}){p}'
    return m if not c else f'{c}{m}' if m[0] == '-' else f'{c}+{m}'


def systeme(lignes):
    return '\\begin{cases}' + '\\\\'.join(lignes) + '\\end{cases}'


def rep(a, u, p='t', inverses=()):
    """La représentation paramétrique, sans les dollars ; `inverses` : lignes écrites « 2t+1 »."""
    return systeme([f'{x}={aff(c, k, p, i in inverses)}' for i, (x, c, k) in enumerate(zip(AXES, a, u))]) + f'\\quad({p}\\in\\mathbb{{R}})'


def droite(nom, a, u, p='t', inverses=()):
    return f'la droite ${nom}$ de représentation paramétrique :\n\n$${rep(a, u, p, inverses)}$$'


def droites(d, e, p='t', q='s'):
    return f'les droites $d$ et $d\'$ de représentations paramétriques :\n\n$$d : {rep(*d, p)}$$\n\n$$d\' : {rep(*e, q)}$$'


def lineaire(coefs, noms=AXES):
    """« 2x-y+3z »."""
    t = ''
    for k, n in zip(coefs, noms):
        k = F(k)
        if k:
            t += ('-' if k < 0 else '+' if t else '') + ('' if abs(k) == 1 else fr(abs(k))) + n
    return t or '0'


def eq(plan):
    """« 2x-y+3z-4=0 »."""
    d = F(plan[3])
    return lineaire(plan[:3]) + ('' if not d else ('-' if d < 0 else '+') + fr(abs(d))) + '=0'


def par_point(n, a):
    """Le plan de vecteur normal n passant par a."""
    return (*n, -dot(n, a))


def valeur(plan, m):
    return dot(plan[:3], m) + plan[3]


def remplace(plan, m):
    """« 2×1-1×(-3)+4-5 » : les coordonnées de m dans le membre de gauche."""
    t = ''
    for k, x in zip(plan[:3], m):
        k = F(k)
        if k:
            t += ('-' if k < 0 else '+' if t else '') + (par(x) if abs(k) == 1 else f'{fr(abs(k))}\\times{par(x)}')
    d = F(plan[3])
    return t + ('' if not d else ('-' if d < 0 else '+') + fr(abs(d)))


def vect(v):
    return '(' + ';'.join(str(F(x)) for x in v) + ')'


def case_vecteur(v, *erreurs):
    """Tout vecteur colinéaire non nul est accepté ; `erreurs` : (vecteur, nom, message)."""
    es = []
    for w, *m in erreurs:
        if any(w) and not colineaires(v, w) and vect(w) not in [e['answer'] for e in es]:
            es.append(err(vect(w), *m))
    return case(vect(v), es, answerKind='vecteur', vectorMode='colineaire')


def case_equation(plan, *erreurs):
    """Toute équation proportionnelle est acceptée ; `erreurs` : (plan, nom, message)."""
    es, vus = [], [plan]
    for q, *m in erreurs:
        if any(q[:3]) and not any(proportionnels(q, x) for x in vus):
            vus.append(q)
            es.append(err(eq(q), *m))
    return case(eq(plan), es, answerKind='equation')


def proportionnels(p, q):
    return all(F(p[i]) * q[j] == F(p[j]) * q[i] for i in range(4) for j in range(4))


def case_aff(c, k, *erreurs):
    """Une ligne « a+bt » ; `erreurs` : (constante, coefficient, nom, message)."""
    es, vus = [], {(F(c), F(k))}
    for c2, k2, *m in erreurs:
        if (F(c2), F(k2)) not in vus:
            vus.add((F(c2), F(k2)))
            es.append(err(tape(c2, k2), *m))
    return case(tape(c, k), es)


def position(d, e):
    """0 sécantes, 1 strictement parallèles, 2 confondues, 3 non coplanaires ; et (t, s) si elles sont sécantes."""
    (a, u), (b, v) = d, e
    w = moins(b, a)
    if colineaires(u, v):
        return (2 if colineaires(u, w) else 1), None
    for i, j in ((0, 1), (0, 2), (1, 2)):
        delta = -F(u[i]) * v[j] + F(u[j]) * v[i]
        if delta:
            t, s = (-w[i] * v[j] + w[j] * v[i]) / delta, (F(u[i]) * w[j] - F(u[j]) * w[i]) / delta
            return (0, (t, s)) if plus(a, u, t) == plus(b, v, s) else (3, (t, s, i, j))
    raise ValueError
