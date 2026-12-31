"""Briques communes aux scripts g1.py à g4.py (objectifs du chapitre des puissances, 3e).

Paquets validés : docs/wip/objectifs-3e-puissances-progress.md, étape 2. Le calcul des specs vient du lot de 2de.
"""
import importlib.util
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
_s = importlib.util.spec_from_file_location('commun2de', os.path.join(ICI, '..', 'objectifs-2de-calcul-algebrique', 'commun.py'))
c2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c2)
case, choix, cocher, distinctes, err, ev, frac, qcm, spec, var, variation = (
    c2.case, c2.choix, c2.cocher, c2.distinctes, c2.err, c2.ev, c2.frac, c2.qcm, c2.spec, c2.var, c2.variation)
pw = c2.puissance

CALCULE, SEULE, DECIMALE, COMPLETE = 'Calcule.', c2.SEULE, 'Donne l\'écriture décimale.', 'Complète.'
SENS, CALCULS = 'Nombres et calculs > Puissances : sens et écritures', 'Nombres et calculs > Puissances : calculs'
DEFINITION, SCIENTIFIQUE = SENS + ' > définition', SENS + ' > notation scientifique'
PRODUIT, QUOTIENT = CALCULS + ' > produit de puissances', CALCULS + ' > quotient de puissances'
OFF = {'constraints': {'spaces': 'off'}}
FOIS = 'Une puissance n\'est pas un produit par l\'exposant : c\'est le nombre multiplié par lui-même.'
INVERSE = 'Un exposant négatif ne rend pas le nombre négatif : il donne l\'inverse de la puissance.'
# `power` accepterait 5^{3-7} et (2 × 5)^4 : calcul pas fini.
FINIE = {'pattern': 'b:integer^n:integer', 'message': 'C\'est égal, mais on demande une seule puissance, avec le nombre et l\'exposant calculés.'}


def insecable(x):
    """Espace insécable devant « : », sinon il passe seul à la ligne sur téléphone."""
    if isinstance(x, str):
        return x.replace(' :', '\u00a0:')
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(v) for k, v in x.items()} if isinstance(x, dict) else x


def groupe(chemin, noeud):
    ecrire = c2.groupe(chemin, noeud, ('3',))

    def modele(nom, *args, **kw):
        ecrire(nom, *args, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: v if k in ('title', 'rangement') else insecable(v) for k, v in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


def calcul(formule, attendu, erreurs, variables, etapes, hint, conditions=None, forme=None, avant='', decimal=False):
    v = c2.calcul(formule, attendu, erreurs, variables, etapes, hint, conditions, forme, avant)
    if decimal:
        v['blanks'][0]['acceptDecimal'] = True
    return v


def une(formule, exposant, faux, variables, etapes, hint, conditions=(), base='{{a}}', autres=()):
    """Une seule puissance. `faux` : (exposant, nom, message) ; `autres` : (réponse, nom, message) d'une autre base."""
    return calcul(formule, pw(base, ev(exposant)), [(pw(base, ev(x)), nom, m) for x, nom, m in faux] + list(autres), variables,
                  list(etapes) + ['$%s=%s$.' % (formule, pw(base, ev(exposant)))], hint,
                  ['(%s) != %d' % (exposant, x) for x in (0, 1)] + distinctes(exposant, *(x for x, _, _ in faux)) + list(conditions), FINIE)


def geste(enonce, genre, lignes, variables, etapes, hint, conditions=None, entete=''):
    """Bloc `associer` ou `ranger` : la réponse juste est lue par positions-ranger.ts (`positions`)."""
    return variation(enonce + '\n\n```%s\n%s' % (genre, entete) + ''.join('- %s\n' % x for x in lignes) + '```', variables, [], etapes, hint, conditions)


def positions(chemin, nom, jeux, faux):
    """Écrit les specs d'un modèle à gestes ; `faux` : une fonction par spec fausse, (nom, réponses justes → réponses)."""
    f = os.path.join(chemin, nom + '.json')
    m = json.load(open(f, encoding='utf-8'))
    m['testSpecs'] = []
    jeux = [{k: str(v) for k, v in jeu.items()} for jeu in jeux]

    def lire(vi):
        r = subprocess.run(['pnpm', '-s', 'exec', 'tsx', 'docs/wip/questions/positions-ranger.ts', f, str(vi), json.dumps(jeux[vi])], capture_output=True, text=True, check=True)
        return json.loads(r.stdout.strip().split('\n')[-1])

    with ThreadPoolExecutor(3) as pool:
        toutes = list(pool.map(lire, range(len(jeux))))
    for vi, (jeu, justes) in enumerate(zip(jeux, toutes)):
        m['testSpecs'].append(spec('juste', vi, justes, 'correct', jeu))
        m['testSpecs'] += [spec(n, vi, fn(justes), 'incorrect', jeu) for n, fn in faux]
    with open(f, 'w', encoding='utf-8') as s:
        json.dump(m, s, ensure_ascii=False, indent='\t')
        s.write('\n')


def echange(i, j):
    def fn(r):
        r = list(r)
        r[i], r[j] = r[j], r[i]
        return r
    return fn
