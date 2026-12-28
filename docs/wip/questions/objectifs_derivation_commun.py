"""Briques communes aux scripts `objectifs-derivation-<groupe>.py` (objectifs de la dérivation, 1re spé).

S'appuie sur celles du second degré. `V(…)` rend une variation et ses specs : la juste, puis une par erreur
prévue, dont la réponse fausse est donnée à la main (`fausses`), pour que le message attendu soit vraiment jugé.
"""
import json
import os
import re

from objectifs_second_degre_commun import X, case, dossier, err, reprendre, spec, var, variation  # noqa: F401

DERIV = 'Fonctions > Dérivation > '
WARN = {'constraints': {'form': 'warn'}}
ETAT = 'docs/archive/wip/objectifs-1spe-derivation/etat-prod-2026-12-28/'
# Le générateur réécrit les formules d'un message (`$f(x)$` → `$f\left( x \right)$`), selon le modèle :
# {fichier: {écrit: affiché}}, relevé par `question:specs`, écarts d'espacement et de parenthèses seulement.
REECRITS = json.load(open(os.path.join(os.path.dirname(__file__), 'objectifs-derivation-messages.json'), encoding='utf-8'))


def dec(c):
    return dict(c, acceptDecimal=True)


def inter(c, ouvert=False):
    c = dict(c, answerKind='intervalles')
    return dict(c, openableBounds=True) if ouvert else c


def affiche(message, vals):
    return re.sub(r'\{\{(\w+)\}\}', lambda t: str(vals[t.group(1)]), message)


def V(enonce, variables, cases, etapes, hint, vals, justes, fausses=None, conditions=None, autres=()):
    """`fausses` : {case: [réponse de l'erreur prévue 0, 1…]} (None = pas de spec) ; `autres` : (desc, réponses, statut)."""
    v = variation(enonce, variables, cases, etapes, hint, conditions)
    if not cases:
        del v['blanks']
    specs = [('juste', justes, 'correct', None)]
    for i, reponses in (fausses or {}).items():
        prevues = cases[i]['expectedErrors']
        assert len(reponses) == len(prevues), (enonce[:60], i)
        for r, e in zip(reponses, prevues):
            if r is not None:
                specs.append((e['label'] + (' (case %d)' % (i + 1) if len(cases) > 1 else ''),
                              justes[:i] + [r] + justes[i + 1:], 'incorrect', affiche(e['message'], vals)))
    specs += [(d, r, s, None) for d, r, s in autres]
    return v, [(d, r, s, vals, m) for d, r, s, m in specs]


def groupe(chemin, noeud):
    ecrire = dossier(chemin, noeud)

    def modele(nom, titre, description, point, morceaux, **options):
        variations, specs = [], []
        for i, (v, ss) in enumerate(morceaux):
            variations.append(v)
            for s in ss:
                specs.append({**s, 'variationIndex': i} if isinstance(s, dict) else spec(s[0], i, *s[1:]))
        for s in specs:
            m = s['expected'].get('expectedErrorMessage')
            if m:
                s['expected']['expectedErrorMessage'] = REECRITS.get(nom, {}).get(m, m)
        ecrire(nom, titre, description, point, variations, specs, **options)

    return modele


def courbe(lignes, description, points=None, xy=(5, 5), taille='moyenne', plus=()):
    out = ['```courbe', 'x: -%d ; %d' % (xy[0], xy[0]), 'y: -%d ; %d' % (xy[1], xy[1]), 'grille: 1 ; 1'] + list(lignes)
    if points:
        out.append('points: ' + points)
    return '\n'.join(out + list(plus) + ['taille: ' + taille, 'description: ' + description, '```'])


def choix(*options, melanger=True):
    return '```choix\n' + ('' if melanger else 'melanger: non\n') + ''.join('- %s\n' % o for o in options) + '```'


def choix_blocs(*blocs):
    """Choix dont chaque proposition est un bloc (courbe, tableau)."""
    out = ['````choix']
    for b in blocs:
        out += [('- ' if i == 0 else '  ') + l if l else '' for i, l in enumerate(b.split('\n'))]
    return '\n'.join(out + ['````'])


def etapes(morceau, *remplacer):
    """Coupe des étapes de correction d'une variation reprise : une formule trop longue sort de l'écran d'un téléphone."""
    v, specs = morceau
    pas = v['correction']['steps']
    for avant, apres in remplacer:
        assert sum(avant in p for p in pas) == 1, avant
        pas = [p.replace(avant, apres) for p in pas]
    v['correction']['steps'] = pas
    return v, specs
