"""Briques communes aux scripts `objectifs-1gen-ajustement-<groupe>.py` (prévoir à partir de données, 1re générale).

`poser` écrit une variation dont les réponses sont des expressions calculées, et pose les conditions qui gardent la bonne
réponse et les erreurs prévues deux à deux différentes. `tirages` choisit les valeurs des specs (graine fixe).
"""
import random
import re

from objectifs_espace_commun import COULEUR, variation
from objectifs_suites_commun import _ecrire, _valeur, case, choix, distinctes, err, groupe, rendre, var

STAT = 'Statistiques'
CROISE = STAT + ' > Tableaux croisés'
EFFECTIFS = CROISE + " > tableau croisé d'effectifs"
FREQUENCES = CROISE + ' > fréquences marginales et conditionnelles'
DONNEES = STAT + ' > Représenter des données'
DEUX = STAT + ' > Statistique à deux variables'
NUAGE = DEUX + ' > nuage de points'
MOYEN = DEUX + ' > point moyen'
AJUSTEMENT = DEUX + ' > ajustement affine'


def ev(expression, fmt=''):
    return '{{eval:%s%s}}' % (expression, ';' + fmt if fmt else '')


def gras(expression, fmt=''):
    return COULEUR % ev(expression, fmt)


def rep(juste, *erreurs, fmt='', **options):
    """Une case calculée ; `erreurs` : (expression, nom, message)."""
    c = case(ev(juste, fmt), [err(ev(x, fmt), n, m) for x, n, m in erreurs], **options)
    if fmt:
        c['acceptDecimal'] = True
    c['_cond'] = distinctes(juste, *(x for x, _, _ in erreurs))
    return c


def bon(indice, messages, nom='Mauvais choix'):
    """Une case choix ; `messages` : {indice: message} ou {indice: (nom, message)}."""
    return case(str(indice), [err(str(i), *(m if isinstance(m, tuple) else (nom, m))) for i, m in messages.items()])


def poser(enonce, variables, cases, etapes, hint, conditions=()):
    cond = list(conditions)
    for c in cases:
        cond += [x for x in c.pop('_cond', []) if x not in cond]
    return variation(enonce, [var(n, x) for n, x in variables], cases, etapes, hint, cond)


def _tirer(v, alea):
    jeu = {}
    for x in v['variables']:
        t = x['expression']
        if t.startswith('eval:'):
            jeu[x['name']] = _ecrire(_valeur(t[5:], jeu), 'd')
            continue
        t = rendre(t, jeu)
        m = re.fullmatch(r'(-?\d+)\.\.(-?\d+)', t)
        if m and int(m[1]) > int(m[2]):
            return None
        jeu[x['name']] = str(alea.randint(int(m[1]), int(m[2]))) if m else alea.choice(t.split('|'))
    return jeu if all(_valeur(c, jeu) for c in v['conditions']) else None


def tirages(variations, combien=2, graine=7):
    alea = random.Random(graine)
    r = []
    for v in variations:
        jeux = []
        for _ in range(200000):
            j = _tirer(v, alea)
            if j is not None and j not in jeux:
                jeux.append(j)
                if len(jeux) == combien or not v['variables']:
                    break
        assert jeux, ('aucun tirage', v['statement'][:200])
        r.append(jeux)
    return r


def ouvrir(chemin, noeud, grades=('1_GEN',)):
    ecrire = groupe(chemin, noeud, grades)

    def modele(nom, titre, description, point, variations, combien=2, en_plus=(), **autres):
        ecrire(nom, titre, description, point, variations, tirages(variations, combien), en_plus, **autres)

    return modele


def croise(lignes, colonnes, valeurs, coin, masquer=(), totaux=True):
    """Bloc tableau croisé ; `valeurs` : une liste de gabarits par ligne."""
    r = ['```tableau-croise', 'lignes: ' + ' ; '.join(lignes), 'colonnes: ' + ' ; '.join(colonnes)]
    r += [f'{n} = ' + ' ; '.join(x) for n, x in zip(lignes, valeurs)]
    r.append('coin: ' + coin)
    if masquer:
        r.append('masquer: ' + ' ; '.join(masquer))
    if not totaux:
        r.append('totaux: non')
    return '\n'.join([*r, '```'])
