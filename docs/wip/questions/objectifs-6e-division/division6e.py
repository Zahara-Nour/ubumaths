"""Briques communes aux scripts g1.py à g4.py (objectifs du chapitre de la division, 6e).

Paquets validés : docs/archive/wip/objectifs-6e-division-progress.md, étape 2. Les valeurs des specs sont tirées ici
(graine fixe) : chaque variation dit aussi sa part de tirages valides, au moins 10 %.
"""
import importlib.util
import json
import os
import random
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
_s = importlib.util.spec_from_file_location('commun2de', os.path.join(ICI, '..', 'objectifs-2de-calcul-algebrique', 'commun.py'))
c2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c2)
_suites = c2._suites
case, distinctes, err, ev, qcm, spec, var, variation = c2.case, c2.distinctes, c2.err, c2.ev, c2.qcm, c2.spec, c2.var, c2.variation

EUCLIDIENNE = 'Nombres et calculs > Entiers : division > division euclidienne'
DECIMALE = 'Nombres et calculs > Décimaux : calculs > division'
P_DECIMALE, P_PB_DECIMALE, P_EUCLIDIENNE, P_PB_EUCLIDIENNE = '6-121', '6-122', '6-123', '6-124'


def _sans_deux_points(x):
    """« … que $8$ : on divise » → « … que $8$. On divise » : après une formule, même insécable, le « : » passe à la ligne."""
    def point(m):
        return m[1] + '. ' + m[2].upper() if x[:m.start()].count('$') % 2 == 0 else m[0]
    return re.sub(r"(?<=[\w°'] )(\$[^$]*\$) : (\w)", point, x)


def insecable(x):
    """Espace insécable devant « : », sinon il passe seul à la ligne sur téléphone."""
    if isinstance(x, str):
        return _sans_deux_points(x).replace(' :', '\u00a0:')
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(v) for k, v in x.items()} if isinstance(x, dict) else x


def vs(**k):
    """Variables dans l'ordre écrit : vs(d='3..9', N='eval:d*q')."""
    return [var(n, e) for n, e in k.items()]


def _tirer(expression, valeurs, rng):
    e = _suites.rendre(expression, valeurs)
    if e.startswith('eval:'):
        return _suites._ecrire(_suites._valeur(e[5:], valeurs), 'd')
    sans = re.search(r'!m\((\d+)\)$', e)
    e = re.sub(r'!m\(\d+\)$', '', e)
    while True:
        if '..' in e:
            a, b = (int(x) for x in e.split('..'))
            if a > b:
                return None
            v = rng.randint(a, b)
        else:
            v = int(rng.choice(e.split('|')))
        if not sans or v % int(sans[1]):
            return str(v)


def jeu(v, graine=6, essais=3000):
    """Un tirage valide de la variation, et la part de tirages valides."""
    rng, premier, bons = random.Random(graine), None, 0
    for _ in range(essais):
        t = {}
        for x in v['variables']:
            t[x['name']] = _tirer(x['expression'], t, rng)
            if t[x['name']] is None:
                break
        else:
            if all(_suites._valeur(c, t) for c in v['conditions']):
                bons += 1
                premier = premier or t
    return premier, bons / essais


def pb(enonce, cases, variables, etapes, hint, conditions=None):
    """`cases` : [(attendu, [(réponse, nom, message)…])…]."""
    return variation(enonce, variables, [case(a, [err(*e) for e in es]) for a, es in cases], etapes, hint, conditions)


def posee(consigne, dividende, cases, variables, etapes, hint, conditions=None, decimal=False):
    """Division posée : le bloc calcule la réponse ; `cases` donne les valeurs pour les specs et les erreurs prévues."""
    v = variation('%s\n\n```operation\ncalcul: %s ÷ {{d}}\n%s```' % (consigne, dividende, 'quotient: décimal\n' if decimal else ''), variables, [], etapes, hint, conditions)
    v['_cases'] = [(a, [err(*e) for e in es]) for a, es in cases]
    return v


def groupe(chemin, noeud, point):
    ecrire = c2.groupe(chemin, noeud, ('6',))

    def modele(nom, titre, description, variations, **kw):
        poses = [v.pop('_cases', None) for v in variations]
        valeurs, plus = [], []
        for vi, (v, cases) in enumerate(zip(variations, poses)):
            t, part = jeu(v)
            assert t and part >= 0.1, (nom, vi, 'tirages valides', part)
            valeurs.append(t)
            for a, es in cases or []:
                assert all(_suites._valeur(c, t) for c in distinctes(*([a] + [e['answer'] for e in es]))) if '{' not in a else True
            if cases:
                justes = [_suites.rendre(a, t) for a, _ in cases]
                plus.append(spec('juste', vi, justes, 'correct', t))
                for i, (_, es) in enumerate(cases):
                    for e in es:
                        r = list(justes)
                        r[i] = _suites.rendre(e['answer'], t)
                        assert r[i] != justes[i], (nom, vi, e)
                        plus.append(spec(e['label'], vi, r, 'incorrect', t, _suites._message(_suites.rendre(e['message'], t))))
            for b in v['blanks']:
                rs = [_suites.rendre(x, t) for x in [b['expectedAnswer']] + [e['answer'] for e in b.get('expectedErrors', [])]]
                assert len(set(rs)) == len(rs), (nom, vi, rs, t)
        ecrire(nom, titre, description, point, variations, valeurs, plus, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        for v, cases in zip(m['variations'], poses):
            if cases:
                v['blanks'] = [{'expectedAnswer': '', 'expectedErrors': es} if es else {'expectedAnswer': ''} for _, es in cases]
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: v if k in ('title', 'rangement') else insecable(v) for k, v in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


NQR = dict(N='eval:d*q+r')
EGALITE = '${{N}}=({{d}}\\times{{q}})+{{r}}$'
PETIT = 'Le reste est toujours plus petit que le diviseur.'
