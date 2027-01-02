"""Briques communes aux scripts g1.py à g4.py (objectifs des opérations sur les décimaux, 6e).

Paquets validés : docs/wip/objectifs-6e-operations-sur-les-decimaux-progress.md, étape 2. Tirages, specs et espaces
insécables viennent du lot de la division de 6e.
"""
import importlib.util
import json
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('division6e_ops', os.path.join(ICI, '..', 'objectifs-6e-division', 'division6e.py'))
d6 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(d6)
distinctes, ev, qcm, spec, vs = d6.distinctes, d6.ev, d6.qcm, d6.spec, d6.vs
cocher = d6.c2.cocher

CALCULS = 'Nombres et calculs > Décimaux : calculs'
ADDITION, SOUSTRACTION, MULTIPLICATION = (CALCULS + ' > ' + x for x in ('addition', 'soustraction', 'multiplication'))
GRANDEUR = 'Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur'
ALGO = 'Algorithmique > Préalgorithmique'
CALCULE, COMPLETE = 'Calcule.', 'Complète.'
ZEROS = {'constraints': {'zeros': 'off'}}  # un prix : « 4,50 » vaut « 4,5 »
ESPACES = {'constraints': {'spaces': 'off'}}  # « 1000 » vaut « 1 000 »
E = '~\\unit{€}'


def d(x):
    return ev(x, 'd')


def c(x):
    """Centièmes → nombre décimal."""
    return ev('(%s)/100' % x, 'd')


def prix(x):
    """Centimes → euros, toujours deux chiffres après la virgule."""
    return ev('(%s)/100' % x, 'd2')


def _centiemes(reponse):
    """`{{eval:(X)/100;d}}` → `X` : les conditions comparent des entiers."""
    m = re.fullmatch(r'\{\{eval:\((.*)\)/100;d\}\}', reponse)
    return m and m[1]


def pb(enonce, cases, variables, etapes, hint, conditions=None):
    """Comme `d6.pb`, et les erreurs prévues d'une case tombent sur des valeurs toutes différentes."""
    plus = []
    for a, es in cases:
        x = [_centiemes(r) for r in [a] + [e[0] for e in es]]
        plus += distinctes(*x) if all(x) else []
    return d6.pb(enonce, cases, variables, etapes, hint, (conditions or []) + plus)


def mille(x):
    """Entier affiché avec une espace à partir de quatre chiffres : 2652 → 2 652."""
    return '{{if:%s>=1000|%s\\,%s%s%s|%s}}' % (x, ev('floor((%s)/1000)' % x), ev('floor(mod(%s,1000)/100)' % x), ev('floor(mod(%s,100)/10)' % x), ev('mod(%s,10)' % x), ev(x))


def _lier(x):
    """Guillemets liés à leur mot par une espace insécable : sinon « reste seul en bout de ligne sur téléphone."""
    if isinstance(x, str):
        x = re.sub(r'(?<=[a-zéèà]) \?(?=\s|$)', '\u00a0?', x)  # « cerises ? » : le « ? » passait seul à la ligne
        return x.replace('« ', '«\u00a0').replace(' »', '\u00a0»')
    if isinstance(x, list):
        return [_lier(y) for y in x]
    return {k: _lier(v) for k, v in x.items()} if isinstance(x, dict) else x


def groupe(chemin, noeud, point):
    ecrire = d6.groupe(chemin, noeud, point)

    def modele(nom, *args, **kw):
        ecrire(nom, *args, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: v if k in ('title', 'rangement') else _lier(v) for k, v in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele
