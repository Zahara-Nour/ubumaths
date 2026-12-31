"""Retouche les 5 modèles publiés du chapitre : coup de pouce, et tableau remis en colonne (coupé à droite sur téléphone).

Les questions, les réponses et les variables ne changent pas. À jouer une fois, sur les fichiers exportés de la prod.
Usage : python3 docs/wip/questions/objectifs-2de-statistiques/publies.py scripts/questions/2de-objectifs-statistiques-publies
"""
import json
import os
import re
import sys

HINTS = {
    '7ca1d2da': ['Repère la classe sur l\'axe horizontal, puis lis la hauteur de son rectangle sur l\'axe vertical.', 'Chaque rectangle donne l\'effectif d\'une classe : que faut-il faire de ces effectifs pour avoir le total ?', 'Dans quelle classe y a-t-il le plus de plantes ? Regarde la hauteur des rectangles.'],
    '03d8f171': ['Retrouve d\'abord la somme des âges de chaque classe, avec sa moyenne et son effectif.'],
    '90e2e7d8': ['Quand les valeurs sont réparties uniformément dans une classe, leur moyenne est le centre de la classe.'],
    'b7c71958': ['Calcule la moitié de l\'effectif total, puis cumule les effectifs depuis la première classe.'],
    '8d94fd69': ['Combien de valeurs y a-t-il avant la classe médiane ? Combien en manque-t-il pour atteindre la moitié ?'],
}


def en_colonne(enonce):
    m = re.search(r'^\|.*\|\n\|[-|]+\|\n\|.*\|$', enonce, re.M)
    haut, _, bas = m.group(0).split('\n')
    cellules = [[c.strip() for c in ligne.strip('|').split(' | ')] for ligne in (haut, bas)]
    assert len(cellules[0]) == len(cellules[1]) == 6
    lignes = ['| ' + ' | '.join(paire) + ' |' for paire in zip(*cellules)]
    return enonce.replace(m.group(0), '\n'.join([lignes[0], '| --- | --- |'] + lignes[1:]))


for ident, hints in HINTS.items():
    chemin = os.path.join(sys.argv[1], ident + '.json')
    d = json.load(open(chemin, encoding='utf-8'))
    for v, h in zip(d['variations'], hints, strict=True):
        assert not v.get('hint')
        v['hint'] = h
        if ident in ('90e2e7d8', 'b7c71958', '8d94fd69'):
            v['statement'] = en_colonne(v['statement'])
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent='\t')
        f.write('\n')
