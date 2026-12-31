"""Briques communes aux scripts g1.py à g3.py (objectifs des statistiques, 3e).

Paquets : docs/wip/objectifs-3e-statistiques-progress.md. Une série à effectifs : valeurs x0, x0+s, … et effectifs
n1, n2, … ; c1, c2, … sont les effectifs cumulés et `rang(r)` l'indice (dès 0) de la valeur de rang r.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_suites_commun import case, choix, distinctes, err, groupe, qcm as _qcm, spec, var, variation as _variation  # noqa: E402,F401

G = ('3',)
CUMULES = 'Statistiques > Représenter des données > fréquences cumulées'
MEDIANE = 'Statistiques > Indicateurs > médiane'
QUARTILES = 'Statistiques > Indicateurs > quartiles'
BOITE = 'Statistiques > Indicateurs > boîte à moustaches'
INDICATEURS = 'Statistiques > Indicateurs'


def lier(t):
    """Guillemets jamais séparés de leur mot en bout de ligne."""
    return t.replace('« ', '«\u00a0').replace(' »', '\u00a0»')


def coller(t):
    """« ; » et « : » jamais seuls en début de ligne (listes de valeurs, choix)."""
    # Après une formule, l'espace insécable ne retient pas la ligne : le « ; » entre dans la formule
    return t.replace('$ ;', '\\,;$').replace(' ;', '\u00a0;').replace(' :', '\u00a0:')


def variation(enonce, variables, cases, etapes, hint, conditions=()):
    return _variation(lier(enonce), variables, cases, [lier(e) for e in etapes], lier(hint), list(conditions))


def qcm(enonce, options, juste, erreurs, variables, etapes, hint, conditions=(), melanger=True):
    return _qcm(lier(enonce), options, juste, erreurs, variables, [lier(e) for e in etapes], lier(hint), list(conditions), melanger)


def ev(e):
    return '{{eval:%s}}' % e


def m(e):
    """Un calcul écrit en formule."""
    return '$' + ev(e) + '$'


def val(i):
    return 'x0+%d*s' % i


def cumuls(n):
    return [var('c1', 'eval:n1')] + [var(f'c{i}', f'eval:c{i - 1}+n{i}') for i in range(2, n + 1)]


def rang(r, n):
    return '+'.join(f'min(max({r}-c{i},0),1)' for i in range(1, n))


def tableau(entetes, lignes):
    """Tableau en colonne : en largeur, il est coupé à droite sur téléphone."""
    return '\n'.join('| ' + ' | '.join(ligne) + ' |' for ligne in [entetes, ['---'] * len(entetes)] + lignes)


def effectifs(entete, n, colonnes=()):
    """Valeurs et effectifs ; `colonnes` : [(titre, [cellules])] en plus."""
    return tableau([entete, 'Effectif'] + [t for t, _ in colonnes],
                   [[m(val(i)), '${{n%d}}$' % (i + 1)] + [c[i] for _, c in colonnes] for i in range(n)])


def barres(titre, axes, n):
    return ('```barres\ntitre: %s\naxes: %s\naxe: 0 à 10, de 1 en 1\n' % (titre, axes)
            + ''.join('%s = {{n%d}}\n' % (ev(val(i)), i + 1) for i in range(n))
            + 'valeurs: oui\ndescription: Diagramme en barres des effectifs de chaque valeur.\n```')


def liste_cumuls(n):
    return coller(' ; '.join('${{c%d}}$' % i for i in range(1, n + 1)))
