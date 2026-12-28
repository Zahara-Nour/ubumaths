"""Briques communes aux scripts `objectifs-second-degre-<groupe>.py` (objectifs du second degré, 1re spé).

`dossier(chemin)` rend la fonction `ecrire` du groupe. Relancé, un script garde l'`id` déjà écrit en tête
d'un fichier.
"""
import copy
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


def reprendre(source, index, vi=0, enonce=None, remplacer=(), indice=None, erreurs=None, conditions=(), variables=()):
    """Reprend une variation d'un modèle publié : rend (variation, specs renumérotées `vi`).

    Les réglages communs des cases du modèle source passent sur chaque case. `erreurs` : {case: [err…]}, ajoutées.
    """
    modele = json.load(open(source, encoding='utf-8'))
    v = copy.deepcopy(modele['variations'][index])
    defaut = ((modele.get('shared') or {}).get('blankDefaults')) or {}
    v['blanks'] = [{**defaut, **b} for b in v['blanks']]
    if enonce:
        v['statement'] = enonce
    for avant, apres in remplacer:
        assert avant in v['statement'], (source, index, avant)
        v['statement'] = v['statement'].replace(avant, apres)
    if indice:
        v['hint'] = indice
    for i, ajout in (erreurs or {}).items():
        v['blanks'][i]['expectedErrors'] = v['blanks'][i].get('expectedErrors', []) + ajout
    v['conditions'] = (v.get('conditions') or []) + list(conditions)
    v['variables'] = list(variables) + (v.get('variables') or [])
    specs = [{**copy.deepcopy(s), 'variationIndex': vi} for s in modele['testSpecs'] if s['variationIndex'] == index]
    return v, specs


def dossier(chemin_dossier, noeud_defaut, grades=('1_SPE',)):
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
                  'description': description, 'grades': list(grades), 'level': level, 'delay': delay,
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
