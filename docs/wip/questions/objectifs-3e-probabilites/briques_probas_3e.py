"""Briques communes aux scripts g1.py à g4.py (objectifs des probabilités, 3e).

Paquets validés : docs/wip/objectifs-3e-probabilites-progress.md, étape 2. Le calcul des specs vient du lot de 2de
(`objectifs-2de-probabilites/commun.py`), avec en plus : niveau 3e, fractions non réduites acceptées, espace insécable
devant « : » (sinon il passe seul à la ligne sur téléphone).
"""
import importlib.util
import os

ICI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('commun_probas_2de', os.path.join(ICI, '..', 'objectifs-2de-probabilites', 'commun.py'))
c2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c2)
base, case, choix, distinctes, err, tableau, var = c2.base, c2.case, c2.choix, c2.distinctes, c2.err, c2.tableau, c2.var

FORME = 'Réponds par une fraction ou par un nombre décimal.'
LIBRE = {'constraints': {'spaces': 'off', 'reducedFractions': 'off'}}
EVENEMENTS = 'Probabilités > Expériences aléatoires > événements'
FREQUENCES = 'Probabilités > Expériences aléatoires > fréquences'
VARIABLES = 'Algorithmique > Variables et instructions'


def lier(t):
    return c2.lier(t).replace(' :', '\u00a0:')


def variation(enonce, variables, cases, etapes, hint, conditions=()):
    v = c2.variation(lier(enonce), list(variables), cases, [lier(e) for e in etapes], lier(hint), conditions)
    for c in cases:
        for e in c.get('expectedErrors', []):
            e['message'] = lier(e['message'])
    return v


def qcm(enonce, options, juste, erreurs, etapes, hint, variables=(), conditions=(), melanger=False):
    """`erreurs` : {indice: message}. Une bonne option, `juste`."""
    assert set(erreurs) == set(range(len(options))) - {juste}, enonce
    return variation(enonce + '\n\n' + choix([lier(o) for o in options], melanger), variables,
                     [case(juste, [err(i, 'Choix %d' % (i + 1), m) for i, m in sorted(erreurs.items())])], etapes, hint, conditions)


def dossier(chemin):
    ecrire = base.dossier(chemin)

    def modele(nom, titre, description, noeud, point, variations, tirages, **autres):
        complets = []
        for v, t in zip(variations, tirages, strict=True):
            t = dict(t)
            for x in v['variables']:
                if x['name'] not in t:
                    assert x['expression'].startswith('eval:'), ('valeur manquante', nom, x['name'])
                    t[x['name']] = c2.decimal(c2.valeur(x['expression'][5:], t)).replace('{,}', '.')
            for c in v['conditions']:
                assert c2._vraie(c, t), ('condition fausse', nom, c, t)
            complets.append(t)
        # Réponse attendue en fraction : le décimal passe (`acceptDecimal`). L'inverse (`;d`) refuserait la fraction (`bad_form`).
        ecrire(nom, titre, description, noeud, point, variations, complets, grades=('3',), **{'options': LIBRE, **autres})

    return modele


def d(x):
    """Nombre de centièmes, écrit en décimal : d('a') → 0,35."""
    return '{{eval:(%s)/100;d}}' % x


def f(haut, bas):
    """Fraction écrite, non simplifiée."""
    return '\\dfrac{ {{eval:%s}} }{ {{eval:%s}} }' % (haut, bas)


def simplifiee(haut, bas):
    """« = fraction simplifiée », seulement si elle se simplifie (sinon l'élève lit « 7/11 = 7/11 »)."""
    return '{{if:gcd(%s,%s)>1|={{eval:(%s)/(%s)}}|}}' % (haut, bas, haut, bas)
