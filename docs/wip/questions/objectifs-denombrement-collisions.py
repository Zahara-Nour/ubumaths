"""Sur TOUS les tirages des modèles neufs : une erreur prévue égale à la bonne réponse, ou à une autre erreur du même champ.

Usage : python3 docs/wip/questions/objectifs-denombrement-collisions.py   (depuis la racine, quelques secondes)
"""
import glob
import json
import os
from collections import Counter
from itertools import product

from objectifs_denombrement_commun import valeur


def valeurs(expression):
    r = []
    for morceau in expression.split('|'):
        a, _, b = morceau.partition('..')
        r += [str(x) for x in range(int(a), int(b) + 1)] if b else [a]
    return sorted(set(r))


tirages, graves, doubles, ignores = 0, Counter(), Counter(), Counter()
for chemin in sorted(glob.glob('scripts/questions/tspe-objectifs-denombrement-*/*.json')):
    nom = os.path.basename(chemin)[:-5]
    for i, v in enumerate(json.load(open(chemin, encoding='utf-8'))['variations']):
        noms = [x['name'] for x in v['variables']]
        try:
            domaines = [valeurs(x['expression']) for x in v['variables']]
        except ValueError:
            ignores[nom, i + 1] += 1
            continue
        for t in product(*domaines):
            vals = dict(zip(noms, t))
            entiers = {k: int(x) for k, x in vals.items() if x.lstrip('-').isdigit()}
            if not all(eval(c, {'__builtins__': {}}, entiers) for c in v['conditions']):
                continue
            tirages += 1
            for c in v['blanks']:
                try:
                    juste = valeur(c['expectedAnswer'], vals)
                    fausses = [(e['label'], valeur(e['answer'], vals)) for e in c.get('expectedErrors', [])]
                except Exception as e:
                    ignores[nom, i + 1, str(e)[:60]] += 1
                    continue
                for j, (label, r) in enumerate(fausses):
                    if r == juste:
                        graves[nom, i + 1, label, str(vals)] += 1
                    for autre, r2 in fausses[:j]:
                        if r == r2:
                            doubles[nom, i + 1, autre + ' = ' + label] += 1
print('%d tirages' % tirages)
for titre, c in (('ERREUR PRÉVUE = BONNE RÉPONSE', graves), ('deux erreurs égales', doubles), ('non lus', ignores)):
    print(titre, ':', len(c))
    for k, n in list(c.items())[:40]:
        print('  ', *k, '×%d' % n)
