"""Briques communes aux scripts g1.py à g3.py (objectifs du cercle, 6e).

Paquets : docs/wip/objectifs-6e-cercle-progress.md. Mots de 6e : ni « inégalité triangulaire », ni signe ≤, ni « tangent ».
"""
import importlib.util
import json
import math
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
_s = importlib.util.spec_from_file_location('commun_2de_vecteurs', os.path.join(ICI, '../objectifs-2de-vecteurs/commun.py'))
c2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c2)
E, case, choix, cocher, distinctes, err, qcm, spec, var, variation = (
    getattr(c2, n) for n in ('E', 'case', 'choix', 'cocher', 'distinctes', 'err', 'qcm', 'spec', 'var', 'variation'))

CERCLE = 'Géométrie > Figures planes > cercle'
CM = '~\\unit{cm}'
IMPOSSIBLE_A_SAVOIR = 'on ne peut pas savoir'


def insecable(x):
    """Espace insécable devant « : » et « ? » en bout de mot : sinon le signe passe seul à la ligne sur téléphone."""
    if isinstance(x, str):
        return re.sub(r' (:|\?(?=\n|$))', '\u00a0\\1', x)
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(w) for k, w in x.items()} if isinstance(x, dict) else x


def proteger(m):
    """Les blocs de figure gardent leurs espaces (« verifier: … : … » n'est pas du texte)."""
    morceaux = re.split(r'(```figure[\s\S]*?```)', m)
    return ''.join(x if x.startswith('```figure') else insecable(x) for x in morceaux)


def groupe(chemin, point_defaut=None):
    ecrire = c2.groupe(chemin, CERCLE, ('6',))

    def modele(nom, *args, **kw):
        ecrire(nom, *args, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        for v in m['variations']:
            v['statement'] = proteger(v['statement'])
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: w if k in ('title', 'rangement', 'variations') else insecable(w) for k, w in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
        m = json.load(open(f, encoding='utf-8'))
        for v in m['variations']:
            for k in ('correction', 'hint', 'blanks'):
                if k in v:
                    v[k] = insecable(v[k])
        with open(f, 'w', encoding='utf-8') as s:
            json.dump(m, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


def figure(fenetre, corps, description):
    return f'```figure\nfenetre: {fenetre}\ndescription: {description}\n---\n{corps}\n```'


def construire(fenetre, entete, corps, grille=False):
    return f'```figure-a-completer\nfenetre: {fenetre}\n' + ('grille: 1\n' if grille else '') + f'{entete}\n---\n{corps}\n```'


def pt(nom, x, y, place='haut', plus=''):
    return f'{nom} = point({x}, {y}, etiquette="{place}"{plus})'


def gestes(vi, jeu, juste, fausses):
    """Specs d'un geste ; `fausses` : {description: réponse}."""
    return [spec('juste', vi, juste, 'correct', jeu)] + [spec(d, vi, r, 'incorrect', jeu) for d, r in fausses.items()]


def polaire(x, y, longueur, angle):
    a = math.radians(angle)
    return x + longueur * math.cos(a), y + longueur * math.sin(a)


def donnees(*lignes):
    return '\n'.join(f'- ${x}$' for x in lignes)
