"""Un aperçu par variation, depuis les journaux de verifier.sh. Usage : python3 lire.py <sortie>"""
import glob
import re
import sys

for f in sorted(glob.glob(sys.argv[1] + '/*.txt')):
    print('=====', f.split('/')[-1][:-4])
    vus = set()
    for bloc in open(f, encoding='utf-8').read().split('--- Aperçu, tirage')[1:]:
        corps = bloc.split('Énoncé :', 1)[-1]
        cle = re.sub(r'[\d.,\s-]+|\\d?frac|[{}]', '', corps)[:60]
        if cle not in vus:
            vus.add(cle)
            print('•' + corps.split('VERDICT')[0].replace('\\placeholder[0]{}', '?').replace('\n\n', '\n').strip())
    for ligne in open(f, encoding='utf-8'):
        if 'Avertissement' in ligne or 'erreur prévue' in ligne:
            print('!!', ligne.strip()[:300])
