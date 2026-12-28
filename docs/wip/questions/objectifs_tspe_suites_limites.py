"""Cases « limite » partagées par les groupes des objectifs des suites de Tle spé."""
from objectifs_suites_commun import case, err, suite, variation

LIMITES = 'Suites > Limites de suites'
PINF, MINF = '+\\infty', '-\\infty'
N1 = 'pour tout entier $n\\geqslant1$'
NAT = 'pour tout entier naturel $n$'
LIM = '$\\displaystyle\\lim_{n\\to+\\infty}%s_n=?$'


def limite(formule, attendu, erreurs, variables, etapes, hint, conditions=None, debut=NAT, enonce=None, nom='u'):
    """« La suite est définie par… », puis la case de la limite ; `erreurs` : [(réponse, nom, message)]."""
    return variation((enonce or suite(formule, debut)) + '\n\n' + LIM % nom, variables,
                     [case(attendu, [err(*e) for e in erreurs], acceptDecimal=True)], etapes, hint, conditions)
