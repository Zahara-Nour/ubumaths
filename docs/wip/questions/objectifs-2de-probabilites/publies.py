"""Ajoute un coup de pouce aux 2 modèles publiés du chapitre (complémentaire d'un ensemble).

Les questions, les réponses et les variables ne changent pas. À jouer une fois, sur les fichiers exportés de la prod.
Usage : python3 docs/wip/questions/objectifs-2de-probabilites/publies.py scripts/questions/2de-objectifs-probabilites-publies
"""
import json
import os
import sys

HINTS = {
    '994437aa': ['Cherche d\'abord les issues qui réalisent $A$. Lesquelles restent dans $E$ ?',
                 'L\'évènement contraire se réalise exactement quand $M$ ne se réalise pas : que peut-il alors arriver ?'],
    '5676627b': ['Parcours les éléments de $E$ un par un : garde ceux qui ne sont pas dans $A$. L\'ensemble $B$ ne sert pas ici.',
                 'Écris d\'abord tous les diviseurs qui forment $E$, puis ceux qui forment $A$. Quels éléments de $E$ ne sont pas dans $A$ ?',
                 'Parcours les éléments de $E$ un par un : garde ceux qui ne sont pas dans $B$. L\'ensemble $A$ ne sert pas ici.'],
}
for ident, hints in HINTS.items():
    chemin = os.path.join(sys.argv[1], ident + '.json')
    d = json.load(open(chemin, encoding='utf-8'))
    for v, h in zip(d['variations'], hints, strict=True):
        assert not v.get('hint')
        v['hint'] = h
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent='\t')
        f.write('\n')
