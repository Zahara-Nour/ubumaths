"""Briques communes aux scripts g1.py à g4.py (objectifs du chapitre des nombres décimaux, 6e).

Paquets validés : docs/archive/wip/objectifs-6e-nombres-decimaux-progress.md, étape 2. Le calcul des specs vient du lot de 2de.
Une fois les `id` écrits dans les JSON, relancer un script les garde (`dossier`), mais pas une correction faite à la main.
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
case, choix, distinctes, err, ev, qcm, spec, var, variation = (
    c2.case, c2.choix, c2.distinctes, c2.err, c2.ev, c2.qcm, c2.spec, c2.var, c2.variation)

COMPLETE, DECIMALE, SIGNE = 'Complète.', 'Donne l\'écriture décimale.', 'Complète avec le signe qui convient.'
ENTIERS, DECIMAUX = 'Nombres et calculs > Entiers : numération', 'Nombres et calculs > Décimaux : numération'
# Affichage avec espaces dès 4 chiffres ; une réponse écrite sans espace reste juste (l'objectif porte sur la valeur)
ESPACES = {'constraints': {'spacesFromFourDigits': True, 'spaces': 'off'}}

RANGS = ['millièmes', 'centièmes', 'dixièmes', 'unités', 'dizaines', 'centaines', 'milliers']
RANG = ['millième', 'centième', 'dixième', 'unité', 'dizaine', 'centaine', 'millier']


def d(expression):
    """Valeur décimale calculée."""
    return ev(expression, 'd')


def selon(nom, textes):
    """`textes` : {valeur: texte} ou liste (indices 0, 1…) ; le dernier est le cas « sinon »."""
    paires = list(textes.items()) if isinstance(textes, dict) else list(enumerate(textes))
    sortie = str(paires[-1][1])
    for v, t in reversed(paires[:-1]):
        sortie = '{{if:%s==%s|%s|%s}}' % (nom, v, t, sortie)
    return sortie


def chiffre(nombre, rang):
    return 'mod(floor((%s)/10^(%s)),10)' % (nombre, rang)


UNITES = ['', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze',
          'quinze', 'seize', 'dix-sept', 'dix-huit', 'dix-neuf']
DIZAINES = {2: 'vingt', 3: 'trente', 4: 'quarante', 5: 'cinquante', 6: 'soixante', 8: 'quatre-vingt'}


def lettres(n, fin=True):
    """Écriture en lettres (traits d'union partout) de 1 à 999 ; `fin` : rien ou un nom (million) suit, donc « cents », « vingts »."""
    if n >= 100:
        c, r = divmod(n, 100)
        cent = ('' if c == 1 else UNITES[c] + '-') + 'cent'
        return cent + ('s' if c > 1 and fin else '') if r == 0 else cent + '-' + lettres(r, fin)
    if n < 20:
        return UNITES[n]
    t, u = divmod(n, 10)
    if t in (7, 9):
        t, u = t - 1, u + 10
    if u == 0:
        return DIZAINES[t] + ('s' if t == 8 and fin else '')
    return DIZAINES[t] + ('-et-' if u in (1, 11) and t != 8 else '-') + UNITES[u]


def mots(nom, valeurs, fin=True):
    return selon(nom, {v: lettres(v, fin) for v in valeurs})


def liste(valeurs):
    return '|'.join(map(str, valeurs))


def insecable(x):
    """Espace insécable devant « : » et dans les guillemets, sinon ils passent seuls à la ligne sur téléphone."""
    if isinstance(x, str):
        return x.replace(' :', '\u00a0:').replace('« ', '«\u00a0').replace(' »', '\u00a0»')
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(v) for k, v in x.items()} if isinstance(x, dict) else x


def cocher(enonce, justes, fausses, variables, etapes, hint, conditions=None):
    """Choix à plusieurs réponses ; `fausses` : (texte, nom de l'erreur, message)."""
    options = list(justes) + [t for t, _, _ in fausses]
    n = len(justes)
    return variation(enonce + '\n\n' + choix(options, plusieurs=True), variables,
                     [case(';'.join(map(str, range(n))), [err(str(n + i), nom, m) for i, (_, nom, m) in enumerate(fausses)])], etapes, hint, conditions)


def nombre(enonce, attendu, erreurs, variables, etapes, hint, conditions=()):
    """Une case ; `erreurs` : (expression, nom, message) ; les réponses sont comparées deux à deux dans les conditions."""
    return variation(enonce, variables, [case(d(attendu), [err(d(x), nom, m) for x, nom, m in erreurs])], etapes, hint,
                     distinctes(attendu, *(x for x, _, _ in erreurs)) + list(conditions))


def groupe(chemin, noeud):
    ecrire = c2.groupe(chemin, noeud, ('6',))

    def modele(nom, *args, options=ESPACES, **kw):
        ecrire(nom, *args, options=options, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: v if k in ('title', 'rangement', 'exerciseInstruction') else insecable(v) for k, v in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


def positions(chemin, nom, jeux):
    """Specs d'un bloc `ranger` : l'ordre juste est lu par positions-ranger.ts, l'ordre inverse est faux."""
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
        m['testSpecs'] += [spec('juste', vi, justes, 'correct', jeu), spec('ordre inverse', vi, justes[::-1], 'incorrect', jeu)]
    with open(f, 'w', encoding='utf-8') as s:
        json.dump(m, s, ensure_ascii=False, indent='\t')
        s.write('\n')
