"""Briques communes aux scripts g1.py à g4.py (objectifs des translations et des vecteurs, 3e).

Paquets : docs/wip/objectifs-3e-vecteurs-progress.md. Reprend les briques du chapitre de 2de (figures, flèches, réseau).
Mots de 3e : ni « représentant », ni coordonnées d'un vecteur, ni produit par un nombre, ni différence.
"""
import importlib.util
import json
import os
import re
import subprocess

ICI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('commun_2de', os.path.join(ICI, '../objectifs-2de-vecteurs/commun.py'))
c2 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c2)
E, alphabet, case, centree, choix, cocher, couple, dedans, distinctes, err, figure, fleche, pt, qcm, repere, spec, v, var, variation = (
    getattr(c2, n) for n in ('E', 'alphabet', 'case', 'centree', 'choix', 'cocher', 'couple', 'dedans', 'distinctes', 'err', 'figure', 'fleche',
                             'pt', 'qcm', 'repere', 'spec', 'v', 'var', 'variation'))

TRANS = 'Géométrie > Translations'
FRISE = TRANS + ' > frises et pavages'
EGAL = c2.EGAL
SOMME = c2.SOMME


def insecable(x):
    """Espace insécable devant « : » et « ? », et entre un nombre et son unité : sinon la coupure est laide sur téléphone."""
    if isinstance(x, str):
        x = re.sub(r' (:|\?(?=\n|$))', '\u00a0\\1', x)
        return re.sub(r'(\}\}) (k?m)\b|(motif) (\d)', lambda r: f'{r[1]}\u00a0{r[2]}' if r[1] else f'{r[3]}\u00a0{r[4]}', x)
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(w) for k, w in x.items()} if isinstance(x, dict) else x


def groupe(chemin, noeud):
    ecrire = c2.groupe(chemin, noeud, ('3',))

    def modele(nom, *args, **kw):
        ecrire(nom, *args, **kw)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        with open(f, 'w', encoding='utf-8') as s:
            json.dump({k: w if k in ('title', 'rangement') else insecable(w) for k, w in m.items()}, s, ensure_ascii=False, indent='\t')
            s.write('\n')
    return modele


def gestes(vi, jeu, juste, fausses):
    """Specs d'un geste : `fausses` = {description: réponse}."""
    return [spec('juste', vi, juste, 'correct', jeu)] + [spec(d, vi, r, 'incorrect', jeu) for d, r in fausses.items()]


def construire(fenetre, entete, corps, grille=True):
    return f'```figure-a-completer\nfenetre: {fenetre}\n' + ('grille: 1\n' if grille else '') + f'{entete}\n---\n{corps}\n```'


def poly(points):
    """Réponse de l'élève : le polygone tracé au segment."""
    return '|'.join('segment(%s;%s;%s;%s)' % (*p, *q) for p, q in zip(points, points[1:] + points[:1]))


def glisse(points, a, b):
    return [(x + a, y + b) for x, y in points]


# Réseau : A B C en bas, D E F au milieu, G H I en haut ; AB = (4 ; m), AD = (n ; 3)
NOEUDS = {c: (i % 3, i // 3) for i, c in enumerate('ABCDEFGHI')}
RES = [var('m', '-1..1'), var('n', '-1..2')]
JRES = [{'m': 0, 'n': 1}, {'m': 1, 'n': 2}, {'m': -1, 'n': 1}]
PAREIL = 'Les quatre petits parallélogrammes sont identiques.\n\n'


# Étiquettes hors des traits, quelle que soit la pente
BAS, HAUT = '{{if:m<0|bas-gauche|bas-droite}}', '{{if:n>0|haut-gauche|haut-droite}}'


def reseau(plus=()):
    corps = [f'{c} = point({{{{eval:3+4*{i}+n*{j}}}}}, {{{{eval:3+m*{i}+3*{j}}}}}, etiquette="{BAS if j == 0 else HAUT}")' for c, (i, j) in NOEUDS.items()]
    corps += [*plus, 'polygone(A, C, I, G)', 'segment(D, F)', 'segment(B, H)']
    return figure('0 ; 17 ; 0 ; 13', '\n'.join(corps), 'Quatre parallélogrammes identiques ; A, B, C en bas, D, E, F au milieu, G, H, I en haut.', grille=False)


def ecart(mot):
    (i, j), (k, m) = NOEUDS[mot[0]], NOEUDS[mot[1]]
    return k - i, m - j


def dans_reseau(consigne, cible, justes, faux, etapes, hint, plus=()):
    """`cible` : le déplacement juste ; `faux` : [(vecteur, nom, message)]. La justesse est contrôlée ici."""
    for j in justes:
        assert ecart(j) == cible, (j, ecart(j), cible)
    for f in faux:
        assert ecart(f[0]) != cible, f
    options = list(justes) + [f[0] for f in faux]
    return cocher(PAREIL + reseau(plus) + '\n\n' + consigne, [f'${v(o)}$' for o in options], list(range(len(justes))),
                  {len(justes) + i: f[1:] for i, f in enumerate(faux)}, RES, etapes, hint)


def ranger(enonce, lignes, variables, etapes, hint):
    return variation(enonce + '\n\n```ranger\nsigne: aucun\n' + ''.join(f'- {x}\n' for x in lignes) + '```', variables, [], etapes, hint)


def positions(chemin, nom, nombre):
    """Écrit les specs d'un modèle à ranger : l'ordre juste, puis deux étapes échangées."""
    f = os.path.join(chemin, nom + '.json')
    m = json.load(open(f, encoding='utf-8'))
    specs = []
    for vi in range(nombre):
        r = subprocess.run(['pnpm', '-s', 'exec', 'tsx', 'docs/wip/questions/positions-ranger.ts', f, str(vi)], capture_output=True, text=True, check=True)
        bon = json.loads(r.stdout)
        specs += [spec('Étapes dans l\'ordre', vi, bon, 'correct', {}),
                  spec('Erreur : deux étapes échangées', vi, [bon[0], bon[2], bon[1], *bon[3:]], 'incorrect', {}),
                  spec('Erreur : conclusion avant la fin', vi, [*bon[:-2], bon[-1], bon[-2]], 'incorrect', {})]
    m['testSpecs'] = specs
    with open(f, 'w', encoding='utf-8') as s:
        json.dump(m, s, ensure_ascii=False, indent='\t')
        s.write('\n')
