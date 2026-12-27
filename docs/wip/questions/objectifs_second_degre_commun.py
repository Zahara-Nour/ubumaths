"""Briques communes aux scripts `objectifs-second-degre-<groupe>.py` (objectifs du second degré, 1re spé).

`dossier(chemin)` rend la fonction `ecrire` du groupe. Relancé, un script garde l'`id` déjà écrit en tête
d'un fichier.
"""
import json
import os

CANONIQUE = {'pattern': 'u*($x+v)^2+w'}
IMPOSSIBLE = '\u001fimpossible'


def var(nom, expression):
    return {'name': nom, 'expression': expression}


X = var('x', 'x|x')


def err(answer, label, message):
    return {'answer': answer, 'label': label, 'message': message}


def case(attendu, erreurs=None, forme=None, impossible=None):
    c = {'expectedAnswer': attendu}
    if impossible:
        c['impossibleLabel'] = impossible
    if forme:
        c['requiredForm'] = forme
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, variables, cases, etapes, hint, conditions=None):
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': cases, 'correction': {'steps': etapes}, 'hint': hint}


def spec(desc, vi, reponses, statut, variables, message=None):
    attendu = {'status': statut}
    if statut == 'bad_form':
        attendu['constraintViolations'] = ['form']
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': reponses if isinstance(reponses, list) else [reponses], 'expected': attendu}


def dossier(chemin_dossier, noeud_defaut):
    os.makedirs(chemin_dossier, exist_ok=True)

    def ecrire(nom, titre, description, point, variations, specs, consigne=None, level=1, delay=60,
               noeud=noeud_defaut, options=None):
        chemin = os.path.join(chemin_dossier, nom + '.json')
        m = {}
        if os.path.exists(chemin):
            ancien = json.load(open(chemin, encoding='utf-8'))
            if 'id' in ancien:
                m['id'] = ancien['id']
        m.update({'rangement': {'noeud': noeud, 'point': point}, 'title': titre,
                  'description': description, 'grades': ['1_SPE'], 'level': level, 'delay': delay,
                  'status': 'draft', 'shared': {'cleanCoefficients': True}})
        if consigne:
            m['exerciseInstruction'] = consigne
        if options:
            m['options'] = options
        m.update({'variations': variations, 'testSpecs': specs})
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')

    return ecrire
