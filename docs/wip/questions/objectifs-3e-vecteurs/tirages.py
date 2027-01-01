"""Part des tirages valides de chaque variation (viser 10 % au moins) : python3 tirages.py <dossier>…"""
import glob
import json
import random
import re
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import objectifs_path  # noqa: F401,E402
from objectifs_suites_commun import _valeur, rendre  # noqa: E402

random.seed(1)


def tirer(e, env):
    e = rendre(e, env)
    if e.startswith('eval:'):
        return _valeur(e[5:], env)
    signe = e.endswith(';±')
    e = e.removesuffix(';±')
    m = re.fullmatch(r'(-?\d+)\.\.(-?\d+)', e)
    x = random.randint(int(m[1]), int(m[2])) if m else random.choice(e.split('|'))
    return -int(x) if signe and random.random() < .5 else x


for d in sys.argv[1:]:
    for f in sorted(glob.glob(d + '/*.json')):
        for i, v in enumerate(json.load(open(f))['variations']):
            if not v['conditions']:
                continue
            ok = 0
            for _ in range(600):
                env = {}
                for x in v['variables']:
                    env[x['name']] = tirer(x['expression'], env)
                ok += all(_valeur(c, env) for c in v['conditions'])
            print('⛔' if ok < 60 else '  ', f.rsplit('/', 1)[1], i, f'{ok / 6:.0f} %')
