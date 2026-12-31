"""Relève la place affichée des étiquettes AB, AC, BC, MB, NC dans le tirage des specs : python3 places.py <fichier O2….json>…

Essaie toutes les réponses possibles ; la seule verte donne AB, AC, BC. L'erreur MB se déduit : l'une des deux autres places
(les deux intrus sont faux, peu importe lequel). Écrit `places.json`, lu par g1.py : relancer g1.py ensuite.
"""
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile

D = os.path.dirname(os.path.abspath(__file__))
places = {}
for f in sys.argv[1:]:
    m = json.load(open(f))
    n = os.path.basename(f)[:3]
    perms = [' '.join(p) for p in itertools.permutations('01234', 3)]
    m['testSpecs'] = [{'description': f'PERM {vi} {p}', 'variationIndex': vi, 'variables': {}, 'answers': p.split(), 'expected': {'status': 'correct'}}
                      for vi in range(len(m['variations'])) for p in perms]
    t = os.path.join(tempfile.mkdtemp(), n + '.json')
    json.dump(m, open(t, 'w'))
    r = subprocess.run(['pnpm', '-s', 'tsx', 'scripts/question-specs.ts', '--file', t], cwd=os.path.join(D, '../../../..'), capture_output=True, text=True).stdout
    faux = set(re.findall(r'❌ PERM (\d \d \d \d)', r))
    assert faux, r[-800:]
    places[n] = []
    for vi in range(len(m['variations'])):
        bon = [p for p in perms if f'{vi} {p}' not in faux]
        assert len(bon) == 1, (n, vi, bon)
        places[n].append(bon[0].split() + sorted(set('01234') - set(bon[0].split())))
json.dump(places, open(os.path.join(D, 'places.json'), 'w'))
print(places)
