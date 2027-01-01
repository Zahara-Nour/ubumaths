"""Relève la place affichée des étiquettes (hypoténuse, adjacent, opposé, puis intrus) : python3 places.py <fichier O1….json>…

Essaie toutes les réponses ; la seule verte donne les trois places. Écrit `places.json`, lu par g1.py : relancer g1.py ensuite.
"""
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

D = os.path.dirname(os.path.abspath(__file__))


def relever(f):
    m = json.load(open(f))
    tous = [str(i) for i in range(m['variations'][0]['statement'].split('```associer')[1].count('->'))]
    perms = [' '.join(p) for p in itertools.permutations(tous, 3)]
    m['testSpecs'] = [{'description': f'PERM {vi} {p}', 'variationIndex': vi, 'variables': {}, 'answers': p.split(), 'expected': {'status': 'correct'}}
                      for vi in range(len(m['variations'])) for p in perms]
    t = os.path.join(tempfile.mkdtemp(), 'x.json')
    json.dump(m, open(t, 'w'))
    r = subprocess.run(['pnpm', '-s', 'tsx', 'scripts/question-specs.ts', '--file', t], cwd=os.path.join(D, '../../../..'), capture_output=True, text=True).stdout
    faux = set(re.findall(r'❌ PERM (\d \d \d \d)', r))
    assert faux, r[-800:]
    places = []
    for vi in range(len(m['variations'])):
        bon = [p for p in perms if f'{vi} {p}' not in faux]
        assert len(bon) == 1, (f, vi, bon)
        places.append(bon[0].split() + sorted(set(tous) - set(bon[0].split())))
    return os.path.basename(f)[:3], places


with ThreadPoolExecutor(2) as ex:
    places = dict(ex.map(relever, sys.argv[1:]))
json.dump(places, open(os.path.join(D, 'places.json'), 'w'))
print(places)
