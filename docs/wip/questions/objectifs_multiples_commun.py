"""Briques communes aux scripts `objectifs-2de-multiples-<groupe>.py` (Raisonner sur les entiers, 2de).

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-2de-multiples-et-diviseurs-progress.md, étape 2.
`point=None` : aucun point de 2de n'est sur la notion du modèle (nombres premiers) ; le rangement l'admet.
"""
from objectifs_ajustement_commun import bon, ev, gras, ouvrir, poser, rep
from objectifs_espace_commun import COULEUR, variation
from objectifs_suites_commun import case, choix, distinctes, err, spec, var

DIV = 'Arithmétique > Divisibilité'
MULTIPLES = DIV + ' > multiples et diviseurs'
PARITE = DIV + ' > pair ou impair'
PREMIERS = 'Arithmétique > Nombres premiers'
FRACTIONS = 'Nombres et calculs > Fractions : sens et écritures > simplification'
LOGIQUE = 'Logique'
DOSSIER = 'scripts/questions/2de-objectifs-multiples-'

__all__ = ['bon', 'ev', 'gras', 'ouvrir', 'poser', 'rep', 'COULEUR', 'variation', 'case', 'choix', 'distinctes', 'err', 'spec',
           'var', 'DIV', 'MULTIPLES', 'PARITE', 'PREMIERS', 'FRACTIONS', 'LOGIQUE', 'lot', 'cocher', 'qcm', 'ensemble']


def lot(groupe, noeud):
    return ouvrir(DOSSIER + groupe, noeud, ('2',))


def cocher(enonce, options, justes, erreurs, variables, etapes, hint, conditions=(), melanger=True):
    """Choix à plusieurs réponses ; `justes` : liste d'indices ou gabarit ; `erreurs` : {indice: (nom, message)}."""
    juste = justes if isinstance(justes, str) else ';'.join(map(str, justes))
    return poser(enonce + '\n\n' + choix(options, plusieurs=True, melanger=melanger), variables,
                 [case(juste, [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def qcm(enonce, options, juste, erreurs, variables, etapes, hint, conditions=(), melanger=False):
    return poser(enonce + '\n\n' + choix(options, melanger=melanger), variables,
                 [case(str(juste), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def ensemble(elements, *erreurs):
    """Case ensemble : `elements` et chaque erreur sont des listes d'expressions calculées."""
    def ecrire(xs):
        return '\\{ ' + ' ; '.join(ev(x) if not str(x).isdigit() else str(x) for x in xs) + ' \\}'
    return case(ecrire(elements), [err(ecrire(x), n, m) for x, n, m in erreurs], answerKind='intervalles')
