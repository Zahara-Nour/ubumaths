"""Modèle « Remets les étapes dans l'ordre » (bloc `ranger`) des objectifs des suites de Tle spé.

Les réponses des specs sont les places dans l'ordre AFFICHÉ, qui dépend du tirage : le fichier est écrit une
première fois, `scripts/questions/ranger-attendus.ts` donne l'ordre, puis le fichier est écrit avec ses specs.
"""
import json
import re
import subprocess
import sys

from objectifs_suites_commun import spec, variation


def _ordre(fichier, indice):
    sortie = subprocess.run(['pnpm', 'exec', 'tsx', 'scripts/questions/ranger-attendus.ts', json.dumps([[fichier, indice, {}]])],
                            capture_output=True, text=True, check=True).stdout
    ordre = re.findall(r"'(\d+)'", sortie)
    assert ordre, sortie
    return ordre


def ranger(modele, nom, titre, description, point, hint, correction, demonstrations, **autres):
    """`demonstrations` : liste de (énoncé, étapes écrites dans le bon ordre)."""

    def variations():
        return [variation(enonce + '\n\n```ranger\nsigne: aucun\n' + ''.join(f'- {e}\n' for e in etapes) + '```', [], [], list(correction), hint)
                for enonce, etapes in demonstrations]

    def ecrire(specs):
        modele(nom, titre, description, point, variations(), [{}] * len(demonstrations), en_plus=specs, options={'intent': 'method'}, **autres)

    ecrire([])
    fichier = f'{sys.argv[1]}/{nom}.json'
    specs = []
    for vi, (_, etapes) in enumerate(demonstrations):
        juste = _ordre(fichier, vi)
        assert len(juste) == len(etapes), (nom, vi, juste)
        inverse = [*juste]
        inverse[-3], inverse[-2] = inverse[-2], inverse[-3]
        affiche = [str(i) for i in range(len(juste))]
        specs += [spec('Étapes dans l\'ordre', vi, juste, 'correct', {}), spec('Erreur : deux étapes échangées', vi, inverse, 'incorrect', {})]
        if affiche not in (juste, inverse):
            specs.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', {}))
    ecrire(specs)
