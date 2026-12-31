"""Part des tirages qui passent les conditions, par variation (le générateur abandonne après 100 essais : viser 10 %).
Usage : python3 taux.py <dossier>"""
import glob
import json
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from objectifs_suites_commun import _ecrire, _valeur  # noqa: E402

for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
    for i, v in enumerate(json.load(open(f, encoding='utf-8'))['variations']):
        ok = 0
        for _ in range(300):
            j = {}
            for x in v['variables']:
                e = x['expression']
                if e.startswith('eval:'):
                    j[x['name']] = _ecrire(_valeur(e[5:], j), 'd')
                elif '..' in e:
                    a, b = e.split('..')
                    j[x['name']] = random.randint(int(a), int(b))
                else:
                    j[x['name']] = random.choice(e.split('|'))
            ok += all(_valeur(c, j) for c in v['conditions'])
        if ok < 60:
            print(os.path.basename(f), 'variation', i, f'{ok / 3:.0f} %')
